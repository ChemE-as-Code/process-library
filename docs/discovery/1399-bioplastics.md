# Bioplastics from maize starch by extrusion

[Issue #1399](https://github.com/ChemE-as-Code/process-library/issues/1399) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**P3 · Unreviewed discovery brief.** Discovery priority pending. No process ID reserved.
Calculation maturity and validation unassessed. Deployment of this formulation and route is **OPEN**.

## Product and evidence

Select **unblended thermoplastic starch (TPS) pellets** for sale in bulk to a plastics
compounder. Here “unblended” excludes a second polymer. The pellets contain glycerol
as plasticiser and retain moisture. The proposed accounting unit is one tonne of
accepted pellets as shipped, before packaging (**ASSUMED**). Report moisture alongside
tonnage so that added water cannot be mistaken for starch throughput.

Maximilian Lackner's [2015 Kirk-Othmer chapter](https://doi.org/10.1002/0471238961.koe00006)
([public record and abstract](https://ouci.dntb.gov.ua/en/works/4ELLrbO7/), pp. 1–41)
identifies TPS as one member of a family that also includes
[PLA](1144-polylactic-acid.md) and [PHAs](1356-polyhydroxyalkanoates.md).
Those routes have separate briefs. The chapter's detailed manufacturing sections
and any later revision remain **OPEN**. No design values come from the encyclopedia.

A [distributor's BIOPLAST TPS data sheet](https://www.sushengpolymer.com/media/pdf/5lcz3Y_BIOPLAST-TPS-.pdf)
describes granules sold for processing alone or with other polymers. This supports
a market for the intermediate. It does not establish that BIOTEC uses the maize
recipe below. Buyer limits for moisture, glycerol content, pellet dimensions and
melt flow at specified test conditions are **OPEN**.

## Route and plant boundary

Use the plain TPS preparation in the [2022 Polymers study,
section 2.2.1](https://doi.org/10.3390/polym14204360). Mix purchased native maize starch
with glycerol and water. Heat and shear the mixture in an extruder to disrupt the
starch granules and form a plasticised melt. Form strands, cool, cut and screen
the pellets, then hold accepted material for dispatch.

A vented twin-screw line with strand cutting is **ASSUMED** for scale-up.
[WO 2009/118665 A2, examples 1–2](https://patents.google.com/patent/WO2009118665A2/en)
describes corn starch extrusion, steam venting in some runs and a glycerol–water
variant. Its formulations include a processing aid. Use it for equipment precedent
only. Screening and the waste handling below are **ASSUMED**.

| Crossing | Treatment in the proposed balance |
|---|---|
| Purchased materials | Receive [native starch](725-native-starch-extraction.md) as powder, glycerol and make-up water. Count incoming starch moisture separately from added water. |
| Utilities | Import electricity for drives and barrel heating. Supply cooling water to the cooling circuit and return it warm. Count cleaning water separately. |
| Saleable output | Release accepted TPS pellets. No saleable co-product or avoided-product credit is identified. |
| Air and water | Account for water vapour at the vent and during cooling. Send any collected condensate and wash water containing starch and glycerol to wastewater treatment. Measure entrainment before assigning losses to water alone. |
| Solid waste | Collect feed dust, start-up purge, fines and rejected pellets for off-site management. Assume no rework credit pending evidence of acceptable quality after reheating. |

Exclude farming, milling, starch extraction, glycerol manufacture, utility generation,
external waste treatment and product conversion. Stop before the study's blending
with polycaprolactone or impregnation with thymol. No film forming, use or composting
enters this balance.

## Why yield remains open

The study reports a charge of 100 g native starch, 30 g glycerol and 50 g water,
and about 70 g of pellets. **Calculated** on a whole-charge interpretation, the
difference is about 110 g. Even subtracting all 50 g of added water leaves about
60 g unexplained by that water. The paper does not establish how much of the
charge the pellet collection represents. Assigning the gap to steam or scrap
would distort both the waste estimate and the purchased feed per tonne.

Before scaling, obtain a run with measured feed moisture, collected pellet mass
and composition, equipment hold-up, vent losses and rejects over the same interval.
Meter drive and heater electricity and cooling duty at that throughput. A producer
record tying those operations and a buyer specification to an operating site
would allow deployment and discovery priority to be reassessed.
