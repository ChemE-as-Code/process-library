# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Cyclohexanone for caprolactam, issue ChemE-as-Code/process-library#576, coverage rank 141
(`cyclohexanone`, provisional). Concept stage: design basis, balanced BFD/PFD with three
recycles and three design specifications, the reactors' duties from formation enthalpies, the
other duties from a balance script, a preliminary gate-to-gate LCI. Out of scope here: P&IDs,
layout (the concept gate `layout-plot-plan` fails, as for the other concept entries), HAZOP,
TEA, datasheets.

Starting point (2026-12-02): library `main` at ef715ff0, cheme-as-code 1.13.0 (the version the
library CI pins). Templates: `vinyl-acetate-1` (a gas-phase catalytic loop with steam raising,
design specifications and a balance script) and `caprolactam-1` (the consumer of this product).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work (Google Patents machine text, Wikipedia; the values of the open-source packages
queried).

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | US 10,301,243 B2, J.T. Tinge, C. Daguenet, I. Verschuren, W.R.M. Martens, R.W.T.M. Brands, R.J. de Korte (Cap III BV), priority EP 14192423.3, 2014-11-10: Process for the production of cyclohexanone from phenol, https://patents.google.com/patent/US10301243B2/en | description and claims: section I phenol hydrogenation (vapour phase preferred; 1 wt% Pd on alumina with 1 wt% Na as NaHCO3; shell-and-tube reactor, catalyst in the tubes, boiler feed water evaporated on the shell; cyclohexanone/phenol 0.02 to 0.10 and cyclohexanol/phenol 0.001 to 0.10 at the reactor inlet; water about 1 wt% of the fresh phenol); section II distillation (lights column below 0.2 MPa with hydrogen off-gas, aqueous phase and organic lights; cyclohexanone column below 0.1 MPa, product above 99 wt%; cyclohexanol column, overhead above 85 wt% cyclohexanol to the dehydrogenation; phenol/heavies columns, phenol back to the hydrogenation; product at least 99.5 wt%, cyclohexanol below 5000 ppm); section III dehydrogenation (gas phase above 200 C, Cu/Zn catalysts, shell-and-tube, steam or thermal oil; hydrogen back to section I, another user or fuel); Examples 1 and 2 (about 12.5 t/h; fresh hydrogen 94 vol% H2, 6 vol% N2; per-pass phenol conversion above 91 %, per-pass selectivity above 93 %, more than 99 % of the fresh phenol to cyclohexanone; more than 80 % of the reaction heat as steam; product with about 500 ppm cyclohexanol, about 99.95 wt%; net energy about 0.7 and 1.6 MJ/kg, net steam about 0.3 and 0.7 kg/kg); prior art cited (Dimian and Bildea, not read): about 3.4 MJ/kg; claims 1, 8 (net energy below 3 MJ/kg), 9, 12, 13 | read (Google Patents); patent, facts only. The examples' temperatures and pressures are not in the text read | D-001, D-003 to D-007, D-009, benchmarks |
| SRC-2 | US 5,395,976 A, J. Scharschmidt, C. Mendoza-Frohn, H.-J. Buysch, R. Klotzbücher (Bayer AG), priority DE 4242947, 1992-12-18: Process for the preparation of a mixture of cyclohexanone and cyclohexanol, https://patents.google.com/patent/US5395976A/en | gas-phase hydrogenation over Pd: 150 to 250 C, 0.8 to 8 bar (preferably 1 to 5), 3 to 30 mol H2 per mol phenol (preferably 3.5 to 10); examples at 150 C, 4 to 4.5 mol/mol, 0.7 to 1.0 g phenol per ml catalyst and hour, complete or 95 to 99.9 % conversion, 99.7 to 99.98 % selectivity to cyclohexanone plus cyclohexanol, ketone/alcohol ratios from 1.3 to 47 depending on the catalyst's activation; catalyst regenerated after about 6000 h; feed impurities (N, S, Hg, CO) below 10 ppm | read (Google Patents); patent, facts only | D-004, D-011 |
| SRC-3 | US 3,305,586 A, B. Phielix (Stamicarbon), priority NL 239268, 1959-05-15: Process for preparing cyclohexanone, https://patents.google.com/patent/US3305586A/en | gas-phase hydrogenation of phenol over 0.1 to 0.8 wt% Pd on alumina, 75 to 250 C (claim 8: 130 to 155 C), 1 to 5 atm, 3:1 to 25:1 hydrogen; the older route hydrogenated phenol to cyclohexanol and dehydrogenated it; Example 1, a continuous plant: 1895 kg/h cyclohexanone, 83 kg/h cyclohexanol, 100 kg/h phenol and about 2 kg/h high boilers (mainly cyclohexylcyclohexanone), more than five months without catalyst replenishment | read (Google Patents; some example temperatures garbled in the machine text); patent, facts only | D-001, D-004, D-011 |
| SRC-4 | US 4,670,605 A, H.-M. Chiu, M.-H. Rei (Industrial Technology Research Institute), filed 1985-05-31: Process and catalyst for the conversion of cyclohexanol to cyclohexanone, https://patents.google.com/patent/US4670605A/en | CuO/ZnO promoted with 0.1 to 5 wt% alkali (sodium carbonate), 200 to 320 C (preferably 220 to 260), WHSV 0.1 to 3.0 (preferably 0.5 to 1.5); selectivity 97 to 99 % at 50 to 60 % conversion; Example 5: 58 % conversion, 100 % selectivity, 390 ppm phenol at 235 C and WHSV 0.6; Example 9: pilot plant, 103 tubes, 240 C, 1.7 kg/cm2 abs; Example 10: 51 to 68 % conversion, 96 to 98 % selectivity; tube-and-shell reactor | read (Google Patents); patent, facts only | D-007 |
| SRC-5 | US 8,772,550 B2, R.F.M.J. Parton, J.T. Tinge, B. Hoeksema (DSM IP Assets, now Cap III), priority EP 09179894.2, 2009-12-18: Catalysed phenol hydrogenation, https://patents.google.com/patent/US8772550B2/en | Pd (0.9 to 1 wt%) on alumina with 1 wt% Na; lab tube examples at 170 and 210 C and 3.4 bar(a); commercial shell-and-tube reactor, 25 mm tubes, 2.4 m of catalyst, steam raised at 6.5 bar, 3.6 bar(a), about 7200 kg/h phenol; Example 6 (about 100 kg/h water, 1.4 wt%): 98.1 mol% conversion, 87.9 mol% to cyclohexanone, 10.2 mol% to cyclohexanol; water at 0.1 kg/kg phenol or less raises the activity | read (Google Patents); patent, facts only | D-003, D-004, D-009 |
| SRC-6 | Wikipedia, Cyclohexanone, https://en.wikipedia.org/wiki/Cyclohexanone; Phenol, https://en.wikipedia.org/wiki/Phenol | cyclohexanone made by air oxidation of cyclohexane (cobalt catalysts, KA oil) or by partial hydrogenation of phenol; about half to adipic acid, half to the oxime and caprolactam; water solubility 8.6 g per 100 mL at 20 C; flash point 44 C, explosive limits 1.1 to 9.4 %, H226, H302, H305, H312, H315, H318, H332; phenol melting point 40.5 C, flash point 79 C, explosive limits 1.8 to 8.6 %, H301, H311, H314, H331, H341, H373, absorbed through the skin, IDLH 250 ppm | read; CC BY-SA, facts only | D-001, D-006, D-008 |
| SRC-7 | processes/adipic-acid-1 (this library), README and process.yaml | from US EPA (1991) EPA-450/3-91-026: 98 % of US adipic acid made from cyclohexane; cobalt-catalysed air oxidation the most used way to the KA oil; phenol hydrogenation the lesser-used alternative; KA per cyclohexane converted 75 to 80 mol%; the LVOC BREF 2.1.2.3.3 and the EU ETS benchmark study describe the same two stages | library, internal (its sources, not re-read here) | D-001 |
| SRC-8 | The open-source packages chemicals 1.5.2 and thermo 0.6.1 (core's environment), queried 2026-12-02 | ideal-gas formation enthalpies (kJ/mol): phenol -96.4, cyclohexanone -226.1, cyclohexanol -286.2 (CRC), water -241.822 (ATcT); liquid formation enthalpies cyclohexanone -271.2, cyclohexanol -348.2 (CRC), water -285.825 (ATcT); entropies and Poling heat capacities (process/materials.yaml); phenol's heat of vaporization at 298.15 K 57.57 kJ/mol (DIPPR correlation, Perry 8th ed., extrapolated below the melting point); liquid heat capacities (means over 320 to 440 K: phenol 204 ROWLINSON_POLING, cyclohexanone 210 ZABRANSKY_SPLINE, cyclohexanol 283 ZABRANSKY_SPLINE_C, water 76.5 HEOS_FIT, kJ/(kmol K)); vapour pressures (WAGNER_MCGARRY, WAGNER_POLING, IAPWS) and saturation temperatures (cyclohexanone 356.6 K, cyclohexanol 372.3 K, phenol 386.7 K at 10 kPa; 375.0, 388.1, 404.3 K at 20 kPa); water's saturation at 650 and 4000 kPa(a), 435.1 and 523.5 K (iapws95_Tsat); Joback estimates for 2-cyclohexylcyclohexanone (Hf -320.07, Gf -23.53 kJ/mol, Tb 581 K, heat capacity) | open-source packages; single values with their source, not open data (library ADR 0037). The underlying works, as the packages' documentation names them, none read here: the CRC Handbook of Chemistry and Physics; the ATcT tables; Yaws; the NIST WebBook; Poling et al., The Properties of Gases and Liquids, 5th ed.; Zabransky et al., Heat Capacity of Liquids (1996); Perry's Chemical Engineers' Handbook, 8th ed. (DIPPR); Wagner and Pruss (IAPWS-95); Joback and Reid (1987) | materials, reactions, D-005, D-009 |
| SRC-9 | processes/acetone-1, hydrogen-1, caprolactam-1, btx-1, adipic-acid-1 (this library) | acetone-1's phenol product S24 (modelled pure, 333 K, 300 kPa(a), mass allocation with acetone); hydrogen-1's product (99.90 mol% H2, 0.10 mol% N2, 2850 kPa(a), 313 K); caprolactam-1's cyclohexanone feed S01, 11224.5 kg/h, pure, and its D-012 gap naming phenol hydrogenation (the LVOC BREF's caprolactam plant makes its cyclohexanone from phenol and hydrogen, its SRC-9); btx-1's benzene; adipic-acid-1's cyclohexane feed (a gap) | library, internal | D-001 to D-003, D-011 |

