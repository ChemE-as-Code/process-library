# ChemE-as-Code Process Atlas LCI database 0.2.0

Released 2026-11-01. Data under CC BY 4.0; cite the Process Atlas paper and this version
(`archive/CITATION.cff`).

**Which file to take:** [Using the LCI database](https://docs.cheme-as-code.org/process-library/using-the-lci-database/) says which variant and which format
fits your tool (Brightway, openLCA, SimaPro, Excel).

| variant | folder | background | impact method and results |
|---|---|---|---|
| default (cut-off) | `lci/` | yours: linked by name to ecoinvent 3.11 cut-off (licence needed) | none: use your own |
| substitution | `substitution/lci/` | yours, as the default; co-products by substitution | none: use your own |
| open | `open/lci/` | the library's own open background, screening level (no licence needed) | IPCC AR6 GWP100 and GWP20, and the results table (`-open-lcia-results.csv`) |

Only processes with `publication.status: public` are in this release. Each variant's
`lci/index.json` lists its files with size and SHA-256; `SHA256SUMS` covers every file of the
release (`sha256sum -c SHA256SUMS`).

## Changes

<!-- the owner: summarise the change report (`lci/CHANGES.md`, when built against the previous
release) and add the DOI once the archive is deposited -->
