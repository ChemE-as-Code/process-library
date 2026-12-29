# Aluminium alloys: cast-alloy ingot from scrap

**Unreviewed discovery brief for [#841](https://github.com/ChemE-as-Code/process-library/issues/841) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Priority P3. No process ID is reserved. Calculation maturity and review: **not assessed**.

**Recommendation: model the remelting of mixed scrap and dross in a rotary furnace under salt, with alloying and casting to AlSi9Cu3 ingot.** The reference data come from one European recycler's 2021 operation, published under CC BY [1]. Gas-atomised alloy powder is a real product, but no open source gives its gas and power use at plant scale.

Numbers in brackets point to the [source register](#source-register). **ASSUMED** marks our own choices and unconfirmed readings of a source, *calculated* marks results worked out here, and **OPEN** marks missing data. The mass balance is per kg of ingot; energy, emissions and the recovery option are per tonne.

**Main results:**

- **Feed: 1.431 kg of scrap and dross per kg of ingot** (*calculated* from a 69.9% yield [1, Table A-1]).
- **Energy: about 3.8 GJ/t in total** (*calculated*). **The split is ASSUMED: 3.5 GJ/t of natural gas and 0.3 GJ/t of electricity.** It rests on our unconfirmed reading that the source swapped the two figures ([see Energy](#energy)). The total is the same either way.
- **Salt slag: 0.760 kg per kg of ingot**, a hazardous residue almost as large as the product.
- **The published balance does not close.** Outputs exceed inputs by 0.151 kg per kg of ingot, or 9% of the input. This is left open, not adjusted.
- **Alloying additions are OPEN.** The source assumes that the scrap already has the product's composition.

## Routes and demonstrated scale

| Route | Demonstrated scale | Data for a balance | Decision |
| --- | --- | --- | --- |
| **Rotary-furnace remelting to cast-alloy ingot** | Industrial. Norton Aluminium (UK) is permitted with over 20,000 t/a of installed product capacity, using rotary and induction furnaces [2, p. 3] | Plant inventory [1], weighed furnace runs [3], EU ranges [4] | **Selected** |
| Hearth-furnace remelting of cleaner scrap, without salt | Industrial. Furnaces hold up to 180 t [4, Table 4.28, p. 418] | EU energy range only: 2.4–4.4 GJ/t [4, Table 4.28] | Later variant, for wrought alloys |
| Gas-atomised alloy powder, such as AlSi10Mg | Industrial, tonnage **OPEN**. ECKART's Wackersdorf plant has one air, two nitrogen and one small custom atomiser [5, p. 3], and alloy powders are made mainly there [5, p. 4] | See below | Not selected |

**The market supports the choice of grade.** US independent smelters made 247,000 t of alloy 380 and its variations in 2021, out of 1.18 Mt of secondary alloys [6, Table 5, p. 5.13]. Treating the 380 family as the US counterpart of AlSi9Cu3 is **ASSUMED**. US shipments of powder, flake and paste together were 60,000 t [6, Table 7, p. 5.14].

**What is known about the powder route:**

- **Yield:** about 30% by volume of atomised AlSi10Mg falls below 53 µm. This is a manufacturer's figure quoted in a review [7, Section 2.2 and Table 3].
- **Energy:** 8.1 MJ/kg, modelled and not measured [7, Table 3].
- **Metal flow:** 0.36–1.81 kg/min in more than fifty runs with a helium–nitrogen mixture. Over 95% of the powder was finer than 30 µm [8, col. 11 l. 24–27; col. 11 l. 65 to col. 12 l. 10]. These are small runs of a special alloy.
- **Gas per kg of powder: OPEN.** So are gas recycling and compression power. The powder route cannot be balanced without them.

## Product and boundary

| Item | Reference case | Basis |
| --- | --- | --- |
| Functional unit | 1 kg of AlSi9Cu3 cast-alloy ingot at the plant gate | Alloy named as a product of the plant [1, Table A-1] |
| Composition | About 9% Si and 3% Cu, from the name | Limits for each element are **OPEN**: they are set by the product standard, which was not read |
| Feed | One third each of dross, incineration bottom ash and shavings | [1, Section 2.2] |
| Metal yield of the feed | 64.7% dross, 74.6% bottom ash, 70.3% shavings | [1, Section 2.2] |
| Capacity | 20,000 t/a of ingot | **ASSUMED**, at the size of plant [2] |
| Operation | 6,000 h/a | **ASSUMED** |
| Furnace type | Tilting rotary, natural gas with added oxygen | **ASSUMED**. The source says only "rotary"; its salt use fits a tilting furnace ([see checks](#checks)) |

**Inside:** feed blending, melting under salt, tapping, alloying and holding, skimming, casting, and off-gas cleaning with lime and a filter.

**Outside:** scrap collection and sorting, making of alloying metals, salt and oxygen, and any rolling, extrusion or part casting.

**Salt-slag recovery is a second block.** The recycler sends its slag to a treatment plant and gets salt and metal back [1, Section 2.1]. The first version should stop at slag leaving the gate, then add this block.

**No overlap with primary metal.** [`aluminium-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/aluminium-1) starts from alumina and ends at unalloyed ingot. It excludes scrap remelting. The present case starts from scrap and dross, and could take the dross that `aluminium-1` cuts off.

## Process chain

| Step | What happens | Conditions |
| --- | --- | --- |
| 1. Blend | Feed lots are mixed to meet the alloy and the expected yield | Chemical analysis of each lot **OPEN** |
| 2. Melt | Feed and salt are charged to a rotating, gas-fired furnace. Salt separates oxides and shields the metal | About 1,325 °F (718 °C) at pouring in a patent example [3, col. 13 l. 22–24] |
| 3. Tap | Metal is poured first, then the salt slag | Cycle of 2.5–3.5 h for scrap [3, Table 2] |
| 4. Alloy and hold | Silicon, copper and other metals are added, and magnesium is lowered if needed | Additions **OPEN** |
| 5. Treat and skim | Gas treatment removes hydrogen, and dross is skimmed and returned to step 2 | 15–30 kg of dross per tonne [4, p. 415] |
| 6. Cast | Metal is cast in moulds as small ingots | 0.15–0.3 m³/t of cooling water discharged [4, p. 414] |
| 7. Clean gas | Lime takes up HCl and HF, and a filter takes the dust | Lime 1.0 kg/t [1, Table A-1] |

**Furnace count.** The assumed capacity needs 4.8 t/h of feed (*calculated*). Tilting furnaces melt up to 7 t/h and hold up to 30 t [4, Table 4.28], so one large furnace could be enough. The 9 t furnace in the patent averaged 2.8 t/h over its scrap runs (*calculated* from [3, Table 2]), so two would be needed.

## Mass balance per kg of ingot

**Basis: 1 kg of AlSi9Cu3 ingot at the plant gate.** All values are *calculated* by dividing the plant inventory by its ingot output, 698.66 kg per tonne of feed [1, Table A-1], unless another source is given.

| In | kg/kg ingot | Out | kg/kg ingot |
| --- | ---: | --- | ---: |
| Scrap and dross | 1.4313 | AlSi9Cu3 ingot | 1.0000 |
| Sodium chloride | 0.1403 | Salt slag, including its metal | 0.7600 |
| Potassium chloride | 0.0601 | Filter dust | 0.0280 |
| Calcium fluoride | 0.0040 | | |
| Lime | 0.0010 | | |
| Alloying additions | **OPEN** | | |
| **Sum of known flows** | **1.6367** | **Sum of known flows** | **1.7880** |

**Open residual: −0.1513 kg per kg of ingot (inputs minus outputs), or 9.2% of the input.** Fuel, oxygen, water and stack gas are left out of both sums. Alloying additions are missing from the inputs because the source omits them.

**Flows inside these totals, not to be added again:**

| Flow | kg/kg ingot | Basis |
| --- | ---: | --- |
| Each of dross, bottom ash and shavings in the feed | 0.477 | *Calculated*, one third of the feed each [1, Section 2.2] |
| Metal lost to the slag | At least 0.034 | *Calculated* from the metal recovered from the slag ([see Melt loss](#melt-loss)) |
| Metal lost by oxidation | **OPEN** | Would leave as oxide in the slag and dust |
| Skimmed dross returned to the furnace | 0.015–0.030 | EU range [4, p. 415]; the source gives no value for this plant |

Likely contributors, none of them measured:

- **Oxidation.** Burnt aluminium takes up oxygen and leaves as oxide in the slag.
- **Feed analysis.** The source counts 300 kg of non-metals entering and 350 kg leaving per tonne of feed, and says metal losses are probably underestimated [1, Section 2.1].
- **Mixed averages.** Slag and dust are annual plant averages, while the feed mix is a representative example [1, Section 2.2].

### Melt loss

**The metal balance gives a loss of at least 3.3%**, not the near-zero loss implied by the inventory. Slag treatment recovers about 24 kg of metal per tonne of feed [1, Section 2.2], and this metal had left the furnace in the slag:

24 / (698.66 + 24) = 3.3% of the metal charged (*calculated*, before any oxidation).

| Check | Loss | Source |
| --- | ---: | --- |
| Metal in slag at 4%, 6% and 10% of slag mass | 3.0%, 4.4% and 7.1% | *Calculated*; slag assay from [4, Table 4.3, p. 390] |
| Typical gross melt loss, all furnaces | 1–8% | [9, p. 73] |
| Gas-fired reverberatory furnaces | 5–8% | [9, p. 72] |

A process model should carry slag metal and oxidation as two separate losses. The oxidation loss is **OPEN**.

### Alloying additions

- **Reference plant: OPEN.** The source assumes that feed and product share one composition [1, Section 2.1].
- **US average for scale:** 0.020 kg of silicon and 0.137 kg of primary aluminium per kg of secondary alloy (*calculated* from [6, Table 5]). This covers all alloys, including wrought billet, so it is not a design value.
- **Sensitivity:** if the melt held 6% silicon (**ASSUMED**), reaching 9% would take 0.032 kg of silicon per kg of ingot: (0.09 − 0.06) / (1 − 0.06). Copper and dilution metal follow the same way once a feed analysis exists.

### Checks

| Quantity | Reference case | Independent evidence | Result |
| --- | ---: | --- | --- |
| Metal yield | 69.9% | 70.1–80.3% in five of six weighed scrap runs, 68.3% in the other; 47.6% and 39.2% for dross (*calculated* from [3, Table 2]) | Fits a mix of scrap and dross |
| Metal yield | 69.9% | 30–85% for rotary furnaces at Norton [2, p. 23] | Inside |
| Feed per kg of metal | 1.43 kg | 1.31 kg for US secondary smelters in 2021 (*calculated* from [6, Table 3, p. 5.11]) | Higher, as expected from a dross-rich feed |
| Salt per kg of non-metals | 0.48 | Below 0.5 for tilting and up to 1.1 for static furnaces [4, p. 389] | Points to a tilting furnace |
| Salt per kg of metal | 0.204 kg | 0.174 kg in the scrap runs (*calculated* from [3, Table 2]) | Similar |
| Salt slag per kg of metal | 0.760 kg | Up to 0.500 kg [4, Table 4.25, p. 414]; 0.450 kg in the scrap runs (*calculated* from [3, Table 2]) | **Above both** |
| Filter dust per kg of metal | 0.028 kg | Up to 0.035 kg [4, Table 4.25] | Inside |

**The patent runs do not close either.** Over the six scrap runs, 3.5% of the charge is missing from the metal and slag. Single runs range from a 12% loss to a 0.4% gain (*calculated* from [3, Table 2]). They support yields, not a precise balance.

## Energy

| Carrier | Per tonne of ingot | GJ/t |
| --- | ---: | ---: |
| Natural gas, **ASSUMED** | 960 kWh | 3.46 |
| Electricity, **ASSUMED** | 91 kWh | 0.33 |
| **Sum**, the same with or without the swap | **1,051 kWh** | **3.79** |
| Diesel for vehicles | 1.5 kg | Not added |
| Oxygen | 120 kg | Its production is outside |

All values are *calculated* from [1, Table A-1]. **Which figure is gas and which is electricity is ASSUMED**, as explained below. As printed, the source would give 91 kWh of gas and 960 kWh of electricity. Whether the plant's gas figure uses the lower or higher heating value is **OPEN**. So is whether holding and casting are included.

**The correction (ASSUMED): gas and electricity are read as swapped.** Table A-1, for slag sent to landfill, prints 670.72 kWh of electricity and 63.88 kWh of gas per tonne of feed. Table A-2, for the same furnace plus slag treatment, prints 116 kWh of electricity and 917 kWh of gas. Two points support the swap:

- **Carbon dioxide.** Burning methane gives 0.197 kg of CO₂ per kWh (*calculated* from heats of formation [10], lower heating value). The gas figure as printed would give 13 kg, but the plant emits 170 kg per tonne of feed. After the **ASSUMED** swap, gas gives 132 kg. The other 37 kg could come from coatings, oil and diesel.
- **Same furnace.** Adding slag treatment cannot plausibly raise gas use fourteenfold while cutting electricity by five sixths.

**The swap is our reading, not a published erratum.** Every value that depends on it is marked **ASSUMED**. It should be confirmed with the authors.

**Comparison with other sources:**

- **EU ranges:** 2–4.7 GJ/t for fixed rotary furnaces and 2–2.5 GJ/t for tilting ones, including auxiliary energy [4, Table 4.28]. The reference total of 3.79 GJ/t is above the tilting range, with or without the swap. Its low-grade feed and high salt use are possible reasons.
- **Minimum heat:** 340 kWh/t to bring aluminium from 25 °C to 775 °C [9, Table K.1, p. 129]. The furnace gas is used at about 35% on this basis (*calculated* from the **ASSUMED** 960 kWh/t of gas), which ignores the heat taken by salt and oxides.
- **Patent runs, not used for energy:** the scrap runs burnt 40 m³ of gas per tonne of metal [3, Table 2]. That is about 400 kWh at an **ASSUMED** 36 MJ/m³, almost the same as the 399 kWh/t minimum for metal and salt together (*calculated*: 340 kWh plus 10% per 100 kg of salt, the EU document's rule [4, p. 417]). Real furnaces also lose heat, so burning coatings or metal probably supplied part of the heat.

**Oxygen check.** The 120 kg/t supplied is about 44% of what the gas needs for complete combustion (*calculated* for methane, from the **ASSUMED** 960 kWh/t of gas). The burners therefore also use air.

## Salt-slag recovery option

The second inventory adds slag treatment and returns its salt and metal [1, Table A-2]. Yield rises to 72.3%, so feed falls to 1,384 kg per tonne of ingot. All values are *calculated* per tonne of ingot.

| Flow | Without recovery | With recovery |
| --- | ---: | ---: |
| Fresh NaCl and KCl, kg | 200 | 21 |
| Natural gas, kWh | 960 (**ASSUMED**) | 1,269 |
| Electricity, kWh | 91 (**ASSUMED**) | 161 |
| Direct CO₂, kg | 243 | 322 |
| Process water, m³ | 0.72 | 1.48 |
| Sulfuric acid, kg | 0 | 14 |
| Non-metallic product, kg | 0 | 484 |
| Ammonium sulfate, kg | 0 | 46 |
| Slag leaving the site, kg | 760 | 0 |

**The gas and electricity without recovery are ASSUMED:** they use the unconfirmed swap in Table A-1 ([see Energy](#energy)). The values with recovery are as printed in Table A-2. The rise in each carrier is therefore **ASSUMED** too.

The fresh salt figure rests on the source's assumption that 90% of the salt is returned [1, Section 2.2].

**The added energy is about 2,023 MJ per tonne of slag, inside the EU range** of 1,900–3,845 MJ/t for full recovery [4, p. 422]. It is *calculated* from Tables A-1 and A-2 [1], both per tonne of fresh feed. The split between gas and electricity uses the **ASSUMED** swap; the sum does not depend on it:

- **Gas (ASSUMED):** 917 − 670.72 = 246.28 kWh.
- **Electricity (ASSUMED):** 116 − 63.88 = 52.12 kWh.
- **Sum:** 298.40 kWh, or 1,074 MJ, for 530.99 kg of slag. Dividing gives 2,023 MJ/t.

This difference covers the whole recovery option. It includes remelting the 36 kg of metal concentrate returned to the furnace [1, Section 2.2], so slag treatment alone uses somewhat less.

## Emissions and hazards

**Reported stack emissions per tonne of ingot** (*calculated* from [1, Table A-1]): 243 kg of CO₂, 0.30 kg of SO₂, up to 0.14 kg of NOₓ, up to 22 g of particulates, up to 27 g of HCl, and 6 g of HF. The source marks the "up to" values as upper limits.

**US limits** for this furnace class at major sources are 0.20 kg of particulates and 0.20 kg of HCl per tonne of feed. HCl may instead be cut by 90% where a control device is fitted. Dioxins and furans are limited to 15 µg TEQ per tonne of feed [11, § 63.1505(i)]. The plant's dioxin emission is **OPEN**.

**Hazards that shape the design. No risk assessment was made.**

- **Wet slag and dross give off gas.** Wet slag treatment releases mainly hydrogen and methane, with minor ammonia, phosphine and hydrogen sulfide [4, p. 421]. Slag needs covered storage on concrete [4, p. 420]. Remelting by-products ship as UN 3170, class 4.3, and wet or hot dross is forbidden for transport [12].
- **Water and molten metal.** Damp charge and wet moulds can cause a steam explosion. Feed drying and pit drainage belong in the design (general practice, no source value).
- **Aluminium powder.** This applies to the powder variant only. Uncoated powder is UN 1396, class 4.3, and coated powder is UN 1309, class 4.1 [12].

## Library interfaces

| Entry | Relation |
| --- | --- |
| `aluminium-1` | Primary ingot for dilution. Its dross is a possible feed |
| Shared `aluminium-recycling` decision in `lci/mappings.yaml` | Scrap and dross are cut off at the point of recycling. The new entry must follow it, or change it deliberately |
| Metals recycling [#1357](https://github.com/ChemE-as-Code/process-library/issues/1357) | Should own scrap collection, sorting and beverage-can recycling |
| Aluminium fluoride and cryolite [#1105](https://github.com/ChemE-as-Code/process-library/issues/1105) | Fluoride fluxes, if used in place of calcium fluoride |
| `silicon-metal-1`, `asu-1` | Alloying silicon and furnace oxygen |
| [Iron and steel powder, #1672](1672-iron-and-steel-powder.md) | Pattern for a later atomised-powder variant |

## Open points

1. Confirmation from the authors of [1] that gas and electricity are swapped in Table A-1. Until then the split stays **ASSUMED**.
2. Analysis of each feed for silicon, copper, iron, magnesium and moisture, and the alloying additions that follow.
3. The cause of the 0.151 kg/kg residual, with measured slag mass, slag metal and oxidation loss for one campaign.
4. Energy for holding and casting, separate from melting, and the heating-value basis of the gas.
5. Element limits of the product grade, from the standard.
6. Dioxin emission of the reference plant.
7. Gas use, gas recycling and compression power of a commercial aluminium atomiser. This decides whether the powder variant can be modelled.

**Next deliverable:** a block flow diagram and stream table for 20,000 t/a of AlSi9Cu3 ingot, with slag metal and oxidation as separate losses. Points 1 and 2 should come first.

## Source register

All sources were accessed on 2026-12-29. Facts are restated in our own form; no table or figure is copied.

1. A. Vallejo Olivares, E. Pastor-Vallés, J. B. Pettersen, G. Tranell, *LCA of recycling aluminium incineration bottom ash, dross and shavings in a rotary furnace and environmental benefits of salt-slag valorisation*, Waste Management 182 (2024) 11–20, [doi:10.1016/j.wasman.2024.04.023](https://doi.org/10.1016/j.wasman.2024.04.023). CC BY 4.0. Article read in the [Zenodo copy](https://zenodo.org/records/13985165); Tables A-1 and A-2 are in the publisher's supplementary file. The data are from Befesa Aluminium. **Only the plant flows are used, not the ecoinvent-based impact results.**
2. Cannock Chase District Council, [environmental permit EPR 01/20/01/20, Norton Aluminium Limited](https://cannockchasedc.gov.uk/custom/EHPP/Files/PERMIT_NortonAlu_2020.pdf), 2020. PDF p. 3 (process and capacity) and p. 23 (yields). Public register document; no open licence was found, so single facts only.
3. [US 6,572,675 B2](https://patents.google.com/patent/US6572675B2/en), *Method of operation of tilting rotary furnace system for recovery of non-ferrous metals from scrap or dross*, 2003. Column 13 and Tables 1 and 2 (col. 13–14), read from the page image. US patent text is typically free of copyright under the USPTO terms of use. In Table 2, the printed yields of runs 5 and 8 differ slightly from the printed masses; the masses are used here.
4. G. Cusano et al., [*Best Available Techniques Reference Document for the Non-Ferrous Metals Industries*](https://eippcb.jrc.ec.europa.eu/sites/default/files/2020-01/JRC107041_NFM_bref2017.pdf), European Commission JRC, EUR 28648 EN, 2017, doi:10.2760/8224. © European Union; reproduction authorised with acknowledgement. Read in the Internet Archive copy. Printed page numbers, Sections 4.1.4, 4.1.5, 4.2.4 and 4.2.5.
5. ECKART GmbH, [*Product Portfolio of Atomized Powders and Alloys*](https://www.eckart.mobi/upload/Brochures/Functional-Applications/EN/Atomized%20Powders.pdf), April 2019, p. 3–4. All rights reserved; facts only.
6. A. M. Merrill, [*2021 Minerals Yearbook: Aluminum* (advance release)](https://pubs.usgs.gov/myb/vol1/2021/myb1-2021-aluminum.pdf), US Geological Survey, December 2024. Tables 3, 5 and 7. US Government work. Table 7 credits The Aluminum Association.
7. O. Hrushko, M. Aikin, V. Kukhar, *Cradle-to-Gate Energy of Laser Powder Bed Fusion for Aerospace Titanium, Aluminium, and Magnesium Alloys: A Review*, Journal of Manufacturing and Materials Processing 10(11) (2026) 510, [doi:10.3390/jmmp10110510](https://doi.org/10.3390/jmmp10110510). CC BY 4.0. The underlying sources were not read.
8. [US 8,778,098 B2](https://patents.google.com/patent/US8778098B2/en), *Method for producing high strength aluminum alloy powder containing L1₂ intermetallic dispersoids*, 2014. Columns 11–12, read from the page image. Reuse terms as for [3].
9. US Department of Energy, Industrial Technologies Program, [*U.S. Energy Requirements for Aluminum Production*](https://www.energy.gov/sites/prod/files/2013/11/f4/al_theoretical.pdf), 2007. Printed p. 72, 73 and 129. Prepared for the department and published on its website; no separate licence statement was found. It supplies checks only: no balance value depends on it.
10. `chemicals` 1.5.2 (MIT), `Hfg` with method `ATCT_G`: gas heats of formation from the Active Thermochemical Tables of Argonne National Laboratory (not read here). CH₄ −74.53, CO₂ −393.47 and H₂O −241.82 kJ/mol, giving 802.6 kJ per mol of methane.
11. [40 CFR 63.1505](https://www.ecfr.gov/current/title-40/section-63.1505), *Emission standards for affected sources and emission units* (secondary aluminum production), as of 2026-06-01. US Government work.
12. [49 CFR 172.101](https://www.ecfr.gov/current/title-49/section-172.101), Hazardous Materials Table, as of 2026-06-01. US Government work.

**Not used for values:** the [Ullmann article](https://doi.org/10.1002/14356007.a01_481.pub2) named in #841 (all rights reserved, not read; scope notes in the issue only), and European Aluminium's [2021 refining report](https://european-aluminium.eu/wp-content/uploads/2022/08/2021-11-16_european-aluminium_environmental-profile-report-for-the-aluminium-refining-industry-1.pdf), whose public summary gives no input data and no open licence.
