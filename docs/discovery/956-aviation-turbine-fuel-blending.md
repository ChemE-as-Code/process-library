# Aviation turbine fuel: Jet A-1 by refinery blending

[Issue #956](https://github.com/ChemE-as-Code/process-library/issues/956) ·
[#174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P2

**Proposed brief, unreviewed.** Maturity is not assessed and no process ID is reserved.
The reference product is conventional Jet A-1, blended in a refinery from hydrotreated and
hydrocracked kerosene.

Letters in brackets refer to the source register at the end. OPEN means no usable source was found.

**Division with [brief 859](859-aviation-fuels.md).** That brief is the grade record and covers the
hydrotreating of one straight-run kerosene cut. It ends at the unit's rundown and leaves out blending
and additives. This brief starts there: finished kerosene components in their tanks, to a released
batch of Jet A-1. The hydrotreater is not repeated here.

## Grade and limits

The limits below are those of the Joint Inspection Group's free check list for Jet A-1, AFQRJOS
Issue 32 of November 2020 [A], which combines Defence Standard 91-091 and ASTM D1655. **It is not the
current issue.** In May 2026 EASA cited Issue 36B, Defence Standard 91-091 Issue 18 and ASTM D1655-25A [B].
None of those three was read, so every limit has to be checked again before design use.

| Property | Limit [A], pp. 2–3 |
| --- | --- |
| Density at 15 °C | 775.0 to 840.0 kg/m³ |
| Flash point | at least 38.0 °C |
| Freezing point | at most −47.0 °C |
| Total aromatics by the chromatographic method (D6379) | at most 26.5 vol% |
| Smoke point | at least 25.0 mm, **or** at least 18.0 mm with naphthalenes at most 3.00 vol% |
| Total sulfur | at most 0.30 wt% (3,000 mg/kg) |
| Mercaptan sulfur | at most 0.0030 wt%, or a negative doctor test |
| Distillation | 10 % recovered at 205.0 °C or below, end point at most 300.0 °C |
| Viscosity at −20 °C | at most 8.000 mm²/s |
| Net specific energy | at least 42.80 MJ/kg |
| Thermal stability | passes at 260 °C or above |
| Lubricity, wear scar | at most 0.85 mm, when the test applies |
| Electrical conductivity | 50 to 600 pS/m |

Jet A differs mainly in its freezing point, at most −40 °C ([B], p. 4), and is a variant.

## Scale evidence

- **US fleet.** The refinery yield of kerosene-type jet fuel was 11.0 % in 2024 and 11.0 % in 2025, against 6.9 %
  in 2020 [C]. Net production was 1,805 thousand barrels per day in 2024 [D], calculated as 287,000 m³/d
  (0.158987 m³/bbl). The article on the issue explains that the yield is a volume ratio of product to net
  refinery input [E]. These figures show commercial scale. They contain no blend recipe.
- **Component shares exist but are not published.** The check list requires each refinery certificate to
  report the volume percentages of non-hydroprocessed, mildly hydroprocessed, severely hydroprocessed and
  synthetic components ([A], p. 2 and note 8, p. 5).
- **Recipe of a named refinery: OPEN.** The best open evidence is a laboratory study of two kerosenes taken
  from the units of one working refinery, which it does not name [F]. There the hydrocracked kerosene already goes to
  Jet A-1 and the hydrotreated one to diesel. The study blended them in 500 ml samples and concludes that 40 vol%
  hydrocracked with 60 vol% hydrotreated would work, after changes to piping, dosing and control (pp. 70 and 72).
  It is a **proposal from plant samples, not a record of plant blending**.
- Batch size, blend rate and a site that blends this pair commercially are OPEN.

## Components

| Component | Role | Use here |
| --- | --- | --- |
| Hydrotreated straight-run kerosene | Mildly hydroprocessed; its n-alkanes, and so its freezing point, survive treatment ([F], p. 69) | Reference, 60 vol% |
| Hydrocracked kerosene | Severely hydroprocessed; very low freezing point, but aromatics rise as the catalyst ages ([F], p. 69) | Reference, 40 vol% |
| Sweetened straight-run kerosene | Not hydroprocessed; sweetening converts mercaptans but leaves the sulfur in the fuel ([G], p. 43) | Variant, sulfur check only |
| Cracked and coker stocks | Appear as minor components in modelled US refineries ([H], pp. 67–68) | Excluded |
| Synthetic blendstock | Own approval annexes and feed chain ([A], notes 4 and 5) | **Excluded**, a separate feed route |

Measured values from [F], pp. 70–71. Set 1 and set 2 are two sampling campaigns.

| Property | Hydrotreated, set 1 / set 2 | Hydrocracked, set 1 / set 2 |
| --- | ---: | ---: |
| Density, kg/m³ | 817.9 / 813.1 | 820.5 / 812.0 |
| Freezing point, °C | −43.1 / −38.3 | −74.7 / −81.2 |
| Aromatics, vol% | 21.1 / 19.7 | 24.9 / 22.2 (read from Fig. 2) |
| Smoke point, mm | 21.2 (read from Fig. 3) / 22.7 | 18.7 / 21.0 (read from Fig. 3) |
| Sulfur, mg/kg | below 10 | below 10 |
| Mean boiling point, °C | – / 224 | – / 186 |
| Distillation range, °C | – / 176 to 287 | – / 160 to 220 |

- The text on p. 70 assigns the 18.7 mm and 24.9 vol% of pure hydrocracked kerosene to set 2, while
  Figures 2 to 4 plot that sample as set 1. The table follows the figures.
- Hydrocracked kerosene is not one material. A NASA refinery model used −46 °C and 7 % aromatics for it
  ([H], p. 67), far from the values above. The shares below hold only for the kerosenes of [F].

### Additives

| Additive | Dose | g per t of fuel, calculated |
| --- | --- | ---: |
| Antioxidant | Optional, at most 24.0 mg/L ([A], p. 3). The US military kerosene grade requires 17.2 to 24.0 mg/L with hydrogen-treated stocks ([I], 3.3.1) | 21.0 to 29.3 |
| Static dissipator | At most 3.0 mg/L at first dosing ([A], p. 3), set by the conductivity target | up to 3.7 |
| Metal deactivator | Optional, at most 2.0 mg/L at manufacture and not for routine use ([A], p. 3 and note 23) | 0 (ASSUMED) |
| Lubricity improver | Permitted ([A], note 20) | OPEN |

One tonne is 1,221.1 L at the blend density below. The blend is fully hydroprocessed with 40 vol%
severely hydroprocessed, so it falls under the lubricity test: at least 20 % severely and less than 5 %
non-hydroprocessed components ([A], note 20). Whether it passes without improver is OPEN.

## Boundary and functional unit

- **Functional unit:** 1 t of Jet A-1 released from the refinery product tank.
- **Start:** finished components in their tanks. Their production enters through the producing entry, once.
- **Inside:** component pumps, metering and header, additive dosing, product tank and its mixing,
  settling and water draw, laboratory release.
- **Outside:** distillation, hydrotreating, hydrocracking, synthetic blendstock, transport, airport
  filtration and combustion.
- **Mode:** in-line blending into a product tank, then a tank correction if needed. **ASSUMED**, by analogy with
  the petrol case of [brief 858](858-motor-gasoline-blending.md).
- **Off-spec batches:** hold, correct with hydrocracked kerosene if the freezing point fails, retest, or
  downgrade to diesel blending (**ASSUMED**). Frequency is OPEN.

## Blend balance per tonne

Shares are from [F]; choosing them for a reference plant is **ASSUMED**. Set 1 is the reference because it has the
higher aromatics and the lower smoke point. The blend density is the volume average, with no volume change on
mixing (ASSUMED): 0.6 × 817.9 + 0.4 × 820.5 = 818.94 kg/m³.

| Stream | vol% | kg per t product |
| --- | ---: | ---: |
| In: hydrotreated kerosene | 60.0 | 599.226 |
| In: hydrocracked kerosene | 40.0 | 400.754 |
| In: antioxidant, 17.2 mg/L (ASSUMED at the lower dose of [I]) | – | 0.021 |
| In: static dissipator, 3.0 mg/L (ASSUMED at the limit) | – | 0.004 |
| **Total in** | | **1,000.004** |
| Out: Jet A-1 | | 1,000.000 |
| Out: vapour to air, from the tank calculation below | | 0.004 |
| **Total out** | | **1,000.004** |

The residual is **0.000 kg by construction**, because the kerosene total is set from the outputs. It is not
evidence of plant performance. Line fill, water draw, samples, filter waste and measured losses are OPEN.

### Checks against the limits

| Property | Rule | Set 1 | Set 2 | Limit | Outcome |
| --- | --- | ---: | ---: | ---: | --- |
| Density, kg/m³ | linear by volume, ASSUMED | 818.9 | 812.7 | 775–840 | passes |
| Sulfur, mg/kg | linear by mass | below 10 | below 10 | 3,000 | passes |
| Aromatics, vol% | linear by volume, supported by set 1 in [F], p. 70 | 22.6 | 20.7 | 26.5 | passes |
| Freezing point, °C | index of [J], below | −50.8 | −46.7 | −47.0 | set 1 passes, set 2 misses by 0.3 |
| Smoke point, mm | reciprocal, linear by volume ([J], p. 55) | 20.1 | 22.0 | 25, or 18 with low naphthalenes | **conditional** |
| Naphthalenes, vol% | linear by volume ([J], p. 26) | OPEN | OPEN | 3.00 | **OPEN, decides the smoke point** |
| Distillation | measured on set 2 blends ([F], Table 2) | – | 30 and 50 vol% blends comply | 205 / 300 °C | passes for set 2 |
| Flash point, °C | index of [J], below | OPEN | OPEN | 38 | **OPEN**, no component data |

Viscosity, specific energy, thermal stability, mercaptans, acidity, gum and lubricity are OPEN for both
components. **The recipe is therefore not shown to be Jet A-1.**

**Freezing point.** With temperatures in °F, each component gets an index
I = exp[54 (FP − 125) / (1800 − T50)], where T50 is its mid-boiling temperature ([J], p. 55). The indices average
by volume. The blend T50 is the volume average here (ASSUMED), and the 224 and 186 °C measured on set 2
are used for set 1 as well (ASSUMED). The index was developed at Chevron and published by NASA.

| Hydrocracked share, vol% | Set 1: index / measured | Set 2: index / measured |
| ---: | ---: | ---: |
| 30 | −48.7 / about −47 °C | −44.3 / about −42 °C |
| 50 | −53.3 / about −52 °C | −49.5 / about −55 °C |
| 70 | −59.3 / about −59 °C | −56.6 / about −61 °C |
| Least share for −47 °C | 22 / 31 | 41 / 37 |

Measured blend values are read from [F], Fig. 1, to about 1 °C, and the last row is from its p. 70. The index
errs by up to about 6 °C, in both directions. Linear averaging is worse on the unsafe side: at 40 vol% it gives −55.7 and
−55.5 °C. The 40 vol% share thus rests on the measurements, and a design needs measured blends or a margin.

**Smoke point.** No component or blend reaches 25 mm. Every recipe from these two kerosenes needs the
18 mm option, and so a naphthalene measurement.

**Flash point.** The method is I = exp(−0.03 FP), in °C, averaged by volume ([J], p. 55). The blend then lies
between its components, so it passes if both do.

**Sulfur with a sweetened component.** Replace the hydrotreated kerosene by sweetened straight-run at the
500 mg/kg of `refinery-distillation-1` (ASSUMED unchanged by sweetening, same mass share):
0.599 × 500 + 0.401 × 10 = 304 mg/kg at most, about a tenth of the limit. Other properties of that variant are OPEN.

## Energy and vapour loss

**Electricity: 0.78 kWh/t, a screening value.** Energy per movement is V × Δp / η, with V = 1.2211 m³/t,
Δp = 5 bar and an overall efficiency of 0.65 (both ASSUMED): 1.2211 × 5×10⁵ / 0.65 / 3.6×10⁶ = 0.261 kWh/t.
Three movements are counted (ASSUMED): components to the header, one tank volume of recirculation for mixing, and
transfer out. With 3 or 8 bar the total is 0.47 or 1.25 kWh/t. Analysers, dosing pumps and lighting are OPEN.
Heating is taken as zero (ASSUMED).

**Vapour: 0.004 kg/t.** This is the working loss of one filling of a fixed-roof product tank after EPA's method ([K],
Equations 1-24 and 1-37), with all correction factors 1 (ASSUMED: at most 36 turnovers a year, normal vents).
For jet kerosene Table 7.1-2 gives a vapour molar mass of 130 and ln P(psia) = 12.390 − 8933 / T(°R).

- At 60 °F (15.6 °C): P = 0.0082 psia, vapour density 0.0031 kg/m³, times 1.2211 m³/t = 0.0038 kg/t.
- At 30 °C: 0.0081 kg/t.

Standing losses need the tank size, climate and turnover and are OPEN, as is the vapour composition. The filling of
component tanks belongs to their producers.

## Links to the library

[coverage.yaml](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml) has no jet fuel blending entry.

| Entry | Interface |
| --- | --- |
| [refinery-distillation-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/refinery-distillation-1) | 82 kg of kerosene per t of crude, 180 to 240 °C, 0.05 wt% sulfur; 81.8 t/h at 1,000 t/h of crude. It is untreated and has an inventory key |
| Kerosene hydrotreater | **Missing**, [brief 859](859-aviation-fuels.md) only |
| Kerosene sweetening | **Missing** |
| [hydrocracking-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrocracking-1) | 508 kg of kerosene per t of fresh feed, 127 to 288 °C; 101.6 t/h at 200 t/h. It deliberately has no inventory key, so another dataset cannot link to it yet |
| [hydrotreating-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrotreating-1) | Treats gas oil to diesel. No kerosene and no substitute |
| [e-fuels-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/e-fuels-1) | 3,060 kg/h of synthetic kerosene, before isomerisation, additives and certification. Outside the reference case |
| [Brief 858](858-motor-gasoline-blending.md) | Petrol blending, the same boundary logic and no shared component |

- **Scale match, calculated.** If hydrotreating lost none of the 81.8 t/h, it would support 81.8 / 0.5992 = 136.5 t/h of
  blend and take 54.7 t/h of hydrocracked kerosene, about half of what `hydrocracking-1` makes.
- **The library streams are not the kerosenes of [F].** The hydrocracker's kerosene is much wider (127 to 288 against
  160 to 220 °C), and its surrogate components contain no aromatics. The checks above cannot be repeated with library
  streams until these properties are modelled.

