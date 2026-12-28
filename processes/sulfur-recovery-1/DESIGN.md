# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Sulfur recovery from refinery acid gas by the modified Claus process with a selective oxidation
tail gas stage, issue ChemE-as-Code/process-library#623, a continuous Tier 2 entry of the
library. Concept stage: design basis, balanced BFD/PFD solved by core, energy balance, equipment
list and a preliminary gate-to-gate LCI. Out of scope here: P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-12-03): library `main` at 265a0d4a with the core pin v1.13.0, and the Tier 1
entry of this folder (`process.yaml`, `README.md`, a hand-written dataset
`sulfur-claus-catalytic-oxidation-tgtu` per t of sulfur from the REF BREF's utility ranges and
recovery median and AP-42's incinerator factors, with an H2S-only feed and the steam given no
burden). This change keeps the entry's id, coverage rank (48), family and route category
(catalytic direct oxidation tail gas unit), replaces the Tier 1 dataset by the one generated from
the flowsheet (D-012) and decides the functional unit and multi-functionality under the library's
cut-off rules (D-010). Templates: `propylene-oxide-1` and `vcm-1` (upgrades in place,
balance-output script, conversion duties on the elements basis), `sulfuric-acid-1` (sulfur
furnace and converters as adiabatic conversion steps), `waste-incineration-1` (a waste entering
free, the recovered products allocated). Requires cheme-as-code 1.13 (plant.yaml).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | Barthe, P., Chaugny, M., Roudier, S., Delgado Sancho, L. (2015) Best Available Techniques (BAT) Reference Document for the Refining of Mineral Oil and Gas (REF BREF), EUR 27140 EN, doi 10.2791/010758 | section 3.23.2 and Figure 3.36 (47 sites: recovery 93 to 99.99 %, median around 98.5 %; the configurations, "2-stage Claus + Superclaus" among the most frequent); section 4.23.5.2.1 (Claus: dissolved H2S 200 to 500 ppm by weight in the sulfur; Table 4.82: two reactors, 87 data sets, observed 92.4 to 97.8 %, median 96.1 %, typical 95 to 96.5 %; three reactors 96.0 to 98.4 %, median 97.0; Table 4.83, footnote: a 100 t/d SRU fed with 80 % acid gas (95 % H2S) and 20 % sour water stripper gas (56 % H2S, 43 % NH3); Table 4.84: spent catalyst mainly Al2O3, knock-out drum water 0.02 m3/h; Table 4.85: fuel 1000 to 1600 MJ/t, electricity 60 to 75 kWh/t, steam produced 1500 to 2000 kg/t, cooling water 0 to 20 m3/t at 10 K, a 20 000 t/yr SRU); section 4.23.5.2.2 (the Claus process alone 94 to 96 % with two stages, 96 to 98 % with three; SUPERCLAUS the most used direct oxidation process: excess H2S in the Claus plant, selective oxidation of the remaining H2S over alumina coated with iron and chromium oxides, downstream of two or three Claus reactors; Table 4.87: + SuperClaus 98 to 99.3 % for a two-stage base, upper level the guaranteed maximum; Table 4.89: catalytic direct oxidation, 26 data sets, observed 95.5 to 99.3 %, median 98.5 %, typical 98 to 99 %; Table 4.88: spent Claus catalyst pyrophoric, purged with N2); Table 3.88 (one site, 0.58 kg NOx and 0.15 kg particulates per t from limit values); Annex 8.6 B.4 (acid gas as a H2S + b hydrocarbons (as C2H6) + c inerts (as CO2); case 2, 90 % / 0.5 % / 9.5 %, "a typical AG composition"; fuel gas to acid gas mass ratio of 4 % "an average value") | read (JRC PDF, text extracted, 2026-12-03); EU publication, reuse authorised with acknowledgement; facts only | D-001, D-003, D-006, D-007, benchmarks |
| SRC-2 | US EPA (2015) AP-42, 5th ed., Vol. I, section 8.13 Sulfur Recovery (4/15) | 8.13.1: 90 to 95 % of recovered sulfur by the Claus process; 8.13.2: reactions 1 to 3, about one third of the H2S burnt, furnace 980 to 1540 degC at rarely more than 70 kPa(g), waste heat boiler raising high to medium pressure steam, about 80 % of the heat released recoverable, 65 to 70 % of the sulfur recovered from the furnace's condenser, converters at 200 to 315 degC with activated alumina or titania, each catalytic stage recovering about two thirds of the incoming sulfur, 95 to 97 % overall with the catalytic stages; side reactions 4 to 6 (COS, CS2); 8.13.3: 92 to 97 % without and 99 to 99.9 % with tail gas treatment, two beds 92 to 95 %, three 95 to 96 %, four 96 to 97 %, the Claus reaction limited to 97 to 98 %; incinerators at 650 degC or more; Table 8.13-1 (footnote d: SO2 from the recovery); Table 8.13-2 (NOx 0.22, CO 1.3, THC 0.040 lb/ton of sulfur produced) | read (EPA PDF, text extracted, 2026-12-03); US government work, facts only | D-005 to D-007, D-011, benchmarks |
| SRC-3 | Lagas, J.A., Borsboom, J., Berben, P.H. (1988) The SUPERCLAUS Process, 38th Laurance Reid Gas Conditioning Conference, Norman, Oklahoma, pp. 41-59 | the thermal stage at about 1200 degC with one third of the H2S burnt, 65 to 70 % of the H2S converted there; the gas cooled to about 160 degC in the condensers; reheated to about 200 to 250 degC before each Claus reactor; SUPERCLAUS-99: the Claus section with excess H2S, 0.8 to 3.0 vol% H2S after the second reactor, controlled by an analyser on a trim air valve; the excess H2S costs 1 to 2 % of the Claus conversion; air added in excess of the H2S before the third, selective oxidation reactor; the catalyst converts H2S with excess oxygen to sulfur at more than 90 %, forms very little SO2, has no Claus activity and does not oxidise H2, CO or other combustibles; overall more than 99 % (Figure 4, curves for 85, 90 and 95 % oxidation efficiency) | read (open PDF of the conference archive at ou.edu, text extracted, 2026-12-03); facts only | D-001, D-005, D-006, D-009 |
| SRC-4 | Szargut, J., Morris, D.R., Steward, F.R. (1988) Exergy Analysis of Thermal, Chemical, and Metallurgical Processes, Hemisphere | standard chemical exergy of rhombic sulfur, 609.6 kJ/mol | value as cited in the open literature (as hydrogen-1 cites the same book for H2); not re-read | D-010 |
| SRC-5 | US Geological Survey (2024) Mineral Commodity Summaries, Sulfur, pp. 172-173 | most sulfur from processing fossil fuels; in the US from refineries, gas plants and coking plants | read by the Tier 1 entry (2026-11-05), not re-read | D-001 |
| SRC-6 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (core's environment, C. Bell, MIT); CoolProp 8.0.0 (MIT) | ideal-gas formation enthalpies (CRC for H2S and SO2, TRC for S8, ATcT for H2O, CO2, C2H6, CH4), entropies and heat capacities fitted to thermo's TRC or WebBook correlations up to 2200 K (`cheme chemistry thermo --fit`); sulfur: solid heat capacity (PERRY151), heat of fusion 1721 J/mol, liquid heat capacity (WEBBOOK_SHOMATE); water vapour pressure and steam enthalpies (IAPWS-95) | open-source packages queried 2026-12-03; single values with their source (library ADR 0037); the underlying works were not read here | materials, scripts/balance.py, scripts/allocation_exergy.py, D-003, D-004, D-008 |
| SRC-7 | processes/hydrotreating-1, hydrocracking-1, sulfuric-acid-1, thionyl-chloride-1, waste-incineration-1, hydrogen-1 (this library) | the treaters' H2S outputs; the consumers' sulfur feeds; the free waste and exergy allocation of waste-incineration-1; the exergy allocation of exported steam in hydrogen-1 (D-013) | library, internal | D-010, D-012 |
| SRC-8 | GPSA Engineering Data Book (section 22); Kohl, A., Nielsen, R. (1997) Gas Purification, 5th ed.; Mokhatab, Poe and Mak (2015) Handbook of Natural Gas Transmission and Processing, ch. 13 | - | not read (licensed); named for the next stage (Claus equilibrium, converter temperatures above the sulfur dew point, COS and CS2 hydrolysis) | leads only |

## D-001 Route and boundary (2026-12-03)

Decided: the modified Claus process on refinery amine acid gas with a catalytic direct oxidation
tail gas stage of the SuperClaus type, as the Tier 1 entry chose: a thermal stage (burner,
reaction furnace, waste heat boiler, first sulfur condenser), **two** catalytic Claus stages
(reheater, converter, condenser), a selective oxidation stage with its own air (reheater,
reactor, final condenser), a thermal incinerator on natural gas and the stack; the condensers'
sulfur runs to a pit and is pumped to storage. The boundary is the unit: acid gas from the
refinery's amine regenerators, air, natural gas and electricity in; liquid sulfur, exported HP and
LP steam and the flue gas out.

Why: the Claus process makes 90 to 95 % of the recovered sulfur (SRC-2), and catalytic direct
oxidation is the largest tail gas category of the BREF's recovery measurements (26 of 61 data
sets, SRC-1 Table 4.89). "Two-stage Claus + SuperClaus" is the configuration of the BREF's cost
and CO2 comparisons and among the most frequent in its installed base (SRC-1 Tables 4.83, 4.92,
Figure 3.36). Two Claus stages, not three: SRC-3's SUPERCLAUS-99 has two Claus reactors before
the oxidation reactor, and the BREF names two-stage Claus as the most common in Europe.

