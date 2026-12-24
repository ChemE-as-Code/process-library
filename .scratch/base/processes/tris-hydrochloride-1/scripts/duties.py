"""Hand-arithmetic duties of tris-hydrochloride-1 (DESIGN.md D-007), written into process/flowsheet.yaml.

Run with `cheme run scripts/duties.py` (prints the arithmetic; `--write` puts the values into the
energy streams as ASSUMED with the arithmetic in their source). The reactor's, the crystalliser's
and the dryer's duties are written by `cheme process propagate --fill` from core's models; this
script covers the evaporator E101 and the dryer's heat and condenser, which core's component separators do not
calculate; the column C-101's duties come from scripts/columns.py (an NRTL stage-to-stage simulation, D-011).

Inputs: the stream table of process/flowsheet.yaml (flows and compositions), the components' molar
masses and liquid heat capacities of process/materials.yaml, latent heats (thermo 0.6.1 package
values, library ADR 0037): water 2370 kJ/kg at 328 K (E-101) and 2257 kJ/kg at 373 K, ethanol 850
kJ/kg at its boiling point and 920 kJ/kg at 323 K.
"""

from __future__ import annotations

import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
FS = ROOT / "process" / "flowsheet.yaml"
MAT = yaml.safe_load((ROOT / "process" / "materials.yaml").read_text(encoding="utf-8"))
MM = {c["id"]: c["molar_mass"] for c in MAT["components"]}
CP = {c["id"]: c.get("liquid_heat_capacity", 100.0) / c["molar_mass"] for c in MAT["components"]}  # kJ/(kg K)
LAT = {"H2O_328": 2370.0, "H2O_373": 2257.0, "ETOH_bp": 850.0, "ETOH_323": 920.0, "H2O_323": 2380.0}


def streams():
    text = FS.read_text(encoding="utf-8")
    doc = yaml.safe_load(text)
    return text, doc, {s["id"]: s for s in doc["streams"]}


def mass_flows(s) -> dict[str, float]:
    st = s["state"]["design"]
    flow = st["flow"]["value"]
    comp = st["composition"]
    vals = comp["values"]
    if comp["basis"] == "mole_fraction":
        mm = sum(x * MM[k] for k, x in vals.items())
        return {k: flow * x * MM[k] / mm for k, x in vals.items()}
    return {k: flow * x for k, x in vals.items()}


def cp_mass(m: dict[str, float]) -> float:
    tot = sum(m.values())
    return sum(v * CP[k] for k, v in m.items()) / tot


def temp(s) -> float:
    return s["state"]["design"]["temperature"]["value"]


def compute() -> dict[str, tuple[float, str]]:
    _, _, S = streams()
    out: dict[str, tuple[float, str]] = {}
    # E-101: water evaporated at about 328 K from the solution at 313 K; condensed at 313 K
    w = mass_flows(S["S18"])["H2O"]
    feed = S["S6"]
    m = mass_flows(feed)
    q_sens = sum(m.values()) * cp_mass(m) * (328.15 - temp(feed)) / 3600
    q_lat = w * LAT["H2O_328"] / 3600
    out["Q7"] = (q_lat + q_sens, f"E-101: {w:.2f} kg/h of water x {LAT['H2O_328']:.0f} kJ/kg (latent at 328 K) / 3600 = {q_lat:.2f} kW plus the solution {sum(m.values()):.1f} kg/h x {cp_mass(m):.2f} kJ/(kg K) x 15 K / 3600 = {q_sens:.2f} kW; LP steam (scripts/duties.py, D-007)")
    q_c = w * (LAT["H2O_328"] + 4.18 * (328.15 - 313.15)) / 3600
    out["Q8"] = (q_c, f"E-101 condenser: the {w:.2f} kg/h of vapour condensed and cooled to 313 K, {q_c:.2f} kW to cooling water (scripts/duties.py, D-007)")
    # dryer condenser: vapour S14 condensed to 313 K
    v = mass_flows(S["S14"])
    q_d = (v.get("ETOH", 0) * LAT["ETOH_323"] + v.get("H2O", 0) * LAT["H2O_323"]) / 3600
    out["Q4"] = (q_d, f"dryer condenser: {v.get('ETOH', 0):.2f} kg/h of ethanol x {LAT['ETOH_323']:.0f} and {v.get('H2O', 0):.2f} kg/h of water x {LAT['H2O_323']:.0f} kJ/kg / 3600 = {q_d:.2f} kW to cooling water (scripts/duties.py, D-007)")
    # dryer D-101's heat: core's dryer formula (m cp (T - Tin) + sum W lambda) / eta on Q3 (propagate does not write it)
    wet = S["S11"]
    mw = sum(mass_flows(wet).values())
    q_dry = (mw * 1.5 * (323.15 - temp(wet)) + v.get("ETOH", 0) * LAT["ETOH_323"] + v.get("H2O", 0) * LAT["H2O_323"]) / 0.7 / 3600
    out["Q3"] = (q_dry, f"dryer D-101: (wet cake {mw:.2f} kg/h x 1.5 kJ/(kg K) x {323.15 - temp(wet):.0f} K + {v.get('ETOH', 0):.2f} kg/h of ethanol x 920 + {v.get('H2O', 0):.2f} kg/h of water x 2380 kJ/kg) / 0.7 efficiency / 3600 = {q_dry:.2f} kW (core's dryer formula, cheme process crystallizers; scripts/duties.py, D-007)")
    return out


def main() -> int:
    res = compute()
    for k, (v, src) in res.items():
        print(f"{k}: {v:8.2f} kW  {src}")
    if "--write" in sys.argv:
        text = FS.read_text(encoding="utf-8")
        lines = text.split("\n")
        for k, (v, src) in res.items():
            start = lines.index(f"- id: {k}")
            for i in range(start + 1, len(lines)):
                if lines[i].startswith("      duty: "):
                    entry = yaml.safe_dump({"value": round(v, 3), "provenance": "assumed", "source": src},
                                           default_flow_style=True, width=10**6, allow_unicode=True, sort_keys=False).strip()
                    lines[i] = f"      duty: {entry}"
                    while i + 1 < len(lines) and lines[i + 1].startswith("        "):  # the old value's continuation lines
                        del lines[i + 1]
                    break
        FS.write_text("\n".join(lines), encoding="utf-8", newline="\n")
        print("written", FS)
    return 0


if __name__ == "__main__":
    sys.exit(main())
