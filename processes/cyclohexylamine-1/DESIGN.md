# Design decisions

Cyclohexylamine by aniline hydrogenation, candidate issue ChemE-as-Code/process-library#1438.
Built from the sourced concept draft of 2026-12-10 (cheme-as-code 1.3.0 then) and ported into the
public library on 2026-12-16 with cheme-as-code 1.17.0. One entry per decision: what, why, what
was rejected, what it assumes. Numbers live in `process/*.yaml`; this file keeps the reasons.

## Source register

Facts are restated in our own words; no table, figure or text is copied.

| id | source | locator | read | used for |
|---|---|---|---|---|
| SRC-1 | Ullmann's Encyclopedia of Industrial Chemistry, Amines, Aliphatic, DOI 10.1002/14356007.a02_001.pub3 | Sec. 5 Cycloalkylamines, Cyclohexylamine, pp. 20-21 (also p. 23 for dicyclohexylamine) | re-read in the article text on 2026-12-16 | routes, 6 MPa / 230 C / Raney cobalt, yield >96 %, alternative routes and pressures, purity >99.5 %, azeotrope with water (44.2 % amine, 96.4 C), boiling point 134.5 C, market about 100 kt/a, materials of construction, storage under nitrogen |

Nothing in the article gives a stream table, a conversion per pass, a heat of reaction, a
capacity of a plant or any distillation data for this product.

## D-001 Route and boundary (2026-12-10)
Decision: aniline hydrogenation (C6H5NH2 + 3 H2 -> C6H11NH2) at 6 MPa and 230 C over Raney cobalt
treated with CaO and Na2CO3, the one route of the article with a stated yield (above 96 %) and
conditions (Sec. 5, p. 20). Boundary: aniline and hydrogen in; cyclohexylamine, dicyclohexylamine,
purge gas and utilities out.
Rejected (noted only): cyclohexanol amination with at least 3 mol ammonia and circulating hydrogen
over supported cobalt at 20 MPa and 220 C (p. 21; no yield stated); cyclohexanone amination at
0.1-20 MPa (p. 21); phenol amination/hydrogenation over Rh or Ni (p. 21); noble-metal catalysts
at lower temperature or pressure (p. 20-21); Ru-xantphos, Cu/Ni/Al2O3, Ni catalysts for the
alcohol route. They are the library's route variants if the issue asks for them.

## D-002 Capacity (2026-12-10)
Decision: 20 kt/a at 8000 h/a (2500 kg/h). ASSUMED: the article only gives a world market of about
100 kt/a (p. 21); a fifth of it is a single mid-size train. Not a plant figure.

## D-003 Feeds (2026-12-10)
Decision: aniline and hydrogen as pure boundary feeds at 300 and 3000 kPa(a), 303 K. ASSUMED.
Aniline would come from aniline-1 of this library.

## D-004 Reactor model (2026-12-10)
Decision: a cheme conversion reactor with two reactions: hydrogenation to cyclohexylamine and a
lumped step 2 C6H7N + 6 H2 -> C12H23N + NH3 for dicyclohexylamine, which the article names as the
by-product (p. 23) with its condensation 2 C6H11NH2 -> (C6H11)2NH + NH3. The lump is a
bookkeeping choice, not a mechanism. Temperature and pressure (503 K, 6 MPa) and the >96 % yield
are the article's; the pressure is read as absolute (the article does not say). ASSUMED: per-pass
aniline conversion 0.98 and selectivity 0.965 (so the overall yield with the aniline recycle is
0.965, meeting ">96 %"). The article gives yield, not conversion or selectivity separately.

## D-005 Hydrogen ratio and loop (2026-12-10)
Decision: 6 mol hydrogen per mol aniline at the reactor inlet (twice the stoichiometric 3);
the loop pressure drop 0.3 MPa on the feed side, 0.1 MPa across reactor and cooler (ASSUMED
all). The article states circulating hydrogen only for the alcohol route; it is assumed here
for the aniline route.

