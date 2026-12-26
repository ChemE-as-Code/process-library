# check-script: DESIGN.md D-004 (single-pass conversion against the equilibrium at the reactor outlet)
"""Is the reactor's specified HCl conversion at or below equilibrium at its outlet?

Reads the reactor inlet S8 and outlet S9 of process/flowsheet.yaml and solves the ideal-gas
equilibrium of 4 HCl + O2 = 2 Cl2 + 2 H2O at the outlet temperature and pressure, with K from the
ideal-gas formation enthalpies and entropies of `chemicals` (Hfg, S0g) and the heat capacities of
`thermo`. Exits non-zero when the specified conversion is above the equilibrium one. The
equilibrium counts conversion from the reactor inlet, which already holds the recycled chlorine.

Run: cheme run scripts/check_equilibrium.py
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

import yaml
from chemicals import S0g, Hfg
from scipy.optimize import brentq
from thermo import HeatCapacityGas

CAS = {"HCL": "7647-01-0", "O2": "7782-44-7", "CL2": "7782-50-5", "H2O": "7732-18-5"}
NU = {"HCL": -4, "O2": -1, "CL2": 2, "H2O": 2}
T0, R, P0 = 298.15, 8.314462618, 100.0


def ln_k(t: float) -> float:
    dh = ds = 0.0
    for k, n in NU.items():
        cp = HeatCapacityGas(CASRN=CAS[k])
        dh += n * (Hfg(CAS[k]) + cp.T_dependent_property_integral(T0, t))
        ds += n * (S0g(CAS[k]) + cp.T_dependent_property_integral_over_T(T0, t))
    return -(dh - t * ds) / (R * t)


def conversion(x: dict[str, float], t: float, p: float) -> float:
    k = ln_k(t)

    def f(xi: float) -> float:
        n = {c: x.get(c, 0.0) + NU.get(c, 0) * xi for c in set(x) | set(NU)}
        tot = sum(n.values())
        return sum(nu * math.log(n[c] / tot * p / P0) for c, nu in NU.items()) - k

    return 4 * brentq(f, 1e-12, min(x["HCL"] / 4, x["O2"]) - 1e-12) / x["HCL"]


def main() -> int:
    sheet = yaml.safe_load((Path(__file__).parents[1] / "process" / "flowsheet.yaml").read_text(encoding="utf-8"))
    state = {s["id"]: s["state"]["design"] for s in sheet["streams"] if s.get("kind") != "energy"}
    feed, out = state["S8"]["composition"], state["S9"]
    assert feed["basis"] == "mole_fraction"
    t, p = out["temperature"]["value"], out["pressure"]["value"]
    x_in, x_out = feed["values"], out["composition"]["values"]
    # argon is inert: it gives the change of the total moles
    ratio = x_in["AR"] / x_out["AR"]
    x_spec = 1 - x_out["HCL"] * ratio / x_in["HCL"]
    x_eq = conversion(x_in, t, p)
    print(f"outlet {t:.2f} K, {p:.0f} kPa(a): K {math.exp(ln_k(t)):.4g} (standard state 100 kPa)")
    print(f"single-pass HCl conversion {x_spec:.4f}, equilibrium {x_eq:.4f}, approach {x_spec / x_eq:.3f}")
    for ti in (553.15, 573.15, 593.15, 613.15, 633.15, 653.15):
        print(f"  equilibrium at {ti:.2f} K: {conversion(x_in, ti, p):.4f}")
    # comparison with the curves the source draws for a feed without products
    for ratio_, p_ in ((4.0, 100.0), (2.0, 100.0), (2.0, 300.0)):
        print(f"  HCl/O2 {ratio_:.0f}, {p_:.0f} kPa, 573.15 K, clean feed: {conversion({'HCL': ratio_, 'O2': 1.0}, 573.15, p_):.4f}")
    return 0 if x_spec <= x_eq + 1e-9 else 1


if __name__ == "__main__":
    sys.exit(main())