Rejected: an amine-based tail gas unit (SCOT type, hydrogenation and amine absorption with the
acid gas recycled), which reaches 99.5 to 99.95 % (SRC-1 Table 4.87) but needs a hydrogenation
reactor, a quench and an amine loop; it is the other large category and a candidate for a second
entry. A sub-dew point unit (Sulfreen, CBA): cyclic beds that core's steady-state flowsheet can
show only as an average. A third Claus stage instead of the oxidation stage (96 to 98 %).
Oxygen enrichment (raises capacity, not recovery, SRC-1). Liquid redox processes (small loads).

## D-002 Capacity and operating hours (2026-12-03)

100 t/d of liquid sulfur (4.167 t/h), 8000 h/a (33 kt/a), ASSUMED: the reference SRU of the
BREF's comparisons (SRC-1 Tables 4.83, 4.87, 4.92); the BREF's utilities are for a 20 000 t/yr
unit. Every LCI figure is per t of sulfur, so the size affects only the absolute flows.

## D-003 Feeds (2026-12-03)

- **Acid gas** (S1): the BREF's typical refinery acid gas, Annex 8.6 B.4 case 2: 90 % H2S, 0.5 %
  hydrocarbons and 9.5 % inerts, which the BREF takes as ethane and CO2 (SRC-1). Read as a dry
  composition (the annex gives its concentrations on dry gas unless it says otherwise), saturated with water at the amine
  regenerator's reflux drum, ASSUMED 318.15 K and 170 kPa(a): IAPWS-95 gives 9.595 kPa, so 5.644
  mol% water and 84.92 mol% H2S. The BREF's annex calls case 1 (100 % H2S) the gas of a fuel gas
  amine unit and case 3 (80 % H2S, 19 % CO2) an FCC gas; case 2 is its mix.
- **No sour water stripper gas** (no NH3): the stub's H2S-only scope widened to the amine acid gas
  only. A refinery SRU usually takes the SWS gas too (SRC-1 Table 4.83's example has 20 %, with
  43 % NH3); its ammonia needs a furnace above 1350 degC (SRC-1) and burns to N2 and water with
  more air. Left out: an open input.
- **Air**: dry air (78.08 N2, 20.95 O2, 0.93 Ar mol%) without its 0.04 % CO2, which would leave the
  stack as a false fossil emission, normalised; humidity left out. Three flows, each set by a
  design specification (D-005 to D-007).
- **Natural gas** to the incinerator, taken as methane (D-007).

## D-004 Components and the sulfur species (2026-12-03)

Ten components with ideal-gas data (SRC-6). Elemental sulfur is one component, **S8**, in the
gas and in the liquid. Below about 700 K the vapour is mostly S8 and S6; in the furnace, at about
1600 K, it is mostly S2. The model's furnace is lumped with the waste heat boiler (D-005), whose
outlet at 623 K holds S8, so the energy balance from the feed to the boiler's outlet is exact by
Hess's law whatever the species inside. The furnace temperature is checked separately with the
sulfur as S2 (scripts/balance.py: 1603 K, 1330 degC, inside AP-42's 980 to 1540 degC and near
SRC-3's about 1200 degC; an adiabatic furnace without heat loss and without the endothermic
dissociation that equilibrium adds, so an upper value). Liquid sulfur's enthalpy (D-008) is
outside core's ideal-gas data (L-3). COS, CS2, H2 and CO, which form in the furnace (SRC-2
reactions 4 to 6), are not components (L-4).

## D-005 The thermal stage: three conversion steps (2026-12-03)

