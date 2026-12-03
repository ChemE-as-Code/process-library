# ADM1 anaerobic sludge digestion

This example runs a single IWA BSM2 anaerobic sludge digester using QSDsan
through ChemE-as-Code's shared worker. The BFD and PFD show one feed and
two outlet streams. See the [design basis](DESIGN.md) and
[baseline inputs](inputs/baseline.json) for the benchmark conditions and sources.

Use Python 3.12 and install `requirements.lock.txt` in a dedicated environment.
Set `CHEME_QSDSAN_PYTHON` to the absolute path of that environment's Python.
From this example folder, use a core version with the shared worker contract.

```text
cheme fmt --check
cheme validate
cheme process simulate --fill
cheme process streams --json
python verify_baseline.py
```

The example publishes wet biogas flow in m³/day at 35 °C and 1.013 bar,
wet and dry CH₄ percentages in mol%, and dimensionless digestate pH
(`1` in the run record). Each invocation of `--fill` keeps its own
evidence folder. The verifier checks the 500-day completion and compares the
published quantities and units with the saved direct-QSDsan results.
