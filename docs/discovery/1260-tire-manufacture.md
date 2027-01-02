---
stage: design-brief/v1
issue: 1260
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: rubber processing
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: absent
---
# Tire manufacture: passenger-car radial tires from compounding to cured product

**Unreviewed discovery brief for [#1260](https://github.com/ChemE-as-Code/process-library/issues/1260) under trackers [#174](https://github.com/ChemE-as-Code/process-library/issues/174) and [#306](https://github.com/ChemE-as-Code/process-library/issues/306).** Priority P3. No process ID is reserved. Calculation maturity and review: **not assessed**.

**Recommendation: model one tonne of finished passenger-car radial tires, size 205/55 R16, about 10 kg each.** The plant buys rubber, fillers, chemicals, treated textile cord and steel wire. It mixes, shapes, builds, cures and inspects.

Numbers in brackets point to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated* marks our arithmetic, and **OPEN** marks missing data.

**Main results, per 1,000 kg of finished tires (100 tires):**

- **Purchased materials:** 1,050 kg (*calculated*), of which 445 kg is new natural and synthetic rubber, 200 kg carbon black, 101 kg silica and 120 kg steel.
- **Waste:** 50 kg, from one manufacturer [1]. Only 13 kg of it can be assigned to a step.
- **Whole-plant energy:** 9.6 GJ on average at ten large tire makers [2]. A US plant gives about 1,520 kWh of electricity and 5.8 GJ of gas (*calculated* from [3]).
- **Curing heat check:** warming the tires takes only 0.17 to 0.29 GJ. Measured steam use in one trial was about 5.3 GJ, so the presses and steam system set the demand, not the rubber.
- **Main gap:** no open source gives energy and scrap for each step of one passenger-tire plant.

## Tire class

| | **Passenger-car radial (selected)** | Truck tire (comparison) |
| --- | --- | --- |
| Mass per tire | 10 kg, size 205/55 R16 [1, section 2.1] | 54.4 kg (120 lb) [4, section 3] |
| Tires per tonne, *calculated* | **100** | 18.4 |
| Natural rubber | 18.2% [1] | 27% [4] |
| Synthetic rubber | 24.2% [1] | 14% [4] |
| Curing time | 10–15 min [5] | OPEN. Heavy tires at one plant take up to 5 h [6, p. 7], but these are not only truck tires |
| Decision | Best open data: composition, waste, curing tests and emissions | Not selected. More natural rubber, longer curing, and a retreading market that needs its own boundary |

Tire mass changes every figure quoted per tire. An average new passenger tire is listed at 11.3 kg (25 lb), or 88 per tonne, in an older US source [4]. A small 175/70 R13 tire weighs about 6.5 kg, or 154 per tonne [7, p. 6]. Nokian Tyres uses 10 kg as its average [8].

**Deployment: verified for passenger tires, not for our exact combination of data.** Nokian Tyres lists three factories in its passenger-car tire business: Nokia (Finland), Oradea (Romania) and Dayton (US) [9, p. 44]. The ten companies in the Tire Industry Project made 15.9 million tonnes in 2025, all classes together [2, p. 8]. Whether a named plant matches our size, recipe and energy use is unverified, so the issue's deployment flag stays as it is.

## Functional unit and boundary

**1,000 kg of finished, inspected tires at the plant gate, without rims.**

| Item | Place |
| --- | --- |
| Making rubber, carbon black, silica, oil and chemicals | Outside, purchased |
| **Compounding**: weighing, mixing, sheeting, cooling | **Inside** |
| Making, twisting and dip-treating **textile cord** | Outside. Bought ready to coat (**ASSUMED**) |
| Drawing and brass-plating **steel cord** and **bead wire** | Outside, purchased |
| **Rubber coating of cord and wire**, bead winding | **Inside** |
| **Component shaping**: warming, extrusion, calendering, cutting | **Inside** |
| **Tire building** | **Inside** |
| **Curing and finishing**: spraying, press, trimming, grinding, inspection | **Inside** |
| Boiler, compressed air, nitrogen supply, cooling water, building heat | **Inside** for energy. Nitrogen quantity OPEN |
| Curing bladders and molds | Outside. Bladder life is 200–250 cures [10, p. 12] |
| Treatment of waste and wastewater | Outside. Quantities are reported |
| Rims, transport, use, tire wear, retreading | Outside |
| End-of-life tires ([#1358](https://github.com/ChemE-as-Code/process-library/issues/1358)) | Outside |

## Material composition

Passenger tire 205/55 R16, percentages of tire mass from the manufacturer [1, section 2.1]:

| Material | % |
| --- | ---: |
| Synthetic rubber | 24.17 |
| Natural rubber | 18.21 |
| Carbon black | 19.00 |
| Precipitated silica | 9.65 |
| Steel wire, coated | 11.40 |
| Textile | 4.70 |
| Oil | 6.12 |
| Zinc oxide | 1.58 |
| Sulfur | 1.28 |
| Stearic acid | 0.96 |
| Recycled rubber | 0.50 |
| **Listed by the source** | **97.57** |
| Residual, *calculated* | 2.43 |
| **Total** | **100.00** |

- The residual probably holds accelerators, antidegradants, resins and wax (**ASSUMED**).
- Compound makes up 83.9% of the tire, by subtracting steel and textile (*calculated*).
- We use the percentages in the text, not the paper's Table 1. The authors state that they multiplied that table by an undisclosed factor of 0.8 to 1.2 to protect company data.
- The split of steel between belt cord and bead wire is **OPEN**.
- **Second source:** an older US list gives 14% natural rubber, 27% synthetic rubber, 28% carbon black, 14–15% steel and 16–17% for everything else [4]. It has no separate silica line.

## Process steps

### 1. Compounding (inside)

The [rubber compounding brief, #1231](1231-rubber-compounding.md) covers mixing up to uncured sheet. This brief continues from there.

**Reused from #1231:** the two-pass mixing sequence, the mixer electricity per pass (0.13 kWh/kg for the first, 0.07 for the last), the vapour factor for mixing (0.123 kg/t) and the heat capacity of cured rubber. **Not reused:** its recipe. That compound is a general-purpose SBR grade, not a tire compound.

**A tire needs several compounds.** The US EPA publishes a generic recipe for each part [11, pp. 4.12-3 to 4.12-6]. An older US source gives the share of each part in the tire's rubber [4, section 5]. We matched the two lists:

| Tire part | Share of rubber [4] | EPA compound | Main rubber | Mixer passes |
| --- | ---: | --- | --- | ---: |
| Tread | 32.6% | No. 6 | SBR and polybutadiene | 3 |
| Sidewall and tread base | 23.6% | No. 4 | Natural rubber and polybutadiene | 2 |
| Steel cord coating and undercushion | 13.4% | No. 3 | Natural rubber | 4 |
| Inner liner | 12.4% | No. 1 | Bromobutyl and natural rubber | 2 |
| Textile cord coating | 11.8% | No. 2 | Natural and synthetic rubber | 2 |
| Bead filler and bead coating | 6.2% | No. 5 | Natural rubber | 3 |

Putting undercushion with No. 3 and bead coating with No. 5 is **ASSUMED**. We read the shares as shares of compound mass (**ASSUMED**).

**Cross-check, *calculated*:** these recipes together would give 19.3% natural rubber, 23.0% synthetic rubber and 25.3% carbon black in the tire. Both rubber figures are within 1.2 points of the selected composition. Carbon black is higher because the EPA recipes contain no silica. A modern silica tread needs a silane reaction in the mixer; its recipe is **OPEN** here.

### 2. Reinforcement (coating inside, cord and wire bought)

- **Textile cord** carries the load from bead to bead. It is coated with rubber on a calender [11, p. 4.12-15]. Current tires often use polyester [12].
- **Steel cord** forms the belts under the tread. It is also coated on a calender.
- **Bead wire** is brass-plated, coated with rubber in an extrusion die and wound into hoops [11, p. 4.12-15].
- Cord type, wire diameter, coating thickness, and dip recipe and quantity are **OPEN**.

### 3. Component shaping (inside)

- **Extrusion** makes tread, sidewall and bead filler. Compound is fed warm from mills or cold, then cooled in air or water [11, p. 4.12-14].
- **Calendering** makes coated cord and the thin inner liner [11, p. 4.12-15].
- **Cutting** gives plies and belts their width and angle. Cooling comes first, because hot compound can start to cure.
- Line speeds, temperatures and cutting loss for passenger tires are **OPEN**.

### 4. Tire building (inside)

The parts are laid on a drum in this order: inner liner, plies, beads, belts, sidewalls and tread. The result is an uncured "green" tire [11, p. 4.12-15]. Cement and solvent are used in small amounts, and use differs strongly between plants. Cycle time and electricity are **OPEN**.

### 5. Curing and finishing (inside)

A silicone spray first stops the tire sticking to the mold. A heated press then cures it: a rubber bladder presses the tire against the mold from inside. Trimming, grinding for balance and inspection follow [11, p. 4.12-16].

| Condition | Value | Basis |
| --- | --- | --- |
| Mold temperature, sizes 195/75 and 205/70 | 166–179 °C (330–355 °F) | [5] |
| Steam pressure, same tests | 14–21 bar gauge (200–300 psig) | [5] |
| Curing time, same tests | 10–15 min | [5] |
| Second source, time | 12–15 min, above 149 °C (300 °F) | [12] |
| Second source, light tires | 170 °C, 15 bar, 10–15 min | [6, p. 7] |
| Trial press, passenger tire | 178 °C outside, 185 °C inside | [10, p. 5] |
| Press time computed for that trial | 723 s | [10, p. 10] |
| Bladder filling with steam, then nitrogen | Steam at 13–15 kg/cm², then gas at 18–28 kg/cm² | Typical ranges [13, background section] |
| **Reference case** | **170 °C mean tire temperature, 723 s in the press** | **ASSUMED** from the rows above |

Saturated steam at 185 °C has only 11.2 bar absolute (*calculated*, IAPWS-IF97). The higher pressures above must therefore come from hotter steam or from added nitrogen. Which one applies in [5] is **OPEN**.

**Proposed size: 5.6 million tires a year in 8,000 h**, as in audit NC0339 [3]. That is 700 tires per hour or 56 kt a year. With 723 s in the press and 120 s for loading (**ASSUMED**), about 164 mold places are needed (*calculated*).

## Mass balance

**Basis: composition and total waste from the same manufacturer [1].** Waste is about 0.5 kg per 10 kg tire, so 50 kg/t. All losses are taken to have the composition of the tire (**ASSUMED**). The balance closes by construction because the feed is found from the outputs.

| Purchased material | kg per 1,000 kg of tires, *calculated* |
| --- | ---: |
| Synthetic rubber | 253.9 |
| Natural rubber | 191.3 |
| Carbon black | 199.6 |
| Precipitated silica | 101.4 |
| Steel cord and bead wire | 119.7 |
| Textile cord | 49.4 |
| Oil | 64.3 |
| Zinc oxide | 16.6 |
| Sulfur | 13.4 |
| Stearic acid | 10.1 |
| Recycled rubber | 5.3 |
| Other chemicals (residual) | 25.5 |
| **Total in** | **1,050.3** |

Rounded lines may differ from the totals by 0.2 kg. Of the total, 881 kg is compound.

| Output | kg | Basis |
| --- | ---: | --- |
| **Finished tires** | **1,000.0** | Functional unit |
| Uncured scrap: compound sold or dumped | 3.8 | 0.43% of compound (1,999 of 466,000 kg) [6, p. 16] |
| Uncured scrap: component preparation | 6.5 | 0.65% of throughput [6, p. 18] |
| Rejected cured tires | 2.7 | 0.27% for light tires [6, p. 18] |
| Trimmings, grinding dust, other cured scrap, cord and wire scrap | **OPEN** | Included in the next line |
| Waste not assigned to a step | 37.0 | Difference to 50 kg [1] |
| Vapours from curing | 0.19 | Mean of four tires, 0.22 g per kg of rubber [14, "Tire Cure", row 2] |
| Vapours from mixing | 0.11 | From #1231, for a different recipe (**ASSUMED**) |
| **Total out** | **1,050.3** | |

- **The scrap split comes from another plant.** Source [6] covers one month of 2000 at a Swedish works that makes tires for farm, forest and industrial machines, light transport and motorcycles. Only 18% of its cured output was light tires. The split shows an order of magnitude.
- **Rework is separate.** That plant re-mixed 2.7% of its compound [6, p. 16], which would be 24 kg/t here. It circulates and does not change the feed.
- **Solvent, release spray, water and packaging are not in the balance.** Solvent use is about 2 kg/t [1].

### Sensitivity: waste and composition

Each case is recomputed in full, vapours included. Values are kg per 1,000 kg of finished tires.

| Case | Total feed | Natural rubber | Synthetic rubber | Carbon black | Silica | Steel |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 13 kg waste: only the assigned lines | 1,013.3 | 184.5 | 244.9 | 192.5 | 97.8 | 115.5 |
| **Reference: 50 kg waste** | **1,050.3** | **191.3** | **253.9** | **199.6** | **101.4** | **119.7** |
| 69.7 kg waste: industry average [2, p. 10] | 1,070.0 | 194.8 | 258.6 | 203.3 | 103.3 | 122.0 |
| 141.5 kg excess: Nokian Tyres, 2025 | 1,141.8 | 207.9 | 276.0 | 216.9 | 110.2 | 130.2 |
| 50 kg waste, older passenger composition [4] | 1,050.3 | 147.0 | 283.6 | 294.1 | not listed | 152.3 |
| 50 kg waste, truck composition [4] | 1,050.3 | 283.6 | 147.0 | 294.1 | not listed | 152.3 |

- The industry average counts all site waste, not only materials that belong in a tire.
- **The Nokian case is a stress test, not a scrap rate.** The company used 135,167 t of raw materials [9, p. 85]. Its output is not stated. We calculate about 118,400 t from its energy use (358 GWh at 3.03 kWh/kg [8, 9]) and from its emissions (13,475 t CO₂e at 114 kg/t [9]); the two results differ by 0.4%. The 14% excess may include stock changes and the start-up of a new factory.
- The last two cases use 14.5% steel, the middle of the source's range. They treat only steel as non-compound, because the source hides textile in "other".

## Energy

### Whole plant

These figures cover all steps, utilities and mostly building heat. **None of them belongs to a single step.**

| Source | Electricity | Gas or other | Total, GJ/t |
| --- | ---: | ---: | ---: |
| Ten large tire makers, all classes, 2025 [2, p. 9] | not split | not split | **9.6** |
| Nokian Tyres, 2025 [8] | not split | not split | 10.9 (3.03 kWh/kg) |
| Nokian factory in Dayton, 2025 [9, p. 76] | 40% of energy | 60% gas | Tonnage OPEN |
| US audits, median plant (NC0339) [3] | 1,524 kWh/t | 5.8 GJ/t | 11.3 |

**Use 1,524 kWh of electricity and 5.8 GJ of natural gas per tonne for a first inventory, with 7.5 to 12.2 GJ/t as the range.** This rests on the audits below and on 10 kg per tire (**ASSUMED**), because the audits count tires and do not give their mass or class.

| Audit | State, year | Tires per year | kWh/tire | Gas, MJ/tire | GJ/t at 10 kg |
| --- | --- | ---: | ---: | ---: | ---: |
| UA0085 | Mississippi, 2012 | 14,000,000 | 9.7 | 40.5 | 7.5 |
| TT0132 | Tennessee, 2014 | 3,366,000 | 8.3 | 46.5 | 7.7 |
| **NC0339** | **Virginia, 2006** | **5,600,000** | **15.2** | **57.8** | **11.3** |
| LL0289 | Arkansas, 2008 | 9,500,000 | 15.7 | 65.5 | 12.2 |
| SU0318 | New York, 2012 | 3,500,000 | 25.6 | 175.4 | 26.8 |

All values are *calculated* from [3] with 1 MMBtu = 1,055 MJ. We took audits that list tires as the product, more than 1 million a year and a gas figure. We left out repeat audits of what looks like the same plant (MS0322 and MS0378 match UA0085) and one plant for bus and light-truck tires. NC0339 is the median for both electricity and gas. SU0318 probably makes heavier tires and is left out of the range (**ASSUMED**).

### By step

| Step | Electricity | Steam or fuel | Status |
| --- | ---: | ---: | --- |
| Compounding, mixer only | 251 kWh/t | None needed | *Calculated*, see below |
| Mills, extruders, calenders | OPEN | OPEN | At [6], 0.65 kWh per kg of prepared components (p. 13). Old, mostly heavy tires: not used |
| Cutting and tire building | OPEN | None expected | No source |
| Curing | OPEN | 5.3 GJ/t as steam | One trial, *calculated* below. Probably high |
| Finishing and inspection | OPEN | None expected | No source |
| Utilities and building heat | OPEN | OPEN | Can be large: 57% of the steam at [6] heated buildings (p. 9) |

**Mixer.** We give each pass before the last 0.13 kWh/kg and the last pass 0.07, as in #1231. Weighted with the parts table, the average is 0.285 kWh per kg of compound, or 251 kWh/t of tires for 881 kg. Two passes for every compound would give 176 kWh/t. Applying these figures to tire recipes is **ASSUMED**. The Swedish plant reports 1.72 kWh/kg for its mixing lines, which were about 35 years old [6, p. 11]. That is six times our figure, so mixing energy needs a measured value.

### Heat check of curing

How much heat do the tires themselves need?

| Item | Low case | High case |
| --- | ---: | ---: |
| Heat capacity of compound, kJ/(kg K) | 1.292, measured on cured SBR (see #1231) | 2.0, **ASSUMED** |
| Heat capacity of 1,000 kg of tires, kJ/K | 1,201 | 1,795 |
| Temperature rise from 25 °C | 145 K, to 170 °C | 160 K, to 185 °C |
| **Heat to warm the tires, MJ/t** | **174** | **287** |
| Heat released by the curing reaction, MJ/t | 7 | 7 |

- The sum uses 839 kg of compound, 114 kg of steel at 0.49 and 47 kg of textile at 1.3 kJ/(kg K). The last two heat capacities are **ASSUMED**.
- The reaction heat is 18.4 kJ per mole of sulfur [15, Table 3 and text] with 12.8 kg of sulfur per tonne. It was measured on a natural rubber compound, so using it here is **ASSUMED**. It is not deducted.

**Compare with measured steam.** A Chinese trial on a passenger tire used 26.5 kg of steam per tire [10, p. 12]. The paper prints this number next to 3.72 kWh for an electric mold without saying which is which; the units make it clear. The tire's mass is not given.

- Condensing 26.5 kg of steam at 185 °C gives 52.9 MJ per tire, or **5.3 GJ/t** at 10 kg per tire (**ASSUMED**).
- The tires take up 3 to 5% of that. The rest heats press, mold, bladder and pipes, or leaves with condensate and leaks.
- **Plausibility:** four of the five audited plants burn 40 to 66 MJ of gas per tire for the whole site. A boiler must burn more than 53 MJ to deliver 53 MJ of steam. The trial is therefore at or above what these plants could spend on curing.
- The electric mold in the same trial used 3.72 kWh, or 1.3 GJ/t. That is still about five to eight times the heat the tires need.

**Result:** curing steam lies between 0.17 GJ/t, the physical minimum, and about 5 GJ/t. A tighter figure needs plant data. It cannot be derived from the tire alone.

### Water

Industry average withdrawal is 5.5 m³/t [2, p. 10]. The selected manufacturer reports 45 L per tire, or 4.5 m³/t [1]. Losses and discharge are **OPEN**.

## Emissions and hazards

EPA tested curing of two passenger sizes, 195/75 and 205/70, on a full-size press. It rates all these factors **E, its lowest grade** [14].

| Release | Per 1,000 kg of tires | Status |
| --- | ---: | --- |
| Organic vapour from curing | 0.15–0.26 kg | *Calculated* from [14, "Tire Cure", row 2] with 841 kg of compound cured |
| of which listed hazardous organics | 46–89 g | *Calculated* from row 4 |
| of which carbon disulfide | 0.4–11 g | *Calculated* from row 25 |
| Organic vapour from extruding and calendering | Below 0.06 kg | *Calculated* upper bound. Highest factor of each step on all 881 kg |
| Solvent | About 2 kg used | [1]. EPA assumes that all of it evaporates if there is no capture [11, p. 4.12-14] |
| Company-wide organic vapour, Nokian Tyres | 0.64 kg | *Calculated*: 75.7 t [9, p. 85] over 118,400 t |
| Dust, Nokian tire factories | 0.50 kg | *Calculated*: 58.9 t [9, p. 85] over 118,400 t |
| Grinding dust | **OPEN** | Depends on how much rubber is ground off |
| Nitrosamines and other curing fume components | **OPEN** | |

**Hazards: not assessed.** A later model must cover:

- **Curing fume.** A US review reports more breathing problems and chronic lung disease among workers in curing, mixing and finishing [16]. It also describes cancer studies of rubber workers. Most of these cover people employed between 1940 and 1975.
- **Solvents and cements.** The same review discusses solvent exposure and leukaemia [16]. Vapours can also ignite. Water-based release sprays exist [11, p. 4.12-16].
- **Dust.** Mixing releases fine powders and grinding releases rubber dust. Both need extraction and filters [11, p. 4.12-16].
- **Fire.** In 2007 an electrical fault started a fire at a calender in a tire factory in Amiens [17]. In 1998 a fire in the tire store of a French retreader destroyed more than half of a 4,400 m² building [18]. Tires, compound and rubber dust all burn.
- **Pressure and heat.** Presses hold steam and nitrogen at 14 to 21 bar. Nitrogen can displace air in pits and closed rooms (our own engineering judgement).
- **US rules.** In 2024 EPA set first limits for rubber mixing at tire plants. Congress revoked them in May 2025, so the 2020 rule applies [19]. Limits for solvents and European permit limits are **OPEN**.

## Links to the library

| Feed | kg/t | Library item | What to watch |
| --- | ---: | --- | --- |
| Compound, all types | 881 | [Compounding brief, #1231](1231-rubber-compounding.md) | Covers one SBR recipe, not the six above |
| Synthetic rubber | 254 | [`polybutadiene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/polybutadiene-1), [SBR brief, #1155](1155-styrene-butadiene-rubber.md), [butyl brief, #1110](1110-butyl-rubber.md) | Split between types OPEN. The inner liner needs brominated butyl |
| Natural rubber | 191 | [Natural rubber brief, #816](816-natural-rubber.md) | That brief models latex concentrate, not the dry rubber used here |
| Carbon black | 200 | [`carbon-black-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/carbon-black-1) | Concept design without product grades |
| Precipitated silica | 101 | [Silica brief, #1236](1236-synthetic-amorphous-silica.md) | Silane coupling agent has no supplier here |
| Steel cord and bead wire | 120 | Screening activity `steel-wire-drawn` | Brass plating, fine drawing and twisting are missing |
| Textile cord | 49 | Screening activity `polyester-fibre`; [`polyamide-66-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/polyamide-66-1) for nylon | Spinning to tire cord and dip treatment are missing |
| Cord dip | OPEN | [Resorcinol brief, #1230](1230-resorcinol.md), [`formaldehyde-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/formaldehyde-1) | Upstream of our boundary |
| Zinc oxide | 17 | Screening activity `zinc-oxide-zinc-metal-indirect-process` | Tier 0 estimate |
| Sulfur | 13 | [`sulfur-recovery-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/sulfur-recovery-1) | Rubber grade needs grinding |
| Accelerators, antidegradants | Within 25 | [Rubber chemicals brief, #1527](1527-rubber-chemicals.md) | Split OPEN |
| Steam | OPEN | [`utility-steam-ng-boiler`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/utility-steam-ng-boiler) | Makes steam at 11 bar absolute, just below the pressure for 185 °C |
| Nitrogen | OPEN | [`asu-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/asu-1) | Tire plants may make their own |

## Decision and next steps

**Keep P3.** Class, boundary, composition and whole-plant energy support a screening inventory. A step-by-step model does not yet have enough data.

Before a process folder is started, obtain in this order:

1. Metered steam or gas for curing at one passenger-tire plant, with tire mass and number of cures.
2. Monthly waste of the same plant by type: uncured compound, coated cord, wire, trimmings and rejected tires.
3. Electricity by department: mixing, extrusion, calendering, building, curing, compressed air.
4. A bill of materials by tire part, with cord type, bead wire and belt cord separated.
5. A silica tread recipe with silane, and mixing energy for it.
6. Solvent, release spray and nitrogen per tire.
7. A product specification: load and speed rating, balance limits and rejection criteria.

## Source register

All sources were read on 30 December 2026. "Read" means that we opened the cited part. Only facts are used, in our own words and units.

1. Piotrowska, K. and others (2019), [*Assessment of the Environmental Impact of a Car Tire throughout Its Lifecycle Using the LCA Method*](https://pmc.ncbi.nlm.nih.gov/articles/PMC6947500/), Materials 12, 4177. Sections 2.1 and 2.2.4. Read. CC BY 4.0. **Its electricity figures are not used:** the text says 6 MJ per tire and Table 1 says 829 MJ.
2. Tire Industry Project (2026), [*Key Performance Indicators for TIP Members 2021–2025*](https://tireindustryproject.org/wp-content/uploads/2026/10/Sustainability-Driven-Key-Performance-Indicators-for-TIP-Members-2021-2025.pdf), pp. 8–10. Read. Copyright WBCSD; facts only.
3. Industrial Training and Assessment Centers, [assessment database](https://itac.university/download), file of 30 December 2026. Records [UA0085](https://itac.university/assessment/UA0085), [TT0132](https://itac.university/assessment/TT0132), [NC0339](https://itac.university/assessment/NC0339), [LL0289](https://itac.university/assessment/LL0289) and [SU0318](https://itac.university/assessment/SU0318). Read in the download, not on the record pages. [CC BY 4.0 by its OpenEI record](https://data.openei.org/submissions/281), as recorded in #1231. Changes: metric units, divided by output.
4. Scrap Tire Management Council, [*Scrap Tire Characteristics*](https://energyjustice.net/files/tires/scrapchn.html), sections 3 and 5. Read as a copy on another organisation's site. Undated, no licence stated; facts only.
5. US EPA, [background document for AP-42 Section 4.12](https://www.epa.gov/sites/default/files/2020-10/documents/db04s12.pdf), section 3.2.1. Read. US federal publication; facts only.
6. Stankevičiūtė, L., [*Energy Use and Energy Management in Tyre Manufacturing: the Trelleborg 1 Case*](https://www.lumes.lu.se/sites/lumes.lu.se/files/stankeviciute_loreta.pdf), master's thesis, Lund University. Pages 7, 9, 11, 13, 16 and 18. Read in part. Copyright; facts only. Data from 1999 and April 2000.
7. Continental AG, [*Life Cycle Assessment of a Car Tire*](https://www.proyectaryproducir.com.ar/public_html/Seminarios_Posgrado/Material_de_referencia/LCA%20of%20a%20Car%20Tire%20-%20Continental.pdf), pp. 4 and 6. Read in part, as a copy on another site. Copyright; facts only. Data from 1990 to 1997.
8. Nokian Tyres, web pages on [emissions and energy](https://company.nokiantyres.com/sustainability/climate-and-the-environment/emissions-and-energy/) and [environmental footprint](https://company.nokiantyres.com/sustainability/climate-and-the-environment/minimizing-environmental-impacts/). Read. Copyright; facts only.
9. Nokian Tyres, [*Sustainability Statement 2025*](https://nokiantyres.studio.crasman.cloud/pub/Corporate%20Web/PDF/Annual%20Reports/Nokian_Tyres_Sustainability_Statement_2025.pdf), printed pp. 44, 76–78 and 85. Read in part. Copyright; facts only. The web page [8] gives 127 kg CO₂e/t for Finland and the US only; the statement gives 114 kg for the tire factories.
10. Zhang, J. and others (2020), [*Energy-Saving Performance and Production Accuracy of the Direct-Pressure Tire Curing Technology*](https://doi.org/10.3390/app10010079), Applied Sciences 10, 79. Pages 5, 10 and 12. Read in the [Semantic Scholar copy](https://pdfs.semanticscholar.org/34a3/822149eefb405a311695ceb986ba8fe5de08.pdf). CC BY 4.0, as printed in the paper.
11. US EPA, [AP-42, Section 4.12, *Manufacture of Rubber Products*](https://www.epa.gov/sites/default/files/2020-10/documents/d04s12.pdf), 2008. Recipes, pp. 4.12-3 to 4.12-6; process, pp. 4.12-14 to 4.12-16. Read. US federal publication, public domain.
12. US Tire Manufacturers Association, [*How a Tire Is Made*](https://www.ustires.org/tires-101/how-tire-made). Read. Copyright; facts only.
13. Sumitomo Rubber Industries, [US 5,240,669](https://patentimages.storage.googleapis.com/pdfs/US5240669.pdf), vulcanizing method with alternating heating and pressurizing steps. Background and description read. The text scan had no usable line numbers, so column and line are **OPEN**. Its example cycle is longer than for passenger tires and is not used. US patent; facts only.
14. US EPA, [emission factor tables for Section 4.12](https://www.epa.gov/sites/default/files/2020-10/rel04s12.xls), sheets "Tire Cure - 30800107", "Extrude - 30800112" and "Calender - 30800115". Row numbers are those of the spreadsheet. Read. US federal publication, public domain.
15. Cataldo, F., [*Thermochemistry of Sulfur-Based Vulcanization and of Devulcanized and Recycled Natural Rubber Compounds*](https://pmc.ncbi.nlm.nih.gov/articles/PMC9916552/), 2023. Vulcanization enthalpy section read. CC BY 4.0.
16. US NIOSH (1993), [special hazard review of the rubber products industry](https://archive.cdc.gov/www_cdc_gov/niosh/docs/93-106/default.html), publication 93-106. Read in part. US federal publication; facts only.
17. French Ministry for Ecological Transition, ARIA accident database, [record 33793](https://www.aria.developpement-durable.gouv.fr/accident/33793_en/?lang=en). Read. Facts only.
18. ARIA accident database, [record 12878](https://www.aria.developpement-durable.gouv.fr/accident/12878_en/?lang=en). Read. Facts only.
19. US EPA, [rule page for rubber tire manufacturing](https://www.epa.gov/stationary-sources-air-pollution/rubber-tire-manufacturing-national-emission-standards-hazardous). Read, with the [2024 fact sheet](https://www.epa.gov/system/files/documents/2024-11/fact-sheet_rubber-tire-rtr-final.pdf). US federal publications, public domain.

**Could not be read (OPEN):**

- US regulation 40 CFR part 63, subpart XXXX: eCFR returned an access check. Solvent limits are therefore not quoted.
- IARC Monograph 100F, rubber industry: one address no longer exists and the other returned a captcha. The cancer classification is therefore not quoted.
- US patents 12,128,643 and 4,779,206 on curing: the patent office server returned a rate limit.

None of these was tried again.

**Classification only:** the Ullmann chapters *Tires* and *Rubber, 10. Technology*, named in the issue. They were not opened; no value or text comes from them.
