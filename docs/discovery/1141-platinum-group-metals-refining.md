---
stage: design-brief/v1
issue: 1141
author: claude
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
acceptance:
  brief:
    document: 1141-platinum-group-metals-refining.md
    issue: 1141
    author: claude
  sha256: e91e8b3f0f7ae9feb9f3e9c03dce65b1c63ac167bdd0b59f63b1b26616201e97
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product sets 1 kg of refined six-metal basket; Reference balance uses one operator's
          2025 year, 1.20 Mt concentrate smelted and 4.1 million oz (127.5 t) refined, toll work included.
      feeds:
        state: present
        evidence: Reference balance gives 9,410 kg concentrate and 1,647 kg furnace matte per kg of basket;
          Boundary lists flux, coal, coke, oxygen, acids, chlorine and extractants. Concentrate grade
          (106 g/t estimated) and reagent amounts are OPEN.
      product_grade_state:
        state: present
        evidence: Product table gives the basket as 45.6% platinum, 31.2% palladium, 6.1% rhodium and
          17.1% other metals, with platinum and palladium at 99.99% and rhodium at least 99.95%; other
          purities are OPEN.
      route:
        state: present
        evidence: Routes selects matte smelting, continuous converting, slow cooling with magnetic separation,
          base-metal leaching and solvent extraction; four other primary routes and spent catalysts are
          set aside.
      boundary:
        state: present
        evidence: Boundary runs in eight steps from drying wet concentrate to the precious metals refinery,
          with slag treatment and effluent inside; mining, flotation, concentrate transport and making
          salts or catalysts are outside.
      assumptions:
        state: present
        evidence: 'Marked in place: recoveries combined from different companies, toll metal treated as
          smelted in the same concentrate, limestone at 10%, plant figures read as Scope 1 and 2, and
          all burdens charged to the basket.'
      comparison:
        state: present
        evidence: Cross-check and Energy compare with Marikana's monthly flows (gap of 26 to 36%), furnace
          energy of 700 to 850 kWh/t and a thesis water footprint of 1.20 m³/kg against 1.3; Existing
          screening data quotes 12,500 and 36,828 kg CO₂e/kg platinum.
      target:
        state: present
        evidence: Thin. Priority says the stage data allow a screening model of the chain and asks for
          a concentrate entry; Open points adds a steady-state precious-metal balance to produce.
    consistency:
      confirmed: true
      evidence: 'Ran the brief''s own script: basket shares, 211,400 oz surplus, 4.6% output gap, all
        per-kilogram flows, 67.5 GJ, 14.6 t CO₂e and 16.2 m³, the grade cases, 17.5% matte fall, the Marikana
        chain, sulfur, prices and the mass and value shares all reproduce the text. Product, chain, boundary
        and balance describe the same operator. The figures do not close on metal in against out; the
        brief states each gap and adjusts nothing.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [1] every throughput, energy, emission, water and purity value used; [2] refined,
        toll and received metal, nickel and copper; [3] grades, recoveries, Table VII, slow cooling, sulfur
        split and oxygen plant; [4] Marikana capacities and recoveries; [6] matte grade, lime and ruthenium
        loss; [7], [13], [14] prices and output; [9] dry feed and 2% coke; [11] 19.73 million GJ, 4.32
        Mt and 87%; [12] the abstract''s water values; [15], [17] and [18]. Unread: [5], [8], [16] (robots.txt)
        and [10] (rate limit). [6]''s Tables I and V are not in the page text, so 260 g/t, 5.3% sulfur
        and the nickel and copper contents are unchecked.'
    open:
    - 'The brief asks to settle first the concentrate grade and composition, a steady-state precious-metal
      balance with recovery per metal, and the allocation of shared smelting steps. The grade sets every
      smelting burden and is only bounded at 106 to 123 g/t, or 150 g/t historically. Needed: an operator
      figure, or a person''s choice of a design grade and recovery.'
    - 'Sources not confirmed. [5] (Metals 2018 review, robots.txt) carries the selected solvent-extraction
      scheme, refinery feed grade and route comparison; [8] (Minerals 2017, robots.txt) the coal-heated
      drying and energy shares by stage; [10] (EP 0049567, host rate limit) the worked extraction sequence;
      [16] (Materials 2026, robots.txt) the catalyst variant. Tables I and V of [6] were not in the text.
      Needed: a reading of [5] Table 2 first.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - A concentrate entry for mining and flotation has to come before any cradle-to-gate result.
    - Reagent amounts, extraction stages, speciation and energy by carrier belong to process design.
    - Sulfur capture, slag, effluent and the hazard study for chlorine and volatile oxides follow later.
---
# Platinum group metals from flotation concentrate

