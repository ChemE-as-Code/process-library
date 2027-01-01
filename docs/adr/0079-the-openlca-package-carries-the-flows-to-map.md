# 0079. The openLCA package carries a flow mapping of the flows the user must map

- **Status:** Proposed, 2027-01-01
- **Deciders:** the maintainer set the scope of #51 (openLCA JSON-LD only, with the flow mapping a
  user needs to attach their own background); drafted by an agent session, the choices below are the
  session's, recorded for review
- **Scope:** the LCI pipeline: the openLCA JSON-LD package of `scripts/export_formats.py`
  (`_Olca.map_flow`, `_Olca.flow_mapping`). It adds to
  [ADR 0064](0064-the-openlca-package-imports-into-an-empty-database.md) and changes none of its decisions.

## Context

The build has written the openLCA JSON-LD package (processes, flows, default providers, locations,
later units and methods) beside the Brightway workbook since 2026-10-26, and `index.json` lists it with
its checksum and format version. Three parts of #51's JSON-LD slice were open:

- **The background link.** The default variant's background inputs are product flows with an Atlas
  identifier and no provider. The documentation told the user to map them, but the package did not say
  which of its flows those are.
- **Parameters.** #51 names them; the package has none and no record said why.
- **The canonical datasets.** The tests compared the package with the workbook, which the same build
  writes, so an error shared by both would pass.

Constraints: the identifiers of ecoinvent's flows and processes in an openLCA database are not known to
the build, and licensed data stays out (ADR 0008, ADR 0013). Options for the mapping: (a) openLCA's
mapping CSV beside the zip; (b) an olca-schema `FlowMap` inside the zip; (c) targets guessed by name.

## Decision

1. **The package holds one `FlowMap`**, `flow_mappings/<id>.json`, when it has a flow the user must map.
   openLCA's flow mapping tool reads that folder from a JSON-LD package, and its JSON-LD import does not
   read it, so it changes no import. It is (b): one file to download, written from the same exchanges.
2. **An entry for each flow that nothing resolves, and for no other:** a background product, a mapping gap
   (ADR 0022), and an elementary flow with an Atlas identifier instead of one of a flow list. Each has the
   flow, its flow property and unit, and the factor 1.
3. **No entry has a target.** The build does not know the identifier, and never guesses one.
4. **A background flow's description lists the providers its exchanges name**, with the number of exchanges
   of each. A mapping has one provider per flow; where the exchanges name several, the description says so.
5. **No parameters are written.** The canonical datasets state fixed amounts, without parameters or
   formulas; the site location is a choice of the Brightway installer, not a number in a dataset.
6. **A test compares the package with the dataset files themselves**, read by the test and not by the
   build: the process count, the reference products and one full exchange list.

The format version stays `2` (olca-schema's), and the file name and the `index.json` entry do not change.

## Consequences

- An openLCA user opens the package in the flow mapping tool and sees the complete list of what to map.
- The user still chooses every target. openLCA's automatic matching is no help where the Atlas flows and the
  background are in one database: it matches a flow by its identifier first, so to itself.
- Where the exchanges of a flow name several providers, a mapping applies one to all of them; the others are
  set per exchange.
- The mapping tool does not turn an input into an output: a background that models a treatment as a waste
  flow needs that exchange changed by hand.
- Not verified here: the mapping in a running openLCA (no openLCA in CI). That the tool reads the folder and
  the import does not is from openLCA's source code (Evidence).
- Open in #51: ILCD/EF, SimaPro CSV, PACT, and the import test in openLCA.

## Evidence

- Issue #51; the package: commit 1221170a5 (#97), ADR 0064 (#1846).
- `scripts/export_formats.py`; `tests/test_export_formats.py`
  (`test_jsonld_matches_the_canonical_datasets`, `test_flow_mapping_names_every_flow_the_user_must_map`,
  `test_a_background_flow_with_several_providers_says_so`).
- openLCA's source, read 2027-01-01: GreenDelta/olca-app at 50e8359e0 (`tools/mapping/model/JsonProvider.java`,
  `tools/mapping/generator/Matcher.java`, `tools/mapping/replacer/AmountCursor.java`) and
  GreenDelta/olca-modules at 4fc23367a (`jsonld/input/JsonImport.java`, `core/io/maps/FlowMap.java`).
