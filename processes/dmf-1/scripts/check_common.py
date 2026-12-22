"""Shared helpers of the dmf-1 hand checks (check_columns.py, check_energy.py).

Open data only: the property correlations of `chemicals` / `thermo` (fits to measured data, read
at run time and copied nowhere), the group-contribution UNIFAC of `thermo` for non-ideal liquids,
and the entry's own process/flowsheet.yaml. Nothing here is a transcribed coefficient set.

Three property bases are used throughout (named in every printed table):

  A  "corr"    vapour pressures from the open correlations of chemicals/thermo, ideal liquid
  B  "PR"      vapour pressures of the Peng-Robinson equation of state (Tc, Pc, omega of
               chemicals), ideal liquid: what a PR property package gives (DWSIM's PR is the
               same equation, so this basis is the package's own, not an independent check)
  C  "UNIFAC"  basis A vapour pressures times UNIFAC activity coefficients (original UNIFAC,
               thermo); an estimate for non-ideal liquids, poor for water

Run from the project folder, e.g. ``cheme run scripts/check_columns.py`` (needs thermo and
chemicals: the `props` extra of cheme-as-code; CI's environment has them).
"""

from __future__ import annotations

import warnings
from pathlib import Path

import yaml
from scipy.optimize import brentq
from thermo import Chemical
from thermo.eos import PR
from thermo.unifac import UFIP, UFSG, UNIFAC

warnings.filterwarnings("ignore")

ROOT = Path(__file__).resolve().parents[1]
R_GAS = 8.314462618

NAME = {
    "CO": "carbon monoxide", "N2": "nitrogen", "H2": "hydrogen", "DMA": "dimethylamine",
    "MEOH": "methanol", "DMF": "dimethylformamide", "DME": "dimethyl ether", "H2O": "water",
}
BASES = {
    "A": "A corr  (open Psat correlations, ideal liquid)",
    "B": "B PR    (Peng-Robinson Psat, ideal liquid)",
    "C": "C UNIFAC (correlation Psat x UNIFAC gamma)",
}

_CHEM: dict[str, Chemical] = {}


def chem(c: str) -> Chemical:
    if c not in _CHEM:
        _CHEM[c] = Chemical(NAME[c])
    return _CHEM[c]


def flowsheet() -> dict:
    return yaml.safe_load((ROOT / "process" / "flowsheet.yaml").read_text(encoding="utf-8"))


def materials() -> dict:
    doc = yaml.safe_load((ROOT / "process" / "materials.yaml").read_text(encoding="utf-8"))
    return {c["id"]: c for c in doc["components"]}


def stream(fs: dict, sid: str) -> dict:
    """Design-case state of a flowsheet stream: T (K), P (kPa), flow (kg/h), x (mole fractions)."""
    mats = materials()
    s = next(s for s in fs["streams"] if s["id"] == sid)["state"]["design"]
    comp = s["composition"]
    vals = {k: v for k, v in comp["values"].items() if v}
    if comp["basis"] == "mass_fraction":
        n = {k: v / mats[k]["molar_mass"] for k, v in vals.items()}
        tot = sum(n.values())
        x = {k: v / tot for k, v in n.items()}
    else:
        x = dict(vals)
    return {"T": s["temperature"]["value"], "P": s["pressure"]["value"],
            "flow": s["flow"]["value"], "x": x, "id": sid}


def drop(x: dict, *names: str) -> dict:
    """Composition without the named components, renormalised."""
    y = {k: v for k, v in x.items() if k not in names and v > 0}
    t = sum(y.values())
    return {k: v / t for k, v in y.items()}


def mole_flow(st: dict) -> float:
    """kmol/h from the stream's mass flow and its mole fractions."""
    mats = materials()
    mw = sum(st["x"][k] * mats[k]["molar_mass"] for k in st["x"])
    return st["flow"] / mw


def psat(c: str, T: float, basis: str) -> float:
    """Vapour pressure in kPa."""
    if basis == "B":
        ch = chem(c)
        return PR(Tc=ch.Tc, Pc=ch.Pc, omega=ch.omega, T=T, P=1e5).Psat(T) / 1000.0
    return chem(c).VaporPressure(T) / 1000.0


def gammas(x: dict, T: float, basis: str) -> dict:
    if basis != "C":
        return {k: 1.0 for k in x}
    ks = list(x)
    groups = [dict(chem(k).UNIFAC_groups) for k in ks]
    u = UNIFAC.from_subgroups(T=T, xs=[x[k] for k in ks], chemgroups=groups, version=0,
                              interaction_data=UFIP, subgroups=UFSG)
    return dict(zip(ks, u.gammas()))


def K_values(x: dict, T: float, P: float, basis: str) -> dict:
    g = gammas(x, T, basis)
    return {k: g[k] * psat(k, T, basis) / P for k in x}


def bubble_T(x: dict, P: float, basis: str) -> float:
    """Bubble temperature (K) of a liquid of composition x at P (kPa)."""
    f = lambda T: sum(x[k] * K_values(x, T, P, basis)[k] for k in x) - 1.0
    return brentq(f, 150.0, 640.0 if basis != "B" else 640.0, xtol=1e-6)


def alphas(x: dict, T: float, P: float, basis: str, ref: str = "DMF") -> dict:
    K = K_values(x, T, P, basis)
    return {k: K[k] / K[ref] for k in x}


def underwood(alpha: dict, z: dict, xD: dict, q: float, lk: str, hk: str) -> tuple[float, float]:
    """Underwood root between the keys and the minimum reflux ratio L/D (sharp-split form)."""
    comps = [c for c in z if z[c] > 0]
    f = lambda th: sum(alpha[c] * z[c] / (alpha[c] - th) for c in comps) - (1.0 - q)
    th = brentq(f, alpha[hk] + 1e-9, alpha[lk] - 1e-9)
    vmin = sum(alpha[c] * xD[c] / (alpha[c] - th) for c in xD)
    return th, vmin - 1.0


def gilliland_molokanov(r: float, rmin: float, nmin: float) -> float:
    import math
    X = (r - rmin) / (r + 1.0)
    Y = 1.0 - math.exp((1.0 + 54.4 * X) / (11.0 + 117.2 * X) * (X - 1.0) / math.sqrt(X))
    return (nmin + Y) / (1.0 - Y)


def cp_mix(x: dict, T: float) -> float:
    """Liquid heat capacity of an ideal mixture, J/(mol K)."""
    return sum(x[k] * chem(k).HeatCapacityLiquid(T) for k in x)


def hvap_mix(x: dict, T: float) -> float:
    """Latent heat of an ideal mixture, J/mol."""
    return sum(x[k] * chem(k).EnthalpyVaporization(T) for k in x)


def h_liq(x: dict, T: float, Tref: float = 298.15) -> float:
    """Liquid sensible enthalpy of an ideal mixture above Tref, J/mol (no heat of mixing)."""
    tot = 0.0
    for k, v in x.items():
        tot += v * chem(k).HeatCapacityLiquid.T_dependent_property_integral(Tref, T)
    return tot


def mw_mix(x: dict) -> float:
    mats = materials()
    return sum(x[k] * mats[k]["molar_mass"] for k in x)


def kw(n_kmol_h: float, h_j_mol: float) -> float:
    """kmol/h times J/mol, in kW."""
    return n_kmol_h * h_j_mol / 3600.0
