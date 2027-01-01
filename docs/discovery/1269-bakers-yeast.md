# Baker’s yeast from molasses

Discovery brief for #1269. Select **compressed baker’s yeast** because the
[bread brief](758-bread-production.md) assumes compressed yeast and this
product can leave the plant after mechanical dewatering and packing.

## Product at the gate

The functional unit is **1 t (1,000 kg) net packed compressed yeast**.
Use COFALEC’s product definitions (C, PDF p. 6). ASSUMED for accounting,
all product dry matter counts as dry yeast biomass. Finishing additives
and losses are neglected in these calculated equivalents.

| Form | Dry matter by mass (C) | kg product carrying the same solids, calculated |
| --- | ---: | ---: |
| Fresh liquid cream | 18% | 300 / 0.18 = 1,666.67 |
| Compressed blocks | 30% | 1,000 × 0.30 = 300 kg solids in 1,000 |
| Dried | 95% | 300 / 0.95 = 315.79 |

Product water is *calculated* as 1,000 − 300 = 700 kg. The bread brief’s
ingredient table uses 31% solids. Per kg of that ingredient, use
31 / 30 = 1.0333 kg of these blocks and subtract 1.0333 − 1 = 0.0333 kg
of added water (*calculated*, equal solids only). Leavening activity
equivalence remains OPEN.

## Industrial evidence and boundary

Blanco et al. (B, PDF p. 1 and Results discussion of industrial runs)
report industrial fed-batch production of *Saccharomyces cerevisiae*.
EPA (E, p. 9.13.4-1) reports US production of 223,500 t in 1989 across
product forms and groups cream with compressed yeast. This supports
historical industrial deployment. Current capacity for blocks alone is OPEN.

