"""Yields, feed lumps and the lumped coking reaction of delayed-coking-1 (DESIGN.md D-003 to D-005).

Run: cheme run scripts/yields.py

Derives, and prints, the inputs that process/flowsheet.yaml (stream S1), process/reactions.yaml
(reaction COK) and process/materials.yaml (the coke's formation enthalpy) carry by hand:

- the product slate per t of vacuum residue: the correlations of the University of Tulsa delayed
  coking project (Volk et al. 2002, SRC-2) for coke, gas, liquid, gasoline, diesel and gas oil as
  linear functions of micro carbon residue, temperature and drum pressure, with the report's own
  scale-up factors to pilot and commercial yields; the correlations after Gary et al. (as SRC-3 and
  SRC-4 apply them) are printed beside them as a comparison, not used;
- the feed: the four vacuum residue lumps of refinery-distillation-1 (its stream of vacuum residue)
  without the 10 mg/kg of salt, as mass fractions;
- the products on surrogate lumps: the sulfur split of the worked example in SRC-3, the coke's
  hydrogen from an open analysis (SRC-5), the gas composition of SRC-3, an ASSUMED nitrogen split
  and ASSUMED hydrogen contents of the naphtha and the light gas oil, the heavy gas oil closing the
  hydrogen balance (D-004);
- the stoichiometry of COK per kmol of the paraffin lump C44, balanced in C, H, S and N by
  construction, and its heat of reaction at 298.15 K from ideal-gas formation enthalpies (thermo
  0.6.1, SRC-8) with the coke matrix's formation enthalpy from its calorific value (D-005).

A plain run writes nothing; the values are copied into the files when the inputs change. When
BALANCE_OUTPUT names a file, the composition of S1, which the flowsheet cites, is written there as
JSON (balance-output contract, library ADR 0027).
"""

from __future__ import annotations

import json
import os
import re
from pathlib import Path

import yaml
from thermo import ChemicalConstantsPackage

ROOT = Path(__file__).resolve().parents[1]
MATS = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
COMP = {c["id"]: c for c in MATS["components"]}
MW = {c: COMP[c]["molar_mass"] for c in COMP}
ATOMIC = {"C": 12.011, "H": 1.008, "S": 32.06, "N": 14.007, "O": 15.999}

# ---------------------------------------------------------------- operating point and feed
MCR = 19.0            # wt%, Conradson carbon of the residue above 565 degC (SRC-6), read as MCR
T_F = 925.0           # degF, heater outlet (SRC-3), inside the correlations' 900 to 950 degF
P_PSIG = 25.0         # psig, coke drum (D-004), inside the correlations' 6 to 40 psig
LSV = 0.0085          # 1/min, the fixed liquid space velocity of the scale-up (SRC-2)
# vacuum residue of refinery-distillation-1, mole fractions of its stream S33 without the salt
FEED_MOLE = {"C44": 0.398835, "BGP": 0.190605, "DNT": 0.238461, "DBA": 0.172048}

# ---------------------------------------------------------------- product composition
S_SPLIT = {"gas": 0.30, "naphtha": 0.05, "gasoil": 0.35, "coke": 0.30}   # SRC-3 slide 14
N_COKE = 0.75         # ASSUMED share of the feed nitrogen left in the coke, the rest in the HCGO
H_COKE = 0.0385       # SRC-5 Table 1: 3.85 wt% H in a green sponge coke; the matrix C2H gives it (printed)
H_NAPHTHA = 0.135     # ASSUMED (D-004)
H_LCGO = 0.115        # ASSUMED (D-004)
OLEFIN = 0.40         # ASSUMED share of 1-octene in the hydrocarbon naphtha (D-004)
# mol% of the sulfur-free coker gas (SRC-3 slide 14); its 0.2 % CO2 left out (no oxygen in the feed)
GAS_MOL = {"CH4": 51.4, "C2H4": 1.5, "C2H6": 15.9, "C3H6": 3.1, "C3H8": 8.2, "C4H8": 2.4,
           "IC4": 1.0, "NC4": 2.6, "H2": 13.7}
LHV_COKE = 34.95e3    # kJ/kg dry green coke, D-005 (SRC-7: 8549 kcal/kg gross, less the water of 3.85 wt% H)


def parse(formula: str) -> dict[str, int]:
    out: dict[str, int] = {}
    for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula):
        out[el] = out.get(el, 0) + (int(n) if n else 1)
    return out


FORMULA = {c: parse(COMP[c]["formula"]) for c in COMP}


def frac(c: str, el: str) -> float:
    return FORMULA[c].get(el, 0) * ATOMIC[el] / MW[c]


def element(m: dict[str, float], el: str) -> float:
    return sum(v * frac(c, el) for c, v in m.items())


def two_way(a: str, b: str, total: float, h_needed: float) -> dict[str, float]:
    """Masses of a and b with the given total mass and hydrogen."""
    ha, hb = frac(a, "H"), frac(b, "H")
    ma = (h_needed - hb * total) / (ha - hb)
    return {a: ma, b: total - ma}


