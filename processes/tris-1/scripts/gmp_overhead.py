"""The GMP finishing area's utilities of tris-1, an ASSUMED overhead (DESIGN.md D-012; added after review).

Run with `cheme run scripts/gmp_overhead.py`. The refining crystallisation, centrifuge, drying and packing of a
multi-compendial grade run in a classified area (EU GMP Annex 1 grade D, ISO 14644-1 class 8 at rest). No
layout exists for this concept, so core's `cheme assess facility-utilities` (ADR 0093, which reads the rooms
of layout/plant-model.yaml) is not run; the same formulas and constants are applied here to one ASSUMED
room, with the constants of core's data tables (domains/assessment/data/gmp-utilities.yaml):

- fans: specific fan power SFP 4 = 2000 W/(m3/s) per fan (EN 16798-3 category upper limit; ASSUMED for an
  air handling unit with HEPA terminal filters), supply and extract fans, around the clock (8760 h);
- outdoor air heated or cooled: 1.23 kJ/(m3 K) (ASHRAE Fundamentals 2021, ch. 18) times the degree-hours;
- air changes 20 per hour: the FDA (2004) sentence for ISO 8 supporting rooms, quoted in core's table.

ASSUMED here (no climate file, no room design): the room (150 m2 x 4 m), the outdoor air share (25 %), and
the degree-hours of a US Gulf Coast site (heating 24 000 K h, from 1000 K d; cooling 36 000 K h, from 1500 K d); the chillers' COP 3.
Humidification and dehumidification, purified-water production for cleaning and the vacuum pumps' utilities
are not counted. The overhead is a labelled sub-activity: the LCA states it apart (lca/lca.yaml consumables
`gmp-hvac-*`) and results.md gives the result without it (sensitivity).
"""

from __future__ import annotations

AREA_M2 = 150.0
HEIGHT_M = 4.0
ACH = 20.0
SFP_W_PER_M3S = 2000.0           # per fan
FANS = 2                         # supply and extract
OUTDOOR_FRACTION = 0.25
HEATING_KH = 24000.0             # K h per year (ASSUMED, a US Gulf Coast site)
COOLING_KH = 36000.0
COP = 3.0
SENSIBLE_KJ_PER_M3K = 1.23
HOURS = 8760.0
BATCHES = 834
OUTPUT_KG = 2000000.0


def main() -> None:
    flow_m3h = AREA_M2 * HEIGHT_M * ACH
    flow_m3s = flow_m3h / 3600.0
    fan_kw = SFP_W_PER_M3S * flow_m3s * FANS / 1000.0
    fan_kwh = fan_kw * HOURS
    outdoor = flow_m3h * OUTDOOR_FRACTION
    heat_kwh = SENSIBLE_KJ_PER_M3K * outdoor * HEATING_KH / 3600.0
    cool_kwh_th = SENSIBLE_KJ_PER_M3K * outdoor * COOLING_KH / 3600.0
    cool_kwh_el = cool_kwh_th / COP
    el = fan_kwh + cool_kwh_el
    print(f"supply air {flow_m3h:.0f} m3/h ({flow_m3s:.2f} m3/s), outdoor air {outdoor:.0f} m3/h")
    print(f"fans {fan_kw:.2f} kW -> {fan_kwh:.0f} kWh/a; heating {heat_kwh:.0f} kWh/a; cooling {cool_kwh_th:.0f} kWh/a thermal = {cool_kwh_el:.0f} kWh/a electric")
    print(f"electricity {el:.0f} kWh/a = {el / BATCHES:.2f} kWh per batch = {el / OUTPUT_KG:.4f} kWh/kg")
    print(f"heat {heat_kwh:.0f} kWh/a = {heat_kwh / BATCHES:.2f} kWh per batch = {heat_kwh / OUTPUT_KG:.4f} kWh/kg")


if __name__ == "__main__":
    main()
