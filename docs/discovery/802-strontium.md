# Celestite concentrate and strontium carbonate

[Issue #802](https://github.com/ChemE-as-Code/process-library/issues/802) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · **P2**.
Unreviewed discovery brief, sources read on 2026-12-28. No process ID is reserved. Calculation
maturity and review are **not assessed**.

Labels: **ASSUMED** is a screening choice, *calculated* follows from the stated inputs, **OPEN** is
missing. Numbers in brackets refer to the [source register](#source-register).

## Decision

Keep two boundaries, each with its own grade and yield:

| | A. Ore to concentrate | B. Concentrate to carbonate |
|---|---|---|
| Work done | Crushing, gravity separation, flotation; SrSO₄ stays SrSO₄ | Reduction to SrS, leaching, carbonation |
| Product | Celestite concentrate, 93.5% SrSO₄ | Strontium carbonate, 98% SrCO₃ |
| Yield, as strontium | 66.5% [1, p. 25] | 80% [1, p. 26] |
| Evidence | Pilot run of the US Bureau of Mines; two Spanish sites described [2, pp. 8–9] | Black-ash plants in Georgia and Germany [3, 4] |

**Model B first**, by the black-ash route with CO₂, starting at purchased concentrate. It is the most
common route [3, p. 6] and makes the higher grade. A comes second, because its yield depends on the ore.

Four findings matter most:

- **1 t of 98% carbonate needs about 1.63 t of 93.5% concentrate, or 3.27 t of ore** (*calculated*).
  Only 53% of the strontium in the ore reaches the product in this base case.
- **Barium decides whether the grade is met.** With 4.5% BaSO₄ in the concentrate, at least two thirds
  of the barium must be kept out of the product.
- **On the black-ash route with CO₂, each tonne of product at 98% SrCO₃ releases 226 kg of H₂S**
  (*calculated*: 6.638 kmol × 34.08 kg/kmol). The strontium yield does not change this figure; the
  product grade does. Sulfur recovery is part of this plant, not an option. The soda-ash variants put the
  sulfur into Na₂S or Na₂SO₄ solution instead.
- **The source of the CO₂ matters.** Kiln gas could supply the carbon, but its nitrogen would dilute the
  H₂S for the Claus unit.

## Products and scale

| Product | Specification used here | Evidence |
|---|---|---|
| Concentrate | 93.5% SrSO₄, 4.5% BaSO₄, 0.3% SiO₂, 0.82% CO₂ | Best pilot result on a Texas ore [1, p. 25] |
| Carbonate, chemical grade | At least 98% SrCO₃ | Black-ash route [3, p. 6] |
| Carbonate, technical grade | At least 95% SrCO₃ | Direct conversion with soda ash [3, p. 6] |

Limits for Ba, Ca, Na, S and particle size by end use (ferrite magnets, glass, pyrotechnics, zinc
electrolysis) are **OPEN**.

World celestite production was estimated at 450,000 t in 2025. Large-scale carbonate production in
the US ended in 2006 [5].

**Reference plant.** Chemical Products Corporation (CPC) at Cartersville, Georgia, used the black-ash
route with an estimated 11,000 short tons per year [3, p. 10], or 9,980 t. The first model therefore takes
**10,000 t/year over 8,000 h** (**ASSUMED**). CPC sets the scale and the kiln route only. Whether its
strontium line precipitated with CO₂ or with soda ash is **OPEN**: one EPA report lists both agents and
mentions sodium sulfide when it describes this plant [16, scan p. 3]. EPA describes
the site's barium carbonate line in detail [4, pp. 16–22]. It shares the chemistry with strontium, so this brief uses it as an analogue and says so
each time. The successor of the German plant, Kandelium, still reduces celestite with petroleum coke
and is testing hydrogen [6, p. 9].

## Routes

### Concentrate

| Route | Evidence | Decision |
|---|---|---|
| Hand sorting or selective mining | Mexican ore needed only hand sorting to reach at least 92% SrSO₄ in the 1980s [3, p. 9] | Variant without a concentrator; high-grade ore only |
| Crushing, screening, dense-media separation | Montevive, Spain: aims at a marketable minimum of 80–85% [2, p. 8] | Variant; below the grade used in B |
| Dense media, grinding below 100 µm, flotation | Escúzar, Spain: 60–65% after dense media, above 90% after flotation [2, p. 9] | **Select for A** |

### Carbonate

| Route | Sulfur leaves as | Decision |
|---|---|---|
| Black ash with CO₂ | H₂S, then sulfur | **Select** |
| Black ash with soda ash | Na₂S solution | First variant: no H₂S gas in the main reaction, but a second product to sell |
| Direct conversion with soda ash | Na₂SO₄ solution | Second variant: no kiln, lower grade |
| Hydrogen reduction | H₂S after carbonation | Watch; laboratory success reported, pilot step planned [6, p. 9] |
| Ammonium carbonate with acid purification | (NH₄)₂SO₄ | Reject for now: patent for low-grade ore without yields [7, cols. 3–6] |

The two carbonation agents are easy to confuse with the direct route. In the black-ash route soda ash
reacts with dissolved **sulfide**. In direct conversion it reacts with solid **sulfate**, so that route
needs a purer feed: one patent puts it at about 95% SrSO₄, against about 85% for black ash, for a 95%
product [7, col. 3 ll. 17–27].

## Flowsheet

**A. Concentrate.** Crush, screen and separate in dense media. Grind the pre-concentrate, remove slimes,
float the celestite, clean the froth, then thicken and filter. In the Bureau of Mines run the flotation
feed was about 95% finer than 200 mesh [1, p. 24].

**B. Carbonate.**

1. **Grind and mix** concentrate with petroleum coke.
2. **Reduce** in a rotary kiln at 1,100–1,200 °C [2, p. 10]: SrSO₄ + 2 C → SrS + 2 CO₂.
3. **Leach** the calcine with hot water, countercurrent, and wash the residue. A patent prefers 12–18 wt%
   SrS at 85–100 °C [8, col. 2 ll. 19–20 and 52–55].
4. **Remove barium**, then polish-filter. The method is **OPEN**.
5. **Carbonate**: SrS + CO₂ + H₂O → SrCO₃ + H₂S.
6. **Filter, wash, dry** and size the carbonate.
7. **Recover sulfur** from the H₂S. CPC made both sodium hydrosulfide solution and Claus sulfur on its
   barium line [4, p. 18].
8. **Treat** the leach residue and the filtrate.

## Mass balance A: ore to concentrate

**Basis: 1,000 kg dry concentrate at 93.5% SrSO₄.** Recovery is 66.5%, from the same pilot run
[1, p. 25]. The source does not give the ore grade of that run. **ASSUMED** 70% SrSO₄, the middle of the
60–80% reported for the material available at Montevive [2, p. 8]. The two sites have different ores, so
this is a screening case, not a plant balance.

Ore = 935 / (0.70 × 0.665) = 2,008.6 kg.

| Dry solids, kg (*calculated*) | Total | SrSO₄ | Other |
|---|---:|---:|---:|
| **In:** ore | 2,008.6 | 1,406.0 | 602.6 |
| **Out:** concentrate | 1,000.0 | 935.0 | 65.0 |
| **Out:** tailings and slimes, by difference | 1,008.6 | 471.0 | 537.6 |

Tailings are found by difference, so the closure proves only the arithmetic. They would hold 47% SrSO₄.

| Case (*calculated*) | Changed input | Ore, kg | Tailings, % SrSO₄ |
|---|---|---:|---:|
| Base | | 2,009 | 47 |
| Ore 60% SrSO₄ | **ASSUMED** | 2,343 | 35 |
| Ore 80% SrSO₄ | **ASSUMED** | 1,758 | 62 |
| Oleic acid collector: 92.5% grade, 56.9% recovery | [1, p. 24] | 2,322 | 53 |
| MacRae pilot: 71.2% ore, 92.0% grade, 83.8% recovery | [9, scan pp. 123 and 131, test PP10] | 1,542 | 33 |

The MacRae run in Canada is a matched set of ore, grade and recovery, and it is much better than the
base case. It has no open licence, so it serves as a check here and not as the basis.

**Reagents, water and power:**

- The Bureau of Mines run used soda ash, quebracho, copper sulfate and oleic acid [1, p. 24]. This
  source gives no doses.
- The MacRae pilot summary gives 1.2 kg of sodium silicate, 0.8 kg of oxalic acid and 0.40–0.45 kg of
  collector per tonne of ore [9, scan p. 126]. Its net mill power was about 6 kWh/t [9, scan p. 125].
  Neither is plant consumption.
- Make-up water, total electricity, drying heat and dense-media loss are **OPEN**.

**A real site for comparison.** Montevive reported 165,957 t of celestite below 35 mm from 207,507 t of
medium-grade ore in 2021, a mass yield of 80%. It used 0.36 L of diesel per tonne of product [10, Table 3;
*calculated*]. That circuit only crushes and screens, and ore and product are both classed as 80–85%.
It must not be used as an inventory for a flotation concentrate.

## Mass balance B: concentrate to carbonate

**Basis: 1,000 kg dry product with 980 kg SrCO₃**, which is 6.638 kmol Sr.

- **Yield 80%.** The Bureau of Mines gives "about 80 percent" for commercial plants, with celestite at an
  average of 94% SrSO₄ [1, p. 26]. The figure was published in 1959 and is not tied to one route.
- **Feed.** SrSO₄ needed = 6.638 / 0.80 × 183.68 = 1,524 kg. At 93.5% that is **1,630 kg** of concentrate.
- **Losses.** Half of the lost strontium is unreduced SrSO₄, half is SrS left in the residue (**ASSUMED**).
- **Coke.** 1.5 times the carbon of the reduction equation, at 90% carbon (**ASSUMED**). The other 10% is
  all counted as ash, which puts the residue on the high side. A review of laboratory work also cites
  50% excess [11, p. 12].
- **CO₂.** 90% is used in the carbonation (**ASSUMED**).

### Reacting solids and gases

| kg per t product (*calculated*) | In | Out |
|---|---:|---:|
| Concentrate | 1,630.1 | |
| Carbon used in the reduction | 179.4 | |
| CO₂ fixed in the carbonation | 292.1 | |
| Water used in the carbonation | 119.6 | |
| Carbonate product, with 20 kg impurities | | 1,000.0 |
| CO₂ from the reduction | | 657.3 |
| H₂S | | 226.2 |
| Residue: SrSO₄ | | 152.4 |
| Residue: SrS | | 99.3 |
| Residue: other minerals, by difference | | 86.0 |
| **Total** | **2,221.2** | **2,221.2** |

This table closes because the last residue line is a difference. **The open residual is everything it leaves
out:** wash water, cake moisture, dust, dissolved Sr in the filtrate, coke ash and the reactions of the
impurities. None of these has a measured value.

### Strontium

| kmol per t product (*calculated*) | Sr |
|---|---:|
| **In:** concentrate | 8.298 |
| Carbonate | 6.638 |
| Residue as SrSO₄ | 0.830 |
| Residue as SrS | 0.830 |
| **Out** | **8.298** |

The split of the loss changes the residue and the coke demand, but not the concentrate or the H₂S.

### Purchased and discharged streams

| Stream | kg per t product | Status |
|---|---:|---|
| Concentrate, 93.5% SrSO₄, dry | 1,630 | *Calculated* |
| Petroleum coke | 299 | *Calculated*; excess and carbon content **ASSUMED** |
| CO₂ for carbonation | 325 | *Calculated*; 90% use **ASSUMED** |
| Strontium sulfide liquor at 15 wt% SrS | 5,300 | *Calculated*; 4,410–6,620 kg at 18–12 wt%. Mostly recirculated water |
| Fresh water, wash water, purge | **OPEN** | |
| Leach residue, dry, with coke ash | 368 | *Calculated*; assumes no unburnt coke |
| Leach residue, wet | 735 | *Calculated* at 50% moisture, the value of CPC's barite residue [4, p. 21] |
| Sulfur, if recovered at 98.5% | 210 | *Calculated* with the recovery of `sulfur-recovery-1` |
| Barium removal agent and barium sludge | **OPEN** | |

### Barium

If all the barium in the base concentrate followed the strontium, it would make 62 kg of BaCO₃ per tonne
of product, or 6%. A 98% product leaves room for 20 kg of impurities in total. So **at most 32% of the
barium may reach the product**, even if nothing else does (*calculated*).

At 1.48% BaSO₄, as in the MacRae concentrate [9, scan p. 17], full transfer gives 20.4 kg of BaCO₃, just at
the limit (*calculated*). The same report says a carbonate producer accepts up to 1.5% BaSO₄ for the
black-ash route [9, scan pp. 17–18], which fits. EPA notes the reverse case: on the barium line,
strontium stays with the product [4, p. 17]. Ore choice and barium removal must therefore be decided together.

### Sensitivity and checks

| Case (*calculated*) | Concentrate, kg | Ore at base A, kg |
|---|---:|---:|
| Base: 80% yield, 98% product | 1,630 | 3,274 |
| Yield 70% (**ASSUMED**) | 1,863 | 3,742 |
| Yield 90% (**ASSUMED**) | 1,449 | 2,910 |
| Product at 95% SrCO₃ | 1,580 | 3,174 |

- **Against the source of the yield.** For pure carbonate, 94% feed and 80% yield, our stoichiometry gives
  1.244 / (0.94 × 0.80) = 1.65 t. The source prints "about 1.5" from the same factors [1, p. 26, read on the
  page image]. Its own numbers, 1.25 / (0.94 × 0.80), give 1.66. A ratio of 1.5 would need a yield of 88%
  (1.244 / (0.94 × 1.5)).
  We use the stated yield and leave the difference **OPEN**.
- **Against a planned plant.** The 1987 MacRae study set 35,000 t/year of ore at 53.1% SrSO₄ against
  10,000 t/year of SrCO₃ [9, scan p. 148]. That is an overall strontium yield of 67%. The MacRae pilot
  recovery times 80% also gives 67% (*calculated*). This supports the 80% for B, and shows that the 53% of
  our base case comes from the poorer recovery in A. The study may rest on a similar assumption, so
  this is not independent proof.
- **Against the barium practice.** A 1929 patent charges 600 lb of coal to 2,000 lb of barytes [12, p. 1].
  This brief uses 0.20 kg of coke per kg of SrSO₄. Coal has less fixed carbon and barytes a higher molar
  mass, so the two agree only in order of magnitude.

## Energy and direct CO₂

Heats of formation in kcal/mol at 25 °C: SrSO₄ −347.3 and SrS −108.3 [13, p. 65], SrCO₃ −291.6 [13, p. 70],
CO₂ −94.051 [14, p. 106], H₂S −4.93 [14, p. 47], liquid water −68.315 [14, p. 13].

| Step (*calculated*) | Arithmetic | MJ per t product |
|---|---|---:|
| Reduction, endothermic | 7.468 kmol × 213.0 MJ/kmol | 1,590 |
| Calcine heated by 1,075 K | SrS 391, SrSO₄ 98, other minerals 114 | 603 |
| **Useful kiln heat** | | **2,194** |
| Kiln fuel at 50% thermal efficiency | 2,194 / 0.50 | 4,390 |
| of which excess coke, if fully burnt | 89.7 kg C × 32.8 MJ/kg, from the CO₂ value above | 2,940 |
| of which natural gas, by difference | | 1,450 |
| Carbonation, heat released | 6.638 kmol × 108.2 MJ/kmol | −718 |
| Drying heat | Water 649, solids 44; steps below | 693 |
| Drying fuel | 693 / 0.60 | 1,150 |

- **ASSUMED:** kiln efficiency 50%; heat capacities of 0.6 kJ/(kg K) for SrSO₄ and 1.0 for the other minerals;
  no heat recovery from calcine or flue gas; coke ash left out of the calcine heat (about 30 MJ);
  250 kg of water in the carbonate cake; dryer efficiency 60%. The kiln heats from 25 to 1,100 °C.
  The SrS heat capacity is the 25 °C value [13, p. 65], so the calcine heat is a low estimate.
- **Drying, solids:** the heat capacity of SrCO₃ at 25 °C is 19.46 cal/(mol K) [13, p. 70]. So
  19.46 × 4.184 / 147.63 = 0.552 kJ/(kg K), and 1,000 kg × 0.552 × 80 K = **44 MJ**. **ASSUMED:** heating by
  80 K, from 25 to 105 °C; a constant heat capacity; the 20 kg of impurities behave like SrCO₃.
- **Drying, water:** 250 kg × (4.18 × 80 + 2,260) kJ/kg = 649 MJ. **ASSUMED:** the same 80 K; rounded values
  of 4.18 kJ/(kg K) for liquid water and 2,260 kJ/kg for evaporation.
- **Range:** kiln efficiencies of 40 and 60% give 5,480 and 3,660 MJ of fuel, including the excess coke.
- **Leaching:** 4,500 kg of water is the 5,300 kg of liquor less its SrS. Heating it from 25 to 90 °C at
  4.18 kJ/(kg K) (**ASSUMED**) takes 1,220 MJ. Hot calcine and returned liquor can
  supply part of it. The net steam demand is **OPEN**.
- **Electricity is OPEN** for every step. No metered value for a carbonate plant was found.

**Direct CO₂** from the kiln is 1,070 kg per tonne: 657 from the reduction, 329 from the excess coke and 81
from natural gas at 56.1 kg/GJ (**ASSUMED** default factor). The dryer adds 65 kg. The range for the kiln
efficiencies above is 1,030–1,130 kg. The carbonation takes up 292 kg, which is not subtracted here. A 2025
thesis estimates 1.5–1.7 t per tonne for the black-ash route [15, abstract]. Its scope was not checked.

## Where the CO₂ comes from

The kiln makes 2.25 times the CO₂ that the carbonation fixes (*calculated*), and EPA notes that kiln gas may
be recycled to the carbonation tank [16, scan p. 5]. The choice has a cost:

| CO₂ supply | Sour gas to sulfur recovery (*calculated*, dry) | Consequence |
|---|---|---|
| Pure CO₂, 90% used | 90% H₂S, 10% CO₂ | Close to the feed of `sulfur-recovery-1` |
| Kiln gas with 20% CO₂ (**ASSUMED**), fully used | 20% H₂S, 80% N₂ | Lean gas. Needs enrichment, caustic absorption or another sulfur process |

CPC bubbled food-grade CO₂ through the **barium** sulfide liquor [4, p. 18]; its strontium practice is
**OPEN**. **Base case: purchased CO₂.**

## Soda-ash variants

Per tonne of product with 980 kg SrCO₃ (*calculated*):

| | Black ash with soda ash | Direct conversion |
|---|---:|---:|
| Reaction | SrS + Na₂CO₃ → SrCO₃ + Na₂S | SrSO₄ + Na₂CO₃ → SrCO₃ + Na₂SO₄ |
| Soda ash, kg | 704, no excess | 967, at 1.1 mol per mol SrSO₄ fed |
| Sodium co-product, kg | 518 Na₂S | 943 Na₂SO₄ |
| Unreacted soda ash in the liquor, kg | 0 | 264 |
| Kiln and coke | As in the base case | None |

- **Black ash with soda ash.** Stoichiometric dosing with continuous seeding gave crystals of 2–6.5 µm
  and 0.2% sulfur in the cake. A batch without seeding gave at most 0.1 µm and 3.94% sulfur
  [8, col. 3 l. 65 to col. 4 l. 38]. The patent reports this sulfur as oxidised sulfur, not as sulfide.
  The continuous example ran at 57.8 US gal/min.
- **Direct conversion.** The table keeps 80% yield and the same SrCO₃ content so that the columns compare. It
  counts all lost strontium as unreacted SrSO₄, and the 10% excess is **ASSUMED**. The plant grade is
  at least 95% SrCO₃ [3, p. 6], so a 98% product needs an extra purification step. An 8,800 short tons per
  year plant near Granada never reached its design capacity [3, p. 9].
- The heat to concentrate either sodium liquor is **OPEN** and may decide the comparison.

## Co-products and allocation

Follow [system model section 2](../system-model.md#2-multi-functionality).

1. **A and B are separate datasets.** Concentrate is the product of A. Concentrate sold as a drilling-fluid
   additive carries no burden from B.
2. **Subdivide B.** Sulfur recovery is a separate step after the carbonation. Barium removal, drying and
   sizing belong to the carbonate.
3. **Base case.** Treat the sour gas as a waste sent to recovery, in line with `sulfur-recovery-1`, whose
   acid gas enters burden-free. Then B has a single product. If sulfur is kept inside B, it is 17% of
   the product mass (*calculated*).
4. **Direct conversion.** Sodium sulfate is 943 kg next to 1,000 kg of carbonate, so mass allocation would
   give it **49%** of the burden. The library rule uses mass only if the price ratio is 5 or less, and
   economic value otherwise. Prices are **OPEN**, so the method is open too. If the liquor is
   discharged, it is a waste and takes no share.
5. **Black ash with soda ash.** Sodium sulfide would take 34% by mass. The same price test applies.

## Library fit

| Entry or issue | Relation |
|---|---|
| `strontium-carbonate` in `lci/open/metals-alloys.yaml` | One published factor, 3.2 kg CO₂e/kg, carried as fossil CO₂. This brief counts about 1.1 kg of direct CO₂ and leaves out mining, electricity, purchased CO₂ and coke supply. The two are **not comparable yet**, and the entry is not edited |
| [Barite (#769)](769-barite.md) | Same kiln, leach and carbonation steps for barium carbonate. One template could serve both minerals |
| `sulfur-recovery-1` | Takes the sour gas in the base case. Its size is 100 t/d of sulfur; this plant makes 6.3 t/d (*calculated* over 8,000 h). Use its yields, not its scale |
| `soda-ash-1` | Supplies the soda-ash variants |
| `sodium-sulfite-1` | Burns sulfur, so it can use the recovered sulfur. It takes no H₂S |
| [Sodium sulfate and sulfide (#1364)](1364-sodium-sulfate-sodium-sulfide.md) | Outlet for the sodium co-products of both soda-ash variants |
| [Sodium hydrosulfide (#1707)](1707-sodium-hydrosulfide-polysulfides.md) | Alternative outlet for the H₂S |
| [Thiourea (#1684)](1684-thiourea.md) | Describes a plant that uses the carbonation off-gas of strontium carbonate |
| `petroleum-coke-supply`, `coke-oven-coke` | Background supply of the reductant |
| Celestite ore or concentrate | None found. Boundary A would fill this gap |

## Hazards, emissions and residues

**Not assessed.** Points for the review:

- **H₂S.** On the CO₂ route at 98% SrCO₃, 10,000 t/year over 8,000 h makes 283 kg/h (*calculated*). The US
  process-safety threshold is 1,500 lb [17], about 2.4 h of production. The US workplace ceiling is 20 ppm, with a separate short peak limit
  [18, Table Z-2].
- **Sulfide liquor and residue.** Both can release H₂S on contact with acid. Acid washing of concentrate
  must stay separate from them.
- **Kiln gas.** It may contain SO₂ and ore dust [16, scan p. 5]. Quantities and limits are **OPEN**.
- **Residue.** At CPC the barite leach residue was a hazardous waste for barium and was mixed with gypsum
  before landfill [4, pp. 17 and 21]. The mixed landfill held about 30% strontium sulfate and 5% petroleum
  coke on a dry basis [4, p. 25]. This shows that sulfate and coke do leave with the solids, but not how
  much comes from strontium.
- **Lead.** The MacRae concentrate held 0.17% Pb, which is expected to end in the residue
  [9, scan pp. 17–18].
- **Filtrate.** CPC oxidised the sulfides in its mixed wastewater, which included filtrate from strontium
  carbonate [4, p. 32]. Flow and strontium content are **OPEN**.
- **Tailings of A.** Soluble strontium and flotation reagents in the water are **OPEN**.

## Open points

1. **Yield of one named black-ash plant**, with the assays of feed, product and residue, and its
   precipitating agent. The 80% is old and generic.
2. **Barium removal:** method, reagent, strontium loss and sludge.
3. **Kiln fuel, coke rate and calcine analysis.** All energy values above are calculated.
4. **Electricity, steam and fresh water** for A and B.
5. **A matched open data set for A.** Bureau of Mines Report of Investigations 4018 holds the ore assay and
   reagent doses of the pilot run. No free copy was found.
6. **Sour-gas composition** and the sulfur recovery that fits 6 t/d.
7. **Prices** of carbonate, sodium sulfate, sodium sulfide and sulfur for the allocation rule.
8. **Product limits** by end use, agreed with a buyer.
9. **Conflicting history.** One Canadian report says the plant at Point Edward, Nova Scotia, used black ash
   [19, p. 11]. The 1987 study, with former staff on the team, says it converted with soda ash and calcined the
   carbonate [9, scan pp. 18 and 72]. It is not used here as a black-ash reference.

**Next bounded deliverable:** a block flow diagram with a stream table for steps 1–5 of B, closing Sr, Ba, S
and C. Agree the barium limit and the CO₂ source first. No process folder before that has been reviewed.

## Source register

Only facts and numbers are restated, in our own form. No text, table or figure was copied. "Check only" means that
no value in the base case depends on the source.

| No. | Source | Read | Reuse terms |
|---:|---|---|---|
| 1 | US Bureau of Mines, [Strontium: A Materials Survey, Information Circular 7933](https://archive.org/details/pub_usgov-bmines-information-circular_7933) | pp. 24–26; p. 26 on the page image | US Government work |
| 2 | Mesa et al. (2025), [Strontium minerals as critical raw materials](https://doi.org/10.1016/j.mineng.2024.109065), Minerals Engineering 220, 109065 | pp. 7–11 | CC BY 4.0 |
| 3 | US Bureau of Mines (1989), [Strontium: Uses, Supply, and Technology, Information Circular 9213](https://archive.org/details/strontiumusessup00ober) | pp. 5–10 | US Government work |
| 4 | US EPA (2000), [Barium Carbonate Listing Background Document](https://archive.epa.gov/epawaste/hazard/web/pdf/barium.pdf) | pp. 15–25, 32–33 | US Government work. **Barium line, used as an analogue** |
| 5 | USGS (2026), [Mineral Commodity Summaries, Strontium](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-strontium.pdf) | Both pages | US public domain. Estimates |
| 6 | Kandelium (2026), [Tradition meets transformation](https://www.kandelium.com/fileadmin/Sustainability_Safety/Kandelium_Tradition_meets_transformation_2026_Englisch.pdf) | p. 9 | No open licence. Route only, no numbers used |
| 7 | [US 4,666,688](https://patents.google.com/patent/US4666688A/en), strontium carbonate from low-grade ore, 1987 | cols. 3–6 | US patent |
| 8 | [US 3,714,329](https://patents.google.com/patent/US3714329A/en), strontium carbonate from sulfide and soda ash, 1973 | cols. 1–4 | US patent |
| 9 | Chromasco (1987), [A Study of the MacRae Celestite Deposit](https://archive.org/details/micro_IA40243213_1604), for Energy, Mines and Resources Canada | Scan pp. 11–18, 72, 123–137, 147–152 | Canadian government contract report, no open licence found. **Check only** |
| 10 | Gowda et al. (2025), [Sustainability Assessment of Celestine Production](https://doi.org/10.1080/08827508.2025.2529826) | In full | CC BY-NC-ND 4.0. **Check only**: two site facts |
| 11 | [Sustainable Reduction of Strontium Sulfate Using Bioethanol](https://doi.org/10.3390/reactions6020028), Reactions 6 (2025) 28 | p. 12 | CC BY 4.0 |
| 12 | [US 1,723,138](https://patents.google.com/patent/US1723138A/en), black ash from barytes, 1929 | In full | US patent. **Check only** |
| 13 | US National Bureau of Standards, [Technical Note 270-6](https://nvlpubs.nist.gov/nistpubs/Legacy/TN/nbstechnicalnote270-6.pdf) | pp. 65 and 70, on page images | US Government work |
| 14 | US National Bureau of Standards, [Technical Note 270-3](https://nvlpubs.nist.gov/nistpubs/Legacy/TN/nbstechnicalnote270-3.pdf) | pp. 13, 47 and 106, on page images | US Government work |
| 15 | [Decarbonization of the strontium carbonate black ash reduction process](https://hdl.handle.net/11285/705427), thesis, 2025 | Abstract | CC BY-NC-ND. **Check only** |
| 16 | US EPA, [Strontium, mineral processing sector report](https://archive.epa.gov/epawaste/nonhaz/industrial/special/web/pdf/id4-str.pdf) | In full | US Government work |
| 17 | [29 CFR 1910.119, Appendix A](https://www.ecfr.gov/current/title-29/section-1910.119) | H₂S entry | US Government work |
| 18 | [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000) | H₂S entry in Table Z-2 | US Government work |
| 19 | CANMET (1988), [Summary Report No. 2: Celestite, 88-3E](https://archive.org/details/micro_IA40243220_1311) | Lake Enon and conversion sections | Canadian Crown copyright. History only, no numbers used |
| 20 | [`chemicals` 1.5.2](https://github.com/CalebBell/chemicals), periodic table module | Atomic masses | MIT |
| 21 | Ullmann's, [Strontium and Strontium Compounds](https://doi.org/10.1002/14356007.a25_321) | Not read here, scope note in #802 only | Licensed. Discovery pointer, no data used |

Chinese producers' reports named in #802 are not used for numbers, because their reuse terms are not stated.
