# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes. Numbers
live in `process/flowsheet.yaml` and `scripts/balance.py`; this file keeps the reasons. Every
estimate is marked ASSUMED here and in the YAML; the list of them is at the end.

## D-001 Route: steel scrap in hydrochloric acid, then chlorination (2026-12-17)
Decision: iron(III) chloride as a 40 wt% solution from steel scrap dissolved in dilute
hydrochloric acid (Fe + 2 HCl -> FeCl2 + H2), followed by chlorination of the iron(II) chloride
liquor (2 FeCl2 + Cl2 -> 2 FeCl3) in a column with a large recycle of product solution and a
vacuum flash that removes the water the reaction heat boils off. The arrangement and its
operating conditions follow the continuous example of Atochem's patent US 5,547,637 A (Example 1;
the parent US 5,422,091 A describes the same scheme).
Reason: (1) it is the only route for which an open source gives a complete continuous example with
flows, temperatures and pressures; the example closes: 170 kg/h of HCl gives 378.1 kg/h of FeCl3,
and its 82.7 kg/h of chlorine is the stoichiometric 82.65 kg/h, so the balance could be checked
rather than trusted; (2) an industrial plant of this kind is documented: CAC's plant at Shuaiba,
Kuwait, started at the end of 2021 and makes 20 kt/a FeCl3 as a 40 % solution from iron scrap,
hydrochloric acid and chlorine (Chemical Engineering, February 2022); (3) its feeds have library
producers (hydrochloric acid from hydrogen-chloride-1, chlorine from chlor-alkali-1), and scrap is
cut off as a recycled input.
Rejected: chlorination of spent steel pickling liquor (FeCl2 + HCl). The US EPA's 2022 ferric
chloride supply chain profile calls it the most common starting material in North America, but
the liquor must first be concentrated (UCB, US 4,066,748 A), its composition varies with the
pickling line, and it is the waste of another system, whose allocation would decide the result;
it stays an open item (I-03). Oxidation of FeCl2 with oxygen and FeCl3 as a by-product of the
chloride TiO2 process: no open example with flows was found.
Assumptions: the patent's example is representative of an industrial plant (ASSUMED: one
example, not a plant report).

## D-002 Capacity, strength and operating time (2026-12-17)
Decision: 50 kt/a of 40 wt% solution (20 kt/a FeCl3, 6250 kg/h of solution) in 8000 h/a.
Reason: the size of the Shuaiba plant (D-001), the one plant of this route with an open capacity.
40 wt% is the commercial strength the patent and the Shuaiba plant name, and the strength the
library's consumers state (lci/mappings.yaml `ferric-chloride`).
Assumptions: 8000 h/a ASSUMED (continuous plant, a common library basis); the capacity is a
choice for a generic plant (ASSUMED), not a market study.

## D-003 Feeds (2026-12-17)
Decision: scrap counted as iron (Fe) at ambient; 33 wt% hydrochloric acid from hydrogen-chloride-1
(its product grade, delivered at 250 kPa(a)); dry chlorine from chlor-alkali-1 with its stated
oxygen content, let down to the column; process water (linked to demineralised water) for the
dilution. The acid and water flows are set by two design specifications (product rate and
strength); the scrap and chlorine follow the acid at fixed ratios.
Reason: the acid and chlorine grades match the library's producers, so the LCI links them kg for
kg; the patent's acid is about 20 wt% after dilution, which the dilution tank reproduces (19.75 wt%).
Assumptions: scrap is pure iron; its carbon, alloying elements, oxide and the insoluble residue are
not modelled (ASSUMED, I-02). Feed temperatures and pressures ASSUMED (ambient, as delivered).
Process water is pure water (ASSUMED). The scrap feed is set a hair below the stoichiometric
ratio to the acid, so that all iron fed dissolves and a trace of free acid remains (S20 holds
3e-9 HCl). This is a modelling choice that deviates from the source: US 5,547,637 A keeps iron in
stoichiometric excess at all times, so that no hydrochloric acid remains in the liquor (its
Example 1 charges turnings greatly in excess beforehand). In the model the excess iron is the bed
held in R-101, an inventory that is not fed beyond what dissolves; the steady-state feed equals
the iron consumed (ASSUMED, A-21). The effect on the balance is negligible.