A conversion step converts its reactions on its *inlet* flows at once, so a series reaction
(SO2 formed, then consumed) needs two steps, and a reaction keyed on the oxygen needs the
hydrocarbons burnt before it. The furnace is therefore three steps (L-2):

- **R101**: the hydrocarbons burn completely (HC_OX), ASSUMED, as the BREF's flue-gas method does.
- **R102**: all the oxygen left burns H2S to SO2 (H2S_BURN, key O2): the burner's air is
  substoichiometric, so the share of H2S burnt follows from the air. R101 and R102 are adiabatic
  lumped states (S4 at 419 K, S5 at 1661 K), not temperatures of the real flame.
- **R103**: the Claus reaction of the furnace (CLAUS, 70 % of the SO2) and the waste heat boiler
  to 623 K (350 degC, ASSUMED: above the sulfur dew point, the boiler's tubes hot). Its energy
  stream Q1, written by core, is the boiler's net HP steam after the three reheaters (Q2 to Q4).

The **furnace air** is a design specification: 1.5 mol% H2S in the gas after the second Claus
condenser (S15), inside the 0.8 to 3.0 vol% to which SUPERCLAUS-99 controls it (SRC-3: main air
on the acid gas flow, trim air on an analyser after the second reactor). The result: 31.9 % of
the H2S burnt, a little less than the one third of the normal Claus ratio (SRC-2, SRC-3), and
H2S:SO2 = 2.44 at the furnace's outlet instead of 2.

## D-006 Stage conversions and recoveries (2026-12-03)

The conversions are not predicted (no Claus equilibrium with sulfur speciation in core, L-1); they
are ASSUMED so that each stage lands on its sourced recovery. The results (scripts/balance.py,
sulfur to the pit per S in the acid gas):

| stage | conversion (ASSUMED) | recovered | cumulative | source and where the model lands |
|---|---|---|---|---|
| thermal (E-101) | CLAUS 70 % of the SO2 in R103 | 67.07 % | 67.07 % | 65 to 70 % (SRC-2, SRC-3): inside, near the middle |
| first Claus (R-201, E-201) | CLAUS 85 % of the SO2 | 24.43 % | 91.50 % | AP-42: about two thirds of the incoming sulfur per stage; here 74 % of the incoming 32.9 % |
| second Claus (R-202, E-202) | CLAUS 85 % of the SO2 | 3.66 % | 95.16 % | the SO2 runs out with excess H2S (SRC-3), so 43 % of the incoming 8.5 %; the cumulative 95.16 % is inside the BREF's typical 95 to 96.5 % for two reactors (Table 4.82) and about 1 % below its median 96.1 %, the low end of SRC-3's 1 to 2 % loss for excess H2S; above AP-42's 92 to 95 % for two beds |
| selective oxidation (R-301, E-301) | SOX 72.2 % of the H2S to sulfur, H2S_OX 5 % to SO2 | 3.34 % | 98.50 % | the whole chain at the BREF's median for catalytic direct oxidation (Table 4.89: 98.5 %, observed 95.5 to 99.3 %) |

The selective oxidation's 72.2 % is set for the 98.5 % and is a lumped operating figure, not the
catalyst's: SRC-3 gives more than 90 % for its fresh catalyst and more than 99 % overall, and the
BREF's Table 4.87 gives 98 to 99.3 % (the vendor's guaranteed maximum). The BREF median is a
daily average over 26 data sets at all points of the catalyst cycle; what the model does not
carry (COS and CS2, which the selective catalyst does not oxidise, sulfur vapour and mist leaving
the last condenser, air ratio swings, catalyst age) is lumped into this stage. The LCI chooses the
EU operating median over the design figure; the remaining 1.5 % of the sulfur leaves the stack as
SO2 either way. The SO2 the Claus section leaves (0.07 mol%) passes R-301, which has no Claus
activity (SRC-3). Oxidation air: 1 mol O2 per mol H2S at R-301, twice the reaction's need,
ASSUMED (SRC-3 only says in excess).

Every condenser takes all the sulfur vapour (recovery 1.0); the gas leaves at 433 K (SRC-3: about
160 degC). Reheats: R-201 to 513 K, R-202 and R-301 to 483 K (SRC-3: 200 to 250 degC; AP-42: the
converters at 200 to 315 degC); the adiabatic outlets are 591, 496 and 559 K. The margin of
R-202's outlet (496 K) to the sulfur dew point was not checked here (an open input; Aspen's gas gives 29.6 K, D-014).

## D-007 Incinerator and stack (2026-12-03)

Thermal incinerator F-401 (R401): the tail gas's H2S and any sulfur burn to SO2 and the natural
gas burns completely, adiabatic, at 973 K (700 degC, ASSUMED above AP-42's 650 degC for burning
all H2S), with 2 mol% O2 in the wet flue gas (a design specification, ASSUMED). The fuel, 235 kg/h
(56.5 kg/t, 2.82 GJ/t LHV), is solved by scripts/balance.py for that temperature with the air of
the specification; it is 4.45 % of the acid gas by mass, near the BREF annex's "average" 4 %
(SRC-1), and above the BREF's 1000 to 1600 MJ/t (Table 4.85), which does not say what it covers.
No heat is recovered from the flue gas (some units superheat steam there): a conservative
choice for the fuel's use, recorded as an open input. Flue gas 16.9 t/h at 973 K, 0.31 mol% SO2.

## D-008 Heat and power: every energy flow (2026-12-03)

All in kW for the design case (4.167 t/h of sulfur). Q1 is core's conversion duty of R103 on the
elements basis (core ADR 0059), the rest from scripts/balance.py on the same ideal-gas data,
which reproduces Q1 (5324.4 against 5324.5 kW) and closes the plant's energy balance within
0.1 kW. Liquid sulfur from thermo 0.6.1 (SRC-6): the solid from 298.15 to 388.36 K (the
melting point of monoclinic sulfur; the rhombic to monoclinic transition is not counted), the heat
of fusion, the liquid to 433 K (L-3). HP steam saturated at 4500 kPa(a) (530.6 K) and LP steam
at 450 kPa(a) (421.1 K) from boiler feed water at 378.15 K, ASSUMED levels inside AP-42's "high to
medium pressure"; no heat losses; electric drives at 95 %, blowers at 75 % isentropic, the
sulfur pump at 50 %, all ASSUMED.

