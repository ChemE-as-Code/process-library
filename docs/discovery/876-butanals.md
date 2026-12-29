# Butanals for neopentyl glycol production

| Existing process | Where the aldehydes go | Implication for #876 |
| --- | --- | --- |
| `n-butyraldehyde-1` | Aqueous rhodium oxo followed by an isomer split exports n-butanal and an isobutanal co-product. | Already covers a standalone splitter. Its calculated formation ratio is 18.8 mol normal per mol iso [L]. |
| `2-ethylhexanol-1` | The same oxo front end sends n-butanal to aldol condensation and exports isobutanal. | Iso supply depends on demand for the C8 alcohol [L]. |
| `oxo-butanols-1` | Homogeneous rhodium with triphenylphosphine and gas recycle supplies mixed aldehydes for hydrogenation. | Both isomers leave as alcohols [L]. |
| `neopentyl-glycol-1` | Takes isobutyraldehyde (isobutanal) into an aldol reaction with formaldehyde. | Defines a receiving service at 99.9 wt% isobutanal [L, D-003]. |

**Reference case.** Make isobutanal the principal product for transfer to the
neopentyl glycol unit. At the reported reaction split [P], each tonne of iso
formed brings only 0.62 t of normal aldehyde to place, versus 18.8 t in the
aqueous library design. The isomers have equal molar masses. This difference
matters when demand for the normal derivative limits production. The receiving
grade is a target. Commercial deployment and isolation at that grade remain
unverified for this catalyst.

## Route screen

| Propylene + CO + hydrogen route | Scale documented in the open sources | Decision |
| --- | --- | --- |
| Aqueous Rh, liquid phase separation | [A], example 3 reports 50 L of reacting mixture and 10 L/h of crude aldehyde. | Retain the existing normal-rich design as comparator. |
| Homogeneous Rh, gas recycle | [G], reactor example specifies 42,000 L liquid inventory. Independent operating history at this scale is unverified. | Already represented upstream of the oxo butanols unit. |
| Rh with a magnesium porphyrin and pyridyl phosphine | [P], examples 1 and 7 describe bench autoclave work using a 45 mL toluene procedure. No continuous demonstration established here. | Select the low-temperature batch for its measured iso majority. |

## Reported reaction conditions

| Quantity | Observation | Source |
| --- | --- | --- |
| Charge | 406 mol propylene per mol Rh, equimolar CO and hydrogen in the supply gas | [P] example 7 |
| Catalyst | Rh(acac)(CO)2 with 2.2 mol tris(3-pyridyl)phosphine per mol Rh and 3.0 mol magnesium tetraphenylporphyrin per mol phosphine in toluene | [P] examples 1 and 7 |
| Pressure | 300 psig supply set point on pressurisation | [P] examples 1 and 7 |
| Temperature and sampling time | 19 °C, 18 h | [P] example 7 |
| Propylene conversion | 86% at the final sample | [P] table 7 |
| Normal/iso ratio | 0.62 mol/mol at the final sample | [P] table 7 |
| Regioselectivity | 62% iso among the two aldehydes, rounded. Overall selectivity of converted propylene to aldehydes is unresolved. | [P] calculations and table 7 |

The split changes during induction. At 3 h the ratio was still 1.00 [P,
table 7]. Starting at 80 °C gave about 1.44 [P, example 8]. Applying the
18 h split to a short continuous residence time would need new evidence.

## Proposed boundary

Start with purchased propylene, CO and hydrogen at the unit inlet. Include
solvent and catalyst make-up, inert gas, agitation, cooling and separation
heat. Stop at the two product tanks and the waste and gas handoffs. Exclude
feed manufacture, waste treatment and downstream reactions. The recovery
train is **ASSUMED**. The batch evidence ends at chromatographic analysis [P].

```text
propylene + CO + H2       toluene + catalyst
          |                       |
          +----> stirred batch <---+
                      |
                 gas removal -----> residual gas to recovery
                      |
              volatile recovery --> solvent/Rh heel to reuse or bleed
                      |
                isomer column ----> overhead to iso tank for glycol unit
                      |
                 n-butanal -------> co-product tank
```

## Material balance per tonne of contained isobutanal

Use C3H6 + CO + H2 -> C4H8O for either isomer. **ASSUMED** for this
screen only, all converted propylene forms aldehydes, separation is lossless,
and solvent and catalyst inventories are unchanged. Count net syngas uptake
and gross propylene charge, with unreacted propylene leaving for recovery.
Inerts, excess gas circulation and trace impurities are outside this reactive
balance. It cannot predict vent flow or certify product purity.

Using rounded atomic masses C 12.011, H 1.008 and O 15.999 (calculation
convention), reaction extent is 1,620 / 72.107 kmol. Multiply by 42.081,
28.010 and 2.016 kg/kmol for the respective reactant consumptions. Divide
propylene consumption by 0.86 for the charge [P, table 7].

| Input | kg | Output | kg |
| --- | ---: | --- | ---: |
| Propylene | 1,099.32 | Isobutanal | 1,000.00 |
| CO | 629.29 | n-Butanal | 620.00 |
| Hydrogen | 45.29 | Unreacted propylene | 153.91 |
| Total | 1,773.90 | Total | 1,773.91 |

Inputs less outputs give **−0.01 kg** from independent rounding, zero before
rounding. The 0.62 ratio sets both product masses. The rounded 62% figure
is a cross-check. **Co-product allocation remains open.** If both cuts meet
offtake requirements, mass allocation would assign 61.73% to iso and 38.27%
to normal. Compare with economic allocation once comparable prices exist.
An off-spec normal cut needs a rework or disposal balance.

## Open questions

- Does the low-temperature selectivity persist over repeated batches with recovered catalyst? Measure Rh loss, ligand decay and cycle time including induction.
- What are the propane, heavy product and dissolved gas yields? Obtain gas and liquid analyses before sizing recovery or assigning purge losses.
- Can solvent removal and fractionation meet the glycol unit's feed specification? Confirm water, residual solvent and normal-isomer limits, recoveries and heat duties with the receiver and separation trials.

## Source register and rights

| Key | Source and locator | Access and licence |
| --- | --- | --- |
| P | [US20130324713A1](https://patents.google.com/patent/US20130324713A1/en), calculation definitions and examples 1, 7 and 8 | Public patent application. Facts only, no reuse licence assumed. |
| A | [US4523036A](https://patents.google.com/patent/US4523036A/en), example 3 | Public patent. Facts only, no reuse licence assumed. |
| G | [US4247486A](https://patents.google.com/patent/US4247486A/en), example and table 1 | Public patent. Facts only, no reuse licence assumed. |
| L | Library design records in `processes/<id>/DESIGN.md` for the four entries above, especially `n-butyraldehyde-1` D-004 and `neopentyl-glycol-1` D-003 | Library designs and data, CC BY 4.0. Used for boundaries and receiving service. |
