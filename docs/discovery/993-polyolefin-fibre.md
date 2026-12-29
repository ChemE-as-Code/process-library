# Polyolefin fibre: polypropylene staple fibre

[Issue #993](https://github.com/ChemE-as-Code/process-library/issues/993) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** Calculation maturity is not assessed and no process ID is reserved.

**Recommendation: model polypropylene staple fibre, melt spun from granulate on a one-step short-spin line.** The
reference fibre is 2.4 dtex, 38 mm long, crimped and baled. One tonne takes about **1,009 kg of raw materials**, of
which 968 kg is polypropylene. The recipe is a producer's declared average for one year.

**Electricity decides the plant's own footprint, and it is the main gap.** Three plants making related products used
1.4–1.8 kWh/kg, but none of them is a short-spin staple plant. We propose 1.5 kWh/kg as an ASSUMED placeholder. Internal
regrind is also assumed.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated*
marks our arithmetic, and **OPEN** marks what we could not source. Tonnes are metric. Patents are cited as column:line.

## Product

| Item | Reference case | Basis |
| --- | --- | --- |
| Linear density | 2.2 denier, or **2.4 dtex** | [2, 11:43], converted: 2.2 / 0.9 |
| Cut length | 38 mm | [2, 11:52] |
| Crimp | 8–12 per cm | [2, 11:49] |
| Finish on the fibre | 1.2% by mass | Producer average [1, p. 3]. The patent gives 0.4–0.8% [2, 11:49–50] |
| Form | Pressed bales | [1, p. 5] |
| Uses | Hygiene nonwovens. Other staple grades go into geotextiles, flooring, cars and filters | [2, 11:18–20; 1, p. 2] |
| **Functional unit** | **1,000 kg of first-grade baled staple fibre at the plant gate, packaging excluded** | Moisture taken as zero (**ASSUMED**) |

**The recipe and the fibre size come from different sources.** The recipe averages all staple fibres from two Belgian
sites, from 1.3 to 500 dtex [1, pp. 2–3]. We use it for the 2.4 dtex fibre (**ASSUMED**).

**Why this product.** It is the only option for which we found both an open recipe from a producer and a
spinning example. It is also the feed for carded nonwovens, which are a separate product.

## Routes and demonstrated scale

| Route | Demonstrated scale | Decision |
| --- | --- | --- |
| **Staple, short spin** (one step) | One Chinese producer states 100,000 t/a on 10 lines [3]. Spinning type not stated | **Reference** |
| Staple, long spin (two steps) | **OPEN** | Variant |
| Filament yarn, including bulked carpet yarn | US plant, 2004: 3,175 t/a of polypropylene yarn [4, NC0281]. US plant, 2006: 58,060 t/a of nylon and polypropylene yarn together [4, GT0822] | Not selected. No open recipe found |
| Fibrillated or slit tape | US plant, 1982: 4,536 t/a [4, TN0157] | Not selected. A film is stretched and split instead of spinning filaments [14, p. 6.9-14] |
| Gel-spun polyethylene | 3,200 t/a planned at Heerlen, the Netherlands, by the end of 2002 [5]. Later output **OPEN** | Not selected. A solvent process that needs its own brief, see [#1029](https://github.com/ChemE-as-Code/process-library/issues/1029) |

Plant outputs are converted from 7,000,000 lb, 64,000 US tons and 10,000,000 lb. The source says only "ton", so US short
tons are **ASSUMED**.

**The Chinese capacity is a company statement.** A local government page from June 2026 gives nine lines and 90,000 t/a
for the same company, and announces a 60,000 t/a site with six more [6]. All three figures give 10,000 t/a per line.

**US market size, historical.** US makers of non-cellulosic fibres used 591.7 million lb of polypropylene resin in 1987,
or **268,000 t** [7, Table 7, p. 28B-16]. In 1982 producers made 61.6 million lb (27,900 t) of textured polyolefin yarn
[8, Table 6a-2, p. 28B-16]. Staple shipments that year were withheld [8, Table 6a-1, p. 28B-15]. A current world split by
route is **OPEN**.

### Short spin and long spin

| | Short spin | Long spin |
| --- | --- | --- |
| Steps | Spinning, drawing, crimping and cutting in one line | Spinning first, then a separate draw line |
| Spinning speed | 50–200 m/min [2, 8:13–16] | 500–1,500 m/min [2, 8:9–11] |
| Holes per spinneret | About 30,000–70,000 preferred [2, 8:22–24] | About 3,000–3,500 preferred [2, 8:19–21] |
| Example | 64,030 holes, 75 m/min, drawn 1.2 times [2, 11:44–47 and Table 2, col. 12] | 575 holes, 800 m/min, 8.2 dtex before drawing [9, 4:1–4] |
| Output per spinneret | **85 kg/h** | **23 kg/h** |

*Calculated* outputs:

- Short spin: 64,030 × 2.2 / 9,000 g/m × 75 × 1.2 m/min = 1,409 g/min. This takes the spinning speed as the speed before
  drawing (**ASSUMED**). A second example in the patent fits this reading: 86 m/min spinning, 103 m/min drawing and a
  draw ratio of 1.2 [2, Example 2 and Table 4, col. 13].
- Long spin: 575 × 8.2 / 10,000 g/m × 800 m/min = 377 g/min. The extruder was fed with 27 kg/h [9, 3:61].

A 10,000 t/a line running 8,000 h/a (**ASSUMED**) makes 1,250 kg/h, so it needs about **15** short-spin spinnerets of
this size.

## Boundary and process chain

**In:** polypropylene and polyethylene granulate, masterbatch, spin finish, finish water, packaging and electricity.
**Out:** baled fibre, waste for recycling, water vapour and exhaust air.
**Outside:** polymer and masterbatch production, carding, bonding, yarn spinning and the use of the fibre.

The declared process [1, p. 5] matches the one-step route, because the filaments go straight to the stretching line.

| Step | What happens | Reference value |
| --- | --- | --- |
| Dosing | Granulate, masterbatch and regrind are mixed | Recipe below |
| Melting | A screw extruder melts and pressurises the mix | 270 °C [2, Table 1, sample A, col. 12] |
| Spinning | Pumps push the melt through filters and spinnerets | 64,030 holes of 0.35 mm [2, 11:44–46] |
| Quench | Fast air freezes the filaments just below the plate | 16–30 m/s [2, 11:46]. Air volume and temperature **OPEN** |
| Finish | A water-based oil mix cuts friction and static | 1.2% on the fibre [1, p. 3]. Strength of the mix **OPEN** |
| Drawing | Heated rolls stretch the tow | 1.2 times, rolls at 49 and 35 °C [2, Tables 1 and 2, sample A, col. 12] |
| Heat setting | An oven can remove remaining shrinkage | Optional [1, p. 5]. Temperature **OPEN** |
| Crimping | The tow is folded into a zigzag | 8–12 per cm [2, 11:49] |
| Cutting and baling | The tow is cut, pressed and wrapped | 38 mm [2, 11:52] |
| Regrind | Clean waste is melted, pelletised and returned | See the balance |

**Filament yarn differs at the end of the line.** It is textured with hot air and wound instead of being crimped, cut and
baled. A yarn model could share every step up to drawing.

## Does the library polymer fit?

**Probably in type, but the grade is OPEN.** `polypropylene-1` makes isotactic homopolymer, which is the right kind of
polymer. Its DESIGN.md (D-002, D-004 and L-1) does not calculate melt flow rate or split tacticity.

| Property | Fibre use | `polypropylene-1` |
| --- | --- | --- |
| Melt flow rate, g/10 min | 5–40, better 15–25 [2, 7:59–62]. Examples use 20 [2, 11:54–55] and a melt index of 12 [9, 3:62] | Not calculated |
| Insoluble in heptane, a measure of tacticity | 97.8% in one example [9, 3:62–63] | Not calculated |

The polyethylene in the recipe is 1.1% [1, p. 3]. Its type is not stated, so `polyethylene-1` (HDPE) is an **ASSUMED**
match. That process does not make the ultra-high-molecular-mass polymer that gel spinning needs.

## Material balance

All values are *calculated* per 1,000 kg of saleable fibre.

**Inputs to the calculation**

- **Recipe:** 96.0% polypropylene, 1.7% masterbatch, 1.1% polyethylene and 1.2% spin finish [1, p. 3].
- **Waste sent to recycling:** 8.74 kg [1, p. 7]. The source gives this for raw materials, transport and production
  together. We assign it all to the fibre plant and give it the product's recipe (**ASSUMED**).
- **Total fibre waste:** 42 kg of polymer gave 40 kg of fibre in an Australian study of concrete fibre, with most of the
  waste from cutting [10, pp. 7 and 10]. Use for textile staple is **ASSUMED**.

### Net feed and waste

Total feed is 1,000 + 8.74 = 1,008.74 kg, split by the recipe.

| kg | In | Fibre | Waste to recycling |
| --- | ---: | ---: | ---: |
| Polypropylene | 968.4 | 960.0 | 8.4 |
| Masterbatch | 17.1 | 17.0 | 0.1 |
| Polyethylene | 11.1 | 11.0 | 0.1 |
| Spin finish, without its water | 12.1 | 12.0 | 0.1 |
| **Total** | **1,008.7** | **1,000.0** | **8.7** |

**The residual is zero by construction**, because feed is found from the outputs. It is not a check on the data. Losses to
air are left out here and shown as a case below.

Packaging adds 5 kg: 1 kg of polyethylene, 2 kg of polypropylene and 2 kg of PET [1, p. 3].

### Internal regrind

Regrind circulates inside the plant and **is not part of the net feed**.

1. Fibre made before waste is removed: 1,000 × 42 / 40 = **1,050.0 kg**.
2. All waste: 1,050.0 − 1,000 = **50.0 kg**.
3. Regrind: 50.0 − 8.7 = **41.3 kg**.
4. Extruder charge: 968.4 + 17.1 + 11.1 + 41.3 = **1,037.9 kg**, so regrind is 4.0% of it.

Check: 1,037.9 kg of melt plus 12.1 kg of fresh finish gives 1,050.0 kg.

For comparison, spunbond webs, a different product, usually take less than about 20% recycled polymer, because more causes
filament breaks [11, 1:49–58]. Regrind also returns about 0.5 kg of finish to the melt (41.3 × 1.2%). What happens to it
is **OPEN**.

**Colour changes are a hidden loss.** The producer counts fibre made during a colour change as a co-product, not as waste
[1, p. 5]. The amount is **OPEN**, so real polymer use per tonne of first-grade fibre may be higher.

### Finish water

Finish water is outside the table above. If the finish is applied as a 10% mix (**ASSUMED**), then:

- Water in: 12.1 / 0.10 − 12.1 = **108.9 kg**.
- Water out: 108.9 kg evaporated, with none left in the fibre and none drained (**ASSUMED**).

At 5% the water is 229.9 kg, and at 20% it is 48.4 kg. Drips, washing and wastewater are **OPEN**.

### Sensitivity

| Change from the reference | Total feed, kg | Polypropylene, kg |
| --- | ---: | ---: |
| **Reference** | **1,008.7** | **968.4** |
| All 50 kg of waste leaves the plant, no regrind | 1,050.0 | 1,008.0 |
| No waste leaves the plant | 1,000.0 | 960.0 |
| Finish at 0.6%, the middle of the patent range [2, 11:49–50], replaced by polypropylene | 1,008.7 | 974.4 |
| 5.25 kg lost to air as vapour, from the EPA factor in [Hazards and emissions](#hazards-and-emissions) | 1,014.0 | 973.6 |

## Energy

### Electricity

| Plant | Product | Electricity and output | kWh/kg |
| --- | --- | --- | ---: |
| Australia, about 2013 [10, p. 10] | Concrete fibre, drawn and cut to 30–70 mm | 1,445 kWh per tonne, from bills | **1.45** |
| US, 2006 [4, GT0822] | Nylon and polypropylene yarn | 90,163,524 kWh / 58,060 t | **1.55** |
| US, 1982 [4, TN0157] | Fibrillated polypropylene | 8,341,735 kWh / 4,536 t | **1.84** |
| US, 2004 [4, NC0281] | Polypropylene yarn | 24,097,737 kWh / 3,175 t | **7.59** |

The three US values are whole-site figures and *calculated*. If the 2006 plant reported metric tons, its value is
1.41 kWh/kg.

- **Reference: 1.5 kWh/kg (ASSUMED)**, within the range of the first three plants. The true value for short-spin staple
  is **OPEN**.
- **The 2004 plant is an outlier.** We found no explanation. Its audit does not record the process steps, so extra yarn
  processing or an error in the output figure are both possible.
- **The Belgian declaration supports the lower values.** Its production stage uses 9.12 MJ of renewable and 1.38 MJ of
  non-renewable primary energy per kg [1, p. 7]. If every kWh used counts as at least 3.6 MJ of primary energy, the
  sites use at most 10.50 / 3.6 = 2.9 kWh/kg of electricity and fuel together. This is after some of the impact was
  allocated to colour-change fibre [1, p. 5].

**The nonwoven dataset is not a source for this fibre.** `nonwoven-polypropylene` in `lci/open/fibres-textiles.yaml` uses
1.2 kWh/kg. That number is itself ASSUMED, and it covers spunbond fabric: a bonded web, with no crimping, cutting or
baling.

### Heat

| Item | kWh/kg of fibre | Basis |
| --- | ---: | --- |
| Heating and melting the polymer | 0.20 | *Calculated* below. Supplied by the extruder's electricity |
| Drying the finish water | 0.08 | 108.9 kg × 2,591.6 kJ/kg = 0.28 GJ/t. Rests on the ASSUMED 10% mix |
| Fuel use on site | 0, 0.01 and 0.10 | Plants NC0281, GT0822 and TN0157 [4], *calculated* from 0, 1,364 and 1,584 MMBtu a year |

- **Melting:** warming half-crystalline polypropylene (**ASSUMED**) from 20 to 270 °C takes 697 kJ/kg. This is
  0.5 × 631 for the amorphous half plus 0.5 × (599 + 165) for warming and melting the crystals. Heat capacities, heat of
  fusion (6.94 kJ/mol) and melting point (460.7 K) are those listed as SRC-6 in `polypropylene-1`'s DESIGN.md [12].
  Multiplied by the 1.038 kg extruder charge, this is 723 kJ, or 0.20 kWh.
- **Water:** 2,256.5 kJ/kg to evaporate and 335.1 kJ/kg to warm from 20 to 100 °C, as in the
  [felt brief](981-felt-manufacture.md#drying-heat) [13].
- **Reading:** melting explains only about 13% of the reference electricity (0.20 / 1.5). The rest goes to drives, quench
  air, chilling, compressed air, rolls and ovens. That split is **OPEN**.

## Library interfaces

This brief changes none of these files.

| Interface | Use |
| --- | --- |
| `polypropylene-1` and `polypropylene-granulate` | Main feed, 968 kg/t. Fibre grade **OPEN** |
| `polyethylene-1` | Minor feed, 11 kg/t. Polymer type **ASSUMED** |
| `titanium-dioxide-1`, `carbon-black-1` | Possible pigments in the masterbatch. Pigment and carrier shares **OPEN** |
| `fatty-alcohol-ethoxylates-1` | A stand-in for the finish. The patent's finish is an ethoxylated fatty acid ester with an ethoxylated alcohol phosphate [2, 11:50–51] |
| `nonwoven-polypropylene` | A different product, see [Electricity](#electricity) |
| [Poly(4-methyl-1-pentene) brief](806-poly-4-methyl-1-pentene.md) | Another polyolefin. It covers the polymer, not fibre |
| [#1354](https://github.com/ChemE-as-Code/process-library/issues/1354), [#1198](https://github.com/ChemE-as-Code/process-library/issues/1198) | Polyester fibre can share the spinning steps. Nonwovens use this fibre as feed |

If colour-change fibre is modelled as a co-product, [system model §2](../system-model.md#2-multi-functionality) applies.

## Hazards and emissions

**Not assessed.** The points below are a starting list, not a hazard review.

- **Vapours.** EPA gives 5 kg of organic vapour per tonne of fibre spun, waste included [14, Table 6.9-2, p. 6.9-7]. At
  1,050 kg spun this is 5.25 kg. EPA assumed that pellets hold 0.5% volatiles and lose all of them, and names hexane,
  propane and methanol [14, p. 6.9-14]. `polypropylene-1` uses liquid propylene, not hexane, so this factor may not fit
  its pellets. Actual emissions are **OPEN**.
- **Oil mist and particles.** EPA gives 0.01 kg of particulate per tonne [14, Table 6.9-2, p. 6.9-7]. It had no data on
  oil mist from polyolefin lines and suggests using nylon 6 values [14, pp. 6.9-14 and 6.9-15].
- **Fibre fly and dust.** Cutting and baling release loose fibre, which can burn. Amounts, ignition data and losses to
  the environment are **OPEN**. The US limit for otherwise unregulated dust is 15 mg/m³ total and 5 mg/m³ respirable [15].
- **Hot melt and machinery.** Melt at 270 °C burns skin. Rolls, crimpers and cutters have nip points and blades.
- **Static and noise.** Dry polypropylene charges easily, and fast quench air is loud. Levels are **OPEN**. The US noise
  limit is 90 dBA over eight hours [16].
- **Die cleaning.** Spinnerets need regular cleaning, often by burning off polymer. The declaration leaves this step out
  as negligible [1, p. 5]. Its fumes are **OPEN**.
- **Wastewater.** US effluent rules cover polypropylene and polyethylene fibres. The monthly average limits for existing
  direct dischargers are 18 mg/l of BOD₅ and 36 mg/l of solids [17]. Flow and finish load are **OPEN**.

## Open points

1. Electricity of a short-spin staple line, split by extruder, quench air, chilling, ovens and drives.
2. Waste by cause, the share reground, and the amount of colour-change fibre.
3. Finish chemistry, strength of the water mix, drying heat and wastewater.
4. Melt flow rate and tacticity of the `polypropylene-1` product.
5. The recipe for a 2.4 dtex hygiene fibre, instead of an average over all sizes.
6. Quench air volume and temperature, which set the fan and chiller load.
7. Current production by route, and whether the 10,000 t/a lines are short spin.
8. Emissions measured on a present-day line.

**Priority: keep P3.** The product is clearly commercial and the material balance is simple. The process has no reaction and
few separations, so it adds little new chemistry to the library. A screening dataset is a sensible first step once point 1
has plant data.

## Source register

Read on 29 December 2026. Only facts were taken, restated in our own words. No text, table or figure is copied.

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | Beaulieu International Group, [Environmental Product Declaration S-P-09689, Polypropylene staple fibres](https://www.environdec.com/library/epd9689), 2023, revised 15 December 2026. Data for 2022 | Recipe, waste, packaging, process, primary energy | Owned by the company, no open licence. Single facts only |
| 2 | R. Gupta et al., Hercules Inc., [US 5,629,080](https://patents.google.com/patent/US5629080A/en), Thermally bondable fiber for high strength non-woven fabrics, 1997 | Fibre size, spinning conditions, melt flow | US patent text, generally free of copyright under USPTO terms. Facts only |
| 3 | Jiangsu Haibang New Materials, [About us](https://www.ppstaplefiber.com/CoProfile.html) | Staple capacity | Company copyright, facts only |
| 4 | US Department of Energy, Industrial Assessment Centers database, records [NC0281](https://itac.university/assessment/NC0281), [GT0822](https://itac.university/assessment/GT0822) and [TN0157](https://itac.university/assessment/TN0157) | Plant output, electricity, fuel | [CC BY 4.0](https://catalog.data.gov/dataset/industrial-assessment-centers-database) |
| 5 | [DSM to build fifth Dyneema yarn production line](https://www.chemeurope.com/en/news/6033/dsm-to-build-fifth-dyneema-yarn-production-line.html), chemeurope.com, 21 November 2001 | Gel-spun capacity | Publisher copyright, facts only |
| 6 | Taizhou city government, [Taizhou zone welcomes new polypropylene fiber facility](https://www.etaizhou.gov.cn/gaogang/2026-06/29/c_1193778.htm), 29 June 2026 | Staple capacity | No open licence found, facts only |
| 7 | US Census Bureau, [1987 Census of Manufactures, Plastics Materials, Synthetic Rubber, and Manmade Fibers](https://archive.org/details/1987censusof8728un) | Resin use | US government work |
| 8 | US Census Bureau, [1982 Census of Manufactures, same title](https://archive.org/details/1982censusofman8228unse) | Yarn output | US government work |
| 9 | A. Pellegrini and B. Beghelli, Merak S.p.A., [US 4,473,677](https://patents.google.com/patent/US4473677A/en), Polyolefinic fibers having improved thermal bonding properties, 1984 | Long-spin example, polymer grade | As source 2 |
| 10 | S. Yin et al., [A life cycle assessment of recycled polypropylene fibre in concrete footpaths](https://doi.org/10.1016/j.jclepro.2015.09.073), *Journal of Cleaner Production* 112, 2016. Read as the [accepted manuscript](https://researchonline.jcu.edu.au/41534/), with its page numbers | Fibre waste, electricity | CC BY-NC-ND 4.0, so three single facts only |
| 11 | [US 7,998,384](https://patents.google.com/patent/US7998384B2/en), Spunbond nonwoven fabrics from reclaimed polymer and the manufacture thereof, 2011 | Regrind limit in spunbond | As source 2 |
| 12 | U. Gaur and B. Wunderlich, [Heat capacity and other thermodynamic properties of linear macromolecules. IV. Polypropylene](https://doi.org/10.1063/1.555650), *J. Phys. Chem. Ref. Data* 10, 1981. Not re-read, values taken from `polypropylene-1` | Melting heat | NIST reference data, facts only |
| 13 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, IAPWS-95 functions at 101.325 kPa. Values taken from the felt brief | Water enthalpies | MIT |
| 14 | US EPA, [AP-42 section 6.9, Synthetic Fibers](https://gaftp.epa.gov/ap42/ch06/s09/final/c06s09_1995.pdf), 1990, reformatted 1995. Factor rating C | Emissions | US government publication |
| 15 | [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000), Table Z-1 | Dust limit | US regulation |
| 16 | [29 CFR 1910.95](https://www.ecfr.gov/current/title-29/section-1910.95), Table G-16 | Noise limit | US regulation |
| 17 | [40 CFR 414.30 and 414.31](https://www.ecfr.gov/current/title-40/part-414/subpart-C) | Effluent limits | US regulation |

**Not used for any value:** [Fibers, 7. Polyolefin Fibers](https://doi.org/10.1002/14356007) (Ullmann) and
[Fibers, Olefin](https://doi.org/10.1002/0471238961) (Kirk-Othmer) are discovery pointers only.