Use the following gate-to-gate boundary (E, pp. 9.13.4-1–4, and B).
Purchase beet molasses from [sugar manufacture (#1160)](1160-sugar.md), ammonia, phosphoric acid,
other nutrients, water, finishing and packing materials, electricity and
steam. Beet alone is an ASSUMED supply choice. Take air from the atmosphere.

- Include dilution, clarification and heat treatment of molasses, seed
  propagation and aerated fed-batch fermentation with cooling.
- Include centrifugal separation, washing (ASSUMED within scope), cream
  filtration, blending, extrusion and packing. Cream is internal and drying is outside.
- Vent spent air with CO₂, moisture and volatile organics including
  ethanol. Track clarification residue separately.
- COFALEC (C, PDF p. 5) shows liquid vinasse as a possible co-product
  separate from washing wastewater. ASSUMED for this boundary,
  only packed blocks are sold and the plant sends spent liquor, washes, filtrate
  and cleaning drains to wastewater treatment. Vinasse quantity and
  allocation of burdens between yeast and recovered vinasse remain OPEN.
- Exclude farming, sugar refining and allocation of upstream burdens to
  molasses, utility generation, downstream waste treatment, distribution
  and baking. Brewer’s and distiller’s yeast recovery are separate routes.

## Screening inventory per functional unit

B (PDF p. 1) gives **0.5 kg dry biomass per kg consumed glucose** at
maximized yield. Applying it across all stages with complete sugar use
and biomass recovery is ASSUMED. E (p. 9.13.4-1) gives 45–55% fermentable
sugar in molasses. Use 50% by wet mass (ASSUMED midpoint) and represent
mixed sugars as equal masses of glucose (ASSUMED). The following scenario
is calculated from these choices. Actual plant consumption remains OPEN.

| Stream | kg per functional unit or data gap |
| --- | --- |
| Fermentable sugar within feed | 300 / 0.5 = 600 |
| Purchased molasses | 600 / 0.50 = 1,200, including 1,200 − 600 = 600 of water and other material, split OPEN |
| Recovered yield | 300 / 1,200 = 0.25 kg dry biomass per kg wet molasses |
| Nitrogen and phosphorus | Ammonia and phosphoric acid (E, p. 9.13.4-1), both amounts OPEN |
| Air and oxygen uptake | Both OPEN |
| Packed contents | 300 dry biomass + 700 water = 1,000 |
| Off-gas | Trade fermentation only (E, Table 9.13.4-1, rating E) gives 2.5 kg VOC (as ethanol) per Mg yeast produced. EPA does not specify wet or dry basis. Stage factors cannot be summed. Ethanol accounts for about 80–90% of VOC (E, p. 9.13.4-4). Plant totals remain OPEN. |
| Water and wastes | Fresh intake, cooling makeup, residue mass, effluent volume and COD or BOD load OPEN |

### Sugar carbon check

ASSUMED mass fractions of carbon are 40% for glucose and 48% for dry
biomass. ASSUMED net ethanol and sugar-derived carbon lost to other
streams are zero for this check only. EPA reports ethanol emissions
(E, p. 9.13.4-4), so this simplification cannot serve as an emissions factor.

- *Calculated* sugar input is 600 × 0.40 = 240 kg C. Biomass retains
  300 × 0.48 = 144 kg C.
- Assign the remainder to CO₂ by construction. Using ASSUMED rounded
  molecular masses of 44 for CO₂ and 12 for C in kg/kmol gives
  (240 − 144) × 44 / 12 = 352 kg CO₂.
- *Calculated* residual is 240 − 144 − 352 × 12 / 44 − 0 = **0 kg C**.

For scale only, an ASSUMED wet block basis gives 2.5 kg VOC as ethanol
per functional unit from trade fermentation. Treating that equivalent as
ethanol (46 kg/kmol, rounded) gives 2.5 × 24 / 46 ≈ 1.30 kg C, about
1.4% of the 96 kg C assigned to CO₂ in the zero-ethanol check.

Product water also closes by construction. Non-sugar organic carbon,
cell losses and dissolved carbon need measurement before a whole-plant
balance can close. The sugar residual gives no estimate of COD.

Electricity for aeration, centrifuges and cooling is OPEN individually
and in total. Steam for heat treatment and cleaning is OPEN. Drying heat
is zero by boundary for blocks and OPEN for a separate dried route.

## Purchased yeast proxy and next step

In `lci/mappings.yaml`, `proxies.yeast-purchased.inputs` assumes 2.5 kg
beet molasses and 2 kWh per kg yeast without a common dry basis.
The calculated scenario gives 1,200 / 1,000 = 1.20 kg molasses/kg blocks,
1,200 / 1,666.67 ≈ 0.72 for cream and 1,200 / 315.79 ≈ 3.80 for dried
yeast before drying losses. None substantiates the proxy. Even interpreting
its ASSUMED yield as 0.4 kg dry biomass/kg sugar implies
2.5 × 0.50 × 0.4 = 0.50 kg solids per kg product (*calculated*).
The electricity assumption lacks support on any of these bases.

Before proposing an entry, obtain a matched plant reporting period with
molasses assay, recovered solids, nutrient purchases, vent measurements,
utility meters and wastewater flow and COD. Reconcile carbon and water,
then propose separate proxy bases by product form and check distillery
users independently. Leave the mapping unchanged.

Hazards, calculation maturity and review are each **not assessed**.

## Open questions

- How much electricity, steam and water does each operation use?
- How much nitrogen and phosphorus are supplied, how much air is fed
  and how much oxygen is consumed?
- What are the wastewater flow and COD or BOD load?
- How much vinasse is recovered and how should burdens be allocated?
- What is current production capacity for compressed blocks alone?
- Do equal solids give equivalent leavening in the bread recipe?

## Source register

- **C** — [COFALEC, yeast carbon footprint](https://cofalec.com/wp-content/uploads/2022/03/20120327155707_Yeast_Carbon_Footprint_COFALEC_28english-version29.pdf#page=6),
  PDF p. 5, vinasse and washing wastewater, and p. 6, product solids.
  Industry publication, no open licence assumed.
- **E** — [US EPA, AP-42, Yeast Production](https://www.epa.gov/sites/default/files/2020-10/documents/c9s13-4.pdf),
  pp. 9.13.4-1–4, industry scale, inputs, operations and emissions,
  and p. 9.13.4-6, Table 9.13.4-1 and notes, stage VOC factors and rating.
  US federal work, public domain in the US for agency-authored material.
- **B** — [Blanco et al., industrial baker’s yeast study](https://uvadoc.uva.es/bitstream/handle/10324/55563/Improving-inductrial-full-scale-production-of-bakers-yeast.pdf?isAllowed=y&sequence=1),
  PDF p. 1 and industrial trials, yield convention and deployment.
  Repository copy, no open licence assumed. Only factual information used.
- **Library** — [Bread](758-bread-production.md), ingredient table, and
  `lci/mappings.yaml`, proxy inputs, CC BY 4.0 library data for comparison.
