# 0080. Comparisons with external process-model datasets live in benchmarks/comparisons/

- **Status:** Proposed, 2027-01-01
- **Deciders:** the owner, as the library's maintainer (drafted by an agent session)
- **Scope:** library structure (benchmarks), evaluation protocol. It sits beside
  [ADR 0011](0011-benchmark-registry-with-cited-ranges.md) (KPI ranges) and
  [ADR 0030](0030-reference-reproduction-benchmarks.md) (reproductions) and changes neither.

## Context

The library's designs are AI-generated and not independently reviewed. Independent process
models of the same routes are the closest thing to a second opinion that open data offers.
The TU Delft UNRAVEL project ("Unravelling the impacts of using alternative raw materials in
industrial clusters", Zenodo community `vici_unravel`) publishes 20 Aspen Plus process
datasheets, 15 of them open under CC BY 4.0: mass balances by stream, utilities by level,
electricity, direct CO2 and a calibration sheet. Nine of them can be set beside a library
dataset of the same product, seven of them on the same route. The DWSIM flowsheets of the
FOSSEE project are a second such source (CC BY-SA 4.0).
Tracker #1887 asks for the same kind of per-tonne comparison against the Port of Rotterdam
model, the cluster model the UNRAVEL datasheets belong to.

Such a comparison fits neither existing place:

- **The KPI registry** (`benchmarks/<family>.yaml`, ADR 0011) holds *ranges* from cited
  literature and judges a dataset `inside` or `outside`. A model dataset gives one value per
  quantity; recorded as a zero-width range, almost every KPI of a design would be `outside`
  and need an `out_of_range_reason`, and a difference between two models is not evidence that
  the library's value is out of range.
- **A reproduction** (`benchmarks/reproductions/`, ADR 0030) rebuilds one reference model with
  a cheme backend. Here nothing is rebuilt: an existing library design is set beside an
  independent model of the same route.

Options considered: (a) zero-width references in the KPI registry, as two naphtha-cracker
yields already are (`tan-2024-rotterdam-o1-*` in `benchmarks/olefins.yaml`); (b) a comparison
written into each process's DESIGN.md; (c) one folder per external dataset, with the pairs, the
extracted values, a script and a stored result.

## Decision

- A comparison with an external process-model dataset is a folder
  `benchmarks/comparisons/<dataset>/`. The KPI registry loader reads only `benchmarks/*.yaml`,
  so it is not part of the registry, and its results never change a build's status.
- The folder holds `README.md` (purpose, protocol, results, findings), `NOTICE.md` (licence and
  attribution per record), `source.yaml` (the records with DOI, licence, access and the
  checksum of each file read), `bands.yaml` (the agreement bands), `pairs.yaml` (each external
  record set beside a library dataset, with its KPIs), the extraction script and its output
  (`reference.json`: numbers and stream names with their sheet, in our own form, never the
  workbooks or their text), `compare.py`, and the stored result `comparison.json` and
  `comparison.md`.
- **Each pair states its independence**: `blind` (the library design does not cite the external
  model), `shared-basis` (it takes capacity, feed or conditions from it but none of the compared
  results) or `derived` (it takes some compared results from it). A `derived` KPI is reported but
  is not evidence. Each pair also states whether the **route** is the same; a different route is
  reported with its reason and is not read as agreement or disagreement.
- **KPIs are expressions** in the registry's language (`scripts/benchmarks.py`), on the library
  side over the dataset's exchanges and on the external side over the extracted streams
  (`raw:`, `product:`, `waste:`), net utilities (`utility:`) and stated indicators
  (`indicator:`), with units converted by core as in the registry.
- **Order is part of the evidence**, as in ADR 0030: `bands.yaml` and `pairs.yaml` are committed
  before the first stored result. A later change to a band is a new file with a reason. Anyone who
  looked at values before the bands were frozen says so in the README.
- A counted KPI (same route, not derived, a non-zero external value) whose relative difference
  falls in the widest band needs an explanation in
  `pairs.yaml` (`explanations:`): route, boundary, convention, or an error on either side,
  with the decision in the process's DESIGN.md when the library side is at fault. Until then the
  comparison lists it as unexplained.
- An external model is not plant data. A comparison is never used as design data in a process
  folder; a design that changes after a comparison changes by its own decision record.

## Consequences

- The UNRAVEL comparison (and a FOSSEE one) can be added without a schema change to the
  registry; the pairs file is checked by the folder's own test, not by the builds.
- The stored result goes stale, or a pair stops resolving, when a compared dataset changes
  (an exchange key or the dataset id). CI runs `compare.py --check` as a warning with the rows
  in the job summary; the folder's test checks only the protocol files (bands, pairs, records),
  so a process change is never blocked by a comparison it does not know about. Whoever sees the
  warning reruns `compare.py` and, if a key moved, updates the pair.
- The pairs and the gate rules were corrected once after the first result, in review; the
  README's disclosure lists each correction. Later corrections are listed the same way.
- Differences between models are made visible instead of averaged into ranges; a reader still
  has to read the explanation to know which side is right.
- The two zero-width Rotterdam references in `benchmarks/olefins.yaml` stay in the registry
  (decided in #3086: they are the only open figures for those KPIs and are labelled as one
  model's values); a field telling a model reference from a plant figure waits until more
  registry references come from models.

## Evidence

- `benchmarks/comparisons/unravel/` (README.md, pairs.yaml, bands.yaml, compare.py).
- Tracker #1887 (Port of Rotterdam cluster comparison), whose per-tonne comparison this
  provides for the processes with an open UNRAVEL datasheet.
- `tests/test_unravel_comparison.py`.
