# Drilling fluids: water-based bentonite-barite mud

[Issue #1327](https://github.com/ChemE-as-Code/process-library/issues/1327) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) · priority P3

**Proposed brief, unreviewed.** No process ID is reserved. Calculation maturity and review: not assessed.
Sources were read on 2026-12-31.

**Recommendation: model a freshwater, non-dispersed mud of 1.44 t/m³, mixed in batches at a liquid mud plant.** It is
made of water, bentonite, barite and two acrylic polymers. The step is physical mixing, with no reaction.

**One cubic metre takes about 544 kg of barite, 37 kg of bentonite, 2.1 kg of polymer and 855 kg of water**
(*calculated* from a recipe published by the US Environmental Protection Agency, EPA [1, Table VII-4]). The recipe adds up
to 1,438 kg/m³, and EPA reports a measured specific gravity of 1.44 for the same mud [1, Table VII-5].

**The main gaps are mixing electricity, mixing time, plant losses and the exact polymers.** Barite and bentonite carry
almost all the purchased mass, and the library already has open estimates for both.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated*
marks our arithmetic, and **OPEN** marks what we could not source. Tonnes are metric. One barrel (bbl) is 0.158987 m³, and
1 lb/bbl is 2.853 kg/m³.

## Product and grade

| Item | Reference case | Basis |
| --- | --- | --- |
| Product | Ready-mixed freshwater mud, non-dispersed type | Generic mud 4 in [1, Tables V-1 and VII-4] |
| Use | Oil and gas drilling. The polymers hold viscosity and limit fluid loss, and the low content of dispersed clay helps drilling speed | [1, Table V-1] |
| Density | 1.44 t/m³ | Measured [1, Table VII-5] |
| pH | 8.6 | Measured [1, Table VII-5] |
| Barite | API 13A drilling grade, 4.2 g/mL minimum | The standard's addendum lists 4.1 and 4.2 g/mL grades [2, Table 2]. The choice of 4.2 is **ASSUMED** |
| Bentonite | API 13A drilling grade | **ASSUMED**. The limits are **OPEN**: the full standard was not read |
| Viscosity, gel strength, fluid loss | **OPEN** | Not found for this recipe |

**Functional unit: 1 m³ of mixed mud at 1.44 t/m³, at the plant loading point (ASSUMED).** Volume suits the use, because
a well must be filled. Compare muds only at equal density and similar flow and fluid-loss properties.

**The recipe is a test formulation, not a plant record.** EPA had eight generic muds prepared to represent the
water-based muds then in use offshore. The data are from the 1980s and early 1990s. We found no batch sheet from a mud
plant.

## Route screen

| Product or route | Evidence of commercial use | Decision |
| --- | --- | --- |
| **Water-based mud mixed at a liquid mud plant** | Kermit, Texas lists three 500 bbl water-base mixing tanks, about 80 m³ each, and one 300 bbl mixing pit [3, p. 1]. Annual output is **OPEN** | **Selected** |
| Water-based mud mixed at the rig | EPA's drilling flowsheet includes a mud-mixing hopper and a mud tank [1, Fig. IV-1] | Same recipe, different site. Energy would come from the rig, often diesel (**ASSUMED**) |
| Potassium chloride and polymer mud | One of the eight generic muds: barite, KCl, xanthan-type polymer, cellulose polymer and starch in seawater [1, Table VII-4] | First variant to add |
| Lignosulfonate muds | Three of the eight generic muds. All use chrome lignosulfonate [1, Table VII-4] | Not selected, because of the chromium |
| Dry one-sack blend | Commercial scale **OPEN**: no source was found | Not selected |
| Oil-based mud | About 15% of wells deeper than 10,000 ft, by a 1991 industry estimate [1, p. VII-4]. Kermit has six 500 bbl mixing tanks for it [3, p. 1] | Variant only. It needs base oil, brine and emulsifiers |
| Synthetic-based mud | Kermit says it supports this type [3, p. 1]. Scale **OPEN** | Variant only |

The Kermit plant shows that water-based mud is mixed at commercial scale. **It does not show that the plant sells this
exact recipe.**

## Gate-to-gate boundary

| Group | Items |
| --- | --- |
| **Purchased** | Ground barite, milled bentonite, two acrylic polymers, fresh water, electricity, sacks and pallets |
| **Inside** | Unloading, silos and dust filters, bentonite hydration, powder addition through a hopper, stirred mixing tanks, density and viscosity checks, storage, loading, tank washing |
| **Product** | Mixed mud. There is no co-product |
| **Waste of the plant** | Wash water, settled solids, off-specification mud, filter dust that is not returned, empty sacks. Amounts are **OPEN** |
| **Outside, upstream** | Mining, beneficiation and grinding of barite and bentonite, and polymer manufacture |
| **Outside, downstream** | Transport to the well, drilling, solids control, drill cuttings, spent mud, reconditioning of returned mud |

**Spent mud and cuttings belong to the drilling step, not to the mud plant.** They still matter for a full life cycle:

- For a 10,000 ft Gulf of Mexico well, the source lists 12,417 bbl of mud generated and 5,349 bbl discharged
  [1, Table VII-1]. That is about 1,970 m³ and 850 m³ (*calculated*).
- The same well discharged 1,430 bbl of cuttings, or about 230 m³ (*calculated*). Generated mud in this source also
  includes drilled solids and mud lost to the rock [1, pp. VII-3 to VII-4], so it is **not** the volume a plant sells.
- US federal rules exclude drilling fluids and other wastes from oil and gas exploration from the hazardous waste list
  [4]. State rules and disposal routes are **OPEN**.

**Reconditioned mud needs its own rule.** EPA notes that mud can be reused from one well to the next [1, p. IV-8], and
Halliburton describes plants that recover and blend returned fluids [5]. The reference case uses new materials only
(**ASSUMED**).

## Process chain

1. **Store the powders.** Barite arrives in bulk and goes to silos with a dust collector, as at Kermit [3, p. 1].
2. **Hydrate the bentonite** in fresh water before adding salts or other solids (**ASSUMED** order). Time and any soda ash
   or caustic soda dose are **OPEN**. The selected recipe lists neither chemical.
3. **Add the polymers slowly** through the hopper to avoid lumps (**ASSUMED**).
4. **Add barite** until the density is reached.
5. **Circulate, test, store and load.** Storage tanks need stirring so that the barite does not settle (**ASSUMED**).

## Screening balance

**Basis: 1 m³ of mud, before plant losses.** The recipe amounts in lb/bbl are single facts from [1, Table VII-4], checked
on the page image. Each is multiplied by 2.853.

| Material | Recipe, lb/bbl | kg/m³ (*calculated*) | Share of mass |
| --- | ---: | ---: | ---: |
| Water | 299.6 | 854.8 | 59.4% |
| Barite | 190.7 | 544.1 | 37.8% |
| Bentonite | 13.0 | 37.1 | 2.6% |
| Acrylic polymer for suspension | 0.5 | 1.4 | 0.1% |
| Acrylic polymer for fluid loss | 0.25 | 0.7 | 0.05% |
| **Total** | **504.05** | **1,438.1** | **100%** |

**Mass closes by construction**, since everything charged leaves as mud. Two checks test the recipe itself:

- **Density:** 1,438 kg/m³ against the measured specific gravity of 1.44. They agree within 0.2%.
- **Volume:** the ingredients fill 1.002 m³. Water takes 0.8565, barite 0.1295, bentonite 0.0143 and polymer 0.0016 m³.
  This uses 4,200 kg/m³ for barite and **ASSUMED** densities of 998 for water, 2,600 for bentonite and 1,300 for polymer.

EPA's table also gives a drying loss of 659.6% for this mud, which is impossible. It may be a misprint for 59.6%, which
would match our 59.4% water. We do not count it as evidence.

**Losses are OPEN.** If 1% of all charged material were lost (**ASSUMED**, for illustration), each feed would rise by the
factor 1/0.99, and barite would reach 549.6 kg/m³.

### Barite sets the density

The table keeps the ratio of water, bentonite and polymer fixed and changes only the barite (*calculated*, with the
densities above). It shows mass and volume only.
The reference row repeats the recipe; the formula itself gives 547 and 852 kg, because the recipe fills 1.002 m³. **A real mud would need its clay and polymer adjusted too.**

| Mud density, t/m³ | Barite, kg/m³ | Water, kg/m³ |
| ---: | ---: | ---: |
| 1.10 | 100 | 957 |
| 1.20 | 232 | 926 |
| 1.44 (reference) | 544 | 855 |
| 1.70 | 893 | 771 |
| 2.00 | 1,290 | 679 |

The process should therefore take density as an input. Changing to 4.1 g/mL barite adds less than 1% to the barite mass
at every density in the table.

### One batch at plant scale

A 500 bbl tank holds 79.5 m³. One full batch needs about 43 t of barite, 2.9 t of bentonite, 170 kg of polymer and 68 t of
water (*calculated*). Kermit lists 3,900 tons of bulk barite storage [3, p. 1]. Read as short tons (**ASSUMED**), that is
3,540 t, or enough for about 6,500 m³ of this mud. It is a storage figure, not an annual capacity.

## Energy and water

- **Mixing electricity: OPEN.** We found no measured value per cubic metre, and no mixing time to combine with a motor size.
- **Pumping gives a sense of scale only.** One pass of the tank through a hopper at 3 bar and 60% pump efficiency (both
  **ASSUMED**) takes 0.14 kWh/m³ (*calculated*). The number of passes and the power for stirring are **OPEN**.
- **Barite grinding is likely larger.** At the library's **ASSUMED** 0.12 kWh/kg, the barite in 1 m³ carries 65 kWh of
  electricity (*calculated*). The [barite brief](769-barite.md) suggests this value may be about twice too high.
- **Heat:** none in the recipe. Winter heating of water or tanks is **OPEN**.
- **Water:** 855 kg/m³ goes into the product. Wash water is **OPEN**.

**Screening footprint of the two minerals.** The values in [open coverage](../open-coverage.md) are 0.053 kg CO₂e/kg for
barite and 0.27 for bentonite. They give about 29 and 10 kg CO₂e per m³ of mud (*calculated*). Polymer, electricity,
transport and disposal are missing, so this is not a product footprint. Bentonite is 6% of the mineral mass but about a
quarter of this sum, so its drying heat matters.

## Overlap with the library

| Entry or brief | Relation | Rule |
| --- | --- | --- |
| [Barite, #769](769-barite.md) | Supplies the ground drilling grade | **Do not repeat** ore, jigging, grinding or tailings here |
| Open activity `barite-mined-ground` | Available feed, screening quality | Use it until #769 yields a dataset |
| Open activity `bentonite-mined-dried-milled` | Available feed, screening quality | Use it. The [industrial clay brief](780-industrial-clay.md) finds its drying heat high |
| [Polyacrylamide, #1146](1146-polyacrylamide.md) | Possible proxy for the two acrylic polymers | The match is **ASSUMED**. No open polyacrylamide activity was found in `lci/open/` |
| `polyacrylic-acid-1` | Another possible acrylic feed | Use only if the polymer is confirmed |
| [Xanthan gum, #713](713-xanthan-gum.md), [CMC, #719](719-carboxymethylcellulose.md), [welan gum, #718](718-welan-gum.md) | Viscosity and fluid-loss additives of other muds | Purchased feeds of variants. Open activities exist for xanthan gum and CMC |
| `potassium-chloride-1` | Salt for the potassium chloride variant | Purchased feed |

No existing process or brief covers the mixing of a drilling fluid. Only the mixing step would be new.

## Recommendation

**Keep priority P3.** Demand for the minerals is large. US companies sold about 2.3 Mt of ground barite in 2025, and
typically more than 90% of US barite goes into drilling fluids [6]. Yet the plant itself is a simple mixing step, and most of
the known burden sits in feeds that other entries cover. Improving the barite and bentonite data would help more than a
new process folder.

**Deployment evidence:** confirmed for mixing water-based mud at a commercial plant [3]. Unverified for this recipe.

**Before a process folder is opened, source these:**

1. **Mixing electricity and time per batch**, from a plant, a permit or an equipment test.
2. **A recent commercial recipe** with density, flow and fluid-loss data, to replace or confirm the generic mud.
3. **The two polymers**: chemical identity, solids content and an open supply dataset.
4. **Losses and waste** at a mud plant: wash water, settled solids, dust and off-specification mud.
5. **Annual output** of a named plant and its share of water-based mud.
6. **API 13A limits** for bentonite and barite, checked by someone with access to the full standard.
7. **A rule for returned mud**, including who carries the burden of reconditioning.

If items 1 to 3 stay open, a formulated open activity in `lci/open/` would fit better than a process folder. That would be
a separate change.

## Source register

Facts are restated in our own words. No table, figure or passage is reproduced.

| No. | Source | Read | Reuse and limits |
| --- | --- | --- | --- |
| 1 | US EPA (1993), [Development Document, Offshore Subcategory of Oil and Gas Extraction](https://www.epa.gov/sites/default/files/2015-06/documents/o_g_offshore_dd_1993.pdf) | pp. IV-5 to IV-8, V-3, VII-2 to VII-7, VII-13 and VII-14. Tables V-1, VII-1, VII-4 and VII-5 checked on page images | US Government work. Offshore, and dated. Generic muds are laboratory preparations |
| 2 | American Petroleum Institute (2022), [Specification 13A, 19th edition, Addendum 2](https://www.api.org/-/media/Files/Certification/Monogram-APIQR/0_API-Monogram-APIQR/Advisories-Updates/Addenda-Errata/API_Specification_13A_19th_Edition_Addendum_2_20220629.pdf) | §7.1.1 and the density row of Table 2 | Copyright API. Single facts only. The full standard was not read |
| 3 | AES Drilling Fluids (2024), [Kermit facility profile](https://www.aesfluids.com/wp-content/uploads/2025/07/KER-Facility-Profile-v1_05-FOR-EMAIL.pdf) | Both pages | Copyright of the company. Single facts only. Company statement, not a permit |
| 4 | [40 CFR 261.4(b)(5)](https://www.law.cornell.edu/cfr/text/40/261.4) | Paragraph (b)(5) | US Government work |
| 5 | Signorelli, Kapila and Mackay (April 2022), [Streamlining liquid mud plants, World Oil](https://www.worldoil.com/magazine/2022/april-2022/special-focus-offshore-technology/streamlining-liquid-mud-plants-sustainability-from-the-ground-up/) | Whole article | Copyright of the publisher. Facts only. Written by the operator's staff |
| 6 | US Geological Survey (2026), [Mineral Commodity Summaries, Barite](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-barite.pdf) | First page | US Government work. The 2025 value is an estimate |

**Not reached, no value used:**

- *Drilling Fluids*, Kirk-Othmer Encyclopedia ([collection DOI](https://doi.org/10.1002/0471238961)). Only the title was
  used. Edition, chapter DOI and sections are **OPEN**.
- Western Australian works approvals and licences for liquid mud plants (for example W6302/2019/1 and L9387). The
  regulator's server refused access (403). These may hold tank lists and throughput, so they are the best lead for items 4
  and 5.
- A Texas air permit notice for a mud mixing plant (number 176283). The page returned 404.