## D-006 High-pressure separator and recycle (2026-12-10)
Decision (values superseded by D-011): separator at 313 K: all hydrogen in the gas, 95 % of the ammonia in the gas, 5 % in the
liquid, no amine vapour in the gas and no dissolved hydrogen in the liquid (ASSUMED sharp
split; no solubility or VLE data). 10 % of the gas is purged (ASSUMED) so that ammonia, formed
with the by-product, does not accumulate: at steady state the recycle gas holds about 3.5 mol%
ammonia. Ammonia in the recycle may harm the catalyst or help selectivity; the article says
nothing (O-03).

## D-007 Distillation (2026-12-10)
Decision (splits superseded by D-011; pressures kept for column 1): column 1 (110 kPa(a)): ammonia, 99.9 % of the cyclohexylamine and 0.1 % of the aniline
overhead as the product; column 2 (120 kPa(a), reboiler MP steam): 99.5 % of the aniline and
0.5 % of the dicyclohexylamine overhead, recycled to the feed, the rest of the dicyclohexylamine
and aniline as bottoms. All splits, pressures and temperatures are ASSUMED sharp values with no
VLE; the product model purity is therefore a consequence (99.9 wt% cyclohexylamine, 0.1 wt%
ammonia), above the article's >99.5 %. The ammonia left in the product may need a stripper
(O-02); the article lists ammonia and water as contaminants of the commercial product.

## D-008 By-products (2026-12-10)
Decision: dicyclohexylamine (about 83 kg/h) leaves as a saleable by-product (category by_product);
the article gives it as a by-product (p. 23). The purge gas leaves as off gas. No process water
or wastewater arises in the model.

## D-009 Reactor heat (2026-12-10)
Decision: the hydrogenation heat goes to cooling water as a placeholder energy stream without a
duty; raising steam from it is the likely design (open, O-05). The article only calls the
hydrogenation exothermic implicitly; no heat of reaction is recorded.

## D-010 Utilities (2026-12-10)
Decision: HP steam 4000 kPa(a) (523.5 K saturation, IAPWS-IF97) for the feed preheater, MP steam
1500 kPa(a) (471.4 K) for the reboilers, cooling water 25/35 C, electric drives. ASSUMED levels.
No duty is given (O-05).

