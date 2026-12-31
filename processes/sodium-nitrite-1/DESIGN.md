# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
The numbers live in `process/*.yaml` and `scripts/balance.py`; the stream table is generated:
`cheme process streams --md` (provenance letter per value). Issue:
ChemE-as-Code/process-library#168.

Run record of this stage (2026-10-28): library branch `case/sodium-nitrite-1` from `9493d54`
(main at `11d50ef`); cheme-as-code 0.8.0 (pyDEXPI 2.1.0), Python 3.15.0; DWSIM not used. Core
state as installed: `cheme process methods` lists ENRTL-PR and PITZER-RKS as unsupported and
the electrolyte route as NaCl-H2O only (issue #168 comment), so the
nitrite/nitrate/carbonate liquors, nitric acid and the salts are **not covered** by any phase,
property or simulation route (`cheme process props --coverage`: every stream outside the
supported mixtures). Core's bounded crystalliser (`crystallizer:`) is predictive
only for a single salt from water; this mother liquor holds three salts, so it would stay at
an imposed yield and is not used (D-008). The core issues themselves on electrolytes and solids could not be
opened from this run (not visible to `gh`); their state is taken from the issue #168 comments.

## 1. Route and boundary memo

- **Route** (issue #168 case notes): ammonia burnt with air over a Pt/Rh gauze to nitric oxide;
  the nitrous gas, partly oxidised so that NO and NO2 are about equimolar, absorbed in soda
  (Na2CO3) solution to sodium nitrite (Na2CO3 + NO + NO2 -> 2 NaNO2 + CO2), with some nitrate
  from excess NO2 (Na2CO3 + 2 NO2 -> NaNO2 + NaNO3 + CO2); the liquor evaporated, sodium nitrite
  crystallised by cooling, centrifuged and dried; the nitrate-rich mother liquor purge inverted
  with nitric acid to sodium nitrate (3 NaNO2 + 2 HNO3 -> 3 NaNO3 + 2 NO + H2O), the NO returned
  to the absorbers. Sources: SRC-2 (soda absorption, crystallisation, mother liquor), SRC-3
  (burner, WHB, alkaline absorption to nitrite liquor), SRC-4 (inversion with NO return),
  SRC-6 (production summary).
- **Absorbent: soda ash, not caustic** (D-003). Both are documented (SRC-2 soda, SRC-3 NaOH).
- **Product form**: dried technical-grade crystalline NaNO2, 99.0 wt-% (D-002). Solutions
  (e.g. 40 % liquor, SRC-3) and food/pharma grades (recrystallised) are outside this case.
- **Nitrate disposition** (issue: "define the nitrogen balance and nitrate disposition"): every
  nitrate formed leaves either in the product (0.83 wt-%, from the cake liquor) or with the
  mother-liquor purge, which is inverted completely to sodium nitrate sold as co-product (D-009).
  Rejected: drying the purge to a mixed nitrite/nitrate salt (SRC-2's graining pan, about
  55/40) - a lower-value product without a clear market today; discharging it - a nitrogen load
  to water.
- **Boundary**: gate-to-gate from liquid ammonia, air, soda ash, 60 wt-% nitric acid,
  electricity, LP steam and cooling water to dried NaNO2 and NaNO3 at the dryer outlets, tail
  gas to stack, dryer exhaust and surplus condensate. Inside: ammonia vaporiser (E-101), air
  blower (K-101), burner with integral WHB (R-101), soda dissolver (T-201), oxidation volume and
  absorption towers (C-201, lumped), double-effect evaporator (E-301), NaNO2 crystalliser and
  centrifuge (CR-301, S-301), dryer (DR-301), inversion reactor (R-401), NaNO3 crystalliser and
  centrifuge (CR-401, S-401), dryer (DR-401). Outside: storage, screening/anti-caking/bagging,
  ammonia storage, BFW treatment, utility generation, tail-gas abatement (open, D-006).
- **What crosses the boundary**: NH3, AIR, SODA, HNO3 (raw materials), POWER, LPS (utilities
  in), NANO2 (product), NANO3 (by-product), TAIL, DRYVENT (emissions), COND (waste water),
  CW (utility out).
- **Normalisation**: per kg of dried NaNO2 product (S18).
- **Link to other library processes** (boundary feeds, not integrated): ammonia from
  ammonia-1, dense soda ash (soda-ash-1 makes light ash; densification lies outside both
  boundaries), 60 wt-% nitric acid from nitric-acid-1 (its product state). The WHB steam stays inside (D-010). The utility processes utility-steam-ng-boiler,
  utility-cooling-tower and utility-wwtp are the natural backgrounds of LPS, CW and COND.

## 2. Source register

Read status: "read" = the cited locator was read (full text via the web page) in this run;
"summary" = facts taken from a web search summary of the page, locator not checked in full;
"metadata" = only the identity was checked. Facts are in our own words; nothing copied.

| id | source | locator | status | terms | used for |
|---|---|---|---|---|---|
| SRC-1 | Laue et al., "Nitrates and Nitrites", Ullmann's Encyclopedia, doi:10.1002/14356007.a17_265 | none | metadata (issue #168 lead) | licensed | route identity only; no number taken |
| SRC-2 | US 2 032 699 A (Hayes and Britton, Solvay Process Co., 1936), https://patents.google.com/patent/US2032699 | Description (background: NO excess favours nitrite; equal NO and NO2 is the theoretical ratio) and the example: about 9 vol-% NOx gas from ammonia oxidation; soda solution about 215 g/l in three towers countercurrently; liquor about 40:1 nitrite:nitrate; liquor to storage 25 % NaNO2, 5 % NaNO3; evaporated to about 1000 g/l at about 125 degC; vacuum crystalliser about 65 to 55 degC; mother liquor about 33 % NaNO2, 17 % NaNO3, 1.1 % Na2CO3, split 45/45/10; residue grained to about 55/40 nitrite/nitrate | read (Google Patents text) | patent: facts only | D-003, D-006, D-008 |
| SRC-3 | US 12 565 427 B2, "Apparatus and process for conversion of ammonia into oxides of nitrogen", https://patents.google.com/patent/US12565427B2/en | Detailed Description and claims: air 8 600-9 460 Nm3/h with NH3 988-1 090 Nm3/h (about 10.3 mol-% NH3); gauze 850-950 degC, 1-4 bar; Pt/Rh 95/5 gauzes; WHB cooling to 200-250 degC raising about 1.94 t/h steam; absorption in NaOH towers; liquor 38-40 % w/w; calculated 92 % conversion for six gauzes | read (Google Patents text; no paragraph numbers on the page) | patent: facts only | D-005 |
| SRC-4 | US 2 013 984 A, "Process for the oxidation of nitrites to nitrates", https://patents.google.com/patent/US2013984A/en | Description: nitrite of absorption liquors converted to nitrate with nitric acid, the nitrogen oxides set free returned to the absorption | summary | patent: facts only | D-009 |
| SRC-5 | IPCC 2006 Guidelines, Vol. 3 Ch. 3, Table 3.3, https://www.ipcc-nggip.iges.or.jp/public/2006gl/vol3.html | N2O default for atmospheric-pressure (low-pressure) nitric acid plants: 5 kg N2O per t HNO3 (100 %) | summary: the value and its +/-10 % confirmed as quoted from IPCC 2006 (p. 3.23) in US EPA (2013) Global Mitigation of Non-CO2 GHGs, ch. IV industrial, Table 1-1 (https://www.epa.gov/sites/default/files/2016-06/documents/mac_report_2013-iv_industrial.pdf) and CDM Meth Panel MP49 annex 12 (https://cdm.unfccc.int/Panels/meth/meeting/11/049/mp49_an12.pdf); the 2019 Refinement keeps 5 kg for single low-pressure plants | IPCC: facts with citation | D-005 N2O analogy |
| SRC-6 | Wikipedia, "Sodium nitrite", https://en.wikipedia.org/wiki/Sodium_nitrite | section Production: NOx absorbed in NaOH or Na2CO3 solution, nitrate as by-product; infobox: solubility in water about 160 at 100 degC (units given per 100 ml) | not opened in this run: both facts from a web search summary; the route facts are read in SRC-2/3, the solubility is **unverified** | CC BY-SA: facts only | route identity; D-008 solubility plausibility (not a model input) |
| SRC-7 | `chemicals` 1.5.2 and `thermo` 0.6.1 (Caleb Bell, MIT licence; the versions core pins), queried through `cheme chemistry thermo`: ideal-gas formation enthalpies from chemicals' Active Thermochemical Tables data (`ATCT_G`), standard entropies from its packaged CRC Handbook table (`heat_capacity.CRC_standard_data`), ideal-gas cp from its `heat_capacity.Cp_data_Poling` polynomials (Poling, Prausnitz and O'Connell, The Properties of Gases and Liquids, 5th ed.) for NH3, O2, N2, Ar, H2O, NO, N2O and CO2, and for NO2 a polynomial fitted to thermo's `TRCIG` correlation over 298.15-1000 K; the CRC Handbook and Poling are licensed books, not read here | printed per component in process/materials.yaml | package queried; the underlying works not read | open-source packages queried; single values, facts only; not open data (library ADR 0037) | burner duty, gas enthalpies |
| SRC-8 | Wagman, D. D. et al. (1982) NBS tables of chemical thermodynamic properties, J. Phys. Chem. Ref. Data 11 Suppl. 2 | dHf (298.15 K) of NaNO2(aq) -344.8, NaNO3(aq) -447.48, Na2CO3(aq) -1157.38, Na2CO3(cr) -1130.68, HNO3(aq) -207.36 kJ/mol; dHsol NaNO2 about +13.9 kJ/mol | values as recalled by the agent, **not re-read in this run: to be verified against the tables**; only NaNO2(cr) about -359 kJ/mol was cross-checked (secondary database webqc.org) | US government data | D-010 absorption and crystallisation heats |
| SRC-9 | nitric-acid-1 (this library), process/design-basis.yaml | air composition, ammonia and acid delivery states | read | CC BY 4.0 (own) | D-004 |
| SRC-10 | IAPWS-IF97 | psat 313.15 K 7.385 kPa; saturation 450 kPa(a) 421.06 K (147.9 degC) | standard values; the 450 kPa(a) saturation checked with CoolProp 8.0.0 (`IF97::Water`) in core's environment on 2026-11-19 | open standard | D-006, D-010 |
| SRC-11 | CRC Handbook of Chemistry and Physics (edition not identified), solubility of NaNO2 in water | about 85 g per 100 g water at 25 degC | summary: quoted in a web search summary, the handbook not opened; **unverified** | licensed: facts only | D-008 solubility plausibility (not a model input) |
| SRC-12 | a J. Chem. Eng. Data review of 2021 on NaNO2 solutions (authors, DOI and locator not found) | a saturated NaNO2 solution boils at about 128 degC | summary: attributed in a web search summary; source not identified; **unverified** | not known: facts only | D-008 solubility plausibility (not a model input) |
| SRC-13 | European Commission, Reference Document on BAT for Large Volume Inorganic Chemicals - Ammonia, Acids and Fertilisers (LVIC-AAF), final text of December 2006, https://aida.ineris.fr/sites/aida/files/documents-bref/lvic_bref_1206.pdf | section 3.4.11, printed p. 137: at start-up NOx is raised for the first 10 to 45 min; the extra NOx of start-ups and shutdowns is below 1 % of a year's NOx | read (2026-12-31) | facts only | D-014 non-routine N2O (analogy) |
| SRC-14 | Umweltbundesamt (Austria), State-of-the-art for the Production of Nitric Acid, Monographien M-150 (2001), https://www.umweltbundesamt.at/fileadmin/site/publikationen/m150.pdf | section 2.1.4, p. 26, and Table 1, p. 27: catalyst loss 0.04 to 0.06 g/t HNO3 and a working period of 8 to 12 months for ammonia oxidation at 1 bar | read (2026-12-31) | facts only | D-014 Pt/Rh loss, number of start-ups |

Searched without an open result (open inputs, section 7): an open nitrite-plant material
balance or consumption figures per tonne (Indian environmental-clearance documents found were
for whole complexes, e.g. RCF Trombay; commercial project reports are paid), a NaNO2/NaNO3
solubility table with its source, product prices, a BREF chapter on sodium nitrite.

## 3. Reaction and model evidence

| step | reactions (process/reactions.yaml) | model basis | evidence | limits |
|---|---|---|---|---|
| R101 burner | NH3_OX, NH3_N2O, NH3_N2 | conversion (specified selectivities 0.97 / 0.014 / 0.016, complete NH3 conversion); outlet and duty calculated by cheme | SRC-3 (conditions, calculated 92 % at six gauzes), SRC-5 (N2O by analogy) | selectivity ASSUMED; no gauze kinetics; Pt/Rh loss from a published loss per t HNO3 (D-014) |
| C201 absorbers | NO_OX, NITRITE_ABS, NITRATE_ABS | specified outlet streams (stream values), element balance checked by cheme | SRC-2 (ratio 40:1, liquor), SRC-3 (liquor 38-40 %) | no rate-based NOx absorption model (NO oxidation kinetics, N2O3/N2O4 equilibria, mass transfer) - an executable reactive-absorption model is not in core; nitrate ratio ASSUMED 20:1 |
| E301, CR301, D301 | none | specified splits (stream values) | SRC-2 (concentrate, crystalliser temperatures, mother liquor) | no solubility model for the ternary salt system |
| R401 inversion | INVERSION, CARB_NEU | conversion 1 (specified), stream values | SRC-4 | acid excess, NO stripping air and NO oxidation not modelled |

The burner reactions are far from equilibrium in the reverse direction (`cheme process
reactors`: ln K about 250-340 at 473 K), so specifying them by conversion is consistent.

**NO/NO2 ratio control (stated)**: the nitrite reaction consumes NO and NO2 1:1 (as N2O3);
every NO2 beyond that forms nitrate. The plant therefore holds the oxidation degree
NO2/(NO+NO2) of the gas entering the absorbers at the balance value, about 0.53 for 20:1, and
controls it so that it does not exceed the value the nitrate specification allows (SRC-2: an
NO excess favours nitrite; review 2026-10-28-pfd-lci-review#11). The handles are the residence time and temperature of the
gas between the WHB and the first tower (the oxidation volume, cooled), the secondary air
admitted there, and the NO returned from inversion. In the balance the absorbers need 21.9
kmol/h NO2 from 40.9 kmol/h NOx, i.e. an overall oxidation degree of 0.537 consistent with a
20:1 nitrite:nitrate mass ratio. Oxygen is not limiting (3.8 vol-% dry left in the tail gas).
Measurement for the control (NOx and NO2 analysers before the absorbers, liquor nitrite/nitrate
analysis) is a P&ID-stage item.

## 4. Basis table (sourced / assumed / missing)

| item | value | status |
|---|---|---|
| capacity | 2 500 kg/h dried NaNO2, 8000 h/a = 20 kt/a | ASSUMED (D-002) |
| product grade | 99.0 wt-% NaNO2 (calc. 99.02), 0.83 % NaNO3, 0.1 % moisture | ASSUMED (D-002), follows from D-008 |
| NH3 in burner feed | 10.3 mol-% | sourced SRC-3 |
| gauze conditions | 850-950 degC, about 1.3 bar(a) inlet | sourced SRC-3 (range 1-4 bar) |
| NO selectivity | 0.97 | ASSUMED (D-005) |
| N2O formation | 1.4 % of NH3 | ASSUMED by analogy to SRC-5 |
| WHB outlet | 200 degC | sourced SRC-3 (200-250 degC) |
| soda solution | 20 wt-% Na2CO3 | ASSUMED near SRC-2 (215 g/l) |
| NaNO2:NaNO3 formed | 20:1 by mass | ASSUMED (SRC-2 reports 40:1) |
| NOx absorption | 99.5 % of N | ASSUMED (D-006) |
| concentrate | about 125 degC, 57 wt-% NaNO2 | SRC-2 temperature; composition calculated |
| crystalliser | 55 degC; mother liquor 33/17/1.1 wt-% NaNO2/NaNO3/Na2CO3 | sourced SRC-2 (example) |
| cake liquid | 0.05 kg/kg crystals | ASSUMED (D-008) |
| mother liquor recycle | 1.5 kg/kg crystals (no effect on the external mass balance; its water is about 20 % of the E-301 evaporation, so it sets part of the steam and CW) | ASSUMED (D-008) |
| inversion | complete, stoichiometric 60 wt-% HNO3 | ASSUMED (D-009), route SRC-4 |
| evaporator | backward-feed double effect, BPE 20 / 8 K, economy 1.69 kg/kg (calculated from the effect balances) | ASSUMED (D-010) |
| dryer efficiency | 0.5 | ASSUMED (D-010) |
| electric loads other than the blower | 105 kW in total | ASSUMED (D-011) |
| tail-gas abatement | none | open (D-006) |
| Pt/Rh loss | 0.05 g/t HNO3 equivalent, 0.98 kg/a | sourced SRC-14 (nitric acid burners at 1 bar), carried over (D-014) |
| product prices | none | missing (allocation, D-013) |

## 5. Method and dependency table

| need | method used | core support (0.8.0) | gate |
|---|---|---|---|
| element/mass balance | cheme validate, process streams | supported | closed |
| burner outlet and duty | conversion reactor, ideal-gas data | supported | calculated; agrees with the script (2 005.2 kW) |
| NOx absorption with chemistry | specified outlets | no reactive-absorption model | specified (balanced target) |
| electrolyte enthalpies (liquors) | NBS formation enthalpies, constant cp 2.8 kJ/kg K | unsupported (NaCl only) | duties C201, E301, CR301 are estimates; energy closure not evaluable in core |
| NaNO2 crystallisation | specified splits | `crystallizer:` predictive only for one salt; multi-solute -> imposed yield | not used: would add no predictive content |
| property filling | none | `props --coverage`: no package | gated |
| simulation | none | DWSIM refuses electrolytes with water | gated |

## D-001 Route and boundary (2026-10-28)
Decision: ammonia oxidation, soda absorption, evaporative/cooling crystallisation, inversion of
the purge to sodium nitrate; gate-to-gate boundary as in section 1.
Reason: the issue's case notes name this route; SRC-2 and SRC-3 document it in open text.
Rejected: NOx from a nitric acid plant's tail gas or by-product gases as the source (plant
specific); reduction of sodium nitrate with lead or carbon (historic).
Assumptions: storage, bagging and utility generation outside.

## D-002 Capacity and product (2026-10-28)
Decision: 2 500 kg/h dried sodium nitrite, 8000 h/a (20 kt/a); 99.0 wt-% NaNO2 with 0.1 wt-%
moisture.
Reason: a single absorption train of the size of SRC-3's burner (about 1 t/h liquor NaNO2 per
546 kg/h NH3 there; this case uses 680 kg/h NH3); the grade is the usual technical grade,
ASSUMED - no standard cited.
Rejected: a solution product (SRC-3 sells 38-40 % liquor in places) - the issue asks for the
crystallisation and separation.

