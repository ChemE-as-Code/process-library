# Chlor-alkali by non-asbestos diaphragm cells

Tier 2 concept, unreviewed. At an ASSUMED 8000 h/a the plant exports
100 kt/a liquid chlorine, 50 wt% caustic containing 1 wt% NaCl, and
dry hydrogen. The [membrane comparator](../chlor-alkali-1/) exports gas.
Exclude liquefaction when comparing like boundaries.

Triple-effect evaporation of 10.5% liquor takes 2.96 t steam/t chlorine.
The 2770 AC kWh/t cell load and 2.627 t steam/t dry NaOH are inside
the [BREF ranges](../../benchmarks/chlor-alkali.yaml) by design.
Whole plant power is 3007 kWh/t including liquefaction.

Run `python3 scripts/balance.py` for component rates and duties,
`cheme process build` for the BFD/PFD and `cheme assess lca --write`
for the preliminary inventory. See [DESIGN.md](DESIGN.md) for sources.

**ASSUMED** salt assay, current efficiency, gas moisture, complete
recovery and utility splits. **OPEN** electrolyte and refrigeration
modelling, chlorate, carryover, diaphragm replacement, cooling water,
trace releases, oxygen flow identity, CPC classification and site data.
Screening shares approximate sector allocation for salt. Background
gaps preclude a complete footprint.
