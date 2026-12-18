# 0070. A multi-output process states its allocation in its lca/README.md

- **Status:** Proposed, 2026-12-17
- **Deciders:** the owner (drafted by an agent session for #1903)
- **Scope:** library structure (`processes/<id>/lca/README.md`), library tooling
  (`scripts/lca_allocation_notes.py`, a `TOOLING` script under [0051](0051-library-tooling-changes-check-no-plant.md))

## Context

`cheme assess lca --write` (core, pinned at b20bbcc) writes `lca/inventory.csv` per functional
unit. For a plant with co-products its `quantity` column holds two bases and marks neither: every
row whose `mapping` is not `coproduct` (feeds, utilities, emissions, wastes, construction) is the
physical flow per functional unit times the functional unit's allocation share; the co-product
rows are the physical amounts per functional unit, unallocated. The Port of Rotterdam comparison
(#1887) read the allocated rows as physical consumptions: methanol-1 (94.9 % exergy share, syngas
1.2038 against 1.2679 kg/kg), hydrogen-1 (90.1 %, CO2 9.133 against 10.135 kg/kg), mdi-1 (13.0 %
mass share, 0.480 kg aniline per kg MDI, below the stoichiometric 0.744), btx-1 (0.9 %). Of 194
processes with an LCA, 87 have two or more co-product rows; few of their `lca/README.md` said so
(most are the copy `cheme init` writes).

Options: a column or header line in `inventory.csv` (the file is core's output; a library edit
would make it stale for `cheme assess lca --check`), so that change belongs to core; or a
statement next to the file, which the library can write and test now.

## Decision

- Every process whose `lca/inventory.csv` has two or more `coproduct` rows has, in its
  `lca/README.md`, a section between `<!-- allocation-note: begin -->` and
  `<!-- allocation-note: end -->`: the method and every co-product's share (from the allocation
  line of `lca/results.md`), the functional unit and its share (with the factor recovered from
  `inventory.csv`), which rows are allocated and which are not, and that the `plant` column and
  `dataset.yaml` are unallocated. A process without the README gets one holding only that section.
- `scripts/lca_allocation_notes.py` writes the section (`--write`) and checks it (default). It
  refuses to write when the inventory does not follow the stated rule: every allocated per-hour
  row must give the same factor, that factor must match `results.md` within its rounding, and
  every co-product row must be unallocated.
- `tests/test_lca_allocation_notes.py` fails while a section is missing or stale.
- Core is asked (core issue) to mark the basis in `inventory.csv` itself; when it does, this
  section can go.

## Consequences

- A reader of a multi-output inventory sees the share and how to get the physical flow.
- A change that reruns `cheme assess lca --write` on a multi-output process and moves a share
  must also run `scripts/lca_allocation_notes.py --write`, or the library job fails. Parallel
  pull requests on the same process can conflict on the section; rerunning the script resolves it.
- Only the per-hour rows are checked numerically; the rows of the other phases (construction,
  maintenance, transport, end-of-life, only asu-1 today) were checked by hand for asu-1.
- The section adds nothing for a single-output process and is removed if one loses its
  co-products.

## Evidence

#1903, #1887; `scripts/lca_allocation_notes.py`, `tests/test_lca_allocation_notes.py`,
`scripts/ci_scope.py` (`TOOLING_SCRIPTS`), the 87 `processes/*/lca/README.md` sections.
