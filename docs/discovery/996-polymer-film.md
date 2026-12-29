# Polymer film production: biaxially oriented polypropylene film

[Issue #996](https://github.com/ChemE-as-Code/process-library/issues/996) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** Calculation maturity is not assessed and no process ID is reserved.

**Recommendation: model 17 µm transparent, heat-sealable, biaxially oriented polypropylene (BOPP) packaging film, made
on a tenter-frame line from bought polypropylene pellets.** One tonne of slit film covers about **64,500 m²** and takes
about **1,018 kg of resin and additives**. About a fifth of what the extruder melts is trim and scrap coming back.

**The library's energy value for BOPP film looks high.** It comes from an average of three polypropylene films, only one
of which is BOPP. A film maker's own site figures give about **2.2 kWh/kg** in total, against 3.5 kWh/kg in the library.
Those figures also cover other film products, so a metered BOPP line is the main data gap.

Numbers in brackets refer to the [source register](#source-register). For US patents, "col. 8:45–48" means column 8,
lines 45 to 48 of the printed patent. **ASSUMED** marks our own choices, *calculated*
marks our arithmetic, and **OPEN** marks what we could not source. Tonnes are metric.

## Product

| Item | Reference case | Basis |
| --- | --- | --- |
| Grade | Transparent BOPP film, heat-sealable on both sides, treated and printable | [1, p. 5] |
| Thickness | 17 µm | [1, p. 5] |
| Structure | Homopolymer core with two thin copolymer seal layers | Three layers **ASSUMED**. Layer thicknesses **OPEN** |
| Mass per area | 15.5 g/m² | [1, p. 5] |
| Density | 912 kg/m³ | *Calculated*: 15.5 g/m² / 17 µm |
| Composition | More than 97% polypropylene, less than 3% additives and masterbatch | [1, p. 8] |
| Uses | Printing, form-fill-seal packaging, lamination | [1, p. 5] |
| **Functional unit** | **1,000 kg of slit film on rolls at the plant gate, equal to 64,516 m²** | *Calculated*: 1,000 / 0.0155 |

**Check of kg against m².** The [tape brief](1685-pressure-sensitive-tapes.md) assumes 905 kg/m³ for BOPP. At 17 µm that
gives 15.39 g/m², which is 0.7% below the declared 15.5 g/m².

**Why this product.** The film is sold today, one producer declares its mass and composition, and the tape brief already
lacks a producer for its BOPP backing.

## Routes and demonstrated scale

| Route | How the film is formed | Demonstrated scale | Decision |
| --- | --- | --- | --- |
| **Tenter frame** | Cast sheet, stretched lengthwise over rolls, then crosswise in an oven | One line rated at **81,200 t/a**, started June 2025 [2]. Another, 10.4 m wide, passed 600 m/min and **7,600 kg/h** [3]; film thickness **OPEN** | **Reference** |
| Double bubble | Tube is cast, reheated and blown, stretching both ways at once | In commercial use at Innovia Films, which runs both bubble and tenter lines [4]. Output per line **OPEN** | Variant for balanced film |
| Cast, not oriented | Melt is chilled on a roll and wound | One line of **22,000 t/a**, started March 2025 [5, PDF p. 7]. Another is rated at up to 2,300 kg/h gross [6] | Variant |
| Blown | Tube of melt is inflated and air-cooled | Large three-layer lines typically give **1,000–3,000 kg/h** [7] | Variant for polyethylene |

These are ratings and supplier statements, not audited production.

**The film thickness behind the record output is OPEN.** The article [3] gives the line's width, speed and hourly output,
but no thickness. It does not say that the speed and the output were reached together, or whether the output is wound
film or melt. A thickness can only be inferred on conditions (all **ASSUMED**): both records held at the same time, the
full 10.4 m was sold film, the line ran without a stop, and the film had the density of the reference grade.

- Area made: 10.4 m × 600 m/min × 60 min/h = 374,400 m²/h.
- 17 µm film at that rate: 374,400 × 0.0155 = 5,803 kg/h, less than the 7,600 kg/h reported.
- If 7,600 kg/h is wound film: 7,600 / 374,400 = 20.3 g/m², and 20.3 / 0.912 = **about 22 µm**.
- If 7,600 kg/h is melt with 15% edge trim: 7,600 × 0.85 / 374,400 = 17.3 g/m², or **about 19 µm**.

These results (*calculated*) are not evidence of what the line ran. If the two records came from different runs, no
thickness follows from them. A model should therefore set output, speed and thickness together from one run.

## Boundary and process chain

**In:** polypropylene pellets, masterbatch, electricity, fuel, cooling water and packaging.
**Out:** slit film rolls, exported scrap, filter waste, oven exhaust and heat to cooling.
**Outside:** polymer and additive manufacture, metallising, coating, lamination and printing.
[Photographic film](1616-photographic-film-paper.md) and [tapes](1685-pressure-sensitive-tapes.md) have their own briefs.

| Step | What happens | Reference value |
| --- | --- | --- |
| Melting | Pellets, masterbatch and returned scrap are melted. Side extruders feed the seal layers | Die at 240–250 °C [8, p. 7, ¶ 0055]; 240 °C used |
| Filtration | Screens hold back gels and dirt | 0.2% of the melt lost (**ASSUMED**) |
| Casting | Melt sets on a chill roll | Roll at 90 °C [9, Table 3 and col. 26:66–67] |
| Lengthwise stretching | Heated rolls run at rising speed | 4.6 times at 137 °C, then annealed at 126 °C [9, Table 3 and col. 27:7–12] |
| Crosswise stretching and heat setting | Clips pull the web wide in an oven, then let it relax slightly | About 9 times [9, Table 3, row TDO3, upper value]; oven zones 140–175 °C [9, col. 27:36–37]; web taken to 165 °C (**ASSUMED**) |
| Edge trimming | Thick edges held by the clips are cut off, chopped and returned | Up to 25% by weight of the material [10, col. 1:36–37]; 15% **ASSUMED** |
| Surface treatment | Corona or flame raises the surface energy for printing | 36–45 mN/m preferred [10, col. 8:7–9]. Power **OPEN** |
| Winding and slitting | Mill rolls are cut to customer width | 7% lost to slitting, start-up, breaks and off-grade (**ASSUMED**) |
| Scrap recovery | Slitting scrap is re-pelletised | 80% returned, 20% sold (**ASSUMED**) |

The settings from [9] are for the pilot line that made its examples IE1, IE2 and CE1. The patent describes that line as
close to full-scale commercial lines [9, col. 26:31–36].

## Material balance

All values are *calculated* per 1,000 kg of slit film.

1. Wound film: 1,000 / 0.93 = **1,075.3 kg**, so slitting scrap is 75.3 kg.
2. Melt cast: 1,075.3 / 0.85 = **1,265.0 kg**, so edge trim is 189.8 kg.
3. Extruder feed: 1,265.0 / 0.998 = **1,267.6 kg**, so filter waste is 2.5 kg.
4. Slitting scrap returned: 75.3 × 0.80 = **60.2 kg**, so 15.1 kg is exported.
5. Fresh feed: 1,267.6 − 189.8 − 60.2 = **1,017.6 kg**, of which 2% is masterbatch (**ASSUMED**, below the 3% limit
   in [1]).

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Polypropylene | 997.2 | Slit film | 1,000.0 |
| Additive masterbatch | 20.4 | Scrap exported | 15.1 |
| | | Filter waste | 2.5 |
| **Total** | **1,017.6** | **Total** | **1,017.6** |

**The balance closes by construction**, because fresh feed is found by difference. The residual is zero at the precision
shown. Vapours and dust are left out, since their amounts are **OPEN**.

**The internal return is plausible.** It is 250.0 kg, or 19.7% of the extruder feed. A producer's patent prefers 5–40%
recycled material [11, col. 4:18–21] and reports film made with about 22% [11, Example 1, col. 12:21–23]. That film was
for capacitors, so this is not a check on packaging film.

### Packaging

The declaration gives the distribution packaging per kg of this film [1, p. 8]. Per tonne of film (*calculated*, × 1,000):

| Packaging | kg per kg of film | kg per t of film |
| --- | ---: | ---: |
| Wood: end boards, pallets, timber | 0.0854 | 85.4 |
| Paper cores and cardboard discs | 0.0062 | 6.2 |
| Polypropylene plugs and strapping | 0.0023 | 2.3 |
| Polyethylene stretch film | 0.0011 | 1.1 |
| **Total** | **0.0950** | **95.0** |

Wood is 85.4 / 95.0 = 90% of the mass. A roll with its packaging therefore weighs 1,095 kg per tonne of film. Packaging
is outside the balance above, and the source does not say how often pallets are reused (**OPEN**).

### Sensitivity

| Change from the reference (each **ASSUMED**) | Fresh feed, kg | Extruder feed, kg |
| --- | ---: | ---: |
| **Reference** | **1,018** | **1,268** |
| Edge trim 10% | 1,017 | 1,197 |
| Edge trim 25%, the upper limit in [10, col. 1:36–37] | 1,018 | 1,437 |
| Slitting loss 3% | 1,009 | 1,215 |
| Slitting loss 10% | 1,025 | 1,310 |
| All slitting scrap exported | 1,078 | 1,268 |
| All slitting scrap returned | 1,003 | 1,268 |

**Edge trim costs energy, not resin.** Resin use depends on how much scrap leaves the site.

## Energy

### Heat the film must take up

| Step | Web temperature | kJ/kg | Mass, kg | MJ per t of film | kWh per t of film |
| --- | --- | ---: | ---: | ---: | ---: |
| Melting | 25 to 240 °C | 600.5 | 1,267.6 | 761 | 211 |
| Reheating for lengthwise stretching | 90 to 137 °C | 109.4 | 1,265.0 | 138 | 38 |
| Reheating in the oven | 126 to 165 °C | 98.0 | 1,265.0 | 124 | 34 |
| **Total** | | | | **1,024** | **284** |
| Removed at casting | 240 to 90 °C | 469.2 | 1,265.0 | 594 | 165 |

All duties are *calculated*: MJ = kJ/kg × mass / 1,000, and kWh = MJ / 3.6. The web is taken as uniform, although the
edges are thicker.

**Inputs.** The property data are those of [12], as coded in
[`processes/polypropylene-1/scripts/balance.py`][pp1-balance]. T is in K (°C + 273.15), and a mole is one C₃H₆ repeat
unit.

| Input | Value | Basis |
| --- | --- | --- |
| Heat capacity, amorphous and molten, J/(mol K) | c_a = 42.9561 + 0.151291 T | [12, eq. 9], 260–600 K |
| Heat capacity, crystalline, J/(mol K) | c_c = −64.551 + 0.3837 T + 1.5912 × 10⁶ / T² | [12, eq. 5], 230–350 K. **Extrapolated** above 350 K |
| Heat of fusion, fully crystalline, Δh_f | 6,940 J/mol | [12] |
| Melting temperature, T_m | 460.7 K (187.5 °C) | [12], equilibrium value |
| Crystallinity, w | 0.5 for pellets and web at every step | **ASSUMED** |
| Molar mass of the repeat unit, M | 42.081 g/mol | [`processes/polypropylene-1/process/materials.yaml`][pp1-materials] |

**Equations.** Integrating the heat capacities from T₁ to T₂ gives, in J/mol:

```text
A(T1,T2) = 42.9561 (T2 - T1) + (0.151291 / 2) (T2² - T1²)
C(T1,T2) = -64.551 (T2 - T1) + (0.3837 / 2) (T2² - T1²) - 1.5912e6 (1/T2 - 1/T1)

Below T_m:    q = [w C(T1,T2) + (1 - w) A(T1,T2)] / M
Through T_m:  q = {w [C(T1,Tm) + Δh_f] + (1 - w) A(T1,Tm) + A(Tm,T2)} / M
```

J/mol divided by g/mol gives J/g, which equals kJ/kg.

| Step | T₁ to T₂, K | C, J/mol | A, J/mol | q, kJ/kg |
| --- | --- | ---: | ---: | --- |
| Melting, solid part | 298.15 to 460.70 | 15,055 | 16,313 | (0.5 × 15,055 + 0.5 × 16,313) / 42.081 = 372.7 |
| Melting, fusion | at 460.70 | | | 0.5 × 6,940 / 42.081 = 82.5 |
| Melting, melt part | 460.70 to 513.15 | | 6,117 | 6,117 / 42.081 = 145.4 |
| **Melting, total** | 298.15 to 513.15 | | | 372.7 + 82.5 + 145.4 = **600.5** (unrounded sum) |
| **Lengthwise reheating** | 363.15 to 410.15 | 4,441 | 4,768 | (0.5 × 4,441 + 0.5 × 4,768) / 42.081 = **109.4** |
| **Oven reheating** | 399.15 to 438.15 | 4,102 | 4,145 | (0.5 × 4,102 + 0.5 × 4,145) / 42.081 = **98.0** |
| Solid from 25 to 90 °C | 298.15 to 363.15 | 5,006 | 6,044 | (0.5 × 5,006 + 0.5 × 6,044) / 42.081 = 131.3 |
| **Casting, removed** | 513.15 to 363.15 | | | 600.5 − 131.3 = **469.2** |

**Limits of this method.** The oven step stays below T_m, so it has no heat of fusion. Real film partly melts and
recrystallises near 165 °C, and that heat is left out. The casting value assumes the web reaches 50% crystallinity on the
chill roll; a less crystalline web gives off less heat there.

**This is the heat taken up by the film, not a consumption.** It leaves out oven exhaust air, drive losses, fans,
chillers, corona treatment and scrap recovery. The site figures below are nearly eight times larger, though they cover
more than BOPP lines. Exhaust flow is **OPEN**.

### Site energy of a film maker

Cosmo First reports its total energy use, together with energy per tonne of output [5, PDF p. 62].

| Item | 2024–25 | 2023–24 |
| --- | ---: | ---: |
| Electricity, million MJ | 748.0 | 692.0 |
| Fuel, million MJ | 410.2 | 409.4 |
| Total per tonne of output, MJ | 7,876 | 7,777 |
| Output, t (*calculated*) | 147,050 | 141,624 |
| **Electricity, kWh/kg** (*calculated*) | **1.41** | **1.36** |
| **Fuel, MJ/kg** (*calculated*) | **2.79** | **2.89** |
| Share of electricity (*calculated*) | 65% | 63% |

**These are not values for BOPP film alone.** The company had 196,000 t/a of BOPP capacity, but also cast, polyester,
coated, metallised and laminated film [5, PDF p. 24]. It does not define output. Film that is made and then coated may
count twice, which would make the energy per tonne look too low. The company states that the figures had no independent
assurance.

### Comparison with the library

The activity is `polypropylene-film-biaxially-oriented` in
[`lci/open/plastics-conversion.yaml`][plastics-conversion.yaml]. This brief does not change it.

| Per kg of film | Library | This brief | What the evidence says |
| --- | ---: | ---: | --- |
| Polypropylene, kg | 1.053 | 1.018, with additives | The library's 5% loss fits a plant that exports most of its slitting scrap. Neither value is measured |
| Electricity, kWh | 2.10 | 1.41, site average | Library is 1.5 times higher |
| Heat or fuel, MJ | 5.04 | 2.79, site average | Library is 1.8 times higher |
| Total, kWh | 3.50 | 2.19, site average | Library is 1.6 times higher |
| Share of electricity | 60% | 63–65% | **Supports the assumed 60/40 split** |

**Three reasons to revisit the library value:**

1. **The source is not specific to BOPP.** The 5,420 Btu/lb is the mean of three polypropylene films: biaxially
   oriented, unoriented and microporous [13, Table A2-1, PDF p. 65]. The three separate values are not given there.
2. **Fuel is counted as delivered heat.** The source gives energy used on site, but `heat-natural-gas-furnace`
   ([`lci/open/fuels-waste.yaml`][fuels-waste.yaml]) is per MJ of heat delivered, at a furnace efficiency of 87% that
   the library marks **ASSUMED**. The library therefore burns 5.04 / 0.87 = 5.80 MJ of gas.
3. **A supplier study points lower.** Brückner and envistra put plant energy at about 12% of 2.744 kg CO₂ per kg of BOPP
   film [14], or 0.33 kg (*calculated*). Natural gas emits 0.20158 kg CO₂ per kWh of net calorific value [16], so
   furnace heat at 87% efficiency carries 0.20158 / 3.6 / 0.87 = 0.0644 kg CO₂ per MJ delivered (*calculated*). The
   library's gas heat alone then emits 5.04 × 0.0644 = 0.32 kg, which leaves almost nothing for 2.1 kWh of electricity.
   The study's grid and full boundary are not published, so this is an indication only.

**Not tested:** `polyethylene-film` and `pet-film`. The second borrows the same polypropylene figure, so points 1 and 2
apply to it as well.

## Library interfaces

| Interface | Use |
| --- | --- |
| [`polypropylene-1`][polypropylene-1] | Supplies homopolymer pellets for the core. **Suitability is not shown**, see below |
| Copolymer for the seal layers | No library producer. Using homopolymer instead is a simplification |
| `masterbatch-colour` in [`lci/open/polymers.yaml`][polymers.yaml] | Poor match: it is half white pigment. Slip and antiblock masterbatch is **OPEN** |
| [`polyethylene-1`][polyethylene-1], [`lldpe-1`][lldpe-1] | Feeds for blown film. Film suitability not checked |
| [`pet-1`][pet-1] | Feed for polyester film, but it is a bottle grade |
| [Tape brief](1685-pressure-sensitive-tapes.md) | Would use this film as backing, at 30.5 µm |

**Does the [`polypropylene-1`][polypropylene-1] grade suit film?** The polymer type is right, but the key property is
missing. One patent for BOPP resin prefers a melt flow rate of 1.0–5.0 g/10 min at 230 °C [9, col. 8:45–48], and
[`polypropylene-1`][polypropylene-1] does not calculate one. Its assumed chain length of 1,500 units
([DESIGN.md][pp1-design], D-005) gives a number-average mass of 63 kg/mol. If the mass distribution is 5 (**ASSUMED**),
the weight average is 316 kg/mol, inside the 150–400 kg/mol given for film resin in [10, col. 2:64–66]. That is a
consistency check on an assumed value, not proof.

Slit film is the only product. Exported scrap is treated as waste here; if it is sold,
[system model §2](../system-model.md#2-multi-functionality) applies.

## Hazards and emissions

- **Fire.** Film, fluff and dust burn, and the oven and any hot-oil system add heat and fuel. Ignition data are **OPEN**.
- **Static.** Fast winding and slitting charge the film. Unassessed.
- **Machinery.** Roll nips, stretching clips, chopper and slitting knives, and film breaks at high speed. Unassessed.
- **Hot surfaces and melt.** Melt at 240–250 °C [8, p. 7, ¶ 0055] and oven zones up to 175 °C [9, col. 27:36–37].
- **Ozone.** Corona treatment in air forms ozone. The US workplace limit is 0.1 ppm over eight hours [15]. The amount
  released is **OPEN**.
- **Fumes and oven exhaust.** Hot polymer and additives give off organic vapours. Amounts are **OPEN**.
- **Pellet and fluff loss** to drains is a source of microplastic. Unassessed.

## Open points

1. Metered electricity and fuel for one BOPP tenter line, split by extrusion, stretching, oven, chillers and scrap
   recovery.
2. Oven exhaust flow, temperature and heat recovery.
3. Measured edge trim, slitting loss and exported scrap for thin packaging film.
4. Seal-layer thickness and resin, and the slip and antiblock recipe.
5. Melt flow rate of the [`polypropylene-1`][polypropylene-1] product.
6. Output per line for the double-bubble route, and the film thickness, speed and output of a tenter line from one run.
7. Vapour, dust and ozone emissions.

**Priority: keep P3 for a process folder**, until point 1 has data. **Raise the review of the existing LCI activity ahead
of it**, because the source averaging can be corrected without a new plant model.

## Source register

Read on 29 December 2026. Only facts were taken, restated in our own words. No text, table or figure is copied.

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | Taghleef Industries, [Environmental Product Declaration S-P-12567, BOPP Film TLA 17 µm](https://epd-australasia.com/wp-content/uploads/2024/05/SP12567-Taghleef-Industries-EPD_BOPP-Film-TLA-17_Apr24.pdf), 2024 | Product, packaging | Owned by the company, facts only. Its impact results use a licensed database and were not used |
| 2 | Cosmo First, [press release](https://www.cosmofirst.com/press-release/cosmo-first-commissions-new-bopp-packaging-manufacturing-line-with-capex-of-rs-400-crores+-and-world%E2%80%99s-most-advanced-technology), 2 June 2025 | Tenter scale | Company copyright, facts only |
| 3 | Extrusion, [World-record BOPP line from Brückner is now running in Bulgaria](https://www.extrusion-info.com/case-studies/1368) | Tenter scale | Publisher copyright, facts only |
| 4 | Packaging Strategies, [Innovia Films announces groundbreaking](https://www.packagingstrategies.com/articles/97437-innovia-films-announces-groundbreaking-for-expansion-at-german-site) | Bubble route in use | Publisher copyright, facts only |
| 5 | Cosmo First, [Annual Report 2024–25](https://www.cosmofirst.com/public/uploads/1752233591.Annual%20Report%20FY2024-25.pdf) | Cast film scale, site energy, capacities | Company copyright, facts only |
| 6 | Packaging Europe, [SML starts up its widest CPP film line](https://www.packagingeurope.com/sml-starts-up-its-widest-cpp-film-line.md) | Cast film scale | Publisher copyright, facts only |
| 7 | Davis-Standard, [three-layer agricultural blown film lines](https://davis-standard.com/resource-center/blown-film_3-layer-ag-film_en) | Blown film scale | Company copyright, facts only |
| 8 | [WO 2021/074927 A1](https://patents.google.com/patent/WO2021074927A1/en), BOPP film with enhanced heat seal strength | Die temperature | Patent, facts only |
| 9 | [US 9,637,602 B2](https://patents.google.com/patent/US9637602B2/en), BOPP film with improved stiffness/toughness balance | Line conditions, resin melt flow | Patent, facts only |
| 10 | [US 5,716,570 A](https://patents.google.com/patent/US5716570A/en), Process for the production of polypropylene films | Edge trim, surface treatment, resin | Patent, facts only |
| 11 | [US 8,980,144 B2](https://patents.google.com/patent/US8980144B2/en), Method for producing polypropylene films | Recycled share | Patent, facts only |
| 12 | Gaur and Wunderlich, [Heat capacity of linear macromolecules, IV. Polypropylene](https://doi.org/10.1063/1.555650), 1981. Not read here; used through [`polypropylene-1`][polypropylene-1] | Heat of the film | Journal copyright, facts only |
| 13 | US Department of Energy, [Bandwidth Study, Plastics and Rubber Manufacturing, DOE/EE-1573](https://www.energy.gov/sites/prod/files/2017/12/f46/Plastics_and_rubber_bandwidth_study_2017.pdf), 2017, Tables 3-2 and A2-1 | Origin of the library's energy value | US government work |
| 14 | Extrusion, [Using the recyclates reduces the carbon footprint substantially](https://extrusion-info.com/articles/4252), on a Brückner and envistra study | CO₂ cross-check | Publisher copyright, facts only. The 12% is stated per m² of film and includes packaging, transport and end of life |
| 15 | [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000), Table Z-1 | Ozone limit | US regulation |
| 16 | UK DESNZ and DEFRA, [Greenhouse gas reporting: conversion factors 2026](https://www.gov.uk/government/publications/greenhouse-gas-reporting-conversion-factors-2026), [revised flat file](https://assets.publishing.service.gov.uk/media/6a6c9748862aaf18d9c62ac9/ghg-conversion-factors-2026-flat-format-revised.xlsx), sheet Factors by Category, id 1_100_1004_7_2: natural gas, kWh (Net CV), kg CO₂e of CO₂ per unit | CO₂ from furnace gas | Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/) |

**Not used:**

- **The dissertation linked in the issue** (M. Kohlert, 2015). On the reading date its repository, KLUEDO, limited access
  to the campus network. We could not read it or check its reuse terms.
- **Encyclopedias.** The Ullmann and Kirk-Othmer chapters are discovery pointers only. No value comes from them.
- **An exergy study of a BOPP line** by Balta, Hepbasli and colleagues (*International Journal of Exergy*, 2009). We could
  not open the full text. It is a lead for open points 1 and 2.

[fuels-waste.yaml]: https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/fuels-waste.yaml
[lldpe-1]: https://github.com/ChemE-as-Code/process-library/tree/main/processes/lldpe-1
[pet-1]: https://github.com/ChemE-as-Code/process-library/tree/main/processes/pet-1
[plastics-conversion.yaml]: https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/plastics-conversion.yaml
[polyethylene-1]: https://github.com/ChemE-as-Code/process-library/tree/main/processes/polyethylene-1
[polymers.yaml]: https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/polymers.yaml
[polypropylene-1]: https://github.com/ChemE-as-Code/process-library/tree/main/processes/polypropylene-1
[pp1-balance]: https://github.com/ChemE-as-Code/process-library/blob/main/processes/polypropylene-1/scripts/balance.py
[pp1-design]: https://github.com/ChemE-as-Code/process-library/blob/main/processes/polypropylene-1/DESIGN.md
[pp1-materials]: https://github.com/ChemE-as-Code/process-library/blob/main/processes/polypropylene-1/process/materials.yaml
