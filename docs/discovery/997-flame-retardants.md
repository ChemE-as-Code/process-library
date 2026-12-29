# Flame retardants: ammonium polyphosphate, phase II

[Issue #997](https://github.com/ChemE-as-Code/process-library/issues/997) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** Calculation maturity is not assessed and no process ID is reserved.

**Recommendation: model crystal phase II ammonium polyphosphate, made from phosphorus pentoxide, diammonium phosphate
and ammonia in a heated kneader.** One tonne takes **488 kg of phosphorus pentoxide, 454 kg of diammonium phosphate and
58.5 kg of ammonia** by stoichiometry, with no by-product. The recipe chosen here feeds 63.7 kg of ammonia.

**Three things limit a model today.** Electricity is known only as a site total. The heat figure comes from a plant's
planning document, at full boiler load. The library's diammonium phosphate is a fertiliser grade, probably too impure
for this use.

Numbers in brackets refer to the [source register](#source-register). Patents are cited by column and line, for example
[3, 3:37–57]. **ASSUMED** marks our own choices, *calculated* marks our arithmetic, and **OPEN** marks what we could not
source. Tonnes are metric. Gas volumes are at 0 °C and 1.013 bar (22.414 m³/kmol).

## Which flame retardant

The issue title names a product class. German use in 1997 shows the relative size of the families; it is old and covers
one country.

| Family | Germany 1997, t [1, Table II/1, p. 16] | State in this library |
| --- | ---: | --- |
| Aluminium hydroxide | 45,000–47,000 | Screening activity `flame-retardant-ath` for the ground grade |
| Magnesium hydroxide | 1,000–1,500 | Open activity by magnesia hydration; [#1074](https://github.com/ChemE-as-Code/process-library/issues/1074) |
| Brominated | 10,500–13,500, *calculated* below | [Tetrabromobisphenol A brief](875-tetrabromobisphenol-a.md) |
| Chlorinated | 4,000–5,000 | [Chlorinated paraffins brief](908-chlorinated-paraffins.md) |
| Organophosphorus | 13,500–16,000 | [Organophosphate esters brief](1658-organophosphate-esters.md) |
| Red phosphorus | 1,000–1,500 | [Red phosphorus brief](1664-red-phosphorus.md) |
| **Ammonium phosphate and polyphosphate** | **1,000–1,500** | **Only the liquid fertiliser 10-34-0, a different product** |
| Melamine and its salts | 1,000–2,000 | Open activity for melamine; [#1080](https://github.com/ChemE-as-Code/process-library/issues/1080) |
| Antimony oxide, a synergist | 7,000–8,000 | [Antimony brief](852-antimony.md) |
| Metal phosphinates | Not listed | [#1458](https://github.com/ChemE-as-Code/process-library/issues/1458) |

**How the brominated range was formed.** The source gives no brominated subtotal. We added its four bromine rows, all from
[1, Table II/1, p. 16], in t for Germany in 1997:

| Row in the source | Low | High |
| --- | ---: | ---: |
| Polybrominated diphenyl ethers | 1,000 | 1,500 |
| Tetrabromobisphenol A | 3,500 | 4,500 |
| Hexabromocyclododecane | 2,000 | 2,500 |
| Other bromine compounds | 4,000 | 5,000 |
| **Brominated, *calculated*** | **10,500** | **13,500** |
| Chlorine compounds | 4,000 | 5,000 |
| **All halogen-based, *calculated*** | **14,500** | **18,500** |

The last line equals the halogen subtotal printed in the same table, so no row is missing. The source calls all its figures
estimates, based on a survey of makers and dealers and on market studies. They count material processed in Germany, not
material in goods sold there [1, p. 16].

**Why ammonium polyphosphate.** The library has no entry for the solid product, but it has a process for each of the
three feeds. The chemistry is simple, and patents give recipes from a 1 m³ reactor.

**Why not aluminium hydroxide, the largest by mass.** It already has a screening activity. A better model needs a Bayer
plant that sells hydrate, and `alumina-1` calcines all of its own. This brief did not test the assumed loss and energy in
`flame-retardant-ath`, nor compare ground with precipitated grades.

## Product

| Item | Reference case | Basis |
| --- | --- | --- |
| Substance | (NH₄PO₃)ₙ with n above 1,000, CAS 68333-79-9 | [2]; CAS from [1, p. 108] |
| Crystal form | Phase II, uncoated | [2] |
| Phosphorus | 31.0–32.0 wt% | [2]. Pure NH₄PO₃ has 31.93%, *calculated* |
| Nitrogen | 14.0–15.0 wt% | [2]. Pure NH₄PO₃ has 14.44%, *calculated* |
| Water | At most 0.25 wt% | [2] |
| Dissolved in a 10% suspension at 25 °C | At most 0.8 wt% | [2] |
| Acid number | At most 1 mg KOH/g | [2] |
| Median particle size | About 17 µm | [2], typical value |
| Uses | Intumescent coatings, polyurethane, wood products, adhesives | [2] |
| **Functional unit** | **1,000 kg of powder, bagged at the plant gate, counted as pure NH₄PO₃** | Purity **ASSUMED** |

The reference grade is Exolit AP 422 A. The page linked in the issue lists flame retardant products by trade name only
and gives no composition [14].

**Phase I is a different product.** It is porous and more soluble in water [8, 1:21–35]. Coated grades are also outside:
they add a resin step with methanol and formaldehyde emissions [9, Table 2.3.6-4, p. 65].

## Routes and demonstrated scale

| Route | Demonstrated scale | Decision |
| --- | --- | --- |
| **A. Phosphorus pentoxide, diammonium phosphate and ammonia in a kneader** | 1 m³ reactor, about 740 kg per batch [3, 3:37–57]. A Chinese plant with 3,500 t/a of modified product has run since 2013 [10, Table 2.2-1, p. 30]. A 20,500 t/a plant was planned [9, p. 34]; see below | **Reference** |
| B. As A, but tempering in a separate disk dryer | 50 kg/h [6, 2:55–68] | Variant, shortens the time in the kneader |
| C. As A, with polyphosphoric acid replacing up to 15% of the solids | 10 l kneader [7, 4:17–20 and 3:7–23] | Variant, reuses ammonia from the off-gas |
| D. Ammonium phosphate and urea, with phase II seed crystals in moist air containing ammonia | Laboratory only: 0.05 mol of phosphate, 5.8–6.6 g, on a porcelain dish in a glass tube [8, 5:17–39 and 6:38–57]. Industrial scale **OPEN** | Not selected. Avoids phosphorus pentoxide |
| E. Heating ammonium phosphate alone | None. Loses ammonia and gives cross-linked products [4, 1:15–24] | Rejected |

**Large-scale status.** The owner of the planned plant reported in its 2025 annual report that the flame retardant
expansion at its Chizhou subsidiary began trial production in June 2025 and was still ramping up [11, p. 21]. We take this
to be the plant in [9], because owner and site match (**ASSUMED**). The report gives no output for ammonium
polyphosphate. Capacities in Europe and world output are **OPEN**: we found only market-report figures that contradict
each other.

**Route D: ideal and actual urea feed.** By ideal stoichiometry, route D needs one mole of urea per mole of phosphorus:
NH₄H₂PO₄ + CO(NH₂)₂ → NH₄PO₃ + CO₂ + 2 NH₃. The laboratory runs mostly used three times that:

| Case | Phosphate | Urea | Seed crystals | Urea per P, mol/mol | Temperature and result |
| --- | --- | --- | ---: | ---: | --- |
| Ideal stoichiometry, *calculated* | 1 mol | 1 mol | – | **1** | – |
| Example 7 [8, 6:38–57] | 5.8 g NH₄H₂PO₄, 0.05 mol | 9 g, 0.15 mol | 1.48 g | **3** | 300 °C, all phase II |
| Example 1 [8, 5:17–39] | 6.6 g (NH₄)₂HPO₄, 0.05 mol | 9 g, 0.15 mol | 1.56 g | **3** | 299 °C, all phase II |
| Example 3 [8, 5:51–6:4] | 6.6 g (NH₄)₂HPO₄, 0.05 mol | 3 g, 0.05 mol | 0.96 g | **1** | 308 °C, all phase II |

- **Scale.** Each dish could form at most 4.85 g of new product (*calculated*: 0.05 mol × 97.010 g/mol). The patent gives
  no weighed yield, so the real output is **OPEN**.
- **Urea per tonne.** The ideal ratio is 619 kg per tonne of product, and the ratio of 3 is 1,857 kg (*calculated*:
  10.308 kmol × 60.056 kg/kmol, times 1 or 3, at full phosphorus conversion, **ASSUMED**). Neither is a measured plant use.
- **Claimed range.** The patent allows 0.2–2 mol of phosphate per mole of urea and prefers 0.3–1 [8, 3:63–66]. That is
  0.5–5 mol of urea per mole of phosphate, preferably 1–3.3 (*calculated* inverse). Example 3 shows that a ratio of 1 can
  work on a dish, but with diammonium phosphate, not with the monoammonium phosphate of the ideal equation.

**Why A over D.** Route A has run in a 1 m³ reactor; our source for the seeded route D shows it only in grams. At the
ideal ratio, route D also releases 454 kg of carbon dioxide and 351 kg of ammonia per tonne (*calculated*:
10.308 kmol × 44.01, and 2 × 10.308 × 17.031). Surplus urea adds to that gas; how much is **OPEN**. In the older unseeded urea route, the gas makes
the soft mass swell, and the two gases form solids that block cooler equipment [4, 1:49–2:4]. Route D remains worth a later
look, because it avoids the energy-hungry phosphorus furnace [8, 1:44–50].

## Boundary and process chain

**In:** phosphorus pentoxide, diammonium phosphate, ammonia, nitrogen, fuel, steam, electricity and cooling water.
**Out:** bagged powder, excess ammonia, water vapour, dust and flue gas.
**Outside:** making the feeds, coating, and compounding into plastics or paint.

| Step | What happens | Reference value |
| --- | --- | --- |
| Drying | Diammonium phosphate is dried | 105–110 °C with steam [9, Table 2.1.5-1, p. 40] |
| Charging | Both solids go into a jacketed kneader in equal moles | 360.5 kg and 335 kg [3, 3:37–57], corrected below |
| Reaction, first phase | Ammonia is absorbed quickly | From 100 °C, 15 min, 19 m³ [3, 3:41–46] |
| Pause | Mixing under nitrogen, no ammonia | 45 min [3, 3:46–48]. Nitrogen use **OPEN** |
| Reaction, second phase | Slight vacuum keeps the reaction from running away | 2 h, 25 m³ [3, 3:48–51] |
| Tempering | Chains grow under ammonia, and water vapour is carried off | 2 h at 230 °C, 18 m³ [3, 3:51–53] |
| Ammonia loop | Off-gas is cooled to condense water, reheated and returned | Condenser 15 °C, reheat to 160 °C [5, 3:15–24] |
| Finishing | Cooling, sieving or milling, bagging | Oversize returns to the kneader [4, 4:25–34] |

**The kneader is the special item.** The mass passes from paste to crumbs to powder. This needs strong, wear-resistant
blades [5a, 1:32–37], and the motor's second power peak marks the end of the reaction [5a, 2:3–9].

**Crystal form is the main technical doubt.** The reference recipe reports solubility and viscosity, but not the
phase. Its product dissolves to 0.5 g per 100 g of suspension [3, Table, col. 4], inside today's 0.8% limit. A small-scale
run by route C at 280 °C did confirm phase II with chains above 1,000 [7, 3:7–23]. Higher temperature also lowers
solubility: 9% at 230 °C but 2–3% at 270 °C, by an older test method [4, 5:55–6:8]. The model should therefore set the
tempering temperature from a source that confirms phase II.

## Material balance

(NH₄)₂HPO₄ + P₂O₅ + NH₃ → 3 NH₄PO₃ [3, 2:41]

Atomic weights in kg/kmol: H 1.008, N 14.007, O 15.999, P 30.974 [17]. They give these molar masses, *calculated*:

| Substance | Sum | kg/kmol |
| --- | --- | ---: |
| P₂O₅ | 2 × 30.974 + 5 × 15.999 | 141.943 |
| (NH₄)₂HPO₄ | 2 × 14.007 + 9 × 1.008 + 30.974 + 4 × 15.999 | 132.056 |
| NH₃ | 14.007 + 3 × 1.008 | 17.031 |
| NH₄PO₃ | 14.007 + 4 × 1.008 + 30.974 + 3 × 15.999 | 97.010 |

One tonne of product is 1,000 / 97.010 = 10.308 kmol, so each feed supplies 10.308 / 3 = **3.4361 kmol**.

| kg per t of product | In | Product | Off-gas |
| --- | ---: | ---: | ---: |
| Phosphorus pentoxide | 487.7 | – | – |
| Diammonium phosphate | 453.8 | – | – |
| Ammonia, reacted | 58.5 | – | – |
| Ammonia, 8.77% excess [3, 3:53–55] | 5.1 | – | 5.1 |
| Ammonium polyphosphate | – | 1,000.0 | – |
| **Total** | **1,005.1** | **1,000.0** | **5.1** |

Full conversion of phosphorus is **ASSUMED**. One plant claims above 99.9% [10, p. 40].

**Element check, reacted feeds only.** Each entry below is kmol of substance × atoms of the element in its formula ×
atomic weight. The amounts are 3.4361 kmol of each feed, from the equation, and 10.3082 kmol of product. For example,
phosphorus from P₂O₅ is 3.4361 × 2 × 30.974 = 212.86 kg, and phosphorus in the product is
10.3082 × 1 × 30.974 = 319.29 kg. The residual is the sum of the feeds minus the product. All feeds count as pure
(**ASSUMED**), and the 5.1 kg of excess ammonia is left out because it enters and leaves unchanged.

All values in kg per t of product, *calculated*:

| Element | From P₂O₅ | From (NH₄)₂HPO₄ | From NH₃ | Sum | In product | Residual |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| P | 212.86 | 106.43 | – | 319.29 | 319.29 | 0.00 |
| N | – | 96.26 | 48.13 | 144.39 | 144.39 | 0.00 |
| H | – | 31.17 | 10.39 | 41.56 | 41.56 | 0.00 |
| O | 274.87 | 219.89 | – | 494.76 | 494.76 | 0.00 |

**The balance closes because it is pure stoichiometry.** The recipes below are the independent test.

### Check against recipes and a plant

| Source | P₂O₅, kg/t | (NH₄)₂HPO₄, kg/t | NH₃, kg/t | NH₃ supplied / needed |
| --- | ---: | ---: | ---: | ---: |
| **Stoichiometry** | **488** | **454** | **58.5** | **1.00** |
| 1 m³ reactor [3, Example 1], P₂O₅ corrected | 488 | 453 | 63.8 | 1.09 |
| 70 l reactor [4, Example 5]: 28.4 kg, 26.4 kg, 7 m³ | 488 | 454 | 91.4 | 1.56 |
| Kneader with gas loop [5, Example 2]: 540 kg, 500 kg, 80 m³ | 488 | 452 | 55.0, reaction phase only | 0.93 |
| 3,500 t/a plant [10, Table 2.5-1, p. 36]: 1,939.8, 1,646 and 815.2 t/a | 554 | 470 | 233 | 3.22 |

**Basis.** For the patents, the output is *calculated* from the phosphorus charged; none states a weighed yield. For the
plant, the kg/t values use its stated 3,500 t/a. The last column uses the charged feeds in every row. The ammonia needed is
2 × kmol P₂O₅ − 1 × kmol (NH₄)₂HPO₄: each P₂O₅ needs two, and each diammonium phosphate brings one to spare.

- **Printing error in the reference recipe.** Example 1 prints 350 kg of phosphorus pentoxide but also 2.54 kmol, which
  is 360.5 kg. Example 4 prints 360 kg for the same 2.54 kmol [3, 4:14–15]. We use 360.5 kg. The stated 62 m³ of ammonia
  and 8.77% excess fit only that value.
- **Tempering can use much more ammonia.** In [5], fresh ammonia during tempering is about 10% of the circulated volume.
  Read as 10% of 350 m³/h over 3.5 h, this adds 122.5 m³ and lifts the total to 2.4 times the need, or about 80 kg/t of
  excess. The wording could also mean 10% of the gas held in the loop.
- **The plant's ammonia ratio is 3.22 on charged feeds** (*calculated*, feeds taken as pure, **ASSUMED**):

    | Step | Arithmetic | kmol/a |
    | --- | --- | ---: |
    | Phosphorus pentoxide | 1,939,800 kg / 141.943 | 13,666 |
    | Diammonium phosphate | 1,646,000 kg / 132.056 | 12,464 |
    | Ammonia supplied | 815,200 kg / 17.031 | 47,866 |
    | Ammonia needed | 2 × 13,666 − 12,464 | 14,868 |
    | **Supplied / needed** | 47,866 / 14,868 | **3.22** |

    Taking the need from the stated output instead gives 4.3: 3,500 t of pure NH₄PO₃ holds 36,079 kmol of nitrogen,
    diammonium phosphate brings 24,929, and 47,866 / 11,150 is 4.29. That basis is not comparable with the patent rows,
    so the table does not use it.
- **The plant figures do not balance.** Its feeds carry 352 kg of phosphorus per tonne of stated output, but pure product
  holds only 319 kg. The phosphorus charged would make 3,861 t/a of pure NH₄PO₃, not 3,500 t/a. This gap is why the two
  ratios differ. The report also sends 98.5% of the ammonia into the product [10, Figure 2.5-2, p. 40], but the product can
  bind only 31% of it (14,868 / 47,866, *calculated*). The surplus is unexplained. The product is modified, and the site
  makes another product too. We do not use these figures.

**Moisture matters.** Each kilogram of water in the feed can use up 7.9 kg of phosphorus pentoxide (141.943 / 18.015).
The 20,500 t/a plant expects to dry off 0.6 t/d of water over 300 days [9, Table 2.3.4-3, p. 56, and p. 41], or 8.8 kg/t.

## Energy

No source gives a measured energy use per tonne. The values below bracket it.

| Item | Per t of product | Basis |
| --- | ---: | --- |
| Fuel for the kneaders | 92.8 m³ of natural gas, about **3.3 GJ** | 2.088 million m³/a [9, Table 2.1.5-1, p. 40] over 20,500 t plain and 2,000 t coated product. Heating value 35.8 MJ/m³ **ASSUMED** |
| Steam to dry the diammonium phosphate | 66.9 kg, about **0.14 GJ** | 1,372 t/a [9, Table 2.3.4-1, p. 55] over 20,500 t. Heat 2.1 MJ/kg **ASSUMED** |
| Electricity, whole site | **131 kWh** | 3.8 million kWh/a [9, p. 40] over all 29,000 t of five products |
| Electricity, if all of it went to this product | 169 kWh | The same over 22,500 t |
| Electricity, second site | 636 kWh | 1.1 million kWh per month [10, p. 34] × 12 over 20,750 t of two products |

- **The fuel figure is an upper estimate.** The report bases it on the thermal-oil heaters at full load [9, p. 70]. Two
  heaters of 1.25 million kcal/h over 6,612 h give 69 TJ, or 3.1 GJ/t (*calculated*), which agrees.
- **The reaction itself gives off heat.** In small mixers it lifts the charge from 150 to 280 °C without help, and heat
  removal is a critical point [5b, 2:32–38 and 3:27–33]. The heat of reaction is **OPEN**: we found no formation
  enthalpy for the product. The model therefore needs both a cooling and a heating duty.
- **Electricity for this process is OPEN.** The site averages differ almost fivefold and include other products. Kneader
  power is the figure to look for.
- **Reheating the ammonia loop is small.** In [5], 350 m³/h over 3.5 h is 931 kg of ammonia. Heating it from 15 to
  160 °C takes 323.7 kJ/kg [13], or 301 MJ per batch. Over 1,105 kg of product this is 0.27 GJ/t (*calculated*).

## Library interfaces

This brief changes none of these files.

| Interface | Use |
| --- | --- |
| `phosphorus-pentoxide-1` | Main feed. It uses 0.480 kg of white phosphorus per kg, so 1 t of product needs about 234 kg. That is likely to dominate the footprint (**ASSUMED**). Elemental phosphorus itself is [#1167](https://github.com/ChemE-as-Code/process-library/issues/1167) |
| `phosphorus-pentoxide-as-p2o5-of-wet-process-acid` in `lci/open/chemicals-feeds-c2.yaml` | Do not use. It is a lower bound based on wet acid and leaves out the furnace |
| `diammonium-phosphate-1` | Fertiliser granules with about 4.8% ammonium sulfate and 1.4% fluorosilicate. Technical-grade product is a gap; `phosphoric-acid-purified-1` plus `ammonia-1` could supply it. The purity needed is **OPEN** |
| `ammonia-1` | Supplies the gas, after evaporation |
| `ammonium-polyphosphate-solution-10-34-0` | Do not use as a proxy. It is a short-chain liquid fertiliser |

**Capacity.** A plant of 20,500 t/a would need about 10,000 t/a of phosphorus pentoxide, twice the size of
`phosphorus-pentoxide-1`.

The powder is the only product. Ammonia from the off-gas is best returned to the kneader; if sold as solution,
[system model §2](../system-model.md#2-multi-functionality) applies.

## Hazards, emissions and regulation

- **Phosphorus pentoxide** takes up water strongly, is very reactive and needs careful handling [8, 1:41–44]. The
  library entry notes a violent reaction with water. Keep feeds, nitrogen and the kneader dry.
- **Ammonia** is toxic. NIOSH recommends at most 25 ppm over a shift and 35 ppm short-term, and lists 300 ppm as
  immediately dangerous. The lower explosive limit is 15% [12].
- **Runaway reaction.** The reaction can start very suddenly [5b, 3:30–32]. The charge must stay below 300 °C
  [5b, 2:35–38], and the product starts to release ammonia above 275 °C [2].
- **Ammonia to air.** The 20,500 t/a plant expects 0.05 kg per batch of 2,436 kg before its water scrubber
  [9, Table 2.3.6-4, p. 65], or 0.02 kg/t. Our excess of 5.1 kg/t is 250 times higher, so that plant must recover nearly
  all of it or dose far less. Its report lists scrubbed releases that do not match its own 90% removal
  [9, Table 2.3.6-5, p. 67], so treat the figure with care.
- **Dust.** The same report gives 0.047 kg per batch after bag filters [9, Table 2.3.6-3, p. 65], or 0.02 kg/t.
- **Effluent.** Blowing ammonia into scrubbers would load the wastewater plant, which is why the loop exists
  [5, 1:29–38]. Condensate amount and ammonia content are **OPEN**.
- **Product hazard.** US EPA predicted low hazard for the long-chain polymer, mostly from its structure and not from
  tests, but rated its persistence very high [15, pp. 2-5 and 7-14].
- **EU restriction.** Cellulose insulation with inorganic ammonium salts may be sold only if it releases less than 3 ppm
  of ammonia in the set test [16, Annex, entry 65]. This concerns the use, not the plant.
- **Not assessed:** REACH registration and tonnage band, CLP classification, TSCA status, major-accident thresholds for
  ammonia, and current emission permits.

## Open points

1. Kneader and mill electricity, per batch or per tonne.
2. Heat of reaction, and measured fuel use, to split heating from cooling.
3. Ammonia really used during tempering, and how much is recovered.
4. A plant-scale recipe with weighed yield and confirmed phase II.
5. Purity and moisture limits for the diammonium phosphate.
6. Nitrogen use and condensate load.
7. Installed capacity and output outside China, and any run of the urea route above laboratory scale, with its
   urea use and yield.

A 2021 [acceptance report](https://www.qyzyhb.cn/static/upload/file/20210809/1628478518185867.pdf) for an extension of
the plant in [10] should list actual feed use. We could not open it. It is the first document to obtain for points 3 and 4.

**Priority: keep P3.** The route is commercial and its feeds are in the library, but its volume is small beside aluminium
hydroxide. A concept-stage process folder could start now on the stoichiometry. Points 1 to 3 should be closed before any
LCA result is used.

## Source register

Read on 29 December 2026. Only facts were taken, restated in our own words. No text, table or figure is copied.
Page numbers are printed ones.

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | Leisewitz, Kruse and Schramm for the German Environment Agency, [Substituting Environmentally Relevant Flame Retardants, Volume I](https://web.archive.org/web/2020/https://www.umweltbundesamt.de/sites/default/files/medien/publikation/long/1988.pdf), 2001, archived copy | Family sizes, brominated sum, CAS number | Agency copyright, facts only |
| 2 | Clariant, [Exolit AP 422 A](https://www.clariant.com/products/exolit-ap-422-a), product page | Grade, uses, decomposition | Company copyright, facts only |
| 3 | Hoechst, [US 4,511,546](https://patents.google.com/patent/US4511546A/en), 1985 | Reference recipe, reaction | Patent, facts only |
| 4 | Hoechst, [US 3,978,195](https://patents.google.com/patent/US3978195A/en), 1976 | Kneader route, urea route problems | Patent, facts only |
| 5 | Hoechst, [US 5,165,904](https://patents.google.com/patent/US5165904A/en), 1992 | Ammonia loop, second recipe | Patent, facts only |
| 5a | Hoechst, [US 5,158,752](https://patents.google.com/patent/US5158752A/en), 1992 | Kneader design and end point | Patent, facts only |
| 5b | Hoechst, [US 5,043,151](https://patents.google.com/patent/US5043151A/en), 1991 | Reaction heat, temperature limit | Patent, facts only |
| 6 | Hoechst, [US 5,277,887](https://patents.google.com/patent/US5277887A/en), 1994 | Disk dryer variant | Patent, facts only |
| 7 | Hoechst, [US 5,139,758](https://patents.google.com/patent/US5139758A/en), 1992 | Polyphosphoric acid variant, phase II evidence | Patent, facts only |
| 8 | Chisso, [US 5,718,875](https://patents.google.com/patent/US5718875A/en), 1998 | Phases, seeded urea route with its laboratory scale and urea feed, pentoxide handling | Patent, facts only |
| 9 | Anhui Xianrun for Chizhou Jushi Chemical, environmental impact report for 29,000 t/a of phosphorus flame retardants, public-comment version, about 2022, in Chinese: [PDF](https://qxb-img-osscache.qixin.com/qianlima/%E6%B1%A0%E5%B7%9E%E8%81%9A%E7%9F%B3%E5%8C%96%E5%AD%A6%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8%E5%B9%B4%E4%BA%A72.9%E4%B8%87%E5%90%A8%E7%A3%B7%E7%B3%BB%E9%98%BB%E7%87%83%E6%9D%90%E6%96%99%E9%A1%B9%E7%9B%AE%E7%8E%AF%E5%A2%83%E5%BD%B1%E5%93%8D%E6%8A%A5%E5%91%8A%E4%B9%A6%EF%BC%88%E5%BE%81%E6%B1%82%E6%84%8F%E8%A7%81%E7%A8%BF%EF%BC%89%E5%85%A8%E6%9C%AC%E5%85%AC%E7%A4%BA-%E8%81%9A%E7%9F%B3%E5%8C%96%E5%AD%A6%E5%B9%B4%E4%BA%A72.9%E4%B8%87%E5%90%A8%E7%A3%B7%E7%B3%BB%E9%98%BB%E7%87%83%E6%9D%90%E6%96%99%E9%A1%B9%E7%9B%AE%E5%85%AC%E7%A4%BA%E6%9C%AC.pdf). Recipe tables are left blank in this version | Planned scale, energy, emissions | Copyright, facts only |
| 10 | Environmental impact report for 21,000 t/a of halogen-free flame retardants, Qingyuan Presafer, review draft, in Chinese: [PDF](http://www.qingcheng.gov.cn/qcqpostfile/uploadFiles/689ba7f05fcf11e78d18d89d6717eaf1.pdf) | Operating scale, feed use, electricity | Copyright, facts only |
| 11 | Guangdong Jushi Chemical, [Annual Report 2025](https://pdf.dfcfw.com/pdf/H2_AN202604271821625549_1.pdf), in Chinese | Start-up of the Chizhou plant | Company copyright, facts only |
| 12 | US NIOSH, [Pocket Guide: Ammonia](https://www.cdc.gov/niosh/npg/npgd0028.html), read as an archived copy | Exposure limits | US government work |
| 13 | [CoolProp](https://github.com/CoolProp/CoolProp) 8.2.0, ammonia at 101.325 kPa. The underlying equation of state was not read | Ammonia enthalpy | MIT |
| 14 | Bodewes Material Solutions, [Flame Retardants](https://www.materialsolutions.nl/flame-retardants/) | Page named in the issue | Company copyright, facts only |
| 15 | US EPA, [Flame Retardants Used in Flexible Polyurethane Foam: An Alternatives Assessment Update](https://www.epa.gov/sites/default/files/2015-08/documents/ffr_final.pdf), 2015 | Product hazard | US government publication |
| 16 | [Commission Regulation (EU) 2016/1017](https://eur-lex.europa.eu/eli/reg/2016/1017/oj), OJ L 166, 24 June 2016 | Insulation restriction | EU legal text, reuse with acknowledgement |
| 17 | CIAAW, [Abridged standard atomic weights](https://ciaaw.org/abridged-atomic-weights.htm) | Atomic weights for all molar masses | Facts only |

**Not used:** the Ullmann and Kirk-Othmer articles named in the issue were not read and are discovery pointers only.
