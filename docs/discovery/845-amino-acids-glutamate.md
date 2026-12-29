# Amino acids: route and boundary, with monosodium glutamate as the reference case

**Unreviewed discovery brief for [#845](https://github.com/ChemE-as-Code/process-library/issues/845)
under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** P3 candidate.
No process ID is reserved. Calculation maturity and review: **not assessed**.

**ASSUMED** marks a proposed modelling choice, *Calculated* a result worked out here from the cited
numbers, and **OPEN** a missing number or a pending decision. Numbers in brackets point to the
source register at the end. Nothing from a licensed database, an encyclopedia or any other
third-party text, table or figure is reproduced: every figure below is either cited to an open
source with its locator or is our own arithmetic on cited figures.

## Decision

**"Amino acids" is not one process, and this brief does not propose one.** The class spans at
least four unrelated manufacturing routes — sugar fermentation, enzymatic conversion of a
purchased precursor, chemical synthesis, protein hydrolysis — with different feeds, boundaries and
product grades. The library already reflects that: `l-lysine-1` (fermentation,
[#1442](https://github.com/ChemE-as-Code/process-library/issues/1442)), `dl-methionine-1`
(hydantoin synthesis, [#1441](https://github.com/ChemE-as-Code/process-library/issues/1441)) and
`glycine-1` (monochloroacetate ammonolysis) share no unit operation beyond evaporation and drying.

**Reference case proposed for #845: 1 t of dried monosodium L-glutamate monohydrate crystal
meeting the E 621 specification [1], made by aerobic fermentation of glucose with
*Corynebacterium glutamicum*, isoelectric crystallisation of glutamic acid with sulfuric acid,
neutralisation with soda ash or caustic soda, carbon decolourisation, evaporative crystallisation,
centrifugation and drying, with the spent broth ("tail liquor") worked up to a cell-protein and
fertiliser by-product rather than discharged.**

Why this product:

- **It is the uncovered one.** Of the amino acids the library or its briefs already treat —
  lysine, methionine, glycine, and L-aspartic acid/L-alanine
  ([1610-aspartic-acid-alanine.md](1610-aspartic-acid-alanine.md)) — none is made by this route
  and none carries a food-additive specification as its release target.
- **It is the largest, and the evidence is the best.** This is the only amino acid for which we
  found graded stage yields and per-tonne resource, energy and effluent figures for the whole
  train in government documents [7], [11], [12], an operating plant's equipment list with vessel
  sizes [9], and official capacity figures [8].
- **It completes the shared pattern.** A glutamate entry exercises fermentation + cell removal +
  crystallisation + drying with a *crystalline, specification-grade* product, which the feed-grade
  granulate route of `l-lysine-1` deliberately avoids (that entry keeps all broth solids in the
  product and so has no crystallisation balance at all).

**Hand-over.** Monosodium glutamate has its own candidate issue,
[#1096](https://github.com/ChemE-as-Code/process-library/issues/1096). This brief is the sourcing
basis for that issue; #845 itself should close on the class-level decision above, not as a process.

## Overlap with what exists

| Entry | Relation | Verdict |
| --- | --- | --- |
| `l-lysine-1` | Same organism, same sugar-and-ammonia feed, same fermentation block; recovery differs completely (acidify, evaporate, granulate — no crystallisation) | No overlap downstream. Reuse the fermenter and off-gas treatment, not the recovery train |
| `dl-methionine-1` | Chemical route from acrolein, methyl mercaptan and HCN | No overlap |
| `glycine-1` | Monochloroacetic acid ammonolysis with an antisolvent crystallisation and an ammonium-salt co-product | No process overlap; its salt co-product and crystallisation pattern are the closest analogue in the library |
| [1610-aspartic-acid-alanine.md](1610-aspartic-acid-alanine.md) | Enzymatic amination of purchased fumarate | No overlap; that brief points the amino-acid umbrella here |
| [1669-protein-hydrolysates.md](1669-protein-hydrolysates.md) | Peptide mixtures, not isolated amino acids | No overlap; it already defers free amino acids to #845 |
| [729-glucose-syrup-dextrose.md](729-glucose-syrup-dextrose.md) | Would supply the sugar | Boundary feed. Corn wet-milling and saccharification stay **outside**; [7] happens to carry that step's figures too, which makes a later cradle-to-gate extension cheap |

## Routes

| Route | Open evidence found | Demonstrated scale in that evidence | Verdict |
| --- | --- | --- | --- |
| **Aerobic fermentation of sugar with *C. glutamicum*** | A Chinese government technology guideline surveying 16 producers gives per-tonne inputs, energy, effluent, titre, sugar conversion and cycle time for two strain generations [7, Tables 5 and 7]; an operating US plant's air permit lists three seed and three main fermenters [9]; a process patent takes a real production broth at 120 g/L glutamic acid as its feed [3, Example 1]; a CC BY study reports a full jar-fermenter run [4] | Plant: main fermenters of 230 m3 each [9]; the cost rows of [7] are quoted per 50 kt/a of glutamic acid; Chinese output was 2.16 Mt in 2010 [7] | **Selected** |
| Protein hydrolysis (wheat gluten, soy) with ion-exchange recovery | Only pointers: the Ullmann cross-reference recorded on #845 calls it minor and largely replaced. No open quantitative source found | — | Not selected. Historic; a different feed and boundary |
| Chemical synthesis (e.g. from acrylonitrile) | None found that is open and quantitative | — | Not selected: it gives the racemate, which the optical-rotation limit of E 621 excludes [1] |
| Enzymatic conversion of a purchased precursor | The immobilised-biocatalyst block (#1175) covers the generic unit; nothing glutamate-specific | — | Not selected for glutamate |
| **Recovery A — concentrated isoelectric crystallisation** (sulfuric acid to the isoelectric pH, crystals centrifuged, tail liquor evaporated) | Full per-tonne figures [7, Table 7]; used by 9 of 16 surveyed producers [7, Table 5]; graded extraction yields in the national cleaner-production standard [11, Table 1]; acidulation conditions and crystal-form control in an Ajinomoto patent [6] | National standard [11] and industrial survey [7] | **Selected as the base case.** Lower effluent — no fresh water and no liquid ammonia at this step, 3–5 m3/t of condensate against 8–15 m3/t [7, Table 7] — and it is the route policy pushes towards: MSG projects approved after 2 December 2005 may not use the traditional process, whose defining feature is the isoelectric-plus-ion-exchange step [12, §7.1.2]. The price is yield: 84–90 % against 95–98 % [11, Table 1] |
| Recovery B — isoelectric crystallisation **plus ion exchange** | Full per-tonne figures [7, Table 7]; 8 of 16 producers [7, Table 5]; graded yields [11, Table 1] | National standard [11] and industrial survey [7] | Documented alternative, and the better one on yield alone. Much heavier otherwise: 20–30 t/t of water, 0.4–0.6 t/t of liquid ammonia, and a tail liquor at pH 2 with 38,000 mg/L COD and 11,000 mg/L ammonia nitrogen [12, Table 1] |
| Recovery B′ — **salt splitting on anion-exchange resin**, ammonia recovered and recycled, resin eluted with caustic so that MSG forms directly | [3] end to end: feed, resin screening, loadings, elution, crystallisation yield, product purity | Laboratory columns (1 L resin, up to 20 L of permeate) | Not selected, but it is the only chain in hand with a *measured* recovery from broth to 99.5 % MSG crystal |

## Gate-to-gate basis

| Item | Working definition | Basis |
| --- | --- | --- |
| Functional unit | 1,000 kg of dried monosodium L-glutamate monohydrate crystal, unpackaged | **ASSUMED** |
| Release target | E 621: assay 99.0–101.0 % on the anhydrous basis; loss on drying at most 0.5 % (98 °C, 5 h); specific rotation [α]D20 between +24.8° and +25.3° (10 % solution in 2 N HCl); pH 6.7–7.2 of a 5 % solution; chloride and pyrrolidone carboxylic acid each at most 0.2 %; lead at most 1 mg/kg [1] | [1] |
| Identity | Monosodium L-glutamate monohydrate, C5H8NNaO4·H2O, molecular weight 187.13 [1]; CAS 142-47-2, INS 621, group ADI "not specified" [2] | [1], [2] |
| Capacity | 50 kt/a of glutamic acid (about 64 kt/a of MSG, *Calculated*) as the modelling basis, **ASSUMED** — it is the unit in which [7] quotes its investment and operating costs, so the survey's per-tonne figures are internally consistent with it, and it clears the 30 kt/a floor below which Chinese plants were to be retired [12, §7.1.1]. Inspectors size a plant at about 500 m3 of installed fermenter volume per 10 kt/a of MSG [12, §7.1.1], so this basis needs about 3,200 m3 (*Calculated*) — some fourteen vessels of the 230 m3 the US plant runs [9]. For context: one Chinese producer held 1.33 Mt/a in 2019 at 80 % utilisation [8, recital 149]; Indonesian capacity was about 240 kt/a against 200 kt/a produced in 2018/19 [8, recital 158]; the single EU producer's capacity sat in a range of 61,600–100,320 t/a [8, Table 7] | **ASSUMED**, with [7], [8], [9], [12] |
| Feeds inside the boundary | Purchased glucose (from starch hydrolysis), corn steep liquor and nutrients, ammonia, air, sulfuric acid, soda ash or caustic soda, activated carbon, process water | [7, Fig. 7], [9] |
| Inside | Medium make-up and continuous sterilisation, seed train, aerobic fermentation, acidulation and isoelectric crystallisation, centrifugation, neutralisation, carbon decolourisation and a second pass over a granular carbon column, filtration, concentration, crystallisation, centrifugation, drying and screening; tail-liquor neutralisation with ammonia, evaporation and work-up to fertiliser or cell protein | [7, Fig. 7]; the equipment list of an operating plant matches it (seed and main fermenters, soda-ash silo and sodium carbonate slurry tank, activated-carbon tank and silo, MSG separators, dryers, coolers, packaging) [9] |
| Outside | Corn wet-milling and saccharification, ammonia, caustic, soda ash and acid manufacture, utility generation, biological treatment of the residual effluent, packaging, flavour blending | **ASSUMED** |
| Region | Generic, with the Chinese industry survey [7] as the data source | **ASSUMED** |

**Deployment evidence** (the question #845 asks). Monosodium glutamate by this route is in
commercial operation and the evidence is public: the Eddyville, Iowa plant of Ajinomoto Health and
Nutrition North America holds a Title V air permit that lists three seed fermenters of 40,000 L
and three main fermenters of 230,000 L, a sodium carbonate slurry tank and soda-ash silo, an
activated-carbon tank and silo, MSG separators, dryers and coolers [9]; the Chinese industry is
described plant by plant in [7]; and the capacities above are findings of an EU regulation [8].

## Numbers per tonne of product

1,000 kg of the monohydrate is 5.3439 kmol and carries **786.3 kg of glutamic acid** (*Calculated*
from the molecular weight in [1]). Every per-tonne-of-glutamic-acid figure from [7] is converted
to the product basis with that factor and marked *Calculated* where it is.

### Stoichiometric floors (ours)

Complete recovery, no biomass, no by-product, no excess reagent. They exist to bound the sourced
figures, not to replace them.

| Quantity | Floor per t of MSG·H2O | Note |
| --- | ---: | --- |
| Glutamic acid in the product | 786.3 kg | *Calculated* |
| Glucose, theoretical minimum | 963 kg | *Calculated* from C6H12O6 + NH3 + 1.5 O2 → C5H9NO4 + CO2 + 3 H2O, i.e. 0.8167 g glutamic acid per g glucose |
| Ammonia, for the product nitrogen only | 91.0 kg | *Calculated*; biomass nitrogen, pH-control excess and stripping losses are extra |
| Oxygen, for the product only | 256.5 kg, i.e. 857 Nm3 of air at complete utilisation | *Calculated*; real aeration is several times this (the documented run holds 1.4 vvm [4, Methods]) |
| Fermenter CO2, for the product only | 235.2 kg | *Calculated* |
| Sulfuric acid, if all glutamate is the monoammonium salt | 262.1 kg, giving 353.1 kg of ammonium sulfate | *Calculated*; speciation **ASSUMED** |
| Caustic soda for neutralisation | 213.8 kg (or 283.2 kg of soda ash, releasing 117.6 kg of CO2) | *Calculated*, no excess |
| Water of neutralisation | 96.3 kg | *Calculated* — exactly the water of crystallisation, so C5H9NO4 + NaOH → MSG·H2O closes on 786.3 + 213.8 = 1,000.1 kg |

**Closure of the ideal fermentation step** (*Calculated*, both phases counted): in 963.0 kg glucose
+ 91.0 kg ammonia + 256.5 kg oxygen = 1,310.5 kg; out 786.3 kg glutamic acid + 235.2 kg CO2 +
288.8 kg water = 1,310.3 kg; residual 0.2 kg (0.02 %), which is rounding.

### Sourced plant figures

Per tonne of MSG unless stated. The two fermentation rows and the two extraction rows are
alternatives, not a sum; the refining rows are alternatives to each other.

| Step and variant | Sourced figure (basis of the source) | Per t of MSG (*Calculated* where converted) |
| --- | --- | --- |
| Fermentation, high-performance temperature-sensitive strain (3 of 16 producers) | glucose 1.3–1.5 t, steam 1.7–4.3 t, power 750–950 kWh, total energy 0.31–0.67 t of coal equivalent, all per t of glutamic acid and excluding extraction; titre 17–18 %; sugar-to-acid conversion 65–68 %; cycle 32 h [7, Tables 5 and 7] | glucose 1.02–1.18 t, steam 1.34–3.38 t, power 590–747 kWh, 0.24–0.53 tce |
| Fermentation, biotin-suboptimal strain (12 of 16 producers) | glucose 1.5–1.7 t, steam 2–5 t, power 870–1,100 kWh, total energy 0.36–0.78 tce per t of glutamic acid; titre 13–14 %; conversion 58–60 %; cycle 30 h [7, Tables 5 and 7] | glucose 1.18–1.34 t, steam 1.57–3.93 t, power 684–865 kWh, 0.28–0.61 tce |
| Extraction A, concentrated isoelectric crystallisation (9 of 16) | sulfuric acid 0.4–0.5 t, water intake zero, liquid ammonia zero, steam 2–4 t, power 400–600 kWh, 0.31–0.59 tce, effluent 3–5 m3 at 300–500 mg/L COD and 100–200 mg/L ammonia nitrogen (the tail-liquor evaporator condensate), all per t of glutamic acid [7, Table 7] | acid 315–393 kg, steam 1.57–3.15 t, power 315–472 kWh, effluent 2.4–3.9 m3 |
| Extraction B, isoelectric plus ion exchange (8 of 16) | water 20–30 t, sulfuric acid 0.85–0.9 t, liquid ammonia 0.4–0.6 t, steam 6–8 t (including effluent evaporation), power 600–900 kWh, 0.85–1.14 tce, effluent 8–15 m3 at 3,000–5,000 mg/L COD and 2,000–3,000 mg/L ammonia nitrogen, per t of glutamic acid [7, Table 7] | water 15.7–23.6 t, acid 668–708 kg, ammonia 315–472 kg, steam 4.7–6.3 t, power 472–708 kWh, effluent 6.3–11.8 m3 |
| Refining, traditional (8 of 16) | activated carbon 0.02–0.04 t, 30 % membrane-grade caustic 0.7–0.8 t, water 4–7 t, steam 4–6 t, power 150–200 kWh, 0.53–0.80 tce, effluent 3–5 m3 at 300–500 mg/L COD, per t of MSG [7, Table 7] | as stated; the caustic is 210–240 kg of NaOH, against our 213.8 kg floor |
| Refining, batch crystallisation (8 of 16) | carbon 0.006–0.015 t, caustic 0.7–0.8 t, water 3–5 t, steam 2–3 t, power 80–110 kWh, 0.27–0.39 tce, effluent 2–3 m3, per t of MSG [7, Table 7] | as stated |
| Refining, continuous crystallisation (1 of 16) | carbon 0.006–0.015 t, caustic 0.7–0.8 t, water 1.2 t, steam 3 t, power 130 kWh, 0.4 tce, effluent 1.5 m3 at 600–1,000 mg/L COD, per t of MSG [7, Table 7] | as stated |
| Whole plant | cleaner-production grades of the Chinese standard: water intake at most 55, 60 or 65 m3/t, total energy at most 1.5, 1.7 or 1.9 tce/t, effluent at most 50, 55 or 60 m3/t; the survey itself found 9–80 m3/t of water, 1.1–1.5 tce/t and 8–70 m3/t of effluent, the low ends being firms that only refine [7, Table 8] | — |

**Our reading of the base case** (*Calculated*, summing the selected variants — temperature-sensitive
fermentation, extraction A, batch crystallisation): glucose 1.0–1.2 t, sulfuric acid 0.32–0.39 t,
caustic 0.21–0.24 t (as NaOH), activated carbon 6–15 kg, steam 4.9–9.5 t, power 1.0–1.3 MWh,
effluent 4.4–6.9 m3 per t of MSG. The steam band sits just under the whole-plant energy band of
[7, Table 8] (1.1–1.5 tce/t is about 8.6–11.7 t of steam at that document's stated conversion
factor), which is the only consistency check available and it passes.

### Stage yields, from the national cleaner-production standard

The Chinese cleaner-production standard for the MSG industry (corn feed) sets graded targets for
every stage of exactly this train, at three levels — internationally advanced, domestically
advanced and domestically basic [11, Table 1]. They are regulatory targets, not measured plant
data, but they are the only stage-by-stage yields we found, and they are self-consistent: the
standard's own overall formula chains them with the starch-to-glucose hydration factor 1.11 and
the factor 1.272, which is the molecular-weight ratio of MSG monohydrate to glutamic acid
(*Calculated*: 187.13/147.13 = 1.2719 — the same factor used throughout this brief, inverted).

| Stage | Advanced / domestic-advanced / basic | Note |
| --- | --- | --- |
| Starch saccharification yield | ≥99.5 / 99.0 / 98.0 % | upstream of our boundary |
| Fermentation sugar-to-acid conversion | ≥63.0 / 60.0 / 57.0 % | below the 65–68 % the later survey claims for the temperature-sensitive strain [7] |
| Fermentation acid-production rate (titre) | ≥13.5 / 12.0 / 10.0 % | |
| Glutamic acid extraction yield, isoelectric + ion exchange | ≥98.0 / 96.5 / 95.0 % | |
| Glutamic acid extraction yield, concentrated isoelectric | ≥90.0 / 88.0 / 84.0 % | the yield cost of the low-effluent route |
| Refining yield | ≥98.5 / 96.5 / 95.0 % | |
| Overall MSG from pure starch | ≥85.4 / 78.1 / 71.2 % (ion exchange); ≥78.4 / 71.2 / 62.9 % (concentrated isoelectric) | |
| Maize (at 14 % moisture) per t of MSG | ≤1.7 / 1.9 / 2.2 t (ion exchange); ≤1.9 / 2.1 / 2.3 t (concentrated isoelectric) | cradle figure: it includes the wet mill |
| Water intake | ≤55 / 60 / 65 m3/t | |
| Purchased energy | ≤1.5 / 1.7 / 1.9 t of coal equivalent per t | |
| Spent fermentation mother liquor | ≤8 / 9 / 10 m3/t | |
| Effluent, COD and ammonia nitrogen generated before treatment | ≤50 / 55 / 60 m3/t; ≤100 / 110 / 120 kg/t; ≤15 / 16.5 / 18 kg/t | |
| Required recovery | corn and starch residues and cell protein to feed, 100 %; spent mother liquor used, 100 %; cooling water reuse ≥85 / 80 / 75 %; steam condensate reuse ≥70 / 60 / 50 % | the tail-liquor work-up is not optional under this standard |

**For the base case** (concentrated isoelectric, domestically advanced grade) this gives
0.60 × 0.88 × 0.965 = 51 % of the fermentable sugar's glutamate ending up in the product
(*Calculated*), which is the number an entry has to reproduce.

### Effluent streams, by origin

Typical strengths before treatment, for the streams the flowsheet separates [12, Table 1]: the
ion-exchange tail liquor is the extreme one at pH 2 with 38,000 mg/L COD, 22,000 mg/L BOD5,
11,000 mg/L ammonia nitrogen and 10,000 mg/L suspended solids; resin wash water pH 4.5 with
16,000 mg/L COD and 3,000 mg/L ammonia nitrogen; sugar-preparation wash water pH 5.0 with
12,000 mg/L COD; sterilisation and tank-wash water pH 7.5 with 14,000 mg/L COD; carbon-column
rinse pH 7.0 with 1,100 mg/L COD; dirty condensate pH 7.0 with 500 mg/L COD. The same guide
directs that the tail liquor go to the recovery section rather than to treatment, and that
sulfate-bearing resin wash water be kept out of the anaerobic stage [12, §7.2.2, §7.3].

### Two inconsistencies to resolve before modelling

1. **The glucose row of [7] contradicts its own conversion row.** A sugar-to-acid conversion of
   65–68 % implies 1.47–1.54 t of glucose per t of glutamic acid, but the same cell gives
   1.3–1.5 t. The low end, 1.3 t/t, is 0.77 g/g, i.e. 94 % of the carbon maximum of 0.8167 g/g we
   *Calculate* above — not credible once cell growth is counted. **Use the conversion-derived
   1.5 t/t (1.18 t per t of MSG) and treat 1.3 t/t as an outlier**, or find the basis on which the
   glucose figure is stated (dry starch? glucose as syrup?). Flagged **OPEN**.
2. **Titre varies 4× across sources, but the high end is now corroborated twice.** 17–18 % in the
   survey [7] and 13.5 % as the top regulatory grade [11, Table 1]; 154 g/L in the control run of
   a CC BY study, at 65.6 % glucose conversion [13, Results, Fig. 9] — which is the survey's
   conversion band reproduced independently, in a 30 L fermenter, and which also contradicts the
   glucose row in the same way as point 1; 120 g/L in the production broth of a patent
   [3, Example 1]; 41.7 g/L in the lignocellulosic laboratory run [4]. Fermenter volume per tonne
   scales directly with titre: 4.5 m3 at 175 g/L, 5.1 m3 at 154 g/L, 6.6 m3 at 120 g/L and 18.9 m3
   at 41.7 g/L of broth per t of MSG (*Calculated*; percentages are read as g/L, i.e. a broth
   density of 1 kg/L, **ASSUMED**). **Model at 150–180 g/L**, keep 120 g/L as the conservative
   case, and treat [4] only as the lower bound of what the open literature reproduces on a
   lignocellulosic feed.

### Fermentation performance, each figure with its locator

| Figure | Value | Scale | Source |
| --- | --- | --- | --- |
| Titre, industry survey | 17–18 % acid in the broth (temperature-sensitive strain); 13–14 % (biotin-suboptimal strain) | 16 Chinese producers | [7, Table 7] |
| Cycle time | 32 h; 30 h respectively | as above | [7, Table 7] |
| Yield on sugar | 65–68 %; 58–60 % sugar-to-acid conversion | as above | [7, Table 7] |
| Titre, production broth | 120 g/L glutamic acid with 11 g/L ammonium nitrogen and 16.9 g/L organic nitrogen, from beet molasses and starch hydrolysate | a broth the patent takes as feed; capacity not stated | [3, Example 1] |
| Titre and yield, documented run | 41.7 g/L in 48 h at 0.50 g per g of glucose (24.4 g/L in 72 h for the biotin-limited control) | 3 L fermenter, 800 mL working volume | [4, Abstract, Results, Fig. 2] |
| Temperature, pH, aeration | 32 °C, pH 7.0 on 20 % ammonium hydroxide, 1.4 vvm, dissolved oxygen 10 % of saturation in growth and 40 % in accumulation | as above | [4, Methods] |
| Trigger | Penicillin at OD600 8–9; the strain is a biotin auxotroph and does not accumulate glutamate at the roughly 22.5 µg/L biotin of the hydrolysate against 0.21 µg/L in the complex medium | as above | [4, Methods, Results] |
| Titre, yield and conditions, 30 L scale | 154 g/L and 65.6 % glucose conversion in the control (177 g/L and 68.3 % with a trypsin feed); 34 °C rising 0.5 °C every 4 h to 36 °C, pH 7.2 on ammonia water, 400 rpm, 0.5 m3/h of air, 34–36 h, 14 L working volume in a 30 L fermenter | 30 L fermenter | [13, Methods and Results, Fig. 9] |
| Plant fermenter size | 230,000 L main fermenters (three), 40,000 L seed fermenters (three); inspectors reckon about 500 m3 of installed fermenter volume per 10 kt/a of MSG | operating US plant; Chinese inspection practice | [9, equipment list and emission points EP-4 to EP-7, EP-19, EP-20]; [12, §7.1.1] |
| Agitation power, oxygen transfer, cooling duty | nothing at plant scale. The only sourced aeration figures are laboratory: 1.4 vvm [4] and 0.5 m3/h on 14–20 L, i.e. roughly 0.4–0.6 vvm (*Calculated*) with 400 rpm [13] | — | **OPEN** at plant scale |

### Downstream step yields

| Step | Figure | Source |
| --- | --- | --- |
| Cell and solids removal by ultrafiltration with diafiltration | 99 % of the glutamic acid recovered in the permeate; the permeate is diluted to 95 g/L and transmits 46 % at 750 nm, so decolourisation is still needed | [3, Example 1] |
| Decolourisation | a tertiary-amine resin raised transmittance from 46 % to 87 % in one run and to 81 % in another, the latter followed by carbon at 65 °C | [3, Examples 2 and 3] |
| Isoelectric crystallisation of glutamic acid | conditions only: sulfuric acid into a 127 g/L MSG solution at 25 °C; the conventional comparison seeds with α-form crystals at pH 5.0, stirs 30 min and adds the rest of the acid over 3 h. The patent reports crystal form, not yield | [6, Example 1, Comparative Example 1, Reference Example 1] |
| Salt splitting and elution (variant B′) | resin loadings 0.4–0.9 eq/L depending on flow; eluted with 40–80 g/L caustic, giving MSG in solution directly, the raffinate ammonia distilled for recycle to the fermentation | [3, Examples 2, 5–8] |
| MSG crystallisation (variant B′) | from 735 g of glutamic acid loaded, evaporation at 65 °C under vacuum and crystallisation gave 350 g of MSG at 99.5 % purity: 47 % **per pass**, mother liquor returned to the elution step | [3, Example 9] |
| Extraction and refining yields of the selected train | 84–90 % extraction and 95–98.5 % refining, as graded regulatory targets | [11, Table 1]; see the stage-yield table above |
| **Within-stage detail** (crystallisation yield per crop, mother-liquor purge, carbon loading and regeneration, drying) | — | **OPEN**. [7] gives inputs and effluents per tonne, [11] gives stage yields, neither gives the internal splits |

### Spent streams and by-products

| Stream | What is known | Status |
| --- | --- | --- |
| Tail liquor (spent broth) | It is worked up, not discharged: 14 of 16 surveyed producers recover cell protein by flocculation and flotation, 13 spray-granulate the residue into an organic compound fertiliser and 2 crystallise ammonium sulfate from it; the fertiliser line itself uses 70–90 kWh/t and 0.3–0.4 tce/t of fertiliser and vents 20,000–25,000 m3/t of flue gas [7, Tables 5 and 7] | Co-product allocation is a real decision for this entry |
| Ammonium sulfate | formed when the acidulation meets the broth's ammonium: 353 kg/t of product at the stoichiometric floor (*Calculated*), and crystallised deliberately by 2 of 16 producers [7, Table 5] | Sold, land-applied or treated: **OPEN** |
| Process effluent | 2.4–3.9 m3/t of product for extraction A, plus 2–3 m3/t for batch refining [7, Table 7, *Calculated* conversion] | Treated outside the boundary |
| Fermenter off-gas | CO2 with the spent air; the plant permit treats the fermenter vents as emission points with mist eliminators and cyclones [9] | Composition **OPEN** |

## Gaps that have to be closed before an entry is built

1. **The glucose-versus-conversion contradiction in [7]** (above). It changes the main feed by
   about 15 %.
2. **Within-stage recovery detail.** The stage yields are now sourced [11], but they are
   regulatory grades, not plant measurements, and they do not give crystallisation yields per
   crop or mother-liquor purge rates. Only the ion-exchange variant has a measured chain [3].
3. **MSG solubility and the crystallisation water balance**, which set the evaporation duty — the
   largest energy item. Not sourced here.
4. **Aeration and cooling.** No open source gives the oxygen transfer rate, agitator power or
   fermenter cooling duty; `l-lysine-1` D-009 leaves the same gap.
5. **Grades.** Whether a feed- or technical-grade glutamate exists beside the food grade, and
   whether it skips decolourisation and recrystallisation, is **OPEN**; the equivalent question
   decided `l-lysine-1`'s whole recovery train.
6. **A world production volume** from an open source. For China: output rose from 1.10 Mt in 2002
   to 2.55 Mt in 2009, by then the world's largest, with 48 full-chain producers and 18 that only
   refine purchased glutamic acid, and eight plants above 100 kt/a making 90 % of the total
   [12, Annex 2 §1]; [7] gives 2.16 Mt for 2010, which does not sit easily beside the 2009 figure
   of [12] — the two government documents are not reconciled and neither states its basis.
   [8] gives capacity figures for China, Indonesia and the EU. No global total was found; the
   amino acid sector as a whole was about 9.8 Mt/a and some US$21 bn in 2020 [5].
7. **The JECFA monograph for the sodium salt** could not be retrieved (the file is missing from
   the series we could reach); the database entry [2] and the EU specification [1] carry the
   identity and the limits used here.

## Source register

Every source below is open and was read by us at the locator given. Facts and numbers are used in
our own form and our own units; no text, table or figure from any of them is reproduced or
translated verbatim.

1. Commission Regulation (EU) No 231/2012 laying down specifications for food additives, Annex,
   entry **E 621 monosodium glutamate**.
   [EUR-Lex, CELEX 32012R0231](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32012R0231).
   Read for the identity and every purity limit quoted. Reuse: EUR-Lex documents may be reused
   under Decision 2011/833/EU with the source acknowledged.
2. JECFA entry for **monosodium L-glutamate**: INS 621, CAS 142-47-2, evaluated at the 31st JECFA
   (1987) with a group ADI "not specified" for glutamic acid and its ammonium, calcium, potassium,
   magnesium and sodium salts.
   [WHO JECFA database, chemical 2257](https://apps.who.int/food-additives-contaminants-jecfa-database/Home/Chemical/2257).
   The monograph PDF for the sodium salt was not retrievable; the sibling monograph for the
   ammonium salt ([FAO, Additive-289](https://www.fao.org/fileadmin/user_upload/jecfa_additives/docs/Monograph1/Additive-289.pdf))
   was read to confirm the format and the shared group ADI. Reuse: WHO/FAO material with attribution.
3. **US 5,907,059 A**, "Process for the preparation of monosodium glutamate" (Cami and Eyal; from
   PCT/IB96/00286 = WO 96/31459; priority 1995-04-07, filed 1996-04-04, issued 1999-05-25, to the
   Amylum/Tate & Lyle group; lapsed 2007).
   [Google Patents](https://patents.google.com/patent/US5907059A/en). Description and Examples 1–9
   read. Expired US patent; cited and paraphrased.
4. Wen, J., Xiao, Y., Liu, T., Gao, Q., Bao, J. (2018) **Rich biotin content in lignocellulose
   biomass plays the key role in determining cellulosic glutamic acid accumulation by
   *Corynebacterium glutamicum***, *Biotechnology for Biofuels* **11**, article 132,
   [doi:10.1186/s13068-018-1132-x](https://doi.org/10.1186/s13068-018-1132-x), CC BY 4.0. Abstract,
   Results and Methods read. A laboratory result on a lignocellulosic feed: used here for the
   fermenter operating conditions and as the lower bound on titre, not as plant performance.
5. Wolf, S., Becker, J., Tsuge, Y., Kawaguchi, H., Kondo, A., Marienhagen, J., Bott, M.,
   Wendisch, V. F., Wittmann, C. (2021) **Advances in metabolic engineering of *Corynebacterium
   glutamicum* to produce high-value active ingredients for food, feed, human health, and
   well-being**, *Essays in Biochemistry* **65**(2), 197–212,
   [doi:10.1042/EBC20200134](https://doi.org/10.1042/EBC20200134), CC BY. Read for the 2020 amino
   acid market volume and value only; it gives no per-amino-acid tonnage.
6. **EP 2 163 539 A1**, "Method for precipitating alpha-crystals of glutamic acid" (Ajinomoto
   Co., Inc.; priority JP 2007-127524 of 2007-05-14, filed 2008-05-08, published 2010-03-17).
   [EPO publication server](https://data.epo.org/publication-server/rest/v1.2/patents/EP2163539NWA1/document.html).
   Examples read for the acidulation conditions and the seeded comparison.
7. Ministry of Environmental Protection of the People's Republic of China (September 2014),
   **drafting explanation for the feasible-technology guideline on pollution prevention and
   control in the monosodium glutamate industry** (project 8.3.1; prepared by Beijing Technology
   and Business University, the Chinese Research Academy of Environmental Sciences and the China
   Light Industry Cleaner Production Centre).
   [MEE, W020140924491516346185.pdf](https://www.mee.gov.cn/gkml/hbb/bgth/201409/W020140924491516346185.pdf).
   Read in the original (Chinese) at Fig. 7 (process flow and pollution nodes), Table 3
   (technology inventory), Table 5 (how many of the 16 surveyed producers use each technology),
   Table 7 (resource, energy, emission and cost indicators per technology) and Table 8 (industry
   energy, water and effluent levels against the HJ 444-2008 cleaner-production standard), plus
   the 2010 national output figure. The per-tonne figures quoted above are the ranges this
   document reports for each technology; every conversion to the MSG basis is ours.
   **Status caveat:** the guideline this explains was published for comment
   ([the draft itself](https://www.mee.gov.cn/gkml/hbb/bgth/201409/W020140924491516244981.pdf)
   carries "draft for comment" on its cover, checked by us); we did not confirm that a final
   version was issued, so treat it as a surveyed draft, not a standard in force. Reuse: a PRC
   government technical document; used as facts with attribution, nothing copied or translated
   verbatim.
8. Commission Implementing Regulation (EU) 2021/633 of 14 April 2021 (expiry review of the
   anti-dumping measures on monosodium glutamate from China and Indonesia).
   [EUR-Lex, CELEX 32021R0633](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32021R0633).
   Read at recitals 147 and 149 (Chinese capacity, and one producer's 940,000 t/a in 2015 rising
   to 1,330,000 t/a in 2019 at 80 % utilisation), recital 158 (Indonesia, about 240,000 t/a of
   capacity against about 200,000 t of production in July 2018–June 2019) and Table 7 (the Union
   industry's capacity range). Reuse: Decision 2011/833/EU, with attribution.
9. Iowa Department of Natural Resources, **Title V operating permit 23-TV-001-M001**, Ajinomoto
   Health and Nutrition North America, Inc. — AFI, Eddyville, Iowa, issued 15 May 2024.
   [Iowa DNR](https://www.iowadnr.gov/media/2922/download). Read at the equipment list and the
   emission-point pages for the fermenter ratings (40,000 L seed, 230,000 L main) and for the
   presence of the soda-ash, activated-carbon, separator, dryer and cooler units. Reuse: a US
   state public record.
11. **HJ 444-2008, Cleaner production standard — monosodium glutamate industry** (national
    environmental protection standard of the People's Republic of China, approved 27 September
    2008, in force 1 November 2008; drafted by the China Light Industry Cleaner Production
    Centre, the Chinese Research Academy of Environmental Sciences and the China Fermentation
    Industry Association).
    [MEE, W020111121509783568799.pdf](https://www.mee.gov.cn/ywgz/fgbz/bz/bzwb/other/qjscbz/200810/W020111121509783568799.pdf).
    Read in the original at §4.2 Table 1 (the graded indicators quoted in the stage-yield table)
    and §5.3 (the definitions and the overall-yield formula, including the 1.11 and 1.272
    factors). It applies to corn-based MSG plants and states its product basis as MSG of 99 %.
    Reuse: a PRC national standard; used as facts with attribution, nothing copied or translated
    verbatim.
12. Ministry of Environmental Protection of the People's Republic of China (October 2010),
    **on-site environmental inspection guide for the monosodium glutamate industry (trial)**.
    [MEE, W020101101583459441559.pdf](https://www.mee.gov.cn/gkml/hbb/bgt/201011/W020101101583459441559.pdf).
    Read in the original at §7.1 (the 30 kt/a retirement floor, the 500 m3 per 10 kt/a sizing
    rule, and the 2005 bar on the traditional process for new projects), §7.2–7.3 (stream
    segregation), Table 1 (typical strengths of each effluent stream) and Annex 2 §1 (industry
    structure and output). It is advisory, not mandatory, and says so. Reuse: as above.
13. Liu, X. (2019) **Effects of proteases on L-glutamic acid fermentation**, *Bioengineered*
    **10**(1), 646–658, [doi:10.1080/21655979.2019.1688224](https://doi.org/10.1080/21655979.2019.1688224),
    PMC8553364, CC BY 4.0. Methods and Results read for the control run: 154 g/L at 65.6 %
    glucose conversion in a 30 L fermenter, with the temperature ramp, pH, agitation and aeration
    quoted above. Used as independent corroboration of the industrial titre and conversion bands.
14. The Ullmann and Kirk-Othmer cross-references recorded on #845, and the LCI-database name
    crosswalk in the same issue, were used as **pointers only** — to find which routes exist and
    which products are made where. No value, table, figure or passage from them, and no value from
    any licensed life-cycle database, is used in this brief.

### Leads found but not read here

Listed so that the next pass does not repeat the search. **We did not open these; nothing from
them is used above.** Annual reports of Fufeng Group (HKEX 0546) and Meihua Holdings (SSE 600873)
for company capacities; US EPA ECHO discharge-monitoring reports for the Eddyville site (NPDES
IA0065692) for raw process-effluent strength; Commission Implementing Decision (EU) 2019/2031 (the
food, drink and milk BAT conclusions) for emission levels that would bind an EU plant; US ITC
publications on MSG from China and Indonesia; and a Research Square preprint with a maize-to-MSG
inventory whose impact results are built on a licensed database and therefore may not be used here.
