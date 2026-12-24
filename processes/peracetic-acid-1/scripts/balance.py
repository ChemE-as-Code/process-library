"""Mass, equilibrium, ageing-time and heat balance of peracetic-acid-1 (DESIGN.md D-002 to D-009).

What core cannot do for this plant, and this script does. The process is a liquid mixture of peracetic
acid, hydrogen peroxide, acetic acid, sulfuric acid and water: no property package of the toolchain
covers it (a reactive peroxide solution with an electrolyte), so nothing is simulated in DWSIM.

- the feeds from the recipe of US 9,573,893 B2 Example 8, restated on the library's 50 wt%
  hydrogen peroxide and 98.5 wt% sulfuric acid (D-003);
- the reaction extent in each vessel: the ageing tanks leave at 97 % of the peracetic acid the
  patent analysed at equilibrium, the product tank brings it to 99 %, and what is still to form
  after dispatch is reported, not booked (D-002, D-005);
- an independent check: the equilibrium composition the same recipe gives with a published
  equilibrium constant (Dul'neva and Moskvin 2005), and the constant the analysis implies (D-004);
- the ageing time and tank volume from the patent's measured approach to equilibrium (D-005);
- the oxygen lost by decomposition in both vessels, from the patent's storage test (D-006);
- the cooling duty of each vessel and the powers (D-007, D-008), and the heat figures DESIGN.md
  D-009 quotes. They are heat balances: this script draws no conclusion on thermal stability.

Run: cheme run scripts/balance.py (prints the tables; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import math
import os
from pathlib import Path

from chemicals.reaction import Hfl
from scipy.optimize import brentq

# ---- molar masses, kg/kmol (IUPAC 2021 abridged standard atomic weights) -----------------------
A = {"C": 12.011, "H": 1.008, "O": 15.999, "S": 32.06, "N": 14.007, "P": 30.974}
ATOMS = {
    "HAC": {"C": 2, "H": 4, "O": 2},
    "H2O2": {"H": 2, "O": 2},
    "PAA": {"C": 2, "H": 4, "O": 3},
    "H2O": {"H": 2, "O": 1},
    "H2SO4": {"H": 2, "S": 1, "O": 4},
    "HEDP": {"C": 2, "H": 8, "O": 7, "P": 2},
    "DPA": {"C": 7, "H": 5, "N": 1, "O": 4},
    "O2": {"O": 2},
}
MW = {c: sum(A[e] * n for e, n in f.items()) for c, f in ATOMS.items()}

# ---- design basis (DESIGN.md D-002) ------------------------------------------------------------
PRODUCT = 625.0  # kg/h of solution: 5 kt/a in 8000 h (ASSUMED)
W_PAA_EQ = 0.145  # mass fraction of peracetic acid at equilibrium (US 9,573,893 B2 Example 8: 14.5 wt% analysed)
# Design target at dispatch (ASSUMED, D-002): at least 14.3 wt% peracetic acid, set by the maintainer.
# The other limits are the standard certified limits of 40 CFR 158.350(b)(2) for the nominal
# contents: 5 % of the nominal at 1 to 20 wt%, 3 % above 20 wt%.
W_PAA_TARGET = 0.143
LIMITS = {"PAA": (W_PAA_TARGET, 0.15 * 1.05), "H2O2": (0.22 * 0.97, 0.22 * 1.03)}
W_H2O2_ANALYSED = 0.214  # the same example's hydrogen peroxide, for the comparison only

# ---- recipe, g (US 9,573,893 B2 Example 8, the sulfuric acid comparative example) ----------------
R_H2O2_SOL, W_H2O2_SOL = 1141.0, 0.494
R_HAC = 567.6
R_WATER = 269.9
R_ACID, W_ACID = 19.8, 0.98
R_HEDP = 1.6
R_DPA = 0.24
# the library's feeds (D-003)
W_HP = 0.50  # hydrogen-peroxide-1
W_SA = 0.985  # sulfuric-acid-1

# ---- equilibrium and ageing (D-004, D-005) ------------------------------------------------------
T_AGE = 293.15  # K: the patent's equilibration temperature (Examples 1 to 5)
K_LIT = {293.15: 2.10, 313.15: 1.46, 333.15: 1.07}  # Dul'neva and Moskvin 2005 (abstract)
DH_RXN = -13.7  # kJ/mol peracetic acid formed, the same abstract
T88 = 18.0  # h to 88 % of the equilibrium peracetic acid, 1.0 wt% H2SO4, 20 C (Example 1)
T88_CORR = 1.3  # the patent says its extrapolation underestimates the time by about this factor
N_TANKS = 4  # ageing tanks in series (ASSUMED)
APPROACH = 0.97  # of the equilibrium peracetic acid at the last tank's outlet (ASSUMED)
FILL = 0.85  # liquid share of a tank's volume (ASSUMED)
RHO = 1148.0  # kg/m3 at 20 C (Lab Alley, Peracetic Acid 15 % specification sheet)
T_STORE = 24.0  # h, mean residence time in the stirred product tank T-201 (ASSUMED)

# ---- decomposition (D-006): Example 8's active oxygen in storage at room temperature ------------
# analysed in week 1 and in week 86, so 85 weeks apart
AO_START, AO_END, AO_WEEKS = 0.132, 0.122, 85.0

# ---- heat (D-007) ----------------------------------------------------------------------------------
T_FEED = 298.15  # K (ASSUMED)
CP = {"H2O": 4.18, "H2O2": 2.6, "HAC": 2.05, "PAA": 2.0, "H2SO4": 1.4, "HEDP": 1.5, "DPA": 1.5}  # kJ/(kg K), ASSUMED round values
DHF_HSO4 = -886.9  # kJ/mol, HSO4-(aq) (CODATA Key Values 1989)
DHF_H2O = -285.830  # kJ/mol, H2O(l) (CODATA Key Values 1989)

# ---- power (D-008), all ASSUMED -------------------------------------------------------------------
DP_DOSE, DP_TRANSFER, PUMP_EFF = 400.0, 300.0, 0.30  # kPa, kPa, small pumps
AGITATION = 0.05  # kW per m3 of liquid


def recipe() -> dict[str, float]:
    """The example's charge by component, g."""
    return {
        "H2O2": R_H2O2_SOL * W_H2O2_SOL,
        "HAC": R_HAC,
        "H2O": R_H2O2_SOL * (1 - W_H2O2_SOL) + R_WATER + R_ACID * (1 - W_ACID),
        "H2SO4": R_ACID * W_ACID,
        "HEDP": R_HEDP,
        "DPA": R_DPA,
    }


