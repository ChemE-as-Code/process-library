# Sodium nitrate · defined brief for #1652

**Start with dry crystals from a dedicated recovery train at a nitric acid plant.**
The first feasibility test is whether the host can supply enough reactive gas and
accept the inversion gas back. The library already describes both the acid plant
and similar salt operations, so this question can be tested before sizing equipment.

[Issue #1652](https://github.com/ChemE-as-Code/process-library/issues/1652) · parents
#306 and #174 · P3 backlog · proposed, unreviewed, maturity unassessed. No ID reserved.
ASSUMED marks screening choices. No plant capacity or grade agreed.

## Route and boundary decisions

| Route | Feed to gate product | Reason for treatment |
| --- | --- | --- |
| Synthetic, reference | Partially oxidise tail-gas NO, absorb NO and NO2 in aqueous soda ash, invert dissolved nitrite with nitric acid, neutralise, evaporate, crystallise, centrifuge, wash and dry. | A separate nitrate product train can use the host's gas. Output depends on gas availability even with ample acid and soda. |
| Chilean caliche, variant | Mine and prepare ore, leach with circulating mother liquor, separate solids, chill and crystallise, then melt and prill for the prilled case. | Ore composition controls salt recovery, residue and refrigeration. A tonne of dry nitrate content allows comparison across finishes. Keep historical hot leaching outside this case. |

**Synthetic product and supply.** Treat nitrate as the intended product of the
recovery unit. Tail gas is a secondary feed from the host. Include no dedicated
ammonia burner and assume no avoided emissions credit. ASSUMED generic integrated
site, country and utility mix open. Take S25 after acid absorption before catalytic
treatment and import aqueous acid at the battery limit. Use the proposed 60 wt%
HNO3 of `nitric-acid-1` (DESIGN D-002) for a first dilution check. Import solid
Na2CO3 from `soda-ash-1` and dissolve on site. Acid and soda manufacture, final
gas treatment, transport, blending and use stay outside.

**Mining and leaching.** Include both in the Chilean variant so the inventory
captures mine energy, water and spent leached ore per tonne. Track wet residue
to disposal, including entrained salts. Return mother liquor to leaching with a
measured bleed for accumulating impurities. Ore assay, leach recovery, bleed,
water losses and chilling duty are unknown.

**Shared iodine circuit.** Agree one common leach inventory with
[#1601](https://github.com/ChemE-as-Code/process-library/issues/1601).
Meter iodine-bearing liquor to recovery and depleted liquor back, including water,
iodine species and nitrate on both legs. Count recovery once in the joint system.
`iodine-1` (#145) starts with iodide brine. Verify speciation and pretreatment
before reusing its oxidation and separation steps for caliche. Track iodine,
sodium sulfate and potassium nitrate as potential co-products pending saleable
assays and rates. Keep spent ore as residue pending evidence of use. Apply the
[system model hierarchy](../system-model.md#2-multi-functionality) when the
split and common operations are known. No allocation rule selected.

## Overlap and exchanges

The coverage register lists `sodium-nitrite-1` (#168), which makes saleable nitrate
from a mother-liquor purge (`sodium-nitrite-1` DESIGN D-009 and LCA D-013). Reuse its absorber,
inversion and crystallisation balances as checks. Here all absorbed salt goes to
nitrate with no nitrite harvest. The chemical registry identifies `sodium-nitrate`
(CAS 7631-99-4). A future entry would supply a route-specific foreground inventory
for purchased crystals where supply otherwise relies on background data, including
a possible potassium nitrate conversion feed. Potassium and calcium nitrate
production remain separate candidates.

Reconcile the raw gas withdrawal and residual gas return with `nitric-acid-1`
(D-008/D-009) and [#1554](https://github.com/ChemE-as-Code/process-library/issues/1554)
(`nox-n2o-abatement-1`, brief only). Pass remaining NOx, N2O, carrier gas and
water to treatment. Recalculate treatment load and pressure drop before retaining
any host stack estimate. Following #1652, this brief routes inversion NO
to host oxidation upstream of acid absorption. Confirm host acceptance and
count recovered acid once. The alternative is to recycle NO to the soda
absorber, as `sodium-nitrite-1` DESIGN D-009 does at C201. That recycle would
change the fresh NOx requirement.

## Reactive balance per tonne of dry crystalline NaNO3

ASSUMED ideal equimolar NO and NO2 capture [2], complete inversion, no excess
carbonate and full crystal recovery. This tests chemistry only. The gas ratio after oxidation,
capture, nitrate selectivity, pass and overall yields remain unknown.

- Absorption A · NO + NO2 + Na2CO3 → 2 NaNO2 + CO2
- Competing absorption · 2 NO2 + Na2CO3 → NaNO2 + NaNO3 + CO2
- Inversion B · 3 NaNO2 + 2 HNO3 → 3 NaNO3 + 2 NO + H2O
- Residual soda neutralisation · Na2CO3 + 2 HNO3 → 2 NaNO3 + CO2 + H2O

Only 3A + 2B operate in the check. Using rounded formula masses (kg/kmol,
integer atomic weights for hand calculation), one reaction batch makes
6 × 85 = 510 kg. Multiply each batch mass by 1000/510.

| Direction and component | kg per batch | kg/t |
| --- | ---: | ---: |
| In, captured NO | 3 × 30 | 176.47 |
| In, captured NO2 | 3 × 46 | 270.59 |
| In, Na2CO3 | 3 × 106 | 623.53 |
| In, HNO3 equivalent | 4 × 63 | 494.12 |
| Out, crystals | 6 × 85 | 1000.00 |
| Out, NO return to acid plant | 4 × 30 | 235.29 |
| Out, absorber CO2 to gas treatment | 3 × 44 | 258.82 |
| Out, reaction water in liquor | 2 × 18 | 70.59 |

Inputs 90 + 138 + 318 + 252 = 798 kg, outputs 510 + 120 + 132 + 36 = 798 kg.
Displayed tonne totals give 100 × |1564.71 − 1564.70| / 1564.71 = 0.00064 %
residual. Acid solution adds 494.12 × (1/0.60 − 1) = 329.41 kg/t water on both
sides of the water account. Soda dilution, wash water, carrier gas and unabsorbed
species require separate balances. Gross demand is 6 × 1000/510 = 11.76 kmol
captured NOx per tonne. Divide measured capture in kmol/h by this factor for
the screening rate in t/h, checking the host recycle at the same operating point.

## S25 feasibility screen (ASSUMED basis)

`nitric-acid-1` DESIGN D-008 assumes 500 ppmv NOx in S25, all NO and no NO2,
with 3.0 mol% O2. To supply the equimolar mixture for reaction A, provide
residence volume before soda absorption for gas-phase oxidation
(2 NO + O2 → 2 NO2). The target is 50 % NO conversion. Achievable conversion
and required residence time at this dilution are unknown.

Using the full S25 flow from `nitric-acid-1` (`process/simulation-run.json`),
oxidation of half the NO, complete capture and ideal crystal recovery gives
an upper bound for the case with NO returned to the host.

- Gas flow ≈ 169784 kg/h ÷ 28.1 kg/kmol ≈ 6040 kmol/h.
- Available NOx ≈ 6040 × 500/1000000 ≈ 3.0 kmol/h.
- Maximum dry NaNO3 ≈ 3.0 ÷ 11.76 ≈ 0.26 t/h, or about 2000 t/a at an
  assumed 8000 h/a using the unrounded rate.

Keep S25 as the first check because it leaves the host acid absorber feed
intact. Even the full stream supports only small tail-gas by-product volumes.
Before sizing a dedicated train with nitrate as its intended product, compare
the target output with this ceiling and verify actual capture. For higher
output, evaluate a richer, partly oxidised side stream upstream of or within
acid absorption and quantify the loss of host acid production.

## Evidence and next decision

1. [Ullmann’s, Nitrates and Nitrites](https://doi.org/10.1002/14356007.a17_265),
   original edition, §1 pp. 149–155. Production sections read by issue author.
   Route scope from issue notes only, licensed chapter not independently accessed.
2. [US 2032699 A](https://patents.google.com/patent/US2032699A/en),
   Description, theoretical gas composition and soda absorption. Public patent
   text reviewed for the ideal ratio. Burner gas is a poor throughput benchmark
   for dilute tail gas.
3. [US 2013984 A](https://patents.google.com/patent/US2013984A/en),
   Description, opening discussion of residual gas recovery and oxygen-assisted
   oxidation apparatus. Public text reviewed. Its oxygen-fed alternative would
   change the NO balance. The conventional route returns nitrogen
   oxides to the absorption plant. It does not specify a host acid plant.

Facts and citations only. Calculations are original. No plant performance
benchmark verified. Next after review, draw a **block flow diagram** with host
gas analyses and flows, NO return acceptance, mother-liquor recycle to evaporation,
purge to treatment, condensate and dryer exhaust. Collect the following before
attempting a balanced flowsheet.

- Set moisture, nitrite, chloride, assay and particle limits separately for
  fertiliser, glass/enamel and heat-storage service. Granulation and prilling
  need separate finishing balances.
- Check aqueous absorber and inversion kinetics, temperature, pressure, residence
  time and off-gas composition. No catalyst assumed inside the unit. Validate an
  electrolyte model such as Pitzer against mixed-salt solubility and water activity
  before predicting crystal splits or boiling point elevation.
- Obtain steam and condensate data for evaporation, dryer heat and fuel, cooling
  water and pump, fan and centrifuge power per tonne. All duties unknown.
  Review NOx containment, acid corrosion and materials, oxidiser segregation
  and nitrate losses in purge and dust before equipment selection.
