# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
3-Dimethylaminopropylamine (DMAPA) from dimethylamine (DMA) and acrylonitrile (AN) by way of
3-dimethylaminopropionitrile (DMAPN), issue ChemE-as-Code/process-library#1439, a continuous
Tier 2 entry of the library. Concept stage: design basis, balanced BFD/PFD solved by core,
duties, reactor-hazard screen, equipment list, a DWSIM cross-check of part of the flowsheet and a
preliminary gate-to-gate LCI. Out of scope here: P&IDs, layout, HAZOP, cost, datasheets.

Built only from open sources (patents read on Google Patents, the NIST WebBook, PubChem, the NIOSH
Pocket Guide, the open-source `chemicals` and `thermo` packages). Core pinned at `b20bbcc`
(cheme-as-code 1.17.0) with the `props` extra. Templates: `ethylamines-1` (specs, tears,
balance-output script), `hexamethylenediamine-1` (nitrile hydrogenation over Raney nickel),
`fatty-amines-1` (user-defined compounds in DWSIM).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read in
this work.

| id | source | locator and what it gives | status | used for |
|---|---|---|---|---|
| SRC-1 | US 9,079,823 B2 (Rhodia Operations; P. Leconte), Preparation of diamine via the preparation of aminonitrile, https://patents.google.com/patent/US9079823B2/en | Example 1: 680 kg/h AN, 578 kg/h DMA and 1397 kg/h of 8.2 wt% DMA in DMAPN, tubular reactor at 65 C, column at 0.05 MPa, DMA absorbed at 30 C in half of the bottoms, 1258 kg/h of DMAPN at 99.6 % or better. Example 2: 629 kg/h DMAPN, 27 kg/h water with 0.1 % NaOH, 80 C, 2.5 MPa, 5 wt% Raney nickel (1.6 wt% Ti, 1.2 mol NaOH per kg Ni), tangential filter, 681 kg/h of crude. Example 3: 1362 kg/h of crude, evaporator at 127 C, 7.8 kg/h of bottoms washed with 0.25 kg/h of water, column at 0.095 MPa: 56 kg/h of water with about 3 % light amines, 1300 kg/h of DMAPA at 99.8 % or better as a side draw at 133 C, 6 kg/h of tails at 145 C. Description: 25 to 110 C and 5 to 25 mol% excess for the addition; up to 150 C (preferably 50 to 100 C) and 0.1 to 10 MPa for the hydrogenation; conversion and selectivity of each step above 99 % | read | D-002, D-004 to D-007 |
| SRC-2 | US 4,172,091 A (Ruhrchemie), https://patents.google.com/patent/US4172091A/en | example: bubble column at 50 C, 42 min, total AN conversion, more than 99.9 % selectivity to DMAPN | read | D-004 |
| SRC-3 | US 9,126,901 B2 (Rhodia Operations, Solvay), https://patents.google.com/patent/US9126901B2/en | tubular reactor at 65 C and 5 bar, about 10 min; column at 0.5 bar; DMAPN with less than 0.06 % AN | read | D-004, D-005 |
| SRC-4 | US 8,710,269 B2 (BASF), https://patents.google.com/patent/US8710269B2/en | addition at 50 to 80 C, 3 to 8 bar, 1.02 to 1.10 mol DMA per mol AN; the by-product 2-(dimethylaminomethyl)glutaronitrile at 227 ppm with and 373 ppm without water; the addition can run back when hot; DMAPN hard to separate from DMAPA; hydrogenation over a cobalt fixed bed at 120 C and 180 bar with ammonia | read | D-001, D-004, D-006, D-007 |
| SRC-5 | US 6,660,887 B1 (Solutia), https://patents.google.com/patent/US6660887B1/en | sponge nickel with KOH or NaOH, 90 C, 7.8 atm; n-propylamine 89 to 223 ppm, secondary amine 200 to 308 ppm; molar yield 99.98 % | read | D-006 |
| SRC-6 | EP 0 913 388 A1 (Air Products), https://patents.google.com/patent/EP0913388A1/en | Examples 7 to 21: 15 uses of one sponge-cobalt charge with lithium hydroxide, DMAPA 96.15 to 98.15 wt%, secondary amine 1.1 to 1.9 wt%, water-free | read | D-006, benchmark (D-012) |
| SRC-7 | NIST Chemistry WebBook, https://webbook.nist.gov/ | DMAPN: liquid formation enthalpy +43.6 kJ/mol (Gutner and Lebedeva 1979), boiling point 446.2 K, heat of vaporization 45.9 kJ/mol at 345 K. DMAPA: liquid -76.9 and -77.3 kJ/mol, 42.24 kJ/mol of vaporization at 298 K, boiling point 406 K (Lebedeva 1984) | read | D-004, D-006, D-008 |
| SRC-8 | `chemicals` 1.5.2 and `thermo` 0.6.1 (C. Bell, MIT) | formation enthalpies of AN, DMA, propylamine and ammonia, vapour pressures, liquid heat capacities, Joback and Ambrose-Walton estimates for the secondary amine | open-source packages | D-004 to D-008, D-011 |
| SRC-9 | PubChem, CID 7993 (DMAPA) and 15615 (DMAPN) | identifiers; DMAPA vapour pressure 1.33 kPa at 30 C, flash point 35 C (closed cup), hazard statements H226, H302, H314, H317; US production band 70 to 85 million lb in 2022 and 2023 (EPA chemical data reporting) | read | registry, D-007, D-009 |
| SRC-10 | NIOSH Pocket Guide to Chemical Hazards, https://www.cdc.gov/niosh/npg/npgd0014.html (acrylonitrile) and npgd0219.html (dimethylamine) | exposure limits, incompatibilities, polymerisation | read | D-009 |

