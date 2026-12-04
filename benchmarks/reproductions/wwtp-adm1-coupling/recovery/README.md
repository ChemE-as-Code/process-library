# A2/O–ADM1 recovery after a storm

The benchmark follows dissolved inorganic phosphorus in digestate from simulation day 14 through day 105. It crosses the day-14 digester state and the later raw waste activated sludge (WAS) trajectory to measure why a storm continues to affect digestion after both A2/O waterlines receive the same dry influent. The fixture bundles the two simulated WAS trajectories, the two full native ADM1 checkpoints and the four archived dissolved-P traces. [Source provenance and numerical checks](source.json) record the public inputs, solver settings, expected numbers and fixture SHA-256.

The WAS arrays use the QSDsan component measurement basis in mg/L, with the final column in m³/d. Digester snapshots use native QSDsan state order. The archived and replayed dissolved inorganic phosphorus is reported in mg P/L, and its integrated flow is reported in kg P.

## Data provenance and reproducibility scope

The authors generated the bundled WAS histories with local research drivers using the library A2/O model and ADM1 coupling code at process-library commit `e0afa326`. The [fixture provenance](source.json) identifies the drivers for the day-14 states, the dry and storm recovery histories, and the two crossed ADM1 traces. Those drivers and their research archives are non-public. Regenerating the upstream A2/O WAS histories from the public influent files requires those materials.

The default command recalculates the reported metrics from the bundled traces. The `--replay` option starts from the bundled WAS histories and day-14 digester states and exercises the downstream junction and ADM1 model.

## Regenerate the comparison

Run from the process-library checkout with Python 3.12 and uv, choosing a new output directory. The report uses the bundled traces offline after dependencies are installed. It writes the quarter-hour CSV, JSON metrics, Markdown table and PNG.

~~~powershell
$recovery = 'benchmarks/reproductions/wwtp-adm1-coupling/recovery'
uv run --no-project --python 3.12 --with numpy==2.5.3 --with matplotlib==3.11.2 python "$recovery/run.py" --output ../a2o-adm1-recovery-report
~~~

An existing environment containing NumPy and Matplotlib can run the Python file by its path from any working directory.

## Rerun the native digester

The native mode calls the existing [QSDsan junction and ADM1 solver](../model.py), checks freshly integrated traces against the archived ones and builds the same comparison. The complete liquid and gas state passes between the same seven-day blocks as in the original runs.

~~~powershell
uv run --no-project --python 3.12 --with-requirements "$recovery/requirements.txt" python "$recovery/run.py" --replay sludge_only --output ../a2o-adm1-sludge-replay
~~~

Use dry, initial_only, sludge_only or storm to choose one trajectory, or all to rerun all four. The Markdown table, JSON summary and plot label each trajectory's source. The JSON summary also records the fixture checksum and the runtime package versions.

## Scenario assumptions

- **ASSUMED digester conditions.** A liquid volume of 7,700 m³, a WAS flow of 385 m³/d, a liquid temperature of 35 °C and a supplemental bicarbonate dose of 25 mmol/L. The volume and flow correspond to a 20-day hydraulic retention time.
- **ASSUMED feed timing.** The digester holds each raw WAS sample for 15 minutes. In the archived upstream recovery runs, both waterlines repeat the first seven days of the public dry influent from day 14 through day 105.
- **ASSUMED phosphorus treatment.** The ASM2d WAS input lacks dissolved potassium and magnesium states. The corresponding mapped digester inlet concentrations are zero. This ADM1 configuration represents biological phosphorus conversion and omits mineral precipitation, including struvite and calcium phosphate. Absolute digestate `S_IP` concentrations around 200 mg P/L and the resulting excess-P metrics are conditional model results. Plant-scale interpretation would require field data and a model that represents the relevant precipitation processes.

## Interpretation for this simulated case