| stream | kW | what |
|---|---|---|
| Q1 | 5324.5 | waste heat boiler E-100, net HP steam export after the reheaters (core); gross 6023.8 kW |
| Q2 | 302.5 | HP steam to the first reheater H-201: 433 to 513 K |
| Q3 | 181.0 | HP steam to the second reheater H-202: 433 to 483 K |
| Q4 | 215.8 | HP steam to the third reheater H-301: 427 to 483 K |
| Q5 | 1091.7 | first condenser E-101, LP steam: 623 to 433 K, 2.84 t/h of sulfur condensed |
| Q6 | 706.3 | second condenser E-201, LP steam: 591 to 433 K |
| Q7 | 241.6 | third condenser E-202, LP steam: 496 to 433 K |
| Q8 | 502.4 | final condenser E-301, LP steam: 559 to 433 K |
| P1 | 179.4 | combustion air blower K-101 to 175 kPa(a), discharge 365 K |
| P2 | 8.41 | oxidation air blower K-301 to 135 kPa(a) |
| P3 | 0.516 | sulfur pump P-501 to 500 kPa(a) |

Per t of sulfur: 1278 kWh of HP steam (1.95 t) and 610 kWh of LP steam (0.95 t) exported, 3.16 t
raised before the reheaters take 0.26 t; 45.2 kWh of electricity; no cooling water (every
condenser raises steam; the BREF's 0 to 20 m3/t starts at 0). The steam for the sulfur pit coils,
the line jacketing and degassing, the boiler feed water pumps and blowdown are not counted
(cut-off entries of lca/lca.yaml). The benchmarks compare the steam, electricity and fuel with the
BREF (benchmarks/sulfuric-acid.yaml): steam above, electricity below, fuel above its range, each
with its reason.

## D-009 Hazards and operability (2026-12-03)

At concept stage, from the sources' general statements; no HAZOP.

- **H2S** in the acid gas (85 mol%) and the process gas: toxic at parts per million and
  flammable; the furnace's air ratio is the central control (SRC-3, the skill
  tech-gas-sulfur-recovery). A loss of air or flame is a release of acid gas to the incinerator
  or flare: burner management and a trip of the acid gas on flame failure belong to basic
  engineering.
- **Excess H2S operation** keeps the SO2 low but means air shortage in R-301 would convert its
  catalyst's oxides to sulfides; SRC-3 says excess oxygen regenerates it. The oxidation air is
  set at twice the need (D-006).
- **Furnace and incinerator** at about 1600 and 973 K, refractory-lined; COS, CS2 and ammonium
  salts (with SWS gas, not here) foul the converters (SRC-1, SRC-2).
- **Liquid sulfur** at 433 K: burns; must stay above its melting point (388 K) in jacketed lines;
  the converters must stay above the sulfur dew point or the catalyst plugs (SRC-2). A crash
  shutdown freezes sulfur in the beds.
- **Sulfur pit**: H2S released from the sulfur (200 to 500 ppm by weight dissolved, SRC-1)
  accumulates in the vapour space. It is toxic long before it is flammable, but without a sweep it
  can also reach its lower explosive limit (about 4 vol%, general data, not read here): pit fires
  and explosions are a known SRU hazard. The sweep (to the incinerator) is sized to hold the
  vapour space well below the LEL, the pit is steam-snuffed, and degassing lowers the H2S release
  (none of it modelled).
- **Sulfur fires**: liquid or solid sulfur burns to SO2 (pit, rundown, loading, spills), a toxic
  release; steam snuffing and fire fighting belong to basic engineering. Liquid sulfur's viscosity
  rises sharply above about 433 K, so the rundown and the pit are held at about 403 to 428 K in
  practice (the model's 433 K is its upper end, general data, not read here).
- **Waste heat boiler**: low water level or a tube failure with the furnace gas on the shell or
  tube side; the furnace is purged before light-off (burner management, basic engineering).
- **Spent Claus catalyst** is pyrophoric and is purged with nitrogen before unloading (SRC-1
  Table 4.88).
- **SO2** in the flue gas at 0.31 mol% before dispersion.

## D-010 Functional unit and multi-functionality (2026-12-03)

The unit does three things: it treats the refinery's acid gas (its purpose: H2S abatement), makes
liquid sulfur that the library's sulfuric-acid-1 and thionyl-chloride-1 consume, and exports HP and
LP steam. The library's convention decides which are the functions:

- **The acid gas enters free; the products are the sulfur and the steam.** docs/system-model.md
  section 3: material sent to recycling or energy recovery leaves its producer without burden,
  and the recycler carries the treatment. 98.5 % of the acid gas's sulfur is recovered as a
  traded product, so the SRU is a material recovery, as waste-incineration-1 is an energy
  recovery: there the waste enters free and the recovered electricity and heat are the products.
  So `feed:AG` is free in lca/lca.yaml, and the refineries' H2S outputs (hydrotreating-1
  `product:H2S`, hydrocracking-1 `product:H2S`) go to a new cut-off exclusion
  `acid-gas-to-sulfur-recovery` of lci/mappings.yaml (ADR 0042: an output links only to a
  treatment entry or a cut-off exclusion). The substitution variant credits them with the avoided
  market sulfur (a screening proxy, an upper bound). **Maintainer decision: open, applied under
  docs/system-model.md section 3** (as the precedent `spent-sulfuric-acid`). It changes two other
  entries' inventories (the refineries' H2S leaves them free) and puts on the sulfur everything
  the acid gas brings through the unit, including the acid gas's own CO2: 147 of the 317 kg CO2
  per t of sulfur, about 46 % of the gate-to-gate CO2, which in the refinery's own CO2 balance
  belongs to the amine units' gas.
- **Rejected: the SRU as a treatment service** (functional unit 1 kg of H2S treated, a `treatment:
  true` entry the refineries' H2S would link to, and the sulfur leaving it burden-free). It would
  put the recovery's burden on the refinery and give sulfuric acid a free sulfur. The cut-off
  model does that only for treatment without recovery (landfill, wastewater, incineration without
  energy recovery); ADR 0042's treatment entries are such services. A maintainer may still prefer
  it for refineries' footprints; the decision is recorded here and in the PR (open, above).
- **Functional unit**: 1 kg of liquid sulfur to storage (S28), as the Tier 1 entry had.
- **Allocation between the sulfur and the exported steam: exergy.** docs/system-model.md section
  2: exported steam is a co-product, allocated by energy or exergy, never credited in the cut-off
  build. Energy would weigh the sulfur's heat of combustion (about 9.3 MJ/kg) against steam that
  has none; exergy weighs both by their work potential. Sulfur 19048.6 kJ/kg (chemical 19014.3
  from SRC-4 plus 34.3 physical at 433 K), HP steam 1475.6 and LP steam 1039.8 kJ per kWh of heat
  (scripts/allocation_exergy.py): **sulfur 88.3 %, HP steam 8.7 %, LP steam 2.9 %**. It is a
  `deviation` in lca/lca.yaml (sulfur and steam are not products of one separation), as hydrogen-1
  does for its export steam. The Tier 1 entry's shares 1/0 (all to the sulfur) stay as the
  comparison. The steam carries no inventory_key, so the build does not offer this unit as a steam
  producer to the library's steam consumers (as waste-incineration-1).
- **The steam's shares are an upper bound** (review of #630): the energy balance has no heat
  losses and does not subtract the unit's own steam (cut-offs `heat-losses`, `pit-steam` of
  lca/lca.yaml), so it exports 2.91 t/t against the REF BREF's 1.5 to 2.0 t/t produced. Scaled to
  the BREF midpoint of 1.75 t/t, the shares would be sulfur 92.6 %, steam 7.4 % instead of 88.3 %
  and 11.7 %: the sulfur's allocated burden here is about 5 % low.
