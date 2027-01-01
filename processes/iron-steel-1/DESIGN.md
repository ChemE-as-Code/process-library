# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Crude steel by the integrated blast furnace (BF) and basic oxygen furnace (BOF) route, issue
ChemE-as-Code/process-library#659. The folder held a Tier 1 manifest-only entry (README,
process.yaml, a hand-written LCI dataset `iron-steel-bf-bof-integrated` that chained the Iron and
Steel BREF's per-tonne tables of the coke ovens, sinter plant, blast furnace and BOF plant, with
the CO2 from an IPCC Tier 2 carbon balance). This change upgrades it in place to a concept-stage
Tier 2 entry: design basis, balanced BFD/PFD solved by core, the energy balances core cannot do in
a script, hazards and a preliminary gate-to-gate LCI written from the flowsheet. The folder id and
the coverage rank (11) are kept. Out of scope here: P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-12-03): library `main` at c0df0b04 with the core pin v1.13.0. Templates:
`cement-clinker-1` (solids as `phase: solid`, a kiln energy balance in a script with Cantera's
NASA data, an in-place Tier 1 upgrade), `lime-1` (calcination, air specs, mass allocation of a
by-product) and `waste-incineration-1` (an electricity export terminal). Requires cheme-as-code
1.13 (plant.yaml).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | Remus, R., Aguado-Monsonet, M.A., Roudier, S., Delgado Sancho, L. (2013) Best Available Techniques (BAT) Reference Document for Iron and Steel Production, JRC EUR 25521 EN, doi:10.2791/97469 | p. 9 (EU-27 steel in 2006: approximately 59.8 % BF/BOF, 40.2 % EAF); p. 10 (BF slag granules or pellets usually sold to cement making); p. 11 (hot metal carbon approximately 4 %, lowered to less than 1 %); Table 2.1, p. 28 (gas-fired boilers on low calorific value gas: electrical efficiency 24 to 41 % existing, 34 to 44 % new); Table 3.1, p. 90 (coke breeze: C 82.0 to 88.1, ash 10 to 15 wt%; ash SiO2 44.3 to 55.5, Al2O3 22.1 to 27.7, Fe2O3 4.0 to 17.4, CaO 1.28 to 3.27 %); Table 3.2, p. 95 (EU-25 sinter plants 2004: iron ore 813.1, limestone/dolomite 131.1, lime 10.2 kg/t sinter; solid fuel 1276.6 MJ/t, gaseous fuels 67.0 MJ/t, electricity 92 to 155 MJ/t, no plausible average); Table 3.4, p. 96 (stack emissions per t sinter, min and max; gas flow 1500 to 2500, average 2100 Nm3/t); section 6.1.3, p. 292-293 (0.5 to 5.5 Mt/a per BF; top pressure 0.25 to 2.5 bar g; BF gas 20 to 28 % CO, 1 to 5 % H2, 50 to 55 % N2, 17 to 25 % CO2, 2.7 to 4.0 MJ/Nm3, 1200 to 2000 Nm3/t HM); section 6.1.4, p. 295 (hot blast 900 to 1350 C; dome 1100 to 1500 C); section 6.1.5, p. 296 (hot metal approximately 1440 to 1500 C at casting); Table 6.1, p. 304 (EU BFs 2004 weighted averages: sinter 1088, ore 180, pellets 358, coke 359, oxygen 54.4 kg/t HM; stove fuels BF gas 1536, COG 284, natural gas 168, BOF gas 213 MJ/t HM; electricity 268 MJ/t HM); Table 6.2, p. 305 (BF gas 3377 to 6061 MJ/t HM; slag 150.0 to 346.6 kg/t HM; top gas dust 3.4 to 18.0, sludge 2.0 to 22.3 kg/t HM); Tables 6.4 to 6.6, p. 305-306 (cast house, charging and granulation emissions); Table 6.7, p. 308 (raw BF gas); Table 6.9 and text, p. 309 (hot stove emissions, flue gas 400 to 1500 Nm3/t HM); Table 6.15, p. 315 (BF slag: CaO/SiO2 1.1 to 1.2, Al2O3 9 to 14, MgO 7 to 11 % for basicity above 1.0; FeO 0.24 to 0.80 % in three examples); section 6.2.2.4, p. 315 (reducing agent demand of EU countries in 2002: 453 to 514 kg/t HM, EU-15 average 486); Table 6.25, p. 340 (typical injection 150 to 180 kg/t HM with residual coke 310 kg/t HM, dry); Table 6.26, p. 341 (totals of ten furnaces, 445 to 483 kg/t HM); Table 7.1, p. 356 (converter reactions); section 7.1.3, p. 356-359 (pure oxygen above 99 %; 1600 to 1700 C; usually approximately 190 kg/t LS of scrap; suppressed combustion and recovery); Table 7.3, p. 369 (21 EU BOF plants 2004); Table 7.4, p. 370; Table 7.5, p. 373 (BOF gas: CO 72.5 (55 to 80), H2 3.3, CO2 16.2 (10 to 18), N2 + Ar 8.0 (8 to 26) vol%, LCV 9580 (7100 to 10 100) kJ/Nm3; gas of the start and end of each blow flared); Table 7.11, p. 379 (BOF slag examples: CaO 44.2 to 52.4, SiO2 9.0 to 23.7, FeO about 12.5 and Fe2O3 about 11 % in three LD examples, stated CaO/SiO2 4 and 2.5) | read (PDF from the EIPPCB site, 2026-12-03; the tables of chapters 3, 5, 6 and 7 read for the Tier 1 entry 2026-11-05); EU publication, reuse authorised with acknowledgement; facts only | D-001 to D-016 |
| SRC-2 | worldsteel (2023) Sustainability indicators 2023 report | p. 3 (CO2 intensity BF-BOF 2.33 t CO2/t crude steel cast in 2021 and 2022, energy intensity 24.13 and 23.98 GJ/t; global average 1.91); p. 7 (the indicators include scopes 1, 2 and some scope 3) | read (PDF, 2026-12-03); facts only | D-014 |
| SRC-3 | IPCC (2006) 2006 Guidelines for National GHG Inventories, Vol. 3, ch. 4, section 4.2 | Table 4.1 (Tier 1 BOF 1.46 t CO2/t; coke 0.56 t/t, sinter 0.20 t/t); the NCV of coke 28.2 MJ/kg | read for the Tier 1 entry (2026-11-05), not re-read (the IPCC site refused the download on 2026-12-03) | D-005, D-014 |
| SRC-4 | Pardo, N., Moya, J.A., Vatopoulos, K. (2012) JRC EUR 25543 EN, doi:10.2790/64264 | Table 2 (direct CO2 per plant) | read for the Tier 1 entry, not re-read | D-014 (context) |
| SRC-5 | McBride, B. J., Gordon, S., Reno, M. A. (1993) NASA TM-4513, the NASA Glenn polynomials as Cantera ships them (nasa_condensed.yaml, gri30.yaml) | enthalpies and entropies of Fe (alpha, gamma, liquid), Si, C (graphite), Fe2O3, FeO, SiO2, Al2O3, CaO, MgO, CaCO3, MgCO3 and the gases | queried; single facts (library ADR 0037) | scripts/balance.py, D-009 to D-013 |
| SRC-6 | processes/lime-1 (this library) | its limestone S1 (CLM BREF Table 6.29 as minerals) and quicklime S9 | library | D-004, D-008 |
| SRC-7 | processes/iron-steel-1 at c0df0b04 (the Tier 1 entry) | its dataset `iron-steel-bf-bof-integrated`: BREF and IPCC parameters, 1802 kg CO2/t | library | D-015 |

