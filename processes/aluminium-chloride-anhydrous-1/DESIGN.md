# Design decisions

Anhydrous aluminium chloride by chlorination of
molten aluminium, candidate issue ChemE-as-Code/process-library#1431. Concept stage: route,
boundary, design basis and a balanced BFD/PFD from one encyclopedia article. Built on 2026-12-16 with cheme-as-code 1.17.0 from the sourced concept draft of 2026-12-10.
The numbers live in `process/*.yaml`; this file keeps the reasons.

## Source register

Facts are restated in our own words; no table, figure or text is copied.

| id | source | locator | read | used for |
|---|---|---|---|---|
| SRC-1 | Ullmann's Encyclopedia of Industrial Chemistry, "Aluminum Compounds, Inorganic", DOI 10.1002/14356007.a01_527.pub2 | Sec. 4.1.1 (properties), p. 578; Sec. 4.1.2 (production), p. 579; Sec. 4.1.3 (specifications), p. 579-580; Sec. 4.1.4; Table 5, p. 581 | full text read (TDM copy) | route, 670-850 C, water-cooled ceramic-lined reactor, lump aluminium, air-cooled condensing chambers, dry milling, caustic scrubbing of chlorine, heat of formation, sublimation heat, assay and iron limit, US market size |
| SRC-2 | NIST Chemistry WebBook, aluminium chloride, CAS 7446-70-0 (NIST-JANAF, Chase 1998) | condensed-phase thermochemistry | page read 2026-12-16 | open check of the heat of formation: -705.63 kJ/mol, the same value as Ullmann Sec. 4.1.1 |
| SRC-3 | PubChem CID 24012 | identity | read | registry entry aluminium-chloride |

## D-001 Route and boundary
Decision: chlorination of molten aluminium (2 Al + 3 Cl2 -> Al2Cl6). Why: the article states that
today most anhydrous aluminium chloride is made by chlorinating aluminium, and it is the only
route with operating conditions given. Boundary: aluminium lumps, chlorine and caustic soda in;
ground solid product and scrubber liquor out; aluminium, chlorine and caustic are boundary feeds
(aluminium-1, chlor-alkali-1 of this library). Other routes, noted only: chlorination of pure
alumina with CO and Cl2 through phosgene over activated charcoal, in a brick-lined fluidised bed
at 500-600 C, autothermal at about 300 kJ/mol AlCl3, pumice-bed filter for the vapour, off-gas
with chlorine, phosgene and much CO2 (the article gives no ratios, conversion or CO2 amount);
the older bauxite chlorination (no economic significance, iron chloride in the product); an
extremely pure grade by resublimation from molten sodium aluminium chloride. They are not
modelled: the dossier has no balance data for them, and the phosgene route would need the
phosgene-1 process of this library as a feed.

## D-002 Capacity
Decision: 20 kt/a at 8000 h/a (2500 kg/h). ASSUMED. The article gives no plant capacity, only
US consumption in 1993 of 21 200 t (Table 5, excluding use in aluminium production); this entry
takes a single plant of that order.

## D-003 Balance, feeds and product
The product is modelled as pure AlCl3 (the assay of 98-99 % and the 0.05 wt% maximum iron of
Sec. 4.1.3 are not modelled: ASSUMED). Aluminium chloride is carried as the monomer in all
phases (the article says the solid and the vapour are the dimer below about 400 C and
dissociate fully above 800 C); the balance mass is the same. Aluminium is fed at exactly the
consumption rate (the bath inventory is constant). Chlorine feed is the stoichiometric need
divided by the conversion 0.995 (D-005). Scrubber: 20 wt% NaOH at 1.2 times the stoichiometric
amount for Cl2 + 2 NaOH -> NaCl + NaOCl + H2O (ASSUMED; the article only says the chlorine is
removed by conventional absorption, e.g. in caustic soda solution). Feed purities (pure
aluminium, dry chlorine) are ASSUMED. Off-gas taken as chlorine only, no inerts.

