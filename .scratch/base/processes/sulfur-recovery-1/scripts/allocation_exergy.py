"""Exergy per unit of the three co-products, for the exergy allocation of lca/lca.yaml (DESIGN.md
D-010): liquid sulfur (S28, per kg) and the exported HP and LP steam (Q1 and Q5 to Q8, per kWh
of heat above boiler feed water).

Run: cheme run scripts/allocation_exergy.py

Dead state 298.15 K, 101.325 kPa.
- Sulfur: chemical exergy of rhombic sulfur, 609.6 kJ/mol (standard chemical exergy of
  Szargut, Morris and Steward 1988, Exergy Analysis of Thermal, Chemical, and Metallurgical
  Processes, in Szargut's reference environment), plus the physical exergy of the liquid at
  S28's 433.15 K, (h - h0) - T0 (s - s0), from thermo 0.6.1's solid (PERRY151) and liquid
  (WEBBOOK_SHOMATE) heat capacities and its heat of fusion at 388.36 K (as scripts/balance.py).
- Steam: the exergy the boiler adds per kWh of the heat it adds, saturated steam at the level's
  pressure against boiler feed water at 378.15 K and that pressure (IAPWS-95 by CoolProp): a
  kWh of HP steam is worth more work than a kWh of LP steam.
"""

from CoolProp.CoolProp import PropsSI
from thermo.chemical import Chemical

T0, P0 = 298.15, 101325.0
BFW_T = 378.15
EX_S = 609.6     # kJ/mol, Szargut et al. (1988), S (rhombic)
M_S = 32.06      # g/mol, as the dataset's molar mass of the S atom (IUPAC 2021 abridged)
T_MELT = 388.36  # K, monoclinic sulfur (CRC)


def sulfur_liquid(T: float) -> float:
    """kJ/kg: chemical exergy plus the liquid's physical exergy at T."""
    s = Chemical("7704-34-9")
    cs, cl = s.HeatCapacitySolid, s.HeatCapacityLiquid
    dh = cs.T_dependent_property_integral(T0, T_MELT) + s.Hfusm + cl.T_dependent_property_integral(T_MELT, T)
    ds = (cs.T_dependent_property_integral_over_T(T0, T_MELT) + s.Hfusm / T_MELT
          + cl.T_dependent_property_integral_over_T(T_MELT, T))
    phys = (dh - T0 * ds) / M_S  # J/mol / (g/mol) = kJ/kg
    return EX_S * 1000.0 / M_S + phys, phys


def steam_per_kwh(p_kpa: float) -> float:
    """kJ of exergy per kWh of heat: saturated steam at p from boiler feed water at BFW_T."""
    p = p_kpa * 1000.0
    h1, s1 = PropsSI("H", "P", p, "T", BFW_T, "Water"), PropsSI("S", "P", p, "T", BFW_T, "Water")
    h2, s2 = PropsSI("H", "P", p, "Q", 1, "Water"), PropsSI("S", "P", p, "Q", 1, "Water")
    return ((h2 - h1) - T0 * (s2 - s1)) / (h2 - h1) * 3600.0


total, phys = sulfur_liquid(433.15)
print(f"SULF (S28, 433.15 K): chemical {EX_S * 1000.0 / M_S:.1f} + physical {phys:.1f} = {total:.1f} kJ/kg")
print(f"HPS (4500 kPa(a) saturated): {steam_per_kwh(4500):.1f} kJ per kWh of heat")
print(f"LPS (450 kPa(a) saturated): {steam_per_kwh(450):.1f} kJ per kWh of heat")
