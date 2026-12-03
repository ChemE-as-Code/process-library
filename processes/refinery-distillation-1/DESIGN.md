# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Crude oil atmospheric and vacuum distillation (crude unit and high vacuum unit), a continuous Tier 2
entry of the library. Concept stage: design basis, balanced BFD/PFD solved by core, energy balance
with heat recovery, equipment list and a preliminary gate-to-gate LCI. Out of scope here: P&IDs,
layout, HAZOP, TEA, datasheets.

Starting point (2026-12-03): library `main` at 3c0dfa80 with the core pin v1.13.0, and the Tier 1
entry of this folder (`process.yaml`, `README.md`, two hand-written datasets: the crude unit per t
of desalted crude and the vacuum unit per t of atmospheric residue, from the Johan Sverdrup assay's
TBP yields and the REF BREF's utility midpoints). This change keeps the entry's id, coverage rank
(12), family, route and crude, adds the flowsheet and the dataset generated from it (D-011), and
keeps the Tier 1 datasets only while other entries link them by path (D-014). Templates:
hydrotreating-1 on PR #645 (the same assay, surrogate lumps, balance-output script, natural-gas
heaters) and catalytic-reforming-1 on PR #641 (an upgrade that keeps a linked Tier 1 dataset).
Requires cheme-as-code 1.13 (plant.yaml).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read in
this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | Barthe, P., Chaugny, M., Roudier, S., Delgado Sancho, L. (2015) Best Available Techniques (BAT) Reference Document for the Refining of Mineral Oil and Gas (REF BREF), EUR 27140 EN, doi 10.2791/010758 | section 2.9 (desalting: the crude is preheated to 115 to 150 degC and mixed with water; the industry aims below 0.3 % water in the desalted crude; 15 to 35 kV fields); section 2.19 and Figure 2.28 (crude unit: products below 180 degC, kerosene 180 to 240, light gas oil about 240 to 300, heavy gas oil about 300 to 360, residue above 360 degC; the desalted crude heated to about 300 to 400 degC, 30 to 50 trays; side strippers with 4 to 10 trays and steam; the reflux drum separates sour water, light fractions (about 0.5 % on crude charge) and stripping steam (1.5 % on crude); column at 0.5 to 1 barg in the figure; vacuum unit: residue heated up to 400 degC, 30 to 70 % w/w vaporised, flashed at 40 to 100 mbar, steam at the base, bottoms held at about 355 degC); section 3.9 (Table 3.52: wash water 7 to 10 % v/v at 140 to 150 degC for crudes above 875 kg/m3; demulsifier 5 to 10 ppm; 0.075 to 0.15 kWh/t of electricity; 60 to 1500 t/yr of oily sludge; 30 to 100 l/t of desalter waste water; Table 3.53 its pollutants); section 3.19 (Table 3.77: atmospheric unit 400 to 680 MJ/t fuel, 4 to 6 kWh/t, 25 to 30 kg/t steam consumed, 4.0 m3/t cooling water at 17 K; vacuum unit 400 to 800 MJ/t, 1.5 to 4.5 kWh/t, 20 to 60 kg/t, 3 to 5 m3/t; sources VROM 1999, Canales 2000, TWG 2001. Fugitives 5 to 190 t/yr for 8.7 Mt/yr; ejector non-condensables 50 to 200 kg/h; Table 3.78: TOTAL Mitteldeutschland crude unit 8 500 000 t/yr of crude, 1138.8 GWh/yr of fuel, SO2/NOx/CO/CO2/particulates 35.2/100.4/100.4/220 927/5 t/yr; vacuum unit 4 500 000 t/yr of residue, 639.5 GWh/yr, 19.8/56.6/56.6/182 252/2.8 t/yr, loads calculated from limit values; process waste water 0.08 to 0.75 m3/t; the reflux drum gives 0.5 % water on crude plus 1.5 % steam on feed with 10 to 200 mg/l H2S and 10 to 300 mg/l NH3; clean-out sludge 6.3 to 20 t/day for a crude unit of 8.7 Mt/yr) | read (JRC PDF, text extracted, 2026-12-03); EU publication, reuse authorised with acknowledgement; facts only | D-001 to D-013, benchmarks |
| SRC-2 | TotalEnergies, crude oil data sheet Johan Sverdrup (assay 01-Apr-2021, sheet Jul-21) | 882.8 kg/m3 at 15 degC, 28.7 API, 7.137 bbl/t, 0.81 wt-% S, 0.17 wt-% total N, no H2S, NaCl and water not given; light ends ethane 0.1, propane 0.6, isobutane 0.4, n-butane 1.0 wt-%; TBP mass distilled 5.5 % at 80, 16.5 % at 180, 24.7 % at 240, 35.5 % at 300, 47.4 % at 360, 79.1 % at 560 degC; cuts 15-65 degC 2.4 wt-%, 15-80 degC 3.5 wt-% with 10.6 vol-% naphthenes and no aromatics; 80-175 degC 761 kg/m3, 0.01 wt-% S, 36.1 vol-% naphthenes, 16.9 vol-% aromatics; 175-230 degC 819 kg/m3, 0.05 wt-% S, 22.8 vol-% aromatics; 230-375 degC 877 kg/m3, 0.49 wt-% S; 375-565 degC 931 kg/m3, 1.00 wt-% S, 0.17 wt-% total N, UOP K 11.8; residue above 375 degC 969 kg/m3; above 565 degC 1033 kg/m3, 1.84 wt-% S, 0.58 wt-% total N, 19.0 wt-% Conradson carbon, 9.8 wt-% C7 asphaltenes | read (PDF, text extracted, 2026-12-03); manufacturer literature without guarantee, facts only | D-003, D-004, D-005, D-006, D-008 |
| SRC-3 | ChemE-as-Code core 1.13.0, `cheme process methods`, core#44 | petroleum pseudocomponents: phase and simulation unsupported, assay limited; hydrotreating-1 and fcc-1 found the assay's characterisation refused above 616.5 K and 300 g/mol (core#44 comments) | run 2026-12-03 | D-003, L-1 |
| SRC-4 | Abella, J.P., Motazedi, K., Bergerson, J.A. (2015) PRELIM v1.0 documentation, University of Calgary | Table 4 and its note d (stripping steam 10 to 50 lb/bbl of feed after Gary et al. 2007; PRELIM assumes 6, 4, 2 and 10 lb/bbl for kerosene, diesel, atmospheric gas oil and atmospheric residue and 15 lb/bbl for vacuum residue; atmospheric distillation 57 to 67 MJ/bbl fuel and 0.9 kWh/bbl, vacuum 32 to 42 MJ/bbl and 0.3 kWh/bbl, per barrel of unit feed; feed heating assumed from 288 to 399 degC and 399 to 454 degC); Table 6 (hydrogen of crude fractions in PRELIM's assay inventory: LVGO 10.3 to 12.6, HVGO 9.6 to 12.2, VR 8.0 to 13.8, kerosene 12.0 to 13.3 wt-%) | read (PDF, text extracted, 2026-12-03); open documentation, facts only | D-003, D-006, D-008, benchmarks |
| SRC-5 | IPCC (2006) Guidelines, Vol. 2, chapter 1 Table 1.2 and chapter 2 Table 2.2 | net calorific values (LPG 47.3, naphtha 44.5, other kerosene 43.8, gas/diesel oil 43.0, refinery feedstocks 43.0, residual fuel oil 40.4 TJ/Gg); natural gas in energy industries: CH4 1 kg/TJ, N2O 0.1 kg/TJ | as the Tier 1 datasets cite them (not re-read in this work); facts only | D-011, D-012 |
| SRC-6 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (core's environment, C. Bell, MIT) | critical constants, acentric factors (Lee-Kesler where missing: 2-propylbenzothiophene, 11H-benzo[a]carbazole, dinaphthothiophene, dibenz[a,h]acridine), ideal-gas heat capacities (Joback where no fit) and formation enthalpies, liquid densities at 15 degC of the naphtha and kerosene lumps, Peng-Robinson with all kij zero, IAPWS-97 for water | open-source packages queried 2026-12-03; single values with their source (library ADR 0037); the underlying works were not read here | materials, scripts/balance.py, D-003, D-010 |
| SRC-7 | core's `tech-refining-crude-and-vacuum-distillation` skill (after Parkash, Refining Processes Handbook, 2003) | the line-up (desalter, preheat, heater, column with side strippers and pumparounds, overhead accumulator with water boot, vacuum heater and column, ejectors); overflash 3 to 6 LV %, flash zone vaporisation 50 to 60 % of crude in one worked case; thermal cracking limits | read (skill text, 2026-12-03); Parkash not read (licensed) | D-001, D-006, D-015 |
| SRC-8 | hydrotreating-1 on PR #645 (DESIGN.md D-003) | the eight gas oil lumps and their mass fractions, fitted to the 230-375 degC cut of SRC-2 | read 2026-12-03 | D-003 |
| SRC-9 | Tier 1 sources not re-read: US DOE (2007) Energy and Environmental Profile of the U.S. Petroleum Refining Industry (Energetics), Tables 2-2, 3-5, 3-6 | per-barrel energy of crude and vacuum units | as recorded in the Tier 1 entry on 2026-11-05; no longer cited in the benchmarks | D-014 |

## D-001 Route and boundary (2026-12-03)

Decided: the crude unit and high vacuum unit of SRC-1 section 2.19, preceded by desalting (section
2.9), the line-up of SRC-7: charge pump, cold preheat train with wash water, a single-stage
electrostatic desalter, booster pump, hot preheat train, crude heater (fired), atmospheric column
with steam stripping of the residue and of the kerosene and gas oil side strippers, three
pumparounds (top, middle, bottom), overhead condensers to a three-phase reflux drum with water
boot, an off-gas compressor that recontacts the drum gas with the naphtha, a naphtha stabiliser
(debutaniser) whose reboiler takes heat from the bottom pumparound, a residue pump, the vacuum
heater, a wet vacuum column with wash bed, LVGO and HVGO pumparounds and steam stripping, and a
three-stage steam ejector train with surface condensers. Products: LPG, stabilised naphtha,
kerosene, gas oil, vacuum gas oil, vacuum residue; wastes: desalter brine and sour water. Boundary:
crude from the tank farm to the cuts to storage; the sour water stripper, wastewater treatment,
LPG treating and the steam and power plants are outside.

Rejected: a preflash drum or column (only for crudes rich in light ends, SRC-7; this crude has 2.1
wt-% C2-C4); two-stage desalting (for a tight sodium limit downstream, SRC-7); a dry vacuum column
with vacuum pumps (less steam and sour water, more electricity, SRC-1 Table 3.77 note); separate
light and heavy gas oil and LVGO/HVGO products (the library's consumers take gas oil and vacuum gas
oil as one cut each); a fuel gas vent on the stabiliser (D-007).

## D-002 Capacity and operating hours (2026-12-03)

1000 t/h of crude as received, 8 Mt/a in 8000 h, ASSUMED: near the REF BREF's example crude unit of
8.5 Mt/yr (SRC-1 Table 3.78) and the 8.7 Mt/yr crude unit of its fugitive and sludge figures.

## D-003 Crude: Johan Sverdrup on 32 surrogate lumps (2026-12-03)

The crude is the TotalEnergies assay of Johan Sverdrup (SRC-2), the crude of the Tier 1 entry and of
hydrotreating-1 (PR #645) and fcc-1 (PR #646), so that the refinery chain stays on one source; the
producer's own assays (Equinor) were not looked up.

Core cannot carry the crude as pseudocomponents in a flowsheet (SRC-3, L-1), so it is 32 defined
surrogate lumps (process/materials.yaml), computed by scripts/balance.py from the facts of SRC-2:

| cut (wt-% of dry crude) | lumps | basis |
|---|---|---|
| light ends (2.1) | ethane 0.1, propane 0.6, isobutane 0.4, n-butane 1.0 | SRC-2 light ends |
| light naphtha, C5 to 80 degC (3.4) | n-pentane, n-hexane, methylcyclopentane | naphthenes 10.6 vol-% (15-80 cut) to mass with thermo's densities; the 15-65 share (2.4 of 3.5 wt-%) as pentanes, the rest as hexanes, ASSUMED |
| heavy naphtha, 80 to 180 degC (11.0) | n-octane, ethylcyclohexane, m-xylene | 36.1 vol-% naphthenes and 16.9 vol-% aromatics of the 80-175 cut; the lumps then give 765 kg/m3 against the assay's 761 (check) |
| kerosene, 180 to 240 degC (8.2) | n-dodecane, trans-decalin, tetralin, benzothiophene | 0.05 wt-% S and 22.8 vol-% aromatics of the 175-230 cut; naphthenes 35 vol-% ASSUMED |
| gas oil, 240 to 360 degC (22.7) | hydrotreating-1's eight lumps (SRC-8), the same mass fractions | 0.49 wt-% S and 12.8 wt-% H as fitted there to the 230-375 cut; 130 mg/kg N |
| vacuum gas oil, 360 to 560 degC (31.7) | n-octacosane, n-octadecylcyclohexane, 1-phenyleicosane, chrysene, benzo[b]naphtho[2,3-d]thiophene, 11H-benzo[a]carbazole | 1.00 wt-% S and 0.17 wt-% N of the 375-565 cut; paraffins = naphthenes and monoaromatics = 2 x polyaromatics (as the gas oil), the polyaromatics fitted to 12.0 wt-% H, ASSUMED inside SRC-4's LVGO and HVGO ranges |
| vacuum residue, above 560 degC (20.9) | n-tetratetracontane, benzo[ghi]perylene, dinaphtho[2,1-b:1',2'-d]thiophene, dibenz[a,h]acridine | 1.84 wt-% S and 0.58 wt-% N of the cut above 565 degC; the paraffin lump fitted to 10.5 wt-% H, ASSUMED inside SRC-4's range |

Recorded (scripts/balance.py): crude 12.44 wt-% H, 0.817 wt-% S (assay 0.81) and 0.178 wt-% N
(assay 0.17); kerosene 12.91 wt-% H. Naphtha sulfur (0.01 wt-% in the 80-175 cut) and the metals
(Ni 3.8, V 12.1 mg/kg) are left out. The lumps set each cut's mass, hydrogen, sulfur and nitrogen,
not its boiling curve or density: thermo's liquid densities of the heavy lumps fall 6 to 8 % below
the assay's (869 against 931 kg/m3 for the vacuum gas oil), so volumes in the script use the
assay's densities (D-010). Each lump belongs to one cut only, so that the columns are component
splits. fcc-1 (PR #646) describes the same vacuum gas oil with five lumps of its own at 12.5 wt-%
H; the two entries link by mass, so the difference changes no link.

As received the crude carries 0.2 wt-% water and 30 mg/kg salt as NaCl, ASSUMED (SRC-2 gives
neither; a stabilised North Sea crude).

## D-004 Cut points and yields (2026-12-03)

The cuts are the assay's TBP yields at the REF BREF's cut points, 180, 240 and 360 degC (SRC-1
section 2.19), and 560 degC for the end of the vacuum gas oil (ASSUMED; the assay gives cuts to 550,
565 and 580 degC), taken as the plant's yields: sharp cuts, no overlap between neighbouring cuts
(ASSUMED; a real column's cuts overlap by tens of degrees). Recorded per t of crude as received:
LPG 21.1 kg (with the crude's ethane), naphtha 143.5, kerosene 81.8, gas oil 226.5, vacuum gas oil
316.4, vacuum residue 208.6 kg. Thermal cracking in the heaters and the vacuum column (gas,
non-condensables, H2S) is not modelled: the outlet temperatures (350 and 400 degC) are held
below where it matters (SRC-7) and the residue bottom is quenched to 355 degC (SRC-1).

## D-005 Desalting (2026-12-03)

Wash water 8.5 % v/v on crude, the midpoint of 7 to 10 % for crudes above 875 kg/m3, at 145 degC,
the midpoint of 140 to 150 degC (SRC-1 Table 3.52; the crude is 882.8 kg/m3, SRC-2), mixed in a
mixing valve ahead of the desalter: 96.3 t/h at 1000 kg/m3. Desalter at 1200 kPa(a) (ASSUMED,
liquid-full); the desalted crude keeps 0.3 wt-% water (the industry's aim, SRC-1 section 2.9; the
reflux drum figure of section 3.19, 0.5 % water on crude, would give 2 t/h more sour water); 95 % of
the salt goes to the brine (ASSUMED, single stage); no oil carried under (ASSUMED; SRC-1 Table 3.53
says the brine holds dissolved and emulsified oil). The water split, 0.9695 to the brine, is that
arithmetic (scripts/balance.py). Recorded: 95.3 t/h of brine, 95 kg/t of crude, inside SRC-1's 30
to 100 l/t. Electricity 0.1125 kWh/t (midpoint of SRC-1's 0.075 to 0.15). Demulsifier 7.5 g/t
(midpoint of 5 to 10 ppm) as a consumable; caustic and corrosion inhibitors are cut off without an
amount (D-012). The brine's heat is not recovered (a wash water/brine exchanger is a basic
engineering option).

## D-006 Atmospheric column (2026-12-03)

- Heater outlet 350 degC (SRC-1 section 3.19's processing temperature; 300 to 400 degC in 2.19);
  flash zone 200 kPa(a), top 150 kPa(a) (0.5 to 1 barg, SRC-1 Figure 2.28), ASSUMED.
- The vaporised share at the heater outlet is set by design, not flashed (L-3): the distillates
  (47.4 wt-% of the crude) and 3 wt-% overflash from the vacuum gas oil lumps, 50.4 wt-% in all,
  the low end of SRC-7's 3 to 6 LV % overflash and inside its worked case's 50 to 60 %. A
  Peng-Robinson flash of the lumps at 350 degC and 200 kPa(a) vaporises more (about 64 wt-% at
  360 degC, checked during the design): the surrogates are more volatile than the cuts.
- Stripping steam: PRELIM's ratios per barrel of each fraction (SRC-4 Table 4 note d) at the
  assay's densities: 6 lb/bbl of kerosene, 4 of the gas oil's 240 to 300 degC part (PRELIM's
  diesel), 2 of its 300 to 360 degC part (atmospheric gas oil), 10 of the residue: 19.3 t/h, 19.3
  kg per t of crude, more than SRC-1 section 2.19's 1.5 % on crude in the reflux drum and less than
  Table 3.77's 25 to 30 kg/t of steam consumed (D-013). MP steam at 1000 kPa(a), 523 K, ASSUMED.
- Draw temperatures (ASSUMED): kerosene stripper bottoms 190 degC, gas oil 290 degC, residue 345
  degC; rundown kerosene 45 degC, gas oil 50 degC; the residue goes hot to the vacuum heater.
- Top temperature: the dew point of the net overhead's hydrocarbons at their partial pressure in
  the steam (377 K, 89 kPa); the steam's partial pressure, 61 kPa, is below water's vapour pressure
  there, so no free water condenses at the top.
- Heat removal (scripts/balance.py): the column's heat balance gives 151.3 MW to reject; the
  overhead condenser takes 31.5 MW (net overhead plus a top reflux of 0.5 kg per kg of naphtha,
  ASSUMED), the kerosene and gas oil rundown 43.1 MW, and the pumparounds the rest, 76.8 MW, split
  20/30/50 % between top (170 to 110 degC), middle (240 to 180 degC) and bottom (320 to 250 degC)
  pumparounds, ASSUMED.

## D-007 Overhead system and stabiliser (2026-12-03)

The condensed overhead goes at 40 degC and 130 kPa(a) (ASSUMED) to a three-phase drum. A
Peng-Robinson flash of its hydrocarbons gives the gas split rounded in V-102's `recovery:` (79 % of
the ethane, 54 % of the propane, 26 to 33 % of the butanes, 10 % of the pentanes): without
recovery, a third of the LPG would go to fuel gas. So the off-gas compressor K-101 (two stages,
intercooled, 130 to 1150 kPa(a)) recontacts the gas with the naphtha (P-104); at 1150 kPa(a) the
mixture is all liquid (bubble point 244 kPa(a) at 314 K). The stabiliser C-104 (debutaniser,
ASSUMED split: all ethane and propane, 99 % of the isobutane, 98 % of the n-butane and 2 % of the
pentanes to LPG) has a total condenser at 1050 kPa(a) and 40 degC, above the LPG's bubble point of
1006 kPa(a): it vents no gas, and the crude's ethane leaves in the LPG (8.1 mol-%). Rejected: a
partial condenser venting fuel gas (at 1050 kPa(a) and 40 degC a single flash of this overhead
vents nothing, and at lower pressure it vents propane and butane with the ethane); a deethaniser
(the refinery's gas plant, outside). The crude's methane and H2S, the REF BREF's sour fuel gas from
the drum (SRC-1 section 2.19), are not in the assay or not modelled (D-004), so the Tier 2 entry has
no fuel gas product. Reflux 2 kg per kg of LPG, feed preheated to 120 degC by the bottoms in E-107,
ASSUMED; top and bottom temperatures are the dew point of the LPG at 1050 and the bubble point of
the naphtha at 1100 kPa(a) (336 and 473 K); the reboiler duty (13.8 MW) follows from the column's
energy balance and is taken from the bottom pumparound (drawn at 320 degC, 120 K above the stabiliser bottom).

## D-008 Vacuum unit (2026-12-03)

Residue pumped hot (P-103) to the vacuum heater, outlet 400 degC (SRC-1 section 2.19), flash zone 70
mbar (midpoint of SRC-1's 40 to 100 mbar), top 40 mbar at 70 degC (ASSUMED), residue bottom 355 degC
(SRC-1). Vaporised share by design (L-3): the vacuum gas oil lumps, 60.3 wt-% of the residue,
inside SRC-1's 30 to 70 % w/w; no overflash or wash oil modelled. Stripping and coil steam: PRELIM's
15 lb per barrel of vacuum residue (SRC-4) at 1033 kg/m3, 8.6 t/h (16.5 kg per t of residue);
ejector motive steam 1.2 kg per kg of the column overhead, ASSUMED (three stages to 110 kPa(a)): 10.4
t/h. Total 36.2 kg per t of residue, inside SRC-1's 20 to 60 kg/t. The column has no non-condensables
in the model (no cracking); SRC-1 gives 50 to 200 kg/h of them (an emission exclusion, D-012).
Draws ASSUMED: LVGO 40 % of the vacuum gas oil at 160 degC, HVGO 60 % at 300 degC; rundown 90 degC
for the vacuum gas oil (hot to FCC or hydrocracker feed tanks) and 180 degC for the residue. Heat to
reject 119.6 MW: product rundown 57.1 MW, pumparounds 62.6 MW (70 % HVGO 300 to 230 degC, 30 % LVGO
160 to 60 degC, ASSUMED).

## D-009 Fired heaters (2026-12-03)

Both heaters burn natural gas, taken as methane (ASSUMED; refinery fuel gas in practice, as
hydrotreating-1; the library has no refinery fuel gas producer), 2.5 mol-% O2 in the wet flue gas
(specs `air-101`, `air-102`, about 3 % dry, SRC-1's reference oxygen), flue gas to the stack at 473
K, wall losses 2 % of the fuel's LHV, ASSUMED. scripts/balance.py solves each fuel for its absorbed
duty. Recorded: F-101 83.1 MW absorbed, 6652 kg/h of fuel (333 MJ LHV per t of crude); F-102 39.7 MW,
3178 kg/h (159 MJ per t of crude, 303 MJ per t of residue); 27.0 kg of CO2 per t of crude.

## D-010 Energy balance and heat recovery (2026-12-03)

scripts/balance.py on the propagated streams: hydrocarbons by Peng-Robinson (kij zero) in a given
phase, water and steam by IAPWS-97 as a phase of their own (SRC-6). Pumps 70 %, compressor 75 %
isentropic, motors 95 %, air cooler fans 1 % of their duty (as hydrotreating-1); pump volumes at
the assay's densities (D-003); pressure rises ASSUMED (reflux 500, pumparounds 700, products 800,
vacuum products 1000 kPa). Cooling water 25 degC with a 17 K rise (SRC-1's basis); heat left above
55 degC goes to air coolers, below to cooling water.

Heat recovery: the column heat balances (D-006, D-008) give hot sources with assumed temperature
ranges (pumparounds, product rundown, overhead condenser); after the stabiliser reboiler, the crude
(with the wash water to 145 degC, then desalted) takes heat from the hottest source first, with at
least 30 K approach (ASSUMED). The preheat temperature is the highest this matching reaches (281.0
degC), rounded down to 280 degC, close to PRELIM's assumed 288 degC (SRC-4). E-101 (cold train) 81.9
MW and E-102 (hot train) 96.6 MW are exchanger groups, not a designed network: per source, the
script records what the crude takes (the vacuum residue and HVGO pumparound fully, the gas oil
rundown two thirds, the overhead condenser nothing). Clean design case: no heat losses of columns
and piping, no fouling, start of run.

Results per t of crude: crude heater 299 MJ absorbed, vacuum heater 143 MJ absorbed; electricity
4.16 kWh (crude unit 3.11; vacuum unit 2.01 per t of residue); steam 38.4 kg; cooling water 37.8
kWh, air 70.0 kWh. Closure: in and out agree within 0.2 MW of about 770 MW (the heat of the pumps
inside the columns, not counted).

## D-011 Functional unit and multi-functionality (2026-12-03)

Functional unit: 1 kg of gas oil (S14), the main product for the catalog label, as in the Tier 1
entry. All six cuts are co-produced fuels and refinery feedstocks, so they share the burdens by
energy (LHV, hierarchy step 2 of docs/system-model.md section 2; the curated rule
`allocation.refinery-distillation-1` in lci/mappings.yaml, rule physical-energy), with the IPCC
category defaults of the Tier 1 datasets (SRC-5): LPG 47.3, naphtha 44.5, kerosene 43.8, gas oil
43.0, vacuum gas oil 43.0 (refinery feedstocks), vacuum residue 40.4 MJ/kg. Shares: gas oil 22.8,
LPG 2.3, naphtha 14.9, kerosene 8.4, vacuum gas oil 31.8, vacuum residue 19.7 %. The brine and sour
water are wastes to treatment (ADR 0042: an output never links to a supply). Rejected: mass
allocation (energy comes first for fuels; mass gives the gas oil 22.7 % instead of 22.8 %, so the
choice matters little here); separate crude and vacuum datasets (one flowsheet, one case; the
atmospheric residue is now internal).

## D-012 Preliminary gate-to-gate LCI (2026-12-03)

`cheme assess lca --write` from the flowsheet (lca/lca.yaml). Links in the Atlas LCI: the fuel to
natural gas by mass and the steam by mass (lca/mappings.yaml), water, electricity, cooling water and
wastewater by the shared mappings; the crude oil stays a reported gap (no crude production entry).
Heater NOx, SO2, CO and particulates from SRC-1 Table 3.78 per t of crude (F-101) and per t of
residue (F-102), as the Tier 1 datasets took them (the plant fires a sulfur-bearing fuel with FGD;
the model's natural gas has no sulfur, so its SO2 is an upper bound); CH4 and N2O from IPCC's natural
gas defaults (SRC-5). Emission exclusions: fugitive hydrocarbons (SRC-1's 0.6 to 22 g/t, without a
P&ID count), ejector non-condensables, H2S and NH3 of the overhead and sour water, decoking, relief.
Cut-offs with amounts: the two clean-out sludges (SRC-1), the energy gaps (D-013); without an
amount: the overhead corrosion chemicals.

## D-013 What the energy balance leaves out (2026-12-03)

Against SRC-1 Table 3.77 the model is low on the heater fuel and on the crude unit's electricity and
steam. lca/lca.yaml records each gap as a cut-off with its size, not only this text:

| utility | model | SRC-1 Table 3.77 | cut-off |
|---|---|---|---|
| crude heater fuel | 333 MJ per t of crude | 400 to 680 MJ/t (one plant, Table 3.78: 482) | heater-losses-fouling-margin |
| vacuum heater fuel | 303 MJ per t of residue | 400 to 800 MJ/t (one plant: 512) | heater-losses-fouling-margin (both: at least 262 GWh/a) |
| crude unit electricity | 3.11 kWh per t of crude | 4 to 6 kWh/t | crude-unit-other-power (at least 7.1 GWh/a) |
| vacuum unit electricity | 2.01 kWh per t of residue | 1.5 to 4.5 kWh/t | inside |
| crude unit steam | 19.3 kg per t of crude | 25 to 30 kg/t | crude-unit-other-steam (at least 45 600 t/a) |
| vacuum unit steam | 36.2 kg per t of residue | 20 to 60 kg/t | inside |
| cooling water | 37.8 kWh per t of crude, and 70.0 kWh to air | 4.0 m3/t at 17 K for the crude unit (79 kWh/t), 3 to 5 m3/t for the vacuum unit | not comparable: the model air-cools what the sources' plants cool with water |

Why the fuel is low: the clean design case (no heat losses, no fouling), 280 degC of preheat
(well-integrated; the REF BREF's data are from 1999 to 2001), an outlet temperature at the low end
(350 degC) and 2 % wall losses. PRELIM's per-barrel figures (SRC-4) put the crude unit at about 407
to 478 MJ/t and the vacuum unit at about 208 to 273 MJ per t of residue at the assay's densities:
the model is below the first and above the second.

## D-014 Tier 1 to Tier 2 (2026-12-03)

Per t of crude, Tier 1 (both datasets, the vacuum one scaled by 0.526 t of residue) to Tier 2: fuel
856 MJ (the REF BREF midpoints) to 492 MJ (energy balance); electricity 6.6 to 4.2 kWh; steam 48.5 to
38.4 kg; CO2 49.3 (refinery gas at IPCC's 57.6 kg/GJ) to 27.0 kg (natural gas); cooling water 120 to
37.8 kWh, plus 70.0 kWh to air; sour water 53.5 to 41.3 kg, plus 95.3 kg of brine (desalting was
excluded in Tier 1); yields unchanged (the same assay and cut points) except that the 1 kg of
ethane, Tier 1's refinery gas, now leaves in the LPG (D-007). Fugitive hydrocarbons, booked at 11
g/t in Tier 1, became an exclusion (D-012); the clean-out sludge a cut-off with its amount.

The Tier 1 datasets `lca/datasets/crude-atmospheric-distillation.yaml` and
`atmospheric-residue-vacuum-distillation.yaml` are superseded but kept unchanged (a header comment
added): hydrotreating-1 links the first by path (on main and on PR #645), fcc-1 and hydrocracking-1
the second, and fcc-1 and hydrocracking-1 are upgraded in parallel tonight, so their folders are not
edited here. Each consumer needs one line changed in its lca/mappings.yaml, the path to
`processes/refinery-distillation-1/lca/dataset.yaml` with the same product key (`product:gas-oil`,
`product:vacuum-gas-oil`, unchanged on purpose); the Tier 1 datasets are then removed. Until then the
Atlas lists both, and the benchmarks are bound to the Tier 2 dataset only. The installer cannot tell
two datasets of one process with the same products and location apart (ADR 0034), so the Tier 2
dataset is located GLO (a generic design) while the Tier 1 datasets keep RER; it can become RER once
they are removed. The Tier 1 fuel key
`feed:fuel` (refinery gas in kWh) and the Tier 2 `feed:heater-fuel` (natural gas by mass) have
different keys so that lca/mappings.yaml can link both.

## D-015 Hazards and operability (2026-12-03)

For the HAZOP of the next stage, not a safety assessment:

- **Hot oil near or above its autoignition temperature**: the gas oil (290 degC), the residue (345
  to 400 degC) and the vacuum residue (355 degC) are handled at temperatures where a leak at a pump
  seal or flange may ignite without an ignition source (to be checked against each stream's
  autoignition temperature in basic engineering); hot-pump fires are the classic case, so remote
  isolation of hot pumps is an item for the P&ID.
- **Light ends and LPG**: the reflux drum gas, the compressor K-101 and the LPG at 1050 kPa(a) are
  flammable and heavier than air; a release forms a vapour cloud.
- **H2S and sour water**: the assay gives no H2S, but H2S forms by cracking in the heaters and the
  vacuum column (SRC-1: 10 to 200 mg/l in the reflux drum water; the ejector non-condensables carry
  H2S); the drum, the sour water and the ejector off-gas are toxic-release sources and go to closed
  systems or a heater, never vented to atmosphere.
- **Desalter**: an electrostatic vessel full of hot crude; loss of liquid level exposes the grid
  (vapour, arcing); emulsion upsets carry water to the hot train, where it flashes.
- **Water in hot oil**: water reaching the column bottom or the vacuum heater flashes violently
  (froth-over, pressure surge), at start-up especially.
- **Fired heaters**: tube rupture with hot crude, coking at low flow or high outlet temperature,
  firebox explosion on relight (burner management).
- **Vacuum column**: air ingress at flanges under vacuum into hot hydrocarbon vapour (internal fire
  or explosion); iron sulfide deposits are pyrophoric when opened.
- **Overhead corrosion**: HCl from hydrolysed chlorides and H2S corrode the overhead condensers
  (neutraliser and inhibitor dosing, caustic after the desalter: not quantified, D-012).

## Method and dependency table

| value | from | depends on |
|---|---|---|
| S1 composition, S3, S11, S27, S29 flows | scripts/balance.py | SRC-2 facts, D-003, D-005, D-006, D-008 choices |
| every other flow and composition but S1, S3, S11, S27, S29, S35, S38 | `cheme process propagate --fill` (component splits, two specs) | the splits, the specs, the feed |
| the V-101 water split and the V-102 gas split | rounded from scripts/balance.py's arithmetic and Peng-Robinson flash | the propagated inlet; rerun when the crude changes |
| S2, S4, S8, S9, S20, S21, S25, S30, S34 temperatures; Q1 to Q12, Q14; P1 to P8; S35 and S38 flows | scripts/balance.py | the propagated streams (rerun the script, write its values, propagate again for S36, S37, S39, S40) |
| the energy shares of lca/lca.yaml | lca/lca.yaml properties | IPCC defaults |

## Core features used (core 1.13.0)

Component separators with `recovery:` and up to four outlets, design specifications on a feed flow
with a mole fraction target (ADR 0070), a conversion step for each heater's combustion,
`emission_estimates` per t of a stream and per GJ of a fuel exchange, a consumable, cut-offs with
amounts, energy allocation with per-product properties, the balance-output contract (library ADR
0027).

## Core limits hit (each a candidate core issue)

- **L-1: no petroleum fraction in a flowsheet.** Pseudocomponents are not accepted by the flowsheet,
  propagate, the property packages or the simulation, and the assay characterisation stops below
  the vacuum gas oil (SRC-3); the crude is 32 defined surrogates (D-003). core#44; a comment with
  this case was prepared but posting it was refused by the session's permissions (text in the PR).
- **L-2: no fractionator energy model.** Core writes no duty for a component-split column with side
  draws and pumparounds; the column heat balances, the pumparound and condenser split and the heat
  recovery to the preheat are in scripts/balance.py (D-006, D-010). core#400 asks for condenser and
  reboiler duties of component-split columns; a comment for the fractionator case was prepared, not
  posted (as L-1).
- **L-3: the surrogates' volatility is not the cuts'.** A flash of the lumps would vaporise the
  wrong share (all the residue at 400 degC and 7 kPa), so the vaporised share at each heater outlet
  is set by design (D-006, D-008), not computed. Part of L-1; no separate issue.
- **L-4: no heat exchanger network from energy streams.** The preheat trains are exchanger groups
  fed by sources the script matches; `cheme process pinch` needs a recorded simulation run. A
  modelling choice of the concept stage; no issue.

## Open inputs

- A pseudocomponent crude model with the cuts' real volatility, so that the flash zone vaporisation
  and the overflash come from the crude instead of a design choice; cut overlaps.
- Measured or licensor pumparound duties, draw temperatures and reflux; a designed preheat network
  with fouling and the desalter/brine exchanger; heat losses.
- The amine and chloride chemistry of the overhead (neutraliser, inhibitor and caustic doses).
- Methane, H2S and cracked gas of the overhead and vacuum system for a fuel gas product.