## D-001 Route and boundary (2026-12-03)

**Decided.** Keep the Tier 1 entry's route, the integrated BF-BOF works, the route of
approximately 59.8 % of EU-27 steel production in 2006 (SRC-1 p. 9): strand sintering of fine ore, a blast furnace with pulverised
coal injection and oxygen-enriched hot blast from regenerative hot stoves, top gas cleaning, a
top-blown oxygen converter (LD) with scrap and suppressed combustion for BOF gas recovery,
secondary metallurgy and continuous casting. The process gases are used inside the boundary: BF
gas fires the stoves, and the surplus BF gas and the recovered BOF gas go to the works' power
plant (D-007, D-010).

Boundary: ores, pellets, flux, coke, coal, oxygen and scrap at the works to crude steel cast
into slabs; the slags and the exported electricity as co-products; five stacks (sinter, stoves,
power plant, BOF gas flare, ladle preheaters). Inside: sinter plant, hot stoves, blast furnace
with cast house and gas cleaning, converter with gas cleaning and flare, ladle metallurgy and
casting, gas holders and power plant. Outside: coke ovens (D-002), pellet plant, air separation
(asu-1), lime kilns (lime-1), hot metal desulphurisation reagents, hot rolling.

**Rejected.** The coke ovens inside the boundary: a coke oven battery with its gas treatment is a
subsystem of its own (coal blend, carbonisation yields, COG cleaning, tar, benzole, ammonia and
sulfur) and its data are indicative (SRC-1 p. 225 says Table 5.2 is not meant for calculations);
the coke is bought here and linked to the shared coke background (D-012). Open combustion of the
BOF gas with a waste heat boiler (both in use, SRC-1 7.1.3): suppressed combustion recovers the
gas as a fuel and keeps the flow small. Smelting reduction (COREX, HIsarna) and DRI-EAF and
scrap-EAF: other coverage variants (`dri-gas-eaf`, `dri-h2-eaf`, `scrap-eaf`), not this entry.
Process gases exported raw to users outside the boundary: their CO2 would then leave the
inventory with the gas, so the works' carbon would not be counted here; burning them in the
works' power plant keeps every carbon atom of the works in this inventory (D-007).

## D-002 Capacity, hours and what is bought (2026-12-03)

500 t/h of crude steel, 8000 h/a (4.0 Mt/a), ASSUMED as a normalisation basis: one blast furnace
of about 10 kt/d of hot metal (3.4 Mt/a), inside the BREF's 0.5 to 5.5 Mt/a per furnace (SRC-1
6.1.3). Coke (and the coke breeze for the sinter) and pellets are bought; the coke enters dry,
since the BREF's coke rates count dry coke (Table 6.25).

## D-003 Batch steps as year averages (2026-12-03)

The converter runs heats (charge, blow, sample, tap: a 30 to 40 minute cycle, SRC-1 7.1.3), the
blast furnace is cast periodically and each stove alternates between heating and blowing. The
flowsheet is the year average of the works, as the BREF's per-tonne data are yearly means: one
steady stream per path, BOF gas recovery and flaring as shares of the year's gas (D-007). No
recipe is modelled (not a batch train in the sense of ADR 0035: the product leaves the caster
continuously).

