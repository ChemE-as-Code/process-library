"""What core cannot calculate in the HPPO propylene oxide plant (DESIGN.md D-008).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
H2O2 feed, the fresh propylene, the methanol make-up and the extraction water (design
specifications), the epoxidation reactor R101 and the peroxide decomposer R301 (conversion
steps), the component separators C101, D102, C102, V301 and C301 and the two recycles (tears S4
and S5). It also writes the duties of R101 (Q1) and R301 (Q8), core's conversion-step duties on
the liquid basis. This script reads the propagated streams and gives what core has no model for:

- the temperatures of the reactor feed (S6, adiabatic mixing), of the column products (S11,
  S13, S15, S20, S21: bubble points at the column pressures), of the joined bottoms (S16 to S19,
  adiabatic mixing; R-301 is held at that temperature), of K-101's discharge (S9) and of the
  joined vents (S23, adiabatic mixing);
- the reboiler and condenser duties of the pre-evaporator C-101 (Q2, Q3), the extractive
  distillation C-102 (Q5, Q6) and the methanol column C-301 (Q9, Q10); the propylene condenser
  D-102 (Q4); the coolers E-201, E-301 and E-302 (Q7, Q11, Q12); the compressor K-101 (P1) and
  the pumps (P2), with the nitrogen booster for D-102's dilution nitrogen in P1.

Phase equilibrium: modified UNIFAC (Dortmund) activity coefficients with thermo's vapour
pressures, ideal vapour (thermo 0.6.1; an estimate, DESIGN.md SRC-7, L-2). Hydrogen peroxide
(no UNIFAC groups) and oxygen are left out of the bubble and dew points. Enthalpy basis: each
component as a liquid at 298.15 K. A liquid's enthalpy is its liquid heat capacity integrated
from 298.15 K (thermo's HeatCapacityLiquid); a condensable vapour adds its heat of vaporization
at its temperature (thermo's EnthalpyVaporization). Propylene in a gas, and oxygen and nitrogen
everywhere, take the gas path: the heat of vaporization at 298.15 K (0 for oxygen) and the ideal-gas heat
capacity (HeatCapacityGas). Heats of mixing are left out. Column refluxes are ASSUMED (D-006);
C-101 runs without reflux, as US 7,141,683 B2 allows. The script also prints R101's duty on its
own heat capacities, as a cross-check of core's Q1.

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
CAS = {"C3": "115-07-1", "PO": "75-56-9", "MEOH": "67-56-1", "H2O": "7732-18-5",
       "H2O2": "7722-84-1", "O2": "7782-44-7", "MP": "107-98-2", "PG": "57-55-6",
       "N2": "7727-37-9"}
VOLATILE = ("C3", "PO", "MEOH", "H2O", "MP", "PG")  # with UNIFAC groups; H2O2, O2, N2 left out
GAS = ("O2", "N2")  # always on the gas path

# design choices (DESIGN.md D-006 to D-008), ASSUMED unless a source is named
C101_TOP_KPA, C101_BOT_KPA = 300.0, 320.0  # US 7,141,683 B2: 1.5 to 8 bar
C101_COND_K = 313.15  # partial condenser outlet on cooling water
C102_TOP_KPA, C102_BOT_KPA = 180.0, 200.0
C102_REFLUX = 2.0  # US 7,141,683 B2: reflux 1 to 4
C301_TOP_KPA, C301_BOT_KPA = 200.0, 220.0  # US 7,141,683 B2's example: 2 bar(a)
C301_REFLUX = 2.0  # US 7,141,683 B2's example: reflux ratio 2
K101_EFF = 0.75  # isentropic efficiency of K-101
N2_NETWORK_KPA = 900.0  # asu-1 delivers gaseous nitrogen at 9 bar(a)
PUMP_EFF = 0.65  # pump and motor
DP = {  # pressure rises, kPa
    "S1": 1100.0,  # propylene from pressurised storage (about 1500 kPa(a)) to 2600
    "S2": 2500.0, "S3": 2500.0,
    "S4": 800.0,  # D-102 (1800) to the reactor (2600)
    "S5": 2400.0,  # C-301's top (200) to the reactor (2600)
    "S12": 200.0,
    "S14": 320.0,  # C-102's top to storage
    "S24": 100.0,
}


def load():
    flowsheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    reactions = yaml.safe_load((ROOT / "process/reactions.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in materials["components"]}
    return flowsheet, comps, reactions


def kmol(stream: dict, comps: dict) -> dict[str, float]:
    """Component flows in kmol/h of a propagated stream (flow in kg/h)."""
    st = stream["state"]["design"]
    comp = st["composition"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    flow = st["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        total = flow / sum(v * comps[c]["molar_mass"] for c, v in x.items())
        return {c: total * v for c, v in x.items()}
    return {c: flow * v / comps[c]["molar_mass"] for c, v in x.items()}


_CHEM: dict = {}


def chem(c: str):
    if c not in _CHEM:
        from thermo import Chemical

        _CHEM[c] = Chemical(CAS[c])
    return _CHEM[c]


def h_comp(c: str, t: float, vapour: bool) -> float:
    """kJ/kmol above the liquid at 298.15 K."""
    ch = chem(c)
    if c in GAS:
        return ch.HeatCapacityGas.T_dependent_property_integral(T0, t)
    if c == "C3" and vapour:
        return ch.EnthalpyVaporization(T0) + ch.HeatCapacityGas.T_dependent_property_integral(T0, t)
    h = ch.HeatCapacityLiquid.T_dependent_property_integral(T0, t)
    if vapour:
        h += ch.EnthalpyVaporization(t)
    return h


def h_liq(n: dict[str, float], t: float) -> float:
    """kW: a liquid stream (its oxygen as a gas)."""
    return sum(v * h_comp(c, t, False) for c, v in n.items()) / 3600.0


def h_vap(n: dict[str, float], t: float) -> float:
    """kW: a vapour stream."""
    return sum(v * h_comp(c, t, True) for c, v in n.items()) / 3600.0


def gammas(ids: list[str], xs: list[float], t: float) -> list[float]:
    from thermo.unifac import DOUFIP2016, DOUFSG, UNIFAC

    ge = UNIFAC.from_subgroups(T=t, xs=xs, chemgroups=[chem(c).UNIFAC_Dortmund_groups for c in ids],
                               version=1, interaction_data=DOUFIP2016, subgroups=DOUFSG)
    return ge.gammas()


def psat(c: str, t: float) -> float:
    return chem(c).VaporPressure(t)


def bubble(n: dict[str, float], p_kpa: float) -> float:
    """Bubble point (K) of a liquid: modified UNIFAC (Dortmund), ideal vapour (SRC-7)."""
    from scipy.optimize import brentq

    ids = [c for c in VOLATILE if n.get(c, 0) > 0]
    total = sum(n[c] for c in ids)
    xs = [n[c] / total for c in ids]

    def f(t: float) -> float:
        g = gammas(ids, xs, t)
        return sum(x * gi * psat(c, t) for x, gi, c in zip(xs, g, ids)) / (p_kpa * 1000.0) - 1.0

    return brentq(f, 200.0, 520.0)


def dew(n: dict[str, float], p_kpa: float) -> float:
    """Dew point (K) of a vapour: the liquid in equilibrium iterated with its own activity
    coefficients (SRC-7)."""
    from scipy.optimize import brentq

    ids = [c for c in VOLATILE if n.get(c, 0) > 0]
    total = sum(n[c] for c in ids)
    ys = [n[c] / total for c in ids]
    p = p_kpa * 1000.0
    xs = list(ys)

    def f(t: float) -> float:
        nonlocal xs
        for _ in range(50):
            g = gammas(ids, xs, t)
            raw = [y * p / (gi * psat(c, t)) for y, gi, c in zip(ys, g, ids)]
            s = sum(raw)
            new = [r / s for r in raw]
            if max(abs(a - b) for a, b in zip(new, xs)) < 1e-9:
                break
            xs = new
        return s - 1.0

    return brentq(f, 200.0, 520.0)


def mix_t(parts: list[tuple[dict[str, float], float]], n_out: dict[str, float]) -> float:
    from scipy.optimize import brentq

    h_in = sum(h_liq(n, t) for n, t in parts)
    return brentq(lambda t: h_liq(n_out, t) - h_in, 250.0, 450.0)


def rho(n: dict[str, float], comps: dict, t: float) -> float:
    """Liquid density, kg/m3: thermo's VolumeLiquid at t and 2 MPa, volumes additive (ASSUMED)."""
    kg = vol = 0.0
    for c, v in n.items():
        if c in GAS:
            continue
        kg += v * comps[c]["molar_mass"]
        vol += v * 1000.0 * chem(c).VolumeLiquid(t, 2.0e6)  # m3/mol -> m3/kmol
    return kg / vol