def tulsa(mcr: float = MCR, t: float = T_F, p: float = P_PSIG) -> dict[str, float]:
    """wt% of the feed: SRC-2 Table 30 at LSV, scaled by the report's equations (1) to (6)."""
    liquid = -1.1139 * mcr + 0.0419 * t - 0.2897 * p + 1103.08 * LSV + 41.59
    coke = 0.9407 * mcr - 0.0609 * t + 0.1529 * p - 319.759 * LSV + 65.075
    gas = 0.1729 * mcr + 0.0191 * t + 0.13646 * p - 786.319 * LSV - 6.762
    gasoline = -0.3086 * mcr + 0.0137 * t + 0.1571 * p - 819.63 * LSV + 16.461
    diesel = -0.3339 * mcr - 0.02635 * t - 0.0392 * p + 70.957 * LSV + 50.452
    c, g = 0.91 * coke, 0.82 * gas
    liq = 100.0 - c - g
    n = gasoline * liq / liquid * 0.75
    d = diesel * liq / liquid * 0.90
    return {"gas": g, "naphtha": n, "lcgo": d, "hcgo": liq - n - d, "coke": c}


def gary(ccr: float = MCR) -> dict[str, float]:
    """wt% of the feed, correlations after Gary et al. as SRC-3 and SRC-4 apply them (comparison)."""
    gas, naphtha, coke = 7.8 + 0.144 * ccr, 11.29 + 0.343 * ccr, 1.6 * ccr
    return {"gas": gas, "naphtha": naphtha, "gas oil": 100 - gas - naphtha - coke, "coke": coke}


def liquid(y: dict[str, float]) -> float:
    """C5+ liquid, wt% of the fresh residue: naphtha and gas oils, without C4 and lighter, H2S and coke."""
    return sum(v for k, v in y.items() if k not in ("gas", "coke"))


# SRC-3 slide 15, two 1050 degF+ (565 degC+) residues coked at 15 psig: carbon residue, wt%, and the
# C5+ liquid, wt% of feed, our sum of the slide's cuts above C4 (comparison, D-004)
REPORTED_PSIG = 15.0
REPORTED_CCR = (15.43, 22.96)
REPORTED_LIQUID = {"conventional": (69.9, 59.5), "ConocoPhillips": (71.6, 60.6)}


def reported_liquid(kind: str, ccr: float = MCR) -> float:
    """The reported C5+ liquid interpolated linearly in carbon residue."""
    (x0, x1), (y0, y1) = REPORTED_CCR, REPORTED_LIQUID[kind]
    return y0 + (y1 - y0) * (ccr - x0) / (x1 - x0)


def slate() -> tuple[dict[str, float], dict[str, dict[str, float]]]:
    """Feed and products, kg per t of feed, on the surrogate lumps."""
    mm = sum(x * MW[c] for c, x in FEED_MOLE.items())
    feed = {c: 1000.0 * x * MW[c] / mm for c, x in FEED_MOLE.items()}
    y = {k: 10.0 * v for k, v in tulsa().items()}
    s, n, h = (element(feed, el) for el in ("S", "N", "H"))

    gas = {"H2S": s * S_SPLIT["gas"] / frac("H2S", "S")}
    mg = sum(x * MW[c] for c, x in GAS_MOL.items())
    gas.update({c: (y["gas"] - gas["H2S"]) * x * MW[c] / mg for c, x in GAS_MOL.items()})

    naph = {"THI": s * S_SPLIT["naphtha"] / frac("THI", "S")}
    hc = y["naphtha"] - naph["THI"]
    naph["OCT"] = OLEFIN * hc
    naph.update(two_way("NC8", "MXY", hc - naph["OCT"],
                        H_NAPHTHA * y["naphtha"] - element(naph, "H")))

    s_go = s * S_SPLIT["gasoil"] / (y["lcgo"] + y["hcgo"])      # the same wt% S in both gas oils
    lcgo = {"BT": s_go * y["lcgo"] / frac("BT", "S")}
    lcgo.update(two_way("C16", "MN", y["lcgo"] - lcgo["BT"], H_LCGO * y["lcgo"] - element(lcgo, "H")))

    coke = {"SCK": s * S_SPLIT["coke"], "NCK": n * N_COKE}
    coke["COKE"] = y["coke"] - coke["SCK"] - coke["NCK"]

    hcgo = {"BNT": s_go * y["hcgo"] / frac("BNT", "S"), "BCZ": n * (1 - N_COKE) / frac("BCZ", "N")}
    h_left = h - sum(element(p, "H") for p in (gas, naph, lcgo, coke, hcgo))
    hcgo.update(two_way("C28", "CHR", y["hcgo"] - sum(hcgo.values()), h_left))
    return feed, {"gas": gas, "naphtha": naph, "lcgo": lcgo, "hcgo": hcgo, "coke": coke}


