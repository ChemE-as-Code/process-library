# Tail-gas NOx and N2O abatement: design brief

Brief for [#1554](https://github.com/ChemE-as-Code/process-library/issues/1554), written 2026-12-27.
It selects a route, a boundary and a design basis and checks them by hand. It holds no flowsheet,
simulation or dataset, and a person has not accepted it yet. Values marked ASSUMED are estimates.
Concentrations are by volume (mol) in the gas as it is, with 0.4 % water; on a dry basis they would
be 0.4 % higher (relative). Nm3 is at 0 °C and 101.325 kPa.

**Result.** The selected route is one vessel with two iron-zeolite beds and ammonia injected between
them, at 430 °C between the last tail-gas heater and the expander. For the tail gas of
[nitric-acid-1](../nitric-acid-1/) (1000 t/d HNO3) the brief sets:

- N2O from 7.0 to 0.35 kg per t HNO3, which avoids 1815 kg CO2e per t HNO3;
- NOx from 500 to at most 50 ppmv, with 1.23 kg of ammonia per t HNO3;
- ammonia slip below 5 ppmv, which leaves the expander outlet about 79 K above the temperature where
  ammonium nitrate would deposit.

The removal rates are set values backed by plant reports, not predictions. Catalyst life and an open
rate equation are the main gaps.

## 1. Overlap and what each neighbour books today

`coverage.yaml` has no entry for tail-gas or off-gas treatment of nitrogen oxides. Its `nitric-acid`
entry lists N2O abatement as a variant of the acid plant, not as an operation of its own.

| entry | NOx and N2O today | consequence here |
|---|---|---|
| [nitric-acid-1](../nitric-acid-1/DESIGN.md) (#119) | One lumped reactor R-102 at 703 K. N2O falls from 7.0 to 2.5 kg/t, the ratio of two IPCC inventory defaults, "not a catalyst performance" (its D-009). 90 % of 500 ppmv NOx removed with ammonia, no slip, ASSUMED. Catalyst type, volume and life open (its O-4). | Host of this brief. The brief supplies the evidence that O-4 asks for; the plant itself is not changed. |
| [adipic-acid-1](../adipic-acid-1/DESIGN.md) (#600) | Own catalytic N2O decomposition: 92.5 % destruction at 89 % availability (IPCC defaults), 39 mol% N2O in the feed, 40.5 kg N2O/t left (its D-008). No DeNOx stage. | Outside. Decomposing 39 mol% N2O adiabatically would heat the gas by about 900 K (82.6 kJ/mol, 35 J/(mol K) ASSUMED), so it needs dilution or cooling, a different reactor. |
| [caprolactam-1](../caprolactam-1/DESIGN.md) (#464) | No N2O of its own; NOx named but not counted. The N2O arises in the ammonia oxidation of [hydroxylamine-1](../hydroxylamine-1/DESIGN.md), which books 25.9 g N2O and 33.7 g NO per kg NH2OH with no destruction credited (its D-009). | Possible later user, through hydroxylamine-1. That purge is rich in hydrogen, so non-selective reduction may suit it better. |
| [sodium-nitrite-1](../sodium-nitrite-1/DESIGN.md), [oxalic-acid-1](../oxalic-acid-1/DESIGN.md) | No tail-gas abatement; both name it as open. | Possible later users with other gas conditions. |
| [power-generation-1](../power-generation-1/DESIGN.md), [waste-incineration-1](../waste-incineration-1/DESIGN.md) | SCR and SNCR inside their own boundaries. | Outside: atmospheric flue gas with other catalysts and limits. |

**Not checked:** #174, #306 and the nitrous oxide candidate from the same article. This run had no
access to GitHub issues, so their scope must be compared before a child issue is created.

## 2. Sources

Facts are restated in our own words. All were read on 2026-12-27 unless noted.

| id | source | locator and read status | used for | reuse |
|---|---|---|---|---|
| S1 | European Commission JRC, LVIC-AAF BREF, edition dated December 2006, [INERIS copy](https://aida.ineris.fr/sites/aida/files/documents-bref/lvic_bref_1206.pdf) | Chapter 3, printed pp. 99 to 143: sections 3.2.5, 3.3, 3.4.4, 3.4.6 to 3.4.11, 3.5, 3.6.1 read. The August 2007 publication could not be downloaded and was not compared | tail-gas ranges, techniques, plant results, emission levels, safety limits | EU publication, reuse with acknowledgement; facts only |
| S2 | US EPA (2010), [Available and Emerging Technologies ... Nitric Acid Production Industry](https://19january2021snapshot.epa.gov/sites/static/files/2015-12/documents/nitricacid.pdf) | printed pp. 8 to 17, Tables 1, 3, 6, 7 read | IPCC factors as restated there, measured removal, catalyst temperature ranges, NSCR side emissions | US government work; facts only |
| S3 | IPCC (2006) Guidelines, [Vol. 3 ch. 3](https://www.ipcc-nggip.iges.or.jp/public/2006gl/pdf/3_Volume3/V3_3_Ch3_Chemical_Industry.pdf), Table 3.3 | **not re-read** (the site refuses automated download); values as recorded in nitric-acid-1 and restated in S2 Table 1 | N2O formed, 7 kg/t ±20 % (medium pressure); 2.5 kg/t with tail-gas destruction | facts only |
| S4 | Kim (2026), [NRDC white paper R 26-06-A](https://www.nrdc.org/sites/default/files/2026-07/Industrial_Abating_N2O_Emissions_R_26-06-A_03_locked.pdf) | pp. 11 to 15 read | comparison of secondary and tertiary measures | copyright; facts only. Written by an advocacy group |
| S5 | US EPA, [AP-42 section 8.8](https://www.epa.gov/sites/default/files/2020-09/documents/8.8_nitric_acid.pdf) | control passages read | extended absorption, scrubbing | US government work; facts only |
| S6 | Melián-Cabrera et al., [doi 10.1016/j.apcatb.2016.10.019](https://doi.org/10.1016/j.apcatb.2016.10.019), [accepted manuscript](https://publications.aston.ac.uk/id/eprint/29296/1/Tail_gas_catalyzed_N_2_O_decomposition_over_Fe_betazeolite.pdf) | abstract, tail-gas results, Fig. 8 caption, Table 3 read | activation energies, short stability test | CC BY-NC-ND; facts only, nothing copied |
| S7 | [US 4,115,516 A](https://patents.google.com/patent/US4115516A/en) | description and Examples 1 and 2 read | ammonium nitrate deposition temperature, purging of dead legs | patent; facts only, no patent clearance implied |
| S8 | [US 7,485,276 B2](https://patents.google.com/patent/US7485276B2/en) | description and Examples 1 to 5 read | NOx promotes N2O decomposition | as S7 |
| S9 | [US 11,202,992 B2](https://patents.google.com/patent/US11202992B2/en) | description and example conditions read | Fe zeolite followed by vanadia-titania above 400 °C, space velocity | as S7 |
| S10 | [US 11,925,900 B2](https://patents.google.com/patent/US11925900B2/en) | description and example read | colder tail gas, start-up with DeNOx first | as S7 |
| S11 | [US 11,752,467 B2](https://patents.google.com/patent/US11752467B2/en) | description and example read | SCR over Fe zeolite, space velocity, slip | as S7 |
| S12 | [US 11,179,674 B2](https://patents.google.com/patent/US11179674B2/en) | background read | slip requirement in nitric acid plants, bed arrangements | as S7 |
| S13 | [nitric-acid-1](../nitric-acid-1/DESIGN.md) of this library | D-003, D-008, D-009, D-011; flowsheet streams S25 to S29 | feed gas, heater and expander conditions | this library |
| S14 | chemicals and thermo (open-source packages) | single values queried | formation enthalpies and gas heat capacities (section 6.4) | facts (library ADR 0037) |
| - | Ullmann's, [Nitric Acid, 2](https://doi.org/10.1002/14356007.w17_w01), sections 1.7.1 to 1.7.4 | **not read here**; pointer from the issue only | nothing | licensed; no number, text or figure taken |

Some patents may still be in force. They are cited for technical facts, not as freedom to operate.

## 3. Variants

### 3.1 Reactions

| id | reaction | where |
|---|---|---|
| R1 | 2 N2O -> 2 N2 + O2 | decomposition over Fe zeolite, or below the gauze |
| R2 | 4 NO + 4 NH3 + O2 -> 4 N2 + 6 H2O | SCR of NO |
| R3 | NO + NO2 + 2 NH3 -> 2 N2 + 3 H2O | SCR of an equimolar mixture |
| R4 | 6 NO2 + 8 NH3 -> 7 N2 + 12 H2O | SCR of the NO2 beyond equimolar |
| R5 | 4 NH3 + 3 O2 -> 2 N2 + 6 H2O | oxidation of surplus ammonia |
| R6 | CH4 + 2 O2 -> CO2 + 2 H2O | NSCR: fuel burnt until the oxygen is gone |
| R7 | 4 NO + CH4 -> 2 N2 + CO2 + 2 H2O | NSCR of NO |
| R8 | 4 N2O + CH4 -> 4 N2 + CO2 + 2 H2O | NSCR, or selective reduction of N2O with a hydrocarbon |
| R9 | 3 NO2 + H2O -> 2 HNO3 + NO | absorption |
| R10 | NO + NO2 + 2 NaOH -> 2 NaNO2 + H2O | caustic scrubbing |
| R11 | NH3 + HNO3 -> NH4NO3 | unwanted deposit |
| R12 | 2 NO2 + CH4 -> N2 + CO2 + 2 H2O | NSCR of NO2 |

R1 to R12 balance by element. R2 to R4 follow S1 (p. 132). R5 to R12 are standard stoichiometry
written out here.

### 3.2 Comparison

| variant | effect on NOx | effect on N2O | limits | assessment |
|---|---|---|---|---|
| Extended or optimised absorption (R9) | 100 to 150 ppm is economic at high pressure, 40 to 50 ppm the technical limit (S1, p. 119) | none | cooling or refrigeration, a larger column; absorber above 9 bar for the chilled version (S1) | Belongs to the acid plant: it sets the inlet NOx, not this unit. |
| Chemical scrubbing (R10); H2O2 in the last absorber | 500 to 150 ppm with H2O2 (S1, pp. 135 to 136) | none | caustic scrubbing leaves a spent solution (S5) | Only where the tail gas is too cold for ammonia (section 4.4). |
| NSCR with fuel (R6 to R8, R12) | to 100 to 150 ppm | at least 95 % (S1, p. 130) | natural gas needs 450 to 575 °C preheat; above 2.8 % oxygen one stage exceeds about 800 °C; CO, CO2 and unburnt fuel | Rejected, section 4.2. |
| SCR over vanadia-titania (R2 to R4) | 80 to 97 % at 200 to 350 °C, slip usually below 10 ppm (S1, pp. 132 to 133) | none to speak of, within ±5 % (S2, p. 16) | usually kept below 350 to 400 °C to avoid making N2O; S9 claims use above 400 °C under restricted conditions | Mature and cheaper, but needs a separate N2O measure. Fallback for the second bed. |
| SCR over Fe zeolite (R2 to R4) | over 99 % at 430 °C, 7 bar and 13 000 per hour with 1.4 to 1.5 mol NH3 per mol NOx; no slip detected (S11) | also decomposes N2O above 400 °C (S10) | more expensive catalyst (S9, S10) | **Selected for the second bed.** |
| Secondary, below the gauze (R1) | none | 130 to 325 ppm reached at the better sites, 0.8 to 2.0 kg/t (S1, Table 3.12); 70 to 90 % in practice (S4) | basket height, pressure drop, bypass, loss of activity (S1, S4, S9) | Cheap retrofit; does not treat NOx. Can precede this unit and shrink its N2O load. |
| **Tertiary, Fe zeolite, NH3 between two beds (R1 to R4)** | 99 %, below 5 ppm | 98 to 99 %, 0.12 to 0.25 kg/t | tail gas of about 420 to 480 °C (S1, p. 127) | **Selected.** Full-scale data from a 1000 t/d plant (Linz) that matches the host. |
| Tertiary with hydrocarbon (R8) after NH3 DeNOx | similar | about 97 % expected | works from 300 to 500 °C, uses fuel, may emit CO (S1, pp. 142 to 143) | Variant for tail gas below 420 °C. |

The Linz results are the operator's and licensor's figures as reported in S1. Eleven other tertiary
units averaged 94 % N2O removal, range 88 to 98 % (S2, Table 6). The design value in section 5 is
therefore 95 %, not 98 %.

## 4. Scope questions

### 4.1 One vessel or separate stages

**One vessel, two beds, ammonia between them.** The first bed sees the full NOx load, because NOx
speeds up N2O decomposition: at 475 °C, 1000 ppm N2O fell to 462 ppm with NOx below 1 ppm, but to 99
ppm with only 10 ppm NOx (S8). The feed here has 0.45 mol NOx per mol N2O. The second bed removes NOx
and more N2O.

Rejected: DeNOx first at 430 °C, because it strips the promoter (S10 describes it for colder gas,
where the reaction heat helps to reach the N2O temperature). Rejected: vanadia-titania at 300 °C
as the second stage, because it needs an intermediate cooler and lowers the expander inlet
temperature (S9).

### 4.2 Reducing agent

**Ammonia.** The host already has it, and it reacts selectively. NSCR must first burn all free
oxygen. For the feed of section 5 (3.0 % O2, NOx half NO and half NO2) the stoichiometric methane is
1/2 mol per mol O2 (R6), 1/4 per mol NO (R7), 1/2 per mol NO2 (R12) and 1/4 per mol N2O (R8):

    n(CH4) = 6009 kmol/h x (0.0300/2 + 0.000250/4 + 0.000250/2 + 0.001103/4)
           = 6009 x 0.015463 = 92.9 kmol/h = 1491 kg/h
           = 35.8 kg CH4/t HNO3, giving 98.1 kg CO2/t HNO3

The oxygen takes 97 % of it. S1 adds a surplus of about 0.5 vol% CH4. At 3.0 % O2 the unit would also
need two stages with cooling. One example in S1 (p. 131) burns only about 0.6 vol% of natural gas,
which fits a tail gas with far less oxygen or incomplete oxygen removal; S1 does not say which. The
comparison does not depend on it: 1.2 kg/t of ammonia does the same NOx duty.

### 4.3 Heater and expander

**Order: absorber, tail-gas heaters, reactor, expander, stack.** In the host the heaters E-106 and
E-103 bring the tail gas to 703 K (430 °C) against process gas, and the expander cools it to 426 K
(153 °C) (S13). Only the position before the expander is hot enough for Fe zeolite. It also keeps the
beds at about 1 MPa, which favours the reaction and a small vessel (S8), and the expander recovers
the reaction heat. S1 (p. 129) reports about 50 mbar more pressure drop and 10 K more temperature,
which roughly cancel in the expander's power.

A unit after the expander (quaternary, or end-of-pipe) would need the gas reheated at atmospheric
pressure. Plants whose tail gas stays below about 420 °C need less heat-transfer surface upstream
(387 to 435 °C at one plant, S1 p. 128), a feed/effluent exchanger (S10) or the hydrocarbon variant.

### 4.4 Ammonia slip and ammonium nitrate

**Limit: slip below 5 ppmv** at the reactor outlet, the BAT value (S1, Table 3.15). S12 states 5 ppm
as typical and 2 to 3 ppm as the strict case. Two further rules follow:

- Keep every surface in contact with treated gas above the deposition temperature of section 6.3,
  including the expander outlet, the bypass and the stack. S1 (p. 135) names expander outlets below
  85 °C as the case where one plant refused SCR.
- Purge dead legs. In S7 a branch pipe at 30 to 50 °C clogged within a day unless swept with air.

### 4.5 Start-up and shut-down

NOx runs at 600 to 2000 ppm for 10 to 45 minutes at start-up and 10 to 30 minutes at shut-down, less
than 1 % of the yearly NOx (S1, p. 137). Ammonia may not be admitted until the bed is hot: S1 (p. 133)
gives 180 °C as the usual lower limit for SCR, and this brief sets 200 °C (ASSUMED margin). N2O passes
almost untreated until the first bed nears 400 °C. Its yearly amount is open.

## 5. Boundary and design basis

| in | out | outside |
|---|---|---|
| hot tail gas after the last tail-gas heater | treated tail gas to the expander | absorber, heaters, expander, stack |
| ammonia vapour at the battery limit | spent catalyst | ammonia storage and evaporation |
| purge air for dead legs | | burner, primary and secondary N2O measures |

**Functional output: the treatment service**, counted per t of HNO3 made by the host. Per Nm3 of tail
gas or per kg of N2O destroyed are alternatives for other users. A person should confirm this.

| item | value | basis |
|---|---|---|
| Host plant | 1000 t/d HNO3 (100 %), 41 667 kg/h | S13 |
| Operating hours | 8000 h/a | S13; not an availability claim for the catalyst |
| Tail-gas flow | 6009 kmol/h, 134 700 Nm3/h, 3230 Nm3/t | S13 stream S27; S1 gives 3100 to 3300 Nm3/t |
| N2O in | 1103 ppmv, 291.7 kg/h, 7.0 kg/t | S13 from S3; S1 (p. 128) reports typically 1000 to 1100 ppm at Linz |
| NOx in | 500 ppmv, 3.00 kmol/h, 138 kg/h as NO2 | S13, ASSUMED there; Linz at most 500 ppm (S1) |
| NO2 share of NOx | 50 % in the design case, 75 % as the upper case | S1: about 1:1 (Table 3.3), 50 to 75 % (p. 132). S13 counts it all as NO |
| O2, H2O, N2, Ar | 3.0, 0.4, 95.3, 1.14 % | S13 |
| Inlet temperature, pressure | 703 K (430 °C), 1070 kPa(a) | S13; within S1's 420 to 480 °C |
| Temperature window | 420 to 480 °C for full N2O removal | S1, p. 127; upper mechanical limit of the expander not known |
| Pressure drop | 30 kPa | S13, ASSUMED; S1 reports about 5 kPa extra when an SCR was replaced |
| N2O out, required | at most 100 ppmv and 0.6 kg/t; needs at least 92 % removal (section 6.2) | upper end of BAT for new plants, 20 to 100 ppmv (S1, Table 3.14) |
| N2O out, design | 55 ppmv, 0.35 kg/t (95 % removal) | ASSUMED, between S2's average of 94 % and S1's 98 to 99 % |
| NOx out, required | at most 50 ppmv, 0.33 kg/t as NO2 (90 % removal) | S13's value; BAT for new plants 5 to 75 ppmv (S1, Table 3.15) |
| NH3 slip | below 5 ppmv | S1, Table 3.15 |
| NH3 dose | 1.0 mol per mol of incoming NOx, 51.2 kg/h, 1.23 kg/t; dosing sized for 60 kg/h | ASSUMED; section 6.1 |
| Space velocity | 10 000 per hour in bed 1, 13 000 per hour in bed 2 (Nm3 of gas per h and m3 of catalyst) | example conditions of S9 (10 bar) and S11 (7 bar, 430 °C) |
| Catalyst volume | 13.5 and 10.4 m3, order of magnitude only | calculated from the row above; no kinetic design and no ageing margin |

The BAT values come from the edition dated December 2006. Whether newer EU conclusions for this
sector replace them was searched for and not found, so it must be checked before a permit basis is set.

## 6. Hand checks

Molar masses: NH3 17.031, NO 30.006, NO2 46.005, N2O 44.013 kg/kmol.

### 6.1 Ammonia demand

Stoichiometric demand per t of NOx removed:

| NOx is | mol NH3 per mol NOx | per t NOx, counted as NO2 |
|---|---|---|
| all NO (R2) | 1 | 17.031/46.005 = 0.370 t |
| half NO2 (R3) | 1 | 0.370 t |
| 75 % NO2 (R3, then R4 for the rest) | 0.50 x 1 + 0.50 x 8/6 = 1.167 | 0.432 t |
| all NO2 (R4) | 8/6 = 1.333 | 0.494 t |

Counted as NO, the first row would be 17.031/30.006 = 0.568 t per t. The mass basis must be stated.

For the design case (half NO2):

    NOx in         6009 kmol/h x 500e-6             = 3.004 kmol/h = 138.2 kg/h as NO2 (3.32 kg/t)
    NOx removed    0.90 x 3.004                     = 2.704 kmol/h
    NH3 reacted    2.704 x 1 x 17.031               = 46.1 kg/h (1.11 kg/t)
    NH3 slip       6009 x 5e-6 x 17.031             = 0.5 kg/h (0.012 kg/t), upper bound
    NH3 fed        3.004 x 1.0 x 17.031             = 51.2 kg/h (1.23 kg/t)
    NH3 oxidised   51.2 - 46.1 - 0.5                = 4.6 kg/h by R5, ASSUMED to N2

At 75 % NO2 and full NOx removal the demand is 3.004 x 1.167 x 17.031 = 59.7 kg/h, which sets the
60 kg/h dosing size.

*Checks.* nitric-acid-1 feeds 46 kg/h for the same removal without slip. An SCR example in S1
(p. 133) uses 77 kg/h to take 48 235 m3/h from 2000 to 150 ppm. Read as Nm3 that is 3.98 kmol/h of NOx
and 1.14 mol NH3 per mol, between the 50 % and 75 % NO2 rows.

### 6.2 N2O avoided

GWP100 of N2O 273 (IPCC AR6, the factor nitric-acid-1 uses).

    formed         291.7 kg/h / 41.667 t/h          = 7.00 kg/t HNO3
    left at 95 %   7.00 x 0.05                      = 0.35 kg/t
    avoided        6.65 kg/t x 273                  = 1815 kg CO2e/t HNO3
    per year       6.65 kg/t x 333 333 t/a          = 2217 t N2O = 605 kt CO2e

| N2O removal | left, ppmv | left, kg/t | avoided, kg CO2e/t HNO3 |
|---|---|---|---|
| 64 % (nitric-acid-1, inventory default) | 394 | 2.5 | 1229 |
| 90 % (misses both limits) | 110 | 0.70 | 1720 |
| 92 % (minimum, end of catalyst life) | 88 | 0.56 | 1758 |
| **95 % (design)** | 55 | 0.35 | 1815 |
| 98 % (Linz, S1) | 22 | 0.14 | 1873 |

Both outlet limits of section 5 must hold, and the specific emission is the tighter one:

    100 ppmv       1 - 100/1103                     = 90.93 % removal
    0.6 kg/t       1 - 0.6/7.0                      = 91.43 % removal (governs)

So the unit needs at least 91.43 % removal at the end of the catalyst's life, set here as 92 %
(rounded up): 88 ppmv and 0.56 kg/t. At 91 % the outlet would meet 100 ppmv but leave 0.63 kg/t.

The 7.0 kg/t is uncertain by ±20 % (S3), which moves the avoided amount in proportion. At the upper
end, 8.4 kg/t, the limit of 0.6 kg/t would need 92.9 % removal; the design value of 95 % still meets
it with 0.42 kg/t. The reagent hardly counts: even at 3 kg CO2e per kg of ammonia (ASSUMED) it adds
3.7 kg CO2e/t. N2O passing during start-up or an outage is not deducted.

*Check.* S1 (Table 3.7) pairs 7 kg/t with 1140 ppm; here 7.0 kg/t is 1103 ppm.

### 6.3 Ammonium nitrate deposition

S7 gives a critical temperature from the sum of the partial pressures of NH3 and NOx, P in atm:
T = 1000/(1.91 - 0.228 log10 P), in K. For S7's own example (200 ppm of each at 8 atm) it returns 130
°C, against 132 °C stated there.

| place and case | NOx + NH3, ppmv | pressure, kPa(a) | P, atm | critical T | gas T | margin |
|---|---|---|---|---|---|---|
| reactor outlet, design | 55 | 1040 | 5.65e-4 | 377 K (104 °C) | 712 K | 335 K |
| expander outlet, design | 55 | 105 | 5.70e-5 | 348 K (74 °C) | 426 K (153 °C) | 79 K |
| reactor outlet, dosing without reaction | 1000 | 1040 | 1.03e-2 | 423 K (150 °C) | 703 K | 280 K |
| expander outlet, dosing without reaction | 1000 | 105 | 1.04e-3 | 386 K (113 °C) | 426 K | 40 K |

The main gas path keeps a margin even if the catalyst fails. Cold spots do not: any wall below about
75 °C in normal operation, or 113 °C in the upset, can collect ammonium nitrate. This is a published
patent correlation, not a safety limit; the design margin is for a HAZOP to set.

### 6.4 Temperature rise

Formation enthalpies (S14, kJ/mol): N2O 82.6, NO 91.1, NH3 -45.6, H2O -241.8. Gas heat capacity 30.7
J/(mol K) at 703 K.

| reaction | heat, kJ/mol | converted, ppmv | rise |
|---|---|---|---|
| R1, per mol N2O | -82.6 | 1048 | 2.8 K |
| R2, per mol NO | -408 | 450 | 6.0 K |
| R5, per mol NH3 | -317 | 45 | 0.5 K |

The sum is 9.3 K or 0.47 MW, with all NOx taken as NO. S1 (p. 129) reports about 10 K. The expander
inlet is then near 712 K, against 711 K in nitric-acid-1.

## 7. Blocks, hazards and data for a later model

| block | duty | reuse |
|---|---|---|
| Bed 1 | R1 at full NOx load | R-102 of nitric-acid-1 (lumped) |
| NH3 injection and mixing | uniform NH3/NOx ratio, the main cause of slip | [ammonia-1](../ammonia-1/) as supplier; evaporator E-108 of nitric-acid-1 |
| Bed 2 | R2 to R5 and residual R1 | as bed 1 |
| Protection | NH3 shut-off on low bed temperature, high slip or expander trip | control of nitric-acid-1 |

Hazards, for screening only (no HAZOP): ammonium nitrate and nitrite in the expander or stack
(section 6.3); toxic ammonia at the injection point; a hot catalyst with ammonia still flowing after
the tail gas stops.

*Model data.* Components N2O, NO, NO2, NH3, O2, N2, Ar, H2O. An ideal gas or a cubic equation of state
is enough, since no liquid forms. Apparent activation energies for N2O over Fe-beta are 191 to 220
kJ/mol and 164 kJ/mol over Fe-ferrierite, without NO (S6, Table 3). S6 saw no loss of activity at 450
°C in 70 h, far too short to give a life. No complete open rate equation at 1 MPa with NOx was found.

## 8. Open points

1. Catalyst life, replacement and disposal. S1 states that life and cost of the combined unit were
   not available. This is the main missing inventory item, with the zeolite's own production.
2. An open rate equation for N2O over Fe zeolite with NOx and water at about 1 MPa, to size the beds
   and to predict removal near end of life.
3. Real NO2 share and NOx content of the tail gas. nitric-acid-1 assumes 500 ppmv, all NO.
4. Yearly availability: N2O emitted during start-up, shut-down and outages.
5. Current EU emission levels for nitric acid plants (section 5), and the August 2007 edition of S1.
6. Ammonia mixing, slip measurement and the shut-off settings; the 200 °C permissive is ASSUMED.
7. Pressure drop and flow arrangement (radial or axial), and the net effect on the expander.
8. Scope of #174, #306 and the nitrous oxide candidate; whether hydroxylamine-1 and adipic-acid-1 need
   their own abatement entry.
9. Registry entries for nitrogen dioxide and nitric acid tail gas; until then `process.yaml` names
   the main species only.
10. Functional output (section 5), for a person to decide.

## 9. Next step

After acceptance, one bounded deliverable: a balanced PFD-level flowsheet of the two beds and the
ammonia injection on stream S27 of nitric-acid-1, target **Tier 2**. Points 1 to 3 come first, or its
catalyst use would be a guess. A change of nitric-acid-1 from the inventory default to these values is
a separate decision for that process. No 3D work follows from this brief.