## D-011 DWSIM as primary simulator (2026-12-16)
Decision: the flowsheet is simulated with `cheme process simulate` (DWSIM 9.0.5, Peng-Robinson,
`process/simulation.yaml`); every stream value other than the two feeds, and every duty, is a
`calculated` DWSIM result. The hand balance of D-004 to D-008 is superseded (it is kept above as the
first design and as the comparison below).
Package: Peng-Robinson, as the executable substitute of PR-MHV2 that the selection recommends for a
polar mixture at 63 bar(a) (core's method selection, recorded as `method_selection`). One package for
the 63 bar hydrogen loop and the near-atmospheric columns. Not qualified by core for these amines
(ADR 0113): the results are a concept balance. No interaction parameters are set.
Scope: everything is simulated (feed pump and compressor, preheater, conversion reactor in outlet-
temperature mode, effluent cooler, high-pressure flash, gas split and recycle compressor, let-down
valve, a new flash drum V-102, two columns). Nothing is excluded. Recycles torn at S15 (hydrogen) and
S18 (aniline), both converged.
Compounds: aniline, hydrogen and ammonia are in DWSIM; cyclohexylamine and dicyclohexylamine are not,
so they are user-defined compounds (`simulator_compound: user-defined`, ADR 0106): critical
constants, ideal-gas heat capacity (Joback, estimated) and formation data from chemicals/thermo.
Cyclohexylamine: the vapour pressure is a two-constant fit (max 4.8 %) to the Landolt-Boernstein
Antoine set of thermo, extended above 408 K with the scaled Ambrose-Walton estimate (ASSUMED fit,
materials.yaml); the Antoine form itself made DWSIM's shortcut-column bubble point return a nonsense
temperature (42 K). Dicyclohexylamine: no vapour-pressure data in the open sets; an Ambrose-Walton
two-constant fit is an ESTIMATE (ASSUMED; it matters only in the aniline column bottoms).
Changes to the flowsheet that the simulation required: (1) reactions HYD and DCHA are `phase: mixed`
(the reactor inlet is two-phase; a liquid-phase conversion reaches only 0.74 instead of 0.9457);
(2) a flash drum V-102 at 110 kPa(a) after the let-down valve, with the flash gas (about 5.7 kg/h:
hydrogen 0.83, ammonia 0.15 mole fraction, 1.8 mol% amine vapour) to a new off-gas product FG:
the liquid carries 2.9 mol% dissolved hydrogen and 1.5 mol% ammonia out of the 59 bar separator, and
hydrogen in the column feed breaks the shortcut column's bubble point; (3) the aniline column is a
rigorous column (16 stages, reflux ratio 0.5, bottoms 83 kg/h) at 8/12 kPa(a): the shortcut column's
bottoms composition summed to 1.0013 (the flowsheet accepts 0.001) and a 120 kPa(a) column needed a
538 K reboiler, above the MP steam level (the vacuum bottoms are 447 K, 24 K below MP steam).
Column 1 stays a shortcut column (reflux 0.40 = 1.3 x the minimum 0.31; about 24.5 stages); C-202's
rigorous stages come from the shortcut estimate (minimum 6.4, about 16 stages at 1.3 x 0.36).
Differences from the hand balance (D-004 to D-008): the two feeds are unchanged (aniline 2430 kg/h,
hydrogen 174 kg/h) and the product is 2499.8 kg/h; ammonia stays mostly in the liquid (the recycle gas
holds 0.5 mol% ammonia, not 3.5 %; the hand split put 95 % of it in the gas), so the purge is 15.8
kg/h (hand balance 21.5) and 0.19 wt% ammonia leaves with the product (99.81 wt% cyclohexylamine,
above the article's more than 99.5 %); the purge gas carries 2.3 wt% amine vapour. The heat of
hydrogenation is 1413 kW (to cooling water as placeholder, D-009); duties: preheater 568 kW, effluent
cooler 551 kW, reboilers 558 + 6 kW, condensers 406 + 11 kW, power 83 kW.
Known weak spots: no kij, hydrogen and ammonia solubility in the amines (the flash and the
separator), the estimated vapour pressures, the sharp key specs of the shortcut column C-201, no
amine-water behaviour (no water enters), the recycle aniline leaves C-202 at 8 kPa(a) and the mixer
takes the lowest inlet pressure (a recycle pump to 300 kPa is not modelled). The energy balance is
closed by DWSIM (reactor on a formation basis, residual 0.1 kW); the reactor duty to cooling water at
503 K is a placeholder (steam raising likely).

## ASSUMED values (count 17)
Capacity (2500 kg/h) and 8000 h/a; feed purities and conditions; per-pass conversion 0.98;
selectivity 0.965; hydrogen ratio 6; loop pressure drops; separator temperature; NH3 gas split
95 %; purge fraction 10 %; column 1 splits (CHA 99.9 %, ANI 0.1 %); column 2 splits (ANI
99.5 %, DCHA 0.5 %); column pressures; every temperature other than the reactor's; utility
levels; the pressure basis (absolute) of 6 MPa; the lumped DCHA reaction. Dossier flags: none of
the used values was `derived`, `uncertain` or `check original`; the 6 MPa, 230 C, >96 % yield and
purity values were re-read in the article text.

## Open items
(O-05 and O-06 below are closed by D-011 and the registry entries of 2026-12-16; they are kept as the record.)
- O-01 Plant-scale data for aniline hydrogenation (conversion per pass, selectivity, hydrogen
  ratio, catalyst life, reactor type): patents, BREF-type documents or other Ullmann articles
  (Amines, Aromatic; aniline).
- O-02 VLE and LLE of cyclohexylamine, aniline, dicyclohexylamine, ammonia, water (DECHEMA,
  Dortmund Data Bank), the cyclohexylamine-water azeotrope, and a real column design.
- O-03 Heat of reaction, rate law, effect of ammonia on the catalyst, the dicyclohexylamine split.
- O-04 Water and its handling if the cyclohexanol route is chosen (water forms there; the
  azeotrope at 44.2 wt% amine stated in the article matters).
- O-05 Energy balance: no duty, no enthalpies, no property method (no package of cheme covers
  these amines); `cheme process energy` reports "not evaluable".
- O-06 Registry entries for cyclohexylamine, dicyclohexylamine are missing in
  `chemicals/chemicals.yaml`; `process.yaml` chemistry.outputs holds only a purge-gas placeholder (the products are missing there).
  The coordinator must add the entries before this draft is built into the catalog.
