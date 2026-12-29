# EVA hot-melt adhesive for carton sealing

[Issue #954](https://github.com/ChemE-as-Code/process-library/issues/954) · P2 · Industrial product family · Discovery only. No process ID reserved.

## Product and gate

Choose a non-pressure-sensitive packaging adhesive sold as **bagged solid pellets** (ASSUMED form). The customer melts it to wet the carton and cooling sets the joint. EVA offers an open packaging formulation with an identified commercial polymer [3] and a screening inventory in the library. Carton performance and resistance to pellets sticking together in storage remain OPEN.

Start at receipt of purchased ingredients. Weigh, melt and batch mix, screen the melt, form strands, cool indirectly, cut, inspect and bag (ASSUMED sequence). Return clean same-grade rejects to the next charge. Upstream monomer production and polymer synthesis, resin manufacture and wax production are separate. Stop before palletising, customer remelting, coating and end-user bonding.

Keep other polyolefin bases and branched vinyl ester terpolymers as variants requiring their own flow and adhesion checks. A pressure-sensitive rubber blend must retain tack after cooling. Solvent contact and aqueous dispersion grades require carrier balances, and reactive two-pack adhesives require separate component handling. None shares the complete reference gate and recipe.

## Deployment and mixing choice

- **Operating evidence.** Henkel already produces non-PSA hot melts at Bopfingen, Germany [1, 2]. Existing nameplate capacity and actual output in tonnes per year are OPEN.
- **Project milestone.** The December 2026 announcement targets an increase exceeding 50% [1, 2]. For baseline capacity C, planned capacity exceeds 1.5 C (calculated). Absolute increment, final tonnage and verified commissioning are OPEN. Site chemistry, pack size and mixer type remain unverified.

Choose batch mixing for the first model because the patent gives a discrete charge and thermal sequence. The laboratory preparation totals 196 g (calculated below), with oven melting followed by mixing at 177 °C [3]. Industrial batch size and mixer geometry are OPEN. Continuous extrusion is listed as an option [3]. It would replace charge scheduling with continuous metering and residence-time control. Demonstrated extrusion rate and scale for this grade are OPEN. Neither route inherits the site's capacity.

## Balance per tonne packed

Basis is 1,000 kg net adhesive. Bag manufacture and tare are outside the adhesive balance. Bag consumption is OPEN. Use the charge masses in [3], Example 4 with the Comparative Example 4 polymer substitution. **The patent is internally inconsistent.** Its summary percentages imply 89.4 g tackifier on a 200 g basis (calculated), whereas the preparation specifies 85.4 g. Retain the explicit weighings pending clarification. Do not assign the reported performance to this reconstruction.

ASSUMED steady campaign with 9.4 kg discarded cooled rejects and 10 kg cooled rework circulating per tonne, all at blend composition. Fresh requirement is 1,009.4 kg. Multiply each laboratory mass in grams by 1,009.4 / 196 = 5.15 to obtain fresh kilograms.

| Purchased ingredient and function | Fresh kg calculated |
| --- | ---: |
| HM2528 ethylene–vinyl acetate (28 wt% vinyl acetate [3]), cohesive polymer | 66 × 5.15 = 339.90 |
| Escorez 5637 tackifier for wetting | 85.4 × 5.15 = 439.81 |
| Sasol H1 wax for flow and setting | 44 × 5.15 = 226.60 |
| Irganox 1010 antioxidant for melt stability | 0.6 × 5.15 = 3.09 |

Gross processed mass is 1,019.4 kg. Residual including recycle is
1,009.4 + 10 − 1,000 − 9.4 − 10 = **0 kg**.
Across the gate the return cancels. No separate volatile loss or screen hold-up is modelled (ASSUMED). Actual emissions and purge quantities are OPEN.

## Heat and power

Use 177 °C from the lab preparation [3] as the screening melt temperature. ASSUMED feeds, return and cooled outputs at 25 °C, mean blend heat capacity 2 kJ/(kg K), effective fusion enthalpy 60 kJ/kg of blend and reversible solidification. Calculated heating is
1,019.4 × [2 × (177 − 25) + 60] = 371,061.6 kJ per tonne.
Cooling removes **371.1 MJ/t** by the same path in reverse. These product duties exclude equipment heat capacity, hold losses, heat recovery and shaft work. Mixing power and purchased utilities are OPEN. Measure shaft energy before crediting viscous heating against heater demand.

## Library interfaces

Checking `processes/` and `coverage.yaml` finds `ethylene-1` and `vinyl-acetate-1` upstream. Neither supplies the copolymer. No matching finished adhesive or EVA compounding feed plant was identified. In `lci/open/polymers.yaml`, `ethylene-vinyl-acetate` represents 18 wt% vinyl acetate (entry name), so use only as a flagged proxy. Avoid adding monomers again. No exact additive grade matches were found in `lci/open/`.

- [#1523 hydrocarbon resins](1523-hydrocarbon-resins.md) and [#1676 rosin derivatives](1676-rosin-derivatives.md) offer alternative tackifier routes. Check compatibility and colour before substitution.
- [#1713 polyolefin waxes](1713-polyolefin-waxes.md), open `polyethylene-wax` and `paraffin-wax-slack-wax-hydrofinishing` are possible comparisons. Equivalence to H1 is OPEN.
- [#1685 pressure-sensitive tapes](1685-pressure-sensitive-tapes.md) buys a pressure-sensitive adhesive for coating. Keep that formulation with #968, which overlaps in mixing and packing. Coordinate this non-PSA case under the general adhesives scope #1172 to avoid duplicating compounding.

## Hazards and evidence needed

Screen for molten polymer burns [4], trapped pressure behind a blocked screen, rotating cutters, additive dust and fumes from overheated or stagnant melt. Review grade-specific safety sheets, ventilation, high-temperature trips, pressure isolation and guarding before design.

- **Tier 1 inventory** needs confirmed recipe, saleable yield, rework limits, metered heat and electricity, packaging mass, cleaning inputs, air releases, waste destinations and representative additive inventories.
- **Tier 2 flowsheet** also needs throughput and batch cycle, viscosity versus temperature, softening point, thermal stability, phase enthalpies, mixer torque, screen pressure drop, cooling curves and pellet and carton acceptance tests.

## Source register and reuse

1. [Henkel release](https://www.henkel.com/press-and-media/press-releases-and-kits/2026-12-02-henkel-expands-european-hub-for-non-psa-hot-melts-2283008), 2 December 2026. Full page blocked by verification. Checked the [Henkel news listing](https://www.henkel.com/?nodeid=8797712875521), dated Bopfingen teaser, for the project and relative increase only.
2. [European Coatings](https://www.european-coatings.com/news/markets-companies/henkel-expands-hot-melt-adhesive-production-capacity-at-bopfingen-site/), 7 December 2026, opening paragraph. Secondary confirmation of the existing facility, expansion and carton use.
3. [US11827815B2](https://patents.google.com/patent/US11827815B2/en), description paragraph on batch and continuous devices, Comparative Example 1, Example 4, Comparative Example 4 and discussion around Table 2. Individual preparation facts and equipment options only. Independent balance above.
4. [3M 3792 safety sheet](https://multimedia.3m.com/mws/mediawebserver?mwsId=TTTTTV7o0_VyM9AAmYuTnZuTowvaldv_IwVAMYuEvTTTTTT--#page=2), section 2, molten contact hazard only. Different product.

Unread leads from [#174](https://github.com/ChemE-as-Code/process-library/issues/174) are Ullmann's Adhesives, [Adhesives, 1. General](https://doi.org/10.1002/14356007.a01_221.pub3), Adhesives, 2. Applications and Kirk-Othmer's Adhesives. No encyclopedia data used.