Searched and not found openly (2026-12-02): the temperatures, pressures and hydrogen ratio of
SRC-1's examples (the text read gives none); kinetics of the phenol hydrogenation or the
cyclohexanol dehydrogenation; vapour-liquid equilibrium data for the phenol-cyclohexanone
azeotrope and the stage numbers or reflux ratios of the columns; the catalysts' life and
palladium loss per tonne; the composition and amount of the lights (benzene, cyclohexane) and of
the heavies beyond SRC-3's 0.1 %; plant power. Not read (licensed or not open): Ullmann's
Encyclopedia, Cyclohexanol and Cyclohexanone; Weissermel and Arpe, Industrial Organic Chemistry;
Dimian and Bildea, Chemical Process Design (the prior art SRC-1 cites).

## D-001 Route and boundary (2026-12-02)
Decision: gas-phase hydrogenation of phenol to cyclohexanone over Pd/Al2O3, with the
cyclohexanol by-product dehydrogenated back to cyclohexanone (SRC-1 sections I to III):
- R101: C6H5OH + 2 H2 -> C6H10O in a multitubular reactor raising LP steam (SRC-1, SRC-5);
- E102, D101, X101, K101: the effluent condensed, the gas recycled with an inerts purge;
- C201 lights column (water), C202 cyclohexanone column, C203 cyclohexanol column, C204 phenol
  recovery column, all but C201 under vacuum (SRC-1 section II);
