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

**Primary alternatives** — Minsur uses Ausmelt top-submerged-lance (TSL)
smelting at Pisco, Peru [T]. Electric arc
reduction uses about 1,000–1,300 kWh/t Sn plus electrode carbon [E, p. 57].
For suitable crude tin, thermal refining by liquation and poling removes
iron and other impurities. Liquation requires 7–18 GJ of fuel per tonne
of tin [E, p. 57]. The LME minimum for refined tin conforming to
BS EN 610:1996 is 99.85 wt% Sn [L]. This is a contract specification,
not a guaranteed assay from thermal refining. High Ag, Bi, Pb or Sb favours electrorefining,
which gives at least 99.98 wt% Sn in the sulfide process [E, pp. 57–58].

Keep the historical reverberatory and sulfide electrorefining base case
because [E] quantifies both furnace stages together, slime losses and
cell power at the target grade. Pisco’s annual balance does not establish
TSL fuel, oxygen or recycle requirements for this feed.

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

- Use the 1984 literature condition of 70 wt% Sn feed and about 90% first-pass Sn yield [E, p. 57].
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

### Gross slag check and sensitivity

At 10–25 wt% Sn [F, §2], 113.937 kg Sn requires **456–1,139 kg rich slag**.
Yet if all feed Sn enters as SnO₂, only
1469.19 − 1028.436 × 150.71/118.71 ≈ 164 kg of other material is available.
Count all of it in the first slag, plus 113.937 × 134.71/118.71 ≈ 129 kg
SnO. For illustration, ASSUME 10 kg first-stage coal ash and 10–60 kg
recycled hardhead Fe oxidised to FeO (× 71.85/55.85). This gives roughly
**315–380 kg rich slag at 30–36 wt% Sn** before second-stage lime addition.
Thus the 90% first-pass yield on circulating Sn and 70% Sn feed cannot
reproduce the cited assay under these assumptions. Even 25% Sn needs
about 76 kg more slag at the upper mass estimate. Verify first-pass yield,
iron circulation and additional fluxes before using this balance for sizing.

For discard slag, recycled Fe returns in hardhead. The ASSUMED 200 kg
allows about 135 kg retained gangue, 12 kg total ash, 50 kg lime and
3.4 kg SnO. This requires roughly 29 kg of the original 164 kg to leave
the slag phase during retreatment (e.g. oxygen to gas and metals to crude
via hardhead). Full gangue retention would raise the estimate to about
229 kg. Test 180–250 kg to allow for varying retention and lime dose.
For discard mass M and Sn mass fraction x, fresh Sn is 1025.436 + M × x.
Divide by 0.70 for dry feed and divide 999.8 by fresh Sn for recovery.

| ASSUMED discard (kg) | Sn (wt%) [F, §2] | Dry concentrate (kg) | Fresh Sn recovery |
|---:|---:|---:|---:|
| 180 | 1 | 1467.48 | 97.33% |
| 180 | 2 | 1470.05 | 97.16% |
| 250 | 1 | 1468.48 | 97.26% |
| 250 | 2 | 1472.05 | 97.03% |

### Lower-grade sensitivity

At **39 wt% Sn**, keep the anode requirement, ash, lime and 1.5% discard
assay fixed. ASSUME the same fraction of gangue remains in discard as in
the rounded base case (135/164). Solve together for fresh Sn S, non-SnO₂
feed material G (gangue proxy) and discard slag M, all in kg per tonne of ingot.

- S = 1025.436 + 0.015 × M
- G = S / 0.39 − S × 150.71/118.71
- M = G × 135/164 + 12 + 50 + 0.015 × M × 134.71/118.71

Dry concentrate rises from **1.47 to 2.68 t**, gangue from about 164 to
1,351 kg and discard slag from 200 to 1,194 kg. Slag loss rises from
3.0 to **17.9 kg Sn**, reducing recovery to 95.83%. Actual flux demand
and gangue retention depend on mineralogy. This case isolates feed grade
and does not model Pisco’s furnace.

### Pisco plant check

Minsur reports 97.28% recovery in 2025 [P, §3.2, Table 11]. Using the
published concentrate assay and treating refined tonnage as Sn gives
87,527 t × 0.3873 = **33,899 t contained Sn** (rounded). The simple ratio
32,981 / 33,899 ≈ **97.29%** is close to both the reported recovery and
the historical case’s 97.22%. Yet 87,527 / 32,981 ≈ **2.65 t concentrate
per tonne of refined tin**, versus 1.47 t per tonne of ingot at 70% feed.

Pisco’s waste slag contained **0.55% Sn**, below the 1–2% discard range
in [F, §2]. The 1,091 t of slag fed to the rotary furnace at 19.77% Sn
[P] carried about 216 t Sn into retreatment. This intermediate stream
cannot supply the waste slag tonnage needed to calculate final Sn loss.

## Energy and carbon

UNIDO reports 3.5 to about 20 GJ/t Sn for reverberatory furnaces depending
on size, fuel and heat recovery [E, p. 56]. For 70 wt% Sn feed, [E, p. 57] gives 220 kg reduction
coal and a typical 8–9 GJ firing fuel **per tonne of total Sn produced**
across ore and slag smelting. Taking total smelter output as contained
crude Sn, multiply both by 1.025436 t to obtain **225.6 kg coal and
8.20–9.23 GJ fuel** per tonne of ingot.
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
For the historical route, verify product assay, discard mass, slime destinations,
stack measurements and utility meters before sizing or claiming grade.

## Source register

| Key and locator | Licence and use |
|---|---|
| U — [USGS, Mineral Commodity Summaries, Tin](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-tin.pdf), first page | US federal public domain, supply statistics |
| E — [UNIDO archive, July 1984, Study on Energy Aspects of Selected Industrial Sectors](https://downloads.unido.org/ot/48/10/4810607/10001-15000_14015.pdf#page=68), §2.3.4, printed pp. 56–58 | Copyright retained, no open licence assumed, engineering facts only |
| F — [Fosu et al., Insight into the Extractive Metallurgy of Tin from Cassiterite](https://pmc.ncbi.nlm.nih.gov/articles/PMC11243683/), §2 | CC BY 4.0, slag and recycle facts |
| A — [Aurubis, Life Cycle Assessment of Aurubis Tin](https://www.aurubis.com/dam/jcr:f736b931-bf29-4a6b-a5ca-85c38f278ce0/Aurubis_LCA%20Report%20Tin%202023.pdf), pp. 1–3 | Corporate copyright, no open licence assumed, product and process facts only |
| T — [Metso, Ausmelt TSL furnaces around the world](https://www.metso.com/globalassets/qbank/brochure-ausmelt-process-5326-10-26-en.pdf#page=6), p. 6 | Corporate copyright, furnace identification only |
| P — [Minsur, 2025 operational performance](https://stportalwebminsurprd.blob.core.windows.net/documentos/FileIngles_29935f54-df9f-44f0-80f6-fa0b98802622#page=32), §3.2, Table 11, Pisco | Corporate copyright, annual tonnages, assays and recovery only |
| L — [LME, Special Contract Rules for Tin](https://www.lme.com/-/media/files/physical-services/warehousing/physical-markets-reform-2026/may-july-2026/appendix-6-lme-rulebook-part-6--redline.pdf#page=28), [tin futures specifications](https://www.lme.com/Metals/Non-ferrous/LME-Tin/Contract-specifications), BS EN 610:1996 | LME copyright, minimum purity only |
