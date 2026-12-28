# Primary tin production and secondary refining

Discovery brief for issue #801. No process ID is reserved. Maturity and review are **not assessed**.

## Routes and boundary

USGS [U, Salient Statistics, estimated 2025 column] reports US refined imports of
32,000 t Sn and secondary production from old and new scrap of 9,000 and
8,000 t Sn respectively. These establish distinct commercial supply streams.
They give no plant yield.

**Primary basis** — one tonne of cast ingot at 99.98 wt% Sn, ASSUMED to retain
the minimum cathode assay in [E, p. 58]. Start with purchased dry cassiterite
concentrate suitable for direct reduction. Exclude mining, beneficiation and
pretreatment. Reduce with coal in a reverberatory furnace, then reduce rich
slag more strongly with lime and coal. Return Fe–Sn hardhead to the first
bath [E, pp. 56–57; F, §2]. Cast crude anodes, electrorefine in heated sodium
sulfide solution, remelt cathodes and cast ingots [E, pp. 57–58]. Include
gas cleaning and electrolyte management. Stop at exported residues. This is
a historical industrial route assembled from engineering literature. Current
capacity of this exact combination is unverified.

**Secondary variant** — Aurubis documents commercial operation at Beerse
with Berango supplying intermediate material [A, pp. 1–3]. Draw a separate
gate at recovered Pb–Sn solder alloy and suitable scrap. Exclude upstream
copper smelting. Vacuum distillation separates lead and lead–antimony alloy
from tin sold as ingot above 99.95 wt% Sn [A, pp. 1–2]. Leave this variant
unquantified until lot assays, metal splits and vacuum utilities are available.
Record gross scrap and contained Sn separately. Do not apply concentrate
recovery or primary fuel factors to scrap.

## Primary campaign balance

All quantities below are kg per tonne of ingot. Use a campaign with unchanged
recycle stocks. The following is an elemental Sn check, with gross charges
shown where possible.

- Use 70 wt% Sn feed and about 90% first-pass Sn yield [E, p. 57].
  Applying the latter to the circulating charge is ASSUMED.
- Take 2.5% of anode Sn to slime [E, p. 58]. ASSUMED no net change in
  dissolved Sn and no casting loss.
- ASSUMED sensitivity case with 200 kg discard slag at 1.5 wt% Sn
  (midpoint of 1–2% in [F, §2]) and 50 kg fresh lime. Both gross masses
  are trial inputs pending gangue and basicity data. The lime quantity in
  [E, p. 57] lacks a clear denominator.
- ASSUMED all collected dust and condensed fume return internally and
  negligible stack Sn for calculation. Gross circulation is unknown.
  No deliberate sulfide fuming is included.

| Stream or check | Calculation | kg Sn |
|---|---|---:|
| Ingot | 1000 × 0.9998 | 999.800 |
| Crude anode requirement | 999.8 / 0.975 | 1025.436 |
| Exported slime | 1025.436 − 999.800 | 25.636 |
| Discard slag | 200 × 0.015 | 3.000 |
| Fresh concentrate | 1025.436 + 3.000 | 1028.436 |
| First bath including hardhead, net of dust returns | 1025.436 / 0.90 | 1139.373 |
| Rich slag to retreatment | 1139.373 − 1025.436 | 113.937 |
| Hardhead returned | 113.937 − 3.000 | 110.937 |

Dry concentrate is 1028.436 / 0.70 = **1469.19 kg**. Fresh Sn recovery is
999.8 / 1028.436 = **97.22%**. External residual is
1028.436 − 999.800 − 25.636 − 3.000 = **0.000 kg Sn** by construction.
Each kg of net Sn purged with dust would require another 1 / 0.70 kg
of concentrate at fixed other losses. Gross mass closure needs Fe, ash,
gas, water and residue assays. Check measured hardhead returns and stock
changes before interpreting first-pass yield as plant performance.

## Energy and carbon

Apply [E, p. 57] combined ore and slag furnace figures to contained crude
Sn (ASSUMED denominator). Multiplying 1.025436 t by 220 kg reduction coal/t
and 8–9 GJ firing fuel/t gives **225.6 kg coal and 8.20–9.23 GJ fuel**.
Do not add another slag furnace duty. At ASSUMED 90% elemental carbon
and complete eventual oxidation, reductant alone gives
225.6 × 0.90 × 44/12 ≈ **744 kg CO₂** using rounded molecular masses.
Reconcile retained carbon and CO before adding separate firing emissions.

At the reported 95% current efficiency use about 180 kWh/t Sn for electrolysis
and 35–65 kWh/t melt for electric casting [E, p. 58]. Thus
0.9998 × 180 + (35 to 65) ≈ **215–245 kWh**. Steam maintains the bath at
90 °C [E, p. 57]. Steam rate, anode casting heat and auxiliary power remain
open. Liquation heat belongs to the alternative thermal route.

## Allocation and library interfaces

Assign primary burdens to ingot with no residue credits pending sale and
recovery evidence. For secondary production, ASSUMED scrap cut-off at
discard, include collection and preparation upstream of the refinery gate,
meter separable duties and test mass versus revenue allocation of shared
duties among saleable metals.

The global kilogram activity `tin` in `lci/open/consumables-w7.yaml` mixes
primary and secondary supply. A Tier 1/2 replacement needs separate routes,
upstream feed burdens and documented mix weights before supplying bronze
and solder. Avoid adding smelting twice. Compare electrical accounting with
`copper-sx-ew-1` and furnace carbon accounting with `iron-steel-1`.
Hardhead stays internal. Consider `sulfuric-acid-1` only for a sulfur-bearing
variant with verified SO₂ flow, concentration, cleaning and compatible
conversion boundary. Credit no acid here.

## Hazards and open checks

Screen for molten metal contact with moisture, furnace CO, metal-bearing
fumes, sulfide bath acidification and lead exposure on the scrap line.
Specify enclosed extraction, dust capture, segregated liquors and residue
characterisation. Check volatile impurity buildup before accepting full
dust return. Sulfide fuming would add SO₂ and metal capture duties [F, §2].
Obtain paired plant feed and product assays, slag weights, slime destinations,
stack measurements and utility meters before sizing or claiming grade.

## Source register

| Key and locator | Licence and use |
|---|---|
| U — [USGS, Mineral Commodity Summaries, Tin](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-tin.pdf), first page | US federal public domain, supply statistics |
| E — [UNIDO archive, Study on Energy Aspects of Selected Industrial Sectors](https://downloads.unido.org/ot/48/10/4810607/10001-15000_14015.pdf#page=68), §2.3.4, printed pp. 56–58 | Copyright retained, no open licence assumed, engineering facts only |
| F — [Fosu et al., Insight into the Extractive Metallurgy of Tin from Cassiterite](https://pmc.ncbi.nlm.nih.gov/articles/PMC11243683/), §2 | CC BY 4.0, slag and recycle facts |
| A — [Aurubis, Life Cycle Assessment of Aurubis Tin](https://www.aurubis.com/dam/jcr:f736b931-bf29-4a6b-a5ca-85c38f278ce0/Aurubis_LCA%20Report%20Tin%202023.pdf), pp. 1–3 | Corporate copyright, no open licence assumed, product and process facts only |
