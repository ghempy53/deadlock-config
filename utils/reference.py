#!/usr/bin/env python3
"""Generate the complete setting reference from pinned evidence and durable annotations.

python3 utils/reference.py --lookup NAME   # one exact setting, offline
python3 utils/reference.py --download DIR  # fetch the pinned files into DIR and verify every SHA-256
python3 utils/reference.py --refresh       # fetch and hash-check the declared snapshots
python3 utils/reference.py                 # offline regeneration
python3 utils/reference.py --check         # offline coverage and stale-output check
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import re
import sys
from urllib.parse import quote
import urllib.request
from xml.parsers import expat

import gi
import convars
import nondefaults

ROOT = gi.REPO
DATA = ROOT / "docs/reference"
MANIFEST = DATA / "sources.json"
SNAPSHOT = DATA / "snapshot.json"
CONFIGS = {k: ROOT / f"{k}-config/gameinfo.gi" for k in ("stable", "experimental")}
VALVE_REPO, UPSTREAM_REPO = "SteamTracking/GameTracking-Deadlock", "Sqooky/OptimizationLock"
# Owner runtime evidence cited by generated flag caveats; the link is relative to docs/reference/generated/.
PROBE = "owner-tested 2026-11-03 on build 6842, [runtime probe](../../research/OWNER-PROBE-2026-11-03.md)"
REQUIRED = {
    "commands.txt", "convars.txt", "steam.inf", "stock-gameinfo.gi", "upstream-gameinfo.gi",
    "upstream-README.md", "upstream-LICENSE", "popup_settings.xml", "hud_hero_testing.xml",
    "machine_convars_default.vcfg", "hud_event_indicator.css", "unit_status_v2.css", "citadel_main_english.txt",
    *(f"video_defaults_{i}.txt" for i in range(4)),
    *(f"{name}_strings.txt" for name in ("client", "server", "engine2", "particles", "materialsystem2",
                                       "rendersystemdx11", "rendersystemvulkan", "scenesystem", "worldrenderer")),
}


def inventory(text):
    """Preserve scalar and empty section order, including inline sections."""
    root = gi.gameinfo_root(text)
    rows, sections = [], []

    def visit(node, prefix):
        for c in node.children:
            path = prefix + c.key
            if c.value is None:
                sections.append({"path": path, "line": c.line})
                if c.children:
                    visit(c, path + "/")
                    continue
            rows.append({"path": path, "value": "{}" if c.value is None else c.value, "line": c.line,
                         "active": True, "kind": "empty section" if c.value is None else "scalar"})
    visit(root, "")
    for path, value, n in gi.disabled_entries(root, text.splitlines()):
        rows.append({"path": "/".join(path), "value": value, "line": n, "active": False, "kind": "scalar"})
    return sorted(rows, key=lambda r: r["line"]), sections


def digest(data):
    return hashlib.sha256(data).hexdigest()


def dumps(obj):
    return json.dumps(obj, indent=2, ensure_ascii=False, sort_keys=True) + "\n"


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON key {key!r}")
        result[key] = value
    return result


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)


def entries(manifest):
    return {**manifest["files"], **manifest.get("supplementary_evidence", {})}


def pinned_url(manifest, name, view="blob"):
    """Derive the link from the pin, so a repin edits one commit and no paths."""
    upstream = name.startswith("upstream-")
    repo = UPSTREAM_REPO if upstream else VALVE_REPO
    commit, path = manifest["upstream_commit" if upstream else "valve_commit"], quote(entries(manifest)[name]["path"])
    return (f"https://raw.githubusercontent.com/{repo}/{commit}/{path}" if view == "raw"
            else f"https://github.com/{repo}/blob/{commit}/{path}")


def evidence_digest(manifest):
    """Identify the pinned bytes, not the commits. A pin moved to identical files keeps its snapshot."""
    return digest(dumps({name: entry["sha256"] for name, entry in entries(manifest).items()}).encode("utf-8"))


def validate_manifest(manifest):
    for key in ("valve_commit", "upstream_commit", "upstream_adopted_commit"):
        if not re.fullmatch("[0-9a-f]{40}", manifest[key]):
            raise ValueError(f"Expected a full commit for {key}")
    if manifest["files"].keys() & manifest["supplementary_evidence"].keys():
        raise ValueError("Duplicate filename in source manifest")
    if missing := REQUIRED - entries(manifest).keys():
        raise ValueError(f"Missing source files: {sorted(missing)}")
    for name, entry in entries(manifest).items():
        *folders, source_name = entry["path"].split("/")
        if (Path(name).name != name or source_name != name.removeprefix("stock-").removeprefix("upstream-")
                or {"", ".", ".."} & set(folders) or not re.fullmatch("[0-9a-f]{64}", entry["sha256"])):
            raise ValueError(f"{name}: invalid hash or path outside the declared source pin")


def check_build(manifest, steam):
    pairs = (line.split("=", 1) for line in steam.splitlines() if "=" in line)
    fields = unique_keys(pairs)
    for name, value in (("ClientVersion", manifest["build"]), ("ServerVersion", manifest["build"]),
                        ("SourceRevision", manifest["source_revision"]), ("appID", "1422450")):
        if fields.get(name) != str(value):
            raise ValueError(f"steam.inf: {name} does not match manifest ({value})")


def verified(name, data, sha256):
    if not data.strip():
        raise ValueError(f"{name}: empty source")
    if digest(data) != sha256:
        raise ValueError(f"{name}: SHA-256 mismatch; do not mix snapshots")
    return data


def fetch_pinned(manifest, names):
    """Read files at the declared commits, never a moving branch. Any failure discards the whole batch."""
    def get(name):
        url = pinned_url(manifest, name, "raw")
        try:
            with urllib.request.urlopen(url, timeout=45) as response:
                return verified(name, response.read(), entries(manifest)[name]["sha256"])
        except OSError as error:
            raise OSError(f"could not fetch {url}: {error}") from error

    with ThreadPoolExecutor(8) as pool:
        return dict(zip(names, pool.map(get, names)))


def read_sources(manifest, local_dir=None):
    files = entries(manifest)
    if local_dir is None:
        raw = fetch_pinned(manifest, files)
    elif missing := [name for name in files if not (Path(local_dir) / name).is_file()]:
        raise ValueError(f"{local_dir} lacks {', '.join(missing)}. "
                         f"Fetch the pins with python3 utils/reference.py --download {local_dir}")
    else:
        raw = {name: verified(name, (Path(local_dir) / name).read_bytes(), entry["sha256"])
               for name, entry in files.items()}
    return {name: data.decode("utf-8") for name, data in raw.items()}


def download(manifest, directory):
    """Fetch the pinned files a directory lacks. Never replace a different file, it may belong to another pin."""
    target, files = Path(directory), entries(manifest)
    present = {name: digest((target / name).read_bytes()) for name in files if (target / name).exists()}
    if other := [name for name, sha256 in present.items() if sha256 != files[name]["sha256"]]:
        raise ValueError(f"{directory} holds a different {', '.join(other)}. Use a new directory for this pin")
    fetched = fetch_pinned(manifest, [name for name in files if name not in present])
    target.mkdir(parents=True, exist_ok=True)
    for name, data in fetched.items():
        partial = target / f"{name}.part"
        partial.write_bytes(data)
        partial.replace(target / name)
    print(f"{len(files)} pinned files verified in {directory}, {len(fetched)} downloaded")


def pinned_rows(text):
    """Leave out line numbers. One line added upstream would otherwise rewrite every later row."""
    return [{key: value for key, value in row.items() if key != "line"} for row in inventory(text)[0]]


def make_snapshot(manifest, local_dir):
    validate_manifest(manifest)
    raw = read_sources(manifest, local_dir)
    check_build(manifest, raw["steam.inf"])
    paths = {r["path"] for file in CONFIGS.values() for r in inventory(file.read_text(encoding="utf-8"))[0]}
    names = {p.split("/")[1] for p in paths if p.startswith("ConVars/")}
    dump = gi.parse_dump(raw["convars.txt"], require_help=True)
    commands = gi.parse_dump(raw["commands.txt"], commands=True, require_help=True)
    for file, records in (("convars.txt", dump), ("commands.txt", commands)):
        if len(records) != manifest["registration_counts"][file]:
            raise ValueError(f"{file}: registration count differs from manifest")
    bindings = defaultdict(list)
    for file in ("popup_settings.xml", "hud_hero_testing.xml"):
        parser = expat.ParserCreate()

        def start_tag(tag, attrs):
            name = attrs.get("convar")
            if name in names and file not in bindings[name]:
                bindings[name].append(file)

        parser.StartElementHandler = start_tag
        parser.Parse(raw[file], True)
    presets = defaultdict(dict)
    for level in range(4):
        file = f"video_defaults_{level}.txt"
        root = gi.parse_kv(raw[file])
        config = root.section("config")
        if len(root.children) != 1 or not config or not any(c.key.startswith("setting.") and c.value is not None
                                                           for c in config.children):
            raise ValueError(f"{file}: missing or ambiguous preset data")
        for path, value, _ in gi.flatten(config):
            name = path[-1].removeprefix("setting.")
            if name in names:
                if str(level) in presets[name]:
                    raise ValueError(f"{file}: duplicate preset for {name}")
                presets[name][str(level)] = value
    # Keep relevant registrations, the full blocked list and all stock/upstream occurrences.
    cvs = {name: {"default": cv.default, "flags": sorted(cv.flags), "min": cv.min, "max": cv.max,
                  "description": cv.description, **({"enum": cv.enum} if cv.enum else {})}
           for name, cv in dump.items() if name in names}
    return {"sources_sha256": evidence_digest(manifest), "convars": cvs,
            "unregistered": sorted(names - dump.keys() - commands.keys()), "command_total": len(commands),
            "commands": {name: {"flags": sorted(cmd.flags), "description": cmd.description}
                         for name, cmd in commands.items() if name in names},
            "bindings": bindings, "presets": presets,
            "blocked": {n: c.default for n, c in dump.items() if "gameinfo_cannot_override" in c.flags},
            "stock": pinned_rows(raw["stock-gameinfo.gi"]),
            "upstream": pinned_rows(raw["upstream-gameinfo.gi"]),
            "blocked_total": sum("gameinfo_cannot_override" in c.flags for c in dump.values()),
            "dump_total": len(dump), "covered_paths": sorted(paths), "steam_inf": raw["steam.inf"]}


def group(path):
    if not path.startswith("ConVars/"):
        return "engine"
    name = path.split("/")[1]
    if name.startswith(("r_", "lb_", "sc_", "mat_", "csm_", "fog_", "volume_fog_", "sparseshadow", "vis_", "wind_")):
        return "rendering"
    if name.startswith(("snd_", "dsp_", "sos_", "voice_", "audio_", "sound", "speaker_", "reset_voice", "disable_source_sound", "update_voices", "cl_disconnect_sound")):
        return "audio"
    if name.startswith(("citadel_", "panorama_", "mm_", "v8_", "steam_input", "in_", "default_fov", "viewmodel_fov", "cl_joystick", "con_enable", "fps_")):
        return "interface"
    return "simulation"


TITLES = {"engine": "Engine sections, content and mod paths", "rendering": "Rendering, lighting and textures",
          "audio": "Audio and voice", "interface": "HUD, camera, input and menus", "simulation": "Simulation, particles, networking and other ConVars"}


def anchor(path):
    return "setting-" + path.lower().replace("/", "-").replace(".", "-")


def cell(value):
    return str(value).replace("|", "\\|").replace("\n", " ").replace("`", "'")


def occurrences(rows, relative=None):
    """Link the line in this repository's files. Pinned files have no stable line numbers to show."""
    if not rows:
        return "Not assigned"
    return "; ".join(f"`{cell(r['value'])}` ({'active' if r['active'] else 'disabled'}"
                     + (f", [L{r['line']}]({relative}#L{r['line']})" if relative else "") + ")" for r in rows)