| Day-14 state and subsequent sludge | Peak excess (mg P/L) | Peak day | Half-peak day | Additional digestate outflow (kg P) |
| --- | ---: | ---: | ---: | ---: |
| Dry state + dry sludge | — | — | — | 0.00 |
| Storm state + dry sludge | 2.57 | 14.01 | 28.51 | 20.17 |
| Dry state + storm sludge | 4.06 | 37.09 | 70.44 | 81.57 |
| Storm state + storm sludge | 5.02 | 33.06 | 66.28 | 101.74 |

The peak and recovery statistics describe the gap above dry/dry, including the day-14 starting point. For a sustained crossing, the gap must stay at or below the threshold until day 105, with at least seven days of subsequent data. The joint storm case reaches half its peak but stays above one tenth through day 105. On the common joint peak day, the sludge-only gap accounts for about 79.5% of the joint concentration gap. Its cumulative extra outflow accounts for about 80.2% of the joint extra outflow. These are scenario-specific model results under the specified fixed forcing and digester settings. The sludge factor changes the full composition, and the cumulative outflow refers to digestate from the digester.

## Rebuild the fixture from the audited archives

The normal replay uses `recovery.npz` directly. `prepare_fixture.py` verifies the frozen checksums of the non-public research archives and packs their selected arrays. With access to those archives, run `python prepare_fixture.py ARCHIVE_ROOT NEW_FIXTURE.npz` from an environment with NumPy, using the common archive parent as `ARCHIVE_ROOT`. The fixture contains locally generated numerical data and native component IDs. The replay loads it with pickle disabled. Public forcing files and third-party source code are sourced separately.

## Compare rain and storm

The rain extension reuses the unchanged dry control and storm cases above. It adds three cases from the public ASM2d RainInfluent scenario: rain day-14 digester state with dry WAS, dry state with rain WAS, and rain state with rain WAS. From day 14 all waterlines receive the same repeated seven-day dry influent. The [rain source record](rain-source.json) gives the rain archive origins and data hashes. The named research drivers and their full archives are non-public.

Use the same `$recovery` path as above and a fresh output directory for each command. The first command builds the table and graph from archived traces. The second runs the joint rain case from its bundled day-14 liquid and gas state and the 13 weekly WAS blocks through day 105. It checks all 8,737 dissolved-P samples against the archived rain trace before writing the comparison. The other cases retain their archived trajectories. `--replay` also accepts `initial_rain_only` and `rain_sludge_only`.

~~~powershell
uv run --no-project --python 3.12 --with numpy==2.5.3 --with matplotlib==3.11.2 python "$recovery/run_rain_storm.py" --output ../a2o-adm1-rain-storm-report
uv run --no-project --python 3.12 --with-requirements "$recovery/requirements.txt" python "$recovery/run_rain_storm.py" --replay rain --output ../a2o-adm1-rain-replay
~~~

The CSV and Markdown table include the crossed cases. The PNG overlays the joint rain and storm cases on a common time axis. The JSON records fixture hashes, package versions, metric values and which trajectory was replayed. A sustained recovery day requires no later exceedance through day 105, with at least seven days of follow-up. Outflow integrates the signed excess of dissolved inorganic phosphorus at the digester outlet relative to the dry control.

| Joint case | Peak recovery excess (mg P/L) | Peak day | Half-peak day | Sustained ≤1.0 mg P/L day | Additional outflow (kg P) | Sludge-only share of extra outflow |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Rain | 2.82 | 14.00 | 70.16 | 81.05 | 61.10 | 63.9% |
| Storm | 5.02 | 33.06 | 66.28 | 91.98 | 101.74 | 80.2% |

The rain case reaches its recovery-window maximum at the first sample, on day 14. The storm case reaches a later peak, when the sludge-only contrast accounts for 79.5% of the joint concentration gap. The common concentration threshold is reached earlier for rain even though rain reaches its own half-peak later. The crossed cases replace the full WAS composition. The two public forcing sequences differ in both peak flow and added volume, and the estimates apply to the modeled digester and the assumptions above.

With access to the non-public archives, run `python prepare_rain_fixture.py ARCHIVE_ROOT NEW_FIXTURE.npz` to package the rain checkpoints, preserved inlet blocks and archived traces. The script checks the research protocol and archived state and inlet hashes. The public comparison and downstream replay use the bundled files directly.
