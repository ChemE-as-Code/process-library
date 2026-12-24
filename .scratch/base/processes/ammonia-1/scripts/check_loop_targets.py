# check-script: DESIGN.md D-055 (loop targets against the design case)
"""Check that the control loops follow the flowsheet's design case (D-055, HAZOP H-01 A50).

`cheme validate` compares a loop target that names a stream with the stream's value, within its
general tolerance (cheme.control-case), and it does not look at ratio links at all. After the
D-040 re-simulation the FIC-1006 setpoint stayed 0.3 % off and both ratio links stayed at the
pre-D-040 case (H-01 S76). This script is the tighter check the gate `loops-follow-flowsheet`
runs:

- every target of control/loops.yaml with `stream:` and `property:` in the flowsheet's own unit
  equals the stream's design-case value (temperature within 0.05 K, pressure and flow within
  0.01 %, i.e. the rounding of the written value);
- every `type: ratio` link whose notes name the streams as `S<a>/S<b>` equals the ratio of their
  design-case mass flows to the three decimals it is written with.

Run: `cheme run scripts/check_loop_targets.py` (exit 1 and one line per difference).
"""

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CASE = "design"
RATIO = re.compile(r"\b(S\d+[a-z]?)/(S\d+[a-z]?)\b")


def main() -> int:
    flowsheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text())
    loops = yaml.safe_load((ROOT / "control/loops.yaml").read_text())["loops"]
    units = flowsheet["units"]
    streams = {s["id"]: s for s in flowsheet["streams"]}

    def value(sid: str, prop: str) -> float | None:
        state = (streams.get(sid) or {}).get("state", {}).get(CASE, {})
        q = state.get(prop)
        return q.get("value") if isinstance(q, dict) else None

    problems, checked, skipped = [], 0, []
    for loop in loops:
        for target in loop.get("targets") or []:
            sid, prop = target.get("stream"), target.get("property")
            if not sid or not prop:
                continue
            if target.get("unit") != units.get(prop):
                skipped.append(f"{loop['id']} {target.get('unit')}")
                continue
            case = value(sid, prop)
            if case is None:
                problems.append(f"{loop['id']}: stream {sid} has no {prop} in case {CASE}")
                continue
            checked += 1
            tol = 0.05 if prop == "temperature" else 1e-4 * abs(case)
            if abs(target["value"] - case) > tol:
                problems.append(f"{loop['id']}: {target['kind']} {target['value']:g} {target['unit']} "
                                f"but {sid} {prop} = {case:g} {units[prop]}")
        for link in loop.get("links") or []:
            if link.get("type") != "ratio":
                continue
            m = RATIO.search(link.get("notes") or "")
            if not m:
                problems.append(f"{loop['id']}: ratio link to {link.get('loop')} names no S<a>/S<b> streams in its notes")
                continue
            a, b = value(m.group(1), "flow"), value(m.group(2), "flow")
            if not a or not b:
                problems.append(f"{loop['id']}: ratio {m.group(0)} has no design-case flow")
                continue
            checked += 1
            if abs(link["ratio"] - a / b) > 0.0005 + 1e-9:
                problems.append(f"{loop['id']}: ratio {link['ratio']:g} but {m.group(0)} = {a / b:.4f}")
    for line in problems:
        print(line)
    note = f"; not compared (unit other than the flowsheet's): {', '.join(skipped)}" if skipped else ""
    print(f"{checked} loop targets and ratio links compared with the {CASE} case, {len(problems)} differ{note}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
