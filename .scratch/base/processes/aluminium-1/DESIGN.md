# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes. The numbers
live in `process/*.yaml` and `lca/lca.yaml`; this file gives the reasons. Issue #658 upgraded the
Tier 1 manifest-only entry in place to this concept-stage Tier 2 entry (D-011).

Status: concept stage, unreviewed. Core v1.13.0.

Per t of tapped metal unless said otherwise; the LCI is per kg of ingot (1 kg of ingot = 1.0155 kg
of tapped metal, D-009).

## Source register

Facts and numbers only, in our own words; no table, figure or passage is copied (library
CLAUDE.md).

| id | source | what is used | status | used in |
|---|---|---|---|---|
| SRC-1 | Cusano, G., Rodrigo Gonzalo, M., Farrell, F., Remus, R., Roudier, S., Delgado Sancho, L. (2017) Best Available Techniques (BAT) Reference Document for the Non-Ferrous Metals Industries (NFM BREF), JRC EUR 28648 EN, doi:10.2760/8224, https://eippcb.jrc.ec.europa.eu/sites/default/files/2020-01/JRC107041_NFM_bref2017.pdf | 4.1.2 (prebaked anodes: coke with 13-18 % pitch, baked at 1100 C, 5-10 % weight loss, packing coke 12-18 kg/t anode; butts 20 % of the anode, changed at about 80 % consumed); 4.1.3 (alumina in molten cryolite at approximately 960 C; 2-6 % alumina in the bath; AlF3 neutralises the soda of the alumina; anode effect below 1-2 % alumina; tapping by vacuum siphon; PFPB 90 % of EU capacity, Table 4.2; dry alumina scrubbers, fluorinated alumina back to the cells; cathode life four to eight years); 4.1.3.1 (holding furnaces, fluxing, degassing, dross, casting); 4.2.2.1 (anode production 2000-2400 MJ fuel and about 12-18 kg packing coke per t of anode); 4.2.3.1 and Table 4.9 (prebake: alumina 1910-1960, net anodes 410-450, AlF3 13-30 kg/t; cathode life 5-8 years; amperage 90-360 kA; specific energy consumption for electrolysis 13.2-15.0 kWh/kg; total electrical power 13.6-15.7 kWh/kg including rectifier loss, pollution control and auxiliaries); Table 4.10 (dross 10-50 kg/t, fluxes 0-1.5, gases 0-0.04 kg/t, water 200-10 000 kg/t, casthouse energy 300-2500 MJ/t excluding remelting, homogenisation 500-1200 MJ/t); 4.2.3.2 (cell gas extraction 80 000-120 000 Nm3/t; CO and CO2 accounted as CO2); 4.2.3.2.1 (PFPB hooding efficiency 95-98.5 %, > 99 % with boosted suction); 4.2.3.2.2 (total fluoride from the pots 20-50 kg/t, 50-80 % gaseous HF formed from AlF3 and cryolite with the hydrogen of the alumina's water, the anodes and the air; capture > 98 % and dry scrubbing 99.8-99.9 % give 0.06-0.3 kg F/t at the stack; gaseous fluoride 0.4-0.8 and total 0.46-1.1 kg/t stack and roof without boosted suction; excess cryolite sold as excess bath; AlF3 excess 10-13 %); 4.2.3.2.3 (CF4:C2F6 about 10:1; cell voltage 4-5 V rising to 8-50 V in an anode effect; < 0.1-0.5 anode effects per pot-day of 0.5-2 min, 0.01-0.1 kg PFC/t); 4.2.3.2.5 (anode sulfur 1 to over 3.5 %, SO2 10-25 kg/t at 0.43 t anode per t; COS 10-20 % of the sulfur); 4.2.3.2.6 (dust 150-500 mg/Nm3 in the process gas before and 1-20 mg/Nm3 after abatement); 4.2.3.2.8 (NOx 0.1-0.2 kg NO2/t at two prebake plants); 4.2.3.2.9 (CO from the back reaction, 100-150 kg/t before re-oxidation); 4.2.3.2.10 (0.43 t anodes per t, 1.4-1.7 t CO2/t; secondary reaction with air); Tables 4.11 and 4.13 (casthouse dust 0.01-0.1, NOx < 0.1-0.4 kg/t; prebake roof and stack: total fluoride 0.46-1.1, dust 0.6-1.7, SO2 10-25 kg/t); 4.2.3.3 (about 1 m3 of water discharged per t with dry scrubbers; run-off < 0.03 kg/t suspended solids, < 0.02 kg/t dissolved fluoride); 4.2.3.4.1 (SPL 20-50 kg/t at a cathode life of 5-8 years; Table 4.17 composition; soluble fluoride and cyanide; wetting gives an alkaline leachate and minor NH3 and flammable gases; reuse and treatment routes); 4.2.3.4.2 (dross 15-30 kg/t with 30-80 % Al, cooled under inert gas); Table 4.19 (other wastes) | read (chapter 4 text of the JRC PDF, 2026-12-03); EU publication, reuse authorised with acknowledgement; facts only | D-001 to D-013 |
| SRC-2 | US DOE Industrial Technologies Program (2007) U.S. Energy Requirements for Aluminum Production: Historical Perspective, Theoretical Limits and Current Practices, https://www.energy.gov/sites/prod/files/2013/11/f4/al_theoretical.pdf | 5.2 (US production at about 95 percent current efficiency); Table 5.1 (typical 1999 cell: 300-325 kA, 12.9-13.5 DC kWh/kg, 0.8-0.85 A/cm2, net carbon 0.43 kg/kg); 5.3 (2980 Ah/kg; theoretical minimum with alumina and carbon at 25 C and metal at 960 C 5.99 kWh/kg: 5.11 for the free energy, 0.49 to hold the temperature, 0.39 for the molten metal; 6.16 with the CO2 at 960 C); 5.3.1 (net reaction 2Al2O3 + 3C -> 4Al + 3CO2; current efficiency lost to 2Al + 3CO2 -> Al2O3 + 3CO and less to CO2 + C -> 2CO; state-of-the-art cells above 96 % and below 13.0 kWh/kg); 5.4.1 (950-980 C; 60 to more than 500 kA; metal about 99.7 % Al; about 0.45 kg of anode per kg Al; rectifiers about 700 V(dc), about 4.6 V per cell, 150-180 cells per line); 5.4.2 (cell reaction voltage 1.2 V at 960 C); 5.6 (a modern cell defined at 4.6 V(dc) and 95 percent current efficiency); sections 6 and 7 (inert anodes, wetted cathodes, carbothermic and kaolinite reduction) | read (2026-12-03); US government work, public domain | D-001, D-006, D-008, D-009 |
| SRC-3 | IPCC (2006) 2006 IPCC Guidelines for National Greenhouse Gas Inventories, Vol. 3, ch. 4, section 4.4, https://www.ipcc-nggip.iges.or.jp/public/2006gl/pdf/3_Volume3/V3_4_Ch4_Metal_Industry.pdf | Equation 4.21 (anode CO2), Table 4.10 (Tier 1 prebake 1.6 t CO2/t +/- 10 %, with baking), Table 4.11 (anode sulfur default 2 wt%, ash 0.4 wt%), Equation 4.26 and Table 4.16 (CWPB, point feed included: slope 0.143 kg CF4/t per AE-minute per cell-day, C2F6/CF4 0.121) | read for the Tier 1 entry (2026-11-05), not re-read here (the download was refused this session) | D-005, D-006, D-012 |
| SRC-4 | `chemicals` 1.5.2 (Caleb Bell, MIT), queried | formation enthalpies at 298.15 K: Al2O3(s) -1675.7, AlF3(s) -1510.4 kJ/mol (CRC); CO2 -393.474, CO -110.525, CF4 -933.38, C2F6 -1350.5, HF -272.711, H2O(g) -241.822 kJ/mol (ATcT); SO2(g) -296.8 kJ/mol (CRC); identities of CF4, C2F6 and cryolite | queried 2026-12-03; single facts (library ADR 0037) | process/reactions.yaml, D-006 |
| SRC-5 | processes/alumina-1 (this library) | product ALU: 99.0 wt% Al2O3, 0.4 % Na2O, 0.6 % water | library | D-003, D-007 |
| SRC-6 | processes/aluminium-1 at c0df0b04 (the Tier 1 entry) | its dataset `aluminium-prebake-electrolysis`: the BREF and IPCC parameters, the model anode C130S, the elementary-flow identities of CF4, C2F6 and HF | library | D-005, D-011 |

