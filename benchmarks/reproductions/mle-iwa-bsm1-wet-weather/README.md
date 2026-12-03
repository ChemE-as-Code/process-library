# IWA BSM1 wet-weather reproduction using the MLE example

This benchmark compares the two clarifier options in [the library's MLE example](../../../processes/wwtp-mle) with the published IWA BSM1 open-loop implementation. It also decomposes the post-rain ammonium peak using the saved reactor and clarifier states.

| Evidence | Status |
| --- | --- |
| Rain | Exploratory numerical comparison against the rerun of the public IWA code |
| Storm | The 10-layer model met seven predeclared tolerances against the public-code replay. The Appendix 4 reference gate was inconclusive. |
| 2009 published record | Retrospective cross-check against the MATLAB/Simulink outputs included with the distributed code |
| Independent field validation | None |

[Comparison and interpretation](comparison.md) records the original results and the scope of each claim. [Input and reference provenance](source.yaml) lists exact release and data digests.

## Run

From the library root, with Python 3.12, uv, and a GCC-compatible C compiler:

```sh
uv run benchmarks/reproductions/mle-iwa-bsm1-wet-weather/run.py --output ../mle-bsm1-wet-weather-results
```

Use `--cc` to select a compiler, for example `--cc gcc` or `--cc "zig cc"`. Use `--archive` and `--input-dir` to supply cached copies of the release ZIP and both IWA text files for an offline run with installed dependencies. The text inputs must keep the names in `source.yaml`. The runner checks the source hashes before using them. By default it downloads the inputs into a user cache outside the repository.

A run requires a new output directory outside the repository. The output includes a provenance JSON file, the three engines' quarter-hour CSV and state files, comparison CSV/JSON, rain and storm plots, and the rain peak diagnosis JSON, CSV, and plot. Compiler products and extracted IWA callbacks stay in the output directory.

## Protocol

Each of the three implementations starts from the common open-loop seed described in the distributed initialization scripts, runs 150 days at constant feed followed by 14 days of dry weather, and then starts each 14-day weather case from its own dry-warmed state. The evaluation covers 672 quarter-hour points from day 7 up to day 14. Loads use the left endpoint of each interval. The two MLE models execute the library's QSDsan worker model with complete mixing or ten soluble layers. The IWA replay keeps its inlet hydraulic delay and original reaction and clarifier callbacks. Both implementations keep the stated flows, aeration and geometry.

`tolerances.yaml` is the original storm protocol, preserved byte for byte in JSON syntax, which is also valid YAML. Its checksum was recorded locally before the first storm execution. The original work was local, so there is no pre-run Git commit to establish [ADR 0030](../../../docs/adr/0030-reference-reproduction-benchmarks.md) chronology. The 2009 table was identified after the run and remains a separately labeled retrospective check. The original Appendix 4 verdict is retained.

