---
stage: design-brief/v1
issue: 1234
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: food processing
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
---
# Ground black pepper from fresh berries (seasonings and spices)

[Issue #1234](https://github.com/ChemE-as-Code/process-library/issues/1234) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
**Unreviewed discovery brief · P3** · no process ID reserved · calculation maturity *not assessed*

**Proposal: model steam-treated ground black pepper (*Piper nigrum*), from fresh threshed berries to bulk powder.**
The chain has two sites: a dryer near the farms, and a factory that cleans, steams and mills.

Per tonne of ground pepper at 11% moisture (*calculated* below):

- **2.9 t of fresh berries** go in, and **1.85 t of water** is evaporated.
- **Drying dominates the heat.** Evaporation alone takes 4.4 GJ. A fuel-heated dryer at an ASSUMED 40% efficiency needs
  11 GJ. Sun drying needs no fuel.
- **Milling electricity is OPEN.** Whole US spice plants use 190–390 kWh/t for everything on site.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated*
marks our arithmetic, and **OPEN** marks what we could not source. Moisture is always a share of the wet mass, and
tonnes are metric.

## Product and basis

| Item | Reference case | Basis |
| --- | --- | --- |
| Functional unit | **1,000 kg of ground black pepper, steam-treated, in bulk before retail packing** | Choice |
| Final moisture | 11.0% | **ASSUMED**, inside the 10–12% reached in practice [1, p. 143]. India allows at most 12.5% in ground pepper [2, PDF p. 27] |
| Particle size | At least 90% through 60 mesh (about 0.25 mm) | One supplier's specification for steam-treated powder [3, p. 1] |
| Fresh berries | 67.5% moisture | Midpoint of 65–70% at harvest [1, p. 140] |
| Dryer throughput | 7,000 kg of fresh berries per batch, dried in 10 h | See [Throughput](#throughput-dryer-and-factory). It is not tied to the factory rate |
| Factory throughput | 1 t/h of ground pepper | **ASSUMED**. Operating hours are **OPEN** |

**Left out:** whole pepper as the final product, white and green pepper, pepper oil and oleoresin, chilli and other
spices, and blended seasonings. Whole pepper is the same chain without the mill.

## Boundary

| Step | Where | Status |
| --- | --- | --- |
| Growing, picking and threshing | **Outside** | A supply gap: no library item covers pepper berries |
| Drying | **Inside** | Mechanical dryer. Sun drying is a separate variant |
| Transport from dryer to factory | **Outside**, to be added as freight | Distance **OPEN** |
| Cleaning and grading | **Inside** | Sieves, air, stone removal, spiral separators |
| Steam treatment and redrying | **Inside** | Done on whole berries, before milling |
| Milling and sieving | **Inside** | Ambient mill. Cryogenic milling is a variant |
| Bulk packing | **Reported separately** | Material and mass **OPEN** |
| Retail packing, blending, extraction | **Outside** | |

**Second entry point.** A factory may buy farm-dried pepper. The model then starts at cleaning, with 1,063 kg of dried
pepper per tonne of product.

## Is this done commercially?

**The factory steps: yes. The whole selected chain: not shown at one operator.**

- **Factory.** Nedspice states that its Binh Duong site in Vietnam combines cleaning, grading, sterilising and grinding
  of single spices, with a capacity of 24,000 t/a [4]. A second site can clean and sterilise about 25,000 t/a of whole
  pepper [4]. These are company statements.
- **Order of steps.** A Vietnamese equipment maker offers a line for whole pepper that cleans, removes stones, grades,
  steams, dries with gas burners and cleans again, at 2.4–30 t per shift [5].
- **Dryer.** A Brazilian handbook describes rotating hot-air dryers for pepper, fired with diesel or wood [1, pp. 144–145].
- **Sun drying is still common.** In one survey in Pará, Brazil, every grower dried on tarpaulins and none used a
  mechanical dryer [6, p. 4].

Deployment of the exact combination below stays **unverified**.

## Throughput: dryer and factory

Drying follows the harvest, while the factory can run from stock. **The 1 t/h is the factory rate only.** The dryer is
sized by its batch.

| Site | Quantity | Value | Status |
| --- | --- | ---: | --- |
| **Dryer** | Load per batch | 7,000 kg | One gas-fired pepper dryer of 10,000 L in Espírito Santo, Brazil [20]. That the load is fresh berries is **ASSUMED** |
| | Drying time | 10 h | **ASSUMED**, the upper end of 9–10 h [20] and 8–10 h [1, p. 144] |
| | Fresh berries in, average over the drying time | 700 kg/h | *Calculated* |
| | Dried pepper out, same average | 256 kg/h | *Calculated*, 2,556 kg per batch |
| | Water evaporated, same average | 444 kg/h | *Calculated*, 4,444 kg per batch |
| | Loading, unloading and cooling time; batches per day; days per season | **OPEN** | The averages above leave this time out |
| **Factory** | Dried pepper into cleaning | 1,063 kg/h | *Calculated* from 1 t/h |
| | Cleaned pepper into steaming, and into the mill after redrying | 1,010 kg/h | *Calculated* from 1 t/h |
| | Ground pepper out | 1,000 kg/h | **ASSUMED** |
| | Operating hours, stock between the sites | **OPEN** | |

- **How they connect.** One dryer batch gives 2.4 t of ground pepper, or 2.4 h of factory work (*calculated*). Feeding the
  factory directly would take 2,912 kg/h of fresh berries, more than four such dryers. Stock removes that need, so the
  number of dryers is **OPEN** until the season and the operating hours are known.
- **Why fresh berries.** The report does not say how the 7,000 kg was weighed. It equals 0.70 kg/L, while pepper at 5–25%
  moisture on a dry basis has a bulk density of only 0.50–0.56 kg/L [21, abstract].

## Process chain

The last column lists operating data for which we found no usable source. All of it is **OPEN**.

| Step | Conditions | Moisture | **OPEN** |
| --- | --- | --- | --- |
| **1. Dry** | Indirectly heated air at 40–60 °C for 8–10 h, in a rotating dryer [1, p. 144] | 67.5 → 11% | Air flow, exhaust humidity, rotation speed, loading and unloading time |
| **2. Cool** | Before bagging, or the pepper picks up moisture again [1, p. 145] | 11% | Time, final temperature, air flow |
| **3. Clean** | An air stream removes dust, unripe berries, pinheads and empty spikes; sieves sort by size [1, p. 146]. Details [below](#cleaning-conditions) | 11% | Air speed set in the plant, reject rate, total power |
| **4. Steam** | Vacuum-assisted steam at 86.7 °C product temperature. *Salmonella* fell by 5 log units in 83 s [7, abstract] | 11 → 15.6% (*calculated*) | Plant pressure, cycle time and steam losses |
| **5. Redry and cool** | Hot air | 15.6 → 11% | Air temperature, air flow, time, final temperature |
| **6. Mill and sieve** | Hammer, pin or plate mill [8, p. 13], oversize returned. Details [below](#milling-conditions) | 11% | Recycle, product temperature, measured power |

- **Step 4 is a laboratory result** on 50 g sachets. Bacteria held in a biofilm needed longer [7, abstract]. The equipment
  maker quotes 120–140 °C for its steam unit [5]. A plant needs its own validation.
- **Blanching** for one minute in boiling water before drying is an option [8, p. 13]. It is not in the reference case.
- **Direct firing is excluded.** Smoke then passes through the pepper. The handbook reports pepper above 120 °C, and
  contamination with anthraquinones [1, p. 144].

### Cleaning conditions

No source gives one complete set for a running plant. The maker values below show the size of the equipment and are not
measurements.

| Condition | Value | Status |
| --- | --- | --- |
| Feed | 1,063 kg/h at 11% moisture | *Calculated* for the 1 t/h factory |
| Temperature and pressure | Ambient, dry, no heating | **ASSUMED** |
| Pre-cleaning screens | Openings from 2.5 to 6.5 mm. A magnet removes steel | Maker's line [5] |
| Size grades | Split at 4.5, 4.9 and 5.5 mm | Maker's line [5] |
| Air speed that lifts whole berries | 8.8–10.5 m/s, rising with moisture from 5 to 25% on a dry basis | Measured [21, abstract]. Our 11% is 12.4% on a dry basis (*calculated*) |
| Air speed in the separator | Below that range, so that only light matter is lifted. The set value is **OPEN** | **ASSUMED** principle. The maker adjusts it to the pepper [5] |
| Stone remover | 4,000 m³/h of air and two 0.25 kW motors, for 2–4 t/h | Smallest model in a maker's table [22]. Whether an outside fan is needed is not stated |
| Spiral separator | 200–300 kg per set of two units, 2.2 kW | Maker [23]. The time basis is not stated, so the number of units is **OPEN** |
| Separation efficiency | 88% for a small cleaner and grader at 200 kg/h | [2, PDF p. 11]. How it was defined, and the value at factory scale, are **OPEN** |
| Reject rate, total fan and conveyor power, dust to the filter | **OPEN** | The balance uses 5% rejects, **ASSUMED** |

### Milling conditions

The reference case is an ambient hammer mill with a closed sieve loop. The choice of a hammer mill is **ASSUMED**; pin and
plate mills are also used [8, p. 13].

| Condition | Value | Status |
| --- | --- | --- |
| Fresh feed | 1,010 kg/h at 11% moisture | *Calculated* for the 1 t/h factory |
| Pressure | Ambient, with air drawn through the mill | **ASSUMED** |
| Product size | At least 90% through 60 mesh | Specification [3, p. 1] |
| Rotor speed | 1,800 or 3,600 rpm, by model | Maker of spice mills [24, p. 3]. The speed for our case is **OPEN** |
| Hammer tip speed | 86 m/s for an 18-inch rotor at 3,600 rpm | *Calculated* from a pilot model [24, p. 3], not a factory setting |
| Mill screen | About 0.8 mm (1/32 inch) for fine powder, 3.2 mm (1/8 inch) for coarse | Maker, for spices in general [24, p. 2]. The opening that meets 60 mesh is **OPEN** |
| Installed power | 55 kW mill motor and 22 kW blower, for 800–1,000 kg/h at 20–100 mesh | Largest model in a maker's table for black pepper [25]. Not measured power |
| Feed temperature | **OPEN** | It depends on the cooling after redrying |
| Product temperature, and cooling duty | **OPEN** | The maker advises chilled air for large continuous mills, without giving a temperature [25] |
| Air flow, sieve recycle, residence time, loss of volatile oil | **OPEN** | |

**Cryogenic variant.** A 1976 patent milled black pepper with liquid nitrogen, leaving the mill at −115 °C. It used
138.4 lb/h of nitrogen for 23.6 lb/h of pepper [9, col. 5, ll. 23–28], or **5.9 kg/kg** (*calculated*). Mustard seed, at
14 times the rate, took 1.3 kg/kg [9, col. 4, ll. 65–68]. The pepper trial was very small, so 5.9 is not a design value.

## Balance for 1,000 kg of ground pepper

| Choice | Value | Status |
| --- | --- | --- |
| Cleaning rejects | 5% of the dried pepper | **ASSUMED**. For scale, India accepts whole pepper with up to 5% light berries and 4% pinheads or broken berries [2, PDF p. 27] |
| Milling loss | 1% of the mill feed | **ASSUMED** |
| Moisture of rejects and mill loss | 11%, as the product | **ASSUMED** |
| Pepper temperature entering the steam unit | 25 °C | **ASSUMED**, as pepper stored at ambient. The plant value is **OPEN** |
| Dry matter lost as volatile oil or by respiration | Zero | **ASSUMED**. The real loss is **OPEN** |

How it is worked out:

1. Mill feed: 1,000 / 0.99 = 1,010.1 kg.
2. Dried pepper: 1,010.1 / 0.95 = 1,063.3 kg, holding 946.3 kg of dry matter.
3. Fresh berries: 946.3 / 0.325 = 2,911.7 kg.

| Stream | Total, kg | Water, kg | Dry matter, kg |
| --- | ---: | ---: | ---: |
| In: fresh berries | 2,911.7 | 1,965.4 | 946.3 |
| In: steam condensed on the pepper | 54.7 | 54.7 | 0.0 |
| **Total in** | **2,966.4** | **2,020.1** | **946.3** |
| Out: ground pepper | 1,000.0 | 110.0 | 890.0 |
| Out: cleaning rejects | 53.2 | 5.8 | 47.3 |
| Out: milling loss | 10.1 | 1.1 | 9.0 |
| Out: water evaporated, main dryer | 1,848.4 | 1,848.4 | 0.0 |
| Out: water evaporated, redrying | 54.7 | 54.7 | 0.0 |
| **Total out** | **2,966.4** | **2,020.0** | **946.3** |
| **Residual** | **0.0** | **0.1** | **0.0** |

The 0.1 kg is rounding. **The closure is not evidence:** fresh berries close the dry matter, and evaporation closes the
water. Wash water for equipment is **OPEN** and not included.

**Steam condensate.** Heating 1,010.1 kg from an ASSUMED 25 °C to 87 °C, at an ASSUMED heat capacity of 2.0 kJ/(kg·K), takes
125 MJ. Steam at 87 °C releases 2,290 kJ/kg [10], so 54.7 kg condenses. That would raise the moisture to 15.6%, which is why
the pepper must be dried again. We assume that all of it is evaporated.

The inlet temperature matters only for this step. The fresh berries and the main dryer do not change (*calculated*):

| Pepper entering the steam unit (ASSUMED) | Steam condensed, kg | Moisture after steaming | Redrying heat at 40% efficiency, GJ |
| --- | ---: | ---: | ---: |
| 15 °C | 63.5 | 16.3% | 0.38 |
| **25 °C, base case** | **54.7** | **15.6%** | **0.33** |
| 35 °C | 45.9 | 14.9% | 0.27 |

### Check against reported yields

| Source | Dried pepper per fresh berries |
| --- | ---: |
| This brief, 67.5% moisture | 36.5% (*calculated*) |
| Brazilian handbook [1, p. 148] | about 33% |
| Indian training manual [2, PDF p. 9] | 33–37% |

At 11% final moisture, yields of 33 and 37% mean berries with 70.6 and 67.1% moisture (*calculated*). Our base case is
near the high end of the yields.

### Sensitivity

Each row reruns the whole balance. The last column is the evaporation heat of the main dryer at 50 °C, before losses.

| Case | Fresh berries, kg | Water evaporated, main dryer, kg | Evaporation heat, GJ |
| --- | ---: | ---: | ---: |
| **Base case, 67.5% moisture** | **2,912** | **1,848** | **4.40** |
| Fresh berries at 65% | 2,704 | 1,640 | 3.91 |
| Fresh berries at 70% | 3,154 | 2,091 | 4.98 |
| Fresh berries at 80% | 4,732 | 3,668 | 8.74 |
| Product at 10% (ASSUMED) | 2,944 | 1,881 | 4.48 |
| Product at 12% (ASSUMED) | 2,879 | 1,816 | 4.32 |
| Rejects 2% (ASSUMED) | 2,823 | 1,792 | 4.27 |
| Rejects 9% (ASSUMED) | 3,040 | 1,930 | 4.60 |
| Milling loss 3% (ASSUMED) | 2,972 | 1,887 | 4.49 |

**Fresh moisture is the main lever, and the sources disagree on it.** The handbook gives 65–70% at harvest
[1, p. 140] but 80–85% for fully ripe berries [1, p. 128]. A laboratory in Pará measured 86% on berries picked before
maturity [11, p. 5]. Such wet berries cannot give the reported yields of 33–37%, so we keep 67.5%. Measure it first.

## Energy

### Drying heat, fuel-heated dryer

| Item | Main dryer | Redrying |
| --- | ---: | ---: |
| Water evaporated, kg | 1,848 | 55 |
| Evaporation heat at 50 °C, 2,382 kJ/kg [10] | 4.40 GJ | 0.13 GJ |
| **Heat supplied at 40% efficiency (ASSUMED)** | **11.0 GJ** | **0.33 GJ** |
| Heat supplied at 60% / 30% efficiency (ASSUMED) | 7.3 / 14.7 GJ | 0.22 / 0.43 GJ |

- **Efficiency** here means evaporation heat divided by heat supplied. Heating the pepper and the air, and wall losses, are
  inside it. A drying temperature of 50 °C is the middle of the 40–60 °C range.
- **Where 30–60% comes from.** A thesis quotes 4–8 MJ/kg for practical hot-air dryers [12, pp. 2 and 27]. Read as per kg
  of water (**ASSUMED**, the thesis does not say), that is 60 to 30%.
- **No pepper dryer has a measured fuel figure here.** The same thesis calculates 31–115 MJ per kg of raw pepper for a
  small tray rig [12, p. 73], against 3.8 MJ/kg in our base case. The rig passed far more air than the pepper needed, so
  we do not use it.
- **Fuel** may be wood, diesel or gas. The mix, the boiler or furnace loss and the CO₂ are **OPEN**.

**Fans.** The thesis shows about 5% electricity and 95% heat for tray dryers [12, p. 4]. Applied to 11.0 GJ, that is about
160 kWh per tonne of product. This is an illustration, not a rating.

### Sun-dried variant

The same 1,848 kg of water leaves, but no fuel is burned. Drying takes 3–5 days in a bed 3–8 cm deep [1, p. 141]. **Never
average this with the fuel-heated case:** they are two processes. Rain, animals and slow drying raise the
contamination risk.

### Steam and electricity

- **Steam treatment** needs at least the 55 kg that condenses under the assumptions above. Vented steam, vacuum pumps and
  vessel heating are **OPEN**.
- **Milling electricity for black pepper is OPEN.** We found no open measurement at plant scale. As an analogy, a small
  chilli study measured 74 kWh/t in one pulveriser on very dry pods, and 310 kWh/t in conventional multi-stage milling
  [13, Table 5]. The motors of the maker's mill above come to 55–69 kWh/t for the mill alone (*calculated*, 55 kW at
  1,000 and 800 kg/h). That is rated power, not measured use.
- **Whole-plant audits** give context. They cover milling, conveying, packing, lighting and cooling, and do not say which
  spices were made or whether they were ground.

| US plant, year [14] | Output, t/a | Electricity, kWh/t | Natural gas, GJ/t |
| --- | ---: | ---: | ---: |
| IA0014, spices, 1991 | 11,340 | 391 | 0.95 |
| KU0505, food spice, 1998 | 5,897 | 348 | 1.46 |
| MI0092, spice manufacturing and packaging, 2004 | 6,804 | 199 | None listed |
| LE0216, spices, 2005 | 7,912 | 188 | 0.90 |

Values are *calculated* from each record's annual output and energy use. LE0216 reports "tons", read as short tons
(**ASSUMED**). A fifth plant, for organic herbs and spices (IA0212), comes to 661 kWh/t.

**Use 190–390 kWh/t for the factory as a screening range**, not as mill power and not on top of a separate mill figure.

## By-products and waste

| Outlet | kg per tonne | Treatment |
| --- | ---: | --- |
| Ground pepper | 1,000 | Only product |
| Cleaning rejects | 53 (**ASSUMED**) | Waste in the base case. Pinheads and light berries may have buyers: **OPEN** |
| Milling loss, collected dust | 10 (**ASSUMED**) | Waste. How much can be returned is **OPEN** |
| Empty spikes from threshing | **OPEN** | Outside the boundary |

With no co-product there is nothing to allocate. If rejects are sold, apply
[system model §2](../system-model.md#2-multi-functionality).

## Food safety and hazards

**Not assessed.** This list shows what a design must cover.

- **Microbial load.** *Salmonella* was found in 6.6% of spice shipments offered for import to the USA, and can persist in
  ground black pepper [7, Introduction]. Treat before milling and keep treated product apart from raw pepper.
- **Mycotoxins.** Slow drying and damp storage let moulds grow, and removing the mould does not remove the toxin
  [1, p. 154]. Limits in force in Great Britain for pepper [15]:
    - aflatoxin B1: 5.0 µg/kg, and total aflatoxins 10.0 µg/kg (point 2.1.14)
    - ochratoxin A: 15 µg/kg (point 2.2.11)
- **Smoke residues.** For dried spices, the same law allows 10.0 µg/kg of benzo(a)pyrene and 50.0 µg/kg for the sum of
  four polycyclic aromatics (point 6.1.15) [15]. This is a further reason for indirect heating.
- **Treatment residues.** The reference case uses steam only. If ethylene oxide is used instead, the US limits for dried
  spices are 7 ppm of ethylene oxide and 940 ppm of 2-chloroethanol [16]. The US EPA's 2025 interim decision restricts its
  use on black pepper after 1 January 2032 to reconditioning and retreatment [17, pp. 71 and 117]. Irradiation is allowed
  in the USA up to 30 kGy [18].
- **Dust explosion.** Pepper powder is an organic dust, so mills, sieves, ducts and filters need an explosion
  assessment. Its ignition energy and explosion severity are **OPEN**. The US grain-handling rule does not name spice
  mills in its scope [19, para. (b)(1)].
- **Workers.** Pepper dust irritates eyes and airways (our own statement, no exposure data reviewed). With liquid nitrogen,
  add cold burns and oxygen depletion.

The current EU limits were not read, because the EU law site returned an empty page. They are **OPEN**.

## Library links

This brief changes none of the files below.

| Item | Relation |
| --- | --- |
| [Black tea, #754](754-tea-processing.md) | Closest match for drying: a wet leaf dried near the farm, with the same gap between evaporation heat and fuel |
| [Wheat flour milling, #1121](1121-wheat-flour-milling.md) | Shared cleaning, milling, sieving and dust questions |
| [Malt, #803](803-malt.md) | Hot-air drying at limited temperature |
| [Cocoa processing, #751](751-cocoa-processing.md) | Cleaning and grinding of an imported dried crop |
| [Flavours and fragrances, #998](998-flavours-fragrances.md) | Neighbouring topic, for oils and extracts |
| `spices-pepper-chili` in `lci/open/coverage/candidates.yaml` | Uncovered. It groups pepper with chilli, so this brief would cover only part of it. Its volume and intensity are ASSUMED there and not used here |
| `fuelwood-supply` in `lci/open/fuels-supply.yaml` | Possible dryer fuel |
| `heat-natural-gas-furnace` in `lci/open/fuels-waste.yaml` | Possible heat source for a gas-fired dryer |
| `steam-low-pressure` in `lci/open/heat.yaml` | Steam for treatment |
| `paper-kraft-sack` in `lci/open/pulp-paper.yaml` | Possible bulk packaging |

**Pepper berries are the main background gap.** Without a farm dataset, no footprint of pepper is meaningful.

## Data needed before a folder is started

1. **Moisture and mass of fresh and dried berries** from one named dryer, over the same batches, with the full batch cycle
   and the batches per season.
2. **Metered fuel and fan power** for that dryer, with air flow and temperatures in and out.
3. **Cleaning rejects** by type, and what happens to them, with air speeds, screens and power.
4. **Steam use, cycle time, inlet temperature and redrying conditions** of a commercial steam unit.
5. **Mill power, rotor speed, screen, recycle, air flow, particle size, product temperature and loss** for black pepper at
   factory rate.
6. **Loss of volatile oil** in drying, steaming and milling.
7. **Explosion data** for pepper dust, and dust emission after the filter.
8. **Nitrogen use** at factory scale, if cryogenic milling is wanted.
9. **A dataset for pepper berries at the farm**, including threshing and spikes.
10. **Current EU limits** for contaminants and treatment residues.

**Recommendation: keep P3 and do not start a folder yet.** Items 1, 2, 5 and 9 decide the result. With them, a simple
model with dryer, cleaner, steam unit, redryer and mill is enough.

## Source register

All sources were accessed on 2026-12-30. Only facts are used, in our own words and tables.

| # | Source | Used for | Reuse terms |
| ---: | --- | --- | --- |
| 1 | V. de P. Queiroga et al. (eds.), [*Colheita e pós-colheita da pimenta-do-reino*](https://ainfo.cnptia.embrapa.br/digital/bitstream/doc/1162362/1/Colheita-pos-colheita-pimenta-reino-2023.pdf), chapter II, pp. 127–176, 2023 according to the file name, hosted by Embrapa. In Portuguese; printed page numbers | Moisture, drying, cleaning, yield | No licence in the file; facts only |
| 2 | National Institute of Food Technology Entrepreneurship and Management, India, [*Reading manual for black pepper processing*](https://niftem.ac.in/newsite/pmfme/wp-content/uploads/2022/08/blackpepperwriteup.pdf). It restates the Indian food standards | Dry yield, product limits, cleaner efficiency | No open licence found; facts only |
| 3 | Suminter India Organics, [*Black pepper powder 60 mesh*, specification F:QS:021](https://suminterindiaorganics.com/wp-content/uploads/2023/06/021_Black-Pepper-Powder-60-mesh.pdf), 2022 | Particle size | No open licence found; single fact |
| 4 | Nedspice, [*Locations*](https://www.nedspice.com/locations/), entries for Binh Duong and Binh Phuoc | Commercial practice | As 3 |
| 5 | Mekong Technology Vietnam, [*Black pepper processing technology*](https://www.mktech.vn/black-pepper-processing-technology/) | Order of steps, cleaning screens | As 3 |
| 6 | P. R. C. de França et al., [*Diagnóstico da secagem de pimenta-do-reino em São Miguel do Guamá*](https://smart.institutoidv.org/2025/pdvagro/uploads/502.pdf), conference poster, 2025, Table 1 | Use of sun drying | No licence in the file; facts only |
| 7 | J. J. Newkirk et al., [Frontiers in Sustainable Food Systems 2 (2018) 48](https://doi.org/10.3389/fsufs.2018.00048) | Steam treatment, *Salmonella* | CC BY |
| 8 | As 2, [presentation on black pepper processing](https://niftem.ac.in/newsite/pmfme/wp-content/uploads/2022/08/blackpepperprocessing.pdf), PDF pages | Mill types, blanching | As 2 |
| 9 | [US 3,965,267](https://patents.google.com/patent/US3965267A/en), *Cryopulverizing and post-treatment of flavoring materials*, 1976, Examples I and III, lines read on the page image | Nitrogen use | US patent, text typically free of copyright under the USPTO terms of use; facts only |
| 10 | Python package [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, module `iapws`: saturated vapour minus liquid enthalpy at 50 and 87 °C from IAPWS-95. Underlying work: Wagner and Pruß (2002), not read here | Latent heat of water | MIT |
| 11 | E. A. M. Endo et al., [Científic@ Multidisciplinary Journal 10(2), 2023, 1–7](https://periodicos.unievangelica.edu.br/index.php/cientifica/article/download/6761/5031/29513) | Moisture of unripe berries | No licence in the file; single fact |
| 12 | E. A. I. Virantha, [*Experimental investigation on black pepper drying in a hot air cabinet dryer*](https://dl.lib.uom.lk/bitstreams/d956b9c2-aec3-4d4c-8e03-5abfa6953e3a/download), Master's thesis, University of Moratuwa, 2022, printed page numbers. The 4–8 MJ/kg is quoted there from older work that we did not read | Dryer energy | No licence in the file; facts only |
| 13 | R. W. M. K. S. Dilrukshi et al., [Agricultural Engineering International: CIGR Journal 28(2), 2026, 223–237](https://cigrjournal.org/index.php/Ejounral/article/download/9593/4608/47882) | Chilli milling, as an analogy | Open access, no licence in the file; facts only |
| 14 | US Department of Energy, Industrial Assessment Centers database: [IA0014](https://iac.university/assessment/IA0014), [KU0505](https://iac.university/assessment/KU0505), [MI0092](https://iac.university/assessment/MI0092), [LE0216](https://iac.university/assessment/LE0216), [IA0212](https://iac.university/assessment/IA0212) | Plant energy | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); see the attribution below |
| 15 | [Regulation (EC) No 1881/2006, Annex](https://www.legislation.gov.uk/eur/2006/1881/annex), version retained in Great Britain. It does not show current EU law | Contaminant limits | Open Government Licence v3.0 / EU reuse terms |
| 16 | [40 CFR 180.151](https://www.ecfr.gov/current/title-40/section-180.151), version of 1 December 2026 | Ethylene oxide limits | US federal regulation, public domain |
| 17 | US EPA, [*Ethylene Oxide: Interim Registration Review Decision, Case 2275*](https://www.epa.gov/system/files/documents/2025-01/eto-interim-registration-review-decision-case-2275.pdf), January 2025. Later changes were not checked | Future use of ethylene oxide | US federal work, public domain in the USA |
| 18 | [21 CFR 179.26](https://www.ecfr.gov/current/title-21/section-179.26), para. (b), item 5, version of 1 December 2026 | Irradiation limit | As 16 |
| 19 | [29 CFR 1910.272](https://www.ecfr.gov/current/title-29/section-1910.272), version of 1 December 2026 | Scope of the grain dust rule | As 16 |
| 20 | Conexão Safra, [*Produtor do norte capixaba aposta em secador a gás*](https://conexaosafra.com/agronegocio/produtor-do-norte-capixaba-aposta-em-secador-a-gas-para-melhorar-a-qualidade-da-pimenta-do-reino/), 29 January 2026, press report in Portuguese. It does not say whether the gas heats the air directly or indirectly | Dryer batch and time | As 3 |
| 21 | M. Meghwal and T. K. Goswami, [Journal of Agricultural Engineering (India) 48(2), 2011](https://doi.org/10.52151/jae2011482.1435). Only the abstract was read | Lifting air speed, bulk density | No open licence found; facts only |
| 22 | Kaifeng Aohua Machinery, [*Peas black pepper destoner machine*](https://www.aohuamachine.com/flour-machine/peas-black-pepper-destoner-machine.html), model TQSF50 | Stone remover | As 3 |
| 23 | Mekong Technology Vietnam, [*Black pepper spiral separator*](https://www.mktech.vn/products/black-pepper-spiral-separator/) | Spiral separator | As 3 |
| 24 | Schutte Hammermill, [*Hammer mills for spice grinding*](https://www.hammermills.com/wp-content/uploads/2019/03/hammermills-for-spice-grinding.pdf), February 2019, PDF pages | Rotor speed, screens | As 3 |
| 25 | Yinda Machinery, [*Black pepper grinding machine*](https://yindamachinery.com/black-pepper-grinding-machine/), model YDGS-1000 | Installed mill power, cooling | As 3 |

**Attribution for [14].** J. Smegal and M. Muller, *Industrial Assessment Centers Database*, US Department of Energy, Office
of Energy Efficiency and Renewable Energy. The licence is stated in the dataset's
[OpenEI record](https://data.openei.org/submissions/281). **Changes made:** pounds and short tons converted to tonnes, MMBtu
to GJ (1.055), and energy divided by output.

**Not read, no values used.** The issue names two encyclopedia chapters:
[Seasonings, Ullmann](https://doi.org/10.1002/14356007.a23_515.pub2) and Spices, Kirk-Othmer.

**Could not be reached:** the Codex standard for pepper, the *Journal of Spices and Aromatic Crops* and the
*International Journal of Seed Spices* (pepper grinding tests), and an open paper in *Fire* on *Capsicum* pepper dust (doi:10.3390/fire7070229).
The publisher's site also refused the comparison of rotor, ball, hammer and pin mills on black pepper by Meghwal and
Goswami (*Powder Technology*, 2014). These are the best leads for items 5 and 7.
