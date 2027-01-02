---
stage: design-brief/v1
issue: 1224
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: oxygenates
family_note: ''
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
---
# Propionic acid and propionates

[Issue #1224](https://github.com/ChemE-as-Code/process-library/issues/1224) ·
[#895](https://github.com/ChemE-as-Code/process-library/issues/895) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**Unreviewed discovery brief. Calculation maturity not assessed.** No process ID reserved.

Keep **propionic acid** at the storage gate as the reference product. Adopt
[#895](895-propionic-acid.md) unchanged for air oxidation of propanal, the E 280
target and the screening balance per tonne of contained acid. Its product table
gives 1,000 kg acid plus 2 kg acetic acid (99.8 wt% nominal assay). Full grade
compliance remains **OPEN**. Calcium propionate is an optional downstream product.

## Where the burdens fall

| Gate | Include once | Exclude or transfer |
| --- | --- | --- |
| Acid | Purchased propanal and air through oxidation, gas cleanup, peroxide destruction, distillation, storage and treatment of purges | Charge upstream propanal once via the [aldehyde basis](835-propionaldehyde.md) and [propanal route](1222-propanal.md). Count acid sent to finishing as an internal transfer in an integrated plant |
| Salt | Transferred acid, purchased lime, feed purification, water, neutralisation, drying, powder collection and reject treatment through dry bulk storage | Apply the acid inventory per contained mass. Lime manufacture belongs upstream at [hydrated-lime-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/hydrated-lime-1/DESIGN.md) |
| Outside both | Packaging, distribution, use and separate [chloropropionic acid production](1667-chloropropionic-acids.md) | Acetic plant recovery is an alternative acid supplier. Never add its feed burden to oxidation |

## Calcium propionate finishing

Target CrystalPro FCC food grade crystals (supplier sheet A, dried assay range
99.0–100.5%). Patent B [0004] places calcium propionate solubility in
water just below 30 wt% under typical conditions. The conventional solution
process stays below that limit.

**Base case.** Example 2 (B [0041]) combines 100 kg hydrated lime, 200 kg
propionic acid and 260 kg water. The resulting 45 wt% calcium propionate
suspension enters a spray dryer with nitrogen at 300 °C inlet and 110 °C outlet.
Example 4 (B [0043]) is a laboratory fluid-bed test spraying 0.130 kg of
30 wt% solution onto 1 kg of finished powder from example 2. That spray
concentration does not describe the whole-plant dryer feed.

**ASSUMED** screening sequence. Purify both feeds before crystallisation.
Slurry the hydrate in makeup water and meter acid under agitation and cooling.
Retain the crystals and atomise the entire suspension into hot nitrogen.
Collect fines with the powder and cool to bulk storage.
The vendor's route and matching the crystal form by spray drying are **OPEN**.

2 C₂H₅COOH + Ca(OH)₂ → Ca(C₂H₅COO)₂ + 2 H₂O

**ASSUMED** rounded formula masses in reaction order are 74.08, 74.09,
186.22 and 18.015 kg/kmol. Assume complete conversion and collection, anhydrous
product and ideal removal of all feed impurities without active losses.
This is a limiting case. Acetic acid would otherwise consume lime and form
calcium acetate. Ordinary clarification cannot remove dissolved acetate.
Lime suitability, purification methods, losses and trace contaminants are **OPEN**.

All masses below are *calculated* in kg per 1,000 kg dry salt. Take
n = 1,000 / 186.22 kmol. Use the nominal 45 wt% total salt fraction (B [0041]),
including dissolved salt and crystals. Calculate makeup water from stoichiometry
and that fraction because the reported batch concentration is rounded.

| Stream | Calculation | In | Out |
| --- | --- | ---: | ---: |
| Acid solution | 2 × 74.08 × n / 0.998 (#895 rounded assay) | 797.21 | |
| Hydrate | 74.09 × n / 0.969 (library design C) | 410.59 | |
| Makeup water | 1,000 × (1 / 0.45 − 1) less reaction water of 2 × 18.015 × n = 193.48 | 1,028.74 | |
| Feed rejects | Acid impurity 1.59 plus lime remainder 12.73 | | 14.32 |
| Dry calcium propionate | 186.22 × n | | 1,000.00 |
| Water added to exhaust gas | Makeup plus reaction water | | 1,222.22 |
| Total | Unchanged carrier gas cancels | 2,236.54 | 2,236.54 |

Closure error is *calculated* as zero at displayed precision. Transfer
0.79562 tonne of contained acid (*calculated* from 2 × 74.08 × n in kg).

### Dryer heat per tonne of dry salt

Use a single spray dryer with no pre-evaporator. **ASSUMED** equivalent
atmospheric heating path from 25 to 100 °C, mean suspension heat capacity
3.5 kJ/(kg K), water vaporisation heat 2,257 kJ/kg, no heat integration.
These are screening properties and a reference path, not dryer set points.

- Heat suspension (*calculated*) = 2,222.22 × 3.5 × (100 − 25) = 0.583 GJ after conversion from kJ.
- Evaporate water (*calculated*) = 1,222.22 × 2,257 = 2.759 GJ after conversion from kJ.
- Useful heat (*calculated*) = 3.342 GJ. Count evaporation once. Purchased heat including gas heating and losses, neutralisation cooling, purification utilities and electricity for agitation, pumping, atomisation and fans are **OPEN**.

## Recovery and allocation

Use the [system model, sections 2 and 3](../system-model.md). No sale is
documented for these streams. **ASSUMED** single-output case: acid bears all
treatment burdens, internal returns earn no credit and no avoided products are
claimed. Evidence below follows #895, process outline and screening case.

| Stream | Screening disposition | Evidence and limits |
| --- | --- | --- |
| Light ends | Treat the entire overhead purge including acetic acid, water, aldehyde and any esters. No sale or recycle | #895 source 2, col. 12, lines 44–46 identifies ethyl formate in the oxygen variant. Air-case ester quantity is **OPEN**. Aldehyde recycle would need a purge to limit ester buildup |
| Heavy ends | Send bottoms to waste treatment | #895 source 1, paragraph 0065 and product column discussion support separation. The balance pools acid losses across both cuts. Bottoms assay and disposal method are **OPEN** |
| Off-gas | Scrub, return captured organics internally, treat residual gas before venting | #895 source 2, col. 12, lines 46–48 indicates organic carryover in oxygen service. The air balance assumes zero net organic loss. Capture and emissions are **OPEN** |

**Acetic acid plant as supplier.** #895, Routes and demonstrated scale,
reports Texas City by-product declarations without a recovery process.
The [acetic-acid-1 design](https://github.com/ChemE-as-Code/process-library/blob/main/processes/acetic-acid-1/DESIGN.md)
instead burns HEAVY. A recovery variant would divert that cut, separate and
polish acid to the same gate, and charge incineration only on residue.
Recovery yield, utilities and saleable quality are **OPEN**.

For a documented sale on either route, subdivide dedicated recovery first.
For shared burdens check physical rules (exergy for a separation yielding
different thermodynamic states). For ordinary joint acid products without
such a relationship, section 2 uses economic allocation above a highest/lowest
price per kg ratio of 5 and mass otherwise. Exclude outputs below 1% by mass
from the ratio test only. One remaining product gives mass allocation.
Prices and actual product splits are **OPEN**.

## What changes for Tier 1

This settles the reference choice for screening, the separate salt gate and
default purge accounting. No new acid plant measurements close #895's data
gaps. Owner confirmation of route and capacity, yield or by-product quantities,
vent flow and assay, utilities and a plant benchmark remain **OPEN**.
All #895 Tier 2 items remain open, including phase equilibrium, kinetics,
column and recycle design, peroxide removal, waste and safety design,
Reppe comparison and patent review.

**Next step:** obtain one air-fed campaign record pairing propanal consumption
with contained acid dispatched over the same inventory-adjusted period.
Compare kg feed per tonne with #895's screening case to test overall yield.

## Sources

Consulted 2026-12-30. External sources used for facts only, with no open
reuse grant assumed. No text or graphics reused.

- A. [CrystalPro specification](https://ingredi.com/content/pdfs/Calcium_Propionate_PDS.pdf), p. 1, dried assay and food grade statement.
- B. [EP 1 072 581 A2](https://data.epo.org/publication-server/rest/v1.2/patents/EP1072581NWA2/document.pdf), [0004] solubility, [0041] example 2 and [0043] example 4. No patent rights inferred.
- C. Library data and designs, CC BY 4.0, ChemE-as-Code. [Hydrate design](https://github.com/ChemE-as-Code/process-library/blob/main/processes/hydrated-lime-1/DESIGN.md), grit discussion ending in product purity. [Acetic acid design](https://github.com/ChemE-as-Code/process-library/blob/main/processes/acetic-acid-1/DESIGN.md), HEAVY and [#895](895-propionic-acid.md). Acid oxidation evidence and patent locators above are secondary through that brief. [Allocation hierarchy](../system-model.md), section 2.
