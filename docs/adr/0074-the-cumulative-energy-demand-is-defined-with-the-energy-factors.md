# 0074. The cumulative energy demand is a method of the open variant, defined with the energy factors of the open background

- **Status:** Proposed, 2026-12-31
- **Deciders:** the maintainer; drafted by an agent session for #1813, whose review asked for an installed, versioned and
  sourced method and left the method schema as it is
- **Scope:** the LCI pipeline: `scripts/lci_flows.py` (`load_energy_method`, `method_table`), `scripts/build_lci.py`
  (`build`), `lci/open/sources/category-factors.yaml` (`cumulative_energy_demand`). It adds to
  [ADR 0060](0060-an-open-elementary-flow-list-and-method-for-the-open-background.md); no schema changes.

## Context

The open background activities carry energy resources (#1813), but the open variant had no method that adds them up. The
files of `lci/methods/` cannot hold one: their schema (`schemas/lci-method.schema.json`) fixes the compartment `emission/air`
and the unit kg. What the build carries is not bound to that: the `method` table names a flow, an indicator, a unit and a
factor, and the installer and the openLCA export take any elementary flow from it.

FEDEFL counts nine of the ten energy resources in MJ and biomass in kg. The energy content of each resource already stands,
with its source, in `lci/open/sources/category-factors.yaml`, and the crosswalk converts with the same numbers.

Options: widen the method schema (a second kind of factor in a format made for cited emission factors; ruled out for this
change); a second method file with a format of its own (the energy contents in two places); define the method where the energy
contents are (chosen).

## Decision

1. `category-factors.yaml` `cumulative_energy_demand` defines the method: `id`, `version`, `title`, source, licence,
   convention, the resource groups `fossil`, `nuclear` and `renewable`, and the energy per unit of a FEDEFL flow that is not in
   MJ (`mj_per_fedefl_unit`: biomass, 16.34 MJ per kg, FEDEFL's own alternative unit).
2. `lci_flows.load_energy_method` turns it into the form of the other methods, with the indicators `fossil`, `nuclear`,
   `renewable` and `total` in MJ. The build refuses an energy resource in no group or in two, one without a crosswalk entry, a
   unit other than MJ without its sourced energy, and a factor that times the crosswalk's does not give the stated energy content.
3. The open variant carries it like the other methods: workbook, multifunctional file, openLCA package and `datapackage.json`
   `elementary_flows.methods` (with its `version`). `install()` writes it as `("ChemE-as-Code", "CED 1.0", "cumulative energy
   demand", <group>)`, for FEDEFL or for biosphere3 flows.
4. The method is the library's own: one MJ of any resource counts as one MJ, at the net calorific value. A change of a factor, a
   group or the convention changes `version`; the name carries its major and minor number.
5. The results table stays climate change only ([ADR 0066](0066-publish-computed-gwp-results-of-the-open-variant.md)).

## Consequences

- A user of the open variant gets the cumulative energy demand by group without a conversion of their own; before, a
  plain sum mixed kg of biomass with MJ.
- Methods now have two homes: `lci/methods/` for cited factors of emissions to air, `category-factors.yaml` for the energy
  sum. A schema that holds resources could bring them together later, by its own decision.
- `category-factors.yaml` has no JSON schema; the loader checks the section instead.
- The numbers do not compare directly with a method on the gross calorific value, or one that counts nuclear power or hydropower by
  another convention. They leave out the supply chains' own energy use and plant construction (a lower bound).
- The biomass flow of biosphere3 is named by its gross calorific value; the library writes the net value to it (the crosswalk's
  review says so).

## Evidence

- Issue #1813.
- `lci/open/sources/category-factors.yaml`, `lci/flows/fedefl-crosswalk.yaml`, `scripts/lci_flows.py`, `scripts/build_lci.py`.
- Tests: `tests/test_open_categories.py` (groups, factors, refusals, every activity's score against its energy resources),
  `tests/test_lci_brightway.py` (`test_the_cumulative_energy_demand_is_installed_and_gives_the_hand_sums`: FEDEFL, biosphere3
  and the openLCA package), `tests/test_flow_crosswalk.py`, `tests/test_export_formats.py`.
- Sources: IPCC (2006), Volume 2, Table 1.2; FEDEFL v1.4.0 (MIT); UN Statistics Division, 2016 Energy Balances, p. ix.
