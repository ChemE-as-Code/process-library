# /// script
# requires-python = ">=3.12"
# dependencies = ["pyyaml>=6"]
# ///
"""Write a viewer snapshot (``cheme export-static``) of every plantcode process in a library.

For each ``processes/<id>/plant.yaml`` it runs ``<cli> export-static <out>/<id> --repo <folder>``.
The snapshot holds the viewer's API answers of that revision (manifest.json + data/), so the
Atlas can embed the viewer without a server. Everything is produced by core; nothing here reads
engineering files (``--public`` reads only ``process.yaml`` and ``lca/factors.yaml``).

``--public`` exports only the processes whose ``process.yaml`` has ``publication.status:
public``, each with ``--exclude`` for the default and the process's own globs (``publication.py``)
and, when its LCA may not be published (``publication.lca_withheld``: placeholder factors, no run
manifest, or sources whose policy does not permit it), for core's LCA result files. The catalog's
``--public`` build refuses a snapshot whose manifest does not record these excludes.

``--source <id>=<path>`` exports a process from another checkout instead of its library folder
(the interim example-asu arrangement, so the snapshot keeps the git history and commit).

``--cache DIR`` keeps each snapshot with the key it was exported under, one entry per process
and mode (``DIR/<id>/<preview|public>/key.json`` beside ``.../snapshot/``, so preview and public
runs sharing a cache do not evict each other): the process folder's committed content (its git
tree, ``git rev-parse HEAD:<folder>``, which a shallow clone also has, so CI can keep the cache
between runs), the tool's ``--version`` and the export arguments (``--public`` and the excludes).
When the key matches, the cached snapshot is copied to ``<out>/<id>`` instead of exporting (an
export takes about a minute). A folder with uncommitted changes, outside git, or a tool without a
version is always exported and not cached. Each process is reported as ``cached`` or ``exported``.
A cached snapshot keeps the repository-wide facts of its export (the library's head, branches and
dirty state); only the folder's own content is guaranteed current. The tool version does not
change with an editable checkout's code, so clear the cache after changing an unreleased tool.

``--jobs N`` runs N exports at a time (default 1). Each export is a separate ``cheme`` process
that writes only its own output folder; the report lines come in the order the exports finish.

The command is ``cheme`` unless ``--cli`` (or ``$CHEME_CLI``) names another, e.g.
``"uv run --project ../core cheme"``. A process whose export fails is reported and skipped; the
Atlas then shows its static previews.

    uv run export_snapshots.py --library ../process-library --out build/snapshots [--public] [--cache .cache/snapshot-cache]
"""

from __future__ import annotations

import argparse
import json
import os
import shlex
import shutil
import subprocess
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import yaml

from publication import LCA_RESULT_FILES, is_public, lca_withheld, snapshot_excludes


def _run(*command: str) -> str | None:
    """stdout of *command*, or None when it cannot run or fails."""
    try:
        done = subprocess.run(command, capture_output=True, text=True)
    except OSError:
        return None
    return done.stdout.strip() if done.returncode == 0 else None


def _cache_key(folder: Path, tool: str | None, public: bool, excludes: list[str]) -> dict | None:
    """What a snapshot of *folder* depends on, or None when it must not be cached.

    None for a folder outside git or with uncommitted changes (``git status``), and for a tool
    that does not report its version.
    """
    tree = _run("git", "-C", str(folder), "rev-parse", "HEAD:./")
    if not tree or not tool or _run("git", "-C", str(folder), "status", "--porcelain", "--", ".") != "":
        return None
    return {"tree": tree, "tool": tool, "args": {"public": public, "exclude": excludes}}


def _entry(cache: Path, pid: str, key: dict) -> Path:
    return cache / pid / ("public" if key["args"]["public"] else "preview")


def _cached(cache: Path, pid: str, key: dict | None) -> Path | None:
    """The cached snapshot of *pid* when it was exported under *key*."""
    if key is None:
        return None
    entry = _entry(cache, pid, key)
    if not (entry / "key.json").is_file() or not (entry / "snapshot" / "manifest.json").is_file():
        return None
    try:
        stored = json.loads((entry / "key.json").read_text(encoding="utf-8"))
    except ValueError:
        return None
    return entry / "snapshot" if stored == key else None


def _store(cache: Path, pid: str, key: dict, snapshot: Path) -> None:
    entry = _entry(cache, pid, key)
    shutil.rmtree(entry, ignore_errors=True)
    shutil.copytree(snapshot, entry / "snapshot")
    # written last: an interrupted store leaves no key, so the entry is a miss
    (entry / "key.json").write_text(json.dumps(key, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--library", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--cli", default=os.environ.get("CHEME_CLI", "cheme"))
    parser.add_argument("--source", action="append", default=[], metavar="ID=PATH")
    parser.add_argument("--public", action="store_true", help="published processes only, exported without the publication excludes")
    parser.add_argument("--cache", type=Path, metavar="DIR", help="reuse snapshots whose folder content, tool version and arguments match")
    parser.add_argument("--jobs", type=int, default=1, metavar="N", help="exports run at a time (default 1)")
    args = parser.parse_args(argv)

    cli = shlex.split(args.cli)
    if shutil.which(cli[0]) is None:
        print(f"{cli[0]} not found: snapshots skipped (the Atlas shows static previews)", file=sys.stderr)
        return 0
    sources = dict(item.split("=", 1) for item in args.source)
    out = args.out.resolve()
    cache = args.cache.resolve() if args.cache else None
    tool = _run(*cli, "--version") if cache else None
    lock = threading.Lock()

    def report(line: str, *, error: bool = False) -> None:
        with lock:
            print(line, file=sys.stderr if error else sys.stdout, flush=True)

    def export(pid: str, folder: Path, excludes: list[str]) -> bool:
        """One process: from the cache or exported; False when the export failed."""
        target = out / pid
        key = _cache_key(folder, tool, args.public, excludes) if cache else None
        hit = _cached(cache, pid, key) if cache else None
        if hit:
            shutil.rmtree(target, ignore_errors=True)
            shutil.copytree(hit, target)
            report(f"{pid}: cached")
            return True
        done = subprocess.run(
            [*cli, "export-static", str(target), "--repo", str(folder), *(a for g in excludes for a in ("--exclude", g))],
            capture_output=True,
            text=True,
        )
        if done.returncode != 0 or not (target / "manifest.json").is_file():
            shutil.rmtree(target, ignore_errors=True)
            report(f"{pid}: export failed: {(done.stderr or done.stdout).strip()[-400:]}", error=True)
            return False
        if key:
            _store(cache, pid, key, target)
        report(f"{pid}: exported: {done.stdout.strip()}")
        return True

    work: list[tuple[str, Path, list[str]]] = []
    for plant in sorted(args.library.resolve().glob("processes/*/plant.yaml")):
        pid = plant.parent.name
        folder = Path(sources.get(pid, plant.parent)).resolve()
        excludes: list[str] = []
        if args.public:
            manifest_path = plant.parent / "process.yaml"
            manifest = yaml.safe_load(manifest_path.read_text(encoding="utf-8")) if manifest_path.is_file() else None
            if not is_public(manifest):
                report(f"{pid}: not public, skipped")
                continue
            excludes = snapshot_excludes(manifest)
            if lca_withheld(folder):
                excludes = sorted({*excludes, *LCA_RESULT_FILES})
        work.append((pid, folder, excludes))
    with ThreadPoolExecutor(max_workers=max(1, args.jobs)) as pool:
        failures = sum(not ok for ok in pool.map(lambda w: export(*w), work))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