def stoichiometry(feed, products) -> dict[str, float]:
    """Per kmol of C44, 10 significant digits; SCK, NCK, COKE and H2 then close S, N, C and H."""
    key = feed["C44"] / MW["C44"]
    nu = {c: -m / MW[c] / key for c, m in feed.items()}
    for p in products.values():
        nu.update({c: m / MW[c] / key for c, m in p.items()})
    nu = {c: float(f"{v:.10g}") for c, v in nu.items()}
    nu["C44"] = -1.0

    def atoms(el: str, skip: str) -> float:
        return sum(v * FORMULA[c].get(el, 0) for c, v in nu.items() if c != skip)

    nu["SCK"] = -atoms("S", "SCK")
    nu["NCK"] = -atoms("N", "NCK")
    nu["COKE"] = -atoms("C", "COKE") / 2
    nu["H2"] = -atoms("H", "H2") / 2
    return nu


def formation() -> dict[str, float]:
    ids = [c for c in COMP if "ideal_gas" not in COMP[c]]
    consts, _ = ChemicalConstantsPackage.from_IDs([COMP[c]["cas"] for c in ids])
    hf = dict(zip(ids, consts.Hfgs))
    hf.update({c: COMP[c]["ideal_gas"]["dHf_298"] for c in COMP if "ideal_gas" in COMP[c]})
    return hf


def coke_formation(coke: dict[str, float], hf: dict[str, float], hf_so2: float) -> float:
    """kJ/kmol of C2H from the net calorific value of the whole dry coke (N to N2, S to SO2)."""
    kmol = {c: m / MW[c] for c, m in coke.items()}
    burnt = kmol["COKE"] * (2 * hf["CO2"] + 0.5 * hf["H2O"]) + kmol["SCK"] * hf_so2
    return (LHV_COKE * sum(coke.values()) + burnt) / kmol["COKE"]


def main() -> None:
    y = tulsa()
    print("yields, wt% of feed:", {k: round(v, 2) for k, v in y.items()}, "sum", round(sum(y.values()), 6))
    print("after Gary et al. (comparison):", {k: round(v, 2) for k, v in gary().items()})
    print(f"C5+ liquid, wt% of feed: {liquid(y):.2f}; at {REPORTED_PSIG:.0f} psig "
          f"{liquid(tulsa(p=REPORTED_PSIG)):.2f}, at 35 and 45 psig {liquid(tulsa(p=35)):.2f} and "
          f"{liquid(tulsa(p=45)):.2f}; comparison: reported at {REPORTED_PSIG:.0f} psig",
          {k: round(reported_liquid(k), 2) for k in REPORTED_LIQUID}, f"after Gary et al. {liquid(gary()):.2f}")
    feed, prod = slate()
    s1 = {c: round(m / 1000, 9) for c, m in feed.items()}
    if target := os.environ.get("BALANCE_OUTPUT"):
        out = {"S1": {"composition": {"values": s1, "basis": "mass_fraction"}}}
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}", "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1), encoding="utf-8")
    print("feed mass fractions:", s1)
    print("feed wt%:", {el: round(element(feed, el) / 10, 3) for el in "CHSN"})
    for name, p in prod.items():
        tot = sum(p.values())
        print(f"{name}: {tot:.3f} kg/t;", {el: round(100 * element(p, el) / tot, 2) for el in "CHSN"},
              {c: round(m, 4) for c, m in p.items()})
    print(f"coke hydrogen: analysis {100 * H_COKE:.2f} wt% (SRC-5)")
    print("gas oils together: wt% H", round(100 * (element(prod["lcgo"], "H") + element(prod["hcgo"], "H"))
          / (sum(prod["lcgo"].values()) + sum(prod["hcgo"].values())), 2))
    nu = stoichiometry(feed, prod)
    print("COK: {" + ", ".join(f'"{c}": {v!r}' for c, v in nu.items()) + "}")
    for el in "CHSN":
        print(f"  atoms {el} created: {sum(v * FORMULA[c].get(el, 0) for c, v in nu.items()):+.1e}")
    x44 = round(feed["C44"] / 1000, 9) / MW["C44"]
    for c in feed:
        n0 = round(feed[c] / 1000, 9) / MW[c]
        print(f"  leftover {c}: {(n0 + nu[c] * x44) / n0:+.2e} of its feed")
    hf = formation()
    so2 = ChemicalConstantsPackage.from_IDs(["7446-09-5"])[0].Hfgs[0]
    print(f"coke matrix formation enthalpy {coke_formation(prod['coke'], hf, so2):.0f} kJ/kmol of C2H")
    dh = sum(v * hf[c] for c, v in nu.items())
    print(f"heat of reaction (materials.yaml's coke) {dh:.0f} kJ/kmol of C44, "
          f"{dh * feed['C44'] / MW['C44'] / 1000:.1f} kJ/kg of feed, ideal gas, 298.15 K")


if __name__ == "__main__":
    main()
