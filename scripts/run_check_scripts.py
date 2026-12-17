# /// script
# requires-python = ">=3.12"
# dependencies = ["pyyaml>=6"]
# ///
"""Run every check script a process declares and fail when one of them no longer runs.

A check script (``processes/<id>/scripts/**/<name>.py``, run with ``cheme run``) computes an
independent bound on the design (a minimum reflux, an energy-balance residual, an equilibrium
limit) whose result ``DESIGN.md`` quotes. Unlike a balance script (ADR 0027) it supplies the
flowsheet no value, so no flowsheet cites it and ``check_balance_scripts.py`` never runs it
(#1878). A script declares itself a check with a comment line of its own, at the start of a
line, best the file's first line (ADR 0069)::

    # check-script: DESIGN.md D-013

The text after the colon says where its numbers are published (a decision, a table, a file);
it must not be empty. Only a real comment counts: the same words in a docstring or a string do
not (the file is tokenized, not searched).

Each declared script is run as ``cheme run <script>`` in its process folder, with
``BALANCE_OUTPUT`` removed from the environment (a check writes no balance output). Its status:

- ``ok``: exit 0;
- ``error``: a non-zero exit, a timeout, or a marker without the text after the colon;
- ``cited``: the flowsheet cites the script as the source of a value (``source`` starting with
  its path): it is then a balance script, checked by ``check_balance_scripts.py``, and the
  marker is wrong.

This first step catches a check that no longer runs. Comparing its printed numbers with the
values ``DESIGN.md`` records (option 2 of #1878) is left to a later contract; see ADR 0069.

Exit status 1 when any script is not ``ok``. ``--markdown`` writes the table a pull request's
job summary carries, ``--json`` the full report, ``--list`` only lists the declared scripts.

Run it with the cheme of library CI, which has the ``props`` extra (thermo, chemicals): ``uv run
scripts/run_check_scripts.py --library . [--process dmf-1 ...] --cheme "uvx --python 3.12 --from
'cheme-as-code[props,units,cantera] @ git+https://github.com/ChemE-as-Code/core.git@<pin>' cheme"``
(the pin of .github/workflows/validate.yml), or with ``cheme`` on PATH when it was installed
with those extras.
"""

from __future__ import annotations

import argparse
import io
import json
import os
import re
import shlex
import subprocess
import sys
import time
import tokenize
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict, dataclass
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))

import check_balance_scripts as cbs  # noqa: E402

MARKER = re.compile(r"#[ \t]*check-script:[ \t]*(.*?)[ \t]*$")
LINE_MARKER = re.compile(r"^#[ \t]*check-script:[ \t]*(.*?)[ \t]*\r?$", re.M)
TIMEOUT_S = 900
TAIL_LINES = 15


@dataclass
class CheckResult:
    process: str
    script: str
    status: str  # ok | error | cited
    published: str = ""
    exit_code: int | None = None
    seconds: float = 0.0
    message: str = ""

    @property
    def failed(self) -> bool:
        return self.status != "ok"


def check_marker(text: str) -> str | None:
    """The text of a script's ``# check-script:`` comment ('' when it names nothing), or None
    when the script carries none. Only a comment that starts its line counts; the words in a
    docstring, a string or after code do not."""
    text = text.removeprefix("\ufeff")  # a UTF-8 BOM would move the comment off column 0
    try:
        # token by token, so a marker is found before a later tokenize error is raised
        for tok in tokenize.generate_tokens(io.StringIO(text).readline):
            if tok.type == tokenize.COMMENT and tok.start[1] == 0:
                match = MARKER.fullmatch(tok.string)
                if match:
                    return match.group(1)
    except (tokenize.TokenError, SyntaxError):
        # A script that no longer tokenizes must not drop out of the checks unseen: a marker
        # line at column 0 still declares it, and `cheme run` then reports it as an error.
        match = LINE_MARKER.search(text)
        return match.group(1) if match else None
    return None


def is_check_script(path: Path) -> bool:
    try:
        return check_marker(path.read_text(encoding="utf-8")) is not None
    except (OSError, UnicodeDecodeError):
        return False


def declared(folder: Path) -> list[tuple[str, str]]:
    """(script path relative to the process folder, published-in text) of each check script."""
    out = []
    scripts = folder / "scripts"
    if not scripts.is_dir():
        return out
    for path in sorted(scripts.rglob("*.py")):
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        published = check_marker(text)
        if published is not None:
            out.append((path.relative_to(folder).as_posix(), published))
    return out


def cited_scripts(folder: Path) -> set[str]:
    """Scripts the process's flowsheet cites as the source of a value (balance scripts)."""
    path = folder / "process" / "flowsheet.yaml"
    if not path.is_file():
        return set()
    flowsheet = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    return {c.script for c in cbs.cited_values(flowsheet)}


