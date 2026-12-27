# Molybdenum metal powder and powder metallurgy · defined brief for #1494

**Proposed, P3, unreviewed.** [Issue #1494](https://github.com/ChemE-as-Code/process-library/issues/1494)
belongs to #306 and #174. No committed ID, maturity assessment or design approval.
Choose purified trioxide to unalloyed powder as the first boundary. Powder can be
assayed and weighed before the choice of compact geometry changes yield and energy demand.

## Proposed basis

| Item | Basis | Status |
|---|---|---|
| Functional unit | 1 t dry, cooled, screened powder at the plant gate, ≥99.9 wt% Mo | ASSUMED target, pure Mo for arithmetic |
| Capacity | 1000 t/a over 8000 h/a, averaging 125 kg/h | ASSUMED scaling case |
| Geography | EU site with purchased hydrogen and grid electricity | ASSUMED, supplier and grid region open |
| Feeds | Dry purified MoO3 solid and dry gaseous H2, both treated as pure | ASSUMED, moisture and trace impurities open |

## Route comparison and overlap

- **Two-stage hydrogen reduction** [1, 2] separates the exothermic first step from
  hotter metal formation. Control local overheating to limit oxide carryover and
  agglomeration. Start with electrically heated countercurrent boat furnaces
  (ASSUMED). A fluidised bed [1] would require separate entrainment and particle-size tests.
- **Ammonium dimolybdate (ADM)** [1] can enter through a decomposition step.
  The ideal accounting reaction (NH4)2Mo2O7 → 2 MoO3 + 2 NH3 + H2O adds ammonia
  recovery or treatment and extra moisture. Keep this variant separate pending
  ammonia cracking data. Align both purified feed gates with #1095.
- **Aluminothermic reduction (thermite)** gives the ideal reaction
  MoO3 + 2 Al → Mo + Al2O3. Slag separation, residual Al and conversion of bulk
  metal to qualified powder would need evidence. The merged
  [ferromolybdenum-1 design](https://github.com/ChemE-as-Code/process-library/blob/main/processes/ferromolybdenum-1/DESIGN.md)
  uses silicoaluminothermic reduction of technical oxide for an Fe–Mo alloy.
  Both its product and its route differ from this powder case.

The coverage.yaml check found no matching powder route. The issue descriptions
identify #1263 as a tungsten furnace analogue and #1220 as generic consolidation.
Reuse operation definitions only, with Mo-specific data. The merged
[#1495 reclamation brief](1495-spent-hydroprocessing-catalyst-reclamation.md)
proposes calcium molybdate from spent catalysts. Count it as a potential secondary
Mo source only after conversion, purification, recovery and assay are established.

## Boundaries

**A · Powder.** Meter oxide through the two gas–solid stages below. Cool under a
protective atmosphere, screen, collect fines separately and pack. For each stage
filter entrained solids, cool wet exhaust, separate condensate, dry the gas,
purge a fraction and return the balance through a blower with fresh H2.
Check delivery pressure and purity against `hydrogen-1`. Exclude hydrogen production,
mining, roasting and oxide purification. Track filter residues, condensate and
purge to treatment without recovery credits.

**B · Consolidation.** Starting at qualified powder, condition or spray-granulate
as needed, press, remove any binder and sinter under hydrogen to bar or plate.
Record density and mass at this intermediate gate before hot working and trimming
to wrought stock. Account separately for sintering gas, heat, rejects and trim.
Vacuum arc or electron-beam melting would add a melt and casting step. Defer these
options, alloying, doping and application-specific finishing.

## Screening balance

Patent temperature bands [2] are comparison points for purified precursor
reduction. Verify transfer to the selected oxide and furnace before sizing.

| Stage | Ideal reaction [1], balanced here | Temperature [2] | H2 consumed per t Mo | Water formed per t Mo |
|---|---|---|---:|---:|
| Dioxide | MoO3 + H2 → MoO2 + H2O | 600–700 °C | 233.6 Nm³ | 187.75 kg |
| Metal | MoO2 + 2 H2 → Mo + 2 H2O | 1000–1100 °C | 467.2 Nm³ | 375.51 kg |

ASSUMED calculation conventions are Mo 95.95, O 15.999 and H 1.008 kg/kmol
of atoms and 22.414 Nm³/kmol for ideal dry gas at 0 °C and 101.325 kPa.
For 1000/95.95 kmol Mo, multiply by 143.947 kg/kmol for **1500.23 kg MoO3**.
Three equivalents each of hydrogen and water give **700.80 Nm³ H2**
(63.03 kg) and **563.26 kg water**. This assumes complete selective conversion
in each pass without catalyst. Water formed includes any vapour leaving the dryer.

**Loss case per tonne shipped (ASSUMED).** Charge 1001 kg contained Mo
(1501.73 kg oxide). Assign 0.20 kg Mo to oxide dust captured from first-stage
off-gas before reaction and 0.80 kg Mo to rejected metal fines after reduction.
Thus 1001 = 0.20 + 0.80 + 1000 kg Mo, or 99.90% saleable recovery.
Reacting 1000.80 kg Mo equivalent scales both stages by 1.0008, giving
563.71 kg water and 701.36 Nm³ H2 consumed.

**Hydrogen sensitivity (ASSUMED).** Feed each stage twice its theoretical
requirement (100% excess), remove all water and purge 5% of unused dry gas.
Combined furnace feed is 1402.73 Nm³ per tonne shipped. Of the unused gas,
35.07 Nm³ leaves in purge and 666.29 Nm³ recycles. Fresh supply equals
consumption plus purge, **736.43 Nm³/t**. Values rounded independently.
Neither circulation nor purge is a measured operating requirement.

## Source register

1. [US 4,547,220 A (1985)](https://patents.google.com/patent/US4547220A/en),
   description, commercial hydrogen process and discussion of US 3,264,098.
   Open text read in part for feed options, intermediate, overheating and bed variant.
   Its ammonia process is outside A.
2. [US 4,619,695 A (1986)](https://patents.google.com/patent/US4619695A/en),
   description, hydrogen reduction following wet purification of Mo crystals.
   Open reduction passage reviewed for temperature ranges only.
3. [Ullmann’s, Molybdenum and Molybdenum Compounds, pub2](https://doi.org/10.1002/14356007.a16_655.pub2),
   §§4.2 and 4.4–5, pp. 9–16. Issue author reports reading production sections.
   Licensed discovery pointer only, not independently accessed or used for numbers.

Public patent access implies no assumed reuse licence or freedom to operate.
Only factual citations, original scope notes and calculations are used here.

## Open questions and next deliverable

Prepare a **boundary A block flow diagram** after human review. Show the two gas
loops and dust sampling points. Obtain measured stage conversions, intermediate
oxides, residence times, pressure, dew points, volatilisation, fines splits and
powder oxygen and size limits. Start with solid enthalpies and ideal H2/H2O gas
plus water saturation for condensation. Validate kinetics and equilibrium against
furnace trials. ADM would also need NH3–water vapour–liquid data.

Seek metered furnace and blower electricity, dryer regeneration heat, cooling
water, steam and fuel per tonne. No plant energy benchmark or validated recycle
split was established. Review hydrogen ignition, air ingress, powder exposure,
hot solids and boat and lining compatibility before specifying equipment.
Keep inventory, balanced PFD and 3D work pending separate decisions.
