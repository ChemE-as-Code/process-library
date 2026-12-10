"""What core cannot calculate in the trimethylolpropane plant (DESIGN.md D-008).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
feeds (design specifications for the product rate, the reactor's formaldehyde, caustic and water,
the neutralising acid, the wash water and the solvent ratio), the conversion steps of
process/reactions.yaml, the component separators and the three recycles (recovered formalin S5,
evaporator condensate S6, solvent S20). This script reads the streams propagate wrote and gives
what core has no model for (DESIGN.md L-2):

- the outlet temperatures of the adiabatic mixers M101 (S7), M102 (S12), M201 (S20) and M501
  (S37), of the adiabatic reactor R-101 (S9, S10: the check against US 3 183 274 A's 58 C), of
  the neutraliser R103 (S13) and of the extractor C201 (S21, S22);
- every duty and power (kW), the energy streams Q1 to Q19 (no Q6) and P1 to P3: MP steam to
  C-101 and C-301; C-101's overhead condensed in the heaters of E-102 (Q2), C-203 (Q11) and the
  crystalliser (Q18), the heat integration of D-008, and its surplus to cooling water (Q3); LP
  steam to C-202; HP steam to the TMP column C-302; cooling water for every condenser and cooler;
  electricity for the pumps, the vacuum pumps and the formate's solids handling (allowances).

One enthalpy basis, kJ/kmol, liquid at 298.15 K as the reference: each component carries a
reference enthalpy HREF so that the differences between steps hold the heats of reaction of
process/reactions.yaml (n-butanal, formaldehyde, water, caustic, formic acid and ethyl acetate at
0; the products from the four reactions: sodium formate from NEUT, methanol from CANN,
trimethylolpropane from TMPR, the heavies from DTMPR). A liquid at a constant heat capacity
(process/materials.yaml); a vapour from the liquid through a constant heat of vaporization
(below), its heat capacity taken as the liquid's (ASSUMED, the vapours are condensed within a few
tens of kelvin). Heats of mixing and solution (caustic, formaldehyde, ethyl acetate in water) and
the heat of crystallisation of the formate are left out (L-2).

Run: cheme run scripts/balance.py (prints the table; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import os
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
T0 = 298.15

# reference enthalpies, kJ/kmol, from the heats of reaction of process/reactions.yaml (J/mol =
# kJ/kmol): NEUT -55 800 gives NAFO; CANN 0 gives MEOH = -NAFO; TMPR -171 500 gives
# TMP = -171 500 - NAFO; DTMPR -343 000 gives DTMP = -343 000 - 2 NAFO - H2O (0)
H_NEUT, H_CANN, H_TMPR, H_DTMPR = -55800.0, 0.0, -171500.0, -343000.0
HREF = {"NBAL": 0.0, "HCHO": 0.0, "H2O": 0.0, "NAOH": 0.0, "HCOOH": 0.0, "ETAC": 0.0}
HREF["NAFO"] = H_NEUT
HREF["MEOH"] = H_CANN - HREF["NAFO"]
HREF["TMP"] = H_TMPR - HREF["NAFO"]
HREF["DTMP"] = H_DTMPR - 2 * HREF["NAFO"] - HREF["H2O"]
# heats of vaporization, kJ/kmol, single values of thermo 0.6.1 (DESIGN.md SRC-9): water 40 651
# (HEOS fit at its normal boiling point), methanol 35 281 (HEOS), ethyl acetate 32 228, formic acid
# 22 074, n-butanal 31 056 and formaldehyde 23 065 (DIPPR Perry 8E at their normal boiling points;
# formaldehyde's release from its hydrates in water is not in it, L-2); trimethylolpropane 87 466
# at 433 K (Morgan-Kobayashi, an estimate, ASSUMED); the heavies taken as TMP's (ASSUMED, 0.03 %
# of the distillate). Sodium hydroxide and sodium formate do not evaporate.
HVAP = {"H2O": 40651.0, "MEOH": 35281.0, "ETAC": 32228.0, "HCOOH": 22074.0, "NBAL": 31056.0,
        "HCHO": 23065.0, "TMP": 87466.0, "DTMP": 87466.0}

# design choices (DESIGN.md D-005 to D-009), ASSUMED unless stated
# C-101, C-202 and C-203 are strippers fed on their top tray (no reflux): their overheads carry
# nothing the bottoms must be kept from but the water and solvent they are meant to take
REFLUX = {"C101": 0.0, "C202": 0.0, "C203": 0.0, "C301": 0.5, "C302": 0.5}
TOP_K = {"C101": 398.15, "C202": 345.15, "C203": 345.15, "C301": 333.15,
         "C302": 415.15}
E102_VAPOUR_K = 373.15  # the evaporator's vapour at atmospheric pressure (water)
E401_VAPOUR_K = 373.15  # the crystalliser's vapour (water)
SRC1_OUTLET_K = 331.15  # US 3 183 274 A, example 1: 58 C at the adiabatic reactor's outlet
PUMPS_KW = 60.0  # about 300 m3/h of liquor, formalin and solvent lifted by about 400 kPa at 0.60 x 0.95
VACUUM_KW = 40.0  # C-301 (20 kPa(a)) 15 kW and C-302 (0.4 kPa(a), with a booster) 25 kW
SOLIDS_KW = 40.0  # the formate centrifuge, the dryer's fan and the conveyors

# step, inlets, outlets, energy in, energy out (the pumps', vacuum pumps' and solids handling's
# power P1 to P3 is neglected in the streams)
CLOSURE = (
    ("M101", ("S1", "S2", "S3", "S4", "S5", "S6"), ("S7",), (), ()),
    ("E101", ("S7",), ("S8",), (), ("Q5",)),
    ("R101", ("S8",), ("S9",), (), ()),
    ("R102", ("S9",), ("S10",), (), ()),
    ("M102", ("S10", "S11"), ("S12",), (), ()),
    ("R103", ("S12",), ("S13",), (), ()),
    ("C101", ("S13",), ("S14", "S15"), ("Q1",), ("Q2", "Q11", "Q18", "Q3")),
    ("C102", ("S14",), ("S16", "S5"), (), ("Q7",)),
    ("E102", ("S15",), ("S6", "S17"), ("Q2",), ("Q4",)),
    ("E201", ("S17",), ("S18",), (), ("Q8",)),
    ("M201", ("S23", "S26", "S28"), ("S20",), (), ()),
    ("C201", ("S18", "S19", "S20"), ("S21", "S22"), (), ()),
    ("C202", ("S21",), ("S23", "S24", "S25"), ("Q9",), ("Q10",)),
    ("C203", ("S22", "S24"), ("S26", "S27"), ("Q11",), ("Q12",)),
    ("C301", ("S25",), ("S29", "S30"), ("Q13",), ("Q14",)),
    ("C302", ("S30",), ("S31", "S33"), ("Q15",), ("Q16",)),
    ("E301", ("S31",), ("S32",), (), ("Q17",)),
    ("E401", ("S27",), ("S34", "S35", "S36"), ("Q18",), ("Q19",)),
    ("M501", ("S29", "S34", "S36"), ("S37",), (), ()),
)


def load():
    flowsheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in materials["components"]}
    streams = {s["id"]: s for s in flowsheet["streams"] if s.get("kind") != "energy"}
    return flowsheet, comps, streams


def kmol(stream, comps):
    """Component flows, kmol/h, of a stream as propagate wrote it."""
    st = stream["state"]["design"]
    flow = st["flow"]["value"]
    comp = st["composition"]
    x = comp["values"]
    if comp["basis"] == "mole_fraction":
        mw = sum(x[c] * comps[c]["molar_mass"] for c in x)
        return {c: flow / mw * x[c] for c in x if x[c] > 0}
    return {c: flow * x[c] / comps[c]["molar_mass"] for c in x if x[c] > 0}


def enthalpy(flows, t, comps, vapour=False):
    """kW of these flows (kmol/h) at t, liquid, or vapour (every volatile component vaporised)."""
    total = 0.0
    for c, n in flows.items():
        h = HREF[c] + comps[c]["liquid_heat_capacity"] * (t - T0)
        if vapour:
            h += HVAP[c]
        total += n * h
    return total / 3600.0


def state(stream, key, default=None):
    value = stream["state"]["design"].get(key)
    return value["value"] if value else default


def solve_t(target_kw, h_of_t, lo=250.0, hi=700.0):
    """The temperature at which h_of_t (kW, rising with t) reaches target_kw."""
    for _ in range(200):
        mid = (lo + hi) / 2
        if h_of_t(mid) > target_kw:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def main() -> None:
    _, comps, streams = load()
    temps: dict[str, float] = {}
    out: dict[str, dict] = {}

    def t_of(sid):
        return temps.get(sid, state(streams[sid], "temperature"))

    def n(sid):
        return kmol(streams[sid], comps)

    def h(sid, t=None):
        return enthalpy(n(sid), t if t is not None else t_of(sid), comps)

    def adiabatic(in_sids, out_sids):
        """The outlets of an adiabatic step at one temperature: enthalpy in = enthalpy out."""
        t = solve_t(sum(h(s) for s in in_sids), lambda x: sum(h(s, x) for s in out_sids))
        for s in out_sids:
            temps[s] = t
        return t

    def scaled(sid, factor):
        return {c: v * factor for c, v in n(sid).items()}

    def condenser(top_sids, reflux, t_top, decanted=()):
        """kW: the overhead products boiled up at (R + 1), the decanted water condensed once, all
        condensed at t_top and the products cooled from t_top to their own temperatures."""
        vap: dict[str, float] = {}
        for s in top_sids:
            for c, v in scaled(s, reflux + 1).items():
                vap[c] = vap.get(c, 0.0) + v
        for s in decanted:
            for c, v in n(s).items():
                vap[c] = vap.get(c, 0.0) + v
        q = enthalpy(vap, t_top, comps, vapour=True) - enthalpy(vap, t_top, comps)
        for s in (*top_sids, *decanted):
            q += h(s, t_top) - h(s)
        return q

    def column(step, feeds, products, q_cond):
        """The reboiler duty that closes the column's balance with its condenser."""
        return q_cond + sum(h(s) for s in products) - sum(h(s) for s in feeds)

    # --- reaction: mixer, cooler, adiabatic reactor (R101 and R102 are R-101), acid, neutraliser
    adiabatic(("S1", "S2", "S3", "S4", "S5", "S6"), ("S7",))
    out["Q5"] = {"duty": round(h("S7") - h("S8"), 1)}
    t_r101 = adiabatic(("S8",), ("S9",))
    adiabatic(("S9",), ("S10",))
    adiabatic(("S10", "S11"), ("S12",))
    adiabatic(("S12",), ("S13",))

    # --- formaldehyde stripper C-101: overhead S14 (dilute formalin) condensed at 398 K under
    # 300 kPa(a); its condensing heat boils E-102 (Q2), C-203 (Q11) and the crystalliser (Q18),
    # the rest goes to cooling water (Q3). Their duties are computed below, from their balances.
    q_c101 = condenser(("S14",), REFLUX["C101"], TOP_K["C101"])
    out["Q1"] = {"duty": round(column("C101", ("S13",), ("S14", "S15"), q_c101), 1)}
    # E-102: the evaporator's vapour S6 condensed and cooled to 313 K by cooling water (Q4)
    q4 = (enthalpy(n("S6"), E102_VAPOUR_K, comps, vapour=True) - h("S6"))
    out["Q4"] = {"duty": round(q4, 1)}
    q2 = q4 + h("S6") + h("S17") - h("S15")
    out["Q2"] = {"duty": round(q2, 1)}

    # --- methanol column C-102 (150 kPa(a)): fed with C-101's hot condensate, no reboiler; the
    # condenser takes what the feed brings above the products (its boil-up, about reflux 3)
    q_c102 = h("S14") - h("S16") - h("S5")
    out["Q7"] = {"duty": round(q_c102, 1)}
    # --- extraction: cooler, solvent mixer, adiabatic extractor
    out["Q8"] = {"duty": round(h("S17") - h("S18"), 1)}
    adiabatic(("S23", "S26", "S28"), ("S20",))
    adiabatic(("S18", "S19", "S20"), ("S21", "S22"))

    # --- solvent stripper C-202: the solvent S23 refluxed, the water S24 condensed once and decanted
    q_c202 = condenser(("S23",), REFLUX["C202"], TOP_K["C202"], decanted=("S24",))
    out["Q10"] = {"duty": round(q_c202, 1)}
    out["Q9"] = {"duty": round(column("C202", ("S21",), ("S23", "S24", "S25"), q_c202), 1)}
    # --- raffinate stripper C-203, heated by C-101's overhead (Q11)
    q_c203 = condenser(("S26",), REFLUX["C203"], TOP_K["C203"])
    out["Q12"] = {"duty": round(q_c203, 1)}
    q11 = column("C203", ("S22", "S24"), ("S26", "S27"), q_c203)
    out["Q11"] = {"duty": round(q11, 1)}

    # --- refining: dewatering column C-301 (20 kPa(a)), TMP column C-302 (0.4 kPa(a)), cooler
    q_c301 = condenser(("S29",), REFLUX["C301"], TOP_K["C301"])
    out["Q14"] = {"duty": round(q_c301, 1)}
    out["Q13"] = {"duty": round(column("C301", ("S25",), ("S29", "S30"), q_c301), 1)}
    q_c302 = condenser(("S31",), REFLUX["C302"], TOP_K["C302"])
    out["Q16"] = {"duty": round(q_c302, 1)}
    out["Q15"] = {"duty": round(column("C302", ("S30",), ("S31", "S33"), q_c302), 1)}
    out["Q17"] = {"duty": round(h("S31") - h("S32"), 1)}

    # --- formate: the crystalliser's vapour S34 condensed and cooled to 313 K, the crystals S35
    # dried and cooled; C-101's overhead heats it (Q18; the heat of crystallisation left out, L-2)
    q19 = enthalpy(n("S34"), E401_VAPOUR_K, comps, vapour=True) - h("S34")
    out["Q19"] = {"duty": round(q19, 1)}
    q18 = q19 + h("S34") + h("S35") + h("S36") - h("S27")
    out["Q18"] = {"duty": round(q18, 1)}
    if q2 + q11 + q18 > q_c101:
        raise SystemExit("E-102, C-203 and the crystalliser need more than C-101's overhead gives (D-008)")
    out["Q3"] = {"duty": round(q_c101 - q2 - q11 - q18, 1)}

    # --- collection
    adiabatic(("S29", "S34", "S36"), ("S37",))

    out["P1"] = {"duty": PUMPS_KW}
    out["P2"] = {"duty": VACUUM_KW}
    out["P3"] = {"duty": SOLIDS_KW}
    for sid, t in temps.items():
        out[sid] = {"temperature": round(t, 2)}

    print(f"R-101 outlet {t_r101:.2f} K (US 3 183 274 A: {SRC1_OUTLET_K} K), "
          f"rise {t_r101 - t_of('S8'):.1f} K; C-101 condenser {q_c101:.1f} kW: E-102 {q2:.1f}, "
          f"C-203 {q11:.1f}, crystalliser {q18:.1f} kW")
    for step, ins, outs, q_in, q_out in CLOSURE:
        gap = (sum(h(s) for s in ins) + sum(out[q]["duty"] for q in q_in)
               - sum(h(s) for s in outs) - sum(out[q]["duty"] for q in q_out))
        print(f"closure {step}: {gap:.1f} kW")
        if abs(gap) > 1.0:
            raise SystemExit(f"{step}: energy balance open by {gap:.1f} kW (D-008)")
    for k in sorted(out, key=lambda s: (s[0], int(s[1:]))):
        print(k, out[k])
    for k, v in out.items():
        if "duty" in v and v["duty"] < 0:
            raise SystemExit(f"{k}: negative duty {v['duty']} kW: the energy stream's direction is wrong")
    product = streams["S32"]["state"]["design"]["flow"]["value"]
    groups = {"MP steam": ("Q1", "Q13"), "LP steam": ("Q9",), "HP steam": ("Q15",),
              "cooling water": ("Q3", "Q4", "Q5", "Q7", "Q8", "Q10", "Q12", "Q14", "Q16", "Q17", "Q19"),
              "electricity": ("P1", "P2", "P3")}
    for name, ids in groups.items():
        kw = sum(out[i]["duty"] for i in ids)
        print(f"{name}: {kw:.1f} kW, {kw / product:.4f} kWh/kg TMP")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