## D-004 Raw materials (2026-12-03)

Every iron-bearing material is hematite with its gangue (L-2):

| material | dry composition, wt% | moisture | source |
|---|---|---|---|
| ore fines (sinter feed), lump ore | Fe2O3 90.8 (63.5 % Fe), SiO2 5.2, Al2O3 2.0, CaO 0.2, MgO 0.2, combined water 1.6 | 7 % fines, 3 % lump | ASSUMED typical traded hematite |
| pellets | Fe2O3 94.36 (66.0 % Fe), SiO2 2.5, Al2O3 0.6, CaO 2.0, MgO 0.54 | 1 % | ASSUMED typical fluxed BF pellets |
| coke and coke breeze | C 88.0; ash 12.0 (SiO2 55, Al2O3 27, Fe2O3 12, CaO 3, MgO 3 % of the ash) | dry | SRC-1 Table 3.1 ranges; ash MgO ASSUMED for its other constituents |
| injection coal | C 80.0, H 4.5, O 5.0, N 1.5, ash 8.0 (SiO2 4.5, Al2O3 2.5, Fe2O3 0.6, CaO 0.3, MgO 0.1) | 1.0 % | ASSUMED typical low-volatile coal (open input) |
| limestone | lime-1's stone (CaCO3 97.3, MgCO3 1.9 %, dry) | 2 % | SRC-6 (CLM BREF Table 6.29) |
| quicklime | lime-1's quicklime (CaO 93.6 %) | - | SRC-6 |
| scrap | Fe 99.8, C 0.2 | - | ASSUMED |
| ferroalloys | carried as Fe | - | ASSUMED (L-2) |

Burden blend: pellets and lump ore in the EU 2004 weighted-average ratios to sinter (358 and 180
per 1088 kg sinter per t HM, SRC-1 Table 6.1), by two design specifications. Result: 1051 kg
sinter, 346 kg pellets and 174 kg lump ore per t of hot metal.

## D-005 Sinter plant (2026-12-03)

One conversion step (SN1) for the strand: the coke breeze burns (75.4 % of its carbon to CO2 and
24.6 % to CO, the CO share set by hand to the BREF's midpoint CO of 22.9 kg/t sinter, SRC-1 Table
3.4: 8.783 to 37 kg/t; L-4), the ignition gas burns, the carbonates calcine and the moisture
leaves. A separator (SN2) sends every solid to the sinter; return fines circulate inside the
plant and are not carried. Specifications: coke breeze 45.27 kg/t sinter (Table 3.2's solid fuel
of 1276.6 MJ/t at the IPCC NCV of coke, 28.2 MJ/kg, SRC-3, our arithmetic), ignition gas 67.0
MJ/t as natural gas, waste gas 2100 Nm3/t (Table 3.4's average, as a mass ratio from
scripts/balance.py), and the limestone set so that the BF slag has CaO/SiO2 1.15 (D-006).

Result: 445 t/h sinter (0.890 t/t of crude steel); 989 kg ore and 163 kg limestone per t sinter
(BREF averages 813.1 and 131.1 + 10.2 kg lime, which count 251 kg of internal return fines and
other iron-bearing returns besides); sinter of 58.5 % Fe and CaO/SiO2 1.73; waste gas 2100 Nm3/t
with 16.1 % O2 wet; CO2 184 kg/t sinter (BREF Table 3.4: 161.5 to 368 kg/t; inside). The strand's
energy residual (fuel in less sinter and gas out) is 577 MJ/t: the heat lost to the cooler air,
the walls and the return fines, which the model does not carry.

## D-006 Blast furnace (2026-12-03)

Three conversion steps in series, each on its inlet (L-5):

1. BF1, raceway: the blast's and the coal's oxygen gasify carbon to CO (complete; CO2 is not
   stable next to coke at the tuyeres).
2. BF2, shaft: 40 % of the hydrogen reduces hematite (ASSUMED utilisation); CO reduces 60 % of
   the hematite (indirect reduction; set by hand, L-4, so that the top gas falls in the BREF's
   ranges below).
3. BF3, bosh and hearth: carbon reduces the rest (direct reduction, solution loss), 0.3 % of it
   goes to the slag as FeO, and 10.64 % of the silica becomes silicon in the metal (both set by
   hand, L-4).

