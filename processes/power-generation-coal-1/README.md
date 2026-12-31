# Electricity from a supercritical pulverised-coal plant

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A supercritical pulverised-coal plant without CO2 capture at the operating point of NETL's Case
B12A (Cost and Performance Baseline for Fossil Energy Plants, Revision 4a, DOE/NETL-2023/4320,
2022): a once-through boiler at 24.1 MPa/593 degC/593 degC burns bituminous coal; the flue gas passes
an SCR, hydrated lime and activated carbon injection, a fabric filter and a wet limestone
absorber; the steam turbine exhausts to a condenser on a wet cooling tower. The plant delivers its
electricity, less its own use, to a 345 kV grid.

Headline numbers and their caveats:
- 650.0 MW net from 686.0 MW gross less 35.95 MW own use: 40.22 % net efficiency on HHV, 41.70 % on
  LHV, 0.330 kg of coal (as received) per kWh (D-008, D-009). These reproduce a published design
  point; they are not a prediction (L-1, L-2).
- 0.779 kg of CO2 per kWh at the stack: 0.766 kg from the coal's carbon, 0.011 kg from the limestone
  of the desulfurisation and 0.002 kg passing through with the air (D-007).
- Per kWh: 0.31 g SO2, 0.34 g NOx, 0.043 g dust, 37 g ash to landfill, 54 g moist gypsum
  (burden-free, no credit), 2.1 kg raw water (D-005 to D-010).
- A new US plant on high-sulfur coal at full load. It is **not** an average coal plant: the US fleet
  emitted 1.05 kg CO2 per kWh in 2023. The library's grid mixes do not use it (D-001).
- The methane of the coal mine is in the coal supply, not in this dataset (D-010).

How the balance is made: the inlet flows, temperatures and pressures are NETL's;
`scripts/pc_balance.py` calculates every outlet of the gas path from the coal's elements and the
reactions, and the power and duties from NETL's steam enthalpies. C, H, O, N, S, Cl, Ca and ash
close; the script prints NETL's outlet streams beside its own.

| path | what |
|---|---|
| `process.yaml`, `plant.yaml` | the Atlas manifest; name, stage, sheets |
| `process/design-basis.yaml` | capacity, coal analysis, feeds, products, site |
| `process/materials.yaml`, `process/flowsheet.yaml`, `process/reactions.yaml` | components, blocks, steps, streams and reactions: the source of the generated BFD and PFD (`process/*.xml`) |
| `scripts/pc_balance.py` | the balance, from NETL's numbers |
| `equipment/equipment-list.yaml` | the PFD's main items |
| `lca/` | the preliminary gate-to-gate LCI (`lca/lca.yaml`, `lca/mappings.yaml`; the rest written by `cheme assess lca --write`) |
| `DESIGN.md`, `PROGRESS.md`, `STAGES.md` | decisions and sources, change log, stage definitions |
| `pid/`, `piping/`, `control/`, `safety/`, `layout/`, `electrical/`, `estimate/` | templates, not filled at this stage |

## Working here

The `cheme` command comes from [`cheme-as-code`](https://github.com/ChemE-as-Code/core); run
`cheme skills update` once in this folder after cloning.

```sh
cheme validate                    # after every change
cheme run scripts/pc_balance.py   # the balance with its cross-checks
cheme process streams             # stream table with provenance, block balances
cheme process build               # BFD and PFD from process/*.yaml
cheme assess lca --write          # the preliminary LCI
```

Data and designs are under CC BY 4.0 (`LICENSE-DATA`), scripts under AGPL-3.0-or-later (`LICENSE`).
