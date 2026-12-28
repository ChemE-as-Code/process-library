# Boric acid from colemanite concentrate

**First model proposed for [#772](https://github.com/ChemE-as-Code/process-library/issues/772)** (tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174)): colemanite concentrate is digested with sulfuric acid in recycled weak liquor, gypsum is filtered off, and boric acid is crystallised by cooling, washed and dried. Refined borax and the other boric acid routes stay as variants. Candidate name `boric-acid-1`; no process ID is reserved. This is an unreviewed brief and maturity is unassessed. Numbers in parentheses such as (1) point to the source register, which also gives the reuse terms. *Calculated* marks our own arithmetic. A design value without a source is **ASSUMED** or **OPEN**.

**In short, per tonne of boric acid:**

- About 1.5 t of concentrate and 0.68 to 0.9 t of sulfuric acid go in; about 1.2 t of gypsum comes out, more than the product itself.
- The reported concentrate use implies a boron recovery near 87%. Where the other 13% goes is not known, and it is the main gap.
- The two boron inventories in the library count the boron only. They show no acid, steam, gypsum or boron loss.

## Three product classes

| Class | What it is | Examples |
| --- | --- | --- |
| Borate concentrate | Ore after crushing, washing and sizing. The mineral is unchanged and gangue remains | Colemanite, ulexite and tincal concentrates (1, Table 1) |
| Refined borate salt | A sodium borate dissolved, cleaned of insolubles and crystallised | Borax decahydrate and pentahydrate; anhydrous borax after dehydration (2, PDF p. 3) |
| Boric acid | H3BO3, made by acidifying a borate. The mineral is destroyed and a sulfate by-product forms | Technical boric acid |

EPA draws the same line for its waste rules: beneficiation ends, and processing begins, where the ore meets the acid (2, section 4). The model needs that line too. A tonne of concentrate, a tonne of borax and a tonne of boric acid hold different amounts of boron and water, so they must never share one "borates" figure.

## Boron and water per kilogram

All values are *calculated* from the formulas with atomic masses in kg/kmol (9): H 1.00794, B 10.811, C 12.0107, O 15.9994, Na 22.98977, S 32.065, Ca 40.078. That gives H2O 18.0153 and B2O3 69.6202.

| Pure compound | Trade formula | Molar mass | B2O3, kg/kg | kg per kg B2O3 |
| --- | --- | ---: | ---: | ---: |
| Colemanite | Ca2B6O11·5H2O | 411.092 | 0.5081 | 1.968 |
| Ulexite | NaCaB5O9·8H2O | 405.240 | 0.4295 | 2.328 |
| Kernite | Na2B4O7·4H2O | 273.280 | 0.5095 | 1.963 |
| Tincal, borax decahydrate | Na2B4O7·10H2O | 381.372 | 0.3651 | 2.739 |
| Borax pentahydrate, nominal | Na2B4O7·5H2O | 291.296 | 0.4780 | 2.092 |
| Borax pentahydrate at 4.67 H2O | Na2B4O7·4.67H2O | 285.351 | 0.4880 | 2.049 |
| Anhydrous borax | Na2B4O7 | 201.219 | 0.6920 | 1.445 |
| **Boric acid** | H3BO3 | 61.833 | **0.5630** | 1.776 |

The trade formula counts all hydrogen as water. The structural formula shows which part is there as H2O molecules, the **molecular crystal water**, and which part is bound as OH groups. Two OH groups give one H2O, and only when the structure breaks down on heating. **Total formula water** is the sum of the two.

| Pure compound | Structural formula | Source | H2O per trade formula: total = molecular + from OH | Total formula water, kg/kg | Molecular crystal water, kg/kg | Water from OH, kg/kg |
| --- | --- | --- | --- | ---: | ---: | ---: |
| Colemanite | CaB3O4(OH)3·H2O, taken twice | 3, p. 37 | 5 = 2 + 3 | 0.2191 | **0.0876** | 0.1315 |
| Ulexite | NaCaB5O6(OH)6·5H2O | 12; 13 | 8 = 5 + 3 | 0.3556 | **0.2223** | 0.1334 |
| Kernite | Na2B4O6(OH)2·3H2O | 12; 14 | 4 = 3 + 1 | 0.2637 | **0.1978** | 0.0659 |
| Tincal, borax decahydrate | Na2[B4O5(OH)4]·8H2O | 12; 15 | 10 = 8 + 2 | 0.4724 | **0.3779** | 0.0945 |
| Borax pentahydrate, nominal | Na2[B4O5(OH)4]·3H2O | 12 | 5 = 3 + 2 | 0.3092 | **0.1855** | 0.1237 |
| Borax pentahydrate at 4.67 H2O | Na6[B4O5(OH)4]3·8H2O, one third | 16 | 4.67 = 2.67 + 2 | 0.2948 | **0.1686** | 0.1263 |
| Anhydrous borax | Na2B4O7 | 17 | 0 | 0 | **0** | 0 |
| **Boric acid** | B(OH)3, a molecular solid | 18 | 1.5 = 0 + 1.5 | 0.4370 | **0** | 0.4370 |

Each mass fraction is *calculated* as the number of H2O times 18.0153, divided by the molar mass in the first table. The last digits may not add up because of rounding. As a check, the ideal compositions printed in (12) for colemanite, ulexite, kernite and the nominal pentahydrate agree with our B2O3 and total formula water to 0.01 percentage points.

Three points on the water columns:

- **Boric acid has no water of crystallisation.** Its hydrogen is all in OH groups. The 0.4370 kg/kg is water that forms only when the acid is fully dehydrated to B2O3. The library should report it as 0 molecular crystal water, with the second number beside it.
- **A mass balance needs the total, a heat balance for calcining needs the split.** Only 40% of the formula water in colemanite is molecular, against 80% in borax decahydrate. One figure called "crystal water" would hide that.
- **"Pentahydrate" may mean 4.67 H2O.** An earlier LCA quoted in (1, p. 2) uses that formula, and a crystal structure study supports it: 14/3 H2O in total, of which 8/3 are molecular (16). The nominal formula with 3 molecular H2O comes from earlier structure work. The B2O3 content differs by 2%, so the dataset must state which formula it uses.

## Route choice

| Route to boric acid | Feed and by-product per tonne, *calculated* for pure minerals | Evidence | Decision |
| --- | --- | --- | --- |
| **Colemanite and sulfuric acid** | 1,108 kg colemanite, 529 kg H2SO4; 928 kg gypsum | Two Turkish plants with conditions (4); consumption figures (1); by-product analyses (3) | **Selected** |
| Kernite and sulfuric acid | 1,105 kg kernite, 397 kg H2SO4; 574 kg Na2SO4, or 1,303 kg if it leaves as the decahydrate | Two EPA descriptions of the plant at Boron, California (2, 5). No reagent, yield or energy figures | Variant 1 |
| Colemanite and sulfur dioxide | Calcium sulfite in place of gypsum | One patent with plant-like flows (6) | Variant 2 |
| Brine, liquid-liquid extraction | Sulfates of sodium and potassium | Searles Lake plant (2, 5) | Variant 3 |
| Acidified refined borax | Sodium sulfate | Named in (2) | Variant 4, downstream of a borax process |

**Reason for the selection.** Only colemanite has operating conditions, consumptions, a feed analysis and by-product analyses in sources that can be read. It is also of industrial size: capacities of 85,000 t/a at Bandırma and 100,000 t/a at Emet are reported as of 2004 (4, p. 6). About 70% of Turkey's borate deposits are colemanite (7). This is a choice for data. It does not claim that the route is cheaper or cleaner.

**Borax is the better second product.** For borax pentahydrate and decahydrate from tincal, (1, Table S2) lists the same kind of data. It uses water in place of acid, so no gypsum or sodium sulfate forms. One trap: the table prints 3.306 t of tincal ore per tonne of concentrate, but its own calculation note gives 1.4375. It should be its own entry, not a grade of this one.

Variant 2 deserves a note. Its example feeds 13,000 lb/h of raw ore and 830 lb/h of sulfur for 4,200 lb/h of dried acid (6, col. 5 l. 30–57). That is 1.14 times the stoichiometric sulfur (*calculated*). The raw ore is given as 18 to 20% B2O3 (6, col. 1 l. 10–12), so the recovery would be 91 to 101% (*calculated*). A value above 100% is impossible, so the range of ore grades does not match these flows at its lower end.

## Basis and boundary

| Item | Basis | Evidence |
| --- | --- | --- |
| Functional unit | 1 t of H3BO3 counted as 100%, equal to 563.0 kg B2O3 | *Calculated* |
| Product grade | Technical, 99.5% | Reported for Bandırma (4, p. 7). Limits for sulfate, chloride, arsenic and iron: **OPEN** |
| Free moisture of the product | Not set | **OPEN**; it is not crystal water and needs its own line |
| Feed | Colemanite concentrate, dry: 43.10% B2O3, 25.77% CaO, 2.09% MgO, 5.84% SiO2, 0.25% As2O3 | Published analysis of Hisarcık (Emet) colemanite, tabulated in (4), Table 5.1.5, p. 59 |
| Feed moisture | Not set | **OPEN** |
| Acid | 93% H2SO4 | Emet (4, p. 7) |
| Capacity | 100,000 t/a | Emet (4, p. 6); as a design basis **ASSUMED** |
| Operating hours, site | Not set | **OPEN** |

**Inside:** grinding of the concentrate, digestion, gypsum filtration and washing, polish filtration, crystallisation, centrifuge, dryer, liquor recycle and purge.

**A separate upstream section:** mining and beneficiation. It ends at the concentrate, which is a product in its own right.

**Outside:** sulfuric acid production, distribution, use, and fused boric oxide.

**The feed grade matters more than the mineral name.** Five analyses of colemanite from the same district range from 34.61 to 43.69% B2O3 (4, p. 59). At the 1.5 t of concentrate reported below, the poorest would bring only 519 kg of B2O3, less than the 563 kg in the product. That sample came from the Emet boric acid plant itself (4, p. 55), so consumption and grade must come from the same plant and period.

## Flowsheet and conditions

Concentrate → grinding → digesters in series → belt filter with wash (**gypsum cake out**) → polish filter → cooling crystallisers → centrifuge with wash → dryer → **boric acid**. Mother liquor and wash water return to the digesters, with a **purge** for magnesium and other soluble impurities.

| Step | Reported | Source |
| --- | --- | --- |
| Feed size | Below 150 µm (Emet) | 4, p. 7 |
| Digestion, Emet | Continuous, five of six stirred reactors in series, 85–88 °C, steam-heated jackets | 4, p. 7 |
| Digestion, Bandırma | Batch, 85–95 °C, 45–60 min, live steam into the slurry | 4, p. 7 |
| Weak liquor to digestion | About 5–6% boric acid | 4, p. 7 |
| Charge ratio | 100 m³ of weak liquor, 4 m³ of sulfuric acid and 16 t of colemanite | 8, p. 1, citing a 1987 review |
| pH | 1.5–1.8 in the first three reactors; 3–4 in the fourth, to remove iron and arsenic | 8, p. 2 |
| Residence time | About 4 h in total | 8, p. 1 |
| Filtration | Horizontal vacuum belt filter with polyelectrolyte, then polish filter (Emet) | 4, pp. 7–8 |
| Crystallisation | Cooling to 40 °C (Bandırma) | 4, p. 7. Emet: **OPEN** |
| Dryer | Product not above 50 °C, to avoid overdrying | 4, p. 4 |

**Extra calcium suppresses impurities.** In laboratory reactors in series, a CaO to sulfate ratio of 1.37 in place of 1.00 left less sulfate and magnesium in solution. Colemanite still dissolved completely at both ratios, but not at 2.17 (4, p. 145). The acid dose is therefore a control variable.

## Stoichiometric balance

Ca2B6O11·5H2O + 2 H2SO4 + 6 H2O → 2 CaSO4·2H2O + 6 H3BO3

Per tonne of H3BO3: 1000 / 61.8330 = 16.1726 kmol, so 2.69543 kmol of colemanite and 5.39086 kmol of acid.

| Component | Molar mass | In, kg | Out, kg |
| --- | ---: | ---: | ---: |
| Colemanite | 411.0916 | 1108.070 | 0 |
| H2SO4, 100% | 98.0785 | 528.728 | 0 |
| Water | 18.0153 | 291.354 | 0 |
| Boric acid | 61.8330 | 0 | 1000.000 |
| Gypsum, CaSO4·2H2O | 172.1712 | 0 | 928.151 |
| **Total** | | **1928.152** | **1928.151** |

Residual **0.001 kg** in the displayed figures, from rounding; zero before rounding. The gypsum carries 194.236 kg of crystal water. The reaction *consumes* 291 kg of liquid water on top of the 243 kg of total formula water in the colemanite, of which 97 kg is molecular crystal water and 146 kg is bound as OH.

## Balance with the reported consumption

The reported plant figure is 1.5 t of concentrate per tonne of boric acid (1, Table S1). Combined with the 43.10% feed, it gives:

1. B2O3 in: 1500 × 0.4310 = 646.5 kg. In the product: 563.0 kg. **Recovery: 87.1%.**
2. Colemanite: 646.5 / (3 × 69.6202) × 411.092 = 1272.5 kg.
3. CaO in: 1500 × 0.2577 = 386.6 kg, of which 347.2 kg belongs to the colemanite. The other 39.4 kg is taken as calcite, 70.3 kg (**ASSUMED**).
4. Acid for all the CaO: 386.55 / 56.0774 × 98.0785 = 676.1 kg.

CaCO3 + H2SO4 + H2O → CaSO4·2H2O + CO2

| Component | In, kg | Out, kg |
| --- | ---: | ---: |
| Colemanite | 1272.480 | 0 |
| Calcite | 70.303 | 0 |
| Other gangue, by difference, inert | 157.217 | 157.217 |
| H2SO4, 100% | 676.070 | 0 |
| Water consumed by reaction | 347.238 | 0 |
| Boric acid, product | 0 | 1000.000 |
| Boric acid, lost | 0 | 148.375 |
| Gypsum | 0 | 1186.802 |
| CO2 from calcite | 0 | 30.913 |
| **Total** | **2523.308** | **2523.307** |

Residual **0.001 kg**, from rounding. **ASSUMED:** complete reaction, inert gangue and a dry feed. The 87.1% pairs a consumption published in 1987 with a feed analysis published in 2000, so it is a plausibility figure and not a measured recovery.

### Do the sources agree?

| Quantity | This balance | Independent figure |
| --- | --- | --- |
| Boron recovery | 87.1% | Rose from 60 to 90% over the years at the former plant in Larderello, Italy, on Turkish colemanite (3, p. 38, citing a 2010 source) |
| Acid, kg per t of product | 676 as 100% | 900, strength not stated (1, Table S1). If it is 93% acid, 837 as 100% |
| Acid per tonne of concentrate | 451 kg | 442 kg from the charge ratio in (8), with 96% acid (8, Table 1) and a density of 1.84 t/m³ (**ASSUMED**) |
| CaO to sulfate, molar | 1.00 by definition | 1.02 for the same charge ratio with this feed |

- **Acid follows the calcium, not the boron.** The stoichiometric 529 kg is too low for a real feed. All the CaO needs 676 kg. The MgO, 31 kg, would take another 76 kg if it dissolved fully. That makes 752 kg, still 85 kg below the 837 kg reading of the reported figure and 148 kg below 900: **OPEN**.
- The charge ratio in (8) comes without a yield. It supports the acid dose, not the recovery.

## Where the boron goes

The balance loses 148.4 kg of boric acid per tonne, or **83.5 kg of B2O3**. The sinks are the filter cake, the purge, dust, and wash water. No source closes this balance.

| B2O3 in gypsum cake | Plant (3, Table 1) | B2O3 lost with the cake here, kg/t | Share of the feed boron |
| ---: | --- | ---: | ---: |
| 2.07% | Larderello | 29 | 4.5% |
| 2.8% | Turkey, 2009 analysis | 40 | 6.1% |
| 7% | Bandırma, 2004 analysis | 107 | 16.6% |

The last two columns are *calculated* for 1,344 kg of gypsum and gangue, with the boron present as boric acid. An analysis of 5.6% would explain the whole loss. The moisture basis of the three analyses may differ, so these are ranges and not a split.

- **Cake washing decides the recovery.** The residual boron at Larderello is boric acid trapped between fine gypsum crystals (3, pp. 38–39). Wash water, crystal size and filter design therefore matter more than reaction conversion.
- **Purge.** Magnesium, sulfate and other soluble salts leave only with a purge, and that purge is saturated with boric acid. Its size is **OPEN**.
- **Beneficiation.** Making 1 t of concentrate takes 1.349 t of ore and leaves 0.349 t of waste (1, Table S1, from annual tonnages at Bigadiç). For 1.5 t, that is 2.02 t of ore and 0.52 t of waste. No matching ore grade is given, so the boron in the tailings is **OPEN**. It is not small in general: a study recovered 83 to 97% of the B2O3 in Bigadiç slime waste with 1 to 6% sulfuric acid at 60 °C, and describes that waste as rich in boron (10, abstract).

**Do not use the refinery waste figures in (1) for gypsum.** They are scaled from borax pentahydrate sludge or taken as concentrate minus product. Neither counts the acid and water bound in gypsum. The sludge figure, 0.917 t, is below the gypsum alone.

## Liquor loop and heat

Solubility of boric acid in water, as mass percent in saturated solution, from a table in (11, Table 1.5) that quotes a handbook: 5.43 at 25 °C, 6.34 at 30 °C, 8.17 at 40 °C, 15.75 at 70 °C, 19.06 at 80 °C and 23.27 at 90 °C. The patent gives 34 g/L as B2O3 at 30 °C (6, col. 1 l. 41–43), or 60 g/L of acid (*calculated*), which is consistent.

*Calculated* from the charge ratio in (8) at complete extraction, with weak liquor at 5.5% and a density of 1.0 t/m³ (**ASSUMED**):

- The hot liquor holds about 16.3% boric acid and would start to crystallise near 72 °C. It must be filtered hot.
- About 8.9 t of hot liquor circulates per tonne of boric acid.
- Cooling to 40 °C would leave 8.17% in solution, more than the 5–6% that returns. Either cooling goes below 30 °C or wash water dilutes the mother liquor. The two values come from different plants, so which applies is **OPEN**.

| Utility per tonne of boric acid | Reported in (1, Table S1) | Comment |
| --- | ---: | --- |
| Steam | 1 t | Pressure not stated |
| Electricity | 130 kWh | No breakdown |
| Fuel oil | 48 | The unit is printed as "km"; read as kg (**ASSUMED**). Its use is not stated |
| Water | 25 t | May include cooling water; not stated |
| Compressed air | 15 m³ | |

These refinery values go back to a Turkish planning report of 1987, not read here. They are the only consumption data found and need a modern check.

**The steam figure is of the right size.** Heating 8.9 t of liquor from 25 to 85 °C takes about 2.0 GJ, with a heat capacity of 3.8 kJ/(kg K) (**ASSUMED**) and no heat recovery. One tonne of steam condensing at 100 °C gives 2.26 GJ (9). Reaction heat, heat recovery, dryer duty and losses are left out: **OPEN**.

**Concentrator**, per tonne of concentrate (1, Table S1): 7.47 kWh of electricity, 0.412 kg of diesel and 4.19 m³ of water, of which 3.10 t is reported as waste water. The electricity and diesel data are from 2001.

## Library fit

Searches on 28 December 2026 covered `processes/`, `coverage.yaml`, `chemicals/`, `lci/` and `docs/discovery/`. No process makes boric acid or borax, and `coverage.yaml` has no entry for either.

| Existing entry | Relation |
| --- | --- |
| `boric-acid-by-its-boron` in `lci/open/feeds-w8c.yaml` | **Would be replaced.** Screening estimate: 0.17484 kg of boron per kg at 1.5 kg CO2 per kg of boron, or 0.262 kg CO2/kg. Climate only |
| `borax-pentahydrate-by-its-boron` in `lci/open/inorganics-gases-fertilisers.yaml` | **Stays** until a borax process exists. Same method: 0.14844 kg of boron, or 0.223 kg CO2/kg. It uses the nominal 5 H2O |
| `boric-acid` and `borax` in `lci/mappings.yaml` | The links that consumers use |
| `sulfuric-acid-1` | **Feed**, delivered at 98.5% |
| [746, boron carbide](746-boron-carbide.md) | **Consumer**; asks whether this issue should come first |
| [747, hexagonal boron nitride](747-boron-nitride.md) | **Consumer** |
| [1592, ferroboron](1592-ferroboron-boron-master-alloys.md) | **Consumer** |
| Borosilicate glasses in `lci/open/glass.yaml`, cellulose insulation in `lci/open/building-products.yaml`, `potassium-borate` for `adiponitrile-1` | **Consumers** |

**What a process would add to the two screening estimates:**

- Both scale one figure by boron content, so boric acid and borax get the same burden per kg of boron. The routes differ: one uses acid and makes gypsum, the other does neither.
- Both state that refining beyond the boundary of their source paper is not counted. Whether acid and steam are partly in that figure is not visible, so a process result must replace the estimate and not be added to it.
- Calcite in the feed releases about 31 kg of CO2 per tonne of boric acid. No current entry shows it.
- Boron and arsenic to water and land become visible. They are zero today.

## Hazards and wastes

**Not assessed.** The sources show:

- Colemanite from the district contains up to 2.00% As2O3 (4, p. 59). A study quoted in (3, p. 39) found over 99% of the arsenic in the gypsum cake.
- Unregulated dumping at Larderello raised boron to about 400 mg/L in a stream and 10 mg/L in wells (3, p. 38).
- At the Californian kernite plant, arsenic, antimony and boron in tailings and gangue exceeded health-based ingestion levels (5, sections 3.2.3 and 3.2.4).

**OPEN:** toxicity classification of boric acid, exposure limits for borate dust, sale or disposal of the gypsum, effluent limits for boron, and materials for hot acidic slurry.

## Sector context

Turkey made an estimated 1.5 million tonnes of refined borates in 2025. The leading US producer makes boric acid from kernite and sodium borate from tincal (7). USGS withholds US production, and it does not total the world because countries report on different bases. That is the trade version of the problem that the B2O3 table above solves.

## Open items

1. **Boron balance:** cake moisture and wash, purge rate, dust, and tailings. Largest effect on yield and on emissions.
2. **Acid use:** 676 to 900 kg/t. Needs the acid strength and the magnesium dissolved.
3. **Utilities:** current steam, power and water, with the fuel oil unit resolved.
4. **Solubility with impurities:** boric acid with magnesium and calcium sulfate, 25 to 90 °C, from a primary source with clear terms.
5. **Water balance:** wash water in, against reaction, cake moisture, dryer and purge.
6. **Product specification** for the technical grade, and feed moisture.
7. **By-product rule:** gypsum as waste or as a co-product. With this arsenic content, waste is the cautious start (**ASSUMED**).

## Next deliverable

A **block flow diagram with a closed boron, calcium, magnesium, sulfate and water balance** per tonne of boric acid, for the colemanite route at 100,000 t/a. Cake wash efficiency and purge rate should be the two free parameters. No 3D work is proposed. Accept it when all three hold:

1. **Balances close.** Boron, calcium, magnesium, sulfate and water each close over the whole boundary.
2. **Cake composition is plausible.** The calculated B2O3 content of the washed gypsum cake, as kg B2O3 per kg of cake, lies within the reported 2 to 7%. The diagram states the cake moisture and gives the content on a dry and a wet basis, because the basis of the reported analyses is not known.
3. **Boron recovery is a result.** Overall recovery, as B2O3 in the product divided by B2O3 in the concentrate, follows from the wash efficiency and the purge rate. It is not set at 87%, and the 2 to 7% range does not apply to it. The 87.1% above is for comparison only.

## Source register

**Numerical sources**

1. Türkbay, Laratte, Çolak, Çoruh and Elevli, [Life Cycle Assessment of Boron Industry from Mining to Refined Products](https://doi.org/10.3390/su14031787), Sustainability 14 (2022) 1787, with Supplementary Tables S1 and S2 and their calculation notes. CC BY 4.0. Only its foreground inputs are used. Its impact results rest on a licensed background database and are not used.
2. US Environmental Protection Agency, [Identification and Description of Mineral Processing Sectors and Waste Streams: Boron](https://archive.epa.gov/epawaste/nonhaz/industrial/special/web/pdf/id4-bor.pdf). Undated copy that cites literature up to 1995. US government work.
3. Pennisi and Orlandi, [Chemical and Mineralogic Characteristics of Borogypsum Produced by Acid Dissolution of Colemanite at Larderello (Italy)](https://doi.org/10.2424/ASTSN.M.2012.26), Atti della Società Toscana di Scienze Naturali, Memorie, Serie A, 117–119 (2012) 37–40. Free to read; no open licence found, so only restated facts are used. The Turkish analyses and the arsenic result are quoted there from other papers, not read here.
4. Yücel Çakal, [Dynamic Behavior of Continuous Flow Stirred Slurry Reactors in Boric Acid Production](https://open.metu.edu.tr/handle/11511/14236), PhD thesis, Middle East Technical University, 2004. Free to read; no open licence found, so only restated facts are used. Printed page numbers. The plant descriptions cite earlier Turkish papers, not read here.
5. US Environmental Protection Agency, [Boric Acid Listing Background Document for the Inorganic Chemical Listing Determination](https://archive.epa.gov/epawaste/hazard/web/pdf/boricacd.pdf), August 2000. US government work.
6. Wiseman (West End Chemical), [US 2,531,182, Process for the manufacture of boric acid](https://patents.google.com/patent/US2531182A/en), 1950. All columns read in the scan. The [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) state that patent text is typically not subject to copyright, except where it carries a notice; none was seen. Its age puts it past its term.
7. US Geological Survey, [Mineral Commodity Summaries 2026, Boron](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-boron.pdf), February 2026. Public domain. Sector context only.
8. Kızıltaş, [The Energy and Exergy Analysis of the Reactor Unit of Boric Acid Production Process with ChemCAD Simulation](https://doi.org/10.36937/ben.2022.4617), Journal of Brilliant Engineering 2 (2022) 4617. All rights reserved; only restated facts are used. Its energy totals are simulation results without a product rate and are not used.
9. C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2: `elements.periodic_table` for atomic masses and `iapws.iapws95_properties` for the latent heat of water, 2.26 MJ/kg at 100 °C. [MIT licence](https://github.com/CalebBell/chemicals/blob/master/LICENSE.txt). The underlying water formulation is IAPWS-95, not read here.
10. Yoğurtcuoğlu, [Recovery of Boron Wastes with Inorganic Acid](https://doi.org/10.18038/estubtda.1209824), Eskişehir Technical University Journal of Science and Technology A 25 (2024) 14–26. OpenAlex lists CC BY; the licence is not printed on the pages read. Laboratory scale.
11. Erdoğdu, [Dissolution of Colemanite and Crystallization of Gypsum during Boric Acid Production in a Batch Reactor](https://open.metu.edu.tr/handle/11511/14151), MSc thesis, Middle East Technical University, 2004. Terms as 4. Its solubility table quotes Seidell's handbook (1965), not read here.
12. Mineral Data Publishing, Handbook of Mineralogy, 2001–2005: [colemanite](https://www.handbookofmineralogy.org/pdfs/colemanite.pdf), [ulexite](https://www.handbookofmineralogy.org/pdfs/ulexite.pdf), [kernite](https://www.handbookofmineralogy.org/pdfs/kernite.pdf), [borax](https://www.handbookofmineralogy.org/pdfs/borax.pdf) and [tincalconite](https://www.handbookofmineralogy.org/pdfs/tincalconite.pdf), the mineral form of the pentahydrate. All rights reserved; only formulas and ideal compositions are used. The colemanite sheet gives only the trade formula.
13. Yamaguchi, Okada, Hasegawa and Kyono, [Thermal decomposition and reversible transformation of ulexite](https://doi.org/10.2465/jmps.250417), Journal of Mineralogical and Petrological Sciences 120 (2025) 250417. OpenAlex lists CC BY-NC-ND; only the formula is used. Abstract read.
14. Gatta, Guastoni, Lotti, Guastella, Fabelo and Fernández-Díaz, [A multi-methodological study of kernite, a mineral commodity of boron](https://doi.org/10.2138/am-2020-7433), American Mineralogist 105 (2020) 1424–1431. X-ray and neutron diffraction. No open licence found; only the formula is used. Abstract read.
15. Gainsford, Kemmitt and Higham, [Redetermination of the borax structure from laboratory X-ray data at 145 K](https://doi.org/10.1107/S1600536808010441), Acta Crystallographica E 64 (2008) i24–i25. OpenAlex lists CC BY. Abstract read.
16. Luck and Wang, [On the nature of tincalconite](https://doi.org/10.2138/am-2002-2-319), American Mineralogist 87 (2002) 350–354. No open licence found; only the formula is used. Abstract read. It names the formula with 3 H2O as the earlier assignment.
17. Nishiyasu and Kyono, [Crystal structures of anhydrous borax α-Na2B4O7 and γ-Na2B4O7](https://doi.org/10.2465/jmps.230112), Journal of Mineralogical and Petrological Sciences 118 (2023) 230112. Only the formula is used. Abstract read.
18. Calistri, Ubaldini, Telloli, Gennerini, Marghella and Gessi, [Exfoliation of Molecular Solids by the Synergy of Ultrasound and Use of Surfactants: A Novel Method Applied to Boric Acid](https://doi.org/10.3390/molecules29143324), Molecules 29 (2024) 3324. Describes H3BO3 as a molecular solid of hydrogen-bonded layers; writing it as B(OH)3 is ours. Abstract read.

Library records at the time of writing: `lci/open/`, `lci/mappings.yaml` and the briefs linked above. Data under CC BY 4.0.

**Not read; they support no value here**

- [Boric Oxide, Boric Acid, and Borates, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a04_263.pub2), the discovery source named in #772. All rights reserved.
- [Impurity Control in Boric Acid Leaching: A Review of Challenges and Strategies](https://doi.org/10.1007/s40831-025-01155-7), 2025, listed as CC BY. The download failed. It is the first source to try for the purge.
- Gönen, Rodene, Panda and Akcil, Techno-economic Analysis of Boric Acid Production from Colemanite Mineral and Sulfuric Acid, 2021, cited in (8).
- The BAFU and LC-Inventories.ch entries for borax and boric acid named in #772. No licensed inventory data were consulted.
