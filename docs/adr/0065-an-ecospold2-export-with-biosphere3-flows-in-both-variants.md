# 0065. The build writes an EcoSpold2 archive in both variants, with biosphere3 elementary flows

- **Status:** Proposed, 2026-12-13
- **Deciders:** the maintainer (familiar downloads, #1755); drafted by an agent session for #1847, the
  choices below are the session's, recorded for review
- **Scope:** the LCI pipeline: the new `scripts/export_ecospold2.py` and `scripts/lci_results.py`
  (`network`), `scripts/build_lci.py` (`build`: the archive, its `index.json` and `datapackage.json`
  entries), `scripts/lci_activities.py` (`downloads`: the activity's dataset in the archive), the
  installer's `install(leave_out_gaps=True)` (`python/cheme_as_code_lci/install.py`)

## Context

EcoSpold2 (ecoSpold02) is the exchange format ecoinvent publishes and most LCA tools read (Brightway's
bw2io, openLCA, SimaPro and others). The build wrote a bw2io workbook, a multifunctional JSON file and
an openLCA JSON-LD package; users of other tools converted it themselves. #1847 asks for an EcoSpold2
archive laid out as ecoinvent's, whose elementary flows apply ecoinvent and SimaPro users' methods.

Constraints: ecoinvent's XSD and MasterData files may not be copied (CLAUDE.md); the ecoSpold02 element
and attribute names are a format, written here from the names. The workbook's linking (`install()`)
is the reference: every format must give the same activities.

## Decision

1. **`lci/<database>-ecospold2.zip` in both variants** (`index.json` `format: "EcoSpold 2 (ecoSpold02)"`),
   laid out as ecoinvent's archives: `datasets/<activity id>_<product id>.spold`, one per exported
   activity as the workbook has it (allocated, single-output, 1 unit of its reference product, cut-off:
   datasets, markets, proxies, open activities); `MasterData/` with the intermediate and elementary
   exchanges, units, geographies, compartments and activity names that the datasets use, written by
   the build with this database's entries only; `README.txt` with the licence and the citation.
2. **One network for every format.** `lci_results.network` links the activities exactly as
   `install()` with its defaults does (the build's links stay, site inputs at the default site,
   `prefer_atlas`); the archive and the results table (ADR 0066) are written from it.
3. **Identifiers** (uuid5 in the Atlas namespace, stable across versions): activity
   `atlas_uuid("ecospold2", "activity", <variant>, <code>)` (variant `cutoff`, `cutoff-open`,
   `substitution`: the variants never overwrite each other); a product (intermediate exchange)
   `atlas_uuid("ecospold2", "intermediate exchange", <reference product>, <unit>)`, shared by every
   activity that makes it, as ecoinvent shares a product between its producers and markets; units,
   compartments, activity names, classifications, the system model and the exchanges likewise; the
   geography is the JSON-LD location id. An input from another activity of the database names it
   (`activityLinkId`) and its product, so bw2io links it by its composite code.
4. **Elementary exchanges are biosphere3 flows in both variants** (`elementaryExchangeId` = the
   biosphere3 UUID, the id bw2io ships under BSD-3-Clause, ADR 0060). The open variant's FEDEFL flows
   go back through the crosswalk: UUID, name, compartment, unit, the amount times `atlas biosphere3
   factor`, as `install(flows="biosphere3")` does. Compartment ids are the Atlas's own.
5. **What a dataset says:** activity name, geography (with the dataset's text), ISIC Rev.4 class (the
   families' or the dataset's), the reference product with its CPC class (the registry's) and the annual
   production volume where the dataset states it, the time period (the dataset's year, an open activity's
   reference year, a market's statistic year; a market or proxy without one takes the latest of what it
   links; where nothing in the chain states a year the format's required period is 2026, said so in its
   comment), technology level and text, the lognormal of every positive amount (`mu` = ln amount; the
   `variance` the basic uncertainty's (ln GSD)^2 and `varianceWithPedigreeUncertainty` the total, the
   squared Brightway scale; the basic part is the total less the pedigree scores' share; an exchange
   without pedigree scores has the total in both and no pedigree matrix) with the pedigree matrix, the activity comment of the
   workbook, data quality and main sources, the licence (CC BY 4.0) and the attribution, tags
   `ChemE-as-Code Atlas` and `CC-BY-4.0`. The organisation, not a person, is the data generator.
   Creation dates are fixed (2000-01-01, as the workbook's) and entries sorted: the archive is
   byte-identical for the same input.
6. **Default variant:** an input from the background is named by ecoinvent 3.11 cut-off's reference
   product with no `activityLinkId` (the provider's name, product and location in its comment), as in
   the other formats; tools map it to the user's licensed background. A market route without an Atlas
   process takes no stand-in here (the installer's stand-in is an install-time choice).
7. **Left out, and named in the general comment:** a mapping gap (`atlas gap`, ADR 0022), which has no
   flow identity to write, and a market's route without an Atlas process (ADR 0047), as the installer
   leaves them out. So the open variant links completely.
8. **The installer can do the same, when asked.** `install()` still refuses a database with mapping gaps
   and writes nothing (ADR 0022); `install(..., leave_out_gaps=True)` leaves those exchanges out as the
   archive does, lists them in `report.gaps_left_out` and says in `summary()` that the activities that
   reach them are low. Without it, a full public build (2 mapping gaps on 2026-12-13) cannot be
   installed at all, while the archive and the results table of the same build can be used.

## Consequences

- SimaPro, openLCA and other EcoSpold2 readers get the Atlas without a conversion; ecoinvent users'
  methods apply to the elementary flows of both variants. Brightway users can import it with plain bw2io
  (the installer stays the recommended path: it relocates site inputs and reports links).
- On the full public build (2026-12-13): 540 datasets in the default variant (2.8 MB), 1189 in the open
  one (4.8 MB). bw2io's `SingleOutputEcospold2Importer` links the open archive completely (8203 edges,
  0 unlinked), and its GWP100 equals the results table to 4e-8 (60 sampled activities).
- In the default variant bw2io drops the background inputs it cannot link (its
  `delete_exchanges_missing_activity`) and then reports none unlinked, so the results are silently low: use the
  installer or a tool's mapping for that variant (the README of the archive and docs/using-the-lci-database.md say so).
- A waste input of the default variant is a positive input of the waste product, as in the workbook;
  ecoinvent models wastes as outputs to treatment, so a mapped waste input may need its sign flipped (the
  installer does this, the README says so).
- Not done: validation against the ecoSpold02 XSD (not in the repository, by rule) and imports into
  SimaPro and openLCA; the MasterData holds no ecoinvent identifiers besides the biosphere3 flow UUIDs,
  so ecoEditor-style master-data checks against ecoinvent's lists do not apply.

## Evidence

- Issue #1847 (tracker #1755); ADR 0022, 0047, 0052, 0060.
- `scripts/export_ecospold2.py`, `scripts/lci_results.py`, `scripts/build_lci.py`, `scripts/lci_activities.py`.
- `tests/test_export_ecospold2.py` (layout, links, biosphere3 in both variants, the crosswalk's units,
  byte-identical archive), `tests/test_lci_activities.py` (the download member),
  `tests/test_lci_brightway.py::test_install_leaves_out_mapping_gaps_only_when_asked`,
  `tests/test_lci_brightway.py::test_open_results_jsonld_and_ecospold2_agree_with_brightway` (bw2io import,
  0 unlinked, GWP100 and GWP20 of every activity equal to the installed workbook's).