## D-004 Digestion (2026-12-17)
Decision: R-101 at 40 C and atmospheric pressure; all iron fed dissolves; the hydrogen leaves
saturated with water at 40 C (water share of the liquor 0.478 %, IAPWS-95 vapour pressure from
`chemicals`), with no HCl. The reaction heat is removed with cooling water.
Reason: US 5,547,637 A digests at atmospheric pressure and gives the acid's temperature as a range,
20-50 C, preferably 35-45 C; 40 C is a point chosen in the preferred range (ASSUMED, A-22), not a
value of the patent (its Example 1 states no digestion temperature). The patent gets complete
conversion of the acid by keeping iron in excess; the model instead dissolves all the iron fed and
leaves a trace of acid (D-003, a deviation for the steady-state balance, A-21).
Assumptions: complete conversion of the iron fed ASSUMED (A-07); HCl vapour in the off-gas left out
(ASSUMED, A-08: the gas leaves over the exhausted liquor, but neither its HCl nor the breathing of
the acid dilution tank T-101 is estimated; declared as the LCA exclusion `hcl-vapour`, I-06); the
vent is not scrubbed in the model.

## D-005 Chlorination (2026-12-17)
Decision: C-201 absorbs the chlorine completely and converts 99.5 % of the FeCl2 (0.157 wt% FeCl2
left in the product); the chlorine's oxygen leaves at the top; the column runs adiabatic at
110 kPa(a) (simulation.yaml).
Reason: the patent reports full absorption with a small FeCl2 residue; the commercial product
carries some FeCl2.
Assumptions: 99.5 % ASSUMED (patent order of magnitude, not a stated figure); water vapour in the
oxygen vent (about 1.4 kg/h) neglected (ASSUMED); the caustic chlorine scrubber for upsets is not
modelled (I-06).

## D-006 Recycle, flash and condensate (2026-12-17)
Decision: 85.7 % of the flashed solution returns to the column (S-301), the liquor is heated to
70 C before the column (E-201), V-301 flashes at 20 kPa(a) and 70 C (all from Example 1). The
water evaporated is what the chlorination heat boils off, calculated by `scripts/balance.py`; it is
condensed (E-301) and returned to the acid dilution, so the plant has no liquid effluent in
normal operation. Two tear streams (S18, S22) close the loops (Wegstein).
Reason: the patent's scheme uses the reaction heat for concentration. Check against the example,
like with like: Example 1 feeds 680 kg/h of water with its acid and its product holds 545 kg/h, so
135 kg/h of water leaves per 379 kg/h FeCl3 (0.356 kg/kg; the patent states no evaporation figure,
this is a difference of its flows), and that removal includes the water carried off with the
digester's hydrogen. Here the flash and the digester vent remove (827.8 + 21.9)/2500 = 0.340 kg per
kg FeCl3 (-4.6 %; the flash alone 0.331). The column outlet is 85.7 C against 82 C in the patent
(+3.7 K). Both are within what the simplified enthalpy basis of D-007 can resolve.
Assumptions: condensate subcooled 15 K to 45 C (ASSUMED); product cooled to 40 C for storage
(ASSUMED).

## D-007 Thermodynamic simplifications (2026-12-17)
Decision: no electrolyte property package (core has none for FeCl2/FeCl3 solutions). Heats of
reaction from aqueous-ion enthalpies of formation at infinite dilution: Fe2+ -90.0 and Fe3+
-49.0 kJ/mol (Parker and Khodakovskii 1995, J. Phys. Chem. Ref. Data 24, 1699), Cl- -167.080 kJ/mol
(CODATA Key Values 1989), giving -90.0 kJ per mol Fe dissolved and -126.08 kJ per mol FeCl3
formed. Liquid heat capacities by an additive rule: water 4.18, dissolved salts 0.6, HCl
0.8 kJ/(kg K). Water's vapour pressure and latent heat from IAPWS-95 (`chemicals` 1.5.2 /
`thermo`).
Reason: the only open, citable basis; the patent check of D-006 shows it is adequate for a
concept balance.
Assumptions: infinite-dilution heats for 30-40 wt% solutions and no heats of dilution or mixing
(ASSUMED, I-01); the cp rule (ASSUMED).

