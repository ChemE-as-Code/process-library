# LCI export

<!-- include: lci/README.md :: # Atlas LCI export for Brightway | body -->

## The installer package

<!-- include: python/README.md :: # cheme-as-code-lci | body -->

## Annual open data review

Once a year, after publication of the annual statistics, prepare a screening
release. Follow [governance](governance.md) and [ADR 0078](adr/0078-annual-open-data-releases.md).
Use MAJOR.MINOR.PATCH and take the largest change across datasets. Raise MAJOR
for changes to functional unit, boundary, system model or allocation method,
removed or renamed codes, or methodology changes designed to alter existing
results. New datasets and revised estimates including annual mixes raise MINOR.
Corrections and metadata fixes can ship as PATCH between annual releases.

Save the previous open build, including its workbook, datapackage and results.
Review licence, source URL, year, geography and digest before changing pinned
inputs. Run these commands separately at the repository root with PyYAML installed.
The example uses the January 2027 review year for publication planning and 2025 observations.
Commit the refreshed inputs before the build, and build both sides from clean checkouts with the
output folders outside them: the comparison names each build by its library commit, and marks one with uncommitted changes.

```sh
python3 scripts/refetch_ember.py 2025
python3 scripts/refetch_eia.py 2025
uv run scripts/build_lci.py --library . --out current --version 0.2.0 --background open --previous previous
uv run scripts/release_metadata.py --version 0.2.0 --out release --compare previous/lci current/lci
```

Ember refreshes the generation extract and grid YAML after checking the full
file hash and reconciling location totals. Review generation_year and each
generation_exceptions entry in electricity-factors.yaml first. On 2027-01-01
the same pinned file provided 2025 totals for 74 locations. QA, BW, DZ, VE,
LA and BH remain OPEN for 2025 and retain 2024. Losses remain at 2024.
All grid datasets remain screening.

EIA writes gas-production-review.csv locally for the 80 existing origins and
consumers. The 2025 run flagged 73 changes from 2024. Keep gas supply at 2024
until Climate TRACE production and transport, EIA trade and consumption and
Eurostat partner flows reconcile for one year. Review every importing country
and the export pool before running open_gas.py. Run the companion reviews one at a time, waiting at least two seconds between
requests to a host. Stop on refusal and mark the source OPEN. Each command
writes a local review file only after validation. Move each Eurostat result
before querying another country.

```sh
python3 scripts/refetch_climate_trace.py 2025 production
python3 scripts/refetch_eurostat.py 2025 DE
python3 scripts/refetch_climate_trace.py 2025 transport
python3 scripts/refetch_faostat.py 2024
python3 scripts/refetch_usgs.py 2025
```

Both Climate TRACE reviews retrieved emissions. Eurostat DE returned no usable
2025 import total (OPEN). FAOSTAT flagged 50 crop production changes against
2018. Check yields and emissions against the fertilizer survey year before
adoption. The USGS script fingerprints the following year's sulfur chapter.
Recalculate US sulfuric acid route weights manually from the cited facts
in markets/sulfuric-acid.yaml. The chapter digest alone cannot establish
a change in shares. Record missing
years explicitly. Never advance an observation merely because a release is due.

The comparison writes release/archive/README.md with the full SHA of the base and the candidate
commit, the digests of both results tables and the flagged activities. It refuses a build that
records no commit. To keep a report in the repository, copy README.md, GWP100.csv and
dataset-changes.json to `reports/annual-<year>/` and add review notes below the generated text
only: a test compares that text with the two files.

Inspect current/lci/CHANGES.md for exchange details and release/archive/dataset-changes.json
for dataset versions, changed activities and review codes. GWP100.csv includes
all products. Percent is 100 times the difference divided by the absolute old
value. Review absolute changes above 5% and moves from zero. Zero baselines,
added, removed and incomparable rows have no percentage. Check flags only
against our open sources. Retain the reports with the draft and regenerate checksums.

Distribute the versioned openLCA JSON-LD and Brightway workbook with the
installer instructions and manifest from the existing release draft. Verify
the installer against that version. Only the owner publishes to Zenodo and
records the version DOI in the citation metadata.
