# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes. The numbers
live in `process/*.yaml` and the scripts; this file gives the reasons. Issue #612 upgraded the
Tier 1 manifest-only entry in place to this concept-stage Tier 2 entry (D-012).

Status: concept stage, unreviewed. Core v1.13.0.

## Source register

Facts and numbers only, in our own words; no table, figure or passage is copied (library
CLAUDE.md).

| id | source | what is used | status | used in |
|---|---|---|---|---|
| SRC-1 | European Commission, JRC/EIPPCB (2007) Reference Document on Best Available Techniques for the Manufacture of Large Volume Inorganic Chemicals - Ammonia, Acids and Fertilisers (LVIC-AAF BREF), chapter 5, https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/lvic_aaf.pdf | 5.2.1-5.2.2 (wet process about 95 % of EU phosphoric acid; the attack through monocalcium phosphate; DH at 26-32 % P2O5 and 70-80 C, HH at 40-52 % and 90-110 C; flash cooler; four to five t gypsum per t P2O5; at least two wash stages, vacuum filtration, tilting pan, rotary table or belt; Morocco 47.5 % of EU rock supply in 2004); Table 5.2 (Khouribga: 33.4 % P2O5, 50.6 % CaO, 1.9 % SiO2, 4 % F, 4.5 % CO2, 0.4 Al2O3, 0.2 Fe2O3, 0.3 MgO, 0.7 Na2O, 0.1 K2O, 1.6 % SO3); Table 5.3 (Khouribga 185 ppm U3O8, 15 ppm Cd); 5.2.2.2 (grinding 15-18 kWh per t rock); 5.2.2.4 (forced-circulation evaporators, single effect, graphite or stainless heaters, rubber-lined steel); 5.2.2.6 and 5.4.7 (2-4 % F in rock; HF to H2SiF6 with silica; in DH most F leaves with the evaporator vapours; Table 5.9 the DH distribution, which prints 3 % for the flash cooler where its source, SRC-2, prints 2; 20-25 % fluosilicic acid; 99 % or more recovery with two or more absorbers; 5 mg/Nm3 = 40 g F per t P2O5 for new plants); Table 5.5 (rock 2.6-3.5 t, Nilefos 2.6-3.3; H2SO4 Nilefos 2.4-2.9 t; process water 4-7 m3 without scrubber water; cooling water 100-150 m3; power 120-180 kWh, Nilefos 170-180; steam 0.5-2.2 t, Nilefos 1.9-2.4 t, all per t P2O5); Table 5.6 (Nilefos fluoride 90-135 g/t); 5.4.1 (DH: P2O5 efficiency 94-96 %, losses mostly co-crystallised, gypsum with 0.75 % P2O5; modified DH more than 97.5 %); 5.4.13 (all EU plants dispose on land; closed systems for gypsum and stack water; run-off treated for years after closure; uses of phosphogypsum) | read (chapter 5 text of the JRC PDF, 2026-12-03); EU publication, reuse authorised with acknowledgement; facts only | D-001 to D-011, D-013 |
| SRC-2 | EFMA (2000) Best Available Techniques for Pollution Prevention and Control in the European Fertilizer Industry, Booklet No. 4: Production of Phosphoric Acid (Fertilizers Europe), https://www.fertilizerseurope.com/wp-content/uploads/2019/08/Booklet_4_final.pdf | 2.2 (chemistry); 2.3.1 (DH: 26-32 % P2O5, 70-80 C, flash cooler, 4-6 % P2O5 losses mostly co-crystallised, high concentration energy, five t gypsum per t P2O5, filtration and washing, forced-circulation evaporators); 2.4 (typical DH fluorine distribution: acid 15, phosphogypsum 43, reactor off-gas 5, flash cooler vapour 2, concentrator vapour 35 %; HF -> SiF4 -> H2SiF6 and its decomposition in the evaporator); 2.4.1 (evaporator vapour under vacuum: one scrubbing stage, 17-23 % fluosilicic acid, 83-86 % recovery; direct-contact condenser takes the rest); 2.5 (gypsum disposal on land, closed water loop); 4.1 (rock 2.6-3.5 t, process water 4-7 m3, cooling water 100-150 m3, power 120-180 kWh with grinding at the top, steam 0.5-2.2 t per t P2O5; LP exhaust steam of a sulfuric acid plant); 4.2 (merchant acid 52-54 % P2O5, plants up to 1200 t/d P2O5, fluosilicic acid 20-25 % and 20-30 kg per t P2O5); 4.3 (closed-loop plants have no effluent; about 5 t phosphogypsum); 7 (hydrogen from acid on poor steels, fluoride gases in storage tanks); 8.1.1 (new plants: 5 mg/Nm3 F, 40 g/t; dust 50 mg/Nm3); 8.2.1 (existing: 30 mg/Nm3 F, dust 150 mg/Nm3) | read (2026-12-03); facts only | D-001 to D-011, D-013 |
| SRC-3 | US EPA (1993, reformatted 1995) AP-42, 5th ed., Vol. I, section 8.9 Phosphoric Acid, https://www.epa.gov/sites/default/files/2020-09/documents/8.9_phosphoric_acid.pdf | 8.9.2.1 (93 % sulfuric acid normally used in the US; washing to at least 99 % recovery of the filtered acid; vacuum flash cooling of part of the slurry; concentration to 40-55 % P2O5 in two or three evaporators); 8.9.3.1 (fluorides mostly SiF4 and HF; 20-40 % of the F vaporises in concentration); Table 8.9-1 (controlled fluoride factors; ponds site-specific, not established experimentally) | read (2026-12-03); US government, public domain | D-006, D-007, D-011, D-013 |
| SRC-4 | processes/sulfuric-acid-1 (this library) | product ACID, 98.5 wt% H2SO4; its HP steam exported at a 0 share | library | D-004, D-011 |
| SRC-5 | IPCC (2006) Guidelines for National GHG Inventories, Vol. 3, ch. 2, section 2.1 | CO2 of carbonates released by acid treatment counted where it occurs (phosphoric acid named) | read for the Tier 1 entry (2026-11-05), not re-read | D-011 |
| SRC-6 | `chemicals` 1.5.2 (Caleb Bell, MIT), queried | formation enthalpies H2SO4(l) -814.0, H3PO4(l) -1271.7 kJ/mol (CRC), H2O(l) -285.825, HF(l) -302.43, CO2(g) -393.474 kJ/mol (ATcT); heat capacities H3PO4(l) 145.0, H2SO4(l) 138.9, H2O(l) 75.3, CO2(g) 37.1, SiF4(g) 73.6 J/(mol K) (CRC standard table), gypsum 46.8 cal/(mol K) (Perry's table, 282-373 K) | queried 2026-12-03; single facts (library ADR 0037) | process/reactions.yaml, scripts/balance.py, D-008 |
| SRC-7 | Robie, R. A. and Hemingway, B. S. (1995) Thermodynamic properties of minerals and related substances at 298.15 K and 1 bar pressure and at higher temperatures, U.S. Geological Survey Bulletin 2131, https://pubs.usgs.gov/bul/2131/report.pdf | formation enthalpies at 298.15 K: fluorapatite -6872.0, gypsum -2023.0, fluorite -1228.0, calcite -1207.4, quartz -910.7 kJ/mol; heat capacities at 298.15 K: fluorapatite 375.94, fluorite 67.68, calcite 83.47, quartz 44.59 J/(mol K) | read (2026-12-03); US government work, public domain; single facts | process/reactions.yaml, scripts/balance.py, D-008 |
| SRC-8 | CoolProp 8.0.0 (MIT), IAPWS-95 water, queried | heat of vaporisation 2320.57 kJ/kg at 348.15 K and 2295.31 kJ/kg at 358.15 K; saturated steam at 300 kPa(a): 406.67 K, condensing heat 2163.46 kJ/kg | queried 2026-12-03 | scripts/balance.py, D-008 |
| SRC-9 | processes/phosphoric-acid-1 at 265a0d4a (the Tier 1 entry) | its dataset `phosphoric-acid-dihydrate`: the model rock, the BREF and EFMA parameters, the reasoning on water and fluoride | library | D-003, D-012 |

## D-001 Route and boundary (2026-12-03)

Decision: the **wet dihydrate (DH) process** with sulfuric acid, as SRC-1 (5.4.1) and SRC-2
(2.3.1) describe it, to merchant-grade acid: rock grinding (ball mill), attack in agitated tanks
with the return acid, vacuum flash cooling, vacuum filtration (tilting pan or belt) with two
counter-current washes, phosphogypsum to a stack, single-effect forced-circulation vacuum
evaporation on LP steam to 54 % P2O5, fluorine recovered from the evaporator vapour as
fluosilicic acid, the attack tanks' off-gas scrubbed with water. Boundary: rock and sulfuric acid
at the gate to merchant acid in storage; the phosphogypsum stack and its pond water are outside
the plant and leave as wastes to a treatment (D-010).

Reason: DH is the most widespread wet process and takes any rock (SRC-2, 2.3.1); the wet process
with sulfuric acid is about 95 % of EU phosphoric acid (SRC-1, 5.2.1). Its open data (the BREF
and the EFMA booklet) cover the conditions, the consumptions, the fluorine distribution and the
emissions. The coverage entry lists DH as the market-mix variant.

Rejected and recorded: the hemihydrate process (40-52 % P2O5 directly, less steam, but limited
rock range; a later `phosphoric-acid-2`); the recrystallisation variants HDH, DH/HH and repulping
(higher efficiency, two filtrations; no open quantified design); the nitric acid route (covered
by npk-fertilizers-1's nitrophosphate process) and the hydrochloric route; the thermal process
from elemental phosphorus (food grade, energy-intensive, SRC-1 5.4.15); neutralising the fluorine
with lime instead of recovering it (SRC-1, 5.4.7: many companies recover it); disposal of the
gypsum to the sea (no longer accepted, SRC-1 5.4.13); indirect condensers (SRC-2, 2.4.1: an
option for low cooling-water temperatures, not the usual design).

## D-002 Capacity and product (2026-12-03)

1000 t/d P2O5 as merchant acid (ASSUMED; SRC-2 4.2: plants up to 1200 t/d), 8000 h/a. The design
specification `rate` sets the rock for 41 666.7 kg/h P2O5 in S33. The product is 54.0 % P2O5,
the top of the commercial 52-54 % (SRC-2, 4.2), held by the specification `conc`. It carries the
free sulfuric acid (3.9 wt%) and the fluorine the evaporator does not drive off (1.3 wt% H2SiF6);
the rock's Al, Fe, Mg and trace elements, the post-precipitated sludge and the solids content
(SRC-2 3.2: below 1 % guaranteed) are not modelled (L-2).

## D-003 The rock: a defined composition (2026-12-03)

The rock is the Khouribga analysis of SRC-1 Table 5.2 (the same row as SRC-2 Table 1), Morocco
being the EU's main supplier (SRC-1, 5.2.2.1.1), written as five minerals so that the reactions
can act on them (process/materials.yaml, stream S1):

| mineral | wt% | carries |
|---|---|---|
| fluorapatite Ca5(PO4)3F | 79.11 | all 33.4 % P2O5, 2.98 % F |
| fluorite CaF2 | 2.10 | the rest of the 4.0 % F |
| calcite CaCO3 | 10.23 | all 4.5 % CO2 |
| quartz SiO2 | 1.90 | the 1.9 % SiO2, reactive to fluosilicic acid |
| other gangue, inert (as SiO2) | 6.66 | Al, Fe, Mg, Na, K oxides, the 1.6 % SO3, organics, the oxygen-for-fluorine difference |

ASSUMED: sedimentary rock is francolite, a carbonate-substituted apatite (SRC-1, 5.2.2.1.1); the
model puts the carbonate into calcite and the excess fluorine into fluorite. It then carries
51.2 % CaO against the analysis's 50.6 %, so the sulfuric acid and the gypsum are about 1 % high;
the rock's SO3, which would save about 2 % of the acid, is not credited (it sits in the inert
lump), and its Al, Fe and Mg, which bind fluorine and some acid in practice, are inert. The rock
enters dry; the mill passes it unchanged (L-5).

The Tier 1 dataset wrote the same analysis as one unit 3 Ca10(PO4)6F2 + 4 CaCO3 + CaF2 + 5 SiO2
(33.6 % P2O5, all gangue as reactive silica, SRC-9); npk-fertilizers-1 keeps that unit (its texts
now say so).

## D-004 Attack, filtration and the water balance (2026-12-03)

- **Attack** (R-201, steps M201, R201, R202): the ground rock, the sulfuric acid (98.5 wt% of
  sulfuric-acid-1, SRC-4) and the return acid S4 meet in the attack tanks at 348.15 K, the middle
  of the DH's 70-80 C (SRC-1, 5.4.1). The reactions are process/reactions.yaml's A1 (apatite to
  phosphoric acid and gypsum), A1C (its co-crystallised share, D-005), A2 (calcite), F1 and F2
  (fluorine, D-006). In reality the rock first dissolves in the recirculated acid to monocalcium
  phosphate and the gypsum then precipitates with the sulfuric acid (SRC-1, 5.2.2); the net
  reactions are written, as conversions (L-1).
- **Free acid**: the specification `acid` sets the sulfuric acid for 2.0 wt% free H2SO4 in the
  filter acid, a sulfate excess that keeps the dihydrate crystallising. ASSUMED: neither source
  gives a figure (open input O-2). It ends in the product (3.9 wt%).
- **Return acid**: the first filtrate is split (S301) into the filter acid to concentration and
  the return acid; the specification `solids` sets the split so that the slurry to the filter
  holds 30 wt% gypsum (about 33 % of solids in all, ASSUMED; no source gives the slurry density).
- **Filter** (F-301, steps F301, F302, F303): one vacuum filter in three sections, specified cake
  filters (core ADR 0076): every solid to the cake; the cake holds 0.50 kg of liquor per kg of
  solid after the filtration, 0.45 after the first wash, 0.40 before and 0.33 after the second
  (about 25 wt% moisture in the cake to the stack); displacement washes with an efficiency of
  0.8 per unit wash ratio (all ASSUMED, no open cake data read). The second wash takes process
  water, the first the second wash's filtrate; the first wash's filtrate joins the return acid,
  as SRC-1 (5.2.2: at least two wash stages, filtrate and washings kept apart) describes.
- **Wash water**: the specification `wash` sets it so that the filter acid is 28 % P2O5, inside
  the DH's 26-32 % (SRC-1, 5.4.1). It comes to 5.4 t per t P2O5, inside SRC-2's 4-7 m3 of process
  water (scrubber water not included). The water leaves with the cake (25 %), as the gypsum's
  crystal water, with the flash cooler's vapour, and in the filter acid to the evaporator.
- Recycles: the return acid S4 and the second wash filtrate S19 are torn (core ADR 0060); with
  the six specifications propagate converges by Broyden in about 10 iterations.

## D-005 P2O5 losses and efficiency (2026-12-03)

The losses are set as ASSUMED shares of the apatite: 3.0 % co-crystallised with the gypsum
(reaction A1C, written as CaHPO4.2H2O), 1.0 % unattacked; the cake's washed liquor adds 0.03 %.
The resulting **P2O5 efficiency is 96.0 %**, the top of SRC-1's 94-96 % for DH (SRC-2: 4-6 %
losses, most co-crystallised). The shares were chosen with that range in view: the efficiency is
a design input more than a check. The washes recover more than 99.9 % of the soluble P2O5,
against AP-42's at least 99 % of the filtered acid (SRC-3), because the ideal displacement wash
has no channelling (L-2). The dry phosphogypsum holds 0.83 % P2O5 against the BREF's 0.75 %
(SRC-1, 5.4.1), which at 5 t per t P2O5 would mean an efficiency of about 96.4 %, slightly above
the BREF's range: the two BREF figures do not fit exactly, and the model lands between them.