def elements(mass: dict[str, float]) -> dict[str, float]:
    out = dict.fromkeys(A, 0.0)
    for c, m in mass.items():
        for e, n in ATOMS[c].items():
            out[e] += m / MW[c] * n * A[e]
    return out


def fractions(mass: dict[str, float]) -> dict[str, float]:
    tot = sum(mass.values())
    return {c: m / tot for c, m in mass.items() if m > 0}


def add(*streams: dict[str, float]) -> dict[str, float]:
    out: dict[str, float] = {}
    for s in streams:
        for c, m in s.items():
            out[c] = out.get(c, 0.0) + m
    return out


def react(mass: dict[str, float], x: float, loss: float) -> dict[str, float]:
    """x kmol of peracetic acid formed, loss kmol of hydrogen peroxide decomposed (to O2)."""
    out = dict(mass)
    out["HAC"] -= x * MW["HAC"]
    out["H2O2"] -= (x + loss) * MW["H2O2"]
    out["H2O"] += (x + loss) * MW["H2O"]
    out["PAA"] = out.get("PAA", 0.0) + x * MW["PAA"]
    out["O2"] = loss * MW["O2"] / 2
    return out


def quotient(mass: dict[str, float]) -> float:
    """[PAA][H2O] / ([HAC][H2O2]); equimolar, so moles, mole fractions and concentrations agree."""
    n = {c: mass[c] / MW[c] for c in ("PAA", "H2O", "HAC", "H2O2")}
    return n["PAA"] * n["H2O"] / (n["HAC"] * n["H2O2"])


def equilibrium(mass: dict[str, float], k: float) -> dict[str, float]:
    hi = min(mass["HAC"] / MW["HAC"], mass["H2O2"] / MW["H2O2"])
    x = brentq(lambda v: quotient(react(mass, v, 0.0)) - k, 1e-9 * hi, (1 - 1e-9) * hi)
    return react(mass, x, 0.0)


