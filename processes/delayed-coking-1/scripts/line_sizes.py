# check-script: DESIGN.md D-011 (nominal diameters and stream coverage of piping/line-list.yaml)
"""First-pass nominal diameters of the lines of piping/line-list.yaml (DESIGN.md D-011).

Run: cheme run scripts/line_sizes.py

Takes flow, temperature, pressure and composition of each stream from process/flowsheet.yaml, sizes
its line from an ASSUMED velocity and compares the DN with the list, where the note of a line starts
with its stream ("S12 ..."). Exit code 1 where a DN differs, a stream has no line or a line no stream.

The flowsheet holds year averages of the drum cycle (D-006). A line that runs only during one step
of the cycle is sized for that step's mean flow, average x 18 h / hours of the step: steam-out 1.5 h,
quench 5 h. All the steam-out steam goes through the fractionator to the receiver in this design
(D-006), so the vapour, overhead and sour water lines are sized with it at its steam-out rate.

ASSUMED: velocities in SPEED; liquid densities in LIQUID (hot gas oil 750 kg/m3 as in D-008);
ideal-gas vapours; the share of the drum vapours already formed at the heater outlet 0.8, as the share
of the reaction and vaporisation heat taken up by then (D-007); inside diameter taken as the DN,
rounded up, DN25 the smallest. A concept size, not a hydraulic design.
"""

from __future__ import annotations

import math
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
DN = (25, 40, 50, 80, 100, 150, 200, 250, 300, 350, 400, 450, 500, 600, 700, 800, 900, 1000, 1200, 1400)
R = 8.314462618
FILL_H, STEAM_OUT_H, QUENCH_H = 18.0, 1.5, 5.0
SPEED = {"liquid": 1.5, "suction": 0.6, "jet water": 5.0, "vapour": 20.0, "vapour from 1000 kPa(a)": 15.0,
         "two-phase": 10.0, "transfer line": 30.0}
LIQUID = {"S1": 930.0, "S2": 930.0, "S3": 860.0, "S10": 1000.0, "S14": 1000.0, "S20": 750.0, "S21": 1000.0,
          "S22": 750.0, "S32": 750.0, "S23": 900.0, "S24": 750.0, "S33": 750.0, "S25": 900.0, "S27": 750.0}
SUCTION = {"S1", "S22", "S24"}
#: streams that carry the steam-out steam (S7), and streams of the quench step
STEAM_OUT = {"S7", "S8", "S16", "S17", "S21"}
QUENCH = {"S12", "S14"}
#: material streams that are no pipe
NO_LINE = {
    "S6": "inside the drums R-101A/B (filling drum to its coke bed)",
    "S9": "coke cut out of the drum, falls to X-102",
    "S11": "drained coke, solids handling",
    "S13": "water held in the drained coke",
    "S29": "combustion air, part of F-101",
    "S30": "flue gas duct and stack, part of F-101",
    "S31": "inside the coil of F-101, behind the velocity steam injection",
}
#: the decoking water circuit is no stream of the flowsheet: the 250 m3/h of P-301 (D-006), by its power P3
JET_WATER_M3H = 250.0
JET = {"P3 suction": "suction", "P3 discharge": "jet water"}


def _bore(m3_h: float, speed: float) -> float:
    return 1000 * math.sqrt(4 * m3_h / 3600 / speed / math.pi)


def sizes() -> dict[str, tuple[float, str, str]]:
    """Per stream (or P3 line): flow in m3/h, kind of flow, DN."""
    mw = {c["id"]: c["molar_mass"] for c in yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))["components"]}
    st = {s["id"]: s["state"]["design"] for s in yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))["streams"]
          if s.get("kind") != "energy"}

    def kmol(sid: str, skip: tuple[str, ...] = ()) -> float:
        x, flow = st[sid]["composition"]["values"], st[sid]["flow"]["value"]
        if st[sid]["composition"]["basis"] == "mass_fraction":
            return flow * sum(v / mw[c] for c, v in x.items() if c not in skip)
        return flow / sum(v * mw[c] for c, v in x.items()) * sum(v for c, v in x.items() if c not in skip)

    def gas(sid: str, n: float) -> float:
        return n * R * st[sid]["temperature"]["value"] / st[sid]["pressure"]["value"]

    steam_out = st["S7"]["flow"]["value"] * (FILL_H / STEAM_OUT_H - 1)  # kg/h above the year average
    out = {}
    for sid in st:
        if sid in NO_LINE:
            continue
        kg = st[sid]["flow"]["value"]
        if sid == "S5":
            # the oil still liquid is left out: about 50 t/h, below 1 % of the volume
            solid = ("COKE", "SCK", "NCK", "H2O")
            volume, kind = gas(sid, 0.8 * kmol("S6", solid) + st["S4"]["flow"]["value"] / mw["H2O"]), "transfer line"
        elif sid == "S17":
            # the receiver's vapour, with the condensate of steam-out as liquid
            volume = gas("S18", kmol("S18")) + st["S20"]["flow"]["value"] / LIQUID["S20"] + (st["S21"]["flow"]["value"] + steam_out) / LIQUID["S21"]
            kind = "two-phase"
        elif sid in LIQUID:
            kg += steam_out if sid in STEAM_OUT else 0.0
            kg *= FILL_H / QUENCH_H if sid in QUENCH else 1.0
            volume, kind = kg / LIQUID[sid], "suction" if sid in SUCTION else "liquid"
        else:
            n = kmol(sid) + (steam_out / mw["H2O"] if sid in STEAM_OUT else 0.0)
            n *= FILL_H / QUENCH_H if sid in QUENCH else 1.0
            volume = gas(sid, n)
            kind = "vapour" if st[sid]["pressure"]["value"] < 1000 else "vapour from 1000 kPa(a)"
        out[sid] = (volume, kind)
    out |= {key: (JET_WATER_M3H, kind) for key, kind in JET.items()}
    return {key: (v, kind, next((f"DN{d}" for d in DN if d >= _bore(v, SPEED[kind])), "over DN1400")) for key, (v, kind) in out.items()}


def main() -> int:
    listed: dict[str, list[tuple[str, str]]] = {}
    for line in yaml.safe_load((ROOT / "piping/line-list.yaml").read_text(encoding="utf-8"))["lines"]:
        key = re.match(r"S\d+|P3 suction|P3 discharge|", line["note"])[0] or line["LineNumber"]
        listed.setdefault(key, []).append((line["LineNumber"], line["NominalDiameterRepresentation"]))
    bad = 0
    for key, (volume, kind, size) in sizes().items():
        entries = listed.pop(key, [])
        ok = len(entries) == 1 and entries[0][1] == size
        bad += not ok
        print(f"{key:12} {volume:9.1f} m3/h {kind:24} {SPEED[kind]:4.1f} m/s bore {_bore(volume, SPEED[kind]):5.0f} mm {size:7} list {entries}",
              "" if ok else "DIFFERS")
    for sid, why in NO_LINE.items():
        print(f"{sid:12} no line: {why}")
    if listed:
        print("lines of no sized stream:", listed)
    return 1 if bad or listed else 0


if __name__ == "__main__":
    sys.exit(main())
