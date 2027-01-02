---
stage: design-brief/v1
issue: 1001
author: claude
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: absent
acceptance:
  brief:
    document: 1001-fluorescent-dyes-pigments.md
    issue: 1001
    author: claude
  sha256: 4a760ff569f99c372da59f215bac8e36ea18e4842a289963856063b0e25f5c4e
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product table sets 1,000 kg of milled pigment at the plant gate, packaging excluded.
          Size of one line adds 25 kg/h of flakes over 7,200 h/a, or 176 t/a.
      feeds:
        state: present
        evidence: Charge table gives 57% p-toluenesulfonamide, 15% melamine, 25% paraformaldehyde (95%
          assay assumed) and 3% dye, scaled to 1,225 kg per tonne.
      product_grade_state:
        state: present
        evidence: Product table defines a yellow dye in sulfonamide-melamine-formaldehyde resin as dry
          powder, mean size 5.3 µm and over 99% between 0.9 and 14 µm. The dye's structure is unidentified.
      route:
        state: present
        evidence: Routes and demonstrated scale selects continuous condensation in an extruder (175 °C,
          2.5 min, 30 kg/h feed) followed by air jet milling. Batch curing is a variant.
      boundary:
        state: present
        evidence: Boundary and process chain runs from dosing the purchased solids to collected milled
          pigment with vapour treatment. Monomer and dye production and ink making are outside.
      assumptions:
        state: present
        evidence: 'Labelled throughout: complete N-H reaction, all excess formaldehyde vented, 2% dust
          loss, inert dye, 95% paraformaldehyde.'
      comparison:
        state: present
        evidence: 'Reaction and mass loss applies the same yield method to a related patent resin: 86.3%
          gross or 87.1% active calculated against 87.4% reported.'
      target:
        state: absent
        evidence: Checked the whole brief. Open points lists eight data gaps and the closing priority
          note only ranks the topic, so no next output such as a BFD or stream table is named.
    consistency:
      confirmed: true
      evidence: Recomputed the N-H count (1.379 kmol), water (12.42 kg), excess formaldehyde (3.04 kg),
        flakes (83.28 kg), the 1,225 kg charge, the related resin check, all sensitivity totals, 176 t/a
        and the energy parts. All agree, and the 95% assay matches paraformaldehyde-1.
    sources:
      confirmed: false
      evidence: 'Confirmed in the text: [1] the 57/25/15/3 charge, 30 kg/h feed, 175 °C, 2.5 min, 25 kg/h
        air jet milling at 7 bar, 5.3 µm yellow pigment and the pink recipe; [2] the sulfonamide-melamine
        resin grade at 5 µm and 1.4 g/ml; [3] the Example 7 charge, 95% paraformaldehyde, 87.4% yield
        and the 17 to 50 mol% melamine range; [4] 8,000 t/a; [5] production since 1967 and €37 million
        sales; [6] the standard melamine type and a formaldehyde-free series; [8] the three feeds, 300
        days and 117 t/a of waste; [9] the 3 h cure at 160 °C and wet milling. Not read: [7] opens only
        the data service description, not the DayGlo records. [11], [12] and [13] are regulations whose
        site excludes automated reading. No mismatch found.'
    open:
    - 'Four sources could not be read, so their claims are unverified: [7] the DayGlo formaldehyde reports
      for 2024 and 2025 (the link opens only the data service description); and, because the site''s robots
      rule excludes them, [11] the workplace limits, [12] the effluent limits for thermosetting resins
      and [13] the amino resin air rule. Needed: the facility records for [7], and a readable copy of
      the three regulations. None of them sets the recipe, route or balance.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Measured flake yield, vapour composition and extruder venting belong to the balance and equipment
      phases.
    - Jet mill air use, heat of reaction and dust explosion data come with utilities, sizing and HAZOP.
    - Dye structure and supplier assay can follow, since the balance treats the dye as inert.
---
# Fluorescent dyes and pigments: yellow daylight fluorescent pigment