def applicability(cv, path, entries, command=None):
    """Caveats derived from the snapshot and files. Annotations hold only setting-specific applicability, so a
    flag change after a game patch updates these notes without stale annotation prose."""
    notes = []
    if cv:
        flags = set(cv["flags"])
        if "gameinfo_cannot_override" in flags:
            notes.append("Flagged gameinfo_cannot_override: this file is not an authorized override for this ConVar. "
                         f"Two such lines read Valve's defaults at runtime ({PROBE}).")
        if "replicated" in flags:
            notes.append("Replicated: server authority may replace a local request online; startup assignment does not prove online value.")
        elif "gamedll" in flags and "clientdll" not in flags:
            notes.append("Registered in the game/server module; a client file is not evidence of changing an online server. Local/listen-server behavior needs checking.")
        elif "clientdll" in flags:
            notes.append("Client registration is captured; it does not establish startup load order or effectiveness.")
        else:
            notes.append("No client/server module scope is established by these flags alone.")
        if "archive" in flags:
            notes.append("A saved value may supersede the file. Five archive names matched saved values on one profile "
                         f"({PROBE}). Check launch options and persistence separately.")
        if flags & {"cheat", "developmentonly"}:
            note = "Restricted cheat/development registration; the dump does not establish acceptance from gameinfo or a bypass of runtime restrictions."
            if "cheat" in flags:
                note += f" Two local readbacks matched cheat-flagged requests in the tested 3.8 file ({PROBE}). Online values are untested."
            notes.append(note)
    elif command:
        notes.append("The command registration supplies no variable default or range. Execution through this section is unverified.")
    elif path.startswith("ConVars/"):
        notes.append("Absent from this dump snapshot; removal, renaming, module coverage and recognition remain unresolved.")
    else:
        notes.append("This is an engine/configuration key, not a console variable; dump flags and defaults do not apply.")
    if any(sum(r["active"] for r in rs) > 1 for rs in entries):
        notes.append("Multiple active occurrences are preserved; no engine winner is assumed." if path.startswith("ConVars/")
                     else "Repeated keys are preserved in file order; search/render paths are ordered lists, not duplicate scalar ConVars.")
    if any(r["active"] for rs in entries for r in rs) and any(not r["active"] for rs in entries for r in rs):
        notes.append("Only the active occurrences request a value. The disabled examples do not cancel them.")
    if not any(r["active"] for rs in entries for r in rs):
        present = [name for name, rs in zip(CONFIGS, entries) if rs]
        where = "both current files" if len(present) == len(entries) else f"{present[0]}; not present in the other file"
        notes.append(f"Disabled in {where}: the written example makes no assignment. Other configuration layers may supply a value.")
    notes.append("Restart Deadlock for a controlled gameinfo comparison; per-key hot-reload behavior was not tested.")
    return " ".join(notes)