## D-006 Fluorine distribution (2026-12-03)

The fluorine is made to divide as SRC-2's typical DH distribution (2.4): acid 15, phosphogypsum
43, reactor off-gas 5, flash cooler vapour 2, concentrator vapour 35 %. The model reaches 15.0,
43.0, 5.0, 2.0 and 35.0 % (the concentrator's share is then 29.6 % recovered as fluosilicic acid
and 5.4 % to the condenser). SRC-1's Table 5.9 reproduces SRC-2's table with 3 % for the flash
cooler (its column then sums to 101); we follow SRC-2. How:

- the rock's fluorite (25.5 % of its F) is not attacked and stays in the gypsum, with the
  unattacked apatite's (0.7 %);
- of the HF the attack frees, 22.7 % precipitates with the gypsum (F2, written as CaF2; in
  practice fluosilicates and fluoroaluminates, SRC-1 5.2.2.6), 67.8 % reacts with the quartz to
  H2SiF6 (F1, as SRC-2 2.4 writes the chain), and 9.5 % stays free and volatile;
- the attack tanks' off-gas takes 5/7 of the free HF (V201) and the flash cooler the rest (V202).
  The volatile fluorine is written as HF; SRC-3 says it is mostly SiF4 and HF;
- in the evaporator, 70 % of the H2SiF6 decomposes to SiF4 and HF (DEC; SRC-2 2.4, SRC-1 5.4.7)
  and leaves with the vapour, so 35 % of the rock's F reaches the vapour and 15 % stays in the
  acid. AP-42 gives 20-40 % of the F vaporised in concentration (SRC-3, 8.9.3.1).

