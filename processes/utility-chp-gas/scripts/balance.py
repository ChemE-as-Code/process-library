"""Design balance of utility-chp-gas: a 10 MW class industrial gas turbine with an unfired heat
recovery steam generator (HRSG) for saturated steam at 1100 kPa(a).

Run with `cheme run scripts/balance.py` in the process folder. It prints the balance of the
design case and, with the environment variable BALANCE_OUTPUT set, writes every value
process/flowsheet.yaml cites from it (library ADR 0027, contract balance-output/1).

The machine's data are System 3 of the US EPA Catalog of CHP Technologies (2015), Section 3,
Tables 3-2, 3-3 and 3-8 (SRC-1): net capacity, fuel input, exhaust flow and temperature, heat
recovered as steam, fuel gas pressure and booster power. What core calculates itself (`cheme
process propagate --fill`): the turbine exhaust from the fuel, the air and complete combustion
(the conversion step R101), and the generator's output Q1 as that step's energy balance less the
losses Q2. This script gives what core has no model for (DESIGN.md L-1, L-2): the losses Q2 at
which Q1 is SRC-1's capacity (the residual of SRC-1's own data, D-003), the water and steam side
(IAPWS-95 through CoolProp, D-004, D-005), the HRSG's stack temperature (D-004), the own use
(D-006), and the energy closure, efficiencies and exergy shares DESIGN.md quotes.
"""

from __future__ import annotations

import json
import math
import os
from pathlib import Path

from CoolProp.CoolProp import PropsSI

HERE = Path(__file__).resolve().parents[1]

# --- units ---------------------------------------------------------------------------------
LB = 0.45359237  # kg
BTU = 1.05505585262  # kJ (International Table)
PSI = 6.894757293  # kPa
ATM = 101.325  # kPa

# --- SRC-1, System 3 (Section 3, Tables 3-2 and 3-3) -----------------------------------------
P_GT = 9950.0  # kW, net electricity capacity
FUEL_MMBTU_H = 124.2  # MMBtu/h, fuel input on HHV
EXHAUST_KLB_H = 334.0  # 1000 lb/h, exhaust flow
T_EXH_F = 913.0  # degF, gas turbine exhaust temperature
T_STACK_EPA_F = 322.0  # degF, HRSG exhaust temperature (a check, D-004)
STEAM_MMBTU_H = 52.36  # MMBtu/h, steam output
STEAM_EPA_KLB_H = 52.32  # 1000 lb/h, steam output at 150 psig (a check, D-004)
P_FUEL_PSIG = 362.3  # psig, required fuel gas pressure
P_SUPPLY_PSIG = 150.0  # psig, the site's gas supply: one of Table 3-3's three, chosen (D-006)
W_BOOSTER = 113.0  # kW, fuel gas booster at that supply pressure

# --- water side: as utility-steam-ng-boiler (D-005) ------------------------------------------
P_STEAM = 1100.0  # kPa(a), saturated: steam/mp-11bara (D-002)
T_MU = 288.15  # K, demineralised make-up, ASSUMED
P_MU = 300.0  # kPa(a), ASSUMED
P_DA = 120.0  # kPa(a), deaerator, ASSUMED
VENT = 0.10  # vented share of the deaerator's steam, ASSUMED
BLOWDOWN = 0.04  # of the feedwater, ASSUMED
P_FW = 1250.0  # kPa(a), feed pump discharge, ASSUMED
ETA_PUMP = 0.60  # feed pump and motor, ASSUMED
HRSG_LOSS = 0.01  # share of the heat the gas gives up, casing loss, ASSUMED (D-004)

# --- gas side ----------------------------------------------------------------------------------
T_AIR = 288.15  # K, ISO ambient; dry, ASSUMED (D-003)
T_NG = 288.15  # K, ASSUMED
HHV = 55490.0  # kJ/kg methane, chemicals/chemicals.yaml
AIR = {"N2": 0.78084, "O2": 0.209476, "AR": 0.009684}
M = {"CH4": 16.043, "O2": 31.998, "N2": 28.014, "AR": 39.948, "CO2": 44.009, "H2O": 18.015}
R = 8.314462618  # kJ/(kmol K)

# --- allocation and comparison (D-008, D-009) --------------------------------------------------
T0 = 298.15  # K, dead state
ETA_BOILER = 0.87  # LHV, utility-steam-ng-boiler (EU 2015/2402 Annex II)
ETA_POWER_EU = 0.53  # LHV, EU 2015/2402 Annex I, natural gas, built from 2016
NG_NGCC = 0.1285  # kg/kWh, power-generation-1 (NETL's gas, 47.201 MJ/kg LHV)
LHV_NETL = 47201.0


