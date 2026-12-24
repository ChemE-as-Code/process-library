"""Feed lumps and the lumped cracking reaction of fcc-1 (DESIGN.md D-003 to D-005).

Run: cheme run scripts/yields.py

Derives, and prints, the inputs that process/flowsheet.yaml (stream S1) and
process/reactions.yaml (reaction CRK) carry by hand:

- the feed: the Johan Sverdrup vacuum gas oil (375-565 degC, 1.00 wt% S, SRC-2) on six defined
  surrogate lumps: the sulfur lump (benzo[b]naphtho[2,1-d]thiophene) for the assay's sulfur, the
  hydrocarbon lumps with paraffin = naphthene and monoaromatics : diaromatics = 5 : 3 (ASSUMED),
  their saturate share fitted to 12.5 wt% H (PRELIM Table 8's FCC feed, ASSUMED here, D-003);
- the product slate per t of feed: the lb/day column of the worked example of the Gary et al.
  correlations (Jechura 2019, slide 16, SRC-3), with the feed sulfur split 45 / 50 / 5 between
  H2S, liquid products and coke (REF BREF 3.5.2.1, SRC-1) and the liquid share divided as the
  example's sulfur recovery (5.3 : 17.7 : 13.4, gasoline : LCO : HCO); hydrogen contents of the
  LCO, HCO and coke lumps from PRELIM Table 8 (SRC-4) and the gasoline's aromatics share closing
  the hydrogen balance (D-004);
- the stoichiometry of CRK per kmol of the paraffin lump, element-balanced by construction, and
  its heat of reaction at 298.15 K from ideal-gas formation enthalpies (thermo 0.6.1, SRC-8; coke
  from its calorific value, D-005).

It writes nothing; the values are copied into the two files when the inputs change.
"""

from __future__ import annotations

from pathlib import Path

import yaml
from thermo import ChemicalConstantsPackage

ROOT = Path(__file__).resolve().parents[1]
MATS = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
COMP = {c["id"]: c for c in MATS["components"]}
MW = {c: COMP[c]["molar_mass"] for c in COMP}

# ---------------------------------------------------------------- the worked example (SRC-3), lb/day
EX = {"total": 7915013, "dg": 389994, "C3H8": 113468, "C3H6": 264749, "IC4": 275362, "NC4": 100375,
      "C4H8": 400492, "gaso": 3732025, "lco": 1630520, "hco": 620576, "coke": 387452}
EX_S_LIGHT = 15193                    # lb/day of sulfur in the example's light gases (as H2S)
EX_S_REC = {"gaso": 5.3, "lco": 17.7, "hco": 13.4}   # wt% of the feed sulfur, the example's recovery

S_FEED = 0.0100       # SRC-2: vacuum distillate 375-565 degC, 1.00 wt% S
H_FEED = 0.125        # ASSUMED (D-003): PRELIM Table 8 hydrotreated FCC feed, 12.5 wt% H
SPLIT = {"h2s": 0.45, "liq": 0.50, "coke": 0.05}      # SRC-1 3.5.2.1, approximate ratio 50/45/5
H_TARGET = {"lco": 0.098, "hco": 0.080}                # SRC-4 Table 8, FCC LGO and HGO
DG_SPLIT = {"H2": 0.03, "CH4": 0.35, "C2H4": 0.30, "C2H6": 0.32}   # ASSUMED mass shares (D-004)
OLEFIN_GASO = 0.30    # ASSUMED (D-004): 1-hexene share of the hydrocarbon gasoline
M_S = 32.06


def h_frac(c: str) -> float:
    f = MATS_FORMULA[c]
    return f.get("H", 0) * 1.008 / MW[c]


def parse(formula: str) -> dict[str, int]:
    import re
    out: dict[str, int] = {}
    for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula):
        out[el] = out.get(el, 0) + (int(n) if n else 1)
    return out


MATS_FORMULA = {c: parse(COMP[c]["formula"]) for c in COMP}


def s_frac(c: str) -> float:
    return MATS_FORMULA[c].get("S", 0) * M_S / MW[c]


def two_way(a: str, b: str, total: float, h_needed: float) -> dict[str, float]:
    """Masses of a and b with total mass and hydrogen h_needed (kg)."""
    ha, hb = h_frac(a), h_frac(b)
    ma = (h_needed - hb * total) / (ha - hb)
    return {a: ma, b: total - ma}


