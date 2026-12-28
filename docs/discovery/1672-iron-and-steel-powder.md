# Iron and steel powder for press-and-sinter parts · defined brief for #1672

**Recommendation: start with one case, plain iron powder made by water atomisation and a hydrogen
anneal, from molten steel delivered to the atomiser.** The next step is a block flow diagram of that case.

This is a discovery brief for [issue #1672](https://github.com/ChemE-as-Code/process-library/issues/1672)
(P3, parents #306 and #174). It reserves no process ID. Maturity and review are not assessed, and
nothing here is an approved design. Numbers marked [n] come from the source register at the end.
ASSUMED marks our own choices; "calculated" marks our own arithmetic.

## Route choice

| | Water atomisation and hydrogen anneal | Sponge iron |
|---|---|---|
| Iron source | Molten steel, from scrap or from hot metal [3] | Iron-ore concentrate, reduced by coke or anthracite in tunnel kilns [1, pp. 17, 52–53] |
| Powder | Apparent density 2.99–3.02 g/cm³ for three commercial grades [5] | 2.30–2.68 g/cm³ for three commercial grades [5] |
| Suits | Medium- to high-density parts [5] | Low- to medium-density parts, bearings, shapes needing green strength [5] |
| Carbon | Mostly in the steel and the furnace fuel | Fe3O4 + 2 C → 3 Fe + 2 CO2 needs at least 143 kg C and gives 525 kg CO2 per t Fe (calculated ideal limit, no fuel) |
| Scale seen | Not established from a source we could read | 140,000 t/a of raw powder capacity at Höganäs, Sweden; about 45 % of the reductant is returned coke [1, pp. 17, 20] |
| Open data | Patents with water, hydrogen and gas figures [2, 4] | No open kiln balance found |

**Why water atomisation first.** Its main steps have published operating figures, and its chemistry in
the furnace is a simple oxide and carbon removal. A sponge case would rest on an assumed kiln balance.

**The two routes share a finishing section.** At Höganäs, atomised raw powder arrives from a separate
plant in Halmstad. The same powder works turns it and the sponge raw powder into base powder in belt
furnaces [1, pp. 17–18, 49]. So the raw powder is a natural hand-over point, and the anneal,
cake-breaking and screening blocks can be reused for a later sponge case.

**Named variants, not balanced here:**

- low-alloy and stainless water-atomised powder: chromium and manganese oxides need a drier, hotter anneal;
- diffusion-bonded, coated and pre-mixed powder: added after the gate chosen below;
- gas-atomised spherical powder for injection moulding, hot isostatic pressing and additive manufacturing (#829): a possible sibling;
- electrolytic iron and granulated high-carbon iron: minor routes, known here only from the issue.

## Product and basis

**Basis: 1 t of finished, dry, unblended powder at the plant gate.**

| Item | Value | Status |
|---|---|---|
| Grade | Plain iron, no lubricant, graphite or alloy additions | our choice: the simplest chemistry among the commercial grades |
| Size | Nothing above 212 µm, 7 % above 150 µm, 23 % below 45 µm | typical data of one commercial grade [6]; tolerances open |
| Apparent density | 2.98 g/cm³ | typical data [6] |
| Carbon | 0.005 % in the balance | ASSUMED, inside the < 0.01 % of [6] |
| Oxygen | 0.10 % in the balance | ASSUMED, between the 0.08 % and 0.12 % of two commercial grades [6] |
| Capacity | 100,000 t/a, 12.5 t/h | ASSUMED scaling case; the permit for the whole Höganäs site allows 570,000 t/a of iron-based powder [1, p. 3] |
| Operating hours | 8,000 h/a | ASSUMED |
| Geography | Generic EU site | ASSUMED; site, grid and gas supply open |

## Boundary

| | Proposed limit |
|---|---|
| Start | Molten low-carbon steel in the ladle at the atomiser. **Melting and refining are outside.** |
| Inside | Tundish, water atomiser, settling and dewatering, dryer, hydrogen anneal, cake breaking, magnetic cleaning, screening, lot blending of the plain powder, packing; the water loop and the hydrogen loop |
| End | Packed plain iron powder |
| Other feeds | Hydrogen, nitrogen, make-up water, natural gas, electricity |
| Leaving | Tundish skull and rejected powder as return scrap, without credit; sludge; water blowdown; furnace off-gas |
| Outside | Steelmaking (#659), carbonyl iron (#1598), pre-mixes with lubricant, pressing and sintering (#1220) |

A powder plant may well run its own arc furnace on scrap, but modelling that here would repeat steelmaking.
The melt shop can be added later at the ladle without changing the balance below.

## Overlap with the library

- **Coverage.** `coverage.yaml`, `chemicals/` and `lci/open/` have no iron powder entry.
- **[iron-steel-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/iron-steel-1)**
  ends at cast slab with 0.05 % C (ASSUMED there). This case needs liquid steel, before casting, at about
  0.10 % C. One patent does feed an atomiser with converter steel [3].
- **[steel-routes.yaml](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/steel-routes.yaml):**
  `crude-steel-eaf` (576 kWh/t of liquid steel) is the closest background for the melt. It names a cast
  product but leaves casting energy out. Extra superheat for atomising is not in it. `crude-steel-dri-eaf`
  is the alternative for low-residual melts.
- **[hydrogen-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrogen-1):**
  99.9 mol% H2, 100,000 Nm³/h. This plant would take about 1.2 % of it (calculated below). Its product
  dew point is not stated, and the furnace needs dry gas.
- **[asu-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/asu-1):** nitrogen with
  at most 10 ppm O2 for inerting and purging. The demand is open.
- **[Molybdenum powder brief (#1494)](1494-molybdenum-metal-powder.md):** same kind of hydrogen loop
  (cool, condense, dry, purge, recycle), but there hydrogen makes the metal. Here it only cleans it.
- **[Iron-ore beneficiation brief (#1615)](1615-iron-ore-beneficiation.md):** supplies magnetite
  concentrate, so it matters only for a later sponge case.

## Mass balance per tonne of powder

### Assumptions

| Quantity | Value | Status |
|---|---|---|
| Tundish skull and spills | 1 % of the steel delivered | ASSUMED |
| Solids lost with the water | 0.5 % of the atomised solids | ASSUMED |
| Raw powder oxygen | 1.0 % | about 0.9–1.1 % in the example of [2]; 1.2 % in [4] |
| Raw powder carbon | 0.10 % | ASSUMED; 0.103 % in Example 1 of [7], and the upper limit for the melt in [3] |
| Filter cake moisture | 10 % of the wet cake | ASSUMED |
| Moisture after drying | 0.1 % | [3] |
| Powder rejected after the anneal | 5 % of the annealed powder | ASSUMED; [3] aims for 80–95 % below 150 µm straight after atomising |
| Carbon removal | All as CO, using oxygen from the powder | ASSUMED simplification |

Silicon, manganese and other residuals are counted as Fe. Atomic weights: Fe 55.845, O 15.999,
C 12.011, H 1.008. Gas volumes are at 0 °C and 101.325 kPa, 22.414 Nm³/kmol.

### Solids, worked back from the product

| Stream (kg/t) | Total | Fe | O | C |
|---|---:|---:|---:|---:|
| Steel delivered | 1068.56 | 1067.49 | 0 | 1.08 |
| − skull and spills | 10.69 | 10.67 | 0 | 0.01 |
| **Steel atomised** | 1057.88 | 1056.81 | 0 | 1.07 |
| + oxygen picked up | 10.69 | 0 | 10.69 | 0 |
| − solids lost with the water | 5.34 | 5.28 | 0.05 | 0.01 |
| **Raw powder to the furnace, dry** | 1063.22 | 1051.53 | 10.63 | 1.06 |
| − removed in the anneal | 10.59 | 0 | 9.58 | 1.01 |
| **Annealed powder** | 1052.63 | 1051.53 | 1.05 | 0.05 |
| − screening reject | 52.63 | 52.58 | 0.05 | 0.00 |
| **Finished powder** | **1000.00** | **998.95** | **1.00** | **0.05** |

How the main rows follow, before rounding:

- annealed powder = 1000 / 0.95 = 1052.63;
- raw powder = 1051.53 Fe / (1 − 0.010 − 0.001) = 1063.22;
- atomised solids = 1063.22 / 0.995 = 1068.56, with 1 % oxygen, so 10.69 kg;
- steel delivered = (1068.56 − 10.69) / 0.99 = 1068.56. That it equals the atomised solids is a
  coincidence: 1 % is lost and 1 % is gained.

**Iron yield: 998.95 / 1067.49 = 93.6 %.** The reject and skull (63.3 kg) go back to the melt shop.

### Reactions

**Atomising.** Fe + H2O → FeO + H2. If water supplies all the oxygen, 10.69 kg O uses 12.03 kg of water
and releases **1.35 kg or 15.0 Nm³ of hydrogen**. This is an upper limit, because air also oxidises the
droplets. It matters for safety, not for supply.

**Anneal.**

- Carbon: 1.0106 kg C takes 1.3461 kg O and leaves as 2.357 kg CO. Water vapour carries this in practice:
  C + H2O → CO + H2, then the hydrogen reduces oxide. The net result is the same.
- Oxygen left for hydrogen: 9.5796 − 1.3461 = 8.2335 kg.
- FeO + H2 → Fe + H2O: 8.2335 / 15.999 = 0.5146 kmol, so **11.5 Nm³ or 1.04 kg of H2** and 9.27 kg of water.

### Closure

| Check | In (kg) | Out (kg) | Gap |
|---|---|---|---:|
| Total | steel 1068.56 + reacted water 12.03 + reacted H2 1.04 = **1081.63** | powder 1000 + reject 52.63 + solids lost 5.34 + skull 10.69 + CO 2.36 + furnace water 9.27 + atomiser H2 1.35 = **1081.63** | < 0.01 % |
| Fe | **1067.49** | 998.95 + 52.58 + 5.28 + 10.67 = **1067.49** | < 0.01 % |
| O | from reacted water **10.69** | powder 1.00 + reject 0.05 + solids lost 0.05 + CO 1.35 + furnace water 8.23 = **10.69** | < 0.1 % |

Unreacted water and unreacted hydrogen pass through and are left out of both sides. Sums use unrounded
values, so the last digit can differ by 0.01. The closure shows that the arithmetic is consistent. It does
not test the assumed losses.

## Hydrogen

| Flow (Nm³ per t of finished powder) | Value | Basis |
|---|---:|---|
| Consumed by oxide | 11.5 | calculated above |
| Fresh gas to the furnace | 94.7 | about 90 Nm³ per t of powder in a drum test furnace [2] × 1.0526 t annealed |
| **Excess and purge** | **83.2** | difference |

- **About 88 % of the hydrogen is not consumed.** The patent's own example gives the same picture: going
  from 1.0 % to 0.17 % oxygen needs 11.6 Nm³/t against about 90 supplied (calculated).
- **A belt furnace probably needs more.** The patent says its drum uses clearly less gas than conventional
  furnaces but gives no belt figure [2]. The library's first case should be a belt furnace, because that is what
  the Höganäs site runs [1, p. 49].
- **The outlet gas is still reducing in this case:** the average H2O/H2 ratio is 11.5 / 83.2 = 0.14, ignoring
  moisture brought in. Compare it with the iron/wüstite equilibrium at the chosen temperature before cutting the purge.
- **Recycle is not credited.** Condensing, drying and returning the gas could cut fresh hydrogen well below
  94.7 Nm³. Carbon monoxide and nitrogen would then set the purge. The recycle fraction is open.
- **Supply:** 94.7 × 12.5 t/h = 1,184 Nm³/h.

| If instead | Hydrogen consumed (Nm³/t) |
|---|---:|
| Raw powder has 0.6 % O | 5.6 |
| Raw powder has 1.2 % O | 14.6 |
| Raw powder has 0.01 % C | 13.3 |
| Raw powder has 0.3 % C | 7.6 |

A little carbon in the melt saves hydrogen, but the furnace must then remove it. Dry hydrogen alone
decarburises slowly, so moist hydrogen is added in the hot zone; too much re-oxidises the powder [8].

## Water and energy

**Atomising water.** Two sources agree on scale: at least 10 m³ per t of steel above 80 bar [4], and 10 L/kg
at 100 bar in a study quoted by [9]. For our case that is 10 × 1.058 = **10.6 m³/t circulated**. A Korean patent
gives 50–300 bar as the window for this kind of powder [3]. More pressure makes finer powder.

- *Heat check (calculated):* taking the 0.30 kWh/kg (1.08 MJ/kg) minimum melting heat quoted in [9] as the heat
  released, the water warms by about 26 K. Evaporation is ignored. The loop needs a cooler.
- *Losses:* about 12 kg reacted and 118 kg carried out in the wet cake, before evaporation and blowdown.
- *Blowdown is open.* A 1986 US survey found an average discharge of 5,040 L/t from six wet-atomising operations
  in the iron, copper and aluminium powder group, none with recycle [10]. That is a once-through figure, not a design value for a closed loop.

| Demand per t of finished powder | Value | Basis |
|---|---:|---|
| High-pressure pump, electricity | 39 kWh | 10.6 m³ at 100 bar is 29.4 kWh of ideal work; pump efficiency 75 % ASSUMED |
| Dryer, heat | 0.34 GJ (94 kWh) | 117 kg water at 2.57 MJ/kg plus heating the solids by 75 K at 0.45 kJ/(kg K); property values ASSUMED, no dryer losses |
| Anneal furnace, natural gas | 68 Nm³, about 2.5 GJ | about 65 Nm³ per t of powder in the drum test [2] × 1.0526; 36 MJ/Nm³ ASSUMED |
| Fans, breakers, screens, magnets, cooling, packing, water treatment | open | no source found |

- **The furnace dominates.** The patent says its drum needs about half the fuel of a conventional furnace [2].
  A belt furnace could therefore need about 5 GJ/t.
- **Cross-check:** a 1983 study quoted by [9] gives 0.74 kWh/kg for drying and heat treatment. Our dryer and drum
  furnace add up to about 0.78 kWh/kg. The bases may differ, so this supports only the order of magnitude.
- **Site figure:** the Höganäs works used about 290 GWh of natural gas and 70 GWh of electricity in 2011/2012
  [1, p. 19]. That covers sponge kilns, annealing and other products together, so it gives no value per tonne for this route.

## Hazards

- **Hydrogen in the furnace.** Air entering a hot belt furnace can explode; the Swedish permit lists this and a
  hydrogen leak among the main accident cases [1, p. 34]. Purging, seals, flame curtains and safe shutdown need design.
- **Hydrogen at the atomiser.** Up to 15 Nm³ forms per tonne where nobody feeds it. Inert the chamber or sweep it
  with enough air to stay below the flammable limit.
- **Molten steel and water.** Water trapped under a melt can cause a steam explosion. Plan for nozzle breakout,
  loss of water pressure, and a dry pit below the ladle.
- **Iron dust.** Most iron powders can form explosive dust clouds, though many need a strong ignition source;
  powders with lubricant ignite more easily [1, p. 33]. Damp fresh powder can also heat itself and release hydrogen.
- **Gases.** Nitrogen can asphyxiate; furnace off-gas contains CO.
- **Water.** Suspended solids and metals in the blowdown need treatment.

## Weakest numbers

1. **Screening reject, 5 %.** At 2 % the plant needs 1,036 kg of steel per tonne; at 10 %, 1,128 kg; at 20 %, 1,269 kg.
2. **Hydrogen and furnace gas.** Both come from one test drum with a 300 mm diameter [2], not from a production belt furnace.
3. **Raw powder oxygen.** Sources range from 0.3 % under nitrogen [7] to 1.2 % with air drawn in [4].
4. **Solids lost with water, skull and cake moisture.** No source at all.
5. **Water per tonne.** Two consistent sources, but neither is a measured plant balance.

## Open questions

- Does a belt furnace or a drum set the reference case, and what are its hydrogen, nitrogen and gas use?
- How much hydrogen is recycled, and what limits it: CO, nitrogen or moisture?
- What are the real yields at each screen, and is reject remelted, re-milled or sold?
- What blowdown keeps the water loop stable, and where does the sludge go?
- Which residual limits (Mn, Si, Cu, S, P) must the steel meet, and can scrap alone meet them?
- Should the melt shop move inside, with its slag, dust and superheat?

## Simulation basis to collect

| Topic | Needed | Starting point here |
|---|---|---|
| Feed and product | Steel analysis and superheat; size, density, C and O limits | product table above |
| Reactions | Oxidation split between water and air; kinetics of oxide and carbon removal in a powder bed | the two net reactions |
| Atomiser | Steel rate, nozzle size, pressure, water ratio, size distribution | 80–100 bar, about 10 m³/t |
| Anneal | Temperature, bed depth, time, dew point, gas flow | conventional furnaces about 900–1,200 °C and 1–2 h; drum 800–950 °C [2] |
| Solids handling | Moisture of the cake, breaker power, screen splits | ASSUMED values above |
| Properties | Fe, FeO, Fe3O4, C as solids; H2, H2O, CO, CO2, N2 as ideal gas; steam tables for water; Fe–O–H and Fe–C–O equilibria | no VLE data beyond water saturation |
| Utilities and wastes | Metered electricity, gas, nitrogen, cooling; blowdown, sludge, reject | energy table above |

There is no catalyst. Belt and muffle alloys, hydrogen service and nozzle erosion are the material questions.

## Next deliverable

**One block flow diagram of the water-atomised plain iron case, from ladle to packed powder,** with the water
loop, the hydrogen loop and every stream of the balance above numbered. Do it after a reviewer accepts this
brief. An inventory, a balanced flowsheet and any 3D work are separate later decisions.

## Source register

All sources were read on 2026-12-28 unless stated. Public access to a patent does not mean a licence or freedom to
operate. Only facts are used here; no text, table or figure is copied.

1. Växjö District Court, Land and Environment Court, partial judgment
   [M 4170-13, 2015-12-16](https://naturvardsverket.se/4ac5cc/contentassets/d579c742d5e1417a8b3dbf19c6b4fd60/2015-12-16-mmd-vaxjo.pdf),
   Höganäs AB. In Swedish; pp. 3, 17–20, 33–34, 48–49 and 52–53 read. Public court record; reuse terms not checked. Capacities are the
   applicant's statements from the application.
2. [US 5,395,463 A](https://patents.google.com/patent/US5395463A/en) (1995), description and worked example: drum
   furnace test at 850–950 °C. Full text read. Patent publication.
3. [US 9,156,090 B2](https://patents.google.com/patent/US9156090B2/en) (2015), description of steelmaking, atomising,
   drying and reduction. Read in part. Patent publication.
4. [US 4,274,864 A](https://patents.google.com/patent/US4274864A/en) (1981), description and example: 85 bar and 260 m³/h
   of water. The steel rate is not stated. Read in part. Patent publication.
5. Höganäs, [Iron and steel powders for sintered components](https://www.hoganas.com/globalassets/downloads/libary/pressing-and-sintering_iron-and-steel-powders-for-sintered-components_0523hog.pdf),
   PDF p. 4, typical data. Vendor copyright; single facts only.
6. Höganäs data sheets [ASC100.29](https://www.hoganas.com/globalassets/downloads/libary/pressing-and-sintering_asc100.29_1531hog.pdf)
   (size, density, C < 0.01 %, O 0.08 %) and [AHC100.29](https://www.hoganas.com/globalassets/downloads/libary/pressing-and-sintering_ahc100.29_1530hog.pdf)
   (O 0.12 %), typical data. Vendor copyright; single facts only.
7. [US 3,887,402 A](https://patents.google.com/patent/US3887402A/en) (1975), Example 1: atomised under nitrogen, 0.103 % C
   and 0.295 % O. Machine-read text with scanning errors; examples read. Patent publication.
8. [US 6,027,544 A](https://patents.google.com/patent/US6027544A/en) (2000), description and Examples 1–3: wet and dry
   hydrogen in a belt furnace. Read in part. Patent publication.
9. Ehmsen, Conrads, Klar and Aurich (2025), [preprint, doi:10.21203/rs.3.rs-6202700/v1](https://doi.org/10.21203/rs.3.rs-6202700/v1),
   section 2.2, p. 4. CC BY 4.0, not peer reviewed in this version. It quotes Kruzhanov and Arnhold (2012),
   doi:10.1179/174329012X13318077875722, and Bocchini (1983); **neither original was read.**
10. US EPA (1986), Development Document for Nonferrous Metals Forming and Metal Powders, EPA 440/1-84/019,
    [Volume III](https://19january2021snapshot.epa.gov/sites/static/files/2017-04/documents/nfmf_dd_1986_vol-3.pdf), printed p. 1618,
    metal powders subcategory. Section read. US government work.
11. Ullmann's Encyclopedia, [Powder Metallurgy and Sintered Materials](https://doi.org/10.1002/14356007.a22_105.pub2) and
    [Sintered Iron and Steel](https://doi.org/10.1002/14356007.a24_185.pub2). Licensed; route pointers from the issue only.
    Not opened for this brief, and no values used.

Tried without success: the 2014 and 2015 environmental reports of the Halmstad atomising plant (host unreachable) and
the original Kruzhanov and Arnhold paper (access refused). Both would improve this brief.
