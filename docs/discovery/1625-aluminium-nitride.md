# Aluminium nitride powder · defined brief for #1625

**Recommend substrate-grade powder by carbothermal nitriding of high-purity alumina, ending at the packed
powder.** Alumina and carbon black are mixed, nitrided in an electric furnace, freed of excess carbon in
air, deagglomerated and packed. The intended grade holds **at most 1.0 wt% oxygen**. Tape casting, binder
burn-out and sintering go to [#782](https://github.com/ChemE-as-Code/process-library/issues/782).

The working balance needs 1250 kg alumina, 600 kg carbon black and 5000 Nm³ nitrogen per t of powder, and
the furnace releases 1013 kg of carbon monoxide. The weakest numbers are **nitrogen flow and electricity**:
both rest on one small plant's annual totals.

This brief answers issue [#1625](https://github.com/ChemE-as-Code/process-library/issues/1625) under
trackers [#306](https://github.com/ChemE-as-Code/process-library/issues/306) and
[#174](https://github.com/ChemE-as-Code/process-library/issues/174). No process ID is reserved, no maturity
or review is claimed, and acceptance by a person is open. Numbers in brackets refer to the
[source register](#source-register).

## Boundary decision

**End at powder.** Three reasons:

- Powder is a traded product with its own specification. One of the two projects found covers powder only [1];
  the other also makes substrates [2].
- Substrate making shares its equipment with other technical ceramics, not with the powder furnaces, so it
  fits the scope of #782.
- The substrate step brings solvents, a binder and a plasticiser. Their emissions would hide the powder
  route's own carbon monoxide and electricity burden.

**Inside:** weighing, milling and mixing, drying, nitriding furnace, decarburising furnace, jet mill, dust
filters, packing, and burning of the furnace carbon monoxide.

**Outside:** production of alumina, carbon black and nitrogen, substrate manufacture, water-resistant
surface treatment, and thin layers grown from aluminium alkyls.

## Overlap and interfaces

`coverage.yaml` has no entry for aluminium nitride or technical ceramics. Search terms: "nitride",
"ceramic", "silicon carbide", "tape cast", "sinter". Neither `chemicals/` nor `lci/open/` has a record for
"aluminium nitride", "aluminum nitride" or CAS 24304-00-5.

| Entry | Relation |
| --- | --- |
| `alumina-1` | **Not a direct supplier.** Its smelter grade is 99.0 % Al2O3 with 0.40 % Na2O. The patent example uses 99.99 % [3]. High-purity alumina is a gap |
| `carbon-black-1` | Candidate supplier. Ash must be checked: [3] asks for at most 0.2 wt% |
| `asu-1` | Its nitrogen (10 ppm O2 or less) is clean enough: 5000 Nm³ carries at most 0.07 kg O2 per t of powder |
| [On-site nitrogen brief](1646-on-site-nitrogen-generation.md) | Better match in size. This case needs about 69 Nm³/h, against 100 Nm³/h there. Its 1000 ppm O2 grade would bring 7 kg O2 per t, so a purer grade is needed |
| `aluminium-1` | Feeds the direct route only, and supplies ingot. Atomising to powder is a gap |
| `silicon-carbide-1` | Also a carbothermal reaction that releases CO. Its Acheson furnace and energy figure do not transfer |
| [Silicon nitride brief](1471-silicon-nitride-powder.md) | Sister product, also handing ceramics to #782. It chose direct nitriding of silicon |
| #747, #1016 | Boron nitride and gallium. Separate products, no shared stream |

## Route comparison

| | Direct nitriding of aluminium | Self-propagating synthesis (SHS) | **Carbothermal nitriding** |
| --- | --- | --- | --- |
| Reaction | `2 Al + N2 -> 2 AlN` | Same | `Al2O3 + 3 C + N2 -> 2 AlN + 3 CO` |
| Heat at 25 °C, per mol AlN | -318 kJ | -318 kJ | +354 kJ |
| Example conditions | 1600 °C tube, about 5 s, then milling and 1 h at 930 °C [4] | Ignited at 1000–1600 °C under 0.9–6 atm N2 [5] | 1450–1500 °C for 12 h [6]; 1650 °C [2]; 1750 °C for 96 min [7] |
| Oxygen in powder | 1.0–1.1 wt% in substrate grades [8]; 0.76 wt% [4] | Below 1 wt% claimed; about 5 wt% with carbonate additives, which form oxynitride [5] | 1.0 wt% in a commercial grade [8]; at most 1.1 wt% [6] |
| Other impurity | Unreacted metal: 0.03–0.36 wt% [8] | Some residual metal in certain runs [5] | Residual carbon: 0.06 wt% [8] |
| Finishing | Milling, which can add oxygen | Crushing and milling | Burning off carbon, then light milling |
| Main difficulty | Exotherm: melting metal stops conversion | Exotherm and batch control | High temperature, long time, much nitrogen |
| Decision | **Variant** | Outside | **Reference** |

**Why carbothermal.** A 2024 review calls it the main route for high-grade powder and credits one
producer using it with more than 70 % of the high-end market [9]. It is also the only route here with open plant-level
consumption data [1, 2].

**The case is not one-sided.** A direct-nitriding producer reports lower cost, similar oxygen content and
180–200 W/(m K) in substrates from its own powder [8]. That is a producer's claim, but it makes the direct
route a real alternative. It should be the first variant once a source for its yield is found.

## Why oxygen defines the grade

Oxygen sits mainly on the particle surface. During sintering it can enter the nitride lattice, where it
scatters heat-carrying vibrations and lowers thermal conductivity. The review puts the usable range at
0.5–1.0 wt% [9]. Yttria helps by binding oxygen in a second phase: one producer measured about 100 W/(m K)
with 1 wt% yttria and 150–170 W/(m K) with 5 wt% [8].

| Property of the reference powder | Value | Status |
| --- | --- | --- |
| Oxygen | 1.0 wt%, used as the maximum | Typical carbothermal grade [8, Table 1] |
| Carbon | 0.06 wt% | Same grade [8, Table 1] |
| Aluminium nitride | 97.8 wt% | Calculated, all oxygen counted as Al2O3 |
| Metallic aluminium | Not detected | Same grade [8, Table 1] |
| Mean size and surface area | 1.3 µm and 3.5 m²/g | Same grade [8, Table 1] |

## Basis

| Item | Value | Status |
| --- | --- | --- |
| Functional unit | 1 t of dry packed powder of the grade above | Chosen |
| Capacity | 100 t/a, or 13.9 kg/h | **ASSUMED**, the design size of both plants [1, 2] |
| Operating hours | 7200 h/a | 300 days in three 8 h shifts [1] |
| Geography | Europe | **ASSUMED** |
| Alumina | Dry, taken as 100 % Al2O3 | **ASSUMED**; 99.99 % in [3] |
| Carbon black | 600 kg/t, taken as 100 % C | Plant total [1]; purity **ASSUMED** |
| Nitrogen | 5000 Nm³/t | Plant total [1]; 0 °C and 1 atm **ASSUMED** |
| Nitriding | 1600–1650 °C, near atmospheric pressure | **ASSUMED** from [2, 3]. Plant [1] states 1200–1500 °C |
| Decarburising | 650–700 °C in air | [2, 6] |
| Milling and handling fines | 10 kg/t, not recycled | **ASSUMED** |

## Reactions

1. Nitriding: `Al2O3 + 3 C + N2 -> 2 AlN + 3 CO`
2. Decarburising, a separate step in air: `C + O2 -> CO2`
3. Side reaction in that step: `4 AlN + 3 O2 -> 2 Al2O3 + 2 N2`
4. Vent burner: `2 CO + O2 -> 2 CO2`
5. Direct route, for comparison: `2 Al + N2 -> 2 AlN`

Per t of **pure AlN**, reaction 1 takes 1243.8 kg Al2O3, 439.5 kg C and 341.7 kg N2, and releases
1025.0 kg CO. Reaction 5 takes 658.3 kg Al and the same nitrogen.

## Mass balance per tonne of powder

**Arithmetic**

- Product: 10 kg O as Al2O3 = 10 × 101.961 / 47.997 = 21.2 kg. Carbon 0.6 kg. AlN by difference 978.2 kg
- AlN made, with 1 % fines: 978.16 × 1.01 / 40.989 = 24.103 kmol
- Alumina: (24.103 / 2 + 21.24 × 1.01 / 101.961) × 101.961 = 1250.2 kg
- Nitrogen bound: 24.103 / 2 × 28.014 = 337.6 kg, or 270 Nm³
- Carbon reacted: 24.103 × 1.5 × 12.011 = 434.2 kg
- Carbon burnt in air: 600 - 434.2 - 0.6 = 165.2 kg, taking 440.0 kg O2
- Carbon monoxide: 36.154 kmol × 28.010 = 1012.7 kg

| In | kg/t | Out | kg/t |
| --- | ---: | --- | ---: |
| Alumina | 1250.2 | Powder | 1000.0 |
| Carbon black | 600.0 | Fines | 10.0 |
| Nitrogen, 5000 Nm³ | 6249.2 | Carbon monoxide | 1012.7 |
| Oxygen used in decarburising | 440.0 | Unreacted nitrogen | 5911.6 |
| | | Carbon dioxide from decarburising | 605.1 |
| **Total** | **8539.4** | **Total** | **8539.4** |

**Residual: below 0.01 %.** This shows consistent arithmetic, not a validated yield. Excess air, mixing
water and burner air pass through and are left out. Burning the CO takes another 578 kg O2, and total direct
CO2 is then 2196 kg/t.

All product oxygen is booked as unconverted alumina. If it all came from reaction 3 instead, alumina would
stay the same and reacted carbon would rise by about 8 kg/t.

**Sensitivity**, one change at a time, in kg/t:

| Change | Alumina | Carbon burnt in air | Nitrogen bound | CO | Total direct CO2 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Base | 1250 | 165 | 338 | 1013 | 2196 |
| No fines | 1238 | 170 | 334 | 1003 | 2196 |
| Fines 50 kg/t | 1300 | 148 | 351 | 1053 | 2196 |
| Carbon black 480 kg/t | 1250 | 45 | 338 | 1013 | 1757 |

**The direct route, for a carbon-free comparison grade.** Reaction 5 has no carbon source, so this case keeps
the 1.0 wt% oxygen and the 10 kg/t of fines but sets carbon to zero. The 0.6 kg/t of carbon in the reference
powder becomes AlN:

- Product: 21.2 kg Al2O3 and, by difference, 978.8 kg AlN
- AlN made, with 1 % fines: 978.76 × 1.01 / 40.989 = 24.117 kmol
- Aluminium: 24.117 × 26.982 = 650.7 kg for AlN, plus 11.4 kg for the oxide = 662.1 kg
- Nitrogen bound: 24.117 / 2 × 28.014 = 337.8 kg
- Oxygen picked up as surface oxide: 10 × 1.01 = 10.1 kg

| In | kg/t | Out | kg/t |
| --- | ---: | --- | ---: |
| Aluminium | 662.1 | Powder, carbon-free | 1000.0 |
| Nitrogen bound | 337.8 | Fines | 10.0 |
| Oxygen | 10.1 | | |
| **Total** | **1010.0** | **Total** | **1010.0** |

All aluminium is taken as converted (**ASSUMED**), although real grades hold some free metal [8]. The route
releases no process CO or CO2. The two grades differ by 0.06 wt% carbon, which changes the aluminium and
nitrogen needs by less than 0.1 %.

### Checks against the plants

- **Alumina agrees.** Plant [1] reports 62.5 t for 50 t of powder, or 1250 kg/t. The match with the base
  case is partly luck, because the fines are assumed and the plant figures are round.
- **Plant [2] does not quite close.** It lists 120 t of alumina for 100 t of powder, but that alumina can
  give at most 96.5 t of AlN. Read it as rounded design data.
- **Carbon agrees.** Both plants use 600 kg/t, about 36 % above what reaction 1 needs. Patent [7] suggests
  only 1–10 % excess, so carbon black use could fall.
- **Reacted nitrogen agrees.** Plant [2] calculates 336 kg/t.

## The two weakest numbers

### Nitrogen flow

Only 5 % of the nitrogen fed is bound. The rest carries CO away from the bed and keeps air out, so its flow
is set by the furnace, not by stoichiometry.

| Source | Nitrogen fed | Multiple of nitrogen bound |
| --- | ---: | ---: |
| Plant [1], annual total | 5000 Nm³/t powder | 18.5 |
| Moving bed [6], 12 kg/h for about 2.07 kg/h AlN | 5.8 kg/kg AlN | 17 |
| Plant [2], if its 500 Nm³/h ran for all 6840 h/a | 34 200 Nm³/t powder | 127 |

The moving-bed AlN rate is ours, from the alumina fed. The patent states 2.7 kg/h, which its own alumina
feed cannot supply. The 500 Nm³/h in [2] may be a supply capacity rather than a consumption. Recycling
nitrogen would need CO removal; no source for that was found.

### Electricity

Plant [1] reports 1.5 GWh for 50 t, or **30 MWh/t**. The line's scope is not stated, and its nitrogen comes
from an existing air separation unit that may be metered elsewhere. Compare our screening estimates:

| Duty | GJ/t | MWh/t |
| --- | ---: | ---: |
| Reaction 1 at 25 °C | +8.5 | 2.4 |
| Heating 5000 Nm³ N2 from 25 to 1500 °C, mean 1.2 kJ/(kg K) **ASSUMED** | 11.1 | 3.1 |
| Heat available from burning the CO | -10.2 | -2.8 |
| Heat available from decarburising | -5.4 | -1.5 |
| Direct route, reaction 5 | -7.7 | -2.1 |

The reaction takes only about 8 % of the reported electricity. The remainder would be nitrogen heating, wall
losses, batch heating and cooling, drying and milling, but **no source gives the split**. Milling energy is
unknown. Plant [2] prints its electricity in an impossible unit, so it is not used.

Enthalpies use formation values of -317.98 (AlN) [10], -1675.69 (Al2O3) [11], -110.53 (CO) [12] and
-393.51 kJ/mol (CO2) [13]: `2 × (-317.98) + 3 × (-110.53) + 1675.69 = +708.1 kJ` per mol N2. Reaction at
furnace temperature needs the heat capacities as well and is left for the model.

## Process blocks

1. **Milling and mixing.** Alumina and carbon black in a ball mill. Plant [1] then mixes with water and
   spray dries; plant [2] uses ethanol and presses pellets, which adds solvent recovery. Use water.
2. **Nitriding furnace.** Electrically heated, graphite-lined, under flowing nitrogen, cooled in nitrogen.
   **Bed depth matters:** in one pusher furnace, trays 1.3 cm deep gave mostly below 1.5 wt% oxygen, while
   deeper trays gave 2.8–14.4 wt% [7].
3. **CO burner.** Plant [1] burns CO with a hot wire at the stack. Plant [2] vents it without counting it as
   a pollutant. The reference burns it.
4. **Decarburising furnace.** Air at 650 °C for 8 h left less than 0.07 wt% carbon [6]. Too cool leaves
   carbon; too hot or too long oxidises the nitride [9].
5. **Jet mill, filters and packing**, kept dry. Fines go back only if their oxygen content allows it.

New operations for the library: a nitriding furnace with CO release, a decarburising furnace, and a
metal-powder nitriding furnace with exotherm control for the variant.

**Model start.** Separate solids (AlN, Al2O3, C) and ideal gases (N2, CO, CO2, O2), with fixed extents. No
liquid phase and no vapour-liquid equilibrium are needed. There is no catalyst in the reference. Kinetics by
bed depth and CO partial pressure are open.

## Handover to #782

These figures come from the planned substrate line of plant [2], which uses 48 t/a of its own powder. Per t
of **powder used**, by our division:

| Stream | kg/t powder | Note |
| --- | ---: | --- |
| Yttria (additive oxide) | 44 | Sintering aid |
| Solvents charged: ethanol, isopropanol, acetone, butanone | 563 | Of which 333 is fresh make-up |
| Polyvinyl butyral (binder) | 104 | |
| Dibutyl phthalate (plasticiser) | 42 | A phthalate; check restrictions before choosing it |
| Solvent vapour from slurry deaeration | 338 | Condensed and reused |
| Solvent vapour from tape casting | 158 | To activated carbon |
| Organics from binder burn-out | 194 | To a thermal oxidiser |
| Finished substrates | 646 | Plus 125 as unfired sheet for sale |

Burn-out runs at 500–700 °C in air and sintering at 1750–1850 °C in nitrogen [2]. Pressure sintering without
additives is the alternative for #782 to compare. **Spent casting solvent belongs to that brief**; the
powder boundary here has none.

## Wastes and hazards

- **Carbon monoxide.** Toxic and flammable. It averages about 15 vol% of the furnace exhaust (our figure),
  and a batch furnace will peak higher. Needs gas detection, a proven burner and purging before air enters.
- **Nitrogen** displaces oxygen. Ventilate and monitor furnace rooms and pits.
- **Hydrolysis.** `AlN + 3 H2O -> Al(OH)3 + NH3`. Complete reaction gives 0.42 kg ammonia per kg AlN.
  Untreated powder reacted within 3 h in water at 40 °C [8], so keep finished powder dry and do not use wet
  scrubbers on its dust. Mixing in water is safe only before nitriding.
- **Dust.** Carbon black is combustible. In the direct route, fine aluminium powder is an explosion hazard
  and gives hydrogen with water.
- **Solid waste.** Milling fines, worn graphite and furnace lining. Only the fines are estimated here.
- **Materials.** Graphite hot zone; its wear is unknown. Mill linings must not add metal: [6] coats the jet
  mill with elastomer.

## Open questions

1. Measured nitrogen use and exhaust composition over a furnace cycle.
2. Electricity split between furnaces, drying, milling and nitrogen supply.
3. Whether excess carbon can fall from 36 % to about 10 % without raising oxygen.
4. A supplier process for high-purity alumina.
5. Product yield, reject rate and fate of fines.
6. Yield and energy data for direct nitriding, to compare the routes fairly.
7. Capacity, site and exact grade, for the owner to decide.

## Next deliverable

A **block flow diagram with a stream register** for 1 t of powder at 1.0 wt% oxygen, with nitrogen as a
range of 4000–6000 Nm³/t (**ASSUMED**) and electricity as one unsplit plant figure. Compare it with [1] and
[2]. Move to a balanced PFD only when questions 1 and 2 have a sourced or owner-given basis.

## Source register

Read on 2026-12-28. Facts are restated in our own words; no text, table or figure is copied. Public access
does not grant reuse rights, so treat every source as facts and citation only. Patent status was not checked.

| No. | Source | Read, and limits |
| ---: | --- | --- |
| 1 | [Environmental acceptance report, Ya'an Baitu (雅安百图), 100 t/a aluminium nitride powder project, phase 1, March 2023 (in Chinese)](http://www.28601594.s21i.faiusr.com/61/abuiaba9gaag8otvoayo8ktikam.pdf) | Tables 2-2 and 2-3 and section 2.2.7 (PDF pp. 15–17). Round annual figures for a 50 t/a line, not metered per batch |
| 2 | [Environmental impact report, Zhuzhou Aisenda (株洲艾森达), aluminium nitride electronic ceramics project, October 2021 (in Chinese)](https://qxb-img-osscache.qixin.com/qianlima/%E6%A0%AA%E6%B4%B2%E8%89%BE%E6%A3%AE%E8%BE%BE%E6%96%B0%E6%9D%90%E6%96%99%E7%A7%91%E6%8A%80%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8%E6%B0%AE%E5%8C%96%E9%93%9D%E7%94%B5%E5%AD%90%E9%99%B6%E7%93%B7%E6%9D%90%E6%96%99%E7%9A%84%E7%A0%94%E5%8F%91%E5%8F%8A%E4%BA%A7%E4%B8%9A%E5%8C%96%E9%A1%B9%E7%9B%AE%E7%8E%AF%E5%A2%83%E5%BD%B1%E5%93%8D%E6%8A%A5%E5%91%8A%E8%A1%A8%E5%8F%97%E7%90%86%E5%85%AC%E7%A4%BA-%E9%99%84%E4%BB%B6_252765174_158865785.pdf) | Tables 2-4 and 2-6 and the process description (PDF pp. 19–35), third-party copy. Design values, not measurements |
| 3 | [US 4,618,592 A](https://patents.google.com/patent/US4618592A/en), fine aluminium nitride powder | Description in part and example 1 (1600 °C, 6 h). Laboratory scale |
| 4 | [US 5,126,121 A](https://patents.google.com/patent/US5126121A/en), controlled combustion nitridation | Description in part and example 1. Pilot-type tube furnace |
| 5 | [US 6,423,287 B1](https://patents.google.com/patent/US6423287B1/en), combustion synthesis at low pressure | Description in part. Inventors' claims, small scale |
| 6 | [US 5,674,465 A](https://patents.google.com/patent/US5674465A/en), continuous carbonitriding in a moving bed | Description and example. Pilot scale; see the rate correction above |
| 7 | [US 4,983,553 A](https://patents.google.com/patent/US4983553A/en), continuous carbothermal reactor | Description in part, examples 1 and 2 and Table 1. Kilogram trays |
| 8 | [Hashizume et al., Properties of aluminum nitride powders by direct nitridation, Trans. Mat. Res. Soc. Jpn., vol. 3](https://www.mrs-j.org/pub/tmrsj/vol03/vol03_59.pdf) | Pp. 59–64 and Table 1. Written by a direct-nitriding producer; 1990s grades |
| 9 | [Qin et al. (2024), review of high-grade powder and carbothermal nitriding (in Chinese)](https://doi.org/10.19591/j.cnki.cn11-1974/tf.2022070006) | Sections 1, 2 (opening), 2.6 and 3. Some authors work for a powder producer |
| 10–13 | NIST Chemistry WebBook: [AlN](https://webbook.nist.gov/cgi/cbook.cgi?ID=C24304005&Mask=2), [Al2O3](https://webbook.nist.gov/cgi/cbook.cgi?ID=C1344281&Mask=2), [CO](https://webbook.nist.gov/cgi/cbook.cgi?ID=C630080&Mask=1), [CO2](https://webbook.nist.gov/cgi/cbook.cgi?ID=C124389&Mask=1) | Formation enthalpies at 25 °C: Chase (1998), and the CODATA value for CO2 |
| Index | [Nitrides, Ullmann's Encyclopedia](https://doi.org/10.1002/14356007.a17_341), original edition, section 3.2 | Known through issue #1625 only; not read for this brief, no number taken. Licensed |

Library files read: `process.yaml` or `DESIGN.md` of the entries named above, in part. Molar masses are our
sums of the abridged standard atomic weights of [CIAAW](https://ciaaw.org/abridged-atomic-weights.htm):
Al 26.982, N 14.007, O 15.999, C 12.011.
