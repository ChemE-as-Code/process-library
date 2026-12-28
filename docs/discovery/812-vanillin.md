# Vanillin from lignosulfonate

[Issue #812](https://github.com/ChemE-as-Code/process-library/issues/812) asks for a vanillin process (4-hydroxy-3-methoxybenzaldehyde, C8H8O3, CAS 121-33-5) that keeps the lignin-derived product apart from other feedstocks and states the purification and the unit basis.
This is an unreviewed discovery brief under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174). No process ID is reserved; maturity and review are not assessed.
**ASSUMED** marks our choices, **OPEN** marks what no source we read has settled. Numbers in brackets refer to the source list.

## Choice of reference case

Two industrial routes give the same molecule. They share no feed, by-product or residue, so they need two separate models.

| | A. Lignosulfonate oxidation | B. Guaiacol and glyoxylic acid |
| --- | --- | --- |
| Role here | **Reference case** | **Variant**, with its own boundary below |
| Feed | Spent liquor of softwood sulfite pulping | Guaiacol, normally made from phenol through catechol |
| Industrial evidence | Borregaard, Sarpsborg (Norway): 1,110 t dry vanillin sold in 2014 [2, p. 12]; the company calls itself the only maker of wood-based vanillin [1, p. 40] | Syensqo at Saint-Fons (France), with Baton Rouge (USA) and Zhenjiang (China) [9]; EU anti-dumping case on Chinese vanillin [10] |
| Market in 2023, company estimates [1, p. 40] | Part of about 1,800 t/a for all plant-based types together | About 17,000 t/a |
| Main residue | About 30 t of dissolved solids per tonne of product (calculated below) | About 1.4 t of sodium sulfate per tonne (ideal, calculated below) |

**Route A is the reference** because the issue starts from it, one named plant is documented in public life cycle reports [2, 3], and an expired patent gives a full reactor recipe [4]. Route B has the larger market. The choice says nothing about market share or environmental preference.

Do not mix in:

- **Kraft lignin.** It is another feed, with laboratory evidence only in the review we read [8, pp. 11–13]. The lignin of `kraft-pulp-1` cannot stand in for lignosulfonate.
- **Vanillin from eugenol, ferulic acid or vanilla beans**, and **ethylvanillin**, which is a different molecule [1, p. 40].

## Boundary and unit basis

| Item | Reference case A | Status |
| --- | --- | --- |
| Functional unit | **1 t of vanillin in dry, isolated crystals at the plant gate, counted as 100% C8H8O3** | **ASSUMED** |
| Purity | At least 99.8 wt%, the food-grade level given in [7, description] | One patent; pharmacopoeia limits **OPEN** |
| Feed | Fermented softwood spent sulfite liquor, counted as dry matter with 55 wt% lignin | Composition from [4, background] |
| Inside | Alkaline oxidation, catalyst separation, solvent extraction, acidification, vacuum distillation, crystallisation, drying, solvent recovery | [4–7]; the arrangement is **ASSUMED** |
| Outside | Pulping, fermentation of the liquor, mill evaporators and boiler, flavour formulation, blending with sugar or ethanol, retail packing | **ASSUMED** |
| Leaves | Vanillin, spent alkaline liquor, phenolic residue, sulfate effluent, copper sludge, spent air | Balance below |

The report states 99.9% for the Sarpsborg product [2, pp. 12 and 17]. That is its *dry-matter content*, not its assay. It must not be used as a purity.

## Process steps

1. **Oxidation.** Liquor, caustic soda and a copper salt meet finely dispersed air. The prior practice quoted in [4, background] is 100–185 °C, preferably at most 170 °C, with an oxygen partial pressure below 0.46 kg/cm² (0.45 bar). Too much oxygen destroys vanillin: a run at 9–14 psi oxygen gave 6.1% yield, against 9.0–10.1% in controlled runs [5, Examples I–III and VII]. These yields are on liquor solids.
2. **Copper separation.** Copper oxide can be recovered from the residue [5, description]. Sarpsborg reports lower copper use and emissions after adding a recycling process [2, p. 3].
3. **Extraction.** Vanillin is present as its sodium salt. There are two published options [5, description]:
    - extract the salt from the alkaline liquor with isopropanol, distil off the solvent, then acidify;
    - acidify the whole liquor, then extract with toluene.
