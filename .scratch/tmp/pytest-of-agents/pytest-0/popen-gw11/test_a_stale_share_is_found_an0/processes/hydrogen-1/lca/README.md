# LCA of hydrogen-1: preliminary gate-to-gate LCI

Status (2026-10-27): **preliminary gate-to-gate life cycle inventory**, concept stage. The
foreground comes from the balanced flowsheet (`process/flowsheet.yaml`, case `design`); every
background is deliberately **unmapped** (`missing:` in `lca.yaml`), so the only characterised
number in `results.md` is the plant's own fossil CO2 at the stack and, since D-016, the
deaerator vent. That is not a carbon
footprint of hydrogen: the natural gas supply chain, electricity, water treatment, cooling and
waste water treatment are gaps (`gaps.csv`), never zero. DESIGN.md D-013.

**Read the number with its allocation.** The burdens are shared between hydrogen and the export
steam by **exergy** (H2 88.0 %, steam 9.9 %; `lca.yaml` `allocation`, revised after review
2026-10-27-pfd-lci-review#1). The 9.14 kg CO2-eq per kg H2 in `results.md` (9.13771, on the
simulated basis of DESIGN.md D-016) is the exergy-allocated direct CO2 of the stack and the
deaerator vent (plus the small CH4 and N2O of the combustion estimate); unallocated, with the
steam's share left on hydrogen, it is 10.14 kg. Neither is a footprint. (The concept balance
of 2026-10-27, before D-016, gave 9.11 and 10.10.)
The inventory tables below are the whole plant per kg H2, unallocated.

| file | what | written by |
|---|---|---|
| `lca.yaml` | goal and scope, functional unit, allocation (exergy), the combustion emission estimate, the mapping of every flow with the background activity it should connect to | people (agent-drafted) |
| `factors.yaml` | the project's factors: none; the packaged `desnz-ghg-2026` profile is included but no flow uses it | `cheme init` |
| `inventory.csv`, `dataset.yaml` | the foreground inventory per kg H2 and the unallocated dataset per hour | `cheme assess lca --inventory --write` |
| `results.*`, `gaps.csv`, `manifest.json` | the classification (partial screening), the gaps, what the result rests on | `cheme assess lca --write` |

Rewrite them with `cheme assess lca --inventory --write`; check with `cheme assess lca
--coverage`, `--balance` and `--check`. Never edit the generated files.

## Inventory per functional unit (1 kg hydrogen product, S17, 99.9 mol% H2, 2.85 MPa)

From `inventory.csv` (generated): its `plant` column (per hour) divided by the simulated
product flow S17, 9 077.69 kg/h (DESIGN.md D-016, D-019). Its `quantity` column multiplies
the inputs and outputs by hydrogen's exergy share (88.0 %, D-013), so they are about 10 % lower;
the two co-product rows (product:H2, the reference flow, and product:STEAMX) are not scaled.
Provenance: all flows `assumed` (scripts/h2_balance.py and the design basis, D-006) or simulated
(DWSIM, D-016) except what cheme calculates from them. (The concept balance before D-016 used
9 109.9 kg/h and the script's stream values: most per-kg flows were 0.3-0.5 % lower, but heat
to cooling water was 3.6 % lower and flue-gas O2 3.9 % higher, because the DWSIM run also
changed the streams; D-019 lists before and after.)

| exchange | stream | per kg H2 | background to connect (now a gap) |
|---|---|---|---|
| in: natural gas feedstock | S1 | 3.228 kg | market for natural gas, high pressure, site country (incl. upstream methane leakage) |
| in: natural gas trim fuel | S20 | 0.619 kg | the same natural gas supply (supply only: its combustion is in the stack gas) |
| in: demineralised water | S27 | 15.71 kg | deionised water at the user (treatment chemicals, energy, raw water withdrawn) |
| in: combustion air | S22 | 31.00 kg | free (ambient air) |
| in: electricity | Q1, Q10-Q12 | 0.164 kWh | market for electricity, medium voltage, site country |
| out: hydrogen (reference flow) | S17 | 1 kg | - |
| out: export steam, 4.3 MPa / 673 K (co-product) | S33 | 10.585 kg | co-product, exergy allocation (1256.6 kJ/kg against 121 243.5 kJ/kg for H2, `scripts/allocation_exergy.py`); system expansion kept for a substitution variant |
| out: boiler blowdown (waste water) | S34 | 0.211 kg | treatment of waste water |
| out: CO2 (and traces of H2, CO), fossil, to air from the deaerator vent (since D-016) | S35 | 0.028 kg (inventory.csv has 0.0253 exergy-allocated) | elementary (characterised by CAS) |
| out: heat to cooling water | Q9 | 3.42 kWh | cooling water supply / heat rejection in a cooling tower |
| out: CO2, fossil, to air | S26 | 10.107 kg | elementary (characterised by CAS) |
| out: H2O vapour to air | S26 | 4.09 kg | elementary (no climate factor) |
| out: N2, O2, Ar to air | S26 | 23.50 / 0.625 / 0.398 kg | free (atmospheric, returned) |

