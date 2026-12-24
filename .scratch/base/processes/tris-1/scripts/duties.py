"""Hand-arithmetic duties of tris-1 (DESIGN.md D-010), written into process/flowsheet.yaml.

Run with `cheme run scripts/duties.py` (prints the arithmetic; `--write` puts the values into the
energy streams as ASSUMED with the arithmetic in their source). The reactor's, the crystalliser's
and the dryer's duties are written by `cheme process propagate --fill` from core's models, the columns' by
scripts/columns.py (an NRTL stage-to-stage simulation, D-015; run it first: E-301 takes its feed temperature, the
C-301 bottoms' bubble point, from the stream table); this script covers the paraformaldehyde evaporator E101, the
evaporator E301 with its concentrate cooler and the dryer's condenser, which core's component separators do not
calculate. It also prints the LP steam per kg of tris that the stream table now holds.

Inputs: the stream table of process/flowsheet.yaml (flows and compositions), the components' molar
masses and liquid heat capacities of process/materials.yaml, latent heats (thermo 0.6.1 package
values, library ADR 0037): water 2390 kJ/kg at 318 K (E-101) and 2257 kJ/kg at 373 K, methanol 1101 kJ/kg at its boiling point (35276 kJ/kmol).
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
LAT = {"H2O_318": 2390.0, "H2O_373": 2257.0, "MEOH_bp": 1101.0, "MEOH_323": 1100.0, "H2O_323": 2380.0}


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
    # E-101: the formalin's water evaporated under vacuum at about 318 K, condensed at 313 K
    w = mass_flows(S["S3"])
    wv = w.get("H2O", 0)
    feed = S["S1"]
    m = mass_flows(feed)
    q_sens = sum(m.values()) * cp_mass(m) * (318.15 - temp(feed)) / 3600
    q_lat = wv * LAT["H2O_318"] / 3600
    out["Q1"] = (q_lat + q_sens, f"E-101: {wv:.1f} kg/h of water x {LAT['H2O_318']:.0f} kJ/kg (latent near 318 K, vacuum) / 3600 = {q_lat:.1f} kW plus the formalin {sum(m.values()):.0f} kg/h x {cp_mass(m):.2f} kJ/(kg K) x 20 K / 3600 = {q_sens:.1f} kW on LP steam (scripts/duties.py, D-010)")
    q_c = sum(w.values()) * (LAT["H2O_318"] + 4.18 * 5) / 3600
    out["Q2"] = (q_c, f"E-101 condenser: the {sum(w.values()):.1f} kg/h of vapour condensed and cooled to 313 K, {q_c:.1f} kW to cooling water (scripts/duties.py, D-010)")
    # dryer condenser and heat (core's dryer formula)
    v = mass_flows(S["S41"])
    q_d = (v.get("MEOH", 0) * LAT["MEOH_323"] + v.get("H2O", 0) * LAT["H2O_323"]) / 3600
    out["Q12"] = (q_d, f"dryer condenser: {v.get('MEOH', 0):.2f} kg/h of methanol x {LAT['MEOH_323']:.0f} and {v.get('H2O', 0):.2f} kg/h of water x {LAT['H2O_323']:.0f} kJ/kg / 3600 = {q_d:.2f} kW to cooling water (scripts/duties.py, D-010)")
    wet = S["S38"]
    mw = sum(mass_flows(wet).values())
    q_dry = (mw * 1.7 * (323.15 - temp(wet)) + v.get("MEOH", 0) * LAT["MEOH_323"] + v.get("H2O", 0) * LAT["H2O_323"]) / 0.7 / 3600
    out["Q11"] = (q_dry, f"dryer D-401: (wet cake {mw:.1f} kg/h x 1.7 kJ/(kg K) x {323.15 - temp(wet):.0f} K + {v.get('MEOH', 0):.2f} kg/h of methanol x {LAT['MEOH_323']:.0f} + {v.get('H2O', 0):.2f} kg/h of water x {LAT['H2O_323']:.0f} kJ/kg) / 0.7 efficiency / 3600 = {q_dry:.2f} kW (core's dryer formula, cheme process crystallizers; scripts/duties.py, D-010)")
    # E-301: the C-301 bottoms enter at their bubble point (S26, from scripts/columns.py); the vapour (S58) condensed at 313 K;
    # the concentrate (S59) cooled from 370 K to 308 K on cooling water before CR-302 (review finding 7)
    v = mass_flows(S["S58"])
    lam301 = {"H2O": LAT["H2O_373"], "MEOH": LAT["MEOH_bp"], "CH2O": 740.0, "NM": 620.0}
    q_ev = sum(v.get(k, 0) * l for k, l in lam301.items()) / 3600
    parts = ", ".join(f"{k} {v.get(k, 0):.1f}" for k in lam301 if v.get(k, 0) > 0.005)
    out["Q15"] = (q_ev, f"E-301: the vapour {sum(v.values()):.1f} kg/h ({parts} kg/h) x its latent heats (water 2257, methanol 1101, formaldehyde 740 kJ/kg) / 3600 = {q_ev:.1f} kW on LP steam, the feed at its bubble point (scripts/duties.py, D-007, D-010)")
    q_c = (q_ev * 3600 + sum(v.values()) * cp_mass(v) * (temp(S["S26"]) - 313.15)) / 3600
    out["Q16"] = (q_c, f"E-301 condenser: the vapour condensed and the condensate cooled to 313 K, {q_c:.1f} kW to cooling water (scripts/duties.py, D-010)")
    c = mass_flows(S["S59"])
    q_cool = sum(c.values()) * cp_mass(c) * (temp(S["S26"]) - temp(S["S59"])) / 3600
    out["Q17"] = (q_cool, f"E-301 concentrate cooler: {sum(c.values()):.1f} kg/h x {cp_mass(c):.2f} kJ/(kg K) x {temp(S['S26']) - temp(S['S59']):.1f} K / 3600 = {q_cool:.1f} kW to cooling water, from the bubble point to 308 K (scripts/duties.py, D-007, D-010)")
    return out


def main() -> int:
    res = compute()
    for k, (v, src) in res.items():
        print(f"{k}: {v:8.2f} kW  {src}")
    _, _, S = streams()
    rate = S["S40"]["state"]["design"]["flow"]["value"]
    duty = {k: res[k][0] if k in res else S[k]["state"]["design"]["duty"]["value"] for k in ("Q1", "Q6", "Q9", "Q11", "Q13", "Q15")}
    print("LP steam per kg of tris: " + ", ".join(f"{k} {v / rate:.3f}" for k, v in duty.items())
          + f"; total {sum(duty.values()) / rate:.2f} kWh/kg (the columns from scripts/columns.py, D-015)")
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