## D-007 Concentration, fluorine recovery and the off-gas (2026-12-03)

- **Evaporator** (E-401): single-effect forced circulation under vacuum (SRC-1 5.2.2.4, SRC-2
  2.3.1), boiling the 54 % acid at 358.15 K (85 C, ASSUMED) on 300 kPa(a) steam (ASSUMED, below
  the temperature graphite and rubber-lined equipment are usually run at). The specification
  `conc` sets the water evaporated so that the product is 54 % P2O5; it is written as a complete
  separation of the water with part of it mixed back (S401, M401, L-4, L-6). 69.3 t/h (1.66 t per
  t P2O5) are evaporated. In practice two or three units in parallel (SRC-3: two or three
  evaporators).
- **Fluorine scrubber** (T-401): one stage on the vapour after an entrainment separator; 84.5 % of
  the vapour's fluorine absorbed (SRC-2 2.4.1: 83-86 %) as **20 wt% fluosilicic acid** (SRC-2:
  17-23 %; SRC-1: 20-25 %), its water set by the specification `fsa`. The rest goes to the
  direct-contact condenser and the pond water (SRC-2, 2.4.1). The silica that forms in a real
  scrubber is not modelled (the vapour carries SiF4 and HF in the ratio 1:2, which recombine to
  H2SiF6 without silica). 46.6 kg H2SiF6 per t P2O5, above SRC-2's normal 20-30 kg/t (D-013).
