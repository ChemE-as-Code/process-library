# 0064. The openLCA package carries its units and flow properties, and the open variant's carries the IPCC AR6 method

- **Status:** Proposed, 2026-12-13
- **Deciders:** the maintainer ("an easy and excellent download option ... in familiar ways, like
  ecoinvent"); drafted by an agent session for #1846, the choices below are the session's, recorded for review
- **Scope:** the LCI pipeline: `scripts/export_formats.py` (`UNIT_GROUPS`, `_Olca.unit_groups`,
  `_Olca.method`, `build_jsonld`, `write_formats`), `scripts/build_lci.py` (passes the method of the open
  variant). It amends the JSON-LD part of process-library#51 and uses the method of
  [ADR 0060](0060-an-open-elementary-flow-list-and-method-for-the-open-background.md).

## Context

The openLCA JSON-LD package (`-olca-jsonld.zip`) held processes, flows and locations only. Its units
and flow properties were references to openLCA's reference data, so the package imported only into a
database created with that reference data, and the open variant, whose point is to need nothing
licensed (ADR 0052), could not give a carbon footprint without a FEDEFL-keyed method found elsewhere.
Database providers such as ecoinvent ship openLCA databases that calculate as they are. #1846 asks for
the same: import into an **empty** openLCA database, select a method, calculate.

Constraints: openLCA's reference-data files may not be copied (CLAUDE.md); olca-schema (CC0 1.0 Universal: GreenDelta/olca-schema `LICENSE.md`, the package's classifier) ships the
names and UUIDs of openLCA's reference units, unit groups and flow properties (`olca_schema.units`),
which the package already used as identifiers. Options for the method: (a) none (users import FEDEFL
methods from the US EPA's LCIA formatter); (b) the library's AR6 method (ADR 0060) in the open variant;
(c) the AR6 method in both variants.

## Decision

1. **Both variants carry their unit groups and flow properties.** For every unit the package uses, the
   package holds the openLCA unit group and flow property it belongs to, written by the build: the
   identifiers and names are openLCA's reference-data UUIDs (from `olca_schema.units`; an import into a database that already has reference data
   should use the import option that does not overwrite existing entities, openLCA's "never update" /
   keep existing); the units are only those the package uses plus the group's reference unit, with our
   own conversion factors to it (`UNIT_GROUPS`: kWh = 3.6 MJ; the others 1, a normal cubic metre
   counts as a cubic metre, as Brightway keeps it a unit of its own and the build never converts it).
   A unit outside `UNIT_GROUPS` fails the build.
2. **The open variant carries the IPCC AR6 method** of `lci/methods/ipcc-ar6-gwp.yaml` as one openLCA
   `ImpactMethod` ("ChemE-as-Code Atlas: IPCC AR6 global warming potentials (GWP100, GWP20)",
   `atlas_uuid("impact method", "ipcc-ar6-gwp")`) with one `ImpactCategory` per indicator
   (`atlas_uuid("impact category", "ipcc-ar6-gwp", <indicator>)`, reference unit kg CO2-Eq), its factors
   those of the workbook's `method` sheet, each on its FEDEFL flow. Every flow a factor names is in the
   package (a flow of the method that no exchange uses is added from the flow list), so a product
   system of any Atlas activity calculates in an empty database. These are characterisation factors,
   not results (ADR 0015).
3. **The default variant carries no method.** Its elementary flows are biosphere3 flows that meet the
   user's licensed ecoinvent background, whose methods characterise every flow of that background; a
   method keyed by the library's ~120 biosphere3 flows alone would leave the background's other flows
   uncharacterised and understate the result without saying so. ecoinvent users select their own
   IPCC 2021 method.
4. **Tests:** every reference in the package resolves inside it (a root entity by its file, a unit
   among the package's unit groups), every entity round-trips through olca-schema 2.6.2, the unit
   groups, units and flow properties carry openLCA's reference identifiers and names, the method's
   factors are the method file's; and our own linear solve over the package alone (allocation factors,
   default providers, the impact category) gives, for every activity of the open fixture, the GWP100
   and GWP20 of the installed workbook in bw2calc (`tests/test_export_formats.py`,
   `tests/test_lci_brightway.py::test_open_results_jsonld_and_ecospold2_agree_with_brightway`).

## Consequences

- An openLCA user without ecoinvent imports the open variant's zip into an empty database, creates a
  product system and calculates with the Atlas method: no reference data, no FEDEFL import, no mapping.
- The package grows by 16 small entities (8 unit groups, 8 flow properties) and, in the open variant, the
  method and its 2 categories; an Atlas package imported into a database with openLCA's reference data
  changes none of its units.
- On the full open build (2026-12-13), the solve over the JSON-LD package reproduces the results table
  (ADR 0066) for all 1189 activities to 5e-8.
- Not verified here: the import into a running openLCA (no openLCA in CI); the structural checks above
  stand in for it. A unit group written with fewer units than openLCA's own is complete for this
  package but not for other data imported later into the same empty database (import openLCA's
  reference data first in that case).
- Open: other impact categories (EF 3.1 when its licence allows, ADR 0060), and a method for the
  default variant if ecoinvent users ask for the library's factors on all biosphere3 flows.

## Evidence

- Issue #1846 (tracker #1755); ADR 0052, ADR 0060.
- `scripts/export_formats.py`, `scripts/build_lci.py`.
- `tests/test_export_formats.py` (`_check_package`, `test_jsonld_entities_load_with_olca_schema_and_references_resolve`,
  `test_open_jsonld_carries_the_ar6_method_keyed_by_its_own_flows`), `tests/test_lci_brightway.py`
  (`test_open_results_jsonld_and_ecospold2_agree_with_brightway`).
- olca-schema 2.6.2 (CC0 1.0 Universal, GreenDelta/olca-schema `LICENSE.md`): `olca_schema/units/units.csv` names and UUIDs, used as identifiers only.
