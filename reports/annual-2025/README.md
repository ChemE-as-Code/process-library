# GWP100 comparison of two open builds

Written by `scripts/release_metadata.py --compare`; every figure is from the two files beside it.
See [the review procedure](https://docs.cheme-as-code.org/process-library/lci/#annual-open-data-review).

| build | library commit | version | working tree | SHA-256 of the results table |
|---|---|---|---|---|
| base | `22a7ae47f781cfce921c212ca48545a64b949550` | 0.0.0-dev | clean | `b405ac230287b20aa9b1bab41dd7b58ca01af8e0a9b87fb9ff8f638f19c0e92d` |
| candidate | `058aef5ca8b557a629661821193bb5a5d389789c` | 0.0.0-dev | clean | `3d9baeb619e7b6ccddeebf4277d44288579738f70301a730471462931581b723` |

- [Dataset log](dataset-changes.json): 292 foreground datasets (292 unchanged); exchanges differ in 1193 activities.
- [GWP100 comparison](GWP100.csv): 1710 activities, 491 of them foreground products; 0 added, 0 removed, 0 incomparable.
- Foreground products flagged for review (moved by more than 5% or from zero): 0.
- All activities flagged for review: 83, of which 78 open electricity activities in 26 locations and 5 others, listed here.

| activity | location | unit | old | new | change |
|---|---|---|---|---|---|
| `open:barley-grain-au` | AU | kg CO2-Eq per kilogram | 0.28798818 | 0.50082298 | +73.9% |
| `open:soybeans-ar` | AR | kg CO2-Eq per kilogram | 0.11237106 | 1.6297397 | +1350.3% |
| `open:soybeans-br` | BR | kg CO2-Eq per kilogram | 0.25031362 | 1.4691354 | +486.9% |
| `open:sugar-cane-br` | BR | kg CO2-Eq per kilogram | 0.032576326 | 0.076334261 | +134.3% |
| `open:sugar-cane-th` | TH | kg CO2-Eq per kilogram | 0.025982767 | 0.033272558 | +28.1% |

## Review notes

Run 2027-01-01 for the 2025 generation refresh, from clean clones of both commits. The base is the
commit the refresh started from. The candidate is `main` with the refresh (#1828) and everything
else merged since the base, so the comparison is not of the electricity data alone. It replaces a first report
whose candidate was an uncommitted working tree without direct land-use change (#1816).

- **Electricity.** Of 80 grid locations, 74 moved from 2024 to 2025. The global medium-voltage
  result (`open:electricity-mv:GLO`) fell by 2.80%.
- **Crops.** The flagged crops moved because #1816 added direct land-use change to the open crop
  datasets (`lci/open/crops.yaml`), not because of new annual statistics. Three more crops
  that #1816 changed stay below the threshold: `open:potatoes-nl` (+2.04%), `open:rice-paddy-vn`
  (+0.11%) and `open:rice-paddy-th` (+0.10%).
- **Foreground products.** The largest move is -1.47% (`water-softening-1`).
- **Source reviews.** The annual gas, crop-statistics and sulfur reviews did not change model inputs.
- Both builds reported 90 existing mapping gaps. Results are screening estimates.

To reproduce, check out each commit in a clone of its own, with the output folders outside them:

```sh
(cd base && uv run scripts/build_lci.py --library . --out ../previous --version 0.0.0-dev --background open)
(cd candidate && uv run scripts/build_lci.py --library . --out ../current --version 0.0.0-dev --background open --previous ../previous)
uv run scripts/release_metadata.py --version 0.0.0-dev --out release --compare previous/lci current/lci
```

The last command runs in a checkout that has the generated README (#3076). Attribution of the
source data: [NOTICE](../../lci/open/NOTICE.md).
