# Residue hydroprocessing (fixed-bed and ebullated-bed)

[Issue #1632](https://github.com/ChemE-as-Code/process-library/issues/1632) · P3 · Proposed discovery brief for candidate `residue-hydroprocessing`, under #306 and #174. Not reviewed by a person. No process ID is committed and calculation maturity is not assessed.

**Recommendation.** Start with fixed-bed hydrotreating of high-sulfur atmospheric residue, with two switchable guard reactors and once-through oil flow. Keep ebullated-bed hydroconversion of vacuum residue as the compared variant. The fixed-bed case comes first because one open source gives its full product slate and hydrogen use, and that balance closes [1]. No equally complete ebullated-bed balance by mass was found.

## Proposed basis

| Item | Proposal |
| --- | --- |
| Feed | Middle East atmospheric residue, 4.0 wt% sulfur, 100 mg/kg Ni+V, 7 wt% boiling below 370 °C [1] |
| Capacity | 250 t/h, 2.0 Mt/a in 8000 h (ASSUMED, the feed rate of `fcc-1`) |
| Geography | Generic integrated EU refinery (ASSUMED) |
| Functional unit | 1 t of fresh residue treated, for route comparison. A dataset would later need allocation between products |
| Main product | Treated residue boiling above 350 °C, exported unsplit as a low-sulfur fuel oil component |
| Other products | One liquid cut boiling below 350 °C, and C1–C4 gas |

### Feed band

The yield source gives no density, carbon residue or nitrogen for its feed. Two other patents from the same company describe similar feeds in full. Its sulfur and metals lie between theirs, so they serve as a band for the missing properties.

| Property | Lower, Arabian Light atmospheric residue [2] | Reference feed [1] | Upper, 70/30 atmospheric and vacuum residue [3] | Library crude, above 360 °C |
| --- | ---: | ---: | ---: | ---: |
| Density, kg/m³ | 971 | not given | 994 | 969 |
| Sulfur, wt% | 3.38 | 4.0 | 4.3 | 1.33 |
| Ni + V, mg/kg | 51.6 | 100 | 121 | 31 |
| Conradson carbon, wt% | 10.2 | not given | 14 | 7.9 |
| C7 asphaltenes, wt% | 3.2 | not given | 6 (method not stated) | not calculated |
| Nitrogen, wt% | 0.23 | not given | not given | not calculated |

The last column is our blend of 31.7 parts vacuum gas oil and 20.9 parts vacuum residue, using the Johan Sverdrup assay facts recorded in [`refinery-distillation-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/refinery-distillation-1/DESIGN.md), [`fcc-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/fcc-1/DESIGN.md) and [`delayed-coking-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/delayed-coking-1/DESIGN.md). The assay cuts differ from the model cuts by 5 to 15 °C, so it is approximate. It holds a third of the reference sulfur and metals. **The yields below must not be applied to the library crude.**

## Route comparison

| Route | Evidence read | Judgement |
| --- | --- | --- |
| Fixed bed, guard and main reactors | Suits feeds up to about 100 mg/kg metals at modest conversion [4, p. 81]. An industrial four-reactor unit converts 15–20 wt% to gas and light oil [5] | **Reference** |
| Moving (bunker-flow) bed, then fixed beds | Demetallisation catalyst is replaced on stream, for feeds of about 100–500 mg/kg metals [4, pp. 81, 87] | Later variant for high-metal feeds |
| Ebullated bed | Same metal range, catalyst added and withdrawn in operation [4, p. 81]. Typically 415–440 °C and 168–207 atm [6] | **Compared variant**, for vacuum residue |
| Slurry phase, iron-based additive | A test with 3 wt% limonite at about 451 °C and 13 MPa gauge converted 93 % of the material boiling above 510 °C [7] | Outside the first case. No balance taken |
| Slurry phase with coal-based additive, fixed-bed black-oil conversion | No open source read | Gap |

### Same feed, different reactors

One patent ran three pilot arrangements on the same Safaniya vacuum residue (5.39 wt% sulfur, 213 mg/kg Ni+V) at 15 MPa [8]. This isolates the reactor choice better than comparing licensors' separate feeds.

| Result | Three fixed beds | Two ebullated beds | Ebullated, then two fixed |
| --- | ---: | ---: | ---: |
| Reactor temperature, °C | 380–390 | 425 | 430, then 380 |
| Residue left above 550 °C, wt% of feed | 42.6 | 22.3 | 27.3 |
| Sulfur removed from C5+ liquid, % (our calculation) | 91 | 83 | 91 |
| Ni + V in product above 370 °C, mg/kg | 9 | 41 | 15 |
| Conradson carbon in product above 370 °C, wt% | 8 | 16 | 9 |
| Insolubles in that product (IP 375), wt% | below 0.1 | 0.9 | 0.15 |

The ebullated bed converts more, but its heavy product is dirtier and less stable. The patent judged that product too high in carbon residue for conventional residue cracking, and in need of an aromatic diluent as fuel oil. The fixed-bed product was cracked directly in a pilot residue cracker. The patent gives no hydrogen use for these runs. It favours the third arrangement, which is its own invention.

## Reference flowsheet and conditions

1. Filter and preheat the residue, mix it with hydrogen and heat it in a fired heater.
2. Remove metals in two switchable guard reactors, Ra and Rb. One can be taken off line while the other runs. In [1] each is off line for 3 weeks per catalyst renewal.
3. Remove sulfur, nitrogen and carbon residue in three fixed-bed reactors, with hydrogen quench between beds.
4. Separate at high and low pressure. Wash the cooled vapour with water to catch ammonium salts. Scrub H2S from the recycle gas with amine and recompress it. Bleed a small purge.
5. Strip and fractionate the liquid at 350 °C. No vacuum column is included.

| Condition | Value |
| --- | --- |
| Hydrogen partial pressure | 15 MPa [1] |
| Reactor inlet, start to end of cycle | 360 to 420 °C [1] |
| Cycle-average bed temperature | 390 °C [1] |
| Hourly space velocity | 2.0 h⁻¹ in each guard, 0.66 h⁻¹ over R1 and R2, 0.33 h⁻¹ in R3, 0.18 h⁻¹ overall [1] |
| Cycle | 11 months, with more than 90 % metals removal [1] |
| Hydrogen circulation | 1000 L/L feed in a comparable pilot test at 15 MPa total [2]. Not given for the reference case |

The space velocities agree with each other, since 1/2 + 1/2 + 1/0.66 + 1/0.33 = 5.55 h, or 0.18 h⁻¹. The BREF's typical residue figure of 55 kg/cm² hydrogen partial pressure [4, Table 2.8] is far below the reference case. It covers milder duties and is not used here.

### Reactions

Model compounds show the hydrogen demand. They are our choice and not a measured feed analysis.

- Desulfurisation of dibenzothiophene. C12H8S + 2 H2 → C12H10 + H2S
- Denitrogenation of quinoline. C9H7N + 4 H2 → C9H12 + NH3
- Demetallisation. Ni and V compounds decompose and stay on the catalyst as sulfides.
- Side reactions are aromatic saturation, cracking to lighter oil and C1–C4 gas, and coke laydown.

## Yield and hydrogen balance per 100 kg of feed

Cycle-average results of Example 1 of [1], the patent's comparative case without its added hydrocracking step. The patent rounds each figure. The right-hand columns are ours.

| Stream | kg | At 250 t/h, t/h |
| --- | ---: | ---: |
| **In** Fresh residue | 100.00 | 250.0 |
| **In** Hydrogen consumed | 1.67 | 4.2 |
| **Total in** | **101.67** | **254.2** |
| **Out** H2S | 3.94 | 9.9 |
| **Out** NH3 | 0.24 | 0.6 |
| **Out** C1–C4 gas | 1.61 | 4.0 |
| **Out** Liquid below 350 °C | 17.9 | 44.8 |
| **Out** Oil from 350 to 520 °C | 40.2 | 100.5 |
| **Out** Residue above 520 °C | 37.8 | 94.5 |
| **Total out** | **101.69** | **254.2** |

The mass closes to +0.02 kg, which is rounding. The treated residue product is 40.2 + 37.8 = **78.0 kg**. Metals (about 0.01 kg) and coke on catalyst are not listed in the source.

**Hydrogen.** 1.67 wt% is 16.7 kg/t, or **186 Nm³/t**.

```text
hydrogen in H2S = 3.94 × 2.016 / 34.08 = 0.23 kg
hydrogen in NH3 = 0.24 × 3.024 / 17.03 = 0.04 kg
into hydrocarbons, by difference        = 1.39 kg (84 %)
```

This is chemical consumption. Hydrogen dissolved in products and lost in the purge is extra and has no source yet.

**Sulfur.** H2S carries 3.94 × 32.06 / 34.08 = 3.71 kg of the 4.00 kg fed, so 93 % is removed. The other 0.29 kg stays in the liquids. If all of it were in the treated residue, that product would hold at most 0.38 wt% sulfur. The patent reports below 0.5 wt% for the treated residue of its own variant, with similar purification.

**Nitrogen.** NH3 carries 0.20 kg, so the feed must hold at least 0.20 wt% nitrogen. The Arabian Light residue has 0.23 wt%, which would imply 87 % removal. That looks high for residue, so the reference feed probably holds more. Its assay is needed.

**Metals.** At 90 % removal, 90 g/t is laid down on the catalyst. The treated residue then holds at most 10 / 0.78 = 13 mg/kg.

### Checks against other sources

- Gas plus liquid below 350 °C is 19.5 kg. This falls in the 15–20 wt% reported for an industrial unit [5]. The feed already holds 7 % below 370 °C, so true conversion is lower.
- The BREF quotes 1.8 wt% hydrogen for residue hydrotreating [4, p. 192], close to 1.67 wt%. Its 260–500 Nm³/t refers to deep conversion of atmospheric residue [4, Table 3.62], which is a more severe case.

### Ebullated-bed figures for comparison

| Vacuum residue case | Conversion | Hydrogen | Source |
| --- | --- | --- | --- |
| Extra-heavy crude, 337 mg/kg Ni+V, 421 and 426 °C | 65.6 wt% | 1.48 wt% (165 Nm³/t) | [9], comparative example |
| Arabian Medium | 65 % | 1410 scf/bbl (238 Nm³/m³) | [6, Table 3-3] |
| Arabian Medium | 90 % | 1860 scf/bbl (313 Nm³/m³) | [6, Table 3-3] |

Hydrogen use differs by feed as much as by reactor, so these cases do not show that either route needs less. In [6] the C1–C3 yield rises from 3.1 to 6.7 wt% between the two conversions. Its liquid yields are by volume without densities, so no mass balance can be closed from them.

## Boundary and links to the library

**Inside.** Feed filtration and heating, make-up and recycle compression, reactors, separation, wash water, recycle gas amine absorber, fractionation, and catalyst change-out.

**Outside.** Crude distillation, hydrogen production, amine regeneration, sulfur recovery, sour water stripping, treatment of the light liquid, cracking or coking, and spent catalyst processing.

| Link | Library entry | Finding at 250 t/h |
| --- | --- | --- |
| Feed | [`refinery-distillation-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/refinery-distillation-1) (#649) | Makes 526 t/h above 360 °C, but sends it all to its vacuum unit. Tapping it needs a new outlet and starves the vacuum gas oil users |
| Hydrogen, default | [`hydrogen-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrogen-1) | Needs 46 400 Nm³/h of its 100 000 Nm³/h, before losses. Delivered at 2.85 MPa, so make-up compression belongs here |
| Hydrogen, variant | [`syngas-residue-pox-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/syngas-residue-pox-1) (#1481) | Its 25 t/h unit makes 2894 Nm³ H2+CO per t, or about 72 000 Nm³/h. Enough if fully shifted, but CO shift and purification are outside that entry |
| Off-gas | [`sulfur-recovery-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/sulfur-recovery-1) | Sends 222 t/d of sulfur, **more than twice** its 100 t/d. It takes amine acid gas, so NH3 must leave in sour water |
| Cracking | [`fcc-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/fcc-1) (#646) | Not a match. It models clean vacuum gas oil with full combustion. The BREF asks for catalyst cooling at 5–10 % carbon residue [4, p. 54]. A residue cracker is missing |
| Coking | [`delayed-coking-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/delayed-coking-1) | Could take the part above 520 °C (94.5 t/h against 125 t/h), which needs a vacuum column. The coke would be lower in sulfur, yields unknown |
| Hydrocracking | [`hydrocracking-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrocracking-1) (#651) | Could take the 350–520 °C cut (100.5 t/h against 200 t/h) after the same vacuum split. Nitrogen and metals must be checked |
| Light liquid | [`hydrotreating-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrotreating-1) (#640) | Needs a naphtha and gas oil split. Quality not reported |
| Spent catalyst | [Reclamation brief, #1495](1495-spent-hydroprocessing-catalyst-reclamation.md) | Carries the vanadium and nickel. See below |

[Coverage](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml) has no residue hydroprocessing route, and its `hydrotreating` entry says residue is not covered. Deasphalting ([#1631](1631-solvent-deasphalting.md)) and visbreaking ([#1630](1630-visbreaking.md)) are rival uses of vacuum residue.

### Catalyst replacement

At 980 kg/m³ feed (ASSUMED, inside the band), 250 t/h is 255 m³/h. The five beds then hold 5.55 h × 255 = 1410 m³ of catalyst, including 128 m³ in each guard.

Assume all beds are renewed each 11-month cycle, plus two guard changes on stream, at 600 kg/m³ (all ASSUMED). This gives about 1670 m³, or **1000 t per 2.0 Mt of feed, 0.5 kg/t**. The metals laid down add about 180 t, before coke and sulfur. In a patent example on the upper-band feed, at 19 MPa, the first guard ran 210 days before it had to be renewed [3], so the number of guard changes is plausible but not confirmed.

For comparison, the BREF gives 46 t/Mt (0.046 kg/t) for hydrodesulfurisation in general [4, Table 3.64], about a tenth. An ebullated bed uses 0.3–2.0 kg/t [6] and 1.36 kg/t in [9]. Catalyst use and metals reclamation will therefore matter more here than in `hydrotreating-1`.

The #1495 brief takes its CoMo and NiMo tonnages from the distillate units. This unit would add a stream richer in vanadium. Guard and main bed catalyst should be kept apart, since their metals differ.

## Utilities, hazards and property model

- **Utilities.** The BREF ranges for residue hydrotreating, per t of feed, are 300–800 MJ fuel, 10–30 kWh power, 60–150 kg steam, 2–3 m³ cooling water and 30–40 kg wash water [4, Table 3.63]. They date from 1991 and 1999.
- **Power check.** Compressing 186 Nm³/t from 2.85 to 17 MPa at 40 °C takes 10.7 kWh/t if isothermal, or 16 kWh/t at 65 % efficiency. Pumping the feed adds 6 kWh/t at 75 %. The outlet pressure and both efficiencies are ASSUMED. The sum of 23 kWh/t fits the BREF range, without the recycle compressor.
- **Hazards.** Hydrogen at 15 MPa and above 400 °C, H2S-rich gas, and exothermic beds that need quench and emergency depressuring. Spent catalyst can self-heat and must be unloaded under inert gas. Metallurgy for hydrogen attack and sulfidation is open. These points are engineering judgement, except the quench [5].
- **Wastes.** Spent catalyst, sour water, heater flue gas and purge gas. In the US, spent catalyst from residue units that hydrotreat is a listed hazardous waste, even if they also hydrocrack [6]. The EU classification still has to be checked.
- **Property model.** Peng–Robinson with boiling-range lumps for the oil, plus H2, H2S, NH3, H2O and C1–C4 (proposed). Sour water needs its own electrolyte model. Hydrogen solubility in residue near 400 °C needs data. The industrial model in [5] adds a six-lump scheme for resins and asphaltenes and is a starting point for kinetics.

## Questions for a maintainer

1. **What is the treated residue for?** This brief assumes low-sulfur fuel oil, because the library has no residue cracker to receive it. Choosing cracker feed instead changes the product specification and calls for a new residue cracking entry.
2. **Which feed?** Keep the high-sulfur reference with its sourced yields (recommended), or use the library crude and accept that no yields exist for it.
3. **Which hydrogen source?** Natural gas reforming is the default. Residue partial oxidation avoids gas import but needs shift and purification to be designed.
4. **How is sulfur recovery scaled?** The unit needs more than two trains of `sulfur-recovery-1`, or a smaller capacity here.

## Gaps and next step

Still needed are the density, carbon residue and nitrogen of the reference feed, product analyses by cut, C1–C4 split, hydrogen losses, start and end of cycle yields, heat of reaction, bed temperature rises, guard change frequency and metered utilities of a commercial unit. An ebullated-bed balance by mass with hydrogen is also missing.

After acceptance by a person, the next deliverable is a **block flow diagram with a stream table** for the reference case, carrying sulfur, nitrogen, metals and hydrogen. No process folder, coverage entry or 3D work is proposed yet.

- [x] Coverage and related issues checked, reference route proposed
- [x] Open sources recorded with sections read
- [x] Routes compared, basis and boundary proposed, unknowns listed
- [ ] Accepted by a person

## Source register

Read on 2026-12-27. Facts are restated in our own form and calculations are ours. Patent texts, the BREF and the EPA report are cited for facts only, and no permission to reproduce them or to practise a patent is assumed. Patent examples are applicants' data and not plant records.

1. [US 10,597,591 B2](https://patents.google.com/patent/US10597591B2/en), IFP Energies nouvelles, 2020. Read Examples 1 and 2 with Tables 1–4. Table 4 was checked against the page scan.
2. [US 8,394,262 B2](https://patents.google.com/patent/US8394262B2/en), IFP Energies nouvelles. Read the catalyst test example, Tables 7 and 8.
3. [US 2014/0001089 A1](https://patents.google.com/patent/US20140001089A1/en), switchable reactors with bypass. Read Examples 1 and 2.
4. Barthe et al., [REF BREF, EUR 27140 EN, 2015](https://doi.org/10.2791/010758), read as [this copy](https://aida.ineris.fr/sites/default/files/documents-bref/REF_BREF_2015.pdf). Read §2.5 p. 54, §2.13 pp. 79–87 with Table 2.8, and §3.13 pp. 192–195 with Tables 3.62–3.64.
5. Wang et al., [Modeling and Simulation of Reaction and Fractionation Systems for the Industrial Residue Hydrotreating Process](https://doi.org/10.3390/pr8010032), Processes 2020, 8, 32. Open access, CC BY 4.0. Read the process description, feed characterisation and results. Plant rates appear only in figures and were not taken.
6. SAIC for US EPA, [Supplemental Information Regarding Petroleum Hydroprocessing Units](https://archive.epa.gov/epawaste/hazard/web/pdf/bd-hp.pdf), 2001. Read the introduction and §3.1 with Tables 3-1 to 3-3, which quote trade literature of 1997 and 1998.
7. [US 4,655,903 A](https://patents.google.com/patent/US4655903A/en). Read Example I (Zuata vacuum residue, slurry reactor).
8. [US 6,447,671 B1](https://patents.google.com/patent/US6447671B1/en). Read Examples 1–3 with Tables 1a–1c. Pilot units.
9. [US 8,926,824 B2](https://patents.google.com/patent/US8926824B2/en). Read the comparative example, Tables 1–3.
10. [Oil Refining, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a18_051.pub2), pub2, §3.6.3, pp. 233–236 as given in #1632. Licensed pointer, not read here and not used for any number.
