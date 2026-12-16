# Design decisions

Anhydrous ammonia storage and ship-loading terminal, candidate issue
ChemE-as-Code/process-library#1412.
Status: concept level, built from one article that gives no stream data. One entry per
decision: what was decided, why, what was rejected, what it assumes. The numbers live in
`process/*.yaml`; this file keeps the reasons. Facts are restated in our own words; no table,
figure or passage is copied.

## Source register

| id | source | locator | used for |
|---|---|---|---|
| SRC-1 | Ullmann's Encyclopedia of Industrial Chemistry, "Ammonia, 1. Introduction", DOI 10.1002/14356007.a02_143.pub3 | Sec. 4.1.1-4.1.2 pp. 117-119, Table 9 p. 117, Fig. 5; Sec. 4.2 pp. 120-121; Sec. 5 p. 121, Table 10 and footnote | storage types and their pressure, temperature and size ranges; atmospheric tank design pressure 1.1-1.5 bar; about 20 days of storage customary; ambient ammonia flashed to -33 C with the flash vapour recompressed; two-stage reciprocating compressors, standby unit mostly diesel; inerts about 50 mL/kg in atmospheric storage; inert bleed to a water wash; commercial grade at least 99.5 wt%; 25 wt% aqueous ammonia limit; about 80 kWh per t for a terminal that also receives and delivers pressurised ammonia |
| SRC-2 | CoolProp 8.1.0 (Bell et al.), ammonia reference equation of state | run outside the folder | saturation temperature of the tank, enthalpies, compressor and condenser duties of D-006 |

Not used: the article's physical-property tables (its Table 1 is scrambled in the text copy, so
the dossier marked them derived); no property value of the article is relied on.

## D-001 Route and boundary
Decision: base case is the large-scale low-temperature (atmospheric, about -33 C) storage terminal
that receives ambient-temperature liquid ammonia from a synthesis loop and loads a refrigerated
ship. Why: it is the dossier's best-supported route (article Sec. 4.1.2 describes the flash,
recompression and inert bleed in enough detail to fix the flowsheet topology) and the one with a
refrigeration loop worth modelling. Boundary: loop liquid and wash water in; refrigerated ammonia
to the ship line, aqueous ammonia and washed inert vent out; electric power, cooling air and
cooling water as utilities. Other routes, noted only: pressure storage (spheres or bullets at
16-18 bar, ambient temperature, no refrigeration), semi-refrigerated spheres (3-5 bar, about
0 C, 450-2700 t), underground rock caverns (not built for a long time), aqueous ammonia storage
(absorption in water, up to 25 wt%), rail, truck, barge and pipeline interfaces (pipeline ammonia
warmed at the supplier and re-cooled at the receiver). The boil-off return from the ship
(vapour displaced by loading) is not drawn; in a terminal it joins the compressor suction
(open item I-03).

## D-002 Capacity (ASSUMED)
Decision: 350 kt/a loaded (43 750 kg/h at 8000 h/a, about 1000 t/d), with 20 000 t of tank
inventory (about 20 days). The article gives size ranges (4500-45 000 t per tank, up to 50 000 t
in the text; ships up to 50 000 t) and says about 20 days of storage is customary, but no
terminal throughput. A 1000 t/d plant is a common modern single train, chosen, not sourced.

