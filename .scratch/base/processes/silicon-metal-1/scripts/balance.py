"""What core cannot calculate in the silicon plant (DESIGN.md D-005 to D-010, L-1).

`cheme process propagate --fill` solves the material balance of process/flowsheet.yaml: the
quartz, coal, charcoal, woodchips, electrode, hood air and refining gases by design
specifications, the conversion steps of process/reactions.yaml (furnace reaction zone, hood
combustion, ladle refining) and the separators' splits. This script reads the streams propagate
wrote and gives what core has no model for:

- the two spec targets that close a balance core cannot do (run propagate and this script in
  turn until neither target moves; it prints the change):
  * `coverage` (D-005): the reductants' fixed carbon per mol of SiO2 in the charge that, with the
    electrode carbon, leaves 5 % of the fixed carbon unused in the reduction (SRC-2's carbon loss);
  * `hood-air` (D-008): the air drawn into the hood that takes the burnt off-gas to 1023 K after
    the furnace electricity, the cooling water and the wall losses (the furnace energy balance);
- the energy streams (D-008): furnace electricity P1 from the specific energy, the cooling water
  Q1 and wall losses Q2 as shares of it, the fans P2, handling P3 and crushing P4 electricity,
  the off-gas cooler Q3, the ladle losses Q4 and the casting heat Q5;
- the temperature of the collected off-gas S17 (adiabatic mixing of S12 and S16) and of its two
  outlets S18 and S19;
- checks against the open sources (D-005 to D-010): raw materials per t, carbon coverage, yield,
  microsilica, SO2 and CO2, the furnace energy split, the off-gas volume, product and slag;
- the economic allocation shares (D-011).

Energy basis: enthalpies with formation at 298.15 K from the NASA Glenn polynomials (McBride,
Gordon and Reno 1993) that Cantera ships (nasa_condensed.yaml, nasa_gas.yaml): quartz and
microsilica as quartz (the amorphous fume's excess enthalpy neglected), liquid silicon, iron,
aluminium and calcium as the pure liquids (no heat of mixing), slag oxides as solids except
silica above its melting point (no heat of fusion of Al2O3 and CaO: L-1). The moisture of the raw
materials is liquid water (44.01 kJ/mol below the vapour). The volatile lumps VOLC and VOLW get
the formation enthalpy that makes the dry coal and the dry wood burn with the higher heating
value of the Channiwala and Parikh (2002) correlation of their ultimate analysis (ASSUMED: no
measured heating value).

Run: cheme run scripts/balance.py (prints the tables; writes the balance-output JSON of the
library's ADR 0027 when BALANCE_OUTPUT names a file).
"""

from __future__ import annotations

import json
import os
from pathlib import Path

import cantera as ct
import yaml

ROOT = Path(__file__).resolve().parent.parent
T0 = 298.15
VM = 22.414  # Nm3/kmol, ideal gas at 273.15 K and 101.325 kPa
RGAS = 8.314462618  # kJ/(kmol K)
HVAP_H2O = 44010.0  # kJ/kmol at 298.15 K (NIST WebBook)

# design inputs (DESIGN.md), with their sources
SEC = 11400.0  # kWh per t of tapped metal: midpoint of 10 800-12 000 (SRC-1 Table 8.7), our choice
CW_SHARE = 0.13  # furnace cooling water per furnace electricity: SRC-2's 13 %, ASSUMED basis
LOSS_SHARE = 0.08  # furnace heat losses per furnace electricity: SRC-2's 8 %, ASSUMED basis
CARBON_LOSS = 0.05  # fixed carbon not used in the reduction: SRC-2's 5 %
T_TAP, T_HOOD, T_COOL, T_REF, T_LGAS = 1873.15, 1023.15, 423.15, 1773.15, 1573.15
FAN_DP, FAN_EFF = 4.0, 0.70  # kPa and fan efficiency, ASSUMED (D-008)
EL_HANDLING = 10.0  # kWh per t of charge (handling, screening, charging), ASSUMED
EL_CRUSH = 10.0  # kWh per t of product (crushing and screening), ASSUMED
PRICE_SI = 179.69 * 22.0462  # USD/t: 179.69 US cents per lb, 2023 average (USGS MCS 2025)
PRICE_MS = 400.0  # USD/t microsilica, ASSUMED (no authoritative open price, D-011)

