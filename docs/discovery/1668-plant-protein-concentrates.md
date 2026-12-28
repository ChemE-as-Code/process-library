# Plant protein concentrates and isolates

**Reference case proposed for [#1668](https://github.com/ChemE-as-Code/process-library/issues/1668)**: soy protein isolate from purchased, defatted white flakes, by alkaline extraction, isoelectric precipitation, neutralisation and spray drying. Oil extraction stays outside the boundary. Parent trackers are #306 and #174.

This is an unreviewed brief. No process ID, tier or maturity is claimed. Numbers in parentheses such as (1) point to the source register. Every value without a source is **ASSUMED**, *calculated* here, or **OPEN**.

## Reference case and variants

Soy isolate is chosen for three reasons:

- An open FAO bulletin (1) describes the whole process with yields and losses, and two patents (2, 3) give independent yields. No comparable open plant balance was found for the other families.
- It contains every wet step that a legume isolate needs, so the flowsheet can be reused.
- Its main feed comes from a crush step that the library already treats, so the overlap can be settled now.

| Variant | Difference from the reference train |
| --- | --- |
| Soy flour | Milling of the flakes only; no extraction |
| Soy concentrate, aqueous ethanol | Sugars are washed out and the protein stays in the flakes. Adds solvent recovery and desolventising; no precipitation |
| Soy concentrate, acid wash | Same principle with water at about pH 4.2–4.5 (1); no solvent, but a dilute whey |
| Soy concentrate, heat and water wash | Protein is made insoluble by moist heat, then washed with hot water (1) |
| Pea or faba concentrate | Dry route: dehulling, fine milling and air classification, with a starch-rich co-product (4, 5) |
| Pea or faba isolate | No oil extraction. Starch and fibre are removed after alkaline extraction; the rest follows the reference (4, 5) |
| Vital wheat gluten | Flour is hydrated and worked, and starch is washed out of the gluten (6). Gluten drying must keep its elasticity. Enzymatic modification or heat coagulation of the soluble protein is optional (#1668) |
| Potato protein | Heat coagulation from the fruit water of a starch plant, then washing and spray drying (#1668) |

Texturising by extrusion is a downstream step for any soy variant and is excluded. Leaf protein and microalgae are out of scope.

**Boundary decisions**

- **Oil extraction: outside.** White flakes are a purchased feed. Crushing serves the oil and meal markets and already has an open activity in the library.
- **Starch process: outside** for the potato variant, which takes the fruit water at the starch plant's fence. For wheat, starch and gluten leave the same washing step, so an entry would have to include that step or model both products together. This belongs with [#725](https://github.com/ChemE-as-Code/process-library/issues/725).

## Basis and gate

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 t packed isolate powder at the gate | Choice |
| Grade | Neutralised (sodium) soy protein isolate, food grade | Choice |
| Protein | 91% of dry matter, N × 6.25 | **ASSUMED**, one point above the 90% that Codex requires of an isolate (7) |
| Moisture | 5% | **ASSUMED**; a patent gives 4–6% (2), and Codex allows at most 10% (7) |
| Ash, crude fibre | At most 8% and 0.5% of dry matter | Codex (7) |
| Solubility, trypsin inhibitor, microbiology | **OPEN** | Set by the buyer |
| Feed | Dehulled, defatted, edible-grade white flakes with high protein solubility | Required for yield (1) |
| Feed composition | 50% protein in dry matter, 7% moisture | **ASSUMED**; see the check below |
| Capacity | 10,000 t/a in 8,000 h/a, or 1.25 t/h | **ASSUMED** |
| Geography | Generic European site | **ASSUMED** |

**Inside:** flake receipt, extraction, residue separation and drying, precipitation, curd washing, neutralisation, heat treatment, spray drying, packing and cleaning in place. **Outside:** farming, crushing, hexane recovery, supply of acid and caustic, steam and power supply, wastewater treatment, texturising and food formulation.

**Protein content is the purchasing criterion.** Codex separates soy flour (50 to below 65%), concentrate (65 to below 90%) and isolate (90% or more), all on dry matter (7). Other vegetable protein products need at least 40% (8). The nitrogen factor must be stated. The pea data in (4) use 5.52 instead of 6.25, so its 78.8% pea isolate would read about 89% on the Codex basis (*calculated*).

**Antinutritional factors are a specification constraint.** Codex asks that trypsin inhibitor and similar factors be controlled for the intended use, with any limit set on the finished product (7). Heat destroys them but also makes protein insoluble, and insoluble protein is not extracted. The heat step therefore goes after precipitation, not into the feed. Its temperature and time are **OPEN**.

## Unit operations

The extraction medium is **water with sodium hydroxide**.

1. **Extraction.** Flakes are stirred in warm alkaline water. Usual practice is pH 7.5–9.0, 10–20 parts of liquid per part of flakes and probably about one hour (1). Stronger alkali extracts more protein but damages it.
2. **Residue separation.** Decanters, then centrifugal clarification. Fines left in the extract lower the purity of the product (1).
3. **Residue pressing and drying** to a feed or fibre co-product.
4. **Precipitation** with acid at about pH 4.5 (1). Hydrochloric acid is the reference choice (2).
5. **Curd separation and washing.** The whey leaves here with sugars, salts and acid-soluble protein.
6. **Neutralisation** to about pH 7 with sodium hydroxide (2).
7. **Heat treatment**, for hygiene and antinutritional factors.
8. **Spray drying.** A patent quotes inlet air near 157 °C and outlet air near 86 °C (2).
9. **Packing**, with dust collection.

No reaction stoichiometry applies: protein is dissolved and precipitated, not converted. The only defined reaction is NaOH + HCl → NaCl + H2O, which gives 1.46 kg of salt per kg of NaOH neutralised (*calculated*). Salt left in the curd counts against the ash limit and lowers the protein content.

**Ethanol route, if a concentrate is wanted.** About 60 wt% alcohol is best, and typically 750 kg of concentrate come from 1 t of flakes (1). Alcohol is evaporated from the extract, rectified and recycled; the flakes are desolventised. The solubles leave as molasses at about 50% solids, which avoids the dilute whey. **Solvent loss is OPEN**: no open figure was found, and it must be a named emission and make-up stream. The hexane loss limits below do not apply to it.

## Overlap with the library

Searches of `coverage.yaml`, `chemicals/chemicals.yaml` and the process list found no protein ingredient made from plants.

| Record | Relation |
| --- | --- |
| `soybean-oil-refined` in `lci/open/soybean-oil.yaml` (#1804) | **Already carries farming and the crush step**, allocated by mass: 20.6% to oil and 79.4% to meal. It delivers oil only; the meal share is not available as a product |
| `soybean-meal` in `lci/open/coverage/candidates.yaml` | Listed as uncovered. This is the missing feed supplier |
| `biodiesel-1`, `epoxidized-soybean-oil-1` | Use the refined oil. They share the bean with this process but no unit |
| `bioethanol-1` | Its DDGS (`ddgs`) is a neighbouring protein feed, not an ingredient. Possible ethanol supplier for the concentrate variant, subject to food grade |
| `l-lysine-1` | Feed amino acid by fermentation. No shared step except evaporation and drying |
| `starch-maize-wet-milling` in `lci/open/chemicals-organics-b3.yaml` | Maize starch with its gluten co-product uncredited. Not a source of wheat gluten |
| `utility-wwtp`, `anaerobic-wastewater-pretreatment-1` | Effluent partners; see the whey below |
| `chlor-alkali-1`, `hydrogen-chloride-1` | Possible caustic and acid suppliers. Food-grade quality is not confirmed |
| [#725](https://github.com/ChemE-as-Code/process-library/issues/725) starch, [#980](https://github.com/ChemE-as-Code/process-library/issues/980) feed | Host of the wheat and potato variants; outlet for the residue |
| [#1239](https://github.com/ChemE-as-Code/process-library/issues/1239) single-cell protein, [#1017](https://github.com/ChemE-as-Code/process-library/issues/1017) gelatin | Other protein sources. Relation taken from #1668, not read |

**Avoiding double counting.** A protein entry must not contain beans, hexane or crushing energy. It should buy flakes from a meal activity that takes the other 79.4% of the same crush. That activity does not exist and needs its own issue. Under the mass rule, 1 kg of meal carries the burden of 5.2 × 0.206 = 1.07 kg of beans, or 0.34 kg CO2e of farming without land-use change (*calculated* from the figures in the oil activity). Two corrections would be needed: white flakes are flash desolventised rather than toasted (1), and dehulling creates a hull stream.

## Balance per tonne of product

*Calculated* here. The inputs are:

| Input | Value | Basis |
| --- | --- | --- |
| Protein extracted from the flakes | 75% | **ASSUMED** |
| Extracted protein kept through precipitation and washing | 83% | **ASSUMED**. Overall recovery is 62.25%, close to the 62% a patent gives for conventional isolate (2) |
| Dry matter leaving in the whey | 25% of the feed | (1) |
| Dry matter in the residue | By difference | |
| Extraction water | 10 kg per kg of flakes | Low end of the range in (1) |
| Curd wash and dilution water | 8 t | **ASSUMED** |
| Pressed residue | 25% dry matter | **ASSUMED** |
| Dried residue | 10% moisture | **ASSUMED** |
| Slurry to the spray dryer | 15% dry matter | **ASSUMED** |

| Dry matter, kg | Protein | Other | Total | Share of feed |
| --- | ---: | ---: | ---: | ---: |
| **In: white flakes** | **1,388.8** | **1,388.8** | **2,777.5** | **100%** |
| Isolate | 864.5 | 85.5 | 950.0 | 34.2% |
| Extraction residue | 347.2 | 785.9 | 1,133.1 | 40.8% |
| Whey | 177.1 | 517.3 | 694.4 | 25.0% |
| **Out** | **1,388.8** | **1,388.7** | **2,777.5** | **100%** |

The non-protein matter leaves mainly with the residue (57%) and the whey (37%); 6% stays in the product.

| Total mass, kg | In | Out |
| --- | ---: | ---: |
| White flakes, 7% moisture | 2,986.6 | |
| Process water | 37,865.7 | |
| Isolate, 5% moisture | | 1,000.0 |
| Dried residue, 10% moisture | | 1,259.0 |
| Whey | | 29,986.4 |
| Water evaporated from the residue | | 3,273.5 |
| Water evaporated in the spray dryer | | 5,333.3 |
| **Total** | **40,852.3** | **40,852.2** |

The balance closes to rounding. Acid, caustic and the salt they form are left out because their doses are **OPEN**. Cleaning water is also excluded.

### Checks against the sources

- **Feed demand.** The result is 2.99 t of flakes per tonne. FAO states nearly 3 t (1). A patent example obtained 3.2 kg of isolate from 10 kg of flakes (3), or 3.1 t/t.
- **Residue.** The 40.8% found by difference agrees with FAO's 40% (1). This is not a fully separate check, because the whey share also comes from FAO and the three fractions add to 100%.
- **Whey strength.** The 2.3% solids found here lies in FAO's range of 1–3% (1).
- **The FAO figures do not all fit one feed.** FAO puts 75% of the protein in the product, with 40% of the solids in the residue and 25% in the whey. The remaining 35% of solids at 91% protein would need a feed of only 42% protein. FAO itself gives about 55% as the maximum for defatted flour, and 59% in another table. This is why the base uses the patent's lower recovery and 50% feed.

| Case | Protein recovery | Feed protein | Flakes, t/t | Residue, kg dry | Whey, kg dry |
| --- | ---: | ---: | ---: | ---: | ---: |
| Base | 62.25% | 50% | 2.99 | 1,133 | 694 |
| Richer flakes | 62.25% | 55% | 2.72 | 944 | 631 |
| FAO recovery, richer flakes | 75% | 55% | 2.25 | 622 | 524 |
| Poor extraction (70% × 80%) | 56% | 50% | 3.32 | 1,366 | 772 |

Flake demand varies by almost half between cases. Recovery and feed protein are therefore the first data to obtain.

**Concentrate check.** At 750 kg per tonne and no protein loss, flakes with 50% protein give a concentrate of 67%. That meets the Codex minimum of 65%, but the 70% trade definition quoted in (1) needs at least 52.5% in the feed.

## Co-products and allocation

| Stream | Proposal |
| --- | --- |
| Meal and oil | Settled outside the boundary, in the crush activity |
| Extraction residue | Co-product: dried and sold as feed or fibre (1). It holds 31% protein in dry matter |
| Whey | Waste to treatment, inside the producer's burden. No use or credit is assumed |
| Starch (legume, wheat) | Co-product of the variant; needs its own allocation |
| Potato fruit water | For the starch plant it is a waste or a low-value stream. Its status must match what the starch entry assumes |

[`docs/system-model.md`](../system-model.md) asks for subdivision first, then a clear physical relationship, then mass allocation unless the price ratio of the co-products is above 5, where economic allocation applies. Residue drying can be subdivided. For the shared steps, **mass on dry matter is the provisional default**, but it may not survive a price check:

- Mass gives only 46% of the shared burden to the isolate, because the residue is heavier.
- FAO reports isolate at five to seven times the price of defatted flour (1). If the residue sells below flour, the ratio exceeds 5 and the rule switches to economic. At a ratio of exactly 5 the isolate would take 81%, and at 10 it would take 89% (*calculated*).

A later entry therefore needs current prices of both products from one source and year. A protein-based split would be a deviation and needs a stated reason.

## Utilities and wastes

Values below are *calculated* from the balance and the equipment figures in (4), Table 2. They are not plant data.

| Duty | Estimate per tonne | Status |
| --- | --- | --- |
| Spray drying | 25.6 GJ fuel | 5.33 t of water at 4.8 MJ/kg |
| Residue drying | 14.1 GJ fuel | 3.27 t of water at 4.3 MJ/kg, for a pneumatic ring dryer; suitability for this residue is **ASSUMED** |
| Extraction heating, heat treatment | **OPEN** | Depends on temperature and heat recovery |
| Electricity | **OPEN** | Decanters, separators, pumps and dryer fans; no open value for a soy plant found |
| Acid, caustic, cleaning chemicals | **OPEN** | |
| Cooling, cleaning water | **OPEN** | |

**The dryer feed sets the heat demand.** Spray-drying fuel falls to 18.0 GJ/t at 20% dry matter and rises to 33.2 GJ/t at 12%. The solids limit of the neutralised slurry is needed before any energy figure is used.

**Whey is the main waste.** Each tonne of isolate gives about 30 t.

- Its oxygen demand is about 0.85 t COD, or 28 kg/m³. This takes protein at 1.5 kg COD/kg (**ASSUMED**) and all other solids as sucrose, so it is an upper estimate because ash is included. Its nitrogen is about 28 kg.
- This is about five times the COD of the brewery wastewater in `anaerobic-wastewater-pretreatment-1` (5.34 kg/m³) and far above the influent of `utility-wwtp` (0.381 kg/m³). Neither can be linked per m³ without correction. Pretreatment followed by aerobic polishing is the likely route.
- Evaporating it to 50% solids would remove 28.6 t of water. At 0.8 MJ/kg (4) that is about 23 GJ, nearly as much as spray drying the product. FAO also judges whey concentration too costly (1).

**EU limits to carry forward** (9): dust from drying starch, protein and fibre at below 2–5 mg/Nm³ for new plants. This limit sits in the starch section, so it applies to the wheat and potato variants; whether it applies to a stand-alone soy plant is **OPEN**. For the crusher outside the boundary, hexane loss is 0.3–0.55 kg per tonne of soybeans.

**Hazards.** Dust explosion in milling, drying and packing; soy and wheat gluten allergens; hot caustic and acid in cleaning; microbial growth in warm protein liquids. The ethanol variant adds a flammable solvent.

**Materials and model.** Food-contact stainless steel is **ASSUMED**; the grade depends on chloride from the acid. A first model can use protein, soluble carbohydrate, insoluble fibre, ash and water as lumped components with fixed splits. A solubility curve against pH would be needed to predict yield. Vapour-liquid data matter only for the ethanol variant.

## Gaps and next deliverable

1. Protein recovery and feed protein from one plant or pilot run.
2. Solids content of the dryer feed and the pressed residue.
3. Acid and caustic doses, and the resulting ash.
4. Electricity and steam for a soy isolate plant.
5. Whey analysis: COD, nitrogen, phosphorus and salt.
6. Prices for the allocation check.
7. A soybean meal or white flake activity that matches the oil activity.

**Benchmark.** The pilot data set behind (5) covers one faba bean isolate from 117.6 kg of beans with measured masses. It could test the wet train, but its energy figures were calculated rather than measured, its dryer had no pre-concentration, and its files were not opened here.

**Next step: a block flow diagram** of the soy isolate case with the residue, whey and cleaning streams. A balanced PFD should wait for items 1–3. Reviewers should first confirm the soy choice, the purchased-flake boundary and the capacity. No 3D work is proposed.

## Source register

All links were accessed on 2026-12-28.

1. Z. Berk, *Technology of production of edible flours and protein products from soybeans*, FAO Agricultural Services Bulletin 97, 1992. Read: [chapter 3](https://www.fao.org/4/t0532e/t0532e04.htm) (desolventising part), [chapter 4](https://www.fao.org/4/t0532e/t0532e05.htm) (composition and quality), [chapter 5](https://www.fao.org/4/t0532e/t0532e06.htm) (concentrates) and [chapter 6](https://www.fao.org/4/t0532e/t0532e07.htm) (isolates). The web edition has no page numbers. FAO copyright: facts only. The yields are over 30 years old.
2. Iowa State University Research Foundation, [US 5,936,069 A](https://patents.google.com/patent/US5936069A/en), 1999. Read: background on conventional concentrates and isolates, and Example 1. Its figures for conventional isolate (33% of solids, 62% of protein) are the patent's comparison, not its own test. Patent text, facts only.
3. Ajinomoto, [US 4,113,716 A](https://patents.google.com/patent/US4113716A/en), 1978. Read: description and Examples 1 and 2. The flakes had been denatured and then heat treated, so the yield is supporting evidence only. Patent text, facts only.
4. A. Lie-Piang, N. Braconi, R. M. Boom and A. van der Padt, [Journal of Cleaner Production 292 (2021) 126046](https://edepot.wur.nl/541851), CC BY 4.0. Read: sections 2 and 3, Tables 1 and 2 (p. 3). Pea and lupine, not soy. The energy figures are taken there from earlier literature.
5. F. Guyomarc'h et al., [Data in Brief, 2025, 112247](https://doi.org/10.1016/j.dib.2025.112247), CC BY 4.0. Article text read; [data set](https://doi.org/10.57745/0G65L7) not opened. Its background uses licensed databases, so impact results must not be copied.
6. US Code of Federal Regulations, [21 CFR 184.1322](https://www.ecfr.gov/current/title-21/section-184.1322), wheat gluten. US government work, public domain.
7. Codex Alimentarius, [CODEX STAN 175-1989](https://www.fao.org/input/download/standards/325/CXS_175e.pdf), soy protein products, sections 2 and 3. FAO/WHO copyright: facts only. A search result mentions a 2019 amendment that the file read does not show; check the current text before using the limits.
8. Codex Alimentarius, [CODEX STAN 174-1989](https://www.fao.org/input/download/standards/324/CXS_174e.pdf), vegetable protein products, sections 2 and 3. As 7.
9. European Commission, [Implementing Decision (EU) 2019/2031](https://www.legislation.gov.uk/eudn/2019/2031/pdfs/eudn_20192031_adopted_en.pdf), food, drink and milk industries, OJ L 313, 4.12.2019, sections 10.4 and 12.3, Tables 22 and 27. Facts only. The full reference document (JRC118627) could not be downloaded and was not read.

**Scope pointer, no values used:** [Proteins, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a22_289), original edition, sections 2.1, 2.2 and 2.4, pp. 381–396. #1668 reports it as read; it was not accessed for this brief. All rights reserved.

**Library records**: the files named above, as of this brief. Data under CC BY 4.0.
