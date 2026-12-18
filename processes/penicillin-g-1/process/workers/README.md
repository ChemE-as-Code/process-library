# Dynamic models of this plant

Two files, one model (DESIGN.md **D-059**):

| file | what it is |
|---|---|
| `penicillin_fermenter.py` | the fed-batch penicillin fermentation of one vessel: five states, Bajpai–Reuss structure, standard library only. The source. |
| `fermenter_fmu.py` | the same model as an FMI 2.0 co-simulation slave, so it can be driven by something else. Built with `../../scripts/build_fmu.py`. |

```sh
cheme run process/workers/penicillin_fermenter.py                      # the batch, against the design
cheme run process/workers/penicillin_fermenter.py --csv build/f.csv    # and its trajectory
cheme run process/workers/penicillin_fermenter.py --fit-mu-p 32        # redo the one calibration
```

The run prints the model beside the design basis. It agrees on the titre by construction (that is
what the single calibrated parameter was fitted to) and disagrees on the biomass, the oxygen and
the heat; D-059 says by how much and why, and does not reconcile them.

**The FMU is not committed.** `build_fmu.py` writes it into `build/`, which is ignored: it carries
a platform binary that no review can read, and PythonFMU builds `win64` and `linux64` only, so one
built on a Mac does not run on that Mac. Run it in a container (the command is in the build
script's docstring); it was checked that way, and it reproduces the Python model to five figures.

## What these files are worth

Nothing here is measured on this plant. Seven parameters are published values of the same model
(SRC-17), five are assumptions with their reason written at the parameter, and one — the specific
production rate — is fitted to this design's own titre. The structure is SRC-16's. No value in
`process/flowsheet.yaml` comes from these files, `cheme maturity` is unchanged by them, and they
do not close limit L-4: there are still no published kinetics for this strain.

They exist because the design's oxygen demand, metabolic heat and chilled-water duty were averages
over 230 h, and the equipment that carries them is sized by the peak. For one vessel the peak is
1.16 times the mean. For nine vessels 30.2 h apart it is not known (OI-33), and the FMU is the
thing to answer that with.

`run_worker` in the model file writes core's `cheme/adapter-result/v2` response, so that
`cheme process simulate` can run this model once core registers an adapter for a project-defined
dynamic model (core#552, OI-34). Nothing runs that path today.
