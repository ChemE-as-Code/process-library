"""Design flows in kg/h and duties in kW. See DESIGN.md D1–D3."""
import json

chlorine = 12500
extent = chlorine / 70.906
base = 2 * extent * 39.997
converted = 2 * extent * 58.443
liquor = base / 0.105
salt = liquor * 0.15
water = liquor - base - salt
residual = 0.02 * base
evaporated = water - 0.98 * base
# Remaining current splits water. Oxygen leaves at the condenser.
efficiency = 0.97
oxygen = extent * (1 / efficiency - 1) / 2
hydrogen = (extent + 2 * oxygen) * 2.016
brine_water = water + (2 * extent + 2 * oxygen) * 18.015 + 7000
calcium = (converted + residual) * 0.003 / 136.14
acid = 200
flows = {
    "Fresh salt": dict(NaCl=converted + residual, CaSO4=calcium * 136.14),
    "Makeup": dict(H2O=brine_water - evaporated - 3800 - 3000),
    "Soda ash": dict(Na2CO3=calcium * 105.99),
    "Cake": dict(CaCO3=calcium * 100.09),
    "Sulfate bleed": dict(Na2SO4=calcium * 142.04),
    "Brine": dict(NaCl=converted + salt, H2O=brine_water, Na2SO4=calcium * 142.04),
    "Cell liquor": dict(NaCl=salt, NaOH=base, H2O=water, Na2SO4=calcium * 142.04),
    "Recovered crystals": dict(NaCl=salt - residual),
    "Condensate": dict(H2O=evaporated),
    "Caustic": dict(NaOH=base, NaCl=residual, H2O=0.98 * base),
    "Wet chlorine": dict(Cl2=chlorine, O2=oxygen * 31.998, H2O=4000),
    "Cooler return": dict(H2O=3800),
    "Dry gas": dict(Cl2=chlorine, O2=oxygen * 31.998),
    "Drying acid": dict(H2SO4=acid * 0.98, H2O=acid * 0.02),
    "Spent acid": dict(H2SO4=acid * 0.98, H2O=acid * 0.02 + 200),
    "Liquid chlorine": dict(Cl2=chlorine),
    "Noncondensables": dict(O2=oxygen * 31.998),
    "Wet hydrogen": dict(H2=hydrogen, H2O=3000),
    "Hydrogen return": dict(H2O=3000),
    "Hydrogen": dict(H2=hydrogen),
    "Rectifier AC": 2770 * chlorine / 1000,
    "Auxiliary power": 167 * chlorine / 1000,
    "Refrigeration": 60 * chlorine / 1000,
    "Steam heat": base * 2.627 * 2000 / 3600,
    "Hydrogen blower": 10 * chlorine / 1000,
}
if __name__ == "__main__":
    print(json.dumps(flows, indent=2))
