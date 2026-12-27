# check-script: DESIGN.md D-013 (nominal diameters of piping/line-list.yaml)
"""First-pass nominal diameters of the PFD's lines (DESIGN.md D-013).

Run with `cheme run scripts/line_sizes.py` from the process folder. It takes the flow, temperature,
pressure and composition of each stream that piping/line-list.yaml names in its note ("S12 ...")
from process/flowsheet.yaml, sizes the line from an ASSUMED velocity and compares the result with
the list; it ends with exit code 1 where the two differ or where a stream has no line.

ASSUMED: the densities and velocities of LIQUID below and 40 m/s for the vapours under vacuum, with
ideal-gas density; inside diameter taken as the DN, rounded up, DN25 the smallest. The velocities of
the polymer solutions and melts are placeholders for a pressure-drop calculation, which needs a
viscosity (L-2).
"""

from __future__ import annotations

import math
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
DN = (25, 40, 50, 80, 100, 125, 150, 200, 250, 300, 350, 400, 450, 500, 600, 700, 800)
VAPOUR_SPEED = 40.0
#: stream: (density kg/m3, velocity m/s)
LIQUID = {
    "S1": (900.0, 1.5), "S2": (900.0, 1.5), "S24": (900.0, 1.5), "S25": (900.0, 1.5),  # monomer, pumped
    "S22": (900.0, 0.6),  # condensate by gravity
    "S5": (860.0, 0.5),  # mineral oil
    "S7": (930.0, 0.3), "S8": (930.0, 0.2), "S9": (930.0, 0.1),  # solutions, thicker at each stage
    "S12": (1000.0, 0.05), "S15": (1000.0, 0.05), "S16": (1000.0, 0.1),  # melt; density as in P6
    "S17": (1000.0, 1.5), "S20": (1000.0, 0.6),  # water, pumped and by gravity
}
VAPOUR = ("S11", "S13", "S14", "S21")
NO_LINE = {"S3": "bales", "S6": "dosed as a solid", "S10": "inside E-101 and V-101", "S19": "scrap in containers"}
NO_DN = {"S4": "conveying air not modelled", "S18": "conveying air not modelled", "S23": "leak air not modelled"}


def main() -> int:
    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    mw = {c["id"]: c["molar_mass"] for c in materials["components"]}
    flowsheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    lines = yaml.safe_load((ROOT / "piping/line-list.yaml").read_text(encoding="utf-8"))["lines"]
    listed = {re.match(r"S\d+", line["note"])[0]: line for line in lines}
    bad = len(lines) - len(listed)  # two lines of one stream
    for stream in flowsheet["streams"]:
        sid, state = stream["id"], stream["state"]["design"]
        if "flow" not in state:
            continue
        if sid in NO_LINE:
            print(f"{sid:4} no line: {NO_LINE[sid]}")
            continue
        line = listed.pop(sid, {"LineNumber": "missing"})
        dn = line.get("NominalDiameterRepresentation")
        if sid in NO_DN:
            ok, text = dn is None and line["LineNumber"] != "missing", f"no DN: {NO_DN[sid]}"
        else:
            kg_s = state["flow"]["value"] / 3600.0
            if sid in VAPOUR:
                x = state["composition"]["values"]  # mole fractions
                mean = sum(v * mw[c] for c, v in x.items())
                rho = state["pressure"]["value"] * mean / (8.314462618 * state["temperature"]["value"])
                speed = VAPOUR_SPEED
            else:
                rho, speed = LIQUID[sid]
            bore = 1000 * math.sqrt(4 * kg_s / rho / speed / math.pi)
            size = next((f"DN{d}" for d in DN if d >= bore), f"over DN{DN[-1]}")
            ok = dn == size
            text = f"{3600 * kg_s:8.1f} kg/h {rho:8.3f} kg/m3 {speed:5.2f} m/s bore {bore:4.0f} mm {size:6} list {dn}"
        bad += not ok
        print(f"{sid:4} {line['LineNumber']:8} {text}{'' if ok else '  DIFFERS'}")
    if listed:
        print("lines of no stream:", sorted(listed))
    return 1 if bad or listed else 0


if __name__ == "__main__":
    sys.exit(main())
