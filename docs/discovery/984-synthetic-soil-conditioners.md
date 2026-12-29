# Synthetic soil conditioners: anionic polyacrylamide emulsion

[Issue #984](https://github.com/ChemE-as-Code/process-library/issues/984) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** Calculation maturity is not assessed and no process ID is reserved.

**Recommendation: model a liquid soil conditioner, an anionic polyacrylamide water-in-oil emulsion with 37 wt% polymer,
made by batch inverse-emulsion polymerisation.** Farmers inject this form into irrigation water from wells to
limit soil erosion [1, 2:37–39]. A patent gives a full recipe in pounds, and a batch of 22.6 t for a related polymer
[2, 5:60–68 and 6:3–10].

**One tonne of product takes 239 kg of acrylamide, 102 kg of acrylic acid and 234 kg of oil and toluene.** No water is
evaporated, so there is no dryer. The price is the oil: about 0.63 t goes to the field with each tonne of polymer.

**The main gaps are electricity use, residual acrylamide and a present-day recipe.** The recipe dates from 1971 and
contains toluene.

Numbers in brackets refer to the [source register](#source-register). US patents are cited by column and line. **ASSUMED**
marks our own choices, *calculated* marks our arithmetic, and **OPEN** marks what we could not source. Tonnes are metric.

## Why the emulsion, and not the powder

The dry powder is also sold for soil. One producer markets a powder with 70 mol% acrylamide and 30 mol% sodium acrylate
for this use [3, 10:48–52]. That is almost the powder of the [brief for #925](925-coagulants-flocculants.md), which has
28 mol% acrylate. A second powder process would repeat it.

| Item | Polymer and form | Relation to this brief |
| --- | --- | --- |
| [Brief for #925](925-coagulants-flocculants.md) | Anionic polyacrylamide **powder**: gel, drying, milling | Same polymer family. A dry soil conditioner should be a **grade of that process**, not a new one |
| [#1146](https://github.com/ChemE-as-Code/process-library/issues/1146) | Polyacrylamide in general, **including acrylamide manufacture** and inverse emulsion | Overlaps. This brief buys the acrylamide and covers one anionic emulsion grade for soil |
| [#999](https://github.com/ChemE-as-Code/process-library/issues/999) | Polymer flocculants | Separate brief in progress. This one does not cover flocculant use |
| [Brief for #814](814-superabsorbent-polymers.md) | Crosslinked polyacrylate that swells but does not dissolve | A different product, although it is also used in soil |

**Decision for a maintainer:** if #1146 later takes the emulsion route, one process should serve both issues, with the
soil grade as a product variant.

## Product and functional unit

**Functional unit: 1 t of packaged emulsion, containing 371.6 kg of polymer** (*calculated* [below](#recipe-and-material-balance)).
To compare it with the powder, use 1 t of polymer instead: multiply by 2.69.

| Property | Basis | Status |
| --- | --- | --- |
| Polymer | Linear copolymer of acrylamide and sodium acrylate | Selected |
| Anionic charge | 29.6 mol% or 35.8 wt% sodium acrylate, set by copolymerisation and not by hydrolysis | *Calculated* from [2, 5:60–68] |
| Charge allowed for soil use | 10–55 wt% | US farm agency (NRCS) practice standard, New Mexico edition of 2011 [4, p. 1] |
| Polymer content | 37.2 wt% | *Calculated*. The same standard describes concentrated liquid product with 30–50% active ingredient [4, p. 3] |
| Molar mass | 6–24 million g/mol required [4, p. 1] | **OPEN** for this recipe. The patent reports an intrinsic viscosity of 22.0 without a unit [2, 5:73] |
| Residual acrylamide | At most 0.05% [4, p. 1] | Target. The standard does not say whether this refers to polymer or product |
| Packaging | 30 US gal drums or 275 US gal totes | [1, 3:6–8] |

**Later editions exist.** NRCS lists editions of this standard from 2020 and 2026. Its server refused our requests, so
the limits above must be checked against the edition in force.

## Routes and demonstrated scale

| Route | Demonstrated scale | Decision |
| --- | --- | --- |
| **A. Batch inverse emulsion of acrylamide and acrylic acid** | **Acrylate recipe:** 1.32 t batch, vessel size not stated [2, 5:60–68]. **Related polymer** with 5.8 mol% methacrylate: 22.6 t batch [2, 6:3–10]. **Commercial today:** emulsion lines at Riceboro, USA; a 2017 authorisation covers acrylamide and acrylic acid products on line 32 [5, p. 3]. Capacity **OPEN** | **Reference** |
| B. Continuous inverse emulsion in a tube, with flash cooling | About 185 lb/min of emulsion, or 5.0 t/h [6, 4:12–17]. The patent does not say that a plant ran at this rate | Main alternative. It gives the best data on finishing |
| C. Polyacrylamide emulsion, then partial hydrolysis with caustic soda | Recipe in parts by weight only, 29 mol% carboxylate [7, 11:43–57]. Scale **OPEN** | Not selected |
| D. Gel polymerisation, drying and grinding | Two lines of 60 kt/a, authorised but not shown running ([brief for #925](925-coagulants-flocculants.md)). Powder sold for soil [3, 10:48–52] | Covered by #925 |
| E. Aqueous dispersion in salt solution, no oil | Product with 25% polymer and 30 mol% acrylate, sold and applied to soil [3, 11:27–31]. Recipe and plant scale **OPEN** | Worth a second look, because it avoids the oil |
| F. Early conditioners such as Monsanto's Krilium | In use in the 1950s [1, 1:32–37]. Scale not researched | Historical |

**Why route A is the reference:**

- It has a complete charge list for an anionic grade inside the charge range for soil use.
- It has the largest documented batch.
- It adds a process type that the library does not have. Route D would not.

**What the scale evidence does not show.** No source links a named plant, a capacity and the soil grade. The 22.6 t
batch is the *calculated* sum of a recipe with less charge than the soil grade.

## Boundary

| Zone | Content |
| --- | --- |
| **In** | Acrylamide solution, acrylic acid, caustic soda, isoparaffinic oil, emulsifier, toluene, initiator, inverting surfactant, water, nitrogen, compressed air, electricity, cooling water |
| **Process** | Oil phase make-up, monomer neutralisation, emulsification, nitrogen purge, polymerisation, residual-monomer treatment, surfactant addition, filtration, packaging |
| **Out** | Packaged emulsion, purge gas with oil and toluene vapour, filter residue, cleaning waste |
| **Outside** | Manufacture of acrylamide and the other feeds, transport, dilution and injection at the farm, effects in soil |

## Process outline

The steps follow Example I of the patent, run in a 100 US gal reactor [2, 4:68–5:37]. The reference recipe, Example III,
was run in the same way [2, 5:70–71].

1. Dissolve the emulsifier in the oil and heat to 46 °C (115 °F) under nitrogen [2, 4:68–72].
2. Blend acrylamide, acrylic acid and water in a second tank. Add caustic soda to about pH 8.5 [2, 4:72–75].
3. Add the monomer solution to the oil. Purge with nitrogen for 30 minutes and add the initiator [2, 4:75–5:4].
4. Hold at 46–48 °C with jacket cooling. Short air injections stop the reaction when it runs too fast, and nitrogen
   restarts it [2, 5:4–20].
5. Finish at 54 °C (130 °F) [2, 5:26–30].
6. Lower the residual acrylamide ([below](#residual-acrylamide)).
7. Add the inverting surfactant, which makes the emulsion release its polymer in water [6, 4:23–28]. Cool, filter
   (**ASSUMED** step) and pack.

**Batch time.** In the patent's figure the fitted line for Example I reaches 100% after about 5.5 hours (our reading). The
last measured point is lower, at about 83% after 4.8 hours [2, figure]. The text claims complete conversion
[2, 5:30–33]. The end of the reaction is therefore not documented by data.

## Recipe and material balance

### Charge list from the patent

| Component | Example III, lb [2, 5:60–68] | kg per batch |
| --- | ---: | ---: |
| Isoparaffinic oil (Isopar M) | 580 | 263.1 |
| Sorbitan monostearate, emulsifier | 50 | 22.7 |
| Water | 815 | 369.7 |
| Acrylamide | 705 | 319.8 |
| Acrylic acid | 301 | 136.5 |
| Caustic soda, 50% | 334 | 151.5 |
| Toluene | 112 | 50.8 |
| AIBN initiator, 2,490 g | 5.5 | 2.5 |
| **Total** | **2,902.5** | **1,316.6** |

Checks (*calculated*, molar masses from [8]):

- **Caustic matches the acid:** 151.5 × 0.50 / 39.997 = 1.894 kmol, against 136.5 / 72.063 = 1.894 kmol.
- **Charge:** 1.894 / (1.894 + 4.499) = 29.6 mol%.
- **Polymer:** 319.8 + 1.894 × 94.044 = 497.9 kg, or 37.8% of the batch. The patent says "approximately 40%" solids
  [2, 5:71–72].

### Scaling to one tonne

The patent product has no inverting surfactant. We add **17.9 kg/t**, the share in another anionic emulsion: 44 parts in
2,452 [7, 11:46–52]. It equals 4.8% of the polymer. Good inversion often occurs at 1–10% [9, 5:5–6].

Scale factor: (1,000 − 17.9 + 0.3) / 1,316.6 kg = **0.7462**. The 0.3 kg is the nitrogen that AIBN releases.

Acrylamide is bought as a 50% solution, as in the [brief for #925](925-coagulants-flocculants.md). Its water replaces most
of the recipe water: 275.8 − 238.6 = 37.2 kg still has to be added.

| Per t of packaged emulsion | In, kg | Out, kg |
| --- | ---: | ---: |
| Acrylamide solution, 50% (238.6 kg pure) | 477.2 | |
| Acrylic acid | 101.9 | |
| Caustic soda, 50% | 113.0 | |
| Added water | 37.2 | |
| Isoparaffinic oil | 196.3 | |
| Toluene | 37.9 | |
| Sorbitan monostearate | 16.9 | |
| AIBN | 1.9 | |
| Inverting surfactant | 17.9 | |
| **In the product:** polymer, with any unreacted monomer | | 371.6 |
| Water | | 357.8 |
| Oil | | 196.3 |
| Toluene | | 37.9 |
| Emulsifier and inverting surfactant | | 34.8 |
| Initiator residue | | 1.5 |
| **To vent:** nitrogen from AIBN | | 0.3 |
| **Total** | **1,000.2** | **1,000.2** |

**Residual: 0.0 kg by construction.** Unrounded totals are 1,000.3 kg on both sides. The product is the sum of the charges,
so this checks our arithmetic and not a plant.

**Water:** 275.8 kg in the recipe, 56.5 kg with the caustic soda and 25.5 kg from neutralisation make 357.8 kg.

**ASSUMED simplifications:** no emulsion is lost, no oil or toluene evaporates, and acrylamide and acrylic acid react
completely. The balance also leaves out:

- **Filter residue and cleaning losses:** **OPEN**. Each 1% of lost emulsion raises all feeds by 1.0%.
- **Purge nitrogen:** **OPEN** per tonne. The patent prefers 1–5 volumes of inert gas per reactor volume to restart the
  reaction [2, 4:33–37].
- **Oil and toluene vapour** in the purge gas: **OPEN**.
- **Residual-monomer reagent:** **OPEN**.

### Sensitivity

The three acrylate recipes of the patent have the same charge but different strength. All rows use the same inverting
surfactant and complete conversion.

| Per t of emulsion | Polymer, kg | Acrylamide, kg | Acrylic acid, kg | Caustic 50%, kg | Oil + toluene, kg | Oil + toluene per t of polymer, kg |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **Example III, reference** | **371.6** | **238.6** | **101.9** | **113.0** | **234.2** | **630** |
| Example II [2, 5:40–48] | 329.3 | 211.6 | 90.2 | 100.4 | 247.0 | 750 |
| Example I [2, 4:58–66] | 290.7 | 186.7 | 79.7 | 88.5 | 258.8 | 890 |

**A stronger emulsion carries less oil per tonne of polymer.** Another patent gives 22–27% solids as the usual market range
and dilutes with a polymer-free emulsion to reach it [6, 4:20–24]. At 25% solids (**ASSUMED**), 1 t of sold product
would hold 673 kg of our reference emulsion.

## Residual acrylamide

**The reference recipe probably needs an extra step.** A producer patent puts acrylamide in finished emulsions at
500–1,000 ppm in general, and at 50–4,000 ppm overall [10, 5:13–17].

| Acrylamide left in the emulsion | Share of the polymer | Conversion of acrylamide |
| ---: | ---: | ---: |
| 1,000 ppm | 0.27% | 99.58% |
| 500 ppm | 0.13% | 99.79% |
| 186 ppm | 0.05% | 99.92% |

All shares and conversions are *calculated*. The 0.05% limit is met at 500 ppm if it refers to the product, but only at
186 ppm if it refers to the polymer.

**One documented remedy is the enzyme amidase,** which turns acrylamide into acrylic acid. In an example at 60 °C and
pH 8.35, acrylamide fell from 360 to about 90 ppm in 2 hours and below 10 ppm in 10 hours [10, 8:36–44]. Whether plants
use it is **OPEN**.

## Energy

| Item | Per t of emulsion | Status |
| --- | ---: | --- |
| Drying and grinding | None | This route has neither step |
| Electricity: stirring, emulsifying, pumping, cooling | – | **OPEN** |
| Heat to warm the charge to 46 °C | – | **OPEN**. Reaction heat may cover part of it |
| Heat of polymerisation, to be removed | About 400 MJ | *Calculated* |
| Heat of neutralisation, to be removed | At least 83 MJ | *Calculated* |

- **Polymerisation:** 4.77 kmol of monomer at about 20 kcal/mol (83.7 MJ/kmol) for acrylamide [11, 9:50–56]. Using the same
  value for the acrylate is **ASSUMED**.
- **Neutralisation:** 1.41 kmol of acrylic acid at more than 14 kcal/mol (58.6 MJ/kmol) [6, 4:60–61].
- **Cooling sets the batch time.** Without cooling, the charge would warm by about 157 K (*calculated*). This uses **ASSUMED** heat
  capacities of 4.18 (water), 1.5 (polymer) and 2.1 kJ/(kg K) (oil and surfactants).
- **Route B uses that heat instead.** It runs without cooling at 28–32% monomer [6, 4:7–9] and flashes off about 10% of
  the water [6, 4:12–14].

**Comparison with the powder, per tonne of polymer.** The [brief for #925](925-coagulants-flocculants.md) gives an upper value
of 11.5 GJ of gas per tonne of powder, which is 12.9 GJ per tonne of polymer. The emulsion avoids this gas but uses
630 kg of oil and toluene. Neither figure includes the burden of the feeds, so **this brief does not say which form is
better.**

## Library links

| Entry | Relation |
| --- | --- |
| `acrylic-acid-1` | **Direct feed,** 102 kg/t |
| `chlor-alkali-1` | **Direct feed** of 50% caustic soda, 113 kg/t |
| `acrylonitrile-1` | Feed of the missing acrylamide step |
| `aibn-1` | Initiator, 1.9 kg/t. Design brief only |
| `fatty-alcohol-ethoxylates-1` | Possible inverting surfactant, 17.9 kg/t. Ethoxylated alcohols are named for this use [7, 7:1–4]; whether this grade works is **OPEN**. Design brief only |
| `toluene-disproportionation-1` | Consumes toluene, so it is **not** a source |
| `linear-paraffins-1` | Makes straight-chain paraffins. Whether they can replace the branched oil is **OPEN** |

**Not in the library:** acrylamide, isoparaffinic oil, sorbitan monostearate.

## Hazards to address in a design

**Not assessed.** Starting points:

- **Runaway polymerisation.** The patent says that charges above 15% monomer cannot be controlled by normal plant cooling
  [2, 3:68–4:3]. The reference charge has 34.7% (*calculated*). The air injection is therefore a safety function.
- **Flammable liquids.** The oil has a flash point of at least 71 °C (160 °F) [2, 2:60–61]. The recipe also contains toluene
  and works with air injection. The flash point of the mixture and the vapour composition are **OPEN**.
- **Toxic monomer.** The US workplace limit for acrylamide is 0.3 mg/m³ with a skin notation, as an 8-hour average. For toluene it
  is 200 ppm [12, Tables Z-1 and Z-2].
- **Surfactant.** The patents use nonylphenol ethoxylates [6, 4:28–33; 7, 11:51]. Restrictions on them, and a
  substitute, are **OPEN**.
- **Oil and polymer in soil.** Breakdown, runoff and rules for polymers applied to land are **OPEN**.
- **Spills.** Wet polymer makes floors very slippery [4, p. 2].

## Open points

1. **Owner of the emulsion route:** #984 or #1146.
2. **A present-day soil grade** with data sheet: charge, molar mass, polymer content, residual acrylamide, type of oil.
3. **A recipe without toluene.** Here it amounts to 38 kg/t and probably serves as the solvent for the initiator
   (inferred). Route B uses a redox pair and a small amount of azo initiator [6, 3:37–54].
4. **Initiator amount.** The reference recipe has 0.55% AIBN on monomer. The same patent names 0.002–0.2% of the oil or
   monomer phase as advantageous [2, 2:67–69], and Example I has 0.10% on monomer.
5. **Plant capacity and yearly output** for any emulsion line, and the share sold for soil.
6. **Measured electricity, nitrogen, losses and vent emissions.**
7. **Residual-monomer step:** reagent, time and basis of the 0.05% limit.
8. **Route E** without oil: a recipe and a plant.

## Recommendation

**Keep P3.** Build route A at batch scale, starting from Example III with 1 t of packaged emulsion as the functional unit.
Report every result also per tonne of polymer. Treat the dry soil conditioner as a grade of the #925 process.

Do not promote the entry beyond concept until electricity, losses and the residual-monomer step have a source.

## Source register

All sources were read on 2026-12-29. Only facts and numbers are used, in our own words and tables. US patent text and
drawings are typically free of copyright under the USPTO terms of use; no copyright notice was seen on the pages read.

| # | Source | Used for | Reuse terms |
| ---: | --- | --- | --- |
| 1 | P. Whitwell, W. Griffin and P. Nichols, SPCM SA, [US 9,938,461 B2](https://patents.google.com/patent/US9938461B2/en), soil conditioning by aerial application, 10 April 2018. Cols. 1–4 | Use of the emulsion, packaging, history | US patent, see above |
| 2 | B. Vallino Jr and D. R. Anderson, Nalco Chemical Co., [US 3,767,629](https://patents.google.com/patent/US3767629A/en), use of air to control polymerization, 23 October 1973. Page scans of the figure and cols. 1–6 | Reference recipe, batch size, conditions | US patent, see above |
| 3 | C. Lecointe, SPCM SA, [US 10,160,908 B2](https://patents.google.com/patent/US10160908B2/en), method of soil conditioning, 25 December 2018. Cols. 7–12 | Sold powder and dispersion grades | US patent, see above |
| 4 | USDA Natural Resources Conservation Service, [Conservation Practice Standard 450, Anionic Polyacrylamide Application](https://mostcenter.umd.edu/sites/default/files/resources/file/USDA%20PAM%20FAQ%202011.pdf), New Mexico edition, June 2011, copy at the University of Maryland. Whole document | Product limits | US federal work, public domain in the USA |
| 5 | Georgia Environmental Protection Division, [application review TV-503345, SNF Riceboro](https://epd.georgia.gov/document/document/tv503345-narrative/download), application received 13 October 2020. Pp. 3, 12 and 13 | Commercial emulsion lines | State document, no open licence found; facts only |
| 6 | J. Kane and J. F. Durham III, Technology Investment & Development LLC, [US 9,434,793 B1](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9434793), continuous adiabatic inverse emulsion polymerization, 6 September 2016. Cols. 3–10 | Route B, finishing, heat of neutralisation | US patent, see above |
| 7 | J. J. Santini and N. A. Yankie, Cytec Technology Corp., [US 5,548,020](https://patents.google.com/patent/US5548020A/en), stabilized polyacrylamide emulsions, 20 August 1996. Cols. 7–8 and 11–12 | Route C, surfactant amount | US patent, see above |
| 8 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, function `molecular_weight` | Molar masses | MIT |
| 9 | D. R. Anderson and A. J. Frisque, Nalco Chemical Co., [US Re. 28,474](https://patents.google.com/patent/USRE28474E/en), rapidly dissolving water-soluble polymers, 8 July 1974. Cols. 3–8 | Range of inverting surfactant | US patent, see above |
| 10 | R. L. Wetegrove and R. W. Kaesler, Nalco Chemical Co., [US 4,742,114](https://patents.google.com/patent/US4742114A/en), water-in-oil emulsions of amidase, 3 May 1988. Cols. 1, 5–8 | Residual acrylamide | US patent, see above |
| 11 | Y.-L. Fan, G. L. Brode and M. R. Rosen, Union Carbide Corp., [US 4,618,647](https://patents.google.com/patent/US4618647A/en), 21 October 1986. Cols. 9–10 | Heat of polymerisation | US patent, see above |
| 12 | [29 CFR 1910.1000](https://www.govinfo.gov/content/pkg/CFR-2023-title29-vol6/xml/CFR-2023-title29-vol6-sec1910-1000.xml), Tables Z-1 and Z-2, 2023 edition | Workplace limits | US federal regulation, public domain |

**Not read, no value used.** The [publication linked in the issue](https://my.ucanr.edu/repository/fileAccessPublic.cfm?fn=ca609p6-176172.pdf#page=1)
(its server did not answer), the NRCS editions of 2020 and 2026 (access refused), and the Ullmann article "Fertilizers, 3.
Synthetic Soil Conditioners" (a lead from the issue only).

**Library data:** [brief for #925](925-coagulants-flocculants.md) for the powder route, CC BY 4.0, ChemE-as-Code process-library.
