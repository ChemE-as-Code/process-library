# L-Aspartic acid and L-alanine from fumaric acid

**Decision for [#1610](https://github.com/ChemE-as-Code/process-library/issues/1610)** — stop at dry crystalline L-aspartic acid. This gives a usable intermediate for aspartame (#1535) or polyaspartates (#1214) and a single recovery yield to verify. Alanine consumes that intermediate. Selling both would require a specified diversion before acid recovery and a second purification balance. No candidate ID is reserved. Calculation maturity and review remain unassessed.

## Overlap and route choice

Neither target has a dedicated entry in `coverage.yaml`. The issue links under #306, #174 and the amino-acid umbrella #845 distinguish products from the shared immobilised bed (#1175). No child is proposed. The library's `fumaric-acid-1` uses `maleic-anhydride-1` (#478 upstream topic) and supplies resin grade. Check residual maleate and thiourea before considering that supply for food use. `ammonia-1` is the ammonia interface. Glucose fermentation in `l-lysine-1`, hydantoin chemistry in `dl-methionine-1` and monochloroacetate amination in `glycine-1` do not cover fumarate amination.

Choose aspartase for its L-selectivity and published continuous column data [1–3]. A racemic chemical synthesis would add optical resolution. Direct sugar fermentation avoids purchased fumarate but needs a separate broth yield and purification basis [3]. Sugar fermentation to alanine [5] also bypasses the common aspartate intermediate and serves a different product market. No cost ranking is implied.

## Gate-to-gate basis

| Item | Working definition | Evidence |
| --- | --- | --- |
| Functional unit | 1 t dry crystalline L-aspartic acid on pure equivalent basis, unpackaged | **ASSUMED** |
| Scale | 1,000 t/year over 8,000 operating hours, hence 125 kg/h for scaling only | **ASSUMED** |
| Location | Generic EU site, no site utility mix selected | **ASSUMED** |
| Purchased feeds | Dry fumaric acid solid and liquid anhydrous ammonia, both pure equivalents, demineralised water and 30 wt% aqueous HCl | **ASSUMED** |
| Column feed benchmark | Aqueous ammonium fumarate 1 mol/L with magnesium ions at 1 mmol/L | [1] |
| Release target | Food ingredient, ≥99% dry assay as a screening target. Optical purity, moisture, microbial and residual monomer limits await a buyer specification | **ASSUMED** |
| Limits | Receipt through drying, including effluent collection. Exclude feed and catalyst manufacture, external waste treatment, packaging and downstream synthesis | **ASSUMED** |

## Conversion and recovery

Dissolve and neutralise the feed, then pump through a liquid-filled packed bed of polyacrylamide-entrapped *E. coli*. Benchmark pH 8.5, 37 °C and space velocity 0.8 per hour [1]. Pressure drop and allowable gel compression remain open. Test first-order activity decay against the roughly 120-day half-life in [2]. This is a separate experimental benchmark, not a replacement interval. Include a switch for residual fumarase hydration of fumaric acid with water to malic acid (C4H6O5) [3].

**ASSUMED recovery sequence** — filter out cell and gel fines, acidify with HCl toward minimum solubility, cool, centrifuge and wash. Redissolve, polish with activated carbon, filter, recrystallise, wash and dry. Test both crops for salt carryover and the final crystals against the release specification. Collect combined liquors for treatment pending a chloride and impurity purge study. Food-grade qualification remains open.

**Alanine comparison only.** Method E in [4] models separate κ-carrageenan beds with *E. coli* followed by *Pseudomonas dacunhae* aspartate β-decarboxylase at 37 °C, adjusting from pH 8.5 to 6.2 between beds. Following the route pointer [7], keep the second bed closed under pressure to retain dissolved CO2, then separate gas on letdown before evaporation and crystallisation. Assess carbon polishing, washing and drying separately. Pressure, residence time and second-bed life are unknown. **ASSUMED** for sensitivity only, vary its activity half-life around the first-bed benchmark. No evidence establishes equal stability.

## Mass check

Per tonne of dry acid, use rounded formula masses in kg/kmol. **ASSUMED** complete single-pass conversion and selectivity, two NH3 per fumarate for diammonium feed, one HCl per excess NH3, 95% combined crystal recovery and zero recycle. This limiting case omits magnesium salt, pH trim beyond stoichiometry and volatile losses. Actual conversion and recovery need measurements.

- C4H4O4 + NH3 → C4H7NO4. Required extent = 1,000 / (133.10 × 0.95) = 7.90858 kmol.
- NH3 + HCl → NH4Cl. Of 269.37 kg ammonia, half enters product and dissolved amino acid together, half becomes ammonium chloride.
- Inputs in kg = 7.90858 × (116.07 + 2 × 17.03 + 36.46) = 917.95 fumaric acid + 269.37 ammonia + 288.35 HCl = 1,475.67 by rounded streams.
- Outputs in kg = 1,000 crystals + (1,000 / 0.95 − 1,000) dissolved acid + 7.90858 × 53.49 salt = 1,000 + 52.63 + 423.03 = 1,475.66. Residual +0.01 kg (0.0007%) from rounding. Mother liquor carries 475.66 kg solutes. For W kg total water including approximately 673 kg from HCl solution, wash and make-up, add W to inputs and W − E to liquor plus E kg evaporated water. Neither W nor E is established.
- Reference CO2 = zero. For the alternative route at complete conversion, C4H7NO4 → C3H7NO2 + CO2. Per tonne of alanine formed before recovery, 1,000 × 133.10 / 89.09 = 1,493.99 kg aspartic acid equivalent gives 1,000 kg alanine and 1,000 × 44.01 / 89.09 = 493.99 kg CO2. Dissolved and vented carbon together must close this amount.

## Next deliverable and limitations

Prepare a block flow diagram with a once-through case and a liquor recycle case. The weakest inputs are crystal recovery and ammonia excess. Obtain titration and solubility data before fixing acid dose, recycle or evaporation. Test an electrolyte NRTL model against aqueous speciation, solid equilibrium and ammonia volatility. Add carbonate equilibria for the extension. No suitable open specific electricity (pumping and centrifuges), steam (redissolution and drying), cooling (neutralisation and crystallisation) or fuel figures were found in the references reviewed. Carrier plus cells in kg/t requires bed charge and tonnes made between replacements.

Review NH3 inhalation and splash exposure [6], heat release during pH swings, chloride corrosion, blocked-bed pressure and CO2 accumulation on letdown. Check materials compatibility, vent scrubbing and spent gel disposal before equipment selection. Review of the brief and project decisions remain pending.

## Source register

Public access below permits checking the cited facts. Use original summaries only, with no imported text, graphics or datasets.

1. [Applied Microbiology 27 (1974), 886–889](https://pmc.ncbi.nlm.nih.gov/articles/PMC380171/), DOI 10.1128/am.27.5.886-889.1974. Open abstract read for the column experiment.
2. [Sato et al., Biotechnology and Bioengineering 17 (1975), 1797–1804](https://pubmed.ncbi.nlm.nih.gov/1106792/), DOI 10.1002/bit.260171209. Public abstract read for decay only.
3. [Fermentation 7 (2021), article 49](https://doi.org/10.3390/fermentation7020049), production-route comparison and fumarase discussion. Open review excerpts consulted.
4. [Journal of Chemical Engineering of Japan 19 (1986), pp. 31–35](https://www.jstage.jst.go.jp/article/jcej1968/19/1/19_1_31/_pdf), DOI 10.1252/jcej.19.31. Open PDF sections on immobilisation and Method E read. Simulation conditions only.
5. [Antonie van Leeuwenhoek (1995), pp. 273–280](https://pubmed.ncbi.nlm.nih.gov/8821781/), DOI 10.1007/BF00874136. Abstract on monosaccharide fermentation read publicly. Evidence of route feasibility only.
6. [NIOSH Pocket Guide, Ammonia](https://www.cdc.gov/niosh/npg/npgd0028.html), public exposure routes and target organs entries consulted.
7. [Ullmann’s, Biocatalysis, 2. Immobilized Biocatalysts, pub2](https://doi.org/10.1002/14356007.a14_001.pub2), §7.4.2 pp. 514–517 and §2.3.3.3 pp. 490–491. Read reported in #1610, chapter not independently accessed here. Restricted pointer only, no numerical inputs or reproduced material.
