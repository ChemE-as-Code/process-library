# IDAES HDA tutorial: reference reproduction

Numerical reproduction of the baseline IDAES HDA tutorial (examples-pse, pinned commit in
`source.yaml`) by the cheme IDAES backend (core#104), for issue #302. Protocol: ADR 0030.

This is **not** the hda-1 design: `processes/hda-1/` is an independent concept design
(DESIGN.md D-001) and uses nothing from here. Agreement here is agreement between two models
built on the same property and reaction assumptions, not validation.

| File | What |
| --- | --- |
| `source.yaml` | pinned revision, licence, case specification and reported results (facts, own form) |
| `tolerances.yaml` | acceptance tolerances, committed before the comparison run (frozen in 1979740; its header names this ADR by its number then, 0024, now 0030) |
| `reruns/` | later runs of `case/` kept as evidence, with released core v1.4.0 and v1.4.1 (comparison.md) |
| `case/` | the minimal cheme project that restates the case (`simulator: idaes`) |
| `comparison.md` | reference vs cheme, deviations and explanations |
| `reference_run.py` | runs the reference base case itself, and variants that isolate each data difference |
| `reference-results.json` | its results: stream table by phase, duties, balances, versions, solver status |

Run (needs core with the IDAES backend and `CHEME_IDAES_PYTHON`):

```sh
cd case
cheme process simulate --fill
```

## Rerun the reference

`reference_run.py` builds the flowsheet from `source.yaml` and imports the tutorial's property and
reaction modules from a scratch checkout; none of that code is in this repository. It needs Linux,
`uv`, and the solver build that IDAES distributes (IPOPT 3.13.2, which needs the system libraries
libgfortran5, liblapack3 and libblas3). Keep the checkout and the solver outside the repository:

```sh
export IDAES_DATA=/tmp/idaes-data && mkdir -p "$IDAES_DATA"
uvx --python 3.11 --from idaes-pse==2.13.0 idaes get-extensions --distro ubuntu2204
git init /tmp/examples-pse
git -C /tmp/examples-pse fetch --depth 1 https://github.com/IDAES/examples-pse b9606eeddf24ddcb24b27eabe84a911d148abc93
git -C /tmp/examples-pse checkout FETCH_HEAD
uv run --python 3.11 reference_run.py /tmp/examples-pse --tables
```

It rewrites `reference-results.json` (`--output` chooses another file) and prints the tables of
`comparison.md`. The committed results ran on Ubuntu 26.04 with the three libraries from
conda-forge on `LD_LIBRARY_PATH`. This run is a diagnosis made after the frozen comparison; it
changes no verdict.
