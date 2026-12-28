# Aerogels: silica aerogel insulation blanket

Discovery brief for [#831](https://github.com/ChemE-as-Code/process-library/issues/831), under [#174](https://github.com/ChemE-as-Code/process-library/issues/174). P3 candidate. No process ID is reserved, maturity is not assessed and no design is approved.

**Recommendation: model a fibre-reinforced silica blanket, 10 mm thick, made from tetraethoxysilane (TEOS) and dried with supercritical CO2.** It is the aerogel route with the clearest evidence of large-scale production. The commercial recipe is not public, so the balance below combines a published product declaration with pilot-scale patents.

Per m² of blanket (1.5 kg):

- **Ethanol governs the inventory.** About **20 kg circulates**, or 13 kg per kg of blanket. The ageing and silylation baths hold most of it.
- **TEOS brings its own ethanol.** Hydrolysis releases 2.07 kg/m². Above about **90 % recovery** the plant has ethanol to sell; below that it must buy some.
- **The dryer passes about 99 kg of CO2**, of which about 1.3 kg is lost. That is 98.8 % recycle.
- **The CO2 loop needs about 18 MJ of heat and 1.6 kWh of electricity.** Purifying the recovered ethanol is not included and could need as much heat again.

**ASSUMED** marks our own choices, *Calculated* marks arithmetic on this page, and **OPEN** marks what no source we read settles. Numbers in brackets refer to the [sources](#sources).

## Product and boundary

| Item | Reference case | Status |
| --- | --- | --- |
| Product | Flexible, hydrophobic silica aerogel blanket in rolls, 10 mm thick | [1, pp. 3–4] |
| Density | 150 kg/m³, so 1.5 kg/m² | [1, pp. 2, 4] |
| Thermal conductivity | 0.015 W/(m K), declared to EN 12667 | [1, p. 4] |
| Thermal resistance | 0.010 / 0.015 = 0.67 m² K/W | *Calculated* |
| Composition range | Silica 40–55 %, PET or glass fibre 20–45 %, additives 0–15 % by mass | [1, p. 4] |
| Composition used | Silica 0.675 kg, trimethylsilyl groups 0.075 kg, glass fibre 0.660 kg, other additives 0.090 kg per m² | **ASSUMED**, within that range |
| Capacity | 2.5 million m²/a, or 3,750 t/a, in 8,000 h/a | **ASSUMED** |
| Feed | TEOS, with purchased fibre batting | **ASSUMED**, reasons below |

**Inside:** sol preparation, casting and gelation, ageing, silylation, supercritical drying, final drying, trimming and rolling, and recovery of ethanol and CO2. **Outside:** manufacture of TEOS, silylating agent and fibre, lamination, installation and use. The outlet is an untreated roll at the plant gate.

**Why TEOS.** The largest producer names alkyl silicates and silanes as its core raw materials, and ethanol as the liquid in its gel [2, Item 1]. TEOS releases that same ethanol, whereas tetramethoxysilane releases toxic methanol. Water glass is cheaper in principle, but it brings sodium that must be removed and gives a water-filled gel that must be exchanged before CO2 drying. TEOS supply belongs to [ethyl silicate](1705-ethyl-silicate.md); see also [metal alkoxides](1418-metal-alkoxides.md).

## Routes and demonstrated scale

| Route | Demonstrated scale | Decision |
| --- | --- | --- |
| **A. Blanket, alkoxide, supercritical CO2** | **Commercial.** Aspen Aerogels reported 55 million ft²/a of capacity (5.1 million m²) at the end of 2020 [3, Item 1] and shipped 28.5 million ft² (2.65 million m²) in 2024 [2, Item 7]. Shipments include some contract manufacture [2, Item 1]. | **Reference** |
| **B. Granulate or powder, water glass, ambient pressure** | **Commercial.** Cabot completed a semi-works plant in Frankfurt in 2002, which was slow to reach its intended output [4]. It was idled in fiscal 2024 and restarted in fiscal 2026 [5]. Its capacity is **OPEN**. | First alternative |
| **C. Granulate, alkoxide, "one-pot" ambient pressure** | **Pilot.** Empa reports proof of concept at 40 L [6, p. 39]. An Evonik patent describes a 76 L sol batch, giving 0.108 g/cm³ and 17.9 mW/(m K) [7, Example 4]. | Watch for scale-up |
| **D. Blanket, ambient pressure** | **Laboratory or unstated.** One patent dries a 10 mm glass-fibre blanket at 150 °C [8, Example 1]. We found no evidence of commercial scale. | Not selected |

Empa's 2018 review supports the split between A and B: it attributes blankets from alkoxides with supercritical CO2 to Aspen, and granulate from water glass with ambient drying to Cabot. It also says ambient drying had not reached the industrial scale of supercritical drying [6, p. 8].

**What is verified, and what is not.** The issue lists deployment as unverified. For route A, the product, the sequence of steps and the commercial scale are now supported by company filings. The filing says "supercritical extraction" without naming the fluid [2, Item 1]; CO2 comes from [6] and [9]. The commercial recipe, wash count, vessel size and utility use remain **OPEN**.

**Why not granulate?** Route B avoids autoclaves, but we found neither a plant capacity nor a solvent balance for it. A model would be much less well supported.

## Process blocks

Company filings give the sequence [2, Item 1]. Conditions come from LG Chem patents using 70 L extractors, so they show pilot practice, not the Aspen plant.

| Block | Conditions for the reference case | Basis |
| --- | --- | --- |
| 1. Sol preparation | TEOS, ethanol and 4 mol water per mol Si, prehydrolysed in the plant | **ASSUMED** ratio |
| 2. Casting and gelation | Sol and base catalyst cast into the batting; gels in about 10 min | [10, Example 3] |
| 3. Ageing | Ammonia in ethanol, 50–70 °C, 1 h, 80–90 % of the sol volume | [11, Example 1] |
| 4. Silylation | Hexamethyldisilazane (HMDS) in ethanol, 50–70 °C, 4 h, 80–90 % of the sol volume | [11, Example 1] |
| 5. Supercritical drying | 80 °C, 170 bar, then stepwise pressure release to 20 bar | [12, Example 1] |
| 6. Final drying | Circulating CO2 gas at 80 °C and 20 bar, 30 min | [12, Example 1] |
| 7. CO2 recovery | Separation at 65 bar and 40 °C, then 20 bar; condensation at 17 °C; pumping to 170 bar | [10, Example 1] |
| 8. Finishing | Trim and roll; 3 % trim loss | **ASSUMED** |

**Solvent exchange has no separate block.** The ageing and silylation baths do this work, because each dilutes the water left in the gel. The cited patents send the silylated gel straight to the extractor.

## Balance per m²

The basis is 1 m² of dried blanket before trimming. Divide inputs by 0.97 for saleable area.

### Silica and precursor

Overall: Si(OC2H5)4 + 2 H2O → SiO2 + 4 C2H5OH

- Each kg of SiO2 needs 3.47 kg of TEOS and releases 3.07 kg of ethanol (*Calculated*).
- 0.675 kg of silica is 11.23 mol, so it needs **2.340 kg of TEOS**. Full conversion and no silica loss before trimming are **ASSUMED**.
- Water fed is 0.810 kg. The reaction uses 0.405 kg and 0.405 kg is left.
- The silyl groups need 0.084 kg of HMDS and release 0.009 kg of ammonia. A 2–10 vol% bath [11, Example 1] holds about 0.13–0.64 kg, so unused HMDS must be reused. How well that works is **OPEN**.

**The commercial gel must be denser than the patent gel.** The fibre fills 0.26 L of the 10 L envelope, which leaves 9.74 L of gel. The target density in [10] is 40 kg/m³, which would give only 0.39 kg of aerogel, or 26 % of the blanket. The declaration requires at least 40 %. The reference case therefore uses 69 kg of silica per m³ of gel.

### Closure of net flows

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| TEOS | 2.340 | Dried blanket | 1.500 |
| Water | 0.810 | Ethanol released (surplus plus losses) | 2.070 |
| HMDS consumed | 0.084 | Unreacted water | 0.405 |
| Glass fibre | 0.660 | Ammonia from HMDS | 0.009 |
| Other additives | 0.090 | | |
| **Total** | **3.984** | **Total** | **3.984** |

**Closure: in − out = 0.000 kg/m².** Recycled ethanol and CO2 cancel and are balanced separately below. Catalyst and ageing ammonia, with their water, are left out; their amounts are **OPEN**.

### Ethanol: the number that sets the inventory

The gel holds 9.43 L of liquid. After allowing for residual water, that is 7.09 kg of ethanol: 5.02 kg charged as solvent and 2.07 kg from TEOS. Each bath is 85 % of the gel volume (8.3 L, 6.5 kg), the middle of the range in [11]. Liquid densities are 0.785 kg/L for ethanol and 1.0 kg/L for water, with no volume change on mixing (**ASSUMED**).

Each bath is treated as fresh, fully mixed ethanol that reaches equilibrium with the gel (**ASSUMED**). With bath-to-pore-liquid ratio *r* = 0.88, the water falls by a factor of 1 + *r* per bath.

| Baths | Ethanol circulating, kg/m² | kg per kg blanket | Water left in gel liquid, wt% | Recovery needed to avoid buying ethanol |
| ---: | ---: | ---: | ---: | ---: |
| **2 (reference)** | **20.1** | **13.4** | **1.5** | **89.7 %** |
| 3 | 26.6 | 17.7 | 0.8 | 92.2 % |
| 4 | 33.1 | 22.1 | 0.4 | 93.7 % |
| 5 | 39.6 | 26.4 | 0.2 | 94.8 % |

Every extra wash adds 6.5 kg/m². The water limit that decides the count is **OPEN**.

**Cross-check.** The two baths are 72 % of the ethanol charged. The patent puts reusable ageing and silylation liquor at about 70 % of the solvent [11, description].

**Recovery.** The reference case recovers 98.2 % of the circulating ethanol. This is the lowest result of three pilot examples, 98.23–99.57 % [12, Table 1]. Those tests cover drying only, so applying the figure to the whole circuit is **ASSUMED** and optimistic.

| Whole-circuit recovery | Ethanol lost, kg/m² | Net ethanol, kg/m² |
| ---: | ---: | ---: |
| 98.2 % | 0.36 | 1.71 surplus |
| 95 % | 1.00 | 1.07 surplus |
| 90 % | 2.01 | 0.06 surplus |

The surplus needs an outlet, and 0.405 kg/m² of water must leave with it or by separate dehydration.

### CO2 per autoclave cycle

One batch is a 4 m² roll in a 70 L extractor [12, Example 1 and test methods]. CO2 use is 396 kg per batch [13, Table 1]. That test used the same extractor size but did not state its roll area, so combining the two is **ASSUMED**. It also alternated the CO2 flow between two extractors; continuous flow used 792 kg.

| Item | kg per batch | Basis |
| --- | ---: | --- |
| Fill: 67.3 L free volume at 506 kg/m³ (80 °C, 170 bar) | 34.1 | *Calculated*, density from [14] |
| Flow during drying | 396.0 | [13] |
| **Total to extractor** | **430.1** | |
| Vented from 20 bar at 80 °C (31.8 kg/m³) | 2.1 | *Calculated* |
| Lost with recovered ethanol, 0.1 kg per kg | 3.0 | **ASSUMED** |
| **Recycled** | **425.0** | By difference |

**Closure: 425.0 + 2.1 + 3.0 = 430.1 kg.** Make-up is 5.1 kg per batch, or 1.28 kg/m², and recycle is **98.8 %**. Venting from 60 bar instead would double the make-up to 2.6 kg/m². The flow is 13 kg of CO2 per kg of liquid removed (7.4 kg/m²).

### Drying energy

CO2 enthalpies come from [14], using the pressures in block 7. Pump efficiency of 70 % and a refrigeration coefficient of performance of 5 are **ASSUMED**. Heat recovery, ethanol evaporation, vessel heating and recompression of low-pressure gas are not counted.

| Step | kJ per kg CO2 | Per m² |
| --- | ---: | ---: |
| Pump, 65 to 170 bar | 17.6 | 0.48 kWh |
| Heat to 80 °C | 135.0 | 13.4 MJ heat |
| Heat in separator, to 40 °C | 48.1 | 4.8 MJ heat |
| Condense at 17 °C | −200.7 | 19.9 MJ cooling, 1.10 kWh |
| **Closure** | **0.0** | **18.1 MJ heat, 1.6 kWh** |

- **Final drying adds 5.2 kWh/m²**, measured on a 4 m² pilot roll [12, Table 1]. An oven at 180 °C took 18–22 kWh/m² in the same tests [12, Table 2]. Plant values are **OPEN**.
- **Patent check.** An Aspen Plus simulation gives 0.031 Gcal (130 MJ) of heating per batch [10, Table 1, Example 1]. Ours is 73 MJ. The patent does not itemise its duties, so the gap is **OPEN**.
- **Ethanol purification is OPEN.** Evaporating all 20.1 kg once would take about 17 MJ/m² at 850 kJ/kg [14]. This is a scale marker, not a design: reflux adds to it, direct reuse of bath liquor reduces it, and distillation alone stops at the ethanol–water azeotrope.
- **Whole-product check.** The manufacturer has quoted 53.9 MJ/kg production energy, excluding the CO2 used for extraction [9, introduction]. That is 81 MJ/m² here. Its boundary differs from ours, so it is context, not validation.

## Plant scale

All values are *Calculated* for 2.5 million m²/a after trimming.

| Item | Value |
| --- | ---: |
| TEOS | 6,030 t/a |
| Ethanol circulating | 6.5 t/h |
| CO2 circulating | 32 t/h |
| CO2 make-up | 3,300 t/a |
| Total extractor volume | 28 m³ |

Extractor volume uses the 255 min drying cycle [12, Table 1] plus 45 min for loading (**ASSUMED**), which gives 1,600 cycles a year. It keeps the pilot loading of 4 m² per 70 L. Keeping the pilot drying time in larger rolls is also **ASSUMED**.

## Open points, in order of effect

1. **Commercial recipe:** silica content of the sol, bath count and bath reuse.
2. **CO2 use per m²:** needs roll area, flow and drying curve from one and the same test.
3. **Ethanol recovery:** whole-circuit figure, water and ammonia limits, and the purification duty.
4. **Water limit before drying:** fixes the number of washes.
5. **Silylation:** HMDS uptake, by-products and reuse.
6. **CO2 losses:** gas dissolved in ethanol, and the pressure at which venting starts.
7. **Route B:** plant capacity and a solvent balance, needed for a fair comparison.

**Model first:** the ethanol circuit with bath count as a variable, then the extractor and CO2 loop. Together they set the inventory, most utilities and the vessel volume.

## Sources

Read on 28 December 2026. Only facts are used, in our own words and tables.

| No. | Source | Used for |
| ---: | --- | --- |
| 1 | [Aspen Aerogels, Environmental Product Declaration S-P-00725, Spaceloft](https://greenbuildingencyclopaedia.uk/wp-content/uploads/2015/12/Spaceloft-EPD.pdf), 18 September 2015, expired 2020 | Product data. Its impact results rest on a licensed background database and are not used. |
| 2 | [Aspen Aerogels, Form 10-K for 2024](https://www.sec.gov/Archives/edgar/data/1145986/000095017025029252/aspn-20241231.htm) | Item 1 for materials and steps, Item 7 for shipments |
| 3 | [Aspen Aerogels, Form 10-K for 2020](https://www.sec.gov/Archives/edgar/data/1145986/000156459021012925/aspn-10k_20201231.htm) | Item 1, capacity |
| 4 | [Cabot, Form 10-K for fiscal 2005](https://www.sec.gov/Archives/edgar/data/0000016040/000095013505006968/b58055cce10vk.htm) | Metal Oxides Business, Frankfurt plant |
| 5 | [Cabot, Form 10-K for fiscal 2026](https://www.sec.gov/Archives/edgar/data/0000016040/000119312526469897/cbt-20260930.htm) | Notes to the accounts, restructuring |
| 6 | [Malfait, Huber and Koebel, GELSEC final report](https://www.aramis.admin.ch/Default?DocumentID=46591&Load=true), Swiss Federal Office of Energy, August 2018 | p. 8 for industry status, p. 39 for pilot scale |
| 7 | [US 12,515,958 B2, Evonik](https://patents.google.com/patent/US12515958B2/en) | Example 4 |
| 8 | [US 12,097,478 B2, LG Chem](https://patents.google.com/patent/US12097478B2/en) | Example 1 |
| 9 | Dowson et al., Applied Energy 97 (2012) 396–404, [accepted manuscript](https://bura.brunel.ac.uk/bitstream/2438/6468/7/FullText.pdf) | Introduction and discussion |
| 10 | [US 12,643,795 B2, LG Chem](https://patents.google.com/patent/US12643795B2/en) | Examples 1 and 3, Table 1 |
| 11 | [US 11,891,306 B2, LG Chem](https://patents.google.com/patent/US11891306B2/en) | Description and Example 1 |
| 12 | [US 12,384,685 B2, LG Chem](https://patents.google.com/patent/US12384685B2/en) | Example 1, test methods, Tables 1 and 2 |
| 13 | [US 11,365,125 B2, LG Chem](https://patents.google.com/patent/US11365125B2/en) | Example 1, Table 1 |
| 14 | [CoolProp](http://www.coolprop.org/), open-source property library (MIT) | CO2 density and enthalpy, ethanol density and heat of vaporisation |

**Not read:** the Ullmann and Kirk-Othmer articles named in the issue are pointers only. No value, table, figure or passage from them is used.
