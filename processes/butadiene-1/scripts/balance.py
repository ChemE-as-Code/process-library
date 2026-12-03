"""What core cannot calculate in the butadiene extraction plant (DESIGN.md D-008).

`cheme process propagate --fill` solves the material balance from process/flowsheet.yaml: the
crude C4, the NMP, water and TBC make-ups and the raffinate that dilutes the acetylenes (design
specifications), the six component separators and the two recycles (tears S22 and S10). Core
has no column model and no property package for C4 hydrocarbons in aqueous NMP (DESIGN.md L-1,
L-2). This script reads the propagated streams and gives:

- the temperatures of the condensed products and the column bottoms (bubble and dew points at
  the column pressures), of the compressed recycle gas (S10) and of the lean solvent along its
  heat-recovery chain (S17 to S19);
- every duty: the degasser's LP and MP steam (Q3, Q4) and the rectifier reboiler (QX1), scaled
  per kg of circulating solvent from the conventional design of US 9 744 475 B2 (DESIGN.md
  D-008); the degasser's top cooler (Q5) from the degasser's energy balance; the condensers of
  C-101 and C-102 (Q1, Q2) at an ASSUMED reflux; the propyne and butadiene columns (Q8, Q9,
  QX2, Q10) at the reflux of US 6 337 429 B1's example; the crude C4 vaporiser (QX3); the
  acetylene wash (Q6); the trim cooler (Q7); the compressor (P1) at the specific power of
  US 9 744 475 B2's conventional compressor; the pumps (P2, P3).

Enthalpy basis (an estimate, DESIGN.md D-008, L-2): every component as liquid at 298.15 K is
zero. A liquid (NMP, water, the condensed C4) carries thermo's liquid heat capacity integrated
from 298.15 K. A vapour carries its heat of vaporization at 298.15 K plus its ideal-gas heat
capacity integrated from 298.15 K. A hydrocarbon dissolved in the solvent is a vapour less its
heat of vaporization at 298.15 K: the heat of desorption is taken equal to the heat of
vaporization, and heats of mixing are left out. Vapour-liquid equilibria of the C3/C4
hydrocarbons (bubble and dew points): Raoult's law with thermo's vapour pressures (the
hydrocarbons are close to ideal among themselves; water, NMP and TBC are left out of them).

Run: cheme run scripts/balance.py (prints the table; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import os
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
T0 = 298.15
KCAL = 4.1868  # kJ/kcal
MMKCAL_H = KCAL * 1.0e6 / 3600.0  # kW per 10^6 kcal/h
CAS = {"BD": "106-99-0", "IB": "115-11-7", "B1": "106-98-9", "T2B": "624-64-6", "C2B": "590-18-1",
       "NB": "106-97-8", "IBA": "75-28-5", "PD": "463-49-0", "MA": "74-99-7", "VA": "689-97-4",
       "EA": "107-00-6", "BD12": "590-19-2", "DMA": "503-17-3", "NMP": "872-50-4",
       "H2O": "7732-18-5", "TBC": "98-29-3"}
NONHC = ("NMP", "H2O", "TBC")

# US 9 744 475 B2 (Lummus), Table 1, conventional design (FIG. 1): duties in 10^6 kcal/h on a
# lean solvent of 311 433 kg/h; the recycle compressor 799.2 kW on 31 256 kg/h (D-005, D-008)
REF_SOLVENT = 311433.0
REF_RECTIFIER_REBOILER = 9.588  # rich solvent 76 -> 120 degC, heated by the 150 degC lean solvent
# the "degasser inlet flash" row of Table 1 (22 101 kg/h, 120 -> 104.5 degC): the conventional
# design names no feed heater; booked as the degasser's feed heating on LP steam (ASSUMED medium)
REF_DEGASSER_FEED_HEATER = 1.163
REF_DEGASSER_REBOILER = 9.168  # MP steam
REF_COMPRESSOR_KW = 799.2
REF_COMPRESSOR_FLOW = 31256.0
REF_COMPRESSION_RATIO = 3.42
REF_COMPRESSOR_EFF = 0.76

# design choices, ASSUMED unless a source is named (DESIGN.md D-004 to D-008)
P = {"S2": 500.0, "S3": 430.0, "S7": 500.0, "S25": 700.0, "S26": 720.0, "S27": 420.0, "S30": 450.0}
C101_REFLUX = 0.25  # ASSUMED (D-004)
C102_REFLUX = 0.25  # ASSUMED (D-004)
# US 6 337 429 B1's example: column 160 (propyne) a hydrocarbon back-flow of 6130 kg/h on about
# 6 t/h of crude butadiene (its C4 feed of 15 000 kg/h holds 40 wt% butadiene), column 170 (final)
# 11 197 kg/h on about 5.9 t/h of product (our arithmetic, D-007)
C201_REFLUX_PER_FEED = 1.0
C202_REFLUX = 1.9
PUMP_EFF = 0.65
DP = {  # pressure rises, kPa (D-008)
    "lean": 430.0,  # degasser bottoms (170 kPa(a)) to the washers (600 kPa(a) at the pump)
    "rich": 150.0,  # C-101's bottoms to the rectifier
    "wash": 250.0,
    "raffinate": 570.0,  # to the consumers at 1000 kPa(a)
    "crude": 250.0,  # C-102's condenser to C-201
    "c201_reflux": 200.0,
    "c202_reflux": 200.0,
    "product": 380.0,  # to the spheres at 800 kPa(a)
}


def load():
    flowsheet = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    materials = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in materials["components"]}
    return flowsheet, comps


def kmol(stream: dict, comps: dict) -> dict[str, float]:
    """Component flows in kmol/h of a propagated stream (flow in kg/h)."""
    st = stream["state"]["design"]
    comp = st["composition"]
    x = {c: v for c, v in comp["values"].items() if v > 0}
    flow = st["flow"]["value"]
    if comp["basis"] == "mole_fraction":
        total = flow / sum(v * comps[c]["molar_mass"] for c, v in x.items())
        return {c: total * v for c, v in x.items()}
    return {c: flow * v / comps[c]["molar_mass"] for c, v in x.items()}


_CHEM: dict = {}


def chem(c: str):
    if c not in _CHEM:
        from thermo import Chemical

        _CHEM[c] = Chemical(CAS[c])
    return _CHEM[c]


def h_liq(n: dict[str, float], t: float) -> float:
    """Liquid enthalpy above 298.15 K, kW (thermo's HeatCapacityLiquid, J/mol/K = kJ/kmol/K)."""
    return sum(v * chem(c).HeatCapacityLiquid.T_dependent_property_integral(T0, t) for c, v in n.items()) / 3600.0


def hvap0(c: str) -> float:
    """Heat of vaporization at 298.15 K, kJ/kmol (thermo's EnthalpyVaporization)."""
    return chem(c).EnthalpyVaporization(T0)


def h_vap(n: dict[str, float], t: float) -> float:
    """Vapour enthalpy, kW: the heat of vaporization at 298.15 K and the ideal-gas heat capacity."""
    return sum(v * (hvap0(c) + chem(c).HeatCapacityGas.T_dependent_property_integral(T0, t))
               for c, v in n.items()) / 3600.0


def h_solution(n: dict[str, float], t: float) -> float:
    """A rich solvent: NMP and water as liquids, the dissolved hydrocarbons as vapours less their
    heat of vaporization at 298.15 K (heat of desorption = heat of vaporization, ASSUMED)."""
    liq = {c: v for c, v in n.items() if c in NONHC}
    gas = {c: v for c, v in n.items() if c not in NONHC}
    return h_liq(liq, t) + h_vap(gas, t) - sum(v * hvap0(c) for c, v in gas.items()) / 3600.0


def hydrocarbons(n: dict[str, float]) -> dict[str, float]:
    return {c: v for c, v in n.items() if c not in NONHC and v > 0}


def bubble(n: dict[str, float], p_kpa: float) -> float:
    from scipy.optimize import brentq

    hc = hydrocarbons(n)
    tot = sum(hc.values())
    return brentq(lambda t: sum(v / tot * chem(c).VaporPressure(t) for c, v in hc.items()) / (p_kpa * 1000.0) - 1.0,
                  200.0, 420.0)


def dew(n: dict[str, float], p_kpa: float) -> float:
    from scipy.optimize import brentq

    hc = hydrocarbons(n)
    tot = sum(hc.values())
    return brentq(lambda t: sum(v / tot * p_kpa * 1000.0 / chem(c).VaporPressure(t) for c, v in hc.items()) - 1.0,
                  200.0, 420.0)


def hvap_mix(n: dict[str, float], t: float) -> float:
    """kW to condense the hydrocarbons of n at t (pure-component heats of vaporization)."""
    return sum(v * chem(c).EnthalpyVaporization(t) for c, v in hydrocarbons(n).items()) / 3600.0


def rho_liq(kg: dict[str, float], t: float) -> float:
    """kg/m3, volumes of the pure saturated liquids added (thermo's VolumeLiquid), ASSUMED ideal
    mixing."""
    def rho(c: str) -> float:
        return chem(c).MW / 1000.0 / chem(c).VolumeLiquid.T_dependent_property(t)

    vol = sum(m / rho(c) for c, m in kg.items() if m > 0)
    return sum(kg.values()) / vol


def main() -> None:
    from scipy.optimize import brentq

    fs, comps = load()
    streams = {s["id"]: s for s in fs["streams"] if s.get("kind") != "energy"}
    n = {sid: kmol(s, comps) for sid, s in streams.items()}
    mass = {sid: s["state"]["design"]["flow"]["value"] for sid, s in streams.items()}
    temp = {sid: s["state"]["design"]["temperature"]["value"] for sid, s in streams.items()}
    kgc = {sid: {c: v * comps[c]["molar_mass"] for c, v in n[sid].items()} for sid in n}
    out: dict[str, dict] = {}

    # --- temperatures at the column pressures (Raoult, D-004, D-007)
    t2 = dew(n["S2"], P["S2"])
    t3 = bubble(n["S3"], P["S3"])
    t7 = bubble(n["S7"], P["S7"])
    t25 = dew(n["S25"], P["S25"])
    t26 = bubble(n["S26"], P["S26"])
    t27 = bubble(n["S27"], P["S27"])
    t30 = bubble(n["S30"], P["S30"])
    for sid, t in (("S2", t2), ("S3", t3), ("S4", t3), ("S5", t3), ("S7", t7), ("S25", t25), ("S26", t26),
                   ("S27", t27), ("S29", t27), ("S30", t30)):
        out[sid] = {"temperature": round(t, 2)}

    # --- the solvent loop, scaled from US 9 744 475 B2's conventional design (D-005, D-008)
    scale = mass["S22"] / REF_SOLVENT
    qx1_ref = REF_RECTIFIER_REBOILER * MMKCAL_H * scale  # a cross-check of QX1 (below)
    q3 = REF_DEGASSER_FEED_HEATER * MMKCAL_H * scale
    q4 = REF_DEGASSER_REBOILER * MMKCAL_H * scale
    # degasser: S8 in (393.15 K) + steam = lean S16 (423.15 K) + gas S9 (as vapour at the top's
    # 378.15 K before the cooler; the cooler then takes it to S9's 313.15 K) + side draw S11 + Q5
    t_top = 378.15
    q5 = (q3 + q4 + h_solution(n["S8"], temp["S8"]) - h_liq(n["S16"], temp["S16"])
          - h_vap(n["S9"], temp["S9"]) - h_vap(n["S11"], temp["S11"]))
    # thermo-based check of the steam the degasser needs without the water it boils up: the
    # solvent heated from 393.15 to 423.15 K and the hydrocarbons desorbed (printed, not used)
    q_deg_min = (h_liq(n["S16"], temp["S16"]) + h_vap(n["S9"], t_top) + h_vap(n["S11"], temp["S11"])
                 - h_solution(n["S8"], temp["S8"]))
    # --- K-101: the recycle gas at US 9 744 475 B2's conventional specific power; its power goes
    # into the gas, which sets the discharge temperature; cross-check against an ideal-gas
    # compression at the reference ratio and efficiency
    p1 = REF_COMPRESSOR_KW / REF_COMPRESSOR_FLOW * mass["S10"]
    h10 = h_vap(n["S9"], temp["S9"]) + p1
    t10 = brentq(lambda t: h_vap(n["S10"], t) - h10, temp["S9"], 600.0)
    cp = sum(v * chem(c).HeatCapacityGas(temp["S9"]) for c, v in n["S9"].items()) / sum(n["S9"].values())
    k = cp / (cp - 8.314462)
    t_is = temp["S9"] * REF_COMPRESSION_RATIO ** ((k - 1.0) / k)
    t10_check = temp["S9"] + (t_is - temp["S9"]) / REF_COMPRESSOR_EFF
    out["S10"] = {"temperature": round(t10, 2)}

    # --- C-101's condenser at its ASSUMED reflux (D-004); C-101's bottoms temperature from
    # C-101's energy balance (the vapour feed absorbed into the lean solvent warms it)
    q1 = (1.0 + C101_REFLUX) * hvap_mix(n["S3"], t3)
    h6 = h_vap(n["S2"], t2) + h_liq(n["S23"], temp["S23"]) - h_liq(n["S3"], t3) - q1
    t6 = brentq(lambda t: h_solution(n["S6"], t) - h6, 280.0, 420.0)
    out["S6"] = {"temperature": round(t6, 2)}
    # C-102's condenser at its ASSUMED reflux; the rectifier reboiler QX1 from C-102's energy
    # balance: the rich solvent S6, the after-wash solvent S24 and the compressed gas S10 in, the
    # crude butadiene S7 (condensed) and the loaded solvent S8 (393.15 K) out
    q2 = (1.0 + C102_REFLUX) * hvap_mix(n["S7"], t7)
    qx1 = (q2 + h_liq(n["S7"], t7) + h_solution(n["S8"], temp["S8"])
           - h_solution(n["S6"], t6) - h_liq(n["S24"], temp["S24"]) - h_vap(n["S10"], t10))

    # --- C-202 (butadiene column): reflux C202_REFLUX, total condenser, reboiler on the lean solvent
    q10 = (1.0 + C202_REFLUX) * hvap_mix(n["S27"], t27)
    qx2 = q10 + h_liq(n["S27"], t27) + h_liq(n["S30"], t30) - h_liq(n["S26"], t26)
    # --- E-101: crude C4 from 303.15 K to vapour at its dew point
    qx3 = h_vap(hydrocarbons(n["S2"]), t2) - h_liq(hydrocarbons(n["S1"]), temp["S1"])

    # --- the lean solvent's heat-recovery chain: E-104 (QX1), E-105 (QX2), E-106 (QX3), then the
    # trim cooler E-107 to S20's 311.15 K
    lean = n["S16"]

    def t_after(t_in: float, q: float) -> float:
        h = h_liq(lean, t_in) - q
        return brentq(lambda t: h_liq(lean, t) - h, 250.0, 460.0)

    t17 = t_after(temp["S16"], qx1)
    t18 = t_after(t17, qx2)
    t19 = t_after(t18, qx3)
    q7 = h_liq(lean, t19) - h_liq(lean, temp["S20"])
    for sid, t in (("S17", t17), ("S18", t18), ("S19", t19)):
        out[sid] = {"temperature": round(t, 2)}

    # --- C-201 (propyne column): reflux per kg of feed, partial condenser with vapour product
    reflux201 = C201_REFLUX_PER_FEED * mass["S7"]
    top_kg = kgc["S25"]
    top_tot = sum(v for c, v in top_kg.items() if c not in NONHC)
    n_reflux = {c: reflux201 * v / top_tot / comps[c]["molar_mass"] for c, v in top_kg.items() if c not in NONHC}
    q9 = hvap_mix(n_reflux, t25)
    q8 = q9 + h_vap(n["S25"], t25) + h_liq(n["S26"], t26) - h_liq(n["S7"], temp["S7"])

    # --- M-103 and C-104 together (the mixer adiabatic): the side draw (vapour, 383 K), the
    # diluting raffinate (liquid, flashing into it) and the wash water in; the washed, diluted gas
    # and the wash water out
    q6 = (h_vap(n["S11"], temp["S11"]) + h_liq(n["S5"], t3) + h_liq(n["S12"], temp["S12"])
          - h_vap(n["S14"], temp["S14"]) - h_liq(n["S15"], temp["S15"]))

    p1_check = sum(n["S9"].values()) / 3600.0 * cp * (t10_check - temp["S9"])

    # --- pumps (D-008)
    def pump(kg_h: float, dens: float, dp_kpa: float) -> float:
        return kg_h / 3600.0 / dens * dp_kpa / PUMP_EFF

    p2 = (pump(mass["S16"], rho_liq(kgc["S16"], temp["S16"]), DP["lean"])
          + pump(mass["S6"], rho_liq({c: v for c, v in kgc["S6"].items() if c in NONHC}, temp["S6"]), DP["rich"])
          + pump(mass["S15"], rho_liq(kgc["S15"], temp["S15"]), DP["wash"]))
    rho_bd = rho_liq({"BD": 1.0}, t27)
    p3 = (pump(mass["S4"], rho_liq(hydrocarbons(kgc["S4"]), t3), DP["raffinate"])
          + pump(mass["S7"], rho_bd, DP["crude"])
          + pump(reflux201, rho_bd, DP["c201_reflux"])
          + pump(C202_REFLUX * mass["S27"], rho_bd, DP["c202_reflux"])
          + pump(mass["S29"], rho_bd, DP["product"]))

    duties = {"QX1": qx1, "QX2": qx2, "QX3": qx3, "Q1": q1, "Q2": q2, "Q3": q3, "Q4": q4, "Q5": q5,
              "Q6": q6, "Q7": q7, "Q8": q8, "Q9": q9, "Q10": q10, "P1": p1, "P2": p2, "P3": p3}
    for key, value in duties.items():
        out[key] = {"duty": round(float(value), 1)}

    for key, v in out.items():
        print(key, v)
    prod = mass["S29"]
    steam = q3 + q4 + q8
    cw = q1 + q2 + q5 + q6 + q7 + q9 + q10
    power = p1 + p2 + p3
    print(f"per t of product: steam {steam / prod * 3.6:.3f} GJ (LP {(q3 + q8) / prod * 3.6:.3f}, MP {q4 / prod * 3.6:.3f}), "
          f"{steam / prod * 1000:.1f} kWh; cooling water {cw / prod * 1000:.1f} kWh; electricity {power / prod * 1000:.1f} kWh")
    print(f"solvent {mass['S22']:.0f} kg/h, scale {scale:.4f} of US 9 744 475 B2's conventional design")
    print(f"degasser: steam {q3 + q4:.0f} kW, of which solvent heat-up and desorption (thermo) {q_deg_min:.0f} kW; "
          f"top cooler Q5 {q5:.0f} kW (the water boiled up and condensed back)")
    print(f"lean solvent: {temp['S16']:.2f} -> {t17:.2f} (E-104) -> {t18:.2f} (E-105) -> {t19:.2f} (E-106) -> "
          f"{temp['S20']:.2f} K (E-107); crude C4 dew point {t2:.2f} K, C-202 bottoms {t30:.2f} K")
    purification = q8 + qx2
    print(f"purification reboilers {purification:.0f} kW = {purification / mass['S7']:.4f} kWh per kg of crude; "
          f"US 7 132 038 B2's dividing-wall column 4778 kW on 11 027 kg/h = {4778 / 11027:.4f}")
    print(f"K-101: {p1:.0f} kW at the reference specific power, discharge {t10:.1f} K; ideal-gas check at ratio "
          f"{REF_COMPRESSION_RATIO} and efficiency {REF_COMPRESSOR_EFF}: {p1_check:.0f} kW, {t10_check:.1f} K")
    print(f"C-101 bottoms {t6:.2f} K from its balance; rectifier reboiler QX1 {qx1:.0f} kW from C-102's balance, "
          f"US 9 744 475 B2's conventional rectifier reboiler per kg of solvent {qx1_ref:.0f} kW "
          f"({(qx1 / qx1_ref - 1) * 100:+.1f} %)")
    h_feeds = h_liq(n["S1"], temp["S1"]) + h_liq(n["S12"], temp["S12"])
    h_prods = (h_liq(n["S4"], t3) + h_vap(n["S14"], temp["S14"]) + h_vap(n["S25"], t25) + h_liq(n["S29"], t27)
               + h_liq(n["S30"], t30))
    print(f"plant energy balance: steam + power + feeds {steam + power + h_feeds:.0f} kW, cooling water + products "
          f"{cw + h_prods:.0f} kW (the make-ups' small enthalpies are not counted)")

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": out}}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
