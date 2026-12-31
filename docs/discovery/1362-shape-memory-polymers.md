# Shape-memory polymers: crosslinked polyethylene heat-shrink tube

[Issue #1362](https://github.com/ChemE-as-Code/process-library/issues/1362) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) · priority P3

**Proposed brief, unreviewed.** Calculation maturity is not assessed and no process ID is reserved.

**Recommendation: model a thin polyethylene heat-shrink tube for insulating capacitors.** The tube is extruded,
crosslinked with an electron beam, expanded to twice its diameter while hot, and cooled. It shrinks back when the user
heats it. One tonne of good tube is about **440 km** and takes about **1,053 kg of compound**, if 5% of the irradiated
tube is rejected (**ASSUMED**).

**Two things decide the design:**

- **Heat in the beam.** The dose of 240 kGy would warm the tube by about 100 °C if none of the heat escaped. The tube
  probably needs several passes with cooling between them.
- **Where scrap arises.** Scrap from before the beam can be melted again. Scrap from after it cannot.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated*
marks our arithmetic, and **OPEN** marks what we could not source. Tonnes are metric.

## Product

| Item | Reference case | Basis |
| --- | --- | --- |
| Use | Insulating cover for a capacitor | [1, description] |
| As extruded, before programming | 3.5 mm inside diameter, 0.2 mm wall | [1, para. 30] |
| As sold, after programming | 7.5 mm outside diameter | **ASSUMED** equal to the bore of the sizing die [1, para. 30] |
| Wall as sold | 0.10 mm | *Calculated*, for constant length and volume |
| Composition, parts by mass | 70 polyethylene, 30 ethylene–ethyl acrylate copolymer (EEA), 5 zinc oxide, 3 phenolic and 2 sulfur antioxidant | [1, Table 2, Example 2] |
| Polyethylene grade | Specific gravity 0.942, melt flow rate 0.09, Mw/Mn 52 | [1, Table 2, note 5] |
| Uneven wall, (max − min) / max | 17%. The patent's limit for good printing is 25% | [1, Table 2 and description] |
| Elongation at break | 360% new, 320% after 168 h at 158 °C | [1, Table 2 and para. 32] |

**This is a patent example, not a sold grade.** We found no data sheet with this recipe. Example 2 was chosen because it
was the only one of its table to pass all three ageing tests [1, paras. 35–38].

### How the shape memory works

The crosslinks remember the extruded shape. The crystals hold the expanded one. Melting the crystals releases it, so the
**switching temperature is the melting point**.

| Property | Value | What was tested |
| --- | --- | --- |
| Melting point | About 121 °C at 200 kGy, 124 °C without irradiation. The text of the same paper gives about 130 °C | Plain high-density polyethylene [2, Table 2 and Section 3] |
| Gel fraction, a measure of crosslinking | 93% at 200 kGy | Same [2, Table 1] |
| Shape fixity and recovery | Both above 79% | All irradiated samples, with and without fibres, in bending [2, Section 3.6] |
| Shape fixity | 100% | Plain low-density polyethylene at 150 kGy, in bending [3, free recovery section] |

These are **laboratory results on other grades**, irradiated with gamma rays and bent instead of expanded. They show that
the mechanism works, not how our tube performs. The patent says its tube was fully restored at 150 °C [1, para. 32], but
gives no recovered diameter. **Fixity, recovery ratio, lengthwise shrinkage and melting point of the reference tube are
OPEN.**

## Why this polymer and this route

| Candidate | Evidence found | Decision |
| --- | --- | --- |
| **Crosslinked polyethylene tube** | Full recipe, sizes, dose and temperatures in one patent [1]. Heat-shrink tube is an established industry [4, p. 3] | **Reference** |
| Shape-memory polyurethane | Sold as grade MM4520 by SMP Technologies, with a glass transition of 45 °C [5]. We found no article with its forming recipe and mass | Variant. The [TPU brief](1164-thermoplastic-polyurethane.md) covers ordinary TPU |

| Crosslinking route | Evidence | Decision |
| --- | --- | --- |
| **Electron beam, after extrusion** | Used in the patent [1] and by TE Connectivity [6, pp. 14–15] | **Reference** |
| Chemical | DSG-Canusa uses both irradiation and chemical crosslinking in its heat-shrink plants [7] | Variant. Recipe **OPEN** |

### Deployment

- **The product family is commercial.** Sumitomo Electric sells SUMITUBE heat-shrink tube and itself describes it as using the
  shape-memory effect of plastics after electron-beam treatment. Polyolefins are among its raw materials [8].
- **The production sequence is commercial.** TE Connectivity describes compounding, extrusion, beam treatment and expansion
  [6, pp. 14–15]. Its RNF-100 polyolefin tube shrinks 2:1, like ours [9].
- **The route goes back to 1957.** Rayclad Tubes was formed that year to make beam-crosslinked polyethylene heat-shrink tube
  [4, p. 3].
- **OPEN:** output of any named plant, and whether this patent recipe was ever sold. The patent applicant belongs to the
  Sumitomo Electric group, but that does not prove either.

## Boundary and process steps

**In:** purchased polyethylene, EEA, zinc oxide and antioxidants; electricity, cooling water, compressed air and vacuum.
**Out:** expanded tube on reels, crosslinked scrap, hydrogen and ozone in exhaust air, waste heat.

**Outside:** making the polymers and additives, printing, cutting to customer lengths, and shrinking the tube onto the
capacitor. That last step is the end-use activation.

| Step | What happens | Condition |
| --- | --- | --- |
| Compounding | Polymers, zinc oxide and antioxidants are melt-mixed and pelletised | **OPEN** |
| Extrusion | Compound is melted, shaped into a tube and cooled | 3.5 mm inside, 0.2 mm wall [1, para. 30]. Melt temperature 200 °C **ASSUMED** |
| Electron beam | Crosslinks form in the solid tube | 240 kGy [1, para. 30]. Voltage and number of passes **OPEN** |
| Heating | Tube passes through hot air | 150 °C [1, para. 30]. Time **OPEN** |
| Expansion (programming) | Vacuum in a sizing die pulls the soft tube outwards | Die bore 7.5 mm [1, para. 30]. Vacuum level **OPEN** |
| Cooling (fixing) | Tube touches the cold die and crystallises while expanded | Die at 5 °C [1, para. 30] |
| Finishing | Inspection and winding | Reject rate **OPEN** |

## Reference quantity and geometry

**The reference quantity is 1,000 kg of good expanded tube at the plant gate.** Everything here is *calculated*:

| Quantity | Arithmetic | Result |
| --- | --- | ---: |
| Plastic cross-section, as extruded | π × (3.5 + 0.2) × 0.2 | 2.325 mm² |
| Plastic cross-section, 7.5 mm outside and 0.10 mm wall | π × (7.5 − 0.10) × 0.10 | 2.325 mm² |
| Expansion at mid-wall | 7.4 / 3.7 | 2.0 times |
| Compound density | 110 / (70/0.942 + 30/0.932 + 5/5.61 + 5/1.1) | 0.983 g/cm³ |
| **Mass per length** | 2.325 × 0.983 | **2.28 g/m** |
| **Length per tonne** | 1,000 / 2.285 | **438 km** |

- The equal cross-sections explain the 0.10 mm wall. The patent also calls the expansion about twofold.
- Polymer gravities are from [1, Table 2, notes 5 and 7] and that of zinc oxide from [10]. The 1.1 g/cm³ for both
  antioxidants is **ASSUMED**; 1.0 to 1.2 changes the density by less than 0.5%.
- Wall thickness matters more. An extruded wall of 0.18 or 0.22 mm (**ASSUMED**) gives 2.05 or 2.53 g/m.
- Any change in length during expansion changes the grams per metre, but not the balance per tonne.

## Material balance

### Choices behind the numbers

| Item | Value | Basis |
| --- | --- | --- |
| Scrap before the beam | 5% of the tube extruded, all reground and extruded again | **ASSUMED** |
| Scrap after the beam | 5% of the tube irradiated, leaves as waste | **ASSUMED** |
| Hydrogen released | 3.1 molecules per 100 eV | Measured on high-density polyethylene with gamma rays [11]. Applied to both polymers, but not the additives (**ASSUMED**) |
| Other losses | None | **ASSUMED**. Compounding losses and fumes are **OPEN** |

### Per tonne of good tube

| kg | Fresh feed | Good tube | Crosslinked scrap | Hydrogen |
| --- | ---: | ---: | ---: | ---: |
| Polyethylene | 670.0 | 636.4 | 33.5 | 0.10 |
| EEA | 287.1 | 272.7 | 14.4 | 0.04 |
| Zinc oxide | 47.9 | 45.5 | 2.4 | – |
| Phenolic antioxidant | 28.7 | 27.3 | 1.4 | – |
| Sulfur antioxidant | 19.1 | 18.2 | 1.0 | – |
| **Total** | **1,052.8** | **1,000.0** | **52.6** | **0.15** |

Totals come from unrounded values, so rows can differ by 0.1 kg. **The balance closes by construction.** The extruder melts
1,108 kg, of which 55 kg is reground tube.

**Hydrogen:** 240 kJ/kg × 3.1 molecules per 100 eV is 0.077 mol per kg of polymer. That is about 0.15 kg or 1.8 m³ (25 °C,
1 atm) per tonne of good tube. It is negligible as mass, but matters for ventilation.

### Sensitivity to scrap

All scrap rates are **ASSUMED**; the results are *calculated*. Hydrogen is left out here.

| Scrap before / after the beam | Fresh feed, kg/t | Crosslinked waste, kg/t |
| --- | ---: | ---: |
| 0% / 0% | 1,000 | 0 |
| **5% / 5% (reference)** | **1,053** | **53** |
| 5% / 5%, no regrind allowed | 1,108 | 53, plus 55 not crosslinked |
| 5% / 15% | 1,176 | 176 |
| 10% / 10% | 1,111 | 111 |

**So quality checks belong before the beam.** Uneven walls appear during expansion, however, which is after it. That is the
fault the patent sets out to reduce [1].

**Outlets for crosslinked scrap are OPEN.** It no longer melts and flows, so the
[plastics recycling brief](1145-mechanical-plastics-recycling.md) does not cover it. Grinding it into a filler, or burning it
for energy, would need its own evidence.

## Energy and the beam

**Plant electricity is OPEN.** We found no metered heat-shrink plant. The figures below are *calculated* physical minimums
or estimates.

| Use | kWh per tonne of good tube | Basis |
| --- | ---: | --- |
| Heat taken up by the melt, 20 to 200 °C | 178 | 579 kJ/kg × 1,108 kg |
| Dose absorbed in the tube | 70 | 240 kJ/kg × 1,053 kg |
| Electricity for the beam | about 175 | Half of the beam hits the tube (**ASSUMED**). Supply 125 kW for 100 kW of beam [12, PDF p. 4] |
| Heat taken up before expansion, 20 to 150 °C | 136 | 464 kJ/kg × 1,053 kg |
| Compounding, vacuum, chilling, ventilation, losses | **OPEN** | – |

- The heat values use 2.3 kJ/(kg K) (**ASSUMED**) and the melting of 61.8% crystals [2, Table 2] at 293 J/g
  [2, Section 2.3.4]. The crystal share is that of plain polyethylene and is applied to both polymers (**ASSUMED**).
- If 30% or 70% of the beam hits the tube (**ASSUMED**), beam electricity is 292 or 125 kWh/t.
- The supply figure is an author's assumption for a 2.5 MeV direct accelerator, not a meter reading. Our thin tube may use a
  smaller machine.

**The beam heats the tube.** 240 kJ/kg divided by 2.3 kJ/(kg K) is a rise of **about 104 °C** without heat loss. From room
temperature that comes close to the melting range, where the extruded shape could distort. A related patent saw this in
polyethylene film: at a nominal 190 kGy per side, the surface passed 82 °C, and the film was cooled below 37 °C before the
second side was treated [13, Example 5]. Our tube is thin and loses heat faster, but how much faster is **OPEN**.

**One beam could serve many tubes.** At 50% use, 100 kW of beam treats 750 kg/h. For this 2.28 g/m tube that is about
5.5 km per minute of finished length (*calculated*). We expect the tube to cross the beam many
times, or to share it with other products. Tube handling, not beam power, would then limit a small plant. Real line
speeds are **OPEN**.

**Penetration should not be a problem.** Beams of 300–800 keV typically reach 2 mm in material of unit density
[4, Table I]. The two walls of our tube together are 0.4 mm. An 800 keV, 100 mA unit is offered for wire and tubing
[4, p. 6]. Even dose around the tube is still **OPEN**.

## Emissions, wastes and hazards

- **Radiation:** electrons that hit matter create X-rays, so the beam needs shielding [4, p. 2].
- **Ozone:** the beam turns oxygen in air into ozone, and the US workplace limit is 0.1 ppm over 8 hours [14]. Amount and exhaust
  flow are **OPEN**.
- **Hydrogen:** it leaves the plastic by diffusion [11], so some may come out after the beam. Closed reel stores need a ventilation check.
- **Zinc oxide:** at 4.5% of the tube it stays in the product and the scrap. Its effect on waste classification is **OPEN**.
- **Cooling water:** a closed loop is **ASSUMED**. Make-up and blowdown are **OPEN**.
- **Fumes** from extrusion and from the sulfur antioxidant are **OPEN**.

## Library interfaces

This brief changes none of these files.

| Entry | Link |
| --- | --- |
| [`polyethylene-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/polyethylene-1) | Closest polyethylene supply. It makes high-density polyethylene in one loop reactor. The very broad grade needed here is a **supply gap** |
| [`acrylate-esters-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acrylate-esters-1) | Makes ethyl acrylate, the comonomer. EEA itself is a **supply gap** |
| [Ethylene–vinyl acetate, #1120](1120-ethylene-vinyl-acetate.md) | The patent allows this copolymer in place of EEA. The tests would have to be repeated |
| [Antioxidant 1076, #853](853-antioxidant-1076.md) | Same family as the phenolic antioxidant, but not the grade used |
| [Plastics processing, #1211](1211-plastics-processing.md) | Covers injection moulding. No overlap |
| [Polymer film, #996](996-polymer-film.md) | Also stretches a warm polymer, but without crosslinking |

## Data needed before opening a folder

1. Reject rates before and after the beam, and what happens to crosslinked scrap.
2. Measured diameter, wall and length before expansion, after expansion and after shrinking.
3. Beam voltage, current, number of passes, tube temperature and share of the beam used.
4. Metered electricity per tonne for extrusion, beam and expansion.
5. Line speed, heating time and vacuum of the expansion step.
6. A sold polyethylene grade that matches the patent's trial grade.
7. Output of a named heat-shrink plant.

**Priority: keep P3.** The product family is commercial and one patent gives a full recipe. But the mass balance is simple,
its scrap rates are assumed, and two of the feeds have no supplier in the library. Raise the priority once items 1, 3 and 4
have plant data.

## Source register

Read on 31 December 2026. Only facts were taken, restated in our own words. No text, table or figure is copied.

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | Sumitomo Electric Fine Polymer, [EP 1 278 212 A2](https://data.epo.org/publication-server/rest/v1.2/patents/EP1278212NWA2/document.pdf), Polyethylene heat shrinkable tube, 22 January 2003. Patent application, legal status not checked | Recipe, sizes, conditions, tests | Patent text, facts only |
| 2 | Tatár et al., [Radiation Physics and Chemistry 226, 112290](https://real.mtak.hu/222588/1/1-s2.0-S0969806X24007825-main.pdf), 2025 | High-density polyethylene: melting, gel, shape memory | CC BY 4.0 |
| 3 | [Polymer Bulletin 81, 6311–6323](https://doi.org/10.1007/s00289-023-05003-0), 2024, crosslinked polyethylene composites, read through [REAL](https://real.mtak.hu/196137/1/s00289-023-05003-0.pdf) | Low-density polyethylene: shape fixity | CC BY 4.0 |
| 4 | IAEA conference paper [SM/EB-01](https://www-pub.iaea.org/MTCD/Publications/PDF/P1433_CD/datasets/papers/sm_eb-01.pdf), industrial electron-beam processing | History, penetration, equipment, shielding | Facts only |
| 5 | Staszczak et al., [Polymers 16, 1930](https://doi.org/10.3390/polym16131930), 2024 | Polyurethane alternative | Open access, facts only |
| 6 | TE Connectivity, [Heat shrink tubing technology](https://assets.rs-online.com/image/upload/v1742826526/MKT/LP/Suppliers/te-connectivity/microsite/tec-english-heat-shrink-tubing-whitepaper.pdf), white paper, distributor copy | Commercial production steps | Company copyright, facts only |
| 7 | DSG-Canusa, [Production innovation](https://www.dsgcanusa.com/about-us/production-innovation/) | Crosslinking routes in use | Company copyright, facts only |
| 8 | Sumitomo Electric, [Heat shrink tubing](https://sumitomoelectric.com/products/tube) | Commercial shape-memory product | Company copyright, facts only |
| 9 | TE Connectivity, [RNF-100 (EMEA) standard sizes](https://mouser.com/datasheet/2/418/8/ENG_CD_RNF_100_EMEA_STANDARD_SIZES_A-2321810.pdf), distributor copy | Commercial 2:1 tube | Company copyright, facts only |
| 10 | NIOSH, [Pocket Guide: zinc oxide](https://www.cdc.gov/niosh/npg/npgd0675.html) | Specific gravity | US government work |
| 11 | Chang and LaVerne, [J. Phys. Chem. B, 1999](https://doi.org/10.1021/jp9921250), molecular hydrogen from high-density polyethylene. Abstract only, read at an [index site](https://data.zhenzhi.com/details/1/861004069) | Hydrogen yield | Publisher copyright, facts only |
| 12 | Zimek, [Nukleonika 65(3), 2020](https://doi.org/10.2478/nuka-2020-0027), economic evaluation of radiation processing | Accelerator power demand | CC BY-NC-ND 3.0, facts only |
| 13 | [EP 0 333 492 B1](https://data.epo.org/publication-server/rest/v1.2/patents/EP0333492NWB1/document.xml), heat-shrinkable films and tapes | Heating in the beam | Patent text, facts only |
| 14 | RadTech, [UV/EB equipment safety topics](https://radtech.org/wp-content/uploads/2024/09/UVEB-Equipment-Safety-Topics.pdf) | Ozone | Association copyright, facts only |

**Could not be read, no values used:**

- TE's own site, RS Components' data sheets, Sumitomo's magazine and technical review, Google Patents, OSHA's ozone page and
  FreePatentsOnline refused our requests or were unavailable.
- *Shape-Memory Polymers*, [Kirk-Othmer Encyclopedia](https://doi.org/10.1002/0471238961), was not read and is a discovery
  pointer only.