Leads named in the issue, not read and not used for any value: Ullmann's Encyclopedia of
Industrial Chemistry, Amines, Aliphatic (DOI 10.1002/14356007.a02_001.pub3, Sec. 8.1.2) and
Nitriles (DOI 10.1002/14356007.a17_363).

Not found open in this work: Raney nickel consumption, steam and power of a plant, the reflux and
stages of the DMAPA column, vapour-liquid data of water with DMAPA, calorimetry of the addition.

## D-001 Route and boundary (2026-12-24)
Decision: addition of DMA to AN without a catalyst, then low-pressure hydrogenation of DMAPN over
Raney nickel with a trace of caustic soda, one continuous train. Boundary: from AN, anhydrous
DMA, hydrogen, caustic soda and demineralised water at the battery limit to DMAPA in storage, the
vent to the flare, two aqueous wastes to treatment and the tails to incineration. The feeds'
production (acrylonitrile-1, methylamines-1, hydrogen-1, chlor-alkali-1), storage, utilities and
waste treatment lie outside.
Reason: SRC-1 is the only open source read that gives a consistent set of flow rates for all three
sections, addition with recycle, hydrogenation and distillation.
Rejected: the high-pressure cobalt fixed bed with ammonia (SRC-4: 180 bar and an ammonia recycle);
sponge cobalt with lithium hydroxide (SRC-6: more secondary amine).
Out of scope: 1,3-diaminopropane, 3-(diethylamino)propylamine, 3-(methylamino)propylamine and the
other diamines made from acrylonitrile and another amine or ammonia. They need other feeds,
selectivities and separations; none is covered or claimed here.

## D-002 Capacity (2026-12-24)
Decision: 680 kg/h of AN, the rate of SRC-1's Example 1, which gives 1302 kg/h of DMAPA, 10.4 kt/a
in 8000 h.
Reason: the patent's rates can then be compared stream by stream (D-007). For scale, SRC-9's US
production band is about 32 to 39 kt/a.
Assumptions: 8000 h/a ASSUMED.

## D-003 Feeds (2026-12-24)
Decision: AN, anhydrous DMA and hydrogen are taken as pure; caustic soda as 50 wt%; water
demineralised. Library producers: acrylonitrile-1, methylamines-1, hydrogen-1 (99.9 mol%, let down
from 2850 kPa(a)), chlor-alkali-1.
Assumptions: the inhibitor of the AN, water in the AN and mono- or trimethylamine in the DMA are
not modelled (ASSUMED). Monomethylamine would add to AN as well and end in the product.

Use per kg of DMAPA against the stoichiometric minimum:

