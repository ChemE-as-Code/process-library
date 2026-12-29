# Polyamide fibre spinning: PA6 fully drawn textile yarn

[Issue #991](https://github.com/ChemE-as-Code/process-library/issues/991) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** Calculation maturity is not assessed and no process ID is reserved.

**Recommendation: model polyamide 6 (PA6) fully drawn yarn, 78 dtex, melt-spun from dried chips.** One tonne of yarn
takes about **984 kg of chips** and **14 kg of spin finish**. The yarn also takes up about 34 kg of water, so the usual
"1 kg of chips per kg of fibre" is close.

**Energy is the main gap.** The EU reference document gives 8.0–8.5 GJ/t in total, but does not split it into
electricity and heat or say whether it is delivered or primary energy. It therefore cannot confirm the 1.5 kWh/kg of
electricity in our open `nylon-fibre` activity. It does show that the activity's zero heat input needs checking.

Numbers in brackets refer to the [source register](#source-register), with printed page numbers unless stated.
**ASSUMED** marks our own choices, *calculated* marks our arithmetic, and **OPEN** marks what we could not source.
Tonnes are metric.

## Product

| Item | Reference case | Basis |
| --- | --- | --- |
| Yarn | Commercial PA6 fully drawn yarn (FDY), as declared by Aquafil | [2, pp. 7–8]. Its polymer is recycled PA6; we take virgin PA6 to give the same yarn (**ASSUMED**) |
| Linear density | 77.8 dtex, or 70 denier | *Calculated*: 70 g per 9,000 m × 10/9. The commercial range is 17–78 dtex [2, p. 8] |
| Filaments | 24 | **ASSUMED**, from the patent analogue. The commercial count is given only as "various" [2, p. 8] |
| Tenacity, elongation | **OPEN** for the commercial yarn | The patent analogue has 4.36 cN/dtex and 36% [1, Table 3, col. 10] |
| Water | 3.5% | Midpoint (**ASSUMED**) of 3–4% [2, p. 13] |
| Spin finish | 1.25% | Midpoint (**ASSUMED**) of the commercial 1.0–1.5% [2, p. 13]. Not the patent's specification, see below |
| Polymer | 95.25% | *Calculated* by difference. The commercial yarn has 93–96% [2, p. 13] |
| Pigment, delustrant | None: bright, undyed yarn | **ASSUMED** |
| Uses | Swimwear, underwear, sportswear, tights | [2, p. 7] |
| **Functional unit** | **1,000 kg of yarn on bobbins at the plant gate, at 3.5% water**, bobbin not included | Actual mass, not invoiced mass |

**The commercial yarn sets the product; the patent is only a spinning analogue.** We use the patent [1] for chip
quality, melt temperature, speed and filament count, not for composition. The two finish specifications differ:

| Yarn | Finish or oil content | Source |
| --- | --- | --- |
| **Commercial PA6 FDY, our reference** | **1.0–1.5%** | Declared composition [2, p. 13] |
| Patent yarn, 70 denier, 24 filaments | 0.8–1.2% required, 0.8% measured | Chinese textile industry standard [1, col. 10:63–67, and Table 4, col. 11] |

They overlap at 1.0–1.2%, so our 1.25% **would fail the patent's limit**. A yarn made to that limit needs its own finish
figure; the [sensitivity](#sensitivity) includes one at 1.1%. The commercial yarn is declared after warping, on beams
[2, p. 8]. Whether warping adds oil is **OPEN**.

**Check the mass basis when comparing data.** EU textile law adds an agreed 5.75% moisture allowance to the dry mass of
polyamide filament when fibre shares are stated [3, no. 30]. That is more water than the yarn above holds.

## Routes and demonstrated scale

| Route | Demonstrated scale | Decision |
| --- | --- | --- |
| **PA6, chip-fed** | Commercial. NUREL in Spain reports 7,500 t/a of nylon yarn. It spins PA66 as well and gives no split [4]. Huading in China buys chips and spins 8–444 dtex yarn, FDY included [5, pp. 7–8]. Its 65,000 t/a PA6 filament project was under construction in mid-2025 [5, p. 108] | **Reference** |
| PA6, direct from the polymer melt | A 10 kg/h continuous line [6, p. 19]. The same paper calls direct spinning not yet achieved in industry [6, p. 1], and a plant builder's patent says no such process was established [7, col. 2:37–43]. A 400,000 t/a project was announced in August 2026 [8]. We found no start-up | Not selected. Watch it |
| PA66, chip-fed | Commercial. Nilit's patent gives settings from a production machine at 4,500 m/min [9, Table 2, col. 5]. Tonnage **OPEN** | Variant |
| PA66, direct from the polymer melt | Described as an option for filament [10, p. 142]. A named plant and its tonnage are **OPEN** | Not selected |

**Why PA6 from chips.** It is the normal route: chip melting in single-screw extruders is "by far" dominant for PA6
[7, col. 2:52–60]. Extracted melt soon re-forms monomer: a few minutes can add about 2% of extractables
[7, col. 2:30–37]. Melting chips close to the spinneret keeps that time short.

**PA66 uses far more energy in the one data set that covers both.** Textile PA66 needs 20–30 GJ/t against 8.0–8.5 GJ/t
for PA6 [10, Table 9.4, p. 155]. The source gives no reason. PA66 holds little residual monomer, so its
spinning needs no monomer recovery [12, p. 6.9-12]. It is normally dried first [10, p. 146].

**Other PA6 products differ too much to share one model.** The same table gives 9.4–9.7 GJ/t for carpet and technical
yarn and 12–15 GJ/t for staple fibre.

## Feed: do the library's polymers fit?

| Property | [`polyamide-6-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/polyamide-6-1) chips | Chips spun in the patent analogue | Fit |
| --- | --- | --- | --- |
| Water | 0.06% (**ASSUMED** there) [11, D-002] | 600 ppm = 0.06% [1, col. 10:7–9] | Yes |
| Extractables | 0.45% (**ASSUMED** there) [11, D-002] | 0.6% [1, col. 10:7–9] | Yes |
| Chain length | 18,000 g/mol (**ASSUMED** there) [11, D-002] | Relative viscosity 2.83 [1, col. 10:7–9] | **OPEN**: different measures |
| Chain ends | Acetic acid added | Both chain ends capped, for a more stable melt [1, Example 1, cols. 8–10] | Differs |
| Delustrant | None [11, D-002] | Not stated | Bright yarn only |

**No dryer is needed for PA6.** It can be spun as it leaves the polymer plant, if kept under pure nitrogen
[10, p. 146].

**`polyamide-66-1` needs drying first.** Its pellets hold 0.2% water, or 2,000 ppm
([DESIGN.md](https://github.com/ChemE-as-Code/process-library/tree/main/processes/polyamide-66-1)). A PA66 polymer spun
into textile yarn held 1,250 ppm [9, Table 1, col. 5].

## Boundary and process chain

**In:** dried PA6 chips, spin finish, nitrogen, conditioned air, compressed air, water, electricity and heat.
**Out:** yarn on bobbins, waste yarn and polymer, recovered monomer, exhaust air and wastewater.
**Outside:** polymer production, texturing, warping, dyeing, fabric, bobbin supply and effluent treatment.

| Step | What happens | Reference value |
| --- | --- | --- |
| Storage | Chips held under nitrogen | Nitrogen use **OPEN** |
| Melting | Screw extruder, electrically heated [12, p. 6.9-2] | 270 °C melt [1, Table 2, trial 2, col. 10] |
| Filtration | Gear pump feeds a pack of metal gauze and sand [12, p. 6.9-2] | Pack life and purge loss **OPEN** |
| Spinning | Melt leaves the spinneret. Monomer fume is drawn off here [10, p. 152] | One hole per filament, so 24 per yarn |
| Quench | Conditioned air cools the filaments | Air flow **OPEN** |
| Spin finish | Oil is applied and compressed air tangles the filaments [10, p. 147] | 13–15 kg/t of finish [10, Table 9.4, p. 155] |
| Drawing | Rolls stretch the yarn before winding | Total draw 300–700% from spinneret to winder [1, col. 8] |
| Winding | Bobbins of 10–20 kg [10, p. 147] | 4,500 m/min [1, Table 2, trial 2, col. 10] |

Trial 2 spun 70 denier yarn with 42 filaments, not 24. We take its temperature and speed for the reference yarn
(**ASSUMED**). The commercial yarn's own settings are **OPEN**.

**Output per thread line** is 70 / 9,000 × 4,500 = 35.0 g/min, or **2.1 kg/h** (*calculated*). Over 8,000 h/a
(**ASSUMED**) that is 16.8 t/a, so a 10,000 t/a plant would run about 600 thread lines.

## Material balance

All values are *calculated* per 1,000 kg of yarn.

### Inputs we chose

| Item | Value | Basis |
| --- | ---: | --- |
| Waste polymer | 30 kg | Midpoint (**ASSUMED**) of 0–60 kg/t [10, Table 9.9, p. 157]. Taken as dry and free of finish (**ASSUMED**) |
| Finish applied | 14 kg | Midpoint (**ASSUMED**) of 13–15 kg/t [10, Table 9.4, p. 155]. Taken as finish without its water (**ASSUMED**) |
| Fume captured at the spinneret | 0.94 kg | 1.39 − 0.45 kg/t, organic emission without and with recovery [12, Table 6.9-2, pp. 6.9-7 and 6.9-8]. Taken as all monomer (**ASSUMED**) |
| Caprolactam to air | 0.0325 kg | Midpoint (**ASSUMED**) of 30–35 g/t [10, Table 9.4, p. 155] |
| Caprolactam to wastewater | 0.071 kg | Midpoint (**ASSUMED**) of 25–117 g/t [10, Table 9.9, p. 157]. Taken from the captured fume (**ASSUMED**) |
| All organics to air | 0.675 kg | Midpoint (**ASSUMED**) of 600–750 g/t [10, Table 9.4, p. 155]. Taken to include caprolactam (**ASSUMED**) |
| Heat-transfer fluid lost to air | 0.0325 kg | Midpoint (**ASSUMED**) of 30–35 g/t [10, Table 9.4, p. 155]. Counted separately (**ASSUMED**) |

The emission factors in [12] are per tonne spun, including waste. We use them per tonne of yarn, which changes the
captured fume by about 3%.

### Steps

1. Polymer in the yarn: 1,000 − 35 − 12.5 = **952.5 kg**.
2. Dry polymer needed: 952.5 + 30 + 0.94 + 0.0325 = **983.47 kg**.
3. Chips at 0.06% water: 983.47 / 0.9994 = **984.06 kg**, so 0.59 kg of water comes with them.
4. Water taken up from finish and air: 35 − 0.59 = **34.41 kg**.
5. Finish to air: 0.675 − 0.0325 = 0.6425 kg.
6. Finish to wastewater: 14 − 12.5 − 0.6425 = **0.8575 kg**.

### Whole process

| kg per t of yarn | In | Yarn | Waste | Recovered | Wastewater | Air |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Polymer and monomer | 983.47 | 952.50 | 30.00 | 0.87 | 0.07 | 0.03 |
| Water in chips | 0.59 | 0.59 | – | – | – | – |
| Water taken up | 34.41 | 34.41 | – | – | – | – |
| Spin finish | 14.00 | 12.50 | – | – | 0.86 | 0.64 |
| Heat-transfer fluid | 0.03 | – | – | – | – | 0.03 |
| **Total** | **1,032.50** | **1,000.00** | **30.00** | **0.87** | **0.93** | **0.71** |

Totals come from unrounded values, so a column can differ from its rows by 0.01 kg. Unrounded, inputs and outputs are
both 1,032.505 kg and the **residual is zero**. The balance **closes by construction**: chips, water uptake and finish
to wastewater are all found by difference.

**Left out:** nitrogen, quench air, the water that carries the finish and evaporates, and cooling water. The source also
lists 26–32 kg/t of "other waste" and 6–7 kg/t of hazardous waste, without saying what they are
[10, Table 9.4, p. 155].

### Independent checks

**Wastewater load: consistent.** The balance predicts 2.63 kg of COD per tonne, against 2.0–2.6 kg/t reported before
treatment [10, Table 9.4, p. 155].

- Finish: 0.8575 × 2.89 = 2.48 kg. The factor is for oleic acid (25.5 × 32.0 / 282.5), as a stand-in (**ASSUMED**).
- Caprolactam: 0.071 × 2.12 = 0.15 kg. The factor is 7.5 × 32.0 / 113.2, with nitrogen left as ammonia.

This is a plausibility check only: the finish recipe is unknown and most inputs are midpoints. **It depends strongly on
the finish content.** With 1.1% on the yarn and still 14 kg applied, 14 − 11 − 0.6425 = 2.36 kg would reach the
wastewater. The COD would then be 2.3575 × 2.89 + 0.15 = 7.0 kg/t, far above the reported range. The agreement therefore
does not prove the 1.25%.

**Polymer use: consistent.** Our 0.984 t/t matches the 1.0 t/t in [10, Table 9.4, p. 155] and lies in the 0.95–1.07 t/t
of [10, Table 9.9, p. 157].

**Organics to air: same order.** Our 0.675 kg/t compares with 0.45 kg/t after recovery in [12, Table 6.9-2, p. 6.9-7].

### Sensitivity

| Change from the reference | Chips, kg per t of yarn | Finish applied, kg per t of yarn |
| --- | ---: | ---: |
| **Reference: 30 kg waste, 3.5% water, 1.25% finish** | **984** | **14.0** |
| No waste | 954 | 14.0 |
| 60 kg waste, the top of [10, Table 9.9, p. 157] | 1,014 | 14.0 |
| 130 kg waste, from a commercial FDY declaration [2, p. 16] | 1,084 | 14.0 |
| Yarn with 1.1% finish, within both finish specifications | 986 | 12.5 |
| Yarn with 3% water and 1.0% finish | 992 | 11.5 |
| Yarn with 4% water and 1.5% finish | 977 | 16.5 |

**Finish loss is held at the reference 1.5 kg/t in every case (ASSUMED)**: 14 − 12.5 = 1.5, of which 0.6425 kg goes to
air and 0.8575 kg to wastewater. Finish applied is therefore the finish on the yarn plus 1.5 kg: 11 + 1.5 = 12.5 kg,
10 + 1.5 = 11.5 kg and 15 + 1.5 = 16.5 kg in the last three rows. All lie outside the 13–15 kg/t for PA6 textile fibre
[10, Table 9.4, p. 155] but inside the 5–22.4 kg/t for all polyamide textile yarn [10, Table 9.9, p. 157]. The real loss
probably changes with the dose; how is **OPEN**. It does not affect the chip demand.

**Waste matters most, and the sources disagree.** The 130 kg is material sent to recycling from spinning and warping
together, so spinning alone may be lower. It may also include packaging. In five of the six patent trials, 91.4–100% of
the polymer fed became full, top-grade bobbins [1, Table 2, col. 10, defined in col. 7]; the sixth gave only "greater
than 90%". The rest includes lower-grade bobbins as well as waste, so the waste share is **OPEN**.

## Energy

### What the sources give

| Source and scope | Total energy, GJ/t | kWh/kg (*calculated*) |
| --- | ---: | ---: |
| **PA6 textile fibre** [10, Table 9.4, p. 155] | **8.0–8.5** | **2.2–2.4** |
| All polyamide textile yarn, special products included [10, Table 9.9, p. 157] | 8–40 | 2.2–11.1 |
| PA6 carpet and technical yarn [10, Table 9.4, p. 155] | 9.4–9.7 | 2.6–2.7 |

**Electricity and heat per kg are OPEN.** The tables add electricity, steam and heat-transfer fluid together. They do not
say whether electricity is counted as delivered or as primary energy. Other chapters of the same document do count
primary energy, at 40% efficiency for electricity [10, Table 3.9, note 3, p. 62].

**Melting needs little heat, but its share of the total is OPEN.** Heating PA6 from 40 to 270 °C and melting it takes
about 0.67 MJ/kg, or **0.19 kWh/kg** (*calculated*). This is the heat the polymer absorbs, without extruder losses. Its
share depends on what the 8.0–8.5 GJ/t counts:

| If the 8.0–8.5 GJ/t is… | Melting, in the same terms | Share (*calculated*) | Left for everything else |
| --- | ---: | ---: | ---: |
| Delivered energy | 0.67 MJ/kg | About 8% | 7.3–7.8 MJ/kg, delivered |
| Primary energy, with electric melting at 40% efficiency (**ASSUMED**) | 1.67 MJ/kg | About 20–21% | 6.3–6.8 MJ/kg, primary |

Neither row is a finding: the source does not say which applies. The heat itself comes from:

- Heating: the liquid heat capacity of [13], 0.1526 T + 223.95 J/(mol K), from 313 to 543 K gives 66,530 J/mol, or
  588 kJ/kg at 113.16 g/mol. Using it for the solid too is a simplification (**ASSUMED**).
- Melting: 26.0 kJ/mol for full crystals [13] × 35% crystallinity (**ASSUMED**) = 80 kJ/kg.

**How the rest divides is OPEN.** Likely users are moving and conditioning air, compressed air, hot rolls, winders and
equipment losses. If the total is primary energy, the rest also includes losses in power generation. No source we read
gives a split, so the remainder must not be assigned to any of these. All process areas are air-conditioned
[10, p. 147]. One nylon plant in South Carolina saved 15 million kWh a year on compressed air alone
[14, p. 1]. It gives no yarn output, so we cannot turn that into kWh/kg.

### Test of the open `nylon-fibre` activity

The activity in `lci/open/fibres-textiles.yaml` uses 1.0 kg of chips, 1.5 kWh of electricity (**ASSUMED** there) and no
heat per kg of fibre.

| If the 8.0–8.5 GJ/t is… | Then | Verdict on 1.5 kWh/kg (5.4 MJ/kg) |
| --- | --- | --- |
| Delivered energy | 2.6–3.1 MJ/kg more is needed, as heat or electricity | Covers only 64–68% of the total |
| Primary energy, all from electricity at 40% | Electricity is 0.89–0.94 kWh/kg | Too high |

**Result: the evidence cannot test the electricity value.** It neither supports 1.5 kWh/kg nor justifies a new number.
Three points for whoever revises the activity:

- **Chips: supported.** 1.0 kg/kg is within 2% of our 0.984.
- **Heat: check it.** Spinning plants use steam and heat-transfer fluid as well as electricity [10, p. 151], and the
  activity has neither.
- **Spin finish: missing.** It is about 14 g/kg.

**A newer declaration points to higher use.** For PA6 FDY yarn in 2019, spinning, warping and transport together used
25.84 MJ of renewable and 3.77 MJ of other primary energy per kg [2, p. 15]. The plant burns biomass for steam
[2, p. 21]. Upstream losses and warping are included, so this is not a value for spinning.

### Water

The source gives 42–53 t/t for PA6 textile fibre [10, Table 9.4, p. 155]. It does not split cooling, air conditioning and
process water, or say how much is reused.

## Library interfaces

This brief changes none of these files.

| Interface | Use |
| --- | --- |
| `polyamide-6-1` | Supplies the chips. Could take back recovered monomer, 0.87 kg/t |
| `polyamide-66-1` | Feed of the PA66 variant, after drying |
| `caprolactam-pa6-recycling-1` | Possible outlet for waste yarn. Finish on the yarn must be checked |
| `nylon-fibre` in `lci/open/fibres-textiles.yaml` | See the test above |
| [Fatty alcohols brief](979-fatty-alcohols.md) | Possible raw material for spin finish. The recipe is **OPEN** |
| [Polyamide 11 brief](1508-polyamide-11.md), [polyester fibres #1354](https://github.com/ChemE-as-Code/process-library/issues/1354) | Neighbouring topics, outside this brief |

Yarn is the only product here. If waste is sold or recycled, follow the [system model](../system-model.md).

## Hazards and emissions

- **Caprolactam fume** forms at the spinneret. It is harmful if swallowed or inhaled and irritates skin, eyes and
  airways [15]. The EU limit for dust and vapour is 10 mg/m³ over eight hours and 40 mg/m³ short-term [16]. Workplace
  levels are **OPEN**.
- **Oil mist** comes from drawing and hot rolls. Filters, electrostatic precipitators or scrubbers remove it
  [10, p. 152]. Fire risk from oil deposits in ducts is **not assessed**.
- **Oligomers** can deposit near the spinneret and in ducts. Amounts and cleaning are **OPEN**.
- **Wastewater** is mostly from the fume scrubbers and suits biological treatment that also removes nitrogen
  [10, p. 151]. The US rules cover PA6 fibres [17]. For existing direct dischargers, 40 CFR 414.31 limits the **mass** of
  five-day oxygen demand (BOD5) discharged: process wastewater flow × a listed concentration. For the monthly average,
  that calculation factor is 18 mg/L, so each m³ of process wastewater allows 18 g of BOD5. It is not in itself a cap on
  the concentration. The limit per tonne of yarn is **OPEN**, because the process wastewater flow is.
- **Hot melt at 270 °C, fast rolls and winders** can burn or entangle. Safeguards are **not assessed**.
- **Noise and nitrogen.** Noise inside the plant and the risk of oxygen loss around silos are **not assessed**.
- **Microfibre release** is **not assessed**.

## Open points

1. Electricity and heat per kg for PA6 FDY, split by melting, air handling, compressed air, rolls and winders.
2. Whether the BREF totals are delivered or primary energy. This also decides the share of melting.
3. Weighed waste by type (start-up, pack change, yarn breaks) and its outlet.
4. Quench air flow and temperature, and nitrogen use.
5. Finish content of the yarn before warping, spin finish recipe, strength of the emulsion and loss on hot rolls.
6. Chip viscosity that matches the 18,000 g/mol in `polyamide-6-1`.
7. Tonnage of a named plant making only PA6 FDY, and of any direct-spinning plant.

**Priority: keep P3.** The route is commercial, the feed is already in the library and the material balance can be
modelled now. Start a process folder once point 1 has plant data, because energy decides the result.

## Source register

Read on 29 December 2026. Only facts were taken, restated in our own words. No text, table or figure is copied.

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | AdvanSix, [US 10,494,740 B2](https://patents.google.com/patent/US10494740B2/en), Dual-terminated polyamide for high speed spinning application, 3 December 2019 | Spinning analogue: chips, settings, yarn tests | US patent text, typically free of copyright (USPTO) |
| 2 | Aquafil, [EPD for ECONYL nylon textile filament yarns](https://web.archive.org/web/2022/https://www.aquafil.com/assets/uploads/EPD_ECONYL_NTF_2020.pdf), S-P-00278, revision 6, 7 May 2020, archived copy. PDF page numbers. The polymer is recycled PA6 | Reference yarn and its composition, waste, primary energy | Company copyright, facts only |
| 3 | [Regulation (EU) No 1007/2011](https://www.legislation.gov.uk/eur/2011/1007/annex/IX), Annex IX | Moisture allowance | EU law, reuse under Decision 2011/833/EU |
| 4 | NUREL, [Company](https://nurel.com/en/fibers-division/company/) | Route scale | Company copyright, facts only |
| 5 | Yiwu Huading Nylon, [2025 half-year report](http://static.cninfo.com.cn/finalpage/2025-08-19/1224503372.PDF), in Chinese | Route scale | Statutory filing, no open licence found, facts only |
| 6 | Zhang et al., [Sustainable production of polyamide 6 fibers](https://doi.org/10.1021/acssuschemeng.2c06974), *ACS Sustainable Chemistry & Engineering* 11(9), 3789–3800, 2023. Read as the [accepted manuscript](https://pureadmin.qub.ac.uk/ws/portalfiles/portal/433354940/Sustainable_production_of_polyamide_6_fibers.pdf), with its page numbers | Direct spinning of PA6 | ACS copyright, facts only |
| 7 | Technip Zimmer, [US 11,066,518 B2](https://patents.google.com/patent/US11066518B2/en), Method and device for the production of polyamide 6 with low extract content, 20 July 2021 | Direct against chip-fed spinning | US patent text, typically free of copyright (USPTO) |
| 8 | ChemEx World, [Hengyi Petrochemical announces PA6 project](https://chemexworld.com/en/news/hengyi-petrochemical-announces-rmb-487b-pa6-project), 11 August 2026. Trade press | Planned direct spinning | Publisher copyright, facts only |
| 9 | Nilit, [US 10,597,803 B2](https://patents.google.com/patent/US10597803B2/en), Cooling polyamide yarn, 24 March 2020 | PA66 polymer and spinning | US patent text, typically free of copyright (USPTO) |
| 10 | European Commission, [Reference Document on BAT in the Production of Polymers](https://aida.ineris.fr/sites/aida/files/documents-bref/pol_bref_1006.pdf), October 2006 (BREF). Table 9.4 uses Italian data from 2004, Table 9.9 industry data from 2004 | Process, energy, water, finish, emissions, waste | Commission document, reuse with acknowledgement under Decision 2011/833/EU |
| 11 | This library, [`polyamide-6-1` DESIGN.md](https://github.com/ChemE-as-Code/process-library/blob/main/processes/polyamide-6-1/DESIGN.md) | Chip properties | CC BY 4.0 |
| 12 | US EPA, [AP-42, section 6.9, Synthetic Fibers](https://gaftp.epa.gov/ap42/ch06/s09/final/c06s09_1995.pdf), September 1990, reformatted January 1995. Factor rating C | Process, fume | US government publication |
| 13 | Gaur et al., [Heat Capacity and Other Thermodynamic Properties of Linear Macromolecules. VIII](https://doi.org/10.1063/1.555678), *J. Phys. Chem. Ref. Data* 12, 65, 1983. Equation 9 and Table 15, taken from [11, SRC-5] | Melting heat | NIST reference data, no open licence found, facts only |
| 14 | US Department of Energy, [Compressed Air System Optimization at a Synthetic Textile Plant](https://pubdb.bfe.admin.ch/en/publication/download/5206), May 2001. Solutia, Greenwood. PDF page number | Compressed air | US government publication |
| 15 | Regulation (EC) No 1272/2008, entry for ε-caprolactam, read through [PubChem](https://pubchem.ncbi.nlm.nih.gov/compound/7768#section=GHS-Classification) | Hazard classes | EU law, reuse under Decision 2011/833/EU |
| 16 | [Directive 2000/39/EC](https://www.legislation.gov.uk/eudr/2000/39/annex), Annex | Exposure limit | EU law, reuse under Decision 2011/833/EU |
| 17 | [40 CFR 414.30 and 414.31](https://www.ecfr.gov/current/title-40/part-414/subpart-C), Other Fibers | Flow-based mass limit on BOD5 | US regulation |

**Set aside, no values used:**

- [Synthetic Fiber Production Facilities, Background Information](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=000026IM.TXT)
  (US EPA) gives plant-wide energy for a typical fibre plant, with a coal figure that cannot be right for that size.
- [Industrial Process Profiles, chapter 11](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=91016AXJ.TXT) (US EPA, 1977)
  states that it found no utility data for melt spinning.
- [Fibers, 4. Polyamide Fibers](https://doi.org/10.1002/14356007.a10_567.pub2), Ullmann's Encyclopedia, was not read and
  is a discovery pointer only.
