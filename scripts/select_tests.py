# /// script
# requires-python = ">=3.12"
# ///
"""Pick the test modules one shard of the library tests runs (ADR 0071).

The tooling tests ran in one job on four cores and took about 13 of the library job's 21 minutes
(December 2026). They now run in ``--shards`` parallel jobs, and a pull request that changes
only process folders runs only the test modules that can see the change:

- every module that is not a process's own (``tests/test_<id>.py`` for a folder
  ``processes/<id>``, dashes as underscores): the registry, catalog, LCI and workflow tests,
  which read every process, run on every pull request;
- a process's own module runs when its folder or the module itself changed, or when it names a
  changed process (most name their feed suppliers, e.g. ``hydrogen-1``);
- any other change (registries, ``lci/``, ``scripts/``, ``schemas/``, ``python/``, the test
  support files, the workflows, ...) runs every module, as do pushes to main, the weekly and
  the manual runs (no ``--changed``): a process module that a change outside its folder broke is
  caught there at the latest.

Documentation-only paths (``ci_scope.DOCS_ONLY``) change nothing here.

The modules are spread over the shards by file size, largest first, each to the lightest
shard. Prints the modules of shard ``--shard`` (1-based), one path per line; a shard may be
empty when there are fewer modules than shards. Reads the changed paths, one per line, from
``--changed`` (``-`` for stdin).
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ci_scope  # noqa: E402

PROCESS_PATH = re.compile(r"processes/([^/]+)/.+")
TEST_MODULE = re.compile(r"tests/(test_[\w]+)\.py")


def modules(library: Path) -> list[Path]:
    return sorted((library / "tests").glob("test_*.py"))


def process_of(library: Path, module: Path) -> str | None:
    """The process whose own module this is, or None."""
    pid = module.stem.removeprefix("test_").replace("_", "-")
    return pid if (library / "processes" / pid).is_dir() else None


def select(library: Path, changed: list[str] | None) -> list[Path]:
    """The test modules a change needs."""
    every = modules(library)
    if changed is None:
        return every
    touched, own = set(), set()
    for path in changed:
        if any(rule.fullmatch(path) for rule in ci_scope.DOCS_ONLY):
            continue
        if m := PROCESS_PATH.fullmatch(path):
            touched.add(m.group(1))
            continue
        m = TEST_MODULE.fullmatch(path)
        if m and process_of(library, library / path):
            own.add(m.group(1))
            continue
        return every
    names = [re.compile(rf"(?<![a-z0-9-]){re.escape(pid)}(?![a-z0-9-])") for pid in sorted(touched)]
    out = []
    for module in every:
        pid = process_of(library, module)
        if pid is None or pid in touched or module.stem in own:
            out.append(module)
        elif names and any(n.search(module.read_text(encoding="utf-8")) for n in names):
            out.append(module)
    return out


def shard(selected: list[Path], index: int, count: int) -> list[Path]:
    """Shard `index` (1-based) of `count`, balanced by file size."""
    loads = [0] * count
    shards: list[list[Path]] = [[] for _ in range(count)]
    for module in sorted(selected, key=lambda p: (-p.stat().st_size, p.name)):
        i = loads.index(min(loads))
        shards[i].append(module)
        loads[i] += module.stat().st_size
    return sorted(shards[index - 1])


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--library", type=Path, default=Path("."))
    ap.add_argument("--changed", help="file with the changed paths, one per line; - for stdin")
    ap.add_argument("--shard", type=int, default=1)
    ap.add_argument("--shards", type=int, default=1)
    args = ap.parse_args(argv)
    if not 1 <= args.shard <= args.shards:
        ap.error("--shard must be between 1 and --shards")
    changed = None
    if args.changed:
        text = sys.stdin.read() if args.changed == "-" else Path(args.changed).read_text()
        changed = [line.strip() for line in text.splitlines() if line.strip()]
    library = args.library.resolve()
    for module in shard(select(library, changed), args.shard, args.shards):
        print(module.relative_to(library).as_posix())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
