# Dynamic sludge digestion after MLE and A2/O

This offline benchmark replays the anaerobic digestion of sludge produced by two wastewater waterlines. Saved dry- and rain-weather waste activated sludge (WAS) trajectories from the process-library MLE and A2/O models feed a QSDsan junction and an ADM1 digester. The three pairs are MLE with classical ADM1, A2/O with a phosphorus-enabled ADM1 without added buffer, and A2/O with 25 mmol/L added sodium bicarbonate.

The bundled fixtures contain locally generated model outputs and matching initial digester states. This package reproduces the downstream coupling, including the junction and the digester integration. It starts at the simulated WAS boundary. [Source provenance](source.yaml) records the upstream waterline conditions and public forcing used to generate the fixtures. [Comparison](comparison.md) reports the archived and reproduced results.

The [A2/O post-storm recovery extension](recovery/) crosses the saved digester state and sludge feed, then regenerates the long-horizon dissolved phosphorus comparison.

## Run

From the repository root with Python 3.12 and uv, choose a new output directory outside this checkout.

```powershell
$benchmark = 'benchmarks/reproductions/wwtp-adm1-coupling'
uv run --python 3.12 --with-requirements "$benchmark/requirements.txt" python "$benchmark/run.py" --output ../adm1-coupling-replay --check-archived
```

Append `--case mle`, `--case a2o-unbuffered`, or `--case a2o-buffer25` to select individual cases. An existing Python 3.12 environment with these requirements can call `run.py` directly. No runtime download is required after the environment is installed. Each case produces a quarter-hour CSV, including dry, rain, and rain-minus-dry columns. The JSON reports 14-day and last-week means, cumulative methane, and optionally checks the archived values. The bundled fixture checksum is always verified.

`prepare_fixtures.py` documents how the original local simulation archives were reduced to the bundled input files. It takes the archive root and an empty output directory as positional arguments. The ordinary replay uses the bundled fixtures directly.

## Protocol

- Each pair uses a 14-day time axis with 1,344 15-minute feed intervals and 1,345 reported times. Dry and rain start from the same saved state within each pair. A sample is held until the next sample. Digester effluent and gas rates are integrated using trapezoids.
- Raw WAS flow is 385 m³/d in every case. The hypothetical digester receives it directly at 35 °C, with 7,700 m³ of liquid volume, 20-day hydraulic retention, and a headspace-to-liquid ratio based on the [standalone ADM1 example](../../../processes/wwtp-adm1). Wet biogas flow is expressed at 35 °C and 1.013 bar.
- For MLE, the original ASM1 component properties are reused. The biological nitrogen content is 0.080 g N/g COD. The junction receives modeled reactor pH at the start of each feed interval. In the ASM2d route, the junction uses an assumed inlet pH of 7.0. Reactor pH is a solved result in every case.
- ASM2d uses QSDsan's phosphorus-enabled `ADM1_p_extension`. The bridge preserves the originating inert and phosphorus-storage state bases. The charge calculation receives alkalinity in mol bicarbonate equivalents/m³, converted from mg C/L. Net COD deducts dissolved oxygen and the electron demand of nitrate reduction to N₂. Total Kjeldahl nitrogen (TKN) excludes nitrate and dissolved N₂. The replay checks net COD and TKN at each junction time and also checks total P for A2/O. Total P is checked across the digester against a mixed-tank balance with storage.
- The no-buffer and bicarbonate A2/O pairs start from separate stabilized states. The dose is a scenario assumption. The ASM2d input lacks dissolved K and Mg states, so their inlet values are zero in this scenario. The extension covers biological phosphorus conversion. Mineral precipitation and field transferability are outside the evaluated scope.

The historical numerical comparison is retrospective. The replay checks in `run.py` are software regression limits against the archived run. The evaluations make no design or plant performance claim.
