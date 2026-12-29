# Antimony: refined metal from stibnite concentrate

**Unreviewed discovery brief for [#852](https://github.com/ChemE-as-Code/process-library/issues/852) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Priority P3. No process ID is reserved. Calculation maturity and review: **not assessed**.

Numbers in parentheses point to the [source register](#source-register). **ASSUMED** marks a value chosen here, **OPEN** a value without a usable source, and *calculated* our own arithmetic. "kg Sb" always means contained antimony.

**Recommended first model:** refined antimony ingot from stibnite flotation concentrate. A blast furnace volatilises the antimony as oxide, a bag filter collects it, and a reverberatory furnace reduces and refines it. Antimony trioxide made from that ingot is a second dataset.

Five findings matter most:

1. **The route is proven at scale.** One Chinese producer is reported at 40,000 t/a by this route (1, §2.1.3).
2. **Each kg Sb brings up to 0.83 kg SO₂** (*calculated*), so sulfur capture belongs inside the boundary.
3. **The coke burden dilutes the SO₂.** At 0.75 kg coke per kg Sb the dry gas holds about 3.8 vol% SO₂ (*calculated*), if the coke burns fully to CO₂ in exactly the air needed. This is a reference case, not a limit: see the [assumptions](#gas-strength). Published values run from below 0.5% to 5%.
4. **Coke sets the energy use.** It supplies almost 80% of an estimated 0.93 t coal equivalent per tonne Sb (*calculated*).
5. **No metered plant balance was found.** The figures come from a review, a design standard, regulatory limits and patents.

## Product and functional unit

| | Reference dataset | Second dataset |
| --- | --- | --- |
| Product | Refined antimony ingot | Antimony trioxide, Sb₂O₃ |
| Grade | At least 99.65 wt% Sb, the basis of the USGS price series (2, note 3) | 99.5 wt%, the top of the 99.2–99.5% commercial range (1, §1.1) |
| Functional unit | **1 kg contained Sb** = 1.0035 kg ingot (*calculated*) | **1 kg product** = 0.831 kg contained Sb (*calculated*) |
| Gate | Cast ingot at the smelter | Bagged powder after the fuming furnace |

The trioxide is the larger flame-retardant product, and the issue comments suggest it as the first boundary. The metal comes first here because the open data describe the metal smelter better, and because the trioxide can be made from its ingot.

## Demonstrated scale

World mine production was about 110,000 t Sb in 2025: China 40,000 t, Russia 32,000 t and Tajikistan 22,000 t (2, p. 2). These are mine figures, not smelter output.

| Route | Demonstrated scale | Verdict |
| --- | --- | --- |
| Blast-furnace volatilisation, then reverberatory reduction and refining | Xikuangshan, China, 40,000 t/a (1, §2.1.3). Described as the main Chinese process in 2008 (3, p. 29) | **Selected** |
| Oxygen-enriched side-blown bath, then reduction | Commercial test unit from 2013, 2.2 m² furnace (1, §2.1.4, Table 6). Current output OPEN | *Variant*, and the preferred improvement because of its richer gas, reported at 10–20% SO₂ (1, Table 6) |
| Volatilising roast in a rotary kiln, then reduction | Industrial, for 15–25% Sb feed (1, §2.1.1). Tonnage OPEN | *Variant* for low-grade feed |
| Cyclone smelting, then reduction | Vinto, Bolivia. Needs at least 60% Sb (1, §2.1.5). Tonnage OPEN | *Variant* for rich feed |
| Sintering and blast-furnace reduction of lead–antimony (jamesonite) concentrate | 33% of Chinese antimony output in 2018, from Guangxi (1, §2.3.1) | *Variant*. It makes lead too, so it needs its own boundary |
| Iron-precipitation smelting | Historical, for feed above 50% Sb. Largely abandoned by 2008 (3, p. 29) | *Rejected* as reference. Stoichiometry kept [below](#reactions) |
| Alkaline sulfide leach and electrowinning | Three US plants in the 1980s (4, pp. 2061–2063). A Chinese 11,000 t/a plant was trialled in 1978 and not continued: 1.1–1.2 t NaOH and 2,857 kWh DC per t cathode (3, p. 30) | *Rejected* as reference, on reagent and power use |
| Trioxide by oxidising the metal | Practised at two of eight US plants in the 1980s (4, p. 2067). Oman lists 20,000 t/a combined metal and trioxide capacity (1, Table 5) | **Selected** for the second dataset |
| By-product antimony from lead smelting | US secondary output 3,500 t in 2025, against 700 t primary (2, p. 1). It leaves mostly as antimonial lead | *Rejected* here. It belongs with lead, [#1063](https://github.com/ChemE-as-Code/process-library/issues/1063) |
| By-product antimony from copper refinery slimes | Commercial: Sumitomo's Niihama refinery, Japan, 150 t/a of antimony **alloy** from mixed copper and lead refinery slimes, published for the 1996 EPD Congress (16, p. 44). Contained Sb, the copper-only share and current output are OPEN ([evidence](#antimony-from-copper-smelting)) | *Rejected* here: a by-product of precious-metal recovery that shares its furnaces with lead slime. See also the [primary copper brief](777-primary-copper-smelting.md) |
| Antimony from copper–silver concentrate, *ahead of* copper smelting | Commercial, now closed: ASARCO's antimony metal plant at El Paso, about 1981–1986, at most about 1,000 t/a ([evidence](#antimony-from-copper-smelting)) | *Rejected* here: a different feed, and the plant is closed |

**Read the 40,000 t/a with care.** It equals the whole USGS estimate for Chinese mining in 2025. It may describe an earlier year, or a smelter that also buys concentrate.

**A US plant for comparison.** US Antimony at Thompson Falls, Montana, was permitted in 2017 with three reduction and six fuming furnaces, all on bag filters (5, p. 10). In 2022 it treated intermediate products from Canada and Mexico (6). It is therefore not a model for sulfide smelting.

### Antimony from copper smelting

Two commercial cases are documented. They recover antimony at different points, and only the first uses a stream from copper refining.

#### Niihama: recovery from refinery slimes

Sumitomo Metal Mining (SMM) describes the precious metals plant at its Niihama copper refinery (16).

| Question | Evidence |
| --- | --- |
| What was the feed? | 1,200 t/a of slime from the Niihama and Toyo copper refineries, plus 400 t/a of slime from the Harima lead refinery (16, p. 44) |
| How is antimony recovered? | An electric furnace smelts the slimes to metal. A volatilising furnace drives off antimony as dust with 70–75% Sb, which bag filters collect. The dust is then reduced to antimony alloy (16, pp. 46–47) |
| How large is it? | **150 t/a of antimony alloy**, stated as annual production (16, p. 44). The year is not given |
| Is it running today? | OPEN. The paper describes the plant up to its 1994 process change |

- **Alloy is not contained antimony.** The paper gives no alloy assay, so contained Sb is OPEN. It is below 150 t/a by the amount of the other metals. The 70–75% is the dust assay, not the alloy assay.
- **The output is not copper-only.** The paper does not split it by feed. Its typical assays are 4.3% Sb in copper slime and 35.0% Sb in lead slime (16, Table I). At the stated tonnages that is about 52 t/a Sb from copper and 140 t/a Sb from lead, or 27% and 73% of the slime antimony (*calculated*, **ASSUMED:** assays and tonnages share the same moisture basis). This is a split of the feed, not of the alloy.
- **The copper share of the alloy may be lower still.** Since February 1994 the roasted copper slime skips the volatilising furnace. Only lead slime and returns with more than 15% Sb and Bi pass through it (16, pp. 50–51). Copper-slime antimony then reaches the alloy only through those returns (our inference).

#### El Paso: recovery ahead of copper smelting

ASARCO ran an antimony plant at El Paso, Texas, on the site of a copper smelter. It treated concentrate, not a smelter or refinery stream.

| Question | Evidence |
| --- | --- |
| Was it commercial? | Yes. The US Bureau of Mines reports some metal from the new plant in 1981 (12, 1981, p. 94) and lists it as a primary producer in 1983, 1984 and 1985 (12, 1983, p. 104; 1984, p. 110; 1985, p. 134). ASARCO announced its indefinite closure on 2 May 1986 (12, 1986, p. 116) |
| What was the feed? | Concentrate from ASARCO's Coeur mine in Idaho (12, 1977, p. 136; 1986, p. 116) |
| How did it work? | ASARCO's patent smelts copper–silver–antimony (tetrahedrite) concentrate with sodium salts, leaches the matte and electrowins the antimony. The copper-bearing residue goes to a copper smelter (13, flowsheet). EPA lists El Paso as an electrowinning plant (14, Exhibit 1). That the plant followed this patent is our inference |
| How large was it? | **No more than about 1,000 t/a.** All US plants together made 539–1,121 short tons of antimony metal a year in 1982–1985, or 490–1,020 t (12, 1986, p. 117; conversion *calculated*). El Paso was only one of them, so its own output was lower; the figure is OPEN |

- **A second source gives 1,100 short tons a year (998 t)** for 1978–1986, and names copper anode sludge as the feed (15, p. 7-1). It cites a trade website. The tonnage nearly equals the best US total for all metal plants, so it looks like a capacity, not an output. The feed contradicts the Bureau of Mines. We use neither.

#### What the two cases show

- Recovery from copper refinery slime is demonstrated commercially, but only mixed with lead refinery slime. A copper-only output is OPEN.
- El Paso shows recovery from copper–silver concentrate. It is no evidence for recovery from smelter dust, slime or electrolyte.
- We found no plant output for antimony recovered from copper smelter dust or refinery electrolyte. Their scale is OPEN.

## Boundary

| Boundary | Content |
| --- | --- |
| Feed | Dry stibnite flotation concentrate at the smelter gate |
| Inside | Briquetting, blast furnace, gas cooling and bag filters, reverberatory reduction and refining, casting, return of foam slag and secondary oxide, SO₂ scrubbing, treatment of arsenic slag |
| Outside | Mining, flotation, gold refining, use of slag and gypsum, making the trioxide |
| Scale | **ASSUMED** 10,000 t/a Sb, above the 5,000 t/a minimum for new Chinese plants (3, p. 30) and below the largest site |
| Operating time | At least 300 d/a (7, §5.1.2). Availability OPEN |

At 10,000 t/a Sb and 300 d/a the furnace treats 78 t/d of concentrate. At the design rate of 25–35 t/(m²·d) (7, §5.3.4) that needs 2.2–3.1 m² of hearth (*calculated*, before slag returns). One furnace is enough, so the scale is credible.

## Reactions

| Step | Balanced equation | Per kg Sb formed, *calculated* |
| --- | --- | --- |
| Volatilising oxidation | 2 Sb₂S₃ + 9 O₂ → 2 Sb₂O₃ + 6 SO₂ | 1.197 kg Sb₂O₃, 0.789 kg SO₂ |
| Reduction, to CO₂ | 2 Sb₂O₃ + 3 C → 4 Sb + 3 CO₂ | 0.074 kg C |
| Reduction, to CO | Sb₂O₃ + 3 C → 2 Sb + 3 CO | 0.148 kg C |
| Arsenic removal | 4 As + 5 O₂ + 6 Na₂CO₃ → 4 Na₃AsO₄ + 6 CO₂ | 2.12 kg Na₂CO₃ per kg As |
| Iron precipitation, variant | Sb₂S₃ + 3 Fe → 2 Sb + 3 FeS | 0.688 kg Fe in, 1.083 kg FeS out |
| Trioxide from metal | 4 Sb + 3 O₂ → 2 Sb₂O₃ | 1.197 kg Sb₂O₃ |

Too much oxygen forms the tetroxide, which does not volatilise and stays behind (1, §2.1.1).

## Antimony balance

**Basis**

- **Concentrate: 45 wt% Sb, ASSUMED**, all as stibnite. The design standard asks for more than 30% (7, §5.3.2), and a pilot plant treated about 46% (1, §2.4.2).
- **Overall recovery: 95%.** This is the Chinese minimum for sulfide concentrate (3, p. 8). The clean-production scheme sets its best class at 96% (8, Table 3). Both are limits, not measurements.
- **Slag: 1.0 wt% Sb, ASSUMED**, below the design maximum of 1.5% (7, §5.3.11).

| Per 1 kg Sb in ingot, *calculated* | kg | kg Sb |
| --- | ---: | ---: |
| Concentrate in | 2.339 | 1.0526 |
| – stibnite | 1.468 | 1.0526 |
| – gangue | 0.871 | 0 |
| Ingot out | 1.0035 | 1.0000 |
| Blast-furnace slag out | 1.620 | 0.0162 |
| Other losses, by difference | OPEN | 0.0364 |

The antimony closes by construction. The 0.036 kg of other losses covers arsenic slag, stack dust and handling; its split is OPEN.

**Sensitivity**

| Concentrate grade | Concentrate, kg | Slag, kg | Coke at 30–40% of concentrate, kg |
| ---: | ---: | ---: | ---: |
| 35% | 3.01 | 2.79 | 0.90–1.20 |
| **45%** | **2.34** | **1.62** | **0.70–0.94** |
| 55% | 1.91 | 0.87 | 0.57–0.77 |

At 90% recovery the 45% case needs 2.47 kg of concentrate, and at 96% it needs 2.31 kg. Grade matters far more than recovery.

**Internal loops**

- Secondary oxide is up to 20% of the oxide fed to reduction (7, §5.11.7) and up to 18% in refining (7, §6.2.8).
- Direct yield in refining may be only 75%, against 98% after returns (7, §6.2.6–6.2.7).
- Antimony in arsenic slag may reach 8% of the refined output (7, §6.2.9). That exceeds the whole 5% loss allowed above, so **the model must recover antimony from this slag**.

## Reductant, fluxes and slag

Per 1 kg Sb in ingot.

| Item | Amount | Basis |
| --- | ---: | --- |
| Coke, blast furnace | **0.75 kg** | Middle of 0.70–0.80 kg stated for Chinese practice (9, background). This is 32% of the concentrate; the design range is 30–40% (7, §5.3.7) |
| Reducing coal, reverberatory furnace | 0.14 kg | Patent description of current practice (10, background) |
| Fuel coal, reverberatory furnace | 0.06 kg | Same source. Looks low for a furnace it calls 15–30% efficient; check it |
| Limestone, as pure CaCO₃ | 0.49 kg | *Calculated* for CaO/SiO₂ = 0.45, from a design range of 0.4–0.5 (7, §5.3.8) |
| Iron ore, as pure Fe₂O₃ | 0.41 kg | *Calculated* for FeO/SiO₂ = 0.6, from 0.4–0.8 (7, §5.3.8, read here as FeO) |
| Slag | 1.62 kg | *Calculated*. **ASSUMED:** gangue is 70% SiO₂ and 30% other oxides, coke has 12% ash, all report to slag |
| Soda ash or caustic soda | 3–5 kg per kg As in crude metal | Design range (7, §6.2.3). Arsenic content OPEN |
| Phosphate | 3–5 kg per kg Pb in crude metal | Design range (7, §6.2.4). Lead content OPEN |
| Stibnite ore for iron removal | 3–5 kg per kg Fe in crude metal | Design range (7, §6.2.2) |

**Check of the reducing coal.** At 75% carbon (**ASSUMED**), 0.14 kg of coal brings 0.105 kg C. That is 1.4 times the need for CO₂ and 0.7 times the need for CO. A mixture of both gases is plausible, so the figure is credible.

**Coke is mainly fuel.** The oxidation itself needs no carbon. The blast furnace burns coke to melt the gangue and keep the oxide in the gas.

**Example for soda.** Crude metal holds 0.3–2% As (1, §4.2). At 1% As and 4 kg soda per kg As, refining takes about 0.04 kg soda per kg Sb.

## Sulfur

Per 1 kg Sb in ingot, *calculated* from the concentrate assay.

| Item | kg |
| --- | ---: |
| Sulfur in stibnite | 0.416 |
| SO₂ if all of it burns | **0.831** |
| SO₂ emitted at the stricter Chinese class, 6.3 kg/t ingot (8, Table 3) | 0.006 |
| SO₂ captured to reach that class | 0.824 |
| Quicklime for the capture, as CaO at the stoichiometric minimum | 0.72 |
| Gypsum formed, if fully oxidised | 2.22 |

- The stricter class needs **99.2% capture**. The weaker class, 25.2 kg/t, needs 97.0%.
- Each 1 wt% of extra pyrite sulfur in the concentrate adds 0.047 kg SO₂.
- Sulfur retained in slag, matte or oxide is neglected, so 0.831 kg is the upper value for stibnite sulfur.

**Selected abatement: lime scrubbing.** Xikuangshan and Chenzhou Mining are named as users of milk of lime; most Chinese smelters had no treatment in 2008 (3, p. 62). Efficiency at a named plant is OPEN.

**Why not sulfuric acid?** Sources disagree on the gas strength of the blast furnace:

| Source | SO₂ in gas |
| --- | --- |
| Standard background report, emission chapter (3, p. 46) | 3–5%, called usable for acid |
| Same report, abatement chapter (3, p. 62) | Below 3%, called a pollution problem |
| Patent background (9) | 1–2%, and below 0.5% elsewhere in the same text |
| Side-blown bath with 60–70% oxygen (1, Table 6) | 10–20% |

#### Gas strength

**Reference case: 3.8% SO₂** (*calculated*), per kg Sb in ingot, for the gas leaving the charge. It rests on these conditions, **ASSUMED** unless a source is given:

- Coke is 0.75 kg (9, background) with 85% carbon, and all of it burns to CO₂.
- All stibnite sulfur leaves as SO₂ and all antimony as Sb₂O₃. Sulfur in the coke is neglected.
- Combustion air has 20.95% O₂, with no enrichment. It is exactly the amount needed: no excess and no air leaking in.
- The gas is dry. CO₂ from limestone is left out; with 0.49 kg CaCO₃ the result is 3.76%.

The oxygen need is then 19.5 mol for stibnite and 53.1 mol for coke, 72.5 mol in total. The dry gas holds 13.0 mol SO₂, 53.1 mol CO₂ and 273.7 mol N₂.

Changing one assumption at a time gives:

| Change | SO₂ in dry gas, *calculated* |
| --- | ---: |
| Total air 1.5 / 1.9 / 7.5 times the need | 2.5% / 2.0% / 0.5% |
| Half / all of the coke carbon leaves as CO, with air cut to match | 4.5% / 5.4% |
| Coke 0.6 / 0.5 / 0.4 kg | 4.5% / 5.1% / 5.9% |
| Oxygen in the blast 25% / 30% / 60%, same coke | 4.6% / 5.5% / 11.3% |

Air dilution can explain the low published values, and incomplete combustion or less coke the high ones. No source gives the gas flow, so which one applies is OPEN. CO that burns above the charge with extra air brings the gas back towards the reference case.

**What this means for an acid plant.** Oxygen enrichment and lower coke use each raise the gas strength on their own. We found no evidence that acid production needs both, or strictly needs either: source 3 calls 3–5% usable for acid (p. 46). The side-blown bath reports 10–20% SO₂ with 60–70% oxygen and a coal rate of 13–16% (1, Table 6). It changes both at once, so it does not show which one is necessary.

Lime scrubbing stays the reference because no steady, undiluted blast-furnace gas is documented, not because acid is ruled out. The lowest gas strength an acid plant would accept here is OPEN. Full conversion would give 1.27 kg H₂SO₄ per kg Sb (*calculated*).

## Energy

Per tonne Sb in ingot. Coal equivalent (ce) is 29.3 GJ/t.

| Load | Amount | kg ce |
| --- | ---: | ---: |
| Coke | 750 kg | 729 |
| Coal, reverberatory furnace | 200 kg | 143 |
| Electricity, at the regulatory maximum | 460 kWh (3, p. 8) | 57 |
| **Total**, from unrounded values | | **928** |

The conversion factors are the usual Chinese defaults: 0.971 kg ce per kg coke, 0.714 per kg raw coal and 0.123 per kWh (**ASSUMED**, not checked against the standard).

- **Check:** Chinese limits are 1,000 and 1,030 kg ce/t ingot (8, Table 3; 3, p. 8), so the estimate fits. The review gives 1.2 t of coal per t Sb (1, §2.1.7), or about 860 kg ce.
- **Sensitivity:** at 35% coke on concentrate the total is 995 kg ce, close to the limit.
- **Do not use** the review's figure of about 292 kJ/t (1, §2.1.3). It is too small by several orders of magnitude and looks like a unit error.
- Electricity is a ceiling. Metered use, and power for lime scrubbing, are OPEN.
- Direct CO₂ is about **3.0 kg per kg Sb** (*calculated*): 2.34 from coke, 0.48 from coal (65% carbon, **ASSUMED**) and 0.22 from limestone. Refining soda and scrubbing are excluded.

## Second dataset: antimony trioxide

Molten metal is oxidised with air in a fuming furnace at 800–1,300 °C (7, §8.3.8), and the oxide is caught in a bag filter.

| | From ingot (indirect) | From concentrate (direct) |
| --- | ---: | ---: |
| Antimony recovery (3, p. 8) | at least 99% | at least 90% |
| Energy limit, kg ce/t (3, p. 8) | 20 | 1,000 |
| Electricity limit, kWh/t (3, p. 8) | 100 | 450 |
| Antimony in ingot per kg product, *calculated* | 0.840 kg | not applicable |
| Concentrate per kg product at 45% Sb, *calculated* | 1.96 kg | 2.05 kg |
| Energy limit from concentrate, kg ce/t, *calculated* | about 885 | 1,000 |

On these limits the detour through the metal costs neither yield nor energy. This is a comparison of limits, not of plants. The direct product must also meet the arsenic and lead limits without a refining step.

## By-products and residues

These are questions for the dataset author. This brief does not decide them.

| Stream | Question |
| --- | --- |
| Gold and silver | Part of the feed is gold–antimony concentrate. In blast-furnace practice about 10% of the antimony stays as metal to carry the gold (1, §2.1.3). Does the first dataset exclude gold-bearing feed, or allocate by value under [system model §2](../system-model.md#2-multi-functionality)? |
| Blast-furnace slag | Is it a waste or a cement feed? Its leaching behaviour is OPEN |
| Gypsum | Can it be sold with its arsenic and antimony content? If not, it is a waste of 2.2 kg per kg Sb |
| Arsenic slag | Hazardous. After antimony recovery the arsenic must be precipitated and stabilised for landfill (7, §9.3). See the [arsenic trioxide brief](1584-arsenic-trioxide.md) |
| Sulfuric acid | Only if the gas goes to an acid plant instead of lime scrubbing. Is it a co-product or a treatment output? |

No avoided-burden credit is taken in any figure above.

## Emissions and hazards

- Chinese scheme limits for stack gas, stricter class, per t ingot: 189 g Sb, 25.2 g As, 25.2 g Pb and 6.3 kg NOₓ (8, Table 3). They are benchmarks, not inventory data.
- Blast-furnace gas carries about 150–200 g/m³ of dust, because the oxide is the product. Filters bring it to 30 mg/m³ (3, p. 48).
- The EU conclusions for non-ferrous metals require yearly antimony monitoring for lead and tin plants (11, BAT 10). We found no antimony-specific emission level there.
- US pyrometallurgical plants reported no process wastewater in the 1980s (4, p. 2061).
- Antimony trioxide and arsenic trioxide dust are toxic. Keep the furnace top, filters and oxide handling under suction (our engineering judgement).

## Library interfaces

| Item | Relation |
| --- | --- |
| [#1063](https://github.com/ChemE-as-Code/process-library/issues/1063), [secondary lead](../processes/1608-secondary-lead.md) | Own antimonial lead. Softening slag could be a later feed |
| [#997](https://github.com/ChemE-as-Code/process-library/issues/997), `pet-1` | Users of antimony trioxide or antimony catalyst |
| `lime-1`, `hydrated-lime-1`, `soda-ash-1` | Supply scrubbing and refining |
| `asu-1` | Oxygen for the side-blown variant |
| `sulfuric-acid-1` | **Not a direct outlet.** It burns molten sulfur and has no smelter-gas feed |
| [Gold brief](791-gold-recovery-refining.md) | Possible outlet for gold-rich antimony |
| `antimony` in `lci/open/consumables-w7.yaml` | Screening factor of 12.9 kg CO₂-eq/kg for the global mix, cradle to gate. Compare with it later; the 3.0 kg above covers direct smelter CO₂ only |

## Open points

1. One full plant balance: concentrate, coke, fluxes, slag and returns over the same period.
2. A concentrate assay with Sb, S, As, Pb, Fe, SiO₂ and Au.
3. Measured gas flow and SO₂ at the furnace outlet and after the scrubber.
4. Metered electricity and reverberatory fuel.
5. The split of the 0.036 kg Sb of other losses, and recovery from arsenic slag.
6. Current output of oxygen-enriched plants, and of plants that recover antimony from copper smelter or refinery streams. For Niihama, also the alloy assay and the share from copper slime.
7. The current Chinese energy limit. A 2014 standard (GB 21349) exists, but its text and status were not verified.
8. Purchase specifications for ingot and trioxide, with impurity limits.

## Next deliverable

**One block flow diagram with a stream table per kg Sb**, from concentrate to ingot, closing Sb, S, Fe, Ca, C and As with the two oxide returns. Settle point 2 first. Run the blast furnace with lime scrubbing, then the side-blown bath with an acid plant, on the same concentrate. Process ID, acceptance and further stages remain with the maintainers.

## Source register

Read on 2026-12-29. Facts are restated in our own words; no text, table or figure is copied.

| No. | Source | Used for | Reuse |
| ---: | --- | --- | --- |
| 1 | Moosavi-Khoonsari et al., *Processes* 2022, 10(8), 1590, [doi:10.3390/pr10081590](https://doi.org/10.3390/pr10081590) | Routes, scale, recoveries, bath test data | CC BY 4.0 |
| 2 | USGS, [Mineral Commodity Summaries 2026, Antimony](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-antimony.pdf) | Production, price grade | US government work |
| 3 | Chinese environment ministry, [background report to the draft emission standard for tin, antimony and mercury](https://www.mee.gov.cn/gkml/hbb/bgth/200910/W020080402454382699271.pdf), March 2008, in Chinese. Printed page numbers | Practice, limits, gas data | No open licence seen; facts only |
| 4 | US EPA, [Development Document for Nonferrous Metals Manufacturing, Vol. IV](https://19january2021snapshot.epa.gov/sites/static/files/2015-10/documents/nfmm_dd_1989_vol_4.pdf), 1989, Primary Antimony, Section III | US plants and routes | US government work |
| 5 | Montana DEQ, [Air Quality Permit 2973-04](https://deq.mt.gov/Portals/112/Air/AirQuality/Documents/ARMpermits/2973-04.pdf), 8 August 2017, permit analysis. Read from an Internet Archive copy | Thompson Falls equipment | Public record; facts only |
| 6 | USGS, [Minerals Yearbook 2022, Antimony](https://pubs.usgs.gov/myb/vol1/2022/myb1-2022-antimony.pdf), "Primary Smelter" | Thompson Falls feed | US government work |
| 7 | GB 51445-2021, design standard for antimony smelters, in Chinese. Read from a [third-party web copy](http://m.jianbiaoku.com/webarbs/book/159607/4728604.shtml), not checked against the official edition | Design ranges | Facts only |
| 8 | Chinese ministries, [clean-production indicator system for the antimony industry](https://www.cnmn.com.cn/uploadfiles/20160131313271452662007890_3287.pdf), in Chinese | Energy, recovery and emission classes | No open licence seen; facts only |
| 9 | [CN112176202B](https://patents.google.com/patent/CN112176202B/zh), oxygen-enriched side-blown antimony smelting, in Chinese | Coke use and gas strength in current practice | Patent; facts only |
| 10 | [CN112410581B](https://patents.google.com/patent/CN112410581B/zh), China ENFI, metal from antimony oxide powder, in Chinese | Reverberatory coal use | Patent; facts only |
| 11 | [Commission Implementing Decision (EU) 2016/1032](https://eur-lex.europa.eu/eli/dec_impl/2016/1032/oj), read in the [UK copy](https://www.legislation.gov.uk/eudn/2016/1032/data.htm?view=plain) | Monitoring | Facts only |
| 12 | US Bureau of Mines, *Minerals Yearbook*, Vol. I, Metals and Minerals, "Antimony" chapter, editions [1977](https://archive.org/details/pub_usgov-minerals-yearbook_1977_1), [1981](https://archive.org/details/pub_usgov-minerals-yearbook_1981_1), [1983](https://archive.org/details/pub_usgov-minerals-yearbook_1983_1), [1984](https://archive.org/details/pub_usgov-minerals-yearbook_1984_1), [1985](https://archive.org/details/pub_usgov-minerals-yearbook_1985_1) and [1986](https://archive.org/details/pub_usgov-minerals-yearbook_1986_1). Printed page numbers | El Paso operation, feed, closure; US metal output | US government work |
| 13 | [US 3,969,202](https://patents.google.com/patent/US3969202A/en), Albrethsen, Hollander and Wetherill, ASARCO, 13 July 1976 | Process for copper–antimony concentrate | Patent; facts only |
| 14 | US EPA, [Identification and Description of Mineral Processing Sectors and Waste Streams](https://archive.epa.gov/epawaste/nonhaz/industrial/special/web/pdf/part3.pdf), antimony section, Exhibit 1 | Type of plant at El Paso | US government work |
| 15 | Malcolm Pirnie for the Texas Custodial Trust, [Review of ASARCO El Paso Smelting Processes](http://www.recastingthesmelter.com/wp-content/themes/recastingasarco/downloads/site_documents/Review-of-ASARCO-El-Paso-Smelting-Processes-Report-FINAL.pdf), October 2010 | Site history; its tonnage is quoted only to reject it | No open licence seen; facts only |
| 16 | Segawa and Kusakabe, Sumitomo Metal Mining, "Current Operations in SMM's Slime Treatment", in *EPD Congress 1996*, TMS, 1995, pp. 43–52. Read from the [copy hosted by Glencore Technology](https://www.glencoretechnology.com/.rest/api/v1/documents/226791e6a1278f55f5ee76d1e2828e7e/SMMs%20Slime%20Treatment.pdf) | Antimony alloy from copper and lead refinery slimes | Copyright TMS; facts only |

Patent backgrounds argue against the older process, so their figures for it may be unfavourable.

**Not used as evidence:**

- The [DCCEEW substance page](https://www.dcceew.gov.au/environment/protection/npi/substances/antimony-and-compounds) named in the issue did not load. It is listed as emissions context only.
- Montana permit 2973-05 (December 2025) replaces source 5 but could not be downloaded. Check it for the current equipment.
- The full EU reference document for non-ferrous metals and the 2008 EU risk assessment of the trioxide could not be opened.
- The Ullmann article and the HiQLCD listing are pointers in the issue. No value or text from either is used.