- **The sulfur** carries `inventory_key: product:SULF` (registry `sulfur`), and sulfuric-acid-1's
  and thionyl-chloride-1's `feed:SULFUR` now link this dataset instead of the background market
  (their lca/mappings.yaml). Their own lca/ files were regenerated with core 1.13.0 for the
  updated `missing:` texts (text and input hashes only, no amounts changed).

## D-011 Preliminary gate-to-gate LCI (2026-12-03)

`cheme assess lca --write` from the flowsheet; the study links no background (each purchased input
has `missing:`), the Atlas build links the natural gas to the shared natural-gas entry by mass
(lca/mappings.yaml) and electricity by the registry slug. Per t of sulfur (unallocated): acid gas
1269 kg (1079 kg H2S) free, air 3737 kg free, natural gas 56.5 kg, electricity 45.2 kWh; HP steam
1278 kWh and LP steam 610 kWh (co-products); to air SO2 30.4 kg, CO2 317 kg (155 kg from the
natural gas, 147 kg the acid gas's own CO2, 15.5 kg its hydrocarbons'), and from AP-42 Table 8.13-2's
factors per sulfur produced NOx 0.11, CO 0.65 and hydrocarbons 0.02 kg (as NMVOC, ASSUMED; SRC-2),
as `emission_estimates` on the sulfur stream. The acid gas's CO2 is emitted here because it
passes through the unit; under the cut-off model it is this unit's emission. Not counted, each
recorded in lca/lca.yaml: the catalysts (no sourced make-up), the knock-out drum's water (no
liquid in the model's feed), boiler blowdown, the pit's steam; and as emission exclusions COS and
CS2 (in the SO2), the pit vent, particulates (0.15 kg/t at one BREF site), fugitive H2S.

## D-012 Tier 1 to Tier 2 (2026-12-03)

