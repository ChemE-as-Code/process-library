# check-script: DESIGN.md D-009 (ethylene decomposition and emergency relief screen)
"""Hand screen of an ethylene decomposition in the tubular reactor (DESIGN.md D-009).

A screen, not a relief design. The unreacted ethylene of the reactor decomposes to carbon and
methane (C2H4 -> C + CH4) and in part to carbon and hydrogen (C2H4 -> 2 C + 2 H2). It gives the heat
released, the adiabatic temperature at constant pressure and at constant volume, the inventory
the relief devices release and the gas they pass. The polymer is taken as inert (it can decompose
too), the products as ideal gases, graphite with a constant heat capacity (ASSUMED).

Run: cheme run scripts/decomposition_screen.py
"""

from __future__ import annotations

import math
from pathlib import Path

import CoolProp.CoolProp as CP
import yaml
from thermo.heat_capacity import HeatCapacityGas

ROOT = Path(__file__).resolve().parent.parent
R = 8.314462618
DHF_C2H4, DHF_CH4 = 52.56, -74.53  # kJ/mol, ideal gas at 298.15 K (chemicals 1.5.2, ATCT_G)
CP_GRAPHITE = 20.0  # J/(mol K), mean from 298 to 1900 K, ASSUMED
CP_POLYMER = 2.6  # kJ/(kg K), melt, ASSUMED (scripts/balance.py)
T_START = 561.75  # K, the reactor's peak temperature (scripts/balance.py)
P_MEAN = 232500.0  # kPa(a), middle of the tube
TUBE_D = 0.080  # m
T_FLOOR = 273.15


def rise(f, target: float, lo: float, hi: float) -> float:
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if f(mid) < target else (lo, mid)
    return 0.5 * (lo + hi)


def main() -> None:
    fs = yaml.safe_load((ROOT / "process/flowsheet.yaml").read_text(encoding="utf-8"))
    st = {s["id"]: s["state"]["design"] for s in fs["streams"] if s.get("kind") != "energy"}
    feed = st["S9"]["flow"]["value"]  # kg/h
    volume = math.pi / 4 * TUBE_D**2 * 4.5 * feed / 1000.0 / (math.pi * TUBE_D)  # m3, scripts/balance.py's tube
    rho = CP.PropsSI("D", "T", 520.0, "P", P_MEAN * 1e3, "Ethylene")
    inventory = volume * rho
    polymer = 0.5 * 0.295  # mean polymer mass fraction along the tube

    gas = {k: HeatCapacityGas(CASRN=c) for k, c in (("CH4", "74-82-8"), ("H2", "1333-74-0"))}

    def h_gas(name: str, t: float) -> float:
        return gas[name].T_dependent_property_integral(298.15, t) / 1000.0  # kJ/mol

    # ethylene's real enthalpy and internal energy over the ideal gas at 298.15 K, kJ/mol
    ref = CP.PropsSI("HMOLAR", "T", 298.15, "P", 1e4, "Ethylene")
    h0 = (CP.PropsSI("HMOLAR", "T", T_START, "P", P_MEAN * 1e3, "Ethylene") - ref) / 1000.0
    vmol = CP.PropsSI("MOLARMASS", "Ethylene") / CP.PropsSI("D", "T", T_START, "P", P_MEAN * 1e3, "Ethylene")
    u0 = h0 - P_MEAN * vmol  # kPa m3/mol = kJ/mol

    print("tube %.1f m3, %.0f kg of reaction mixture, %.0f kg of it ethylene" % (volume, inventory, inventory * (1 - polymer)))
    for share in (1.0, 0.875):  # share of the methane reaction; US 4,996,026 A: 85 to 95 %
        dh = share * (DHF_CH4 - DHF_C2H4) + (1 - share) * (-DHF_C2H4)
        n_ch4, n_h2, n_c = share, 2 * (1 - share), share + 2 * (1 - share)

        def products(t: float) -> float:
            return n_ch4 * h_gas("CH4", t) + n_h2 * h_gas("H2", t) + n_c * CP_GRAPHITE * (t - 298.15) / 1000.0

        n_gas = n_ch4 + n_h2
        t_p = rise(products, h0 - dh, 300.0, 4000.0)
        t_v = rise(lambda t: products(t) - n_gas * R * t / 1000.0, u0 - dh, 300.0, 5000.0)
        ballast = polymer / (1 - polymer) * 0.028054 * CP_POLYMER  # kJ/(mol K) of inert melt per mol of ethylene
        t_b = rise(lambda t: products(t) + ballast * (t - T_START), h0 - dh, 300.0, 4000.0)
        kg = inventory * (1 - polymer)
        print("%3.0f %% to methane: %.1f kJ/mol = %.0f kJ/kg; adiabatic to %.0f degC at constant pressure (%.0f with the melt heated as ballast), %.0f degC at constant volume"
              % (100 * share, -dh, -dh / 0.028054, t_p - T_FLOOR, t_b - T_FLOOR, t_v - T_FLOOR))
        print("      heat of the whole inventory %.1f GJ; %.0f kg of carbon; gas %.0f Nm3; ideal-gas pressure at constant volume %.0f MPa (a floor: real gas at this density lies above it)"
              % (kg / 0.028054 * -dh / 1e6, kg / 0.028054 * n_c * 0.012011, kg / 0.028054 * n_gas * 0.022414, n_gas * R * t_v / vmol / 1e6))
    print("feed that continues until K-102 trips: %.1f kg/s" % (feed / 3600.0))


if __name__ == "__main__":
    main()
