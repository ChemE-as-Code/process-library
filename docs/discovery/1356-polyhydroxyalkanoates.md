# Polyhydroxyalkanoates: the PHBH grade Aonilex™ X131A from plant oil

[Issue #1356](https://github.com/ChemE-as-Code/process-library/issues/1356) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) · priority P3

**Unreviewed discovery brief.** No process ID is reserved. Calculation maturity and review are not assessed. Sources were
read on 2026-12-31.

**Recommendation: model one named grade — Kaneka's PHBH grade Aonilex™ X131A, a poly(3-hydroxybutyrate-co-6 mol%
3-hydroxyhexanoate) — made by aerobic fermentation of plant oil, and keep the priority at P3.** The PHA family (PHB,
PHBV, PHBH, mcl-PHA, mixed-culture PHA) is too wide for one entry; this brief selects the single grade whose
designation and composition can be read in a public, open-access source.

**What the evidence supports, kept apart from what it does not:**

- **The grade is verifiable.** A peer-reviewed open-access study names Kaneka's commercial grades Aonilex™ X131A and
  151C, gives their 3HHx contents as 6 and 11 mol% and the manufacturer's densities as 1.20 and 1.19 g/cm³ [10]. The
  US compostable-products directory separately lists Kaneka Green Planet™ resin grades (151C, M703, M706, X328, X332,
  X333, X340P-1/2/3, X341) under company number 900048 [11].
- **PHBH capacity at one site is confirmed by the producer** — 5,000 t/a at Takasago, completed December 2019 [1] — and
  a 15,000 t/a addition was decided in February 2022 with operations planned from January 2024 [2].