def direct_scalar(row):
    path = row["path"]
    return row["kind"] == "scalar" and path.startswith("ConVars/") and path.count("/") == 1


def classify(path, rows, snapshot, has_stock, local_readback=None):
    """Classify an active path once per variant. Registration alone leaves the file route open."""
    active = [r["value"] for r in rows if r["active"]]
    if not active:
        return "disabled" if rows else "not present"
    if path.startswith("ConVars/"):
        if any(r.get("kind") == "empty section" for r in rows):
            return "unresolved"
        name = path.split("/")[1]
        cv = snapshot["convars"].get(name)
        if not cv:
            return "unresolved"
        if "gameinfo_cannot_override" in cv["flags"]:
            return "blocked through gameinfo"
        if path.count("/") == 1:
            if len({gi.normalize(v) for v in active}) > 1 or any(
                    not convars.in_range(v, gi.ConVar(name=name, **cv)) for v in active):
                return "unresolved"
            if (local_readback is not None and gi.normalize(local_readback) == gi.normalize(active[0])
                    and gi.normalize(local_readback) != gi.normalize(cv["default"])):
                return "conditionally effective"
    return "conditionally effective" if has_stock else "unresolved"


def sources_page(manifest):
    """The only generated page that names a pin, build or check date."""
    def pin(key, repo):
        return f"[`{manifest[key][:7]}`](https://github.com/{repo}/tree/{manifest[key]})"

    def files(*names):
        return ", ".join(f"[{name.removeprefix('upstream-')}]({pinned_url(manifest, name)})" for name in names)

    return "\n".join([
        "# Pinned sources", "",
        "[Reference index and evidence rules](../../SETTING-REFERENCE.md). Generated from [sources.json](../sources.json), "
        "which lists every file with its SHA-256.", "",
        "| Source | Pin | Latest when checked | Files |", "| --- | --- | --- | --- |",
        f"| Valve data | {pin('valve_commit', VALVE_REPO)}, build {manifest['build']}, source revision "
        f"{manifest['source_revision']}, captured {manifest['valve_capture_utc']} | {manifest['valve_checked']} | "
        f"{files('stock-gameinfo.gi', 'convars.txt', 'commands.txt', 'popup_settings.xml')} |",
        f"| OptimizationLock comparison | {pin('upstream_commit', UPSTREAM_REPO)}, committed {manifest['upstream_commit_utc']} "
        f"| {manifest['upstream_checked']} | {files('upstream-gameinfo.gi')} |",
        f"| OptimizationLock adopted | {pin('upstream_adopted_commit', UPSTREAM_REPO)} | | |", "",
        manifest["valve_provenance"]]) + "\n"


