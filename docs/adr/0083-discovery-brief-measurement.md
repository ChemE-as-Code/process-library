# 0083. Measure discovery briefs independently of process folders

- **Status:** Proposed, 2027-01-02
- **Deciders:** Artur Schweidtmann (#3111)
- **Scope:** Discovery brief metadata and measurement

## Context

The 840 published discovery briefs in #3111 have no process manifest. Issue closure
says nothing about readiness. A target can mean a physical product, as in indium
tin oxide sputtering targets. Counting that word cannot identify the next deliverable.

## Decision

Use the [design brief](0082-design-brief-acceptance.md) header from
`templates/process/DESIGN.md`. Match integer `issue` to the filename prefix.
Keep `stage: design-brief/v1`, `gate: unaccepted` and `reviewed: false` throughout
migration. Only a person can attest human review. Acceptance requires the independent
gate in ADR 0082. Neither follows from completing a checklist.

Add `process_id_reserved` and `process_id`. Use true with the reserved ID,
false with null for an explicit disclaimer, and null with null when unknown.
A candidate name or silence establishes no reservation either way.

Read the statement in context before recording `present`. A functional unit can
supply the basis and a reference route can be proposed while alternatives remain
open. For Comparison locate a reference and comparable quantity. For Target locate
a next output such as a run record or stream table. A list of data gaps alone
does not identify one. Record `absent` only after checking for a missing statement.
Leave unfinished checks `unchecked`. No state verifies engineering or sources.

Use Capacity/basis, Feeds, Product grade/state, Route, Boundary, Assumptions,
Comparison and Target as in the template. The checker reports deprecated headings
case-insensitively without editing them or deriving item states from them.

| Preferred | Deprecated |
| --- | --- |
| Capacity/basis | Functional unit, Proposed basis, Basis |
| Product grade/state | Product, Product and functional unit |
| Route | Routes, Route choice, Route decision, Route selection, Route screen |
| Boundary | Product and boundary, Battery limits, Boundary and basis, Basis and boundary, Boundary and process chain |
| Target | Next deliverable, Next bounded deliverable |
| Source register | Sources, Open source register |
| Open points | Open questions |
| Screening balance | Material balance, Mass balance |

## Consequences

With PyYAML installed, run `python3 scripts/discovery.py --batch N` from the root
for one alphabetical batch per pull request (1 through 17 for the original corpus,
at most 50 filenames each). It prepends headers only where missing. Check the
statements, update the headers, then run `python3 scripts/discovery.py` to regenerate
`reports/discovery.csv` and print counts. Commit the table with each batch.
Pending rows count as unchecked for all items. Batch 1 spans 1000-floor-coverings
through 1050-ion-beam-techniques. Check filename boundaries if the corpus changes.

Prioritise unresolved reservations and target/route findings for later triage
(promote, keep, merge or park). Leave unchecked cases open. Acceptance or revision
of promotion candidates follows separately, then modelling and inventories.
Publication remains unchanged. A visible unreviewed label is a separate proposal.

## Evidence

Issue #3111, `scripts/discovery.py`, `tests/test_discovery.py` and the generated
table in `reports/discovery.csv`.