The Tier 1 dataset `sulfur-claus-catalytic-oxidation-tgtu` is removed (the same product; its
sources stay in the source register: SRC-1 Tables 4.85, 4.89, SRC-2 Table 8.13-2). Per t of
sulfur, Tier 1 to Tier 2: recovery 98.5 % both; H2S 1079 kg both, now with 147 kg CO2, 5 kg
hydrocarbons and 39 kg water in the feed; fuel 1300 MJ (the BREF's midpoint) to 2824 MJ (the
incinerator's balance, D-007); electricity 67.5 to 45.2 kWh; steam 1750 kg "produced, all
exported" to 2.91 t exported (D-008); cooling water 10 m3 to none; SO2 30.4 kg both; CO2 71 to
317 kg (fuel 155 kg and the acid gas's CO2); NOx, CO and hydrocarbons unchanged (AP-42).
Allocation: shares 1/0 to exergy (D-010). The H2S feed was a reported gap; it is now free, and
the refineries' H2S outputs are no longer gaps.

## D-013 Aspen Plus is the primary simulation (2026-12-27)

Class A under ADR 0122 (library#1941, #2120): the plant goes Aspen-primary now. The reason is "no
benchmarked DWSIM box" (core#623: no DWSIM package is qualified for sulfur vapour and liquid
sulfur with H2S and SO2, L-3), not a permanent property gap, so the choice can switch later.
There is no DWSIM model, so no cross-check; ADR 0122's four checks stand in for it and are
listed here. The model is reviewed, not benchmarked: `cheme process simulate` reports
`process-sim-method-unbenchmarked` for PENG-ROB. Rerunning it needs an AspenTech licence.

- **Files.** `process/aspen/sulfur-recovery-1.inp` (hand-written, Aspen Plus V14), the input-only
  backup `process/aspen/sulfur-recovery-1.bkp` made from it with `aspen sulfur-recovery-1.inp
  /mmbackup` (USER line emptied, no path or machine name in it), the mapping in
  `process/simulation.yaml`, and the run record `process/simulation-run.json` written by
  `cheme process simulate --fill` (no other command records an Aspen-primary run). The Aspen
  model has no `specs:`, so the adiabatic mode of R101, R102, R201, R202, R301 and R401 that
  `simulation.yaml` recorded (D-008) is `DUTY=0.` in the input.
- **Property method PENG-ROB** (class A of the triage: Peng-Robinson for the gas, no liquid
  other than the sulfur). At 0.1 to 0.2 MPa and 298 to 1670 K the process gas is close to ideal,
  as core's ideal-gas hand balance assumes; the method adds Aspen's enthalpy of vaporization
  and vapour-liquid equilibrium of sulfur, which the hand balance has to take from outside
  (L-3). Binary parameters are Aspen's own (EOS-LIT, retrieved by the batch engine): non-zero
  for H2S-H2O, H2S-CO2, H2S-C2H6, H2S-N2, H2O-CO2, SO2-CH4, SO2-N2, CO2 and the light gases;
  none was typed in or taken from a paper (ADR 0037). Every pair with S8 is zero (no databank
  value), see D-015.
- **Sulfur species: one component, S8**, as in materials.yaml (D-004), in the vapour and as the
  liquid of the condensers. S2 and S6 are Aspen components too, but their records hold a
  molecular weight only, and a Claus equilibrium would need both with COS and CS2 (L-1, L-4),
  which materials.yaml does not list. RGIBBS is therefore not used: the furnace and the
  converters are RSTOIC steps with the conversions of D-005 and D-006, so that Aspen is the same
  model as the hand balance on Aspen's thermodynamics. A Gibbs furnace and converters with S2,
  S6, S8, COS and CS2 are the next model (D-015), needing materials.yaml to grow.
- **The databank gap and what was typed in.** Aspen's record of S8 holds a molecular weight, a
  formation enthalpy of 0 and nothing else (no critical constants, ideal-gas heat capacity,
  acentric factor or critical volume): the first run stopped on missing parameters. The input
  therefore has `PROP-DATA` for S8: TC 1313 K, PC 18.208 MPa, VC 0.158 m3/kmol and ZC 0.264,
  which are the values of Aspen's own databank record for sulfur (component S); DHFORM 106.8
  MJ/kmol and CPIG, the formation enthalpy and the heat capacity polynomial of process/
  materials.yaml (the same ideal-gas data as the hand balance, cp/R times 8314.462618, 298.15 to
  2200 K); and OMEGA **0.1008, fitted** to the vapour pressure of the thermo 0.6.1 package for
  sulfur (VDI_PPDS correlation, 433 to 623 K: Peng-Robinson within -10 to +15 %). The databank's
  own omega, 0.2463, gives a vapour pressure about 12 times too low at 433 K (5 Pa against
  62 Pa), which (its vapour pressure too low) made R-202's outlet two-phase. This is ADR 0122 check 4 (a parameter fitted to published data; one parameter,
  one source, no paper's coefficient set). The fit is a model choice and a property-data
  choice of this entry. The heat of vaporization it gives at 433 K is about 71 kJ/mol of S8 (the
  Clapeyron slope of that vapour pressure curve); materials.yaml's formation enthalpy of S8
  vapour with thermo's liquid sulfur data (L-3) implies 85.2 kJ/mol, see D-014.
- **Blocks.** K101, K301 COMPR (isentropic efficiency 0.75, drive 0.95, D-008); R101 to R103
  RSTOIC (HC_OX; H2S_BURN keyed on O2; CLAUS 0.70, outlet 623.15 K); H201, H202, H301 HEATER to
  the flowsheet's outlet temperatures; R201, R202 RSTOIC (CLAUS 0.85) and R301 (SOX 0.722 and
  H2S_OX 0.05 of the inlet H2S), adiabatic; E101, E201, E202, E301 FLASH2 at 433.15 K (the
  sulfur condenses as S8 liquid by equilibrium, not by the hand balance's recovery 1.0); M301
  and M501 MIXER; R401 RSTOIC (H2S_OX, S_OX, CH4_OX all 1.0), adiabatic; P501 PUMP (efficiency
  0.5). The conversions are the flowsheet's and reactions.yaml's, written as they are (not
  predicted). Pressures are the flowsheet's.
- **Feeds and the four design specifications.** The aspen-plus route takes no `specs:`, and the
  feed flows S1, S2, S17 and S25 are `propagate`'s (calculated cells; the mapping refuses to
  write a flow that is not authored). The input therefore fixes the five feeds (S1, S2, S17,
  S24, S25) at the flowsheet's values, the temperatures, pressures and compositions are written
  from the flowsheet, and the model flows are compared with the flowsheet's (a change of the
  flowsheet shows as `cheme.aspen-deviation`). Aspen does not hold the four targets itself:
  they are results of the model (D-014: S28, S26's O2). The `propagate` specs stay as they
  were.
- **What `simulate --fill` publishes**: the temperatures of the six streams whose hand value is a
  result of scripts/balance.py, not an input: S3, S10, S14, S18, S19, S21 (calculated, origin
  simulated; before -> after K: 365.39 -> 365.197, 591.41 -> 591.331, 495.73 -> 495.701,
  332.23 -> 332.091, 426.87 -> 427.04, 559.37 -> 559.38). No flow can be published: the flows
  of the stream chain are `propagate`'s and its four specs act on the chain, so a simulated flow
  in it makes `propagate` lose the chain ("no longer derivable"; tried with S4 to S6, with S6,
  S10, S14, S21 and with S26 alone, which also unbalances R-401 because Aspen's S26 carries S8
  vapour that the recovery-1.0 condensers of `propagate` do not). The pressures, duties, the
  other temperatures and every flow are assumed or `propagate`'s and are compared, not written.
  `simulate --fill` writes the stream `design:` mapping as one-line JSON, which `propagate`
  refuses; the six blocks were reformatted by hand to the file's style, and `cheme validate`
  shows six `process-calculated-stale` warnings on the simulated temperatures (core#624, known
  and accepted). The hand balance's values for these six temperatures are no longer the file's:
  they stay in scripts/balance.py and D-014 (a difference of at most 0.2 K).
- **Diagnostics of the run** (the batch engine's `.his` and `.rep`, read by a person, core#614):
  converged, 0 errors, 0 warnings (the first versions failed on the missing S8 parameters, see
  above). The flowsheet's mass balance closes to 1e-14 relative. The energy balance closes
  to 0.05 kW: the enthalpy of the feeds against the flue gas and the sulfur plus the block duties
  (R103 -6007.0 kW, condensers -2496.9 kW, reheaters +699.6 kW) and the blower and pump work
  taken into the gas (178.5 kW). `cheme process simulate` reports `converged`.
- **Four checks (ADR 0122).** (1) The hand balance (scripts/balance.py) and `propagate --check`
  stay clean; D-014 compares the Aspen numbers with them. (2) The diagnostics above. (3) The
  sourced data of the plant: the BREF's and AP-42's recoveries, D-014's recovery line and
  D-015's first item. (4) The one fitted parameter, OMEGA of S8.

## D-014 Aspen against the hand balance (2026-12-27)

Classes as ADR 0113: model choice, property data, convention. Rule: size on the more demanding
of the two (ADR 0113, kept by 0122). Differences below the flowsheet's balance tolerance (0.5 %,
`tolerance:` of process/flowsheet.yaml) are not acted on. Result: every duty that sets a size
is at or below the script's, except the three reheaters, which are +0.05 to +0.08 % (inside the
tolerance), so **no equipment value or duty of the hand balance changes**; the only cells the run
writes are the six temperatures of D-013 (changes of at most 0.2 K). The values are those of
the committed model, D-013.

