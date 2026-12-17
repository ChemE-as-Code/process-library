# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes. Library
issue ChemE-as-Code/process-library#1674. Built from open sources only (the register below); no
encyclopedia, licensed database or `process-library-sources` content was used. Numbers taken
from a source are facts restated in our own form; every estimate is marked ASSUMED. The stream
values live in `process/flowsheet.yaml` (design case), produced by `scripts/balance.py`; they are
not repeated here except where a decision rests on them.

## Source register

| id | source | used for |
|---|---|---|
| S-1 | US 6,248,902 B1 (Pantochim S.A., filed 1998, granted 2001), Google Patents | route, three adiabatic stages, MMA:GBL ratio, stage temperatures and residence times, pressure range, effluent analysis (selectivity), separation sequence, product specification |
| S-2 | US 7,227,029 B2 (BASF AG, 2007), Google Patents | the single-reactor alternative (not modelled), conversion and selectivity figures, product specification |
| S-3 | NIST Chemistry WebBook, SRD 69 | liquid formation enthalpies: NMP -265.73 kJ/mol (Steele et al. 1990), GBL -420.9 kJ/mol (Leitao et al. 1990), methylamine -47.3 kJ/mol (Cox and Pilcher 1970); water -285.83 kJ/mol (CODATA) |
| S-4 | PubChem (CIDs 13387 NMP, 7302 GBL, 6329 methylamine, 169986 N-methyl-4-hydroxybutanamide, 962 water) | identities, formulas, InChIKeys |
| S-5 | chemicals 1.5.2 and thermo 0.6.1 (Caleb Bell and contributors, MIT licence), read at run time | vapour pressures, heats of vaporization, liquid heat capacities, liquid densities, critical constants; the ChemSep NRTL set searched for binary pairs |
| S-6 | US 5,210,229 A (Tonen, 1993) and US 5,955,620 A (BASF, 1999), Google Patents | the BDO dehydrogenation route of the GBL estimate in the LCA (D-010) |
| S-7 | Commission Regulation (EU) 2018/588 (REACH Annex XVII entry 71) and the harmonised CLP classification of NMP (Repr. 1B) | hazard statement (D-011) |
| S-8 | methylamines-1 and 1-4-butanediol-1 of this library | MMA feed state; BDO product for the GBL estimate |

Nothing in this folder copies text, tables or figures from these sources.

## D-001 Route and boundary (2026-12-17)

Decision: NMP from gamma-butyrolactone (GBL) and anhydrous monomethylamine (MMA) in three
adiabatic liquid-phase stages without catalyst and without added water, as described in S-1:
stage I forms the open-chain hydroxyamide (N-methyl-4-hydroxybutanamide, NMH) quickly; stages II
and III close the ring to NMP with release of water. Separation: let-down, MMA recovery column
with recycle, dewatering column, NMP column with the heavy residue as bottoms. Boundary: GBL and
MMA at the battery limit to NMP at the product cooler's outlet, the reaction water and the
residue to treatment outside the boundary.
Reason: the GBL/MMA reaction is the route both open patents read describe; S-1 gives a complete
flowsheet with stage conditions and an effluent analysis.
Rejected: the single reactor at 320 to 380 C and 70 to 120 bar of S-2 (same chemistry; recorded
as the alternative and used for the product specification); processes adding water to the
reactor feed (more water to remove); routes from maleic or succinic derivatives (no open source
read, no library feed).
Assumptions: the light ends of S-1's analysis (0.7 mol%) are not separated as their own stream;
together with the heavies they are lumped into the residue (D-004).

## D-002 Capacity and product (2026-12-17)

Decision: 30 kt/a of NMP, 8000 h/a (3750 kg/h), both ASSUMED. Product 99.95 wt% NMP, 0.03 wt%
water, 0.02 wt% GBL (ASSUMED design specification), cooled to 40 C, delivered at 300 kPa(a)
(ASSUMED; the product pump is not modelled).
Reason: no open plant capacity was read; 30 kt/a is a world-scale order of magnitude for a
specialty solvent, stated as an assumption. The specification lies inside both patents' stated
specifications (S-1: at least 99.5 wt% NMP, water below 0.05 wt%; S-2: above 99.8 wt% NMP, GBL
below 0.05 wt%). GBL cannot be separated from NMP by distillation (S-1, their boiling points are
within 0.5 K), so the unconverted GBL stays in the product: the 0.02 wt% follows from the
conversion of D-005.

## D-003 Feeds and their producers (2026-12-17)