## D-004 Temperatures, pressures and duties
Given by the article: reactor 670-850 C (this entry uses the midpoint, 760 C, ASSUMED as a single
value), water on the reactor walls, air cooling of the condenser chambers. ASSUMED: all pressures
(chlorine 300 kPa(a), reactor outlet 105 kPa(a), the rest atmospheric), ambient feed
temperatures, condenser outlet and solid temperature 50 C (the article gives none), cooling
water 25/35 C, ambient air 30 to 50 C. Duties: the total heat removed follows the heat of formation of
AlCl3 (-705.63 kJ/mol, Sec. 4.1.1; consistent with the -1411 kJ/mol of 2 Al + 3 Cl2 -> Al2Cl6(s),
Sec. 4.1.2: -1411 / 2 = -705.5; NIST-JANAF gives the same -705.63) times the AlCl3 rate. The solid
product leaves at 50 C, which takes 2.3 kJ/mol (Cp of the solid 91.1 J/mol/K, NIST-JANAF) from the
heat to remove: 3663 kW in total (the first version of this entry had 3675 kW with the solid at 25 C).
The split is ASSUMED, the article gives none, and was redone on 2026-12-16 with the vapour sensible
heat in the right place: the reactor removes the heat of formation of the monomer gas (-584.59 kJ/mol,
NIST-JANAF) less the 58.8 kJ/mol that heats the vapour to 760 C (Cp 80 J/mol/K, ASSUMED: the
NIST fit starts at 1500 K and gives 82), 525.8 kJ/mol: Q1 = 2738 kW to cooling water. The chambers take
the rest, Q2 = 925 kW to air: the sensible heat of the vapour 306 kW plus the deposition from the
monomer gas, 121 kJ/mol or 630 kW (the difference of the two heats of formation; it includes the
re-association to the dimer). The first version had Q1 3374 kW and Q2 301 kW (sensible heat of the
vapour left in the reactor, only the dimer sublimation heat in the chambers), which put about 640 kW on
the wrong utility. If the vapour left the reactor as the dimer, about 330 kW (the re-association) would
move from Q2 to Q1 (Q1 near 3070, Q2 near 590 kW, an independent review gets similar figures): the
split rests on the monomer basis, consistent with the article's full dissociation above 800 C.
The dossier flagged the assignment of the property numbers of Sec. 4.1.1 to their labels as
derived from column order; it was checked here by the cross-consistency of the heat of formation
with the -1411 kJ/mol of Sec. 4.1.2 and with NIST-JANAF. The sublimation heat of the dimer is no
longer used.

## D-005 Reactor and scrubber models
Decision: the reactor is a conversion reactor with chlorine conversion 0.995 per pass (ASSUMED:
the article gives neither chlorine ratio nor yield); the unreacted 0.5 % of the chlorine leaves
with the vapour and is absorbed in the scrubber at complete conversion (ASSUMED). The scrubber
is adiabatic in `process/simulation.yaml`; its absorption heat is not quantified. The reaction heat in
`process/reactions.yaml` is the article's value (given), for the solid product at 25 C; the
gas-phase reaction at 760 C has a different enthalpy of reaction (not calculated).
Desublimation is a perfect separation of the solid from the chlorine (ASSUMED; vapour pressure
of AlCl3 at the chamber exit not evaluated).

## D-006 Not modelled
Vapour dissociation and dimer equilibrium; aluminium bath inventory and oxide skim; dust and
iron chloride impurity; dry-air or nitrogen blanketing and packing; mill power and conveying;
hydrogen chloride from moisture ingress; no property method (no thermo package covers the system
here: `property_method` stays a placeholder); no energy balance beyond the two duties, no LCI
(`lca.source: none`); no equipment, line or instrument lists, no P&IDs.