- **Off-gas scrubber** (T-201): water, 0.02 kg per kg of rock (ASSUMED; recycled pond water in a
  closed-loop plant, counted as fresh process water). 99.36 % of the off-gas fluorine absorbed,
  so that the stack carries **40 g F per t P2O5**, SRC-2's achievable level for new plants (8.1.1;
  SRC-1 5.4.7: 99 % or more with two or more absorbers). The carbonate's CO2 passes to the stack.
  The flash cooler's and the evaporator's non-condensables (air in-leakage) and the vacuum pumps'
  vents are not modelled (L-2); AP-42's controlled factors for evaporators and filters are small
  (SRC-3, Table 8.9-1).

## D-008 Energy balance and utilities (2026-12-03)

scripts/balance.py (library ADR 0027) gives every duty and power on one enthalpy basis (its
docstring): the minerals' and the gypsum's formation enthalpies and heat capacities (SRC-7,
SRC-6), the acids as pure liquids (SRC-6), water through IAPWS-95 (SRC-8), constant heat
capacities.

- **Attack and flash cooler**: A1 releases 432.3 kJ per mol of apatite, A2 109.3 kJ per mol of
  calcite (process/reactions.yaml); A1C is taken at A1's heat per mol of apatite (no open
  enthalpy of brushite read), F2 absorbs 14.2 kJ/mol, F1's heat is left out (no open enthalpy of
  H2SiF6). 28.2 MW, **2.4 GJ per t P2O5**, are released. With the feeds' sensible heat (rock and
  acid at 298.15 K, the return acid at 343.15 K) the attack tanks are adiabatic, and the flash
  cooler evaporates the water that holds them at 348.15 K: 36.6 t/h (0.88 t per t P2O5). That
  amount is set as V202's recovery and iterated with propagate (L-3); the script checks the two
  agree within 0.5 %. Left out: the heats of solution of the acids (L-2). The heat of diluting
  the 98.5 % acid is in A1 and A2, because their sulfuric acid reacts as the pure liquid.