Decision: MMA from methylamines-1 (product:MMAP, anhydrous, its delivery state 600 kPa(a) and
315 K). GBL has no producer in the library: it enters as a bought feed, taken pure at 298.15 K
and atmospheric pressure (ASSUMED). In the LCA it links a stoichiometric estimate proxy from
1-4-butanediol-1's BDO (D-010), not a gap.
Reason: the BDO dehydrogenation to GBL is described in the open patents S-6 (S-6 calls it the
route now generally used); the library makes BDO, so a stoichiometric estimate is possible and
more informative than a gap. A library producer of GBL would take precedence over the proxy
automatically (ADR 0039).
Rejected: a library GBL process (out of scope of #1674); leaving the feed unlinked.
Assumptions: GBL impurities (such as methyl-GBL, which forms methyl-NMP, S-2) are not modelled.

## D-004 Reactions and the by-product surrogate (2026-12-17)

Decision: three reactions (process/reactions.yaml): AMID GBL + MMA -> NMH (stage I), CYC2 and
CYC3 NMH -> NMP + H2O (stages II and III). The by-products (lights and heavies) are lumped as
unconverted NMH, which leaves with the C-203 residue.
Reason: S-1's effluent analysis (mol%: NMP 43.7, MMA 9.8, water 44.8, lights 0.7, heavies 1.0,
NMH traces) gives the selectivity to NMP as 43.7 / (43.7 + 0.7 + 1.0) = 0.96256 on the GBL
converted. Lumping the 3.7 % non-selective share as NMH keeps C, H, N and O balanced without
inventing by-product structures; NMH is the heaviest well-defined species of the chemistry.
Assumptions: ASSUMED surrogate: the heavies' real molar mass and composition are unknown, so the
residue's carbon and mass are approximate. NMH has no open thermodynamic data: it is taken as
non-volatile and with NMP's heat capacity per kg (ASSUMED).

## D-005 Feed ratio, conversion and selectivity (2026-12-17)

Decision: MMA:GBL 1.2 mol/mol at the reactor inlet (S-1's example; the patent's range 1.05 to
1.4). Stage I converts GBL to NMH with GBL conversion 0.99978 (set so that the product holds
0.02 wt% GBL, D-002); stage II cyclises 80 % of the NMH (ASSUMED: S-1 gives no split between
stages II and III); stage III finishes the cyclisation to the overall selectivity of D-004. The
plant is scaled so that 3750 kg/h of NMP leave as product, with the NMP lost to waste water and
residue made in addition.
Reason: these are the only open figures for the three-stage route. S-2 reports above 99 % GBL
conversion and above 97 % selectivity for its single reactor, consistent in order of magnitude.
Assumptions: the stage II conversion (only the outlet temperature of stage II and the E-101
duty depend on it).

## D-006 Pressures, temperatures and reaction heat (2026-12-17)