## D-008 Utilities and drives (2026-12-17)
Decision: low-pressure steam at 450 kPa(a) for E-201; cooling water 25/35 C for R-101, E-301 and
E-302; electric pumps (P-101, P-201, P-301, P-302) with differential pressures of 200-400 kPa and
50 % efficiency; a liquid-ring vacuum pump K-301 of 7.5 kW for the flash.
Reason: usual utility levels of a chemical site; the vacuum by a pump keeps the steam balance to
one user.
Rejected: the patent's steam ejector, which would add motive steam (an equal-or-larger burden at
this size) and a contaminated condensate.
Assumptions: all utility levels, approaches, pump heads, densities and efficiencies ASSUMED;
the vacuum pump power ASSUMED (no sizing yet).

## D-009 Hydrogen vent (2026-12-17)
Decision: the digester hydrogen (0.0050 kg per kg of solution) is vented to atmosphere and counted
as an emission (biosphere hydrogen).
Reason: at this size its recovery is not worth a compressor; vented as the industrial description
implies. Hydrogen has no GWP100 factor in the method used, so the LCA warns that it is
uncharacterised (as in hydrogen-chloride-1).

## D-010 LCI, mappings and the library's consumers (2026-12-17)
Decision: the LCA is gate-to-gate per kg of 40 wt% solution, cut-off. Scrap is a cut-off recycled
input (`steel-scrap`), the acid and chlorine are pinned to hydrogen-chloride-1 and chlor-alkali-1,
the water to the demineralised-water market, steam as heat. The shared `ferric-chloride` entry of
lci/mappings.yaml gets an open target: this dataset with `content: {component: FeCl3, fraction:
0.4}` (ADR 0043/0052), so a consumer counting FeCl3 without water takes 2.5 kg of solution per kg.
It replaces the Tier-0 estimate `ferric-chloride-scrap-iron-chlorine`, which stays published (ADR
0063). The default (licensed) build keeps the ecoinvent market. The vents list Fe, FeCl2 and FeCl3
at 0 kg; they are declared zeros in lci/mappings.yaml `pass_through`. The vents' water, oxygen,
chlorine and HCl also pass through there, each entry naming this plant's own case: the digester's
water vapour, the chlorine's oxygen, the chlorine absorbed in C-201 (0 kg) and the HCl vapour that
is not modelled (0 kg only for that reason, declared as the exclusion `hcl-vapour`, I-06).
A market `markets/ferric-chloride.yaml` (share 1, ASSUMED) makes ferric-chloride-1 the automatic
Atlas producer of `ferric-chloride`. Because its product is the 40 % solution while the consumers
count FeCl3 without water, an automatic link would be kg for kg and understate the FeCl3 2.5-fold.
So cocarboxylase-1 (`consumable:ferric-chloride`) and cyanocobalamin-1
(`consumable:effluent-ferric-chloride`) pin this dataset with the same `content` in their own
lca/mappings.yaml, in both builds. utility-wwtp's `feed:ferric-chloride` is marked `atlas: false`
in a new lca/mappings.yaml instead of pinned: the library's utility tests build the utilities in a
fixture without ferric-chloride-1, where a pin is an error; it links ferric-chloride-1 at its FeCl3
content through the open target, and keeps the background market in the default build. vcm-1
counts its catalyst at 0 per year (an exclusion), so it needs no link. Both LCI builds (`--strict`
and `--background open`) pass with these links, and the linked amounts are 2.5 times the FeCl3
counted (checked in the build). Any future consumer of `ferric-chloride` that counts FeCl3 must
pin with `content` or set `atlas: false`; tests/test_lci_dataset_link_content.py fails for a
consumer in a `process.yaml` that does neither (open item I-07).
The product and the market carry the registry grade `ferric-chloride/solution-40` (counted by mass
of the solution), so the exported market and activity name the 40 wt% solution; the substance
`ferric-chloride` keeps the anhydrous FeCl3 basis. The grade alone does not protect a consumer: an
input that names only the substance takes the market of the first candidate's grade
(docs/markets.md, Chaining Atlas processes, step 2), so it would still be linked kg for kg; only an
input that names another grade is refused. Hence the per-consumer `content` pins stay.
Assumptions: market share 1 ASSUMED (no route statistics read; I-03); 25 a service life
ASSUMED; no construction inventory.

## Assumed values (ASSUMED), with the decision that holds each