4. **Crude recovery.** We take the first option, followed by a toluene extraction of the acidified concentrate (**ASSUMED** combination). The site report lists isopropanol, toluene and copper sulfate among the site's chemicals [2, p. 14] and says toluene from the vanillin plant is emitted to water [2, p. 37]. It does not describe the flowsheet, so the match is plausible, not confirmed.
5. **Vacuum distillation** removes tar. One patent works at 2 mm Hg with an added hydrocarbon oil to limit losses [11, Examples I–III].
6. **Crystallisation**, twice, from aqueous methanol. From 1,450 g of crude, 1,090 g of white crystals were obtained [6, example]. About 210 g of vanillin stayed in the first mother liquor, so one pass recovers about 84% of the vanillin (1,090 / 1,300, calculated) and the mother liquor must be worked up.

Softwood matters: hardwood lignin also gives syringaldehyde, which is hard to separate from vanillin [7, description].

## Yield basis

There is no simple reaction equation for lignin, so the balance rests on a measured yield. "Yield" in the literature has two denominators, liquor dry matter and lignin, which differ by a factor of about two.

| Run | Lignin in dry matter | Vanillin on dry matter | Vanillin on lignin |
| --- | ---: | ---: | ---: |
| Unfermented liquor [4, Example A] | 45% | 6.1% | 13.5% |
| **Fermented liquor [4, Example B], used here** | **55%** | **7.5%** | **13.6%** |
| Ultrafiltered concentrate [4, Example 1] | 74% | 9.8% | 13.3% |
| Two-step ultrafiltration [4, Example 3] | 72% | 10.7% | 14.9% |
| Controlled oxygen, copper catalyst [5, Example II] | about 50–52% | 10.1% | about 20% |

All are vanillin *formed in the reactor*, not product isolated. We **ASSUME** 85% overall recovery: 95% in extraction and 89.5% in purification.

- Vanillin formed: 1,000 / 0.85 = 1,176.5 kg
- Feed dry matter: 1,176.5 / 0.075 = 15,686 kg, holding 8,627 kg of lignin
- **Isolated yield: 6.4 wt% on dry matter, 11.6 wt% on lignin**

A review gives 5–7% "on starting material" for the commercial process [8, p. 11]. Our 6.4% lies in that range if starting material means liquor dry matter, which the review does not say.

## Screening balance for 1 t of vanillin

Molar masses, kg/kmol: vanillin 152.149, NaOH 39.997, H2SO4 98.079, Na2SO4 142.042, water 18.015, CuSO4·5H2O 249.68, CuO 79.545.

**Reactor feeds**

- Water, NaOH and catalyst: 7, 0.8 and 0.0167 kg per kg of dry matter [4, Example B].
- Oxygen: 51.3 kg per 100 kg of lignin, from [5, Example I]. This is a different recipe with a higher yield, so it is a proxy: 0.513 × 8,627 = 4,426 kg.

**Recovery section**

- Extracted vanillin: 0.95 × 1,176.5 = 1,117.6 kg. The other 58.8 kg stays in the liquor.
- Crude: toluene extract with 56.2% vanillin [7, Example 2], so 1,988.7 kg of crude with 871.0 kg of other phenolics.
- Sulfuric acid: vanillate needs 0.5 mol per mol, or 360.2 kg. We **ASSUME** twice that, 720.5 kg, for co-extracted caustic. It neutralises 587.6 kg of NaOH and forms 1,043.4 kg of Na2SO4 and 264.7 kg of water.
- Process water for washing and crystallisation, 3,000 kg, and make-up of isopropanol 50 kg, toluene 20 kg and methanol 20 kg: all **ASSUMED**.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Liquor dry matter | 15,686.3 | **Vanillin** | **1,000.0** |
| Water with liquor and caustic | 109,803.9 | Spent alkaline liquor to the mill | 140,067.3 |
| NaOH (100%) | 12,549.0 | Copper sludge, as CuO, to recycling | 83.5 |
| CuSO4·5H2O, gross charge | 262.0 | Phenolic residue (871.0 + 117.6 vanillin) | 988.7 |
| Oxygen consumed | 4,425.9 | Effluent (Na2SO4 1,043.4, water 3,264.7) | 4,308.1 |
| H2SO4 (100%) | 720.5 | Solvent losses to air, water and residue | 90.0 |
| Process water | 3,000.0 | | |
| Solvent make-up | 90.0 | | |
| **Total** | **146,537.6** | **Total** | **146,537.6** |

**Closure: 0.0 kg (0.0%).** The spent liquor is found by difference: 142,727.1 (reactor feeds) − 83.5 − 1,988.7 − 587.6 = 140,067.3 kg. The closure therefore checks the arithmetic only, not the yield. A wrong yield would close just as well.

**Sodium**, on the caustic charge only: 7,213 kg in; 6,875 kg in the spent liquor and 338 kg in the effluent.

