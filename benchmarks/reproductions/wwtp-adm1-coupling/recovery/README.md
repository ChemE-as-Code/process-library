# A2/O–ADM1 recovery after a storm

The benchmark follows dissolved inorganic phosphorus in digestate from simulation day 14 through day 105. It crosses the day-14 digester state and the later raw waste activated sludge (WAS) trajectory to measure why a storm continues to affect digestion after both A2/O waterlines receive the same dry influent. The fixture bundles the two simulated WAS trajectories, the two full native ADM1 checkpoints and the four archived dissolved-P traces. [Source provenance and numerical checks](source.json) record the public inputs, solver settings, expected numbers and fixture SHA-256.

The WAS arrays use the QSDsan component measurement basis in mg/L, with the final column in m³/d. Digester snapshots use native QSDsan state order. The archived and replayed dissolved inorganic phosphorus is reported in mg P/L, and its integrated flow is reported in kg P.

## Regenerate the comparison

Run from the process-library checkout with Python 3.12 and uv, choosing a new output directory. The report uses the bundled traces offline after dependencies are installed. It writes the quarter-hour CSV, JSON metrics, Markdown table and PNG.

~~~powershell
$recovery = 'benchmarks/reproductions/wwtp-adm1-coupling/recovery'
uv run --no-project --python 3.12 --with numpy==2.5.3 --with matplotlib==3.11.2 python "$recovery/run.py" --output ../a2o-adm1-recovery-report
~~~

An existing environment containing NumPy and Matplotlib can run the Python file by its path from any working directory.

## Rerun the native digester

The native mode calls the existing [QSDsan junction and ADM1 solver](../model.py), checks freshly integrated traces against the archived ones and builds the same comparison. Each raw WAS sample is held for 15 minutes. The complete liquid and gas state passes between the same seven-day blocks as in the original runs. The hypothetical digester receives 385 m³/d of WAS at 35 °C, with 7,700 m³ liquid volume and 25 mmol/L bicarbonate. The comparison is an offline replay from the bundled simulated WAS. The provenance records how the upstream A2/O states and WAS were generated from public ASM2d inputs. Fresh upstream waterline execution is outside the replay.

~~~powershell
uv run --no-project --python 3.12 --with-requirements "$recovery/requirements.txt" python "$recovery/run.py" --replay sludge_only --output ../a2o-adm1-sludge-replay
~~~

Use dry, initial_only, sludge_only or storm to choose one trajectory, or all to rerun all four. The Markdown table, JSON summary and plot label each trajectory's source. The JSON summary also records the fixture checksum and the runtime package versions.

## Interpretation for this simulated case

| Day-14 state and subsequent sludge | Peak excess (mg P/L) | Peak day | Half-peak day | Additional digestate outflow (kg P) |
| --- | ---: | ---: | ---: | ---: |
| Dry state + dry sludge | — | — | — | 0.00 |
| Storm state + dry sludge | 2.57 | 14.01 | 28.51 | 20.17 |
| Dry state + storm sludge | 4.06 | 37.09 | 70.44 | 81.57 |
| Storm state + storm sludge | 5.02 | 33.06 | 66.28 | 101.74 |

The peak and recovery statistics describe the gap above dry/dry, including the day-14 starting point. For a sustained crossing, the gap must stay at or below the threshold until day 105, with at least seven days of subsequent data. The joint storm case reaches half its peak but stays above one tenth through day 105. On the common joint peak day, the sludge-only gap accounts for about 79.5% of the joint concentration gap. Its cumulative extra outflow accounts for about 80.2% of the joint extra outflow. These are scenario-specific model results under the specified fixed forcing and digester settings. The sludge factor changes the full composition, and the cumulative outflow refers to digestate from the digester.

## Rebuild the fixture from the audited archives

The normal replay uses recovery.npz directly. prepare_fixture.py is the converter for the original research archives and verifies their frozen checksums. Given their common parent folder, run python prepare_fixture.py ARCHIVE_ROOT NEW_FIXTURE.npz from an environment with NumPy. Its output contains only locally generated numerical data and native component IDs, with pickle disabled when loading. Public forcing files and third-party source code are sourced separately.