**Unreviewed discovery brief** for
[#1141](https://github.com/ChemE-as-Code/process-library/issues/1141) under tracker
[#174](https://github.com/ChemE-as-Code/process-library/issues/174). Priority P3. No process ID is
reserved. Calculation maturity and review: **not assessed**.

**Recommendation: one primary chain, with a basket of refined metals as the product.** Flotation concentrate is smelted to
matte, the matte is converted, base metals are leached out, and the precious metals are separated by solvent extraction. Recovery from
spent car catalysts is a named variant without a balance here.

What the evidence supports:

- **Throughput and energy per stage: usable for screening.** One operator, Valterra Platinum (formerly Anglo American Platinum),
  publishes both for its smelters, base metals refinery and precious metals refinery [1].
- **Precious-metal balance: does not close.** The operator refined 211,400 oz more than it received in 2025, because it drew down
  stocks [1, 2]. No recovery can be derived from its figures.
- **Stage recoveries: from other sources.** A review gives ranges [3], and a second operator gives averages for its two refineries [4].
- **Reagents, sulfur capture and the split of the energy by carrier: OPEN.**

Numbers in brackets point to the [sources](#sources). *Calculated* values come from the [script](#calculation), **ASSUMED** marks our own
choices, and **OPEN** marks a gap. t is a metric tonne, oz a troy ounce (31.103 g).

**Metal groups:** 4E is Pt, Pd, Rh and Au. 6E adds Ru and Ir. Osmium is not reported by either operator.

## Product

**Functional unit: 1 kg of refined 6E basket at the refinery gate**, in the proportions Valterra refined on its own account in 2025
[2, production table]:

| Metal | Refined, thousand oz | Share of basket | Purity stated |
|---|---:|---:|---|
| Platinum | 1,556.0 | 45.6% | 99.99% [1, p. 90] |
| Palladium | 1,065.3 | 31.2% | 99.99% [1, p. 90] |
| Rhodium | 208.2 | 6.1% | At least 99.95% [1, p. 90] |
| Ruthenium, iridium and gold together | 582.5 | 17.1% | Gold leaves semi-refined [1, p. 90]; split and other purities **OPEN** |
| **Total** | **3,412.0** | **100%** | |

**Why a basket:** the metals share every step up to the last refinery. A figure for "1 kg of platinum" exists only after an
[allocation](#co-products-and-allocation), which this brief does not choose.

**Leaving with the basket:** nickel cathode, copper cathode, cobalt sulfate, sodium sulfate [1, p. 87] and sulfuric acid [1, p. 85].

## Routes and industrial evidence

| Route | Main features | Evidence | Decision |
|---|---|---|---|
| **Matte smelting, slow cooling, solvent extraction** | Electric furnaces, continuous converting with an acid plant, magnetic separation of a precious-metal alloy, then solvent extraction | Valterra [1, pp. 85–90; 5, Table 2] | **Selected** |
| Matte smelting, whole-matte leach, precipitation | Batch converters, granulated matte, all of it leached; metals separated by precipitation | Marikana smelter and base metal refinery, Brakpan precious metal refinery [4, p. 35; 5, Table 2; 6] | Alternative; used here for recoveries |
| Matte smelting, ion exchange | As above, with ion exchange for palladium | Impala [5, Table 2] | Alternative |
| Hydrometallurgy without a smelter, such as the Kell process | Pressure oxidation, roasting, chlorination | Tested on several concentrates; the review notes a lack of industrial reference [5, sections 6 and 7] | Not selected |
| By-product of nickel and copper refining | Metals end in anode slimes or leach residues | About one third of output comes from nickel mining [5, section 2] | Belongs to the [nickel](786-primary-nickel.md) and [copper](777-primary-copper-smelting.md) chains |
| Secondary: spent car catalysts | See [below](#variant-spent-car-catalysts) | Industrial | Variant |

**Why this chain:** it is the only one for which we found throughput and energy for all three plants in the same year, and it uses the solvent
extraction the issue asks for.

**Scale.** South Africa mined an estimated 120 t of platinum in 2025 out of a world total of 170 t [7, p. 2]. Valterra states that 30% of global primary
production goes through its refinery [1, p. 89].

**What ties the site to the route.** The review assigns solvent extraction to "Anglo Platinum" and dates from 2018 [5, Table 2]. That Valterra's refinery still works
this way is **our inference** from the change of company name; the 2025 report does not name the separation method.

## Boundary

**Inside**

1. **Drying** of wet concentrate to below 0.5% water in flash dryers, heated with coal [8, sections 3.3 and 4.1].
2. **Smelting** in electric furnaces with a lime or limestone flux. Matte sinks and slag floats.
3. **Converting.** Iron and sulfur are oxidised. Slag goes to a slag-cleaning furnace, which gets coke equal to about 2% of the slag
   [9, p. 14].
4. **Sulfur capture** in the converter's acid plant [1, p. 85].
5. **Slow cooling and magnetic separation.** The matte cools for about five days, and at least about 95% of the platinum group metals collect in a small magnetic
   alloy fraction [3, p. 21].
6. **Base metals refinery.** The magnetic fraction is upgraded in three leaching stages. The rest goes to nickel and copper electrowinning
   and to cobalt and sodium sulfate [1, p. 88].
7. **Precious metals refinery**, see [below](#precious-metals-refinery).
8. **Slag milling and flotation**, off-gas cleaning, scrubbers and effluent treatment up to the discharge point.

**Entering:** wet concentrate, flux, silica, coal, coke, oxygen, electricity, steam, sulfuric acid, hydrochloric acid, chlorine, sodium bromate or chlorate,
extractants, ammonia, ammonium chloride, water.

**Leaving:** the basket, base-metal products, sulfuric acid, furnace slag, slag tailings, stack gas, effluent, hazardous solid waste.

**Outside:** mining, milling and flotation; transport of concentrate; making of salts, catalysts or alloys; steam raising.

**The concentrate is the main omission.** For Southern Africa, mining and concentrating take 34% and 26% of the energy, against 28% for smelting and
12% for refining [8, section 4.1]. A cradle-to-gate result needs a concentrate entry first. None exists in the library.

## Reference balance

**Basis: Valterra, calendar year 2025**, divided by **4.1 million oz of total refined output, toll work included** [1, p. 90], which is 127.5 t.

| Stream | Year 2025 | Per kg of basket |
|---|---:|---:|
| Concentrate smelted | 1.20 Mt [1, p. 85] | 9,410 kg |
| All material smelted, with residues and converter slag | 1.35 Mt [1, p. 85] | 10,590 kg |
| Furnace matte to the converter | 210,078 t [1, p. 86] | 1,647 kg |
| Converter matte | **OPEN** | **OPEN** |
| Nickel | 23,700 t [1, p. 88] | 186 kg |
| Copper cathode | 12,300 t [1, p. 88] | 96 kg |
| All base metals | 36,100 t [1, p. 88] | 283 kg |
| **Refined 6E basket** | **127.5 t** | **1 kg** |
| Sulfuric acid, slag, cobalt sulfate, sodium sulfate | **OPEN** | **OPEN** |

The per-kilogram column is *calculated*. It describes one year with stock changes, **not a steady state**.

**Matte fall check.** 210,078 t over 1.20 Mt of concentrate is 17.5%. The review lists 15% and 22% for the same operator's furnaces in 2005 [3, Table VII]. The
result is plausible, although some of the matte comes from recycled slag.

### Where the balance opens

| Question | Figures | Gap |
|---|---|---|
| Metal received against metal refined, own account | 3,200,600 oz in concentrate [2]; 3,412,000 oz refined [2] | **211,400 oz (6.6%) more out than in.** The operator names a release of stocks [1, p. 89] |
| Total refined output | 4.1 million oz [1, p. 90]; 3,412.0 + 875.2 = 4,287.2 thousand oz [2] | **4.6%.** Unexplained. The toll figure covers 4E only, so counting all metals would widen it. The refinery's own intensities (0.130 GJ and 0.041 m³ per oz [1, p. 89]) imply 4.05 and 4.10 million oz, which supports the lower figure |
| Copper | 12,300 t of cathode [1, p. 88]; 15,241 t refined [2] | **2,941 t.** Unexplained; other copper products would fit |
| Nickel | 23,700 t [1, p. 88]; 23,893 t [2] | 193 t |
| Tonnes behind the smelter energy intensity | 5,382,241 GJ at 4.23 GJ/t means 1.27 Mt; the report shows 1.20 and 1.35 Mt [1, p. 85] | About 6% either way |

**No recovery was adjusted to hide these gaps.** With 4,287.2 thousand oz as the divisor, every value per kilogram falls by 4.4%.

### Grades

| Stage | Precious metals | Source |
|---|---|---|
| Ore | 5 g/t; 3 to 10 g/t for the main reefs | [3, p. 8; 8, section 3] |
| Concentrate | 100 to 400 g/t | [3, p. 8] |
| Converter matte | About 0.2% | [3, p. 8] |
| Concentrate to the solvent-extraction refinery | 30 to 50% | [5, Table 2] |

### Recoveries

| Stage | Recovery | Source |
|---|---|---|
| Concentrator (outside) | About 85% | [3, p. 8]; 80 to 88% at four Marikana underground plants [4, p. 34] |
| Smelting and converting | 95 to 98% | [3, p. 8] |
| Base metal refinery | 97%, three-year average | Marikana [4, p. 35] |
| Precious metal refinery | 98%, three-year average | Marikana [4, p. 35]; the review says 99% for refining [3, p. 8] |
| **All three stages** | **90 to 93%** | *Calculated*: 0.95 or 0.98 × 0.97 × 0.98 |

- **Marikana reports 104% for its smelter,** which it explains by old material treated during clean-ups [4, p. 35]. We do not use that value.
- **Combining recoveries from different companies is our choice (ASSUMED).** Valterra's own values are **OPEN**.
- **They apply to the precious metals as a group.** Recovery per metal is **OPEN**. Ruthenium and osmium are partly lost as volatile oxides in the
  converter [6].

### What concentrate grade follows

| Case | Concentrate per kg of basket | Grade needed |
|---|---:|---:|
| Valterra 2025, 4.1 million oz, recovery 90 to 93% | 9,410 kg | 114 to 118 g/t |
| The same with 4,287.2 thousand oz | 9,000 kg | 119 to 123 g/t |
| Metal received, own account plus toll output: 4,075.8 thousand oz [2] in 1.20 Mt | | 106 g/t, no recovery needed |
| Grade of 150 g/t, as listed for Waterval in 2005 [3, Table VII], recovery 91.7% | 7,270 kg | 150 g/t |

All *calculated*. Because 2025 output includes stock, the first two rows overstate the grade. **The third row is the better estimate: about 106 g/t.** It rests on three choices of ours
(**ASSUMED**): the toll material was smelted as part of the 1.20 Mt, its 4E output stands for the metal received, and concentrate received equals concentrate smelted. The measured grade is
**OPEN**. It sets every smelting burden per kilogram, so it is the first number to find.

### Cross-check: Marikana

| Step | Achieved, t per month [4, p. 35] | Precious metals, t per month (*calculated*) |
|---|---:|---:|
| Concentrate to smelter | 11,689 | 3.0, at the 260 g/t of a typical blend in 2011 [6, Table I] |
| Matte to base metal refinery | 370 | 1.9 to 3.0, at 0.5 to 0.8% [6] |
| Concentrate to precious metal refinery | 3 | 2.0 to 2.3, at 65 to 75% [5, Table 2; 6] |

**The first and last rows differ by 0.8 to 1.1 t per month, about 26 to 36%.** Losses cannot explain that. The likely reason is a leaner blend today than in 2011: a grade of about 180 to 205 g/t would close
the chain. The refinery figure is also rounded to one digit. This check supports the order of magnitude only.

Nickel and copper show the same pattern: 514 t per month in the 2011 blend (2.8% Ni, 1.6% Cu) against 285 t in the matte (48% Ni, 29% Cu) [6, Tables I and V].

## Precious metals refinery

**Feed and dissolution:** 30 to 50% precious metals, dissolved in hydrochloric acid and chlorine at 120 °C and 4 bar [5, Table 2].

| Order | Metal | Method at Anglo Platinum [5, Table 2] | Method in a Matthey patent example [10] |
|---:|---|---|---|
| 1 | Gold | Methyl isobutyl ketone, then oxalic acid | Dibutyl carbitol, two stages; then oxalic acid at 70 °C |
| 2 | Palladium | Hydroxyoxime; stripped with ammonia | Dioctyl sulfide, 20% by volume, one stage; stripped with ammonia |
| 3 | Platinum | Tri-n-octylamine; stripped with hydrochloric acid; precipitated with ammonium chloride | Tributyl phosphate, 40% by volume, three stages; the same finish |
| 4 | Ruthenium | Distilled as oxide with sodium chlorate and bromate | **Removed first**, with sodium bromate at 80 °C |
| 5 | Iridium | Solvent extraction with an amide | Tributyl phosphate, three stages, after oxidation with chlorine |
| 6 | Rhodium | Ion exchange, then precipitation with an amine | Reduced with formic acid at 90 °C to crude metal |

- **Use the left column for the flowsheet.** The patent serves as a worked example with stages and phase ratios; it is a different set of extractants.
- **The order matters.** The patent shows that leaving ruthenium and osmium in solution brought 320 ppm of osmium into the platinum [10].
- **Final step:** the ammonium salts are ignited to metal. The off-gas carries ammonium chloride and hydrogen chloride and needs a scrubber.
- **OPEN:** number of stages, first-pass yields, internal recycle, and all reagent quantities of the real plant.

## Energy, emissions and water

Per kg of basket, *calculated* from [1, pp. 85, 87, 89] with 127.5 t of output:

| Plant | Energy, GJ | Greenhouse gases, t CO2e | Potable water, m³ |
|---|---:|---:|---:|
| Smelters and converter | 42.2 | 10.6 | 5.8, without the converter plant |
| Base metals refinery | 21.2 | 3.4 | 9.0 |
| Precious metals refinery | 4.1 | 0.6 | 1.3 |
| **Sum** | **67.5** | **14.6** | **16.2** |
| Whole company, mines included | 155 [11] | 33.9 [11] | |

- **All of it is charged to the basket here.** Nickel, copper and acid carry nothing yet. These are plant totals divided by output, not product footprints.
- **Not a full account.** The company totals are Scope 1 and 2, and the plant figures are read the same way (**ASSUMED**). Reagents are missing.
- **The company row is not a cradle-to-gate figure either.** The output includes metal from purchased and toll concentrate, mined by others.
- **The split into electricity, coal and steam per plant is OPEN.** Company-wide, 87% of the emissions come from purchased electricity [11].
- **Furnace check:** smelters and converter use 5,382,241 GJ for 1.20 Mt of concentrate, or about 1,250 kWh per tonne, for everything. The furnaces alone took 700 to 850 kWh per tonne of concentrate in 2005 [3, Table VII]. The rest is
  drying, converting and services, which is plausible.
- **Water check:** a thesis calculated a water footprint of 1.20 m³ per kg of metal, from 49,086 m³ a year, at an unnamed South African precious metals refinery [12, p. 89]. That implies about 41 t of
  metal a year, a third of Valterra's output. The value is close to ours, but it counts water lost and evaporated, not water bought.

**Sulfur.** In the older layout, 60% of the sulfur left in converter gas, 20% in furnace gas, 15% in converter matte and 5% in slag [3, p. 11]. With the 5.3% sulfur of the Marikana
blend [6, Table I], 9,410 kg of concentrate would release 0.8 t of SO2 before capture. **This is an illustration, not a result:** sulfur in Valterra's concentrate, capture and acid output are **OPEN**.

**Flux.** Waterval added limestone at about 10% of the concentrate [3, p. 20]; Marikana adds burnt lime at 5 to 10% [6]. At 10%, about 0.94 t of limestone per kg of basket (**ASSUMED** to
hold today).

**Hazards are not assessed.** A hazard study must cover:

- **Chlorine.** The operator lists chlorine leaks as a focus at its refinery [1, p. 90].
- **Ruthenium and osmium tetroxides:** volatile, toxic, strong oxidisers.
- **Nitrogen trichloride,** which can form when ammonium salts meet chlorine.
- **Chloroplatinate salts,** which sensitise the airways. They set the dust and mist limits.
- **Molten matte and water,** furnace run-outs, carbon monoxide and SO2.

## Co-products and allocation

[The system model](../system-model.md#2-multi-functionality) asks for subdivision first, then a physical relationship, then the price-ratio rule. **A later entry decides; this brief only shows what is at stake.**

| Metal | Price 2025, estimated | USD per kg (*calculated*) |
|---|---:|---:|
| Rhodium | 5,800 USD/oz [7] | 186,500 |
| Iridium | 4,400 USD/oz [7] | 141,500 |
| Platinum | 1,200 USD/oz [7] | 38,600 |
| Palladium | 1,100 USD/oz [7] | 35,400 |
| Ruthenium | 690 USD/oz [7] | 22,200 |
| Nickel | 15,000 USD/t [13] | 15.0 |
| Copper | 440 US cents/lb [14] | 9.7 |

1. **Subdivide.** The precious metals refinery makes no base metals, and nickel and copper electrowinning serve no precious metal. Drying, smelting, converting and matte separation are shared.
2. **On the shared steps the written rule may turn on the sulfuric acid.** Co-products below 1% of the output mass do not count in the price test, and the basket is at most **0.35%** of the metal mass.
    - **Without the acid,** the test compares nickel with copper, finds a ratio of 1.5 and points to **mass allocation**. This takes cobalt and sodium sulfate as below 1% or as products of later steps (**ASSUMED**).
    - **With the acid** as a co-product above 1%, the ratio of nickel to acid is above 5 unless the acid sells for more than 3 USD/kg. The rule then points to **economic allocation**.
    - **The basket's share of the smelter under either method is OPEN.** It needs the output and price of the acid and of cobalt sulfate, and a curated rule with its reason.

    **Illustration, metals only.** This shows how far the two methods can lie apart. It is **not** the result of the acid case above, because it leaves the acid out.

    | Basket against nickel and copper | Basket | Nickel and copper | Basket share |
    |---|---:|---:|---:|
    | By mass, per kg of basket | 1 kg | 283 kg | 0.35% |
    | By value, per kg of basket | 40,000 USD | 3,700 USD | 91% |

    All *calculated*, on these assumptions of ours (**ASSUMED**):

    - **Left out:** the mass and revenue of sulfuric acid, and the revenue of cobalt sulfate and sodium sulfate. The mass row uses the reported base-metal total, which is about 100 t above nickel plus copper.
    - **Basket value:** platinum, palladium and rhodium only, in the own-account proportions applied to all 4.1 million oz. Ruthenium, iridium and gold count as zero, which understates it.
    - **Prices:** 2025 estimates for refined metal, not values at the point where the shared steps end.

    The two shares differ about 260-fold, **on this metals-only basis alone; do not use it as an allocation factor.** Any left-out co-product revenue *R*, in USD per kg of basket, lowers the value share to 40,000 / (43,700 + *R*).
    Acid mass would lower the mass share too. Neither effect can be put in numbers yet.

3. **Inside the precious metals refinery** the price ratio of rhodium to ruthenium is 8.4, above the limit of 5. That points to **economic allocation**.
4. **Industry practice:** the International Platinum Group Metals Association combines mass and economic allocation [15, p. 2]. A published sector rule may override the hierarchy, but whether this study counts as one is **OPEN**.
5. **Prices move fast.** The annual average rhodium price was 20,254 USD/oz in 2021 and 4,660 in 2024 [7]. Use a multi-year average.

## Existing screening data

`platinum` and `rhodium` in `lci/open/metals-minerals.yaml` carry one flow each: 12,500 and 35,100 kg of CO2 per kg, from Nuss and Eckelman, for the global mix of 2008 with 23% recycled metal.

| Source | Platinum, kg CO2e/kg | Scope |
|---|---:|---|
| Existing activity | 12,500 | Primary and secondary mix, 2008 |
| Industry study [15] | 36,828 | Primary only, 2022 |
| Industry study [15] | 477 | Secondary only, 2022 |

- **The two platinum values differ by a factor of three.** Year, recycled share and allocation differ, so neither disproves the other. The gap is a reason to review the activity; **this brief does not change it.**
- **What a routed entry adds:** separate stages, energy by carrier, sulfur, slag, reagents and water, a visible allocation, and a choice between primary and secondary metal.
- **What it cannot add yet:** the mine and concentrator, which hold more than half of the energy.

## Variant: spent car catalysts

**No balance is given.** The feed, the first steps and the co-products differ. Only the last refinery may be shared.

- **Main route:** plasma smelting at 1,500 to 1,600 °C with an iron collector, about 10% lime and coke. A 2026 review reports collection of 99.3% of palladium, 99.1% of platinum and 97.2% of rhodium, and names
  Johnson Matthey, Heraeus and Sino-Platinum Metals as users [16, section 3.2.4]. These are collection efficiencies, **not** recoveries to refined metal.
- **Known difficulty:** the iron-silicon alloy resists acid, so it is hard to dissolve [16, sections 3.2.4 and 4].
- **Copper collector:** Nippon PGM smelts ground catalyst with copper or its oxide in an electric furnace [17].
- **Laboratory leaching:** 1% hydrogen peroxide in 8 M hydrochloric acid at 65 °C for 3 h, solid to liquid 1:5. Platinum and palladium were then separated on a supported ionic liquid and stripped with thiourea at a combined purity of 99% [18].
  Rhodium recovery and scale-up are **OPEN**.
- **Size:** about 140 t of palladium and platinum were recovered from scrap worldwide in 2025. US car catalysts gave about 50 t of palladium and 8.6 t of platinum [7, p. 1].
- **Link:** the [catalytic converter brief](857-automotive-catalytic-converter.md) would buy these metals and return its waste.

## Library links

| Input or output | Library source | Fit |
|---|---|---|
| Flotation concentrate | **None** | **OPEN**; needed for any cradle-to-gate result |
| Chlorine | `chlor-alkali-1` | Exists; quantity **OPEN** |
| Hydrochloric acid | `hydrogen-chloride-1` | Exists; acid strength and quantity **OPEN** |
| Oxygen for the converter | `asu-1` | Exists. In 2005 an oxygen supply of about 237 t/d was built for the smelter [3, p. 22] |
| Lime | `lime-1` | For the burnt-lime case |
| Ammonia solution | `ammonium-hydroxide-1` | For stripping palladium; quantity **OPEN** |
| Sulfuric acid | `sulfuric-acid-1` | Burns sulfur or treats another gas; check before using it as a template for smelter gas |
| Copper electrowinning | `copper-sx-ew-1` | Possible template for the tankhouse |
| Nickel and cobalt | [Primary nickel](786-primary-nickel.md), [cobalt refining](776-cobalt-refining.md) | Related briefs. Avoid counting the same metal twice |
| Extractants (hydroxyoxime, tri-n-octylamine, amide) | Not checked | **OPEN** |

## Open points

1. **Concentrate grade and composition** for Valterra: precious metals, Ni, Cu, S, Cr2O3.
2. **A steady-state precious-metal balance** without stock changes, with recovery per metal.
3. **Converter matte:** tonnes, composition and the size of the magnetic fraction.
4. **Total refined output:** why 4.1 and 4.29 million oz differ.
5. **Reagents** of all three plants, mainly acids, chlorine, ammonia, bromate and extractants.
6. **Energy by carrier** for each plant.
7. **Sulfur:** capture, acid output and stack SO2.
8. **Slag and effluent:** amounts, metals and destination.
9. **Allocation rule and factor** for the shared smelting steps, with output and price of sulfuric acid and cobalt sulfate.
10. **A concentrate entry** for mining and flotation.
11. **Property data:** the refinery is chloride chemistry with several oxidation states per metal. Speciation and extraction equilibria are needed before a rigorous model.

## Priority

**Keep P3.** The stage data allow a screening model of the chain, but not a product footprint. Settle points 1, 2 and 9 first. Build the concentrate entry before replacing the existing screening activities.

## Calculation

```python
# python pgm.py (standard library only)
OZ = 31.1034768e-3                                  # kg per troy ounce
own = {"Pt": 1556.0, "Pd": 1065.3, "Rh": 208.2, "Ru+Ir+Au": 582.5}      # thousand oz, 2025
tot = sum(own.values())
print("own", tot, {k: round(100 * v / tot, 1) for k, v in own.items()})
print("in vs out", 3412.0 - 3200.6, 3412.0 / 3200.6 - 1, "total", (3412.0 + 875.2) / 4100 - 1, 1 - 4100 / 4287.2)

year = {"concentrate, kg": 1.20e9, "smelted, kg": 1.35e9, "furnace matte, kg": 210078e3, "Ni, kg": 23700e3,
        "Cu, kg": 12300e3, "base metals, kg": 36100e3,
        "GJ smelt": 5382241, "GJ BMR": 2703332, "GJ PMR": 526670, "GJ company": 19.73e6,
        "t CO2e smelt": 1351865, "t CO2e BMR": 432488, "t CO2e PMR": 81949, "t CO2e company": 4.32e6,
        "m3 smelt": 744.8e3, "m3 BMR": 1147e3, "m3 PMR": 167.9e3}
for koz in 4100, 4287.2:
    kg = koz * 1e3 * OZ
    print(koz, "koz =", round(kg / 1e3, 1), "t", {k: round(v / kg, 2) for k, v in year.items()})
    for smelt in .95, .98:
        r = smelt * .97 * .98
        print("  recovery", round(r, 3), "grade needed, g/t", round(kg * 1e3 / 1.20e6 / r, 1))
    for unit in "GJ", "t CO2e", "m3":
        print("  sum", unit, round(sum(year[f"{unit} {p}"] for p in ("smelt", "BMR", "PMR")) / kg, 1))
print("at 150 g/t", 1e6 / 150 * 1e3 / 1e3 / (.965 * .97 * .98), "recovery", .965 * .97 * .98)
print("grade from metal received, g/t", (3200.6 + 875.2) * 1e3 * OZ * 1e3 / 1.20e6)
print("matte fall", 210078 / 1.20e6, "energy base, Mt", 5382241 / 4.23 / 1e6, "kWh/t concentrate", 5382241 / 1.20e6 / 3.6 * 1e3)
print("output implied by intensities, million oz", 526670 / 0.130 / 1e6, 167.9e3 / 0.041 / 1e6, "thesis refinery, t/a", 49086 / 1.20 / 1e3)

# Marikana, t per month
conc, pmr = 11689 * 260e-6, (3 * .65, 3 * .75)
print("Marikana", conc, [370 * g for g in (.005, .008)], pmr, [conc - p for p in pmr], [1 - p / conc for p in pmr])
print("  closing grade, g/t", [p / (.965 * .97) / 11689 * 1e6 for p in pmr])
print("  Ni+Cu", 11689 * .044, 370 * .77)

# Sulfur illustration and flux, per kg of basket
print("SO2, kg", 9410 * .053 * .80 * 64.066 / 32.066, "limestone, kg", 9410 * .10)

# Prices, USD/kg
usd = {m: p / OZ for m, p in dict(Rh=5800, Ir=4400, Pt=1200, Pd=1100, Ru=690).items()}
usd |= {"Ni": 15.0, "Cu": 4.40 / .45359237}
print({m: round(p, 1) for m, p in usd.items()}, "Ni/Cu", usd["Ni"] / usd["Cu"], "Rh/Ru", usd["Rh"] / usd["Ru"])

# Illustration, metals only: sulfuric acid, cobalt sulfate and sodium sulfate carry no revenue here. Not an allocation factor.
kg = 4.1e6 * OZ
mass_share = 1 / (1 + 36100e3 / kg)
pgm3 = sum(own[m] / tot * usd[m] for m in ("Pt", "Pd", "Rh"))       # Ru, Ir and Au count as zero
nicu = (23700e3 * usd["Ni"] + 12300e3 * usd["Cu"]) / kg
value_share = pgm3 / (pgm3 + nicu)
print("metals only, USD/kg basket: Pt+Pd+Rh", pgm3, "Ni+Cu", nicu)
print("metals only, basket share: mass", mass_share, "value", value_share, "ratio", value_share / mass_share)
```

## Sources

Read on 2026-12-30. Facts are restated in our own words; no table, figure or text is copied. **†** marks sources for which no open licence was found: only single facts are cited from
them.

| No. | Source | Used for | Reuse terms |
|---:|---|---|---|
| 1 | Valterra Platinum, *Integrated report 2025*, [Processing assets](https://reports.valterraplatinum.com/25/downloads/vp-iar-2025-processing-assets.pdf). Printed pp. 85–90 | Throughput, energy, emissions, water, products | † Company report |
| 2 | Valterra Platinum, [*Fourth quarter production report, 31 December 2025*](https://www.investegate.co.uk/announcement/rns/valterra-platinum-limited--valt/fourth-quarter-production-report-31-december-2025/9410244). Table of refined production; not audited | Metal received in concentrate, output per metal, toll work, nickel, copper | † Company announcement |
| 3 | R. T. Jones, Mintek, [*An overview of Southern African PGM smelting*](https://www.pyrometallurgy.co.za/Mintek/Files/2005JonesPGMsmelting.pdf), 44th Conference of Metallurgists, Calgary, 2005. Pages of the PDF; Table VII is on p. 18 | Grades, recoveries, furnaces, slow cooling, sulfur split | † Conference paper |
| 4 | Sibanye-Stillwater, [*Mineral Resources and Mineral Reserves 2025*](https://minedocs.com/32/Sibanye-Stillwater-MRR-2025.pdf). Printed pp. 34–35 | Marikana capacities and recoveries | † Company report, copy at MineDocs |
| 5 | P. Sinisalo and M. Lundström, *Refining approaches in the platinum group metal processing value chain*, *Metals* 2018, 8, 203, [doi:10.3390/met8040203](https://doi.org/10.3390/met8040203), read in the [Aalto copy](https://acris.aalto.fi/ws/portalfiles/portal/18975556/CHEM_Sinisalo_Lundstrom_Refining_Approaches_Metals_2018.pdf) | Refinery methods, routes, feed grades | CC BY 4.0 |
| 6 | J. J. Eksteen, B. van Beek and G. A. Bezuidenhout, [*Cracking a hard nut*](https://www.scielo.org.za/j/jsaimm/a/zTpkTtTYDdV9hJPzPP5YWJy/?lang=en), *J. South. Afr. Inst. Min. Metall.* 2011, 111 (10). Company background; smelting and converter sections; Tables I and V | Marikana concentrate, matte, flux | CC BY 4.0, as stated on the page |
| 7 | USGS, [*Mineral Commodity Summaries 2026, Platinum-group metals*](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-platinum-group.pdf) | World output, prices, recycling | US Government work, public domain |
| 8 | B. Buchspies and others, *PGE production in Southern Africa, Part II*, *Minerals* 2017, 7, 225, [doi:10.3390/min7110225](https://www.mdpi.com/2075-163X/7/11/225). Sections 3 to 4.1 | Drying, ore grades, energy by stage | CC BY 4.0 |
| 9 | WSP for Rustenburg Platinum Mines, [*Mortimer smelter, conversion to slag cleaning furnace*](https://www.wsp.com/-/media/service/south-africa/2025-documents/41107629---mortimer-fbar/41107629-mortimer-smelter-bar_final_7aug2025_signed-ts.pdf), basic assessment report NWP/EIA/25/2025, August 2025. Section 3.3.2 | Slag cleaning, coke | † Permit document |
| 10 | Matthey Rustenburg Refiners, [EP 0 049 567 A1](https://patents.google.com/patent/EP0049567A1/en). Example | Worked solvent-extraction sequence | † Patent text, no open licence stated. Google Patents lists the patent as expired, which is not a copyright licence |
| 11 | Valterra Platinum, *Sustainability report 2025*, [Climate](https://reports.valterraplatinum.com/25/downloads/vp-sr-2025-climate.pdf). Sections on energy efficiency and emissions | Company energy and emissions | † Company report |
| 12 | D. Dheda, [*The quantification of water usage in a South African platinum refinery*](https://hdl.handle.net/10539/26470), MSc dissertation, University of the Witwatersrand, 2018. Printed p. 89 | Refinery water | † University repository |
| 13 | USGS, [*Mineral Commodity Summaries 2026, Nickel*](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-nickel.pdf) | Nickel price | US Government work, public domain |
| 14 | USGS, [*Mineral Commodity Summaries 2026, Copper*](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-copper.pdf) | Copper price | US Government work, public domain |
| 15 | International Platinum Group Metals Association, [*The life cycle assessment of platinum group metals, executive summary*](https://www.ipa-news.com/assets/contentimg/sustainability/ipa-lca-3-executive-summary-april-2025-new.pdf), April 2025. Pages 2 and 3 | Comparison of footprints, allocation practice | † Association report. Built on a licensed database: for comparison only, not for `lci/` |
| 16 | M. Liu and others, *Recovery of Platinum Group Metals from Spent Automotive Catalysts: A Review of Processes and Challenges*, *Materials* 2026, 19 (12), 2491, doi:10.3390/ma19122491, [MDPI page](https://www.mdpi.com/1996-1944/19/12/2491) | Iron collector route | CC BY 4.0 |
| 17 | Y. Taninouchi and T. H. Okabe, *Trends of technological development of platinum group metal recycling: solubilization and physical concentration processes*, *Materials Transactions* 2023, 64 (3), [MT-M2022150](https://www.jstage.jst.go.jp/article/matertrans/64/3/64_MT-M2022150/_html/-char/en) | Copper collector route | † Open to read |
| 18 | O. Lanaridi and others, *ACS Sustainable Chem. Eng.* 2021, 9, 375–386, [doi:10.1021/acssuschemeng.0c07384](https://doi.org/10.1021/acssuschemeng.0c07384), read as [PMC7874140](https://pmc.ncbi.nlm.nih.gov/articles/PMC7874140/) | Laboratory leaching | CC BY, as stated in the article |

**Set aside, no values used.** The ProBas and HiQLCD listings named in the issue are leads, not data, and were not opened. The Ullmann chapter was not opened; the hazard list draws on the summary in the issue thread,
and no number comes from it. The technical report summaries filed with the US SEC could not be downloaded.