| item | hand balance | Aspen | difference | class |
|---|---|---|---|---|
| Q1 R103 gross (Q1 + Q2 + Q3 + Q4) | 6023.8 kW | 6007.0 kW | -0.28 % | property data |
| Q1 net HP export (gross less the Aspen reheaters) | 5324.5 kW | 5307.2 kW | -0.32 % | property data |
| Q2 H-201 | 302.5 kW | 302.7 kW | +0.08 % | property data |
| Q3 H-202 | 181.0 kW | 181.1 kW | +0.04 % | property data |
| Q4 H-301 | 215.8 kW | 216.0 kW | +0.07 % | property data |
| Q5 E-101 | 1091.7 kW | 1061.2 kW | -2.8 % | property data |
| Q6 E-201 | 706.3 kW | 696.3 kW | -1.4 % | property data |
| Q7 E-202 | 241.6 kW | 239.6 kW | -0.8 % | property data |
| Q8 E-301 | 502.4 kW | 499.8 kW | -0.5 % | property data |
| P1 K-101 | 179.4 kW | 179.3 kW | -0.07 % | convention |
| P2 K-301 | 8.41 kW | 8.41 kW | 0 | convention |
| P3 P-501 | 0.516 kW | 0.175 kW | -66 % | property data (below) |
| S3 temperature | 365.39 K | 365.20 K | -0.19 K | property data |
| S4 temperature (lumped state) | 418.65 K | 414.38 K | -4.27 K | property data |
| S5 temperature (lumped state) | 1661.42 K | 1666.29 K | +4.87 K | property data |
| S10, S14, S21 temperature | 591.41, 495.73, 559.37 K | 591.33, 495.70, 559.38 K | -0.08, -0.03, +0.01 K | property data |
| S18, S19 temperature | 332.23, 426.87 K | 332.09, 427.04 K | -0.14, +0.17 K | property data |
| S26 temperature at the script's fuel (235.24 kg/h) | 973.15 K | 995.09 K | +21.9 K | model choice (below) |
| S6, S10, S14, S21, S26 flow (compared, not written) | 14376.1, 11539.1, 10505.6, 11193.3, 16926.9 kg/h | 14376.07, 11561.57, 10524.00, 11214.80, 16956.70 kg/h | 0, +0.19, +0.18, +0.19, +0.18 % | model choice (the vapour of S8 at the condensers) |
| liquid sulfur S8, S12, S16, S23 | 2837.0, 1033.5, 155.0, 141.2 kg/h | 2814.5, 1037.5, 151.9, 132.9 kg/h | -0.8, +0.4, -2.0, -5.9 % | model choice |
| S28 (4115.0 kg/h S8 + 21.7 kg/h H2O) | 4166.67 kg/h | 4136.8 kg/h | -0.7 %; sulfur -1.2 % | model choice |
| sulfur recovered | 98.50 % | 97.28 % | -1.22 points | model choice (D-015 item 1) |
| SO2 to the stack | 1.98 kmol/h (127 kg/h) | 3.59 kmol/h (230 kg/h) | +81 % | model choice (D-015 item 1) |
| S26 O2 (spec 2 mol%) | 0.0200 | 0.0175 | -0.0025 | model choice |
| S22 S8 vapour | 0 | 0.046 mol% (1.22 % of the sulfur) | | model choice |

- **Condenser duties (Q5 to Q8, -0.5 to -2.8 %).** The hand balance condenses all the sulfur and
  uses thermo 0.6.1's liquid sulfur enthalpy (L-3). Together with the formation enthalpy of S8
  vapour in materials.yaml (106.8 MJ/kmol) that gives a heat of vaporization of 85.2 kJ/mol of S8
  at 433 K. Keep this enthalpy basis. The 71 kJ/mol inferred from the vapour-pressure slope
  by the Clausius-Clapeyron relation is an indirect estimate. The OMEGA fit (D-013) targets
  vapour pressure alone and gives no independent check on the formation enthalpies.
  The lower latent heat explains much of Aspen's lower Q5 to Q8 duties. At E-101's hand
  condensation rate of 10.9 kmol/h of S8, the difference alone amounts to about 43 kW.
  Aspen also leaves 0.1 to 0.2 kmol/h of S8 in each gas outlet, while water entering the
  liquid sulfur adds about 15 kW (D-015 item 2). The net difference at E-101 is 30 kW.
  Size all four condensers on the higher hand duties (ADR 0113).
- **Pump P-501 (-66 %).** Peng-Robinson's liquid density of S8 (Rackett with the critical
  volume of Aspen's sulfur record) is 5230 kg/m3 against the 1790 kg/m3 of balance.py (and 1773
  from thermo at 433 K): property data, not fitted here. The hand value stays (more demanding).
- **Furnace states S4 and S5.** They are lumped intermediate states (L-2), not temperatures of
  the real flame. S5 is 4.9 K higher and S4 4.3 K lower in Aspen: the same conversions on Aspen's heat
  capacities and heats of reaction (property data); the check of D-004 (about 1600 K with S2) is
  unchanged.
- **Incinerator (S26 +21.9 K at the script's fuel).** Aspen's tail gas carries 1.2 % of the sulfur
  as S8 vapour (S22, equilibrium at 433 K and 115 kPa), which burns to SO2 (about 140 kW at the heat of reaction of S_OX). At 973.15 K
  the fuel would be about 4 % lower (about 226 kg/h, an estimate from the flue gas heat
  capacity, not run); the script's 235.24 kg/h is more demanding and stays; the temperature
  of 995 K is the more demanding refractory and the larger SO2 duty is carried to D-015.
- **Dew point margins (the open input of D-006), computed with thermo 0.6.1's vapour pressure of
  sulfur at Aspen's S8 pressures.** Outlet of R-201 (591.3 K): 73 K above the dew point of
  518 K; R-202 outlet (495.7 K, 0.19 mol% S8): 29.6 K above 466 K; R-202 inlet (483.15 K): 54 K;
  R-301 inlet (483.15 K): 56 K, outlet (559.4 K): 99 K; R-201 inlet (513.15 K): 84 K. No bed is
  near its dew point. The old open input is closed for these states.

## D-015 Aspen model limits and design decisions (2026-12-27)

Issue #2178 records the decisions on sulfur properties and reactor models. Items 1 and 2
remain open under #2194 pending an Aspen rerun. The published recovery stays at 98.5 %.

1. **Sulfur recovery 97.28 % in Aspen against 98.50 % assumed (D-006), SO2 to the stack +81 %
   (127 -> 230 kg/h; per t of sulfur 30.4 -> 55.6 kg).** The hand balance condenses all the sulfur
   (recovery 1.0) and lumps the vapour and mist that real condensers pass into the selective
   oxidation's 72.2 %. Aspen condenses by equilibrium at 433.15 K: the last condenser E-301
   passes 1.22 % of the acid gas sulfur as S8 vapour (62 Pa of vapour pressure in 115 kPa), which
   burns to SO2 in F-401. So the model counts that loss twice (in the 72.2 % and in the
   condenser), which is a model choice, and shows that 160 degC at the last condenser costs
   more than the 1 to 2 % the figure's original source gave for the excess H2S. Not a spec
   break (97.28 % is inside the BREF's 95.5 to 99.3 % observed for direct oxidation, Table 4.89, but
   below its median of 98.5 %). Options: (a) keep the hand balance as the design figure and
   treat Aspen's loss as already inside the lumped 72.2 %, changing nothing (the Aspen SO2 is
   then an upper bound); (b) lower E-301's outlet: a sensitivity run of this model with E-301 at
   403.15 K gives recovery 98.26 %, S22 S8 0.24 % of the sulfur, stack SO2 2.30 kmol/h and
   E-301's duty 618.6 kW (+117 kW, to a level below the LP steam's 421 K, so not as LP steam, a
   new service); (c) re-tune the stage conversions so that Aspen's chain, not the hand
   balance, lands on 98.5 %; the selective oxidation alone cannot (it would need 98.6 % of the
   inlet H2S, above the 95 % its two reactions allow). Which one is the design intent?