## Hazards

**Not assessed** for a design. What the sources show:

- Kerosine (CAS 8008-20-6) has the harmonised EU classification Aspiration Toxicity 1, H304 [L]. The
  entry lists no flammability class. Classification of the finished fuel is OPEN.
- US transport rules list aviation turbine fuel as UN1863, class 3 flammable liquid [M].
- Untreated fuel conducts electricity very poorly, and removing sulfur is likely to lower conductivity further,
  which raises the risk of static discharge during transfer ([G], p. 46). The blend here has both
  components deeply desulfurised.
- **OPEN:** ignition control for tank filling and mixing, bund and fire protection, exposure to vapour and
  to additive concentrates, treatment of tank water, and carry-over from other products in shared lines.

## Missing data

**Tier 1**

1. A component split from one refinery's certificates, or a published regional average.
2. Naphthalenes and flash point of both components.
3. A kerosene hydrotreating entry, and a linkable hydrocracked kerosene dataset.
4. Metered electricity for blending and tank farm, and tank losses with tank data.
5. The current limits, checked by someone with access to Defence Standard 91-091 and ASTM D1655.

**Tier 2**

1. Distillation, viscosity, freezing point and smoke point of each component over a catalyst cycle.
2. A freezing point rule tested on measured blends, with its error and the resulting safety margin.
3. Batch size, blend rate, tank turnover, mixing time, settling time and analyser uncertainty.
4. Thermal stability and lubricity of the finished blend, and the actual additive doses.
5. Rework and downgrade frequency.

