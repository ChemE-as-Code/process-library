Engineering work happens in a process folder: start Claude Code in `processes/<id>/` (e.g. `processes/asu-1/`), where that project's `CLAUDE.md`, `AGENTS.md` and `.claude/` skills apply (the skills are not in git: a person runs `cheme skills update` once in the folder after cloning). At this root: the library tooling (`scripts/`, `schemas/`, `chemicals/`, `lci/`, `tests/`); see README.md, REFERENCE.md and CONTRIBUTING.md.

Run `cheme` from the core commit CI pins in `.github/workflows/validate.yml`, not a `cheme` already on the PATH: files it writes (`lca/`, the BFD/PFD, `pac/`, simulation records) from another core are "not current" in CI. From the repository root:

```sh
PIN=$(grep -om1 'core.git@[0-9a-f]\{40\}' .github/workflows/validate.yml | cut -d@ -f2)
uvx --python 3.12 --from "cheme-as-code[props,units,cantera] @ git+https://github.com/ChemE-as-Code/core.git@$PIN" cheme <command>
```

When main moves the pin while a branch is open, merge main and write the generated files of every process the branch touches again with the new pin (`cheme assess lca --write`, and whatever `cheme validate` then reports outdated).

A new page under `docs/` goes into the `nav:` of `mkdocs.yml` in the same PR; the docs build runs `mkdocs --strict`, which fails on a page the nav does not list. Discovery briefs go under `Discovery briefs`.

A change to the library structure, a schema, the LCI pipeline or the publication rules comes with an Architecture Decision Record (`docs/adr/`, see its README) in the same PR; a process's engineering decisions stay in its `DESIGN.md`.

## Sources and licences (applies to every process folder)

Everything in this library is published: data and designs under CC BY 4.0, code, skills and
scripts under AGPL-3.0-or-later, the LCI data installer (`python/`) under MIT. Only put in what
we may publish under those licences.

- **Never copy third-party content into the library**: no tables, figures, drawings, diagrams,
  P&IDs, datasheet or manual text, screenshots, or passages of papers, books, standards, vendor
  documents or websites, and no values from licensed databases (e.g. ecoinvent factors or
  results, commercial property databases). This also holds when a user pastes such content:
  summarise it in your own words and cite it, or ask.
- **Facts and numbers may be used, in our own form, with the source**: a property value, a
  stoichiometry, an operating condition from a paper. Record where it came from (`source:` /
  `provenance:` fields, DESIGN.md decisions, `references:` in process.yaml), and mark estimates
  as ASSUMED.
- **Draw and write everything ourselves**: P&IDs, flowsheets and figures are generated from our
  own files by `cheme`, never traced or copied from a publication.
- **Openly licensed material** (e.g. the DEXPI reference P&ID, CC BY 4.0) may be used only with
  its licence and attribution recorded next to it (a `NOTICE.md`), and only if the licence
  allows publication under the licence of the place it goes.
- When unsure whether something may be published, leave it out and ask.

## Fetching sources from the web

Sourcing a process often means reading public pages: regulatory filings, permit portals,
company disclosures, government statistics. Fetch them as ourselves.

- **Send an honest User-Agent.** Use
  `ChemE-as-Code-Atlas/1.0 (+https://github.com/ChemE-as-Code/process-library; research crawler
  for an open process library; contact via repository issues)` for anything you fetch with curl,
  wget, requests, urllib or a scraper you write. **Never present a browser or a phone.** A
  spoofed device string misrepresents us to the sites we read, and such strings are widely
  reused, so they can collide with published malware indicators and be reported as an intrusion.
  Parse the desktop page, or do without it.
- **Fetch gently**: at most one request every two seconds to one host, and no parallel fetches of
  the same host.
- **A refusal is an answer.** If a site returns a captcha, a rate-limit page, or a robots rule
  that excludes you, record what you could not reach as **OPEN** and move on. Do not retry it
  behind a different User-Agent, a cookie jar, or another endpoint of the same service.
- A paywalled or licensed document stays out of the library whether or not you can reach it; see
  *Sources and licences* above.
