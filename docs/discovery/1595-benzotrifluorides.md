# Benzotrifluoride from benzotrichloride and anhydrous hydrogen fluoride

**First model proposed for [#1595](https://github.com/ChemE-as-Code/process-library/issues/1595)**: benzotrifluoride (BTF, C6H5CF3) by continuous, uncatalysed liquid-phase chlorine–fluorine exchange of purchased benzotrichloride (BTC, C6H5CCl3) with anhydrous hydrogen fluoride (HF) under pressure. HCl is a co-product and the excess HF is recycled. BTF comes first because its feed is already in the chemical registry, and open patents describe its reaction and work-up. No process ID is reserved. Maturity and review are unassessed.

## Routes and variants

| Route | Conditions and result in the open source | Use here |
| --- | --- | --- |
| Batch autoclave | Prior art reported in 2: 80–110 °C, 12–14 atm gauge, HF:BTC 4:1, 70% yield in 3–4 h. With 250 ppm SbCl5 (4): 70 °C, 40 atm, HF:BTC 3.05:1, 98 mol% BTF in the organic product after 12 min, against 71 mol% without catalyst | Deferred. The catalysed case needs little HF recycle but adds an antimony residue |
| Autoclave cascade | (1): 120 °C, 40 atm gauge, HF:BTC 4.3:1. One 1,000 L vessel gave 94% yield; two further 500 L vessels in series raised it to 98% | **Reference case** |
| Continuous tube | (2): nickel tube, 110–140 °C, 40 atm gauge, 34–43 min, HF:BTC 4.2–6.5:1, 88–93% yield. (1) reports that such tubes tend to block with resin | Variant. Its work-up data serve the reference case |
| Countercurrent plate column | (3), Example 1: HF gas rises through 15 liquid layers at 90–92 °C and 9 atm, HF:BTC 3.1:1 | Alternative that avoids most of the HF recycle; laboratory scale only |
| Catalytic gas phase | (5): p-chloro compound partly fluorinated as a liquid, then over a copper–aluminium fluoride catalyst at 340–350 °C and atmospheric pressure | Deferred, different reactor and catalyst life |
| Benzene + CCl4 + HF | C6H6 + CCl4 + 3 HF → C6H5CF3 + 4 HCl. (6), Example 14: 100 °C, 15 bar, 5 h; the reported masses give about 56% of theory on benzene | Not selected. CCl4 is an ozone-depleting substance controlled under the Montreal Protocol (7), and the example shows a modest yield |

**Derivatives, later variants.** The same exchange step makes other members of the family: (1) reports 97.6% yield for 4-chloro-, 97.9% for 2-chlorobenzotrifluoride, 93.5% for 1,3-bis(trifluoromethyl)benzene and 87.3% for 3-(trifluoromethyl)benzoyl fluoride. The last two used more HF, 16.7 and 8.6 mol per mol. Example 7 of (4) covers the 2,4-dichloro and Example 3 of (3) the 3,4-dichloro compound. Three further steps start from the finished product and belong in separate models: ring chlorination, nitration to nitro- and dinitro-compounds, and hydrogenation to (trifluoromethyl)anilines. Source 6 names the chain from BTF through 3-nitro- to 3-aminobenzotrifluoride. The plant in 8 runs nitration and amine lines beside its BTF line.

## Overlap with the library

- `benzyl-chloride-1` ([#590](https://github.com/ChemE-as-Code/process-library/issues/590)) stops side-chain chlorination early. BTC is a minor part of its crude benzal chloride, so **it does not supply this feed**. BTC is purchased and its manufacture is excluded. A deep-chlorination producer (US 3,816,287 A, already cited in that process's design) would be a separate process.
- `benzoyl-chloride-1` also buys BTC. The two would share a future BTC producer.
- `hydrogen-fluoride-1` makes anhydrous HF and is the intended supplier.
- `hydrogen-chloride-1` makes 33 wt% acid by synthesis. Reuse its absorber concept; the co-product HCl here does not come from that process.
- `chloronitrobenzenes-1` ([#1525](https://github.com/ChemE-as-Code/process-library/issues/1525)), `nitrobenzene-1` and `aniline-1` offer nitration, spent-acid and hydrogenation blocks for the later variants. Their kinetics and isomer splits do not transfer to a ring carrying CF3.
- [#1003](https://github.com/ChemE-as-Code/process-library/issues/1003) is the umbrella for fluorine compounds, and [#1209](https://github.com/ChemE-as-Code/process-library/issues/1209) covers pigments, one of the uses.

`coverage.yaml` has no entry for a benzotrifluoride, and no process folder makes one.

## Proposed basis and battery limits

| Item | Basis | Evidence |
| --- | --- | --- |
| Functional unit | 1 t BTF, liquid, counted as pure | **ASSUMED**. Commercial purity unknown |
| Capacity | **Unknown**, not set | No openly licensed plant capacity found |
| Operating hours | **Unknown**, not set | No openly licensed value found. Steady-state flows only |
| Geography | **Unknown**, not set | A producer in China is identified in 8; site choice open |
| BTC feed | Purchased liquid, 100% for the ideal balance | **ASSUMED**. Example 1 of (3) used technical feed at about 97% |
| HF feed | Anhydrous liquid, 100% for the ideal balance | **ASSUMED**. Water limit open |
| Reactor | 120 °C, 40 atm gauge, HF:BTC 4.3:1, three vessels in series | 1, Example 2 |
| HCl outlet | Gas from the pressure column, then absorbed in water. Acid strength **unknown** | Column 1 and 2, absorption **ASSUMED** |
| Inside the boundary | Feed pumps and preheater, reactors, HCl column, HF/organic settler, HF recycle, washing or neutralisation, drying, product distillation, HCl absorber, vent scrubber | Units 1, 2 and 8; arrangement **ASSUMED** |
| Outside the boundary | BTC, HF and chlorine manufacture, derivative steps, packaging, use, treatment of residues | Issue scope |

## Ideal balance per tonne

C6H5CCl3 + 3 HF → C6H5CF3 + 3 HCl. **ASSUMED** complete conversion and recovery, no purge, and HF recycle netted out. Atomic masses in kg/kmol, from the CC0 data in source 12: C 12.011, H 1.008, F 18.998 (rounded) and Cl 35.45. They give BTC 195.467, HF 20.006, BTF 146.111 and HCl 36.458.

With n = 1000 / 146.111 = 6.8441 kmol BTF:

| Stream | Calculation | kg |
| --- | --- | ---: |
| BTC in | 195.467 n | 1337.798 |
| HF in | 3 × 20.006 n | 410.770 |
| BTF out | 146.111 n | 1000.000 |
| HCl out | 3 × 36.458 n | 748.568 |

Residual = 1337.798 + 410.770 − 1000.000 − 748.568 = **0.000 kg (0.000% of input)** at displayed precision. This checks stoichiometry only. Absorber water and acid product are left out until an acid strength is chosen.

**Reference case, derived from 1.** At HF:BTC 4.3:1 and 98% yield, each tonne of BTF needs 1,365 kg BTC and 601 kg HF at the reactor inlet. If the BTC not turned into BTF also takes up three HF (**ASSUMED**), about 182 kg of HF leaves unreacted for recycle. At 94% yield, the single-vessel result, the figures are 1,423, 626 and 189 kg.

## Evidence for the separation

- **HCl column.** Source 1 distils HCl off at 40 atm absolute. Source 2 runs its condenser between −40 and 0 °C, so refrigeration is a real load. It claims HCl with 2 ppm HF or less, and Example 8 reports less than 10 ppm.
- **HF/organic settler.** Once HCl is gone, the bottoms split into two liquids near room temperature (1, 2). In Example 1 of (2) the upper HF layer held 3.4 wt% organics and the lower organic layer 1.2 wt% HF. That is about 12 kg HF per tonne of organics leaving with the crude. Source 1 reports below 0.5 wt% HF in its crude, so the split needs data at the model temperature.
- **Plant losses.** Unknown. The permit report in 8 shows that a working BTF line also yields aqueous hydrofluoric acid and a distillation residue, so the model needs an outlet for each. Its quantities are not used because no open licence was found.
- **Acid quality.** Fluoride and organics in the absorbed acid are unknown. The HF figures from 2 above are for HCl gas leaving the column.

## Evidence needed before simulation

**Candidate reactor benchmark (3), Example 1.** The feed is 14 mol/h BTC and 43.5 mol/h HF, and the organic product is 2,110 g/h with 95.5 wt% BTF. Our recalculation closes the aromatic rings to 99.9% and fluorine to 99.9%. It gives a BTF yield of 98.5%, while the patent states 95.7%. Resolve that difference before using either figure. The vent held 3.9 mol% HF, about 17 kg HF per tonne of BTF, which would need recovery.

**Open items, in order of weight:**

1. **Conversion per pass.** The sources report yields. None gives rate constants. Model three steps through C6H5CFCl2 and C6H5CF2Cl, which 3 and 4 both measured, and fit them to the residence-time data in 2 and 4. Mixing matters: in 4 the uncatalysed result rose from 47 to 71 mol% with stirring alone, so data from a two-liquid mixture are not intrinsic kinetics.
2. **Phase equilibrium.** No open measured data for HF + HCl + BTF or HF + BTC were found. HF association calls for a model that includes it. The two layer compositions in 2 are the only check found.
3. **Heat of reaction.** Unknown. The sources used here give no openly licensed enthalpies of formation for BTF and BTC, so no reactor duty is given. Calorimetry or an openly licensed estimate is needed.
4. **Heavies and resin.** Their amount and composition, the HF they hold, and the purge that keeps organics and water from building up in the HF recycle.
5. **Under-fluorinated products.** The split between C6H5CF2Cl and BTF in the product column, and whether the former returns to the reactor. Openly licensed vapour-pressure data for BTF, BTC and the two intermediates are still needed.
6. **Utilities.** Unknown. No open steam, power or refrigeration figure per tonne was found.
7. **Plant basis.** Capacity, operating hours, product purity, acid strength, feed water limit, by-product acid and residue per tonne are all unknown. Obtain them from an openly licensed source or a producer's written permission.

**Materials.** The sources differ: 2 prefers nickel, while 1 found low-carbon steel the best autoclave material and warns that hotter operation needs costlier equipment. Source 8 stresses that water in the HF controls corrosion. Set a feed water limit and obtain corrosion rates at 120 °C before choosing.

**Hazards.** Anhydrous HF is very corrosive and can be fatal; it attacks most common metals and forms hydrogen (9). BTC is probably carcinogenic to humans and releases HCl on contact with water (10). Sources 1 and 2 describe a sudden pressure rise when two unmixed layers start to react. Limit the unreacted inventory, start on an HF heel as 1 does, and provide relief to a scrubber, HF detection and isolation. These safeguards are proposals (**ASSUMED**), not a hazard review.

**Next deliverable**: a block flow diagram with the HF recycle, its purge and the HCl column, followed by a component balance on the 98% yield case. Set the capacity and the BTC grade first. No 3D work is proposed.

## Source register

All patents were read as open Google Patents text. Facts only are used, and no patent licence is inferred.

1. [US 3,966,832 A](https://patents.google.com/patent/US3966832A/en), continuous process for benzene derivatives with fluorinated side chains, 1976. Description and Examples 1–6.
2. [DE 1 618 390 A1](https://patents.google.com/patent/DE1618390A1/en), benzene derivatives with trifluoromethyl groups in a flow tube. Description and Examples 1, 2 and 8. Machine-read German text; the scan was not checked, so confirm the layer compositions before design use.
3. [US 4,462,937 A](https://patents.google.com/patent/US4462937A/en), trifluoromethylbenzenes by countercurrent HF gas, 1984. Description and Examples 1 and 3.
4. [US 4,080,392 A](https://patents.google.com/patent/US4080392A/en), aromatic trifluoromethyl compounds with SbCl5, 1978. Examples 1–4 and 7.
5. [US 3,859,372 A](https://patents.google.com/patent/US3859372A/en), preparation of organic fluorine compounds, 1975. Example 25.
6. [US 4,533,777 A](https://patents.google.com/patent/US4533777A/en), aromatic trifluoromethyl compounds from CCl4 and HF, 1985. Description and Example 14.
7. UNEP Ozone Secretariat, [Montreal Protocol, Annex B](https://ozone.unep.org/treaties/montreal-protocol/articles/annex-b-controlled-substances), Group II. Open page read.
8. Zhejiang Environment Technology Co., [environmental impact report for Zhejiang Weihua New Material](http://www.weihua-newmaterial.com/uploadfiles/2024/05/20240515134136049.pdf), May 2024, public version, in Chinese. PDF pages 66, 69, 77, 117–118 and 284. No licence stated. Pointer to the plant, its outlets and its corrosion warning only; none of its numbers is used.
9. ILO/WHO, [ICSC 0283, hydrogen fluoride](https://www.inchem.org/documents/icsc/icsc/eics0283.htm), April 2017. All rights reserved. Qualitative hazard facts only, no value used.
10. ILO/WHO, [ICSC 0105, benzotrichloride](https://www.inchem.org/documents/icsc/icsc/eics0105.htm), November 2008. All rights reserved. Qualitative hazard facts only, no value used.
11. [Fluorine Compounds, Organic, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a11_349.pub3), pub3, Sections 10.1–10.3 and Chapter 12. Scope pointer from #1595. Not accessed for this brief; no number or text taken from it.
12. Wikidata, mass statements of [carbon](https://www.wikidata.org/wiki/Q623), [hydrogen](https://www.wikidata.org/wiki/Q556), [fluorine](https://www.wikidata.org/wiki/Q650) and [chlorine](https://www.wikidata.org/wiki/Q688), read 28 December 2026. Structured data under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
