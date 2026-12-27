"""Mass, element and heat balance of the anthraquinone train (DESIGN.md D-003 to D-008).

An independent hand balance on one kmol of phthalic anhydride, scaled to the capacity. It supplies
what core does not solve: the feeds that make the capacity, and the duties that need the heats of
hydrolysis and dilution. The flowsheet's other flows are solved by `cheme process propagate` from
those feeds, the reactions and the ASSUMED recoveries; the script repeats that solution, so a
difference between the two shows. It prints the element balance over the whole plant.

Run: cheme run scripts/balance.py (writes the balance-output JSON of the library's ADR 0027 when
BALANCE_OUTPUT names a file). Python standard library only. Flows kg/h, year averages.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

CAPACITY = 2_500_000.0 / 7920.0  # kg/h of dried product, 2500 t/a in 7920 h (D-002, ASSUMED)
MW = {"PA": 148.117, "BZ": 78.114, "ALCL3": 133.332, "CPX": 456.437, "HCL": 36.458, "OBB": 226.231,
      "PHA": 166.132, "ALS": 342.132, "H2SO4": 98.072, "H2O": 18.015, "AQ": 208.216, "NAOH": 39.997,
      "NAOBB": 248.213, "NA2SO4": 142.036, "N2": 28.014}
ATOMS = {"PA": "C8H4O3", "BZ": "C6H6", "ALCL3": "Al1Cl3", "CPX": "C14H9Al2Cl5O3", "HCL": "H1Cl1",
         "OBB": "C14H10O3", "PHA": "C8H6O4", "ALS": "Al2S3O12", "H2SO4": "H2S1O4", "H2O": "H2O1",
         "AQ": "C14H8O2", "NAOH": "Na1O1H1", "NAOBB": "C14H9Na1O3", "NA2SO4": "Na2S1O4", "N2": "N2"}

# ---- charge ratios, mol per mol of phthalic anhydride (D-004) ------------------------------------
R_ALCL3 = 2.15  # SRC-1, background and Example 15
R_BENZENE = 3.5  # charged, fresh and recycled: middle of SRC-1's 3 to 4
R_ACID_TOTAL = 1.51  # SRC-1, background and Example 15: sulfuric acid consumed, both uses
R_ACID_CLOSURE = 0.80  # middle of SRC-1's 0.75 to 0.85 for the ring closure; the rest to hydrolysis
ACID = 0.985  # mass fraction of H2SO4 in sulfuric-acid-1's product
# ---- conversions (D-005) -------------------------------------------------------------------------
X_ACYL = 0.9635  # set so that the overall yield is SRC-1's 0.93 mol per mol (ASSUMED split)
X_CLOSE = 0.9750  # ASSUMED, beside SRC-3's 95.5 and 96.9 %
# ---- water, kg/kg (D-006), ASSUMED -----------------------------------------------------------------
W_HYDROLYSIS = 6.0  # per kg of phthalic anhydride
W_WASH1 = 3.0  # per kg of o-benzoylbenzoic acid formed
W_DROWN = 8.0  # per kg of sulfuric acid (100 %) charged to the ring closure
W_WASH2 = 2.0  # per kg of anthraquinone formed
W_ALKALI = 1.5  # kg of 3 wt% caustic per kg of anthraquinone formed (3 wt%: SRC-2)
W_WASH3 = 3.0  # hot water, per kg of anthraquinone formed
# ---- recoveries of the separators, as process/flowsheet.yaml (D-006), ASSUMED -----------------------
STRIP_LIQUOR = 0.010  # benzene left in the liquor; the nitrogen takes its share, the rest is recycled
CAKE1 = {"OBB": 0.995, "H2O": 0.040, "salts": 0.002}
DRY1 = 0.98
CAKE2 = {"AQ": 0.9975, "OBB": 1.0, "H2O": 0.075, "salts": 0.02}
CAKE3 = {"AQ": 0.9975, "H2O": 0.075, "salts": 0.005}
DRY2 = 0.9975
HCL_ACID = 0.30  # hydrochloric acid made in A-101 (D-007)
# ---- nitrogen and the benzene it carries (D-007) -----------------------------------------------------
P_VENT = 101.325
T_VENT = 288.15  # the off-gas behind the vent condenser E-101
T_TAIL = 303.15  # the absorber's tail gas, 5 K above the cooling water supply, ASSUMED
T_DECANT = 308.15  # H-101's vent behind E-102 and V-101
N2_BATCH = {"R101": 40.0, "D101": 40.0, "M103": 20.0}  # kg per batch, ASSUMED: R-101, H-101, benzene-free vessels
BATCH = 2599.75  # kg of product per batch, process/recipe.yaml

# ---- heats (D-008) -----------------------------------------------------------------------------------
# Formation enthalpies at 298.15 K, kJ/mol: PA, BZ, AQ, AlCl3 as solids or liquid, NIST WebBook (SRC-6);
# PHA: the WebBook value in chemicals 1.5.2 (SRC-7); H2O, HCl gas, Al3+ and Cl-: CODATA (SRC-10).
HF = {"PA": -460.37, "BZ": 49.0, "AQ": -188.5, "ALCL3": -705.63, "PHA": -782.10,
      "H2O": -285.83, "HCL": -92.31, "AL3": -538.4, "CL": -167.08}
HF_OBB = -333.55 - 131.0  # ESTIMATE: gas by Joback's groups (SRC-7) less an ASSUMED sublimation; no measured value found
DH_ACYL = -150.0  # ASSUMED, solids and liquid benzene to the complex and HCl gas (reactions.yaml)
# Formation enthalpies of liquid H2SO4 with n mol of water, kJ/mol at 298.15 K, one JANAF table each (SRC-12):
# H-075 (n = 0), H-092 (1), H-094 (2), H-095 (3), H-096 (4), H-097 (6.5). dilution_constants() fits them.
HF_ACID = {0.0: -813.989, 1.0: -1127.621, 2.0: -1427.100, 3.0: -1720.402, 4.0: -2011.199, 6.5: -2733.261}
# kJ/(kg K) at 298 K, rounded. acid: 98.5 wt%, taken as the pure acid of SRC-12, H-075; acid80: about 80 wt%,
# between the hydrates of H-092 (84.5 wt%) and H-094 (73.1 wt%); the organic solids ASSUMED
# (AQ: SRC-6 has 1.15 at 298 K, more when hot)
CP = {"water": 4.19, "OBB": 1.25, "AQ": 1.25, "acid": 1.42, "acid80": 1.88, "salt": 1.0, "BZ": 1.85}
H_BZ, H_W = 394.0, 2256.0  # kJ/kg, heats of vaporization at the stripping temperature (thermo 0.6.1)
H_BZ_TAIL = 32700.0  # kJ/kmol, benzene condensing in the absorber (process/materials.yaml)
STRIP_WATER = 0.30  # kg of water distilled per kg of benzene, ASSUMED (the azeotrope holds about 0.1)
LOSS = 0.10  # share of steam heat lost, ASSUMED
DRYER_ETA = 0.70  # dryer efficiency, ASSUMED
H_DRY = 2350.0  # kJ/kg of water evaporated at about 335 K
T0, T_R, T_BOIL, T_COOL, T_CLOSE, T_HOT = 298.15, 333.15, 373.15, 303.15, 405.15, 353.15


def add(*streams: dict) -> dict:
    out: dict[str, float] = {}
    for s in streams:
        for k, v in s.items():
            out[k] = out.get(k, 0.0) + v
    return out


def split(s: dict, frac) -> tuple[dict, dict]:
    a = {k: v * frac(k) for k, v in s.items()}
    return a, {k: s[k] - a[k] for k in s}


def react(s: dict, extent: float, nu: dict) -> dict:
    return add(s, {k: extent * n for k, n in nu.items()})


def atoms(name: str) -> dict:
    import re

    return {e: int(n) for e, n in re.findall(r"([A-Z][a-z]?)(\d+)", ATOMS[name])}


def kg(s: dict) -> float:
    return sum(v * MW[k] for k, v in s.items())


def carried(t: float) -> float:
    """kmol of benzene per kmol of dry gas saturated at t K (Raoult's law, vapour pressure of SRC-6)."""
    y = 100.0 * 10 ** (4.01814 - 1203.835 / (t - 53.226)) / P_VENT
    return y / (1 - y)


def dilution_constants() -> tuple[float, float]:
    """Q, B of the heat of mixing Q n/(n + B), kJ per mol of H2SO4 with n mol of liquid water at 298 K.

    Our own fit: the heats follow from HF_ACID and the water's formation enthalpy by Hess, and
    n/heat = (n + B)/Q is a straight line in n, fitted by least squares (D-008).
    """
    pts = [(n, n / (HF_ACID[0.0] + n * HF["H2O"] - h)) for n, h in HF_ACID.items() if n]
    mx, my = (sum(p[i] for p in pts) / len(pts) for i in (0, 1))
    slope = sum((x - mx) * (y - my) for x, y in pts) / sum((x - mx) ** 2 for x, _ in pts)
    return 1 / slope, my / slope - mx


Q_MIX, B_MIX = dilution_constants()


def dilution(n1: float, n2: float) -> float:
    """kJ given off per mol of H2SO4 that goes from n1 to n2 mol of water (298 K, D-008)."""
    return Q_MIX * (n2 / (n2 + B_MIX) - n1 / (n1 + B_MIX))


def solve(n: float) -> tuple[dict, dict]:
    """The streams in kmol/h and the duties in kW for n kmol/h of phthalic anhydride."""
    st: dict[str, dict] = {}
    n2 = {k: v * CAPACITY / BATCH / MW["N2"] for k, v in N2_BATCH.items()}
    hcl = X_ACYL * n
    vent_bz = (hcl + n2["R101"]) * carried(T_VENT)
    tail_bz = n2["R101"] * carried(T_TAIL)  # once the HCl is absorbed, only the nitrogen carries benzene
    charge_bz = R_BENZENE * n
    left_bz = charge_bz - X_ACYL * n - vent_bz
    strip_bz = n2["D101"] * carried(T_DECANT)
    recycle = left_bz * (1 - STRIP_LIQUOR) - strip_bz
    st["S40"], st["S41"], st["S42"] = ({"N2": n2[k]} for k in ("R101", "D101", "M103"))
    st["S1"] = {"BZ": charge_bz - recycle}
    st["S2"] = {"PA": n}
    st["S3"] = {"BZ": recycle}
    st["S5"] = {"ALCL3": R_ALCL3 * n}
    st["S6"] = {"HCL": hcl, "BZ": vent_bz, "N2": n2["R101"]}
    st["S7"] = {"PA": n * (1 - X_ACYL), "BZ": left_bz, "ALCL3": (R_ALCL3 - 2 * X_ACYL) * n, "CPX": X_ACYL * n}
    st["S8"] = {"H2O": hcl * MW["HCL"] * (1 - HCL_ACID) / HCL_ACID / MW["H2O"]}
    st["S9"] = add(st["S8"], {"HCL": hcl})
    st["S10"] = {"BZ": tail_bz, "N2": n2["R101"]}
    st["S43"] = {"BZ": vent_bz - tail_bz}

    def acid(mol: float) -> dict:
        return {"H2SO4": mol, "H2O": mol * MW["H2SO4"] * (1 - ACID) / ACID / MW["H2O"]}

    st["S11"] = acid((R_ACID_TOTAL - R_ACID_CLOSURE) * n)
    st["S12"] = {"H2O": W_HYDROLYSIS * n * MW["PA"] / MW["H2O"]}
    h = add(st["S7"], st["S11"], st["S12"])
    h = react(h, h["CPX"] / 6, {"CPX": -6, "H2SO4": -3, "OBB": 6, "ALCL3": 10, "ALS": 1})
    h = react(h, h["PA"], {"PA": -1, "H2O": -1, "PHA": 1})
    st["S13"] = h
    st["S14"] = {"BZ": strip_bz, "N2": n2["D101"]}
    st["S15"] = dict(h, BZ=left_bz * STRIP_LIQUOR)
    st["S17"] = {"H2O": W_WASH1 * h["OBB"] * MW["OBB"] / MW["H2O"]}
    st["S18"], st["S19"] = split(add(st["S15"], st["S17"]), lambda k: 0.0 if k == "BZ" else CAKE1.get(k, CAKE1["salts"]))
    st["S21"], st["S20"] = split(st["S18"], lambda k: DRY1 if k == "H2O" else 0.0)
    st["S22"] = acid(R_ACID_CLOSURE * n)
    c = add(st["S20"], st["S22"])
    ext = X_CLOSE * c["OBB"]
    st["S23"] = react(c, ext, {"OBB": -1, "AQ": 1, "H2O": 1})
    st["S24"] = {"H2O": W_DROWN * st["S22"]["H2SO4"] * MW["H2SO4"] / MW["H2O"]}
    st["S25"] = add(st["S23"], st["S24"])
    aq = ext * MW["AQ"]
    st["S26"] = {"H2O": W_WASH2 * aq / MW["H2O"]}
    st["S27"], st["S28"] = split(add(st["S25"], st["S26"]), lambda k: CAKE2.get(k, CAKE2["salts"]))
    naoh = 0.03 * W_ALKALI * aq
    st["S29"] = {"NAOH": naoh / MW["NAOH"], "H2O": naoh / MW["H2O"]}
    st["S30"] = {"H2O": (W_ALKALI * aq - 2 * naoh) / MW["H2O"]}
    st["S31"] = add(st["S29"], st["S30"])
    a = add(st["S27"], st["S31"])
    a = react(a, a["OBB"], {"OBB": -1, "NAOH": -1, "NAOBB": 1, "H2O": 1})
    a = react(a, a["H2SO4"], {"H2SO4": -1, "NAOH": -2, "NA2SO4": 1, "H2O": 2})
    st["S32"] = a
    st["S33"] = {"H2O": W_WASH3 * aq / MW["H2O"]}
    st["S34"], st["S35"] = split(add(a, st["S33"]), lambda k: CAKE3.get(k, CAKE3["salts"]))
    st["S37"], st["S36"] = split(st["S34"], lambda k: DRY2 if k == "H2O" else 0.0)
    st["S38"] = add(st["S21"], st["S35"], st["S37"])
    st["S39"] = add(st["S10"], st["S14"], st["S42"])

    # duties, kW
    m = {s: kg(v) for s, v in st.items()}
    comp = {s: {k: v * MW[k] for k, v in d.items()} for s, d in st.items()}
    q: dict[str, float] = {}
    # absorber: -64 kJ/mol integral heat of solution to 30 wt% (ASSUMED), the benzene condensed, the water warmed to 313 K
    q["Q3"] = (hcl * 64000 + st["S43"]["BZ"] * H_BZ_TAIL - m["S8"] * CP["water"] * 15) / 3600

    def n_water(s: str) -> float:
        return st[s]["H2O"] / st[s]["H2SO4"]

    # hydrolysis: Hess over acylation and hydrolysis, the complex by difference; the salts as ions
    route = (HF_OBB + 2 * HF["AL3"] + 5 * HF["CL"] + HF["HCL"]) - (HF["PA"] + HF["BZ"] + 2 * HF["ALCL3"])
    dh_hyd = route - DH_ACYL
    dh_sol = HF["AL3"] + 3 * HF["CL"] - HF["ALCL3"]
    dh_pha = HF["PHA"] - HF["PA"] - HF["H2O"]
    n_hyd = (st["S11"]["H2O"] + st["S12"]["H2O"]) / st["S11"]["H2SO4"]
    heat = 1000 * (dilution(n_water("S11"), n_hyd) * st["S11"]["H2SO4"] - dh_hyd * X_ACYL * n
                   - dh_sol * st["S7"]["ALCL3"] - dh_pha * st["S7"]["PA"])
    q["Q4"] = (heat - (m["S12"] * CP["water"] + m["S11"] * CP["acid"]) * (T_R - T0)) / 3600

    def cp_flow(s: str) -> float:
        rest = m[s] - comp[s].get("H2O", 0) - comp[s].get("BZ", 0)
        return comp[s].get("H2O", 0) * CP["water"] + comp[s].get("BZ", 0) * CP["BZ"] + rest * CP["salt"]

    bz = comp["S3"]["BZ"] + comp["S14"]["BZ"]
    vapour = bz * (H_BZ + STRIP_WATER * H_W)
    q["Q5"] = (cp_flow("S13") * (T_BOIL - T_R) + vapour) / (1 - LOSS) / 3600
    # the benzene the nitrogen keeps is not condensed; its cooling as a gas (0.1 kW) is left out
    q["Q6"] = (vapour - comp["S14"]["BZ"] * H_BZ + bz * STRIP_WATER * CP["water"] * (T_BOIL - T_DECANT)
               + comp["S3"]["BZ"] * CP["BZ"] * (T_BOIL - T_DECANT)) / 3600
    q["Q7"] = cp_flow("S15") * (T_BOIL - T_COOL) / 3600
    q["Q8"] = comp["S21"]["H2O"] * H_DRY / DRYER_ETA / 3600
    q["Q9"] = comp["S21"]["H2O"] * H_DRY / 3600
    # ring closure and drowning, one enthalpy balance on one basis: solids, liquid water and acid of its own
    # strength at 298 K. The reaction and the mixing are taken at 298 K, then the mass S23 is heated
    # (R-201) and cooled (X-201) with the same heat capacities. The acid takes up the water of the
    # reaction in R-201 and the drowning water in X-201; the two heats of dilution add up to the whole.
    # No heat of dissolving the solids in the acid, nor of their precipitation: no value found, and the
    # two would nearly cancel between R-201 and X-201.
    dh_close = HF["AQ"] + HF["H2O"] - HF_OBB
    react_kw = -ext * 1000 * dh_close / 3600
    dil_r = 1000 * st["S22"]["H2SO4"] * dilution(n_water("S22"), n_water("S23")) / 3600
    dil_x = 1000 * st["S22"]["H2SO4"] * dilution(n_water("S23"), n_water("S25")) / 3600
    liquor = comp["S23"]["H2SO4"] + comp["S23"]["H2O"]
    solids = comp["S23"]["AQ"] * CP["AQ"] + comp["S23"]["OBB"] * CP["OBB"]
    cp23 = solids + liquor * CP["acid80"] + (m["S23"] - liquor - comp["S23"]["AQ"] - comp["S23"]["OBB"]) * CP["salt"]
    heat_up = cp23 * (T_CLOSE - T0) / 3600
    q["Q10"] = (heat_up - react_kw - dil_r) / (1 - LOSS)
    q["Q11"] = cp23 * (T_CLOSE - T_COOL) / 3600 + dil_x - m["S24"] * CP["water"] * (T_COOL - T0) / 3600
    left = (cp23 + m["S24"] * CP["water"]) * (T_COOL - T0) / 3600  # in S25 above 298 K
    whole = 1000 * st["S22"]["H2SO4"] * dilution(n_water("S22"), n_water("S25")) / 3600
    assert abs(q["Q10"] * (1 - LOSS) + react_kw + whole - q["Q11"] - left) < 1e-9, "ring closure and drowning"
    q["Q12"] = m["S33"] * CP["water"] * (T_HOT - T0) / (1 - LOSS) / 3600
    q["Q13"] = comp["S37"]["H2O"] * H_DRY / DRYER_ETA / 3600
    q["Q14"] = comp["S37"]["H2O"] * H_DRY / 3600
    st["_heats"] = {"hydrolysis, kJ/mol": dh_hyd, "solution": dh_sol, "closure": dh_close, "R-201 heat-up, kW": heat_up,
                    "reaction": react_kw, "dilution R-201": dil_r, "dilution X-201": dil_x,
                    "A101 tail fraction of benzene": tail_bz / vent_bz, "D101 top fraction": recycle / left_bz,
                    "D101 vent fraction": strip_bz / left_bz}
    return st, q


FEEDS = ("S1", "S2", "S5", "S8", "S11", "S12", "S17", "S22", "S24", "S26", "S29", "S30", "S33", "S40", "S41", "S42")
OUTS = ("S9", "S19", "S28", "S36", "S38", "S39", "S43")


def main() -> None:
    n = CAPACITY / kg(solve(1.0)[0]["S36"])
    st, q = solve(n)
    heats = st.pop("_heats")
    p = kg(st["S36"])
    print(f"phthalic anhydride {n:.5f} kmol/h, product {p:.4f} kg/h; heats and shares {({k: round(v, 6) for k, v in heats.items()})}")
    for sid, s in st.items():
        print(f"{sid:4s} {kg(s):10.4f} kg/h  {kg(s) / p:7.4f} kg/kg  " + ", ".join(f"{k} {v * MW[k]:.3f}" for k, v in s.items() if v > 1e-9))
    inn, out = add(*(st[s] for s in FEEDS)), add(*(st[s] for s in OUTS))
    print(f"mass in {kg(inn):.4f}, out {kg(out):.4f} kg/h")
    for e in ("C", "H", "O", "N", "Al", "Cl", "S", "Na"):
        i, o = (sum(v * atoms(k).get(e, 0) for k, v in x.items()) for x in (inn, out))
        print(f"  {e:2s} in {i:.6f} out {o:.6f} kmol/h")
        assert abs(i - o) < 1e-9 * max(i, 1), e
    print(f"yield {st['S36']['AQ'] / n:.4f} mol/mol; phthalic anhydride {kg(st['S2']) / p:.4f}, benzene {kg(st['S1']) / p:.4f}, "
          f"AlCl3 {kg(st['S5']) / p:.4f} kg/kg; AQ {st['S36']['AQ'] * MW['AQ'] / p:.5f} by mass")
    print(f"heat of mixing of the acid: {Q_MIX:.3f} n/(n + {B_MIX:.4f}) kJ/mol")
    print(f"cakes, kg of water per kg of solid: F-101 {st['S18']['H2O'] * MW['H2O'] / (st['S18']['OBB'] * MW['OBB']):.3f}, "
          f"F-102 {st['S27']['H2O'] * MW['H2O'] / (st['S27']['AQ'] * MW['AQ']):.3f}, F-103 {st['S34']['H2O'] * MW['H2O'] / (st['S34']['AQ'] * MW['AQ']):.3f}")
    for k, v in q.items():
        print(f"{k:4s} {v:9.3f} kW  {v / p:.4f} kWh/kg")
    streams = {s: {"flow": round(kg(st[s]), 4)} for s in FEEDS}
    write_balance_output({"design": {**streams, **{k: {"duty": round(v, 3)} for k, v in q.items()}}})


def write_balance_output(cases: dict) -> None:
    """With BALANCE_OUTPUT set, write the values the flowsheet cites from this script (ADR 0027)."""
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}", "cases": cases}
        Path(target).write_text(json.dumps(doc, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
