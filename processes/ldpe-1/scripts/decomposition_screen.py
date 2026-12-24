# check-script: DESIGN.md D-009 (ethylene decomposition and emergency relief screen)
"""Hand screen of an ethylene decomposition in the tubular reactor (DESIGN.md D-009).

A screen, not a relief design. The unreacted ethylene of the reactor decomposes to carbon and
methane (C2H4 -> C + CH4) and in part to carbon and hydrogen (C2H4 -> 2 C + 2 H2). It gives the heat
released, the adiabatic temperature at constant pressure and at constant volume, the inventory
the relief devices release and the gas they pass. The polymer is taken as inert (it can decompose
too), the products as ideal gases, graphite with a constant heat capacity (ASSUMED).

One basis for the inventory and the constant-volume pressure: the closed tube volume, filled with
ethylene and melt at one uniform temperature and pressure, each phase with its own specific volume
(ideal mixing). The same moles of ethylene and the same volumes give the inventory, the starting
internal energy and the pressure. The gas pressure depends on the volume left to the gas, so it is
printed for three assumptions: the whole tube, the tube less the melt, and the tube less the melt
and the solid carbon. The pressures are ideal-gas indications, neither a lower nor an upper bound.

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
RHO_CARBON = 2000.0  # kg/m3, solid carbon, ASSUMED
T_MEAN = 520.0  # K, mean of the tube's contents (scripts/balance.py's tube): the basis of the screen
T_PEAK = 561.75  # K, the reactor's peak temperature (scripts/balance.py): the sensitivity
P_MEAN = 232500.0  # kPa(a), middle of the tube
TUBE_D = 0.080  # m
W_POLYMER = 0.5 * 0.295  # mean polymer mass fraction along the tube
T_FLOOR = 273.15


def v_melt(t: float) -> float:
    """m3/kg of melt (Azmi and Aziz 2017, as scripts/balance.py); no pressure dependence, ASSUMED."""
    return (0.949 + 4.988e-4 * (t - T_FLOOR)) / 1000.0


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
    print("tube %.2f m3, closed, at %.1f MPa; feed that continues until K-102 trips: %.1f kg/s" % (volume, P_MEAN / 1e3, feed / 3600.0))
    screen("basis: tube at its mean temperature", T_MEAN, volume)
    screen("sensitivity: whole tube at the peak temperature", T_PEAK, volume)


def screen(title: str, t0: float, volume: float) -> None:
    """Print the screen for a tube of `volume` m3 filled uniformly at t0 and P_MEAN."""
    m_ethylene = CP.PropsSI("MOLARMASS", "Ethylene")  # kg/mol
    v_ethylene = 1.0 / CP.PropsSI("D", "T", t0, "P", P_MEAN * 1e3, "Ethylene")  # m3/kg
    inventory = volume / ((1 - W_POLYMER) * v_ethylene + W_POLYMER * v_melt(t0))  # kg
    ethylene, polymer = inventory * (1 - W_POLYMER), inventory * W_POLYMER
    n = ethylene / m_ethylene  # mol
    v_polymer = polymer * v_melt(t0)  # m3

    gas = {k: HeatCapacityGas(CASRN=c) for k, c in (("CH4", "74-82-8"), ("H2", "1333-74-0"))}

    def h_gas(name: str, t: float) -> float:
        return gas[name].T_dependent_property_integral(298.15, t) / 1000.0  # kJ/mol

    # ethylene's real enthalpy and internal energy over the ideal gas at 298.15 K, kJ/mol
    ref = CP.PropsSI("HMOLAR", "T", 298.15, "P", 1e4, "Ethylene")
    h0 = (CP.PropsSI("HMOLAR", "T", t0, "P", P_MEAN * 1e3, "Ethylene") - ref) / 1000.0
    u0 = h0 - P_MEAN * v_ethylene * m_ethylene  # kPa m3/mol = kJ/mol
    ballast = polymer * CP_POLYMER / n  # kJ/(mol K) of inert melt per mol of ethylene

    print("%s, %.0f degC" % (title, t0 - T_FLOOR))
    print("  %.0f kg of reaction mixture = %.0f kg of ethylene in %.2f m3 + %.0f kg of melt in %.2f m3"
          % (inventory, ethylene, ethylene * v_ethylene, polymer, v_polymer))
    for share in (1.0, 0.875):  # share of the methane reaction; US 4,996,026 A: 85 to 95 %
        dh = share * (DHF_CH4 - DHF_C2H4) + (1 - share) * (-DHF_C2H4)
        n_ch4, n_h2, n_c = share, 2 * (1 - share), share + 2 * (1 - share)
        n_gas = n_ch4 + n_h2

        def products(t: float, melt: float) -> float:
            return (n_ch4 * h_gas("CH4", t) + n_h2 * h_gas("H2", t) + n_c * CP_GRAPHITE * (t - 298.15) / 1000.0
                    + melt * (t - t0))

        t_p, t_pb = (rise(lambda t: products(t, b), h0 - dh, 300.0, 4000.0) for b in (0.0, ballast))
        t_v, t_vb = (rise(lambda t: products(t, b) - n_gas * R * t / 1000.0, u0 - dh, 300.0, 5000.0) for b in (0.0, ballast))
        carbon = n * n_c * 0.012011  # kg
        print("  %.1f %% to methane: %.1f kJ/mol = %.0f kJ/kg; heat of the whole inventory %.1f GJ; %.0f kg of carbon in %.2f m3; gas %.0f Nm3"
              % (100 * share, -dh, -dh / m_ethylene, n * -dh / 1e6, carbon, carbon / RHO_CARBON, n * n_gas * 0.022414))
        print("    adiabatic, melt not heated / heated as ballast: %.0f / %.0f degC at constant pressure, %.0f / %.0f degC at constant volume"
              % tuple(t - T_FLOOR for t in (t_p, t_pb, t_v, t_vb)))
        for name, v_gas in (("whole tube", volume), ("tube less melt", volume - v_polymer),
                            ("tube less melt and carbon", volume - v_polymer - carbon / RHO_CARBON)):
            print("    ideal-gas pressure at constant volume, gas in the %s, %.2f m3: %.0f / %.0f MPa"
                  % (name, v_gas, *(n * n_gas * R * t / v_gas / 1e6 for t in (t_v, t_vb))))


if __name__ == "__main__":
    main()
