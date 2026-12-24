"""What core cannot calculate in the plastic pyrolysis plant (DESIGN.md D-004 to D-010).

`cheme process propagate --fill` solves the material balance of process/flowsheet.yaml: the
feeds, the combustion air (a design specification for the O2 of the flue gas), the wax reflux
loop (a tear), the conversion steps of the extruder, the kiln, the caustic scrubber and the
furnace, the component separators and the fuel-gas splitter. This script gives what core
cannot:

- the stoichiometry of the cracking lumps (CRACK_PE, CRACK_PP, CRACK_WAX in
  process/reactions.yaml): the polyolefin's carbon and hydrogen shared between the
  non-condensable gas (its hydrocarbon composition from Petrik et al. 2024, Table 2) and the oil
  lump C16H27 so that the raw oil is 69 % of the dry feed (JRC 2026, Annex A.5), D-005; core has
  no yield model for a polymer cracked to a distribution (L-1);
- the caustic and the scrubber water (S16, S17) from the HCl the chlorine balance gives (D-007);
- the energy side, which core cannot do for lumps without property data (L-2): the extruder's
  melting energy, the kiln's heat demand (JRC 2026 / Netsch et al. 2024: 10 % of the feed's
  calorific value in real reactors, D-008), the fuel gas fired for it at the furnace's
  flue-gas exit temperature with the air preheater (the fuel-gas split of S401), the dryer's
  heat from the flue gas, the condensers and the char cooler, and the electricity (D-009).

Heating values: the polymers and the oil lump by the Channiwala and Parikh (2002) correlation
(as the Tier 1 entry); the gases from the ideal-gas formation enthalpies of chemicals 1.5.2
(Hfg). Gas enthalpies: thermo 0.6.1 HeatCapacityGas (ideal gas). The oil and wax lumps take the
heat capacities and heats of vaporisation of n-hexadecane and n-triacontane (thermo 0.6.1) as
ASSUMED surrogates. Single facts with the method named (library ADR 0037), DESIGN.md SRC list.

Run: cheme run scripts/balance.py (prints the table; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import os
from pathlib import Path

from chemicals import Hfg
from thermo import Chemical, HeatCapacityGas

T0 = 298.15

# ---------------------------------------------------------------- atomic and molar masses
# IUPAC 2021 abridged standard atomic weights, as core's chemistry/formulas.py
AW = {"C": 12.011, "H": 1.008, "O": 15.999, "N": 14.007, "Cl": 35.45, "Ar": 39.948,
      "Si": 28.085, "Na": 22.990}
FORMULA = {
    "H2O": {"H": 2, "O": 1}, "PEU": {"C": 2, "H": 4}, "PPU": {"C": 3, "H": 6},
    "PET": {"C": 10, "H": 8, "O": 4}, "PVC": {"C": 2, "H": 3, "Cl": 1}, "PVCR": {"C": 2, "H": 2},
    "ASH": {"Si": 1, "O": 2}, "OIL": {"C": 16, "H": 27}, "WAX": {"C": 30, "H": 60},
    "BZA": {"C": 7, "H": 6, "O": 2}, "OCL": {"C": 4, "H": 5, "Cl": 1}, "CHR": {"C": 1},
    "H2": {"H": 2}, "CH4": {"C": 1, "H": 4}, "C2H4": {"C": 2, "H": 4}, "C2H6": {"C": 2, "H": 6},
    "C3H6": {"C": 3, "H": 6}, "C3H8": {"C": 3, "H": 8}, "CO2": {"C": 1, "O": 2},
    "HCL": {"H": 1, "Cl": 1}, "N2": {"N": 2}, "O2": {"O": 2}, "AR": {"Ar": 1},
    "NAOH": {"Na": 1, "O": 1, "H": 1}, "NACL": {"Na": 1, "Cl": 1},
}
MM = {k: sum(AW[e] * n for e, n in f.items()) for k, f in FORMULA.items()}
GASES = ["H2", "CH4", "C2H4", "C2H6", "C3H6", "C3H8"]
CAS = {"H2": "1333-74-0", "CH4": "74-82-8", "C2H4": "74-85-1", "C2H6": "74-84-0",
       "C3H6": "115-07-1", "C3H8": "74-98-6", "CO2": "124-38-9", "H2O": "7732-18-5",
       "N2": "7727-37-9", "O2": "7782-44-7", "AR": "7440-37-1", "HCL": "7647-01-0"}

# ---------------------------------------------------------------- design inputs (DESIGN.md)
FEED = 5000.0  # kg/h of bales as received, D-002 (40 kt/a in 8000 h)
X_FEED = {"H2O": 0.05, "PEU": 0.635, "PPU": 0.255, "PET": 0.03, "PVC": 0.01, "ASH": 0.02}  # D-003
W_DRIED = 0.005  # mass fraction of water left after the dryer, ASSUMED (D-004)
Y_OIL = 0.69  # kg raw oil per kg dry feed to the pyrolysis, JRC 2026 Annex A.5 (D-005)
# non-condensable gas of Petrik et al. 2024, Table 2 (unwashed DKR-350, wt%): its hydrocarbons
GAS_WT = {"H2": 2.23, "CH4": 9.99, "C2H4": 15.62, "C2H6": 3.58, "C3H6": 30.86, "C3H8": 4.16}
X_DHC_EXT = 0.90  # PVC dehydrochlorinated in the extruder's degassing zone, ASSUMED (D-006)
X_OCL = 0.40  # of the PVC reaching the kiln, to organic chlorides in the oil (2 % of the Cl), ASSUMED
A_WAX = 0.25  # polyolefin to wax in one pass, ASSUMED (D-005)
X_WAX = 0.60  # wax cracked per pass in the kiln, ASSUMED (D-005)
N2_PURGE = 50.0  # kg/h inerting nitrogen (10 kg/t feed), ASSUMED (D-006)
X_NEUT = 0.999  # HCl neutralised in the scrubber, ASSUMED (D-007)
NAOH_EXCESS = 1.02  # NaOH per HCl in, the pH-controlled dosing margin, ASSUMED (D-007)
W_NACL = 0.08  # NaCl mass fraction of the scrubber bleed, ASSUMED (D-007)
O2_FLUE = 0.03  # mol O2 per mol wet flue gas (design specification), ASSUMED (D-008)
AIR = {"N2": 0.78084, "O2": 0.209476, "AR": 0.009684}  # dry air, chemicals/chemicals.yaml air

T_KILN = 748.15  # K, 475 degC, D-004
T_MELT = 573.15  # K, extruder outlet, ASSUMED (D-006)
T_HOT = 573.15  # K, hot condenser outlet (wax knock-out), ASSUMED (D-005)
T_COLD = 313.15  # K, oil condenser outlet, ASSUMED (D-005)
T_CHAR = 333.15  # K, char cooler outlet, ASSUMED (D-006)
T_FLUE_KILN = 873.15  # K, flue gas leaving the kiln's heating jacket, ASSUMED (D-008)
T_AIR = 573.15  # K, combustion air after the preheater, ASSUMED (D-008)
F_PRACTICAL = 0.10  # heat to the plastic in real reactors / feed LHV (JRC 2026, Netsch 2024), D-008
F_THEORY = 0.05  # theoretical (4 to 6 %), printed for comparison only
F_WALL = 0.02  # furnace casing loss of the fired heat, ASSUMED (D-008)
ETA_DRYER = 0.70  # dryer: evaporation heat over heat supplied, ASSUMED (D-004)
# extruder: polyethylene-1's polymer data (ASSUMED there, Wikipedia HDPE), applied to the dry feed
CP_SOLID, CP_MELTPOL, H_FUSION, T_FUSION = 2.3, 2.6, 188.6, 408.15
ETA_DRIVE = 0.93  # extruder motor and gearbox, ASSUMED (as polyethylene-1)
E_SHRED = 0.077  # kWh per kg processed waste, shredding, Petrik et al. 2024 (D-009)
E_OTHER = 20.0  # kWh per t of feed: kiln drive, conveyors, pumps, fans, scrubber, ASSUMED (D-009)
CP_CHAR = 1.0  # kJ/(kg K) char and inerts, ASSUMED (D-006)


def elements(comp: dict[str, float]) -> dict[str, float]:
    """kmol of each element in a kmol/h composition."""
    out: dict[str, float] = {}
    for k, n in comp.items():
        for e, c in FORMULA[k].items():
            out[e] = out.get(e, 0.0) + c * n
    return out


def kg(comp: dict[str, float]) -> dict[str, float]:
    return {k: v * MM[k] for k, v in comp.items()}


def kmol(comp: dict[str, float]) -> dict[str, float]:
    return {k: v / MM[k] for k, v in comp.items()}


def add(a: dict[str, float], b: dict[str, float], f: float = 1.0) -> dict[str, float]:
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0.0) + f * v
    return out


def react(comp: dict[str, float], stoich: dict[str, float], extent: float) -> dict[str, float]:
    return add(comp, stoich, extent)


# ---------------------------------------------------------------- stoichiometry (D-005, D-006)
def crack_coefficients(phi: float) -> dict[str, float]:
    """1 kmol PEU (C2H4) -> oil lump C16H27 + the gas of Petrik et al. 2024 Table 2 (hydrocarbons).

    phi is the oil's mass share of the polyolefin. The gas's mass is (1 - phi) of the unit; the
    oil takes the carbon left; H2 closes the hydrogen balance (it absorbs the rounding of the
    lump's integer formula).
    """
    # exact decimals: the gas coefficients rounded to 6 places, then OIL = (2 - C_gas) / 16 and
    # H2 = (4 - H_rest - 27 OIL) / 2 are terminating decimals, so the element balance is exact
    from decimal import Decimal

    m_unit = MM["PEU"]
    tot = sum(GAS_WT.values())
    gas = {k: Decimal(str(round((1.0 - phi) * m_unit * w / tot / MM[k], 6))) for k, w in GAS_WT.items() if k != "H2"}
    c_gas = sum(gas[k] * FORMULA[k]["C"] for k in gas)
    n_oil = (Decimal(2) - c_gas) / Decimal(16)
    h_rest = Decimal(4) - sum(gas[k] * FORMULA[k]["H"] for k in gas) - Decimal(27) * n_oil
    out = {"PEU": Decimal(-1), "OIL": n_oil, "H2": h_rest / Decimal(2), **gas}
    return out


def rounded(st: dict) -> dict[str, float]:
    return {k: float(v) for k, v in st.items()}


def scaled(st: dict, key: str, f: str) -> dict[str, float]:
    from decimal import Decimal

    out = {k: v * Decimal(f) for k, v in st.items() if k != "PEU"}
    out[key] = Decimal(-1)
    return rounded(out)


R_DHC = {"PVC": -1.0, "HCL": 1.0, "PVCR": 1.0}             # extruder
R_DHC_CHAR = {"PVC": -1.0, "HCL": 1.0, "CHR": 2.0, "H2": 1.0}  # kiln
R_OCL = {"PVC": -2.0, "OCL": 1.0, "HCL": 1.0}
R_PVCR = {"PVCR": -1.0, "CHR": 2.0, "H2": 1.0}
R_PET = {"PET": -1.0, "BZA": 1.0, "CO2": 1.0, "CHR": 2.0, "H2": 1.0}
R_NEUT = {"HCL": -1.0, "NAOH": -1.0, "NACL": 1.0, "H2O": 1.0}
R_COMB = {
    "H2": {"H2": -1.0, "O2": -0.5, "H2O": 1.0},
    "CH4": {"CH4": -1.0, "O2": -2.0, "CO2": 1.0, "H2O": 2.0},
    "C2H4": {"C2H4": -1.0, "O2": -3.0, "CO2": 2.0, "H2O": 2.0},
    "C2H6": {"C2H6": -1.0, "O2": -3.5, "CO2": 2.0, "H2O": 3.0},
    "C3H6": {"C3H6": -1.0, "O2": -4.5, "CO2": 3.0, "H2O": 3.0},
    "C3H8": {"C3H8": -1.0, "O2": -5.0, "CO2": 3.0, "H2O": 4.0},
}


# ---------------------------------------------------------------- heating values (MJ/kg)
def lhv_cp(f: dict[str, float], ash_like: float = 0.0) -> float:
    """Channiwala and Parikh (2002) HHV less the latent heat of the water formed (2.442 MJ/kg)."""
    m = sum(AW[e] * n for e, n in f.items())
    w = {e: AW[e] * n / m * 100 for e, n in f.items()}
    a = sum(v for e, v in w.items() if e not in ("C", "H", "O", "N", "S")) + ash_like
    hhv = 0.3491 * w.get("C", 0) + 1.1783 * w.get("H", 0) - 0.1034 * w.get("O", 0) \
        - 0.0151 * w.get("N", 0) - 0.0211 * a
    return hhv - 2.442 * 8.936 * w.get("H", 0) / 100


def lhv_hfg(k: str) -> float:
    """LHV from the ideal-gas formation enthalpies (water as vapour), MJ/kg."""
    st = R_COMB[k]
    dh = sum(v * Hfg(CAS[c]) for c, v in st.items())  # J/mol of fuel
    return -dh / 1000.0 / MM[k]


LHV = {"PEU": lhv_cp(FORMULA["PEU"]), "PPU": lhv_cp(FORMULA["PPU"]), "PET": lhv_cp(FORMULA["PET"]),
       "PVC": lhv_cp(FORMULA["PVC"]), "PVCR": lhv_cp(FORMULA["PVCR"]), "OIL": lhv_cp(FORMULA["OIL"]),
       "WAX": lhv_cp(FORMULA["WAX"]), "BZA": lhv_cp(FORMULA["BZA"]), "OCL": lhv_cp(FORMULA["OCL"]),
       "CHR": -Hfg(CAS["CO2"]) / 1000.0 / MM["CHR"], "ASH": 0.0, "H2O": 0.0, "CO2": 0.0,
       "HCL": 0.0, "N2": 0.0, "NAOH": 0.0, "NACL": 0.0,
       **{k: lhv_hfg(k) for k in GASES}}


def lhv_mix(m: dict[str, float]) -> float:
    """kW (LHV) of a kg/h composition."""
    return sum(v * LHV[k] for k, v in m.items()) / 3.6


# ---------------------------------------------------------------- gas enthalpies
_CPG = {k: HeatCapacityGas(CASRN=CAS[k], MW=MM[k]) for k in CAS}
_SUR = {"OIL": Chemical("hexadecane"), "WAX": Chemical("triacontane"), "BZA": Chemical("benzoic acid"),
        "OCL": Chemical("chloroprene")}
for k, c in _SUR.items():
    _CPG[k] = HeatCapacityGas(CASRN=c.CAS, MW=c.MW)


def h_gas(k: str, t: float) -> float:
    """kJ/kg of an ideal gas from 298.15 K."""
    mw = _SUR[k].MW if k in _SUR else MM[k]
    return _CPG[k].T_dependent_property_integral(T0, t) / mw


def h_stream(m: dict[str, float], t: float) -> float:
    """kW, ideal-gas enthalpy from 298.15 K of a kg/h gas."""
    return sum(v * h_gas(k, t) for k, v in m.items() if v) / 3600.0


def solve_t(m: dict[str, float], h_kw: float, lo: float = 298.15, hi: float = 2500.0) -> float:
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if h_stream(m, mid) > h_kw:
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi)


def condense(k: str, m: float, t_in: float, t_out: float) -> float:
    """kW: vapour cooled to its normal boiling point, condensed, the liquid cooled (surrogate)."""
    c = _SUR[k]
    tb = c.Tb
    hv = c.Hvap_Tb / 1000.0  # kJ/kg
    cpl = c.HeatCapacityLiquid.T_dependent_property_integral(t_out, min(tb, 700.0)) / c.MW / (min(tb, 700.0) - t_out)
    if t_out >= tb:  # stays vapour
        return m * (h_gas(k, t_in) - h_gas(k, t_out)) / 3600.0
    return m * (h_gas(k, t_in) - h_gas(k, tb) + hv + cpl * (tb - t_out)) / 3600.0


# ---------------------------------------------------------------- the balance
def balance() -> dict:
    feed_kg = {k: FEED * x for k, x in X_FEED.items()}
    dry = FEED - feed_kg["H2O"]
    water_left = dry * W_DRIED / (1.0 - W_DRIED)
    evap = feed_kg["H2O"] - water_left
    # extruder: dehydrochlorination, the vent takes the water and the HCl
    melt = kmol({**feed_kg, "H2O": water_left})
    melt = react(melt, R_DHC, X_DHC_EXT * melt["PVC"])
    vent = {"H2O": melt.pop("H2O"), "HCL": melt.pop("HCL")}
    # kiln (one pass, the wax reflux from the loop's steady state)
    pvc_k = melt["PVC"]
    ocl = 0.5 * X_OCL * pvc_k  # kmol OCL
    bza = melt["PET"]
    oil_target = Y_OIL * dry
    oil_po = oil_target - bza * MM["BZA"] - ocl * MM["OCL"]
    po = feed_kg["PEU"] + feed_kg["PPU"]
    phi = oil_po / po
    st_dec = crack_coefficients(phi)
    st_pe = rounded(st_dec)
    st_pp = scaled(st_dec, "PPU", "1.5")
    st_wax = scaled(st_dec, "WAX", "15")
    wax_make = A_WAX * (melt["PEU"] / 15.0 + melt["PPU"] / 10.0)  # kmol WAX/h
    wax_in = wax_make / X_WAX  # steady state of the reflux (the tear)
    k_in = add(melt, {"WAX": wax_in, "N2": N2_PURGE / MM["N2"]})
    out = dict(k_in)
    out = react(out, st_pe, (1 - A_WAX) * k_in["PEU"])
    out = react(out, {"PEU": -1.0, "WAX": 1 / 15.0}, A_WAX * k_in["PEU"])
    out = react(out, st_pp, (1 - A_WAX) * k_in["PPU"])
    out = react(out, {"PPU": -1.0, "WAX": 1 / 10.0}, A_WAX * k_in["PPU"])
    out = react(out, st_wax, X_WAX * k_in["WAX"])
    out = react(out, R_PET, k_in["PET"])
    out = react(out, R_OCL, 0.5 * X_OCL * k_in["PVC"])
    out = react(out, R_DHC_CHAR, (1 - X_OCL) * k_in["PVC"])
    out = react(out, R_PVCR, k_in["PVCR"])
    out = {k: v for k, v in out.items() if abs(v) > 1e-12}
    solids = {k: out.pop(k) for k in ("CHR", "ASH")}
    wax_out = out.pop("WAX")
    oil = {k: out.pop(k) for k in ("OIL", "BZA", "OCL")}
    gas = out  # H2, CH4, C2H4, C2H6, C3H6, C3H8, CO2, HCL, N2
    # scrubber: vent and gas, caustic 50 wt% and water to a bleed of W_NACL
    hcl_in = gas.get("HCL", 0.0) + vent["HCL"]
    naoh = NAOH_EXCESS * hcl_in
    m_naoh_sol = naoh * MM["NAOH"] / 0.5
    s_in = add(add(gas, vent), {"NAOH": naoh, "H2O": 0.5 * m_naoh_sol / MM["H2O"]})
    s_out = react(s_in, R_NEUT, X_NEUT * hcl_in)
    m_nacl = s_out["NACL"] * MM["NACL"]
    m_bleed = m_nacl / W_NACL
    water_bleed = m_bleed - m_nacl - s_out["NAOH"] * MM["NAOH"]
    pw = water_bleed - s_out["H2O"] * MM["H2O"]  # make-up water
    brine = {"H2O": water_bleed / MM["H2O"], "NAOH": s_out["NAOH"], "NACL": s_out["NACL"]}
    clean = {k: v for k, v in s_out.items() if k not in ("H2O", "NAOH", "NACL")}
    return {"feed_kg": feed_kg, "dry": dry, "evap": evap, "water_left": water_left, "melt": melt,
            "vent": vent, "k_in": k_in, "wax_in": wax_in, "wax_out": wax_out, "solids": solids,
            "oil": oil, "gas": gas, "clean": clean, "brine": brine, "pw": pw,
            "m_naoh_sol": m_naoh_sol, "st_pe": st_pe, "st_pp": st_pp, "st_wax": st_wax, "phi": phi,
            "po": po, "hcl_in": hcl_in}


def energy(b: dict) -> dict:
    dry_kg = {k: v for k, v in b["feed_kg"].items() if k != "H2O"}
    lhv_dry = lhv_mix(dry_kg)  # kW
    dh_melt = CP_SOLID * (T_FUSION - T0) + H_FUSION + CP_MELTPOL * (T_MELT - T_FUSION)  # kJ/kg
    q_melt = b["dry"] * dh_melt / 3600.0  # kW into the melt
    p_extr = q_melt / ETA_DRIVE
    wax_kg = b["wax_in"] * MM["WAX"]
    cw = _SUR["WAX"]
    q_wax = wax_kg * (cw.Hvap_Tb / 1000.0 + h_gas("WAX", T_KILN) - h_gas("WAX", cw.Tb)
                      + 2.9 * (cw.Tb - T_HOT)) / 3600.0  # reflux re-evaporated (liquid cp ASSUMED 2.9)
    q_kiln = F_PRACTICAL * lhv_dry - q_melt + q_wax
    q_theory = F_THEORY * lhv_dry - q_melt + q_wax
    # fuel: the clean gas split; air by the O2 specification; flue leaves the jacket at T_FLUE_KILN
    clean_kg = kg(b["clean"])
    tot = sum(clean_kg.values())
    x = {k: v / tot for k, v in clean_kg.items()}

    def burn(f_kg: float) -> tuple[dict, dict, float]:
        fuel = {k: f_kg * v / MM[k] for k, v in x.items()}  # kmol/h
        o2_need = sum(-R_COMB[k]["O2"] * fuel.get(k, 0.0) for k in R_COMB)
        flue0 = dict(fuel)
        for k in R_COMB:
            flue0 = react(flue0, R_COMB[k], fuel.get(k, 0.0))
        flue0 = {k: v for k, v in flue0.items() if abs(v) > 1e-12}
        # air (kmol) so that O2 / total = O2_FLUE, flue0 holds -o2_need O2
        n_other = sum(v for k, v in flue0.items() if k != "O2")
        a = (O2_FLUE * n_other + o2_need * (1 - O2_FLUE)) / (AIR["O2"] - O2_FLUE)
        flue = add(flue0, {k: a * v for k, v in AIR.items()})
        return fuel, flue, a

    def residual(f_kg: float) -> float:
        fuel, flue, a = burn(f_kg)
        air_kg = {k: a * v * MM[k] for k, v in AIR.items()}
        q_fire = lhv_mix(kg(fuel))
        q_air = h_stream(air_kg, T_AIR)
        return q_fire + q_air - F_WALL * q_fire - q_kiln - h_stream(kg(flue), T_FLUE_KILN)

    lo, hi = 1.0, tot
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        if residual(mid) > 0:
            hi = mid
        else:
            lo = mid
    f_kg = 0.5 * (lo + hi)
    fuel, flue, a = burn(f_kg)
    air_kg = {k: a * v * MM[k] for k, v in AIR.items()}
    flue_kg = kg(flue)
    q_fire = lhv_mix(kg(fuel))
    q_air = h_stream(air_kg, T_AIR)
    h_flue_kiln = h_stream(flue_kg, T_FLUE_KILN)
    t_flame = solve_t(flue_kg, q_fire + q_air)
    h_after_pre = h_flue_kiln - q_air
    t_after_pre = solve_t(flue_kg, h_after_pre)
    # dryer: the water evaporated from 298 K liquid to vapour at 373 K (latent 2442 kJ/kg at 298 K
    # plus the vapour's warming, the LHV basis), over the dryer efficiency
    q_evap = b["evap"] * (2442.0 + h_gas("H2O", 373.15)) / 3600.0
    q_dry = q_evap / ETA_DRYER
    t_stack = solve_t(flue_kg, h_after_pre - q_dry)
    # condensers and char cooler
    vap = {**{k: v * MM[k] for k, v in b["gas"].items()}}
    oil_kg = kg(b["oil"])
    wax_out_kg = b["wax_out"] * MM["WAX"]
    q_hot = h_stream(vap, T_KILN) - h_stream(vap, T_HOT) + sum(
        v * (h_gas(k, T_KILN) - h_gas(k, T_HOT)) for k, v in oil_kg.items()) / 3600.0 \
        + condense("WAX", wax_out_kg, T_KILN, T_HOT)
    q_cold = h_stream(vap, T_HOT) - h_stream(vap, T_COLD) + sum(
        condense(k, v, T_HOT, T_COLD) for k, v in oil_kg.items())
    solids_kg = kg(b["solids"])
    q_char = sum(solids_kg.values()) * CP_CHAR * (T_KILN - T_CHAR) / 3600.0
    p_shred = E_SHRED * FEED
    p_other = E_OTHER * FEED / 1000.0
    # the kiln's own losses: the closing term of the extruder-kiln-condenser section on the LHV
    # basis (298.15 K, water as vapour). In: the dried feed (its water liquid), the extruder's melt
    # heat and the kiln duty; out: the products' LHV, the vent's water vapour, the condensers and
    # the char cooler. The physical demand (reaction, vaporisation, sensible heat) is the rest.
    melt_kg = {k: v for k, v in b["feed_kg"].items() if k != "H2O"}
    lhv_in = lhv_mix(melt_kg) - b["water_left"] * 2442.0 / 3600.0
    vent_h = sum(v * MM[k] * h_gas(k, T_MELT) for k, v in b["vent"].items()) / 3600.0
    lhv_out = lhv_mix(kg(b["oil"])) + lhv_mix(kg(b["gas"])) + lhv_mix(kg(b["solids"]))
    q_phys = lhv_out - lhv_in + vent_h + q_hot + q_cold + q_char  # kW the plastic takes up
    q_kiln_loss = q_kiln + q_melt - q_phys
    return {"q_phys": q_phys, "q_kiln_loss": q_kiln_loss, "lhv_out": lhv_out, "vent_h": vent_h,"lhv_dry": lhv_dry, "q_melt": q_melt, "p_extr": p_extr, "q_wax": q_wax, "q_kiln": q_kiln,
            "q_theory": q_theory, "fuel_kg": f_kg, "fuel": fuel, "air_kg": air_kg, "air_kmol": a,
            "flue_kg": flue_kg, "q_fire": q_fire, "q_air": q_air, "q_wall": F_WALL * q_fire,
            "t_flame": t_flame, "t_after_pre": t_after_pre, "q_dry": q_dry, "q_evap": q_evap,
            "t_stack": t_stack, "q_hot": q_hot, "q_cold": q_cold, "q_char": q_char,
            "p_shred": p_shred, "p_other": p_other, "split_fuel": f_kg / tot, "clean_kg": tot}


def main() -> None:
    b = balance()
    e = energy(b)
    print("stoichiometry (process/reactions.yaml):")
    for name, st in (("CRACK_PE", b["st_pe"]), ("CRACK_PP", b["st_pp"]), ("CRACK_WAX", b["st_wax"])):
        el = elements(st)
        print(f"  {name}: {st}; element residual {{{', '.join(f'{k}: {v:.2e}' for k, v in el.items())}}}")
    print(f"  oil share of the polyolefin phi {b['phi']:.6f}; H2 from the closure {b['st_pe']['H2']:.8f} kmol per kmol PEU "
          f"(source composition {(1 - b['phi']) * MM['PEU'] * GAS_WT['H2'] / sum(GAS_WT.values()) / MM['H2']:.8f})")
    print(f"feed {FEED:.0f} kg/h, dry {b['dry']:.1f}; dryer evaporates {b['evap']:.2f} kg/h, leaves {b['water_left']:.2f}")
    print(f"extruder vent: " + ", ".join(f"{k} {v * MM[k]:.3f}" for k, v in b["vent"].items()) + " kg/h")
    print(f"wax reflux {b['wax_in'] * MM['WAX']:.2f} kg/h (kiln outlet {b['wax_out'] * MM['WAX']:.2f})")
    oil_kg = kg(b["oil"])
    m_oil = sum(oil_kg.values())
    print(f"oil {m_oil:.2f} kg/h = {m_oil / b['dry']:.4f} kg/kg dry, {m_oil / FEED:.4f} kg/kg as received: "
          + ", ".join(f"{k} {v:.3f}" for k, v in oil_kg.items()))
    cl_oil = oil_kg["OCL"] * AW["Cl"] / MM["OCL"]
    print(f"  Cl in the oil {cl_oil / m_oil * 1e6:.0f} mg/kg; O in the oil {oil_kg['BZA'] * 2 * AW['O'] / MM['BZA'] / m_oil * 100:.3f} wt%")
    gas_kg = kg(b["gas"])
    m_gas = sum(gas_kg.values())
    print(f"gas from the condensers {m_gas:.2f} kg/h: " + ", ".join(f"{k} {v:.3f}" for k, v in gas_kg.items()))
    solids_kg = kg(b["solids"])
    print(f"char {sum(solids_kg.values()):.2f} kg/h ({sum(solids_kg.values()) / b['dry'] * 100:.2f} % of dry feed): "
          + ", ".join(f"{k} {v:.3f}" for k, v in solids_kg.items()))
    print(f"HCl to the scrubber {b['hcl_in'] * MM['HCL']:.3f} kg/h; caustic 50 wt% {b['m_naoh_sol']:.3f} kg/h; "
          f"make-up water {b['pw']:.3f} kg/h; bleed " + ", ".join(f"{k} {v * MM[k]:.3f}" for k, v in b["brine"].items()))
    clean_kg = kg(b["clean"])
    print(f"clean gas {e['clean_kg']:.2f} kg/h, LHV {lhv_mix(clean_kg) * 3.6 / e['clean_kg']:.2f} MJ/kg; fuel split {e['split_fuel']:.6f} "
          f"({e['fuel_kg']:.2f} kg/h fired, {e['clean_kg'] - e['fuel_kg']:.2f} exported)")
    print(f"feed LHV (dry) {e['lhv_dry']:.1f} kW = {e['lhv_dry'] * 3.6 / b['dry']:.3f} MJ/kg dry")
    print(f"extruder: melt heat {e['q_melt']:.1f} kW, drive {e['p_extr']:.1f} kW; wax reflux re-evaporation {e['q_wax']:.1f} kW")
    print(f"kiln duty {e['q_kiln']:.1f} kW (theoretical 5 % reading: {e['q_theory']:.1f} kW)")
    print(f"fired {e['q_fire']:.1f} kW = {e['q_fire'] / e['lhv_dry'] * 100:.2f} % of the feed LHV "
          f"({(e['q_fire'] + e['q_melt']) / e['lhv_dry'] * 100:.2f} % with the extruder's melt heat); air {sum(e['air_kg'].values()):.1f} kg/h "
          f"({e['air_kmol']:.4f} kmol/h), preheat {e['q_air']:.1f} kW; wall loss {e['q_wall']:.1f} kW; flame {e['t_flame']:.1f} K")
    print(f"flue {sum(e['flue_kg'].values()):.1f} kg/h: " + ", ".join(f"{k} {v:.3f}" for k, v in e["flue_kg"].items()))
    print(f"flue after preheater {e['t_after_pre']:.2f} K; dryer heat {e['q_dry']:.1f} kW (evaporation {e['q_evap']:.1f}); stack {e['t_stack']:.2f} K")
    print(f"condensers: hot {e['q_hot']:.1f} kW, oil {e['q_cold']:.1f} kW; char cooler {e['q_char']:.1f} kW")
    p_tot = e["p_shred"] + e["p_extr"] + e["p_other"]
    print(f"electricity: shredder {e['p_shred']:.1f}, extruder {e['p_extr']:.1f}, other {e['p_other']:.1f} kW; "
          f"total {p_tot:.1f} kW = {p_tot / FEED * 1000:.1f} kWh/t feed = {p_tot / m_oil * 1000:.1f} kWh/t oil")
    print(f"the plastic's physical heat demand (reaction, vaporisation, sensible heat to the condensers, from the "
          f"model's LHVs) {e['q_phys']:.1f} kW = {e['q_phys'] / e['lhv_dry'] * 100:.2f} % of the feed LHV "
          f"(Netsch et al. 2024 via JRC 2026: 4 to 6 %); kiln losses (closing term) {e['q_kiln_loss']:.1f} kW")
    # energy closure of the plant (kW, LHV basis, 298.15 K, water as vapour)
    gx = {k: v * (1 - e["split_fuel"]) for k, v in clean_kg.items()}
    e_in = e["lhv_dry"] - FEED * X_FEED["H2O"] * 2442.0 / 3600.0 + p_tot
    out = (lhv_mix(oil_kg) + lhv_mix(gx) + lhv_mix(solids_kg) + h_stream(e["flue_kg"], e["t_stack"])
           + e["q_hot"] + e["q_cold"] + e["q_char"] + e["q_wall"] + e["q_kiln_loss"] + e["vent_h"]
           + e["q_dry"] - e["q_evap"] + b["evap"] * h_gas("H2O", 373.15) / 3600.0
           + e["p_shred"] + e["p_other"] + e["p_extr"] - e["q_melt"])
    print(f"LHV: oil {lhv_mix(oil_kg):.1f}, export gas {lhv_mix(gx):.1f}, char {lhv_mix(solids_kg):.1f} kW; "
          f"stack {h_stream(e['flue_kg'], e['t_stack']):.1f} kW")
    print(f"plant energy closure: in {e_in:.1f} kW, out {out:.1f} kW, difference {e_in - out:.2f} kW "
          "(the scrubber's neutralisation heat and the vent's cooling in the scrubber not counted)")
    print(f"D101 vapour recovery H2O {b['evap'] / (FEED * X_FEED['H2O']):.9f}; S401 split fuel {e['split_fuel']:.9f}")

    r = lambda v, n=2: round(v, n)  # noqa: E731
    result: dict[str, dict] = {
        "S21": {"flow": r(b["m_naoh_sol"], 3)},
        "S22": {"flow": r(b["pw"], 3)},
        "S31": {"temperature": r(e["t_after_pre"])},
        "S32": {"temperature": r(e["t_stack"])},
        "Q1": {"duty": r(e["p_shred"], 1)},
        "Q2": {"duty": r(e["p_extr"], 1)},
        "Q3": {"duty": r(e["p_other"], 1)},
        "Q4": {"duty": r(e["q_kiln"], 1)},
        "Q5": {"duty": r(e["q_wall"], 1)},
        "Q6": {"duty": r(e["q_air"], 1)},
        "Q7": {"duty": r(e["q_dry"], 1)},
        "Q8": {"duty": r(e["q_hot"], 1)},
        "Q9": {"duty": r(e["q_cold"], 1)},
        "Q10": {"duty": r(e["q_char"], 1)},
        "Q11": {"duty": r(e["q_kiln_loss"], 1)},
    }
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": result}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