A separator (BF4) sends Fe, C and Si to the hot metal, the oxides to the slag, the gases to the
top. Specifications: coke 310 kg/t HM (SRC-1 Table 6.25, typical injection), coal 170 kg/t HM
(inside the same table's 150 to 180, our choice), oxygen 54.4 kg/t HM (Table 6.1), the cold blast
for 4.5 wt% C in the hot metal (ASSUMED; SRC-1 p. 11 gives approximately 4 %) and the slag's
CaO/SiO2 of 1.15 (Table 6.15: 1.1 to 1.2, midpoint our choice) by the sinter's limestone.

Results per t of hot metal, against SRC-1:

| | model | SRC-1 |
|---|---|---|
| coke + coal | 480 kg | 453 to 514 kg (EU, 2002; EU-15 average 486), section 6.2.2.4: inside, 6 kg below the average |
| blast | 965 Nm3 at 24.1 % O2 | - |
| hot metal | Fe 95.0, C 4.50, Si 0.50 wt% | C approximately 4 % (p. 11) |
| slag | 241 kg: CaO 42.5, SiO2 37.0, Al2O3 17.1, MgO 2.9, FeO 0.52 % | 150.0 to 346.6 kg (Table 6.2): inside; Al2O3 above and MgO below Table 6.15's 9 to 14 and 7 to 11 % (no MgO flux carried, the coke ash's alumina) |
| top gas, dry | 1464 Nm3: CO 22.9, CO2 23.5, H2 3.5, N2 49.6 + Ar 0.6 = 50.2 vol% | 1200 to 2000 Nm3; CO 20 to 28, CO2 17 to 25, H2 1 to 5, N2 50 to 55 % (6.1.3, Table 6.7): inside, the N2 only when counted with the Ar (N2 alone 49.6 %, just below) |
| BF gas LHV | 3.27 MJ/Nm3, 4785 MJ/t HM | 2.7 to 4.0 MJ/Nm3; 3377 to 6061 MJ/t HM (Table 6.2): inside |
| eta-CO (CO2/(CO + CO2)) | 0.506 | 43.5 for one Austrian furnace (6.3.12.3), context only |

**Energy check** (scripts/balance.py, NASA data, SRC-5): the furnace's enthalpies in (burden,
coke, coal at 25 C, blast at 1200 C) less those out (hot metal at 1470 C as liquid iron with
graphite and silicon, slag at 1500 C as solid oxides, top gas at 120 C) leave 558 MJ/t HM for the
walls, staves and cooling water. It is positive and of the size of a furnace's cooling losses,
so the reductant rate and the indirect reduction share are consistent with the furnace's heat
needs; the slag's heat of fusion is not counted (L-1), so the true losses are smaller by about
0.1 GJ/t. The degree of indirect reduction is not a prediction: it is set (L-4).

## D-007 Use of the process gases; BOF gas recovery (2026-12-03)

**Decided.** Every process gas is burnt inside the boundary: the BF gas the stoves need (D-009),
the rest of the BF gas and the recovered BOF gas in the works' power plant (D-010). 80 % of the
BOF gas is recovered (ASSUMED: the gas of the first and last minutes of each blow is flared,
SRC-1 Table 7.5 note), the rest burnt in the flare. Result: recovered BOF gas 586 MJ/t LS (LHV),
inside Table 7.3's 350 to 700 MJ/t LS; flared 146 MJ/t LS.

**Why.** It keeps all the works' carbon in this inventory (as the IPCC Tier 1 method and
worldsteel count it) and makes the exported energy one co-product, electricity, allocated by
exergy (D-013). **Rejected:** exporting the gases raw (D-001); crediting them (the substitution
variant only, docs/system-model.md section 2).

## D-008 Converter, secondary metallurgy and casting (2026-12-03)