**Left out of the table:**

- Air. At least 19.1 t is needed for this oxygen, and 14.7 t passes through as nitrogen and argon. Real use is higher, since the vent still holds oxygen.
- Water vapour and organics in the vent: **OPEN**.
- Carbon dioxide formed is taken as carbonate held in the alkaline liquor (**ASSUMED**).

### What drives the result

| Case, 85% recovery | Dry matter to reactor, t/t | NaOH, t/t | Parent liquor dry matter, t/t |
| --- | ---: | ---: | ---: |
| Unfermented [4, A] | 19.3 | 15.4 | 19.3 |
| **Fermented [4, B]** | **15.7** | **12.5** | **15.7** |
| Ultrafiltered [4, 1] | 12.0 | 9.6 | 24.3 |
| Two-step ultrafiltered [4, 3] | 11.0 | 8.8 | 43.1 |

- **Caustic outweighs the product about twelve times.** Ultrafiltration lowers it but needs more parent liquor, and the rest of that liquor goes to other uses.
- **The extraction option sets the acid demand.** Neutralising all the caustic with sulfuric acid would take up to 15.4 t of acid and form 22.3 t of sodium sulfate per tonne. This is an upper limit, because the reaction itself consumes part of the caustic. Flue-gas CO2 is a published partial substitute [7, claims and description].
- **Copper** is a gross charge of 262 kg of salt (66.7 kg of Cu). Net make-up after recycling is **OPEN**.

### Fate of the spent liquor

At Sarpsborg the residue stream of the vanillin plant, called Vanicell, goes to the evaporators of the cellulose plant. It is then burned, and the steam goes back to the vanillin plant and others [2, p. 10]. The reference case therefore sends the spent liquor to **the mill's evaporators and boiler**.

- It holds about 30.2 t of dissolved matter per tonne of vanillin, or 21.5 wt%. Reaction water is included, because it cannot be separated here.
- Concentrating it to 55 wt% (**ASSUMED**) would evaporate about 85 t of water per tonne of vanillin. This is probably the largest heat demand of the chain, and it falls outside our boundary.
- About 23% of the dissolved matter is sodium from the caustic. Whether the mill recovers it, and in which form, is **OPEN**. So are the heating value, the sulfur release and the ash route.
- A plant without a pulp mill would have to treat this stream as waste. That would be a different process.

The phenolic residue goes to incineration or back to the liquor (**OPEN**). The sulfate effluent goes to biological treatment (**ASSUMED**); its organic load is **OPEN**.

## Co-products and allocation

This question stays **open**. It is stated here against the [system model](../system-model.md), section 2.

**First cut: pulp mill and liquor.** Pulp, ethanol, lignosulfonates and vanillin all come from the same wood. Is the liquor a co-product that carries part of the burden of wood and pulping, or a residue that arrives without it? The library's screening record for dried lignosulfonate takes the second view: it counts only evaporation and drying.

**Second cut: vanillin and spent liquor.** Subdivision (step 1) can isolate the vanillin plant, but the plant still has two outputs.

| Reading | Vanillin's share of the plant burden |
| --- | --- |
| Spent liquor is waste sent to energy recovery and cut off (section 3) | 100% |
| Spent liquor is a co-product, mass allocation on dry matter | about 3% (1,000 / 31,169) |
| Spent liquor is a co-product, economic allocation | **OPEN**, no price for the liquor |
| Spent liquor is a fuel, energy allocation (step 2) | **OPEN**, heating value needed |

The factor of about 30 between the first two rows is larger than any uncertainty in the balance.

- **The site reports use mass allocation**, on the ground that several internal streams have no market value and vanillin does not drive the site [2, p. 19]. They also put its price at about 20 times that of cellulose. Under step 3 of our system model a ratio above 5 points to economic allocation, so copying their method would need a stated deviation.
- **The 1% rule interferes.** The vanillin sold was at most 0.7% of the site's cellulose, ethanol and vanillin by mass (1,110 of 164,788 t, calculated from [2, pp. 11–12]; lignosulfonate volumes are not published and would lower it). At whole-site level it would drop out of the step 3 decision, although it is the product we want to describe.
- **Published footprints cannot validate our inventory.** The 2015 report gives 733 kg CO2e per tonne of vanillin, and 374 kg per tonne of the site's own caustic, each including 1,000 km of transport [2, pp. 24–25]. Our caustic alone would then carry about 4.7 t CO2e per tonne of vanillin. The two agree only if most of the burden goes to the spent liquor, or if the plant uses far less caustic.