def blocked_report(snapshot, maps):
    blocked = snapshot["blocked"]
    lines = ["# ConVars flagged gameinfo_cannot_override", "",
             "Flags and defaults come from the [pinned console dump](reference/generated/sources.md). "
             "[Audit and tests](AUDIT.md) · [Evidence rules](SETTING-REFERENCE.md).", "",
             "The flag prohibits a gameinfo override. It says nothing about availability through other routes. "
             "Enforcement was not tested on the pinned build. In the [6842 Hideout probe](research/OWNER-PROBE-2026-11-03.md), "
             "r_texture_lod_scale and sc_disable_spotlight_shadows read their registered defaults. "
             "That observation alone cannot establish the cause or justify deletion.", "",
             "## Config occurrences", "",
             "| Name | Declared default | Stable | Experimental |", "| --- | --- | --- | --- |"]
    for name, default in blocked.items():
        path = "ConVars/" + name
        if any(path in maps[v] for v in CONFIGS):
            display = cell(default) if default else '""'
            values = [occurrences(maps[v][path], f"../{v}-config/gameinfo.gi") for v in CONFIGS]
            lines.append(f"| [`{name}`](reference/generated/{group(path)}.md#{anchor(path)}) | "
                         f"`{display}` | {' | '.join(values)} |")
    lines += ["", f"## Complete pinned list ({len(blocked)})", "",
              "| Name | Declared default |", "| --- | --- |"]
    for name, default in blocked.items():
        value = cell(default) if default else '""'
        lines.append(f"| `{name}` | `{value}` |")
    lines += ["", "Generated by `python3 utils/reference.py`. See [refresh instructions](AFTER-GAME-UPDATE.md)."]
    return "\n".join(lines) + "\n"