def main() -> None:
    fs, comps, reactions = load()
    streams = {s["id"]: s for s in fs["streams"] if s.get("kind") != "energy"}
    n = {sid: kmol(s, comps) for sid, s in streams.items()}
    temp = {sid: s["state"]["design"]["temperature"]["value"] for sid, s in streams.items()}
    mass = {sid: s["state"]["design"]["flow"]["value"] for sid, s in streams.items()}
    out: dict[str, dict] = {}

    # bubble points of the column products
    t11 = bubble(n["S11"], C101_BOT_KPA)
    t13 = bubble(n["S13"], C102_TOP_KPA)
    t15 = bubble(n["S15"], C102_BOT_KPA)
    t20 = bubble(n["S20"], C301_TOP_KPA)
    t21 = bubble(n["S21"], C301_BOT_KPA)
    # M101: the feeds and recycles mixed adiabatically; M301: the two bottoms
    t6 = mix_t([(n[s], temp[s]) for s in ("S1", "S2", "S3", "S4", "S5")], n["S6"])
    t16 = mix_t([(n["S11"], t11), (n["S15"], t15)], n["S16"])
    for sid, t in (("S6", t6), ("S11", t11), ("S13", t13), ("S15", t15), ("S16", t16), ("S17", t16),
                   ("S18", t16), ("S19", t16), ("S20", t20), ("S21", t21)):
        out[sid] = {"temperature": round(t, 2)}

    # C-101 without reflux: the top vapour (C3 gas and crude PO together) at its dew point,
    # partially condensed to S8 (gas) and S10 (liquid) at C101_COND_K
    n_top = {c: n["S8"].get(c, 0.0) + n["S10"].get(c, 0.0) for c in set(n["S8"]) | set(n["S10"])}
    t_top = dew(n_top, C101_TOP_KPA)
    q3 = h_vap(n_top, t_top) - h_vap(n["S8"], C101_COND_K) - h_liq(n["S10"], C101_COND_K)
    q2 = h_vap(n_top, t_top) + h_liq(n["S11"], t11) - h_liq(n["S7"], temp["S7"])

    # K-101: ideal-gas compression of S8, one stage, isentropic efficiency K101_EFF
    n8 = n["S8"]
    tot8 = sum(n8.values())
    cp = sum(v * chem(c).HeatCapacityGas(temp["S8"]) for c, v in n8.items()) / tot8  # kJ/(kmol K)
    k = cp / (cp - 8.314462)
    ratio = streams["S9"]["state"]["design"]["pressure"]["value"] / streams["S8"]["state"]["design"]["pressure"]["value"]
    t9 = temp["S8"] * (1.0 + (ratio ** ((k - 1.0) / k) - 1.0) / K101_EFF)
    p1 = h_vap(n8, t9) - h_vap(n8, temp["S8"])
    out["S9"] = {"temperature": round(t9, 2)}
    # nitrogen booster for D-102's dilution nitrogen, from the site network (N2_NETWORK_KPA) to
    # S25's pressure, one ideal-gas stage at the same efficiency, counted in P1 (D-007)
    n25 = n["S25"]["N2"]
    k25 = 1.4
    r25 = streams["S25"]["state"]["design"]["pressure"]["value"] / N2_NETWORK_KPA
    p1 += n25 * chem("N2").HeatCapacityGas(temp["S25"]) * temp["S25"] * (r25 ** ((k25 - 1.0) / k25) - 1.0) / K101_EFF / 3600.0
    # D-102: S9 cooled and the propylene condensed (S4, pumped liquid at its temperature), the
    # vent S22 (with the dilution nitrogen S25) leaving as gas at the same temperature
    q4 = h_vap(n8, t9) + h_vap(n["S25"], temp["S25"]) - h_liq(n["S4"], temp["S4"]) - h_vap(n["S22"], temp["S22"])
    # M102: the two vents (S22, and S18 at t16) mixed adiabatically as gases -> S23
    from scipy.optimize import brentq

    h_vents = h_vap(n["S22"], temp["S22"]) + h_vap(n["S18"], t16)
    t23 = brentq(lambda t: h_vap(n["S23"], t) - h_vents, 250.0, 450.0)
    out["S23"] = {"temperature": round(t23, 2)}

    # C-102: total condenser at reflux C102_REFLUX, reboiler from the column's balance
    q6 = (C102_REFLUX + 1.0) * sum(v * chem(c).EnthalpyVaporization(t13) for c, v in n["S13"].items()) / 3600.0
    q5 = q6 + h_liq(n["S13"], t13) + h_liq(n["S15"], t15) - h_liq(n["S10"], temp["S10"]) - h_liq(n["S12"], temp["S12"])
    q7 = h_liq(n["S13"], t13) - h_liq(n["S14"], temp["S14"])

    # C-301: total condenser at reflux C301_REFLUX, reboiler from the column's balance
    q10 = (C301_REFLUX + 1.0) * sum(v * chem(c).EnthalpyVaporization(t20) for c, v in n["S20"].items()) / 3600.0
    q9 = q10 + h_liq(n["S20"], t20) + h_liq(n["S21"], t21) - h_liq(n["S19"], t16)
    q11 = h_liq(n["S20"], t20) - h_liq(n["S5"], temp["S5"])
    q12 = h_liq(n["S21"], t21) - h_liq(n["S24"], temp["S24"])

    # pumps: feeds and recycles, the refluxes of C-102 and C-301, product and effluent
    def pump(sid: str, t: float, dp: float, factor: float = 1.0) -> float:
        return factor * mass[sid] / 3600.0 / rho(n[sid], comps, t) * dp / PUMP_EFF

    p2 = (sum(pump(s, temp[s], DP[s]) for s in ("S1", "S2", "S3", "S4", "S12", "S24"))
          + pump("S5", temp["S5"], DP["S5"]) + pump("S14", temp["S14"], DP["S14"])
          + pump("S13", t13, 200.0, C102_REFLUX) + pump("S20", t20, 200.0, C301_REFLUX))

    for key, value in (("Q2", q2), ("Q3", q3), ("P1", p1), ("Q4", q4), ("Q5", q5), ("Q6", q6), ("Q7", q7),
                       ("Q9", q9), ("Q10", q10), ("Q11", q11), ("Q12", q12), ("P2", p2)):
        out[key] = {"duty": round(float(value), 1)}

    for key, value in out.items():
        print(key, value)
    product = mass["S14"]
    steam = q2 + q5 + q9
    cooling = q3 + q4 + q6 + q7 + q10 + q11 + q12
    print(f"C-101 top vapour dew point {t_top:.2f} K at {C101_TOP_KPA} kPa(a); K-101 k {k:.3f}, ratio {ratio:.1f}")
    print(f"per kg of product: LP steam {steam / product:.4f} kWh (C-101 {q2 / product:.4f}, C-102 {q5 / product:.4f}, "
          f"C-301 {q9 / product:.4f}), cooling water without the reactors {cooling / product:.4f} kWh, "
          f"power {(p1 + p2) / product:.5f} kWh")

    # cross-check, not a flowsheet value: R101's duty with thermo's temperature-dependent heat
    # capacities instead of materials.yaml's constants at 320 K (core's Q1)
    rx = {r["id"]: r for r in reactions["reactions"]}
    h2o2_in = n["S6"]["H2O2"]
    released = sum(r["conversion"]["value"] * h2o2_in / -r["stoichiometry"]["H2O2"] * -r["heat_of_reaction"]["value"]
                   for r in rx.values()) / 3600.0
    q1_script = released - (h_liq(n["S7"], temp["S7"]) - h_liq(n["S6"], t6))
    q1 = next(s["state"]["design"]["duty"]["value"] for s in fs["streams"] if s["id"] == "Q1")
    print(f"R101 cross-check: heat released {released:.1f} kW, removed {q1_script:.1f} kW here, {q1:.1f} kW core (Q1)")

    # cross-check, not a flowsheet value: the plant's energy closure with this script's duties,
    # core's Q1 and Q8 and the heats of reaction (feeds and products on the same enthalpy basis)
    q8 = next(s["state"]["design"]["duty"]["value"] for s in fs["streams"] if s["id"] == "Q8")
    decomposed = n["S16"].get("H2O2", 0.0) / 2.0 * -rx["DEC"]["heat_of_reaction"]["value"] / 3600.0
    h_feeds = (sum(h_liq(n[s], temp[s]) for s in ("S1", "S2", "S3", "S12"))
               + sum(h_vap(n[s], temp[s]) for s in ("S25", "S26")))
    h_products = h_liq(n["S14"], temp["S14"]) + h_liq(n["S24"], temp["S24"]) + h_vap(n["S23"], t23)
    e_in = q2 + q5 + q9 + p1 + p2 + released + decomposed + h_feeds
    e_out = q1 + q3 + q4 + q6 + q7 + q8 + q10 + q11 + q12 + h_products
    print(f"energy closure: in {e_in:.1f} kW, out {e_out:.1f} kW, difference {(e_in - e_out) / e_in * 100:.2f} %")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