_COND = {s.name: s for s in ct.Species.list_from_file("nasa_condensed.yaml")}
_GAS = {s.name: s for s in ct.Species.list_from_file("nasa_gas.yaml")}
GAS = {"CO": "CO", "CO2": "CO2", "H2O": "H2O", "N2": "N2", "O2": "O2", "AR": "Ar", "SO2": "SO2",
       "SIO": "SiO"}


def _h(sp, t: float) -> float:
    return sp.thermo.h(t) / 1000.0  # kJ/kmol


def h_solid(cid: str, t: float) -> float:
    """kJ/kmol of a condensed component at t (formation at 298.15 K included)."""
    if cid == "SIO2":
        name = "SiO2(Lqz)" if t < 847.0 else ("SiO2(hqz)" if t < 1696.0 else "SiO2(L)")
    elif cid == "SI":
        name = "Si(cr)" if t < 1690.0 else "Si(L)"
    elif cid == "FE":
        name = "Fe(L)" if t > 1700.0 else ("Fe(a)" if t < 1184.0 else "Fe(c)")  # dissolved: liquid
    elif cid == "AL":
        name = "AL(L)" if t > 933.61 else "AL(cr)"
    elif cid == "CA":
        name = "Ca(L)" if t > 1115.0 else ("Ca(a)" if t < 716.0 else "Ca(b)")
    else:
        name = {"AL2O3": "AL2O3(a)", "CAO": "CaO(s)", "FE2O3": "Fe2O3(s)", "C": "C(gr)",
                "S": "S(cr1)"}[cid]
    return _h(_COND[name], t)


HF_VOL: dict[str, float] = {}  # kJ/kmol, set by fuel_lumps()


def h_species(cid: str, t: float, liquid_water: bool = False) -> float:
    if cid in ("VOLC", "VOLW"):
        assert abs(t - T0) < 1.0, "the volatile lumps are only counted at 298.15 K"
        return HF_VOL[cid]
    if cid in GAS:
        h = _h(_GAS[GAS[cid]], t)
        return h - HVAP_H2O if (cid == "H2O" and liquid_water) else h
    return h_solid(cid, t)


def load():
    fs = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    mat = yaml.safe_load((ROOT / "process/materials.yaml").read_text(encoding="utf-8"))
    comps = {c["id"]: c for c in mat["components"]}
    streams = {s["id"]: s for s in fs["streams"] if s.get("kind") != "energy"}
    specs = {s["id"]: s for s in fs.get("specs", [])}
    return fs, comps, streams, specs


def kmol(stream, comps) -> dict[str, float]:
    st = stream["state"]["design"]
    flow = st["flow"]["value"]
    comp = st["composition"]
    x = comp["values"]
    if comp["basis"] == "mole_fraction":
        mw = sum(x[c] * comps[c]["molar_mass"] for c in x)
        return {c: flow / mw * x[c] for c in x if x[c] > 0}
    return {c: flow * x[c] / comps[c]["molar_mass"] for c in x if x[c] > 0}


def enthalpy(flows: dict[str, float], t: float, liquid_water: bool = False) -> float:
    """kW for kmol/h at t."""
    return sum(n * h_species(c, t, liquid_water) for c, n in flows.items()) / 3600.0


def hhv_cp(c: float, h: float, o: float, n: float, s: float, a: float) -> float:
    """MJ/kg dry: Channiwala and Parikh (2002), wt% dry."""
    return 0.3491 * c + 1.1783 * h + 0.1005 * s - 0.1034 * o - 0.0151 * n - 0.0211 * a