**CO2 by origin (process and combustion kept apart).** All carbon leaves as CO2 (complete
combustion, D-009): 10.107 kg per kg H2 through the reformer stack S26 and, since D-016,
0.028 kg dissolved in the process condensate through the deaerator vent S35; together the
inventory's `emission:CO2`, 10.135 kg. Split by the carbon of the two natural gas terminals
(2.635 kg CO2 per kg of this gas, from its composition, D-004):

| origin | from | kg CO2 per kg H2 |
|---|---|---|
| process (feedstock carbon: reforming and shift, released when the PSA tail gas burns or the condensate is stripped) | feed:NG, 3.228 kg | 8.51 |
| combustion (trim fuel carbon) | feed:NGF, 0.619 kg | 1.63 |
| total, stack and vent | emission:CO2 | 10.14 |

The inventory carries one CO2 exchange (stack S26 and vent S35 together); the split above
follows from the two feed exchanges and the closed carbon balance.

## Balance checks against the flowsheet (2026-12-17, simulated basis of D-016)

- Mass per kg H2: in 3.228 + 0.619 + 15.706 + 30.998 = 50.551 kg; out 1 + 10.585 + 38.726
  (flue gas S26) + 0.211 + 0.028 = 50.551 kg. `cheme assess lca --balance`: mass, Ar, C, H, N
  and O closed (largest residual C -0.05 %: fossil carbon in 25 109 kg/h, out 25 120 kg/h).
- The inventory equals the flowsheet's boundary streams (S1, S20, S22, S27, S17, S33, S26,
  S34, S35, Q-streams) divided by the product flow 9 077.69 kg/h.
- Energy closure is not evaluated: the natural gas has no lower heating value declared to the
  LCA (carrier `lhv`), a next-stage item.

## Open items (not in this inventory)

- Combustion emissions of H-301: estimated since review #2 (`emission_estimates`
  H301-firing: CH4 and N2O from IPCC 2006 Tier 1, CO and NOx from EMEP/EEA 2019 Tier 1, all
  for natural gas, applied to the whole fired duty, ASSUMED). Open: burner-specific factors,
  particulates, and the unburnt C2H6, C3H8 and H2, which stay at the complete-combustion zero
  of the balance (D-009) and are not a determined value. The EMEP/EEA CO and NOx values were
  not re-read in this run: check them against the guidebook table.
- Process condensate (S15) and deaerator: since D-016 the deaerator vent S35 (product:DAV,
  254.5 kg/h, 99.4 mol% CO2, the gases dissolved in the simulated condensate) is in the
  flowsheet and this inventory (review #6). Still open: the stripping steam lost with the vent
  (not modelled, D-010), and the methanol and ammonia traces in the vent once the shift
  by-products are modelled. The dissolved CO2 is uncertain by more than a factor of 1.5
  (Peng-Robinson not qualified, D-016).
- Consumables: reforming catalyst (Ni), HT shift catalyst (Fe-Cr), hydrogenation catalyst
  (CoMo/NiMo), ZnO sorbent, PSA adsorbents, boiler water chemicals: amounts and lives are
  vendor inputs; each needs a disposal route (spent ZnO and nickel catalyst carry metals).
- Construction, maintenance, transport and end of life: no take-off at concept stage.
- A substitution (system expansion) variant for the export steam, with the receiving site's
  steam supply as the avoided product, as a comparison to the exergy allocation (D-013).
- Dataset documentation for publication: location, ISIC/CPC classification and flow
  identities (`cheme.lca-dataset-undocumented`).

<!-- allocation-note: begin -->
## Allocation in inventory.csv

<!-- written by scripts/lca_allocation_notes.py from lca/results.md, lca/lca.yaml and
lca/inventory.csv; after cheme assess lca --write run it again, do not edit by hand -->

This plant has co-products. The burdens are allocated by **exergy** (`lca.yaml`, `results.md`): H2 90.1 %, STEAMX 9.9 %. The functional unit, 1 kg H2, carries **90.1 %** (factor 0.9011 in `inventory.csv`).

The `quantity` column of `inventory.csv` (per 1 kg H2) holds two bases:

- **allocated**: every row whose `mapping` is not `coproduct` (feeds, utilities, emissions, wastes and, where present, construction, maintenance, transport and end-of-life) is the plant's physical flow per 1 kg H2 times 0.9011. Divide it by 0.9011 for the physical flow.
- **unallocated**: the co-product rows (H2, STEAMX) are the physical amounts that leave the plant with 1 kg H2.

The `plant` column (the plant's flow per hour, or over its life) and `dataset.yaml` (per hour of operation) are unallocated.
<!-- allocation-note: end -->
