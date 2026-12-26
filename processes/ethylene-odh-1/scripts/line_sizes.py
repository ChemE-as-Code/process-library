# check-script: DESIGN.md D-016 (nominal diameters of piping/line-list.yaml)
"""First-pass nominal diameters of the PFD's lines (DESIGN.md D-016).

Run with `cheme run scripts/line_sizes.py` from the process folder. It takes the flow, temperature,
pressure and composition of each stream that piping/line-list.yaml names in its note ("S12 ...")
from process/flowsheet.yaml, sizes the line from an ASSUMED velocity and compares the result with
the list; it ends with exit code 1 where the two differ or where a stream has no line.

ASSUMED: gas 20 m/s below 1000 kPa(a) and 15 m/s from there on, liquid 1.5 m/s; ideal-gas density
(at 25 bar the real gas is denser, so the line is on the large side); liquids 1000 kg/m3 for water
and aqueous acid, 900 for ethyl acetate and its extract, 1050 for acetic acid, 450 for the cold C2
liquids; inside diameter taken as the DN, rounded up, DN25 the smallest.
"""

from __future__ import annotations

import math
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
DN = (25, 40, 50, 80, 100, 150, 200, 250, 300, 350, 400, 450, 500, 600, 700, 800, 900, 1000, 1200, 1400, 1600, 1800, 2000)
LIQUID = {s: 1000.0 for s in ("S4", "S11", "S13", "S20", "S24", "S26", "S28", "S41", "S43", "S47", "S48", "S50", "S51", "S52")}
LIQUID |= {"S42": 900.0, "S44": 900.0, "S49": 900.0, "S53": 900.0, "S54": 900.0, "S45": 1050.0}
LIQUID |= {s: 450.0 for s in ("S30", "S32", "S34", "S35", "S36")}
#: streams inside one equipment item: two model steps, or the decanter with its solvent drum
INTERNAL = {"S16": "inside R-201", "S25": "inside T-310", "S46": "inside V-303"}


def main() -> int:
    mw = {c["id"]: c["molar_mass"] for c in yaml.safe_load((ROOT / "process/materials.yaml").read_text())["components"]}
    streams = {s["id"]: s["state"]["design"] for s in yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text())["streams"]
               if "flow" in s["state"]["design"]}
    listed = {}
    for line in yaml.safe_load((ROOT / "piping/line-list.yaml").read_text())["lines"]:
        listed[re.match(r"S\d+", line["note"])[0]] = (line["LineNumber"], line["NominalDiameterRepresentation"])
    bad = 0
    for sid, st in streams.items():
        if sid in INTERNAL:
            print(sid, "no line:", INTERNAL[sid])
            continue
        kg_s = st["flow"]["value"] / 3600.0
        p, t = st["pressure"]["value"], st["temperature"]["value"]
        if sid in LIQUID:
            rho, speed = LIQUID[sid], 1.5
        else:
            x = st["composition"]["values"]
            mean = sum(v * mw[c] for c, v in x.items()) if st["composition"]["basis"] == "mole_fraction" else 1 / sum(v / mw[c] for c, v in x.items())
            rho, speed = p * mean / (8.314462618 * t), 20.0 if p < 1000 else 15.0
        bore = 1000 * math.sqrt(4 * kg_s / rho / speed / math.pi)
        size = next((f"DN{d}" for d in DN if d >= bore), "over DN2000")
        number, dn = listed.pop(sid, ("missing", "-"))
        ok = dn == size
        bad += not ok
        print(f"{sid:4} {number:8} {st['flow']['value']:9.0f} kg/h {rho:7.2f} kg/m3 {speed:4.1f} m/s bore {bore:5.0f} mm {size:7} list {dn}", "" if ok else "DIFFERS")
    if listed:
        print("lines of no stream:", listed)
    return 1 if bad or listed else 0


if __name__ == "__main__":
    sys.exit(main())