## D-003 Soda ash as absorbent (2026-10-28)
Decision: 20 wt-% Na2CO3 solution made from dense soda ash and evaporator condensate.
Reason: the case notes allow soda ash or caustic; soda ash is the classic absorbent (SRC-2),
cheaper per mol Na and made in this library as light ash (soda-ash-1; dense ash is light ash
densified, a step outside both boundaries and not modelled). The grade does not change the
balance: the ash is dissolved, and dense ash is chosen only for less dust at the feeder. Its CO2 (0.36 kg/kg NaNO2) leaves
with the tail gas and is reported (D-013). Dissolving it in the evaporator condensate closes
the water loop (only 0.31 kg/kg condensate surplus).
Rejected: caustic soda (SRC-3) - no CO2 release, higher liquor strength (38-40 %) and less
evaporation, but the NaOH comes from chlor-alkali electrolysis with its electricity; a
scenario for the next stage.

## D-004 Feeds (2026-10-28)
Decision: liquid ammonia pure at 288.15 K, 1600 kPa(a); humid air N2 77.34, O2 20.74, Ar 0.92,
H2O 1.00 mol-% at 288.15 K; soda ash pure Na2CO3; nitric acid 60 wt-% at 313.15 K (as
nitric-acid-1, SRC-9).
Reason: consistent with the library processes that make them.
Assumptions: impurities (water/oil in NH3, NaCl in soda ash) not modelled; NaCl would
accumulate in the mother liquor and leave with the purge into the NaNO3.