def ideal_gas() -> dict[str, dict]:
    """The ideal-gas data of process/materials.yaml, the same core's conversion step uses."""
    import yaml

    doc = yaml.safe_load((HERE / "process" / "materials.yaml").read_text(encoding="utf-8"))
    return {c["id"]: c["ideal_gas"] for c in doc["components"]}


def h_ig(data: dict, t: float) -> float:
    """kJ/kmol: formation enthalpy at 298.15 K plus the integral of cp from 298.15 K to t."""
    a = [float(v) for v in data["cp_R"]] + [0.0] * (5 - len(data["cp_R"]))

    def integral(x: float) -> float:
        return sum(a[i] * x ** (i + 1) / (i + 1) for i in range(5))

    return data["dHf_298"] + R * (integral(t) - integral(298.15))


def mix_h(moles: dict[str, float], t: float, ig: dict) -> float:
    """kW for kmol/h: the enthalpy flow of an ideal-gas mixture."""
    return sum(n * h_ig(ig[c], t) for c, n in moles.items()) / 3600.0


def solve_t(moles: dict[str, float], target: float, start: float, ig: dict) -> float:
    """K at which the mixture carries *target* kW."""
    t = start
    for _ in range(100):
        cp = mix_h(moles, t + 0.5, ig) - mix_h(moles, t - 0.5, ig)
        t += (target - mix_h(moles, t, ig)) / cp
    return t


def water(prop: str, **state: float) -> float:
    """IAPWS-95 (CoolProp HEOS::Water): kPa, K and quality in; K, kJ/kg or kJ/(kg K) out."""
    (k1, v1), (k2, v2) = state.items()
    conv = {"P": 1000.0, "T": 1.0, "Q": 1.0, "H": 1000.0}
    out = PropsSI(prop, k1, v1 * conv[k1], k2, v2 * conv[k2], "Water")
    return out / 1000.0 if prop in ("H", "S") else out


def kelvin(fahrenheit: float) -> float:
    return (fahrenheit - 32.0) / 1.8 + 273.15