## D-003 Feed condition (ASSUMED)
Decision: loop liquid at 303.15 K and 1800 kPa(a). The article says the incoming ammonia is at
ambient temperature and is flashed to -33 C; the pressure is chosen above the vapour pressure at
that temperature (the article's pressure bullets run at 16-18 bar). The feed and the flash
vessel are one stream pair per case; the real loop letdown pressure is a licensor value (I-01).

## D-004 Boil-off (ASSUMED)
Decision: 417 kg/h of tank boil-off from heat ingress, 0.05 percent per day of 20 000 t, about
158 kW of heat leak. The article gives no heat-leak or boil-off figure (dossier modelling gap);
0.05 percent per day is a typical order of magnitude for a large insulated tank, stated here as
a guess. It is small against the flash vapour (about 12 000 kg/h), so the balance is dominated
by the feed cooling, not by this value.

## D-005 Inerts (ASSUMED, partly sourced)
Decision: the cold product keeps about 50 mL of inerts per kg (the article's figure for
atmospheric storage, read as gas volume at 0 C and 101.325 kPa); the loop liquid carries 200 mL/kg
(a guess, four times the product) and the rest leaves with the flash vapour and the condenser
vent. The inerts are one lumped mixture of H2 0.30, N2 0.45, CH4 0.15, Ar 0.10 mole fraction
(the article names the four gases but not the split). The inerts leave the condenser with
the saturation ammonia of the 1450 kPa and 308 K gas (about 0.93 mole fraction ammonia, ideal gas
at the saturation pressure from the equation of state), which is why the vent carries 67 kg/h
of ammonia. A vent condenser or a lower condensing temperature would cut it (I-04).

## D-006 Vapour loop balance (first estimate, superseded by D-011)
The numbers of this entry are the hand estimate on the CoolProp equation of state made for the first draft of the entry; since 2026-12-16 the flowsheet values come from the DWSIM run (D-011) and differ by about 10 percent in the recycle and the compressor power. Decision: the loop is solved as steady state. Condensate (liquid at 308.15 K from the
condenser) is returned to the flash vessel, so the vessel flashes the fresh feed and the
recycle together to the tank pressure; flash vapour plus boil-off go to the compressor; the
condenser returns liquid plus the vent. The unknown recycle (12 317 kg/h) follows from the
enthalpy balance of the flash on the ammonia equation of state; the vapour fraction of the
flash is about 21 percent. Two compression stages with intercooling to 313.15 K, isentropic
efficiency 0.75 each (ASSUMED), condensing at 1450 kPa(a) (saturation 310.7 K, outlet liquid at
308.15 K, a few kelvin subcooled ignored), give 1.8 MW of shaft power, 0.3 MW intercooler duty
and 5.1 MW condenser duty. Energy per tonne loaded: about 41 kWh/t of compression. The article's
80 kWh/t is for a terminal that also receives and delivers pressurised ammonia at ambient
temperature (more pumping, standby and auxiliary drives), so it is a ceiling for this case,
not a contradiction; the two are not reconciled (I-02). The calculation script is not in the
folder; the numbers are kept here only for the comparison of D-011.

## D-007 Pressures and phases (partly given)
The tank pressure of 110 kPa(a) lies in the 1.1-1.2 bar the article's Table 9 gives for
low-temperature storage; it is given as sourced on the tank-side streams. The tank temperature
(241.48 K, saturation at 110 kPa) is calculated on the equation of state; the article quotes
-33 C at atmospheric pressure, 239.8 K. The condenser vent is let down to 120 kPa(a) for the
wash (the article bleeds inerts through a pressure-reducing valve into a water wash); its
temperature after the valve is a result of the DWSIM run (D-011: 287.9 K; the first estimate was 272 K for pure ammonia vapour).

## D-008 Utilities (ASSUMED)
Electric compressor and loading pump drives (the article's standby is mostly diesel, not
drawn), air-cooled condenser and intercooler at 303.15 K ambient (the article's Fig. 5 shows an
air-cooled condenser), cooling water 298.15/308.15 K for the wash.

## D-009 Water wash (ASSUMED)
Decision: the vent gas is washed with water; 99.9 percent of its ammonia is absorbed into a
25 wt% solution (the article's maximum for storage and transport up to 35 C), so 3 kg of water
per kg of ammonia absorbed; the wash is cooled by cooling water for a duty of 37 kW at a heat of
solution of 34 kJ/mol (the dossier reads 30.7-36.5 kJ/mol from the article's Table 8, flagged as
derived: the table is not relied on and 34 is stated as an assumption). The washed vent
carries the inerts and 0.1 percent of the vent ammonia. Water vapour in the vent is neglected.

## D-010 Product quality (partly given)
The product is about 99.996 wt% ammonia with the inerts above, inside the commercial grade
(at least 99.5 wt%). The article says about 0.2 wt% water is a common stress-corrosion inhibitor
for ammonia in transport vessels and mandatory in the US for shipped and piped ammonia; that dosing is not
modelled (87 kg/h would be added at the ship) and the Table 10 limits (scrambled in the text
copy) are not used (I-05).

## Mass balance
Mass, component and element balances close on every block and step (cheme process streams, cheme
validate). Overall: 44 025.4 kg/h in (loop liquid 43 823.2 plus wash water 202.2), out 43 750.0
product, 269.6 aqueous ammonia and 5.8 vent. Energy balances are from the DWSIM run (D-011).

## ASSUMED values (short list, with reasons)
1. Throughput 350 kt/a and 8000 h/a: no throughput in the article (D-002).
2. Tank inventory 20 000 t: from the customary 20 days (D-002).
3. Feed 303.15 K and 1800 kPa(a): the article says only "ambient" (D-003).
4. Boil-off 0.05 percent per day: not in the article (D-004).
5. Loop liquid inerts 200 mL/kg: not in the article (D-005).
6. Inert composition H2/N2/CH4/Ar: not in the article (D-005).
7. Condensing at 1450 kPa and 308.15 K outlet: air-cooled condenser, ambient 303.15 K (D-006).
8. Two stages, 0.75 efficiency each, intercooling to 313.15 K (D-006).
9. Recycle of the condensate to the flash vessel: topology choice (D-006).
10. Ideal-gas saturation for the vent composition (D-005).
11. Vent let down to 120 kPa (D-007); its temperature is a DWSIM result.
12. Wash: 99.9 percent absorbed, 25 wt%, 34 kJ/mol, outlets at 313.15 K, water at 298.15 K (D-009).
13. Loading pump: 500 kPa(a) delivery, efficiency 0.7 (D-006).
14. Utility levels and drives (D-008).
15. All stream temperatures other than the given tank pressure basis (D-006, D-007).
16. Water inhibitor not dosed (D-010).
17. No ship vapour return (D-001).

## Open items needing sources beyond the article
- I-01 Loop letdown pressure and temperature of the real feed (Ullmann Ammonia 2 and 3, EFMA
  Booklet 1, the licensor).
- I-02 Boil-off and heat ingress per tank, refrigeration COP and the 80 kWh/t of a combined
  terminal (tank vendors, LNG and LPG terminal analogues such as `lng-terminal-1`, the article's
  ref. [79 Vol. IV]).
- I-03 Ship vapour return and the loading rate (jetty data).
- I-04 Vent treatment: a vent condenser and the NH3 loss to the wash.
- I-05 The article's Table 1 and Table 10 are scrambled in the text copy: re-read the printed
  tables for the grade limits; materials.yaml has no ideal-gas or critical data (needs the
  `props` extra of `cheme`, `cheme chemistry thermo`).
- I-06 No registry entry exists for cooling air; the registry slug `ammonium-hydroxide` stands for
  the aqueous by-product; the library files outside this folder (coverage.yaml, the issue-form
  process dropdowns, deployments, markets) are not changed by this entry.

## D-011 DWSIM as primary simulator for the refrigeration loop (2026-12-16)
Decision: the loop is solved by DWSIM 9.0.5 (`cheme process simulate`, case design) with
Peng-Robinson (PR). Scope: letdown valves LV1/LV2 (loop liquid and condensate to 110 kPa(a)),
the adiabatic flash FL, the suction mixer MIX, the two-stage compressor K (equal pressure
ratio, gas cooled to 313.15 K after each stage), the condenser E (outlet 308.15 K), the vent
letdown LV3 and the loading pump. One recycle (the condensate S8) is torn and converged. Not
simulated: the tank TK (heat ingress and level are not a DWSIM unit; its outlets S4, S5 are boundary
streams, S5 is the product rate of D-002 with the composition of the flashed liquid S3) and the
water wash ABS (ammonia in water; stays on the by-rule balance of D-009, recomputed from the
simulated vent S9). To make the flash adiabatic the draft's flowsheet got three letdown valves
(LV1, LV2, LV3, class SteeringFlow): a DWSIM flash with a pressure spec runs at the inlet
temperature, one without takes the lowest inlet pressure. The feed rate S1 was iterated so
that the tank closes at the product rate (S1 = S5 + vent).
Why PR: the mixture is essentially pure ammonia (inerts at ppm), so the vapour pressure and
enthalpy of ammonia decide. The tank temperature at 110 kPa(a) comes out 241.64 K against
241.48 K of the CoolProp reference equation of the first estimate (and 239.8 K at 101.3 kPa
from NIST), i.e. 0.15 K. The selection (Carlson, polar, 18 bar) does not recommend PR; the
substitution is recorded in `process/simulation.yaml`, to be confirmed by the reviewer. No
interaction parameters were checked for the inert pairs.
Difference to the first hand estimate (D-006): flash vapour 13 119 kg/h (was 11 973), recycle
13 424 (12 317), vent 112 (73), compressor shaft 1985 kW (1799; 45 kWh/t loaded), air duty
5973 kW of which the condenser 4378 (5408 of which 5108), aqueous ammonia 417 kg/h (270; wash
water 313 kg/h), loading pump 10 kW (10). The compressor is more than 10 percent above the hand
value; the article's 80 kWh/t is for a terminal that also handles pressurised ammonia and stays
a ceiling (I-02).
Known weak spots:
1. FL reports a heat input of 318 kW with no duty spec (the worker flashes at the mixed inlet
   conditions). It is about 6 percent of the vapour flow (about 0.8 t/h at 1370 kJ/kg) and probably
   explains most of the +9 percent recycle against the hand estimate; the cause (enthalpy reference
   of the two inlet streams in the DWSIM vessel) was not isolated. Treat the loop flows as
   an upper estimate until it is.
2. The inert gases go almost entirely to the vapour in PR (1 ppm by mass in the tank liquid; the
   article gives about 50 mL/kg for the atmospheric storage): no fitted interaction parameters
   and no Henry-law data. The vent and the wash are therefore not predictive for the inerts.
3. The condenser (1450 kPa(a), saturation about 310.7 K, outlet 308.15 K) and the last compressor
   stage cooled to 313.15 K sit within the 5 K approach of the cooling-air return (323.15 K): the
   run warns `process-sim-utility-level`. A condensing pressure of about 1700 kPa(a) or a water
   condenser would fit 30 C ambient air; not changed here (I-07).
4. The two-stage machine cools the discharge of the last stage to 313.15 K before the condenser;
   the hand estimate sent the 447 K gas straight to the condenser. The air duty of the
   compressor (Q3) therefore includes the aftercooler.
5. The tank liquid S5 is set 1 K below the bubble point (240.5 K, ASSUMED): at 241.48 K DWSIM treats
   the pump inlet as two-phase and returns zero pump power.
Open item I-07: raise the condensing pressure or change the condenser medium (weak spot 3), and
isolate the FL heat input (weak spot 1) in a core issue if it is a worker bug.
