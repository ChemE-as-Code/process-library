"""Design balance of utility-steam-ng-boiler: a natural-gas fired packaged boiler for saturated
steam at 1100 kPa(a), with a deaerator on demineralised make-up and continuous blowdown.

Run with `cheme run scripts/balance.py` in the process folder. It prints the balance of the
design case and, with the environment variable BALANCE_OUTPUT set, writes every value
process/flowsheet.yaml cites from it (library ADR 0027, contract balance-output/1).

What core calculates itself (`cheme process propagate --fill`): the flue gas of the burner
R101 from the fuel, the air and the complete combustion of methane (a conversion step), and its
heat to the water side Q1 from the ideal-gas enthalpies of process/materials.yaml, less the
shell loss Q2. This script gives what core has no model for (DESIGN.md L-1): the water and steam
states (IAPWS-95 through CoolProp), the deaerator's heat balance with its vent (D-004), the
blowdown (D-005), the fuel from the boiler efficiency (D-003), the stack temperature at which
core's Q1 equals the water side's duty, and the fan and pump powers (D-007). Every input is
sourced (SRC-n) or ASSUMED in DESIGN.md.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

from CoolProp.CoolProp import PropsSI

HERE = Path(__file__).resolve().parents[1]

# --- design basis (D-002) ------------------------------------------------------------------
STEAM = 20_000.0        # kg/h saturated steam exported to the site header, ASSUMED (D-002)
P_STEAM = 1100.0        # kPa(a), saturated: the library's MP level, steam/mp-11bara (D-002)
T_MU = 288.15           # K, demineralised make-up, ASSUMED as the Tier 1 dataset (D-004)
P_MU = 300.0            # kPa(a), make-up header, ASSUMED (D-004)
P_DA = 120.0            # kPa(a), deaerator: 104.8 degC, inside SRC-3's 215 to over 350 degF (D-004)
VENT = 0.10             # vented share of the deaerator's steam: SRC-3 "usually 5% to 14%", ASSUMED mid (D-004)
BLOWDOWN = 0.04         # of feedwater: SRC-4 4 to 8 %, low end for demineralised make-up (D-005)
P_FW = 1250.0           # kPa(a), feed pump discharge: steam pressure plus 150 kPa, ASSUMED (D-007)
ETA_PUMP = 0.60         # feed pump and motor, ASSUMED (D-007)
ETA_LHV = 0.87          # boiler efficiency, steam heat over fuel LHV: SRC-1 (D-003)
SHELL = 0.01            # shell (radiation) loss, share of the fuel's LHV input, ASSUMED (D-003)
EXCESS_AIR = 0.15       # SRC-2 table row 15.0 % excess air, 3.0 % O2 (D-006)
T_AIR = 288.15          # K, ambient dry air, ASSUMED (D-006)
P_AIR = 101.325         # kPa(a)
DP_FAN = 2.5            # kPa, forced-draught fan: burner, furnace and flue path, ASSUMED (D-007)
ETA_FAN = 0.65          # fan and motor, ASSUMED (D-007)
P_NG = 400.0            # kPa(a), natural gas at the burner train, ASSUMED (D-006)
T_NG = 288.15           # K
HHV_REGISTRY = 55490.0  # kJ/kg methane, chemicals/chemicals.yaml (the AP-42 factors' activity, D-008)

# --- air: dry air of the U.S. Standard Atmosphere 1976 (chemicals/chemicals.yaml air), argon
# lumped with CO2 and the traces (0.009684), ASSUMED (D-006)
AIR = {"N2": 0.78084, "O2": 0.209476, "AR": 0.009684}
M = {"CH4": 16.043, "O2": 31.998, "N2": 28.014, "AR": 39.948, "CO2": 44.009, "H2O": 18.015}
R = 8.314462618  # kJ/(kmol K)


def ideal_gas() -> dict[str, dict]:
    """The ideal-gas data of process/materials.yaml, the same core's conversion step uses."""
    import yaml

    doc = yaml.safe_load((HERE / "process" / "materials.yaml").read_text(encoding="utf-8"))
    return {c["id"]: c["ideal_gas"] for c in doc["components"]}