## Biogenic or fossil carbon

Vanillin holds 8 carbon atoms, equal to **2.31 kg of CO2 per kg**, whatever its origin.

- **Route A:** all eight come from wood, so the carbon in the product is biogenic. The CO2 from burning the spent liquor is largely biogenic too. Carbon in the solvents is fossil unless bought otherwise.
- **Route B:** seven carbons come from guaiacol and one from glyoxylic acid, and all are fossil when these are petrochemical. In that case the 2.31 kg becomes a fossil emission when the product is oxidised at end of life.
- **The route does not prove the origin.** A patent example runs route B on bio-based guaiacol and reports 100% bio-based carbon [12, example]. The dataset must state the origin of each feed.
- **Method effect.** The library's open method counts biogenic CO2 as zero. A −1/+1 method shows an uptake at the gate that is released later. A cradle-to-gate comparison must name its method.
- **Allocation can break the carbon balance.** The 2023 comparison reports −1.02 kg CO2e/kg biogenic and +0.69 kg fossil for the Sarpsborg product [3, p. 38]. The physical carbon content would give −2.31. The passages we read do not explain the gap, so carbon content should be reported separately from any allocated result.

The 2023 report also finds 33–196 kg CO2e/kg for guaiacol vanillin [3, p. 38]. It rests on 181 kWh of electricity per kg taken from small-scale data [3, Table 5]. We do not use these values as a benchmark for an industrial plant.

## Variant B: guaiacol and glyoxylic acid

**Own boundary:** from purchased guaiacol and glyoxylic acid to the same functional unit and purity. Inside: condensation, guaiacol recovery, oxidation, acidification, extraction, distillation, crystallisation. Outside: phenol, catechol and guaiacol manufacture, and formulation. There is no pulp mill and no spent liquor.

- Condensation: C7H8O2 + C2H2O3 → C9H10O5 (4-hydroxy-3-methoxymandelic acid)
- Oxidation: C9H10O5 + ½ O2 → C8H8O3 + CO2 + H2O

In caustic solution this takes 3 mol of NaOH per mol of vanillin: two for the disodium mandelate and one more to hold the CO2 as carbonate. Full acidification then needs 1.5 mol of H2SO4. At ideal yield, per tonne:

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Guaiacol | 815.9 | **Vanillin** | **1,000.0** |
| Glyoxylic acid (100%) | 486.6 | Na2SO4 | 1,400.4 |
| Oxygen | 105.2 | CO2 | 289.2 |
| NaOH | 788.6 | Water formed | 473.6 |
| H2SO4 | 966.9 | | |
| **Total** | **3,163.2** | **Total** | **3,163.2** |

**With losses.** One example reports 45% guaiacol conversion per pass, 87% of the condensation product as the wanted isomer, and 95% yield in the copper-catalysed oxidation at 75 °C [12, example]. With 95% recovery in purification (**ASSUMED**), complete recycling of guaiacol and the 87% read as mol% (**ASSUMED**), 1 t of vanillin needs about 1,039 kg of guaiacol and 669 kg of glyoxylic acid. The rest leaves as isomers and tar.

Of the upstream chain, the library has phenol (`acetone-1`) and hydrogen peroxide (`hydrogen-peroxide-1`), but no process for catechol, guaiacol or glyoxylic acid. Hydroquinone made with catechol would raise an allocation question of its own.

## Library links

| Entry | Relation |
| --- | --- |
| `chlor-alkali-1` | Caustic, the largest purchased input of route A |
| `sulfuric-acid-1`, `methanol-1` | Acid and crystallisation solvent |
| `lci/open/chemicals-organics-b3.yaml` | Screening record for dried lignosulfonate. Our feed is a liquor that is never dried, so its drying heat must not be counted |
| `kraft-pulp-1` | Not a supplier. The library has no sulfite pulp process |
| [Open coverage](../open-coverage.md) | Records that vanillin was skipped for lack of a feed and an open source |

## Still needed for a Tier 1 entry