- **That capacity is not evidence for this grade or this route.** No public source links X131A, or any other grade, to
  the Takasago plant; no source confirms the 15,000 t/a plant started; and the water-based recovery is described in the
  producer's brochure [3] and claimed in its patents [5, 6] but is nowhere confirmed as what the plant runs.
  See [Deployment evidence](#deployment-evidence).
- **The process numbers are ours, not sourced.** The yield on substrate and the PHA content of the cells are
  **ASSUMED** and are *not* bracketed by anything we could read; see
  [the honest account of the two assumptions](#the-two-assumptions-that-carry-the-balance).

**Headline figures, per kg of dry polymer** (*calculated* in [Mass balance](#mass-balance), on those assumptions):
1.528 kg of plant oil, 1.968 kg of oxygen (about 8.5 kg of air), 0.063 kg of ammonia, 1.301 kg of biogenic CO₂, about
35 kg of process water, and 1.528 kg of dry cells harvested.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated*
marks our arithmetic, and **OPEN** marks what we could not source. Tonnes are metric.

## Which product, and which grade?

"Polyhydroxyalkanoates" is a polymer family, not a product. The issue asks for one named grade.

| Candidate | Producer and evidence | Decision |
| --- | --- | --- |
| **Aonilex™ X131A, PHBH with 6 mol% 3HHx** | Kaneka (Osaka). Grade designation, comonomer content and manufacturer density printed in an open-access study [10]; the producer publishes the chemistry, feedstock and recovery principle of the product family [3]; PHBH capacity exists at Takasago [1, 2] | **Selected** |
| Aonilex™ / Green Planet™ 151C, PHBH with 11 mol% 3HHx | Same sources [10]; additionally listed as a certified resin in the compostable-products directory [11] | Rejected as the first case: the softer grade. A good second variant, and the better-documented one for certification |
| Other Green Planet™ grades (M703, M706, X328, X332, X333, X340P series, X341) | Named in the compostable-products directory with their use class [11] | Rejected: no composition published for any of them |
| PHBV, P(3HB-co-3HV) | Tianan Biologic (Ningbo). Capacity and route appear only in catalogue and trade listings we could not read | Rejected: producer evidence not read |
| PHB homopolymer | Laboratory and pilot work only in what we read [7] | Rejected: no named commercial grade reached |
| Mixed-culture PHA from waste streams | Pilot acidogenic fermentation of a food by-product [9] | Rejected: a separate brief. No polymer recovery, no commercial grade |
| mcl-PHA | Laboratory strains on oils | Rejected: no commercial grade reached |

**Why X131A.** It is the rigid grade of the pair whose composition is published, and a rigid grade is the simplest first
case for a process entry: 6 mol% 3HHx is the lowest published comonomer content of a commercial PHBH, so the
fermentation needs the least comonomer precursor. The producer states that the 3HH comonomer is what widens the safe
processing window against more crystalline PHAs [3], which is why a PHB homopolymer entry would be the wrong first case.

### Product definition

**Functional unit: 1 kg of dry, granulated polymer at the plant gate** (compounding, additives and packaging excluded).

| Property | Reference case | Basis |
| --- | --- | --- |
| Chemistry | Random copolymer of 3-hydroxybutyrate (3HB) and 3-hydroxyhexanoate (3HH) | Producer's description of the family [3] |
| 3HH content | **6 mol%** | Printed for X131A in [10], which attributes it to earlier work |
| Density | 1.20 g/cm³ | Manufacturer's value for X131A, as printed in [10] |
| Melting peak | About 140 °C | Measured for X131A in [10]; the producer gives 123–145 °C across grades [3] |
| Melt-mixing temperature | 155 °C | Used for X131A in [10] |
| Polymer purity | 99.5 wt%, the rest residual cell material | **ASSUMED**, against the producer's patent target of at least 99% [5] |
| Bio-based carbon | 100% biogenic | Producer's statement for the family: plant oils and waste cooking oil [1, 3] |
| Residual moisture | Not counted | **ASSUMED** dried below 0.5 wt%; the real figure is **OPEN** |
| Melt flow rate, molecular weight, additives | — | **OPEN.** Grade data sheets are released by the producer on request only [4] |

The grade is named in a study, not in a producer document we could read: Kaneka's own readable pages and brochure
describe rigid and flexible grades without printing grade codes [3, 4], and the catalogue pages that list codes sit
behind a login. **That X131A is a current, purchasable grade is therefore supported by [10] and by nothing else we
read.**

## Deployment evidence

The issue asks which producer and route support a claim of commercial or demonstration scale. Three different claims
have to be kept apart, because the evidence for them is not the same.

**1. Confirmed — PHBH capacity at a named site (producer's own releases).**

| Item | Evidence | Date |
| --- | --- | --- |
| 5,000 t/a PHBH plant, Takasago Manufacturing Site, Japan | Producer's completion release: construction finished, ceremony 17 December 2019, about ¥2.5 billion, a five-fold increase of the previous capacity [1] | 19 Dec 2019 |
| Product identity and feedstock class | Producer: PHBH is a biomass polymer made by microbial biosynthesis from plant oils [2], currently plant oils and waste cooking oils [3] | 2022, brochure undated |
| Certifications and food-contact listings | Marine biodegradation certificate 2017; EU FCM No. 1059, US FDA FCN No. 1835, Japanese positive list 2-52 [1, 4]; resin grades listed in the US compostable-products directory [11] | 2017 onwards |

This is self-reported by the producer. No permit, inspection record or third-party plant report was reached.

**2. Decided but unconfirmed — the expansion.**

| Item | Evidence | Status |
| --- | --- | --- |
| 15,000 t/a additional plant at Takasago, 20,000 t/a total, about ¥15 billion, operations planned from January 2024 | Producer's investment release [2] | **A plan.** No completion or start-up announcement was found, and the producer's 2026 release list carries none [4] |
| Takasago output called "pilot production" of 5,000 MT/y | Producer's European page [4] | **Contradicts the "plant" wording of [1].** Unresolved, **OPEN** |

**3. Not established — that this grade and this recovery route run at commercial scale.**

| Claim | What is missing |
| --- | --- |
| Aonilex™ X131A is produced at the Takasago plant | No source read links any grade code to the site. The grade is documented only as a material bought for a study [10] |
| The plant uses the water-based recovery of [3] | The brochure describes an aqueous purification for the product family, and the patents [5, 6] claim such a process, but neither says it is the operating process of a specific plant. A patent is a claim, not a plant record |
| The plant runs on waste cooking oil | The brochure names plant oils **and** waste cooking oils [3]; another producer page calls the used-cooking-oil technology a demonstration [4]. Which oil Takasago uses is **OPEN** |
| The 20,000 t/a total exists today | See block 2 |
| A CO₂ + H₂ route | Named by the producer as under development [3]. Not deployed |

**Summary.** *Commercial scale is confirmed for PHBH as a product at one named site; it is not confirmed for the selected
grade, and the recovery route is documented only as the producer's description and patent claims.* This split is the
main reason the priority stays at P3.

## Boundary

| Group | Items |
| --- | --- |
| **Purchased** | Refined plant oil or treated waste cooking oil, ammonia (nitrogen source), mineral salts, sodium hydroxide, surfactant, enzyme, process water, electricity, steam |
| **Free inputs** | Air (oxygen for the aerobic fermentation) |
| **Inside** | Medium make-up and sterilisation, seed train, fed-batch fermenter with oil feed, cell concentration (centrifuge), high-pressure disruption with alkali, enzyme and surfactant polishing, water washing, dewatering, drying and granulation |
| **Leaving** | Dry polymer granulate, fermenter off-gas with biogenic CO₂, spent broth and wash water with the cell residue, dryer vapour |
| **Outside, upstream** | Oilseed farming and oil refining, collection and pretreatment of used cooking oil, ammonia and caustic soda production, steam raising and the grid |
| **Outside, downstream** | Compounding and additives, converting (film, injection, foam beads), wastewater treatment, end-of-life composting or digestion |

**Biogenic carbon is not credited here.** The CO₂ released by the fermentation is biogenic, and so is the carbon stored
in the polymer; the accounting has to follow the library's rules (ADR 0052), not this brief.

## Process chain

1. **Medium preparation and sterilisation.** Mineral salts, a nitrogen source and water. Batch sizes and sterilisation
   duty are **OPEN**.
2. **Seed train.** Not described by any source read. **OPEN**.
3. **Fermentation.** Aerobic, fed-batch, with oil fed during the run. The readable laboratory work feeds oil after an
   initial growth phase and runs 72–133 h at 30 °C and pH 6.5–6.8 [7, 8]. Growth first, then polymer accumulation once a
   nutrient limits; the producer states only that the microorganisms accumulate PHBH inside the cells [3].
4. **Cell concentration.** Centrifugation to a suspension the recovery step can handle. The producer's patents prefer at
   most 500 g dry cells/L, more usefully 80–300 g/L [5]; their examples run at 50 g/L [6].
5. **Disruption with alkali.** Physical disruption of the suspension (high-pressure homogeniser or mill) with alkali
   added under pH control — sodium hydroxide, sodium carbonate or potassium hydroxide — at pH 9–13.5 and 20–40 °C
   [5, 6]. One patent example holds pH 11.8 for 1 h, then passes the suspension through a high-pressure homogeniser at
   7,000 psi (about 48 MPa), and reports 99% purity with the molecular weight falling from about 1,000,000 to
   870,000 [6].
6. **Polishing with enzyme and surfactant.** A protease and a surfactant, each preferably 0.001–10 parts per 100 parts of
   polymer, at 20–50 °C for 0.5–2 h [5].
7. **Washing and dewatering.** Water washes, then filtration or centrifugation.
8. **Drying and granulation** [3].

**No organic solvent is used in this route as described.** The producer states a completely aqueous purification [3],
and neither patent example uses hypochlorite [5, 6]; alcohol appears only as a washing or agglomeration aid [5]. This is
the important difference from the laboratory route, where the polymer is dissolved in chloroform and precipitated with
methanol — 100 mL of chloroform per g of dry cells in one 70 L study [8]. **A chloroform route must not be used as the
proxy for this grade.** Equally, the aqueous route's own chemical doses are **OPEN** (see below), so the recovery
section of the balance is the least supported part of it.

## Reaction basis

Fermentation is written as one lumped conversion of oil to polymer, residual cell mass, CO₂ and water:

> oil + O₂ + NH₃ → PHBH + residual cell mass + CO₂ + H₂O

| Item | Value | Basis |
| --- | --- | --- |
| Oil as a molecule | Triolein, C₅₇H₁₀₄O₆, 885.453 g/mol | **ASSUMED** stand-in for a refined plant oil or treated used cooking oil |
| Polymer repeat unit | 87.773 g/mol at 6 mol% 3HH | *Calculated* from C₄H₆O₂ (86.090) and C₆H₁₀O₂ (114.144) and the grade's composition [10] |
| Residual cell mass | CH₁.₈O₀.₅N₀.₂, 24.626 g per C-mol | **ASSUMED** standard biomass formula; no cell analysis was read |
| **Yield of polymer on oil over the run** | **0.70 kg/kg** | **ASSUMED**, not sourced — see below |
| **PHA content of the dry cells at harvest** | **70 wt%** | **ASSUMED**, not sourced — see below |
| Recovery of the polymer from the cells | 93% | **ASSUMED**, inside the patent target of at least 90% [5] |
| Nitrogen source | Ammonia | **ASSUMED**; the laboratory work uses urea [7, 8] |

### The two assumptions that carry the balance

**Neither is supported by a source we read. They are our choices, and they decide every flow in the balance.**

| Figure | Our value | What we could actually read | Honest position |
| --- | ---: | --- | --- |
| Yield of polymer on oil | 0.70 kg/kg | 0.16–0.18 g PHA per g of "carbon source" in a 2 L fed-batch on soybean oil with fructose, with the denominator undefined and unconsumed oil included [7]. No yield at all for the 70 L palm-kernel-oil batch [8]. No producer figure | **Unsupported.** Our value is about four times the only measured number we have. It sits below the carbon-limited bound of 1.371 kg/kg (*calculated* from the carbon fractions 0.7732 in triolein and 0.5638 in the polymer), but that bound ignores the substrate a culture must burn for energy, so it is not a biological ceiling. This is the brief's weakest number |
| PHA content of the dry cells | 70 wt% | 56 ± 5 wt% in the 70 L batch [8]; about 69–71 wt% (*calculated* from the reported cell dry weight and polymer concentration) in the 2 L fed-batch [7] | **At the top of the read range, not inside a bracket.** A plant value could plausibly be higher, but we have none |
| 3HH content of the product | 6 mol% | 2 mol% [8] and 3.5–5.9 mol% [7] in the laboratory runs; **6 mol% for the grade itself** [10] | **Sourced for the product**, but no read fermentation reaches it without a comonomer precursor. How the plant sets the comonomer ratio is **OPEN** |

A figure of 0.8 g PHB per g of waste cooking oil at 135 g/L of cells appears in search-engine summaries of a 2022
*Biotechnology Reports* article, but every route to the article itself was refused (403 or a captcha), so it is **not
used here**; see [what we could not reach](#not-reached). Until a matched yield-and-content pair is read from one run,
every mass flow below should be treated as an order-of-magnitude screening value.

## Mass balance

**Basis: 1 kg of dry polymer granulate** = 0.995 kg of polymer + 0.005 kg of residual cell material. Masses are in kg
per kg of product throughout, to three decimals.

Chain of the solids (*calculated*):

- Polymer that must be present in the cells: 0.995 / 0.93 = **1.070 kg**.
- Dry cells at harvest, at 70 wt% polymer: 1.070 / 0.70 = **1.528 kg**, so **0.459 kg** of residual cell mass.
- Oil, at 0.70 kg of polymer per kg of oil: 1.070 / 0.70 = **1.528 kg**. (Oil and dry cells coincide here only because
  the assumed yield and the assumed polymer content are both 0.70.)

### Element closure of the fermentation

Per kg of product, in mol (*calculated*; the oil is 1.726 mol of triolein, the polymer 12.189 mol of repeat units and
the residual cell mass 18.619 C-mol):

| Element | In | Out | Residual |
| --- | --- | --- | ---: |
| Carbon | 98.390 in the oil | 50.220 polymer + 18.619 cell mass + 29.551 CO₂ = 98.390 | 0.000 |
| Hydrogen | 179.519 in the oil + 11.172 in the ammonia = 190.690 | 76.061 polymer + 33.515 cell mass + 81.114 water formed = 190.690 | 0.000 |
| Oxygen | 10.357 in the oil + 122.991 as O₂ = 133.347 | 24.379 polymer + 9.310 cell mass + 59.102 CO₂ + 40.557 water formed = 133.347 | 0.000 |
| Nitrogen | 3.724 as ammonia | 3.724 in the cell mass | 0.000 |

So the fermentation consumes **1.968 kg of oxygen** (61.496 mol of O₂) and **0.063 kg of ammonia**, and releases
**1.301 kg of CO₂** and **0.731 kg of metabolic water**. **30% of the substrate carbon leaves as CO₂** (*calculated*,
29.551 / 98.390). At 23.2 wt% oxygen the demand sits in **8.5 kg of air** per kg of polymer; how much air must actually
be blown depends on the transfer efficiency, which is **OPEN**.

### Water and chemicals of the recovery section

All **ASSUMED**; none could be sourced.

| Item | Choice | Note |
| --- | --- | --- |
| Broth at harvest | 60 g dry cells/L | Between the 46–53 g/L of the readable 2 L work [7] and the denser runs we could not read |
| Suspension for disruption | 150 g dry cells/L | Inside the producer's preferred 80–300 g/L [5]; it fixes the supernatant split, not the totals below |
| Sodium hydroxide | 0.02 kg per kg of dry cells | The patents give pH, not a dose [5, 6]; the dose is **OPEN** |
| Surfactant | 2 parts per 100 parts of polymer | Inside the patent range 0.001–10 [5] |
| Enzyme | 0.2 parts per 100 parts of polymer | Same range [5] |
| Mineral salts | 3 wt% of the dry cells | No medium recipe was read |
| Wash water | 12 kg per kg of product, in three washes | No figure was read |
| Cake to the dryer | 50 wt% solids | Fixes the water evaporated at 1.000 kg |

**No chemical is recovered.** Alkali, surfactant, enzyme and salts leave with the aqueous residue, so the make-up is the
full charge every time (**ASSUMED**; a real plant would likely recycle part of the wash water).

### Plant balance

| In | kg/kg | Out | kg/kg |
| --- | ---: | --- | ---: |
| Plant oil | 1.528 | **Dry polymer granulate** | **1.000** |
| Oxygen, from air | 1.968 | Biogenic CO₂ in the off-gas | 1.301 |
| Ammonia | 0.063 | Water evaporated in the dryer | 1.000 |
| Medium water | 23.215 | Aqueous residue, water | 34.945 |
| Wash water | 12.000 | Aqueous residue, solids | 0.628 |
| Sodium hydroxide | 0.031 | | |
| Surfactant | 0.021 | | |
| Enzyme | 0.002 | | |
| Mineral salts | 0.046 | | |
| **Total in** | **38.874** | **Total out** | **38.874** |

**Both columns add to 38.874 kg as printed**, and to 38.8741 kg before rounding.

Arithmetic of the derived rows (*calculated*, carried to four decimals so the sums are exact; the table above prints
three):

- Broth water = 1.5284 / 0.060 − 1.5284 = 25.4736 − 1.5284 = **23.9452 kg**.
- Medium water = broth water 23.9452 − metabolic water 0.7306 = **23.2146 kg** (the metabolic water is made inside the
  fermenter, so it is not bought).
- Residue water = medium water 23.2146 + metabolic water 0.7306 + wash water 12.0000 − dryer vapour 1.0000 =
  **34.9452 kg**.
- Polymer lost in recovery = 1.0699 − 0.9950 = **0.0749 kg** (7% of what the cells hold).
- Residue solids = residual cell mass 0.4585 − 0.0050 carried into the product + lost polymer 0.0749 + sodium hydroxide
  0.0306 + surfactant 0.0214 + enzyme 0.0021 + salts 0.0459 = **0.6284 kg**.

**What the closure does and does not prove.** The element table is a real check: carbon, hydrogen, oxygen and nitrogen
each close to 0.000 mol with CO₂, metabolic water and oxygen all derived, none of them fitted. The water rows, by
contrast, close by construction, because water is the balancing input and the losses are our own choices.

**About 35 kg of water per kg of polymer is a lot**, and it follows directly from the assumed 60 g/L broth. A denser
broth of 100 or 150 g/L would cut the broth water from 23.9 to 13.8 or 8.7 kg (*calculated*), and wash-water recycle
would cut the rest. Neither could be sourced.

### Sensitivity

| Case (yield on oil, PHA content) | Oil, kg | Dry cells, kg | CO₂, kg | O₂, kg | Carbon to CO₂ |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Base: 0.70 kg/kg, 70 wt%** | **1.528** | **1.528** | **1.301** | **1.968** | **30%** |
| 0.60 kg/kg, 70 wt% | 1.783 | 1.528 | 2.022 | 2.704 | 40% |
| 0.80 kg/kg, 70 wt% | 1.337 | 1.528 | 0.759 | 1.415 | 20% |
| 0.70 kg/kg, 56 wt% (the content read in [8]) | 1.528 | 1.911 | 0.618 | 1.446 | 14% |
| 0.70 kg/kg, 80 wt% | 1.528 | 1.337 | 1.642 | 2.228 | 38% |
| 0.60 kg/kg, 56 wt% | 1.783 | 1.911 | 1.339 | 2.183 | 27% |

Recovery matters less: at 90% instead of 93% the oil rises to 1.579 kg, at 97% it falls to 1.465 kg (*calculated*).

**Yield and cell content cannot be chosen independently.** The 56 wt% row leaves only 14% of the substrate carbon for
CO₂, which no aerobic culture achieves, so that pair is physically suspect even though both numbers appear in sources.
**A yield and a PHA content measured on the same run** is the first thing a process entry needs.

## Energy

**Site steam and electricity: OPEN.** No producer figure and no plant study was read. What can be stated:

- **Drying.** Evaporating 1.000 kg of water per kg of product takes about 2.6 MJ of heat at a nominal 2.6 MJ/kg
  (*calculated*, **ASSUMED** specific demand, no dryer efficiency or losses).
- **Aeration.** 1.968 kg of oxygen per kg of polymer has to be transferred into the broth. This is likely the largest
  electricity item, but no specific power or oxygen-transfer rate was read: **OPEN**.
- **Sterilisation, centrifuges, the homogeniser and the granulator**: **OPEN**.
- **For orientation only:** the library's own open screening activity assumes 30 MJ of steam and 3 kWh of electricity
  per kg of PHA (see [Library interfaces](#library-interfaces)). Those are stated there as order-of-magnitude
  assumptions, not measurements, and nothing read here confirms or refutes them.

## Difference from neighbouring briefs and entries

| Neighbour | What it covers | How this brief differs |
| --- | --- | --- |
| [Polylactic acid, #1144](1144-polylactic-acid.md) | PLA from lactide by ring-opening polymerisation: a chemical polymerisation of a purified monomer, with a lactide recycle | Here the polymer is made **inside the cell**: no monomer, no polymerisation reactor, no monomer recycle. The separation problem is cell disruption and purification, not distillation and crystallisation |
| `processes/lactic-acid-1` | Batch fermentation of glucose to lactic acid, gypsum route, ester purification | Different product chemistry and downstream: an extracellular acid that is neutralised, acidulated and esterified, against an intracellular polyester recovered as a solid. This route is also oil-fed and strictly aerobic, so its oxygen demand (1.97 kg/kg) and CO₂ release have no counterpart in the lactic acid train |
| `processes/bioethanol-1` | Dry-grind corn ethanol: starch to glucose, anaerobic fermentation, distillation, DDGS | Anaerobic, with a volatile product recovered by distillation. Here the product is non-volatile and the residual biomass leaves as a wet waste stream, not as a dried feed co-product |
| Open screening activity `polyhydroxyalkanoate` | PHA from glucose at an assumed 0.30 kg/kg | **A different feedstock.** Oil carries about 1.4 times the carbon of sugar per kg; this route needs 1.528 kg of oil per kg of polymer |
| Literature in the issue [9] | Mixed-culture PHA from a food by-product; halophile PHA from crude glycerol | Different organisms, feedstocks and scale, and neither covers polymer recovery. Both belong in a separate brief if the library wants a waste-fed PHA |

## Library interfaces

Checked against `processes/`, `lci/mappings.yaml` and `lci/open/`.

| Flow | Library item | Fit |
| --- | --- | --- |
| Plant oil | Open activity and mapping `soybean-oil-refined` | Usable as a **proxy**. The real feed is a palm, rapeseed or used cooking oil; used cooking oil has no entry at all |
| Ammonia | Mapping `ammonia` | Good fit for a nitrogen source, if ammonia is in fact used |
| Sodium hydroxide | Mapping `sodium-hydroxide` | Good fit |
| Process water | Mapping `water-tap` | Fits the make-up; the broth water may need demineralised water instead |
| Aqueous residue | `utility-wwtp`, mapping `wastewater` | **Partial fit.** A high-COD stream with cell debris and surfactant; the municipal-type model understates it. Anaerobic digestion is the likelier treatment, and `processes/biogas-1` is not linked to it |
| Electricity, steam | Mappings `electricity`, `heat-from-steam` | Available once the demands are sourced |
| Surfactant, enzyme | None mapped | **OPEN.** Substances not identified by any source read |
| PHA, screening | Open activity `polyhydroxyalkanoate` in `lci/open/polymers.yaml` | Same product, **different route** (glucose). This brief does not change it; an oil-route entry would sit beside it, not replace it |

## Open points

Before a process folder is opened, these have to be sourced:

1. **A matched pair of fermentation numbers** from one run at industrial scale: yield of polymer on oil **and** PHA
   content of the dry cells, with titre and fermentation time.
2. **How the 3HH ratio of a grade is set** — co-feed, precursor or strain — and what it costs in yield.
3. **Oxygen transfer and specific power** of the fermenter, and the air rate actually blown.
4. **The alkali dose, the enzyme and surfactant identities and doses, and the wash-water duty** of the aqueous recovery;
   the patents give pH and ranges, not a recipe [5, 6].
5. **Broth cell density and the concentration step** — the single biggest lever on water use.
6. **Dryer type and heat duty**, and the granulation step.
7. **Steam and electricity** for the whole site, split by section.
8. **Whether the 15,000 t/a plant started**, which feedstock the site runs on, and which grades it makes.
9. **The grade's data sheet**: melt flow rate, molecular weight, additives, and confirmation of the 6 mol% 3HH.
10. **The fate of the spent broth**, including whether the residual cell mass is digested, dried or sold.

## Source register

Facts are restated in our own words. No table, figure or passage is reproduced.

| No. | Source | Read | Reuse and limits |
| --- | --- | --- | --- |
| 1 | Kaneka Corporation, [Completion of Kaneka Biodegradable Polymer PHBH™ Plant with annual production of 5,000 tons](https://www.kaneka.co.jp/en/topics/news/nr20191219/), 19 December 2019 | Whole release | Producer's own release; facts only (capacity, date, investment, certifications). Self-reported, not audited |
| 2 | Kaneka Corporation, [Kaneka to significantly increase its production capacity for KANEKA Biodegradable Polymer Green Planet™ in Japan](https://www.kaneka.co.jp/en/topics/news/2022/mqjgu50000000qks-att/ennr2202071.pdf), news release, 7 February 2022 (PDF) | Whole release | Producer's own release; facts only (site, investment, 15,000 t/a, 20,000 t/a total, planned January 2024 start). A plan, not a completion |
| 3 | Kaneka Europe, [Kaneka Biodegradable Polymer Green Planet™ brochure](https://www.kaneka.be/sites/default/files/uploads/brochures/Green_Planet_Brochure.pdf) (PDF, undated) | Pages 2–9: production principle, feedstocks, aqueous purification, property ranges, certification table | Producer's marketing brochure; facts only. Property values are grade-dependent typical values, not specifications, and the brochure names no grade codes |
| 4 | Kaneka pages: [PHBH solutions](https://www.kaneka.co.jp/en/solutions/phbh/), the European [development story](https://kaneka.be/technology-products/kaneka-biodegradable-polymer-phbhtm/development-story) and [certifications](https://kaneka.be/technology-products/kaneka-biodegradable-polymer-phbhtm/certifications), and the [Green Planet product site](https://www.kanekagreenplanet.com/) | All four pages; the 2026 release index | Producer's pages; used for the "pilot production, 5,000 MT/y" wording, the Takasago soil microbe, the used-cooking-oil demonstration, the CO₂ route, the food-contact listings, and the fact that data sheets are on request only |
| 5 | US 7,393,668 B2, *Method of collecting highly pure polyhydroxyalkanoate from microbial cells*, Kaneka Corp., priority 2003, granted 2008, [Google Patents](https://patents.google.com/patent/US7393668B2/en) | Description: preferred suspension density, pH and temperature ranges, enzyme and surfactant ranges, stated purity and yield targets | Patent text, facts only. **The worked examples could not be read**: the page text stops before them and the USPTO full-text PDF is a scanned image with no text layer. Example-level doses are **OPEN** |
| 6 | US 7,314,740 B2, *Method of separating poly-3-hydroxyalkanoic acid*, Kaneka Corp., priority 2002, granted 2008, [Google Patents](https://patents.google.com/patent/US7314740B2/en) | Description and examples: 50 g dry cells/L, about 60 wt% polymer in the cells, pH-control ranges, Example 3 (pH 11.8, 1 h, homogeniser at 7,000 psi, 99% purity, molecular weight 1,000,000 → 870,000) | Patent text, facts only. Recovery yield is not reported in the examples |
| 7 | Shin, Y.; Kim, H. J.; Choi, T.-R. et al. (2024), Identification of Oil-Loving *Cupriavidus necator* BM3-1 for Polyhydroxyalkanoate Production and Assessing Contribution of Exopolysaccharide for Vegetable Oil Utilization, *Polymers* 16, 1639, [doi:10.3390/polym16121639](https://doi.org/10.3390/polym16121639) | Methods (2 L working volume, soybean oil 5% v/v with 1% fructose, oil fed from 18 h to a total of 300 g, pH 6.5, 115–133 h), results (polymer 32.8–37.1 g/L, 3.5 and 5.9 mol% 3HH, 0.16–0.18 g/g carbon source, 0.27–0.28 g/(L h)), film preparation with chloroform | CC BY 4.0; facts and our own calculations only. **The paper assigns its two strains' figures inconsistently between abstract and table**, so only the ranges are used |
| 8 | Trakunjae, C.; Sudesh, K.; Neoh, S. Z. et al. (2022), Biosynthesis of P(3HB-co-3HHx) Copolymers by a Newly Engineered Strain of *Cupriavidus necator* PHB−4/pBBR_CnPro-phaCRp for Skin Tissue Engineering Application, *Polymers* 14, 4074, [doi:10.3390/polym14194074](https://doi.org/10.3390/polym14194074) | Methods (70 L bioreactor, 50 L working volume, crude palm kernel oil 10 g/L, 30 °C, pH 6.8, 0.25 vvm, 200 rpm, 72 h batch; recovery in 100 mL chloroform per g of freeze-dried cells, methanol precipitation), results (7.7 g/L cells, 56 ± 5 wt% PHA, 2 mol% 3HH) | CC BY 4.0; facts only. Laboratory strain and a solvent recovery, used here as a counter-example, not as the route |
| 9 | Open-access literature listed in the issue: Salvatori, G. et al. (2025), *ACS Sustainable Chem. Eng.*, [doi:10.1021/acssuschemeng.4c03754](https://doi.org/10.1021/acssuschemeng.4c03754); Zhang, X. et al. (2025), [doi:10.1021/acssuschemeng.5c05475](https://doi.org/10.1021/acssuschemeng.5c05475) | Not read in this work; summarised in the issue comment | CC BY. Used only to place the mixed-culture and halophile routes in the candidate table |
| 10 | Basar, A. O.; Prieto, C.; Cabedo, L.; Sammon, C.; Lagaron, J. M. (2026), Development and Characterization of Electrospun Poly(3-hydroxybutyrate-co-3-hydroxyhexanoate) (PHBH) Biopapers, *Polymers* 18(9), 1061, [doi:10.3390/polym18091061](https://doi.org/10.3390/polym18091061), published 28 April 2026 | Materials section: the commercial grades Aonilex™ 151C and X131A from Kaneka (Osaka), 3HH contents of 11 and 6 mol% (attributed there to earlier work), manufacturer densities 1.19 and 1.20 g/cm³, melt-mixing at 175 and 155 °C, annealing 140 and 130 °C; measured melting peaks about 125 and 140 °C | MDPI, marked Open Access on the page (licence text not read; MDPI's standard is CC BY). Facts only. **The grade's composition is second-hand here**: the paper cites earlier work for the 3HH figures, and we did not read that work |
| 11 | Biodegradable Products Institute, [certified-products directory, Kaneka Corporation](https://products.bpiworld.org/companies/kaneka-corporation) (company number 900048) | The product table: Green Planet 151C, M703, M706, X328, X332, X333, X340P-1/2/3, X341, each as PHBH, with the use class (resin, extrusion resin, injection-moulding resin, paper resin, granulate, straws, film) | Third-party certifier's public directory; facts only (grade names and use classes). It gives no certificate dates, no certificate numbers per grade, and no material properties. **X131A is not in it** |

### Not reached

Recorded as **OPEN**; none of these was retried behind another identity.

- **PubMed Central** (`pmc.ncbi.nlm.nih.gov`) answered every article request with a captcha interstitial, so several
  open-access PHA papers could not be read there.
- **DOAJ, Europe PMC, Justia Patents and UNIDO ITPO Tokyo** answered 403 Forbidden.
- **Springer / AMB Express** redirected the article to a sign-in page.
- **SpecialChem** product listings, which carry grade codes, are behind a login. Kaneka's own data-sheet page is a
  request form [4], so **no producer document naming X131A was read**.
- The producer's *Green Planet Aquatic* leaflet (PDF) fetched but held no extractable text.
- *A fermentation process for the production of poly(3-hydroxybutyrate) using waste cooking oil or waste fish oil*,
  *Biotechnology Reports* 33 (2022) e00700, [doi:10.1016/j.btre.2022.e00700](https://doi.org/10.1016/j.btre.2022.e00700)
  — not read (every route refused). Its reported 0.8 g/g yield and 135 g/L cell density are **not used**.
- *Polyhydroxyalkanoates*, Kirk-Othmer Encyclopedia ([collection DOI](https://doi.org/10.1002/0471238961)). Only the
  title was taken from the issue. Edition, chapter DOI and sections are **OPEN**.
- No techno-economic study, life-cycle inventory, permit or plant report for any PHA plant was reached.

## Recommendation

**Keep priority P3.** The grade is named and its composition is published [10], the producer's site and PHBH capacity
are on record [1, 2], the boundary is clear and the element balance closes on its own terms. But the two numbers that
set every flow — yield on substrate and PHA content of the cells — are unsupported choices, the recovery chemistry is a
patent claim rather than a plant recipe, and no energy figure exists. Opening a process folder now would publish a
flowsheet whose quantities are entirely our own. Items 1 to 5 of the [open points](#open-points) are what would change
that.