def main() -> None:
    # ---- mass balance per hour ------------------------------------------------------------------
    rec = recipe()
    k_obs = math.log(1 / (1 - 0.88)) / (T88 * T88_CORR)  # 1/h, pseudo-first-order approach
    tau_tank = ((1 - APPROACH) ** (-1 / N_TANKS) - 1) / k_obs  # h per tank, stirred tanks in series
    tau = N_TANKS * tau_tank
    # T-201 is stirred and fed continuously, so its approach is that of one more tank in series
    approach_store = 1 - (1 - APPROACH) / (1 + k_obs * T_STORE)
    ao_rate = (AO_START - AO_END) / (AO_WEEKS * 168.0)  # kg active oxygen per kg solution and h
    # product = charge less the oxygen vented; 1 mol active O gives 1/2 mol O2, the same mass
    o2_age, o2_store = ao_rate * tau * PRODUCT, ao_rate * T_STORE * PRODUCT  # kg/h
    charge = PRODUCT + o2_age + o2_store
    feed = {c: m * charge / sum(rec.values()) for c, m in rec.items()}
    x_eq = W_PAA_EQ * charge / MW["PAA"]  # kmol/h of peracetic acid at the analysed equilibrium
    x_age, x_store = APPROACH * x_eq, (approach_store - APPROACH) * x_eq  # formed in R-101 to R-104, in T-201
    x_left = (1 - approach_store) * x_eq  # still to form after dispatch
    loss_age, loss_store = 2 * o2_age / MW["O2"], 2 * o2_store / MW["O2"]  # kmol/h of H2O2 decomposed

    def degas(mass: dict[str, float]) -> tuple[dict[str, float], dict[str, float]]:
        return {c: m for c, m in mass.items() if c != "O2"}, {"O2": mass["O2"]}

    out_age = react(feed, x_age, loss_age)
    aged, vent_age = degas(out_age)
    out_store = react(aged, x_store, loss_store)
    prod, vent_store = degas(out_store)
    vent = add(vent_age, vent_store)

    hp = {"H2O2": feed["H2O2"], "H2O": feed["H2O2"] * (1 - W_HP) / W_HP}
    acid = {"H2SO4": feed["H2SO4"], "H2O": feed["H2SO4"] * (1 - W_SA) / W_SA}
    water = {"H2O": feed["H2O"] - hp["H2O"] - acid["H2O"]}
    hac, hedp, dpa = {"HAC": feed["HAC"]}, {"HEDP": feed["HEDP"]}, {"DPA": feed["DPA"]}
    stab = add(water, hedp, dpa)
    mixed = add(hp, hac, acid, stab)

    # ---- heat, kW (reference: the liquids at the feed temperature) ----------------------------------
    cp_mix, cp_aged, cp_prod = (sum(w * CP[c] for c, w in fractions(m).items()) for m in (feed, aged, prod))
    m_aged = sum(aged.values())
    # H2SO4(l) -> H+(aq) + HSO4-(aq): the first dissociation at infinite dilution, an estimate
    dh_dil = DHF_HSO4 - Hfl("7664-93-9") / 1000.0  # kJ/mol
    dh_dec = DHF_H2O - Hfl("7722-84-1") / 1000.0  # kJ/mol H2O2(l) -> H2O(l) + 1/2 O2
    q_mix = -dh_dil * feed["H2SO4"] / MW["H2SO4"] / 3.6
    q_rxn, q_rxn_store, q_left = (-DH_RXN * x / 3.6 for x in (x_age, x_store, x_left))
    q_dec, q_dec_store = (-dh_dec * n / 3.6 for n in (loss_age, loss_store))
    q_sens = m_aged * cp_aged * (T_FEED - T_AGE) / 3600.0
    volume, volume_store = tau * PRODUCT / RHO, T_STORE * PRODUCT / RHO
    w_dose = sum(sum(s.values()) for s in (hp, hac, acid, stab)) / RHO * DP_DOSE / 3600.0 / PUMP_EFF
    w_trans = m_aged / RHO * DP_TRANSFER / 3600.0 / PUMP_EFF
    w_agit, w_agit_store = AGITATION * volume, AGITATION * volume_store
    # all shaft power ends as heat in the liquid: the dosing pumps' in R-101, the transfer pump's in T-201
    q_cool = q_mix + q_rxn + q_dec + q_sens + w_agit + w_dose
    q_cool_store = q_rxn_store + q_dec_store + w_trans + w_agit_store
    t_mixed = T_FEED + (q_mix + w_dose) * 3600.0 / (charge * cp_mix)
    t_pumped = T_AGE + w_trans * 3600.0 / (m_aged * cp_aged)

    # ---- printout --------------------------------------------------------------------------------
    print(f"product {PRODUCT:.1f} kg/h; peracetic acid contained {prod['PAA']:.3f} kg/h ({x_age + x_store:.4f} kmol/h)")
    print("feeds, kg/h (kg per kg solution, kg per kg peracetic acid contained):")
    rows = {"hydrogen peroxide 50 wt%": hp, "acetic acid": hac, "sulfuric acid 98.5 wt%": acid,
            "demineralised water": water, "HEDP": hedp, "dipicolinic acid": dpa, "oxygen vent": vent}
    for name, s in rows.items():
        m = sum(s.values())
        print(f"  {name:26s} {m:10.4f}  {m / PRODUCT:.6f}  {m / prod['PAA']:.5f}")
    for name, s in (("after ageing", aged), ("product", prod), ("at equilibrium", react(feed, x_eq, 0.0))):
        print(f"{name}, wt%: " + ", ".join(f"{c} {100 * w:.3f}" for c, w in fractions(s).items() if w > 0))
    print(f"  hydrogen peroxide at equilibrium against the analysis: {100 * (feed['H2O2'] - x_eq * MW['H2O2']) / charge:.2f} / {100 * W_H2O2_ANALYSED:.1f} wt%")
    print(f"  active oxygen {100 * sum(prod[c] / MW[c] for c in ('PAA', 'H2O2')) * A['O'] / PRODUCT:.2f} wt% (patent, Table 2: 13.1 to 13.2)")
    print("consumed or formed per kg of peracetic acid: "
          f"acetic acid {MW['HAC'] / MW['PAA']:.4f}, H2O2 {MW['H2O2'] / MW['PAA']:.4f}, water formed {MW['H2O'] / MW['PAA']:.4f}")
    for name, s, x, loss in (("R-101 to R-104", feed, x_age, loss_age), ("T-201", aged, x_store, loss_store)):
        print(f"  conversion in {name}: acetic acid {x / (s['HAC'] / MW['HAC']):.6g}, H2O2 decomposed {loss / (s['H2O2'] / MW['H2O2']):.6e}")
    e_in, e_out = elements(feed), elements(add(prod, vent))
    print(f"closure: mass {sum(feed.values()) - sum(prod.values()) - sum(vent.values()):+.1e} kg/h; "
          + ", ".join(f"{e} {e_in[e] - e_out[e]:+.1e}" for e in A))

    print("equilibrium of the same feed (Dul'neva and Moskvin 2005):")
    for t, k in K_LIT.items():
        eq = fractions(equilibrium(feed, k))
        print(f"  {t:.2f} K, K = {k:.2f}: PAA {100 * eq['PAA']:.2f}, H2O2 {100 * eq['H2O2']:.2f}, HAC {100 * eq['HAC']:.2f}, H2O {100 * eq['H2O']:.2f} wt%"
              f"; PAA against the analysis {100 * (eq['PAA'] / W_PAA_EQ - 1):+.1f} %")
    ks = sorted(K_LIT)
    vh = 8.314462618e-3 * math.log(K_LIT[ks[0]] / K_LIT[ks[-1]]) / (1 / ks[-1] - 1 / ks[0])
    print(f"  apparent K of the analysed equilibrium {quotient(react(feed, x_eq, 0.0)):.2f}; van 't Hoff on the three constants {vh:.1f} kJ/mol (stated {DH_RXN})")

    print(f"ageing: k {k_obs:.4f} 1/h; plug-flow or batch time to {APPROACH:.0%} {math.log(1 / (1 - APPROACH)) / k_obs:.1f} h, "
          f"{N_TANKS} tanks in series {tau:.1f} h; liquid {volume:.1f} m3, {volume / N_TANKS / FILL:.1f} m3 per tank")
    print(f"  product tank, stirred, {T_STORE:.0f} h: {approach_store:.4%} of equilibrium; {volume_store:.1f} m3 of liquid, {volume_store / FILL:.1f} m3; "
          f"plug flow would give {1 - (1 - APPROACH) * math.exp(-k_obs * T_STORE):.4%}")
    for name, s in (("after ageing", aged), ("product", prod)):
        w = fractions(s)
        print(f"  {name} against the design target: " + ", ".join(
            f"{c} {100 * w[c]:.2f} in {100 * lo:.2f} to {100 * hi:.2f} wt%: {'yes' if lo <= w[c] <= hi else 'NO'}" for c, (lo, hi) in LIMITS.items()))
    need = W_PAA_TARGET / W_PAA_EQ  # approach at the design target
    hold = ((1 - APPROACH) / (1 - need) - 1) / k_obs
    alone = N_TANKS * ((1 - need) ** (-1 / N_TANKS) - 1) / k_obs
    print(f"  the design target needs {need:.2%} of equilibrium: {hold:.1f} h in the product tank, {hold / T_STORE:.0%} of its working volume at the design rate; "
          f"{alone:.1f} h in the ageing tanks without it")
    print(f"heat of R-101 to R-104, kW: mixing {q_mix:.3f} ({dh_dil:.1f} kJ/mol H2SO4), reaction {q_rxn:.3f}, decomposition {q_dec:.4f} ({dh_dec:.1f} kJ/mol), "
          f"feeds to {T_AGE} K {q_sens:.3f}, agitators {w_agit:.3f}, dosing pumps {w_dose:.3f}; cooling {q_cool:.3f}")
    print(f"heat of T-201, kW: reaction {q_rxn_store:.4f}, decomposition {q_dec_store:.4f}, transfer pump {w_trans:.3f}, agitator {w_agit_store:.3f}; cooling {q_cool_store:.3f}")
    print(f"  chilled water {q_cool + q_cool_store:.3f} kW; reaction heat left after dispatch {q_left:.4f} kW ({q_left * 3600 / PRODUCT:.2f} kJ/kg)")
    print(f"  heat capacity: charge {cp_mix:.3f}, aged {cp_aged:.3f}, product {cp_prod:.3f} kJ/(kg K); mixer outlet {t_mixed:.2f} K, pump outlet {t_pumped:.2f} K")
    print(f"power, kW: dosing {w_dose:.3f}, agitators {w_agit:.3f} and {w_agit_store:.3f}, transfer {w_trans:.3f}; total {w_dose + w_agit + w_agit_store + w_trans:.3f}")
    dt_ad = (q_mix + q_rxn + q_rxn_store + q_left) * 3600.0 / (PRODUCT * cp_prod)
    ao = sum(prod[c] / MW[c] for c in ("PAA", "H2O2")) / PRODUCT  # kmol active O per kg
    print(f"heat of mixing and of the reaction to equilibrium, none removed: +{dt_ad:.1f} K (no decomposition, power or heat gain in it: not a stability criterion)")
    print(f"  all active oxygen lost: {-dh_dec * ao * 1000:.0f} kJ/kg, {-dh_dec * ao * 1000 / cp_prod:.0f} K adiabatic at constant heat capacity, "
          f"{ao / 2 * 1000 * 24.055:.0f} L of O2 (20 C, 1 atm) per kg; "
          f"normal vents {vent_age['O2'] / MW['O2'] * 24055:.0f} and {vent_store['O2'] / MW['O2'] * 24055:.0f} L/h")

    # ---- balance output (ADR 0027) ----------------------------------------------------------------
    def stream(mass: dict[str, float], t: float) -> dict:
        return {"flow": sum(mass.values()), "temperature": t, "composition": fractions(mass)}

    design = {
        "S1": stream(hp, T_FEED), "S2": stream(hac, T_FEED), "S3": stream(acid, T_FEED),
        "S4": stream(water, T_FEED), "S5": stream(hedp, T_FEED), "S6": stream(dpa, T_FEED),
        "S7": stream(stab, T_FEED), "S8": stream(mixed, t_mixed), "S9": stream(out_age, T_AGE),
        "S10": stream(vent_age, T_AGE), "S11": stream(aged, T_AGE), "S12": stream(aged, t_pumped),
        "S13": stream(aged, t_pumped), "S14": stream(prod, T_AGE), "S15": stream(out_store, T_AGE),
        "S16": stream(vent_store, T_AGE),
        "Q1": {"duty": q_cool}, "Q2": {"duty": q_cool_store}, "W1": {"duty": w_dose},
        "W2": {"duty": w_agit}, "W3": {"duty": w_trans}, "W4": {"duty": w_agit_store},
    }
    write_balance_output({"design": design})


def write_balance_output(cases):
    """With BALANCE_OUTPUT set, write the values the flowsheet cites from this script as JSON.

    The process library's balance-output contract (docs/adr/0027 of the library): case ->
    stream id -> quantity, in the flowsheet's units and basis. The library's
    scripts/check_balance_scripts.py re-runs this script and compares them with
    process/flowsheet.yaml.
    """
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": cases}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
