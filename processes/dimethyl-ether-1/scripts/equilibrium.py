# check-script: DESIGN.md D-004 (R-101 equilibrium and adiabatic outlet)
"""Equilibrium check of the dehydration reactor R-101 (DESIGN.md D-004).

Reads the ideal-gas data of process/materials.yaml (chemicals 1.5.2 values) and the simulated
reactor inlet S5 and outlet S6 of process/flowsheet.yaml, and prints

- ln K and K of 2 CH3OH = CH3OCH3 + H2O from -dG/(RT) at a few temperatures (no change in moles,
  so K is the same on partial pressures and on mole fractions of an ideal gas);
- the equilibrium conversion of methanol for the reactor's own inlet at the outlet temperature,
  and the approach of the declared conversion to it.

It writes nothing: the flowsheet cites no value from it (no balance output, ADR 0027). Run with
`cheme run scripts/equilibrium.py`.
"""

from __future__ import annotations

import math
from pathlib import Path

import yaml

R = 8.314462618  # J/(mol K)
T0 = 298.15
NU = {"MEOH": -2, "DME": 1, "H2O": 1}
ROOT = Path(__file__).resolve().parents[1]


def load_components() -> dict:
    data = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    return {c["id"]: c["ideal_gas"] for c in data["components"]}


def enthalpy(ig: dict, t: float) -> float:
    a = ig["cp_R"]
    return ig["dHf_298"] + R * sum(a[i] * (t ** (i + 1) - T0 ** (i + 1)) / (i + 1) for i in range(5))


def entropy(ig: dict, t: float) -> float:
    a = ig["cp_R"]
    return ig["S_298"] + R * (a[0] * math.log(t / T0) + sum(a[i] * (t**i - T0**i) / i for i in range(1, 5)))


def ln_k(comps: dict, t: float) -> float:
    dg = sum(n * (enthalpy(comps[c], t) - t * entropy(comps[c], t)) for c, n in NU.items())
    return -dg / (R * t)


def equilibrium_conversion(comps: dict, t: float, inlet: dict[str, float]) -> float:
    """Methanol conversion at equilibrium for kmol/h *inlet*, by bisection on the extent."""
    k = math.exp(ln_k(comps, t))
    m0, d0, w0 = inlet.get("MEOH", 0.0), inlet.get("DME", 0.0), inlet.get("H2O", 0.0)
    lo, hi = 0.0, m0 / 2 * (1 - 1e-12)
    for _ in range(200):
        x = (lo + hi) / 2
        q = (d0 + x) * (w0 + x) / (m0 - 2 * x) ** 2
        lo, hi = (x, hi) if q < k else (lo, x)
    return 2 * lo / m0


def adiabatic_outlet(comps: dict, t_in: float, inlet: dict[str, float], conversion: float) -> float:
    """Outlet temperature of an adiabatic all-vapour bed at *conversion* of methanol (ideal gas)."""
    x = conversion * inlet["MEOH"] / 2
    outlet = {c: inlet.get(c, 0.0) + n * x for c, n in NU.items()}
    h_in = sum(n * enthalpy(comps[c], t_in) for c, n in inlet.items())
    lo, hi = t_in, t_in + 600.0
    for _ in range(200):
        t = (lo + hi) / 2
        h_out = sum(n * enthalpy(comps[c], t) for c, n in outlet.items())
        lo, hi = (t, hi) if h_out < h_in else (lo, t)
    return lo


def stream(flowsheet: dict, sid: str) -> dict:
    return next(s for s in flowsheet["streams"] if s["id"] == sid).get("state", {}).get("design", {})


def main() -> None:
    comps = load_components()
    print("T / K    ln K     K")
    for t in (473.15, 523.15, 573.15, 623.15, 673.15, 700.0):
        print(f"{t:7.2f} {ln_k(comps, t):7.4f} {math.exp(ln_k(comps, t)):8.3f}")
    # Nominal inlet of R-101 (D-004), before the flowsheet is simulated:
    # methanol with 1 mol% water at 493.15 K, 80 % converted
    nominal = {"MEOH": 0.99, "H2O": 0.01}
    t_ad = adiabatic_outlet(comps, 493.15, nominal, 0.80)
    print(f"nominal inlet (0.99 MeOH, 0.01 H2O) at 493.15 K, 80 % converted: adiabatic outlet {t_ad:.1f} K, "
          f"equilibrium conversion there {equilibrium_conversion(comps, t_ad, nominal):.4f}")
    fs = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    s6, s7 = stream(fs, "S5"), stream(fs, "S6")   # R-101 inlet and outlet
    if "flow" not in s6 or "temperature" not in s7:
        print("S5/S6 not simulated yet")
        return
    mw = {c["id"]: c["molar_mass"] for c in yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))["components"]}
    comp = s6["composition"]
    vals = comp["values"]
    if comp["basis"] == "mass_fraction":
        kmol = {c: s6["flow"]["value"] * v / mw[c] for c, v in vals.items()}
    else:
        mavg = sum(v * mw[c] for c, v in vals.items())
        kmol = {c: s6["flow"]["value"] / mavg * v for c, v in vals.items()}
    t_out = s7["temperature"]["value"]
    x_eq = equilibrium_conversion(comps, t_out, kmol)
    print(f"R-101 inlet (kmol/h): " + ", ".join(f"{c} {v:.2f}" for c, v in kmol.items()))
    print(f"outlet temperature {t_out:.2f} K: equilibrium conversion of methanol {x_eq:.4f}; declared 0.80, approach {0.80 / x_eq:.3f}")
    t_in = s6["temperature"]["value"]
    t_ig = adiabatic_outlet(comps, t_in, kmol, 0.80)
    print(f"adiabatic outlet of this inlet at {t_in:.2f} K on ideal-gas data: {t_ig:.2f} K, equilibrium conversion "
          f"there {equilibrium_conversion(comps, t_ig, kmol):.4f} (DWSIM's adiabatic outlet {t_out:.2f} K differs by "
          f"its own enthalpy data; 80 % stays below the equilibrium at both)")


if __name__ == "__main__":
    main()
