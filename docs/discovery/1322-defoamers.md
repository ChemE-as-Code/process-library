# Defoamers: water-free mineral-oil defoamer for pulp mills

[Issue #1322](https://github.com/ChemE-as-Code/process-library/issues/1322) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) · priority P3

**Proposed brief, unreviewed.** Calculation maturity is not assessed and no process ID is reserved.

**Recommendation: model a mineral-oil defoamer with 9% hydrophobic silica and 0.5% fatty diamide.** It is made in
batches by heating, dispersing, quenching and homogenising. There is no reaction and no water in the recipe.

**One tonne contains 905 kg of paraffinic mineral oil, 90 kg of hydrophobic silica and 5 kg of diamide** [1, 7:17–32].
With our ASSUMED losses, the plant buys 1,011 kg of feeds per tonne filled (*calculated*).

**Heating takes about 0.17 GJ per tonne filled before heat losses, and one homogeniser pass about 6 kWh** (*calculated*).

**The main gaps are the hydrophobic silica supply, stirring power, measured losses and the output of a named line.**

Numbers in brackets refer to the [source register](#source-register). Patents are cited as column:line. **ASSUMED** marks
our own choices, *calculated* marks our arithmetic, and **OPEN** marks what we could not source. Tonnes are metric.

## Split with the foam control brief

| | [Foam control agents, #1008](1008-foam-control-agents.md) | This brief |
| --- | --- | --- |
| Product | Silicone antifoam emulsion in water | Hydrophobic silica in mineral oil, water-free |
| Active liquid | Silicone fluid | Mineral oil |
| Key steps | Compound, emulsify, mill, dilute | Disperse hot, quench a diamide melt, homogenise |
| Mineral-oil recipe | One variant, with triethanolamine stearate [2, Example 1] | A different recipe with stated process temperatures |

The two products are not interchangeable per kilogram. Each needs its own dose in the same test.

## Product and use

The selected use is **foam control in black liquor when kraft pulp is washed**. The same patent also names water-based
paints and adhesives [1, 2:1–9].

| Item | Reference case | Basis |
| --- | --- | --- |
| Hydrophobic silica | 9.0 wt%, mean particle diameter 22 nm | [1, 7:17–18] |
| Diamide of ethylenediamine and tallow fatty acid | 0.5 wt% | [1, 7:22–25] |
| Paraffinic mineral oil | 90.5 wt% | *Calculated*: 75.5 + 15 parts [1, 7:19 and 7:25] |
| Oil viscosity | About 30–400 SUS at 38 °C | General range [1, 3:25–26]. The oil of the example is not specified |
| Product viscosity | 200–2,000 cSt, preferably 400–600 cSt | General range [1, 5:35–38]. The value for this recipe is **OPEN** |
| Density | About 920 kg/m³ | *Calculated* from **ASSUMED** 870 kg/m³ for oil and diamide and 2,200 kg/m³ for silica |
| Water | None added | Moisture limit is **OPEN** |
| Flash point and shelf life | **OPEN** | Not given for this recipe |
| Dose in pulp | 0.03–5 kg of defoamer solids per tonne of dry pulp | *Converted* from [1, 9:50–53] |

**The recipe was tested, with mixed results.** With 0.1 mL in 500 mL of black liquor at about 75 °C, the foam stood at
58 mm after 180 s. A commercial silica defoamer gave 56 mm and a commercial amide defoamer 36 mm [1, 10:5–12 and table in
col. 10]. So it matched the silica type but not the amide type. The table shows no run without defoamer.

**Functional unit: 1,000 kg of defoamer filled at the plant gate, without packaging.** Compare grades by the dose that
gives equal foam control, not by mass.

## Recipe

The charges add up to exactly 100 parts, so 1 part is 10 kg per tonne.

| Feed | Vessel | Patent charge, parts [1, 7:17–25] | Share, wt% | Per tonne of batch, kg |
| --- | --- | ---: | ---: | ---: |
| Paraffinic mineral oil | Main | 75.5 | 75.5 | 755 |
| Hydrophobic silica | Main | 9.0 | 9.0 | 90 |
| Mineral oil | Melt | 15.0 | 15.0 | 150 |
| Diamide | Melt | 0.5 | 0.5 | 5 |
| **Total** | | **100.0** | **100.0** | **1,000** |

The example does not name the type of the second oil. We use the same paraffinic oil (**ASSUMED**).

## Batch route

| Step | What happens | Conditions |
| --- | --- | --- |
| 1. Charge and heat | Oil goes into the main vessel and is heated | 100 °C [1, 7:19–20] |
| 2. Disperse | Silica is added under extraction and stirred in | Time and power **OPEN**. A silica supplier advises toothed-blade or rotor-stator mixers [3, PDF pp. 6–7] |
| 3. Cool | The suspension is cooled | About 22 °C [1, 7:20–22] |
| 4. Melt | Diamide and oil are heated in a second vessel and held | 140 °C, 15 min [1, 7:22–27] |
| 5. Quench | The hot melt is added quickly to the cold suspension | 140 °C into 22 °C [1, 7:27–30] |
| 6. Homogenise | The batch passes a high-pressure homogeniser | Example: pressure not given [1, 7:30–32]. General method: preferably 3,000 psi, or 20.7 MPa [1, 6:41–44] |
| 7. Filter | A strainer or bag filter removes lumps | **ASSUMED**. The patent has no filter step. Mesh is **OPEN** |
| 8. Fill | Drums or bulk containers are filled and closed | **ASSUMED** |

**The quench matters.** The diamide keeps the silica from settling. In a one-hour centrifuge test with medium-size silica
and 1% diamide, the separated layer was 2 mm with quenching, 13 mm without it, and 20 mm with no stabiliser
[1, 11:19–29 and table in cols. 11–12]. Our recipe holds only 0.5%, so its own stability is **OPEN**.

**A real plant uses a similar sequence.** Sixin's flow chart for mineral-oil defoamers shows charging, heating, holding,
homogenising and discharge [4, PDF p. 36]. It gives no conditions and shows no quench or filter.

### Where the hydrophobic particles come from

**The reference buys silica that is already hydrophobic.** The patent example starts from it, and it is sold for this
use [3, PDF pp. 4 and 6]. The maker and the treatment of the 22 nm silica are not stated.

| Option | What it adds to the plant | Decision |
| --- | --- | --- |
| **Buy treated silica** | Powder handling only | **Reference** |
| Treat dry silica with silicone oil | Heating at 250–350 °C for 0.5–2 h, with 7–25% oil on silica preferred [1, 2:39–47] | Variant. Hot powder step and vapours |
| Treat silica with chlorosilane vapour | 5–15% agent on silica for 0.5–2 h [1, 3:1–6] | Not selected. It needs corrosive chlorosilane and leaves chloride to treat |
| Treat silica inside the oil with silicone fluid | 100–200 °C, often several hours [3, PDF p. 6] | Variant. Same vessel, but longer batches |

## Alternative recipes

All values are *calculated* in kg per tonne of batch from the patent charges.

| Feed | Reference [1, Example I] | A: no diamide [2, 2:27–45] | B: with polymer [1, Example III, 7:43–52] |
| --- | ---: | ---: | ---: |
| Mineral oil | 905.0 | 882.4 | 817.0 |
| Hydrophobic silica | 90.0 | 98.0 | 50.0 |
| Diamide | 5.0 | – | 10.0 |
| Stearic acid | – | 19.6 | – |
| Propoxylated butanol | – | – | 20.0 |
| Silicone oil | – | – | 3.0 |
| Polymer solution in oil | – | – | 100.0 |
| **Total** | **1,000.0** | **1,000.0** | **1,000.0** |

- **A** adds up to 102 parts. Its silica is treated on site with 10% silicone oil at 300 °C for 1 h. The oil and silica
  are homogenised at 3,000 psi. No foam formed in black liquor at 90 °C, against 0.75 inch (19 mm) with silica that was
  not heat-treated [2, 2:27–53]. It avoids the quench, but no storage stability is reported.
- **B** adds up to 100 parts and held foam better: 48 mm after 180 s in the same test as the reference [1, col. 10]. Its
  polymer is a trade product, so the feed is harder to model.

**Why the reference:** its recipe is complete, uses the fewest feeds, and comes with both process temperatures and a
black liquor test. We did not choose it for the best performance.

## Boundary

| Inside the gate | Outside the gate |
| --- | --- |
| Storage and charging of feeds | Making oil, silica and diamide |
| Heating, dispersing, cooling, melting, quenching | Treating silica to make it hydrophobic |
| Homogenising, filtering, filling | Making drums or containers. Count them separately |
| Dust extraction, vapour vent, cleaning | Transport, dosing at the mill, fate in liquor and pulp |
| Collection of filter waste and residues | Final waste treatment. Count it as a service |

**Purchased:** mineral oil, hydrophobic silica, diamide, filters, containers, heat, cooling and electricity.
**Leaving:** filled defoamer, filter waste and vessel residue, collected silica dust, dust to air, oil vapour. There is no
co-product.

**Cleaning.** We assume dedicated vessels flushed with recipe oil, which goes into the next batch (**ASSUMED**). Water or
solvent washing between grades would add an oily waste stream. Its amount is **OPEN**.

## Material balance

Values are *calculated* per 1,000 kg filled. The two loss rates are not plant data:

- **1.0% of the finished batch** stays in filters, vessels and lines (**ASSUMED**).
- **1.0% of the charged silica** becomes dust, and extraction catches 90% of it (**ASSUMED** for this product). The rate
  is the upper end of the 0.5–1.0% that US EPA gives for pigment in paint making. The 90% is its figure for a water spray
  and oil filter [5, p. 6.4-1].

| Stream | In, kg | Out, kg |
| --- | ---: | ---: |
| Mineral oil | 914.14 | |
| Hydrophobic silica | 91.83 | |
| Diamide | 5.05 | |
| **Filled defoamer** | | **1,000.00** |
| Filter waste and vessel residue | | 10.10 |
| Silica dust collected | | 0.83 |
| Silica dust to air | | 0.09 |
| Oil vapour | | **OPEN**, taken as 0 |
| **Total** | **1,011.02** | **1,011.02** |

The batch is 1,000 / 0.99 = 1,010.10 kg. It holds 90.91 kg of silica, so 90.91 / 0.99 = 91.83 kg is charged. **The
residual is 0.00 kg by construction.** It checks the arithmetic, not a plant.

| Loss of finished batch (**ASSUMED**) | Oil, kg | Silica, kg | Diamide, kg | Filter waste and residue, kg |
| --- | ---: | ---: | ---: | ---: |
| 0% | 905.0 | 90.9 | 5.0 | 0.0 |
| **1%** | **914.1** | **91.8** | **5.1** | **10.1** |
| 3% | 933.0 | 93.7 | 5.2 | 30.9 |

## Energy

**No measured energy use was found.** Heat duties are *calculated* minimums without vessel heating or heat losses.

The heat capacity of the oil comes from the equation of the US Bureau of Standards [6, p. 26]:
c = (0.388 + 0.00045 t) / √d, in Btu/(lb °F), with t in °F and d the specific gravity. We use d = 0.87 (**ASSUMED**), the
mean temperature of each step, and 1 Btu/(lb °F) = 4.1868 kJ/(kg K).

| Heat duty per tonne of batch | Mass, kg | Temperature, °C | Heat capacity, kJ/(kg K) | Duty, MJ |
| --- | ---: | --- | ---: | ---: |
| Main oil | 755 | 22 → 100 | 2.03 | 119.4 |
| Silica | 90 | 22 → 100 | 0.9 (**ASSUMED**) | 6.3 |
| Melt oil | 150 | 22 → 140 | 2.10 | 37.2 |
| Diamide | 5 | 22 → 140 | 2.0 (**ASSUMED**) | 1.2 |
| **Sum** | **1,000** | | | **164.1** |

- **Per tonne filled:** 164.1 × 1.0101 = 165.8 MJ, or 46 kWh. An oil density of 0.85 or 0.90 changes the sum by less than
  2%. The heat of melting of the diamide is **OPEN**, but it applies to only 5 kg.
- **Cooling:** 125.7 MJ per tonne of batch for the main suspension. Quenching then brings the mix to about 43 °C, if
  nothing is removed. Cooling it back to 22 °C takes another 38.4 MJ.

| Electricity | kWh per tonne of batch | Basis |
| --- | ---: | --- |
| Homogeniser | 6.2 | *Calculated*: 20.7 MPa × 1.087 m³, one pass (**ASSUMED**), without pump and motor losses |
| Dispersing and stirring | **OPEN** | No sourced power |
| Pumps, extraction, filling | **OPEN** | |

The general pressure range of 1,000–5,000 psi [1, 6:42] gives 2.1–10.4 kWh. The work ends up as heat and warms the
product by about 12 K, which adds 22.5 MJ of cooling.

## Library interfaces

This brief changes none of these files.

| Feed or user | Library link | Status |
| --- | --- | --- |
| Mineral oil | `lube-base-oils-1`; `white-mineral-oil` and `lube-oil` in `lci/mappings.yaml` | **Producer exists.** Its medium neutral oil is a proxy. Grade and viscosity must be checked |
| Hydrophobic silica | [Precipitated silica brief](1236-synthetic-amorphous-silica.md), [fumed silica brief](1097-nanostructured-materials.md), `silica-precipitated-water-glass-sulfuric-acid` in the open LCI data | **Gap.** These cover untreated silica. The surface treatment is missing |
| Treating agents, for the variants | `methylchlorosilanes-1`; `silicone-oil-polydimethylsiloxane` in the open LCI data | Available |
| Diamide | `ethyleneamines-1` for ethylenediamine; [fatty acids brief](978-fatty-acids.md) | **Gap.** Raw materials only. The amide step is missing |
| Pulp mill | `kraft-pulp-1` | **Possible user.** Its files do not mention a defoamer |

**Raw materials of the diamide.** The patent reacts 95.7 parts of tallow fatty acid with 10.1 parts of ethylenediamine
[1, 3:64–4:4]. At full conversion, 5.05 kg of diamide needs about 4.85 kg of acid and 0.51 kg of ethylenediamine, and
releases 0.31 kg of water (*calculated*).

## Deployment evidence

| Source | What it shows | What it does not show |
| --- | --- | --- |
| Kemira [7] | It sells oil-based defoamers as 100% active dispersions in mineral oil, mainly for coatings, textiles, wastewater and gas stripping. It names pulping for its water-extended oil-based grades | Recipe, site or output. Use of the water-free grades in pulping |
| Sixin, China [4, PDF pp. 36 and 51] | It has a mineral-oil defoamer route. Its Chuzhou site passed acceptance for 20,000 t/a of defoamers in 2009 | The share of mineral-oil grades, or actual output |
| Diamond Shamrock patent [1] | Laboratory batch of 400 g (*calculated* from 36 + 302 + 2 + 60 g) | Any plant |

**The product type is commercial. This exact recipe and its quench step are not verified at plant scale.** The issue's
deployment flag stays unverified.

## Main hazards

**Not assessed.** This is a starting list, not a hazard review.

- **Hot oil.** The melt reaches 140 °C. The flash point of the chosen oil is **OPEN** and must be known before
  this temperature is accepted.
- **Oil mist.** The US workplace limit for mineral oil mist is 5 mg/m³ [8, Table Z-1].
- **Silica dust.** Charging fine powder needs extraction. The US limit for amorphous silica is in Table Z-3 of [8].
- **High pressure.** The homogeniser works at about 207 bar.
- **Spills and waste.** Filters and residues are oily. Their waste class is **OPEN**.
- **Paper for food contact.** The US rule on defoamers for paper lists mineral oil and silica [9, (d)(3)]. Its list of
  agents that may be reacted with fatty acids does not name ethylenediamine [9, (d)(2)]. The status of the diamide and of
  treated silica is **OPEN**. **We do not claim that this recipe complies.**

## Data needed before a process entry

1. A treated silica with a known maker, treating agent and carbon content, and data for its production.
2. Oil grade with viscosity, density and flash point.
3. Batch size, cycle time and power for dispersing and stirring.
4. Homogeniser pressure and number of passes for this recipe.
5. Measured product loss, filter waste, dust and oil vapour.
6. Cleaning method and its waste.
7. Viscosity, density and storage stability of the finished recipe with 0.5% diamide.
8. Output of a named mineral-oil defoamer line.
9. Dose at equal foam control, against the silicone emulsion of #1008.
10. Container type, mass and reuse. One tonne fills about 5.2 drums of 208 L (*calculated*).

**Priority: keep P3.** The plant is simple and the balance is mostly a recipe. Oil is 90% of the feed mass and already
has a producer in the library, so the treated silica is the first gap to close.

## Source register

Read on 31 December 2026. Only facts were taken, restated in our own words. No text, table or figure is copied. Patent
columns and lines were read from page scans.

| No. | Source | What was read | Reuse |
| --- | --- | --- | --- |
| 1 | J. V. Sinka and I. A. Lichtman, Diamond Shamrock Corporation, [US 4,021,365](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4021365), Silica base defoamer compositions with improved stability, 1977 | Cover page and columns 1–12 | US patent text. Facts only |
| 2 | F. J. Boylan, Hercules Incorporated, [US 3,408,306](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/3408306), Method of controlling foaming, 1968 | Columns 1–2 | As source 1 |
| 3 | Evonik, [Technical Information 1313](https://products.evonik.com/assets/47/44/TI_1313_SIPERNAT_and_AEROSIL_for_Defoamer_EN_EN_244744.pdf), SIPERNAT and AEROSIL for defoamers | Sections on hydrophobic silica and processing advice | Supplier document, no open licence. Facts only |
| 4 | Jiangsu Sixin, [public transfer prospectus](https://pdf.dfcfw.com/pdf/H2_AN201510200011123863_1.pdf), in Chinese, 2015 | PDF pp. 36 and 51 | Company disclosure, no open licence. Facts only |
| 5 | US EPA, [AP-42, section 6.4](https://www.epa.gov/sites/default/files/2020-10/documents/c06s04.pdf), Paint and varnish | Both pages | US government work |
| 6 | US Bureau of Standards, [Miscellaneous Publication 97](https://nvlpubs.nist.gov/nistpubs/Legacy/MP/nbsmiscellaneouspub97.pdf), Thermal properties of petroleum products | Section VII, pp. 26 and 28. Our use of the equation reproduces the example on p. 28 (0.463 at 100 °F) | US government work |
| 7 | Kemira, [Defoamers](https://www.kemira.com/products/defoamers/) | Product page | Company page, no open licence. Facts only |
| 8 | [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000) | Entries for oil mist and silica, text of 1 December 2026 | US regulation |
| 9 | [21 CFR 176.210](https://www.ecfr.gov/current/title-21/section-176.210), Defoaming agents used in the manufacture of paper and paperboard | Whole section, text of 1 December 2026 | US regulation |

**Not read, or not used for any value:**

- Kirk-Othmer, [Defoamers](https://doi.org/10.1002/0471238961): lead from the issue, not read. The link goes to the
  encyclopedia, and the chapter's own DOI is **OPEN**.
- US 4,123,383 and US 8,614,256, on silica defoamers: the downloaded files could not be opened. **OPEN**.
- Google Patents refused our automated request, so the patent office's own copies were used. No other route to Google was
  tried.
- A Clariant product page for a silica concentrate in mineral oil returned "not found". **OPEN**.
- No environmental permit for a mineral-oil defoamer plant was found in our searches. **OPEN**.
