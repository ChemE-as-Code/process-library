# 0085. Keep a discovery brief's acceptance record in its front matter

- **Status:** Proposed, 2027-01-02
- **Deciders:** Artur Schweidtmann (#3148)
- **Scope:** Phase-2 gate for `docs/discovery/*.md`

## Context

The gate of [ADR 0082](0082-design-brief-acceptance.md) reads `process.yaml` and writes
`brief-acceptance.json` beside `DESIGN.md`. A discovery brief has neither a manifest nor a folder
of its own: 840 briefs share `docs/discovery/`, where one file of that name cannot serve them and
840 separate JSON files would be copied to the published site. The header of
[ADR 0083](0083-discovery-brief-measurement.md) is already there.

## Decision

`scripts/brief.py` takes a path to a `.md` file as well as a process folder. For a file:

- The front matter is the only carrier. `author` declares the brief's author beside `issue`, and
  `acceptance` holds the record with the keys of `brief-acceptance.json` (`brief`, `sha256`,
  `findings`). `brief` names the document instead of a process.
- The SHA-256 covers the exact bytes below the front matter. A body edit invalidates the record,
  a header edit does not. `issue`, `author`, `gate` and the item states must still agree with it.
- `write` sets `gate`. The eight headings of the template are not required, because these briefs
  predate them (ADR 0083). Every other rule of ADR 0082 applies through the same code.

`author` and `acceptance` are optional, so phase-1 headers stay valid. `scripts/discovery.py`
allows `gate: accepted` only with a current, passing record. This replaces the sentence of ADR 0083
that keeps the gate unaccepted, which holds for a brief without a record. `reviewed`,
`process_id_reserved` and `process_id` are not touched.

Acceptance runs in the batches of ADR 0083. `RECORDED_THROUGH` in `scripts/discovery.py` names the
last file of the last finished batch, and every brief up to it must have a record. Move it in the
pull request that completes a batch. Phase 1 may add headers after it without records.
`python3 scripts/discovery.py` prints the accepted and held counts with the hold reasons.

The author is taken from the commit that added the brief: `claude` with a Claude trailer, `codex`
where the unattended runner committed the work and no Claude trailer exists. The identity is
declared, not authenticated (ADR 0082). A reviewer of the author's own kind records findings and
holds the brief for another agent kind, as in #3109.

## Consequences

An accepted brief whose text changes fails `tests/test_discovery.py` until its gate is reset or it
is checked again. A held one fails `tests/test_discovery_acceptance.py` until its `acceptance` is
removed or written again. The site shows no
acceptance: of the header, only `author` reaches a page, as an HTML meta tag.
When phase 4 creates a process folder, its `DESIGN.md` needs its own record.

## Evidence

Issue #3148, `tests/test_discovery_acceptance.py` and the records in `docs/discovery/`.