def balance() -> dict:
    """The design case: every number the flowsheet, the tests and DESIGN.md use."""
    ig = ideal_gas()
    d: dict = {}
    # --- fuel, air and exhaust (D-003) ---------------------------------------------------------
    fuel_hhv = FUEL_MMBTU_H * 1e6 * BTU / 3600.0  # kW
    m_fuel = round(fuel_hhv * 3600.0 / HHV, 2)
    m_air = round(EXHAUST_KLB_H * 1000.0 * LB - m_fuel, 1)
    lhv = -(h_ig(ig["CO2"], 298.15) + 2 * h_ig(ig["H2O"], 298.15) - h_ig(ig["CH4"], 298.15)) / M["CH4"]
    n_fuel = m_fuel / M["CH4"]
    n_air = m_air / sum(AIR[c] * M[c] for c in AIR)
    air = {c: n_air * x for c, x in AIR.items()}
    ng = {"CH4": n_fuel}
    flue = {"N2": air["N2"], "AR": air["AR"], "O2": air["O2"] - 2 * n_fuel, "CO2": n_fuel, "H2O": 2 * n_fuel}
    # the booster's electricity ends as heat of the gas (no intercooler, D-006)
    t_ng = round(solve_t(ng, mix_h(ng, T_NG, ig) + W_BOOSTER, 350.0, ig), 2)
    t_exh = round(kelvin(T_EXH_F), 2)
    duty = mix_h(air, T_AIR, ig) + mix_h(ng, t_ng, ig) - mix_h(flue, t_exh, ig)
    q_gt_loss = round(duty - P_GT, 2)
    # --- water side (D-004, D-005) -----------------------------------------------------------------
    h_g, h_f = water("H", P=P_STEAM, Q=1.0), water("H", P=P_STEAM, Q=0.0)
    h_mu = water("H", T=T_MU, P=P_MU)
    h_da_f, h_da_g = water("H", P=P_DA, Q=0.0), water("H", P=P_DA, Q=1.0)
    rho_da = PropsSI("D", "P", P_DA * 1000.0, "Q", 0.0, "Water")
    dh_pump = (P_FW - P_DA) / rho_da / ETA_PUMP  # kJ/kg, the loss heats the water
    h_fw = h_da_f + dh_pump
    q_rec = STEAM_MMBTU_H * 1e6 * BTU / 3600.0  # kW to the water side
    a = 1.0 / (1.0 - BLOWDOWN)
    m_gen = q_rec * 3600.0 / (h_g + a * BLOWDOWN * h_f - a * h_fw)
    m_fw = a * m_gen
    m_bd = m_fw - m_gen
    m_da = m_fw * (h_da_f - h_mu) / (h_g - (1.0 - VENT) * h_mu - VENT * h_da_g)
    m_vent = VENT * m_da
    m_mu = m_fw - (1.0 - VENT) * m_da
    m_export = m_gen - m_da
    w_pump = m_fw * dh_pump / 3600.0
    # --- HRSG gas side (D-004) -----------------------------------------------------------------------
    q_hrsg_loss = q_rec * HRSG_LOSS / (1.0 - HRSG_LOSS)
    t_stack = round(solve_t(flue, mix_h(flue, t_exh, ig) - q_rec - q_hrsg_loss, 430.0, ig), 2)
    w_net = P_GT - W_BOOSTER - w_pump
    # pinch: the gas where the feedwater starts to boil has given up the evaporation's heat (the
    # casing loss in proportion); its temperature must stay above saturation (D-004)
    q_evap = m_gen * (h_g - h_f) / 3600.0
    t_pinch = solve_t(flue, mix_h(flue, t_exh, ig) - q_evap / (1.0 - HRSG_LOSS), 480.0, ig)
    pinch = t_pinch - water("T", P=P_STEAM, Q=0.0)
    # --- energy closure over the boundary, LHV, gases against 298.15 K, water against the make-up ---
    fuel_lhv = m_fuel * lhv / 3600.0

    def sensible(moles: dict[str, float], t: float) -> float:
        return mix_h(moles, t, ig) - mix_h(moles, 298.15, ig)

    useful = m_export * (h_g - h_mu) / 3600.0
    closure = {
        "fuel LHV": fuel_lhv,
        "net power": w_net,
        "steam heat above make-up": useful,
        "stack, sensible": sensible(flue, t_stack),
        "turbine-generator losses": q_gt_loss,
        "HRSG casing": q_hrsg_loss,
        "blowdown": m_bd * (h_f - h_mu) / 3600.0,
        "deaerator vent": m_vent * (h_da_g - h_mu) / 3600.0,
        "air and fuel below 298.15 K": -sensible(air, T_AIR) - sensible(ng, T_NG),
    }
    residual = fuel_lhv - sum(v for k, v in closure.items() if k != "fuel LHV")
    # --- exergy shares (D-008): steam raised from the make-up at 15 degC -----------------------------
    s_g, s_mu = water("S", P=P_STEAM, Q=1.0), water("S", T=T_MU, P=P_STEAM)
    dh = h_g - water("H", T=T_MU, P=P_STEAM)
    t_mean = dh / (s_g - s_mu)
    ex_steam = dh * (1.0 - T0 / t_mean)  # kJ/kg
    ex_kw = m_export * ex_steam / 3600.0
    share_steam = ex_kw / (ex_kw + w_net)
    m_co2 = n_fuel * M["CO2"]
    d.update(locals())
    d.pop("d")
    return d