Two conversion steps: BOF1 oxidises all the silicon, 1.25 % of the iron to FeO (set by hand to 22
wt% FeO in the slag, L-4: SRC-1 Table 7.11's LD examples hold about 12.5 % FeO and 11 % Fe2O3) and
calcines the lime's carbonate; BOF2 decarburises with the rest of the oxygen, 69.07 % of it to CO
and 30.93 % to CO2, so that the gas holds CO2/(CO + CO2) = 16.2/(72.5 + 16.2) of Table 7.5. A
separator taps steel, slag and gas. Specifications: scrap 190 kg/t LS (SRC-1 7.1.3), lime 48.5
kg/t (Table 7.3 midpoint, our choice), stirring N2 10.25 and Ar 0.825 Nm3/t (midpoints), alloys
17.15 kg/t (midpoint), ladle preheating gas 387 MJ/t (midpoint) and the lance oxygen for 0.05
wt% C at tapping (ASSUMED).

| per t of crude steel | model | SRC-1 Table 7.3 (or as named) |
|---|---|---|
| hot metal | 848 kg | 788 to 931: inside |
| oxygen | 47.8 Nm3 | 49.5 to 70: 3.4 % below (no Mn, P, dust iron carried; 0.5 % Si hot metal) |
| BOF gas | 82.4 Nm3: CO 70.4, CO2 16.2, N2 + Ar 13.4 vol%, 8.88 MJ/Nm3 | Table 7.5: CO 55 to 80, CO2 10 to 18, N2 + Ar 8 to 26 %, 7.1 to 10.1 MJ/Nm3: inside; 50 to 100 Nm3/t for suppressed combustion (7.1.3): inside |
| slag | 72.7 kg: CaO 63.7, FeO 22.0, SiO2 12.8, MgO 1.1 % | 85 to 165 kg: below (no MnO, P2O5, dolomite or refractory MgO, L-2); CaO/SiO2 4.96 against the 4 and 2.5 Table 7.11 states |

**Energy check** (scripts/balance.py): hot metal at 1470 C and the cold charges in, steel, slag
and gas at 1650 C out, leave 115 MJ/t LS for losses: positive and small, so 190 kg/t of scrap is
about what the heat of the blow can melt with this hot metal. The heat lost in the ladle and the
torpedo car between the furnaces is not modelled.

## D-009 Hot stoves (2026-12-03)

The blast is heated from 25 to 1200 C (ASSUMED, inside the BREF's 900 to 1350 C): 1562 MJ/t HM
(energy stream Q1). The stoves burn unenriched BF gas (possible with modern burners, SRC-1 p. 309)
with 1 vol% O2 in the flue gas, at an ASSUMED 80 % efficiency: 1953 MJ/t HM of BF gas (LHV),
356.5 t/h, 41 % of the BF gas. The BREF's EU 2004 stove fuels add up to 2201 MJ/t HM (Table 6.1
weighted averages of BF gas, COG, natural gas and BOF gas, our sum). The stove gas is the target
of the spec `stove-gas`, which the script writes; script and propagate were iterated until the
target moved by 14 kg/h (L-3). The flue gas (920 Nm3/t HM dry; BREF 400 to 1500) carries 319 of
the 391 MJ/t HM not delivered to the blast.

## D-010 Power plant and electricity (2026-12-03)

The surplus BF gas (2400 MJ/t LS) and the recovered BOF gas (586 MJ/t LS) burn in a gas-fired
boiler with a steam turbine, 35 % net electrical efficiency (ASSUMED, inside 24 to 41 % for
existing plants on low calorific value gas, SRC-1 Table 2.1): 290 kWh/t LS (P1). The works' own
use is the BREF's specific electricity: sinter 123.5 MJ/t (midpoint of 92 to 155, Table 3.2),
blast furnace 268 MJ/t HM (Table 6.1, ASSUMED to include the blast blowers), BOF plant 125.5 MJ/t
LS (midpoint of Table 7.3): 128.5 kWh/t LS (P2 to P4). The rest, 162 kWh/t LS (P5), is exported.
The works buys no electricity. The air separation unit's power is in asu-1's inventory (D-012).
Not counted: the BF top gas expansion turbine (40 to 91 MJ/t HM, Table 6.2), the steam for
the works (Table 6.1, 7.3) and any district heat.

## D-011 Carbon balance (2026-12-03)

Carbon in (coke, breeze, coal, natural gas, carbonates, scrap) 406.2 kg C/t LS equals carbon out
(steel and stack CO2 and CO), checked by scripts/balance.py. CO2 by stack, kg/t of crude steel:
sinter 163, stoves 461, power plant 781, flare 28, ladle preheaters 21; total 1454. CO 20.4 kg/t
from the sinter strand in the balance, plus the cast house and steel plant estimates (D-012).

## D-012 Preliminary gate-to-gate LCI (2026-12-03)

Written by `cheme assess lca --write` from the flowsheet (lca/lca.yaml). Per t of crude steel
(unallocated): ore fines 881 kg, lump ore 147, pellets 293, limestone 145, coke 263 + breeze 40,
coal 144, oxygen 114 kg (blast 46, lance 68), nitrogen 12.8, argon 1.5, scrap 190, quicklime
48.5, ferroalloys 17.2, natural gas 8.9 kg; air free. Products: steel 1 t, BF slag 204 kg, BOF
slag 73 kg, electricity 162 kWh. Emissions: CO2 1454 kg, CO 24 kg, CH4 0.2 kg (sinter), and the
BREF's per-tonne emissions as estimates (`emission_estimates`, midpoints of the min-max ranges,
our choice: midpoints of plant ranges are not averages): sinter stack SO2, NOx, HCl, HF, NMVOC,
CH4, Hg, PM10 and other dust (Table 3.4); cast house, charging and slag granulation dust, SO2,
NOx, CO, H2S (Tables 6.4 to 6.6); hot stoves NOx, SO2, dust (Table 6.9 concentrations on the dry
flue gas); BOF plant dust, NOx, CO, SO2, HF (Tables 7.3, 7.4).

Original links (lca/mappings.yaml, superseded below): oxygen and nitrogen to asu-1 (GOX, GAN), quicklime to lime-1, coke and
breeze to the shared coke entry by mass (through its coke-kg proxy at 29.11 MJ/kg; the model's
dry coke of 88 % C holds about 1 % less), limestone and natural gas to their shared entries.
Gaps: ore, lump ore, pellets, injection coal, ferroalloys and argon (no shared or Atlas entry);
scrap is burden-free under cut-off; NMVOC and the dusts have no CAS identity; CO, SO2, NOx, HCl,
HF, Hg and H2S are outside the climate method. Declared exclusions: heavy metals, PAH, PCDD/F and
PCB (given per t by the BREF, no flow identity chosen), the power plant's and ladle heaters'
NOx, SO2 and dust (no per-gas factors), diffuse dust. Cut-offs without amounts (TODO): process
residues (BF and BOF dusts and sludges, mill scale, recycled to the sinter plant or landfilled),
desulphurisation reagents and slag, refractories, water, compressed air and steam.

2026-12-23 (issue #970): `feed:COKE` now links the library's own producer coke-oven-1 (by-product
ovens, concept, unreviewed), kg for kg: dry coke of 88 % C here, 88.4 % C there. The breeze stays on
the shared coke entry. In the open-background build this raises the steel's GWP100 by 0.4 % (1.702 to
1.709 kg CO2e/kg). The standalone lca/lca.yaml describes the original link.

## D-013 Allocation (2026-12-03)