| feed | minimum | flowsheet | where the excess goes |
|---|---|---|---|
| acrylonitrile | 0.5193 | 0.5221 | secondary amine and DMAPA in the tails (0.25 % and 0.24 % of the DMAPN), DMAPN in the product, DMAPA in the water and the vent |
| dimethylamine | 0.4412 | 0.4445 | the same, and 1.25 kg/h of DMA that stays in the aminonitrile and leaves with the column water and the vent |
| hydrogen | 0.0395 | 0.0409 | 1.57 kg/h of the 3 % excess in the vent (D-006), and the by-products |

## D-004 Addition reactor (2026-12-24)
Decision: a tubular liquid-phase reactor at 338 K and 500 kPa(a) at the outlet, no catalyst; DMA
to AN 1.199 mol/mol at the inlet (a design specification on the fresh DMA); 99.9 % of the AN
converted, all of it to DMAPN.
Reason: temperature and ratio are SRC-1's Example 1 (578 kg/h fresh DMA plus 8.2 wt% of 1397 kg/h
against 680 kg/h AN), the pressure is SRC-3's 5 bar (500 kPa). The specification gives 579.0 kg/h of fresh
DMA against the patent's 578.
Heat: -62.4 kJ/mol from liquid formation enthalpies (process/reactions.yaml): 222 kW, of which
55 kW warm the feed from 302 to 338 K; core writes the 167 kW removed (Q1).
Pressure: SRC-3's 5 bar is taken as absolute and as the outlet pressure (S5), both ASSUMED. The inlet
(S4) is at 550 kPa(a): 50 kPa on top as an allowance for the pressure drop of the tubular reactor,
ASSUMED, not from SRC-3 and not calculated, because the tube is not sized (O-6). It sets only the
feed pumps' head, inside their ASSUMED 2 kW (D-008); no flow or duty depends on it.
Assumptions: the conversion is ASSUMED between SRC-1's statement (above 99 %) and SRC-2's total
conversion. The glutaronitrile by-product (200 to 400 ppm, SRC-4) is not modelled: at 0.03 wt%
it would be about 0.4 kg/h. Volume not set; SRC-3 needs about 10 min.
Rejected: a catalyst or water as an accelerator (SRC-4 uses water; it would have to be removed or
carried into the hydrogenation).

## D-005 Dimethylamine recovery and recycle (2026-12-24)
Decision: C-101 at 50 kPa(a) (SRC-1) strips the DMA; a knock-back condenser at 313 K returns the
DMAPN; the vacuum pump K-101 sends the gas at 110 kPa(a) to the absorber A-101, where 50.5 % of
the DMAPN, cooled to 303 K, takes it up. The solution S3 is the torn recycle.
Splits: 97.8 % of the DMA and 90 % of the AN overhead, ASSUMED. They leave 0.10 wt% DMA and
0.003 wt% AN in the DMAPN (SRC-1: at least 99.6 % pure; SRC-3: below 0.06 % AN). The DMAPN overhead
is not free: the condenser is partial, so its gas leaves saturated. At 313 K and 50 kPa(a) that is
1.23 mol% DMAPN by Raoult's law, 0.121 % of the DMAPN fed; the script stops if S6's dew point
departs from 313 K by more than 0.1 K.
Reflux: 0.5 mol of condensate per mol of gas ASSUMED, ten times the Underwood minimum of 0.051 (Raoult).
The condensate is the liquid in equilibrium with the gas: 84.7 mol% DMAPN, 14.5 % DMA, 0.8 % AN,
not the gas's own composition. The vapour from the top stage then holds 29 mol% DMAPN at 385 K;
cooling it to 313 K takes 23 kW (Q3), which the reboiler supplies (Q2, 157 kW). A lower reflux
would save most of this; it needs the column's stages (O-2).
Limit: DMAPN's vapour-pressure fit is made for 390 to 450 K and is extrapolated to 313 K here. The
Landolt set of thermo reads 25 to 36 % lower at 345 to 332 K, where its own range ends, so the real
carry-over may be lower. It only circulates through the absorber: the product does not change.
Check: the absorber liquor has a bubble pressure of 40 kPa at 303 K against 110 kPa(a), so all
the DMA can be absorbed; a small vent for inerts is not drawn.
No purge: DMA is the only component that builds up, and the specification fixes it. The AN that
returns is converted again. Methylamine impurities would need a purge (D-003, O-3).