## D-005 Burner and waste heat boiler (2026-10-28)
Decision: 10.3 mol-% NH3 in air (SRC-3), Pt/Rh gauze at about 1.3 bar(a); complete NH3
conversion with selectivities NO 0.97, N2O 0.014, N2 0.016 (ASSUMED); gas leaves the integral
WHB at 200 degC (SRC-3: 200-250 degC); 3 % of the heat released lost (ASSUMED).
Reason: near-atmospheric burners reach higher NO yields than pressure burners; 0.97 is an
assumption inside the usual 0.93-0.98 band (not sourced in this run; SRC-3 calculates 92 % for
its configuration, so 0.97 is optimistic - a sensitivity). The N2O share is the IPCC
atmospheric-pressure default for nitric acid plants (SRC-5, 5 kg N2O per t HNO3) carried over
per mol of product nitrogen: an analogy, the same gauze chemistry at the same pressure.
Conflicting evidence (review 2026-10-28-pfd-lci-review#3): SRC-3's worked example states an
N2O outlet of 19-20 kg/h from 546.4 kg/h NH3, about 0.036 kg/kg or 2.8 % of the NH3
nitrogen, twice the 1.4 % used here. The same example is not mass-consistent (its NO + NO2
outlet holds more nitrogen than its NH3 feed), so it is not adopted, but the N2O share is an
analogy uncertain by about a factor of 2 (sensitivity in D-013).
Comparison with SRC-3 (review #7): D-002 uses SRC-3's worked example (546.4 kg/h NH3) for
sizing and burner conditions only; the register row also quotes the claim
ranges (988-1 090 Nm3/h NH3). The example's 1.9 kg NaNO2 per kg NH3 (2 700-2 750 kg/h of
38-40 % liquor) is far below the 3.68 kg/kg of this balance, which follows from the assumed
97 % NO selectivity and 99.5 % absorption; the patent's figures imply a lower nitrogen yield
or other products and are not used for the yield. The WHB here raises about 3.0 t/h against
about 2.4 t/h scaled from SRC-3's 1.93-1.95 t/h, although SRC-3 preheats its burner feed to
140-170 degC and this design does not: the assumed 97 % NO selectivity (SRC-3 calculates
92 %) releases more heat, and SRC-3 does not state its losses. Not resolved at this stage.
Result: R101 duty 2 005.2 kW by `cheme process reactors` (equal to scripts/balance.py, air
at the blower outlet 317.7 K); 1 927.6 kW steam (about 3.0 t/h at 1000 kPa(a)) after the
loss.

## D-006 Absorption model (2026-10-28)
Decision: C201 lumps the oxidation volume and the absorption towers; specified outlets: 99.5 %
of the NOx nitrogen absorbed (ASSUMED), NaNO2:NaNO3 = 20:1 by mass in the liquor (ASSUMED,
half of SRC-2's 40:1 as a conservative value), unabsorbed NOx counted as NO, tail gas
water-saturated at 40 degC and 105 kPa(a), liquor at 40 degC.
Result: liquor 22.1 wt-% NaNO2 (SRC-2: 25 %); tail gas 670 ppmv NOx and 916 ppmv N2O (dry),
3.8 vol-% O2 dry.
Open: 670 ppmv NOx is above what a modern permit allows; a tail-gas treatment (extended
absorption, SCR with ammonia or an oxidising scrubber) must be chosen at the next stage, and
an N2O abatement catalyst in the burner would cut the dominant climate emission (D-013).

## D-007 Balance model and components (2026-10-28)
Decision: an independent mass and energy balance (scripts/balance.py, run with `cheme run
scripts/balance.py [--yaml]`) gives every stream except S5 (calculated by cheme) as
`assumed`; salts carried as neutral components without phase distinction.
Reason: no core method covers these electrolytes (section 5); a component without phase keeps
the component balances of the crystalliser and dryers exact.
Checks: overall mass in = out 13 118.55 kg/h; element balances N, H, O, Ar, Na, C closed in
the script and in every cheme step (absorber and inversion by elements over their reactions).

## D-008 Evaporation, crystallisation and drying (2026-10-28)
Decision: double-effect evaporator to about 125 degC concentrate (SRC-2), vacuum cooling
crystalliser at 55 degC with the mother liquor of SRC-2's example (33 % NaNO2, 17 % NaNO3,
1.1 % Na2CO3), centrifuge cake holding 0.05 kg mother liquor per kg crystals (ASSUMED), 1.5 kg
mother liquor per kg crystals returned to the evaporator (ASSUMED, internal), the purge sized
to remove the nitrate formed; the dryer leaves 0.1 wt-% moisture.
Result: crystals 2 435 kg/h, purge 671 kg/h, evaporation 8 996 kg/h; condensate 8 657 kg/h to
the dissolver, 338 kg/h surplus.
Plausibility (not a model): the concentrate holds 179 g NaNO2 per 100 g water at 125 degC.
Pure NaNO2 solubility is about 85 g/100 g water at 25 degC (SRC-11, CRC value as quoted in a
web search summary) and about 160 at 100 degC (SRC-6, Wikipedia "Sodium nitrite", infobox,
units given per 100 ml); a saturated solution boils at about 128 degC (SRC-12, attributed in a
web search summary to a J. Chem. Eng. Data review of 2021; no authors, DOI or locator found,
**unverified**). All
three values come from summaries and are unverified (review 2026-10-28-pfd-lci-review#10);
the near-saturation claim below rests on them and on SRC-2. The concentrate is therefore close to saturation at 125 degC, as in SRC-2's
evaporator (about 1000 g/l); the mother liquor (67 g NaNO2 per 100 g water with 17 % NaNO3 at
55 degC) is below the pure-salt solubility, as expected with the common sodium ion. A ternary
solubility diagram is an open input.
Rejected: core's `crystallizer:` with basis solubility - single solute only.

## D-009 Inversion and sodium nitrate (2026-10-28)
Decision: the purge's nitrite and carbonate converted completely with stoichiometric 60 wt-%
nitric acid in R-401; the NO released (64 kg/h) and CO2 return to C201 (SRC-4); the nitrate
liquor evaporated in a single-effect crystalliser, centrifuged (0.05 kg liquor of 51 wt-%
NaNO3 per kg crystals, ASSUMED) and dried to 0.1 wt-% moisture; its mother liquor is recycled
inside CR-401 without a purge (ASSUMED).
Result: 239.5 kg/h acid, 399.4 kg/h NaNO3 (0.160 kg per kg NaNO2).
Assumptions: in practice air strips the NO and part of it oxidises before the absorbers; the
small acid excess and the impurity purge of CR-401 are not modelled.

## D-010 Utilities and duties (2026-10-28)
Decision: WHB steam (about 1000 kPa(a)) feeds the first effect of E-301 (not exported); site
LP steam 450 kPa(a) for the balance of E-301, the ammonia vaporiser, the NaNO3 crystalliser and
the dryers; cooling water 25/35 degC.
E-301 is a backward-feed double effect (review 2026-10-28-pfd-lci-review#1, #2): the feed
(S11, 318 K) is preheated by the combined condensate (cooled to 333 K, S13) and enters effect 2
under vacuum, boiling at 368 K (effect-2 vapour saturated at 360 K, about 63 kPa(a)); effect 2
is heated by the effect-1 vapour (saturated at 378 K). Effect 1 concentrates to S12 (398 K,
120 kPa(a), BPE 20 K) and is heated by the WHB steam (453 K) and the LP steam (421.06 K),
22.9 K above the boiling liquor: LP steam can reach it. A forward feed ending at 120 kPa(a)
would need steam above about 428 K in effect 1, which 450 kPa(a) steam cannot supply.
Estimates (all ASSUMED): E-301 duty from the effect balances (feed cp 3.3, effect-2 liquor
cp 3.0 kJ/kg K, BPE 20 K in effect 1 and 8 K in effect 2, 10 K across the effect-2 calandria,
vapour latent heats from IAPWS-IF97, heat of concentration neglected), economy 1.69 kg water
per kg steam at 2 257 kJ/kg; the mother-liquor recycle (S16) brings about 20 % of the
evaporated water (review #4); effect-2 vapour condensed on CW; crystalliser cooling from 125 to 55 degC with cp 2.8 kJ/kg K plus the heat of
crystallisation of NaNO2 (13.9 kJ/mol, SRC-8); absorber heat = gas cooling 200 to 25 degC +
condensation (44.0 kJ/mol) + NO oxidation (57.1 kJ/mol NO2) + absorption (-50.8 and -96.4
kJ/mol from SRC-8 formation enthalpies, dilute standard state); dryers 2 500 kJ/kg water at
efficiency 0.5; ammonia latent heat about 1 180 kJ/kg; soda dissolver T-201 adiabatic
(condensate 60 degC, soda 25 degC, Na2CO3 heat of solution -26.7 kJ/mol from SRC-8, solution
cp 3.6 kJ/kg K), S8 at 71.5 degC, cooled to 40 degC in C201 (review #6).
Result: E-301 heat 3 330 kW (1 928 kW WHB, 1 402 kW LP steam), CW of its condenser 2 692 kW;
LP steam 1 994 kW (0.798 kWh/kg NaNO2 before allocation), internal WHB steam 1 928 kW, CW
5 564 kW (2.23 kWh/kg before allocation).
Gated: energy closure of the liquor steps by cheme needs electrolyte enthalpies.

## D-011 Machines and electricity (2026-10-28)
Decision: air blower 101.3 to 131.3 kPa(a) from 15 degC at isentropic efficiency 0.75 (83.1 kW,
outlet 317.7 K, no aftercooler: S4 enters the burner hot, review #5); other loads
ASSUMED: absorber circulation 30, evaporator 15, crystalliser/centrifuge 25, NaNO2 dryer 15,
inversion 5, NaNO3 crystalliser 10 and dryer 5 kW. Total 188.1 kW (0.075 kWh/kg before
allocation).

## D-012 Equipment list at concept stage (2026-10-28)
Decision: one item per PFD step (two for the crystalliser-centrifuge pairs), design pressures
and temperatures as placeholders for the materials question; austenitic stainless steel for
the nitrous-gas and liquor service. No sizing, no datasheets (out of scope).

## D-013 Preliminary LCI: gate-to-gate, mass allocation, backgrounds open (2026-10-28)
Decision: lca/lca.yaml per kg dried NaNO2; every feed and utility declared `missing:` with the
background it should connect to (ammonia-1, soda-ash-1, nitric-acid-1, LP steam from a gas
boiler, cooling tower, wastewater treatment); air `free`; tail-gas CO2, N2O and NO as
elementary emissions to air (CO2 from the soda's mineral carbon reported as fossil), N2, O2,
Ar, H2O free; NH3 and NO2 (0 kg in this balance) elementary emissions to air, not free, so a
later slip is characterised (review #8). Sodium nitrate shares the burdens by mass (86.2 %
NaNO2), entered as `method: shares` with the mass shares 0.86226 / 0.13774 because cheme
leaves the default `mass` out of lca/dataset.yaml and the Atlas build then warns about a
missing dataset default (PR #227 CI); economic allocation is
the better choice once prices are sourced. Exclusions: NH3 and NOx of start-ups and upsets,
fugitive leaks, dryer dust, dissolver breathing. (Until 2026-12-31 the Pt/Rh loss and the
non-routine N2O were excluded too; D-014 counts them.)
Result (cheme assess lca, after allocation, per kg NaNO2): NH3 0.2346 kg, soda ash 0.7465 kg,
nitric acid 60 % 0.0826 kg, electricity 0.0649 kWh, LP steam 0.688 kWh, CW 1.919 kWh,
condensate 0.267 kg, CO2 0.310 kg, N2O 4.29 g (4.24 g routine, D-014), NO 2.12 g (unallocated values are these / 0.862).
LP steam is counted as heat delivered (kWh); lca/mappings.yaml maps feed:LPS to the shared
`steam-heat` entry for the Atlas build.
Partial screening carbon footprint of the direct emissions only: 1.48 kg CO2-eq/kg, 79 % from
N2O; every background is a gap, so this is not a footprint of the product.
N2O sensitivity (review #3): the N2O share is an analogy (D-005) uncertain by about a factor
of 2. At SRC-3's 2.8 % of the NH3 nitrogen instead of 1.4 %, N2O would be 8.49 g/kg and the
direct result about 2.63 kg CO2-eq/kg (0.310 + 0.00849 x 273), with the tail-gas N2 lower
by the same nitrogen. Not modelled as a scenario: it only scales one exchange.
Soda-ash carbon (review #12): the carbonate CO2 released here is counted as emitted in this
foreground. When feed:SODA is linked to soda-ash-1 or a market dataset, check that the
background treats the carbonate carbon as bound in the product and does not count it as
emitted as well. Otherwise it is counted twice. Inventory
mass and element balances closed (cheme); checked by hand against the flowsheet: inputs 4.5246
kg = outputs 1 + 3.2351 + 0.0228 + 0.2667 kg (allocated), i.e. 13 118.55 kg/h at the plant.

## D-014 Pt/Rh gauze loss and non-routine N2O in the LCI (2026-12-31)
Decision (library issue #310): two flows that D-013 excluded are now counted, because
docs/system-model.md never cuts precious-metal catalysts (section 5) or N2O (section 4).

Pt/Rh gauze loss: a consumable of 0.98 kg/a. SRC-14 gives 0.04 to 0.06 g of catalyst lost per t
HNO3 for ammonia oxidation at 1 bar; the middle, 0.05 g/t, is used because this burner runs at
about 1.3 bar(a) (D-005). The loss belongs to the ammonia burnt, not to the acid, so the base is
the HNO3 equivalent of the NO formed: 680.19 / 17.031 x 0.97 x 63.013 = 2 441 kg/h, 19 529 t/a.
At 0.04 to 0.06 g/t the loss is 0.78 to 1.17 kg/a. It is a gross loss: metal caught in filters or
catchment gauzes is not credited. The alloy is Pt/Rh 95/5 (SRC-3). The shared Atlas proxy
`pt-rh-gauze` is 90/10, so the build counts twice the designed rhodium (conservative); a 95/5
entry in lci/mappings.yaml would remove that.

Non-routine N2O: counted as 1 % of the routine N2O, 0.98 t/a. No published N2O figure for
start-ups or trips was found, so this is ASSUMED by analogy to SRC-13, which puts the extra NOx of
start-ups and shutdowns of nitric acid plants below 1 % of the yearly NOx. Upper bound: a cold
gauze can turn at most all NH3 into N2O, 680.19 / 34.062 x 44.013 = 879 kg/h. With six start-ups a
year (ASSUMED: one or two gauze changes, from the 8 to 12 months of SRC-14, and about four trips)
of 45 min each at full ammonia flow (the longest start-up of SRC-13), this is
6 x 0.75 x 879 = 3 955 kg/a, 4.0 % of the routine 98 434 kg/a, or 0.05 kg CO2-eq/kg NaNO2.
Searched for N2O at start-up without a figure: SRC-13 section 3.4.11, SRC-14 section 3.3.2, the
EFMA booklet no. 2 on nitric acid (2000, section 4.1.1.1), and a web search for CDM methodologies
and patents.
Rejected: keeping the exclusion with a bound (N2O is never cut); using the bound as the amount (it
is a ceiling, not an estimate).
Result: direct emissions 1.468 -> 1.480 kg CO2-eq/kg NaNO2 (+0.8 %), all from the non-routine
N2O. The gauze loss is a gap in this study, which links no background.

## 6. Core findings and gated steps
- Electrolyte thermodynamics: the duties of C201, E301, CR301, CR401 and the dryers
  are estimates; `cheme process props` and `simulate` refuse these streams; energy closure of
  those steps is not evaluable by cheme. Only the gas-phase burner duty is calculated.
- Crystallisation: supported for a single salt; this ternary system stays at
  specified splits.
- `cheme maturity`: calculation maturity none - feed flows are design choices (not given with
  a source), absorber and crystalliser are specified stream values; this is the honest level
  of this stage.
- `cheme.lca-elementary-uncharacterised` for NO in climate change is correct (NOx has no GWP100
  in the method); the crosswalk has no NO (CAS 10102-43-9) flow identity yet.

## 7. Open inputs
- NO selectivity and N2O formation of a nitrite-plant burner (measured or licensor data).
- Nitrate ratio of the absorbers and the achievable NOx absorption; tail-gas abatement choice.
- NaNO2-NaNO3-Na2CO3-H2O solubility data (open source) to replace the example mother liquor.
- Verify the NBS formation enthalpies of SRC-8 against the published tables.
- Prices of NaNO2 and NaNO3 for economic allocation.
- Pt/Rh gauze loss measured on a nitrite burner, and the share recovered in filters or catchment
  gauzes (D-014 uses a nitric acid figure, gross); dryer dust emission; NH3 and NOx at start-ups
  and trips; a measured N2O figure for them (D-014 uses an analogy).
- Ullmann chapter (SRC-1) not read: production section, consumption figures.

## 8. Chemicals registry items missing (for the consolidated library PR)
`nitric-oxide` (emission, CAS 10102-43-9) is not in chemicals/chemicals.yaml; the main
products, feeds and the N2O emission have their entries since issue #251 (process.yaml
`chemistry`). The elementary-flow crosswalk lacks NO (10102-43-9) to air (section 6).
