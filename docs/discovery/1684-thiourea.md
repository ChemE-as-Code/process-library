# Thiourea from calcium cyanamide, hydrogen sulfide and carbon dioxide

**First model proposed for [#1684](https://github.com/ChemE-as-Code/process-library/issues/1684)**: a continuous reaction of calcium cyanamide slurry with hydrogen sulfide and carbon dioxide, followed by H2S stripping, filtration of the calcium carbonate, vacuum evaporation, cooling crystallisation and drying. Candidate name `thiourea-1`; no process ID is reserved. This is an unreviewed brief: maturity is unassessed, and grade, capacity and co-product treatment await agreement. Numbers in parentheses such as (1) point to the source register.

## Route choice and variants

- **Cyanamide with H2S and CO2 (selected).** The CO2 binds the calcium as carbonate, so one mole of H2S is enough per mole of cyanamide. An expired patent gives examples up to a 250 L reactor (1). These are semi-batch, so they support the chemistry and not a continuous reactor design.
- **Cyanamide with H2S alone (variant).** CaCN2 + H2S + 2 H2O → CH4N2S + Ca(OH)2. The calcium leaves mainly as hydroxide sludge. Another patent describes a continuous two-stage version: 40–60 °C under vacuum, where boiling water removes the reaction heat, then 70–80 °C at atmospheric pressure for 0.5–1 h, with a 94% average yield (2). Its reactor arrangement is the best continuous precedent found and could be combined with CO2 addition (**ASSUMED**, untested).
- **Attached to strontium or barium carbonate (variant).** A 5,000 t/a unit in Zaozhuang, China, uses the carbonation off-gas of a strontium carbonate plant, reported as 70% H2S and 30% CO2, in 3 h batches at 50–60 °C and atmospheric pressure (3). Its thiourea equipment list has no evaporator: six reactors, a 25 m² vacuum belt filter, sixteen crystallisers fed with chilled water at about −7 °C, two centrifuges and a fluidised-bed dryer. The mother liquor is returned.
- **Ammonium thiocyanate rearrangement (not industrial per #1684).** Molten salt at 140–170 °C reaches at most about 25% conversion (1).
- **Carbon disulfide with ammonia (not industrial per #1684).** 2 NH3 + CS2 → CH4N2S + H2S. A patent application proposes 40–80 °C with a base or molecular sieve catalyst and claims no solid waste (4). No operating plant was found.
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
| Product grade | At least 99.0% thiourea, at most 0.40% loss on drying | Top grade of HG/T 3266-2002 as quoted in 3; its choice is **ASSUMED** |
| Capacity | 5,000 t/a | **ASSUMED**, the size of the unit in 3. The German producer made about 4,000 t in 1993 (5) |
| Operating time | 7,920 h/a | Site figure in 3; use for a continuous plant is **ASSUMED** |
| Geography | Europe, site unspecified | **ASSUMED** |
| Calcium cyanamide | Technical solid with 46.3 wt% CaCN2 and 35.9 wt% CaO as a test assay; merchant assay open | Example 4 of 1. Other patents use richer material (2) |
| Carbide in the cyanamide | None detectable; numerical limit open | Carbide-free feed is required (5); the detection criterion is **ASSUMED** |
| Hydrogen sulfide | Purified gas at the gate; pressure and purity open | **ASSUMED** |
| Carbon dioxide | Gas at the gate; source and purity open | **ASSUMED** |
| Included | Slurry preparation, reaction, H2S stripping and off-gas scrubbing, cake filtration and washing, evaporation, crystallisation, centrifuging, drying, mother-liquor recycle and purge | #1684, **ASSUMED** split |
| Excluded | Carbide and cyanamide manufacture, H2S and CO2 production, processing of the lime cake after the gate, purge incineration, packaging, distribution and use | **ASSUMED** |

## Ideal balance per tonne

CaCN2 + H2S + CO2 + H2O → CH4N2S + CaCO3

This is the net equation. **ASSUMED**: pure feeds, complete conversion and recovery, and no purge or moisture. Atomic masses used (kg/kmol): Ca 40.08, C 12.01, N 14.01, H 1.008, O 16.00, S 32.06. With n = 1000 / 76.122 = 13.1368 kmol:

| Component | Molar mass, kg/kmol | In, kg | Out, kg |
| --- | ---: | ---: | ---: |
| CaCN2 | 80.110 | 1052.390 | |
| H2S | 34.076 | 447.650 | |
| CO2 | 44.010 | 578.151 | |
| H2O consumed | 18.016 | 236.673 | |
| Thiourea | 76.122 | | 1000.000 |
| CaCO3 | 100.090 | | 1314.863 |
| Total | | 2314.863 | 2314.863 |

Closure residual: 2314.863 − 2314.863 = **0.000 kg (0.000% of input)** at the displayed precision; the rounded input rows add to 2314.864. This checks the stoichiometry only.

**Free lime roughly doubles the cake.** German production reported 2.8 t of lime, described as calcium carbonate, per tonne of thiourea (5), against 1.31 t in the ideal balance. The free lime in technical cyanamide can explain the gap. For the test assay above at 100% yield, a tonne of thiourea needs 2.27 t of cyanamide, whose free CaO adds 1.46 t of CaCO3. The total is 2.77 t of CaCO3, and the CO2 demand rises from 0.58 to 1.22 t. The CO2 fed in example 4 of 1 (21.4 kg) matches the demand of cyanamide plus free lime (21.4 kg). The agreement with the German figure is indicative only, because that plant's feed assay, yield and cake moisture are not given.

## The lime co-product under the system model

More than 96% of the German lime went to brick, cement or similar works, and the rest to a dump (5). The Chinese unit uses its cake as sorbent for flue-gas desulfurisation (3). Under [the system model](../system-model.md) there are three ways to treat it:

- **Co-product (section 2).** It far exceeds 1% of the output mass, so the price ratio decides. Above 5 the rule gives economic allocation, otherwise mass allocation. Mass allocation would put 57% of the burden on the CaCO3 in the ideal case and 74% at 2.8 t/t.
- **Residue to material recovery (section 3).** The cake leaves without burden and without credit, and thiourea carries the whole process.
- **Waste to landfill.** The treatment stays with thiourea.

The existing proxy treats the cake as a waste and not as a co-product. **Question for the maintainers:** is the cake a product or a recovered residue, and what is its open gate price? This brief does not decide. The outcome also affects how by-product H2S enters: `sulfur-recovery-1` takes its acid gas free of burden, whereas the proxy assumes H2S made from the elements.

## Evidence needed before simulation

**Conversion and yield.** Reference 1 reports 85–92.5% conversion of CaCN2 and 65–75% single-crop yield. Recalculation from its examples shows points to resolve before use:

- The yields are gross crystal mass, uncorrected for purity. Example 4 gives 69.3% gross and 67.7% as pure thiourea. Examples 3 and 4 also include thiourea returned from an earlier batch.
- Example 1 states 69.05%, but its crystal mass gives 60.8%.
- Example 4 states a 9.89% H2S excess, but its quantities give 1.6%. Examples 1–3 use 18–24%.

The 94% in 2 is with mother-liquor recycle at a stoichiometric H2S feed. Take 90% overall yield as a starting value (**ASSUMED**) and vary it from 70 to 95%.

**Plant balance to test against.** The report on the Chinese unit (3) gives, per tonne of thiourea:

| Flow | t/t | Check |
| --- | ---: | --- |
| Technical cyanamide in | 2.20 | Needs at least 47.8 wt% CaCN2 even at 100% yield |
| H2S-bearing gas in | 0.71 | At 70/30 by volume (**ASSUMED**) it holds 0.457 t H2S, 2% above stoichiometric, and 0.253 t CO2, 44% of the ideal demand |
| Fresh water in | 2.40 | Used to wash the filter cake |
| Wet cake out | 3.91 | Includes 1.90 t of water; main solids are CaCO3 and Ca(OH)2, as the CO2 shortage predicts |
| Dryer exhaust loss | 0.34 | Water with traces of H2S, NH3 and dust |

The total closes, but its water balance assigns 2,480 t/a to losses, more than all its gas streams together (1,979 t/a). Treat the values as design figures, not measurements. The report gives electricity (3.1 GWh/a) and steam (51,480 t/a) for the whole site only, so neither can be assigned to thiourea.

**Evaporation is the weakest energy term.** Example 4 of 1 boils 255 L of liquor down to 36 L for 12.2 kg of crystals, about 18 L of water per kg. In a single effect that is about 43 GJ/t at 2.4 MJ/kg (**ASSUMED**). The Chinese unit evaporates none, because its wash water leaves mostly with the cake. The duty therefore depends on slurry strength, wash water and mother-liquor recycle, and must come from the plant water balance. Solubility in water is 95 g/L at 10 °C and 137 g/L at 20 °C (5). Solubility measurements over a wider range are indexed by NIST (6). No open figure was found for crystal size, metastable zone or specific steam, cooling or power use.

**Side products and purge.** Slow H2S addition or high temperature lets the cyanamide hydrolyse and form dicyandiamide (2). Hydrolysis also releases ammonia, which the Chinese unit scrubs from its cake press (3). Calcium trithiocarbonate and thiocyanate form where lime accumulates, and force a mother-liquor purge (1). The German plant burned its waste mother liquor or used it for NOx reduction in incineration, and burned about 15 kg/t of sludge holding at most 20% thiourea (5). Missing: selectivity to each side product, their solubilities, and the purge rate that keeps the product on grade.

**H2S slip and off-gas.** Reference 1 removes residual sulfide with CO2 for 1.6–6 h. A continuous stripper needs liquid-phase equilibria for H2S, CO2, NH3 and calcium, plus a rate for carbonate precipitation. Reported German emissions to air were about 14 g of thiourea per tonne (5); H2S slip was not found. The scrubber type is open. A caustic scrubber would also absorb CO2, so recycling the H2S to the reactor should be compared with it.

**Dryer.** Reference 1 dries at 50–80 °C; the Chinese unit lists 110–120 °C for its fluidised bed (3). Thiourea rearranges to ammonium thiocyanate above about 135 °C (5), which limits hot-surface temperature and leaves the second case little margin. Dryer exhaust at the Chinese unit held 271–308 mg/m³ of dust before the bag filter and 4.5–6.1 mg/m³ after it (3). Crystal moisture after the centrifuge is missing, so no dryer duty is given.

**Acetylene from residual carbide.** CaC2 + 2 H2O → C2H2 + Ca(OH)2 releases 0.41 kg of acetylene per kg of carbide. At 0.1 wt% carbide in the feed (**ASSUMED** for illustration) and 2.27 t of cyanamide, that is 0.9 kg per tonne of thiourea, released where H2S, also flammable, is present. Specify feed testing, inert gas in the slurry tank and reactor, and gas detection.

**Toxicity and containment.** `fumaric-acid-1` records thiourea as suspected of causing cancer and of damaging the unborn child (H361d). It can sensitise skin, may affect the thyroid and is toxic to aquatic organisms (7). A German production and packing area averaged 0.085 mg/m³ in air, with a maximum of 0.32 mg/m³ (5). This points to closed solids handling, extraction at the centrifuge, dryer and packing, and no untreated aqueous discharge. H2S toxicity governs the reactor, stripper and filter: keep them closed and connected to the scrubber. Materials of construction need corrosion data for sulfide liquor and were not found.

**Property model.** An electrolyte model such as electrolyte NRTL (**ASSUMED** starting point) for H2O, H2S, CO2, NH3 and Ca²⁺, with thiourea solubility fitted to data and CaCO3, Ca(OH)2 and carbon as solids. No reaction enthalpy or kinetics was found in a form ready to use. Reference 2 states only that the heat of reaction is high.

## Next deliverable

A block flow diagram with the mother-liquor loop, purge and H2S return, and a component balance using a real cyanamide assay with free lime. Check it against the 2.8 t/t cake (5) and the plant balance (3). First agree the grade, the capacity, the H2S source and the treatment of the lime. No 3D work is proposed.

## Source register

Patents and reports were used for facts only; no patent licence is inferred.

1. CSIR, [US 6,657,082 B2, Process for the preparation of thiourea](https://patents.google.com/patent/US6657082B2/en), 2003, background, detailed description and examples 1–5. Full text read. Recalculations are this brief's.
2. Kersten, Meyer and Neuhaus, [US 3,723,522 A, Production of thiourea](https://patents.google.com/patent/US3723522A/en), 1973, description, Table I and example 7. Machine-read text of the scan, with some garbled characters.
3. Zaozhuang Yongli Chemical, [post-evaluation of the environmental impact of the existing works](http://lylchem.com/chinese/show_news.asp?id=279), public notice of 22 October 2019 and the attached report (in Chinese), §3: Tables 3.1-6, 3.1-8, 3.1-10, 3.1-12, 3.1-13, 3.2-2, 3.4-5 and 3.4-6, the thiourea process description and the water-use table. Text extracted from the report; its flow diagrams were not read. Rights not stated, facts only.
4. [CN 110511167 A, Synthesis method of thiourea](https://patents.google.com/patent/CN110511167A/en), description. Machine translation read. It also reports 2.7 t of waste per tonne for the cyanamide route in China.
5. WHO/IPCS, [Concise International Chemical Assessment Document 49, Thiourea](https://inchem.org/documents/cicads/cicads/cicad49.htm), 2003, §2, §4.2, §4.4 and the summary. Read. Its production data come from a 1995 German report (BUA), which was not read. Rights reserved, facts only.
6. Li et al., J. Chem. Eng. Data 2009, 54, 2100–2102, [NIST ThermoML record](https://trc.nist.gov/ThermoML/10.1021/je900040n.html), and 54, 2986–2990, [record](https://trc.nist.gov/ThermoML/10.1021/je900543q.html). Abstracts only; thiourea in water with triethylene glycol, ethanol or methanol. No values used.
7. ILO/WHO, [ICSC 0680, Thiourea](https://inchem.org/documents/icsc/icsc/eics0680.htm), 2001. Open card read. Rights reserved, facts only.
8. [Thiourea and Thiourea Derivatives, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a26_803.pub3). Scope pointer from #1684; not accessed for this brief, and no values or text used.
9. Library records at the time of writing: `coverage.yaml`, the `thiourea` proxy in `lci/mappings.yaml`, [`fumaric-acid-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/fumaric-acid-1/DESIGN.md) and [`sulfur-recovery-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/sulfur-recovery-1/README.md).
