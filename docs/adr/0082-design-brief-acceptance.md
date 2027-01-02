# 0082. Record design brief acceptance as a planning gate

- **Status:** Accepted, 2027-01-01
- **Deciders:** Artur Schweidtmann (#3106)
- **Scope:** Phase 2, process manifests, brief template and catalog

## Context

The project board tracks phase 2 but agents cannot read it. Review status belongs to people.
An independent agent can determine whether a scope is defined well enough to build against
without judging the design or verifying its numbers.

## Decision

Use **design brief** for phase 2. “Proposed design basis”, “decision brief” and an issue-only
heading (including “design decisions for #NNNN”) are deprecated aliases. Existing prose remains
valid. New briefs use the eight sections in `templates/process/DESIGN.md`. Its versioned header
works independently of a process manifest so standalone documents can use the same vocabulary.

The optional `brief` in `schemas/process.schema.json` identifies the issue and author. The
[phase-2 procedure](../process-development.md#design-brief-acceptance) defines the evidence.
`scripts/brief.py` runs through core's existing `cheme run` interface. It binds the findings
to the process, issue, author and exact DESIGN.md bytes. The header records the last decision.
Only a current record with all eight items present and no unresolved scope question passes.
`scripts/build_catalog.py` recomputes that decision for summary and detail.

## Consequences

The gate changes none of the four axes, publication eligibility or engineering checks.
A formatting edit or a later engineering decision in DESIGN.md also invalidates the record.
This conservative choice avoids guessing which paragraphs define the brief. Agent identities
are declared, not authenticated. The agent must assess meaning and source support. A checker
can detect missing evidence but cannot establish its truth. Git retains prior records.

## Evidence

Issue #3106 and `tests/test_brief.py`. Applying the gate to existing processes (#3107,
#3109) and adapting standalone discovery briefs (#3111) are separate changes.