## Source register

All sources were opened on 2026-12-29. Facts are cited, calculations are our own, and no text, table or figure is
reproduced.

| Source | Locator used | Reuse position |
| --- | --- | --- |
| **A** Joint Inspection Group, [Bulletin 133, AFQRJOS Issue 32](https://www.np.co.tt/wp-content/uploads/2021/05/Bulletin-133-AFQRJOS-Issue-32-Nov-2020.pdf), November 2020, copy hosted by NP Trinidad and Tobago | Table, pp. 2–3; notes 4, 5, 8, 20, 21, 22 and 23 | Free to read, no open licence found. Single limits as facts |
| **B** EASA, [Safety Information Bulletin 2026-04](https://ad.easa.europa.eu/blob/EASA_SIB_2026_04.pdf/SIB_2026-04_1), 8 May 2026 | References, p. 1; recommendations, p. 4 | All rights reserved by EASA, facts only |
| **C** US EIA, [U.S. Refinery Yield](https://www.eia.gov/dnav/pet/pet_pnp_pct_dc_nus_pct_a.htm), release of 30 November 2026, read as a web.archive.org copy | Row "Kerosene-Type Jet Fuel", 2020, 2024 and 2025 | US government statistics |
| **D** US EIA, [Net production of kerosene-type jet fuel](https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET&s=MKJRPUS2&f=A), release of 31 December 2025, read as a web.archive.org copy | Annual value for 2024 | US government statistics |
| **E** US EIA, [Jet fuel made up a record share of U.S. refinery output in 2024](https://www.eia.gov/todayinenergy/detail.php?id=64786), 24 March 2025, read as a web.archive.org copy | Chart note and second paragraph, definition of yield | US government article |
| **F** Kittel and Kadleček, [Synergy of blending hydrotreated and hydrocracked kerosene in the production of jet fuel](https://doi.org/10.35933/paliva.2022.02.01), Paliva 14 (2022) 2, 68–73 | pp. 69–72, Figures 1 to 5, Table 2 | CC BY 4.0. Values restated, some read from the figures |
| **G** QinetiQ for EASA, [Reduction of sulphur limits in aviation fuel standards](https://www.easa.europa.eu/sites/default/files/dfu/2009-SULPHUR-Reduction%20of%20sulphur%20limits%20in%20aviation%20fuel%20standards-Final%20Report.pdf), 2010, read as a web.archive.org copy | Section 5.2, p. 43; section 5.4.12, p. 46 | Copyright EASA, qualitative facts only |
| **H** Varga and others, Exxon Research and Engineering, [Jet fuel property changes and their effect on producibility and cost](https://ntrs.nasa.gov/citations/19850018701), NASA CR-174840, 1985 | pp. 67–68, component groups and discussion | NASA record: public use permitted. Facts only |
| **I** US Department of Defense, [MIL-DTL-83133H](https://everyspec.com/MIL-SPECS/MIL-SPECS-MIL-DTL/MIL-DTL-83133H_37894/), 25 October 2011, since superseded | Section 3.3.1, antioxidant dose | US government specification. For JP-8, used as an analogue |
| **J** Bowden and Erwin, Southwest Research Institute, [Investigation of sources, properties, and preparation of distillate test fuels](https://ntrs.nasa.gov/citations/19840005264), NASA CR-168227, 1983 | p. 26 (linear properties); Appendix A, p. 55 (freezing, flash and smoke point) | NASA record: public use permitted. Equations restated |
| **K** US EPA, [AP-42 Section 7.1, Liquid Storage Tanks](https://www.epa.gov/sites/default/files/2020-10/documents/ch07s01.pdf), October 2024 | Equation 1-24, p. 7.1-23; Equation 1-37, pp. 7.1-28 to 7.1-29; Table 7.1-2, p. 7.1-100 | US government document |
| **L** European Union, [Regulation (EC) No 1272/2008, consolidated 1 September 2025](http://publications.europa.eu/resource/celex/02008R1272-20250901) | Annex VI, Table 3, index number 649-404-00-4 | EU legal text, reuse under Decision 2011/833/EU |
| **M** US [49 CFR 172.101](https://www.ecfr.gov/current/title-49/section-172.101), text of 1 June 2026 | Table row "Fuel, aviation, turbine engine" | US government regulation |

Not consulted: ASTM D1655 and D7566 (paid), Defence Standard 91-091, the current AFQRJOS issue, and the Ullmann
chapter [Aviation Fuels](https://doi.org/10.1002/14356007.a03_201.pub3), which an issue comment describes. No values from
them are used. The limits of the first two are known here only through [A].