Four outputs: crude steel, the exported electricity, granulated BF slag (to cement making, SRC-1
p. 10) and BOF slag (aggregate). The electricity is an exported utility, a co-product allocated
by exergy (docs/system-model.md section 2, ADR 0042). The steel has no heating value, so its
exergy is used: the Gibbs energy its iron releases on returning to hematite (Fe + 3/4 O2 -> 1/2
Fe2O3, 371.7 kJ/mol at 298.15 K from the NASA data, 6.66 MJ/kg Fe; the reference species' own
exergies of a few kJ/mol neglected), 6652 MJ/t of steel, against 3.6 MJ/kWh x 162 kWh = 582 MJ.
Shares: steel 0.9195, electricity 0.0805 (scripts/balance.py). The slags get 0, as in the Tier 1
dataset: no open prices for the WBCSD rule, mass allocation would load them with about 22 % (276.6
kg of slag in 1276.6 kg of steel and slags, 21.7 %), which is no
physical relationship for a slag. Recorded as `allocation.deviation` in lca/lca.yaml: the build
reports rule `deviation`. With shares 1/0 (no allocation) the CO2 per t of steel is 1454 kg,
with the shares 1337 kg.

## D-014 Benchmarks and CO2 against open figures (2026-12-03)

benchmarks/iron-steel.yaml binds six KPIs to the new dataset: the reducing agent (480 kg/t HM,
inside 453 to 514, not independent), the BF slag (241 kg/t HM, inside 150.0 to 346.6), the
converter oxygen (68.3 kg/t, explained: 3.4 % below 70.7 to 100.0 kg/t, D-008), the BOF slag
(72.7 kg/t, explained: below 85 to 165, D-008), the scrap charge (190, inside 101 to 340, not
independent) and the direct CO2 (no open reference with this boundary).