1. **A decision on both allocation cuts**, before any inventory is built.
2. **Isolated yield and recovery at plant scale.** The 85% is our assumption; each percentage point changes feed and caustic by about 1.2%.
3. **Actual caustic use and its fate.** The recipe is from the 1970s. Ask the producer, or find the site's environmental permit.
4. **Spent liquor data:** solids, heating value, sodium and sulfur, and the evaporator and boiler balance of the mill.
5. **The extraction step:** solvent, solvent ratio, stages and losses, with liquid–liquid data for vanillin and its sodium salt.
6. **Copper balance:** make-up, form of the recycle, copper in the liquor and effluent.
7. **Oxygen uptake, vent composition and heat of reaction** for one recipe, so that oxygen and yield come from the same run.
8. **Energy:** reactor heating and heat recovery, compression, solvent stripping, vacuum, drying.
9. **Emissions:** toluene, isopropanol and methanol to air and water, and the organic load of the effluent.
10. **Specification:** assay, melting range, acetovanillone, p-hydroxybenzaldehyde, 5-formylvanillin, copper and solvent limits.
11. **Current capacity.** The 1,110 t is from 2014. At our basis it would take about 17 kt/a of dry matter and 14 kt/a of caustic.
12. **Library files:** a sulfite liquor feed, process ID, coverage entry, chemical records, flowsheet, inventory and a named review.

**Hazards to carry into the design:** hot pressurised caustic, air with flammable solvents, phenolic dust and tars. This is a pointer, not a hazard review.

**Next step:** a block flow diagram of route A with the spent liquor as a named stream, and the inventory calculated under both extreme readings of the second cut.

## Sources

Read on 2026-12-28 at the passages cited. Facts are used in our own words; nothing is reproduced. Patents were read as web text, partly from character recognition. "Expired" means more than 20 years since filing; legal status was not looked up. Page numbers are the printed ones.

| # | Source | Access and licence |
| --- | --- | --- |
| 1 | Borregaard, [General presentation, February 2026](https://www.borregaard.com/hubfs/Media/InvestorFiles/Q42025/Borregaard%20general%20presentation%20-%20February%202026.pdf), pp. 40–41 | Open; copyrighted, facts only. Volumes and prices are company estimates |
| 2 | Modahl and Soldal, [The 2015 LCA of products from the wood-based biorefinery at Borregaard, Sarpsborg](https://norsus.no/wp-content/uploads/or-1115-the-2015-lca-of-cellulose-ethanol-lignin-and-vanillin-from-borregaard-sarpsborg-verification.pdf), OR 11.15, Østfoldforskning | Open; no open licence found, facts only. Commissioned by the producer |
| 3 | NORSUS, [Environmental analysis of competing products for biovanillin from Borregaard](https://norsus.no/wp-content/uploads/OR.42.23-Environmental-analysis-of-competing-products-for-vanillin-from-Borregaard-V2-1.pdf), OR 42.23, 2023, sections 2–3 and p. 38 | As 2. Its inventory uses licensed background data; none of that is used here |
| 4 | [US 4,151,207](https://patents.google.com/patent/US4151207A/en), granted 1979, vanillin from ultrafiltered sulfite liquor, Examples A, B, 1–3 | Open, expired; facts only |
| 5 | [US 2,692,291](https://patents.google.com/patent/US2692291A/en), Monsanto, 1954, controlled oxygen pressure, Examples I–VII | Open, expired; facts only |
| 6 | [US 3,049,566](https://patents.google.com/patent/US3049566A/en), American Can, 1962, crystallisation from aqueous methanol | Open, expired; facts only |
| 7 | [FI 73962 C](https://patents.google.com/patent/FI73962C/en), carbon dioxide extraction of vanillin, description and Example 2 | Open, 1980s; read in machine translation, facts only |
| 8 | D'Arrigo et al., [From Waste to Value: Recent Insights into Producing Vanillin from Lignin](https://www.mdpi.com/1420-3049/29/2/442), *Molecules* 29 (2024) 442, pp. 11–13 | Open, CC BY 4.0. Its statement that 15% of vanillin comes from lignin does not fit the volumes in [1] and is not used |
| 9 | Syensqo, [press release of 24 September 2025](https://www.syensqo.com/sites/g/files/alwlxe161/files/2025-09/20250924_Syensqo%20to%20reopen%20synthetic%20vanillin%20production%20unit%20in%20Saint-Fons,%20France_FR.pdf) (in French) | Open; copyrighted, facts only. Names the sites, not the chemistry |
| 10 | [Commission Implementing Regulation (EU) 2025/1151](https://eur-lex.europa.eu/eli/reg_impl/2025/1151/oj), raw-material table and section 4 | Open; facts only. Lists phenol, guaiacol and glyoxylic acid as inputs of the Chinese producers |
| 11 | [US 2,506,540](https://patents.google.com/patent/US2506540A/en), 1950, vacuum distillation of crude vanillin | Open, expired; facts only |
| 12 | [US 11,484,052 B2](https://patents.google.com/patent/US11484052B2/en), vanillin from guaiacol, example | Open; recent patent, possibly in force. Facts only |
