# Cyclohexanone

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A plant design kept as plain files in git: DEXPI 2.0.1 P&IDs in `pid/`, engineering lists as
YAML, decisions and progress as Markdown. Edited by people and by coding agents (Claude Code),
checked by [`cheme-as-code`](https://github.com/ChemE-as-Code/core).

A continuous plant for cyclohexanone, the feed of the library's caprolactam (`caprolactam-1`),
by gas-phase hydrogenation of phenol after the Stamicarbon/DSM/Cap III patents (US 10,301,243 B2,
US 8,772,550 B2, US 3,305,586). Phenol from `acetone-1` (the cumene route) is evaporated into a
hydrogen loop and reacts over palladium on alumina in a multitubular reactor R-101 that raises
steam: C6H5OH + 2 H2 -> C6H10O, with some cyclohexanol and a trace of high boilers. The effluent
is condensed and the gas recycled with a purge; a lights column takes the water out, three vacuum
columns give 99.95 wt% cyclohexanone, a cyclohexanol cut and recycle phenol. The cyclohexanol is
dehydrogenated over CuO/ZnO (US 4,670,605) back to cyclohexanone and hydrogen.

`cheme process propagate` solves the whole material balance: three design specifications
(`specs:`, core ADR 0070) set the phenol feed for the 11.22 t/h caprolactam-1 takes, the fresh
hydrogen for 5 mol per mol phenol at the reactor and the purge for 5 mol% nitrogen, together with
three tear streams (ADR 0060), two conversion reactors and seven component separators
(`recovery:`). It writes the reactors' duties from the ideal-gas data (ADR 0059): R-101's 4.22 MW
raised as 650 kPa(a) steam. Needs cheme-as-code 1.13.0 for the balance and the first release
after 1.17.0 for the DWSIM cross-check (process/simulation.yaml). DESIGN.md lists the core features used
and the core limits hit.

Headline numbers and their caveats:
- Per kg of cyclohexanone: 0.9625 kg phenol, 0.0422 kg hydrogen, 9.6 g process water; 0.348 kWh
  of imported LP steam, 0.066 kWh of HP steam, 0.022 kWh of electricity, 0.781 kWh to cooling
  water; out 10.6 g aqueous effluent, 1.1 g purge gas, 2.7 g heavy residue.
- The per-pass figures (92 % of the phenol converted, 93.5 % of it to cyclohexanone) are at the
  lower edge of US 10,301,243 B2's examples ("more than 91 %", "more than 93 %"); over the plant
  99.6 % of the phenol ends in the product (the patent: more than 99 %).
- Bought steam and power, 1.57 MJ/kg, sit at the patent's Example 2 (about 1.6 MJ/kg); its
  Example 1 (0.7 MJ/kg) has the same energy consumers with fresh catalyst, so a higher
  cyclohexanone/cyclohexanol ratio; this plant's ratio is Example 2's. The columns are component splits with
  ASSUMED reflux ratios: no property package of core covers these liquids or the
  phenol-cyclohexanone azeotrope, so every duty but the reactors' comes from `scripts/balance.py`
  (L-1, L-2). The reflux ratios carry open questions: on measured vapour pressures
  (`scripts/column_shortcut.py`) C-202's reflux of 2 is 1.45 times the minimum, not the 1.6 of
  D-009, so its duty (and the LP steam figure above) could be about 7 % higher (D-013, O-8);
  C-204's bottoms are about 403 K by two calculations, not the assumed 450 K that puts its
  reboiler on HP steam (D-014).
- A DWSIM (Peng-Robinson) cross-check of the balance, `process/simulation.yaml` (D-012 to D-015),
  fills no plant value. Its minimum refluxes for C-202 and C-204 contradict the package's own
  vapour pressures and are not used; its 40 % cyclohexanone cut for C-203 is a sensitivity test
  of the ASSUMED azeotrope split.
- The flash drums' splits come from a Raoult flash in `scripts/flash_splits.py`, copied by hand
  (L-3, core issue ChemE-as-Code/core#397).
- The LCI links phenol to `acetone-1` and hydrogen to `hydrogen-1`; the purge gas and the heavy
  residue are gaps; the catalysts' replacement is an open input (D-011). `caprolactam-1` now takes
  its cyclohexanone from here.
- R-101's runaway on loss of cooling (an adiabatic rise of about 430 K), hydrogen, phenol and the
  vacuum columns are reasoned in D-008, not screened (L-5).
- The other route, cyclohexane oxidation to KA oil, is not covered; `adipic-acid-1` now takes
  this plant's cyclohexanone as its KA (#600, D-001).

| path | what |
|---|---|
| `plant.yaml` | name, stage, sheets |
| `pid/` | P&ID sheets (DEXPI 2.0.1 XML); none yet |
| `process/design-basis.yaml` | capacity, feeds, products, utilities, site |
| `process/materials.yaml`, `process/flowsheet.yaml`, `process/reactions.yaml` | components (with their ideal-gas data), blocks, steps, streams, design specifications, tears and reactions: the source of the generated BFD and PFD (`process/*.xml`, `cheme process build`) |
| `equipment/equipment-list.yaml`, `piping/line-list.yaml`, `control/instrument-list.yaml` | lists |
| `lca/` | the preliminary gate-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `checks/checks.yaml` | engineering-step gates |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions, change log, stage definitions |
| `scripts/balance.py` | the duties and powers core does not calculate, the mixers' and compressors' outlet temperatures (D-009) |
| `scripts/flash_splits.py` | the flash drums' gas fractions from a Raoult flash of the propagated inlets (D-005) |
| `.claude/skills/` | how an agent works here (not in git: run `cheme skills update` once after cloning) |
