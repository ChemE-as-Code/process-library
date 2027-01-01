# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
The numbers live in `process/*.yaml`; the stream table is generated: `cheme process streams
--md` (provenance letter per value). Issue: ChemE-as-Code/process-library#118.

Run record of this stage (2026-10-27): library branch `case/methanol-1` from `b43b479`;
cheme-as-code 0.8.0 (pyDEXPI 2.1.0), Python 3.15.0; thermo 0.6.1, chemicals 1.5.2, scipy 1.18.1
in cheme's interpreter; DWSIM not used. Core state (checked 2026-10-27): the syngas
package extension (CH3OH, CO above 500 K) and a polar / activity-coefficient benchmark are
still open; liquid-phase reactor energy closure was verified in core (not used here: the
converter is vapour phase).

## 1. Route and boundary memo

- **Route**: natural gas -> synthesis gas (reforming) -> low-pressure methanol synthesis on
  Cu/ZnO/Al2O3 -> crude methanol distillation. The issue keeps the natural-gas route as the
  priority; CO2/H2 e-methanol is a separate variant with another upstream (not here).
- **Boundary of this case** (the first bounded job of the handoff in #118): from the make-up
  synthesis gas at the battery limit to Grade AA methanol to storage. Inside: make-up
  compression, synthesis loop (circulator, feed/effluent exchanger, converter, cooler, HP
  separator, purge), let-down and LP flash, topping column, refining column. Outside: natural
  gas treatment, reforming, reformer gas cooling and condensate removal (they make the
  boundary feed), hydrogen recovery from the purge, fuel and steam systems, storage, wastewater
  treatment.
- **What crosses the boundary** (flowsheet terminals): SYNGAS (raw material), MEOH (product),
  PURGE and FUELGAS (off-gases to fuel), WW (wastewater), and the utilities POWER, LPS, MPS
  (steam raised in the converter) and CW.
- **Comparisons**: only with cases of the same boundary (no reforming, no storage), the same
  carbon source and the same purification; IRENA cost outlooks are not comparable with this
  boundary.

## 2. Decisions

## D-001 Boundary: synthesis loop and purification, reforming outside (2026-10-27)
Decision: model the loop and purification only; the make-up synthesis gas is a boundary feed.
Reason: the #118 handoff asks to isolate synthesis and purification before adding the front end;
the reformer's design (steam-to-carbon, oxygen, pressure) sets the make-up gas but needs its
own evidence.
Rejected: a whole natural-gas-to-methanol plant at this stage (reforming would dominate the
uncertainty and the energy balance).
Assumptions: the reformer delivers a dry gas at the battery limit (D-004).

## D-002 Capacity and product grade (2026-10-27)
Decision: 2500 t/d of product stream (104,167 kg/h), US Federal Specification O-M-232 Grade
AA methanol (methanol at least 99.85 wt%, water at most 0.10 wt%), 8400 h/a.
Reason: a single-train world-scale size gives a normalised basis for later literature
reconciliation; Grade AA is the usual chemical grade. ASSUMED: the capacity is a study choice,
not an owner figure; it scales every flow linearly (the loop is solved per unit of make-up gas).
Rejected: fuel-grade methanol (would allow a single column; the product use is not decided).
Assumptions: the O-M-232 limits above are quoted from the specification as generally cited;
the current revision has not been read in this run (open input I-07). Only methanol and water
are modelled: the other Grade AA limits (acetone, ethanol, acidity, permanganate time,
distillation range) cannot be checked without by-products (D-005).

## D-003 Converter type and loop conditions (2026-10-27)
Decision: boiling-water, steam-raising tubular converter (catalyst in the tubes), feed 498.15 K
and 8100 kPa(a), outlet 528.15 K and 7900 kPa(a), shell raising MP steam at 2800 kPa(a)
(saturation 503.21 K, IAPWS-95; 25 K below the outlet). Circulator 7500 -> 8150 kPa(a); feed/effluent
exchanger, loop cooler and HP separator at 7500 kPa(a). Pressure drops ASSUMED (50 kPa per
exchanger side, 200 kPa converter, 300 kPa cooler and separator).
Reason: a near-isothermal converter keeps the copper catalyst inside its window (cheme's
CU_ZNO window 473-573 K, 5000-10000 kPa(a), itself ASSUMED from the library entry) and
recovers the reaction heat as steam. All values ASSUMED, within the typical low-pressure range
the cheme library entry gives (493-553 K, 5000-10000 kPa(a)).
Rejected: adiabatic quench or multi-bed converters (more catalyst models and intercoolers for
a concept balance); higher pressure (more compression, not needed for an equilibrium model).

## D-004 Make-up synthesis gas (2026-10-27)
Decision: dry gas, H2 68.0, CO 21.5, CO2 7.5, CH4 2.5, N2 0.5 mol%, at 2600 kPa(a) and
313.15 K. Stoichiometric number SN = (H2 - CO2)/(CO + CO2) = 2.09.
Reason: methanol synthesis wants SN slightly above 2 (a well-known target for combined or
two-step reforming; the Ullmann's article is the reference to extract it from, I-01). The
composition is ASSUMED, not taken from a source: it is the main open input (I-01) and keeps
cheme maturity below `sourced`. Sulphur, chlorides and carbonyls (copper catalyst poisons)
must be below the catalyst vendor's limits (I-03); they are not components of the model.
Rejected: steam-reforming gas (SN near 3: a large hydrogen excess and purge, a different
upstream).

## D-005 Reaction set and converter model basis (2026-10-27)
Decision: reactions MEOH_CO (CO + 2 H2 = CH3OH), MEOH_CO2 (CO2 + 3 H2 = CH3OH + H2O) and WGS
(CO + H2O = CO2 + H2) from `cheme chemistry library methanol`; the converter names the two
independent ones (MEOH_CO, WGS; MEOH_CO2 is their sum, so it is at equilibrium too) and is
solved by cheme as `reactor: equilibrium`, `fugacity: peng_robinson` (no interaction
parameters), `approach: 10` K (K taken at 538.15 K). No by-products.
Reason: the #118 handoff accepts a sourced equilibrium/conversion model at this stage and asks
not to choose a catalyst or kinetic law before review. The equilibrium constants come from the
components' formation data (ATcT formation enthalpies, CRC entropies, Poling / thermo heat
capacities, through the `chemicals` package), not from a fitted methanol-specific correlation.
The 10 K approach is ASSUMED: it stands for an unknown kinetic distance from equilibrium and is
not predicted. Sensitivity (`cheme run scripts/loop_balance.py 0` and `... 20`, recycle ratio
held at 4): approach 0 / 10 / 20 K gives per-pass CO conversion 71 / 63 / 54 %, make-up gas
130.3 / 131.5 / 133.3 t/h and make-up carbon to product 96.6 / 95.7 / 94.5 %, with duties
within 1 %. In a recycle loop the approach therefore moves the per-pass conversion, the
inerts level and the purge loss much more than the plant-level balance; it matters for
catalyst volume (not sized here).
Rejected: a conversion reactor (conversions would be invented); a PFR with Vanden Bussche and
Froment (1996) kinetics (rate basis, units and fit range not audited yet; Slotboom et al. 2020
warn that kinetic models and parameters may not be mixed).
Assumptions: by-products (dimethyl ether, ethanol and higher alcohols, methyl formate,
ketones) are left out until sourced selectivities exist (I-04); the crude therefore contains
methanol, water and dissolved gases only.

## D-006 Balance method: independent script, cheme checks (2026-10-27)
Decision: solve the recycle loop and the purification in `scripts/loop_balance.py` (thermo
0.6.1, Peng-Robinson with ChemSep kij for flashes and enthalpies; the converter with the same
equilibrium model as cheme) and enter its outlet values of the separators, columns and the
duties in `process/flowsheet.yaml` as `assumed`, with the script as source. cheme calculates
the converter outlet itself and propagates every pass-through, mixer and splitter stream.
Reason: core cannot yet qualify the property regime: `cheme process props --coverage` covers
only the make-up gas S1/S2 (syngas-pr-vapor excludes methanol and water, and CO2/H2 at 313 K
and 7500 kPa(a)); DWSIM PR is benchmarked for N2/O2/Ar only and the activity-coefficient
benchmark covers ethanol-water bubble points only. So `process simulate` would not
be qualified, and `props --fill` refuses every loop stream.
Check: cheme's equilibrium converter reproduces the script's extents (MEOH_CO 3267.50 vs
3267.51 kmol/h, WGS -783.394 vs -783.397 kmol/h) and `ln(Q/K)` is about -2e-6 at the outlet;
every block and step balance closes (mass, components, elements). The converter duty differs:
cheme 63.9 MW on the ideal-gas formation basis, the script 65.7 MW with Peng-Robinson
departures (2.8 %); Q4 carries the script's value, the difference is the real-gas departure.
Rejected: typing stream values without a calculation; widening a property package's range.

## D-007 Recycle ratio and purge (2026-10-27)
Superseded in part by D-014: the simulated loop holds the purge fraction (2.18 % of the HP
separator gas), not the ratio, and runs at a recycle ratio of 4.10 with a purge of 10.4 t/h (S11).
The ratio 4.0 and the 10.6 t/h below are the script's design point that set the fraction.
Decision: recycle ratio 4.0 (recycle / make-up, molar), giving a purge of 2.18 % of the HP
separator gas (SPL `split`), 10.6 t/h.
Reason: ASSUMED typical loop design; with the D-004 gas it gives 63 % CO conversion per pass
and 96.0 % of the make-up carbon in the crude (95.7 % in the product). Inerts build up to
21 % CH4 and 4 % N2 at the converter inlet: high; a lower recycle ratio with more purge, or a
purge-gas hydrogen recovery, is a basic-engineering trade-off (I-08).
Rejected: hydrogen recovery from the purge (outside the boundary, D-001).

## D-008 Crude separation and purification (2026-10-27)
Decision: HP separator 313.15 K / 7500 kPa(a); isenthalpic let-down to an LP flash drum at
600 kPa(a); topping column (top 150 kPa(a), off-gas at 313.15 K with all dissolved gases and
methanol at its vapour pressure, 33.9 kPa; bottom 200 kPa(a)); refining column (top 110 kPa(a),
bottom 200 kPa(a)) with distillate water 0.05 wt% (margin below Grade AA) and bottoms
100 ppm(wt) methanol; product subcooled to 313.15 K, 300 kPa(a). Reflux ASSUMED: topping 0.3
kmol per kmol feed, refining reflux ratio 1.5; reboiler duties from each column's energy
balance with the Peng-Robinson enthalpies. All ASSUMED.
Reason: the classic two-column purification for Grade AA. Stage numbers, feed stages and the
minimum reflux are not calculated (no qualified methanol-water VLE, D-006).
Rejected: a three-column (pressure-staged) refining train (saves steam; a basic-engineering
option once the duties are qualified); a single column (fuel grade only).
Open: a fusel-oil side draw of the refining column (needs by-products, I-04); a pump between
the columns (CM-117; drawn as P-202A/B, D-016, D-020) and the LP flash relief case (gas blow-by
from V-101; PSV-311 and the trip I-301 drawn, load open, D-019).

## D-009 Utilities (2026-10-27)
Decision: cooling water 298.15/308.15 K (min approach 5 K), LP steam 450 kPa(a) for the
reboilers, MP steam 2800 kPa(a) raised in the converter, electric drives; all ASSUMED, no site
chosen. The loop cooler is a cooling-water cooler in the PFD; an air cooler with a trim cooler
is the usual alternative.
Note: the reboilers take about 101 MW of LP steam (Q6 + Q8) against about 65 MW of MP steam
raised (Q4), the simulated duties of D-014 (the script's 106 against 66 MW before it): without
the reformer's waste heat (outside the boundary) the purification is a net steam importer.

## D-010 Compression (2026-10-27)
Decision: make-up compressor K-101 2600 -> 7550 kPa(a) in one casing in the PFD, recycle
circulator K-102 separate, isentropic efficiency 0.75 (ASSUMED) for both. K-101 discharges at
456 K: intercooling and the casing count are a basic-engineering choice.

## D-011 First-pass line sizes (2026-10-27)
Decision: DN in `piping/line-list.yaml` from velocity (ASSUMED limits: gas 15 m/s above
1000 kPa(a), 20 m/s below, two-phase 10 m/s, liquid 1.5 m/s) on the script's Peng-Robinson bulk
densities, inside diameter taken equal to DN. PR underestimates the methanol-water liquid
density (about 670-690 against roughly 790 kg/m3 for methanol near 313 K), so the liquid lines
are on the large side.

## D-012 Equipment design conditions (2026-10-27)
Decision: design pressure = highest operating pressure + 10 % (at least + 2 bar), one value for
the HP loop (89 barg); design temperature = highest operating temperature + 25 K. ASSUMED
concept values; relief and materials (hydrogen service) at basic engineering.

## D-013 DWSIM simulation inputs: scope, specs and property package (2026-10-30)
Superseded in part by D-014: the model was run there, and C-201's reflux spec is now L/D 20.76
(the L/D 36.09 below was the translation with the script's off-gas flow).
Decision: `process/simulation.yaml` declares the whole flowsheet for `cheme process simulate`
(nothing excluded), with Peng-Robinson (PR) as the one property package and the recorded method
selection. Not run: no DWSIM or Docker was available on the machine this was written on, so
no stream value comes from it and `process/simulation-run.json` does not exist. The flowsheet's
values stay those of D-006 (script and propagate).
- Specs repeat D-003, D-008, D-009 and D-010 (all ASSUMED): K-101 to 7550 kPa(a), K-102 to
  8150 kPa(a), both isentropic 0.75 (shaft power: no motor efficiency is stated, so no
  `drive_efficiency`); E-101 and E-103 to 313.15 K; E-102 cold outlet 498.15 K; pressure drops
  as the D-003 stream pressures give them; V-101 adiabatic at its inlet; the purge split on
  SPL (D-007).
- Converter R-101: DWSIM's equilibrium reactor (MEOH_CO and WGS, 10 K approach of D-005) at the
  outlet temperature 528.15 K, duty = heat to MP steam (Q4). It is a cooled reactor, so the
  adiabatic mode that fails in DWSIM 9.0.5 (core #58, open) is not used; it must not be
  switched to adiabatic until that is fixed. `reactions.yaml` gives no equilibrium constant,
  so DWSIM takes ln K from its own formation data and its S7 can differ from cheme's (formation
  data of `materials.yaml`, PR fugacity, D-006): that difference is the check.
- LP flash V-102: no valve step precedes it, and a DWSIM vessel given only a pressure keeps its
  inlet temperature (found in ammonia-1). It is therefore run at 600 kPa(a) and the script's
  isenthalpic let-down temperature 315.10 K; its duty, about 0 if both agree, is the check.
  Adding a let-down valve step to the flowsheet is the cleaner alternative (it changes the PFD;
  left for review).
- Topping column C-201: a Fenske-Underwood-Gilliland shortcut with a partial condenser (the
  off-gas is its vapour distillate), keys CO2 / CH3OH, methanol in the off-gas 0.2257 (script
  S16), reflux ratio L/D = 36.09 (D-008's 0.3 kmol reflux per kmol feed: 1219.8 kmol/h against
  33.80 kmol/h of off-gas), 150 / 200 kPa(a). The light key in the bottoms, 1e-6, is ASSUMED:
  D-008 sends all dissolved gas overhead, and the shortcut needs a value above zero. A shortcut
  with non-condensable light components is a stretch of the Underwood method; if it does not
  converge, the next step is a rigorous column, not new numbers.
- Refining column C-202: shortcut, keys CH3OH / H2O at D-008's product and bottoms purities
  as mole fractions (0.00088895 water in the distillate, 0.00005623 methanol in the bottoms),
  reflux ratio 1.5, total condenser, 110 / 200 kPa(a). The shortcut's minimum reflux and stage
  count are the first numbers of a rigorous column; a reflux ratio below its minimum would not
  converge and means D-008's 1.5 is too low.
- Tears: S12 (recycle) and S6 (feed/effluent exchanger loop: the converter feed is E-102's
  cold outlet, the converter effluent its hot inlet), guesses from the flowsheet's values.
Property package: one per simulation (the schema takes no package per unit), so the loop sets
it. Facts (recorded in `simulation.yaml`): 81.5 bar(a) at the circulator discharge, polar
(methanol, water), no electrolytes, no pseudocomponents, interaction parameters not available
(uncertain; the conservative answer), no liquid-liquid split, no vapour association. The
selection recommends PSRK or PR / RKS with modified Huron-Vidal mixing rules; the DWSIM route
runs none of them. methods.yml names PR as the executable substitute for PR-MHV2 (it loses the
polar mixing rule) and RKS for PSRK and RKS-MHV2; PR is chosen to match the balance script
(D-006): recorded as `method_selection.substitution` (`sim-method-substituted`, info).
For the columns alone the same facts at 2 bar(a) recommend NRTL when interaction parameters
are known (UNIFAC otherwise, which the DWSIM route does not run). NRTL with an ideal-gas vapour
cannot carry the loop's supercritical H2, CO, CO2, CH4 and N2, so it is not used for the
whole flowsheet. Neither package is qualified for this mixture: core's methods.yml
benchmarks DWSIM's PR for nitrogen, oxygen and argon only, and DWSIM's NRTL for ethanol-water
bubble points at 101.3 kPa only, not methanol-water. A run will therefore fail
`predictive.property-regime` until core qualifies a package for syngas with methanol and
water (I-06).
Expected deviations once it runs (to be read, not silenced): S18 leaves the shortcut column at
its bubble point at 110 kPa(a), while the flowsheet's S18 is the subcooled, pumped product at
313.15 K and 300 kPa(a) (no product cooler or pump step), and Q9 includes that subcooling; S16's
313.15 K against the partial condenser's dew point; the flash splits S10/S13 and S14/S15 and
the column duties, where DWSIM's PR kij differ from the ChemSep kij of the script; S7 and Q4
(formation data and real-gas reactor duty, D-006).
Reason: the simulation is the independent check of the script's separator, column and duty
values that D-006 asks for, and the specs are the existing decisions, so it adds no new design
choice except the column representation and the 1e-6 above.
Rejected: NRTL for the whole flowsheet (above); excluding the columns to simulate them later
with NRTL (simulate takes one package per process, so a column-only NRTL run needs a separate
setup or a core change); rigorous columns now (no stage numbers or feed stages exist yet, D-008).
Note for review: with this file present `cheme maturity` (cheme 1.1.0 and 1.2.1, the library CI
pin since #282) passes `balanced.model-basis` and `predictive.model-basis` and lists V-101,
V-102, C-201 and C-202 as predictive, although nothing has been simulated; the
`predictive.run-record` and later checks stay missing. The calculation maturity stays none (S1
is ASSUMED, `sourced.boundary`). V-102's 315.10 K is the script's value, not a prediction.
Accepted for this draft only: the model-basis credit from the declaration alone is a core
question (it should need a run record) and is not settled here; the PR stays draft until a run
exists or that is decided. The let-down valve step ahead of V-102 (ammonia-1 D-026) remains the
cleaner fix and is left for review because it changes the PFD.

## D-014 First DWSIM run: stream values and duties from the simulation (2026-11-01)
Decision: run the D-013 model with `cheme process simulate` (cheme 1.2.1, the library CI pin;
DWSIM 9.0.5 in the `cheme-dwsim:9.0.5` Docker image, Peng-Robinson) and take its results as the
flowsheet's values: every flow, composition, non-design outlet temperature and duty that came
from `scripts/loop_balance.py` (D-006) or from `cheme process propagate` downstream of the
junction M-101 was removed from `process/flowsheet.yaml` and filled by `simulate --fill` as
`calculated` (`origin: simulated`); the run is recorded in `process/simulation-run.json`. The
design choices stay `assumed` with their D-00x source: stream temperatures and pressures fixed
by D-003, D-007, D-008, D-009 and D-010, the make-up gas S1 (D-004), and the temperature and
pressure of the product S18 (design basis). S18's flow and composition are the simulated ones
(103734 kg/h, 2490 t/d): the first commit kept the design 2500 t/d there, which made C-202
deliver 13.5 kmol/h more methanol than it receives and left the plant element balance open by
13 kmol/h C (inside the flowsheet tolerance, so no check flagged it; review on PR #286). The
capacity 2500 t/d stays the design basis the make-up gas was sized for. S2 and S3 keep their propagate values (pass-through of S1, identical in the run).
`cheme process props --fill` added properties for S1 and S2 only (the `syngas-pr-vapor` package
covers no stream with methanol or water) and configured that package in `materials.yaml`.
Run: converged on the first attempt without changes to the D-013 specs, 29 iterations of the
two tears (S12, S6), no solver message; energy closure of R-101 on the formation basis 1.5 kW
(tolerance 672 kW) and of the plant -4.4 kW (tolerance 1537 kW). One spec was then
re-translated and the run repeated; after the review, S18's flow and composition were removed
and filled by a third run of the same model (same `model_fingerprint` 758c7021f74bc684, identical
results; the recorded run, 2026-11-01T18:04:13Z). The earlier records carried the
`materials.yaml` fingerprint from before `props --fill` changed that file; the recorded run read
the committed file, so its input fingerprints match (only `flowsheet.yaml` is dirty, the state
before the fill). Core judges currency by `model_fingerprint`, unchanged by `props --fill`. The first run itself is not recorded in a file
(its record was overwritten by the repeat), so its duties below are only stated here:
- C-201 reflux: D-008 fixes the reflux as 0.3 kmol per kmol feed; the shortcut takes L/D, which
  D-013 had computed with the script's off-gas flow (33.80 kmol/h, L/D 36.09). The run's
  off-gas is 58.75 kmol/h (DWSIM dissolves about twice the script's CO2 in the crude, below), so
  L/D 36.09 meant 2120 kmol/h of reflux, 1.74 times D-008's. The spec is now L/D 20.76, which is
  D-008's L = 1219.6 kmol/h on the run's F = 4065.2 kmol/h and D (ASSUMED, D-008). With L/D 36.09
  the first run gave 21.95 MW condenser and 27.08 MW reboiler duty; all other results were the
  same (the shortcut's split is fixed by the keys and their recoveries, not by the reflux).

Results against the balance script (script = `cheme run scripts/loop_balance.py`, approach
10 K; deviation = simulated / script - 1):

| quantity | script (D-006) | DWSIM run | deviation | main reason |
|---|---|---|---|---|
| R-101 extent MEOH_CO, kmol/h | 3267.5 | 3259.2 | -0.3 % | DWSIM's own formation data and kij in the equilibrium, vs ATcT/CRC and kij 0 (`sim-formation-data`: 204 kW of the reaction heat, within the 730 kW data tolerance) |
| R-101 extent WGS, kmol/h | -783.4 | -771.3 | -1.5 % | as above, and less CO2 in the loop |
| S4 circulator suction, kmol/h (kg/h) | 58533 (607896) | 59670 (596729) | +1.9 % (-1.8 %) | lighter loop gas: CO2 0.050 vs 0.057, H2 0.628 vs 0.619 |
| S7 converter effluent, CH3OH mole fraction | 0.0690 | 0.0675 | -2.2 % | larger, lighter loop at the same make-up |
| S10 HP separator gas, kg/h | 486990 | 475578 | -2.3 % | as S4 |
| S11 purge, kg/h | 10615 | 10366 | -2.3 % | fixed purge fraction (D-007) of S10 |
| recycle ratio S12/S3, molar | 4.00 | 4.10 | +2.4 % | the D-007 purge fraction is held, not the ratio |
| S13 crude, kg/h; its CO2 mole fraction | 120906; 0.0095 | 121153; 0.0144 | +0.2 %; +51 % | DWSIM's PR kij dissolve more CO2 in methanol-water at 7500 kPa(a) than thermo's ChemSep kij |
| S14 LP flash gas, kg/h | 1429 | 1250 | -12.5 % | less CH4 (0.32 vs 0.40) and more CO2 retained in the liquid at 600 kPa(a) |
| S16 topping off-gas, kg/h | 1260 | 2337 | +85.5 % | the extra dissolved CO2 leaves here (CO2 0.72 vs 0.63); its methanol fraction 0.2257 is the shortcut's key spec taken from the script (D-013), not a prediction |
| S17 stabilised methanol, kg/h | 118217 | 117566 | -0.6 % | |
| S18 product, kg/h (t/d) | 104167 (2500) | 103734 (2490) | -0.4 % | make-up S1 fixed at the script's value; slightly more methanol lost to S14/S16. The flowsheet carries the simulated value |
| S19 bottoms water, kg/h | 14051 | 13832 | -1.6 % | less reverse shift, less water made |
| make-up CO + CO2 carbon to product | 95.7 % | 95.3 % | -0.4 pt | |
| Q1 K-101 power, kW | 14124 | 14129 | +0.0 % | |
| Q2 E-101 duty, kW | 14517 | 14518 | +0.0 % | |
| Q3 K-102 power, kW | 4716 | 4818 | +2.2 % | molar loop flow +1.9 % |
| E-102 duty, kW (internal) | 96309 | 97869 | +1.6 % | loop flow; S8 372.3 K vs 372.7 K |
| Q4 R-101 heat to MP steam, kW | 65686 | 65356 | -0.5 % | extents; both on a formation basis with PR departures |
| Q5 E-103 duty, kW | 57197 | 57550 | +0.6 % | |
| Q6 C-201 reboiler, kW | 18989 | 18008 | -5.2 % | shortcut with DWSIM's PR enthalpies; the same reflux L |
| Q7 C-201 condenser, kW | 13402 | 12879 | -3.9 % | as Q6 |
| Q8 C-202 reboiler, kW | 87409 | 83151 | -4.9 % | PR methanol-water enthalpies and the shortcut's balance (DWSIM kij vs ChemSep) |
| Q9 C-202 condenser, kW | 91853 | 84496 | -8.0 % | the script includes subcooling the product to 313.15 K, the simulated condenser stops at the bubble point (no product cooler step); and the same PR enthalpy and balance difference as Q8 (script Q9 - Q8 = 4.4 MW, run 1.3 MW) |

Kept against the simulation (`sim-deviation` warnings, not silenced):
- S16 temperature: DWSIM's shortcut reports 69.5 K for the partial condenser, which is not
  physical (a vapour with 23 % methanol at 150 kPa(a) has its dew point near 313 K; methanol's
  vapour pressure there is about 35 kPa). Why the shortcut prints 69 K is not known. S16 keeps
  D-008's 313.15 K. The condenser
  duty follows the reflux (about 1220 kmol/h of methanol condensed) and is plausible, but it is a
  shortcut duty and only a rigorous column with a partial condenser can confirm it. In the core
  route that needs a third outlet (vapour, liquid distillate, bottoms), i.e. a flowsheet change.
- S18 temperature and pressure (only these; its flow and composition are simulated): the product
  leaves the shortcut at its bubble point at 110 kPa(a) (339.8 K); the flowsheet's 313.15 K /
  300 kPa(a) needs a product cooler and pump step that the flowsheet does not have (D-013).
  Consequence: Q9 is the C-202 condenser duty only (titled so), and the product cooling duty
  from 339.8 to 313.15 K is in no energy stream until that step exists. A hand estimate, about
  2 MW to cooling water (103.7 t/h, liquid cp about 2.6 kJ/(kg K) ASSUMED, 26.7 K), is not a
  flowsheet value. E-203 in `equipment/equipment-list.yaml` remains the condenser and product
  cooler.

Other findings of the run:
- `sim-utility-level` (warning; `predictive.exchangers` fails): R-101's MPS (503.21 K
  saturation at 2800 kPa(a), min approach 10 K; the run record prints the 503.40 K the flowsheet
  carried before the correction of 2026-11-19, which does not change the finding) "cannot cool it", because the converter feed
  enters at 498.15 K (D-003), below the steam temperature. In a boiling-water converter the
  feed is heated in the tubes by the reaction, so the check is conservative for a cooled reactor,
  but the D-003 pair (inlet 498.15 K, steam 2800 kPa(a)) does not hold a 10 K approach over the
  whole tube. Not changed; open for review (raise the inlet, lower the steam pressure, or accept
  the inlet zone).
- C-201's shortcut reports a negative minimum reflux (-0.11) and 2.5 stages: with all dissolved
  gases lighter than the light key CO2 and water heavier than methanol, Underwood gives no usable
  number; C-201 needs a rigorous column. C-202: minimum reflux 0.725 (D-008's 1.5 is 2.07 times
  it), minimum stages 17.0, 27.3 theoretical stages at reflux 1.5: the first numbers of a rigorous
  column.
- V-102 duty 6.1 kW at the script's let-down temperature 315.10 K: the isenthalpic let-down of
  D-008 and DWSIM agree to about 6 kW on a 121 t/h stream. The 315.10 K of S14/S15 is that input
  spec (D-013), written back by simulate as `origin: simulated`; it is not a DWSIM prediction.
- E-102: least approach 30 K, no min_approach declared (info); S7 condenses partly in E-102, so
  its internal approach is not checked (`sim-exchanger-zones`, info).
- `cheme validate` warns that S16's simulated mole fractions add up to 1.0000254 and S18's to
  1.0000012 (BFD/PFD composition check, tolerance 1e-6): DWSIM's shortcut distillates are not
  normalised and simulate writes them as they come. Left as is (a generated value); a core question.

Property package qualification: the run is **not qualified**. Peng-Robinson with DWSIM's
interaction parameters is a recorded substitution (D-013) for the PSRK / MHV2 models the
selection recommends; core's `thermodynamics/methods.yml` benchmarks DWSIM's PR only for
nitrogen, oxygen and argon and DWSIM's NRTL only for ethanol-water bubble points at 101.3 kPa.
Nothing in this flowsheet (syngas with methanol and water at 7500-8150 kPa(a); methanol-water
at 110-600 kPa(a)) is inside a benchmarked claim, so `predictive.property-regime` fails (core
#315). The agreement with the script (both PR, different kij and implementations) shows that
the two calculations are consistent, not that either is accurate: CO2 solubility in the crude,
the LP flash and the column duties differ by 4 to 85 % and remain the weak spots (I-06).
`cheme maturity` after the run: `predictive.run-record`, `current`, `converged`, `solver`,
`coverage`, `balances`, `model-basis`, `property-package`, `energy-closure` and `formation-data`
ok; `predictive.property-regime` and `predictive.exchangers` fail; the calculation maturity stays
none because `sourced.boundary` fails (S1 ASSUMED, I-01).
Reason: D-006 asked for an independent check of the script's separator, column and duty values;
the simulation is that check, and holding both sets of numbers would leave the flowsheet with
values that contradict its own run record.
Rejected: keeping the script's values as `assumed` (every one would stay a `sim-deviation`
against the run); a rigorous C-201 now (needs a third column outlet, a PFD change for review);
changing V-102 or S18's temperature and pressure to match the run (D-013's open let-down valve
and product cooler/pump questions stand).
Follow-up (done in the lists-sync of 2026-11-19): the notes of `equipment/equipment-list.yaml`
carry these values (K-102, E-102, R-101, V-101, C-201, C-202, E-202, E-203, E-204). FG-116 had
been sized DN125 for the script's 1260 kg/h of off-gas; the simulated 2337 kg/h (1.9 times the
flow; ideal gas at 313 K and 150 kPa(a) with S16's composition, about 2.3 kg/m3) gives about
23 m/s in DN125, above D-011's 20 m/s, so FG-116 is DN150 (about 16 m/s) in the line list and on
P-04 (scripts/draft_P-04.py). The other PFD lines keep their first-pass DN: their simulated
flows are lower than the script's or within about 2 % of them (the loop's molar flow +1.9 %),
not re-checked line by line.

## D-015 Preliminary gate-to-gate LCI, functional unit and exergy allocation (2026-11-01)

See D-028 for the current Atlas links.
Numbered D-015 because PR #286 takes D-013 and D-014 here. The exergy values and the dataset
were regenerated on the simulated streams of D-014 when #286 merged main (the first values,
on the script's streams: MEOH 94.81 %, MPS 3.72 %, FUELGAS 1.47 %; fuel gas 13481.9 kJ/kg).
Updated 2026-12-26 (#2077) on the rerun streams of D-026: the fuel gas holds more CH4 and H2 and
less CO2, so its exergy is 16490.5 kJ/kg (9067.7 on D-014's streams, which gave MEOH 94.95 %, MPS
3.72 %, FUELGAS 1.33 %); MEOH and MPS keep their values per kg and kWh. Its H2 is uncertain (I-17).
Decision: `lca/lca.yaml` with functional unit 1 kg of Grade AA methanol (product MEOH, S18) at the
gate, boundary gate-to-gate as D-001 (no reforming, no storage). Every foreground exchange comes
from the balanced flowsheet: feeds SYNGAS, POWER, LPS; products MEOH, MPS, PURGE, FUELGAS, WW and
heat to CW. Backgrounds are `missing:` in the study, so its result is a gap list, not a footprint.
Allocation: **exergy** among three co-products, MEOH 94.23 %, MPS 3.75 %, FUELGAS 2.01 %
(`scripts/allocation_exergy.py`, values in `lca/lca.yaml`): standard chemical exergies from
Szargut, Morris and Steward (1988), steam from IAPWS-95 through CoolProp (section 4).
Purge (I-09, decided by the owner's delegate, the main session, 2026-11-01): **PURGE is not a
co-product.** It returns to the plant's own reformer fuel, back upstream of feed:SYNGAS, and leaves
for no third party, so allocating to it would move burden off methanol with nothing receiving it.
In `lca/lca.yaml` it is `free: true`: the exchange stays in the dataset with its amount (mass and
carbon balances keep it) and carries no burden and no credit. Its fuel credit belongs in the future
feed:SYNGAS link, as less fired fuel in the reformer section.
Alternatives: `none` (unallocated) is computed in `allocation.compare`; exergy with the purge as a
co-product (MEOH 81.86 %, PURGE 13.13 %, MPS 3.26 %, FUELGAS 1.75 %) is printed by the script and
stated in `allocation.source`, because core's comparison only computes the listed co-products.
Reason: docs/system-model.md section 2 makes exported steam and fuels co-products, allocated by
energy or exergy and never credited. FUELGAS goes to fuel (D-001), so it is not waste, and MPS is
exported from this boundary. Exergy is the one basis common to the three: LHV gives
steam nothing (hierarchy step 2 then sends it to step 3), and the WBCSD rule of step 3 needs every
co-product in kg and sourced prices (MPS is in kWh; no prices at concept). This is not the
curated `physical-exergy` case (the products are not from one separation), so it is recorded as
`allocation.deviation`, as hydrogen-1 D-013 and aniline-1 D-013 do.
Rejected: treating purge and fuel gas as wastes to thermal treatment (ethanol-1, aniline-1 do so
for their off-gases): both have a named fuel use. Rejected: the purge as a co-product (above).
Rejected: system expansion (a substitution variant only).
Two exergy values stand on product:MPS in `lca/dataset.yaml`, each with its own source: the
allocation uses 1394.0 kJ per kWh of heat (saturated vapour from boiler feed water, the script);
the exchange's `properties` carry core's generated Carnot value, 1467.0 (isothermal heat at the
saturation temperature), which the study's value overrides and which cannot be set from here. The
script checks its value against Carnot and the vapour density.
Assumptions: boiler feed water at 378.15 K for the steam's exergy (ASSUMED, not in the flowsheet);
25 a life (ASSUMED). The exergy values depend on the stream table: `scripts/allocation_exergy.py`
reads the flowsheet, and its printed values must be copied to `lca/lca.yaml` when the streams change.
Consequence to read with the numbers: the plant has no fired equipment and releases nothing inside
the boundary. The carbon of purge and fuel gas is burnt outside it, so no direct CO2 appears here,
and the MPS raised is not netted against the LP steam imported (D-009).
Mappings for the Atlas (`lca/mappings.yaml`): feed:LPS to `steam-heat` (heat in kWh, as urea-1 and
others) and product:WW to `wastewater`. feed:POWER and product:CW follow their registry slugs.
feed:SYNGAS stays a listed gap: no library entry is this gas. Its chemistry entries (H2, CO, CO2,
CH4) carry no `inventory_key`, because the build would resolve the whole gas through the last
slug, and a future `methane` entry would link it silently. In `process.yaml` product:MPS and
product:FUELGAS lost their `inventory_key` too: the slug offered
the steam to other processes as an Atlas supply, which displaced their links and raised warnings
that fail `--strict` (as aniline-1 D-013 records), and named the fuel gas "Carbon dioxide".

## D-016 First P&IDs: sheet split, added equipment, lines and their sizes (2026-11-05)
Decision: five P&ID sheets, one per section of the PFD, drawn with the authoring API
(`scripts/draft_P-0n.py` with `scripts/pid_common.py`) and hand-maintained from now on (no
`generator:` in `plant.yaml`; the scripts are provenance only, as hda-1 D-025):
P-01 make-up gas compression (V-103, K-101, E-101; steps K101, E101); P-02 synthesis loop and
converter (K-102, E-102, R-101, V-104; M101, K102, E102, R101); P-03 HP separator, purge and
let-down (E-103, V-101, V-102; E103, V101, SPL, V102); P-04 topping column (C-201, E-201,
V-201, P-201A/B, E-202, P-202A/B; C201); P-05 refining column and product (C-202, E-203,
V-202, P-203A/B, E-204, P-204A/B; C202). Utilities (cooling water, LP and MP steam, BFW,
condensate, flare, fuel gas, closed drain) end at off-page connectors named after their header;
no utility sheet is drawn in this first issue.
Added equipment (12 items, 14 -> 26): suction knock-out drum V-103 (D-017), converter steam drum
V-104 (D-018), reflux drums V-201, V-202 and the pumps P-201A/B (topping reflux), P-202A/B
(topping bottoms to C-202: the pump D-008 left open), P-203A/B (refining reflux and product),
P-204A/B (bottoms water), each pair one duty and one installed spare (D-020). Design conditions by
the D-012 rule, ASSUMED; no item is sized.
Lines: numbers n30 and up are new lines on sheet P-0n. The drafting API continues a line's run
through a tee and an off-page connector continues the same line, so the PFD lines of the loop
gas are merged: SG-112 (S12) and SG-104 (S4) are now part of SG-110 (V-101 -> purge take-off ->
P-02 -> make-up joins -> K-102), as hda-1 merged PG-105 into HG-115. CM-117, ME-118 and WW-119
now start at their pumps. New lines are sized by the D-011 velocities on the flows and duties of
`process/flowsheet.yaml` (method in each line's note): cooling water at 10 K rise and 1.5 m/s,
steam at 20 m/s (LP) and 15 m/s (MP), reflux and pump suction one size above the discharge,
anti-surge and spillback lines at 70 % of the machine flow (ASSUMED surge margin), the E-102
bypass at 20 % of the loop flow, reboiler circulation at about 4 times the vapour. Relief, drain,
vent and blowdown sizes are placeholders until the relief study. All new DN ASSUMED.
Reason: a PFD section per sheet keeps each sheet readable at A3 with the equipment, tags and
nozzles clear; the merge keeps every off-page connector on the line it continues
(`cheme.offpage-mismatch`).
Rejected: one sheet per block (SYN on one sheet would put two compressors, three exchangers,
the converter, the steam system and two drums on one A3); a utility sheet now (the headers are
outside the boundary, D-001).
Drawing: flow left to right, inflows on the left edge, outflows on the right edge, utilities and
relief on the top and bottom edges; the drawing-clean gate passes with no finding and no accepted
crossing. Every sheet's notes name the decisions behind it.
Title blocks: project methanol-1 (`project:` in `plant.yaml`), plant section = the sheet's
narrative section, created by "Process engineering"; no client or site is chosen (design basis,
D-001), so both read "Client (ASSUMED)" and "Generic site (ASSUMED)", as asu-1 does.

## D-017 Make-up compression: control, protection and relief (2026-11-05)
Decision: K-101 takes all the gas the front end delivers: PIC-102 holds the suction pressure on
the speed of an electric variable-speed drive (ASSUMED; a steam turbine on the converter's MP
steam is the usual alternative, D-009). Anti-surge UIC-104 on FT-103 (suction flow), PT-105
(discharge) and the PIC-102 transmitter recycles through UV-104 (fail open) from after the
aftercooler E-101 back to the suction downstream of V-103, so the recycled gas is cool; the check
valve CV-103 is downstream of the anti-surge take-off. A suction knock-out drum V-103 is added
although the make-up gas is dry by D-004: a front-end upset or condensate carry-over is the case;
LZ-109 (level high-high) closes the battery-limit shutdown valve XV-110 and stops K-101 (C&E
I-101). PSV-111 on the K-101 discharge upstream of CV-103 (blocked outlet, settle-out); PSV-112 on
the E-101 cooling water side (tube rupture: 82 barg gas side against a 6 barg CW side, ASSUMED),
both to the HP flare header; PSV-115 on V-103 for the suction side, PIC-102 cascaded onto the
drive's speed controller SIC-113 and a dedicated anti-surge suction transmitter PT-114 (D-022).
Reason: control-loops guidance (a dynamic machine on speed, anti-surge with a cooled recycle);
the check valve upstream of the loop means the loop PSV-302 does not cover the K-101 discharge.
Rejected: suction throttling (losses on a 14 MW machine); a recycle returned upstream of V-103
(would put the recycle loop round the drum and a crossing on P-01, and the cooled recycle is dry).
Open: the surge map and the anti-surge algorithm, and whether UIC-104 is in the vendor package;
machine protection (vibration, axial position, lube oil, seals) is the package's.

## D-018 Synthesis loop and converter: control, steam system and trips (2026-11-05)
Decision: K-102 spillback UIC-203 / UV-203 (fail open) from the discharge ahead of the check valve
CV-105 to the suction, uncooled: the circulator's rise is about 10 K (S4 -> S5), so a short
spillback is acceptable (ASSUMED; a long turndown may need a cooled recycle). Converter inlet
temperature TIC-205 on a cold bypass TV-205 (fail open) round E-102, which keeps the full loop flow
through the converter. The R-101 shell runs on natural circulation with a steam drum V-104
(added, riser SW-232 and downcomer BW-233 drawn as one line each for their sets; the riser enters
the drum head above the normal liquid level, only the downcomer leaves from the drum bottom; BFW,
MP steam and PSV-208 are on the drum top, review of PR #367): PIC-207 holds the
drum pressure on the MP steam valve PV-207 (fail open, ASSUMED) and so the boiling temperature and
the converter temperature (D-003); LIC-209 feeds BFW on LV-209 (fail open: dry-out is worse than
overfilling), single element in this issue and three-element at basic engineering; continuous
blowdown on HV-237; PSV-208 on the drum to atmosphere. Trips: TZ-210 (converter outlet high-high,
I-201) and LZ-211 (drum level low-low, I-202) close XV-110 and stop K-101; K-102 keeps circulating
to carry the heat away.
Reason: in a boiling-water converter the shell's saturation temperature sets the reaction
temperature; the bypass is the usual handle on a process-process exchanger (control-loops).
Rejected: a cascade from TI-206 onto PIC-207 now (an option for basic engineering); a converter
temperature trip that depressures the loop (a question for the HAZOP, D-021).
Open: an R-101 tube leak puts synthesis gas into the steam system (relief study); catalyst-tube
temperatures; the K-102 trip to K-101 interlock (D-021).

## D-019 Loop pressure, purge, let-down and relief of the HP loop (2026-11-05)
Decision: PIC-308 holds the loop pressure at the V-101 gas outlet and sets the purge FIC-303 /
FV-303 (fail closed) in cascade; AI-305 (H2, CO, CO2, CH4) shows the inerts and the stoichiometric
number so the operator may purge on inerts instead (D-007, I-08). The crude let-down LIC-307 /
LV-307 (fail closed) is backed by LZ-306 (low-low, separate tap) closing XV-306 (I-301) against
gas blow-by into V-102; V-102 pressure PIC-309 on the flash gas (PV-309 fail open) and level
LIC-310 to C-201 (LV-310 fail closed). Relief: the loop has no isolation valve from the K-102
check valve to V-101, so one PSV-302 on V-101 (set at the loop design pressure 89 barg, ASSUMED)
protects the K-102 discharge, E-102, the R-101 tubes, E-103 and V-101; PSV-312 on the E-103
cooling water side (tube rupture); PSV-311 on V-102 for the blow-by case, which may instead raise
the V-102 design pressure. Manual loop depressuring HS-304 / XV-304 (fail open) to the flare
header through FL-332, into which PSV-302 also discharges.
Reason: with the make-up rate set by the front end (D-017) the purge is the loop's free outlet;
a level seal with an independent shutdown valve is the usual protection of a let-down
(pid-design-instrumentation: trip and control do not share sensor or final element).
Rejected: a block valve at the V-101 gas outlet (it would need its own PSV); purging on a fixed
flow.
Open: depressuring rate and restriction orifice, the blow-by load, the simultaneous flare load on
air failure (D-021).

## D-020 Column control, reflux drums and pumps (2026-11-05)
Decision: topping column C-201 with a partial condenser E-201 and reflux drum V-201: the off-gas
leaves V-201 on PIC-404 / PV-404 (column pressure, fail open); LIC-405 returns all condensed
liquid as reflux (no liquid distillate, D-008; LV-405 fail open); TIC-402 on a column temperature
moves the LP steam TV-402 (fail closed); LIC-408 sends the bottoms through P-202A/B (the pump D-008
left open) on LV-408 (fail closed) to C-202. Refining column C-202 with a total condenser E-203
(which also subcools the product, D-008) and reflux drum V-202 vented to the LP flare header (D-022) on
PIC-504 / PV-504; the reflux (156 t/h) is on the drum level LIC-505 / LV-505 and the product
(104 t/h, the smaller branch) on flow FIC-507 / FV-507, taken off the reflux pump discharge;
AI-509 (water) for Grade AA; TIC-502 / TV-502 on a stripping-section temperature; LIC-508 sends the
bottoms water through P-204A/B on LV-508. Both reboilers are thermosyphons on LP steam with a
steam trap standing for a condensate pot. Every pump has an installed spare with suction gate valve
and strainer, discharge check and gate valve. LZ-411 and LZ-511 (drum level low-low) stop the reflux
pumps (I-401, I-501). PSV-413 and PSV-513 protect each column with its drum (no isolation valve
between them).
Reason: control-loops guidance: flow control on the smaller branch of a split, level on the other;
a partial condenser holds its pressure on the non-condensable off-gas.
Rejected: product on level and reflux on flow in C-202 (the larger branch on flow); a separate
product cooler (E-203 subcools, D-008).
Open: control tray locations and set points (rigorous columns, D-008); the pressure control of a
total condenser (nitrogen split range, hot-vapour bypass or flooded condenser); pump minimum-flow
protection (with the pump vendor: the reflux flows are large); the fusel-oil side draw (I-04);
cooling of the bottoms water (394 K at the battery limit); the refining column's cooling water
failure relief load (about 84 MW of vapour).

## D-021 Control philosophy, loops, trips and their basis (2026-11-05)
Decision: the control records are drafted for the first P&IDs: `control/philosophy.md`
(objectives OBJ-1..OBJ-6, failures F-AIR, F-POWER, F-CW, F-BFW, F-K102), `process/narrative.md`
(sections CMP, SYN, SEP, TOP, REF), `control/loops.yaml` (21 loops), `control/cause-effect.yaml`
(I-101, I-102, I-201, I-202, I-301, I-302, I-401, I-501; I-102 and I-302 added in D-022),
`control/instrument-list.yaml` (50 functions) and `piping/special-items.yaml` (9 PSVs; PSV-115
added in D-022). The counts are those of 2026-11-19, after D-022. Set points that are design-case pressures and temperatures
name their stream; levels 50 % of range and surge margins 10 % are ASSUMED; the two column
temperatures are unresolved. Fail positions: closed for feed, let-down, product, purge and steam
valves; open for anti-surge, vents, refluxes, BFW, the converter bypass, the steam drum pressure
valve and the depressuring valve, all ASSUMED for the HAZOP to confirm. Trip delays (2-5 s),
latching and manual reset ASSUMED; trip setpoints, voting and SIL are left to the HAZOP / LOPA.
The trips act on shutdown valves (XV) and machine stops only, never on a control valve; the speed
loop PIC-102 shares K-101 with I-101, I-201 and I-202 (`cheme.control-shared-element`, info: a
machine stop is the trip's final element by design; the HAZOP judges independence).
Reason: the P&IDs need their loops, fail positions and trips to be reviewable; the skills
control-loops, control-narrative and control-safeguarding-and-interlocks ask for this register
before a HAZOP.
Open: start-up, shutdown and abnormal sequences (`control/sequences.yaml` holds only the K-101
start-up SEQ-K101-START, added in D-022; the others are not written); the K-102 trip to
K-101 / XV-110 interlock; depressuring on I-201; a plant-wide air failure opens XV-304 and all vents
at once (a simultaneous flare load for the relief study).

## D-022 Protection added and deferred after the engineering review of PR #367 (2026-11-05)
Decision, item by item (the independent review of PR #367; each item is either drawn now or
deferred here with its reason and an open input):
1. **K-101 suction side relief** (high): the suction side (V-103, SG-130, K-101 suction, 28 barg)
   is tied to the 74.5 barg discharge through the fail-open UV-104 and CV-103 leak-back on a K-101
   trip. PSV-115 on V-103 to the HP flare header is added (P-01, FL-136), set 28 barg ASSUMED.
   Its cases: settle-out of the K-101 discharge volume through UV-104; leak-back from the loop,
   which the whole loop inventory at about 74.5 barg would feed; fire. Choice (round 3 of the
   review): a discharge shutdown valve XV-116 on SG-103 downstream of CV-103 closes on every K-101
   stop (US-116), the usual practice, so the loop inventory is isolated and PSV-115 is sized for
   the settle-out of the discharge volume plus the seat leakage of CV-103 and XV-116 in series,
   not for an open leak-back path. Round 4: the C&E trips (I-101, I-201, I-202, I-302) are not the
   only way K-101 stops: a package machine trip, a power failure and an operator stop would have
   left XV-116 open and CV-103 alone against the loop. The K-101 run status YS-117 from the drive
   package now closes XV-116 on any stop (C&E I-102), fail-safe (energised while running, a lost
   signal or power reads as stopped; XV-116 de-energise to close; ASSUMED, contact type with the
   drive vendor); that is what keeps the sizing basis true, rather than sizing PSV-115 for the
   open leak-back of the whole loop. Whether designing the suction
   side for the settle-out pressure is the better answer depends on the vendor's settle-out
   calculation (I-10).
   Round 5: with XV-110 left open on those stops the suction side was the dead end of the front
   end (no outlet, the front end still feeding it at up to its own maximum pressure) and SG-101,
   which has no check valve, let settle-out gas flow back to the battery limit; neither was a
   PSV-115 case. I-102 now closes XV-110 as well, so every K-101 stop closes both XV-110 and
   XV-116, as the C&E trips already did; the settle-out case is then the one with XV-110 closed,
   and the front end against the stopped K-101 becomes PSV-115's case (3): the seat leakage of
   XV-110 at the front end's maximum pressure, and, while XV-110 is open with K-101 standing
   (pressuring the suction side for a start, or XV-110 failing to close), the front end's flow
   into the dead-ended suction side. That is a case only if the front end's maximum pressure at
   the battery limit (its relief set or shut-in pressure, outside the boundary) exceeds the
   28 barg of V-103; it is not known (I-15), so the conservative reading is kept open rather
   than assumed away. YS-117 is now the K-101 run status from its own speed pick-up on the
   machine (instrument nozzle N4) together with the drive's run contact, either reading stopped
   (ASSUMED). The I-102 cause is the stop itself (running to not running), so the trip is reset
   with K-101 standing; XV-116 then opens only with YS-117 reading running (start-up permissive
   in US-116). Every start therefore runs against the closed XV-116: the start-up sequence
   SEQ-K101-START (`control/sequences.yaml`, the first written sequence) asks for UV-104 fully
   open, starts K-101 on full recycle and opens XV-116 once the discharge pressure is above the
   loop pressure; a start with UV-104 not open is named in PSV-111's case.
   Round 6: the round-5 sequence opened XV-110 first, with K-101 standing, to pressure the
   suction side. After a stop the suction side is normally at the settle-out pressure, above the
   front end's 2600 kPa(a) (up to the 28 barg PSV-115 set, I-10; a stop can also leave it at or
   below the front end's, round 7 below), so that step sent settle-out gas back
   through SG-101; and because the I-102 cause is a change from running to not running, a failed
   start before YS-117 read running did not trip I-102 and left XV-110 open with K-101 standing
   until the sequence timed out. The order is changed instead of adding a depressuring path or a
   trip (no new equipment): with XV-110 and XV-116 closed and the suction side at or above the
   front-end pressure (permissive), K-101 starts on full recycle at the suction side's own
   pressure (S1), XV-116 opens with K-101 running (S2), and XV-110 opens once K-101 has drawn
   the suction pressure down to the front end's (S3), so the gas only flows forward and XV-110
   and XV-116 are open only after YS-117 has read running, when every stop trips I-102. Starting
   at the settle-out pressure is ASSUMED (the usual design case of a centrifugal compressor's
   start; with the vendors, I-10); the front-end pressure compared in the PIC-102 permissive and
   in S2's completion (round 7) is the battery-limit
   pressure reported over the interface, not measured on P-01 (ASSUMED, I-15). Round 7: S2
   completes only once XV-116 is open and PIC-102 is at or below the front-end pressure, so its
   10 min timeout (ASSUMED) bounds the drawdown too, the fully open UV-104 keeping K-101 out of
   surge meanwhile; S3 only opens XV-110 (5 min, ASSUMED). XV-110 open with K-101 standing is
   left for the suction-side pressuring procedure, not written (D-021), and for XV-110 failing
   to close: PSV-115 case (3), I-15. The procedure is needed for the first pressuring after
   maintenance and also before an ordinary restart whenever the suction side has fallen below
   the front-end pressure, which the PIC-102 permissive then refuses: over a longer stop the
   closed XV-110's seat leakage (SG-101 has no check valve) moves it toward the battery-limit
   pressure and seal leakage can take it below. A PSV-115 lift can leave it below only if
   PSV-115 reseats below the front-end pressure (about 25.0 barg against its 28 barg set), that
   is with a blowdown above about 10.7 %; the blowdown is not recorded (ASSUMED open, with the
   PSV-115 data, I-15).
   The gas then flows forward; PSV-115's sizing is unchanged, case (3) being bounded by I-15
   however often it occurs.
2. **V-101 high-high level** (high): LZ-313, own tap, stops K-102 and with it K-101 and XV-110
   (C&E I-302): the loop must not keep receiving make-up gas without circulation. LIC-307's high
   alarm stays the operator warning.
3. **Column vacuum** (high): the column pressure loops have no gas make-up (the vents only release
   gas, and their check valves stop any back-flow), so a loss of reboiler heat with the condensers
   running pulls a vacuum. Designed for full vacuum (ASSUMED; the usual answer for carbon-steel
   columns at 5 barg, cheaper than a vacuum relief on a large column): C-201, E-201 (process side),
   V-201, C-202, E-203 (process side), V-202; the reboilers E-202 and E-204 on both sides (the
   process side is open to the sump without isolation; the LP steam side condenses to vacuum when
   TV-402 / TV-502 close, which is the F-HEAT trigger itself and happens on air failure, both valves
   failing closed; round 4: once the steam side is below the condensate header pressure the traps
   ST-439 / ST-542 cannot discharge, and the check valves CV-439 / CV-542 drawn on the trap
   outlets stop condensate being drawn back from the header, which would flood the steam side
   and give water hammer on restart; round 5: with the steam valve closed only the steam left in
   the steam side condenses, at about 2.4 kg/m3 (LS-438) about 0.3 % of its volume as liquid, so
   that side goes to vacuum but does not flood. It floods in normal operation instead: at low
   load with TV-402 / TV-502 throttled, or a closed valve passing, steam keeps entering below the
   header pressure, the traps stall and condensate backs up over the tubes, taking heating
   surface and making TIC-402 / TIC-502 sluggish (their loop records say so); draining it, by a
   pumping trap or a condensate pot with a pump, and the stall point are open, I-14); and the
   connected overhead, condensate, reflux, reboiler circulation and reboiler steam / condensate
   piping (line list header). Case F-HEAT in the control philosophy. A nitrogen or fuel-gas
   make-up split range with PV-404 / PV-504, or a vacuum breaker on the reboiler steam side, stays
   the basic-engineering alternative.
4. **Flare segregation** (medium): the HP loop (PSV-111, -112, -115, -302, -311, -312, XV-304)
   discharges to an HP flare header, the columns (PSV-413, PSV-513 and the vent PV-504) to an LP
   flare header, so loop gas depressured through XV-304 does not reach the column vent. The LP
   header still receives HP loop gas from PSV-413's blow-by case; the C-202 vent PV-504 (about
   0.1 barg, fail open) is therefore given the check valve CV-532 on VG-532 against back-flow, and
   the off-gas PV-404 the check valve CV-116 on FG-116 against fuel gas drawn back into a column
   under vacuum (with the vents open and the steam closed on air failure, F-AIR). The back
   pressure of the LP header against the 0.1 barg vent and the simultaneous loads are for the
   flare study (I-13).
5. **Steam drum pressure over the catalyst life** (medium): the strategy text is dropped; PIC-207
   stays at the D-003 value inside the 30 barg design of V-104 and the R-101 shell and below
   PSV-208. Raising it needs the end-of-run drum pressure as the design basis (I-11).
6. **V-104 high level** (medium): the independent high alarm LAH is put on LZ-211 (own tap, already
   the low-low trip sensor). A high-high trip closing a BFW shutdown valve is deferred to the
   HAZOP: the consequence is carry-over of boiler water into the MP steam header (an equipment and
   steam-quality consequence, no process-safety one is identified at this stage), and a BFW trip
   valve would itself remove the converter's cooling (I-12). BF-235 has no block valve of its own
   in this issue: the LZ-211 response is to close LV-209 in manual and, failing that, to isolate
   the BFW supply at its header outside the boundary.
7. **P-01 PIC-102 output** (medium): PIC-102 now cascades onto the drive's speed controller SIC-113
   (signal drawn); the anti-surge controller UIC-104 gets its suction pressure from a dedicated
   transmitter PT-114 instead of PIC-102, as anti-surge inputs usually are. SIC-113 is part of the
   drive package: its speed measurement is drawn as a connection to K-101, its output goes to the
   variable-speed drive inside the package (not drawn). Round 4: that connection, K-101's N3, is
   an InstrumentNozzle (the speed pick-up on the casing), not a ProcessNozzle. Round 5: DEXPI
   2.0.1 takes only a nozzle or a piping segment as an instrument's sensing location, not the
   equipment itself, so a nozzle-free association to K-101 cannot be drawn; the instrument
   nozzle is the DEXPI class for an instrument connection on equipment, and YS-117's own speed
   pick-up is the instrument nozzle N4. Core 1.10.0's datasheet draft does not tell instrument
   nozzles from process nozzles: `cheme datasheets draft --tag K-101 --dry-run` lists N3 (and now
   N4) next to N1 and N2, with no line. When the K-101 datasheet is drafted, N3 and N4 are
   entered as the speed pick-ups (instrument connections of the machine vendor), not as
   process connections; keeping them apart in the draft is a change for cheme-as-code.
8. **Line labels** (medium): every line carries its number (and DN where it fits) at least once on
   its sheet; RF-433 and RF-534 show the number only (no room for the DN between the spare pump's
   suction valves).
Low items: the tags of XV-110, UV-104, UV-203, XV-304 and XV-306 are printed; the stale SG-104
references are corrected; the PSV-302 case no longer claims K-101 into a blocked loop (PSV-111 at
82 barg lifts first), and the same stale text is gone from the P-03 note and I-302 (round 3).
Round 4 low items: the check valves credited as protections carry their tags on the sheets
(CV-103 on P-01, CV-116 and CV-439 on P-04, CV-532 and CV-542 on P-05); the P-04 note names
PSV-413's gas blow-by case through V-102 again, the case CV-532 answers (item 4); XV-116 is in
the fail-closed list of F-AIR, where K-101, not stopped by an air failure, runs isolated in full
recycle through the fail-open UV-104, and K-101 against the closed XV-116 without that recycle
is named in PSV-111's case.
Round 5 low items: the V-103 equipment note states the current basis (XV-110 and XV-116 closed on
every K-101 stop); the CMP section of the process narrative lists I-102 and SEQ-K101-START and
describes the isolation; on P-01 YS-117 is drawn on K-101 (N4) and the sheet note names the
operator stop. YS-117's input to US-116 is a C&E cause, like the other trips', and is not drawn as
a signal line: a line from K-101 to US-116 would cross SG-102 and SG-131.
Round 6 low items: on P-01 US-116 is drawn acting on XV-116 only and XV-110 is drawn actuated by
LZ-109 (I-101), so two links of I-102 are not drawn: YS-117 into US-116 and US-116 onto XV-110.
Neither can be drawn without a crossing (YS-117 sits in the area that FL-136, SG-130, SG-102 and
FL-132 close; US-116 in the open area right of the anti-surge riser from T131B and above the level
of the SG-131 run, which joins the lower part of the sheet, where DR-135, running from V-103 to the
bottom edge, separates it from XV-110; wording corrected in round 7), so
they stay C&E links, and the P-01 note, the C&E I-102 notes, the US-116 and YS-117 entries of the
instrument list and the script comment all say so; US-116's entry now gives XV-110's fail position
too (F.C.). The control philosophy body and D-021 no longer say that no sequence is written.
Reason: concept-stage design, each protection either drawn or deferred explicitly with its open
input, for the HAZOP to confirm.

## D-023 Aspen Plus cross-check of the DWSIM model (2026-12-14)
Decision: the design case is solved a second time in Aspen Plus V14 as a cross-check (core ADR
0110), not as the plant's simulator. Every stream value stays the DWSIM run's (D-013, D-014).
- Model: `process/aspen/methanol-1.inp`, drafted by `cheme process aspen-input` from the same
  translated model DWSIM gets (core ADR 0109), and `process/aspen/methanol-1.bkp`, written from
  it by Aspen's batch engine (`aspen methanol-1.inp /mmbackup`), with the user name removed
  from its header. Property method PENG-ROB with the binary parameters of Aspen's EOS-LIT
  databank. C-201 and C-202 are `DSTWU` with design specs on their key recoveries. Drafted, not
  reviewed by an engineer: it is a check on the DWSIM model, and the record names it as such.
- `process/simulation.aspen-plus.yaml` maps the feed S1 into the model and reads back every
  value the design case does not author. `cheme process crosscheck aspen-plus --record` writes
  `process/simulation-run.aspen-plus.json` and `.md` (150 values).
- Result: the loop converged. Shaft powers and the duties of E-101, R-101, E-103 and C-202 agree
  within 1 % of DWSIM. C-201's reboiler is −5 % and its condenser −11 %, and the LP flash gas
  S14 carries 18 % more flow with 0.45 instead of 0.32 CH4 (H2 0.11 instead of 0.24), and C-201's
  off-gas S16 24 % less. The HP flash liquid S13 holds 60 % more CH4 in Aspen (0.0078
  against 0.0048) and half the H2 (0.0016 against 0.0033): the CH4 and H2 interaction parameters with methanol differ between the
  two PR implementations, and the small dissolved amount decides S14 and C-201's light ends.
  C-201 also runs with Aspen's "minimum reflux less than 0, reset to 0.1" (the light ends are
  stripped at any reflux; its L/D of 20.76 is the given one), recorded as a warning.
- Reading: the loop and its duties are robust to the simulator; the dissolved light gases in
  the crude methanol, and with them the fuel-gas streams S14 and S16 and C-201's duties, depend
  on the CH4–methanol and H2–methanol parameters. Before sizing C-201 or the fuel-gas system on
  them, fit those parameters to solubility data (open input I-16).

## D-024 Classification of the Aspen cross-check differences (2026-12-16)
Superseded in part by D-026 (2026-12-26): the reruns with the fitted kij, the revised sizing of C-201 and the fuel-gas lines, and I-16 closed. The numbers below are those of the runs before the fit.
Decision: each difference of the cross-check (D-023) is classified by its source (core ADR 0113), with the value that sizes the equipment until it is settled. Core's cross-check now also lists a fraction of at least 0.001 that differs by more than 25 % of the plant's value (ADR 0113), which lists 6 more values here. methanol-1 is not called final while the first stays open.
- Primary simulator: DWSIM 9.0.5 fills the plant's values. It reruns without a licence, in CI and for any reader, and the plant's specs and decisions were written for it. This is a choice of reproducibility, not a claim that DWSIM is the more accurate of the two (ADR 0113).
- Light gases dissolved in the crude methanol: CH4 in the HP flash liquid S13 +64 % and in the crude S15 +131 %, H2 -49 % and -71 % (S13, S16), the LP flash gas S14 +18 % flow with 0.13 more CH4, C-201's off-gas S16 -24 % flow, and C-201's reboiler -5.3 % and condenser -10.7 %. **Property data**, critical (C-201, the fuel-gas system): the CH4-methanol and H2-methanol parameters (I-16). Settle: fit them to measured solubilities of CH4 and H2 in methanol, as I-16 says (process-library#1923; fitted in D-025, the reruns are #1935). Until then Aspen's result is the working reference, and each unit is sized on the more demanding value: C-201 on DWSIM's (reboiler 18008 kW, condenser 12879 kW), the LP flash gas line on Aspen's S14 (1476 kg/h), the off-gas line on DWSIM's S16 (2337 kg/h).
- CO2 in the crude to C-201, S15 (0.0075 in Aspen against 0.0104, -28 %). **Property data** (the CO2-methanol parameter); it belongs to the first item and is settled with it, from measured CO2 solubility in methanol.
- Water in C-201's off-gas S16 (0.0028 in DWSIM, none in Aspen). **Model choice**: how the two shortcut methods distribute a non-key component. Not critical.

## D-025 PR interaction parameters of CH4, H2 and CO2 with methanol and water (2026-12-23)
Decision: five Peng-Robinson kij, fitted to measured solubilities by `scripts/fit_gas_methanol_kij.py`, go into `process/simulation.yaml` `interaction_parameters` (the data part of I-16, process-library#1923). The recorded DWSIM and Aspen runs, the stream values and the sizing of D-024 are from before them; the reruns are process-library#1935.

| pair | DWSIM's own kij | fitted kij | data | deviation of x, bias / mean absolute / largest | with DWSIM's own kij, bias |
|---|---|---|---|---|---|
| CH4-CH3OH | none (0) | -0.031 | methanol, 23 points, 294-323 K, 1.1-10.1 MPa | -2 / 8 / 14 % | -20 % |
| CH4-H2O | 0.5 | -0.139 | 57 mol% methanol in water, 5 points, 293 K, 4.3-10.3 MPa | 0 / 3 / 4 % | -87 % |
| H2-CH3OH | none (0) | -0.268 | methanol, 21 points, 291-320 K, 0.2-3.4 MPa | 1 / 7 / 16 % | -42 % |
| CO2-CH3OH | 0.022 | 0.053 | methanol, 180 points, 293-323 K, 0.1-3.2 MPa | -2 / 7 / 52 % | 27 % |
| CO2-H2O | -0.12155 | 0.126 | 75-95 mol% methanol in water, 24 points, 298-314 K, 0.07-3.1 MPa | 1 / 8 / 19 % | 71 % |

- Method: DWSIM's PR and critical constants (the script and DWSIM 9.0.5 flashes agree within 0.03 % in x). One constant per pair, every isotherm of a paper with the same weight; the methanol pairs first, then the water pairs with those held. The last column is the bias with all of DWSIM's own kij.
- Why the water pairs too: the crude's solvent is 81 mol% methanol and 19 mol% water. With only the methanol pairs replaced, DWSIM's CH4-H2O 0.5 would give 0.0061 CH4 in it at 313 K and 1.9 MPa CH4, against 0.0113 with -0.139. The two water values are for solvents with at least 50 mol% methanol: at 50 mol% CO2 is already 36 % low, and they must not be used for gases in water.
- Data left out: Wise et al. (2016) below 4 MPa (8 points). Their x/P more than doubles from 4 to 0.5 MPa, where Henry's law needs it nearly constant. With them the CH4-H2O kij would be -0.221. Schuler et al. (2012, CO2 at atmospheric pressure): the mixtures have at most 31 mol% methanol, and the solubilities fall towards 0 near the solvent's boiling point. Kruger et al. (2012, H2 by NMR): a single point.
- Checks on data not fitted: H2 in methanol at 298 K, 4.9 and 9.3 MPa (Krichevskii and Efremova, 1951) +4 and +3 %; CH4 in 38 mol% methanol, 5.3-8.5 MPa (Frost et al., 2014) -2 % at 299 K and +19 % at 313 K; CH4 in methanol at 0.1 MPa (IUPAC evaluation) +9 % at 298 K and +17 % at 308 K.
- Weak points: CH4-H2O rests on one isotherm of one paper, 20 K below V-101, and the checks above say the CH4 at 313 K comes out too high rather than too low. No measured H2 solubility in methanol-water was found (NIST ThermoML archive to 2020, IUPAC volume 5/6), so H2-H2O stays at DWSIM's 0; a kij of -0.6 there would give 22 % more H2 in the crude. The best H2-CH3OH kij rises with temperature (-0.29 at 291 K, -0.20 at 320 K) and so does CO2-CH3OH (about 0.05 at 298 K, 0.05-0.08 at 323 K). The largest CO2 deviation (52 %) is one point of Hamada et al. (2012).
- Expected effect: one DWSIM flash of the recorded S9 at V-101 (313.15 K, 7500 kPa(a)), not a rerun of the loop, gives in S13 CH4 0.0103 (recorded 0.0048, Aspen 0.0078), H2 0.0053 (0.0033, Aspen 0.0016) and CO2 0.0084 (0.0144). For H2 the measurements lie above both simulators, so Aspen's result is no longer the better reference for it that D-024 took it for.
- For #1935: until the rerun, `cheme validate` reports the simulated values and the run record as stale; that is meant. `cheme process simulate --check` (writes nothing) converges with the five kij, but C-201's reboiler falls to 12280 kW and its condenser to 6939 kW (18008 and 12879 kW recorded). Much of that is no saving: less CO2 goes overhead, and C-201's reflux is given as L/D 20.76, translated from D-008's L/F at the recorded distillate. Translate it again before the duties are used.

## D-026 DWSIM and Aspen reruns with the fitted kij; sizing of C-201 and the fuel-gas lines (2026-12-26)
Decision: both models were rerun with the kij of D-025 (process-library#1935); the stream values of `process/flowsheet.yaml` and `process/simulation-run.json` are DWSIM's rerun, the cross-check `process/simulation-run.aspen-plus.json` and `.md` is Aspen Plus V14's. The sizing of D-024 is revised on the more demanding of the two results (ADR 0113). I-16 is closed; the H2 residual is open input I-17.
- Reruns: `cheme process simulate --fill` (DWSIM 9.0.5), then `cheme process aspen-input` redrafted `process/aspen/methanol-1.inp`, which now carries the five kij as `PROP-DATA PRKBV-1` (ADR 0113); the batch engine converged it (`aspen methanol-1.inp /mmbackup`, component aliases CO, H2, CH4O, CO2, H2O, CH4, N2 as before) and wrote `methanol-1.bkp` (input only, `USER ""`). The record has 150 values.
- C-201's reflux is re-translated (as D-025 said it must be): D-008 gives L = 0.3 kmol per kmol feed, F = 4070.7 kmol/h (S15) so L = 1221.2 kmol/h, and the rerun's off-gas is D = 33.75 kmol/h (S16; D-014 had 58.75 with DWSIM's own kij, and the script's 33.80 of D-013), so L/D = 36.18 (was 20.76). The first rerun at L/D 20.76 gave reboiler 12.6 MW and condenser 6.9 MW, which was an artefact of the old D, not a saving. Both simulators run L/D 36.18; D is the key-fixed split of the shortcut and does not depend on the reflux.
- Loop (the stop rule of #1935: the purge split is a given value, so the loop's circulation and inert levels must not move by about 10 % or more; it did not fire). Rerun against main:

| quantity | main DWSIM | rerun DWSIM | rerun Aspen (main Aspen) |
|---|---|---|---|
| circulation S5, kg/h | 596729 | 586939 (-1.6 %) | 586243 (591127, -0.8 %) |
| recycle S12, kg/h | 465212 | 455418 (-2.1 %) | 454722 (459606, -1.1 %) |
| CH4 in S12, mole fraction | 0.2553 | 0.2500 (-2.1 %) | 0.2462 (0.2498, -1.5 %) |
| N2 in S12 | 0.05198 | 0.05521 (+6.2 %) | 0.05455 (0.05328, +2.4 %) |
| CO2 in S12 (not an inert, it reacts) | 0.04415 | 0.05198 (+17.7 %) | 0.05052 (0.04763, +6.1 %) |

The inerts CH4 + N2 in S12 are 0.3073 (main) and 0.3052 (rerun DWSIM). Less CO2 dissolves in the crude with the fitted kij, so more CO2 circulates; the converter takes it up. The purge, the loop pressure and the sizing of the loop equipment stay as they are.
- Results, rerun DWSIM against Aspen (Aspen − DWSIM) and, for context, main:

| value | DWSIM | Aspen | main DWSIM | main Aspen |
|---|---|---|---|---|
| S13 CH4 | 0.01006 | 0.01031 (+2 %) | 0.00476 | 0.00780 |
| S13 H2 | 0.00518 | 0.00201 (-61 %) | 0.00325 | 0.00165 |
| S13 CO2 | 0.00979 | 0.01010 (+3 %) | 0.01443 | 0.01192 |
| S15 CH4 | 0.00151 | 0.00187 (+24 %) | 0.00056 | 0.00129 |
| S15 H2 | 0.000167 | 0.000030 (-82 %) | 0.000106 | 0.000025 |
| S15 CO2 | 0.00467 | 0.00533 (+14 %) | 0.01042 | 0.00749 |
| S16 CH4 | 0.1818 | 0.1984 (+9 %) | 0.0387 | 0.1127 |
| S16 H2 | 0.0202 | 0.0032 (-84 %) | 0.0073 | 0.0022 |
| S16 CO2 | 0.5628 | 0.5670 (+1 %) | 0.7206 | 0.6534 |
| S14 flow, kg/h | 1837 | 1699 (-7.5 %) | 1250 | 1476 |
| S16 flow, kg/h | 1188 | 1361 (+14.6 %) | 2337 | 1771 |
| Q6 C-201 reboiler, kW | 17478 | 20891 (+19.5 %) | 18008 | 17056 |
| Q7 C-201 condenser, kW | 11856 | 15367 (+29.6 %) | 12879 | 11501 |

  The listing thresholds are 5 % relative, 0.01 in a fraction, and 25 % for a fraction of at least 0.001 (ADR 0113). Beyond them: S14 CH4, CO2 and H2, S13 H2, S16 CH4 and H2 and S16 H2O (Aspen has none), the flows of S16 (+14.6 %) and the duties Q6 and Q7. The other differences of D-023 (the shaft powers and the duties of E-101, R-101, E-103 and C-202, all within 3.4 %) stay within them. CH4 and CO2 in S13, S15 and S16 now agree between the two within 1 to 24 % (only S16 CH4, +0.017 absolute, is still listed); before, CH4 differed by 64 to 131 % and CO2 by 28 %.
- Classification (ADR 0113):
  - CH4 and CO2 in the crude (S13, S15, S16): **property data, settled** by the fit of D-025. The remaining 2 to 24 % lie inside the 7 to 8 % mean absolute deviation of the fit plus the two simulators' pure-component constants.
  - H2 in the crude (S13 -61 %, S15, S16 -84 %, and with them H2 in S14, 0.239 against 0.115): **property data, not settled**. Both runs carry the fitted H2-CH3OH kij -0.268 (the Aspen draft writes it in `PROP-DATA`), yet Aspen dissolves 40 % of what DWSIM does. The measurements lie above both (D-025). Not found in the files: which of Aspen's own parameters still act (H2-H2O is not fitted and is DWSIM's 0 against Aspen's databank value; the PR constants and alpha function of H2 differ between the two programs). The absolute amounts are small (0.003 and 0.0002 mole fraction in S13 and S15), but S14 and S16 carry the H2 as fuel gas. Open input I-17 and a `needs:human` issue.
  - C-201's duties (+19.5 % reboiler, +29.6 % condenser): **model choice and convention**. Both runs apply the same shortcut reflux ratio L/D 36.18, which fixes L only at DWSIM's D; Aspen's off-gas S16 is 14.6 % larger by mass (more CH4, less H2), so its L, and with it the duties, are larger at the same L/D, and its DSTWU also resets a negative minimum reflux to 0.1 (warning in the record). D-008 fixes L, not L/D, so the DWSIM duties are the nearer to D-008; a rigorous column (ADR 0118; stages are not calculated, D-008) settles it. Until then the larger value sizes the equipment.
  - S16 water (0.0038 in DWSIM, none in Aspen): **model choice** (how the two shortcut methods distribute a non-key component), as D-024. Not critical.
- Sizing (the more demanding of DWSIM and Aspen; D-024 listed C-201 on DWSIM 18008 / 12879 kW, S14 on Aspen 1476 kg/h, S16 on DWSIM 2337 kg/h):
  - E-202, C-201 reboiler: **20.9 MW** (Aspen; DWSIM 17.5 MW), +16 % on D-024's 18.0 MW. LP steam 9.9 kg/s: LS-438 DN500 gives about 21 m/s (20 m/s was the basis), kept; thermosyphon circulation 232 t/h in CM-436 DN250, 1.8 m/s, kept. Condensate DN100 kept.
  - E-201, C-201 condenser: **15.4 MW** (Aspen; DWSIM 11.9 MW), +19 % on 12.9 MW. Cooling water 368 kg/s: CWS-440/CWR-441 DN500 give about 1.9 m/s (1.5 m/s was the basis), kept.
  - S14 LP flash gas line FG-114: **1837 kg/h** (DWSIM; Aspen 1699), +24 % on 1476. DN80 gives about 22 m/s ahead of PV-309 (ASSUMED limit about 25 m/s for clean fuel gas, no source in the files), kept; the pressure downstream of PV-309 is not known (battery limit), so the velocity there is open.
  - S16 off-gas line FG-116: **1361 kg/h** (Aspen; DWSIM 1188), -42 % on 2337: DN150 gives about 10 m/s, kept (a smaller line is a P&ID change not made here).
  - No line was resized, so no P&ID changed. The vessel sizes of V-201 and C-201 are not calculated (stages not known). The equipment-list and line-list notes carry the new duties and flows.
- Not done: no rigorous C-201 (ADR 0118/0119), no change to the purge, the loop or any given value, no change to the H2-H2O or CO-methanol parameters (no data, D-025).

## D-027 Independent check of the gas-methanol kij (2026-12-26)
Decision: the kij of D-025 stay. A second fit of CH4, H2 and CO2 with methanol, made in parallel for process-library#118 before D-025 was merged, is kept as a check of them: `scripts/check_gas_solubility.py`, a check script that carries its data and runs in CI (the fit of D-025 needs downloaded files). It fails when a gas-methanol kij of `process/simulation.yaml` misses these data by more than 10 % on average (ASSUMED limit, a little above the 7 to 8 % of D-025's fit). It sets no value.
- What is independent: the data of Yarym-Agaev et al. (CH4), Krichevskii et al. 1937 and Michels et al. (H2) are not in D-025's fit, and Krichevskii and Efremova (H2) is only a check there; the critical constants (reference equations of state, package chemicals), the code and the weighting are separate too. The records of Frost 2014, Xia S. 2004, Descamps, Wu, Hohler, Kariznovi, Xia J. and Xie are shared with D-025.

| pair | points | T, K | P, bar | kij of D-025 | mean deviation of x (bias) with it | kij these data alone give |
|---|---|---|---|---|---|---|
| CH3OH-CH4 | 24 | 298-338 | 25-151 | -0.031 | 8.0 % (+1.7 %) | -0.031 |
| CH3OH-H2 | 28 | 291-320 | 3-152 | -0.268 | 7.1 % (-2.7 %) | -0.289 |
| CH3OH-CO2 | 31 | 298-323 | 2-29 | 0.053 | 5.0 % (-0.2 %) | 0.050 |

- At the separators' temperature: CH4 in methanol at 313.2 K, 25-125 bar (Yarym-Agaev et al.) is met within -4 to +6 %. The +19 % of D-025's check at 313 K, in 38 mol% methanol, is therefore not in the CH4-methanol pair; it points to CH4-H2O or the leaner solvent.
- One flash of the recorded S9 with the script's constants, the five kij and thermo's ChemSep kij for the other pairs gives S13 CH4 0.0095, H2 0.0050 and CO2 0.0094, 4 to 5 % below the DWSIM rerun (0.0101, 0.0052, 0.0098). For H2 this is a third calculation near DWSIM's and not near Aspen's 0.0020 (I-17).
- Limits: too much dissolved gas above the separators' temperature (H2 +10 % at 320 K, +33 % at 348 K; CH4 +18 % at 338 K), so in C-201 the kij must not be read as data. Measured H2 together with CO2 over methanol at 298 K (Bezanehtak et al. 2004, seven points with at most 0.2 CO2 in the liquid) is 1.5 to 1.9 times the model; those H2 values are also about 1.6 times the binary data where only 0.04 CO2 is dissolved, so they are not used. The pairs with water are not checked here.

## 3. Reaction and model evidence

| item | basis in this case | source and status | consistency check |
|---|---|---|---|
| CO hydrogenation, CO + 2 H2 = CH3OH | stoichiometry; K from formation data | `chemicals` (ATcT dHf, CRC S298, heat capacities), via cheme library; given | dHr(298 K) -90.6 kJ/mol in reactions.yaml agrees with the formation data (no `process-heat-of-reaction` warning); dHr(538 K) -98.2 kJ/mol (`cheme process reactors`) |
| CO2 hydrogenation, CO2 + 3 H2 = CH3OH + H2O | sum of the other two | as above | at equilibrium whenever MEOH_CO and WGS are |
| Water-gas shift, CO + H2O = CO2 + H2 | stoichiometry; K from formation data | as above | extent -783 kmol/h (reverse shift: the loop makes water from CO2); dHr(538 K) -39.5 kJ/mol |
| Converter outlet | equilibrium at T_out + 10 K, PR fugacity, kij 0 | model basis ASSUMED (approach), cheme calculated | script and cheme extents agree within 1e-5; ln(Q/K) ~ -2e-6 |
| Equilibrium constants vs a methanol-specific correlation | not compared | Graaf et al. (1986) is the usual reference; not read in this run (I-05) | open |
| Kinetics | none | Vanden Bussche and Froment (1996): citation verified in #118, equations, units and fit range not audited; Slotboom et al. (2020): model/parameter mixing caveat | not used; reactor size not calculated |
| By-products | none | no sourced selectivity | open (I-04) |
| Catalyst window | 473-573 K, 5000-10000 kPa(a) | cheme library, ASSUMED typical range | the converter streams lie inside it |

Still required before a reactor can be sized: a rate law with its rate basis (per kg or per m3
of catalyst), pressure units, fugacity convention, temperature and pressure range of the fit,
the catalyst it was measured on and the equilibrium constants it was fitted with; the
catalyst's bulk density, particle size and activity profile (vendor); and for the phase
equilibrium, a benchmarked package for methanol-water with dissolved H2, CO, CO2, CH4, N2 at
up to 8 MPa, and methanol-water VLE at 100-200 kPa for the columns.

## 4. Source register

| source | locator | read status | reuse terms | used for |
|---|---|---|---|---|
| Ott, J. et al. (2012) Methanol, Ullmann's Encyclopedia of Industrial Chemistry, doi:10.1002/14356007.a16_465.pub3 | sections on production and purification | not read in this run (subscription); #118 checked identity and contents | cite only | route description, SN target, two-column purification (to be confirmed with locators, I-01) |
| cheme reaction library, entry `methanol` | `cheme chemistry library methanol` (cheme-as-code 0.8.0) | read | AGPL-3.0-or-later (core) | reactions, catalyst window (ASSUMED), components |
| `chemicals` 1.5.2 and `thermo` 0.6.1 (C. Bell et al.; open-source packages, MIT licence for the code only; the versions core pins), through `cheme chemistry thermo` and scripts/loop_balance.py | per component in process/materials.yaml: gas formation enthalpies from chemicals' Active Thermochemical Tables data (`ATCT_G`, all seven components); critical constants and acentric factors from chemicals' `HEOS` constants (`miscdata.heos_data`, the constants of the Helmholtz equations of state as chemicals carries them); standard entropies from chemicals' packaged CRC Handbook table `heat_capacity.CRC_standard_data` (all seven components; CRC Handbook of Chemistry and Physics as chemicals cites it, a licensed book, not read here); ideal-gas cp from chemicals' `heat_capacity.Cp_data_Poling` polynomials (CH3OH, CH4, N2; Poling, Prausnitz and O'Connell, The Properties of Gases and Liquids, 5th ed., a licensed book, not read here), fitted to thermo's TRCIG correlation on chemicals' `heat_capacity.TRC_gas_data` (CO, H2; Kabo and Roganov / TRC, Thermodynamics of Organic Compounds in the Gas State, 1994, as chemicals cites it, not read here) or fitted to thermo's `HEOS_FIT` polynomials (CO2, H2O; fits to Helmholtz equations of state computed with REFPROP, as thermo documents them); Peng-Robinson kij from thermo's bundled ChemSep PR set (scripts/loop_balance.py) | package queried; the underlying works not read | open-source packages queried; single values, facts only; not open data (library ADR 0037) | formation data, critical constants, cp and entropies in process/materials.yaml; PR flashes and enthalpies of the cross-check script (D-006, D-014) |
| US Federal Specification O-M-232, Methanol, Grade AA | Grade AA requirements | not read in this run | US government specification | product limits (to be verified, I-07) |
| Vanden Bussche, K.M.; Froment, G.F. (1996) J. Catal. 161, 1-10, doi:10.1006/jcat.1996.0156 | whole paper | citation verified in #118, content not audited | cite only | not used (candidate kinetics) |
| Slotboom, Y. et al. (2020) Chem. Eng. J. 389, 124181, doi:10.1016/j.cej.2020.124181 | abstract | abstract reviewed in #118 | cite only | guardrail on kinetic models |
| IRENA and Methanol Institute (2021) Innovation Outlook: Renewable Methanol | chapters 2-3 | inspected in #118 | cite only | not used (other boundaries) |
| Graaf, G.H. et al. (1986) Chemical equilibria in methanol synthesis, Chem. Eng. Sci. 41 (bibliographic details to be verified) | equilibrium constants | not read | cite only | candidate check of the formation-data K (I-05) |
| Szargut, J.; Morris, D.R.; Steward, F.R. (1988) Exergy Analysis of Thermal, Chemical, and Metallurgical Processes, Hemisphere | standard chemical exergies (model II): H2, CO, CO2, CH4, N2, H2O through core's exergy table; the element exergies C 410.26, H2 236.09, O2 3.97 kJ/mol in scripts/allocation_exergy.py, as aniline-1 uses them | book not read here; values from core's table and aniline-1 | single values, facts only | exergy allocation: MEOH and FUELGAS exergy (D-015, lca/lca.yaml) |
| CoolProp (open-source package of core's environment, MIT licence for the code) with its IAPWS-95 formulation of water (Wagner and Pruss (2002), J. Phys. Chem. Ref. Data 31, 387-535) | `PropsSI` for water: saturated steam at 2800 kPa(a), feed water at 378.15 K, the dead state; saturation temperatures at 450 and 2800 kPa(a) | package queried; the paper and the IAPWS release not read here | open-source package queried; single values, facts only | MPS exergy 1394.0 kJ/kWh (D-015, lca/lca.yaml); LP and MP steam saturation temperatures (process/design-basis.yaml, process/flowsheet.yaml, D-003, D-009) |
| Measured CH4 solubility in methanol and methanol-water: Nourozieh et al. (2012) J. Chem. Thermodyn. 54, 165-170, doi:10.1016/j.jct.2012.03.028; Frost et al. (2014) J. Chem. Eng. Data 59, 961-967, doi:10.1021/je400684k; Frost et al. (2015) Fluid Phase Equilib. 405, 88-95, doi:10.1016/j.fluid.2015.07.009; Xia S. et al. (2004) J. Chem. Eng. Data 49, 479-482, doi:10.1021/je034138j; Oliveira et al. (2016) Fluid Phase Equilib. 426, 65-74, doi:10.1016/j.fluid.2016.03.021; Wise et al. (2016) J. Chem. Eng. Data 61, 3200-3207, doi:10.1021/acs.jced.6b00296 | the numerical data in NIST TRC's ThermoML files, `https://trc.nist.gov/ThermoML/<doi>.json` | data files read; the papers not read | the points are not copied here, only the fitted values and deviations; cite the papers | kij CH4-CH3OH and CH4-H2O (D-025) |
| Measured H2 solubility in methanol: Descamps et al. (2005) Thermochim. Acta 430, 1-7, doi:10.1016/j.tca.2004.12.001; Wu et al. (2019) J. Chem. Eng. Data 64, 5609-5621, doi:10.1021/acs.jced.9b00676 | as above | as above | as above | kij H2-CH3OH (D-025) |
| Measured CO2 solubility in methanol and methanol-water: Wu et al. (2019), as above; Xia J. et al. (2004) J. Chem. Eng. Data 49, 1756-1759, doi:10.1021/je049803i; Xie et al. (2005) J. Chem. Eng. Data 50, 780-783, doi:10.1021/je0498614; Naidoo et al. (2008) Fluid Phase Equilib. 269, 104-112, doi:10.1016/j.fluid.2008.05.002; Gui et al. (2011) J. Chem. Eng. Data 56, 2420-2429, doi:10.1021/je101344v; Hamada et al. (2012) Fluid Phase Equilib. 322-323, 135-141, doi:10.1016/j.fluid.2012.02.018; Kariznovi et al. (2013) J. Chem. Thermodyn. 57, 408-415, doi:10.1016/j.jct.2012.10.002; Jalili et al. (2015) J. Chem. Thermodyn. 85, 13-25, doi:10.1016/j.jct.2015.01.001; Qureshi et al. (2017) J. Chem. Thermodyn. 105, 296-311, doi:10.1016/j.jct.2016.10.030; Hohler et al. (2018) Fluid Phase Equilib. 459, 186-195, doi:10.1016/j.fluid.2017.12.004; Decultot et al. (2019) J. Chem. Thermodyn. 138, 67-77, doi:10.1016/j.jct.2019.05.003 | as above | as above | as above | kij CO2-CH3OH and CO2-H2O (D-025) |
| Schuler et al. (2012) J. Chem. Eng. Data 57, 2304-2308, doi:10.1021/je300332b; Kruger et al. (2012) J. Chem. Eng. Data 57, 1737-1744, doi:10.1021/je2013582 | as above | data files read; the papers not read | cite only | not used, reasons in D-025 |
| IUPAC Solubility Data Series 5/6, Hydrogen and Deuterium (1981), and 27/28, Methane (1987), `https://srdata.nist.gov/solubility/` | 5/6: evaluation of H2 in methanol above 0.2 MPa (p. 435) and the data of Krichevskii and Efremova, Zh. Fiz. Khim. 25 (1951) 577-583 (p. 438); 27/28: evaluation of CH4 in methanol at 0.1 MPa (p. 584-585) | those pages read; the original papers not read | single values, facts only | checks of the kij outside the fit (D-025) |
| DWSIM 9.0.5's Peng-Robinson package: its kij table and the critical constants and acentric factors of its ChemSep database (CH4, H2, CO2, CH3OH, H2O) | read from the package of the `cheme-dwsim:9.0.5` image | package queried; the underlying works not read | open-source package queried; single values, facts only | scripts/fit_gas_methanol_kij.py and the comparison in D-025 |
| IUPAC Solubility Data Series 5/6 (H2), data sheets as compiled: Krichevskii, Zhavoronkov and Tsiklis (1937) Zh. Fiz. Khim. 9, 317-328; Krichevskii and Efremova (1951), as above; Michels, de Graaff and van der Somme (1953) Appl. Sci. Res. A4, 105-108; checks only: Frolich et al. (1931) Ind. Eng. Chem. 23, 548-550, and Katayama and Nitta (1976) J. Chem. Eng. Data 21, 194-196 | pp. 437; 438; 439; 436; 192 | those pages read; the original papers not read (the two of Krichevskii compiled from Stephan and Stephan, 1963) | copyright IUPAC, free to read; single values, facts only | scripts/check_gas_solubility.py (D-027) |
| IUPAC Solubility Data Series 27/28 (CH4), data sheets as compiled: Yarym-Agaev et al. (1985) Zh. Prikl. Khim. 58(1), 165-168; checks only: Lannung and Gjaldbaek (1960) Acta Chem. Scand. 14, 1124-1128, and Ben-Naim and Yaacobi (1974) J. Phys. Chem. 78, 175-178 | pp. 631; 598; 599 | those pages read; the original papers not read | as above | scripts/check_gas_solubility.py (D-027) |
| NIST ThermoML records of Frost 2014, Xia S. 2004, Descamps 2005, Wu 2019, Hohler 2018, Kariznovi 2013, Xia J. 2004 and Xie 2005 (references above); check only: Bezanehtak et al. (2004) J. Chem. Eng. Data 49, 430-434, doi:10.1021/je0301491 | `https://trc.nist.gov/ThermoML/<doi>.xml` | data files read; the papers not read | licence nist.gov/open/license; single values, facts only | scripts/check_gas_solubility.py (D-027) |

No table, figure or text of these sources is reproduced here.

## 5. Methods and core dependencies

| step | method | status |
|---|---|---|
| Mass, component and element balances | cheme validate / process streams | done, all closed |
| Pass-through, mixer, splitter streams | cheme process propagate --fill | done (calculated) |
| Converter outlet | cheme equilibrium reactor, PR fugacity | done (calculated); model basis equilibrium + ASSUMED approach |
| Converter duty | cheme process reactors (formation basis, ideal gas) | done: 63.9 MW; script 65.7 MW (real gas) |
| HP/LP flash, column splits, exchanger and compressor duties | scripts/loop_balance.py (PR, thermo) | superseded by the DWSIM run (D-014); the script stays the independent cross-check (comparison in D-014) |
| Stream enthalpies, block energy closure | cheme process props --fill / process energy | **gated**: props refuses S3-S19 (CH3OH outside syngas-pr-vapor; S3 outside its CO2/H2 box) |
| Predictive simulation (DWSIM) | cheme process simulate | **done, converged** (D-014, `process/simulation-run.json`): all stream values and duties downstream of the make-up gas are simulated; **not qualified**: no benchmarked package for this mixture (core #315; methods.yml covers PR for N2/O2/Ar and NRTL ethanol-water bubble points only) |
| Column stages and reflux | shortcut (DWSIM, D-014), then rigorous | C-202: Rmin 0.725, Nmin 17.0, 27.3 stages at R 1.5; C-201: shortcut not meaningful (negative Rmin), needs a rigorous column with a partial condenser; both need qualified methanol-water VLE |
| Converter sizing | PFR with a rate law | not done: kinetics input missing (process input, not a core gap) |

`cheme maturity` reports level none: `sourced.boundary` fails because the make-up gas (S1) is
ASSUMED (I-01, I-02). After the DWSIM run (D-014) the predictive checks pass except
`predictive.property-regime` (no qualified package, I-06, core #315) and
`predictive.exchangers` (R-101's MP steam level against the 498.15 K converter inlet, D-014).

## 6. Open inputs

- I-01 Make-up gas composition and state from a source with a locator (reformer design or an
  open reference), and the SN target from Ott et al. (2012) with its locator.
- I-02 Capacity and product grade confirmed by the owner (D-002).
- I-03 Catalyst: vendor window, poison limits, activity / end-of-run approach to equilibrium.
- I-04 By-product selectivities (DME, ethanol, higher alcohols, methyl formate, ketones) for the
  Grade AA impurity limits and a fusel-oil draw.
- I-05 Check the formation-data equilibrium constants against Graaf et al. (1986).
- I-06 A qualified property method for methanol-water-syngas, to qualify the simulated
  values of D-014 (PR, unqualified) and close the energy balances.
- I-07 Read the current O-M-232 Grade AA limits.
- I-08 Recycle ratio / purge / inerts trade-off and purge hydrogen recovery.
- I-09 Closed 2026-11-01: the purge, which returns to the reformer fuel, is not a co-product (D-015).
- I-10 K-101 settle-out pressure (casing, discharge, recycle volume) against the 28 barg suction
  side: PSV-115 relief load, or design the suction side for settle-out (D-022, vendor); and that
  K-101 and its drive start at the settle-out pressure (starting torque), as SEQ-K101-START
  assumes (D-022 item 1, round 6).
- I-11 End-of-run steam drum pressure: needed as the V-104 / R-101 shell design pressure and the
  PSV-208 set before the drum pressure may be raised over the catalyst life (D-022).
- I-12 V-104 high-high level with a BFW shutdown valve: deferred to the HAZOP (D-022).
- I-13 Flare system: HP and LP headers, back pressure on each PSV and the simultaneous load on air
  failure (D-021, D-022); the LP header's back pressure against the 0.1 barg C-202 vent with
  PSV-413's blow-by gas in it; columns under vacuum with the vents open on air failure (check
  valves CV-116, CV-532; D-022).
- I-14 Reboiler condensate system: the condensate header pressure, the turndown at which
  ST-439 / ST-542 stall (low steam load with TV-402 / TV-502 throttled, or a closed valve
  passing: the steam side then floods; with the valve tight shut it only goes to vacuum), and how
  the flooded E-202 / E-204 steam side is drained (pumping trap, or a condensate pot with a pump,
  with a vacuum breaker), with the start-up draining before steam is admitted (D-022 item 3).
- I-15 Front-end interface: the maximum pressure of the make-up gas at the battery limit (the
  front end's relief set or shut-in pressure with no outlet through the plant) against the
  28 barg K-101 suction side; above it, the suction side is designed for it or PSV-115 carries
  the front end's flow while XV-110 is open with K-101 standing (the suction-side pressuring
  procedure: the first pressuring after maintenance, and before a restart when a stop has left
  the suction side below the front-end pressure; or XV-110 failing to close; PSV-115 case 3,
  D-022 item 1). Also the front end's battery-limit pressure as a signal over the interface:
  SEQ-K101-START starts only with PIC-102 at or above it and opens XV-110 only once PIC-102
  reads at or below it (rounds 6 and 7). Also PSV-115's blowdown (not recorded, ASSUMED open with
  the valve data): a lift leaves the suction side below the about 25.0 barg front end only if the
  blowdown exceeds about 10.7 % of the 28 barg set (D-022 item 1, final review).
- I-17 H2 dissolved in the crude methanol: with the same fitted H2-CH3OH kij Aspen dissolves
  about 40 % of DWSIM's H2 (S13 0.0020 against 0.0052; S14's H2 0.115 against 0.239), and the
  measurements lie above both (D-026, D-025). Find which parameter acts in Aspen (H2-H2O, pure-H2
  constants, alpha function) and, if the fuel-gas heating value of S14 and S16 needs it, fit
  H2 in methanol-water. Not blocking the sizing of D-026, which takes the more demanding flows.
- I-16 Closed 2026-12-26: Solubility of CH4 and H2 in crude methanol: the PR interaction parameters of CH4 and H2
  with methanol (and water), fitted to solubility data at the V-101 and V-102 conditions. DWSIM's
  and Aspen's PR parameters give S13 0.0048 and 0.0078 CH4, and the LP flash gas S14 0.32 and
  0.45 CH4 (D-023); C-201's duties and the fuel-gas streams S14 and S16 follow from it. The
  parameters are fitted (D-025), both runs repeated with them and the sizing of D-024 revised
  (D-026, process-library#1935). The H2 difference that remains is I-17. No measured H2
  solubility in methanol-water was found.

## D-028 Atlas links for make-up synthesis gas (2027-01-01)

This supersedes only the Atlas gap statements in D-015.

The `feed:SYNGAS` override in `lca/mappings.yaml` selects `synthesis-gas-methanol`
in `lci/mappings.yaml`. This screening estimate assumes oxygen-blown reforming of
natural gas with steam to supply the S1 mixture. It gives no credit for the purge
used as reformer fuel. The component slugs do not represent the whole feed.

Core still reports the study's `missing:` backgrounds in `lca/gaps.csv`.
The Atlas links leave the concept design and its unreviewed status unchanged.