2. **Water dissolves in the liquid sulfur (0.5 % by mass of S28, 21.7 kg/h).** With zero
   H2O-S8 binary parameter (none in the databank) Peng-Robinson lets water into the sulfur
   liquid (about 7 mol% of the S8 liquid at the first condenser). Sulfur and liquid water are practically
   immiscible. It affects S28's mass (+0.5 %) and adds about 15 kW (the condensation heat of that water) to the
   condenser duties. A binary parameter needs measured solubility data
   (ADR 0037); a free-water (immiscible) treatment of the sulfur liquid in the condensers is the
   alternative. Which one?
3. **H2S in raw sulfur.** Keep all S8 binary interaction parameters at zero (databank
   defaults, D-013). No published coefficient set is imported (ADR 0037). Peng-Robinson
   omits polysulfide chemistry and predicts only about 6 ppm by weight of H2S in liquid
   sulfur. The REF BREF reports 200 to 500 ppm by weight for Claus sulfur (SRC-1,
   section 4.23.5.2.1). For any sulfur pit degasser (D-009), use **300 ppm by weight
   of H2S in raw sulfur (ASSUMED)** as the inlet design basis, chosen within that range.
4. **Aspen does not solve the four specs** (aspen-plus takes no `specs:`): S28 is 4136.8 kg/h
   (of which 4115.0 kg/h sulfur) against the 4166.67 target of `propagate` and S26's O2 is 1.75
   mol% against 2.00. A feed flow change would follow from item 1's decision (S1 +1.2 % for 100
   t/d of sulfur at this recovery).
5. **Furnace and converters.** Keep RSTOIC at the D-006 conversions through concept design
   so D-014 compares both balances at the same conversions. Defer Gibbs equilibrium
   (RGIBBS, L-1 and L-4) to basic engineering. First add S2, S6, COS and CS2 to
   `materials.yaml`, then reassess COS and CS2 slip, tail-gas load and stack emissions.
6. **Aspen's duty of the waste heat boiler** is 0.28 % below the hand value (D-014); the
   difference is within property data and is not acted on.

## Method and dependency table

| value | from | depends on |
|---|---|---|
| every flow and composition but the feeds' compositions and S24 | `cheme process propagate --fill` (four specs, conversion steps, component splits) | the conversions, the specs, the feeds' compositions |
| Q1 | propagate: conversion duty of R103, elements basis | the temperatures of S5 and S6, Q2 to Q4, the ideal-gas data |
| S4, S5 temperatures; Q2 to Q8; P1 to P3; S24 flow | scripts/balance.py | the propagated streams (rerun the script after propagate, write its values, propagate again for Q1, S25 and S26) |
| the exergies of lca/lca.yaml | scripts/allocation_exergy.py | S28's temperature, the steam levels |
| S3, S10, S14, S18, S19, S21 temperatures | `cheme process simulate --fill` (Aspen Plus, D-013) | the flowsheet's feeds, the .bkp (the hand values stay in scripts/balance.py) |

## Core features used (core 1.13.0)

Design specifications on feed flows (ADR 0070: a flow, a mole fraction and a mole ratio as
targets), conversion steps with several reactions, component separators with `recovery:`,
conversion duties on the elements basis with other energy streams counted as work (ADR 0059),
`emission_estimates` with factors per t of a stream, exergy allocation with per-product properties
and a recorded deviation, `cheme chemistry thermo --fit` for heat capacities to 2200 K.

## Core limits hit (each a candidate core issue)

- **L-1: no Claus equilibrium with sulfur speciation.** Core's `reactor: equilibrium` is ideal gas
  on the named reactions; the Claus equilibrium needs S2, S6 and S8 together (and COS, CS2), and
  the converters' adiabatic outlet temperatures with it. The conversions are set to sourced
  recoveries instead (D-006). Not opened as a core issue: an equilibrium with several sulfur
  species is possible with core's Gibbs reactor once the species are components, which is a
  modelling choice of this entry for the next stage, not a missing core feature.
- **L-2: series reactions in one conversion step.** A conversion step converts on its inlet flows,
  so the furnace (oxygen first to the hydrocarbons, then to H2S, then the Claus reaction of the
  SO2 formed) is three steps with two fictitious intermediate states. The `selectivity:` form
  does not fit a key whose conversion is set by the oxygen. A workaround inside the entry.
- **L-3: no latent heat across a component separator.** The condensers' duties (sulfur vapour to
  liquid) and the liquid sulfur's enthalpy are in scripts/balance.py, as propylene-oxide-1's
  column duties are (its L-1, core#400 on column models).
- **L-4: no COS and CS2.** The side reactions of the furnace (SRC-2) and their hydrolysis in R-201
  are not modelled; their sulfur is in the lumped selective oxidation figure (D-006).
- **L-6: no Aspen specs, no flows for calculated feeds.** The aspen-plus route takes no `specs:`
  and refuses to write a feed flow that is not authored, so Aspen cannot solve the four design
  specifications of this flowsheet and the feeds' flows are fixed in the .inp (D-013). Every
  flow of the chain is `propagate`'s and publishing one breaks its specs ("no longer
  derivable"), and `outputs:` only write cells that are empty, so the run can publish only
  temperatures (D-013). `simulate --fill` writes one-line JSON into the stream `design:`
  mapping.
- **L-7: Aspen's databank has no usable record of S8** (molecular weight only; S2 and S6 as
  well): its critical constants, heat capacity and the fitted omega are typed in the input
  (D-013), a limit of the databank, not of core.
- **L-5: the adiabatic temperatures** of R101, R102, R201, R202, R301 and M301 are computed by the
  script; core writes a conversion step's duty from given temperatures but not an adiabatic outlet
  temperature for a conversion step, even with full ideal-gas data (core#399, liquid basis;
  commented there with this ideal-gas case; the blowers' discharge and power: core#411).

## Open inputs

- Sour water stripper gas (NH3) in the feed; the furnace temperature for its destruction.
- A Claus equilibrium model with S2/S6/S8, COS and CS2 (L-1, L-4, D-015 item 5); the converters' dew
  point margins are computed in D-014.
- The selective oxidation's real yield over its catalyst cycle against the lumped 72.2 %.
- The steam the unit uses itself (pit, jacketing, degassing), boiler blowdown, the feed water
  pumps; heat losses of the furnace and boiler.
- The incinerator's temperature, excess air and heat recovery (D-007), and the catalysts' make-up.