## ASSUMED values (summary)
Capacity and hours (D-002); pure aluminium, chlorine and product; scrubber dosing and strength
(D-003); the reactor outlet temperature as the range midpoint, all pressures, the condenser outlet
temperature, utility temperatures, the split of the heat duty (D-004); chlorine conversion 0.995
and complete scrubbing (D-005); the product flow S6/S8 restates the capacity; S7 follows from the
conversion.

## Open items (need sources beyond the article)
- I-01 (closed 2026-12-16) `aluminium-chloride` added to `chemicals/chemicals.yaml` (PubChem CID 24012).
- I-02 Chlorine to aluminium ratio, yield and capacities of real plants (dossier gap); utilities.
- I-03 Reactor off-gas composition, condenser exit temperature and vapour pressure of AlCl3, and
  the split of the heat between reactor and condenser (energy balance on the dimer-monomer
  equilibrium).
- I-04 Product quality (assay 98-99 %, iron) and handling under dry air or nitrogen.
- I-06 Not registered: the entry is not in `coverage.yaml` and not in REFERENCE.md's process table
  (coverage ranks are assigned centrally); a coverage entry for anhydrous aluminium chloride, a
  Friedel-Crafts catalyst used by the ethylbenzene and cumene entries, is worth adding.
- I-05 The alumina route needs its ratios and conversions from elsewhere (patent literature,
  other Ullmann articles on Friedel-Crafts catalysts) before it could be built.

## D-007 Simulator choice: cheme propagate, no DWSIM
Decision: the balance stays on `cheme process propagate` (conversion reactors, assumed splits).
Why: the route is molten aluminium plus chlorine to a vapour that desublimes to a solid, the
vapour is a monomer-dimer equilibrium (Al2Cl6), and the scrubber makes sodium hypochlorite
in a reactive electrolyte liquid. no DWSIM property package in the image is known to hold a
solid-vapour AlCl3 equilibrium or the dimerisation, and the hypochlorite scrubber is an
electrolyte case (not tried), so a run would mostly restate our assumptions. Rejected: a Peng-Robinson run with AlCl3 as a gas
(it would show no desublimation). The heat duties (Q1, Q2) are hand-set from the heat of formation.

## D-008 Preliminary gate-to-gate LCI, all backgrounds open (2026-12-16)
Decision: `lca/lca.yaml` states the scope (per kg of product, cradle-to-gate, design case) and
`cheme assess lca --write` writes the inventory from the flowsheet: aluminium, chlorine, caustic
solution, cooling water and scrubber liquor as exchanges, the cooling air as a free sink. Every
background is a gap (`missing:` with the activity it should connect to: aluminium-1, chlor-alkali-1,
the cooling-tower and wastewater entries); no impact result is claimed and `lca.source` stays `none`.
Omissions are declared in `emission_exclusions` and `cutoff` (air-cooler and mill power, dust and
hydrogen chloride, oxide skim). The flows themselves rest on the ASSUMED capacity and conversion.

## D-009 Links of the three feeds in the Atlas LCI (2026-12-24)
Decision: `lca/mappings.yaml` links the aluminium to aluminium-1's ingot, kg for kg, the
chlorine to chlor-alkali-1's dry gas at its Cl2 content, and the scrubber caustic to the shared
20 wt% sodium hydroxide entry. The study itself is unchanged (D-008).
Reason: these are the producers D-008 and lca/lca.yaml name. The caustic is counted by mass of
the 20 wt% solution, while chlor-alkali-1 sells 50 wt%: linked kg for kg it would count 2.5 times
the NaOH, so the entry that counts 0.20 kg of NaOH per kg is used. The chlorine feed is pure Cl2,
while the product is 99.19 wt% Cl2 with 0.81 wt% oxygen, so `content` (ADR 0043) takes
1 / 0.991881465 = 1.00818 kg of product per kg of feed.
Not counted: making lumps from ingot, the caustic's dilution water, the removal of the
chlorine's oxygen.
