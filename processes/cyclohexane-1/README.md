# Cyclohexane by gas-phase hydrogenation of benzene

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A concept-stage plant, 100 kt/a cyclohexane: benzene and excess hydrogen hydrogenated in the gas
phase over supported nickel in a multitubular reactor that raises 600 kPa(a) steam on its shell,
a hydrogen recycle with a purge, and a heated flash standing for the stabiliser. Built from open
documents (EU LVOC BREF, a US EPA report, open patents, the CC BY 4.0 Port of Rotterdam dataset
of TU Delft, see NOTICE.md), with property values from the `thermo`/`chemicals` packages and
standard exergies of Szargut et al. as single facts with their source (DESIGN.md, Sources);
issue #1739.

## How it is built

| Step | Where | Standing |
|---|---|---|
| Route and conditions | `process/reactions.yaml`, `DESIGN.md` D-001 to D-005 | conditions within the BREF and patent windows; conversion, MCP share and hydrogen ratio ASSUMED |
| Hand balance | `scripts/hand_balance.py` | stoichiometry, heat of reaction, equilibrium limit, steam exergy (thermo/chemicals) |
| PFD | `process/flowsheet.yaml` -> `process/BFD.xml`, `process/PFD.xml` (`cheme process build`) | 4 blocks, 15 steps; balances closed (`cheme validate`) |
| Simulation | `process/simulation.yaml` (D-011) | DWSIM 9.0.5, Peng-Robinson, converged; stabiliser simplified to a flash pair |
| Lists | `equipment/equipment-list.yaml` | 11 items, concept values |
| LCI | `lca/lca.yaml` -> `lca/dataset.yaml` (`cheme assess lca --write`, D-013) | gate-to-gate, exergy allocation over cyclohexane and exported steam; every background a reported gap in the local study, linked in the Atlas build |

Per kg of cyclohexane the flowsheet needs 0.931 kg benzene and 0.0757 kg of 99.9 mol% make-up
hydrogen, which is 0.0746 kg of hydrogen (stoichiometric 0.928 and 0.0719 kg; the purge, the
off-gas and the product lose about 3.5 % of the make-up hydrogen), exports 0.660 kWh of
600 kPa(a) steam and takes 0.045 kWh of LP steam, 0.0038 kWh of power and 0.072 kWh of cooling.
The feeds agree with the Port of Rotterdam cluster model (0.930 kg benzene, 0.0734 kg hydrogen)
and with the worked example of US 3,387,049 A; the steam, cooling and power differ by design
(DESIGN.md D-015).

## What is weak

- Conversion, MCP selectivity, hydrogen ratio, purge and catalyst use are ASSUMED (D-004 to D-006,
  D-012).
- The stabiliser is one heated flash; DWSIM's columns failed on the hydrogen-rich overhead (D-007,
  D-011). DWSIM's Peng-Robinson table has no interaction parameters for hydrogen or nitrogen with
  cyclohexane, nor for hydrogen/benzene (kij = 0 there; D-011).
- The product (99.86 wt%) carries the toluene of hda-1's benzene as methylcyclohexane (I-02).
- No P&IDs, layout, estimate or HAZOP (concept only); fugitive emissions not estimated (I-05).

## Linking

The product `product:CYHP` has the registry slug `cyclohexane` and the market
`markets/cyclohexane.yaml`. Benzene comes from hda-1 (`product:BENZENE`), hydrogen from
hydrogen-1 (`product:H2`) (`lca/mappings.yaml`). isopropanol-1 buys cyclohexane as entrainer
make-up: its `feed:CYH` is linked to this dataset.

## Working here

```sh
cheme validate                  # after every change
cheme process streams           # stream table with provenance, block balances
cheme process simulate --check  # re-run DWSIM (Docker image cheme-dwsim:9.0.5)
cheme run scripts/hand_balance.py
cheme assess lca --coverage
```