def annotation_files():
    return [file for file in sorted(DATA.glob("*.json")) if file.name not in ("sources.json", "snapshot.json", "coverage.json")]


def annotation(path):
    """The FILE:LINE to edit for a setting."""
    return next(f"{file.relative_to(ROOT).as_posix()}:{number}" for file in annotation_files()
                for number, line in enumerate(file.read_text(encoding="utf-8").splitlines(), 1)
                if line.lstrip().startswith(json.dumps(path) + ":"))


def outputs(manifest, snapshot):
    current = {k: inventory(p.read_text(encoding="utf-8")) for k, p in CONFIGS.items()}
    paths = sorted({r["path"] for rows, _ in current.values() for r in rows})
    if len(set(map(anchor, paths))) != len(paths):
        raise ValueError("Two setting paths produce the same Markdown anchor")
    if paths != snapshot["covered_paths"]:
        raise ValueError("A setting was added or removed. Update its annotation, then run python3 utils/reference.py --refresh")
    metadata = {}
    for file in annotation_files():
        for path, record in load_json(file).items():
            if path in metadata:
                raise ValueError(f"Duplicate metadata for {path} in {file.name}")
            metadata[path] = record
    required = {"purpose", "rationale", "tradeoffs", "applicability", "confidence", "evidence", "test_status"}
    missing, extra = sorted(set(paths) - set(metadata)), sorted(set(metadata) - set(paths))
    if extra or missing:
        raise ValueError("Annotations in docs/reference/{core,rendering,runtime}.json don't match the configs."
                         + f" Add {', '.join(missing[:20])} with {', '.join(sorted(required))}." * bool(missing)
                         + f" Remove {', '.join(extra[:20])}." * bool(extra))
    # Applicability may be empty: flag, scope, duplicate, disabled and restart caveats are generated per path.
    for path, record in metadata.items():
        if (not required <= record.keys()
                or not isinstance(record.get("applicability"), str)
                or any(not isinstance(record.get(k), str) or not record[k].strip() for k in required - {"evidence", "applicability"})
                or not isinstance(record.get("evidence"), list) or not record["evidence"]
                or any(not isinstance(url, str) or not url.startswith("https://") for url in record["evidence"])):
            raise ValueError(f"Incomplete sourced explanation: {path}")
    maps = {}
    for kind, rows in [(k, rows) for k, (rows, _) in current.items()] + [("stock", snapshot["stock"]), ("upstream", snapshot["upstream"])]:
        maps[kind] = defaultdict(list)
        for r in rows:
            maps[kind][r["path"]].append(r)
    pages = {ROOT / "docs/BLOCKED-CONVARS.md": blocked_report(snapshot, maps),
             DATA / "generated/sources.md": sources_page(manifest)}
    ratings = {variant: {p: classify(p, maps[variant][p], snapshot,
                                     any(r["active"] for r in maps["stock"][p]),
                                     metadata[p].get("local_readback_6842"))
                         for p in paths} for variant in CONFIGS}
    counts = {}
    links = {k: f"../../../{k}-config/gameinfo.gi" for k in CONFIGS}
    for category, title in TITLES.items():
        subset = [p for p in paths if group(p) == category]
        out = [f"# {title}", "", "[Reference index and evidence rules](../../SETTING-REFERENCE.md). Generated; edit the JSON annotations, not this file.", "",
               f"{len(subset)} unique setting paths. Valve and OptimizationLock data come from the [pinned sources](sources.md).", "",
               "## Contents", ""]
        out += [f"- [`{p}`](#{anchor(p)})" for p in subset]
        for path in subset:
            meta = metadata[path]
            cv_name = path.split("/")[1] if path.startswith("ConVars/") else None
            cv = snapshot["convars"].get(cv_name) if cv_name else None
            command = snapshot["commands"].get(cv_name)
            rating = " · ".join(f"{k.capitalize()} — {ratings[k][path]}" for k in CONFIGS)
            if ratings["stable"][path] == ratings["experimental"][path]:
                rating = ratings["stable"][path]
            out += ["", f'<a id="{anchor(path)}"></a>', f"## `{path}`", "", meta["purpose"], "",
                    f"**[Gameinfo assessment](../../SETTING-REFERENCE.md#classification)** {rating}.", "",
                    "| Source | Assignments in source order |", "| --- | --- |",
                    f"| Stable | {occurrences(maps['stable'][path], links['stable'])} |",
                    f"| Experimental | {occurrences(maps['experimental'][path], links['experimental'])} |",
                    f"| Stock gameinfo override | {occurrences(maps['stock'][path])} |",
                    f"| OptimizationLock pinned upstream | {occurrences(maps['upstream'][path])} |", ""]
            if cv:
                bounds = f"{cv['min'] if cv['min'] is not None else 'not declared'} … {cv['max'] if cv['max'] is not None else 'not declared'}"
                registration = f"Parent ConVar `{cv_name}` registration" if len(path.split("/")) > 2 else "Valve registration"
                out += [f"**{registration}:** default `{cell(cv['default'])}`; bounds `{bounds}`; flags `{cell(' '.join(cv['flags']) or '(none listed)')}`.",
                        "", "**Console help:** " + (cv["description"] or "No help description is supplied in the pinned dump; semantics beyond the annotation remain unknown."), "",
                        "**Type, units, special values:** this dump does not declare a formal type. Numeric/boolean spelling is not a type guarantee. Use only units/sentinel meanings explicitly stated in the help or annotation; other meanings and out-of-range behavior remain unverified.", ""]
                if cv.get("enum"):
                    out += [f"**Captured enum name** `{cell(cv['enum'])}`. Valid members need separate evidence.", ""]
                if path.count("/") == 1:
                    outside = sorted({r["value"] for v in CONFIGS for r in maps[v][path]
                                      if not convars.in_range(r["value"], gi.ConVar(name=cv_name, **cv))})
                    if outside:
                        out += [f"**Outside declared bounds** {', '.join(outside)}. Rejection or clamping unverified.", ""]
            elif command:
                out += [f"**Console command** `{' '.join(command['flags'])}`. {command['description']}", ""]
            else:
                out += ["**Valve registration:** " + ("No matching record in the pinned dump; absence does not prove removal." if cv_name else "Not a ConVar. Stock values above are file assignments, not declared engine defaults; type/range/flags and undocumented sentinel values are unknown unless the annotation cites them."), ""]
            for filename in snapshot["bindings"].get(cv_name, []):
                out += [f"**UI binding** in `{filename}`. Check saved and live values after changing this control.", ""]
            if cv_name in snapshot["presets"]:
                values = " · ".join(f"{level} → `{value}`" for level, value in snapshot["presets"][cv_name].items())
                out += [f"**[Video preset requests](../sources.json)** {values}. Startup precedence unverified.", ""]
            out += ["**Why retained / provenance:** " + meta["rationale"], "",
                    "**Benefits and trade-offs:** " + meta["tradeoffs"], "",
                    "**Applicability and effectiveness:** " + " ".join(filter(None, [meta["applicability"], applicability(cv, path, [maps['stable'][path], maps['experimental'][path]], command)])), "",
                    "**Evidence / test status:** " + meta["confidence"].rstrip(". ") + ". " + meta["test_status"], "",
                    "**Sources:** " + "; ".join(f"[evidence {i}]({url})" for i, url in enumerate(meta["evidence"], 1)) + "."]
        pages[DATA / "generated" / f"{category}.md"] = "\n".join(out) + "\n"
        counts[category] = len(subset)
    inventory_rows = []
    for variant, (rows, sections) in current.items():
        for r in rows:
            inventory_rows.append({"variant": variant, **r,
                                   "assessment": ratings[variant][r["path"]] if r["active"] else "disabled"})
        direct = {r["path"] for r in rows if r["active"] and direct_scalar(r)}
        counts[variant] = {"active_direct_names": len(direct),
                           "active_direct_assessments": Counter(ratings[variant][p] for p in direct),
                           "active_path_assessments": Counter(ratings[variant][p] for p in paths
                                                              if any(r["active"] for r in maps[variant][p])),
                           "active_occurrences": sum(r["active"] for r in rows),
                           "active_scalar_occurrences": sum(r["active"] and r["kind"] == "scalar" for r in rows),
                           "empty_sections": sum(r["kind"] == "empty section" for r in rows),
                           "active_direct_convars": sum(r["active"] and direct_scalar(r) for r in rows),
                           "disabled_direct_convars": sum(not r["active"] and direct_scalar(r) for r in rows),
                           "disabled_occurrences": sum(not r["active"] for r in rows),
                           "unique_paths": len({r["path"] for r in rows}), "sections": len(sections)}
    coverage = {"unique_paths": len(paths), "explained_paths": len(metadata), "counts": counts,
                "configs_sha256": {k: digest(p.read_bytes()) for k, p in CONFIGS.items()}, "inventory": inventory_rows,
                "sections": {k: sections for k, (_, sections) in current.items()}}
    pages[DATA / "coverage.json"] = dumps(coverage)
    pages[nondefaults.OUT] = nondefaults.report(snapshot)
    return pages, coverage