## D-006 Hydrogenation (2026-12-24)
Decision: one stirred slurry reactor at 353 K and 2500 kPa(a) with Raney nickel, 53.9 kg/h of water
and 0.054 kg/h of sodium hydroxide, tangential filter (SRC-1, Example 2, scaled to the DMAPN rate).
Conversions of the DMAPN, ASSUMED: 99.70 % to DMAPA, 0.25 % to the secondary amine
3,3'-iminobis(N,N-dimethylpropylamine) with release of ammonia, 0.05 % unconverted; residual AN
completely to n-propylamine.
Reason for 0.25 %: the 6 kg/h of tails that SRC-1 reports at 145 C and about atmospheric pressure
hold about 3 kg/h of the secondary amine if they are a mixture of it and DMAPA at the bubble point
(vapour pressures of D-008); 0.25 % gives that. The calculated tails boil at 418.9 K against 418.2.
It lies between SRC-5 (200 to 308 ppm) and SRC-6 (1.1 to 1.9 wt%).
Heat: -120.65 kJ/mol DMAPN (SRC-7, both liquids): 429 kW with the side reactions; core writes
407 kW removed (Q5), with 20 kW of agitation in and the feed's warming taken off.
Hydrogen: 2.06 mol/mol DMAPN, 3 % above stoichiometric, ASSUMED: about 1 % dissolved and 2 %
purged. No open source gives the vent. Purge and let-down gas are taken together through V-201.
Let-down: V-201 is an adiabatic flash of the effluent to 150 kPa(a), gas and liquid in equilibrium by
Raoult's law with the vapour pressures used everywhere else (D-008), all the hydrogen in the gas.
It falls to 351.6 K, and the gas (S28, 10.0 kg/h) carries 7.5 mol% DMAPA and 5.6 mol% water. Sent
to the flare as it is, it would lose 7.0 kg/h of DMAPA, 0.5 % of the product.
Vent condenser: E-202 therefore cools the gas to 288 K with chilled water (2.0 kW, Q11; the outlet
temperature is ASSUMED). Condensate and vent are again in equilibrium: 7.8 kg/h of condensate (S29,
88 wt% DMAPA) run to E-301 with the crude, and 2.3 kg/h of vent (S17: 97.3 mol% hydrogen, 1.2 %
ammonia, 0.8 % DMA, 0.5 % water, 0.2 % DMAPA, 0.17 kg/h) go to the flare.
SRC-1 names no vent condenser: it is this design's addition. The splits in the flowsheet repeat
the flashes of scripts/balance.py, which stops if they differ.
Limits: Raoult's law for ammonia, DMA and water in a diamine is a rough guess (water and ammonia
are probably held back more), DMAPA's vapour pressure at 288 K is extrapolated 15 K below its fit,
and a purge taken straight from R-201 at 2500 kPa(a) would carry less amine than assumed here.
Core warns that S14 and S15 enter below the catalyst's temperature window: they enter a
back-mixed slurry at 353 K, inside the window, so the warning is accepted.
Catalyst: Raney nickel has a make-up that no source read gives; it is a gap (O-1, D-010).

## D-007 Purification (2026-12-24)
Decision: SRC-1's Example 3: evaporator E-301 at atmospheric pressure and 403 K, the caustic-bearing
bottoms washed in the decanter V-302 and its organic layer returned, the column C-301 at 95 kPa(a)
with a liquid side draw at 405 K. The splits are ASSUMED so that the streams repeat the example;
E-301's water, secondary amine and DMAPN are in equilibrium with its vapour (below).

| quantity | flowsheet | SRC-1 |
|---|---|---|
| fresh dimethylamine, kg/h | 579.0 | 578 |
| recycled solution, kg/h (wt% DMA) | 1401 (8.16) | 1397 (8.2) |
| aminonitrile, kg/h | 1259 | 1258 |
| crude with the vent condensate, kg/h | 1364 | 1362 |
| evaporator bottoms, kg/h | 7.3 | 7.8 |
| column water, kg/h (wt% light amines) | 55.3 (2.7) | 56 (about 3) |
| product, kg/h (wt% DMAPA) | 1302 (99.94) | 1300 (at least 99.8) |
| tails, kg/h | 6.1 | 6 |

