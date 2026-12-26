# 0073. A new coverage entry is unranked, and ranks are never renumbered

- **Status:** Proposed, 2026-12-26
- **Deciders:** the maintainer; drafted by the maintainer's assistant (the merge churn below)
- **Scope:** the coverage roadmap (`coverage.yaml`, `schemas/coverage.schema.json`,
  `docs/coverage.md`, `scripts/build_catalog.py`, `scripts/coverage_report.py`)

## Context

`coverage.yaml` ranked its entries 1, 2, 3, ... with no gaps, and
`tests/test_registry.py` enforced that: the ranks had to be exactly `1..N`. A new process
therefore had to append *the* next rank, which made every pair of process branches conflict by
construction. Both branches add their entry after the same last line and both claim the same
number, so git reports a conflict, and resolving it means renumbering one side, its row in
`docs/coverage.md` and the prose in its own note.

On 2026-12-25 and 26 this became the library's throughput limit rather than an annoyance. Ten
approved pull requests were re-resolving the same conflict; four had spent agent-runner's whole
conflict budget and stopped for a human. The 1,3-propanediol entry (#2064) was renumbered three
times, 222 → 223 → 224 → 228, each time with a fresh CI run, because CI takes longer than the
interval between merges to main. Nothing about the library was wrong in any of those conflicts:
a number had to be changed because two branches were told to pick the same one.

The numbers were not carrying the weight the rule implied, either. Of 228 entries, 165 say
"Rank provisional" in their own note, and every entry above rank 61 but two says so. Only the
head of the list is ranked on the criteria of `docs/coverage.md`; `summary_top` is 50, inside
that head. The rest is a queue of what has been covered, in the order it arrived, wearing
numbers that mean nothing.

Nothing reads the numbers as a sequence. `scripts/build_catalog.py` uses `rank` to sort, and
counts the first `summary_top` entries. Gaps change neither.

## Decision

**`rank` is optional. A new coverage entry does not get one.**

- An entry **with** a rank is ranked on the criteria in `docs/coverage.md`. Ranks are unique
  positive integers and ascend in file order. **They need not be contiguous**, and an entry is
  never renumbered: a gap left by a deleted or re-ranked entry stays a gap.
- An entry **without** a rank is not ranked yet. Unranked entries follow all ranked ones and are
  ordered by `id`, as `chemicals.yaml` is ordered by slug. Ranking one later is a deliberate
  change to this file, made on the criteria, not a side effect of adding a process.
- The existing 228 ranks stand as they are. This ADR does not renumber them, and it does not
  move the 165 provisional ones into the unranked block: that would churn every open branch to
  no benefit. It stops the list growing that way.
- `summary_top` counts **ranked** entries only, so "N of the top 50" keeps meaning what it means
  today.
- The table in `docs/coverage.md` is written by `scripts/coverage_report.py`, which
  `docs/coverage.md` already claimed ("The table below is generated from `coverage.yaml`") but
  which did not exist; the test only compared the two. Generating it means a branch never
  hand-merges the doc: it regenerates it.
- **A merge conflict in `coverage.yaml` between two branches that each added an entry is
  resolved by keeping both entries verbatim.** There is no number to choose, so there is nothing
  to get wrong. Conflicts over the same existing entry are still read and resolved by hand.

## Consequences

- Two branches adding a process no longer conflict over a number. They still conflict textually
  if their ids sort next to each other in the unranked block, which is a small minority, and
  that conflict is resolved by keeping both.
- `rank` no longer tells you when an entry was added. `git log` does, and it is the honest
  source for it.
- A reader of the table sees `-` in the rank column for everything not yet ranked, which is what
  "Rank provisional" said in prose. The count of unranked entries is now visible rather than
  implied.
- Ranking the queue is work that still has to be done, on the criteria, when the volumes are
  sourced (issue #47's plan). This ADR makes that an explicit, separate task instead of
  something every process branch pretends to do.
- `tests/test_registry.py` checks uniqueness, ascent and the order of the unranked block instead
  of contiguity, and checks the doc's table against the generator.
