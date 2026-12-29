# Amino resins · aqueous particleboard adhesive · #846

Tracker #174 · Library priority P3 · Deployment of the selected recipe unverified.

Unreviewed discovery brief. No process ID is reserved. Calculation maturity and review: **not assessed**.

## Route selection

The MUF and MF laboratory preparations do not establish industrial deployment.
The UF patent documents a tonne-scale charge but gives no annual output.
The search found no open industrial production figure matched to each of
these grades. UF was selected for data completeness. Relative production
scale played no role in the decision.

| Chemistry | Documented scale and outlet | Verdict |
| --- | --- | --- |
| Urea–formaldehyde (UF) | [1] Example 1 reports 2,500 kg formalin and 1,740 kg total urea per stirred batch. Tables I and II connect the liquid resin assay to chipboard trials. | **Selected** for the measured concentrate and staged charge record. |
| Melamine–urea–formaldehyde (MUF) | [2] reports a 2 L flask synthesis with staged urea and melamine addition for wood bonding. | **Variant** requiring a separate melamine balance and grade qualification. |
| Melamine–formaldehyde (MF) | [3] uses 2.5 g melamine per laboratory preparation with aqueous formaldehyde to make microspheres. | **Deferred** to #1348 because the melamine feed and grade differ. MF also yields soluble aqueous resins. The microsphere study gives no matching adhesive batch record. |

## Reference boundary

| Item | Basis |
| --- | --- |
| Functional unit | 1 kg uncured aqueous UF particleboard binder at the storage inlet, about 20 °C, 65.8 wt% solids, final charge ratio F/U = 1.15 mol/mol [1, Example 1]. |
| Release target | Adopt the patent's resin free-formaldehyde ceiling of 0.15 wt% [1, col. 4 lines 4–8]. Example 1 measures 0.13 wt% [1, Table I], or 1.3 g/kg liquid. The patent reports the sulfite method [1, col. 5, above Table I]. Buyer acceptance and the detailed assay procedure remain **OPEN**. |
| Inside | Agitated semi-batch kettle, staged dosing and pH control, heating, vacuum concentration with vapour collection, cooling and final adjustment. Count condensate and residual gas separately. |
| Outside | Formalin supply (`formaldehyde-1`), urea supply (`urea-1`), reagent manufacture, off-site waste treatment, hardener blending, panel pressing and cure (#1168). |
| Scale | **ASSUMED** one Example 1 charge per cycle, 4,240 kg before pH reagents and evaporation. Finished batch mass and batches per day **OPEN**. |

Dilution is **inside** the boundary. `processes/formaldehyde-1/process.yaml`
specifies 50 wt% formalin. Add 0.25 kg water per kg of 50 wt% formalin to
reach the recipe’s 40 wt%. For Example 1, 2,000 kg upstream solution plus
500 kg water gives the 2,500 kg charge. The balance below already includes
this water in the diluted formalin.

## Kettle sequence

All locators refer to [1], column 4. Keep mixing throughout. The viscosity endpoints use Brookfield spindle 1 at 65 °C on samples.

| Lines | Operation | Time or endpoint |
| --- | --- | --- |
| 21–30 | Bring 40 wt% formalin to pH 7.4 with 40 wt% NaOH solution. Add 1,000 kg urea, heat to 82–83 °C and set pH 7.2 for initial methylolation. | Hold 30 min after heat-up. |
| 30–35 | Dose formic acid to pH 5.4 and condense at 82–83 °C. | Stop this stage at 28 mPa·s. Duration **OPEN**. |
| 36–40 | Add 100 kg urea at the same temperature, then raise pH to 6.1 with caustic at the endpoint. | About 68 mPa·s. Duration **OPEN**. |
| 41–47 | Add 640 kg urea and discontinue heating. | Stir 25 min as temperature falls to about 60 °C. |
| 48–52 | Concentrate under vacuum at 54–57 °C to target solids. Cool to about 38 °C, trim to pH 7.1 with caustic and cool for storage. | Evaporation and cooling times **OPEN**. |

Only 55 min of timed holds are specified. Total cycle **OPEN** pending dosing, heating, viscosity development, finishing, discharge and turnaround times. Heating and cooling duties **OPEN** pending calorimetry, heat capacities and measured evaporation.

## Calculated balance per kg of liquid

Use rounded formula masses of 30 and 60 g/mol for formaldehyde and urea.
The reported ratio gives 1.15 × 30/60 = 0.575 kg formaldehyde per kg urea,
consistent with 1,000/1,740 within rounding. Let **C** be kg of net condensation
water formed per kg delivered. The patent gives no extent of condensation.

For a screening balance **ASSUMED** binary formalin, dry urea, negligible
pH reagent mass, retention of all formaldehyde equivalents and water-only
evaporation. Count the measured free formaldehyde separately from solids and
treat the remainder of the volatile fraction as water. A drying assay could
advance cure, so this split needs experimental confirmation.

| Stream or component | Calculated kg/kg |
| --- | ---: |
| Urea U from solids plus retained free formaldehyde | (0.658 + 0.0013 + C) / 1.575 |
| Formalin solution | 0.575 U / 0.40 = 1.4375 U |
| Water entering in formalin | 0.8625 U |
| Water generated | C |
| Water shipped | 1 − 0.658 − 0.0013 = 0.3407 |
| Vacuum water V | 0.8625 U + C − 0.3407 |

The calculated screening range uses zero condensation as the lower bound.
The **ASSUMED** upper bound allows one mole of water per mole of
formaldehyde charged, giving C = 0.575 U × 18/30 = 0.345 U.
All entries are kg per kg of liquid resin, rounded independently.

| Bound | Urea U | 40 wt% formalin | Condensation water C | Vacuum water V |
| --- | ---: | ---: | ---: | ---: |
| Lower (C = 0) | 0.419 | 0.602 | 0.000 | 0.020 |
| Upper (C = 0.345 U) | 0.536 | 0.771 | 0.185 | 0.307 |

Overall residual = 2.4375 U − V − 1 = 1.575 U − C − 0.6593 = **0 kg/kg**
before rounding. Zero follows from the definitions of U and V and provides
no independent check of the data. Solids alone cannot locate the actual
batch within the range. Weigh the finished
batch and condensate, record acid and base additions and assay condensate
for formaldehyde to resolve the split. Formaldehyde vent load, scrubber
configuration and capture efficiency are **OPEN**. The screening retention
assumption cannot support an emissions estimate.

## Sources and reuse

1. [US 4,603,191, original grant](https://patentimages.storage.googleapis.com/87/01/42/023f0ac2892c4a/US4603191.pdf), col. 4 lines 4–52 and col. 5 above Table I, Tables I–II. Public patent disclosure, factual inputs only. No rights to practice inferred.
2. [Polymers 12 (2020), 638](https://www.mdpi.com/2073-4360/12/3/638), experimental subsection on MUF synthesis. CC BY 4.0, apparatus and feed facts only.
3. [Nanomaterials 7 (2017), 263](https://www.mdpi.com/2079-4991/7/9/263), experimental preparation of melamine resin microspheres. CC BY 4.0, charge and product facts only.