Decision: reactors at 5100 kPa(a) inlet with 50 kPa pressure drop per stage (ASSUMED, inside
S-1's 40 to 60 ATE preferred range), stage I outlet 190 C (S-1 example), stage II inlet 250 C
(S-1 example). An interstage feed/effluent exchanger E-101 heats the stage I effluent to 250 C
with the stage II effluent; no fired heater or hot oil.
Reason and finding: the reaction heats follow from the open liquid formation enthalpies (S-3):
GBL + MMA -> NMP + H2O is -83.4 kJ/mol at 298 K. The NMH formation enthalpy is not open; the
script infers it from the adiabatic stage I outlet of 190 C, which puts stage I at -40.3 kJ/mol
and the ring closure at -43.1 kJ/mol. With an exothermic ring closure, stage II heats itself:
its outlet is 600 K, which is enough to preheat the stage II feed and still enter stage III at
551 K (inside S-1's 250 to 310 C stage III inlet range at its upper end), leaving at 566 K.
S-1 instead heats between the stages, which implies a near-thermoneutral or endothermic ring
closure. The two cannot both hold; the conflict is an open item (I-01). The design follows the
open thermochemistry, because S-1 gives no heat figures.
Assumptions: pressure drops; adiabatic reactors without heat loss; ideal mixing of the liquid.

## D-007 Separation train (2026-12-17)

Decision: let-down valve V-201 to 620 kPa(a) (ASSUMED) and adiabatic flash into C-201. C-201 at
600 kPa(a) top (ASSUMED, so that the MMA condenses on cooling water) recovers MMA overhead at
99.5 wt% (ASSUMED, the rest water) for recycle, leaving 500 ppm(wt) MMA in the bottoms (ASSUMED).
C-202 at 30/40 kPa(a) top/bottom (ASSUMED) takes the water overhead with all of the MMA left and
500 ppm(wt) NMP (ASSUMED); the bottoms carry 0.03 wt% water on the product basis. C-203 at
5/8 kPa(a) (ASSUMED) distils the product overhead; its bottoms hold all of the NMH surrogate
with 30 wt% NMP (ASSUMED) and run at NMP's boiling point at 8 kPa(a) plus 10 K (ASSUMED).
Reason: the sequence follows S-1 (MMA column, water column, NMP column with heavies in the
bottoms). Vacuum keeps the bottoms below about 450 K for colour (S-2 runs its NMP column bottom
at 100 to 140 C and 1 to 2 kPa). The purities are round engineering choices; S-1 and S-2 give
no column splits.
Assumptions: listed above; the vacuum systems and vents are not sized (lca.yaml exclusion).

## D-008 Utilities, duties and refluxes (2026-12-17)

Decision: cooling water 25/35 C with 5 K minimum approach, LP steam 450 kPa(a) (420.8 K) to the
C-203 reboiler, MP steam 1500 kPa(a) (471.4 K) to the C-202 reboiler (whose bottoms run at
442 K), all ASSUMED levels. Duties from column energy balances in scripts/balance.py:
- C-201 has no reboiler: the flashed feed (478.6 K, 46 % vapour) brings more heat than the
  products carry; the condenser takes the balance (426.6 kW), which sets the reflux at 7.4, 1.79
  times the Underwood minimum (4.14): a calculated, feasible reflux.
- C-202: Underwood gives no minimum reflux (negative, water and NMP far apart in volatility); a
  reflux of 0.5 is ASSUMED as a floor for the rectifying section.
- C-203: reflux 1.0, ASSUMED (no relative volatility for the NMH surrogate, so no Underwood
  minimum can be computed).
- E-301 cools the product from its bubble point at 5 kPa(a) to 40 C.
- Pumps P-101 and P-102: liquid volume times pressure rise, efficiency 0.65 and motor 0.95
  (ASSUMED).
Result: steam 0.381 kWh/kg (MP 0.142, LP 0.239), cooling 0.608 kWh/kg, power 0.0032 kWh/kg; the
plant energy balance closes to 0.0 kW on the script's enthalpies. All of the steam and 75 % of
the cooling duty (the C-202 and C-203 condensers) rest on the two ASSUMED refluxes.

## D-009 Thermodynamic model: a balance script, not DWSIM (2026-12-17)

Decision: every stream and duty comes from scripts/balance.py (ADR 0027) with an ideal liquid
(Raoult's law) and an ideal vapour, using thermo's pure-component correlations read at run time.
DWSIM (`cheme process simulate`) was not used.
Reason: none of the six binary pairs of GBL, MMA, NMP and water has interaction parameters in the
open ChemSep NRTL set that thermo ships (the script reports 0 of 6 at run time; no parameters
are written into any file), and NMH has no thermodynamic data at all. An NRTL simulation with
all pairs zero would be the same ideal model with more machinery and the false appearance of a
rigorous result.
Consequences: NMP/water and MMA/water are non-ideal; the column temperatures and duties are
screening values, possibly off by tens of percent. MMA's liquid heat capacity correlation is
capped at 400 K (ASSUMED), above which it extrapolates poorly.

## D-010 Preliminary LCI and the GBL estimate (2026-12-17)

Decision: gate-to-gate inventory from the design case by `cheme assess lca --write`. Mappings
(lca/mappings.yaml): MMA to methylamines-1 product:MMAP; GBL to a new shared estimate proxy
`gamma-butyrolactone` in lci/mappings.yaml (ADR 0039, basis stoichiometric:
C4H10O2 -> C4H6O2 + 2 H2, 1.0468 kg BDO per kg GBL as 1-4-butanediol-1's product:BDOP counted by
its BDO content, hydrogen a co-product with mass allocation, GBL taking 0.955 of the inputs);
MP and LP steam as heat delivered (steam-heat); residue to incineration level c60 (54.1 wt%
fossil carbon by the stream's composition, ADR 0054); power, cooling water and waste water
through their registry slugs.
Reason: the proxy is the smallest honest link for a feed without a producer. It leaves out the
dehydrogenation's selectivity losses, heat, catalyst and distillation, so the GBL burden is a
lower bound (recorded in the proxy's source). The existing open background activity
gamma-butyrolactone-bdo-dehydrogenation (lci/open) is the same route for the open variant.
Rejected: a gap for GBL (the library has what the estimate needs); crediting the hydrogen by
substitution (no use for it is modelled).

## D-011 Hazardous substances (2026-12-17)

NMP is classified toxic for reproduction (Repr. 1B, harmonised CLP) and its use is restricted
under REACH Annex XVII entry 71 (S-7). MMA is an extremely flammable, toxic and corrosive
liquefied gas; V-101, P-102, C-201 and the recycle hold it at about 6 bar. The reactors hold hot
liquid at about 50 bar and up to 600 K, with an exothermic reaction (D-006): loss of MMA feed or
an excess of it changes the stage temperatures. No HAZOP at the concept stage.

## D-012 Family, benchmarks and consumers (2026-12-17)

Family nitrogen-organics. Two KPIs in benchmarks/nitrogen-organics.yaml (nmp-specific-gbl,
nmp-specific-mma), both `no_open_reference`: S-1 is the dataset's own basis and S-2 gives a
single reactor's conversion and selectivity, not a plant's consumption. The stoichiometric floors
(0.8684 kg GBL and 0.3133 kg MMA per kg) are limits; the dataset sits 6.0 % and 6.1 % above them.
Market: markets/n-methyl-2-pyrrolidone.yaml, GLO, this process at an ASSUMED share of 1.0.
Consumers: acetylene-1 (feed:NMP) and butadiene-1 (feed:NMPM) use NMP as solvent make-up.
butadiene-1's make-up links the new Atlas market by its registry slug without a mapping change
(only its comment was updated). acetylene-1's is kept on the shared background entry
(`atlas: false` in its lca/mappings.yaml): the GBL proxy rests on 1-4-butanediol-1, whose Reppe
route takes acetylene-1's acetylene, so the Atlas link would close a loop through an estimate
proxy, which the LCI build refuses (ADR 0039). A library GBL producer that does not go through
acetylene would lift this (I-04).

## ASSUMED values (summary)

1. capacity 30 kt/a and 8000 h/a (D-002); 2. turndown 60 % (design basis); 3. product
specification 99.95/0.03/0.02 wt% (D-002); 4. product delivery 40 C, 300 kPa(a) (D-002); 5. GBL
pure (D-003); 6. GBL feed state 298.15 K, 101.325 kPa(a) (D-003); 7. by-products lumped as NMH
(D-004); 8. NMH non-volatile, with NMP's heat capacity per kg (D-004); 9. stage II conversion 0.80
(D-005); 10. reactor inlet pressure 5100 kPa(a) (D-006); 11. 50 kPa drop per stage (D-006);
12. adiabatic reactors, ideal mixing (D-006); 13. let-down to 620 kPa(a), C-201 at 600 kPa(a)
(D-007); 14. 99.5 wt% MMA in the recycle (D-007); 15. 500 ppm MMA in the C-201 bottoms (D-007);
16. 500 ppm NMP in the waste water (D-007); 17. 30 wt% NMP in the residue (D-007); 18. C-202 at
30/40 kPa(a) (D-007); 19. C-203 at 5/8 kPa(a) (D-007); 20. residue at boiling point plus 10 K
(D-007); 21. C-202 reflux 0.5 (D-008); 22. C-203 reflux 1.0 (D-008); 23. pump efficiency 0.65 and
motor 0.95 (D-008); 24. utility levels and approaches (D-008); 25. ideal-solution model (D-009);
26. MMA heat capacity capped at 400 K (D-009); 27. service life 25 a (lca.yaml); 28. market share
1.0 (D-012).

Calculated by the script from these and the sources: the feeds, the recycle, every stream state,
the reaction heats, the E-101 duty, the reactor outlet temperatures, the C-201 reflux and every
duty.

## Open items

- I-01: the reaction heat conflict of D-006 (exothermic ring closure by NIST data against the
  interstage heating of S-1); a measured heat of the cyclisation or an open NMH formation
  enthalpy would settle it. The stage II outlet (600 K) is above S-1's stage III inlet range.
- I-02: interaction parameters for NMP/water, MMA/water and GBL/NMP (measured VLE) to replace the
  ideal model; then simulate in DWSIM.
- I-03: the by-products' identity and amount (only one effluent analysis read); the residue's
  NMP content and the C-203 reflux.
- I-04: a library GBL producer (BDO dehydrogenation) to replace the estimate proxy.
- I-05: vacuum systems, vents and their treatment; the product pump.
- I-06: an open source for a plant's specific consumptions (benchmarks).