This agreement is by construction: it shows that the patent's three examples close as one plant,
not that the splits are predicted.
Evaporator temperature: the crude vapour S19 must be free of liquid, or it would carry caustic soda
into C-301. With the vapour pressures of process/materials.yaml its dew point at 101.3 kPa(a) is
403.0 K, so E-301 runs there. At SRC-1's 127 C (400.15 K) S19 would be all vapour only below about
92.5 kPa(a), less than C-301's own 95 to 97 kPa(a), and part of it would condense at 101.3. The 3 K
are within the doubt about DMAPA's vapour pressure (D-008), so they do not contradict the patent.
Its bottoms S20 are the liquid in equilibrium with S19: the DMAPA share (0.52 %) is ASSUMED, the
water, secondary amine and DMAPN with it follow, so S20 boils at the same temperature.
Side draw: S25 is a boiling liquid. At 97 kPa(a), 2 kPa more than at the column's top, its bubble
point is 405.1 K. SRC-1's 133 C (406.15 K) needs 100.2 kPa(a), more than the 100 kPa(a)
assumed at the bottom, so the pressure profile is kept and the temperature follows the model, 1 K
below the patent, within the doubt about DMAPA's vapour pressure.
Reflux: 9.5 mol per mol of distillate ASSUMED, 1.37 times the Underwood minimum of 6.94. The minimum
is for S19 let down to the column's 97 kPa(a), 1.4 K superheated (q = -0.006), with the water/DMAPA
relative volatility of 2.97 from Raoult's law at its dew point there (401.6 K), where the pinch
lies; the volatility at the mean column temperature (3.04) would understate it. Water and a
diamine attract each other, so the real volatility at the water-poor end may be lower and the
minimum higher; no open vapour-liquid data were found (O-2). Stages are not claimed.
The unconverted DMAPN goes with the product (SRC-4 calls it hard to separate): 0.05 wt%.
Water: the column water holds 1.5 kg/h of amines and ammonia and is discharged. Reuse in the
hydrogenation would save about 0.04 kg/kg of water, but the light amines would build up (O-3).

