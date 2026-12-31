# Polyhydroxyalkanoates: PHBH from plant oil by fermentation and aqueous recovery

[Issue #1356](https://github.com/ChemE-as-Code/process-library/issues/1356) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) · priority P3

**Unreviewed discovery brief.** No process ID is reserved. Calculation maturity and review are not assessed. Sources were
read on 2026-12-31.

**Recommendation: model one grade — Kaneka's rigid PHBH grade of KANEKA Biodegradable Polymer Green Planet™ — made by
aerobic fermentation of plant oil and recovered without an organic solvent, and keep the priority at P3.** The family
(PHB, PHBV, PHBH, mcl-PHA, mixed-culture PHA) is too wide for one entry; this brief selects the single grade whose
producer, site and route can be named from public releases.

**What the evidence supports:**

- **Producer, site and scale: good for 5,000 t/a.** Kaneka completed a 5,000 t/a PHBH plant at its Takasago
  Manufacturing Site in December 2019 [1]. A February 2022 release states a decision to build a 15,000 t/a plant at the
  same site, for a total of 20,000 t/a, with operations planned from January 2024 [2].
- **Route: good in outline.** Plant oils or waste cooking oil, microbial accumulation of the polymer inside the cells,
  then a water-based extraction and purification without harsh chemicals, drying and granulation [3].
- **Numbers: weak.** No plant yield, titre, cell dry weight or energy figure is published by the producer. The yield on
  substrate and the PHA content of the cells in this brief are **ASSUMED**, bracketed by the laboratory ranges we could
  read [7, 8].
- **The grade code is unverified.** Kaneka's own readable pages and brochure name rigid and flexible grades but no grade
  codes [3]. Third-party catalogue listings for codes such as X131A sit behind a login, so the code stays **OPEN**.

**Headline figures, per 1 t of dried polymer** (*calculated* in [Mass balance](#mass-balance), on **ASSUMED** yields):
1,528 kg of plant oil, 2,107 kg of oxygen (about 9.1 t of air), 1,483 kg of biogenic CO₂, about 34 m³ of process water
and 1.43 t of dry cells harvested.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated*
marks our arithmetic, and **OPEN** marks what we could not source. Tonnes are metric.

## Which product, and which grade?

"Polyhydroxyalkanoates" is a polymer family, not a product. The issue asks for one named grade.

| Candidate | Producer and evidence | Decision |
| --- | --- | --- |
| **PHBH, P(3HB-co-3HHx), rigid grade of Green Planet™** | Kaneka, Takasago, Japan. 5,000 t/a plant completed 2019 [1]; 15,000 t/a addition decided 2022 [2]; feedstock, aqueous recovery and copolymer structure stated by the producer [3] | **Selected** |
| PHBV, P(3HB-co-3HV) | Tianan Biologic (Ningbo). Capacity and route appear only in trade and catalogue listings that we could not read | Rejected for now: producer evidence not read |
| PHB homopolymer | Several laboratory and pilot producers; the readable laboratory work uses it as the reference polymer [7] | Rejected: no named commercial grade reached |
| Mixed-culture PHA from waste streams | Pilot acidogenic fermentation of a food by-product (issue comment, [9]) | Rejected: a second brief. No polymer recovery and no commercial grade |
| mcl-PHA | Laboratory strains on oils | Rejected: no commercial grade reached |

**Why PHBH.** It is the only candidate for which the producer itself publishes a site, a capacity, a feedstock class and
the recovery principle. The 3HHx comonomer is also what makes the grade processable: the producer states that including
3HH widens the safe processing window compared with more crystalline PHAs [3].

### Product definition

**Functional unit: 1 t of dried, granulated polymer at the plant gate** (compounding and additives excluded).

| Property | Reference case | Basis |
| --- | --- | --- |
| Chemistry | Random copolymer of 3-hydroxybutyrate (3HB) and 3-hydroxyhexanoate (3HH) | Producer's description [3] |
| 3HH content | 6 mol% | **ASSUMED** for a rigid grade; the producer publishes no value [3] |
| Density | About 1.20 g/cm³ | Producer's typical values, grade-dependent [3] |
| Melting point | About 123–145 °C across grades | Same [3] |
| Elongation at break | 10–300% across grades | Same [3] |
| Heat distortion | 80–110 °C across grades | Same [3] |
| Polymer purity | 99.5 wt%, the rest residual cell material | **ASSUMED**, with the producer's patent target of at least 99% purity [5] |
| Bio-based carbon | 100% biogenic | Producer's statement, plant oils and waste cooking oil [1, 3] |
| Residual moisture | Not counted | **ASSUMED** dried below 0.5 wt%; the real figure is **OPEN** |

Grade-level data sheets (melt flow rate, exact 3HH content, additive package) are available from the producer on request
only [3], so they are **OPEN** here.

## Deployment evidence

| Item | Evidence | Date | Status |
| --- | --- | --- | --- |
| 5,000 t/a PHBH plant, Takasago Manufacturing Site (Japan) | Producer's completion release: construction finished, ceremony held 17 December 2019, about ¥2.5 billion, a five-fold increase of the previous capacity [1] | 19 Dec 2019 | **Commercial scale confirmed by the producer** |
| 15,000 t/a additional plant at the same site, 20,000 t/a in total | Producer's investment release: about ¥15 billion, start of operations planned January 2024 [2] | 7 Feb 2022 | **Plan only.** No completion or start-up release was found |
| Production at Takasago since 2011 | Producer's European site calls the Takasago output "pilot production" with 5,000 MT/y capacity [4] | Read 2026-12-31 | Inconsistent with [1]'s "plant"; the wording difference is **OPEN** |
| Waste cooking oil as feedstock | Producer states plant oils **and** waste cooking oils as current feedstocks [3]; a separate producer page calls the used-cooking-oil technology a demonstration [4] | Read 2026-12-31 | **Mixed.** Which oil the Takasago plant actually runs on is **OPEN** |
| CO₂ + H₂ route | Named by the producer as under development [3] | Read 2026-12-31 | Not deployed |
| Certifications | Marine biodegradation certificate from 2017 (TÜV Austria), industrial and home compost marks, and food-contact listings in the EU, Japan and the US [1, 3] | 2017 onwards | Confirmed by the producer; the certification bodies' own records were not read |

**The route is confirmed at commercial scale only at the 5,000 t/a level, and only on the producer's own word.** No
permit, inspection record or third-party plant report was reached. Whether the 20,000 t/a total exists today is **OPEN**;
this is the single biggest reason to leave the issue at P3.

## Boundary

| Group | Items |
| --- | --- |
| **Purchased** | Refined plant oil or treated waste cooking oil, ammonia (nitrogen source), mineral salts, sodium hydroxide, surfactant, enzyme, process water, electricity, steam |
| **Free inputs** | Air (oxygen for the aerobic fermentation) |
| **Inside** | Medium make-up and sterilisation, seed train, fed-batch fermenter with oil feed, cell concentration (centrifuge), high-pressure disruption with alkali, enzyme and surfactant polishing, water washing, dewatering, drying and granulation |
| **Leaving** | Dried polymer granulate, fermenter off-gas with biogenic CO₂, spent broth and wash water with the cell residue, dryer vapour |
| **Outside, upstream** | Oilseed farming and oil refining, collection and pretreatment of used cooking oil, ammonia and caustic soda production, steam raising and the grid |
| **Outside, downstream** | Compounding and additives, converting (film, injection, foam beads), wastewater treatment, end-of-life composting or digestion |

**Biogenic carbon is not credited here.** The CO₂ released by the fermentation is biogenic, and so is the carbon stored
in the polymer; the accounting convention has to follow the library's rules (ADR 0052), not this brief.

## Process chain

1. **Medium preparation and sterilisation.** Mineral salts, a nitrogen source and water. Scale, batch sizes and
   sterilisation duty are **OPEN**.
2. **Seed train.** Not described by any source read. **OPEN**.
3. **Fermentation.** Aerobic, fed-batch, with oil fed during the run. The readable laboratory work feeds the oil after an
   initial growth phase and runs 72–133 h at 30 °C and pH 6.5–6.8 [7, 8]. Growth first, then polymer accumulation when a
   nutrient becomes limiting; the producer states only that the microorganisms accumulate PHBH inside the cells [3].
4. **Cell concentration.** Centrifugation of the broth to a suspension that the recovery step can handle. The producer's
   patents prefer a cell suspension of at most 500 g dry cells/L, more usefully 80–300 g/L [5], and their examples run at
   50 g/L [6].
5. **Disruption with alkali.** Physical disruption of the suspension (high-pressure homogeniser or mill) with alkali
   added under pH control — sodium hydroxide, sodium carbonate or potassium hydroxide — at pH 9–13.5 and 20–40 °C
   [5, 6]. One patent example holds pH 11.8 for 1 h, then passes the suspension through a high-pressure homogeniser at
   7,000 psi (about 48 MPa), and reports 99% purity with the molecular weight falling from about 1,000,000 to
   870,000 [6].
6. **Polishing with enzyme and surfactant.** A protease and a surfactant, each preferably 0.001–10 parts per 100 parts of
   polymer, at 20–50 °C for 0.5–2 h [5].
7. **Washing and dewatering.** Water washes, then filtration or centrifugation.
8. **Drying and granulation** [3].

**No organic solvent is used.** The producer states a completely aqueous purification [3], and neither patent example
uses hypochlorite [5, 6]; alcohol appears only as a washing or agglomeration aid in the patents [5]. This is the
important difference from the laboratory route, where the polymer is dissolved in chloroform and precipitated with
methanol — 100 mL of chloroform per g of dry cells in one 70 L study [8]. **A chloroform route must not be used as the
proxy for this grade.**

## Reaction basis

Fermentation is written as one lumped conversion of oil to polymer, residual cell mass, CO₂ and water:

> oil + O₂ + NH₃ → PHBH + residual cell mass + CO₂ + H₂O

| Item | Value | Basis |
| --- | --- | --- |
| Oil as a molecule | Triolein, C₅₇H₁₀₄O₆, 885.45 g/mol | **ASSUMED** stand-in for a refined plant oil or treated used cooking oil |
| Polymer repeat unit | 87.77 g/mol at 6 mol% 3HH | *Calculated* from C₄H₆O₂ (86.09) and C₆H₁₀O₂ (114.14) |
| Residual cell mass | CH₁.₈O₀.₅N₀.₂, 24.63 g per C-mol | **ASSUMED** standard biomass formula; no analysis was read |
| **Yield of polymer on oil** | **0.70 kg/kg over the whole run** | **ASSUMED**; see below |
| **PHA content of the dry cells at harvest** | **75 wt%** | **ASSUMED**; see below |
| Recovery of the polymer from the cells | 93% | **ASSUMED**, inside the patent target of at least 90% [5] |
| Nitrogen source | Ammonia | **ASSUMED**; the laboratory work uses urea [7, 8] |

**Why these two assumptions, and how far they can be trusted.**

| Figure | What we could read | Our choice |
| --- | --- | --- |
| Yield on substrate | 0.16–0.18 g PHA per g of carbon source in a 2 L fed-batch on soybean oil with fructose, where the denominator is not defined [7]. No yield is reported for the 70 L palm-kernel-oil run [8] | **0.70 kg/kg ASSUMED**, well below the carbon-limited maximum of 1.37 kg/kg (*calculated* from the carbon contents) and above the laboratory figures, which include unconsumed oil |
| PHA content of cells | 56 ± 5 wt% in a 70 L batch on crude palm kernel oil [8]; about 69–71 wt% in a 2 L fed-batch on soybean oil (*calculated* from the reported cell dry weight and polymer concentration) [7] | **75 wt% ASSUMED** for an industrial fed-batch |
| 3HH content | 2 mol% in the 70 L run [8]; 3.5 and 5.9 mol% in the 2 L runs [7] | **6 mol% ASSUMED** for a rigid grade |

A figure of 0.8 g PHB per g of waste cooking oil with 135 g/L of cells appears in search-engine summaries of a 2022
*Biotechnology Reports* article, but every route we tried to the article itself was refused (403 or a captcha), so it is
**not used here** and is listed under [what we could not reach](#not-reached).

## Mass balance

**Basis: 1,000 kg of dried polymer granulate** = 995 kg of polymer + 5 kg of residual cell material.

Chain of the solids (*calculated*):

- Polymer that must be present in the cells: 995 / 0.93 = **1,069.9 kg**.
- Dry cells at harvest, at 75 wt% polymer: 1,069.9 / 0.75 = **1,426.5 kg**, so **356.6 kg** of residual cell mass.
- Oil, at 0.70 kg of polymer per kg of oil: 1,069.9 / 0.70 = **1,528.4 kg**.

Element closure of the fermentation (*calculated*, per 1,000 kg of product):

| Element | In | Out | Residual |
| --- | --- | --- | ---: |
| Carbon | 98.39 kmol in the oil | 50.22 kmol in the polymer + 14.48 kmol in the cell mass + 33.69 kmol as CO₂ | 0.00 |
| Hydrogen | 179.52 kmol in the oil + 8.69 kmol in the ammonia | 76.06 + 26.07 kmol in the solids + 86.08 kmol in the water formed | 0.00 |
| Oxygen | 10.36 kmol in the oil + 131.68 kmol as O₂ (65.84 kmol of O₂) | 24.38 + 7.24 kmol in the solids + 67.38 kmol in CO₂ + 43.04 kmol in the water formed | 0.00 |
| Nitrogen | 2.90 kmol as ammonia | 2.90 kmol in the cell mass | 0.00 |

So the fermentation takes **2,107 kg of oxygen** and **49 kg of ammonia** and releases **1,483 kg of CO₂** and
**776 kg of metabolic water**. At 23.2 wt% oxygen, that oxygen sits in about **9.1 t of air**; what fraction of it must
actually be blown through depends on the transfer efficiency, which is **OPEN**.

Water and chemicals of the recovery section (all **ASSUMED**):

| Item | Choice | Note |
| --- | --- | --- |
| Broth at harvest | 60 g dry cells/L | Between the 46–53 g/L of the readable 2 L work [7] and the denser runs we could not read |
| Suspension for disruption | 150 g dry cells/L | Inside the producer's preferred 80–300 g/L [5] |
| Sodium hydroxide | 0.02 kg per kg of dry cells | The patents give pH, not a dose [5, 6]; the dose is **OPEN** |
| Surfactant | 2 parts per 100 parts of polymer | Inside the patent range 0.001–10 [5] |
| Enzyme | 0.2 parts per 100 parts of polymer | Same range [5] |
| Mineral salts | 3 wt% of the dry cells | No recipe was read |
| Wash water | 12 kg per kg of product, in three washes | No figure was read |
| Cake to the dryer | 50 wt% solids | Sets the water evaporated |

**None of the chemicals is recovered.** The alkali, surfactant, enzyme and salts leave in the aqueous residue, and the
make-up is therefore the full charge each time (**ASSUMED**; a real plant may recycle part of the wash water).

### Plant balance

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Plant oil | 1,528.4 | **Dried polymer granulate** | **1,000.0** |
| Oxygen, from air | 2,106.7 | Biogenic CO₂ in the off-gas | 1,483.0 |
| Ammonia | 49.3 | Water evaporated in the dryer | 1,000.0 |
| Medium water | 21,573.5 | Aqueous residue, water | 33,348.9 |
| Wash water | 12,000.0 | Aqueous residue, solids | 521.4 |
| Sodium hydroxide | 28.5 | | |
| Surfactant | 21.4 | | |
| Enzyme | 2.1 | | |
| Mineral salts | 42.8 | | |
| **Total in** | **37,352.9** | **Total out** | **37,352.9** |

Arithmetic of the two residue rows (*calculated*):

- Residue water = medium water 21,573.5 + metabolic water 775.4 + wash water 12,000.0 − dryer vapour 1,000.0 =
  33,348.9 kg.
- Residue solids = residual cell mass 356.6 − 5.0 carried into the product + polymer lost in recovery 74.9 + sodium
  hydroxide 28.5 + surfactant 21.4 + enzyme 2.1 + salts 42.8 = 521.4 kg.
- Medium water = broth water (1,426.5 / 0.060 − 1,426.5 = 22,348.9 kg) − metabolic water 775.4 = 21,573.5 kg.

**Both sides agree to 0.1 kg.** They do so partly by construction: water is the balancing input, and the losses are our
own choices. What the balance does test is the element closure of the fermentation, which is independent of the water.

**About 34 m³ of water per tonne of polymer is a lot**, and it is the direct consequence of the assumed 60 g/L broth.
Wash-water recycle and a denser broth would both cut it; neither could be sourced.

### Sensitivity

| Case (yield on oil, PHA content) | Oil, kg | Dry cells, kg | CO₂, kg | O₂, kg | Carbon to CO₂ |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Base: 0.70 kg/kg, 75 wt%** | **1,528** | **1,427** | **1,483** | **2,107** | **34%** |
| 0.60 kg/kg, 75 wt% | 1,783 | 1,427 | 2,204 | 2,843 | 44% |
| 0.80 kg/kg, 75 wt% | 1,337 | 1,427 | 941 | 1,554 | 25% |
| 0.70 kg/kg, 65 wt% | 1,528 | 1,646 | 1,090 | 1,807 | 25% |
| 0.70 kg/kg, 85 wt% | 1,528 | 1,259 | 1,783 | 2,336 | 41% |
| 0.80 kg/kg, 65 wt% | 1,337 | 1,646 | 549 | 1,255 | 15% |

**The yield and the cell content cannot be chosen independently.** The last row needs 85% of the substrate carbon to end
up in solids, which no aerobic culture reaches, so that combination is physically suspect. A measured pair — yield and
PHA content from the same run — is the first number a process entry needs.

## Energy

**Site steam and electricity: OPEN.** No producer figure and no plant study was read. What can be stated:

- **Drying.** Evaporating 1,000 kg of water per tonne of product takes about 2.6 GJ of heat at a nominal 2.6 MJ/kg
  (*calculated*, **ASSUMED** specific heat demand, no dryer efficiency).
- **Aeration.** 2,107 kg of oxygen per tonne has to be transferred into the broth. With an aerobic fermentation's usual
  transfer efficiency this is the largest electricity item, but no specific power or oxygen-transfer rate was read, so
  the figure is **OPEN**.
- **Sterilisation, centrifuges, the homogeniser and the granulator** are all **OPEN**.
- **For orientation only:** the library's own open screening activity assumes 30 MJ of steam and 3 kWh of electricity per
  kg of PHA (see [Library interfaces](#library-interfaces)). Those are stated there as order-of-magnitude assumptions,
  not measurements, and nothing read here confirms or refutes them.

## Difference from neighbouring briefs and entries

| Neighbour | What it covers | How this brief differs |
| --- | --- | --- |
| [Polylactic acid, #1144](1144-polylactic-acid.md) | PLA from lactide by ring-opening polymerisation: a chemical polymerisation of a purified monomer, with a lactide recycle | Here the polymer is made **inside the cell**: there is no monomer, no polymerisation reactor and no monomer recycle. The separation problem is cell disruption and purification, not distillation |
| `processes/lactic-acid-1` | Batch fermentation of glucose to lactic acid, gypsum route, ester purification | Different product chemistry and different downstream: an extracellular acid that is neutralised, acidulated and esterified, against an intracellular polyester recovered as a solid. Our route is also oil-fed and strictly aerobic, so its oxygen demand and CO₂ release have no counterpart in the lactic acid train |
| `processes/bioethanol-1` | Dry-grind corn ethanol: starch to glucose, anaerobic fermentation, distillation, DDGS | Anaerobic and volatile product; this route is aerobic, the product is non-volatile and the residual biomass is a wet waste stream rather than a dried feed co-product |
| Open screening activity `polyhydroxyalkanoate` | PHA from glucose at an assumed 0.30 kg/kg | **A different feedstock**: glucose against plant oil. The oil route needs 1.53 kg of oil per kg of polymer, and oil carries about 1.4 times the carbon of sugar per kg |
| Issue comment literature [9] | Mixed-culture PHA from a food by-product; halophile PHA from crude glycerol | Different organisms, feedstocks and scale, and neither covers polymer recovery. Both belong in a separate brief if the library wants a waste-fed PHA |

## Library interfaces

Checked against `processes/`, `lci/mappings.yaml` and `lci/open/`.

| Flow | Library item | Fit |
| --- | --- | --- |
| Plant oil | Open activity and mapping `soybean-oil-refined` | Usable as a **proxy**. The real feed is a palm, rapeseed or used cooking oil; used cooking oil has no entry at all |
| Ammonia | Mapping `ammonia` | Good fit for a nitrogen source, if ammonia is in fact used |
| Sodium hydroxide | Mapping `sodium-hydroxide` | Good fit |
| Process water | Mapping `water-tap` | Fits the make-up; the broth water may need demineralised water instead |
| Aqueous residue | `utility-wwtp`, mapping `wastewater` | **Partial fit.** The residue is a high-COD stream with cell debris and surfactant; the municipal-type model understates it. Anaerobic digestion would be the likelier treatment, and `processes/biogas-1` is not linked to it |
| Electricity, steam | Mappings `electricity`, `heat-from-steam` | Available once the demands are sourced |
| Surfactant, enzyme | None mapped | **OPEN.** Substances not identified by any source read |
| PHA, screening | Open activity `polyhydroxyalkanoate` in `lci/open/polymers.yaml` | Same product, **different route** (glucose). This brief does not change it; a process entry on the oil route would sit beside it, not replace it |

## Open points

Before a process folder is opened, these have to be sourced:

1. **A matched pair of fermentation numbers** from one run at industrial scale: yield of polymer on oil, PHA content of
   the dry cells, titre, fermentation time.
2. **Oxygen transfer and specific power** of the fermenter, and the air rate actually blown.
3. **The alkali dose, enzyme and surfactant identities and doses, and the wash-water duty** of the aqueous recovery;
   the patents give pH and ranges, not a recipe [5, 6].
4. **Broth cell density and the concentration step** — the single biggest lever on water use.
5. **Dryer type and heat duty**, and the granulation step.
6. **Steam and electricity** for the whole site, split by section.
7. **Whether the 15,000 t/a plant started**, and which feedstock the site runs on.
8. **The grade's data sheet**: 3HH content, melt flow rate, additives.
9. **The nitrogen source and the mineral recipe.**
10. **The fate of the spent broth**, including whether the residual cell mass is digested, dried or sold.

## Source register

Facts are restated in our own words. No table, figure or passage is reproduced.

| No. | Source | Read | Reuse and limits |
| --- | --- | --- | --- |
| 1 | Kaneka Corporation, [Completion of Kaneka Biodegradable Polymer PHBH™ Plant with annual production of 5,000 tons](https://www.kaneka.co.jp/en/topics/news/nr20191219/), 19 December 2019 | Whole release | Producer's own release; facts only (capacity, date, investment, certifications). Self-reported, not audited |
| 2 | Kaneka Corporation, [Kaneka to significantly increase its production capacity for KANEKA Biodegradable Polymer Green Planet™ in Japan](https://www.kaneka.co.jp/en/topics/news/2022/mqjgu50000000qks-att/ennr2202071.pdf), news release, 7 February 2022 (PDF) | Whole release | Producer's own release; facts only (site, investment, 15,000 t/a, 20,000 t/a total, planned January 2024 start). A plan, not a completion |
| 3 | Kaneka Europe, [Kaneka Biodegradable Polymer Green Planet™ brochure](https://www.kaneka.be/sites/default/files/uploads/brochures/Green_Planet_Brochure.pdf) (PDF, undated) | Pages 2–9: production principle, feedstocks, aqueous purification, property ranges, certification table | Producer's marketing brochure; facts only. Property values are stated as grade-dependent typical values, not specifications |
| 4 | Kaneka, [How does KANEKA Biodegradable Polymer Green Planet™ make the world healthy?](https://www.kaneka.co.jp/en/solutions/phbh/) and the European [development story](https://kaneka.be/technology-products/kaneka-biodegradable-polymer-phbhtm/development-story) | Both pages | Producer's pages; used only for the "pilot production, 5,000 MT/y" wording, the Takasago soil microbe, the used-cooking-oil demonstration and the CO₂ route |
| 5 | US 7,393,668 B2, *Method of collecting highly pure polyhydroxyalkanoate from microbial cells*, Kaneka Corp., priority 2003, granted 2008, [Google Patents](https://patents.google.com/patent/US7393668B2/en) | Description: preferred suspension density, pH and temperature ranges, enzyme and surfactant ranges, stated purity and yield targets | Patent text, facts only. **The worked examples could not be read**: the page text stops before them and the USPTO full-text PDF is a scanned image with no text layer. Example-level doses are therefore **OPEN** |
| 6 | US 7,314,740 B2, *Method of separating poly-3-hydroxyalkanoic acid*, Kaneka Corp., priority 2002, granted 2008, [Google Patents](https://patents.google.com/patent/US7314740B2/en) | Description and examples: 50 g dry cells/L, about 60 wt% polymer in the cells, pH control ranges, Example 3 (pH 11.8, 1 h, homogeniser at 7,000 psi, 99% purity, molecular weight 1,000,000 → 870,000) | Patent text, facts only. Recovery yield is not reported in the examples |
| 7 | Shin, Y.; Kim, H. J.; Choi, T.-R. et al. (2024), Identification of Oil-Loving *Cupriavidus necator* BM3-1 for Polyhydroxyalkanoate Production and Assessing Contribution of Exopolysaccharide for Vegetable Oil Utilization, *Polymers* 16, 1639, [doi:10.3390/polym16121639](https://doi.org/10.3390/polym16121639) | Methods (2 L working volume, soybean oil 5% v/v with 1% fructose, oil fed from 18 h to a total of 300 g, pH 6.5, 115–133 h), results (polymer 32.8–37.1 g/L, 3.5 and 5.9 mol% 3HH, 0.16–0.18 g/g carbon source, 0.27–0.28 g/(L h)), film preparation with chloroform | CC BY 4.0; facts and our own calculations only. **The paper assigns its two strains' figures inconsistently between abstract and table**, so only the ranges are used here |
| 8 | Trakunjae, C.; Sudesh, K.; Neoh, S. Z. et al. (2022), Biosynthesis of P(3HB-co-3HHx) Copolymers by a Newly Engineered Strain of *Cupriavidus necator* PHB−4/pBBR_CnPro-phaCRp for Skin Tissue Engineering Application, *Polymers* 14, 4074, [doi:10.3390/polym14194074](https://doi.org/10.3390/polym14194074) | Methods (70 L bioreactor, 50 L working volume, crude palm kernel oil 10 g/L, 30 °C, pH 6.8, 0.25 vvm, 200 rpm, 72 h batch; recovery in 100 mL chloroform per g of freeze-dried cells, methanol precipitation), results (7.7 g/L cells, 56 ± 5 wt% PHA, 2 mol% 3HH) | CC BY 4.0; facts only. Laboratory strain and a solvent recovery, used here as a counter-example, not as the route |
| 9 | Open-access literature listed in the issue: Salvatori, G. et al. (2025), *ACS Sustainable Chem. Eng.*, [doi:10.1021/acssuschemeng.4c03754](https://doi.org/10.1021/acssuschemeng.4c03754); Zhang, X. et al. (2025), [doi:10.1021/acssuschemeng.5c05475](https://doi.org/10.1021/acssuschemeng.5c05475) | Not read in this work; summarised in the issue comment | CC BY. Used only to place the mixed-culture and halophile routes in the candidate table |

### Not reached

Recorded as **OPEN**; none of these was retried behind another identity.

- **PubMed Central** (`pmc.ncbi.nlm.nih.gov`) returned a captcha interstitial for every article tried, so several
  open-access PHA papers could not be read there.
- **DOAJ, Europe PMC, Justia Patents and UNIDO ITPO Tokyo** all answered 403 Forbidden.
- **Springer / AMB Express** redirected the article to a sign-in page.
- **SpecialChem** product listings, which appear to carry the grade codes, are behind a login. The code of the selected
  rigid grade therefore stays **OPEN**.
- *A fermentation process for the production of poly(3-hydroxybutyrate) using waste cooking oil or waste fish oil*,
  *Biotechnology Reports* 33 (2022) e00700, [doi:10.1016/j.btre.2022.e00700](https://doi.org/10.1016/j.btre.2022.e00700)
  — not read (every route refused). Its reported 0.8 g/g yield and 135 g/L cell density are **not used** in this brief.
- *Polyhydroxyalkanoates*, Kirk-Othmer Encyclopedia ([collection DOI](https://doi.org/10.1002/0471238961)). Only the
  title was taken from the issue. Edition, chapter DOI and sections are **OPEN**.
- No techno-economic study, life-cycle inventory or permit for a PHA plant was reached.

## Recommendation

**Keep priority P3.** A named producer, site, grade family and recovery principle exist, and the element balance closes,
but every quantity that a process entry would need — yield, titre, cell density, chemical doses, steam and electricity —
is assumed or open. The brief is a sound basis for a later concept entry once items 1 to 5 of the
[open points](#open-points) are sourced; opening a process folder before that would mean publishing a flowsheet whose
numbers are all our own.
