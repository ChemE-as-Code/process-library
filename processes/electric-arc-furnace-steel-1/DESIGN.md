# Design decisions

Crude steel from scrap by the electric arc furnace, concept stage. Issue
ChemE-as-Code/process-library#1820 (one slice of it: the scrap arc furnace route).

Conventions: LS is liquid steel at the caster (stream S18), cast steel the billets (S21);
1 t of cast steel takes 1.0256 t LS. "Our choice" marks a value picked inside a sourced range;
ASSUMED marks an estimate without a source. Gas volumes are at 0 C and 101.325 kPa.

## Source register

| id | source | used for |
|---|---|---|
| SRC-1 | Remus, R. et al. (2013) Best Available Techniques (BAT) Reference Document for Iron and Steel Production, JRC Reference Report EUR 25521 EN, doi:10.2791/97469. Re-use with acknowledgement (Decision 2011/833/EU); facts only, no table copied | Table 8.1 p. 429 (inputs and outputs of EU arc furnace shops, 2004), Table 8.6 p. 441 (slag rates), Table 8.7 p. 442 (slag analysis), Table 8.8 p. 442 (slag routes, 2008), Table 8.10 p. 443 (dust analysis), section 8.2.2.3.2 p. 444 (dust route), section 8.2.2.4 p. 445 (example energy balance), Table 8.15 p. 455 (furnaces with scrap preheating), section 8.3 (fan power), Table 7.3 p. 369 (electricity of a BOF steel shop) |
| SRC-2 | Kirschen, M., Hay, T., Echterhof, T. (2021) Processes 9, 402, doi:10.3390/pr9020402 (CC BY 4.0) | section 2 and Table 2: ranges of heats on 100 % scrap |
| SRC-3 | worldsteel (2023) Sustainability indicators 2023 report, p. 3 | CO2 intensity of the scrap arc furnace route |
| SRC-4 | US EPA (2009) AP-42, section 12.5.1 Steel Minimills | stack emission factors |
| SRC-5 | worldsteel (2026) World Steel in Figures 2026, pp. 10-11 and 18-19 | market shares; direct reduced iron output |
| SRC-6 | McBride, Gordon and Reno (1993) NASA TM-4513, as shipped by Cantera; the open-source package `chemicals` 1.5.x for the enthalpies of formation of MnO and ZnO | heat balance |
| SRC-7 | `processes/lime-1` | quicklime composition |