def h_ig(data: dict, t: float) -> float:
    """kJ/kmol: formation enthalpy at 298.15 K plus the integral of cp from 298.15 K to t."""
    # float(): YAML 1.1 reads an exponent without a dot (7e-08) as a string
    a = [float(v) for v in data["cp_R"]] + [0.0] * (5 - len(data["cp_R"]))

    def integral(x: float) -> float:
        return sum(a[i] * x ** (i + 1) / (i + 1) for i in range(5))

    return data["dHf_298"] + R * (integral(t) - integral(298.15))


def mix_h(moles: dict[str, float], t: float, ig: dict) -> float:
    """kW for kmol/h: the enthalpy flow of an ideal-gas mixture."""
    return sum(n * h_ig(ig[c], t) for c, n in moles.items()) / 3600.0


def water(prop: str, **state) -> float:
    """IAPWS-95 (CoolProp HEOS::Water), SI in, kJ, kPa and K out as named."""
    keys = list(state.items())
    (k1, v1), (k2, v2) = keys
    conv = {"P": 1000.0, "T": 1.0, "Q": 1.0, "H": 1000.0}
    out = PropsSI(prop, k1, v1 * conv[k1], k2, v2 * conv[k2], "Water")
    return out / 1000.0 if prop in ("H", "P") else out