The International Aluminium Institute's energy-intensity statistics page could not be read (its
figures load dynamically); no IAI value is used.

## D-001 Route and boundary (2026-12-03)

Decision: primary aluminium by **Hall-Heroult electrolysis in point-feed prebake (PFPB) cells**,
as SRC-1 (4.1.3) and SRC-2 (5.4) describe it: alumina dissolved in a cryolite bath at about
960 C, prebaked carbon anodes, one potline of cells in series fed by transformer-rectifiers; the
pot gas captured by the cell hoods and cleaned in a fume treatment centre (FTC) by dry alumina
scrubbing and bag filters, the fluorinated alumina fed to the cells; the tapped metal held in
gas-fired furnaces, skimmed and cast to unalloyed ingot. Boundary: alumina, net anodes and
aluminium fluoride at the gate to ingot in store; the anode plant is outside (D-003).

Reason: Hall-Heroult is the only industrial route to primary aluminium (SRC-3, 4.4.1); PFPB is
about 90 % of EU capacity and every EU plant uses point feeding (SRC-1, Table 4.2 and 4.2.3.2.1).
The casthouse is in scope because the primary product that leaves a smelter is cast metal, and
the BREF gives its consumptions (Table 4.10).

Rejected: Soederberg cells (10 % of EU capacity, higher emissions, SRC-1); side- and
centre-worked prebake (no longer operated in Europe, SRC-1, Table 4.2); inert anodes, wetted
drained cathodes, carbothermic and kaolinite (chloride) reduction (development routes, SRC-2,
sections 6 and 7); remelting of scrap (secondary aluminium, another product route). Wet
scrubbing of the pot gas for SO2 (used in Norway and Sweden, SRC-1 4.2.3.2.2) and boosted
suction are left out: the base case is the BREF's Table 4.13 plant.

