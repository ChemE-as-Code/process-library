# Gallium recovery and refining

[Issue #789](https://github.com/ChemE-as-Code/process-library/issues/789) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · **P2**.
Discovery brief only. No process ID reserved. Maturity and review are unassessed.

USGS reports commercial primary recovery principally from bauxite processing
and separate high-purity production from purchased metal and scrap (1).
The proposed handoff is **4N gallium**. A refinery selling this grade stops
after A. Only metal sent for further purification enters B.

## A. Primary by-product recovery from Bayer liquor

**Basis** — 1 kg of contained Ga leaving in crude 4N metal (99.99% Ga by
mass, the primary production convention in 2). **Calculated** at the grade
limit, this is 1 / 0.9999 = 1.00010 kg of product.

Industrial ion exchange is documented in China (2). For screening, divert
spent liquor to a chelating resin column and return depleted liquor to the
Bayer circuit. Wash the loaded resin, strip Ga with acid, precipitate the
hydroxide, redissolve in caustic, remove impurities and electrowin metal
from the concentrated solution (3). The acid route is a patent example.
Its commercial scale and ability to meet 4N are **OPEN**.

### Screening balance

The patent gives 100–300 ppm Ga in circulating liquor (3). **ASSUMED**
ppm means mg elemental Ga per kg of wet liquor. Use the midpoint, 200 mg/kg
or 0.000200 kg/kg, without a volume conversion. **ASSUMED** the 46.5%
average reported for ion exchange (2) applies to one pass through the
column. Let y be the fraction of captured Ga reaching 4N metal after internal
recycles, including losses in purification and electrowinning (**OPEN**).

| Stream per kg of contained Ga sold | *Calculated* quantity |
| --- | ---: |
| Wet liquor diverted | 1 / (0.000200 × 0.465 × y) = 10,753 / y kg |
| Ga entering with liquor | 1 / (0.465 × y) = 2.15054 / y kg |
| Ga returned with depleted liquor | (1 − 0.465) / (0.465 × y) = 1.15054 / y kg |
| Ga captured | 1 / y kg |
| Ga in net bleed, spent resin and solids combined at steady state | (1 / y − 1) kg |
| Ga in metal | 1 kg |

*Calculated* minimum circulation at the midpoint is 10.75 t/kg Ga for
lossless downstream recovery. At 100 and 300 ppm the corresponding minima
are 21.51 and 7.17 t/kg. Returned Ga remains in the host circuit. The
bleed flow and its share of downstream losses require a purge assay and
a solids balance.

Akolkar (4) estimates about 100 kWh/kg Ga for production, including
5–10% for electrowinning (*Calculated* about 5–10 kWh/kg Ga).
Use this as a cross-check only. The utility boundary and grade need
reconciliation before assigning electricity to A.

## B. Refining 4N metal to 6N

**Basis** — 1 kg of 6N metal (99.9999% Ga by mass) at the refiner gate.
Hou, Pan and Tan (5) report 6N from 4N in Scheme I. Their seed-growth
experiment used about 3 kg of metal. Treat this as laboratory evidence.
Pickle the feed, melt it, cool under controlled conditions, seed the melt
and separate the crystals from impurity-rich liquid. Keep spent pickling
liquor separate from the primary recovery waste.

For net contained-Ga yield R after any remelting, *Calculated* fresh
4N feed at the grade limits is 0.999999 / (0.9999 × R) kg per kg of 6N.
R is **OPEN**. A single crystallised fraction cannot establish fresh feed
demand until the destination of rejected liquid is known.

## Library interfaces

- In `alumina-1` (`processes/alumina-1/DESIGN.md`), spent liquor cycles
  through evaporation and back to digestion. **ASSUMED** take-off before
  evaporation. Reconcile return water, caustic, dissolved aluminium and
  heat with the host before connecting the two models.
- **OPEN** under the [system model, section 2](../system-model.md).
  Which host operations can be subdivided, and how should remaining joint
  burdens be shared between alumina and Ga? Zinc residue recovery would
  require its own zinc/Ga assessment, yield and scale evidence. No allocation
  rule or credit is selected here.
- B purchases 4N metal or takes A's output once. Match the contained-Ga
  basis to the purchased mass and confirm individual impurity limits.

## Open points

- Obtain paired feed and return assays, resin lifetime, acid and caustic
  consumption, wash water, vanadium disposition and Ga losses by stage.
- Verify cell power, pumping and heat duties against a named installation.
  For B measure remelt heat, cooling demand, recycle yield and final assay
  over repeated batches.

## Source register

1. [USGS, Mineral Commodity Summaries 2026](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026.pdf#page=86),
   Gallium, domestic production and world resources. Public domain USGS
   reporting, used for commercial context.
2. [Evolution of the Anthropogenic Gallium Cycle in China (2022)](https://www.frontiersin.org/journals/energy-research/articles/10.3389/fenrg.2022.944617/full),
   §§2.1.2–2.1.3, industrial extraction, secondary recovery estimate and
   grade convention. CC BY, factual use.
3. [Sunresin, CN102534214B](https://patents.google.com/patent/CN102534214B/en),
   background and invention description, liquor concentration and resin
   sequence. Public patent disclosure, machine translation, facts only.
4. [Akolkar, MRS Bulletin (2026)](https://link.springer.com/article/10.1557/s43577-026-01115-w),
   electrowinning discussion, paragraph on net electrical consumption.
   Publisher article, factual estimates only, no redistribution assumed.
5. [Hou, Pan and Tan, Materials (2019)](https://www.mdpi.com/1996-1944/12/16/2549),
   abstract, experimental methods and crystal growth discussion around
   Fig. 3. CC BY 4.0, experimental facts only.
6. [Ullmann’s, Gallium and Gallium Compounds](https://doi.org/10.1002/14356007.a12_163),
   §5, pp. 336–338. Licensed bibliographic pointer only, no design data used.