## D-008 Duties, utilities and energy balance (2026-12-24)
Decision: the two reactor duties come from core; the other duties and the calculated temperatures from
scripts/balance.py on the liquid at 298.15 K, with constant liquid heat capacities, heats of
vaporization at 298 K, ideal-gas heat capacities and Raoult's law.
Data: DMAPA's vapour pressure is a line through SRC-9's 30 C point and SRC-7's boiling point; the
Landolt set in thermo (115 kPa at 400 K) contradicts both that boiling point and SRC-1's side draw
at 133 C and is not used. DMAPN's heat of vaporization at 298 K is 45.9 kJ/mol at 345 K brought down
with the heat capacities (48.1 kJ/mol).
Results: MP steam 351 kW, LP steam 210 kW, cooling water 1203 kW, chilled water 23 kW, power 27.8 kW.
Per kg of DMAPA 0.270, 0.161, 0.924, 0.018 and 0.021 kWh. The plant's energy balance closes within 0.4 kW, of
which 0.3 kW is the decanter's cooling to the surroundings.
Phases: the script stops if a stream stated as liquid would boil, or one stated as vapour would
condense, at its temperature and pressure by the same model.
Power: 2.8 kW for the vacuum pump calculated (isentropic 0.6, drive 0.95 ASSUMED); 25 kW for
agitator, filter loop and pumps ASSUMED without a sizing.
Cooling: water at 298/308 K (ASSUMED, the library's cooling tower) for all but the absorber and the
vent condenser E-202 (288 K, D-006). A-101 is
held at 303 K, below the water's return temperature, so its 21 kW go to chilled water at 279/285 K
(utility-chiller). E-102 cools to 303 K, 5 K above the water's supply, in counter-current.
R-101's feed enters at 302 K, colder than the returning water: only the section where the reaction
has warmed the liquid above about 313 K is jacketed (DWSIM's utility check warns of this).
Uncertainty: with the 43 kJ/mol that DMAPA's vapour-pressure line implies in place of about
37 kJ/mol at the boiling point, the evaporator would need about 20 kW more and C-301's reboiler as
much less; the total steam does not change.
No heat integration: C-301's condenser at 371 K could preheat the crude or part of C-101's feed
(O-4).

## D-009 Hazards (2026-12-24)
The statements on hydrogen, Raney nickel and vacuum are general engineering knowledge without a source
read here; the others carry theirs.

- **Acrylonitrile**: flammable liquid, NIOSH potential occupational carcinogen, IDLH 60 ppm, NIOSH
  limit 1 ppm; it may polymerise spontaneously or with strong alkali and is incompatible with
  amines (SRC-10). Here it meets an amine on purpose: the two are mixed only in M-101, directly
  before the cooled reactor, and backflow of amine or caustic soda into the AN supply must be
  prevented. Inhibitor and storage atmosphere are to be settled with the supplier.
- **Dimethylamine**: flammable gas, liquid only under pressure, IDLH 500 ppm, limit 10 ppm; it
  attacks aluminium, brass, copper and zinc (SRC-10), so those are excluded from its service.
- **Hydrogen** at 2.5 MPa: flammable over a wide range and easily ignited; leaks and the vent to
  the flare are the scenarios. Raney nickel is pyrophoric when dry: the filter and the spent
  catalyst stay wet and under inert gas.
- **Vacuum**: C-101 runs at 50 kPa(a) with flammable vapour; air drawn in would form an explosive
  mixture, so oxygen monitoring at K-101 is a next-stage item.
- **DMAPA**: flammable (flash point 35 C), corrosive, skin sensitiser (SRC-9).
- **Runaway of the addition** (`cheme process reactor-hazards`): adiabatic rise 148 K, end
  temperature about 450 K, above the 383 K taken as the limit (upper end of SRC-1's range,
  ASSUMED). The warning stands. SRC-4 also warns that DMAPN splits back into its feeds when hot.
  Loss of cooling must stop the AN feed, and a dilution or relief case must be worked out.
- **R-201**: the hazard screen needs one inlet stream and gives no result. By hand: with the slurry
  full of product and the feed dosed, only the unconverted DMAPN can react on, and stopping
  hydrogen stops the reaction. If the feed's whole heat (429 kW on 1366 kg/h at about 2.3 kJ/kg/K)
  stayed in it, it would rise by about 490 K, so dosing control is essential.
No calorimetry was found (O-5). No HAZOP has been done.

## D-010 Life cycle inventory (2026-12-24)
Decision: gate-to-gate per kg of DMAPA, one product, no allocation. In the library build AN, DMA,
hydrogen and caustic soda link to their producers, steam is counted as heat, the wastes go to
treatment entries by composition (lca/mappings.yaml).
Gaps: the Raney nickel make-up, its nickel and the spent catalyst are not in the inventory; no
number was found, none is guessed (O-1). Fugitive, storage and flare NOx emissions are not
estimated. The hydrogen vent (12 wt% carbon) is counted as thermal oxidation at 15 % carbon,
the nearest level.

## D-011 DWSIM cross-check (2026-12-24)
Decision: DWSIM 9.0.5 with Peng-Robinson and a user-defined aminonitrile runs the addition reactor,
C-101 (shortcut column), E-102 and the splitter. The run is recorded in process/simulation-run.json;
it changed no flowsheet value. It converged; the energy closures are below 0.01 kW.

| quantity | flowsheet | DWSIM | remark |
|---|---|---|---|
| S7 aminonitrile, kg/h | 2543.4 | 2543.8 | within tolerance |
| S6 overhead, kg/h (mol% DMA) | 116.8 (98.3) | 116.5 (98.5) | less acrylonitrile overhead (0.25 against 0.45 mol%) |
| C-101 bottoms, K | 419.1 | 422.5 | |
| C-101 minimum reflux | 0.05 | none needed | the feed flashes at 50 kPa(a) |
| R-101 heat removed, kW | 167 | 212 | +27 %; 11 kW of it DWSIM's own formation enthalpy of AN |
| C-101 reboiler, kW | 157 | 181 | +16 %; see below |
| E-102, kW | 168 | 212 | +26 % |
| C-101 overhead temperature and condenser | 313 K, 23 kW | 263 K, 34 kW | not comparable: DWSIM's total condenser liquefies the DMA |

R-101's difference (167 against 212 kW, 45 kW) is unresolved: beyond the 11 kW in the table its cause is not
established. The flowsheet keeps core's 167 kW (O-8).
E-102 differs mainly because Peng-Robinson on Joback's critical constants gives the aminonitrile
a liquid heat capacity about a quarter above the estimate used here (2.05 kJ/kg/K). Neither is a
measurement. C-101's reboiler has the same bias as E-102, partly offset because the total condenser
returns a reflux of DMA, which takes less heat than the aminonitrile of the design's partial
condenser; its steam is uncertain by about 40 kW (0.03 kWh/kg), the bias on the bottoms' heat (O-2).
Not simulated, and why:
- M-101 and A-101: a mixer with pump power and an absorber drawn as a cooled mixer have no DWSIM
  unit, so the recycle stays with core's tear; K-101: its suction leaves DWSIM's column as liquid;
- the hydrogenation, E-301 and V-302: caustic soda with water is an electrolyte the route refuses;
- C-101 as a rigorous column (10 stages) did not converge; the shortcut column was used;
- C-301: a rigorous column with the side draw was tried with 40, 25 and 20 stages on its own feeds;
  none converged (iteration limit, bubble-point and compressibility failures). The shortcut
  column has no side draw. E-303 follows it.

Hand check of the main duties outside DWSIM, with rounded values and without the script:
- R-201: 12.8 kmol/h x 120.65 kJ/mol = 429 kW; the feed's 1313 kg/h x 2.1 kJ/kg/K x 50 K = 38 kW
  off, 20 kW of agitation on: 411 kW (407);
- C-101's condenser: 1.28 kmol/h of condensate, 1.08 DMAPN x 48 kJ/mol + 0.19 DMA x 25 kJ/mol =
  16 kW, and 3.8 kmol/h of vapour cooled by 72 K at about 0.1 kJ/mol/K = 8 kW: 24 kW (23);
- E-301: 12.7 kmol/h DMAPA x 37 kJ/mol + 3.0 kmol/h water x 41 kJ/mol = 165 kW, 1364 kg/h x
  2.3 kJ/kg/K x 51.4 K = 45 kW: 210 kW (210);
- C-301's condenser: 10.5 x 3.02 kmol/h x 41 kJ/mol = 361 kW and 4 kW of cooling: 365 kW (363);
- E-202: 0.067 kmol/h DMAPA x 42 kJ/mol + 0.047 kmol/h water x 44 kJ/mol = 1.4 kW, and 0.92 kmol/h of
  gas cooled by 63 K at about 0.036 kJ/mol/K = 0.6 kW: 2.0 kW (2.0).

## D-012 Registry and benchmarks (2026-12-24)
Decision: chemicals 3-dimethylaminopropylamine and 3-dimethylaminopropionitrile; coverage entry at
the next rank (215, provisional); two KPIs. The acrylonitrile KPI is bound to SRC-6, a source the
dataset does not use for its yields: 0.529 to 0.540 kg/kg, the dataset 0.522 below it with the reason
given. The hydrogen KPI has no open reference.

## Limits and open items

- O-1: Raney nickel consumption, its regeneration and disposal: supplier or pilot data.
- O-2: vapour-liquid data of water with DMAPA (reflux and stages of C-301), DMAPN's vapour pressure
  near 313 K and the stages of C-101 (its carry-over and reflux), DMAPA's near 400 K, measured liquid heat
  capacities of DMAPN and DMAPA, vapour pressure of the secondary amine.
- O-3: water reuse and purges for light amines, methylamine impurities and inerts.
- O-4: heat integration of C-301's condenser.
- O-5: calorimetry of the addition and of hot DMAPN; relief and emergency-stop design; HAZOP.
- O-6: reactor volumes, R-101's pressure drop and catalyst load; the conversions are not kinetics.
- O-7: vapour-liquid data of ammonia, dimethylamine and water in DMAPA for the let-down and the vent
  condenser (D-006), and the split between reactor purge and dissolved gas.
- O-8: UNRESOLVED (#1439): R-101's heat removed is 167 kW in the flowsheet (Q1, D-004) and 212 kW in
  DWSIM (D-011). 11 kW of the 45 kW is DWSIM's formation enthalpy of AN; the other 34 kW have no
  established cause. Until it is resolved the 167 kW are not confirmed: with 212 kW the cooling water
  would rise by about 0.035 kWh/kg. To close: reconcile the two enthalpy balances term by term, or
  measure the heat of the addition (O-5).