## D-002 Capacity and basis (2026-12-03)

Decision: one potline of 160 cells at 350 kA, 17 853 kg/h of tapped metal and 17 580 kg/h of
ingot, 8760 h/a (about 156 kt/a tapped, 154 kt/a of ingot). ASSUMED normalisation basis: 350 kA
is inside the BREF's 90-360 kA (Table 4.9) and SRC-2's 60 to more than 500 kA; 160 cells at
4.30 V make about 690 V DC, the order of SRC-2's "about 700 V(dc)" and 150-180 cells per line
(5.4.1). Potlines run without stopping, so 8760 h. The rate specification fixes the metal at the
cell's Faraday rate (D-006).

## D-003 Feeds and what is bought in (2026-12-03)

Decision:
- **Alumina** from alumina-1 (its product: 99.0 wt% Al2O3, 0.4 % Na2O, 0.6 % water, SRC-5), 1935
  kg/t, the middle of the BREF's 1910-1960 kg/t (Table 4.9), 4.5 kg per kg of net anode in the
  rate specification. Its other impurities (Fe, Si, Ca, Ga) are not counted (L-1).
- **Prebaked anodes bought in, net.** 430 kg/t, the middle of the BREF's 410-450 (Table 4.9;
  SRC-2 Table 5.1 gives 0.43 kg C per kg). The anode plant (green paste from calcined petroleum
  coke, 13-18 % coal-tar pitch and cleaned butts; baking at 1100 C in ring furnaces; SRC-1 4.1.2)
  is **outside the boundary**: the library has no petroleum coke calciner, pitch or anode plant to
  build it on, and an anode plant is a process of its own (often a separate site). The butts (20 %
  of the anode, SRC-1) go back to the supplier, so only the net consumption enters. The anode is a
  reported LCI gap whose `missing:` text gives what an anode entry must hold (SRC-1 4.2.2.1:
  2000-2400 MJ of fuel and 12-18 kg of packing coke per t of anode) (D-010).
- **Aluminium fluoride** 21.5 kg/t, the middle of 13-30 (Table 4.9), bought in; hydrogen-fluoride-1
  makes the HF from which it is made, but no AlF3 entry exists (an LCI gap).
- **Hood air** 100 000 Nm3/t, the middle of the BREF's 80 000-120 000 Nm3/t of cell gas
  extraction (4.2.3.2); free. Pot room ventilation air (5-15 times more, SRC-1 4.2.3.1) is not a
  stream: it only dilutes the roof emissions.

Rejected: an anode plant in scope (no library feedstocks for it, and the BREF gives its energy
but not a complete inventory); an estimate proxy for the anode from shared coke entries (calcined
petroleum coke is not metallurgical coke, and the baking would be missing).

## D-004 How the flowsheet carries the chemistry (2026-12-03)

Decision: an inventory basis (process/materials.yaml): the bath as AlF3, cryolite (Na3AlF6) and
Al2O3; the anode as carbon with 2.01 wt% sulfur; the alumina's water as a component of its own
(LOI) so that the bag filter can return it with the alumina; dust and particulate fluoride as the
bath's own Al2O3, AlF3 and cryolite carried into the pot gas. Steps:

- EL201, the cells: CELL, BACK, PFC4 and PFC6 as conversions of the anode carbon (D-006);
- R201, under the hoods: air burn and carboxy reaction of the anode, the anode sulfur to SO2, the
  bath's hydrolysis to HF, the rest of the alumina's water released, the soda to cryolite
  (D-005, D-007), with the hood air;
- R202: CO burnt to CO2 in the hood space and duct;
- V201: tapping and gas off-take (component separator: metal, gases, bath);
- SP201: bath fume into the pot gas, the rest withdrawn (BATHX);
- M202, SP202: pot gas with fume; 2 % to the roof;
- A301, F301, K301: dry scrubber, bag filter, fans and stack;
- H301, D301, C301: holding furnace (dross), skimming, DC casting.

