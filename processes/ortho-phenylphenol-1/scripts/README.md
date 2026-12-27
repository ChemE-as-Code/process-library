# Scripts

`balance.py` is this plant's balance script (library ADR 0027): it computes what
`cheme process propagate` cannot -- the stream temperatures, the exchanger, column, crystalliser
and flaker duties, the pump and compressor powers, the Raoult flash of V-301, the fired heater's
energy balance, and the minimum-stage and minimum-reflux check of the four vacuum columns -- and
prints the plant's mass and element closure. Run it with `cheme run scripts/balance.py`; the
library's `scripts/check_balance_scripts.py` re-runs it in CI and compares every value it writes
with the one `process/flowsheet.yaml` cites. Change the script, run it, and copy the values it
prints into the flowsheet with their `scripts/balance.py: ...` source.

The rest of this folder holds generator scripts for P&ID sheets. Run them with `cheme run scripts/<script>.py ARGS`: it
uses cheme-as-code's own interpreter, where pyDEXPI and the authoring API `chemeascode.domains.piping.authoring`
import (`python3` and `uv run python` do not have them here). `example_draft.py` shows the API.

A sheet is in one of two states, set in `plant.yaml`:

- **generated**: the sheet's entry has `generator: {script: scripts/draft_<sheet>.py, frame:
  <commit or file>}`. The script is the source. Change the script, then `cheme regen
  <sheet>` (frame -> script -> `fmt`); never edit the XML by hand. `regen` refuses a sheet that
  was edited by hand and names the items; `cheme validate` warns `generated-sheet-drift`.
- **hand-maintained** (no `generator:`): the XML in `pid/` is the source; a script here is
  provenance only and is never rerun over the sheet (validate notes it as
  `generator-undeclared`).

To move a sheet from generated to hand-maintained: `cheme regen --detach <sheet>`, then
edit the XML (skill `pid-edit`). To move back, put the hand edits into the script until
`cheme regen <sheet>` reproduces the sheet, then declare the generator.

A generator takes the sheet file as its argument and edits it in place, starting from the
frame (for a new sheet: the one `cheme sheet new` wrote).

`agent-run/` holds the runner and prompts of a staged agent design run (see its README).
