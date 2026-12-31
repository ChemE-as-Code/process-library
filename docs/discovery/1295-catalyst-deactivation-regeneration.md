# Catalyst deactivation and regeneration in a continuous FCC unit

[Issue #1295](https://github.com/ChemE-as-Code/process-library/issues/1295) ·
[#174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[#306](https://github.com/ChemE-as-Code/process-library/issues/306) · priority P3

**Unreviewed discovery brief.** No process ID reserved. Maturity not assessed.

## Where the boundaries meet

Select the continuous, single-stage full burn in fluid catalytic cracking (FCC).
The catalyst stays in the refinery loop. Neither off-site destination below receives
this circulating stream.

| Neighbour | Handoff and coverage [4] |
| --- | --- |
| [#960 off-site regeneration](960-spent-catalyst-regeneration.md) | Takes discharged CoMo hydrotreating catalyst for stripping and controlled burning, then returns reusable material. Here the refinery stripper feeds the regenerator directly. |
| [#1495 metal reclamation](1495-spent-hydroprocessing-catalyst-reclamation.md) | The `spent-hydroprocessing-catalyst-reclamation` candidate takes spent hydroprocessing lots for metals recovery. FCC fines have no assigned route there. |
| `hydrotreating-1` | Supplier regeneration and reclamation are outside its gate. The two briefs above address alternative destinations at change-out. |
| `catalytic-reforming-1` | Continuous reforming catalyst regeneration and chlorination are already inside that unit. Keep its vent separate. |
| `fcc-1` | Already includes the air blower, coke combustion, heat return to the riser and downstream steam recovery. Circulation is inferred from heat duty, without an explicit solids stream. |

## Internal service and battery limits

Coke deposited during cracking impairs catalyst activity. Air burns the deposit
from stripped particles in a fluidised bed. Cyclones return entrained solids to
the bed and hot catalyst carries heat back to the riser [2, 3].
There is no saleable product or co-product at this cut.

**Functional unit (ASSUMED)** — one pass of 1,000 kg of dry catalyst solids
through the regenerator inlet, excluding deposited coke. ASSUMED marks screening
choices, *calculated* denotes arithmetic and OPEN identifies unresolved evidence.

| Crossing | Accounting choice (ASSUMED for this section) |
| --- | --- |
| Internal feed and return | Take stripped, coked catalyst and return hot regenerated solids. Exclude cracking, steam stripping and product separation. |
| Air and power | Draw ambient air free of charge. Include the main blower and purchased or site electricity. |
| Fuel, nitrogen and steam | No purchased fuel, nitrogen or steam in the steady burn screen. Account separately for site fuel for start-up, nitrogen purges and any fluidising steam if used. |
| Make-up and losses | Charge purchased fresh catalyst to the parent FCC inventory. Track attrition as fines carried out in gas or collected for disposal, counting each loss once. Separate deliberate inventory withdrawals from attrition. |
| Flue gas | Send CO₂, water, nitrogen, residual oxygen, CO, SOx, NOx and escaping fines to downstream recovery and treatment [2, 4]. Exclude the waste heat boiler, steam credit, final dust collection and stack from this cut. |

## Screening balance per pass

1. **Loading.** The review reports 0.5–1.5 wt% coke on spent catalyst [2].
   For comparison, `fcc-1` gives 48.95 kg coke per tonne of oil and about
   6.9 tonnes of circulating catalyst per tonne of oil [4]. At steady state
   this implies 48.95 / 6.9 = **7.09 kg** deposited per tonne circulated
   (*calculated*). ASSUMED inlet loading 0.70% on dry solids and zero residual
   coke give 1,000 × 0.007 = **7.00 kg burned** (*calculated*).
2. **Composition.** ASSUMED 94% carbon and 6% hydrogen by mass within the
   ranges in [2]. Ignore trace elements, moisture, solids loss and CO formation
   for this screen. With ASSUMED rounded atomic masses C 12, H 1 and O 16 kg/kmol,
   the burn takes 6.58 kg C and 0.42 kg H (*calculated*).
3. **Carbon.** C + O₂ → CO₂. The 6.58 / 12 kmol C consume
   6.58 × 32 / 12 = 17.55 kg O₂ and form 6.58 × 44 / 12 = 24.13 kg CO₂,
   carrying all 6.58 kg C (*calculated*).
4. **Hydrogen.** 2 H₂ + O₂ → 2 H₂O on a hydrogen-equivalent basis.
   Oxygen demand is 0.42 × 8 = 3.36 kg and water production is
   0.42 × 9 = 3.78 kg (*calculated*).
5. **Closure.** Stoichiometric oxygen is **20.91 kg**. Oxygen in CO₂ and
   water totals (24.13 − 6.58) + (3.78 − 0.42) = 20.91 kg.
   Reactants and products each total 27.91 kg excluding circulating solids
   and air ballast (*calculated*). Actual blower flow requires excess-air data.

## Source register

1. Kirk-Othmer, *Catalyst Deactivation and Regeneration*. [Encyclopedia DOI](https://doi.org/10.1002/0471238961).
   Issue title only. Chapter not read. No licensed content or design values used.
2. [Energies 15, 2061 (2022)](https://www.mdpi.com/1996-1073/15/6/2061/).
   Read passages on regenerator functions, spent coke content and composition,
   and combustion modes. CC BY 4.0. Facts only.
3. [US EIA, Fluid catalytic cracking](https://www.eia.gov/TODAYinENERGY/detail.php?id=9150).
   Read the FCC process overview and product discussion. US federal text, facts only.
4. Repository, CC BY 4.0 design data. Read the linked briefs' scope sections,
   `processes/fcc-1/DESIGN.md` (D-001, yields, heat balance and L-3),
   `processes/catalytic-reforming-1/DESIGN.md` (D-007) and
   `processes/hydrotreating-1/lca/lca.yaml` (catalyst exclusion and disposal).

## OPEN and recommendation

- OPEN — verify chapter edition, chapter DOI and relevant sections. Confirm a named
  installation with matched circulation, inlet and residual coke assays.
- OPEN — obtain coke heating value and heat released per pass, distinguishing
  gross combustion heat from heat delivered to the riser. Reconcile blower duty,
  gas analysis, fines capture, purge and make-up rates against plant records.

**Keep at P3.** Adding this service to the existing FCC inventory would count
combustion twice. Use measured data first to improve the circulation calculation
in `fcc-1`. Reconsider a separate entry only if another user needs a shared
regeneration model and the host units can remove the corresponding internal burdens.