- E301, R301, E302, D301, K301: the cyclohexanol cut evaporated and dehydrogenated over CuO/ZnO,
  its liquid back to the distillation, its hydrogen compressed into the loop (SRC-1 section III,
  SRC-4).
Boundary: gate to gate, from phenol, hydrogen and process water to cyclohexanone, an aqueous
effluent, a purge gas and a heavy residue. Outside: phenol and hydrogen making (acetone-1,
hydrogen-1), the steam and cooling water systems, effluent treatment, incineration, storage.
Reason: of the two routes the brief offered, this one connects to the library through two
existing producers with closed balances (acetone-1's phenol, hydrogen-1's hydrogen), feeds
caprolactam-1 directly, and has the better open sources: three patents of the same industrial
line (Stamicarbon/DSM/Cap III, SRC-1, SRC-3, SRC-5) give the reactor, its conditions, the
per-pass conversion and selectivity, the distillation sequence and the plant's net energy, and a
fourth (SRC-4) the dehydrogenation. It is the caprolactam route: the LVOC BREF's caprolactam
plant makes its cyclohexanone from phenol and hydrogen (caprolactam-1's SRC-9), and caprolactam-1
already named it as its proxy. The flowsheet is short (one main reactor, near-complete phenol
conversion), and core 1.13 models every step with conversion steps, component separators, tear
streams and design specifications.
Rejected:
- Benzene hydrogenation to cyclohexane, uncatalysed or cobalt-catalysed air oxidation to KA oil
  at low conversion with a large cyclohexane recycle, and dehydrogenation of the cyclohexanol
  (route a of the brief). It is the larger route worldwide and the adipic acid route (SRC-6,
  SRC-7: 98 % of US adipic acid from cyclohexane), and it would connect to btx-1's benzene and
  could export cyclohexane to adipic-acid-1. But the oxidation step (a few % conversion per pass,
  the cyclohexyl hydroperoxide decomposition, the caustic wash and its spent caustic, the acid
  by-products and the large cyclohexane recycle) has no open source read here with its
  conversion, selectivities and recycle ratio beyond SRC-7's overall KA yield of 75 to 80 mol%,
  which would leave its waste streams unsourced; adipic-acid-1 itself is a Tier 1 inventory and
  gives no flowsheet to reuse. It is a candidate for a later entry, which would also give
  adipic-acid-1 its cyclohexane (and a KA-oil producer).
- Liquid-phase phenol hydrogenation (slurry, Pd on carbon; SRC-1, SRC-5 mention it): no open
  quantities read; the gas phase is SRC-1's and SRC-5's preferred form.
- Hydrogenation to cyclohexanol and dehydrogenation of all of it (the older route, SRC-3): a
  second large reactor and more hydrogen; SRC-3 replaced it.
- Other routes (cyclohexylbenzene hydroperoxide cleavage, SRC-6; cyclohexene hydration, not
  read): no open quantities read.
Relation to adipic-acid-1 (the brief's instruction): its KA-oil step is the other route; its
sourced facts used here (SRC-7: cyclohexane oxidation the dominant adipic acid route, phenol
hydrogenation the lesser-used alternative) agree with this decision, which is made for
caprolactam, not adipic acid. Nothing here contradicts adipic-acid-1. It is not linked:
adipic-acid-1 buys cyclohexane (`feed:cyclohexane`, a gap), not cyclohexanone or KA oil, and this
plant makes no cyclohexane. Its KA section stays inside its own boundary.
Update (2026-12-03, #600): adipic-acid-1 became a Tier 2 entry that takes this plant's
cyclohexanone as its KA (its D-002) and links its feed:KAF to this dataset (product:PROD); nothing
here changes, the link is on the consumer's side.

## D-002 Capacity and operating hours (2026-12-02)
Decision: 11224.5 kg/h of cyclohexanone in the product stream S19 (design specification
SP-RATE), the feed caprolactam-1 takes (its S01), 89.8 kt/a at 8000 h/a (ASSUMED, as
caprolactam-1).
Reason: ties the two entries to one site and one link, as caprolactam-1 is tied to
hydroxylamine-1; it is near SRC-1's example plant (about 12.5 t/h).

## D-003 Feeds (2026-12-02)
Decision: phenol as acetone-1 gives it (pure, 333 K, molten); hydrogen as hydrogen-1 gives it
(99.90 mol% H2, 0.10 mol% N2, 2850 kPa(a), 313 K), let down into the loop; demineralised water at
1 wt% of the fresh phenol (SRC-1's examples; SRC-5: water raises the catalyst's activity), a
follower of SP-RATE. Phenol impurities (SRC-2 asks below 10 ppm of N, S, Hg and CO formers) are
not modelled. SRC-1's fresh hydrogen carries 6 vol% N2; the library's is purer, so the purge is
smaller (D-005).

## D-004 Hydrogenation reactor R101 (2026-12-02)
Decision: a conversion step in the gas phase, 423 K in (150 C: SRC-2's examples, inside SRC-3's
claim 8) and 443 K out (170 C: SRC-5's examples), 370 kPa(a) (SRC-5's commercial reactor),
5 mol H2 per mol phenol at the inlet (design specification SP-H2; ASSUMED inside SRC-2's
preferred 3.5 to 10 and SRC-3's 3 to 25; SRC-5's examples near 4.4). Per pass, as fractions of
the phenol entering: 0.860 to cyclohexanone, 0.059 to cyclohexanol, 0.001 to high boilers (a
total of 0.920; SRC-1's examples: per-pass conversion above 91 %, selectivity above 93 %; SRC-3
Example 1: about 0.1 % high boilers). The cyclohexanone and cyclohexanol recycled to the inlet
pass unconverted (ASSUMED). The high boilers are written as 2-cyclohexylcyclohexanone formed from
phenol (2 C6H5OH + 5 H2 -> C12H20O + H2O), the net of the ketone's condensation and
hydrogenation, with Joback data (SRC-8, ASSUMED).
Results: the inlet holds 0.0225 mol cyclohexanone and 0.0056 mol cyclohexanol per mol phenol,
inside SRC-1's claimed 0.02 to 0.10 and 0.001 to 0.10 (its examples about 0.04 and 0.005 to
0.024). Over the plant 99.6 % of the phenol ends in the product (SRC-1: more than 99 %). This is
at the optimistic end: the lights (benzene, cyclohexane; O-5) and the dehydrogenation's 1 to 4 %
by-products (SRC-4, D-007) are not modelled, and would put the yield at about 99.3 to 99.5 %
(phenol about 0.964 to 0.966 kg/kg, still inside SRC-1's bound).
Duty: 4221.8 kW raised as 650 kPa(a) steam (SRC-5), core's conversion-step duty on the elements
basis from the ideal-gas data; the heats these give, -129.7 and -189.8 kJ/mol (SRC-8), are not
checked against a measured value (none read). The catalyst volume is not sized: SRC-2's loading
of 1.0 g phenol per ml and hour would give about 12 m3 (an indication, equipment list).

## D-005 Loop, separator D101 and purge (2026-12-02)
Decision: the effluent condensed to 313 K at 330 kPa(a) (E102, cooling water); D101 splits it by
a Raoult flash with insoluble hydrogen and nitrogen (scripts/flash_splits.py: 1.25 % of the
cyclohexanone, 6.7 % of the water, 0.2 % of the phenol in the gas; ASSUMED one ideal liquid).
The gas is recompressed to 400 kPa(a) (K101) and joins the fresh and the dehydrogenation
hydrogen (M102). The purge split of X101 is set by a design specification (SP-N2) so that the
reactor feed holds 5 mol% nitrogen (ASSUMED): 0.58 % of the loop gas, 11.9 kg/h, of which 4.5
kg/h hydrogen (1.0 % of the fresh) and 0.8 kg/h cyclohexanone, to the site fuel gas (SRC-1: the
purge used as fuel).
Tears: the recycle gas S06, the recycle phenol S03 and the cyclohexanol cut S21 (each loop torn
once, the dehydrogenation hydrogen's loop through S21), solved with the three specifications by
core (ADR 0060, 0070) in 3 Broyden iterations. The drums' fractions depend on their inlet; they
were iterated by hand with the script to within 0.5 % of their value (L-3).

## D-006 Distillation (2026-12-02)
Decision: four columns as component splits (`recovery:`), ASSUMED fractions within the
compositions SRC-1 states:
- C201 lights column, 50 kPa(a) top (SRC-1: below 0.2 MPa): all the water overhead as a decanted
  aqueous phase saturated with cyclohexanone at 7.9 wt% (SRC-6: 8.6 g per 100 mL at 20 C), the
  organic phase refluxed; lights (benzene, cyclohexane) not modelled.
- C202 cyclohexanone column, 10 kPa(a) top (SRC-1: below 0.1 MPa): 98 % of the cyclohexanone
  overhead, the cyclohexanol overhead set for 500 ppm(wt) in the product (SRC-1's examples; the
  balance gives 510 ppm, 99.95 wt%), no phenol overhead.
- C203 cyclohexanol column, 10 kPa(a) top: 95 % of the cyclohexanol, 40 % of the cyclohexanone
  and 2 % of the phenol overhead to the dehydrogenation (91.9 wt% cyclohexanol, SRC-1: above 85
  wt%); the rest of the cyclohexanone held in the bottoms with the phenol, which forms a
  maximum-boiling azeotrope with it (ASSUMED share; no VLE data read, L-2).
- C204 phenol recovery column, 10 kPa(a) top: 98 % of the phenol and all the cyclohexanone and
  cyclohexanol overhead, back to the hydrogenation (SRC-1); the high boilers and 2 % of the
  phenol to the residue (ASSUMED), 30.0 kg/h (62 wt% phenol).
Temperatures: the condensates and bottoms at the saturation temperatures of their main
component at the column's pressure (SRC-8), the product subcooled to 313 K. C204's condenser
works on tempered water above phenol's melting point (314 K).

## D-007 Dehydrogenation (2026-12-02)
Decision: the cyclohexanol cut evaporated and superheated to 513 K (E301, HP steam) and
dehydrogenated in a steam-heated multitubular reactor R301 at 170 kPa(a) over Na-promoted CuO/ZnO:
58 % of the cyclohexanol per pass with full selectivity (SRC-4 Example 5 at 235 C; the pilot
plant 51 to 68 %, 96 to 98 % selectivity; its pressure Example 9). The effluent is condensed to
313 K (E302); D301 separates the hydrogen (Raoult flash, as D101), which K301 compresses to the
loop (SRC-1 section III); the liquid goes back to the crude tank. Duty: 129.4 kW (core's
conversion-step duty, +60.1 kJ/mol). The 1 to 4 % by-products of SRC-4 (phenol, cyclohexene,
cyclohexylcyclohexanone) are not modelled (ASSUMED full selectivity).

## D-008 Hazards (2026-12-02)
Reasoned, not screened (L-5); for the HAZOP at basic engineering:
- **Runaway of R-101.** The hydrogenation is strongly exothermic: the reactor's 4.22 MW against
  a gas heat capacity flow of about 9.8 kW/K (S10, ideal gas at 450 K) is an adiabatic rise of
  about 430 K at the design conversion. At higher temperature the selectivity falls (SRC-3:
  above 250 C) and the further hydrogenation to cyclohexanol adds heat. Loss of boiling water on
  the shell (feed water, level, steam let-down) is the governing scenario: trips on shell level
  and on bed temperature cutting the phenol and the hydrogen, and the relief of the shell side,
  to be specified.
- **Hydrogen.** A hydrogen-rich loop at 3.5 to 4 bar(a) and 330 to 443 K, the purge to fuel gas,
  the compressors' seals; area classification; the vacuum columns can draw in air (oxygen in a
  cyclohexanone/phenol vapour): nitrogen-blanketed vacuum systems.
- **Phenol.** Toxic by all routes, absorbed through the skin, corrosive, H341 and H373 (SRC-6);
  solid below 314 K, so lines are traced and condensers tempered; molten handling.
- **Cyclohexanone.** Flammable (flash point 44 C, 1.1 to 9.4 vol%, H226, SRC-6), handled above
  its flash point in most of the plant.
- **Dehydrogenation.** Endothermic, so self-limiting; HP steam at 4000 kPa(a) on R-301's shell.

## D-009 Energy balance and utilities (2026-12-02)
Decision: R101's and R301's duties from core (D-004, D-007). Every other duty, the compressors'
power and the outlet temperatures of the adiabatic mixers M101, M102 and M201 and of K101 and
K301 come from `scripts/balance.py` (balance-output contract, checked by
scripts/check_balance_scripts.py), on one basis: liquids at constant heat capacities from 298.15
K, vapours through the heat of vaporization at 298.15 K and the ideal-gas heat capacities of
process/materials.yaml, hydrogen and nitrogen ideal gases (SRC-8; for cyclohexanone, cyclohexanol
and water the heats of vaporization are the differences of the CRC/ATcT liquid and gas
formation enthalpies, so the vapour is the ideal gas of R-101's duty). Columns: each condenser
condenses (R + 1) times the distillate at the top temperature, with reflux ratios R ASSUMED (C201
2 on the aqueous distillate, C202 2, about 1.6 times the minimum estimated from a relative
volatility of about 1.9 between cyclohexanone and cyclohexanol at 10 kPa (SRC-8), C203 3, C204
1); each reboiler closes its column's balance. Compressors: isentropic efficiency 0.75, drive
0.95 (ASSUMED). Distillation pumps and vacuum systems 150 kW (ASSUMED, no open source).
Steam: R-101's 4.22 MW as 650 kPa(a) steam (SRC-5) go to the evaporator V-101 (Q2, 2.87 MW) and
C-202's reboiler (Q1, 1.35 MW, written by propagate through `energy_port`); the rest of C-202's
reboiler (Q6) and the reboilers of C-201 and C-203 take imported 650 kPa(a) steam; R-301, E-301
and C-204 (bottoms about 450 K) take HP steam at 4000 kPa(a) (ASSUMED level, 10 K above R-301).
Results per kg of cyclohexanone: heat demand 0.790 kWh (2.84 MJ), of which R-101 covers 0.376
kWh; imported LP steam 0.348 kWh, HP steam 0.066 kWh, electricity 0.022 kWh, cooling 0.781 kWh.
Bought steam and power, 0.436 kWh/kg (1.57 MJ/kg), lie at SRC-1's Example 2 (about 1.6 MJ/kg) and
inside its claim 8 (below 3 MJ/kg). SRC-1's two examples have the same energy consumers and
producers and differ by catalyst age: Example 1 (about 1 week, cyclohexanone/cyclohexanol above
100 in the reactor effluent) 0.7 MJ/kg, Example 2 (about 9 months, about 12) 1.6 MJ/kg; this
plant's effluent ratio, 13.7, is Example 2's state. SRC-1 counts steam only (every consumer and
producer there is a steam consumer or producer): the bought steam alone is 1.49 MJ/kg.
Not modelled: a feed/effluent exchanger on R-101 and the use of E-102's and the condensers' heat
(O-4).

## D-010 Lists at concept (2026-12-02)
Decision: equipment list with the PFD's 16 items (no P&ID yet), design pressure = highest
operating + 10 % (at least + 2 bar; the vacuum columns also for full vacuum), design temperature
+ 25 K; first-choice materials (304L for phenol and the crude, carbon steel for the hydrogen
compressors). Line and instrument lists empty until P&IDs. All ASSUMED.

## D-011 Preliminary gate-to-gate LCI (2026-12-02)
Decision: `cheme assess lca --write` per kg of cyclohexanone, no allocation (one product).
Linked in the Atlas build (lca/mappings.yaml): the phenol to acetone-1's product:PHENOL (the
cumene route; acetone-1 allocates between phenol and acetone), the hydrogen to hydrogen-1's
product:H2, both steam levels as heat (steam-heat), the process water as deionised water;
electricity, cooling water and the effluent through the shared proxies. Gaps: the purge gas (to
the site fuel gas; its heat not credited) and the heavy residue (to incineration, about 2.85 kg
CO2 per kg from its carbon). Per kg of cyclohexanone: phenol 0.9625 kg, hydrogen 0.0422 kg,
water 0.0096 kg, LP steam 0.348 kWh, HP steam 0.066 kWh, electricity 0.022 kWh, cooling 0.781
kWh; out: aqueous effluent 0.0106 kg, purge 1.06 g, residue 2.67 g.
Not counted (`emission_exclusions`): fugitive losses, the vacuum vents, tank breathing (no
P&ID). Not inventoried and not cut off: the Pd/Al2O3 and CuO/ZnO catalysts' replacement (no open
life or loss rate; SRC-3 ran five months without replenishment, SRC-2 regenerates after 6000 h;
O-3).
Linked downstream: caprolactam-1's cyclohexanone feed (feed:CHNF) now links to this entry's
product:PROD (its lca/mappings.yaml, lca.yaml, process.yaml, README.md and D-012 updated in the
same change). adipic-acid-1 links its feed:KAF to product:PROD (#600, see D-001's update).

## D-012 DWSIM cross-check of the balance: method, scope, exclusions (2026-12-16)
Decision: a DWSIM 9.0.5 model (`process/simulation.yaml`, `cheme process simulate`) checks the
balance of D-003 to D-009; it fills no plant value (core ADR 0110, 0113: every stream already
carries a value and simulate never overwrites a given, assumed or propagate-calculated one;
`simulated values written for 0 stream(s)`). Route: the entry models the gas-phase hydrogenation
of phenol with cyclohexanol dehydrogenation (D-001), not cyclohexane oxidation (O-7).
- Property package, Carlson tree recorded under `method_selection.facts`: polar, no
  electrolyte, no pseudocomponent, 5 bar(a) in the loop (the hydrogen feed at 28.5 bar is a
  pure-gas battery-limit feed let down into it), liquid-liquid split expected (water with the
  organics), no vapour association, binary parameters not known (none read for the four main
  liquids, O-1). That recommends UNIFAC-LL, which the route does not run; with the parameters
  assumed known it recommends NRTL or UNIQUAC, which the route runs. NRTL was tried first and
  refused: the heavy by-product CHCH is not in DWSIM's database and a user-defined compound is
  registered for the cubic equations of state only. CHCH was not deleted or swapped for a
  look-alike, so the model uses Peng-Robinson with CHCH registered from its constants, recorded
  as `substitution:`. Binaries relied on: none fitted; DWSIM's default kij of Peng-Robinson for
  every pair (their source in DWSIM was not inspected). CHCH: critical constants and acentric
  factor as packaged by chemicals 1.5.2 (SRC-8) for CAS 90-42-6, an estimate; ASSUMED; the
  Antoine fit we recorded for it is not used by the Peng-Robinson route (changing it changed no
  result). `process/materials.yaml` carries these constants and `simulator_compound:
  user-defined`; no existing value of the entry was changed.
- Excluded, with the reason: C-201 (the aqueous/organic decanter; DWSIM's flash is VLE only
  and the water would not separate); C-202 (three energy streams, Q1 and Q6 to the reboiler and
  P3 power; a DWSIM column takes one reboiler-type stream); V-101 (two material inlets, a heater
  takes one); R-101 (two energy streams Q1 and Q2). So the loop is open at the reactor (S10 is
  propagate's) and C-203 is fed the design's S20. Units simulated: E-102, D-101, X-101,
  K-101, M-101, M-102, M-201, C-203, C-204, E-301, R-301, E-302, D-301, K-301. Not checked at
  all: the phenol evaporator duty Q2 (2.87 MW), R-101, the lights column. Splitting V-101 into
  a mixer and a heater and C-202's duty into one stream would make them checkable (a flowsheet
  change, not done here).
- Tuning and disclosures: (1) C-204 does not solve at the design's reflux ratio 1 (D-013); the
  model runs it at 2.17 = 1.3 x DWSIM's minimum 1.669, a feasible value ASSUMED here, so C-204's
  duties in the run are not a test of the design's. (2) The key specs of C-203 and C-204 are
  the mole fractions of the design's own product streams; the design's CHCH in C-204's distillate
  is 0 and a key spec must exceed 0, so 1e-6 is used (DWSIM's minimum reflux 1.669, 1.659 and
  1.567 for 1e-6, 1e-4 and 1e-3; 1e-2 does not solve). No stage count was tuned: a shortcut
  column has none to set. The purge fraction of X-101 is the design's S14/S12 (0.0058152).
- Convention differences, recorded once and not physical: the flowsheet's pumps and let-down
  valves are implicit, so DWSIM carries the lowest inlet pressure forward. Streams after C-203
  run at 10 to 20 kPa(a) instead of 160 to 330, S03 and S04 at 10 kPa instead of 500 and 450, S08
  at 400 instead of 390 and S16 at 160 instead of 330 kPa(a) (S25 `given` 170 kPa). The
  conversions of R-301 are specified, so its duty is hardly touched (Q13 127.2 against 129.4 kW,
  -1.7 %).
- Differences the cross-check lists that are small and not critical: E-301 duty Q12 300.1 against
  305.9 kW (-1.9 %), R-301 Q13 -1.7 %, E-302 Q14 325.7 against 329.4 kW (-1.1 %), K-101 power
  86.1 against 85.6 kW (shaft 81.8 kW), K-301 7.8 against 7.9 kW, S07's temperature 433.9 against
  436.3 K, S04's 334.2 against 336.3 K: model choice (PR enthalpies against constant heat
  capacities and the 298 K heats of vaporization of scripts/balance.py).
- Nothing changes a product's purity or composition (the product column is excluded and
  S19 stays propagate's), so `lca/dataset.yaml`'s composition and the LCI fractions are untouched;
  no `lci/` file refers to this entry.

## D-013 The columns' minimum reflux and the open questions on C-202 to C-204 (2026-12-16)
Decision: the reflux ratios of D-009 are QUESTIONED for C-202 and C-204 and the plant is NOT
final while they stand (core ADR 0113). Critical units (sized or costed from the value, equipment
list): C-202 (3.46 MW reboiler), C-203 (0.76 MW), C-204 (0.31 MW HP steam), E-301, R-301.
- C-204, design reflux 1 against DWSIM's minimum 1.669: INFEASIBLE under this package; DWSIM
  does not solve the column at 1. At 1.3 x the minimum (2.17) its reboiler is 450.3 kW against
  the design's 306.6 kW (Q10, +46.9 %) and its condenser 458.1 against 327.7 kW (Q11, +39.8 %),
  with 54 theoretical stages (27.4 at total reflux). Source: MODEL CHOICE (a shortcut column
  with DWSIM's effective volatility) with a PROPERTY DATA part (CHCH's constants are
  estimates). Equipment is sized against the more demanding result, 450 kW (HP steam) and 458
  kW, with both values named; the design's 306.6/327.7 kW stay the flowsheet's (ADR 0110).
  CAUTION, the finding is not settled: an independent Underwood calculation we ran with the
  same constants (pure-component Peng-Robinson vapour pressures of thermo 0.6.1/chemicals 1.5.2,
  relative volatility of phenol to CHCH 7.8 at 400 K, the design's own split, saturated liquid
  feed) gives a minimum reflux of 0.13, so the design's 1 would be feasible; DWSIM's own
  minimum stages imply an effective volatility of only 1.6. The two disagree by a factor 13 and
  the cause (DWSIM's treatment of the user-defined CHCH, or its default kij) was not traced.
  C-204 is a 0.1 % by-product cut, so the open question is cheap to close: a measured or
  fitted VLE of phenol with the high boilers, or the Aspen result (ADR 0113 puts it first).
- C-202, design reflux 2 (D-009: 1.6 x a minimum of about 1.25 from a relative volatility of
  about 1.9): a PROBE, not part of the committed model. On a copy of this folder with the
  streams Q1 and P3 deleted (and C-202's `rx` and `power` ports), C-202 added as a shortcut
  column (light key CHN, heavy key CHOL, x(CHN) in the bottoms 0.090509, x(CHOL) in the
  distillate 0.000499708 from S19/S20, 10 and 20 kPa(a), total condenser), DWSIM reports a
  minimum reflux of 8.83 and 79.3 minimum stages; the design's 2 is INFEASIBLE under the
  package, and at 11.5 the reboiler is 16.4 MW and the condenser 16.5 MW against the design's
  3.46 MW (Q1 + Q6) and 4.29 MW (Q7 with P3): +375 %. DWSIM's minimum stages imply an effective
  CHN/CHOL volatility of 1.12; the vapour pressures of the same compounds (Peng-Robinson with
  thermo's critical constants) give 1.74 to 1.94 at 370 to 390 K and an independent Underwood
  minimum reflux of 1.2 to 1.5 for the design's split, as D-009's own 1.25. Source: PROPERTY DATA
  (the package's effective CHN/CHOL volatility; the cause, DWSIM's compound constants or its
  default kij, was not traced). Critical: C-202 is the largest duty of the plant and fixes the
  product purity. OPEN QUESTION. Sized against the more demanding of the two results with both
  named: DWSIM 8.83 / 16.4 MW, correlation-based 1.2-1.5 / the design's 3.46 MW. The equipment
  list names both; the flowsheet keeps the design's value. Closing it needs measured VLE of
  cyclohexanone with cyclohexanol at 10 kPa(a) (O-1) or the Aspen result.
- C-203, design reflux 3 against DWSIM's minimum 1.13: feasible (2.7 x the minimum). Its
  condenser and reboiler (Q9, Q8) are 738.8 and 710.4 kW against 787.3 and 757.5 kW (-6.2 %
  each): MODEL CHOICE (enthalpies and the 40 % cyclohexanone cut, D-014). Critical but not open:
  the design's value is the more demanding and stays the sizing basis. The independent Underwood
  minimum is 0.9 to 1.05, within 20 % of DWSIM's.
- C-201 and the reflux of 2 on the aqueous distillate (Q4, Q5) are not checked.

## D-014 The cyclohexanone cut of C-203, the dehydrogenation feed and the phenol recycle (2026-12-16)
Decision: the design's 40 % cyclohexanone overhead of C-203, "held in the bottoms by phenol's
maximum-boiling azeotrope" (D-006, ASSUMED, no VLE data read), is NOT reproduced by DWSIM: the
package has no parameter for that azeotrope and cyclohexanone is the lighter of the two, so
essentially all of it goes overhead (the shortcut column holds the CHOL and PHEN key specs and
the lighter cyclohexanone follows). Differences (DWSIM against design): S22 x(CHN) 0.0014
against 0.116; S21 (the cut to R-301) 1516.8 against 1370.6 kg/h (+10.7 %) with x(CHOL) 0.833
against 0.917; S28 1496.3 against 1351.7 kg/h (+10.7 %); S03 (the phenol recycle) 975.3 against
1121.3 kg/h (-13.0 %), x(CHN) 0.0015 against 0.119; S04 11892 against 12038 kg/h (-1.2 %).
Source: PROPERTY DATA (the missing phenol-cyclohexanone VLE, O-1/L-2). Critical: S21 sizes
E-301, R-301 and E-302 and K-301. OPEN QUESTION: until a measured or fitted VLE settles it,
those units are sized against the more demanding result, 1517 kg/h of cut (DWSIM) rather than
1371 (design), and the plant is not final. The flowsheet keeps the design's streams. If the
design's azeotrope share is wrong the cyclohexanone circulates through the dehydrogenation
instead of the phenol recycle, 10.7 % more mass through R-301 and a smaller recycle to R-101
(whose feed phenol is then 0.9497 against 0.9392 mole fraction in S04).
Also in this decision, the bottoms of C-204: S23 at 404.9 K (DWSIM, bubble point of the residue
at 15 kPa(a)) against the design's 450 K (ASSUMED, D-006): -45 K, PROPERTY DATA (CHCH's boiling
point is an estimate; chemicals packages 537.15 K for CAS 90-42-6 where this entry's Joback
estimate is 581.1 K, a 44 K inconsistency in the property data, O-5). Critical: that 450 K is the
reason C-204's reboiler takes HP steam. OPEN QUESTION; sized against the more demanding, 450 K,
so HP steam stays. S03's temperature 382.5 against 373.2 K is a convention (the design cools the
condensate to stay above phenol's melting point).

## D-015 The loop gas separator D-101 and the recycle gas (2026-12-16)
Decision: the Raoult flash of scripts/flash_splits.py (activity coefficients 1) puts 6.7 % of the
water in the loop gas; DWSIM (Peng-Robinson with its default kij) puts much more: the loop gas
S12 holds x(H2O) 0.00743 against 0.00102 (7.3x), the gas flow is 2120.5 against 2044.2 kg/h
(+3.7 %), the recycle S06 2108.1 against 2032.3 kg/h (+3.7 %), the mixed hydrogen S08 2602.2
against 2524.8 kg/h (+3.1 %), the crude S13 12442.7 against 12518.9 kg/h (-0.6 %) with x(H2O)
0.0254 against 0.0457. E-102's duty Q3 is 2687.4 against 2823.3 kW (-4.8 %, the design's is
the more demanding, so E-102 stays sized at 2823 kW). Source: MODEL CHOICE (an equation of state
with a water/organic kij against Raoult's law at gamma 1) with a PROPERTY DATA part: water in
organic liquids has activity coefficients well above 1, so DWSIM's direction is plausible, but
its kij were not checked against data. Critical: D-101, K-101 (power 86.1 against 85.6 kW, +0.5
%), E-102. Not open on the sizing (the design is the more demanding for E-102, and the K-101 power
differs by 0.5 %); the water in the recycle gas is 0.7 mol% not 0.1 mol%, no effect on the
reactor modelled. The flowsheet keeps the design's split.

## Method and dependency table

| step | status | basis |
|---|---|---|
| mass, component, element balances | done in cheme | cheme validate / process streams / propagate |
| hydrogenation and dehydrogenation (R101, R301) and their duties | done in cheme (conversion steps, core ADR 0059 on the ideal-gas data) | D-004, D-007, SRC-8 |
| separators D101, D301, C201 to C204 | done in cheme (component separators); the drums' fractions from a Raoult flash script, the columns' ASSUMED | D-005 to D-007 |
| hydrogen, phenol and cyclohexanol recycles | done in cheme (tears S06, S03, S21) | core ADR 0060 |
| phenol feed, fresh hydrogen, purge split | done in cheme (design specifications SP-RATE, SP-H2, SP-N2) | core ADR 0070 |
| other duties, power, mixer and compressor temperatures | balance script scripts/balance.py; reflux ratios, efficiencies and power ASSUMED | D-009 |
| VLE of the columns (azeotrope), stages | not done (no open parameters read); cross-checked by DWSIM Peng-Robinson shortcut columns (C-203, C-204) with open questions, C-201, C-202, V-101, R-101 excluded | L-2, D-012 to D-015 |
| LCI inventory | done; phenol and hydrogen linked, purge and residue gaps | D-011 |

## Core features used (core 1.13.0)

- Conversion steps (`reactor: conversion`) with three parallel reactions keyed on one component,
  and their duties on the elements basis from ideal-gas data (ADR 0059), one of them split over
  two energy streams with `energy_port` (R101: the evaporator's share given, the rest written).
- Component separators with fixed recoveries, a splitter whose fraction a design specification
  varies (ADR 0070), feeds with a follower (`with:`), a ratio target between two components of a
  stream, three tear streams solved together with the specifications (ADR 0060).
- `lca.yaml` with wastes and their treatment, `emission_exclusions`; the balance-output contract
  (library ADR 0027) for the script's values.

## Core limits hit (each a candidate core issue)

- L-1: no continuous distillation model: the four columns are component splits and their duties
  come from ASSUMED reflux ratios in the balance script (as vinyl-acetate-1's L-1).
- L-2: no property package covers phenol, cyclohexanone, cyclohexanol and water liquids or the
  phenol-cyclohexanone azeotrope; the duties rest on constant heat capacities and heats of
  vaporization at 298.15 K (D-009).
- L-3: no continuous flash separator in propagate: the drums D101 and D301 are component splits
  whose fractions a side script computes from a Raoult flash of the propagated inlet and which
  are copied by hand until they stop drifting (a design specification cannot vary a recovery,
  as caprolactam-1's L-4). Opened as ChemE-as-Code/core#397.
- L-4: propagate derives no mixer or compressor outlet temperature; the script solves them
  adiabatically and the flowsheet takes them from it (as vinyl-acetate-1's L-4).
- L-5: no thermal screening of a cooled fixed bed without kinetics: R-101's runaway is reasoned
  in D-008, not screened (as vinyl-acetate-1's L-3).

## Open inputs

| id | what | why it matters |
|---|---|---|
| O-1 | VLE of phenol/cyclohexanone/cyclohexanol/water (UNIFAC or measured), column stages and reflux | the columns' splits and duties, the phenol recycle's cyclohexanone |
| O-2 | the examples' temperatures, pressures and hydrogen ratio of SRC-1, a kinetic model of the hydrogenation | the per-pass figures, R-101's size and its runaway screening |
| O-3 | catalyst life, palladium loss and regeneration (SRC-2's air/hydrogen treatment) | the LCI's catalyst input |
| O-4 | heat integration: a feed/effluent exchanger on R-101, E-102's heat to the lights column | steam import (SRC-1's plant integrates its heat; its examples, 0.7 and 1.6 MJ/kg, differ by catalyst age) |
| O-5 | lights (benzene, cyclohexane) and heavies beyond the 0.1 %, their fate | effluent, residue, product quality |
| O-6 | hazards: shell-side level and temperature trips, relief, hydrogen and vacuum-air ingress, phenol exposure | HAZOP at basic engineering (D-008) |
| O-7 | the cyclohexane-oxidation route as a second entry (with benzene hydrogenation from btx-1) | adipic-acid-1's cyclohexane gap, a KA-oil producer |