def fuel_lumps(s, comps) -> dict[str, dict]:
    """Formation enthalpy of VOLC (from the coal S2) and VOLW (from the woodchips S4)."""
    hf = {c: h_species(c, T0) for c in ("CO2", "SO2")}
    hf["H2O(l)"] = h_species("H2O", T0, liquid_water=True)
    out = {}
    for lump, sid in (("VOLC", "S2"), ("VOLW", "S4")):
        x = s[sid]["state"]["design"]["composition"]["values"]
        dry = 1.0 - x.get("H2O", 0.0)
        f = comps[lump]["formula"]  # C100HxxOyy
        nh = float(f.split("H")[1].split("O")[0])
        no = float(f.split("O")[1])
        mw = comps[lump]["molar_mass"]
        m_c = x.get("C", 0.0) + x[lump] * 100 * 12.011 / mw
        m_h = x[lump] * nh * 1.008 / mw
        m_o = x[lump] * no * 15.999 / mw
        m_n = x.get("N2", 0.0)
        m_s = x.get("S", 0.0)
        m_a = sum(x.get(k, 0.0) for k in ("SIO2", "AL2O3", "FE2O3", "CAO"))
        wt = {k: 100 * v / dry for k, v in (("C", m_c), ("H", m_h), ("O", m_o), ("N", m_n),
                                              ("S", m_s), ("A", m_a))}
        hhv = hhv_cp(wt["C"], wt["H"], wt["O"], wt["N"], wt["S"], wt["A"])  # MJ/kg dry
        # per kg dry fuel: HHV = H(reactants) - H(products); only the lump has a non-zero
        # formation enthalpy among the reactants that change (ash oxides cancel)
        n_lump = x[lump] / dry / mw  # kmol/kg dry
        h_prod = ((m_c / 12.011) * hf["CO2"] + (m_h / 2.016) * hf["H2O(l)"]
                  + (m_s / 32.06) * hf["SO2"]) / dry
        HF_VOL[lump] = (hhv * 1000.0 + h_prod) / n_lump
        out[lump] = {"wt_dry": wt, "hhv_dry": hhv}
    return out


def charcoal_hhv(s, comps) -> tuple[float, float]:
    """Model and correlation HHV of the dry charcoal (a cross-check of VOLW)."""
    x = s["S3"]["state"]["design"]["composition"]["values"]
    dry = 1.0 - x["H2O"]
    mw = comps["VOLW"]["molar_mass"]
    n_v = x["VOLW"] / mw
    m_c = x["C"] + n_v * 100 * 12.011
    m_h = n_v * 214 * 1.008
    m_o = n_v * 96 * 15.999
    m_a = sum(x.get(k, 0.0) for k in ("SIO2", "AL2O3", "FE2O3", "CAO"))
    corr = hhv_cp(100 * m_c / dry, 100 * m_h / dry, 100 * m_o / dry, 0, 0, 100 * m_a / dry)
    h_r = n_v * HF_VOL["VOLW"]
    h_p = (m_c / 12.011) * h_species("CO2", T0) + (m_h / 2.016) * h_species("H2O", T0, True)
    return (h_r - h_p) / 1000.0 / dry, corr


def lhv_kw(flows: dict[str, float]) -> float:
    """Lower heating value (water as vapour) of the C, VOLC, VOLW and S in flows, kW."""
    h_r = enthalpy({c: flows.get(c, 0.0) for c in ("C", "VOLC", "VOLW", "S")}, T0)
    n_co2 = flows.get("C", 0.0) + 100 * (flows.get("VOLC", 0.0) + flows.get("VOLW", 0.0))
    n_h2o = 182.5 * flows.get("VOLC", 0.0) + 107 * flows.get("VOLW", 0.0)
    h_p = enthalpy({"CO2": n_co2, "H2O": n_h2o, "SO2": flows.get("S", 0.0)}, T0)
    return h_r - h_p


def mass(flows, comps) -> dict[str, float]:
    return {c: n * comps[c]["molar_mass"] for c, n in flows.items()}


