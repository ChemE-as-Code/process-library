# Thiourea from calcium cyanamide, hydrogen sulfide and carbon dioxide

**First model proposed for [#1684](https://github.com/ChemE-as-Code/process-library/issues/1684)**: a continuous reaction of calcium cyanamide slurry with hydrogen sulfide and carbon dioxide, followed by H2S stripping, filtration of the calcium carbonate, vacuum evaporation, cooling crystallisation and drying. Candidate name `thiourea-1`; no process ID is reserved. This is an unreviewed brief: maturity is unassessed, and grade, capacity and co-product treatment await agreement. Numbers in parentheses such as (1) point to the source register, which also states the licence of each source. Numerical inputs come only from sources with an established open licence or public reuse terms (1, 2, 3, 4). Every other design value is **ASSUMED** or left open.

## Route choice and variants

- **Cyanamide with H2S and CO2 (selected).** The CO2 binds the calcium as carbonate, so one mole of H2S is enough per mole of cyanamide. An expired patent gives examples up to a 250 L reactor (1). These are semi-batch, so they support the chemistry and not a continuous reactor design.
- **Cyanamide with H2S alone (variant).** CaCN2 + H2S + 2 H2O → CH4N2S + Ca(OH)2. The calcium leaves mainly as hydroxide sludge. Another patent describes a continuous two-stage version: 40–60 °C under vacuum, where boiling water removes the reaction heat, then 70–80 °C at atmospheric pressure for 0.5–1 h, with a 94% average yield (2). Its reactor arrangement is the best continuous precedent found and could be combined with CO2 addition (**ASSUMED**, untested).
- **Attached to strontium or barium carbonate (variant).** A works in Zaozhuang, China, feeds its thiourea reactors with the carbonation off-gas of a strontium carbonate plant, a mixture of H2S and CO2 (5). It runs in batches and lists no evaporator: it crystallises against chilled water and returns the mother liquor. The report's reuse rights are not stated, so none of its numbers are used here.
- **Ammonium thiocyanate rearrangement (not industrial per #1684).** Molten salt at 140–170 °C reaches at most about 25% conversion (1).
- **Carbon disulfide with ammonia (not industrial per #1684).** 2 NH3 + CS2 → CH4N2S + H2S. A Chinese patent application proposes it with a base or molecular sieve catalyst and claims no solid waste (6). No operating plant was found.
- **Substituted thioureas (out of scope).** These use separate syntheses from isothiocyanates, carbon disulfide or substituted cyanamides. Treat them as a later variant with its own boundary.

## Overlap with the library

No entry in `coverage.yaml` makes thiourea or calcium cyanamide.

| Existing entry or issue | Relation to this brief |
| --- | --- |
| `fumaric-acid-1` | Consumes thiourea as isomerisation catalyst. Its supply is the `thiourea` estimate proxy in `lci/mappings.yaml`, which a modelled process would replace |
| [#935](https://github.com/ChemE-as-Code/process-library/issues/935) cyanamides | Upstream calcium cyanamide. Carbide removal belongs there; this plant only sets the feed limit |
| [#1033](https://github.com/ChemE-as-Code/process-library/issues/1033), `sulfur-recovery-1`, `acid-gas-removal-1` | H2S supply. The two processes treat acid gas and do not sell purified H2S, so neither is a direct supplier. Their gas treatment is useful for the off-gas section |
| `carbon-disulfide-1` ([#891](https://github.com/ChemE-as-Code/process-library/issues/891)) | Feed of the alternative route only |
| `lime-1`, `hydrated-lime-1` | Not feeds here. `lime-1` is upstream of carbide; both are possible comparisons for a use of the lime cake |
| `alkali-cyanates-1` | A design brief for cyanates from urea. Different chemistry, no shared step |
| [#1527](https://github.com/ChemE-as-Code/process-library/issues/1527), [#1546](https://github.com/ChemE-as-Code/process-library/issues/1546), [#1257](https://github.com/ChemE-as-Code/process-library/issues/1257) | Derivatives and uses, outside the gate |

## Proposed basis and battery limits

| Item | Basis | Evidence |
| --- | --- | --- |
| Functional unit | 1 t dry crystalline thiourea, CH4N2S, at the plant gate | **ASSUMED** 100% for the ideal balance |
| Product grade | Assay, moisture, thiocyanate and ash limits open | No specification with open reuse terms was found. The 95.6–98.4% purities in 1 are single-crop results, not a grade |
| Capacity | Unset. The continuous example in 2 equals about 0.7 kt/a | Own calculation from example 7 of 2 at the operating time below. A scale check, not a proposal |
| Operating time | 8,000 h/a | **ASSUMED**, about 91% availability for a continuous plant |
| Geography | Europe, site unspecified | **ASSUMED** |
| Calcium cyanamide | Technical solid with 46.3 wt% CaCN2 and 35.9 wt% CaO as a test assay; merchant assay open | Example 4 of 1. Other patents use richer material (2) |
| Carbide in the cyanamide | None detectable; numerical limit open | Water and carbide form explosive acetylene, so carbide-free feed is required (7, qualitative). The detection criterion is **ASSUMED** |
| Hydrogen sulfide | Purified gas at the gate; pressure and purity open | **ASSUMED** |
| Carbon dioxide | Gas at the gate; source and purity open | **ASSUMED** |
| Included | Slurry preparation, reaction, H2S stripping and off-gas scrubbing, cake filtration and washing, evaporation, crystallisation, centrifuging, drying, mother-liquor recycle and purge | #1684, **ASSUMED** split |
| Excluded | Carbide and cyanamide manufacture, H2S and CO2 production, processing of the lime cake after the gate, purge incineration, packaging, distribution and use | **ASSUMED** |

## Ideal balance per tonne

CaCN2 + H2S + CO2 + H2O → CH4N2S + CaCO3

This is the net equation. **ASSUMED**: pure feeds, complete conversion and recovery, and no purge or moisture. Atomic masses (kg/kmol) are those of the MIT-licensed `chemicals` library (4): Ca 40.078, C 12.0107, N 14.0067, H 1.00794, O 15.9994, S 32.065. With n = 1000 / 76.1209 = 13.1370 kmol:

| Component | Molar mass, kg/kmol | In, kg | Out, kg |
| --- | ---: | ---: | ---: |
| CaCN2 | 80.1021 | 1052.302 | |
| H2S | 34.0809 | 447.721 | |
| CO2 | 44.0095 | 578.153 | |
| H2O consumed | 18.0153 | 236.667 | |
| Thiourea | 76.1209 | | 1000.000 |
| CaCO3 | 100.0869 | | 1314.842 |
| Total | | 2314.842 | 2314.842 |

Closure residual: 2314.842 − 2314.842 = **0.000 kg (0.000% of input)** at the displayed precision; the rounded input rows add to 2314.843. This checks the stoichiometry only.

**Free lime roughly doubles the cake.** Technical cyanamide carries free CaO, which also takes up CO2. For the test assay above at 100% yield, a tonne of thiourea needs 2.27 t of cyanamide, whose free CaO adds 1.46 t of CaCO3 to the ideal 1.31 t. The total is 2.77 t of CaCO3, and the CO2 demand rises from 0.58 to 1.22 t. Example 4 of 1 supports this: its CO2 feed (21.4 kg) equals the calculated demand of cyanamide plus free lime (21.4 kg). Carbon and other insolubles in the feed, cake moisture and yield losses add to the cake and are open.

## The lime co-product under the system model

Two uses are on record: brick and cement works took most of a German producer's lime (7), and the Chinese works uses its cake as sorbent for flue-gas desulfurisation (5). Neither source gives a price. Under [the system model](../system-model.md) there are three ways to treat it:

- **Co-product (section 2).** It far exceeds 1% of the output mass, so the price ratio decides. Above 5 the rule gives economic allocation, otherwise mass allocation. Mass allocation would put 57% of the burden on the CaCO3 in the ideal case and 73% at the calculated 2.77 t/t.
- **Residue to material recovery (section 3).** The cake leaves without burden and without credit, and thiourea carries the whole process.
- **Waste to landfill.** The treatment stays with thiourea.

The existing proxy treats the cake as a waste and not as a co-product. **Question for the maintainers:** is the cake a product or a recovered residue, and what is its open gate price? This brief does not decide. The outcome also affects how by-product H2S enters: `sulfur-recovery-1` takes its acid gas free of burden, whereas the proxy assumes H2S made from the elements.

## Evidence needed before simulation

**Conversion and yield.** Reference 1 reports 85–92.5% conversion of CaCN2 and 65–75% single-crop yield. Recalculation from its examples shows points to resolve before use:

- The yields are gross crystal mass, uncorrected for purity. Example 4 gives 69.3% gross and 67.7% as pure thiourea. Examples 3 and 4 also include thiourea returned from an earlier batch.
- Example 1 states 69.05%, but its crystal mass gives 60.8%.
- Example 4 states a 9.89% H2S excess, but its quantities give 1.5%. Examples 1–3 use 18–24%.

The 94% in 2 is with mother-liquor recycle at a stoichiometric H2S feed. Take 90% overall yield as a starting value (**ASSUMED**, below the 94% of 2 because no plant-scale yield with open reuse terms was found) and vary it from 65 to 94%, the range of the two patents.

**No plant balance is available.** A balance for the Chinese works is published (5), but its reuse rights are not stated, so its figures are left out. Measured feed, cake, water and utility flows from a plant remain an explicit gap. Ask an operator for data that may be published, or for permission to use those figures.

**Evaporation is the weakest energy term.** Example 4 of 1 boils 255 L of liquor down to 36 L for 12.2 kg of crystals, about 18 L of water per kg. In a single effect that is about 43 GJ/t at 2.4 MJ/kg (**ASSUMED** rounded latent heat of water). This is a single-pass pilot figure and an upper case. Returning mother liquor as slurry water would lower it, because then mainly the wash water has to be boiled off. The duty depends on slurry strength, wash water and recycle, and must come from the plant water balance.

Solubility in water is a mole fraction of 0.03105 at 293.15 K, 0.03733 at 298.15 K and 0.2218 at 348.15 K (3), or about 135, 164 and 1,204 g per kg of water. Cooling a saturated solution from 75 to 20 °C would thus crystallise about 89% of the thiourea, an ideal limit without impurities. No open figure was found for crystal size, metastable zone or specific steam, cooling or power use.

**Side products and purge.** Slow H2S addition or high temperature lets the cyanamide hydrolyse and form dicyandiamide (2). Hydrolysis also releases ammonia, which the Chinese works scrubs from its cake press (5). Calcium trithiocarbonate and thiocyanate form where lime accumulates, and force a mother-liquor purge (1). A German producer incinerated its waste mother liquor and a thiourea-bearing sludge (7). Missing: the amounts of both, selectivity to each side product, their solubilities, and the purge rate that keeps the product on grade.

**H2S slip and off-gas.** Reference 1 removes residual sulfide with CO2 for 1.6–6 h. A continuous stripper needs liquid-phase equilibria for H2S, CO2, NH3 and calcium, plus a rate for carbonate precipitation. No H2S slip or thiourea emission factor with open reuse terms was found. The scrubber type is open. A caustic scrubber would also absorb CO2, so recycling the H2S to the reactor should be compared with it.

**Dryer.** Reference 1 dries at 50–80 °C. Molten ammonium thiocyanate and thiourea interconvert at 140–170 °C (1), so hot surfaces must stay well below that range; the onset for solid thiourea is open. Crystal moisture after the centrifuge and dust load are missing, so no dryer duty or filter is sized.

**Acetylene from residual carbide.** CaC2 + 2 H2O → C2H2 + Ca(OH)2 releases 0.41 kg of acetylene per kg of carbide. At 0.1 wt% carbide in the feed (**ASSUMED** for illustration) and 2.27 t of cyanamide, that is 0.9 kg per tonne of thiourea, released where H2S, also flammable, is present. Specify feed testing, inert gas in the slurry tank and reactor, and gas detection.

**Toxicity and containment.** `fumaric-acid-1` records thiourea as suspected of causing cancer and of damaging the unborn child (H361d). It can sensitise skin, may affect the thyroid and is toxic to aquatic organisms (8). The design limit for thiourea in workplace air is open. These hazards point to closed solids handling, extraction at the centrifuge, dryer and packing, and no untreated aqueous discharge. H2S toxicity governs the reactor, stripper and filter: keep them closed and connected to the scrubber. Materials of construction need corrosion data for sulfide liquor and were not found.

**Property model.** An electrolyte model such as electrolyte NRTL (**ASSUMED** starting point) for H2O, H2S, CO2, NH3 and Ca²⁺, with thiourea solubility fitted to data and CaCO3, Ca(OH)2 and carbon as solids. No reaction enthalpy or kinetics was found in a form ready to use. Reference 2 states only that the heat of reaction is high.

## Next deliverable

A block flow diagram with the mother-liquor loop, purge and H2S return, and a component balance using a real cyanamide assay with free lime. Check the cake against the calculated 2.77 t/t and the yield against examples 4 (1) and 7 (2). First agree the grade, the capacity, the H2S source and the treatment of the lime. No 3D work is proposed.

## Source register

**Numerical sources**

1. CSIR, [US 6,657,082 B2, Process for the preparation of thiourea](https://patents.google.com/patent/US6657082B2/en), 2003, background, detailed description and examples 1–5. Full text read. Recalculations are this brief's. Reuse basis: see the patent note below.
2. Kersten, Meyer and Neuhaus, [US 3,723,522 A, Production of thiourea](https://patents.google.com/patent/US3723522A/en), 1973, description, Table I and example 7. Machine-read text of the scan, with some garbled characters. Reuse basis: see the patent note below.
3. Li et al., Solubilities and enthalpies of solution for thiourea in ethanol or methanol + water, J. Chem. Eng. Data 2009, 54, 2986–2990, as held in the [NIST ThermoML Archive](https://trc.nist.gov/ThermoML/10.1021/je900543q.html), dataset 3 (thiourea and water). The three values were read from the archive's JSON file, not from the article. The [archive record](https://doi.org/10.18434/mds2-2422) names the [NIST open licence](https://www.nist.gov/open/license), which allows free use and redistribution worldwide with acknowledgement. Source of the data: National Institute of Standards and Technology. Changes made here (2026-12-28): values converted to g per kg of water.
4. C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, `chemicals.elements.periodic_table`, atomic masses of Ca, C, N, H, O and S. [MIT licence](https://github.com/CalebBell/chemicals/blob/master/LICENSE.txt).

Patent note: the [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) state that the text of a US patent is typically not subject to copyright restrictions, except where it carries a notice under 37 CFR 1.71(d). No such notice was found in either text. Google also [credits](https://cloud.google.com/blog/topics/public-datasets/google-patents-public-datasets-connecting-public-paid-and-private-patent-data) its Google Patents Public Data, with IFI CLAIMS Patent Services, as CC BY 4.0; these two records were not looked up in that dataset. Both patents are listed as expired.

**Qualitative sources (no numerical values used)**

5. Zaozhuang Yongli Chemical, [post-evaluation of the environmental impact of the existing works](http://lylchem.com/chinese/show_news.asp?id=279), public notice of 22 October 2019 and the attached report (in Chinese), process description and equipment list. No licence stated.
6. [CN 110511167 A, Synthesis method of thiourea](https://patents.google.com/patent/CN110511167A/en), description. Machine translation read. No licence established for the text.
7. WHO/IPCS, [Concise International Chemical Assessment Document 49, Thiourea](https://inchem.org/documents/cicads/cicads/cicad49.htm), 2003, §4.2 and §4.4. Read. All rights reserved.
8. ILO/WHO, [ICSC 0680, Thiourea](https://inchem.org/documents/icsc/icsc/eics0680.htm), 2001. Open card read. All rights reserved.
9. [Thiourea and Thiourea Derivatives, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a26_803.pub3). Scope pointer from #1684; not accessed for this brief.
10. Library records at the time of writing: `coverage.yaml`, the `thiourea` proxy in `lci/mappings.yaml`, [`fumaric-acid-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/fumaric-acid-1/DESIGN.md) and [`sulfur-recovery-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/sulfur-recovery-1/README.md). Data under CC BY 4.0.