CO2 for context (our arithmetic, not a range of any source): the works inside this boundary
emits 1454 kg CO2/t of crude steel. Adding the coke ovens and the pellet plant at the IPCC Tier 1
factors (0.56 t/t coke x 303 kg coke = 170 kg; pellets 0.03 t/t x 293 kg = 9 kg, SRC-3) gives
about 1630 kg/t of direct CO2 for a works with its own coke ovens. worldsteel's BF-BOF figure,
2.33 t CO2/t crude steel cast in 2021 and 2022 (SRC-2 p. 3), is a global production-weighted
average over scopes 1, 2 and some scope 3; the model's 1454 kg/t is 38 % below it and the
1630 kg/t with coke ovens and pellets 30 % below. The difference is not explained by one number:
the scope here leaves out mining, transport, lime, oxygen and the other upstream inputs, makes all
the works' power from its own gases, and takes an EU reducing agent rate (480 kg/t HM) against a
world average whose regions run at different rates (SRC-1 Figure 6.4); it is not a validation. The IPCC Tier 1 factor for BF and BOF without
coke ovens and sinter, 1.46 t/t (world data of 2003, SRC-3), compares with the model's 1291 kg/t
for the same parts (total less the sinter strand's 163 kg).

### Open build reconciliation (#1843, 2027-01-01)

Use the default DE site of `scripts/build_lci.py --background open`, AR6 GWP100 rows of
`*-lcia-results.csv`, and the input amounts in `lca/dataset.yaml` divided by 500001 kg/h
of cast steel. The standalone foreground gap list predates the shared links. Check the
exported exchanges, including the chemical keys from process.yaml, before adding burdens.

* **Coal supply correction.** The current baseline after #970 is 1.7083 kg CO2e/kg.
  Only breeze uses the shared coke proxy. The BF takes 0.26273 kg dry coke/kg from
  coke-oven-1. Its industrial coal proxy understated supply by 0.07959 kg CO2e/kg coal
  (DESNZ 2026 coking grade less industrial, lci/open/steel-feeds.yaml). Multiply by
  1.3337 kg charged/kg coke, the oven's 0.8416 energy share for coke, the BF coke rate
  and 0.9195 for steel. This adds 0.0216, bringing steel to **1.7299** and the gap
  against SRC-2 to **0.6001** (26 %). The 72 % link in lci/open/steel-routes.yaml
  passes through 0.0155 to **crude-steel-world**, from 1.3898 to 1.4054. The two
  arc furnace shares and the route mix are unchanged.
* **Coking yield and energy.** The 1.3337 charged includes 8 % moisture (1.227 dry).
  The oven burns 3.679 MJ of its own gas per kg coke and counts its stack, steam and
  electricity. Exported gas takes 10.38 % of burdens and its remaining carbon leaves
  for the gas user (coke-oven-1 D-007, D-009, D-011). Counting the whole coal charge
  as oxidised here would duplicate coke carbon and include gas and tar sold elsewhere.
  Coke supply rises from 0.627 to 0.716 per kg, contributing 0.188 per kg steel before
  D-013. The separate 0.04031 kg breeze adds 0.024 (29.11 MJ/kg times 0.02062 per MJ,
  lci/mappings.yaml and lci/open/coke.yaml, including coal supply and oven heat).
* **Ore preparation.** Before allocation the on-site strand contributes 0.163 of the
  1.454 direct CO2 above. Its fines and the BF lump together add 1.028 × 0.0196 = 0.020
  upstream. Bought pellets add 0.293 × 0.0598 = 0.0175, including ore, 0.424 MJ heat
  and 0.02125 kWh per kg pellet (steel-feeds.yaml). Neither a second sinter purchase
  nor the illustrative IPCC factors above belong in this total. PCI supply adds
  0.1441 × 0.41815 = 0.0603. The remaining roughly 0.117 includes lime, limestone,
  gases, alloying and scrap preparation.
* **Power.** D-013 leaves 91.95 % with steel. Assigning all burdens to steel without
  credit for the 0.162 kWh/kg export gives 1.7299 / 0.9195 = 1.8814, up 0.1515.
  Substitution would subtract 0.162 times the displaced kg CO2e/kWh from that total.
  The BF and BOF gas combustion already appears in the stacks.
* **Reductant sensitivity (ASSUMED).** The design uses 310 coke + 170 PCI per t HM
  (SRC-1 Table 6.25). Combining Table 6.1's 359 coke with that same high injection
  would mix cases. At 0.848 t HM/t steel, hold PCI, yield and power fixed and oxidise
  each additional kg of 88 % C coke fully. Including coke supply, the unallocated
  increment is 0.848 × (0.88 × 44/12 + 0.716) / 1000 per kg/t HM. Moving from 480
  to the EU-15 mean 486 adds 0.020, or to the EU high 514 adds 0.114 (SRC-1 §6.2.2.4).
  Even the latter plus assigning all power burdens to steel leaves 2.33 − 1.8814 −
  0.114 = **0.335 OPEN**. These are sensitivities. No matched global reductant rate,
  scrap charge or itemised scope bridge is available here to apportion the residual.
  SRC-2 measures CO2 with selected upstream sources, whereas this screening inventory
  includes other greenhouse gases and retains D-012 exclusions.


## D-015 Tier 1 against Tier 2, and the Tier 1 dataset (2026-12-03)

The Tier 1 dataset is removed (it described the same product; cement-clinker-1, adipic-acid-1 and
vcm-1 did the same). Its sources stay: SRC-1, SRC-3, SRC-4 here and in process.yaml.

| per t crude steel | Tier 1 (SRC-7) | Tier 2 |
|---|---|---|
| boundary | coke ovens, sinter, BF, BOF; gases burnt, no power credited | sinter, BF, stoves, BOF, power plant; coke bought |
| hot metal | 859.5 kg (Table 7.3 midpoint) | 848 kg |
| coke (with breeze) | 351 kg (BREF 2004 averages, 359 kg/t HM) | 303 kg (310 kg/t HM, BREF typical PCI case) |
| injectants | coal 162 + oil 30.1 kg/t HM | coal 170 kg/t HM |
| scrap | 220.5 kg (midpoint) | 190 kg (BREF "usually approximately") |
| electricity | 143 kWh bought (gross) | 162 kWh exported (net of own use) |
| CO2 | 1802 kg (with the coke ovens) | 1454 kg (without them) |

## D-016 Hazards (2026-12-03)

- **Carbon monoxide.** BF gas (20 to 28 % CO) and BOF gas (55 to 80 % CO) are toxic and
  flammable. Leaks at the furnace top, tuyeres, gas cleaning, gas mains, holders, stoves and the
  converter hood are the main toxic hazard of an integrated works: fixed CO detection, gas-tight
  isolation (goggle valves, water seals), purging with nitrogen or steam before and after
  maintenance, and breathing apparatus for entry. A gas holder or main must not take in air:
  BOF gas is collected only above a set CO and below a set O2 content, the rest is flared (SRC-1
  Table 7.5 note), and mains are purged with inert gas before admitting gas.
- **Blast furnace top bleeders.** On a furnace upset (a slip or hanging burden, a gas cleaning
  or top pressure control failure) the bleeder valves at the furnace top open to protect the
  shell and release raw, CO-laden and dusty top gas to the atmosphere at height; semi-clean gas
  is also vented on upsets of the gas cleaning. Both are toxic and flammable releases: the bleeder
  setting and the events that open them, CO monitoring of the top platforms and the area below,
  and the dust and CO emitted per event belong to the next stage (not in the LCI, a non-routine
  emission).
- **Water into the hearth.** Leaking tuyeres, coolers or staves put water into the furnace and
  onto hot metal and slag: steam explosions and hydrogen; cooling-water leak detection and
  isolation of the failed element.
- **Explosions of process gas.** CO and H2 with air: burner management on stoves, boiler and
  flare (flame supervision, purge before ignition); the electrostatic precipitators of the BOF
  gas and the sinter waste gas need CO-related trips.
- **Molten metal and slag.** Hot metal at about 1470 C and steel at 1650 C: breakouts from the
  hearth, tap hole and runners, ladle and torpedo failures, and above all molten metal or slag
  meeting water (granulation, wet scrap, cooling water leaks) cause steam explosions; dry scrap
  and controlled granulation water are basic measures.
- **Hot stoves.** Domes at 1100 to 1500 C and blast at 1200 C under pressure: hot blast main
  failures and stove explosions from gas leaking into a stove on blast; valve interlocks
  between heating and blowing.
- **Oxygen.** The blast enrichment and the lance oxygen: oxygen-enriched atmospheres and fires in
  oxygen piping (cleaning for oxygen service, velocity limits); a water-cooled lance leak puts
  water into the bath.
- **Nitrogen and argon** for purging and stirring: asphyxiation in confined spaces.
- **Coal dust**: pulverised coal preparation and injection are fire and dust explosion hazards
  (inerting).
- **Dusts and emissions**: sinter waste gas (dust, metals, PCDD/F), cast house fume, BOF fume.

The C&E is empty, as at the concept stage of other entries.

## D-017 Dust: one exchange per source (2026-12-13)

Decision: the one exchange PM-unspecified, which summed the dust of four sources of D-012, is replaced
by **one emission exchange per source**, so that each source takes the size distribution of AP-42
for its own kind of source (ADR 0055; `dust.*` of lci/mappings.yaml). The amounts are unchanged
(the estimates of D-012, the BREF midpoints):

| exchange | source | amount | size (US EPA AP-42, section 12.5, Table 12.5-2, 1/95 reformat) |
|---|---|---|---|
| PM-SINTER-GT10 | sinter stack, dust above 10 um (total dust less the PM10) | 178.3 g/t of sinter | stated above 10 um: all particulate matter > 10 um |
| PM-CASTHOUSE | cast house and BF charging | 63.2 g/t of hot metal | uncontrolled cast house, roof monitor: 23 % below 2.5 um, 51 % below 10 um (ASSUMED for dust after abatement) |
| PM-STOVES | hot stoves' flue gas | 6 mg/Nm3 | all below 2.5 um, as the dust of gaseous-fuel combustion (AP-42 section 1.4, Table 1.4-2 footnote c; ASSUMED for cleaned blast furnace gas) |
| PM-BOF | BOF plant after abatement | 78.5 g/t of liquid steel | top-blown BOF, closed hood to a scrubber: 65 % below 2.5 um, 67 % below 10 um (ASSUMED for all the BOF dust) |

PM10 of the sinter stack keeps its entry (`dust.sinter-pm10-esp`, Table 12.5-2 sintering windbox with
a wet ESP). The dust of the sources has no distribution after the plant's own abatement in AP-42, so
each distribution is that of the source type with its nearest control; the split is a screening
estimate (rating C at best).

## Method and dependency table

| what | how | where |
|---|---|---|
| burden, reductants, blast, oxygen, fluxes, scrap, gases | design specifications (core ADR 0070) | flowsheet `specs:` |
| sinter strand, raceway, shaft, bosh, converter, combustion | conversion reactors, conversions per step | process/reactions.yaml, SN1, BF1 to BF3, BOF1, BOF2, HSB, FLR, LH, PP |
| top gas, slag FeO, metal Si, converter FeO, sinter CO | conversions set by hand to targets (L-4) | BF2, BF3, BOF1, SN1 |
| stove gas, blast heat, power, export | scripts/balance.py (balance-output contract, ADR 0027), iterated with propagate (L-3) | spec stove-gas, Q1, P1 to P5 |
| energy checks of the BF, converter, sinter | scripts/balance.py | printed, D-005, D-006, D-008 |
| allocation shares | scripts/balance.py (exergy) | lca/lca.yaml, D-013 |
| inventory | `cheme assess lca --write` | lca/ |

## Core features used (core 1.13.0)

`phase: solid` components; conversion reactors with step conversions; component separators
(`recovery:`); splitters, one with a varied outlet; 23 design specifications solved together;
`process/simulation.yaml` marking the reacting steps adiabatic; an electricity export terminal;
`cheme assess lca` with emission estimates per t of a stream and per Nm3, shares allocation.

## Core limits hit (each a candidate core issue)

- **L-1: no energy model for solids and melts.** Core's property packages refuse solids, liquid
  iron and slags; `cheme process furnace` covers lime calcination only. The stoves, the blast
  furnace, the converter and the sinter strand are balanced in scripts/balance.py with the NASA
  data (slags as solid oxides without heat of fusion). Commented on core#9.
- **L-2: component basis.** No Mn, P or S in the metal and slags, no FeO or magnetite in the
  sinter and ores, no dusts and sludges, ferroalloys as iron, the coal as its elements (its heat of
  formation neglected). This is why the converter's oxygen and slag lie below the BREF (D-008).
- **L-3: no design specification on an energy target.** The stove gas is iterated by hand between
  propagate and the script. Commented on core#409.
- **L-4: a specification cannot vary a conversion.** Five conversions are set by hand to targets:
  indirect reduction (top gas), silica reduction (0.5 % Si), FeO to the BF slag, iron to the BOF
  slag (22 % FeO), CO share of the sinter strand. Commented on core#401.
- **L-5: block balances with linearly dependent reactions.** `cheme validate` fits one set of
  extents to a whole block; with the stoves' (or the flare's) combustion in the same block as the
  furnace's (the converter's) reactions, the set is linearly dependent and one extent comes out
  negative ("runs backwards"), although every step balances. The stoves and the flare are
  therefore blocks of their own. Opened core#422.
- Conversions act on the inlet flows all at once, so the counter-current furnace is three steps in
  series with the gas and the burden together, with no temperature profile or gas-solid
  equilibrium (no Rist diagram, no reserve zone): the degree of indirect reduction is set, not
  predicted.

## Open inputs

- Measured ore, pellet and coal analyses of a real burden (with FeO, MnO, P, S, alkalis, Zn).
- The coke ovens as their own entry (coal blend, COG, by-products), to replace the shared coke
  background: done for the coke on 2026-12-23 (coke-oven-1, D-012); the breeze is still on it.
- The degree of indirect reduction and the stove efficiency from a site.
- Process residues (dusts, sludges, scale): their recycling to the sinter plant and landfill.
- Backgrounds for iron ore, pellets, injection coal, ferroalloys and argon.

## Consumers (2026-12-03)

A grep of `processes/*/lca/mappings.yaml` and `lci/mappings.yaml` for crude steel, hot metal and
iron-steel finds no library plant that consumes crude steel: the construction steel of asu-1 and
the shared `steel-sections` entry are hot-rolled fabricated steel, a different product. Nothing is
re-linked. iron-steel-1 itself consumes lime-1 (now on `feed:LIME`) and asu-1.