def main() -> None:
    b = balance()
    print(f"fuel {b['m_fuel']:.2f} kg/h, {b['fuel_hhv']:.1f} kW HHV, {b['fuel_lhv']:.1f} kW LHV ({b['lhv']:.1f} kJ/kg)")
    print(f"air {b['m_air']:.1f} kg/h; exhaust {sum(b['flue'][c] * M[c] for c in b['flue']):.1f} kg/h at {b['t_exh']:.2f} K")
    total = sum(b["flue"].values())
    print("flue mole fractions", {c: round(n / total, 6) for c, n in b["flue"].items()},
          f"O2 dry {b['flue']['O2'] / (total - b['flue']['H2O']) * 100:.2f} %")
    print(f"R101 energy balance {b['duty']:.1f} kW = {P_GT:.0f} kW generator + {b['q_gt_loss']:.1f} kW losses"
          f" ({b['q_gt_loss'] / b['fuel_lhv'] * 100:.2f} % of the fuel's LHV)")
    print(f"booster: gas {T_NG} to {b['t_ng']} K, {W_BOOSTER:.0f} kW; feed pump {b['w_pump']:.2f} kW; net {b['w_net']:.2f} kW")
    print(f"HRSG: {b['q_rec']:.1f} kW to the water side, casing {b['q_hrsg_loss']:.1f} kW, stack {b['t_stack']:.2f} K"
          f" ({(b['t_stack'] - 273.15) * 1.8 + 32:.0f} degF; SRC-1 {T_STACK_EPA_F:.0f} degF), pinch {b['pinch']:.1f} K")
    print(f"steam generated {b['m_gen']:.1f} (SRC-1 {STEAM_EPA_KLB_H * 1000 * LB:.0f} at 150 psig), to deaerator {b['m_da']:.1f},"
          f" export {b['m_export']:.1f}, vent {b['m_vent']:.1f}, blowdown {b['m_bd']:.1f}, feedwater {b['m_fw']:.1f}, make-up {b['m_mu']:.1f} kg/h")
    print("energy (kW, % of the fuel's LHV):")
    for key, value in b["closure"].items():
        print(f"  {key:30s} {value:10.1f} {value / b['fuel_lhv'] * 100:7.2f}")
    print(f"  {'residual':30s} {b['residual']:10.3f}")
    eta_e, eta_q = b["w_net"] / b["fuel_lhv"], b["useful"] / b["fuel_lhv"]
    print(f"efficiency LHV: electrical {eta_e:.4f}, steam {eta_q:.4f}, total {eta_e + eta_q:.4f}; HHV total"
          f" {(b['w_net'] + b['useful']) / b['fuel_hhv']:.4f}; SRC-1's own definition"
          f" {(P_GT + b['q_rec']) / b['fuel_hhv']:.4f} HHV")
    print(f"exergy: Tm {b['t_mean']:.2f} K, steam {b['ex_steam']:.2f} kJ/kg, {b['ex_kw']:.1f} kW; share steam {b['share_steam']:.4f},"
          f" electricity {1 - b['share_steam']:.4f}")
    co2 = b["m_co2"]
    steam_t, mwh = b["m_export"] / 1000.0, b["w_net"] / 1000.0
    print(f"CO2 {co2:.1f} kg/h: {co2 * b['share_steam'] / steam_t:.1f} kg/t steam, {co2 * (1 - b['share_steam']) / mwh:.1f} kg/MWh;"
          f" fuel {b['m_fuel'] * b['share_steam'] / steam_t:.2f} kg/t steam, {b['m_fuel'] * (1 - b['share_steam']) / mwh:.2f} kg/MWh")
    energy_share = b["useful"] / (b["useful"] + b["w_net"])
    print(f"energy allocation instead: steam {energy_share:.4f}, {co2 * energy_share / steam_t:.1f} kg CO2/t steam")
    boiler = b["useful"] / ETA_BOILER
    for name, power in (("EU reference 53 %", b["w_net"] / ETA_POWER_EU), ("power-generation-1", b["w_net"] * NG_NGCC * LHV_NETL / 3600.0)):
        separate = boiler + power
        print(f"separate production, {name}: boiler {boiler:.0f} + power {power:.0f} = {separate:.0f} kW LHV; saving"
              f" {(1 - b['fuel_lhv'] / separate) * 100:.1f} %")

    def r(x: float, n: int = 1) -> float:
        return round(x, n)

    t_sat, t_da = water("T", P=P_STEAM, Q=1.0), water("T", P=P_DA, Q=0.0)
    # the vapour rounded up: a hundredth below saturation a property package reads liquid water
    t_vap = math.ceil(t_sat * 100.0) / 100.0
    design = {
        "S1": {"flow": r(b["m_air"])},
        "S2": {"flow": b["m_fuel"], "pressure": r(P_SUPPLY_PSIG * PSI + ATM)},
        "S3": {"temperature": b["t_ng"], "pressure": r(P_FUEL_PSIG * PSI + ATM)},
        "S4": {"temperature": b["t_exh"]},
        "S5": {"temperature": b["t_stack"]},
        "S6": {"flow": r(b["m_mu"])},
        "S7": {"flow": r(b["m_da"]), "temperature": r(water("T", P=P_DA, H=b["h_g"]), 2)},
        "S8": {"flow": r(b["m_vent"]), "temperature": r(t_da, 2)},
        "S9": {"flow": r(b["m_fw"]), "temperature": r(t_da, 2)},
        "S10": {"temperature": r(water("T", P=P_FW, H=b["h_fw"]), 2)},
        "S11": {"flow": r(b["m_gen"]), "temperature": t_vap},
        "S12": {"flow": r(b["m_export"]), "temperature": t_vap},
        "S13": {"temperature": t_vap},
        "S14": {"flow": r(b["m_bd"]), "temperature": r(t_sat, 2)},
        "Q2": {"duty": b["q_gt_loss"]},
        "Q3": {"duty": r(b["q_hrsg_loss"], 2)},
        "Q4": {"duty": W_BOOSTER},
        "Q5": {"duty": r(b["w_pump"], 2)},
        "Q6": {"duty": r(b["w_net"], 2)},
        "Q7": {"duty": r(b["q_rec"])},
    }
    target_file = os.environ.get("BALANCE_OUTPUT")
    if target_file:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}", "cases": {"design": design}}
        Path(target_file).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")
    else:
        print(json.dumps(design, indent=1, default=float))


if __name__ == "__main__":
    main()
