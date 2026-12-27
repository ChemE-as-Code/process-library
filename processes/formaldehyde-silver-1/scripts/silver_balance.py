"""Heat and material balance of formaldehyde-silver-1 (silver catalyst, high methanol conversion).

Provenance only: the stream values and duties it prints are entered in process/flowsheet.yaml as
`assumed` with this script as source, where cheme cannot compute them (the air rate that keeps the
silver bed adiabatic at its outlet temperature, the absorber, every liquid-side heat, every duty).
The mixers, the pass-through steps, the silver reactor (a selectivity model) and the thermal
oxidiser (conversions) are recomputed by `cheme process propagate`, which must reproduce these
numbers.

Every input is in INPUTS with its basis (DESIGN.md decision ids). No property coefficients are
written here beyond the ideal-gas data that process/materials.yaml prints from the `chemicals`
package (single values, library ADR 0037), the NIST vaporisation enthalpies and the Antoine
constants of water that formaldehyde-1's script uses. Run: python3 scripts/silver_balance.py
"""

import math

R = 8.314462618  # kJ/(kmol K)
NM3 = 22.414     # Nm3/kmol at 273.15 K, 101.325 kPa (ideal gas)

MW = {"CH3OH": 32.0419, "O2": 31.9988, "HCHO": 30.026, "H2O": 18.0153, "N2": 28.0134,
      "AR": 39.948, "CO": 28.0101, "CO2": 44.0095, "H2": 2.01588}
# ideal-gas formation enthalpy at 298.15 K (kJ/kmol) and cp/R polynomials, as in
# process/materials.yaml (chemicals: ATcT, Poling 5th ed., thermo HEOS_FIT/TRCIG fits)
HF = {"CH3OH": -200700.0, "O2": 0.0, "HCHO": -109160.0, "H2O": -241822.0, "N2": 0.0,
      "AR": 0.0, "CO": -110525.0, "CO2": -393474.0, "H2": 0.0}
CP = {"CH3OH": [4.714, -0.006986, 4.211e-05, -4.443e-08, 1.535e-11],
      "O2": [3.33121, 3.73673e-05, 2.68405e-06, -2.58548e-09, 7.32021e-13],
      "HCHO": [3.96137, -0.00377287, 2.16401e-05, -2.1261e-08, 6.89138e-12],
      "H2O": [3.95742, -0.000363702, 2.42862e-06, -1.27073e-09, 2.12761e-13],
      "N2": [3.539, -0.000261, 7e-08, 1.57e-09, -9.9e-13],
      "AR": [2.5],
      "CO": [3.912, -0.003913, 1.182e-05, -1.3e-08, 5.15e-12],
      "CO2": [3.259, 0.001356, 1.502e-05, -2.374e-08, 1.056e-11],
      "H2": [2.883, 0.003681, -7.72e-06, 6.92e-09, -2.13e-12]}

