"""Hand-arithmetic duties of tris-1 (DESIGN.md D-010), written into process/flowsheet.yaml.

Run with `cheme run scripts/duties.py` (prints the arithmetic; `--write` puts the values into the
energy streams as ASSUMED with the arithmetic in their source). The reactor's, the crystalliser's
and the dryer's duties are written by `cheme process propagate --fill` from core's models; this
script covers the paraformaldehyde evaporator E101, the columns C301 and C401, the evaporator E301 with its
concentrate cooler and the dryer's condenser, which core's component separators do not calculate.

The columns are counted at an ASSUMED reflux ratio of 1.5 with no heat recovery: the conservative end. The script also
prints the low end of the steam range (reflux 0.5, a stripping column with a short rectifying section, and 70 % of the
sensible heat recovered in feed-bottoms exchangers), which is not written (D-010).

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
REFLUX = 1.5   # ASSUMED reflux ratio of both columns (conservative end)
REFLUX_LOW = 0.5   # ASSUMED low end: a stripper with a short rectifying section (D-010)
RECOVERY_LOW = 0.7   # ASSUMED share of the sensible heat recovered at the low end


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


LOW: dict[str, float] = {}


def column(S, feed, dist, btm, tag_c, tag_r, name, lam_pairs):
    d = mass_flows(S[dist])
    b = mass_flows(S[btm])
    f = mass_flows(S[feed])
    lam = sum(d.get(k, 0) * l for k, l in lam_pairs.items())
    q_cond = (1 + REFLUX) * lam / 3600
    h_in = sum(f.values()) * cp_mass(f) * (temp(S[feed]) - 298.15)
    h_b = sum(b.values()) * cp_mass(b) * (temp(S[btm]) - 298.15)
    h_d = sum(d.values()) * cp_mass(d) * (313.15 - 298.15)
    q_reb = q_cond + (h_b + h_d - h_in) / 3600
    LOW[tag_r] = (1 + REFLUX_LOW) * lam / 3600 + (1 - RECOVERY_LOW) * max(0.0, (h_b + h_d - h_in) / 3600)
    parts = ", ".join(f"{k} {d.get(k, 0):.1f} x {l:.0f}" for k, l in lam_pairs.items())
    return {
        tag_c: (q_cond, f"{name} condenser: (1 + R) D lambda with R = {REFLUX} (ASSUMED), D = {sum(d.values()):.1f} kg/h ({parts} kg/h x kJ/kg), {q_cond:.1f} kW to cooling water (scripts/duties.py, D-010)"),
        tag_r: (q_reb, f"{name} reboiler: the condenser's {q_cond:.1f} kW plus the sensible heats of the bottoms and the distillate less the feed, {q_reb:.1f} kW on LP steam, the feed exchanger's recovery not credited (scripts/duties.py, D-010)"),
    }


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
    lam = {"MEOH": LAT["MEOH_bp"], "H2O": LAT["H2O_373"], "CH2O": 740.0, "NM": 620.0}
    out.update(column(S, "S24", "S25", "S26", "Q7", "Q6", "C-301", lam))
    out.update(column(S, "S42", "S43", "S44", "Q14", "Q13", "C-401", {"MEOH": LAT["MEOH_bp"], "H2O": LAT["H2O_373"]}))
    # E-301: the C-301 bottoms enter at their bubble point (S26, about 370 K); the vapour (S58) condensed at 313 K;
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
    LOW["Q15"] = q_ev
    return out


def main() -> int:
    res = compute()
    for k, (v, src) in res.items():
        print(f"{k}: {v:8.2f} kW  {src}")
    _, _, S = streams()
    rate = S["S40"]["state"]["design"]["flow"]["value"]
    steam_keys = ["Q1", "Q6", "Q13", "Q15"]
    fixed = sum(S[k]["state"]["design"]["duty"]["value"] for k in ("Q9", "Q11"))  # dissolver and dryer, from the models
    high = sum(res[k][0] for k in steam_keys) + fixed
    low = res["Q1"][0] + LOW["Q6"] + LOW["Q13"] + LOW["Q15"] + fixed
    print(f"LP steam per kg of tris: {high / rate:.2f} kWh/kg at reflux {REFLUX} without heat recovery (written, the conservative end); "
          f"{low / rate:.2f} kWh/kg at reflux {REFLUX_LOW} with {RECOVERY_LOW:.0%} of the columns' sensible heat recovered (the low end, not written)")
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