def t_mix(target_kw: float, flows: dict[str, float]) -> float:
    lo, hi = 300.0, 1800.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if enthalpy(flows, mid) < target_kw:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def main() -> None:
    fs, comps, s, specs = load()
    lumps = fuel_lumps(s, comps)
    f = {k: kmol(v, comps) for k, v in s.items()}
    m = {k: mass(v, comps) for k, v in f.items()}
    kg = {k: sum(v.values()) for k, v in m.items()}
    t_tap = kg["S8"] / 1000.0  # t/h tapped metal
    t_si = kg["S22"] / 1000.0  # t/h product

    print("fuels (dry, wt%, Channiwala-Parikh HHV):")
    for lump, d in lumps.items():
        w = d["wt_dry"]
        print(f"  {lump}: C {w['C']:.1f} H {w['H']:.2f} O {w['O']:.1f} N {w['N']:.2f} S {w['S']:.2f}"
              f" ash {w['A']:.2f}; HHV {d['hhv_dry']:.2f} MJ/kg; Hf(lump) {HF_VOL[lump]:.0f} kJ/kmol")
    model, corr = charcoal_hhv(s, comps)
    print(f"  charcoal: HHV {model:.2f} MJ/kg dry with VOLW, correlation {corr:.2f}")

    # ---------------------------------------------------------------- carbon coverage (D-005)
    c5, c6, c9 = f["S5"].get("C", 0.0), f["S6"].get("C", 0.0), f["S9"].get("C", 0.0)
    sio2_5 = f["S5"]["SIO2"]
    c_rx = c5 + c6 - c9
    c5_new = c_rx / (1.0 - CARBON_LOSS) - c6
    cov_new = c5_new / sio2_5
    cov_old = specs["coverage"]["target"]["value"]
    print(f"carbon: fixed C in the charge {c5 * 12.011 / t_tap:.0f}, electrode {c6 * 12.011 / t_tap:.0f}, "
          f"used {c_rx * 12.011 / t_tap:.0f}, unused {c9 * 12.011 / t_tap:.1f} kg/t tapped "
          f"({c9 / (c5 + c6):.4f} of the fixed carbon)")
    print(f"spec coverage: {cov_old} -> {cov_new:.5f} mol C per mol SiO2 (change {cov_new - cov_old:+.5f}); "
          f"carbon coverage (SRC-3 definition) FC = {cov_new / 2:.4f}")
    rsi = 0.86 * sio2_5
    rsio = 0.14 * sio2_5
    fc_eff = (2 * rsi + rsio) / (2 * sio2_5)
    print(f"effective carbon coverage fC {fc_eff:.4f}; Si yield mu = 2 fC - 1 = {2 * fc_eff - 1:.4f} "
          f"(SRC-3 eq. 4)")

    # ---------------------------------------------------------------- furnace energy (D-008)
    p1 = SEC * t_tap
    q1 = CW_SHARE * p1
    q2 = LOSS_SHARE * p1
    h_in = enthalpy(f["S5"], T0, True) + enthalpy(f["S6"], T0) + enthalpy(f["S10"], T0) + p1
    h_out = enthalpy(f["S8"], T_TAP) + enthalpy(f["S11"], T_HOOD) + q1 + q2
    resid = h_in - h_out
    air = f["S10"]
    n_air = sum(air.values())
    dh_air = (enthalpy(air, T_HOOD) - enthalpy(air, T0)) / n_air * 3600.0  # kJ/kmol
    m_air_mol = kg["S10"] / n_air
    air_new = kg["S10"] + resid * 3600.0 / dh_air * m_air_mol
    ratio_old = specs["hood-air"]["target"]["value"]
    ratio_new = air_new / kg["S8"]
    print(f"furnace: P1 {p1:.0f} kW ({SEC:.0f} kWh/t tapped), cooling water Q1 {q1:.0f}, losses Q2 "
          f"{q2:.0f} kW; balance residual {resid:.1f} kW")
    print(f"spec hood-air: {ratio_old} -> {ratio_new:.3f} kg air per kg tapped metal "
          f"(change {ratio_new - ratio_old:+.3f})")
    # energy split per electric 100 %
    lhv_red = lhv_kw(f["S5"]) + lhv_kw(f["S6"])
    lhv_fix = lhv_kw({"C": c5 + c6})
    h_si = (enthalpy({"SIO2": f["S8"]["SI"]}, T0) - enthalpy({"SI": f["S8"]["SI"]}, T0)
            - enthalpy({"O2": f["S8"]["SI"]}, T0))
    sens_metal = enthalpy(f["S8"], T_TAP) - enthalpy(f["S8"], T0)
    print(f"energy per electricity 100 %: reductants and electrode (LHV) {100 * lhv_red / p1:.0f} % "
          f"(fixed carbon {100 * lhv_fix / p1:.0f} %, volatiles {100 * (lhv_red - lhv_fix) / p1:.0f} %); "
          f"chemical energy of the tapped silicon {100 * -h_si / p1:.0f} %, its sensible heat "
          f"{100 * sens_metal / p1:.1f} %")
    # reaction-zone heat demand: R101 with its inlets at 298 K, metal at tapping, gases at 298 K
    gas7 = {c: n for c, n in f["S7"].items() if c in ("CO", "SIO")}
    sol7 = {c: n for c, n in f["S7"].items() if c in ("SI", "FE", "AL", "CA", "AL2O3", "CAO")}
    feed7 = {c: n for c, n in f["S5"].items() if c in ("SIO2", "FE2O3", "AL2O3", "CAO", "C")}
    feed7["C"] = c_rx
    feed7["FE2O3"] = feed7.get("FE2O3", 0.0) + f["S6"].get("FE2O3", 0.0)
    dh_rz = enthalpy(sol7, T_TAP) + enthalpy(gas7, T0) - enthalpy(feed7, T0)
    print(f"reaction zone (inlets and gases at 298 K, metal at {T_TAP:.0f} K): {dh_rz / t_tap:.0f} "
          f"kWh/t tapped; per t Si {dh_rz / (f['S8']['SI'] * 28.085 / 1000):.0f} kWh "
          f"(SRC-3 theoretical about 8400 at mu = 1; SRC-1 ideal 10 100)")

    # ---------------------------------------------------------------- off-gas (D-006, D-008)
    q3 = enthalpy(f["S11"], T_HOOD) - enthalpy(f["S12"], T_COOL)
    h17 = enthalpy(f["S12"], T_COOL) + enthalpy(f["S16"], T_LGAS)
    t17 = t_mix(h17, f["S17"])
    gas17 = {c: n for c, n in f["S17"].items() if c in GAS}
    n_gas = sum(gas17.values())
    v_act = n_gas * RGAS * t17 / 100.0  # m3/h at 100 kPa(a)
    p2 = v_act / 3600.0 * FAN_DP / FAN_EFF
    print(f"off-gas: {n_gas * VM:.0f} Nm3/h wet ({n_gas * VM / t_tap:.0f} Nm3/t tapped); O2 "
          f"{100 * gas17.get('O2', 0) / n_gas:.2f}, CO2 {100 * gas17.get('CO2', 0) / n_gas:.2f}, H2O "
          f"{100 * gas17.get('H2O', 0) / n_gas:.2f} mol%; S17 {t17:.1f} K, {v_act:.0f} m3/h; Q3 {q3:.0f} kW; "
          f"fans P2 {p2:.0f} kW")

    # ---------------------------------------------------------------- ladle, casting (D-007)
    q4 = (enthalpy(f["S8"], T_TAP) + enthalpy(f["S13"], T0) + enthalpy(f["S14"], T0)
          - enthalpy(f["S16"], T_LGAS) - enthalpy(f["S20"], T_REF) - enthalpy(f["S21"], T_REF))
    p4 = EL_CRUSH * t_si
    q5 = enthalpy(f["S21"], T_REF) - enthalpy(f["S22"], T0) + p4
    p3 = EL_HANDLING * kg["S5"] / 1000.0
    o2_used = f["S13"].get("O2", 0) + f["S14"].get("O2", 0) - f["S16"].get("O2", 0)
    print(f"ladle: losses Q4 {q4:.0f} kW (must be > 0); O2 utilisation "
          f"{o2_used / (f['S13']['O2'] + f['S14']['O2']):.3f}; casting Q5 {q5:.0f} kW; P3 {p3:.0f}, "
          f"P4 {p4:.0f} kW")

    # ---------------------------------------------------------------- checks per t (D-004 to D-010)
    per = lambda k: kg[k] / t_tap  # noqa: E731
    print(f"per t tapped: quartz {per('S1'):.0f} (SRC-1 2700), coal {per('S2'):.0f} + charcoal "
          f"{per('S3'):.0f} = {per('S2') + per('S3'):.0f} (SRC-1 1150-1500), woodchips {per('S4'):.0f} "
          f"(1000-2000), electrode {per('S6'):.0f} (100), product {1000 * t_si / t_tap:.0f} kg/t")
    ms = m["S18"]
    print(f"microsilica: {kg['S18'] / t_tap:.0f} kg/t tapped, {kg['S18'] / t_si:.0f} kg/t product "
          f"(SRC-1 Table 8.26 Si metal 300-400 kg/t); SiO2 {100 * ms.get('SIO2', 0) / kg['S18']:.2f} %, "
          f"C {100 * ms.get('C', 0) / kg['S18']:.2f} %")
    st = m["S19"]
    print(f"stack: dust {1000 * (st.get('SIO2', 0) + st.get('C', 0)) / kg['S19'] / (1 / 1.0):.4f} g/kg gas, "
          f"{(st.get('SIO2', 0) + st.get('C', 0)) / t_tap:.2f} kg/t tapped (SRC-1 0.1-1.5); "
          f"{1e6 * (st.get('SIO2', 0) + st.get('C', 0)) / (n_gas * VM):.0f} mg/Nm3; SO2 "
          f"{st.get('SO2', 0) / t_tap:.1f} kg/t tapped (SRC-1 Table 8.18 12-18)")
    c_coal = f["S2"].get("C", 0) + 100 * f["S2"].get("VOLC", 0)
    c_bio = sum(f[k].get("C", 0) + 100 * f[k].get("VOLW", 0) for k in ("S3", "S4"))
    c_el = f["S6"].get("C", 0)
    c_tot = c_coal + c_bio + c_el
    co2 = st.get("CO2", 0) / t_si
    share_bio = c_bio / c_tot
    print(f"carbon in: coal {c_coal * 12.011 / t_si:.0f}, charcoal and wood {c_bio * 12.011 / t_si:.0f}, "
          f"electrode {c_el * 12.011 / t_si:.0f} kg/t product; biogenic share {share_bio:.3f}")
    print(f"CO2 {co2:.0f} kg/t product ({co2 * (1 - share_bio):.0f} fossil, {co2 * share_bio:.0f} "
          f"biogenic by the pool); per t tapped {st.get('CO2', 0) / t_tap:.0f} (SRC-1 Table 8.18: 7500, "
          f"fossil and biogenic; IPCC 5000 per t MG-Si, quoted by SRC-2)")
    prod = m["S22"]
    print("product wt%: " + ", ".join(f"{c} {100 * v / kg['S22']:.3f}" for c, v in prod.items()))
    slag = m["S20"]
    print(f"slag {kg['S20'] / t_si:.1f} kg/t product: " + ", ".join(
        f"{c} {100 * v / kg['S20']:.1f}" for c, v in slag.items()) + " wt%")
    tap = m["S8"]
    print("tapped metal wt%: " + ", ".join(f"{c} {100 * v / kg['S8']:.3f}" for c, v in tap.items()))
    si_in = sum(f[k].get("SIO2", 0) for k in ("S5",))
    print(f"silicon: yield on the charge silica {f['S8']['SI'] / si_in:.4f}; to product "
          f"{f['S22']['SI'] / si_in:.4f}")

    # ---------------------------------------------------------------- allocation (D-011)
    v_si, v_ms = kg["S22"] / 1000 * PRICE_SI, kg["S18"] / 1000 * PRICE_MS
    print(f"allocation: price ratio {PRICE_SI / PRICE_MS:.1f}; economic shares silicon "
          f"{v_si / (v_si + v_ms):.4f}, microsilica {v_ms / (v_si + v_ms):.4f}; mass shares "
          f"{kg['S22'] / (kg['S22'] + kg['S18']):.4f} / {kg['S18'] / (kg['S22'] + kg['S18']):.4f}")
    el = p1 + p2 + p3 + p4
    print(f"electricity total {el:.0f} kW: {el / t_si:.0f} kWh/t product, {el / t_tap:.0f} kWh/t tapped")

    result = {"P1": {"duty": round(p1, 1)}, "P2": {"duty": round(p2, 1)},
              "P3": {"duty": round(p3, 1)}, "P4": {"duty": round(p4, 1)},
              "Q1": {"duty": round(q1, 1)}, "Q2": {"duty": round(q2, 1)},
              "Q3": {"duty": round(q3, 1)}, "Q4": {"duty": round(q4, 1)},
              "Q5": {"duty": round(q5, 1)},
              "S17": {"temperature": round(t17, 2)}, "S18": {"temperature": round(t17, 2)},
              "S19": {"temperature": round(t17, 2)}}
    for k in sorted(result):
        print(k, result[k])
    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": result}}
        Path(target).write_text(json.dumps(doc, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