INPUTS = {
    "product_kg_h": 12500.0,        # D-002 formalin 50 wt%: 6.25 t/h HCHO = 50 kt/a at 8000 h/a (Tan et al. 2024 node M7: 49.95 kt/a)
    "w_hcho": 0.50,                 # D-002 (US 4,072,717 A Examples 1-3: 50.2-50.5 wt%; BREF LVOC 2017 s. 6.2.2.1: 40-60 wt%)
    # D-004 HCHO in product per methanol FED, from US 4,072,717 A Ex. 1 steady state: 5.218 t/h HCHO
    # from 6.28 t/h methanol = 0.8867 mol/mol. The patent's "89.88 % of theory" is the yield on
    # methanol CONVERTED (0.8867 / 0.986 = 0.899); BREF Table 6.2: 89.5-90.5 mol%, basis not stated
    "yield": (5.218 / 30.026) / (6.28 / 32.0419),
    "conversion": 0.986,            # D-004 methanol (US 4,072,717 A Ex. 1: 98.6 %; BREF Table 6.2: 97.5-99.5 %)
    "co_share_of_loss": 0.5 / (0.5 + 4.4),  # D-004 CO / (CO + CO2) of the carbon lost (US 4,072,717 A Ex. 1 off-gas: CO 0.5, CO2 4.4 vol%)
    "water_per_meoh": 1.57 / 6.28,  # D-003 steam ballast, kg per kg methanol (US 4,072,717 A Examples: 1.57 steam per 6.28 methanol)
    "air_h2o": 0.0044, "t_air": 293.15,  # D-005 humid air as Tan et al. 2024 node M7 FS-AIR-1 (0.44 mol% water, 20 C)
    "t_meoh": 298.15, "t_pw": 298.15,     # D-003 ASSUMED battery limit
    "p_air": 101.325, "p_blower": 155.0,  # D-005 ASSUMED kPa(a) (US 4,072,717 A: 1.2-1.55 bar during the runs)
    "eta_blower": 0.75, "eta_motor": 0.95,  # D-007 ASSUMED
    "t_reactor_in": 378.15,         # D-005 ASSUMED superheated feed, 105 C
    "t_bed": 953.15,                # D-004 adiabatic bed outlet 680 C (BREF s. 6.2.2.1: 650-700 C; Table 6.2: 580-680 C)
    "o2_slip": 0.0005,              # D-004 ASSUMED fraction of the O2 fed left unreacted (BREF s. 6.3.1.1: no O2 in the absorber)
    "t_boiler_out": 473.15,         # D-006 ASSUMED reaction gas leaving the waste-heat boiler (MP steam 453 K + 20 K)
    "t_offgas": 313.15, "p_offgas": 115.0,  # D-006 ASSUMED absorber top
    "hcho_offgas_mg_nm3": 300.0,    # D-006 (BREF Table 6.3: 25-1000 mg/Nm3)
    "meoh_offgas_mg_nm3": 1500.0,   # D-006 (BREF Table 6.3: 300-5000 mg/Nm3)
    "t_product": 333.15,            # D-006 ASSUMED, kept warm against paraformaldehyde
    # D-006 liquid-side heats (kJ/kmol): vaporisation of water and methanol at 298 K (NIST
    # WebBook). Heat of solution of gaseous HCHO in water ASSUMED 62 kJ/mol (as formaldehyde-1):
    # the open reference is the dilute limit only, 56.5-59.9 kJ/mol including hydration (Sander
    # 2023, Atmos. Chem. Phys. 23, 10901, CC BY 4.0: d ln H/d(1/T) = 6800-7200 K, 7100 K
    # recommended); the integral heat at 50 wt% (oligomers) is unsourced (DESIGN.md open item)
    "dhvap_h2o": 43990.0, "dhvap_meoh": 37430.0, "dhsol_hcho": 62000.0,
    "cp_liq_kj_kgk": 3.3,           # ASSUMED formalin 50 wt% (as formaldehyde-1)
    "to_conv": 0.998,               # D-008 thermal oxidation efficiency (BREF s. 6.4.1.1.1: 99.8 %)
    "y_o2_flue": 0.060,             # D-008 flue gas O2, wet (Tan et al. 2024 node M7 WS-FG: 6.2 mol%)
    "t_stack": 428.15,              # D-008 stack (Tan et al. 2024 node M7 WS-FG: 155 C)
    "p_fan": 110.0,                 # D-008 ASSUMED combustion air fan discharge, kPa(a)
    "pumps_kw": 80.0,               # D-007 ASSUMED lump: vaporiser circulation, absorber pump-arounds, water and product pumps
}
AIR_DRY = {"N2": 0.78084, "O2": 0.20946, "AR": 0.00934}  # dry air, CO2 neglected (D-005)


def cp_int(c, t0, t1):
    """integral of cp dT (kJ/kmol) from t0 to t1."""
    def f(t):
        return R * sum(a * t ** (i + 1) / (i + 1) for i, a in enumerate(c))
    return f(t1) - f(t0)


def h_gas(flows, t):
    return sum(n * (HF[k] + cp_int(CP[k], 298.15, t)) for k, n in flows.items())


def cp_mix(flows, t):
    return sum(n * R * sum(a * t ** i for i, a in enumerate(CP[k])) for k, n in flows.items())


def t_for_h(flows, h, guess):
    t = guess
    for _ in range(60):
        t -= (h_gas(flows, t) - h) / cp_mix(flows, t)
    return t


def add(*ds):
    out = {}
    for d in ds:
        for k, v in d.items():
            out[k] = out.get(k, 0.0) + v
    return out


def scale(d, f):
    return {k: v * f for k, v in d.items()}


def mass(d):
    return sum(n * MW[k] for k, n in d.items())


def humid_air(n_dry, x_h2o):
    s = sum(AIR_DRY.values())
    air = {k: n_dry * v / s for k, v in AIR_DRY.items()}
    air["H2O"] = n_dry * x_h2o / (1 - x_h2o)
    return air


def blower(gas, t_in, p_in, p_out, eta, eta_motor):
    n = sum(gas.values())
    cpm = cp_mix(gas, t_in) / n
    k = cpm / (cpm - R)
    t2s = t_in * (p_out / p_in) ** ((k - 1) / k)
    w = (h_gas(gas, t2s) - h_gas(gas, t_in)) / eta
    t_out = t_for_h(gas, h_gas(gas, t_in) + w, t2s)
    return t_out, w / 3600 / eta_motor