def validate_snapshot(manifest, snapshot):
    validate_manifest(manifest)
    if snapshot.get("sources_sha256") != evidence_digest(manifest):
        raise ValueError("Pinned files changed: refresh and review the snapshot")
    check_build(manifest, snapshot["steam_inf"])
    names = {p.split("/")[1] for p in snapshot["covered_paths"] if p.startswith("ConVars/")}
    registered = snapshot["convars"].keys() | snapshot["commands"].keys()
    if names - registered != set(snapshot["unregistered"]) or registered - names:
        raise ValueError("Incomplete or inconsistent snapshot registration inventory")
    if (snapshot["blocked_total"] != len(snapshot["blocked"])
            or snapshot["dump_total"] != manifest["registration_counts"]["convars.txt"]
            or snapshot["command_total"] != manifest["registration_counts"]["commands.txt"]):
        raise ValueError("Inconsistent snapshot record counts")
    for name, cv in snapshot["convars"].items():
        restricted = "gameinfo_cannot_override" in cv["flags"]
        if restricted != (name in snapshot["blocked"]) or (restricted and snapshot["blocked"][name] != cv["default"]):
            raise ValueError(f"Inconsistent blocked registration for {name}")
    for key in ("stock", "upstream"):
        rows = snapshot[key]
        if not any(r["active"] and direct_scalar(r) for r in rows):
            raise ValueError(f"Missing {key} ConVars")


