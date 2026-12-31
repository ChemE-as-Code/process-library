"""Heat balance, electricity and mass balances of the arc furnace shop (DESIGN.md D-005 to D-011).

`cheme process propagate --fill` solves the material balance of process/flowsheet.yaml. This script
reads the streams it wrote and gives what core has no model for (L-1):

- the arc furnace's electricity P1 (D-006): the heat in the raw steel and the slag at the tapping
  temperature, plus the wall losses and the off-gas heat of a published furnace balance, less the heat
  of every reaction in the furnace. It is a result, not fitted to a published consumption;
- the electricity of the ladle furnace, the dedusting fans and the auxiliaries, P2 to P4 (D-010);
- checks: the total, iron and carbon balances of the shop, the direct CO2 by carbon source, and the
  slag, dust and gas against the published ranges (D-005 to D-012).

Energy basis: enthalpies with formation at 298.15 K from the NASA Glenn polynomials (McBride, Gordon
and Reno 1993) that Cantera ships. MnO and ZnO are not among them: their standard enthalpies of
formation are those of the open-source package `chemicals` 1.5.x (its CRC table); MnO's and Mn's
sensible heat is taken as FeO's and iron's per kmol (ASSUMED, small). Slag oxides that the data keep
solid at the tapping temperature are counted without heat of fusion (L-1).

Run: cheme run scripts/balance.py (prints the tables; writes the balance-output JSON of the library's
ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import os
from pathlib import Path

import cantera as ct
import yaml

ROOT = Path(__file__).resolve().parent.parent
T0 = 298.15
VM = 22.414  # Nm3/kmol, ideal gas at 273.15 K and 101.325 kPa

# design inputs (DESIGN.md), with their sources; kWh per t of liquid steel
Q_WALL = 100.0  # D-006: furnace losses (Iron and Steel BREF, section 8.2.2.4, p. 445)
Q_GAS = 140.0  # D-006: sensible heat of the off-gas (the same place)
EL_LF = 40.0  # D-010: ladle furnace, ASSUMED
EL_FAN = 24.0  # D-010: midpoint of 20 to 28 kWh/t (Iron and Steel BREF, section 8.3)
EL_AUX = 125.5 / 3.6  # D-010: midpoint of 35 to 216 MJ/t (Iron and Steel BREF Table 7.3)

_SP = {s.name: s for s in ct.Species.list_from_file("nasa_condensed.yaml")}
_GAS = {s.name: s for s in ct.Species.list_from_file("gri30.yaml")}
HF_EXTRA = {"MNO": -385200.0, "ZNO": -350500.0}  # kJ/kmol, chemicals package (CRC)
NAMES = {
    "FE": [("Fe(a)", 1184), ("Fe(c)", 1665), ("Fe(d)", 1809), ("Fe(L)", 6000)],
    "SI": [("Si(cr)", 1690), ("Si(L)", 6000)],
    "FEO": [("FeO(s)", 1650), ("FeO(L)", 5000)],
    "SIO2": [("SiO2(Lqz)", 847), ("SiO2(hqz)", 1696), ("SiO2(L)", 6000)],
    "FE2O3": [("Fe2O3(s)", 2500)], "AL2O3": [("AL2O3(a)", 2327)], "CAO": [("CaO(s)", 3200)],
    "MGO": [("MgO(s)", 3105)], "CACO3": [("CaCO3(caL)", 1200)], "C": [("C(gr)", 5000)],
}
OXIDE_LIKE = {"MNO": "FEO", "ZNO": "FEO", "MN": "FE", "ZN": "FE"}  # sensible heat per kmol


def h(cid: str, t: float) -> float:
    """kJ/kmol with the enthalpy of formation at 298.15 K; water as vapour."""
    if cid in OXIDE_LIKE:
        like = OXIDE_LIKE[cid]
        return HF_EXTRA.get(cid, 0.0) + h(like, t) - h(like, T0)
    if cid in NAMES:
        name = next(n for n, top in NAMES[cid] if t <= top)
        return _SP[name].thermo.h(t) / 1000.0
    return _GAS[cid].thermo.h(t) / 1000.0


def load():
    fs = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    mat = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    mw = {c["id"]: c["molar_mass"] for c in mat["components"]}
    kg = {}
    for s in fs["streams"]:
        if s.get("kind") == "energy":
            continue
        st = s["state"]["design"]
        x = st["composition"]["values"]
        if st["composition"]["basis"] == "mole_fraction":
            m = {c: v * mw[c] for c, v in x.items()}
        else:
            m = dict(x)
        tot = sum(m.values())
        kg[s["id"]] = {c: st["flow"]["value"] * v / tot for c, v in m.items() if v > 0}
    return fs, mw, kg


CARBON = {"C": 12.011, "CO": 28.010, "CO2": 44.009, "CH4": 16.043, "CACO3": 100.086}
IRON = {"FE": 1.0, "FEO": 55.845 / 71.844, "FE2O3": 2 * 55.845 / 159.687}


def carbon(m: dict[str, float]) -> float:
    return sum(m.get(c, 0.0) * 12.011 / w for c, w in CARBON.items())


def iron(m: dict[str, float]) -> float:
    return sum(m.get(c, 0.0) * f for c, f in IRON.items())


FEEDS = ("S1", "S2", "S3", "S4", "S5", "S6", "S7", "S13", "S14", "S15", "S16", "S23", "S27", "S28")
OUTS = ("S21", "S25", "S26", "S29", "S31", "S32")


def main() -> None:
    _, mw, kg = load()
    total = {k: sum(v.values()) for k, v in kg.items()}
    ls = total["S18"] / 1000.0  # t/h liquid steel to the caster
    cs = total["S21"] / 1000.0  # t/h cast crude steel

    def kmol(sid):
        return {c: v / mw[c] for c, v in kg[sid].items()}

    def enth(sid, t):  # kWh per t of liquid steel
        return sum(n * h(c, t) for c, n in kmol(sid).items()) / 3600.0 / ls

    # ------------------------------------------------------------ arc furnace (D-006)
    furnace_in = ("S1", "S2", "S3", "S4", "S5", "S6", "S7", "S22")
    chem = sum(enth(s, T0) for s in furnace_in) - sum(enth(s, T0) for s in ("S10", "S11", "S12"))
    t_tap = 1893.15
    q_steel = enth("S10", t_tap) - enth("S10", T0)
    q_slag = enth("S11", t_tap) - enth("S11", T0)
    arc = q_steel + q_slag + Q_WALL + Q_GAS - chem
    gas = enth("S12", 1673.15) - enth("S12", T0)
    co_heat = kmol("S12")["CO"] * (h("CO", T0) + 0.5 * h("O2", T0) - h("CO2", T0)) / 3600.0 / ls
    print("arc furnace, kWh/t LS: steel %.1f, slag %.1f, walls %.0f, off-gas %.0f; reactions -%.1f; "
          "electricity %.1f" % (q_steel, q_slag, Q_WALL, Q_GAS, chem, arc))
    print("  of the off-gas: furnace gas and fume alone at 1400 C %.1f; CO burnt after the furnace, "
          "not credited, %.1f" % (gas, co_heat))
    duty = {"P1": arc * ls, "P2": EL_LF * ls, "P3": EL_FAN * ls, "P4": EL_AUX * ls}
    el = sum(duty.values())
    print("electricity: %.1f kWh/t LS, %.1f kWh/t cast steel" % (el / ls, el / cs))

    # ------------------------------------------------------------ yields and residues
    def per(sid, comp=None):
        return (kg[sid].get(comp, 0.0) if comp else total[sid]) / ls

    print("scrap %.1f kg/t LS (%.1f kg/t cast), with crops %.1f; metal yield of the furnace %.3f"
          % (per("S1"), total["S1"] / cs, per("S1") + per("S22"),
             total["S10"] / (total["S1"] + total["S22"])))
    print("oxygen %.1f Nm3/t LS" % (kmol("S7")["O2"] * VM / ls))
    for sid, name in (("S11", "furnace slag"), ("S19", "ladle slag"), ("S25", "dust")):
        print("%s %.1f kg/t LS, wt%%: " % (name, per(sid))
              + ", ".join("%s %.1f" % (c, 100 * v / total[sid]) for c, v in kg[sid].items()))
    s11 = kg["S11"]
    print("furnace slag CaO/SiO2 %.2f; dust Zn %.1f %%, Fe %.1f %%"
          % (s11["CAO"] / s11["SIO2"], 100 * kg["S25"]["ZNO"] * 65.38 / 81.379 / total["S25"],
             100 * iron(kg["S25"]) / total["S25"]))
    print("steel wt%: " + ", ".join("%s %.3f" % (c, 100 * v / total["S21"]) for c, v in kg["S21"].items()))
    print("stack %.0f Nm3/t LS" % (sum(kmol("S26").values()) * VM / ls))

    # ------------------------------------------------------------ balances (D-011)
    for name, f in (("total", lambda m: sum(m.values())), ("iron", iron), ("carbon", carbon)):
        a, b = sum(f(kg[s]) for s in FEEDS), sum(f(kg[s]) for s in OUTS)
        print("%s balance: in %.3f, out %.3f kg/t cast steel, residual %.4f %%"
              % (name, a / cs, b / cs, 100 * (b - a) / a))
    co2 = (kg["S26"]["CO2"] + kg["S29"]["CO2"]) / cs
    src = {"scrap (oil, plastics, dissolved)": "S1", "coal": "S3", "electrodes": "S4",
           "burner gas": "S6", "preheater gas": "S27", "alloys": "S13", "furnace lime": "S2",
           "ladle lime": "S14"}
    print("CO2 %.1f kg/t cast steel; carbon in as CO2: " % co2
          + ", ".join("%s %.1f" % (n, carbon(kg[s]) * 44.009 / 12.011 / cs) for n, s in src.items())
          + "; left in the steel -%.1f" % (carbon(kg["S21"]) * 44.009 / 12.011 / cs))

    result = {k: {"duty": round(v, 1)} for k, v in duty.items()}
    for k, v in result.items():
        print(k, v)
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": result}}
        Path(target).write_text(json.dumps(doc, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