def main():
    I = INPUTS
    hcho_prod = I["product_kg_h"] * I["w_hcho"] / MW["HCHO"]
    meoh_feed = hcho_prod / I["yield"]
    meoh_conv = meoh_feed * I["conversion"]
    water_vap = meoh_feed * MW["CH3OH"] * I["water_per_meoh"] / MW["H2O"]
    z_h = I["hcho_offgas_mg_nm3"] * 1e-6 * NM3 / MW["HCHO"]
    z_m = I["meoh_offgas_mg_nm3"] * 1e-6 * NM3 / MW["CH3OH"]
    z_w = math.exp(16.3872 - 3885.70 / (I["t_offgas"] - 273.15 + 230.170)) / I["p_offgas"]  # Antoine, kPa

    def reactor(a_dry, hcho_formed):
        """Reactor outlet for a dry air rate and an HCHO make (kmol/h)."""
        air = humid_air(a_dry, I["air_h2o"])
        loss = meoh_conv - hcho_formed                # methanol carbon not to HCHO
        co = loss * I["co_share_of_loss"]
        co2 = loss - co
        o2_in = air["O2"]
        o2_used = o2_in * (1 - I["o2_slip"])
        # extents: DEHYD (methanol -> HCHO + H2), HCHO_DEC (HCHO -> CO + H2),
        # MEOH_COMB (methanol + 1.5 O2 -> CO2 + 2 H2O), H2_OX (H2 + 0.5 O2 -> H2O)
        x_dehyd = hcho_formed + co
        x_dec = co
        x_comb = co2
        x_h2ox = (o2_used - 1.5 * x_comb) / 0.5
        feed = add(air, {"CH3OH": meoh_feed, "H2O": water_vap})
        out = add(feed, {"CH3OH": -meoh_conv, "HCHO": hcho_formed, "CO": co, "CO2": co2,
                         "H2": x_dehyd + x_dec - x_h2ox, "O2": -o2_used,
                         "H2O": 2 * x_comb + x_h2ox})
        return air, feed, out

    # outer loop: the HCHO lost with the off-gas depends on the off-gas volume
    hcho_formed = hcho_prod
    a_dry = 400.0
    for _ in range(40):
        # solve the dry air for an adiabatic bed at t_bed (secant on the energy balance)
        def resid(a):
            _, feed, out = reactor(a, hcho_formed)
            return h_gas(feed, I["t_reactor_in"]) - h_gas(out, I["t_bed"])
        a0, a1 = a_dry, a_dry * 1.05
        r0, r1 = resid(a0), resid(a1)
        for _ in range(60):
            a2 = a1 - r1 * (a1 - a0) / (r1 - r0)
            a0, r0, a1, r1 = a1, r1, a2, resid(a2)
            if abs(r1) < 1e-6:
                break
        a_dry = a1
        air, feed, out = reactor(a_dry, hcho_formed)
        nc = {k: out[k] for k in ("N2", "O2", "AR", "H2", "CO", "CO2")}
        v = sum(nc.values()) / (1 - z_w - z_m - z_h)
        hcho_new = hcho_prod + v * z_h
        if abs(hcho_new - hcho_formed) < 1e-10:
            break
        hcho_formed = hcho_new

    offgas = dict(nc)
    offgas.update({"H2O": v * z_w, "CH3OH": v * z_m, "HCHO": v * z_h})
    meoh_prod = out["CH3OH"] - offgas["CH3OH"]
    w_prod = (I["product_kg_h"] - hcho_prod * MW["HCHO"] - meoh_prod * MW["CH3OH"]) / MW["H2O"]
    product = {"HCHO": hcho_prod, "CH3OH": meoh_prod, "H2O": w_prod}
    pw_abs = w_prod + offgas["H2O"] - out["H2O"]

    # blower K101 and feed heater E101 (vaporiser column and superheater on LP steam)
    t_k101, p_k101 = blower(air, I["t_air"], I["p_air"], I["p_blower"], I["eta_blower"], I["eta_motor"])
    h_e101_in = (h_gas(air, t_k101) + meoh_feed * (HF["CH3OH"] - I["dhvap_meoh"])
                 + water_vap * (HF["H2O"] - I["dhvap_h2o"]))
    q_e101 = h_gas(feed, I["t_reactor_in"]) - h_e101_in
    # waste-heat boiler E102: reaction gas t_bed -> t_boiler_out, to MP steam
    q_e102 = h_gas(out, I["t_bed"]) - h_gas(out, I["t_boiler_out"])
    # absorber C201 (gas cooler, absorption stages, pump-around coolers): to cooling water
    h_in = h_gas(out, I["t_boiler_out"]) + pw_abs * (HF["H2O"] - I["dhvap_h2o"])
    h_prod = (hcho_prod * (HF["HCHO"] - I["dhsol_hcho"]) + meoh_prod * (HF["CH3OH"] - I["dhvap_meoh"])
              + w_prod * (HF["H2O"] - I["dhvap_h2o"])
              + I["product_kg_h"] * I["cp_liq_kj_kgk"] * (I["t_product"] - 298.15))
    q_c201 = h_in - h_gas(offgas, I["t_offgas"]) - h_prod

    # thermal oxidiser R301 with combustion air for y_o2_flue in the wet flue gas
    c = I["to_conv"]
    e = {k: offgas[k] * c for k in ("H2", "CO", "HCHO", "CH3OH")}
    o2_need = 0.5 * e["H2"] + 0.5 * e["CO"] + e["HCHO"] + 1.5 * e["CH3OH"]
    # change of moles on combustion: H2 and CO -0.5 each, HCHO 0, CH3OH +0.5 per kmol burnt
    d_mol = -0.5 * e["H2"] - 0.5 * e["CO"] + 0.5 * e["CH3OH"]
    s = sum(AIR_DRY.values())
    yo2_air = AIR_DRY["O2"] / s * (1 - I["air_h2o"])
    y = I["y_o2_flue"]
    n_off = sum(offgas.values())
    # O2: offgas O2 + yo2_air*CA - o2_need = y * (n_off + CA + d_mol)
    ca_wet = (y * (n_off + d_mol) + o2_need - offgas["O2"]) / (yo2_air - y)
    cair = humid_air(ca_wet * (1 - I["air_h2o"]), I["air_h2o"])
    t_k301, p_k301 = blower(cair, I["t_air"], I["p_air"], I["p_fan"], I["eta_blower"], I["eta_motor"])
    to_in = add(offgas, cair)
    t_mix = t_for_h(to_in, h_gas(offgas, I["t_offgas"]) + h_gas(cair, t_k301), 310)
    flue = add(to_in, {"H2": -e["H2"], "CO": -e["CO"], "HCHO": -e["HCHO"], "CH3OH": -e["CH3OH"],
                       "O2": -o2_need, "CO2": e["CO"] + e["HCHO"] + e["CH3OH"],
                       "H2O": e["H2"] + e["HCHO"] + 2 * e["CH3OH"]})
    q_r301 = h_gas(to_in, t_mix) - h_gas(flue, I["t_stack"])
    p_el = p_k101 + p_k301 + I["pumps_kw"]

    def show(name, d, t=None):
        tot = sum(d.values())
        comp = ", ".join(f"{k}: {n / tot:.6f}" for k, n in d.items() if n > 1e-12)
        ts = f" T={t:.2f} K" if t else ""
        print(f"{name}: {tot:.3f} kmol/h, {mass(d):.1f} kg/h{ts}\n   {{{comp}}}")

    sel = {"HCHO": hcho_formed / meoh_conv, "CO": out["CO"] / meoh_conv,
           "CO2": out["CO2"] / meoh_conv, "H2": out["H2"] / meoh_conv}
    print(f"methanol feed {meoh_feed:.4f} kmol/h = {meoh_feed * MW['CH3OH']:.1f} kg/h; "
          f"steam ballast {water_vap * MW['H2O']:.1f} kg/h ({water_vap / meoh_feed:.4f} mol/mol)")
    print("selectivity per kmol methanol converted (R101):",
          ", ".join(f"{k}: {x:.9f}" for k, x in sel.items()))
    print(f"dry air {a_dry:.3f} kmol/h, O2/methanol {air['O2'] / meoh_feed:.4f} mol/mol")
    show("S1 process air", air, I["t_air"])
    show("S6 reactor feed", feed, I["t_reactor_in"])
    show("S7 reaction gas", out, I["t_bed"])
    show("S10 off-gas", offgas, I["t_offgas"])
    show("S12 combustion air", cair, I["t_air"])
    show("S14 oxidiser feed", to_in, t_mix)
    show("S15 flue gas", flue, I["t_stack"])
    show("S11 product", product, I["t_product"])
    print(f"absorber water {pw_abs:.3f} kmol/h = {pw_abs * MW['H2O']:.1f} kg/h; "
          f"product methanol {meoh_prod * MW['CH3OH'] / I['product_kg_h'] * 100:.3f} wt%")
    t_hcho = hcho_prod * MW["HCHO"] / 1000
    print(f"off-gas {v * NM3:.0f} Nm3/h = {v * NM3 / t_hcho:.0f} Nm3/t HCHO; H2 {offgas['H2'] / v * 100:.2f} vol%; "
          f"CO2 {offgas['CO2'] / v * 100:.2f} vol%; CO {offgas['CO'] / v * 100:.3f} vol%")
    lhv = {"H2": 241822.0, "CO": 282949.0, "HCHO": 526612.0, "CH3OH": 676070.0}
    q_lhv = sum(offgas[k] * lhv[k] for k in lhv)
    print(f"off-gas LHV {q_lhv / (v * NM3):.0f} kJ/Nm3, {q_lhv / 1000 / t_hcho:.0f} MJ/t HCHO")
    print(f"K101 {t_k101:.2f} K {p_k101:.1f} kW; K301 {t_k301:.2f} K {p_k301:.1f} kW; total electricity "
          f"{p_el:.1f} kW = {p_el / t_hcho:.1f} kWh/t HCHO")
    print(f"E101 LP steam {q_e101 / 3600:.1f} kW; E102 MP steam {q_e102 / 3600:.1f} kW; C201 cooling "
          f"{q_c201 / 3600:.1f} kW; R301 HP steam {q_r301 / 3600:.1f} kW; mix in {t_mix:.2f} K")
    print(f"methanol per t HCHO {meoh_feed * MW['CH3OH'] / t_hcho:.1f} kg/t; net steam heat "
          f"{(q_e102 + q_r301 - q_e101) / 3600 / 1000 / t_hcho * 3.6:.3f} GJ/t HCHO")
    nf = sum(flue.values())
    for k in ("CO", "HCHO", "CH3OH", "H2"):
        print(f"flue {k}: {flue[k] * MW[k] * 1e6 / (nf * NM3):.2f} mg/Nm3 (wet)")
    tvoc = (flue["HCHO"] + flue["CH3OH"]) * 12.011 * 1e6 / (nf * NM3)
    print(f"flue TVOC {tvoc:.2f} mg C/Nm3; fossil CO2 {flue['CO2'] * MW['CO2']:.1f} kg/h")
    m_in = mass(air) + meoh_feed * MW["CH3OH"] + water_vap * MW["H2O"] + pw_abs * MW["H2O"] + mass(cair)
    m_out = I["product_kg_h"] + mass(flue)
    print(f"plant mass in {m_in:.2f} out {m_out:.2f} kg/h")
    print(f"masses: S1 {mass(air):.1f}, S3 {meoh_feed * MW['CH3OH']:.1f}, S4 {water_vap * MW['H2O']:.1f}, "
          f"S9 {pw_abs * MW['H2O']:.1f}, S10 {mass(offgas):.1f}, S12 {mass(cair):.1f} kg/h")

    def state(d):
        return {"flow": {"value": mass(d), "basis": "mass"},
                "composition": {"values": {k: n / sum(d.values()) for k, n in d.items()},
                                "basis": "mole_fraction"}}

    write_balance_output({"design": {
        "S1": state(air), "S2": {"temperature": t_k101},
        "S3": {"flow": {"value": meoh_feed * MW["CH3OH"], "basis": "mass"}},
        "S4": {"flow": {"value": water_vap * MW["H2O"], "basis": "mass"}},
        "S9": {"flow": {"value": pw_abs * MW["H2O"], "basis": "mass"}},
        "S10": state(offgas), "S11": state(product),
        "S12": state(cair), "S13": {"temperature": t_k301}, "S14": {"temperature": t_mix},
        "Q1": {"duty": p_k101}, "Q2": {"duty": I["pumps_kw"]}, "Q3": {"duty": p_k301},
        "Q4": {"duty": q_e101 / 3600}, "Q5": {"duty": q_e102 / 3600},
        "Q6": {"duty": q_c201 / 3600}, "Q7": {"duty": q_r301 / 3600}}})


def write_balance_output(cases):
    """With BALANCE_OUTPUT set, write the values the flowsheet cites from this script as JSON.

    The process library's balance-output contract (docs/adr/0027 of the library): case ->
    stream id -> quantity, in the flowsheet's units and basis. The library's
    scripts/check_balance_scripts.py re-runs this script and compares them with
    process/flowsheet.yaml.
    """
    import json
    import os
    from pathlib import Path

    target = os.environ.get("BALANCE_OUTPUT")
    if target:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": cases}
        Path(target).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
