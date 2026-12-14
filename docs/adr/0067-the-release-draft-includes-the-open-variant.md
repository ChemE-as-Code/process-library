# 0067. The release draft includes the open variant, with release notes and checksums

- **Status:** Proposed, 2026-12-14
- **Deciders:** the maintainer (#1851, approved 2026-12-14); drafted by an agent session, the
  details below are the session's, recorded for review
- **Scope:** publication: `.github/workflows/release.yml`, `scripts/release_metadata.py`,
  docs/governance.md ("Releases and DOIs")

## Context

Since ADR 0052, ADR 0063 and ADR 0066 the open variant (`build_lci.py --background open`) is a
complete database of its own: the workbook, the openLCA JSON-LD package with the IPCC AR6 method, the
EcoSpold2 archive, the multifunctional JSON and the LCIA results table. The website publishes these
files from its own build (website#175), but the release workflow drafted only the cut-off and the
substitution variants. A versioned release, the thing that is cited and may get a Zenodo DOI, so
had none of the open files, and the draft had no release notes saying which file is which.

Options: (a) leave the open variant to the website (a version that cannot be cited); (b) draft it
in every release (chosen); (c) a separate release of the open variant (two DOIs for one foreground,
which would split citations).

## Decision

1. **The release draft builds the open variant** next to the other two, with the same rules:
   `--public` (only processes with `publication.status: public`) and `--strict` (an exchange without
   an open target stops the release, as a mapping gap stops the cut-off build). It is written to
   `release/open/`; the substitution variant stays in `release/substitution/`, the cut-off in
   `release/`.
2. **`scripts/release_metadata.py` drafts `archive/RELEASE_NOTES.md`** next to `.zenodo.json` and
   `CITATION.cff`: version and date, the licence and how to cite, a table of the three variants
   with their folders, backgrounds and impact methods, and a link to
   [Using the LCI database](../using-the-lci-database.md) on the published documentation site.
   The owner adds the changes and the DOI by hand.
3. **`release/SHA256SUMS`** covers every file of the draft, written by the last step, so it also
   covers the metadata and the notes. Each variant's `lci/index.json` keeps listing its own files
   with size and SHA-256 as before.

Nothing else changes: the workflow still publishes nothing (no tag, no GitHub release, no deposit,
no DOI); the release decision stays the owner's (docs/governance.md).

## Consequences

- A release can be cited for its open results and installed without any licence.
- The draft is larger (the open variant is about 780 open activities more) and the job about half a
  minute longer; the 20-minute limit holds.
- `--strict` on the open variant makes an unmapped exchange a release blocker; today's library
  builds with 0 open gaps apart from the 2 mapping gaps the default build has too.
- The open variant's background is screening data (#1791); the release notes say so, and each
  file carries the caveat of its variant.

## Evidence

- #1851 (this change), #1850 (the open downloads), website#175 (the website's own build).
- `tests/test_lci_system_model.py::test_a_release_draft_has_the_open_variant_its_notes_and_checksums`.
