# Dialkyl dithiophosphates (zinc lubricant additives) · defined brief for #1659

**Proposed reference route:** phosphorus pentasulfide reacts with 2-ethylhexanol in batches at about
65–90 °C, the dithiophosphoric acid is neutralised with zinc oxide, and the zinc salt is stripped
under vacuum and filtered. The hydrogen sulfide is oxidised to sulfur on site.

This is a P3 candidate ([#1659](https://github.com/ChemE-as-Code/process-library/issues/1659),
parents #306 and #174). It is a sourcing brief, not a design. No process ID is reserved; calculation
maturity and review are not assessed. Numbers in square brackets refer to the
[source register](#source-register). **ASSUMED** marks a value chosen here without a source, and
*calculated* one derived here.

## Product and boundary

**Reference product: zinc bis(O,O-di-2-ethylhexyl dithiophosphate)**, a zinc dialkyl dithiophosphate
(ZDDP) made from one alcohol and sold without diluent oil. Three reasons:

- Open patents give quantities for both steps with this alcohol [1, 2].
- The library already makes 2-ethylhexanol and phosphorus pentasulfide.
- `lubricants-1` uses the dioctyl salt, with the same formula, as its stand-in for ZDDP.

| Material | Decision |
|---|---|
| Zinc di-2-ethylhexyl dithiophosphate, oil-free | Reference product |
| ZDDP from mixed or secondary alcohols, or cut with base oil | Named variant, not balanced. The alcohol changes the thermal stability [6, §2.1.1] and the phosphorus content |
| Sodium and ammonium salts for ore flotation | Named variant, not balanced. The acid step is similar; the neutralisation and the product form differ |
| Diaryl grades, from phenols | Named variant, not balanced. Phenols react less readily than alcohols [1] |
| Free acids as metal extractants | **Outside** |
| Additive packages and finished lubricants | **Outside**; `lubricants-1` covers one finished oil |

The boundary starts at delivered phosphorus pentasulfide, 2-ethylhexanol and zinc oxide. It ends at
filtered product in bulk, sulfur cake, wet alcohol, filter residue and treated vent gas. **Conversion
of the hydrogen sulfide is inside.** Making the three feeds, treating wastes off site and using the
product are outside.

### Product as delivered

| Property | Value | Basis |
|---|---|---|
| Diluent oil | 0 % | One supplier sells a mineral-oil-free ZDDP of a long-chain primary alcohol for hydraulic fluids [7]. Taking the same for this product is **ASSUMED** |
| Neutral zinc salt | 93.4 wt% | Calculated in the balance below |
| Zinc oxide bound as basic salt | 1.7 wt% | Calculated |
| Neutral phosphorus esters | 4.9 wt% | Calculated from the acid yield; the species is **ASSUMED** |
| Residual alcohol and water | 0 % | **ASSUMED**; real limits are open |

| Element, wt% | Pure neutral salt | This balance | Measured, four runs [2, Example 2 in Tables 1–4] | Supplier specification for a di-isooctyl grade [8] |
|---|---:|---:|---:|---:|
| Zinc | 8.46 | 9.27 | 9.25–9.47 | 8.5–10 |
| Phosphorus | 8.02 | 7.83 | 7.85–7.89 | 7.2–8.8 |
| Sulfur | 16.60 | 15.86 | 15.0–15.2 | 14.0–18 |

Zinc is not an independent check, because the balance uses the measured zinc to phosphorus ratio.
Phosphorus agrees within 1 %. Calculated sulfur is about 5 % above the measurements, and no source
read explains why.

## Route comparison

| Step or mode | Open evidence | Assessment |
|---|---|---|
| **Batch acid step** | 2-Ethylhexanol at 80 °C over 2 h plus 30 min, with a product heel [1]; or pentasulfide into an alcohol heel at 65–80 °C, then the rest of the alcohol at 84–88 °C [2] | **Reference** |
| Continuous acid step | Methanol only: 55 °C, a stirred slurry of pentasulfide in product, solids held back by a settling tube [3, Example I]. The feeds imply about 11 h in the 1.25 L heel (calculated) | Not chosen. No open example was found with 2-ethylhexanol |
| **Batch neutralisation** | Acid into a zinc oxide slurry at 75–80 °C, vacuum drying, 85–90 °C finish, filtration [2]. A later patent adds no process water, uses acetic acid as promoter and strips at 99 °C below 50 mmHg [4] | **Reference** |
| Continuous neutralisation | None found | Open |

A Chinese environmental report for a planned 6250 t/a ZDDP unit describes batch operation, with four
grades alternating on two shared reactor sets [5, pp. 106, 138].
It lists 2-ethylhexanol, zinc oxide, acetic acid, diatomite filter aid and base oil as materials
[5, pp. 128–133], and shows separate vents for filtration, neutralisation, thin-film evaporation and
blending [5, pp. 149–150]. Recipes and balances are withheld as trade secrets.

**Promoter choice matters.** Without a catalyst, 2-ethylhexanol gave an 87.1 % acid yield on reacted
pentasulfide and left 80.8 g of 444 g unreacted. With 1.36 g of tetrabutylphosphonium bromide the
figures were 95.7 % and 0.5 g [1, Examples 6 and 6a]. Source [2] uses caprolactam instead but reports
no acid yield.

## Basis

| Item | Value | Basis |
|---|---|---|
| Functional unit | 1 t of product as defined above, in bulk at the plant gate | Choice made here |
| Capacity | 5000 t/a | **ASSUMED**, the same order as the 6250 t/a unit in [5, p. 107] |
| Operating time | 7200 h/a | Site figure in [5, p. 106] |
| Geography | Western Europe | **ASSUMED**, to match `lubricants-1`. The only plant evidence is Chinese |
| Phosphorus pentasulfide | Solid powder, 99.5 % in [5, p. 128]; pure P4S10 in the balance | Purity simplification **ASSUMED**; reactivity grade open |
| 2-Ethylhexanol | Liquid, 99.5 % in [5, p. 130]; pure in the balance | Purity simplification **ASSUMED**; water limit open |
| Zinc oxide | Powder, 99.7 % in [5, p. 130]; pure in the balance. Surface area preferably 5–10 m²/g [2] | Purity simplification **ASSUMED** |
| Feed temperature and pressure | 25 °C, atmospheric | **ASSUMED** |

At this capacity the plant makes 694 kg/h. It would take about 1410 t/a of pentasulfide and 3430 t/a of
2-ethylhexanol (calculated), or 8 % and 3 % of the output of the library's two feed processes.

## Process sequence

1. Charge a heel and the promoter under nitrogen. Add pentasulfide and alcohol at a rate the cooling and
   the gas system can take. Hold until the solid has dissolved [1, 2].
2. Strip dissolved hydrogen sulfide with nitrogen, to below 200 ppm [4], and filter off unreacted
   pentasulfide [1, 2].
3. Add the acid to zinc oxide at 75–80 °C, with cooling [2].
4. Strip water and surplus alcohol under vacuum. Keep the product below about 90 °C [2].
5. Filter with filter aid to remove surplus zinc oxide [2], then cool and store.
6. Send the hydrogen sulfide from steps 1 and 2 to the sulfur unit, and all other vents to a thermal
   oxidiser, as in [5, pp. 150–151].

## Mass balance per tonne of product

With R = 2-ethylhexyl, C8H17:

- Acid: `P4S10 + 8 ROH -> 4 (RO)2PS2H + 2 H2S`
- Neutralisation: `2 (RO)2PS2H + ZnO -> Zn[(RO)2PS2]2 + H2O`
- Side reaction: `(RO)2PS2H + ROH -> (RO)3PS + H2S`. This stand-in for all neutral phosphorus
  by-products is **ASSUMED**. Source [3] names this type and, as the larger part, the S-alkyl ester,
  but for methanol.

Molar masses (kg/kmol): P4S10 444.50, ROH 130.23, acid 354.55, neutral zinc salt 772.46, ZnO 81.38,
(RO)3PS 450.70, H2S 34.08, H2O 18.02.

### Ideal case

Full yield, no surplus and pure neutral salt. 1000 / 772.46 = 1.2946 kmol of zinc salt needs 0.6473 kmol
of P4S10, 5.1783 kmol of ROH and 1.2946 kmol of ZnO.

| In | kg | Out | kg |
|---|---:|---|---:|
| Phosphorus pentasulfide | 287.7 | Zinc salt | 1000.0 |
| 2-Ethylhexanol | 674.4 | Hydrogen sulfide | 44.1 |
| Zinc oxide | 105.4 | Water | 23.3 |
| **Total** | **1067.4** | **Total** | **1067.4** |

Phosphorus: 80.2 kg in and out. Zinc: 84.6 kg in and out. Sulfur: 207.5 kg in; 166.0 kg in product and
41.5 kg in hydrogen sulfide. Rows are rounded; unrounded residuals are zero.

### Reference case

| Input | Value | Basis |
|---|---|---|
| Acid yield on reacted phosphorus | 95.7 % | [1, Example 6a]. Recalculated here from the stated masses: 95.6 % |
| Unreacted pentasulfide | 0.11 % of feed | 0.5 g of 444 g in the same example |
| 2-Ethylhexanol surplus | 3.73 % over 8 mol per mol P4S10 | [2, Example 1]: 540.5 g to 222.3 g of pentasulfide |
| Zinc oxide surplus | 20.46 % over the acid | [2, Example 2]: 55.3 g to 400 g of acid |
| Zinc to phosphorus in product | 1.184 by mass | Mean zinc over mean phosphorus of the four Example 2 runs in [2, Tables 1–4] |
| Product held in filter cake | 0.5 % | **ASSUMED** |

**These inputs come from two patents with different promoters.** No single open source gives the full
chain.

**Arithmetic**, per kmol of reacted phosphorus:

- Acid 0.957 kmol; (RO)3PS 0.043 kmol; neutral zinc salt 0.957 / 2 = 0.4785 kmol
- H2S: 2.5 − 2 × 0.957 − 0.043 = 0.543 kmol
- ROH fed: 2 × 1.0373 / 0.9989 = 2.0769 kmol; used: 2 × 0.957 + 3 × 0.043 = 2.0430 kmol
- ZnO fed: 1.2046 × 0.4785 = 0.5764 kmol; zinc in product: 1.184 × 30.974 / 65.38 = 0.5609 kmol. The
  extra 0.0824 kmol stays as basic salt and 0.0155 kmol goes to the cake
- Product: 0.4785 × 772.46 + 0.0824 × 81.38 + 0.043 × 450.70 = 395.71 kg, of which 99.5 % is delivered
- Scale: 1000 / (0.995 × 395.71) = 2.5398 kmol of reacted phosphorus per tonne

| In | kg | Out | kg |
|---|---:|---|---:|
| Phosphorus pentasulfide | 282.5 | Product | 1000.0 |
| 2-Ethylhexanol | 687.0 | Hydrogen sulfide | 47.0 |
| Zinc oxide | 119.1 | Water of reaction | 21.9 |
| | | Surplus 2-ethylhexanol | 11.2 |
| | | Product in filter cake | 5.0 |
| | | Zinc oxide in filter cake | 3.2 |
| | | Unreacted pentasulfide | 0.3 |
| **Total** | **1088.6** | **Total** | **1088.6** |

| Element, kg | In | Product | H2S | Filter cakes | Out | Residual |
|---|---:|---:|---:|---:|---:|---:|
| Phosphorus | 78.75 | 78.27 | 0 | 0.48 | 78.75 | 0.00 % |
| Sulfur | 203.79 | 158.55 | 44.21 | 1.02 | 203.78 | < 0.01 % |
| Zinc | 95.71 | 92.68 | 0 | 3.04 | 95.72 | 0.01 % |

The small residuals are rounding. **Closure does not validate the by-product**, which was chosen to
close the atoms. Surplus alcohol leaves uncredited; recycling it after drying would save up to 1.6 % of
the alcohol.

Not in the table:

- **Slurry water.** At the ratio of [2, Example 2], 108 g per 400 g of acid, about 250 kg per tonne is
  added and boiled off again. That is ten times the water of reaction. The dry variant [4] avoids it.
- **Filter aid.** 2.5 g per batch in [2] is about 5.5 kg per tonne.
- Heel, promoter and nitrogen. The heel is recycled product; nitrogen use is open.

**Check on solids.** Cake, zinc oxide, pentasulfide and filter aid add up to 14 kg per tonne. The report
gives 29.8 t/a of filter residue for the 6250 t/a unit, or 4.8 kg per tonne [5, p. 168, Table 3.7-10]. A
second table on p. 170 assigns the same amounts to other wastes, so that figure is uncertain too.

## Hydrogen sulfide

The reference case releases 47.0 kg of hydrogen sulfide per tonne (1.379 kmol, 44.2 kg as sulfur), or
33 kg/h on average. Batch peaks will be higher. All quantities below are calculated at full conversion.

| Option | Per tonne of product | Assessment |
|---|---|---|
| **Oxidation to sulfur with an iron chelate solution:** `H2S + ½ O2 -> S + H2O` | 44.2 kg sulfur; 22 kg oxygen | **Reference, inside the boundary.** The 6250 t/a unit plans this, followed by a thermal oxidiser [5, pp. 127–133, 151] |
| Incineration, then scrubbing with caustic: `H2S + 1.5 O2 -> SO2 + H2O`, `SO2 + 2 NaOH -> Na2SO3 + H2O` | 88 kg SO2 absorbed; 110 kg NaOH used; 174 kg Na2SO3 formed | Main variant: simple, but makes four times as much salt as the sulfur it destroys |
| Claus unit, named as an option in [3] | 44.2 kg sulfur | Not chosen as a dedicated unit: only 0.74 t/d of sulfur, against 100 t/d in `sulfur-recovery-1`. Suitable if a neighbouring refinery takes the gas |

The report's by-product is 243 t/a of sulfur [5, title and p. 106], or 38.9 kg per tonne of ZDDP if all of
it comes from this unit (**ASSUMED**). That is 12 % below this balance. The grades differ in alcohol and
may contain oil, so this confirms the order of magnitude, not the yield. The report expects 0.04 t/a
of hydrogen sulfide after the oxidation step [5, p. 150]; that is a design claim, not a measurement.

Whether the sulfur can be sold is open. It takes no credit here. Chelate, potassium hydroxide
make-up and purge are also open.

## Utilities

**No open utility figure for ZDDP alone was found.** Source [5] gives steam, power and cooling only for a
site that also makes dispersants and detergents, so they are not allocated here. Evaporating the slurry
water and the water of reaction, about 270 kg, takes roughly 0.6 GJ per tonne at 2.3 MJ/kg
(**ASSUMED**). No reaction enthalpy was found, although [1] shows that the acid step is exothermic: a
laboratory mixture warmed by 26 °C in an hour without a catalyst and by 46 °C with one.

## Overlap with the library

| Entry | What it supplies, and what it does not |
|---|---|
| `phosphorus-pentasulfide-1` | The feed: packed P4S10 powder, 18 kt/a, concept. It excludes dithiophosphates. Its own scrubber handles only traces of hydrogen sulfide |
| `2-ethylhexanol-1` | The alcohol, 120 kt/a, concept |
| `lubricants-1` | The user. Its `feed:ZDDP` is a declared gap: 0.00451 kg per kg of oil (`lca/lca.yaml`, `lca/gaps.csv`, D-008) |
| `sulfur-recovery-1` | Claus route on refinery gas, far larger. Not a model for this unit |
| `chemicals.yaml`, `zinc-dialkyldithiophosphate` | Describes a family of mixed salts sold as an oil concentrate. A later entry must record that this reference grade is oil-free |
| Zinc oxide | No entry in `coverage.yaml` or `lci/`. It would become a gap of the new process |

**Do the grades match?** Partly. The formula is that of the stand-in in `lubricants-1`, which is the
bis(di-octyl) salt. The paper behind that formulation used a salt of mixed primary and secondary
alcohols with 9.0 % zinc and 8.2 % phosphorus [11, Table 2, p. 2], against 9.27 and 7.83 wt% here. Its
phosphorus is above the 8.02 wt% of the pure dioctyl salt, so its alkyl groups must be lighter on
average (calculated), and its burden per kg will differ.

At equal phosphorus, the oil would need 8.2 / 7.83 = 1.047 times as much of this grade, about 5 % more:
0.47 instead of 0.45 wt% [11, Table 3, p. 2, blend F-0] (calculated). This matches phosphorus only; equal
wear protection is not shown.

**Data needed to close the gap**, per kg of product: the three feeds above, zinc oxide with its own
dataset, steam, electricity, cooling and nitrogen, chemicals and purge of the sulfur unit, emissions
after the oxidiser, and treatment of filter cake and wet alcohol. Neither folder is changed here.

Other phosphorus candidates (#1138, phosphorus trichloride) and plastic additives (#1210) do not supply
this route.

## Hazards

- **Hydrogen sulfide** is made in bulk. The NIOSH immediately dangerous level is 100 ppm, and the smell
  is no warning above that [6, Table 2]. Dosing must stop if the gas unit or its blower fails.
- **Phosphorus pentasulfide with water** gives hydrogen sulfide, and the heat can ignite it [9]. Keep
  the slurry water, wet alcohol and wash water away from the acid reactor and the solids hopper.
- **Accumulation.** Unreacted solid can react late and release heat and gas together. Dosing rate and
  start of reaction need monitoring; the limits need calorimetry.
- **Thermal decomposition of the product** gives hydrogen sulfide, mercaptans, light olefins and a tarry
  residue [6, §2.2]. General guidance for neat ZDDP is at most 100 °C for the heating medium, 60–70 °C for
  short and 40–45 °C for long storage [6, Table 1]. The 85–99 °C finish [2, 4] is above the storage
  limits, so hot hold-up must be short. Water can add hydrolytic decomposition [6, §2.1.2].
- **Filter cakes** can hold pentasulfide or product, and may release hydrogen sulfide when wetted or heated.

## Weakest numbers

1. The combination of two patents: yield from one, surpluses and zinc ratio from the other.
2. The by-product, 4.9 wt% of the product: identity assumed, and it adds about 9 % to the hydrogen sulfide.
3. Product loss in the filter cake, assumed, with total solids three times the plant report's figure.
4. Oil-free delivery as a typical form. An industry guide says ZDDP is made as a pure component but
   usually shipped in blends of up to 30 % [6, §1].
5. Capacity, and any energy figure.

## Open questions

- Which alcohols and how much diluent oil do present hydraulic-oil grades contain?
- What are the reaction enthalpies, gas release profile and safe accumulation limit?
- Which promoter do plants use, and does it stay in the product?
- Can the surplus alcohol be recycled, given its water and sulfur compounds?
- What are the quality, outlet and purge of the sulfur unit?
- Is there any continuous plant for long-chain acids or for the neutralisation?

## Simulation basis to collect

| Topic | Status |
|---|---|
| Feeds, products, stoichiometry | Defined above; impurity limits missing |
| Reactor | Temperatures and laboratory times known; kinetics, heat of reaction and dissolution rate missing |
| Separation | Sequence known; solubility of hydrogen sulfide in acid and alcohol, cake resistance and wash missing |
| Properties | Alcohol, water and hydrogen sulfide are standard. Acid, zinc salt and esters need estimated or measured density, viscosity, heat capacity and vapour pressure. Treating them as non-volatile is a reasonable start (**ASSUMED**), with NRTL for alcohol and water (**ASSUMED**) |
| Utilities, materials of construction | Missing |
| Benchmark | None found for energy. Zinc, phosphorus and sulfur in [2] can test the product composition |

## Next deliverable

After a person accepts the product, boundary and basis: **a block flow diagram with the reference mass
balance**, showing the acid, neutralisation, stripping, filtration and sulfur sections.

## Source register

All sources except [10] were accessed and read on 2026-12-28, to the extent stated. Only facts are used,
in our own words. Patents are free to read; no open content licence is assumed for any source.

1. [US 4,397,791 A](https://patents.google.com/patent/US4397791A/en), description, reactivity test and
   Examples 1–6a. Machine text read.
2. [US 5,380,448 A](https://patents.google.com/patent/US5380448A/en), Ethyl Petroleum Additives,
   description, Examples 1–3 and Tables 1–6. Machine text read; the table values were not compared with the
   scanned pages.
3. [US 4,173,603 A](https://patents.google.com/patent/US4173603A/en), Hooker Chemicals, description and
   Examples I–III. Machine text read.
4. [US 6,958,409 B1](https://patents.google.com/patent/US6958409B1/en), claims 1–8, part of the
   description and Example 1. Partly read, as machine text.
5. Jiangsu Furuida New Materials, environmental impact report for an expansion with 6250 t/a ZDDP, draft
   for public comment, May 2022, in Chinese,
   [PDF](https://qxb-img-osscache.qixin.com/qianlima/%E6%B1%9F%E8%8B%8F%E7%A6%8F%E7%91%9E%E8%BE%BE%E6%96%B0%E6%9D%90%E6%96%99%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8%E5%B9%B4%E4%BA%A784000%E5%90%A8%E8%81%9A%E5%BC%82%E4%B8%81%E7%83%AF%E4%B8%81%E4%BA%8C%E9%85%B0%E4%BA%9A%E8%83%BA%E5%88%86%E6%95%A3%E5%89%82%E3%80%8126000%E5%90%A8%E7%A3%BA%E9%85%B8%E7%9B%90%E6%B8%85%E5%87%80%E5%89%82%E3%80%816250%E5%90%A8ZDDP%E6%8A%97%E7%A3%A8%E5%89%82%E3%80%8112000%E5%90%A8%E5%A4%8D%E5%90%88%E5%89%82%E5%8F%8A%E5%89%AF%E4%BA%A7%E5%93%81243%E5%90%A8%E7%A1%AB%E7%A3%BA%E6%89%A9%E5%BB%BA%E9%A1%B9%E7%9B%AE%E7%8E%AF%E5%A2%83%E5%BD%B1%E5%93%8D%E8%AF%84%E4%BB%B7%E7%AC%AC%E4%BA%8C%E6%AC%A1%E5%85%AC%E7%A4%BA-%E7%A6%8F%E7%91%9E%E8%BE%BE%E6%89%A9%E5%BB%BA%E9%A1%B9%E7%9B%AE%E5%85%A8%E6%9C%AC%E5%85%AC%E7%A4%BA%E7%A8%BF.pdf).
   Printed page numbers are cited. ZDDP, utility, emission and waste sections read. A planning document,
   not operating data. Copyright not stated; facts only.
6. American Chemistry Council, [Safe Handling Guidelines for ZDDP Components and Blends](https://www.americanchemistry.com/content/download/8417/file/Safe-Handling-Guidelines-for-ZDDP-Components-and-Blends.pdf),
   September 2015. Read in full. Copyright; only unaltered complete copies are permitted, so facts only.
7. [LANXESS, Additin RC 3180](https://lanxess.com/en-us/products/products/a/additin--rc-3180), product page.
   Description read; it gives no element contents. Supplier copyright, facts only.
8. [Wuxi South Petroleum Additives, T203](http://www.wxnfcn.cn/product.aspx?id=37), product page in Chinese.
   Specification read. Supplier copyright, facts only.
9. [NOAA CAMEO Chemicals, phosphorus pentasulfide](https://cameochemicals.noaa.gov/chemical/7444), air and
   water reactions. Free to read, facts only.
10. [Phosphorus Compounds, Organic, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a19_545.pub2),
    pub2, Sections 11 and 12. Wiley, proprietary. Not opened for this brief; only the route summary in #1659
    was used, as a pointer. **No number here comes from it.**
11. Gund, V. (2026), Performance Evaluation and Development of Hydraulic Oil Formulated with Re-Refined
    Base Oil for Industrial Applications, *International Journal of Engineering Research & Technology*
    15(10), paper IJERTV15IS101444, [doi:10.5281/zenodo.23877973](https://doi.org/10.5281/zenodo.23877973).
    Open access. PDF downloaded from Zenodo; §§2.2–2.3 with Tables 2 and 3 (p. 2) read, the rest only
    searched. The licence is stated inconsistently: CC BY 4.0 on every page of the PDF, CC BY-NC 4.0 in
    the Zenodo record. Facts only are used, so neither is relied on. A single-author paper; the zinc and
    phosphorus contents are listed as additive data, without a test method. It is SRC-1 of `lubricants-1`.