def lookup(query, manifest, coverage, pages):
    """Read only the matching entries to stdout. Never serve stale generated text."""
    paths = sorted({r["path"] for r in coverage["inventory"]})
    matches = [p for p in paths if p == query or p.rsplit("/", 1)[-1] == query]
    if not matches:
        matches = [p for p in paths if p.startswith(f"ConVars/{query}/")]
    if not matches:
        raise ValueError(f"{query!r} not in the project inventory. Check the full pinned dumps separately.")
    print(f"Build {manifest['build']} · GameTracking {manifest['valve_commit'][:7]} · OptimizationLock comparison "
          f"{manifest['upstream_commit'][:7]} · links in docs/reference/generated/sources.md")
    for path in matches:
        file = DATA / "generated" / (group(path) + ".md")
        mark = f'## `{path}`'
        entry = pages[file].split(mark + "\n", 1)[1].split('\n<a id="', 1)[0]
        print(f"\n{file.relative_to(ROOT)}#{anchor(path)} · annotation in {annotation(path)}\n{mark}\n{entry.strip()}")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--refresh", action="store_true", help="verify all sources and regenerate")
    mode.add_argument("--check", action="store_true", help="check generated files without writing")
    mode.add_argument("--lookup", metavar="NAME", help="show a setting by exact name or path, offline")
    mode.add_argument("--download", metavar="DIR", type=gi.nonempty, help="fetch and verify the pinned files")
    parser.add_argument("--source-dir", type=gi.nonempty, help="verify local manifest inputs with --refresh or --check")
    args = parser.parse_args()
    if args.source_dir and not (args.refresh or args.check):
        parser.error("--source-dir requires --refresh or --check")
    manifest = load_json(MANIFEST)
    if args.download is not None:
        validate_manifest(manifest)
        download(manifest, args.download)
        return 0
    rebuild = args.refresh or args.source_dir is not None
    snapshot = make_snapshot(manifest, args.source_dir) if rebuild else load_json(SNAPSHOT)
    validate_snapshot(manifest, snapshot)
    pages, coverage = outputs(manifest, snapshot)
    if args.lookup is not None:
        return lookup(args.lookup, manifest, coverage, pages)
    if rebuild:
        pages[SNAPSHOT] = dumps(snapshot)
    stale = []
    for path, content in pages.items():
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                stale.append(str(path.relative_to(ROOT)))
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
    if stale:
        print("Stale generated output: " + ", ".join(stale))
        return 1
    print(f"{coverage['unique_paths']} unique paths, {coverage['explained_paths']} sourced explanations; " + ("generated output current" if args.check else "reference generated"))
    for key in CONFIGS:
        print(key + ": " + json.dumps(coverage["counts"][key], sort_keys=True))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError, KeyError, TypeError, expat.ExpatError) as error:
        sys.exit(f"error: {error}")
