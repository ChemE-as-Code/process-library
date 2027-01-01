# 0075. The open crops carry direct land-use change over 20 years as a component of its own

- **Status:** Proposed, 2027-01-01
- **Deciders:** the maintainer; drafted by an agent session for #1816, whose plan asked for a direct method from country
  statistics with statistical land-use change as a sensitivity only
- **Scope:** the LCI pipeline: `scripts/open_crops.py`, `lci/open/crops.yaml`, `lci/open/sources/crops-factors.yaml`
  (`land_use_change`), `lci/open/sources/crops-land-use-extract.csv`, three entries of `lci/flows/fedefl-crosswalk.yaml`,
  the new `lci/flows/library-flows.yaml` and its reading in `scripts/lci_flows.py`, the exports and the installer that name the list. It adds to [ADR 0060](0060-an-open-elementary-flow-list-and-method-for-the-open-background.md); no schema and no
  impact method changes.

## Context

The open crops (#1815) left land-use change out and said so. For a crop that expands into forest this leaves out the largest
term. What is known from open data is the country and the crop, not the field: the previous use of the land has to come from
statistics.

The common rules agree on the frame. The GHG Protocol's Land Sector and Removals Standard (v1.1, 2026, requirement 10) looks
back 20 years for crops with a cycle up to 20 years and allows statistical land-use change where only statistics exist. PAS
2050-1 (known to us only through secondary descriptions; the standard was not read) also uses 20 years, spread evenly, and
for an unknown previous use asks for the higher of a weighted and a simple average.

Options: statistical land-use change as the default (the same burden per hectare on a crop that shrinks and one that
expands); maps of crops and forest loss (Global Forest Watch and others: better, but a spatial model, and the licence of each
layer has to be checked); **direct land-use change from country statistics** (chosen: every number is in FAOSTAT, CC BY 4.0,
and can be checked by hand).

## Decision

1. **Period.** 20 years, the mean of 1997 to 1999 against the mean of 2017 to 2019, spread **evenly**. The GHG Protocol
   prefers a linear decline that weights recent conversion; that needs the year of conversion, which a difference of two means
   does not give.
2. **New land of a crop.** Growth of its harvested area x min(1, growth of the country's cropland / growth of all crops that
   grew). The rest of the growth came from other crops, fallow or a second harvest. Nothing is counted where the cropland or
   the crop did not grow.
3. **Previous use.** Forest share = net loss of forest land / max(growth of cropland, net loss of forest + net loss of
   permanent meadows and pastures). Grassland has its share in the same way. What neither loss explains has no known
   previous use; its carbon is counted as grassland's (ASSUMED, so that unexplained land is not free of carbon).
4. **Carbon.** Biomass: FAOSTAT's living biomass of the country's forest per hectare at the start, or the IPCC grassland default,
   less that of an annual crop. Soil: the native reference stock x (1 - the factor of long-term cultivation), 0 to 30 cm, lost in
   the 20 years. All IPCC defaults are those of 2006, as FAO's EX-ACT guidelines restate them. One climate and one soil class
   per country are ASSUMED. Flooded rice loses no soil carbon. A gain is never credited. Dead wood, litter, peat drainage,
   N2O of the lost soil nitrogen and the CH4 and N2O of burning are not counted.
5. **A component of its own.** Every crop has two rows marked `LUC`, biomass and soil, also when they are 0, with the method
   and the period. They use `Carbon dioxide, from soil or biomass stock` in two compartments, which no other row uses. FEDEFL has no
   such flowable, so the open variant exports `Carbon dioxide` in `emission/air/troposphere/rural/low` (biomass) and
   `.../rural/ground-level` (soil): apart from each other and from fossil CO2, and counted with GWP 1.
6. **Biogenic carbon.** The CO2 of a lost stock counts as fossil CO2. Uptake by the crop and its release stay at 0 (ADR 0060).
7. **Sensitivity.** The note of each crop gives the statistical land-use change: the carbon of the country's whole cropland growth
   over all harvested area. It is never in the result. Indirect land-use change is not counted.
8. **Land.** Occupation is a resource flow, 10,000 m2 / yield x one year per harvest (ASSUMED), exported as FEDEFL's `Land use`.
   Transformation is four resource flows in m2 per kg: from forest, from grassland, from unspecified, and to annual crop, which is
   their sum. Each is new land x share x 10,000 m2 / yield / 20 years, and every crop has all four, also when they are 0. Land use is
   not characterised until #1790 decides the methods.
9. **Flows of the library's own.** FEDEFL 1.4.0 has no flow in m2 and none for transformation. Its `Land use` is m2 for a year: using it
   would count a one-time change as occupation. So `lci/flows/library-flows.yaml` defines the four flows, with a version,
   stable identifiers (uuid5 in the Atlas namespace) and FEDEFL's contexts. `load_crosswalk` reads it beside the crosswalk and
   refuses a flow that stands in both. No output calls them FEDEFL flows: the workbook and the multifunctional file give the list
   `atlas-1.0.0`, `datapackage.json` has them under `library`, the openLCA and EcoSpold2 notes say so, and the installer
   records the list on the flow. They install into the same biosphere database as the FEDEFL flows, and link to biosphere3's
   transformation flows with `flows="biosphere3"`. The crosswalk file and its schema stay purely FEDEFL, as ADR 0074 left the method
   schema as it is. A flow goes here only when FEDEFL has none, and moves to the crosswalk when it gets one.

## Consequences

- Most crops show 0: in 12 of the 19 countries the cropland did not grow. Net national statistics miss conversion that is offset
  elsewhere in the country (new fields in one region, abandoned ones in another), so 0 is a result of the method, not proof
  that no land was converted.
- Brazil's soybeans carry 1.22 kg CO2 per kg, against about 0.69 in Pereira et al. 2025 (maps of 2000 to 2019; 2.32 t CO2e per ha and year
  over 3.34 t per ha). Country averages put nearly all new cropland in forest, where the maps see much of it on pasture. The
  figure is not adjusted to theirs.
- The soil term depends on the edition of the defaults: the 2019 Refinement's factor for moist tropics, 0.83 instead of 0.48, would cut the
  tropical soil loss to about a third on the same reference stock.
- Occupation is an upper value where the land bears two or three harvests a year (rice in Asia).
- The crops' names change from "excluding" to "including direct land-use change"; their ids stay.
- A tool that knows only FEDEFL does not recognise the four transformation flows; a method for them has to name them (or biosphere3's).
- Open: occupation of forestry and mining, wood products, perennial crops, maps instead of statistics, and `soybean-oil-refined`, which keeps its own farm figure without land-use change (#1804).

## Evidence

- Issue #1816 (tracker #1810); `lci/open/crops.yaml`; `docs/open-coverage.md`, section 8.
- `tests/test_open_crops.py`: Brazilian and Argentine soybeans against hand sums from the FAOSTAT values, the zero cases, and
  the component in every crop, the land transformed by hand and its balance. `tests/test_flow_crosswalk.py`: the flows against bw2io's
  list, the library's own flows labelled as such and refused when FEDEFL has them.
- FAOSTAT Land Use and Crops and livestock products (CC BY 4.0); Bernoux et al. 2016, EX-ACT Technical Guidelines v7 (FAO), cited
  facts; GHG Protocol, Land Sector and Removals Standard v1.1. The IPCC site refuses automated access and was not read.