def main() -> None:
    ig = ideal_gas()
    # --- water and steam states (IAPWS-95) -----------------------------------------------
    t_sat = water("T", P=P_STEAM, Q=1.0)
    h_g = water("H", P=P_STEAM, Q=1.0)
    h_f = water("H", P=P_STEAM, Q=0.0)
    h_mu = water("H", T=T_MU, P=P_MU)
    h_mu_atm = water("H", T=T_MU, P=101.325)
    t_da = water("T", P=P_DA, Q=0.0)
    h_da_f = water("H", P=P_DA, Q=0.0)
    h_da_g = water("H", P=P_DA, Q=1.0)
    t_letdown = water("T", P=P_DA, H=h_g)  # isenthalpic let-down of MP steam to the deaerator
    rho_da = PropsSI("D", "P", P_DA * 1000.0, "Q", 0.0, "Water")
    # --- deaerator and drum: steam export, deaerator steam, vent, blowdown (D-004, D-005) --
    # unknown m_da (deaerator steam): feedwater m_fw = (STEAM + m_da) / (1 - BLOWDOWN),
    # vent = VENT m_da, make-up m_mu = m_fw - (1 - VENT) m_da,
    # deaerator heat: m_mu h_mu + m_da h_g = m_fw h_da_f + VENT m_da h_da_g (linear in m_da)
    a = 1.0 / (1.0 - BLOWDOWN)
    # m_mu = a (STEAM + m_da) - (1 - VENT) m_da
    coef = (a - (1.0 - VENT)) * h_mu + h_g - a * h_da_f - VENT * h_da_g
    const = a * STEAM * h_mu - a * STEAM * h_da_f
    m_da = -const / coef
    m_fw = a * (STEAM + m_da)
    m_vent = VENT * m_da
    m_mu = m_fw - (1.0 - VENT) * m_da
    m_bd = BLOWDOWN * m_fw
    m_gen = STEAM + m_da
    # --- feed pump (D-007): the loss heats the water ------------------------------------------
    w_pump = m_fw / rho_da * (P_FW - P_DA) / ETA_PUMP / 3600.0  # kW (kPa m3/h)
    h_fw = h_da_f + w_pump * 3600.0 / m_fw
    t_fw = water("T", P=P_FW, H=h_fw)
    # --- water side of the boiler -------------------------------------------------------------
    q_water = (m_gen * h_g + m_bd * h_f - m_fw * h_fw) / 3600.0  # kW
    # --- fuel from the efficiency (D-003) -------------------------------------------------
    dhc = h_ig(ig["CO2"], 298.15) + 2 * h_ig(ig["H2O"], 298.15) - h_ig(ig["CH4"], 298.15)  # kJ/kmol
    lhv = -dhc / M["CH4"]  # kJ/kg, water as vapour, from the formation enthalpies
    q_useful = STEAM * (h_g - h_mu_atm) / 3600.0  # kW: export steam above make-up at 15 degC
    m_fuel = q_useful * 3600.0 / (ETA_LHV * lhv)
    n_fuel = m_fuel / M["CH4"]
    q_shell = SHELL * m_fuel * lhv / 3600.0
    # --- air (D-006) and fan (D-007) --------------------------------------------------------
    n_o2 = 2.0 * n_fuel * (1.0 + EXCESS_AIR)
    n_air = n_o2 / AIR["O2"]
    air = {c: n_air * x for c, x in AIR.items()}
    m_air = sum(air[c] * M[c] for c in air)
    m_air_mol = m_air / n_air
    rho_air = P_AIR * m_air_mol / (R * T_AIR)
    w_fan = m_air / rho_air * DP_FAN / ETA_FAN / 3600.0  # kW
    # the fan's whole input heats the air: solve its outlet temperature on the ideal-gas enthalpy
    h_air_in = mix_h(air, T_AIR, ig)
    t_air_fan = T_AIR
    for _ in range(50):
        cp = (mix_h(air, t_air_fan + 0.5, ig) - mix_h(air, t_air_fan - 0.5, ig))
        t_air_fan += (h_air_in + w_fan - mix_h(air, t_air_fan, ig)) / cp
    # --- burner: complete combustion (D-006), stack temperature that gives Q1 = q_water -------
    flue = {"N2": air["N2"], "AR": air["AR"], "O2": air["O2"] - 2.0 * n_fuel,
            "CO2": n_fuel, "H2O": 2.0 * n_fuel}
    h_in = mix_h(air, t_air_fan, ig) + mix_h({"CH4": n_fuel}, T_NG, ig)
    target = h_in - q_water - q_shell  # kW the flue gas leaves with
    t_stack = 500.0
    for _ in range(100):
        cp = mix_h(flue, t_stack + 0.5, ig) - mix_h(flue, t_stack - 0.5, ig)
        t_stack += (target - mix_h(flue, t_stack, ig)) / cp
    t_stack = round(t_stack, 2)
    q1_core = h_in - mix_h(flue, t_stack, ig) - q_shell  # what core's conversion step writes
    m_flue = sum(flue[c] * M[c] for c in flue)
    x_flue = {c: n / sum(flue.values()) for c, n in flue.items()}
    o2_dry = flue["O2"] / (sum(flue.values()) - flue["H2O"])
    # --- losses and benchmarks ----------------------------------------------------------------
    fuel_lhv_kw = m_fuel * lhv / 3600.0
    fuel_hhv_kw = m_fuel * HHV_REGISTRY / 3600.0
    stack_loss = mix_h(flue, t_stack, ig) - mix_h(flue, 298.15, ig) - (h_in - mix_h(air, 298.15, ig) - mix_h({"CH4": n_fuel}, 298.15, ig))
    q_bd = m_bd * (h_f - h_mu_atm) / 3600.0
    q_vent = m_vent * (h_da_g - h_mu_atm) / 3600.0
    dT_F = (t_stack - T_AIR) * 1.8
    eta_hhv = q_useful / fuel_hhv_kw
    combustion_eff_hhv = 1.0 - stack_loss / fuel_hhv_kw - (fuel_hhv_kw - fuel_lhv_kw) / fuel_hhv_kw

    print(f"saturation {t_sat:.2f} K, h_g {h_g:.3f}, h_f {h_f:.3f}, h_mu {h_mu:.3f} (1 atm {h_mu_atm:.3f}) kJ/kg")
    print(f"deaerator {t_da:.2f} K, h_f {h_da_f:.3f}, h_g {h_da_g:.3f}; let-down steam {t_letdown:.2f} K")
    print(f"steam generated {m_gen:.1f}, export {STEAM:.1f}, to deaerator {m_da:.1f}, vent {m_vent:.1f} kg/h")
    print(f"feedwater {m_fw:.1f}, make-up {m_mu:.1f}, blowdown {m_bd:.1f} kg/h; feedwater {t_fw:.2f} K")
    print(f"water-side duty {q_water:.1f} kW; useful heat {q_useful:.1f} kW")
    print(f"fuel {m_fuel:.2f} kg/h (LHV {lhv:.1f} kJ/kg, {fuel_lhv_kw:.1f} kW LHV, {fuel_hhv_kw:.1f} kW HHV)")
    print(f"air {m_air:.1f} kg/h ({n_air:.3f} kmol/h), fan {w_fan:.2f} kW, air after fan {t_air_fan:.2f} K")
    print(f"flue {m_flue:.1f} kg/h, stack {t_stack:.2f} K ({t_stack - 273.15:.1f} degC), O2 dry {o2_dry*100:.2f} %")
    print(f"Q1 as core computes it {q1_core:.1f} kW (water side {q_water:.1f}); shell loss {q_shell:.1f} kW")
    print(f"pump {w_pump:.2f} kW; electricity {w_pump + w_fan:.2f} kW = {(w_pump + w_fan) / STEAM * 1000:.3f} kWh/t")
    print(f"losses (kW): stack {stack_loss:.1f}, shell {q_shell:.1f}, blowdown {q_bd:.1f}, vent {q_vent:.1f}; "
          f"sum + useful {stack_loss + q_shell + q_bd + q_vent + q_useful:.1f} vs fuel LHV + power {fuel_lhv_kw + w_pump + w_fan:.1f}")
    print(f"efficiency: {q_useful / fuel_lhv_kw:.4f} LHV, {eta_hhv:.4f} HHV; combustion efficiency (HHV, SRC-2 sense) {combustion_eff_hhv:.4f} at dT {dT_F:.0f} F")
    print(f"per t steam: fuel {m_fuel / STEAM * 1000:.3f} kg, make-up {m_mu / STEAM * 1000:.2f} kg, blowdown {m_bd / STEAM * 1000:.2f} kg, vent {m_vent / STEAM * 1000:.2f} kg")
    print(f"flue mole fractions {', '.join(f'{c} {x:.6f}' for c, x in x_flue.items())}")

    r = lambda v, n=1: round(v, n)  # noqa: E731
    design = {
        "S1": {"flow": r(m_mu)},
        "S2": {"flow": r(m_da), "temperature": r(t_letdown, 2)},
        "S3": {"flow": r(m_vent), "temperature": r(t_da, 2)},
        "S4": {"flow": r(m_fw), "temperature": r(t_da, 2)},
        "S5": {"flow": r(m_fw), "temperature": r(t_fw, 2)},
        "S6": {"flow": r(m_gen), "temperature": r(t_sat, 2)},
        "S7": {"flow": r(STEAM), "temperature": r(t_sat, 2)},
        "S8": {"flow": r(m_da), "temperature": r(t_sat, 2)},
        "S9": {"flow": r(m_bd), "temperature": r(t_sat, 2)},
        "S10": {"flow": r(m_air, 2)},
        "S11": {"temperature": r(t_air_fan, 2)},
        "S12": {"flow": r(m_fuel, 2)},
        "S13": {"temperature": t_stack},
        "Q2": {"duty": r(q_shell, 2)},
        "Q3": {"duty": r(w_pump, 2)},
        "Q4": {"duty": r(w_fan, 2)},
    }
    target_file = os.environ.get("BALANCE_OUTPUT")
    if target_file:
        doc = {"contract": "balance-output/1", "script": f"scripts/{Path(__file__).name}",
               "cases": {"design": design}}
        Path(target_file).write_text(json.dumps(doc, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
