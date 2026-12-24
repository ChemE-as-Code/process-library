"""Independent hand checks of the two enthalpy-driven items (DESIGN.md D-014), from `thermo`
only (liquid heat capacities, liquid formation enthalpies, heats of vaporisation; each value a fact
of that package with its method named by thermo, ADR 0037) and the NRTL sets of nrtl_sets.py:

  Q1  E-101, the reactor feed S4 (305.2 K) heated to 363.15 K as a liquid (ideal mixing of the pure
      liquids' sensible enthalpies, the mixing enthalpy neglected), against the two simulators'
      748 kW (DWSIM) and 543.7 kW (Aspen);
  S6  R-101, adiabatic conversion at 350 kPa: the liquid-phase heat of reaction from the liquid
      formation enthalpies, and the outlet temperature with the vapour that forms (ideal-solution
      enthalpies, K values from NRTL with the Lai set of nrtl_sets.py), against 382.06 K (DWSIM)
      and 402.66 K (Aspen, ester/water ideal).

Run: uv run --project <core> python enthalpy.py
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from nrtl_sets import SETS, ln_gamma  # noqa: E402
from scipy.integrate import quad  # noqa: E402
from scipy.optimize import brentq  # noqa: E402
from thermo import Chemical  # noqa: E402

CAS = dict(ETOH="64-17-5", HAC="64-19-7", EAC="141-78-6", H2O="7732-18-5")
C = {k: Chemical(v) for k, v in CAS.items()}
MW = {k: c.MW for k, c in C.items()}
HF_L = {k: c.Hf * c.MW / 1e6 for k, c in C.items()}  # liquid formation enthalpy at 298.15 K, kJ/mol (J/kg * g/mol)
FEED = dict(HAC=0.473972, ETOH=0.475062, EAC=0.0422, H2O=0.008766)  # S4 = S5 (flowsheet.yaml)
FLOW_KMOL_H = 300.29  # 16283 kg/h
EXTENT = 142.2577  # kmol/h, R-101 (the DWSIM run)


def cpl(k, T):  # J/(mol K)
    return C[k].HeatCapacityLiquid(T)


def dh_liq(k, T1, T2):  # kJ/mol
    return quad(lambda t: cpl(k, t), T1, T2)[0] / 1e3


def main():
    print("liquid formation enthalpies (thermo, kJ/mol):", {k: round(v, 1) for k, v in HF_L.items()})
    dh298 = HF_L["EAC"] + HF_L["H2O"] - HF_L["HAC"] - HF_L["ETOH"]
    dcp = (lambda T: cpl("EAC", T) + cpl("H2O", T) - cpl("HAC", T) - cpl("ETOH", T))
    dh363 = dh298 + quad(dcp, 298.15, 363.15)[0] / 1e3
    print(f"heat of reaction, liquid phase: {dh298:.1f} kJ/mol at 298.15 K, {dh363:.1f} kJ/mol at 363.15 K"
          " (the simulators: DWSIM from ideal-gas formation enthalpies -18.7 kJ/mol; Aspen -23.7 kJ/mol at 363 K from its enthalpies)")
    print("\nQ1: sensible heat of the feed, 305.2 -> 363.15 K, liquid")
    tot = 0.0
    for k, x in FEED.items():
        d = dh_liq(k, 305.2, 363.15)
        tot += x * d
        print(f"  {k}: {d:.2f} kJ/mol (cp {cpl(k, 305.2):.1f} to {cpl(k, 363.15):.1f} J/(mol K))")
    print(f"  mixture {tot:.2f} kJ/mol -> {tot * FLOW_KMOL_H / 3600 * 1000:.0f} kW  (DWSIM 748 kW, Aspen 543.7 kW)")

    # --- S6
    prod_x = dict(ETOH=0.00132698, HAC=0.000236989, EAC=0.515933, H2O=0.482503)
    heat = -dh363 * EXTENT / 3600 * 1000  # kW released
    print(f"\nS6: heat released at the independent heat of reaction: {heat:.0f} kW")

    names = ["ETOH", "EAC", "H2O"]  # the acid (0.02 mol%) is left out of the VLE

    def vle(T, P, z):
        """vapour fraction and x, y of z at T, P (ideal vapour, NRTL set Lai)"""
        zz = [z[n] for n in names]
        s = sum(zz)
        zz = [v / s for v in zz]
        x = zz[:]
        for _ in range(200):
            g = [math.exp(v) for v in ln_gamma("Lai", T, x)]
            K = [g[i] * Chemical(CAS[names[i]]).VaporPressure(T) / P for i in range(3)]
            f = lambda b: sum(zz[i] * (K[i] - 1) / (1 + b * (K[i] - 1)) for i in range(3))
            if f(0) <= 0:
                return 0.0, zz, [K[i] * zz[i] for i in range(3)]
            if f(1) >= 0:
                return 1.0, zz, zz
            b = brentq(f, 0, 1)
            nx = [zz[i] / (1 + b * (K[i] - 1)) for i in range(3)]
            if max(abs(nx[i] - x[i]) for i in range(3)) < 1e-12:
                x = nx
                break
            x = nx
        y = [K[i] * x[i] for i in range(3)]
        return b, x, y

    P = 350e3
    # bubble temperature of the product composition at 350 kPa
    Tb = brentq(lambda T: vle(T, P, prod_x)[0] - 1e-9, 350, 420)
    print(f"  bubble point of the product mixture at 350 kPa (NRTL, Lai set): {Tb:.1f} K")

    def balance(T):
        b, x, y = vle(T, P, prod_x)
        n = {k: v for k, v in prod_x.items()}
        h = 0.0  # kJ per kmol of mixture, liquid at 363.15 K as zero
        for i, k in enumerate(names):
            hl = dh_liq(k, 363.15, T)
            hv = C[k].EnthalpyVaporization(T) / 1e3
            xi = prod_x[k] / sum(prod_x[kk] for kk in names)
            h += xi * hl + b * y[i] * hv
        h += prod_x["HAC"] * dh_liq("HAC", 363.15, T)
        return h * FLOW_KMOL_H / 3600 * 1000 - heat  # kW

    T = brentq(balance, 363.15, 420.0)
    b = vle(T, P, prod_x)[0]
    print(f"  adiabatic outlet with the independent heat of reaction: {T:.1f} K, vapour {b:.2f} of the moles "
          "(DWSIM 382.06 K; Aspen 382 to 383 K once ester/water is not ideal, 402.7 K when it is)")
    # the same energy with the simulators' larger heat of reaction
    for label, dh in (("DWSIM ideal-gas basis -18.7", -18.7), ("Aspen at 363 K -23.7", -23.7)):
        hh = -dh * EXTENT / 3600 * 1000

        def bal(T, hh=hh):
            return balance(T) + heat - hh

        T2 = brentq(bal, 363.15, 430.0)
        print(f"  with {label} kJ/mol: {T2:.1f} K, vapour {vle(T2, P, prod_x)[0]:.2f}")
    # --- C-103's reboiler by an energy balance: condenser = (R + 1) D times the heat of vaporisation of the
    # distillate (R = 0.5, total condenser), reboiler = condenser + the sensible enthalpy leaving less entering
    # (S9 313.16 K in; S13 344.6 K and S14 377.6 K out; compositions and flows of the DWSIM run, flowsheet.yaml)
    s9 = dict(ETOH=0.00387, EAC=0.019835, H2O=0.976295)
    d = dict(ETOH=0.0807915, EAC=0.637082, H2O=0.282126)  # S13
    nD, nB = 4.66, 145.0  # kmol/h
    b = {k: (nD + nB) * s9[k] - nD * d[k] for k in s9}  # moles per hour of each in S14
    tot = sum(b.values())
    b = {k: v / tot for k, v in b.items()}
    hv = sum(d[k] * C[k].EnthalpyVaporization(344.6) / 1e3 for k in d)  # kJ/mol
    qc = 1.5 * nD * hv / 3.6
    sens = nD * sum(d[k] * dh_liq(k, 313.16, 344.6) for k in d) + nB * sum(b[k] * dh_liq(k, 313.16, 377.6) for k in b)
    qr = qc + sens / 3.6
    print(f"\nC-103: condenser {qc:.0f} kW (DWSIM 67.3, Aspen 65 to 68 with the three sets), reboiler {qr:.0f} kW"
          " (DWSIM 310.5, Aspen 274 to 282)")
    # fully liquid sensible rise (no boiling), for the resin: the temperature the liquid would reach
    cp_mix = sum(prod_x[k] * cpl(k, 372.0) for k in prod_x)
    print(f"  sensible rise if nothing boiled: {heat / (FLOW_KMOL_H / 3600 * 1000 * cp_mix / 1000):.1f} K")


if __name__ == "__main__":
    main()
