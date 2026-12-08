# 0045. Record deployments as sourced files per product or process

- **Status:** Accepted, 2026-12-08
- **Deciders:** the maintainer (asked for the record and its pull request); drafted by an agent
- **Scope:** library structure, a new schema, the catalog build

## Context

The library knows how a process could be built, not whether and where it is. Candidate issues
carry one free-text line, "Deployment evidence: Unverified", and
[process development](../process-development.md) asks for example plants in issue comments.
Neither can be queried or validated, and both go stale (#1326).

A deployment is a fact about the world, not a property of a design: one process has many plants
and one plant can run several processes. So it does not belong in `process.yaml`, whose maturity
and review fields describe our own work. Options considered: issue comments (as now, rejected);
fields in `process.yaml` (rejected for the reason above, and candidates have no folder); one table
for all plants (hard to review); one file per product or process (taken).

## Decision

1. `deployments/<id>.yaml` holds the plants of one product or process, validated against
   `schemas/deployments.schema.json`. It names library folders (`processes`), an issue, or both,
   so a candidate without a folder can have records. A process folder is one route, while the
   plants of a product use several: `processes` links by product, and `same_route_as` on a plant
   names the folders whose main conversion route it uses. A consumer shows the difference.
2. Every stated fact of a plant is listed in `supports` of at least one source; the build refuses
   one that is not (`scripts/deployments.py`).
3. `confidence` is capped by the sources: `high` needs a public record (registry, permit, funding,
   including a public body's project database) or two sites of which one is press, because the
   operator and its partners do not corroborate each other; `medium` the operator's or licensor's
   own page; one press site alone is `low`. Press-only records are published.
4. Capacity is as the source states it, never converted, and is not a design or LCI value.
5. A plant is recorded once; further processes are named in `also_processes`. Pilot and
   demonstration plants are in the same files, told apart by `scale`.
6. The catalog build writes `deployments.json` with, per plant, `status_as_of` (the newest
   publication among the sources for the status, or the retrieval date of an undated page) and
   `stale_after` (a year later). It is a date, not a flag or a warning, so a build does not change or fail
   because time passed. A public build names only published processes.
7. A change to `deployments/` alone runs the library job but no plant job (`scripts/ci_scope.py`),
   so a status re-check is a small pull request.
8. The records are facts in our own words under CC BY 4.0 like the other library data
   (ADR 0024); no source text is copied, and no personal data is recorded.

## Consequences

- The Atlas and other consumers can show where a process runs, and a gap is visible as a missing
  file rather than a vague line.
- The records are a sample, not a census, and a reader may take a count for a market figure; the
  docs say so, and a consumer should too.
- Statuses age. Nothing forces a re-check; `stale_after` only makes age visible.
- A source URL can rot or change, and the checks cannot tell whether a page really supports a
  fact: that needs a reviewer.
- Operators and sites have no stable identifiers yet (Wikidata, registry ids); deduplication is by
  hand.
- The Atlas shows them on a process page (website repository, ChemE-as-Code/website#170). Its
  public-build check must know `deployments.json`, so that change merges first.
- There is no automated harvest: records are added and re-checked by pull request.

## Evidence

#1326; `schemas/deployments.schema.json`, `scripts/deployments.py`, `scripts/build_catalog.py`,
`deployments/`, `tests/test_deployments.py`, [deployments](../deployments.md).