Reason: core has no melt model, and the sources give their figures per t of metal; a balance of
neutral compounds carries every element and closes the fluorine balance that the Tier 1 dataset
left open (D-007).

## D-005 Anode carbon, sulfur and CO (2026-12-03)

Decision: 430 kg of anode per t, 421.3 kg C and 8.65 kg S (the model anode C130S of the Tier 1
dataset: 2.01 wt% S for the IPCC default 2 %, SRC-3 Table 4.11, the 0.4 % ash counted as carbon).
The cells burn 351.5 kg C electrochemically (CELL 333.9 kg, BACK 17.6 kg, PFC traces); the 69.8
kg C left burn under the hoods: 8.2 kg by the carboxy reaction (C + CO2 -> 2 CO), ASSUMED so that
the CO formed before re-oxidation is 120 kg/t, the middle of the BREF's 100-150 kg/t (4.2.3.2.9),
with BACK's 82 kg/t; 61.8 kg by air burn. All CO is then burnt to CO2 in the hood space and duct,
and all sulfur leaves as SO2, the COS share included: this is how the BREF (4.2.3.2) and the IPCC
method (SRC-3, Equation 4.21) account them.

Result: 1544 kg CO2 and 17.3 kg SO2 per t of tapped metal, the same as the Tier 1 dataset (same
anode, same accounting), inside the BREF's 1.4-1.7 t CO2/t (4.2.3.2.10) and 10-25 kg SO2/t
(Table 4.13).

## D-006 The cells (process/cells.yaml) (2026-12-03)

Decision: core's electrochemical cell, `performance: specified`:

| input | value | source |
|---|---|---|
| overall reaction | 2 Al2O3 + 3 C -> 4 Al + 3 CO2, 12 e- | SRC-2 5.3.1 |
| half-reactions | anode 6 O-2 + 3 C -> 3 CO2 + 12 e-; cathode 4 Al+3 + 12 e- -> 4 Al; Al2O3 dissociated to Al+3 and O-2 | simple ions written for the oxyfluoro-aluminate complexes of the melt (L-1) |
| cells, current | 160 x 350 kA | ASSUMED (D-002) |
| current efficiency | 0.95 | SRC-2: US production at "about 95 percent current efficiency" (5.2); a modern cell at 95 % (5.6); state of the art above 96 % (5.3.1) |
| cell voltage | 4.30 V | ASSUMED: inside the BREF's 4-5 V (4.2.3.2.3), below SRC-2's 4.6 V(dc) modern cell |
| side reaction BACK | C + CO2 -> 2 CO, 4 e-, current fraction 0.0499767 | the current-efficiency loss written net (below) |
| side reactions PFC4, PFC6 | 4 AlF3 + 3 C -> 4 Al + 3 CF4 (12 e-), 2 AlF3 + 2 C -> 2 Al + C2F6 (6 e-), fractions 2.08e-5 and 2.41e-6 | the IPCC Tier 2 CF4 and C2F6 (below) |
| boundary | isothermal at 1233.15 K | SRC-1: approximately 960 C; SRC-2: 950-980 C |
| anode area | 43.75 m2 per cell (0.8 A/cm2) | ASSUMED at the low end of SRC-2's 0.8-0.85 A/cm2 (Table 5.1) |

The **current-efficiency loss**: the lost current makes metal and CO2 that react back (2 Al + 3
CO2 -> Al2O3 + 3 CO, SRC-2 5.3.1); per 4 electrons the net change is C + CO2 -> 2 CO. Written that
way it is a side reaction core can book, and the anode gas leaving the cells holds CO2 at 2 x CE
- 1 = 90 % (the Pearson-Waddington relation), 82 kg CO per t (L-3).

The **PFCs**: the IPCC Tier 2 slope method (SRC-3, Equation 4.26, Table 4.16, CWPB, which
includes point feed) with 0.3 anode effects per pot-day of 1.25 min, the middles of the BREF's
< 0.1-0.5 and 0.5-2 min (4.2.3.2.3): 0.053625 kg CF4 and 0.006489 kg C2F6 per t. The side
reactions' current fractions are set to form them, so CF4 and C2F6 come out of the cell and the
flowsheet, and the bath's fluorine they take is in the balance. High-voltage anode effects only:
the low-voltage emissions of the IPCC 2019 Refinement were not read (L-5 is about their
characterisation; their amount is an open input).

