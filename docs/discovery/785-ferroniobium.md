# Ferroniobium from refined pyrochlore

**Unreviewed discovery brief** for [#785](https://github.com/ChemE-as-Code/process-library/issues/785)
under [#174](https://github.com/ChemE-as-Code/process-library/issues/174).
No process ID reserved. Maturity not assessed.

## Reference and boundary

Select CBMM's historical commercial batch operation at Araxá. The plant account
[A, pp. 130–132] links a charge to alloy output, recovery and typical assays.
Start with purchased leached concentrate at 60 wt% Nb₂O₅. Mining, flotation
and purification to reduce phosphorus, sulfur and lead are upstream [A,
pp. 129–130]. Include weighing, blending, ignition in a refractory-lined vessel,
gravity separation of slag, cooling, crushing and sizing for steelmakers.
Include dust collection as ASSUMED. End at the works gate before waste treatment.

CBMM also operated a closed semi-continuous reactor for improved environmental
control and a commercial submerged arc furnace using iron powder in place of
hematite. The latter saved a reported 25% of aluminium [B, PDF p. 5].
It needs a separate charge and power balance. The 4.25 MVA rating there
cannot establish specific electricity use. Direct reduction of molten refined
feed was at pilot scale [B, PDF pp. 7–8]. Keep these cases separate.

## Screening calculation

The functional unit is **1 t Nb contained in 1.515 t alloy** (calculated as
1/0.66). Use the approximate 11 t batch as nominal, hence 7.26 t contained
Nb [A, p. 131]. Divide batch kilograms by 7.26 for all calculated intensities
below. Treat the typical alloy assay of 66% Nb, 30.5% Fe and 0.5% Al
[A, Table IX] as representative of this batch (ASSUMED).

| Purchased input [A, p. 130] | kg/batch | Calculated kg/t contained Nb |
| --- | ---: | ---: |
| Refined concentrate | 18000 | 2479.34 |
| Hematite at 68% Fe | 4000 | 550.96 |
| Aluminium powder | 6000 | 826.45 |
| Fluorspar | 750 | 103.31 |
| Lime | 500 | 68.87 |

The spontaneous reaction lasts about 15 min and peaks near 2400 °C
[A, p. 131]. ASSUMED no external reaction heating after ignition.
Igniter, lining and bed consumption, cooling duty, fuel and electricity
for preparation, ventilation and finishing are OPEN and excluded from
the charge calculation. Utility demand for the whole shop is OPEN.

### Element closure

Balanced ideal reactions (calculated by atom conservation):

- 3 Nb₂O₅ + 10 Al → 6 Nb + 5 Al₂O₃
- Fe₂O₃ + 2 Al → 2 Fe + Al₂O₃

ASSUMED rounded relative atomic masses Nb 93, Fe 56, Al 27, O 16 and
Ca 40. Model pure Al, CaF₂ and CaO and all feed iron as Fe₂O₃ equivalents.
Calculated Nb input is 18000 × 0.60 × 186/266 = 7551.88 kg.
Recovery is 7260/7551.88 = 96.14%, within the reported 96–97%
[A, p. 131]. With complete Fe recovery (ASSUMED), the alloy requires
3355 kg Fe. Hematite supplies 2720 kg. The difference requires
635 × 160/112 = 907.14 kg Fe₂O₃ in concentrate, or 5.04% calculated,
within the 2–8% range [A, Table VIII].

Calculated kg per tonne contained Nb, rounded independently. ASSUMED
unrecovered Nb leaves as oxide equivalent in unresolved residues.
Assign oxygen stripped from recovered Nb and Fe to slag alumina and
retain lime in slag. Let G denote oxygen in other unchanged gangue
(OPEN assay, ASSUMED same on both sides). Assume no additional Nb,
Fe or Al in that gangue and no oxygen in alloy.

| Element | Feed | Alloy | Slag assigned | Unresolved losses |
| --- | ---: | ---: | ---: | ---: |
| Nb | 1040.20 | 1000.00 | 0 | 40.20 |
| Fe | 462.12 | 462.12 | 0 | 0 |
| Al | 826.45 | 7.58 | 706.68 | 112.19 |
| O | 665.13 + G | 0 | 647.84 + G | 17.29 |

For reproduction, transferred oxygen per batch is
7260 × 80/186 + 3355 × 48/112 = 4560.44 kg. Slag Al is that mass
times 54/48. The balance leaves 814.51 kg Al per batch unassigned
after deducting alloy Al. This is a reconciliation residual, potentially
including reduction of minor oxides or oxidation by air. Neither its
chemical form nor its destination is measured. The simplified calculation
omits those reactions. Total non-alloy material by difference is
29250 − 11000 = 18250 kg/batch across all residues before ancillary
inputs or air exchange. Do not equate that difference to measured slag.

The assigned Al₂O₃ totals about 9.69 t/batch (4.56044 × 102/48).
At the typical 48 % Al₂O₃ in slag [A, Table IX], this implies about
20.2 t of slag (9.69/0.48), exceeding the 18.25 t available for all
non-alloy material. The typical slag assay therefore does not reconcile
with the nominal batch.

## Outlets and library interfaces

A reports typical assays of 2–3 % ThO₂ in concentrate [Table VIII]
and 2 % ThO₂, 0.05 % U₃O₈ and only trace Nb₂O₅ in slag [Table IX]. Keep slag separate for potential natural
radioactivity assessment. Activity, disposal requirements, collected dust
mass and recycle, stack losses, metal entrainment and spent lining/sand
destinations are OPEN. The loss column pools unresolved material across
these outlets. A zero assigned to slag does not assert an analytical zero.

Checked the process manifests for `aluminium-1` (primary `product:INGOT`,
powder conversion OPEN), `lime-1` (`product:quicklime`) and
`ferromolybdenum-1` (comparable batch thermite design with a different
reductant mix).

`lci/open/metals-alloys.yaml` contains two screening datasets.
`niobium` is per kg of contained Nb. `ferroniobium` is per kg of alloy,
not per kg of contained Nb (8.3 kg CO₂-eq/kg alloy, climate change only,
Nuss and Eckelman 2014, Table S38). To compare `ferroniobium` with this
brief’s functional unit, use 1.515 t alloy/t contained Nb (about 65–66 % Nb),
giving 8.3 × 1.515 ≈ 12.6 t CO₂-eq/t contained Nb.

Apply [system model §2](../system-model.md#2-multi-functionality)
as `single-output`. Contained Nb measures the same alloy product.
ASSUMED no saleable residues, allocation or avoided-product credits.

**Next deliverable.** Reconcile one matched batch using concentrate,
alloy, slag and dust weights and assays, including minor oxides and
air uptake. Check the Nb and Al residuals and attach metered shop
utilities per tonne contained Nb before proposing a process entry.

## Source register

- **A** — Paraiso Filho and de Fuccio, [CBMM plant account](https://niobium.tech/-/media/NiobiumTech/Attachments-Biblioteca-Tecnica/NT_Mining-ore-preparation-and-ferroniobium-production-at-CBMM.pdf).
  Read relevant portions of pp. 129–132. Public PDF, no redistribution
  licence assumed. Cited facts and independent calculations only.
- **B** — Sousa, [Evolution of FeNb manufacturing](https://www.niobium.tech/-/media/niobiumtech/attachments-biblioteca-tecnica/nt_the-evolution-of-fenb-manufacturing-1.pdf).
  Read selected passages on PDF pp. 5 and 7–8. Public PDF, no redistribution
  licence assumed. Cited facts only.
- [USGS commodity survey](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026_ver.1.2.pdf#page=139)
  — unread commercial context pointer. No content reused or licence relied on.
- [Ullmann, Niobium and Niobium Compounds](https://doi.org/10.1002/14356007.a17_251.pub2)
  — unread licensed discovery pointer only. No content or values used.