def run(cheme: list[str], folder: Path, script: str, timeout: int) -> tuple[int, str]:
    env = dict(os.environ)
    env.pop(cbs.ENV, None)
    env.setdefault("PYTHONIOENCODING", "utf-8")
    env.setdefault("MPLBACKEND", "Agg")
    try:
        proc = subprocess.run(
            [*cheme, "run", script],
            cwd=folder,
            env=env,
            capture_output=True,
            text=True,
            check=False,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
        )
    except subprocess.TimeoutExpired:
        return 124, f"timed out after {timeout} s"
    except OSError as exc:
        return 127, f"could not start {cheme[0]}: {exc}"
    text = (proc.stderr or "").strip() if proc.returncode else (proc.stdout or "").strip()
    return proc.returncode, "\n".join(text.splitlines()[-TAIL_LINES:])


def check_process(folder: Path, cheme: list[str], timeout: int, dry: bool = False) -> list[CheckResult]:
    results = []
    cited = cited_scripts(folder) if not dry else set()
    for script, published in declared(folder):
        res = CheckResult(folder.name, script, "ok", published=published)
        if not published:
            res.status, res.message = "error", "the check-script marker names no place its numbers are published"
        elif script in cited:
            res.status = "cited"
            res.message = (
                "the flowsheet cites this script as a source: it is a balance script "
                "(check_balance_scripts.py, ADR 0027), not a check; remove the marker"
            )
        elif not dry:
            start = time.monotonic()
            code, tail = run(cheme, folder, script, timeout)
            res.seconds = round(time.monotonic() - start, 1)
            res.exit_code = code
            if code:
                res.status, res.message = "error", f"exit {code}: {tail}"
        results.append(res)
    return results


def markdown(results: list[CheckResult]) -> str:
    lines = [
        "| process | check script | status | seconds | published in |",
        "|---|---|---|---:|---|",
    ]
    for r in results:
        lines.append(f"| {r.process} | `{r.script}` | {r.status} | {r.seconds:g} | {r.published} |")
    bad = [r for r in results if r.failed]
    if bad:
        lines += ["", "Failing:", ""]
        for r in bad:
            first, *rest = r.message.splitlines() or [""]
            lines.append(f"- {r.process} `{r.script}`: {first}")
            if rest:
                lines += ["", "  ```", *(f"  {line}" for line in rest), "  ```"]
    return "\n".join(lines) + "\n"


def _report(r: CheckResult) -> None:
    print(f"{r.process:28s} {r.script:44s} {r.status:6s} {r.seconds:7.1f} s  {r.published}", flush=True)
    if r.failed:
        for line in r.message.splitlines():
            print(f"    {line}", flush=True)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--library", type=Path, default=Path("."), help="library root")
    parser.add_argument(
        "--process", action="append", default=[], help="process id (repeatable; default every process)"
    )
    parser.add_argument(
        "--cheme", default="cheme", help="the cheme command (default: cheme on PATH; may hold arguments)"
    )
    parser.add_argument("--list", action="store_true", help="list the declared check scripts, run none")
    parser.add_argument("--timeout", type=int, default=TIMEOUT_S, help=f"seconds per script (default {TIMEOUT_S})")
    parser.add_argument("--markdown", type=Path, help="write the summary table here")
    parser.add_argument("--json", type=Path, help="write the full report here")
    parser.add_argument("--jobs", type=int, default=1, help="processes checked in parallel (default 1)")
    args = parser.parse_args(argv)

    cheme = [t.strip("\"'") for t in shlex.split(args.cheme, posix=os.name != "nt")] or ["cheme"]
    root = args.library / "processes"
    folders = (
        [root / p for p in args.process] if args.process else sorted(p for p in root.iterdir() if p.is_dir())
    )
    for folder in folders:
        if not folder.is_dir():
            parser.error(f"no process folder {folder}")
    results: list[CheckResult] = []
    with ThreadPoolExecutor(max_workers=max(1, args.jobs)) as pool:
        for batch in pool.map(lambda f: check_process(f, cheme, args.timeout, args.list), folders):
            for r in batch:
                results.append(r)
                if args.list:
                    print(f"{r.process:28s} {r.script:44s} {r.published}")
                else:
                    _report(r)
    if args.markdown:
        args.markdown.write_text(markdown(results), encoding="utf-8")
    if args.json:
        args.json.write_text(
            json.dumps([asdict(r) | {"failed": r.failed} for r in results], indent=1), encoding="utf-8"
        )
    if args.list:
        print(f"\n{len(results)} check scripts declared")
        return 0
    failed = [r for r in results if r.failed]
    print(f"\n{len(results)} check scripts: {len(results) - len(failed)} ok, {len(failed)} failing")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
