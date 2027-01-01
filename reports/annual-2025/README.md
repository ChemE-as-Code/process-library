# 2025 generation refresh, run 2027-01-01

These are development builds of the open cut-off variant at 0.0.0-dev.
The baseline is the recorded commit. The candidate is its working tree after
`python3 scripts/refetch_ember.py 2025`. The two result digests distinguish
the snapshots before tagging. See [the review procedure](../../docs/lci.md#annual-open-data-review)
for commands and source coverage and [NOTICE](../../lci/open/NOTICE.md) for attribution.

- [Dataset log](dataset-changes.json) covers 292 unchanged foreground inventories.
  The activity list tracks workbook exchange differences including links whose
  provider names changed when the grid year moved into metadata.
- [GWP100 comparison](GWP100.csv) covers 1,710 activities, including 491
  product outputs. Of 80 grid locations, 74 moved from 2024 to 2025. All 78
  review flags are electricity activities across 26 locations. No foreground
  product moved by more than 5%. The global medium-voltage result fell 2.80%.
- Both builds reported 90 existing mapping gaps. Results are screening estimates.
  The gas, crop and sulfur reviews did not change model inputs.
