# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Polymer-grade bio-ethylene by dehydration of bio-ethanol, issue
ChemE-as-Code/process-library#635, a continuous Tier 2 entry of the library. Concept stage:
design basis, balanced BFD/PFD solved by core, duties, equipment list and a preliminary
gate-to-gate LCI. Out of scope here: P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-12-03): library `main` at 31ba5464 with the core pin v1.13.0, and the
Tier 1 entry of this folder (`process.yaml`, `README.md`, a hand-written dataset
`bio-ethylene-ethanol-dehydration` after SRC-1, with no flowsheet; PR #385 and its fixes). This
change keeps the entry's id, coverage rank (49), family (bio-based-chemicals) and registry slug
(`ethylene`), and the route: catalytic dehydration in steam-diluted adiabatic beds. The Tier 1
dataset is removed (D-013); its sources stay below. Templates: `vcm-1` (fired heater with a
combustion firebox, balance script and iteration with propagate), `ethylene-1` (dilution steam
generator, propylene refrigeration), `bioethanol-1` (biogenic and fossil CO2 as components).
Requires cheme-as-code 1.13 (plant.yaml).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | Arvidsson, M., Lundin, B. (2011) Process integration study of a biorefinery producing ethylene from lignocellulosic feedstock for a chemical cluster. MSc thesis, Chalmers University of Technology, https://odr.chalmers.se/handle/20.500.12380/140886 | section 2.2 (the stand-alone dehydration plant after the Halcon SD design that Chematur offers: 93 wt% ethanol bought; four adiabatic reactors in series with a SynDol (aluminium oxide) bed each, the feed to each heated to 450 degC in a furnace; 11.4 bar, Braskem's adiabatic reactor at 11.93 bar; superheated steam at 11.4 bar injected 1:1 by weight; space velocity 0.5 on a water-free basis; ethylene formation dominant at 320 to 500 degC, diethyl ether at 150 to 300 degC, acetaldehyde increasing above 500 degC; conversion up to 99.9 % and ethylene selectivity of 94.5 to 99 % reported; isothermal reactors limited to about 370 degC by the heating fluid; quench with spray water, three-stage compression to 20 to 29 bar in the literature, caustic tower with a water wash and a CO2 limit of 10 vol-ppm, molecular-sieve dryer, C2 splitter and stripper with a joint condenser, the column bottoms usable as fuel, the stripper's lights vented; Table 2.3: polymer grade 99.95 vol% ethylene, 5 vol-ppm CO, 10 vol-ppm CO2, 0.05 vol% ethane); section 3.2 (Peng-Robinson; about 99.5 % conversion; the catalyst of each bed for an outlet above 375 degC; the quench at atmospheric pressure, 14 stages; three compressor stages of ratio 3 to 27 bar at 72 % isentropic efficiency, intercooling to 38 degC; 50 wt% NaOH; the dryer at 15 degC; the C2 splitter with 84 stages, 75 % Murphree efficiency, 2.5 bar pressure drop, 99.1 % mass recovery of ethylene, at most 0.041 mol% ethane in the distillate, a -25 degC partial condenser at 24.5 bar; the stripper with 20 stages for at most 5 ppm CO); Table 4.4 and section 4.1.2 (23 415.0 kg/h of ethylene, 0.57 kg per kg of ethanol, 4.4 MWel); section 4.2 (3.4 MWel from the simulation plus 1.0 MWel for the cooling water; the dilution steam 25.1 MW outside the pinch analysis; the column bottoms 7.5 MW on the HHV); section 4.2.2 (pinch at 174 degC; QH,min 18.7 MW; furnace duty 31.6 MW without and 18.7 MW with a feed-effluent exchanger between the feed at 169 degC and the reactor effluent at 428 degC; external fuel 15.9 MW at a furnace efficiency of 80 %; 25.6 MW of LP steam could be raised from the effluent; QC,min 48.1 MW; refrigeration 8.5 MW); Appendix D Table D1 (eight reactions and their selectivities) | read (PDF, 2026-12-03); thesis, facts only | D-001, D-004 to D-008, D-010, benchmarks |
| SRC-2 | Haro, P., Ollero, P., Trippe, F. (2013) Technoeconomic assessment of potential processes for bio-ethylene production. Fuel Processing Technology 114:35-48, doi 10.1016/j.fuproc.2013.03.024 (accepted manuscript, idus.us.es) | section 2.1.5 (dehydration designed after a commercial technology, Chematur's brochure; the ethanol mixed with water 1:1 molar; two fractionation columns; 99.99 wt% product; recovered hydrocarbons to a gas combustor, natural gas added); Table 4 (613 K, 0.48 MPa, full conversion, carbon selectivities: C2H4 96.50 %, butenes 2.40 %, C2H6 0.50 %, coke 0.25 %, acetaldehyde 0.20 %, CH4 0.10 %, C3H6 0.05 %); section 4.1 and Table 10 (inputs of biomass, electricity and natural gas only, no steam) | read (PDF, 2026-12-03); article, facts only | D-004, D-008, benchmarks |
| SRC-3 | IEA-ETSAP and IRENA (2013) Production of Bio-ethylene. Technology Brief I13, January 2013 | p. 6: alumina or silica-alumina catalyst; 1.74 t of hydrated bio-ethanol per t (citing Kochar et al. 1981); conversion of 99 % with 97 % selectivity achieved (citing Chematur); a minimum theoretical energy of 1.6 GJ per t; about 375 kt/a of capacity, 200 kt/a of it for polymers; Table 1 (plants) | read (PDF, 2026-12-03); public brief, facts only | D-001, D-004, benchmarks |
| SRC-4 | processes/bioethanol-1, chlor-alkali-1, ethylene-1, vcm-1, ethanol-1, polyethylene-1, ethylbenzene-1 (this library) | bioethanol-1's anhydrous ethanol S22 (99.55 wt%, biogenic, its CO2B/CO2 convention); chlor-alkali-1's 50 wt% caustic; ethylene-1's dilution steam generator and propylene refrigeration at 60 % of Carnot; vcm-1's firebox and furnace-air specification; ethanol-1 (synthetic ethanol from fossil ethylene); polyethylene-1 and ethylbenzene-1's ethylene mappings | library, internal | D-003, D-007, D-008, D-010, D-012, D-014 |
| SRC-5 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (core's environment, C. Bell, MIT) | ideal-gas data of process/materials.yaml (`cheme chemistry thermo`: ATcT, CRC, Yaws, Poling et al.); liquid heat capacities (HeatCapacityLiquid: HEOS_FIT, DADGOSTAR_SHAW for acetaldehyde); heats of vaporization (EnthalpyVaporization: HEOS_FIT, DIPPR_PERRY_8E for acetaldehyde); vapour pressures (HEOS_FIT, IAPWS for water, Wagner for acetaldehyde); liquid density of ethanol; IAPWS-95 water vapour pressure (chemicals.iapws) | open-source packages queried 2026-12-03; single values, facts only, with their source; not open data (library ADR 0037); the underlying works were not read here | materials, reactions, scripts/balance.py, D-004 to D-008 |
| SRC-6 | Kochar, N.K., Merims, R., Padia, A.S. (1981) Ethylene from ethanol, Chem. Eng. Prog. 77(6):66-70; Morschbaker, A. (2009) Bio-ethanol based ethylene, Polymer Reviews 49:79-84; Valladares Barrocas, H.V. et al. (2007) Braskem patent; Chematur's brochure | - | not read (licensed, or not found open); cited through SRC-1, SRC-2 and SRC-3 only | leads only |

## D-001 Route and boundary (2026-12-03)

Decision: catalytic dehydration of ethanol over gamma-alumina in **four adiabatic fixed beds in
series**, each fed at 450 degC from a fired heater, with steam dilution (the Halcon SD design
that Chematur offers, SRC-1 section 2.2.1), the same route as the Tier 1 entry. The boundary is
the plant gate: anhydrous bio-ethanol in (D-003), polymer-grade ethylene out as a liquid to
storage, the effluent to the site's biological treatment, the flue gas to the stack. Steam,
power and cooling water are utilities.

Reason: dehydration of ethanol is the route of every bio-ethylene plant the IEA-ETSAP and IRENA
brief lists (SRC-3, Table 1). SRC-1 is the one open source that models the whole plant with its
reactions, conditions and energy (D-004 to D-008), and SRC-2 gives an independent reaction model
of a commercial design for comparison.

Rejected:
- **Isothermal multitubular reactor** (heated by a circulating fluid): SRC-1 (section 2.2.2.2)
  says the heating fluids stop at about 370 degC, which lowers conversion and selectivity, and the
  tube bundle costs more than adiabatic beds. SRC-2's 613 K and 0.48 MPa design is of this
  low-temperature kind; it is used only for comparison (D-004, benchmarks).
- **A fluidised bed**: no open quantified example was found.
- **Integration with the ethanol plant** (feeding the rectifier's hydrous ethanol directly, SRC-2
  section 5.1): it would remove the molecular sieves upstream, but `bioethanol-1` is a separate
  entry whose product is anhydrous (D-003).
- **Venting the stripper's lights** as SRC-1 does (section 2.2.7): a continuous release of
  hydrogen, CO, methane and ethylene to the air is a flammable and toxic vent; here they are fired
  (D-007, D-010).

## D-002 Capacity, product and operating hours (2026-12-03)

Decision: 200 kt/a of polymer-grade ethylene in 8000 h, 25.0 t/h, liquid at 2400 kPa(a) and
251 K from the stripper's bottoms. Product 99.96 mol% ethylene with 0.04 mol% ethane and no CO
or CO2.

Reason: 200 kt/a is the capacity of the largest plant in operation (Braskem, SRC-3) and of SRC-1's
case. 8000 h is ASSUMED (SRC-1's 23.4 t/h for 200 kt/a is about 8540 h). The purity meets SRC-1's
polymer grade (Table 2.3, after Kochar et al.: 99.95 vol% ethylene, 0.05 vol% ethane, 5 vol-ppm
CO, 10 vol-ppm CO2); the ethane fraction is under SRC-1's 0.041 mol% distillate specification
(D-007). The liquid at the column's pressure is the same product state as `ethylene-1`'s
(a cold product at its C2 splitter); vaporising it for a pipeline is outside the boundary.

## D-003 Feeds (2026-12-03)

Decision:
- **Ethanol: bioethanol-1's anhydrous product** (stream S22 there: 99.55 wt% ethanol,
  0.45 wt% water, undenatured), kg for kg. Not `ethanol-1`, which makes synthetic ethanol by
  hydrating fossil ethylene (SRC-4).
- **Caustic soda 50 wt%** from `chlor-alkali-1` (SRC-1 uses 50 wt% NaOH).
- **Natural gas** taken as methane, fossil carbon.

Reason: `bioethanol-1` is the library's only producer of fermentation ethanol, and it makes only
the anhydrous grade; SRC-1's 93 wt% hydrous ethanol is no library product. With an anhydrous
feed the dilution water is set entirely by the steam ratio (D-005), and the water of a hydrous
feed would only replace part of the dilution steam. The upstream molecular sieves that make the
anhydrous grade are bioethanol-1's burden; a plant integrated with its ethanol plant would skip
them (D-001, rejected).

## D-004 Reaction model: SRC-1's eight reactions as conversions on ethanol (2026-12-03)

Decision: R101 converts the ethanol by the eight reactions of SRC-1's Table D1, each as a
conversion on the inlet ethanol (`reactor: conversion`, as SRC-1's own RStoic):
conversion of reaction i = overall conversion 0.995 (SRC-1 section 3.2.2, "approximately 99.5 %")
x the reaction's selectivity of Table D1 (0.988 to ethylene, 0.00052 to diethyl ether, 0.002 to
acetaldehyde, 0.0027 to ethane, 0.0006 to propylene, 0.005 to the C4, 0.00007 to CO with methane
and hydrogen, 0.0011 to CO2 with methane and hydrogen).

Reason and reading:
- The eight selectivities add up to 0.99999, so they are the fractions of the converted ethanol
  that go by each reaction (the Tier 1 entry read them the same way without this check).
- Four of the printed stoichiometries do not balance and are corrected, each marked ASSUMED in
  process/reactions.yaml: ethane (2 ethanol + H2 -> 2 ethane + 2 water is short of hydrogen; one
  H2 per ethanol taken), propylene (three ethanol give two propylene, not one), the C4 (named
  butadiene, but its stoichiometry and SRC-1's text, section 2.2.2.1, are butene: 1-butene taken)
  and CO2 (two H2, not one).
- The selectivity to ethylene, 98.8 % of the converted ethanol (equal on the carbon basis, two
  carbon atoms each), sits inside SRC-1's literature range of 94.5 to 99 % and above SRC-2's
  96.50 % carbon selectivity at full conversion (Table 4, a design at 613 K and 0.48 MPa with
  2.40 % to butenes and 0.25 % to coke) and SRC-3's 97 % at 99 % conversion (citing Chematur).
  The ethanol use is therefore at the low end of the open figures (benchmarks).
- The recycled process water returns 0.4 % of the reactor's ethanol, its acetaldehyde and diethyl
  ether to the reactor (D-007). The conversions act on the inlet ethanol, so the recycled ethanol
  converts like the fresh; the recycled acetaldehyde and ether pass unreacted (no reaction of
  theirs is modelled; over alumina the ether would in fact give ethylene, SRC-1 section 2.2.2.1),
  which slightly overstates them in the loop.

Result: 1.682 kg of ethanol (1.689 kg of the 99.55 wt% feed) per kg of ethylene, a molar yield
of 97.6 % on the fresh ethanol. SRC-1's own simulated flows give 0.57 kg of ethylene per kg of
ethanol (Table 4.4), 1.743 t/t on its water-free basis, which its reaction table alone does not
reach (1.686 t/t at its 99.1 % recovery); SRC-1 does not explain the 3.4 % difference. The Tier 1
dataset took the simulated 1.743 and sent the difference to the effluent as ethanol; this entry
follows the reaction table, which closes the balance (D-013).

Heats of reaction: from the ideal-gas data of process/materials.yaml, +45.3 kJ/mol for the main
reaction at 298.15 K (SRC-3: a minimum of 1.6 GJ per t of ethylene; 45.3 / 28.053 = 1.615 GJ/t).

## D-005 Reactor and its feed (2026-12-03)

Decision:
- Feed S6: the ethanol vapour with **1 kg of dilution steam per kg of ethanol** (the spec
  dilution), 723.15 K and 1140 kPa(a) into the first bed (SRC-1: 450 degC, 11.4 bar, steam 1:1 by
  weight). SRC-1's 1:1 is on its 93 wt% hydrous feed; taken here per kg of ethanol of the
  anhydrous feed (ASSUMED), which gives 2.56 mol of water per mol of ethanol at the inlet.
- **The four beds and their three interheater coils are one step**, R101: the effluent of the
  last bed S7 at 701.15 K, SRC-1's 428 degC "reactor effluent" to the feed-effluent exchanger
  (section 4.2.2), and 950 kPa(a) (190 kPa over the beds and coils, ASSUMED). Core writes R101's
  conversion duty, 10.35 MW: the heat the interheater coils of F-101 put into the beds (L-1).
- The catalyst is not sized from kinetics: SRC-1 takes a space velocity of 0.5 on a water-free
  basis without units; read as an LHSV in 1/h of the liquid ethanol, about 107 m3 over the four
  beds (ASSUMED reading, equipment list).

Reason: SRC-1 models the beds with an RPlug and only the main reaction's kinetics (Stauffer et
al. 1962) for each bed's temperature drop, and reports neither the per-bed conversions nor the
interheater duties; one lumped step with its sourced inlet and outlet temperatures gives the
total heat to the beds without inventing a temperature profile. Steam dilution raises the
selectivity above 375 degC, carries the heat and slows coking (SRC-1 section 2.2.2.3), at the
cost of the dilution steam (D-007, D-008).

## D-006 Quench, compression, caustic wash and drying (2026-12-03)

Decision:
- **T-201 quenches at the reactor's pressure**, 920 kPa(a), with circulating water cooled on
  cooling water: the gas leaves at 313 K saturated with water, the net water (reaction and
  dilution water with the dissolved oxygenates and 0.2 % of the ethylene) at 363 K. The splits
  are ASSUMED from the components' volatility over dilute water at 313 K: 0.24 % of the water
  (saturation: 7.4 kPa over 900 kPa, about 0.8 mol% of the gas), 3 % of the ethanol, 25 % of the
  acetaldehyde and 70 % of the diethyl ether to the gas; the hydrocarbons, CO, CO2 and hydrogen all
  to the gas.
- **K-201: two intercooled stages** from 900 to 2800 kPa(a) at SRC-1's 72 % isentropic
  efficiency; V-201 knocks out the condensate (two thirds of the gas's water, with ethanol and a
  little acetaldehyde, ASSUMED by saturation at 2780 kPa(a) and 313 K) to the process water.
- **T-202 caustic tower**: CO2 + 2 NaOH -> Na2CO3 + H2O, all the CO2 absorbed (the product's limit
  is 10 vol-ppm), 50 wt% caustic at 2.1 mol NaOH per mol CO2 (5 % excess, ASSUMED; SRC-1 varies its
  NaOH for the limit and gives no flow). The spent caustic takes the caustic's and the reaction's
  water, 90 % of the gas's ethanol and half of its acetaldehyde (ASSUMED), and goes to the
  effluent. The water wash and the caustic circulation are not modelled (no net exchange). The
  heat of absorption, about 35 kW, is not counted (R202 adiabatic, process/simulation.yaml).
- **A-203 dryers**: 3A molecular sieve, all the water removed and desorbed by heated regeneration
  gas, condensed and sent to the effluent; the regeneration gas itself is returned to the
  compressor suction (not modelled).

Reason: SRC-1 quenches at atmospheric pressure and compresses from about 1 bar to 27 bar in three
stages; quenching at the reactor's pressure keeps that pressure and needs an overall compression
ratio of 3.1 instead of 27. An ideal-gas estimate (our arithmetic, 72 % isentropic, three stages
of ratio 3) gives about 3.3 MW for SRC-1's arrangement at this plant's gas flow, against 1.20 MW
here. Rejected: SRC-1's atmospheric quench (more power, no benefit found in the source); a single
compressor stage (a discharge near 400 K wet with oxygenates; two stages keep it at 361 K).

Operability: acetaldehyde in the caustic tower condenses under alkaline conditions to polymers
("red oil") that foul the tower; a real design limits the acetaldehyde reaching it or washes
with water first. Not modelled.

## D-007 Cold section, process water and dilution steam (2026-12-03)

Decision:
- **C-301 (C2 splitter) and C-302 (stripper) are one component split** with three outlets
  (L-4): 99.0 % of the ethylene and 14 % of the ethane to the product (the stripper's bottoms),
  hydrogen, CO, methane and 0.1 % of the ethylene to the lights, every heavier component to the
  bottoms. SRC-1 specifies 99.1 % mass recovery of ethylene in the C2 splitter (section 3.2.7);
  the 0.1 % to the lights is ASSUMED, so the product recovery is 99.0 %. The product holds 0.039
  mol% ethane, under SRC-1's 0.041 mol%.
- **The joint condenser at 248 K** (SRC-1: -25 degC, 24.5 bar; here 2400 kPa(a) at the top)
  condenses (R + 1) times the product's ethylene, R = 3.20, the reflux ratio that SRC-1's 8.5 MW
  for its 23 415 kg/h implies on thermo's heat of vaporization at 248 K (our arithmetic). The
  reboilers close the column's balance (6.93 MW) and are heated by the condensing propylene
  refrigerant (K-501, D-008).
- **The process water is recycled as dilution steam**: the quench water and the knock-out
  condensate are split (X401); 72 % is evaporated in the dilution steam generator E-401 on MP
  steam to 470 K at 1400 kPa(a), with the dissolved ethanol, acetaldehyde, ether and ethylene,
  back to the reactor (tear S24); the purge, 28 %, the spec dilution's result, which is the net
  water the reaction makes, goes to the stripper C-401.
- **C-401 strips the purge** to about 1.4 ppm(mol) of ethanol with a boil-up of 0.25 mol per mol of
  feed (ASSUMED, about 1.7 times the minimum for ethanol's volatility over dilute water); its wet
  overhead (organics with 1 % of the water) is fired on its own burner of F-101 (D-010), its
  bottoms are cooled and go to the effluent.
- **The fuel gas**: the bottoms (ethane, propylene, butenes, ether, acetaldehyde and 0.9 % of
  the ethylene) are vaporised on LP steam (E-601) and join the lights and the natural gas in the
  fuel gas header (D-010).

Reason: recycling the process water as dilution steam, as steam crackers do (`ethylene-1`),
avoids buying 1.7 t of steam per t of ethylene and sending it all to treatment, which the Tier 1
dataset and SRC-1 do. It returns the unconverted ethanol to the reactor. The purge and its
stripper keep the effluent nearly free of organics and the recycled organics bounded.
Rejected: fresh dilution steam (above); stripping the whole process water before the generator
(four times the stripper's duty for a small gain in the loop's purity).

## D-008 Heat and power: every energy flow (2026-12-03)

Decision (duties from scripts/balance.py on the enthalpy basis of its docstring; Q4 is core's):

| use | where | MW | per t of ethylene |
|---|---|---|---|
| dilution steam generator E-401 (MP steam) | Q14 | 29.21 | 1.17 MWh |
| ethanol vaporiser E-101 (MP steam) | Q1 | 9.31 | 0.37 MWh |
| dryers' regeneration (MP steam) | Q8 | 0.15 | 0.006 MWh |
| bottoms vaporiser E-601 (LP steam) | Q19 | 0.05 | 0.002 MWh |
| fired heater: feed coil and interheaters (absorbed) | Q3, Q4 | 2.85 + 10.35 | 0.53 MWh |
| feed-effluent exchanger E-102 (internal) | Q2 | 10.66 | - |
| ethanol preheater E-103 on the effluent (internal) | Q18 | 4.43 | - |
| stripper reboiler E-104 on the effluent (internal) | Q15 | 3.06 | - |
| refrigeration K-501 (power), COP 2.08 | P3 | 4.90 | 196 kWh |
| product gas compressor K-201 (power) | P2 | 1.20 | 48 kWh |
| pumps (power) | P1, P4 | 0.20 | 8 kWh |
| cooling water: quench, coolers, condensers | Q5 to Q17 | 49.13 | 1.97 MWh |

- Utilities: MP steam 1800 kPa(a) and LP steam 450 kPa(a) (saturated), cooling water 298 to 308 K,
  electricity; ASSUMED levels.
- Heat integration taken: E-102 (feed against the effluent, 30 K at the hot end; SRC-1 proposes
  it), E-103 (the liquid ethanol to 418 K) and E-104 (the stripper's reboiler) on the effluent
  above and just below its dew point (about 440 K).
- Refrigeration: one propylene level evaporating at 243 K and condensing at 313 K, COP at 60 % of
  Carnot's (as `ethylene-1`), 2.08; the feed chiller is counted at the same level (conservative).
  Keep this cycle inside the plant. P3 already contributes 196 of the 252 kWh/t of electricity
  and Q13 rejects the condenser heat to cooling water. Buying cold would count both twice.
- The plant's energy balance closes within 0.44 % (scripts/balance.py, formation-enthalpy basis);
  the rest is the pump work and motor losses that are not traced into the streams.

Not taken, and why the heat use is high: the dilution steam is more than half of the plant's
heat (29.2 of 53 MW of steam and fired fuel). It must
be raised at the reactor's pressure (465 K), above the effluent's dew point, so the effluent's
latent heat (most of the 36.2 MW the quench rejects) cannot raise it. SRC-1's pinch analysis
(section 4.2.2) also leaves its 25.1 MW of dilution steam outside and finds 25.6 MW of LP steam
that the effluent could raise; with ΔTmin 10 K its effluent also covers the vaporisation of the
93 wt% feed, which here (anhydrous ethanol boiling at 436 K at 1400 kPa(a), the effluent condensing
from about 440 K) is too close and stays on MP steam. Raising LP steam for export was rejected
here: it would make a co-product that needs an allocation, for no user inside the boundary.

## D-009 Hazards and operability (2026-12-03)

- **Flammable gases and liquids** throughout: ethylene (the product, also as a refrigerated
  liquid), ethanol, diethyl ether (very volatile, forms peroxides on storage), acetaldehyde (very
  volatile; IARC group 2B) and the lights with hydrogen and CO (toxic). No stream is vented to the
  atmosphere in normal operation: the stripper's lights, the column bottoms and the stripped
  organics are fired (D-007), the dryers' regeneration gas is returned to the process; relief
  devices discharge to a flare outside the boundary. A plant that vents the lights, as SRC-1
  does, releases a flammable and toxic gas.
- **Fired heater**: a coil or interheater tube rupture puts hot ethanol, ethylene and steam into
  the firebox; the burners need flame supervision and a purge before light-off; the wet
  stripper overhead has its own burner so that no water condenses in the fuel gas header.
- **Reactor**: the dehydration is endothermic, so the beds cannot run away; too low an inlet
  temperature shifts the products to diethyl ether (SRC-1 section 2.2.2.1). The coke burn-off
  admits air into beds that held hydrocarbons: they must be purged with steam (or nitrogen)
  before air is admitted, and the burn-off temperature limited (not modelled, D-011).
- **Caustic soda** 50 wt%: corrosive; the spent caustic with acetaldehyde condensation products.
- **Cold section** at 243 to 253 K in operation, but the minimum design metal temperature is set
  by autorefrigeration: liquid ethylene (the product at 2400 kPa(a) and 251 K) or the liquid
  propylene refrigerant that is depressurised on a leak or blowdown cools to its atmospheric
  boiling point (about 169 K for ethylene, about 226 K for propylene; thermo 0.6.1), so brittle
  fracture of carbon steel is the hazard: low-temperature carbon steel or stainless steel for the
  C2 section and its blowdown lines, the material chosen for the depressurised temperature. The
  propylene refrigerant inventory is flammable.
- **Quench and process water** carry ethanol and acetaldehyde: the stripper keeps them out of
  the effluent.
No HAZOP at this stage.

## D-010 Fired heater, fuel and flue gas (2026-12-03)

Decision: F-101's firebox H101 burns the fuel gas (C2-splitter lights and vaporised bottoms with
natural gas, S34) and, on its own burner, the stripper overhead S29, with air: every fuel burns
completely (conversion 1, ASSUMED), the air is set for 2.5 mol% O2 in the wet flue gas (about 3 %
dry, the spec air, as vcm-1's furnace), the flue gas leaves at 433 K after the convection section
and an air preheater (ASSUMED), and 2 % of the fuels' LHV is lost through the casing (ASSUMED).
The natural gas S33 is what closes the firebox's balance against the absorbed 13.2 MW
(scripts/balance.py, L-3): 491.9 kg/h, 6.84 MW (LHV), beside 7.51 MW of fired by-products. The
efficiency is 92 % on the LHV; SRC-1 assumes 80 % on the HHV basis of its fuels, about 89 % on the
LHV for methane.

Reason: firing the by-products is what SRC-1 and SRC-2 do with the column bottoms; the lights and
the stripped organics are added (D-001, D-007). Rejected: a flare for the lights (loses their
heat), selling the C4 cut (2.3 kmol/h, too small to recover).

## D-011 Preliminary gate-to-gate LCI (2026-12-03)

Decision: `cheme assess lca --write` generates lca/dataset.yaml from the flowsheet (Tier 2).
- **Linked** (lca/mappings.yaml): the ethanol to `bioethanol-1` (anhydrous, kg for kg), the
  caustic to `chlor-alkali-1` (per kg of 50 wt% solution), the natural gas by mass to the shared
  entry, the MP and LP steam as heat delivered (kWh). Electricity, cooling water and the effluent
  through the shared lci/mappings.yaml.
- **Emissions**: the stack's fossil CO2 (from the natural gas) and biogenic CO2 (from the fired
  by-products) as separate elementary flows (D-012).
- **Declared exclusions** (`emission_exclusions`): the furnace's NOx, CO and unburnt
  hydrocarbons; fugitive losses; the coke burn-off and the dryers' regeneration vents; storage.
- **Cut-offs with their amounts**: the alumina catalyst (about 36 t/a, 0.18 g per kg, ASSUMED
  volume, density and two-year life), the molecular sieve (about 4 t/a), the coke burn-off's heat
  and air (not quantified by any source read), the caustic tower's wash water (no net amount).
- **No allocation**: ethylene is the only product (the by-products are fired inside the plant).

## D-012 Carbon by origin (2026-12-03)

Decision: the ethanol's carbon is biogenic (`carbon_accounting.content`: feed:ETF 1.0, from
bioethanol-1, whose ethanol carries the corn's starch carbon), so is the ethylene's (every carbon
atom comes from the ethanol). The flowsheet keeps the origins apart as components, as
bioethanol-1 does: CO2B and CH4B are the CO2 and methane of the ethanol's carbon (the reactions'
by-products and the fired organics), CO2 and CH4 the natural gas and its flue-gas CO2. Per kg of
ethylene the stack emits 53.9 g of fossil and 71.8 g of biogenic CO2; the CO2 of the reaction
(1.0 kmol/h) leaves as sodium carbonate in the effluent. The tool's `cheme.lca-carbon-origin`
warning (the emissions' origins differ from the pool's share) is the expected consequence of
declaring the physical split, as in bioethanol-1.

## D-013 The Tier 1 dataset and what changed (2026-12-03)

Decision: `lca/datasets/bio-ethylene-ethanol-dehydration.yaml` (Tier 1, hand-written after SRC-1)
is removed; the generated lca/dataset.yaml of this entry replaces it as the product of the same
plant (the same product, so no coverage is lost). Its sources are SRC-1 to SRC-3 above.

| per t of ethylene | Tier 1 (removed) | Tier 2 (this entry) | why |
|---|---|---|---|
| ethanol (as ethanol) | 1743 kg, hydrous 93 wt% bought, unlinked | 1682 kg, anhydrous, linked to bioethanol-1 | the reaction table instead of SRC-1's simulated yield (D-004) |
| dilution steam | 1874 kg bought, all to the effluent | raised from the recycled process water: 1.17 MWh of MP steam | D-007 |
| ethanol vaporisation | in the furnace (SRC-1's pinch target) | 0.37 MWh of MP steam | D-008 |
| fired heat / natural gas | 543 kWh absorbed (SRC-1's 15.9 MW HHV at 80 %) | 0.27 MWh LHV of natural gas, 19.7 kg | the flowsheet's absorbed duty, 92 % efficiency (D-010) |
| electricity | 188 kWh, no refrigeration power | 252 kWh, 196 kWh of it the refrigeration | D-006, D-008 |
| refrigeration (-25 degC) | 363 kWh of cold, a gap | in the electricity | D-008 |
| caustic 50 wt% | 6.4 kg | 6.7 kg (5 % excess) | D-006 |
| effluent | water and ethanol, gaps for the ethanol and spent caustic | 664 kg to treatment, organics stripped | D-007 |
| direct CO2 | 63 kg biogenic | 72 kg biogenic, 54 kg fossil | the natural gas is now burnt in the foreground (D-012) |

The removed dataset's registry exemption (`bio-ethylene-1/feed:O2`, combustion oxygen) goes from
tests/test_registry_coverage.py: the combustion air is now named under `chemistry` (feed:AIR).

## D-014 Consumers and linking (2026-12-03)

A grep of `processes/*/lca/mappings.yaml` for the ethylene producers finds the consumers:
`acetaldehyde-1`, `ethanol-1`, `ethylene-glycol-1`, `polyethylene-1`, `vinyl-acetate-1` and
`vcm-1` pin `ethylene-1` (fossil polymer-grade ethylene from a steam cracker), and
`ethylbenzene-1` leaves its supplier open (`atlas: false`, naming both producers as candidates). None asks for bio-ethylene,
so none is relinked here: a bio-based polyethylene or ethylene glycol entry would be this
product's consumer. An unpinned consumer added later would get this biogenic ethylene by
default (the build takes the first producer by process id, `bio-ethylene-1` before
`ethylene-1`), so a new ethylene consumer should pin its supplier.

## D-015 Benchmarks (2026-12-03)

The three KPIs of `benchmarks/bio-based-chemicals.yaml` (SRC-2's Table 10) are re-bound to this
dataset's keys:
- `bioethylene-specific-ethanol`: 1.682 t/t, **1.4 % below** SRC-2's 1.706 to 1.715: SRC-1's
  98.8 % selectivity against SRC-2's 96.5 % carbon selectivity (D-004). SRC-3's 1.74 t/t of hydrous
  ethanol stays unbound (its water content is not stated).
- `bioethylene-specific-electricity`: 252 kWh/t, **29 % below** SRC-2's 353 to 397: SRC-2's
  reactor runs at 0.48 MPa, so its product gas needs more compression before its cryogenic
  separation, and its cases 3 and 4 may include more than the dehydration (benchmark file header).
  The cooling water's pumping power is in the cooling-water exchange (shared mapping), not in
  this electricity (SRC-1 counts 1.0 MWel for it).
- `bioethylene-external-fuel`: 303 kWh/t (the natural gas at methane's HHV, 55.5 MJ/kg), **far
  below** SRC-2's 706 to 728, and not comparable alone: SRC-2's plant takes no steam and raises
  all its heat with natural gas, while this plant takes 1.55 MWh/t of MP steam (the dilution
  steam and the ethanol vaporiser). Counting that steam at a boiler efficiency of 90 % on the HHV
  (ASSUMED), the plant's heat would be about 2.0 MWh/t, about 2.8 times SRC-2's: SRC-1's adiabatic
  design dilutes with 2.56 mol of water per mol of ethanol, SRC-2's with 1. SRC-1's own stand-alone
  figures (15.9 MW of fuel and 25.1 MW of dilution steam for 23.4 t/h) are close: 1.75 MWh/t of fuel (HHV) and dilution steam, against this plant's 1.85 MWh/t of natural
  gas (HHV) and MP steam heat, 6 % more (our arithmetic).

## Method and dependency table

| value | from | changes when |
|---|---|---|
| S1, S15, S35, X401's purge and every flow and composition but the feeds' | propagate: four specs, R101, R202, H101, separators, tear S24 | reactions.yaml, the splits, the targets |
| Q4 | propagate: conversion-step duty | the heats of reaction (ideal-gas data), the temperatures of S6 and S7 |
| Q1 to Q3, Q5 to Q19, P1 to P4, S33, the temperatures of S2, S4, S8, S11, S26, S32, S34, S38, S40 | scripts/balance.py | any stream (rerun the script after propagate, write its values, then propagate again for S35) |
| LCA outputs | cheme assess lca --write | the flowsheet or lca.yaml |

## Core features used (core 1.13.0)

- `specs:` with four design specifications: a feed's flow for an annual product, a split's
  fraction for a mass ratio between two streams, a feed's flow for a molar ratio between two
  streams and for a mole fraction (ADR 0070)
- `tears:` on the dilution steam, converged with the specifications (ADR 0060)
- `reactor: conversion` with eight parallel reactions on one key and its duty on the elements
  basis (ADR 0059); conversion steps for the caustic tower and the firebox (eleven combustion
  reactions)
- `recovery:` component separators on six steps, one with three outlets

## Core limits hit (each a candidate core issue)

- **L-1** The four adiabatic beds and three interheaters are one conversion step: SRC-1 gives
  neither per-bed conversions nor a full rate law, so a chain of `pfr` beds cannot be specified;
  the step's duty is the interheaters' total. A modelling limit of the source more than of core.
- **L-2** No property package covers ethanol, water and the light hydrocarbons with oxygenates:
  the latent and sensible heats, the effluent's condensation and the column duties stay in the
  script (thermo 0.6.1, IAPWS-95 for the water's saturation).
- **L-3** No design specification on an energy target: the natural gas comes from the script, and
  the script and propagate are iterated until they agree. This is core#409 (opened for vcm-1);
  commented with this case.
- **L-4** No column model: C-301/C-302 and C-401 are component splits, their duties from the script
  at a reflux taken from SRC-1 or an ASSUMED boil-up (core#400, open).
- **L-5** The outlet temperatures of the adiabatic mixers are not derived by propagate (core#399,
  open).

## Open inputs

- Per-bed conversions and temperatures, and the catalyst's volume, life and regeneration cycle
  (D-005, SRC-6).
- A plant's consumptions (steam, fuel, power) for the benchmarks; the steam ratio of an industrial
  plant on anhydrous feed (D-005).
- The splits of the quench, the knock-out and the caustic tower against a flash with an activity
  model; the fate of acetaldehyde in the caustic tower (D-006).
- Heat integration of the ethanol vaporiser with the effluent at another pressure profile (D-008).
- Furnace emission factors for this fuel gas (D-010).