def main() -> None:
    per_t = {k: 1000.0 * v / EX["total"] for k, v in EX.items() if k != "total"}
    s_tot = 1000.0 * S_FEED
    # ------------------------------------------------------------ products, kg per t of feed
    prod: dict[str, float] = {}
    prod["H2S"] = s_tot * SPLIT["h2s"] / M_S * MW["H2S"]
    dg_hc = per_t["dg"] - prod["H2S"]
    for c, x in DG_SPLIT.items():
        prod[c] = dg_hc * x
    for c in ("C3H8", "C3H6", "IC4", "NC4", "C4H8"):
        prod[c] = per_t[c]
    s_liq = s_tot * SPLIT["liq"]
    rec = sum(EX_S_REC.values())
    s_of = {k: s_liq * v / rec for k, v in EX_S_REC.items()}
    prod["THI"] = s_of["gaso"] / s_frac("THI")
    prod["BT"] = s_of["lco"] / s_frac("BT")
    prod["DBT"] = s_of["hco"] / s_frac("DBT")
    prod["SCK"] = s_tot * SPLIT["coke"]
    prod["COKE"] = per_t["coke"] - prod["SCK"]
    prod.update(two_way("MN", "DB", per_t["lco"] - prod["BT"],
                        H_TARGET["lco"] * per_t["lco"] - h_frac("BT") * prod["BT"]))
    prod.update(two_way("PYR", "C20", per_t["hco"] - prod["DBT"],
                        H_TARGET["hco"] * per_t["hco"] - h_frac("DBT") * prod["DBT"]))
    # gasoline closes the hydrogen balance
    h_rest = sum(h_frac(c) * m for c, m in prod.items())
    g_hc = per_t["gaso"] - prod["THI"]
    prod["C6H12"] = OLEFIN_GASO * g_hc
    prod.update(two_way("IC8", "TOL", g_hc - prod["C6H12"],
                        1000.0 * H_FEED - h_rest - h_frac("C6H12") * prod["C6H12"]))

    # ------------------------------------------------------------ feed, kg per t
    feed: dict[str, float] = {"BNT": s_tot / s_frac("BNT")}
    rest = 1000.0 - feed["BNT"]
    h_rest_feed = 1000.0 * H_FEED - h_frac("BNT") * feed["BNT"]
    sat_h = 0.5 * (h_frac("C24") + h_frac("PHP"))
    aro_h = (5 * h_frac("ODB") + 3 * h_frac("DN")) / 8
    s_share = (h_rest_feed / rest - aro_h) / (sat_h - aro_h)
    feed["C24"] = feed["PHP"] = 0.5 * s_share * rest
    feed["ODB"] = 5 / 8 * (1 - s_share) * rest
    feed["DN"] = 3 / 8 * (1 - s_share) * rest

    print(f"feed: saturates {100 * s_share * rest / 1000:.2f} wt% of the feed; mass fractions")
    for c, m in feed.items():
        print(f"  {c}: {m / 1000:.9f}")
    for el in ("C", "H", "S"):
        fin = sum(MATS_FORMULA[c].get(el, 0) * m / MW[c] for c, m in feed.items())
        fout = sum(MATS_FORMULA[c].get(el, 0) * m / MW[c] for c, m in prod.items())
        print(f"element {el}: feed {fin:.6f} kmol/t, products {fout:.6f} kmol/t")
    print(f"products, kg/t (sum {sum(prod.values()):.6f}):")
    for c, m in prod.items():
        print(f"  {c}: {m:.4f}")
    g = {c: prod[c] for c in ("C6H12", "IC8", "TOL", "THI")}
    print("gasoline wt%:", {c: round(100 * m / per_t['gaso'], 2) for c, m in g.items()},
          f"H {100 * sum(h_frac(c) * m for c, m in g.items()) / per_t['gaso']:.2f} wt%")

    # ------------------------------------------------------------ stoichiometry per kmol of C24
    key = feed["C24"] / MW["C24"]
    nu = {c: -m / MW[c] / key for c, m in feed.items()}
    nu.update({c: m / MW[c] / key for c, m in prod.items()})
    # rounded to 10 significant digits, then SCK, COKE and H2 recomputed so that S, C and H
    # balance exactly (core checks the element balance to about 1e-9)
    nu = {c: float(f"{v:.10g}") for c, v in nu.items()}

    def atoms(el: str, skip: str) -> float:
        return sum(v * MATS_FORMULA[c].get(el, 0) for c, v in nu.items() if c != skip)

    nu["SCK"] = -atoms("S", "SCK")
    nu["COKE"] = -atoms("C", "COKE") / 4
    nu["H2"] = -atoms("H", "H2") / 2
    print("stoichiometry (per kmol of the paraffin lump C24):")
    print("  {" + ", ".join(f'"{c}": {v!r}' for c, v in nu.items()) + "}")
    for el in ("C", "H", "S"):
        print(f"  atoms {el} created: {sum(v * MATS_FORMULA[c].get(el, 0) for c, v in nu.items()):+.1e}")

    # the leftover of each reactant at full conversion of C24, from the printed (rounded) values
    fr = {c: float(f"{m / 1000:.9f}") for c, m in feed.items()}
    nr = nu
    n24 = fr["C24"] / MW["C24"]
    for c in feed:
        left = fr[c] / MW[c] + nr[c] * n24
        print(f"  leftover {c}: {left / (fr[c] / MW[c]):+.2e} of its feed (must not be negative)")

    # ------------------------------------------------------------ heat of reaction, ideal gas, 298.15 K
    ids = [c for c in nu if COMP[c].get("cas") and "ideal_gas" not in COMP[c]]
    consts, _ = ChemicalConstantsPackage.from_IDs([COMP[c]["cas"] for c in ids])
    hf = dict(zip(ids, consts.Hfgs))
    for c in COMP:
        if "ideal_gas" in COMP[c]:
            hf[c] = COMP[c]["ideal_gas"]["dHf_298"]
    dh = sum(v * hf[c] for c, v in nu.items())
    print(f"heat of reaction {dh:.0f} kJ/kmol of C24; {dh * key / 1000:.1f} kJ per kg of feed (endothermic > 0)")


if __name__ == "__main__":
    main()