Access to SRC-1: on 2026-12-31 the EIPPCB site was out of service, so the document was read from
the copy published by the Ukrainian environment ministry
(https://mepr.gov.ua/wp-content/uploads/2024/04/IS_Adopted_03_2012-2.pdf). It carries the same
title, EUR number and page numbers; it was not compared with the original (OPEN).

Table 8.1 pools carbon, alloy and stainless steel shops (about 37 Mt of steel). Its ranges are
wide and its ends come from different plants.

## D-001 Route and boundary (2026-12-31)

Decision: an arc furnace charged with cold carbon steel scrap alone. The boundary starts at the
scrap as charged and ends at cast billets: melting, ladle furnace treatment, continuous casting,
ladle and tundish preheating, off-gas burning and filtering, slag cooling and crushing.
**Hot rolling is excluded**, as are scrap collection and sorting (in the background), the zinc
recycling of the dust and the use of the slag.

Reason: it is the route worldsteel calls scrap-EAF, and steel at the caster is the product
iron-steel-1 also delivers, so both can stand in one market.

What differs from iron-steel-1:

| | iron-steel-1 | this process |
|---|---|---|
| iron source | ore, sinter and pellets, with some scrap | scrap alone |
| reductant | coke and injected coal | none; carbon only foams the slag and heats |
| electricity | exports a surplus made from process gas | buys all of it |
| co-products | electricity shares the burdens (exergy) | none allocated: slag is cut off at recovery (D-009) |
| casting | no casting loss carried | 97.5 % yield, losses charged again (D-008) |
| lime, oxygen | lime-1, asu-1 | the same |

Rejected: direct reduced iron, pig iron or hot metal in the charge. They bring the burden of ore
reduction and need their own flowsheet. Scrap preheating is rejected as well: SRC-1 Table 8.15
gives lower electricity for it (248 to 365 kWh/t), but it is not the common furnace.

## D-002 Capacity (2026-12-31)

Decision: 125 t/h of cast steel for 8000 h/a, 1.0 Mt/a. ASSUMED; a normalisation basis, not a
plant claim. No result per tonne depends on it.

## D-003 Heats as year averages (2026-12-31)

Decision: the furnace works in heats of about an hour; the flowsheet averages them into steady
flows. Peak power, transformer size, buffer times and off-gas peaks cannot be read from it.

## D-004 Charge and additions (2026-12-31)

| stream | rate per t LS | basis |
|---|---|---|
| scrap S1 | 1042 kg, a result | SRC-1 Table 8.1: 1039 to 1232 |
| quicklime S2 | 35 kg | top of the 23 to 35 of slag formers in SRC-2 Table 2, our choice |
| carbon S3 | 12 kg | our choice inside 3 to 28 (SRC-1 Table 8.1); above the 2 to 9 of SRC-2 |
| electrodes S4 | 2.5 kg | our choice inside 2 to 6 (SRC-1 Table 8.1) |
| lining dissolved S5 | 5 kg | ASSUMED; SRC-1 gives 4 to 60 for all lining used |
| burner gas S6 | 7.5 Nm3 | midpoint of 5 to 10 (SRC-2 Table 2) |

Compositions are ASSUMED: scrap with 93.9 % iron, 1.5 % rust, 1.9 % mineral dirt, 0.4 % zinc,
1.0 % moisture and 0.3 % oil and plastics; carbon with 85 % C and 10 % ash. The scrap yield
follows from the scrap analysis, so it is as uncertain as that analysis.

## D-005 Oxidation, slag and steel (2026-12-31)

Decision: all silicon and zinc and 60 % of the manganese oxidise (ASSUMED); 1.3 % of the iron
oxidises, set by hand so that the slag holds about 32 % FeO, the typical value of SRC-1
Table 8.7 (L-4). Steel is tapped at 1620 C with 0.10 % C (ASSUMED). The oxygen is then a result.

| result | model | published |
|---|---|---|
| oxygen | 39.8 Nm3/t LS | 5 to 65 (SRC-1); 25 to 37 (SRC-2), 8 % above its top |
| furnace slag | 98.5 kg/t LS | 60 to 270 (SRC-1 Table 8.1); 70 to 100 (SRC-2) |
| slag CaO/SiO2 | 1.95 | 1.8 to 2.1 (SRC-2) |
| slag FeO, CaO, SiO2, Al2O3, MgO, MnO | 32.5, 34.5, 17.7, 4.6, 6.2, 4.5 % | typical 32, 28, 19, 7, 7, 5 % (SRC-1 Table 8.7) |
| furnace metal yield | 92.6 % | 90 to 94 % (SRC-2) |

The oxygen lies above SRC-2 because the 12 kg/t of carbon lies above SRC-2 too; it is not tuned.

## D-006 Heat balance of the arc furnace (2026-12-31)

Decision: the electricity is what closes the furnace's heat balance (`scripts/balance.py`), not a
published consumption. Per t LS, in kWh:

| item | kWh/t LS | basis |
|---|---|---|
| raw steel at 1620 C | 376.5 | SRC-6 |
| slag at 1620 C | 46.7 | SRC-6, without the slag oxides' heat of mixing |
| losses to walls and water | 100 | example furnace of SRC-1 section 8.2.2.4 |
| off-gas | 140 | the same example |
| less the heat of the reactions | -188.6 | SRC-6 |
| **electricity** | **474.7** | result |

The result is above the 340 to 390 of SRC-2 and the 380 of SRC-1's example furnace. The reasons,
left untuned: carbon burns only to CO in the model's furnace, so the 108 kWh/t from burning that
CO to CO2 is credited to nobody, while real furnaces recover part of it; and the example's
off-gas loss is kept although it belongs to a furnace with more fuel (210 kWh/t) and oxidation
heat (100 kWh/t). The figure is therefore a cautious, high estimate for a modern furnace.

## D-007 Off-gas and dust (2026-12-31)

Decision: the off-gas burns completely in the combustion gap, is diluted with canopy air to about
9000 Nm3/t LS (midpoint of 8000 to 10 000, SRC-1 Table 8.1) and passes a bag filter. All zinc and
small shares of the slag oxides leave as fume; these shares are ASSUMED so that the dust lies
inside SRC-1's ranges. That makes the dust a consistency check, not a prediction.

Result: 15.4 kg/t LS (SRC-1: 10 to 30) with 27.1 % Zn (21 to 43) and 30.8 % Fe (10 to 45).

## D-008 Ladle, casting and preheating (2026-12-31)

Decision, per t LS: ferroalloys 12 kg (our choice, low in 11 to 40 for carbon steel, SRC-1
Table 8.1; ASSUMED mix of Mn 65, Si 17, Fe 16, C 2 %); quicklime 10 kg and lining 2 kg
(ASSUMED); argon 0.875 Nm3 (midpoint of 0.3 to 1.45, SRC-1); preheating gas 100 MJ (ASSUMED).
The casting yield is 97.5 % (ASSUMED); crops and skulls return to the furnace.

Result: steel with 0.12 % C, 0.20 % Si and 1.04 % Mn; ladle slag 11.9 kg/t LS, near the low end
of 10 to 80 (SRC-1 Table 8.1) and inside the 10 to 30 of its Table 8.6.

## D-009 Slag and dust routes (2026-12-31)

Decision, by `docs/system-model.md` (cut-off):

- **Slag used, 54.9 %**: `product:SLAGU`, the external use (17.1 %) and sale (37.8 %) of SRC-1
  Table 8.8, as aggregate. Cut off at the point of recovery, no credit (`material-recovery`).
- **Slag landfilled or stored, 45.1 %**: `product:SLAGL`, linked to the inert-waste landfill.
  Inert is ASSUMED: free lime makes the leachate alkaline.
- **Filter dust**: `product:DUST`, a hazardous waste sent to zinc and lead recovery, the route of
  the vast majority of EU dust (SRC-1 section 8.2.2.3.2). Cut off at recovery, no credit; the
  recycler carries the treatment.

Table 8.8 describes 11 plants in 2008. The furnace and the ladle slag share its split (ASSUMED).
Rejected: a credit for replaced gravel or zinc, which the cut-off model does not allow.

## D-010 Electricity outside the furnace (2026-12-31)

Per t LS: ladle furnace 40 kWh (ASSUMED); fans 24 kWh, the midpoint of 20 to 28 (SRC-1
section 8.3, bag filter with building evacuation); casting, water, cranes and yard 34.9 kWh, the
midpoint of 35 to 216 MJ/t of a BOF steel shop (SRC-1 Table 7.3), ASSUMED to fit here.
The shop takes 573.5 kWh/t LS or 588.2 kWh/t cast. Air separation is not in it (asu-1 has it).

## D-011 Inventory, balances and emissions (2026-12-31)

`cheme assess lca --write` makes `lca/dataset.yaml` from the flowsheet. Balances of the shop
(`scripts/balance.py`; the limit is 1 %):

| balance | in, kg/t cast | out, kg/t cast | residual |
|---|---|---|---|
| total | 13 053.3 | 13 053.3 | 0.0001 % |
| iron | 1016.72 | 1016.72 | -0.0001 % |
| carbon | 24.034 | 24.034 | 0.0002 % |

**Direct CO2 is a result of the carbon balance: 83.6 kg/t cast.** By source: coal 38.3, scrap
carbon, oil and plastics 18.0, burner gas 15.1, electrodes 9.4, preheating gas 5.6, alloys 0.9,
lime 0.7, less 4.5 that stays in the steel. The lime's part is geogenic and counted as fossil.

NOx, CO, SO2, Pb, Hg, NMVOC and dust at the stack are estimates from SRC-4, US minimills of 2009;
those SRC-1 Table 8.1 lists lie inside its ranges. The estimated CO is not taken off the CO2, a
double count of about 1.4 kg/t. Zn, Cr, Ni, Cd, PAH, PCB and dioxins are not estimated, so
toxicity results are incomplete.

Links and gaps (`lca/mappings.yaml`): lime-1 and asu-1 are Atlas producers; scrap, carbon,
electrodes, ferroalloys, argon, gas and electricity use shared entries. **Gaps, never guessed**:
the stack dust (`emission:PM-EAF`; no size distribution for this source) and lead (`emission:Pb`;
no elementary flow in the shared vocabulary). Two links are lower bounds: the linings count
calcined magnesite without sintering and brick making, and the electrode entry covers baked, not
graphitised, electrodes, so the graphitisation power is missing.

## D-012 Comparison with published figures (2026-12-31)

| | model | published | verdict |
|---|---|---|---|
| electricity, shop | 573.5 kWh/t LS | 404 to 748 (SRC-1 Table 8.1) | inside |
| electricity, arc furnace | 474.7 kWh/t LS | 340 to 390 (SRC-2) | above; reasons in D-006 |
| direct CO2 | 81.5 kg/t LS | 72 to 180 (SRC-1 Table 8.1) | inside, near the low end |
| scrap | 1041.9 kg/t LS | 1039 to 1232 (SRC-1) | inside, near the low end |
| slag, all | 110 kg/t LS | 131.7, mean of 11 carbon steel plants (SRC-1 Table 8.8) | below |

SRC-3 gives 0.68 t CO2 per t for the scrap arc furnace route in 2022. It includes purchased
electricity and some upstream emissions, so it is not comparable with the direct CO2 above. The
library's open-background build gives 0.44 t CO2-eq per t at the RER site's stand-in grid (Germany),
below SRC-3's world average. Grid, upstream scope and the lower bounds of D-011 all differ, so this
is an order-of-magnitude check only.

The CO2 is near the low end because the scrap is clean and the furnace burns little gas; the
range also pools other grades. `benchmarks/iron-steel.yaml` holds five KPIs: electricity, CO2,
scrap, oxygen and dust. Several inputs come from the same BREF chapter, so a value inside a
range shows a consistent balance, not a validated furnace.

## D-013 Market link: a proxy (2026-12-31)

Decision: in `markets/crude-steel.yaml` this process supplies the electric furnace route of 19
of the 21 markets as `proxy:`, never as `process:`. Saudi Arabia and Egypt keep a gap. Shares and
their sources are unchanged.

Reason: the electric column of SRC-5 counts every arc and induction furnace, whatever its charge,
and does not split them in any country. This design covers scrap in an arc furnace only.

Where direct reduced iron (DRI) is large, the proxy leaves out ore reduction and **understates** the
route. SRC-5, 2025, in Mt; electric steel is crude steel times the electric share:

| | DRI made | electric furnace steel |
|---|---|---|
| Iran | 37.2 | 29.4 |
| India | 58.9 | 95.1 |
| Saudi Arabia | 6.6 | 10.8 |
| Egypt | 6.6 | 10.6 |
| Mexico | 5.2 | 12.9 |
| Russia | 8.2 | 22.4 |
| Canada | 1.5 | 5.2 |
| United States | 5.3 | 58.4 |
| World | 153.0 | 560 |

The production is not the consumption of the furnaces (DRI is traded), so no split is
calculated. Each market's reason states its figures. In Saudi Arabia and Egypt all steel is
electric furnace steel; the library exports no market whose only route is a proxy and does not
allow a proxy in a planned one, so they keep the gap and stay planned.

Rejected: keeping gaps in the other DRI countries. The gap would rescale the oxygen route to the whole
market, which is further from an electric furnace than this stand-in. A DRI process is the
real fix (open inputs).

## D-014 Hazards (2026-12-31)

A first list for the next stage, not a study:

- **Water and melt.** Leaking wall or roof panels, a leaking lance, wet or icy scrap and closed
  vessels in the scrap cause steam explosions: leak detection, scrap inspection, no entry during
  melting.
- **Melt breakout** from the furnace, ladle or strand: lining wear monitoring, dry pits, a crane
  rated for ladle duty.
- **Carbon monoxide and hydrogen** in the off-gas: complete burning in the combustion gap, no air
  leaks into cold ducts with unburnt gas, CO detection in the shop.
- **Oxygen** at about 12 bar(a): clean piping, velocity limits, isolation from fuel gas.
- **Arc and high voltage**: arc flash, noise, electrode breakage.
- **Dust** with zinc, lead and other metals: hazardous waste, closed handling; dioxins form when
  the off-gas cools slowly.
- **Radioactive sources in scrap**: gate and dust monitors.
- **Argon** in ladle pits: asphyxiation.
- **Slag**: hot slag on wet ground; alkaline dust and leachate.

The cause-and-effect list is empty, as in other concept entries.

## Method and dependency table

| what | how | where |
|---|---|---|
| scrap, additions, oxygen, air | design specifications of core | `specs:` in `process/flowsheet.yaml` |
| oxidation, burning, calcination | conversion reactors with set conversions | `process/reactions.yaml` |
| slag, fume and metal split | recoveries, ASSUMED | steps EAF3, LF2, BF1 |
| electricity P1 to P4 | heat balance and unit figures | `scripts/balance.py` |
| inventory | `cheme assess lca --write` | `lca/` |

After a change: `cheme process propagate --fill`, `cheme run scripts/balance.py`, copy the four
duties to P1 to P4, `cheme process build`, `cheme assess lca --write`, `cheme maturity --write`.

## Core limits hit

- **L-1: no property package for steel, slag and carbon.** The process simulation (DWSIM) was
  **not run**; `process/simulation.yaml` only marks the reacting steps. The heat balance is a
  script. Oxides the data keep solid at 1620 C are counted without heat of fusion.
- **L-2: component basis.** No P, S, Cu, Cr, Ni or Sn. Copper and tin limit which grades scrap
  can make, and this design cannot show it.
- **L-3: conversions are set, not predicted.** No slag-metal equilibrium, foaming or post-combustion.
- **L-4: a specification cannot vary a conversion.** The iron oxidised and the fume shares are set
  by hand.

## Calculation maturity

`checks/maturity.json` (written by `cheme maturity --write`) records the level **none**: core's first
level asks for feed flows and compositions given with a source, and the scrap, carbon and alloy
analyses here are ASSUMED. The design maturity stays `concept`, unreviewed, as for the other
entries of this kind.

## Open inputs

- A measured scrap analysis and the furnace balance of a real shop.
- The share of CO burnt inside the furnace, which would lower the electricity (D-006).
- Total refractory use and an entry for finished magnesia refractories; the size distribution of the stack dust.
- Water, nitrogen, casting powder, mill scale and spent linings (cut-offs in `lca/lca.yaml`).
- SRC-1 checked against the EIPPCB original.
- The DRI routes, with natural gas and with hydrogen, and induction furnaces.