Result (`cheme process cell`): 240.8 MW DC; 17 853.2 kg/h of metal at **13.49 kWh/kg DC**, inside
the BREF's 13.2-15.0 kWh/kg "specific energy consumption for electrolysis" (Table 4.9; the total
13.6-15.7 is the AC figure with rectifier loss, pollution control and auxiliaries, its note 3)
and at the top of SRC-2's 12.9-13.5 DC kWh/kg for a typical 1999 cell (Table 5.1); reaction
enthalpy 101.0 MW (5.66 kWh/kg, against SRC-2's 5.11 + 0.49 = 5.60 kWh/kg for the ideal cell at
298 K, the difference being BACK); thermoneutral voltage 1.875 V; heat to remove at the isothermal
boundary 139.8 MW (7.83 kWh/kg, D-008).

## D-007 Fluoride, dust and the dry-scrubber loop (2026-12-03)

Decision:
- **Gaseous fluoride**: the bath's AlF3 hydrolysed by the alumina's water (R201, HYD), ASSUMED to
  generate 0.65 x 32 kg F per t = 20.8 kg F as HF (SRC-1 4.2.3.2.2: 20-50 kg total, 50-80 % HF);
  the conversion of the alumina's water (0.8494) is hand-calculated for that target (L-6), the
  rest of the water leaves as vapour. Hydrogen from the anodes and the air is not counted (L-1).
- **Soda**: the alumina's 0.4 % Na2O takes 14.0 kg AlF3 per t into 17.3 kg of cryolite (CRYO;
  SRC-1 4.1.3: AlF3 neutralises the soda; 4.2.3.2.2: excess cryolite).
- **Fume and dust**: 30 kg/t of bath (Al2O3, AlF3, cryolite) into the pot gas, a design
  specification on the bath splitter SP201: about 300 mg/Nm3 in 100 000 Nm3/t, the middle of the
  BREF's 150-500 mg/Nm3 before abatement (4.2.3.2.6). Its fluoride, 7.7 kg F/t, is the
  particulate fluoride; with the HF the generation is **28.5 kg F/t, 73 % HF** (inside 20-50 and
  50-80 %).
- **Capture**: 98 % of the pot gas to the FTC, 2 % to the roof vents, ASSUMED: the BREF's "> 98 %"
  (4.2.3.2.2, and the 98 % its Table 4.12 rests on) and the top of the PFPB hooding efficiency of
  95-98.5 % (4.2.3.2.1).
- **FTC**: all fresh alumina passes the dry scrubbers; 99.8 % of the HF reacts to AlF3 on the
  alumina (the low end of 99.8-99.9 %, 4.2.3.2.2); the bag filter keeps 99.8 % of the fluoride
  particles and 99.98 % of the alumina (ASSUMED, 4.8 mg/Nm3 of dust at the stack, inside the
  1-20 mg/Nm3 after abatement, 4.2.3.2.6). The secondary alumina returns the fluoride to the cells:
  the loop is torn at S13 and converges in 9 Broyden iterations.
- **Bath withdrawn**: the rest of the bath leaves the cells as S20 (54.1 kg/t: 17.3 kg cryolite,
  6.6 kg AlF3, 30.2 kg Al2O3), the closing term of the fluorine and of the alumina above
  stoichiometry: excess bath, bath taken up by the lining and the crust, butt residues (D-010).

Result, per t: total fluoride to air (HF and particulate, as F) 0.67 kg (0.57 roof, 0.10 stack;
BREF prebake 0.46-1.1, Table 4.13), of it 0.46 kg F gaseous as 0.48 kg HF (BREF 0.4-0.8); stack
fluoride 0.10 kg (BREF 0.06-0.3 with > 98 % capture and 99.8-99.9 % cleaning); dust 1.07 kg
(0.60 roof, 0.47 stack; BREF 0.6-1.7). The **fluorine balance closes**: 14.59 kg F in the AlF3
make-up = 0.67 to air as fluoride + 0.05 in the PFCs + 13.87 in the bath withdrawn.

## D-008 Energy (2026-12-03)

Decision:
- **Rectifiers**: AC = DC / 0.975 (ASSUMED transformer-rectifier efficiency; no open figure was
  read), 247.0 MW, 6.17 MW of losses to cooling water.