- **Evaporator**: the filter acid heated from 343.15 to 358.15 K and the water evaporated at
  358.15 K: 46.1 MW, **1.84 t of 300 kPa(a) steam per t P2O5**, inside SRC-2's 0.5-2.2 t and below
  the one EU plant's 1.9-2.4 t (SRC-1, Table 5.5), which concentrates only a fraction. Left out:
  the heat of concentrating phosphoric acid and the boiling point elevation's effect on the
  vapour (L-2), both of which raise the steam; the SiF4 release's heat.
- **Cooling water**: the barometric condensers of the flash cooler (25.1 MW) and the evaporator
  (47.8 MW, condensates to 313.15 K) and the product acid cooler (1.7 MW, to 318.15 K): 1.79 MWh
  per t P2O5, about 154 m3 at a 10 K rise, just above the top of SRC-2's 100-150 m3. In practice the
  pond water of the stack cools the condensers.
- **Power**: 180 kWh per t P2O5, SRC-2's upper end with grinding (ASSUMED), of which the ball mill
  16.5 kWh per t of rock (SRC-1 5.2.2.2: 15-18), 51 kWh per t P2O5; the rest (agitators, slurry
  pumps, the filter's vacuum, the evaporator's circulation and vacuum, fans) lumped on P201.
- Steam level: LP 300 kPa(a), the exhaust steam of a sulfuric acid plant on an integrated site
  (SRC-2, 4.1); not linked to sulfuric-acid-1 (D-011).