[Issue #1001](https://github.com/ChemE-as-Code/process-library/issues/1001) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** Calculation maturity is not assessed and no process ID is reserved.

**Recommendation: model a yellow daylight fluorescent pigment, made by continuous condensation in an extruder and then
jet milled.** The pigment is a fluorescent dye dissolved in a resin of p-toluenesulfonamide, melamine and formaldehyde,
ground to about 5 µm. One tonne takes about **1,225 kg of raw materials**. The other 225 kg leaves as water,
formaldehyde and dust.

**The recipe is sourced, but the yield is calculated.** The patent gives the charge, temperature, residence time and
throughput, but no product mass. We find the mass loss from the chemistry. The same method gives 86.3% on
gross charge, or 87.1% on active charge, for a related resin with a reported yield of 87.4% on an unstated basis.

**Two gaps matter most:** the compressed air used by the jet mill, and where the excess formaldehyde goes.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated*
marks our arithmetic, and **OPEN** marks what we could not source. Tonnes are metric. Patents are cited as column:line.

## Product

| Item | Reference case | Basis |
| --- | --- | --- |
| Chemical class | Solid solution of a fluorescent dye in a sulfonamide–melamine–formaldehyde resin | [1, 9:64–10:3] |
| Dye | "Yellow 43", 3% of the charge | [1, 10:1–2]. **Structure not stated**, see below |
| Mean particle size | 5.3 µm, standard deviation 4.0 µm | [1, 10:25–32] |
| Particle range | More than 99% between 0.9 and 14 µm | [1, 10:33–34] |
| Matching sales grade | Interlabshop K56000 series: thermoset resin of this type, about 5 µm, density 1.4 g/ml | [2] |
| Uses | Screen, gravure and textile inks, PVC pastes | [2] |
| **Functional unit** | **1,000 kg of milled pigment at the plant gate, packaging excluded** | Moisture taken as zero (**ASSUMED**) |

- **Dye identity.** The patent's colorant list names "Solvent yellow 43" but gives no Colour Index number or structure
  for it, although it does for several others [1, 9:46–54]. We take the two names as the same dye (**ASSUMED**) and do
  not infer the molecule.
- **Match to the sales grade.** Resin type and particle size agree. The seller keeps the dyes confidential [2]. Whether the
  patent recipe would meet the grade is **OPEN**.

**Why a pigment and not a dye.** The dyes belong to separate chemical classes with their own issues. The pigment is the
product they share, and it has an open recipe with a feed rate.

## Routes and demonstrated scale

| Route | Demonstrated scale | Decision |
| --- | --- | --- |
| **Continuous extruder, sulfonamide–melamine resin** | 30 kg/h of feed [1, 10:2–3], patent example of 1999. Commercial use **OPEN** | **Reference**, because it has the most complete data |
| Batch, same resin, cured in trays or an oven | Described as the usual method, about 2 h per batch in the reactor [1, 1:66–2:12]. Batch size and plant output **OPEN** | Variant, probably the more common one |
| Batch, thermoplastic resin with less melamine | Examples of a few hundred grams [3, 5:14–25]. Plant output **OPEN** | Variant for products that need no solvent resistance |
| Polyester or polyamide resin, no formaldehyde | 30 kg/h of feed for polyester in the same type of extruder [1, 10:66–11:2] | Separate product. Different monomers and a hotter process, 190–260 °C [1, 11:3–5] |
| Water-based pigment dispersions | Sold by one producer [4]. Output **OPEN** | Not selected. No recipe reviewed |

**Producers, all routes together**

| Producer | Evidence |
| --- | --- |
| Huangshan Jiajia, Anhui, China | 8,000 t/a of daylight fluorescent pigment capacity, in thermoplastic, thermoset, water-based and soluble types [4]. A company statement on an undated page, with **no split by route** |
| Radiant Color, Houthalen, Belgium | Has made fluorescent pigments since 1967. Sales of €37 million in fiscal 2022 [5]. It calls formaldehyde–melamine pigments its standard type [6]. Tonnage **OPEN** |
| DayGlo, Cleveland and Twinsburg, Ohio | Both sites reported formaldehyde to the US EPA for 2025, and Cleveland reported it as a reactant [7]. Tonnage **OPEN** |

**This shows that the resin type is commercial, not that the extruder route is.** We found no producer that states it uses
the extruder. The free summaries of market reports contradict each other on
volume and name no primary source, so none is used.

**The Chinese plant's feeds show a mix of resins.** It lists 1,362.7 t/a of melamine, 275.5 t/a of paraformaldehyde and
949.8 t/a of isophorone diamine [8]. With our recipe, the melamine would make about 7,400 t/a of pigment, but the
paraformaldehyde only about 900 t/a (*calculated*). So its recipes must differ from ours, or it has another formaldehyde source.
Isophorone diamine is a feed for polyamide pigments [1, 11:33–39].

## Boundary and process chain

**In:** p-toluenesulfonamide, melamine, paraformaldehyde, dye, electricity, cooling water and packaging.
**Out:** milled pigment, vapour with water and formaldehyde, dust, spent filters and exhaust air.
**Outside:** making the monomers and the dye, off-site waste treatment, and making inks, paints or masterbatch.

| Step | What happens | Reference value |
| --- | --- | --- |
| Dosing | Four solids are mixed and fed to a hopper | 30 kg/h in total [1, 10:2–3] |
| Reaction | The mix melts and condenses in the extruder | 175 °C, 2.5 min on average [1, 10:4–10] |
| Venting | Water and excess formaldehyde leave | Position and pressure **OPEN**. The example describes no vent |
| Cooling | The paste drops on a water-cooled belt and sets as flakes | [1, 10:11–14] |
| Milling | Flakes are ground in an air jet mill | 25 kg/h, dry air at 7 bar, room temperature [1, 10:18–22] |
| Collection | Cyclone and filter separate pigment from air | **ASSUMED**, not described |
| Vapour treatment | Vapour is condensed or scrubbed | **ASSUMED**, not described |

**The batch variant needs more steps.** Its product sets as a hard block, so it needs removal from the vessel, crushing
and pre-grinding, and both mills are cleaned after each batch [1, 2:4–15]. One example cures for 3 h at 160 °C and
then grinds wet in a ball mill [9, 5:15–22].

## Material balance

### Charge

Basis: 100 kg of charge from Example 2 [1, 9:64–10:3]. The four shares add up to 100%.

| Feed | kg | Molar mass, g/mol | kmol |
| --- | ---: | ---: | ---: |
| p-Toluenesulfonamide | 57.0 | 171.22 | 0.3329 |
| Melamine | 15.0 | 126.12 | 0.1189 |
| Paraformaldehyde, as formaldehyde | 23.75 | 30.026 | 0.7910 |
| Moisture in the paraformaldehyde | 1.25 | 18.015 | 0.0694 |
| Dye | 3.0 | not stated | – |

This patent gives no assay for the paraformaldehyde. We use 95%, the product of `paraformaldehyde-1`, with water as the
rest (**ASSUMED**). An earlier patent for a related resin also charges 95% paraformaldehyde [3, 5:47–48].

**Two bases are used.** **Gross** means kilograms as charged, with the moisture in the paraformaldehyde. **Active** means
the same charge without that moisture, so paraformaldehyde counts as pure formaldehyde. Yields and feeds in this brief are
gross unless marked active.

### Reaction and mass loss

Formaldehyde links two N–H groups and releases one water:

2 R–NH + CH₂O → R–N–CH₂–N–R + H₂O

1. N–H available: 2 × 0.3329 + 6 × 0.1189 = **1.379 kmol**.
2. Links if every N–H reacts (**ASSUMED**): 1.379 / 2 = **0.690 kmol**.
3. Water formed: 0.690 × 18.015 = **12.42 kg**.
4. Formaldehyde left over: (0.7910 − 0.6897) × 30.026 = **3.04 kg**. All of it is taken to leave as vapour (**ASSUMED**).
5. Flakes: 100 − 12.42 − 3.04 − 1.25 = **83.28 kg**.

The dye is taken as inert (**ASSUMED**). The assumed assay does not change the flake mass, because the moisture and the
excess formaldehyde both leave. It only shifts mass between the two.

**Two checks**

- **Against a reported yield.** Example 7 of an earlier patent makes a related resin and reports 87.4% yield
  [3, 5:46–59]. The next table repeats our steps for it.
- **Against the throughput.** 30 kg/h of feed would give 25.0 kg/h of flakes, the same as the mill's rate [1, 10:22]. This
  may be a coincidence, because the patent does not say that the two steps ran together.

**Example 7 charge** [3, 5:46–51]

| Feed | Gross, g | Active, g | Assay |
| --- | ---: | ---: | --- |
| o- and p-Toluenesulfonamide | 196.7 | 196.7 | Taken as pure (**ASSUMED**) |
| 2-Phenyl-4,6-diamino-1,3,5-triazine, 187.20 g/mol | 67.8 | 67.8 | Taken as pure (**ASSUMED**) |
| Paraformaldehyde, first portion | 36.4 | 34.58 | **95%, stated** [3, 5:47–48] |
| Paraformaldehyde, second portion | 31.85 | 30.26 | Not stated. Taken as the same 95% material (**ASSUMED**) |
| **Total** | **332.75** | **329.34** | |

1. N–H available: 2 × 196.7 / 171.22 + 4 × 67.8 / 187.20 = 3.746 mol, so 1.873 mol of links and 33.75 g of water formed.
2. Formaldehyde charged is 64.84 g and 56.24 g reacts. The other 8.59 g leaves. The patent also distils off an excess [3, 5:55–56].
3. Moisture in the paraformaldehyde: 68.25 × 0.05 = 3.41 g, which also leaves.
4. Resin: 332.75 − 33.75 − 8.59 − 3.41 = **287.0 g**.

| Basis of the yield | Calculated | Reported | Resin mass if 87.4% is on this basis |
| --- | ---: | ---: | ---: |
| Gross charge, 332.75 g | **86.3%** | 87.4% | 290.8 g |
| Active charge, 329.34 g | **87.1%** | 87.4% | 287.8 g |

- **The patent does not define its yield.** Reading it as product over total charge is **ASSUMED**, and whether it is gross
  or active is **OPEN**. The gap is 1.1 percentage points on the gross basis and 0.3 on the active basis. The closer match
  does not show that the patent used the active basis.
- **The assay of the second portion hardly matters.** At 100%, the resin stays at 287.0 g, because moisture and excess
  formaldehyde both leave. The gross yield stays at 86.3% and the active yield becomes 86.7%.
- **For comparison,** the reference charge gives 83.3% on gross charge and 84.3% on active charge (83.28 / 98.75).

### Balance per tonne of pigment

Dust and handling losses are 2% of the flakes (**ASSUMED**). Flakes needed: 1,000 / 0.98 = **1,020.4 kg**.
Charge: 1,020.4 / 0.8328 = **1,225.2 kg**.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| p-Toluenesulfonamide | 698.4 | **Pigment** | **1,000.0** |
| Paraformaldehyde, gross | 306.3 | Water formed | 152.2 |
| Melamine | 183.8 | Water from paraformaldehyde | 15.3 |
| Dye | 36.8 | Excess formaldehyde | 37.3 |
| | | Dust and handling loss | 20.4 |
| **Total** | **1,225.3** | **Total** | **1,225.2** |

- Active formaldehyde is 291.0 kg, or 306.3 × 0.95.
- **The residual is zero by construction.** The 0.1 kg difference is rounding. It is not a check on the data.
- The pigment holds 3.6% dye (3.0 / 83.28).

### Sensitivity

| Change from the reference | Total gross feed, kg |
| --- | ---: |
| **Reference** | **1,225** |
| No dust loss | 1,201 |
| Dust loss of 5% | 1,264 |
| Excess formaldehyde stays in the resin | 1,182 |
| Flake yield of 87.4% [3, 5:57–58], read as gross | 1,168 |
| Flake yield of 87.4% [3, 5:57–58], read as active: 0.874 × 98.75 = 86.31 kg per 100 kg gross | 1,182 |
| Pink recipe: 70% sulfonamide, 18% paraformaldehyde, 9% melamine, 3% dyes [1, 10:36–43] | 1,149 |

**The pink recipe has no excess formaldehyde.** Its N–H groups could bind more than is charged, so all of it is taken
to react. Its two dyes are identified: rhodamine 6G and rhodamine B [1, 9:52–53]. It is the better choice if the dye
must be a known molecule, but it has less melamine and the patent gives no solvent-resistance result for it.

### Size of one line

25.0 kg/h of flakes × 0.98 × 7,200 h/a = **176 t/a**. The hours are 24 h a day for 300 days, as the Chinese plant
states for its melamine-type products [8]. This is a small line: 8,000 t/a would need about 45 of them.

## Energy

**No measured energy use was found. Total electricity and heat are OPEN.** The values below are *calculated* parts of it.

| Item | kWh/t of pigment | Basis |
| --- | ---: | --- |
| Heating the charge from 20 to 175 °C | 95 | 1,225 kg × 1.8 kJ/(kg·K) × 155 K. Heat capacity **ASSUMED** |
| Evaporating the water | 105 | 167.5 kg × 2,256.5 kJ/kg [10] |
| Compressed air for the jet mill | 440–1,330 | 5–15 kg of air per kg of flakes (**ASSUMED**) × 0.087 kWh per kg of air |
| Extruder drive, belt cooling, fans, vapour treatment | **OPEN** | |

- **Air:** compressing 1 kg from 1 to 7 bar at 20 °C ideally takes 1.005 × 293.15 × (7^0.2857 − 1) = 219 kJ, or
  0.061 kWh. At 70% efficiency (**ASSUMED**) this is 0.087 kWh. The patent does not say if 7 bar is absolute or gauge.
  We use absolute (**ASSUMED**).
- **Reading:** the mill probably uses more energy than the reaction. The range is only as good as the assumed air ratio.
- **Left out:** the heat of reaction, melting of the monomers and breakdown of paraformaldehyde. All are **OPEN**.

## Emissions, wastewater and hazards

**Not assessed.** The points below are a starting list, not a hazard review.

- **Formaldehyde vapour.** The balance gives 37 kg per tonne of pigment before any treatment. US workplace limits are
  0.75 ppm over eight hours and 2 ppm over 15 minutes [11].
- **Reported emissions.** DayGlo's Cleveland site reported 650 kg of formaldehyde from stacks in 2024 and 517 kg in 2025,
  from 1,433 and 1,139 lb. Twinsburg reported about 8 and 9 kg [7]. Output is not public, so these give no factor per
  tonne. They also cover other products.
- **Condensate.** If all vapour is condensed, it is about 205 kg per tonne with 18% formaldehyde (*calculated*,
  37.3 / 204.8). Reuse, scrubber water and treatment are **OPEN**.
- **Salt load.** The recipe adds no salt, acid or caustic, so the process should make no salty wastewater. Cleaning water
  is **OPEN**.
- **Solvents.** None is used in the reference route. Solvent loss is zero unless solvents are used for cleaning.
- **Effluent rule.** The US rule for thermosetting resins, 40 CFR § 414.51, limits the **mass** discharged, not only the
  concentration. The allowed mass is the process wastewater flow covered by the subpart times a listed concentration [12]:

  | Pollutant | Maximum for any one day, mg/l | Maximum for monthly average, mg/l |
  | --- | ---: | ---: |
  | BOD₅ (five-day biochemical oxygen demand) | 163 | 61 |
  | TSS (total suspended solids) | 216 | 67 |

  Each cubic metre of covered flow therefore allows 0.061 kg of BOD₅ and 0.067 kg of TSS as monthly averages
  (*calculated*). The pH must stay between 6.0 and 9.0. The section covers existing point sources, and plants with
  production in several subcategories use a production-weighted concentration instead (§ 414.11(i)). Our wastewater flow
  is **OPEN**, so the allowed mass is too. The subpart lists melamine resins (§ 414.50), but whether it covers a pigment
  plant is **OPEN**.
- **Air rule.** The US rule for amino resins covers thermoset resins from formaldehyde and amino compounds, at sites
  that are major sources [13]. Whether it applies here is **OPEN**.
- **Dust.** A 5 µm organic powder can explode in air. Ignition data are **OPEN**.
- **Waste.** The Chinese plant reports 117 t/a of hazardous waste for all its products. This includes crusher dust,
  filter residue and sludge from treating formaldehyde wastewater [8].
- **Residual formaldehyde in the pigment.** One producer sells formaldehyde-free grades to avoid gas release at high
  temperature [6]. The amount in the reference product is **OPEN**.

## Library interfaces

This brief changes none of these files.

| Interface | Use |
| --- | --- |
| `paraformaldehyde-1` | Direct feed, 306 kg/t at 95% |
| `p-toluenesulfonyl-chloride-1` | One step before the sulfonamide. The library has no sulfonamide process. At full yield 698 kg needs 778 kg of the chloride (*calculated*, 698.4 × 190.65 / 171.22) and ammonia |
| Melamine, [#1080](https://github.com/ChemE-as-Code/process-library/issues/1080) | Direct feed, 184 kg/t. No process yet, but the open LCI data have a `melamine` entry |
| Dye | 37 kg/t. Dataset **OPEN**. Naphthalimides belong to [#1099](https://github.com/ChemE-as-Code/process-library/issues/1099), rhodamines to [#1262](https://github.com/ChemE-as-Code/process-library/issues/1262) |
| [Amino resins brief](846-amino-resins.md) | Related chemistry, but an uncured urea resin in water |

**No overlap with the merged dye briefs.** The [azo](863-azo-dyes.md), [cationic](897-cationic-dyes.md),
[disperse](953-disperse-dyes.md), [azine](861-azine-dyes.md), [Disperse Blue 20](871-disperse-blue-20.md),
[quinacridone](1661-quinacridone-pigments.md) and [nitro dye](1662-nitro-nitroso-dyes.md) briefs, and
`anthraquinone-1`, each make a colorant or its precursor. This process buys the dye and makes the resin that carries it.

## Open points

1. Measured flake yield and vapour composition for the reference charge.
2. Air use and power of the jet mill at 5 µm.
3. Whether any producer runs the extruder route, and the output split by resin type.
4. How the extruder is vented, and whether the excess formaldehyde can be cut or recovered.
5. Structure, assay and supply of the yellow dye.
6. Proof that the reference product is fully cross-linked. The patent aims at a thermoset [1, 4:51–63] but reports no
   solvent test for this example. Its 36 mol of melamine per 100 mol of sulfonamide also lies within the 17–50 range that an
   earlier patent gives for thermoplastic resins [3, 4:3–9].
7. Heat of reaction, and safe limits for a melt with formaldehyde at 175 °C.
8. Dust explosion data and real milling losses.

**Priority: keep P3.** The product is commercial and two of its feeds connect to existing processes. Its volume is small, and
yield and energy are not measured. A melamine and a p-toluenesulfonamide process would be more useful first, because
together they supply 72% of the feed mass.

## Source register

Read on 29 December 2026. Only facts were taken, restated in our own words. No text, table or figure is copied.

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | M. J. Marcq and M. Tanner, Société Nouvelle de Chimie Industrielle and Ciba, [US 5,989,453](https://patents.google.com/patent/US5989453A/en), Process for the manufacture of pigments, especially fluorescent pigments, 1999 | Recipes, conditions, throughput, particle size | US patent text, generally free of copyright under USPTO terms. Facts only |
| 2 | Interlabshop, [K56000–K56450 Fluorescent Pigments](https://www.labshop.nl/wp-content/uploads/2022/10/Daglicht-Fluorescerende-Pigmenten-5.pdf), data sheet | Sales grade | Company copyright, facts only |
| 3 | Z. Kazenas, Switzer Brothers, [US 2,938,873](https://patents.google.com/patent/US2938873A/en), Pigment materials, 1960 | Yield check, thermoplastic variant | As source 1 |
| 4 | 36Kr PitchHub, [Jiajia company profile](https://pitchhub.36kr.com/project/2066617583534088), in Chinese | Capacity and product types | Copyright, facts only. The company's own site could not be opened |
| 5 | Limburg Bouwt, [Radiant Color expansion](https://www.limburgbouwt.be/artikel/radiant-color-breidt-uit-en-investeert-22-miljoen-in-nieuwe-productiehal-en-kantoren), in Dutch | Producer history and sales | Copyright, facts only |
| 6 | R. Ismael, Radiant Color, [Fluorescent Pigments](https://www.pcimag.com/articles/91119-fluorescent-pigments-1), *PCI Magazine*, 1 August 2010 | Commercial resin types | Copyright, facts only |
| 7 | US EPA, Toxics Release Inventory through [Envirofacts](https://www.epa.gov/enviro/envirofacts-data-service-api), facilities 44103DYGLC4515S and 44087DYGLC1570E, formaldehyde forms for 2024 and 2025 | Use and emissions of formaldehyde | US government data, reported by the company |
| 8 | Huangshan Huaze Environmental Technology, [Jiajia cleaner production disclosure](http://huazehb.com/news/hyxw/271.html), 10 July 2025, in Chinese | Feeds, hours, waste | No open licence found, facts only |
| 9 | T. Papenfuhs et al., Hoechst AG, [US 3,939,093](https://patents.google.com/patent/US3939093A/en), Daylight fluorescent pigments, 1976 | Batch cure | As source 1 |
| 10 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, IAPWS-95 at 101.325 kPa. Value taken from the [felt brief](981-felt-manufacture.md) | Heat of evaporation | MIT |
| 11 | [29 CFR 1910.1048](https://www.ecfr.gov/current/title-29/section-1910.1048), paragraph (c) | Workplace limits | US regulation |
| 12 | [40 CFR 414 subpart E](https://www.ecfr.gov/current/title-40/part-414/subpart-E), §§ 414.50 and 414.51, and [§ 414.11(i)](https://www.ecfr.gov/current/title-40/section-414.11) | Effluent limits | US regulation |
| 13 | [40 CFR 63 subpart OOO](https://www.ecfr.gov/current/title-40/part-63/subpart-OOO) | Air rule | US regulation |

Molar masses are *calculated* from standard atomic weights.

**Not used for any value:** [Fluorescent Dyes and Pigments](https://doi.org/10.1002/14356007.a11_279.pub2) and
[Laser Dyes](https://doi.org/10.1002/14356007.a15_151) (Ullmann) are discovery pointers only.
