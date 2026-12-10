"""Hand-arithmetic duties of tris-hydrochloride-1 (DESIGN.md D-007), written into process/flowsheet.yaml.

Run with `cheme run scripts/duties.py` (prints the arithmetic; `--write` puts the values into the
energy streams as ASSUMED with the arithmetic in their source). The reactor's, the crystalliser's
and the dryer's duties are written by `cheme process propagate --fill` from core's models; this
script covers the evaporator E101, the column C101 and the dryer's condenser, which core's
component separators do not calculate.

Inputs: the stream table of process/flowsheet.yaml (flows and compositions), the components' molar
masses and liquid heat capacities of process/materials.yaml, latent heats (thermo 0.6.1 package
values, library ADR 0037): water 2370 kJ/kg at 328 K (E-101) and 2257 kJ/kg at 373 K, ethanol 850
kJ/kg at its boiling point and 920 kJ/kg at 323 K (ASSUMED reflux ratio 1.5).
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
REFLUX = 1.5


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
    # C-101: condenser (1 + R) D lambda; reboiler from the energy balance
    d = mass_flows(S["S7"])
    b = mass_flows(S["S16"])
    f = mass_flows(S["S15"])
    lam = d.get("ETOH", 0) * LAT["ETOH_bp"] + d.get("H2O", 0) * LAT["H2O_373"]
    q_cond = (1 + REFLUX) * lam / 3600
    h_in = sum(f.values()) * cp_mass(f) * (temp(S["S15"]) - 298.15)
    h_b = sum(b.values()) * cp_mass(b) * (temp(S["S16"]) - 298.15)
    h_d = sum(d.values()) * cp_mass(d) * (313.15 - 298.15)
    q_reb = q_cond + (h_b + h_d - h_in) / 3600
    out["Q6"] = (q_cond, f"C-101 condenser: (1 + R) D lambda with R = {REFLUX} (ASSUMED), D = {sum(d.values()):.1f} kg/h (ethanol {d.get('ETOH', 0):.1f} x {LAT['ETOH_bp']:.0f}, water {d.get('H2O', 0):.1f} x {LAT['H2O_373']:.0f} kJ/kg), {q_cond:.2f} kW to cooling water (scripts/duties.py, D-007)")
    out["Q5"] = (q_reb, f"C-101 reboiler: the condenser's {q_cond:.2f} kW plus the sensible heats of the bottoms (370 K) and the distillate (313 K) less the feed (300 K), {q_reb:.2f} kW on LP steam, the feed exchanger's recovery not credited (scripts/duties.py, D-007)")
    return out


def main() -> int:
    res = compute()
    for k, (v, src) in res.items():
        print(f"{k}: {v:8.2f} kW  {src}")
    if "--write" in sys.argv:
        text, doc, S = streams()
        head = []
        for line in text.splitlines():
            if line.startswith("#"):
                head.append(line)
            else:
                break
        for k, (v, src) in res.items():
            S[k]["state"] = {"design": {"duty": {"value": round(v, 3), "provenance": "assumed", "source": src}}}
        body = yaml.safe_dump(doc, sort_keys=False, width=200, default_flow_style=None, allow_unicode=True)
        FS.write_text("\n".join(head) + "\n" + body, encoding="utf-8")
        print("written", FS)
    return 0


if __name__ == "__main__":
    sys.exit(main())
