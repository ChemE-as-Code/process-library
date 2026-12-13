# 0061. A process.yaml flow may name its chemical per design case

- **Status:** Proposed, 2026-12-13
- **Deciders:** the coordinator (drafted by an agent session for #1104)
- **Scope:** the LCI pipeline: `scripts/build_lci.py` (`flow_chemical`, `_product_rows`,
  `property_checks`), `schemas/process.schema.json` (`chemistry.*[].case`), and the plant that
  needs it, `processes/acrylate-esters-1`. It extends
  [ADR 0034](0034-design-case-lci-datasets.md).

## Context

ADR 0034 lets a plant export one LCI dataset per design case, `lca/datasets/<dataset id>-<case>.yaml`,
beside the study's `lca/dataset.yaml`. Every dataset of a plant uses the same inventory keys, and
`process.yaml` ties each key to one chemical (`chemistry.*[].inventory_key`). That holds while all
cases make the same product. acrylate-esters-1 makes methyl, ethyl, n-butyl or 2-ethylhexyl
acrylate in four cases of one flowsheet; the product stream is one (`product:PRODUCT`, the mixer
M105 before it). The build gave every case dataset the one chemical of the key, so the methyl,
ethyl and 2-ethylhexyl acrylate datasets were exported as n-butyl acrylate: wrong data.

Options considered: (a) one inventory key per ester (`product:BA`, `product:MA`, ...). The
flowsheet would need four product endpoints and a splitter that routes the one product stream to
the case's endpoint; core's splitter fractions are not case-keyed, and a component separator would
send the shared impurities (water, MEHQ) to one endpoint in every case. It would also leave three
zero-output co-products in every dataset. (b) the chemical per case in `process.yaml`, used only
for the case's own dataset: chosen.

## Decision

- A flow of `chemistry.inputs|outputs|utilities` in `process.yaml` may carry `case: <design case
  id>`. It names the chemical (and grade) of its `inventory_key` in that case's own dataset
  (`lca/datasets/<id>-<case>.yaml`, whose `provenance.case` is the id) only.
- The flow without `case` is the default: the study's `lca/dataset.yaml`, and every case with no
  flow of its own for the key. The study's dataset is never a case dataset, whatever case it was
  derived from.
- `scripts/build_lci.py` resolves a product's chemical and grade by `flow_chemical(process, case,
  key)` for the activity's reference product and the property checks. Consumers that link by
  chemical therefore find the case's activity under its own chemical.
- Flows with a `case` do not enter the process-wide `chemicals`/`grades` maps.

## Consequences

- A multi-product plant with one flowsheet can export one correctly named dataset per product
  without four flowsheets or case-keyed splitters.
- The study's dataset (the base case) stays the process's default producer of the default
  chemical (ADR 0034: the study comes first); the other products are reachable through their case
  datasets only.
- Only products are checked here; an input that differs per case still uses one chemical per key
  (acrylate-esters-1 gives each alcohol its own key instead).
- The coverage check (`covered_by`) and the catalog read all chemicals listed in a process.yaml,
  with or without `case`.

## Evidence

- `scripts/build_lci.py` (`flow_chemical`), `schemas/process.schema.json` (`case`).
- `tests/test_lci_case_datasets.py::test_a_flow_with_a_case_names_its_own_chemical_in_that_cases_dataset_only`.
- `processes/acrylate-esters-1/process.yaml` (the three `case:` product flows), DESIGN.md L-6.
- Issue #1104.