## D-009 Hazards (2026-12-03)

- **Corrosive acids**: 98.5 % sulfuric acid (its dilution heat at the attack tanks' inlet),
  phosphoric acid, fluosilicic acid. Phosphoric acid on steels less resistant than 316 stainless
  releases hydrogen (explosive at 4-75 vol% in air), and fluoride gases build up in the acid
  storage tanks (SRC-2, 7): tank vents and the vents' ventilation are to be designed.
- **Fluorides**: HF and SiF4 in the attack tanks' off-gas, the flash cooler and the evaporator
  vapour, and in the fluosilicic acid; toxic by inhalation and on skin. The vacuum systems keep
  them contained; loss of vacuum or of the scrubbers' water releases them.
- **Loss of flash cooling**: the attack continues while rock and acid are fed; on our constant
  heat capacities the slurry would rise about 50 K, to boiling and foaming, and leaves the
  dihydrate's window of 70-80 C (SRC-1, 5.4.1) towards the hemihydrate (SRC-2, 2.2), which upsets
  the crystals and the filtration. The feeds are to be interlocked with the flash cooler. No runaway: the reaction is
  limited by the feeds.
- **Phosphogypsum stack**: acidic, fluoride-bearing pond water; radium co-precipitates with the
  gypsum (SRC-2, 2.2); stack stability and seepage (SRC-1, 5.4.13).
- **Rock dust** from unloading and grinding (SRC-2, 4.3.1).

## D-010 Phosphogypsum and its pond water: fate and LCI treatment (2026-12-03)

Decision: the phosphogypsum is a **waste to land disposal**, a lined stack with seepage
collection and a closed water loop, the only practice in the EU (SRC-1, 5.4.13; SRC-2, 2.5.2 and
8.1.3). The cake (S21) leaves the filter with 25 % moisture, 5.0 t dry (6.6 t wet) per t P2O5,
carrying 0.83 % P2O5, 43 % of the rock's fluorine and the gangue. The condensates of the two
barometric condensers and the off-gas scrubber's liquor (S24, S25, S40; 2.6 t per t P2O5, 12.4 %
of the rock's fluorine) go to the stack's pond water, recycled to the plant (SRC-2, 4.3.2,
8.1.2).

LCI treatment: both are `treatment: {kind: waste}` outputs with the route stated, and both are
**reported gaps** (lca/lca.yaml): the shared vocabulary has no phosphogypsum stack, and the inert
landfill entry would be a guess for an acidic gypsum with P2O5, fluoride, cadmium and
radionuclides (CONTRIBUTING, "Gaps"). What a stack entry must hold is written in the gap: the
liner, the run-off and leachate treatment, the long-term emissions. Valorisation (plaster,
cement, SRC-1 Table 5.10) is not modelled: in the EU only one producer sells most of its gypsum
(SRC-1, 5.4.13). The Tier 1 dataset counted the closing water as wastewater to treatment,
conservatively; here it is the pond water's, part of the same stack system.

## D-011 Preliminary gate-to-gate LCI (2026-12-03)

`cheme assess lca --write` from the flowsheet, per kg of merchant acid (0.540 kg P2O5).

- **Linked** (lca/mappings.yaml): the sulfuric acid to sulfuric-acid-1 (`product:ACID`, kg of
  98.5 % acid as this entry counts it, the Tier 1 link kept); the three process waters to the
  shared water entry; the LP steam as heat delivered (kWh) to the shared steam-heat entry.
  Electricity and the heat to cooling water link through the shared entries in the Atlas build.
- **Gaps**: the phosphate rock (no library producer, no shared entry), the phosphogypsum stack and
  the pond water (D-010). The pond water is named `phosphogypsum` in lca/mappings.yaml: through its
  manifest chemical `wastewater` it would otherwise link the shared wastewater treatment
  (activated sludge), which is not its fate (review of #622).
- **Fluosilicic acid**: a co-product sold for aluminium fluoride and fluorides (SRC-1, 5.4.7). It
  leaves burden-free under the cut-off (`free: true`, allocation none), the library's treatment of
  the same by-product in hydrogen-fluoride-1. Recorded as a deviation from the hierarchy (no
  prices; mass on the solution would give it about 11 %, on the H2SiF6 about 2.5 %): all burden to
  the acid is the conservative bound. The Tier 1 dataset used mass allocation.
- **Steam**: the shared background, not sulfuric-acid-1's export: that plant exports HP steam at a
  0 share, and linking to it would make the steam burden-free; an integrated site's real benefit
  is a sensitivity for a later study.
- **Emissions**: the rock's carbonate CO2 (140 kg per t P2O5, IPCC's acid-induced release, SRC-5;
  geogenic, counted as fossil) and the stack's 40 g F per t P2O5 as HF. HF has no identity in
  core's crosswalk; the shared `lci/mappings.yaml` `biosphere: HF` entry (ecoinvent elementary
  flows 3.9, Hydrogen fluoride, air, the identity aluminium-1's Tier 1 dataset carried inline),
  added with this entry, links it in the Atlas build; aluminium-1's Tier 2 design (#661) uses the
  same entry. The other components of the off-gas's template are 0.
- **Cut-offs and exclusions**: the steam for the heat of concentration and the boiling point
  elevation's superheat in the evaporator (an ASSUMED 0.05-0.1 t of steam per t P2O5, L-2), so
  that the lower estimate of feed:LPS travels with the dataset; rock dust (an ASSUMED 150 g per t
  P2O5, the order of SRC-2's dust limits without a gas volume); fluoride from the stack and ponds (not established, SRC-3); the
  rock's cadmium, other metals and radionuclides (not in the model rock); the scrubbers' and
  condensers' non-condensables; infrastructure.

## D-012 Tier 1 against Tier 2, and what happens to the Tier 1 dataset (2026-12-03)

The hand-written Tier 1 dataset `lca/datasets/phosphoric-acid-dihydrate.yaml` is **removed**: a
process keeps one dataset from its flowsheet, as vcm-1, adipic-acid-1 and phthalimide-1 did. Its
sources are kept (SRC-1, SRC-2, SRC-3, SRC-5) and no library entry linked it. Per t P2O5:

| | Tier 1 | Tier 2 | why |
|---|---|---|---|
| rock, t | 3.13 | 3.12 | 95 % against 96.0 % efficiency; the Tier 2 rock 33.4 % P2O5 against 33.6 % |
| H2SO4 (100 %), t | 2.53 | 2.66 | the free acid (2 wt% in the filter acid, 0.07 t) and less fluoride as CaF2 in the gypsum |
| phosphogypsum, dry t | 4.98 | 4.99 | |
| electricity, kWh | 180 | 180 | the same EFMA upper end; now with the mill apart |
| steam, t | 2.2 (EFMA upper end) | 1.84 | from the energy balance (D-008) |
| process water, m3 | 5.5 | 5.4 (+ 0.25 scrubbers) | from the wash specification |
| fluosilicic acid, kg H2SiF6 | 25 (EFMA midpoint) | 46.6 | from the distribution and the scrubber (D-006, D-007) |
| CO2, kg | 145 | 140 | the rock's CO2 4.5 % against 4.6 % |
| F to air, g | 40 | 40 | the same EFMA new-plant level |
| product | 53.97 % P2O5, 1.0 % F | 54.0 % P2O5, 3.9 % H2SO4, 0.6 % F | free acid now carried |

## D-013 Benchmarks (2026-12-03)

`benchmarks/phosphoric-acid.yaml` binds the new dataset by its new keys, with the P2O5 content
and the other factors as named constants. Rock 3.12 t/t, inside EFMA's 2.6-3.5; sulfuric acid
2.66, inside the Nilefos 2.4-2.9; dry phosphogypsum 4.99, inside the BREF's 4-5 (at its top);
P2O5 efficiency 96.0 %, at the top of the BREF's 94-96 % (not independent, D-005); process water
5.4, inside EFMA's 4-7; steam 1.84 t/t, now bound to EFMA's 0.5-2.2 because it is calculated (the
Tier 1 bound it to Nilefos); electricity 180, at the top of the Nilefos 170-180 (not
independent). Two are outside and explained: the fluosilicic acid, 46.6 kg/t against EFMA's
normal 20-30 (this rock's 4.0 % F is the top of 2-4 %, the whole acid is concentrated, and the
model takes EFMA's own distribution and scrubber recovery, which together give more than its
yield range), and fluoride to air, EFMA's new-plant level against AP-42's lower US factors.

## D-014 Consumers (2026-12-03)

`grep` of `processes/*/lca/mappings.yaml`, `lca/lca.yaml` and the datasets for phosphoric acid:

- **npk-fertilizers-1** takes no phosphoric acid: it is the nitrophosphate (ODDA) route, which
  digests the rock with nitric acid. It shares the rock analysis; its texts are updated (D-003).
- **ethanol-1**'s `consumable:phosphoric-acid` is catalyst-grade acid counted as 100 % H3PO4,
  kept unlinked (`atlas: false`) on purpose; its note now quotes this entry's product.
- **sodium-cyanide-1**'s phosphate make-up (100 % H3PO4, an ASSUMED placeholder) and
  **monoclonal-antibody-1**'s sodium phosphate stay declared gaps: neither counts merchant acid,
  and a link would need a 100 % H3PO4 proxy (a shared estimate proxy, its own PR).

No library plant consumes merchant acid yet; a phosphate fertiliser (MAP/DAP, TSP) entry would.

## Method and dependency table

| quantity | method | depends on |
|---|---|---|
| S1 (and S22) | design specification `rate` (core ADR 0070), S22 following S1 | 1000 t/d P2O5 (D-002) |
| S3, S20, S37 | specifications `acid`, `wash`, `fsa` | free acid 2 % (O-2), 28 % P2O5 (SRC-1), 20 % H2SiF6 (SRC-2) |
| S301 and S401 splits | specifications `solids`, `conc` | 30 % gypsum in the slurry (ASSUMED), 54 % P2O5 (SRC-2) |
| S4, S19 | tears (core ADR 0060) | the return acid and the wash loops |
| R201, R202, R401, R402 outlets | conversion steps | D-005 to D-007 |
| F301, F302, F303 outlets | specified cake filters with displacement washes (core ADR 0076) | D-004 |
| V201, V202, T201, E401, V402, G101 outlets | component separators (`recovery:`) | D-003, D-006, D-007, D-008 |
| V202's water share, P1, P2, Q1 to Q4 | scripts/balance.py (library ADR 0027) | SRC-6 to SRC-8, D-008 |

## Core features used (core 1.13.0)

Conversion steps with several reactions on one key (A1 and A1C on the apatite; F1 and F2 on HF);
specified cake filters with displacement washes in a counter-current chain (ADR 0076); component
separators with up to three outlets; six design specifications, two of them varying a splitter
fraction (ADR 0070); two tears (ADR 0060); solids as components (ADR 0025); BFD/PFD generation;
LCA dataset with treatment outputs, a free by-product, cut-offs.

## Core limits hit (each a candidate core issue)

- **L-1** No model of a reactive crystallisation from a slurry: the attack is written as
  conversions of net reactions, the losses and the fluorine split as ASSUMED shares.
- **L-2** No property package covers a concentrated phosphoric acid slurry with solids and
  dissolved fluorides (an electrolyte with solids; `property_method` a placeholder): the
  separators are specified splits, the filters ideal displacement washes, and the duties come
  from the script on constant heat capacities without heats of solution or concentration and
  without the boiling point elevation.
- **L-3** A design specification cannot target an energy balance: the flash cooler's water
  (V202's recovery) comes from the script and propagate is rerun until they agree. Existing core
  issue ChemE-as-Code/core#409 (a fuel for a firebox); this is a second case (an evaporation for
  an adiabatic reactor).
- **L-4** A design specification cannot vary a component separator's recovery: existing core
  issue ChemE-as-Code/core#401. The evaporator's strength is therefore set through a splitter
  (L-6).
- **L-5** propagate has no pass-through behaviour for size-reduction steps (DEXPI `Milling`,
  `Crushing`): the ball mill G101 is written as a component separator with a full recovery to its
  one outlet. The same gap as core#407 for an expander.
- **L-6** No evaporator to a concentration for a liquor of several solutes (the crystallizer's
  `evaporation.concentration` serves one solute and a crystal): the evaporator is a complete
  separation of the water (E401) with part of it mixed back (S401, M401), a modelling device that
  the PFD shows as two junctions.

## Open inputs

- O-1 Plant data for the cake (liquor per kg of solid, wash efficiency, channelling) and the
  slurry's solids content.
- O-2 The free sulfate of the attack liquor (here 2.0 wt% H2SO4, ASSUMED) and the merchant acid's
  sulfate specification.
- O-3 An open figure for the heat of the DH attack and for the heat of concentration of
  phosphoric acid, to check the flash cooler and the steam.
- O-4 The rock's minor oxides (Al, Fe, Mg, Na) in the fluorine chemistry (fluosilicates,
  fluoroaluminates, sludge) and its trace elements and radionuclides.
- O-5 An open LCI of phosphate rock and of phosphogypsum stacking (the two gaps).