- **Auxiliaries**: 250 kWh/t ASSUMED (FTC fans about 120 kWh/t: 100 000 Nm3/t at about 3.5 kPa
  and 0.8; alumina and bath handling, compressed air, cranes, the casthouse's drives), lumped on
  the FTC fans K301.
- Total: **14.08 kWh/kg of tapped metal** (14.30 per kg of ingot), inside the BREF's 13.6-15.7
  kWh/kg (Table 4.9, lower half) and SRC-2's "less than 13" to "more than 20" kWh/kg.
- **Cell heat** 139.8 MW (core's `Q = P - sum(xi dH)` with dH at 298.15 K) to the pot room air,
  the pot gas and the tapped metal, booked to an ambient sink (AMB, free in the LCI). It holds the
  sensible heat of the metal (0.39 kWh/kg, SRC-2 5.3), of the anode gas and the losses of the
  shells; the cell model cannot split it, and only one heat stream may leave a cell step (L-2,
  L-7). The air burn and the CO burn-out release their heat into the pot gas (R201, R202
  adiabatic, process/simulation.yaml).
- Energy efficiency: SRC-2's 5.99 kWh/kg theoretical minimum against 13.49 kWh/kg DC is 44 %
  (SRC-2: about 46 % for state-of-the-art cells).

## D-009 Casthouse (2026-12-03)

Decision: gas-fired holding furnaces, skimming and direct-chill casting of unalloyed ingot.
- **Fuel** 900 MJ (250 kWh) per t of tapped metal, ASSUMED inside the BREF's 300-2500 MJ/t
  casthouse energy excluding remelting (Table 4.10): the metal arrives liquid and no cold metal
  is melted; no homogenisation (an extrusion-billet step, 500-1200 MJ/t). Booked as fired heat
  from natural gas.
- **Dross** 20 kg per t at 50 % metallic aluminium, ASSUMED inside the BREF's 15-30 kg/t with
  30-80 % Al (4.2.3.4.2) and 10-50 kg/t (Table 4.10): 10 kg of Al2O3 from 5.3 kg of oxidised
  metal and 10 kg of entrained metal; the oxygen comes from a small furnace-air stream; 1.5 % of
  the tapped metal is lost to dross, so 1 kg of ingot takes 1.0155 kg of tapped metal.
- **Heat**: the furnaces' losses with the melt cooled from 960 C to an ASSUMED casting
  temperature of 730 C (1.18 kJ/(kg K) for liquid aluminium, ASSUMED, no source read) go to
  ambient; the rest of the metal's 0.39 kWh/kg (SRC-2 5.3), 5.6 MW, goes to the casting water.
- Fluxes and treatment gases (0-1.5 and 0-0.04 kg/t, Table 4.10) and casthouse dust (0.01-0.1
  kg/t, Table 4.11) are cut-offs; the burners' NOx and SO2 are in the natural-gas heat background.

## D-010 Preliminary gate-to-gate LCI (2026-12-03)

Decision: `cheme assess lca --write` from the flowsheet, per kg of ingot (lca/lca.yaml).
- **Linked** (lca/mappings.yaml): alumina to alumina-1 (kg for kg, the same composition); the
  electricity to the shared **high-voltage** entry (the rectifiers take power above 24 kV; the site
  country's grid is a placeholder for a smelter's contracted or own supply, which must be linked
  before a result is used); the holding furnaces' fuel as heat from natural gas; the cooling water
  through the shared entry (Atlas: utility-cooling-tower).
- **Gaps** (`missing:` with what to connect): the anodes (no anode plant, D-003), the aluminium
  fluoride, the bath withdrawn (spent pot lining and excess bath treatment), the dust and
  particulate fluoride emissions (no particle size, no elementary flow chosen).
- **Dross**: recyclable, cut off at the point of recycling through the shared aluminium-recycling
  decision (process-library#52), no credit.
- **Allocation**: none, all burden to the ingot; the excess bath that smelters sell (SRC-1
  4.2.3.2.2) is not split out of the bath withdrawn and carries no burden; recorded as a deviation.
- **Emissions**: CO2, SO2, HF, CF4, C2F6 from the stack and roof streams as elementary flows; NOx
  from the anode nitrogen as an estimate (0.15 kg/t, the middle of the BREF's two plants, 0.1-0.2);
  the holding furnaces' flue gas is an emission exclusion (in the heat background).
- **Cut-offs** in the dataset: the cathode and lining materials and the spent lining's carbon and
  refractory cuts (20-50 kg/t of SPL with its bath, SRC-1 4.2.3.4.1; no input per t in the
  sources), CO that escapes re-oxidation, casthouse fluxes and gases, casthouse dust, run-off and
  other smelter wastes. The anode plant's energy and emissions are not a cut-off but the anode gap.
- Shared files: `lci/mappings.yaml` gains the biosphere identities of CF4 and C2F6 (biosphere3
  names and UUIDs the Tier 1 dataset carried inline), so the Atlas build characterises them. Core's
  own method does too since core#428 (L-5): the folder's `lca/results.md` climate total is
  2.05139 kg CO2-eq/kg, the anode CO2 1.5678 plus CF4 0.40189 and C2F6 0.08171.

**Consumers.** A grep of `processes/*/lca/mappings.yaml`, `lca.yaml` and datasets finds no library
plant that consumes primary aluminium as a material. asu-1 maps its brazed-exchanger aluminium
(construction and maintenance take-off) to the shared background entry `aluminium`, a screening
equipment material like the steel that iron-steel-1 does not replace either; it is left as it is.
Nothing to relink.

## D-011 Tier 1 against Tier 2, and the Tier 1 dataset (2026-12-03)

The hand-written Tier 1 dataset `lca/datasets/aluminium-prebake-electrolysis.yaml` is removed, as
phosphoric-acid-1 (#622) and vcm-1 (#607) did: it is the same product, no library entry linked
it, and the flowsheet's dataset replaces it. Its sources stay in the register (SRC-6).

| per t of tapped metal | Tier 1 | Tier 2 | why it moved |
|---|---|---|---|
| alumina, anode, AlF3 (kg) | 1935, 430, 21.5 | 1935, 430, 21.5 | the same BREF midpoints |
| electricity (kWh) | 14 650 (midpoint of 13.6-15.7) | 14 084 | now from the cell (4.30 V, CE 0.95) with ASSUMED rectifier losses and auxiliaries |
| CO2, SO2 (kg) | 1544, 17.3 | 1544, 17.3 | same anode and accounting |
| CF4, C2F6 (kg) | 0.0536, 0.0065 | 0.0536, 0.0065 | same IPCC method, now a cell side reaction |
| HF to air (kg) | 0.63 (midpoint of the gaseous range) | 0.48 | from generation, capture and cleaning |
| dust (kg) | 1.15 | 1.07 (incl. particulate fluoride) | from the fume and the filters |
| fluorine balance | not closed | closed (D-007) | |
| alumina residual (kg) | 44.4, a closing term | 30.2 Al2O3 in the bath withdrawn | the soda and the water are now components |
| spent pot lining, wastewater (kg) | 35, 1000 | bath withdrawn 54.1; lining cuts and run-off cut-offs | the flowsheet carries the bath; the lining has no source per t |
| casthouse | excluded | fuel 250 kWh, dross 20 kg, cast ingot | in scope (D-009) |
| basis | 1 t liquid metal | 1 kg ingot | |

## D-012 Benchmarks (2026-12-03)

`benchmarks/aluminium.yaml` binds the new dataset by its keys, per t of tapped metal through the
constant tapped-per-ingot (1.015529): process CO2 against the IPCC Tier 1 prebake factor (1.44-1.76
t/t; 1.54, lower half, as the factor includes baking); electricity against the BREF's total
(13 600-15 700 kWh/t; 14 084); SO2 against Table 4.13 (10-25; 17.3); PFC against the BREF's modern
plants (0.01-0.1; 0.060, not independent); two new KPIs: total fluoride to air (0.46-1.1; 0.67)
and dust (0.6-1.7; 1.07), both Table 4.13 (partly independent: the generation, capture and
cleaning figures are the BREF's own ranges). The DC energy (13.49 kWh/kg) is compared in D-006; it
is not a dataset exchange.

## D-013 Hazards (2026-12-03)

The main hazards of a smelter, for the HAZOP of a later stage; no safeguard is designed here.
- **Molten metal and bath with water**: liquid aluminium at about 960 C and molten cryolite
  explode violently on contact with water or damp material (steam explosion; with aluminium also
  hydrogen). Crucibles, tools, anodes and alumina added to a cell, and the DC casting pit, must
  be dry; the casting pit's cooling water is the classic metal-water explosion risk of a
  casthouse. Tapping and casting areas are kept free of standing water. (General practice, not
  from the cited sources.)
- **HF and fluorides**: the pot gas carries HF (about 20 kg F/t generated, D-007); a failure of
  the FTC fans or the hood suction sends it to the pot room and the roof vents, and opening hoods
  (anode change, tapping) releases it locally (SRC-1 4.2.3.2.1). The scrubbers and filters are
  the plant's main fluoride barrier. HF is acutely toxic and corrosive; fluoride also deposits on
  vegetation around smelters.
- **CO**: the cell gas carries about 120 kg/t of CO before it burns with the hood air (D-005);
  inside the hoods and ducts, and during anode changes, CO exposure is possible. The flowsheet
  assumes complete burn-out in the hood space; that is an accounting choice, not a safety claim.
- **High DC current and voltage**: 350 kA at about 690 V DC along the potline (D-002); the cells
  and busbars are live against earth, and an anode effect raises a cell from 4-5 V to 8-50 V (SRC-1
  4.2.3.2.3). Cutting a cell out needs short-circuiting under current. Electrical isolation of
  tools and people, and earth-fault monitoring, are needed.
- **Magnetic fields**: the potline current makes strong static magnetic fields in the pot room,
  which move ferromagnetic tools and affect implanted medical devices (pacemakers); access control
  is needed. (General practice, not from the cited sources.)
- **Spent pot lining**: wetting gives an alkaline leachate and liberates minor quantities of NH3
  and flammable gases (SRC-1 4.2.3.4.1); it is stored dry and covered.
- **Dross**: hot dross keeps oxidising; it is cooled under an inert gas blanket or pressed (SRC-1
  4.1.3.1, 4.2.3.4.2) and kept dry.
- **Dust**: alumina and bath dust in the pot room and FTC; heat stress at the cells.
- **PAH**: low at prebake cells, whose anodes are baked in a separate operation (SRC-1 4.2.3.2.4:
  negligible, a little from collar or pin paste); anode baking, the main PAH source of a prebake
  smelter (pitch volatiles, SRC-1 4.2.2.2.1), is outside the boundary (D-003) and belongs to the
  anode plant's own hazard and emission assessment.

## D-014 Carbon dust stays open (2026-12-13)

Decision: the carbon dust of the anodes (emission:C) is **not estimated** and stays a reported gap.
US EPA AP-42 section 12.1 names "alumina and carbon from anode dusting" among the particulate of
the reduction cells but gives no carbon share or factor, and the NFM BREF (4.2.3.2.6 and Table 4.13) gives
the total dust only (0.6 to 1.7 kg/t, roof and stack), which includes the carbon. The model's dust
(1.07 kg/t of alumina, AlF3 and cryolite, D-007) is already inside that range; a carbon figure added to
it would count the same dust twice or exceed the BREF range, and a share taken from nowhere would be
invented. The anode carbon's CO2 is counted (D-005). Taking carbon as part of the BREF's total dust
would need a measured composition of the roof and stack dust.

## Method and dependency table

| quantity | how | where |
|---|---|---|
| cell power, metal, heat | core Faraday balance, specified voltage and CE | process/cells.yaml, `cheme process cell` |
| stream flows and compositions | core propagate: 7 conversion steps, 3 component separators, 2 specifications, 1 tear | process/flowsheet.yaml |
| rectifier losses, auxiliaries | hand balance, ASSUMED efficiency and kWh/t | flowsheet P1, P3, Q1 |
| casthouse fuel and heat | hand balance on the propagated metal, BREF range and SRC-2's 0.39 kWh/kg | flowsheet Q3, Q4, Q5 |
| CF4, C2F6 | IPCC Tier 2 slope method as cell side reactions | cells.yaml, reactions.yaml |
| NOx | per-t factor (BREF) | lca/lca.yaml emission_estimates |

## Core features used (core 1.13.0)

`process/cells.yaml` with ionic half-reactions, a dissociation and three side reactions;
conversion reactors on a key component; component separators (ADR 0070); a design specification
with followers and one on a splitter fraction; a recycle tear (ADR 0060); `cheme assess lca` with
emission estimates and exclusions.

## Core limits hit (each a candidate core issue)

- **L-1** No melt (molten salt and metal) model or speciation: the bath is neutral compounds, the
  half-reactions use simple ions, impurities (Fe and Si in the metal, CaF2, anode ash and
  nitrogen, anode hydrogen) are not modelled. A modelling choice at concept stage, no issue.
- **L-2** The cell's heat uses dH at 298.15 K (`cheme.cell-temperature`, info): the sensible heats
  of feeds and products are inside `Q` and not separated. A dH at the cell temperature could be
  given, but no open high-temperature data were read. Recorded, no issue.
- **L-3** The current-efficiency loss is a chemical back reaction; it is booked as an
  electrochemical side reaction at its net stoichiometry (C + CO2 -> 2 CO, 4 e-). Exact for the
  balance; no issue.
- **L-4** The CO that escapes re-oxidation and the COS are not estimated (a data gap; the sources
  account them as CO2 and SO2). No issue.
- **L-5** (resolved for the PFCs by core#428, pin cc94ad8) Core's packaged `ipcc2021` method had
  no CF4 or C2F6, so the climate total left the PFCs out (core#421). It now characterises them;
  HF stays `cheme.lca-elementary-uncharacterised` (not a greenhouse gas).
- **L-6** A design specification cannot vary a reaction's conversion: the HF generation is set by
  a hand-calculated conversion of the alumina's water instead of a target. Commented on the
  existing **core#401** (a specification on a separator's recovery).
- **L-7** A cell step may have one heat stream only (`cheme.cell-double-count`), so the heat the
  tapped metal carries to the casthouse cannot be an energy stream from the cell; the casthouse
  heat is a separate hand balance. Commented on the existing **core#292** (an energy stream that
  carries one unit's duty to another).

## Open inputs

- An anode plant entry (calcined petroleum coke, pitch, baking) to fill the anode gap.
- An aluminium fluoride entry (from hydrogen-fluoride-1's HF) to fill the AlF3 gap.
- Treatment of spent pot lining and the excess bath split for the bath withdrawn.
- Low-voltage PFC emissions (IPCC 2019 Refinement), measured anode effect data.
- The smelter's power supply (the largest burden by far).
- Particle size of the dust, for an elementary flow.