| # | value | decision |
|---|---|---|
| A-01 | operating time 8000 h/a | D-002 |
| A-02 | capacity 50 kt/a of solution (plant size of the Shuaiba example) | D-002 |
| A-03 | the patent example stands for an industrial plant | D-001 |
| A-04 | scrap is pure iron, no residue | D-003 |
| A-05 | feed temperatures and pressures (ambient, as delivered) | D-003 |
| A-06 | process water is pure water | D-003 |
| A-07 | complete conversion of the iron fed | D-004 |
| A-08 | no HCl in the digester off-gas (not estimated; LCA exclusion `hcl-vapour`, I-06) | D-004 |
| A-09 | 99.5 % FeCl2 conversion | D-005 |
| A-10 | no water in the oxygen vent | D-005 |
| A-11 | heats of reaction at infinite dilution, no heats of dilution or mixing | D-007 |
| A-12 | additive liquid heat capacity rule | D-007 |
| A-13 | condensate subcooled to 45 C | D-006 |
| A-14 | product cooled to 40 C | D-006 |
| A-15 | steam level 450 kPa(a), 10 K approach | D-008 |
| A-16 | cooling water 25/35 C, 5 K approach | D-008 |
| A-17 | pump differential pressures, densities, 50 % efficiency | D-008 |
| A-18 | vacuum pump 7.5 kW (instead of the patent's ejector) | D-008 |
| A-19 | market share 1 for this route | D-010 |
| A-20 | 25 a service life | D-010 |
| A-21 | scrap fed a hair below stoichiometric, the iron excess held as a bed in R-101 (a deviation from the patent's iron excess) | D-003 |
| A-22 | digestion at 40 C, a point chosen in the patent's preferred 35-45 C | D-004 |

Calculated, not assumed: every stream flow and composition (core `propagate` with two design
specifications and two tears), the water evaporated, the column outlet temperature and the four
heat duties (scripts/balance.py, ADR 0027), from the cited reaction enthalpies and IAPWS water data.
How much of the energy rests on assumptions: the steam (E-201) rests entirely on the cp rule
(A-12); the cooling duties use the cited reaction heats and IAPWS latent heat but their sensible
parts and the infinite-dilution basis are ASSUMED (A-11, A-12), the product cooler (about 14 % of
the cooling) entirely on the cp rule; the electricity (pumps and vacuum, about 16 kW) is ASSUMED
throughout (A-17, A-18).

## Open items

- I-01 Heats of dilution and mixing of the concentrated FeCl2 and FeCl3 solutions; an electrolyte
  model or measured enthalpies would replace A-11 and A-12.
- I-02 Scrap quality: residue, alloying elements and heavy metals carried into the product and
  the filter cake (its disposal is not in the inventory).
- I-03 The pickle-liquor route and route shares for the market.
- I-04 Heat integration: the product (E-302) could heat the liquor (E-201).
- I-05 Materials of construction (rubber- or plastic-lined steel, titanium for wet chlorine).
- I-06 HCl vapour over the acid and digester, the chlorine vent scrubber and the water in the
  vents. The vent's HCl is 0 kg in the inventory only because it is not modelled (A-08); it is
  declared as the exclusion `hcl-vapour`, and lci/mappings.yaml `pass_through` HCl says so for
  this plant. An ASSUMED estimate (HCl partial pressure over the acid and the liquor at 40 C,
  carried by the hydrogen, after the water scrubber practice uses) from an open vapour-liquid
  equilibrium source would replace the exclusion with an elementary emission.
- I-07 Consumers count `ferric-chloride` as FeCl3 without water; this producer and its market
  deliver the grade `ferric-chloride/solution-40`. The grade names the product correctly but does
  not stop an automatic kg-for-kg link from a consumer that names only the substance (it takes the
  first candidate's grade, docs/markets.md step 2). Removing the per-consumer overrides needs one
  of: (a) a grade named by every consumer that counts FeCl3 (an anhydrous or "as FeCl3 contained"
  grade, like `ammonium-nitrate/solution`), so the solution-40 producer is refused and they stay
  on the background, which is still an edit per consumer; or (b) a pipeline change that carries a
  content factor on automatic prefer_atlas links (the generalisation ADR 0043 leaves open), which
  changes the LCI pipeline and so needs an ADR. Until then the guard test of D-010 catches an
  unpinned consumer.
