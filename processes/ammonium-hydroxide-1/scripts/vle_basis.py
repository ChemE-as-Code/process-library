"""The phase-equilibrium and caloric basis of the aqueous ammonia plant (DESIGN.md D-005, D-006).

Not part of the balance (core's environment has no teqp): it prints the values that
scripts/balance.py and DESIGN.md take as constants, and the checks against published facts.

Model: the Tillner-Roth and Friend (1998) Helmholtz-energy equation of state for ammonia-water,
the formulation of IAPWS G4-01 (2001), as implemented in teqp (I. H. Bell et al., NIST licence: public domain in the US, a permissive grant elsewhere;
model kind ``AmmoniaWaterTillnerRoth``). Bubble points by teqp's ``mix_VLE_Tx`` at the liquid
composition. Pure ammonia and pure water from CoolProp (Gao et al. 2020 ammonia; IAPWS-95).

Run (outside the plant's interpreter, teqp is a compiled package):
    uv run --no-project --python 3.12 --with teqp==0.23.2 --with numpy --with scipy \
        --with coolprop==8.0.0 python scripts/vle_basis.py
"""

from __future__ import annotations

import numpy as np
import teqp
import CoolProp.CoolProp as CP
from scipy.optimize import brentq

R = 8.314462618
M_NH3, M_H2O = 17.031, 18.015
MODEL = teqp.make_model({"kind": "AmmoniaWaterTillnerRoth", "model": {}})


def x_of_w(w: float) -> float:
    """Mole fraction of NH3 for a mass fraction w."""
    return (w / M_NH3) / (w / M_NH3 + (1.0 - w) / M_H2O)


def bubble(t: float, w: float) -> tuple[float, float, float]:
    """Bubble pressure (kPa), vapour NH3 mole fraction, liquid density (kg/m3) at t (K), w."""
    x = x_of_w(w)
    m = x * M_NH3 + (1 - x) * M_H2O
    rho_l = (1000.0 - 400.0 * x) / m * 1000.0
    # first guesses: the 25 wt% value at 20 degC scaled by a Clausius-Clapeyron slope
    p0 = 50e3 * np.exp(4000.0 * (1 / 293.15 - 1 / t)) * (w / 0.25) ** 2 if w > 0.15 else 8e3
    y0 = 0.97 if w > 0.15 else 0.6
    rv = p0 / (R * t)
    _, rl, rv2 = MODEL.mix_VLE_Tx(t, np.array([x * rho_l, (1 - x) * rho_l]), np.array([y0 * rv, (1 - y0) * rv]),
                                  np.array([x, 1 - x]), 1e-10, 1e-10, 1e-10, 1e-10, 50)
    z = rl / rl.sum()
    p = rl.sum() * R * t * (1 + MODEL.get_Ar01(t, rl.sum(), z))
    return p / 1000.0, rv2[0] / rv2.sum(), rl.sum() * m / 1000.0


def bubble_t(p_kpa: float, w: float) -> float:
    return brentq(lambda t: bubble(t, w)[0] - p_kpa, 280.0, 370.0)


def h_residual_liquid(t: float, w: float, p: float = 101325.0) -> float:
    """Residual molar enthalpy of the liquid mixture, J/mol."""
    x = x_of_w(w)
    z = np.array([x, 1 - x])
    m = x * M_NH3 + (1 - x) * M_H2O
    r0 = (1000.0 - 400.0 * x) / m * 1000.0
    rho = brentq(lambda r: r * R * t * (1 + MODEL.get_Ar01(t, r, z)) - p, 0.95 * r0, 1.08 * r0)
    return R * t * (MODEL.get_Ar10(t, rho, z) + MODEL.get_Ar01(t, rho, z))


def main() -> None:
    print(f"teqp {teqp.__version__}, CoolProp {CP.get_global_param_string('version')}")
    print("25 wt% NH3: bubble pressure, vapour NH3 mole fraction, liquid density")
    for t in (293.15, 298.15, 303.15, 308.15, 313.15, 318.15, 323.15):
        p, y, rho = bubble(t, 0.25)
        print(f"  {t:.2f} K  {p:7.2f} kPa(a)  y_NH3 {y:.5f}  p_H2O {p * (1 - y):.3f} kPa  rho_L {rho:.1f} kg/m3")
    print("bubble temperature at 101.325 kPa(a) and at a tank design of 150 and 200 kPa(a):")
    for w in (0.19, 0.245, 0.25, 0.28, 0.30, 0.32):
        print(f"  {w:.3f}: {bubble_t(101.325, w) - 273.15:6.2f} degC, {bubble_t(150.0, w) - 273.15:6.2f} degC, "
              f"{bubble_t(200.0, w) - 273.15:6.2f} degC")
    print("checks against published facts (DESIGN.md D-005):")
    p20 = bubble(293.15, 0.25)[0]
    print(f"  25 wt% at 20 degC: {p20:.1f} kPa (ICSC 0215: 48 kPa; Merck SDS 105432: 483 hPa)")
    print(f"  25 wt% boils at {bubble_t(101.325, 0.25) - 273.15:.1f} degC (ICSC: 38 degC; Merck: 37.7 degC)")
    print(f"  32 wt% boils at {bubble_t(101.325, 0.32) - 273.15:.1f} degC (ICSC 0215 notes: 25 degC)")
    print(f"  25 wt% density at 20 degC {bubble(293.15, 0.25)[2]:.0f} kg/m3 (Merck: 903 kg/m3)")
    p5, y5, _ = bubble(298.15, 0.05)
    h_cp, dlnh = 0.59, 4200.0  # mol/(m3 Pa), K: Sander (2023) first entry (Burkholder et al. 2019)
    molal = 0.05 / M_NH3 * 1000.0 / 0.95
    print(f"  5 wt% at 25 degC: p_NH3 {p5 * y5:.2f} kPa; Henry's law {molal * 1000.0 / h_cp / 1000.0:.2f} kPa "
          f"(Hcp 0.59 mol/(m3 Pa), activity coefficient 1)")
    print(f"  Henry's law heat of solution at infinite dilution: {-R * dlnh / 1000.0:.1f} kJ/mol")

    # cross-check of the heat of solution (NH3 ideal gas into water at 298.15 K) against NBS
    t = 298.15
    hw = CP.PropsSI("Hmolar", "T", t, "P", 101325, "Water") - CP.PropsSI("Hmolar", "T", t, "P", 1e-3, "Water")
    print("heat of solution of NH3 (ideal gas, 298.15 K) into water from the equation of state:")
    for w in (0.25, 0.10):
        x = x_of_w(w)
        dh = (h_residual_liquid(t, w) - (1 - x) * hw) / x
        print(f"  {w:.2f} ({(1 - x) / x:.3f} mol H2O/mol NH3): {dh / 1000.0:.2f} kJ/mol")
    h_ig = CP.PropsSI("Hmolar", "T", 298.15, "P", 1e-3, "Ammonia")
    h_l = CP.PropsSI("Hmolar", "T", 240.15, "P", 110000.0, "Ammonia")
    print(f"liquid NH3 at 240.15 K, 110 kPa(a), less the ideal gas at 298.15 K: {(h_l - h_ig) / 1000.0:.3f} kJ/mol")


if __name__ == "__main__":
    main()
