# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Epichlorohydrin by the allyl chloride route, issue ChemE-as-Code/process-library#1119, a
continuous Tier 2 entry of the library. Concept stage: design basis, balanced BFD/PFD solved by
core, duties from a balance script, equipment list and a preliminary gate-to-gate LCI. Out of
scope here: P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-12-13): library `main` (f81149d4) with the core pin 0168cddc (cheme-as-code
1.17.0). Core solves a loop of design specifications on feeds (core ADR 0070) and converts a
reactor's key with a `selectivity:` over parallel reactions. Templates: `allyl-chloride-1` (the
feed, the structure of the files and the balance script), `benzyl-chloride-1` (the HCl and
aqueous work-up), `cumene-1` and `ethylbenzene-1` (depth of the folders).

This is a clean-room public build: only the open sources of the register below were read. The
issue's comments name two encyclopedia chapters as discovery leads (SRC-12); neither was read,
and nothing here comes from them but the qualitative pointers the issue states in its own words
(the by-products to carry, the brine, the heterogeneous water azeotrope).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work (Google Patents text, PubChem PUG View, the data packaged in `chemicals`).

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | US 4 634 784 A: Process for production of epichlorohydrin, https://patents.google.com/patent/US4634784A/en | background: the allyl chloride route's dichloropropanol is a mixture of the 1,3- and 2,3-isomers; the 1,3-isomer saponifies about 30 times as fast with Ca(OH)2; about 1 mol of HCl per mol of dichloropropanol is formed and wastes alkali; higher allyl chloride concentrations form an oil phase that favours trichloropropane, so the reaction runs dilute; saponification at 40-110 C (60-100 C preferred), 10-50 wt% dichloropropanol, 1.0-1.5 (1.03-1.3 preferred) equivalents of lime, caustic or potash, steam stripping; an example of 2,3-dichloropropanol at 20 wt% with a 9.5 wt% Ca(OH)2 slurry at about 100 C: 88.2 % conversion, 97.0 % selectivity to epichlorohydrin, 1.9 % glycerol, 1.1 % others; top distillate water to epichlorohydrin 1.5 | read (Google Patents full text, background and example) | the ring closure (D-005, D-006), the stripping steam ratio (D-007, D-008), the dilution (D-004) |
| SRC-2 | US 5 344 945 A: Process for the production of epichlorohydrin, https://patents.google.com/patent/US5344945A/en | hypochlorination at 20-70 C to a crude dichloropropanol solution of 2-12 wt% with chlorinated organic impurities; 1,2,3-trichloropropane (TCP) as the by-product and recycled extraction solvent; the base (NaOH, Ca(OH)2 or Na2CO3) for the ring closure also neutralises the acid; epichlorohydrin stripped with steam at the base of a column | read | the temperature window and liquor strength (D-004), the TCP and chloroether as the by-products (D-004) |
| SRC-3 | US 2 858 345 A: Glycerol production, https://patents.google.com/patent/US2858345A/en | dichlorohydrin solutions of 3.3-4.3 wt% (with 1-1.25 wt% HCl) from allyl chloride and equimolar chlorine fed as dilute chlorine water; about 93 % of the allyl chloride converted to dichlorohydrin; the dichlorohydrin kept below 5 wt% (about 4.6 wt% best) for yield; the reaction happens in the aqueous phase, organic-phase reactions give water-insoluble by-products and chloroethers that grow with the concentration | read | equimolar chlorine, 4.0 wt% dichlorohydrin, the yield bracket (D-004) |
| SRC-4 | JP 2002-532450 A: Method for producing chlorohydrin, https://patents.google.com/patent/JP2002532450A/en | examples 14-17 and comparatives D-E: 20 g allyl chloride and 18.6 g chlorine in 400 mL water; chlorohydrin share of the products 61-74 % without surfactant (TCP 18-34 %) and 85.8-95.6 % with an olefin sulfonate surfactant (TCP 3.8-10.3 %, dichloropropyl ether 0.7-3.9 %) | read | the by-product split and its order of magnitude (D-004) |
| SRC-5 | US 2 860 146 A: Manufacture of epihalohydrins, https://patents.google.com/patent/US2860146 | the allyl chloride route consumes about two moles of chlorine per mole of product; ring closure of glycerol dichlorohydrin with lime or sodium hydroxide at 50-200 C, usually 70-100 C for 5-25 min, 110-140 % of the theoretical base, epoxide yields of 95.5-96 % on the dichlorohydrin in the examples (the patent's own route is via acrolein, not allyl chloride); recovery by steam distillation | read | the short residence time, the temperature, the excess of base (D-006), the chlorine per mole (D-001) |
| SRC-6 | US 2008/0015369 A1: Hydrochlorination of glycerin, https://patents.google.com/patent/US20080015369A1/en | the glycerol route: anhydrous HCl at 20-1000 psia and 25-300 C, a carboxylic acid (acetic acid preferred) catalyst, wet crude glycerol usable, above 90 mol% per-pass yield and selectivity to dichlorohydrin, volatile chlorinated by-products (including TCP) below 2000 ppm; the allyl chloride route needs two equivalents of chlorine and one of caustic per molecule of epichlorohydrin | read (the first 100 000 characters) | the alternative route (D-001), the chlorine per mole |
| SRC-7 | PubChem CID 7835, Epichlorohydrin (National Library of Medicine), https://pubchem.ncbi.nlm.nih.gov/compound/7835 | HSDB Methods of Manufacturing: allyl chloride chlorinated to glycerol dichlorohydrins with hypochlorous acid and dehydrochlorinated with alkali; by-products 1,2,3-trichloropropane (hypochlorination) and the chloropropenes and 1,2-dichloropropane (allyl chloride); no yields | read (PUG View) | the route (D-001) |
| SRC-8 | The `chemicals` 1.5.2 package (C. Bell, MIT) | formation enthalpies (kJ/mol): liquids 2,3-dichloro-1-propanol -381.5, 1,3-dichloro-2-propanol -385.3, 1,2,3-trichloropropane -230.6, epichlorohydrin -149.0, 3-chloro-1,2-propanediol -525.3, water -285.83; allyl chloride gas -5.6 (NIST WebBook as packaged), HCl gas -92.173; solids CaO -634.9 and Ca(OH)2 -985.2; normal boiling points and critical constants of the organics (Riedel and Watson relations for the heats of vaporization); single values with the package named (library ADR 0037) | read (package data) | reaction heats and every duty (D-008), process/materials.yaml |
| SRC-9 | Wagman, D. D. et al. (1982) The NBS tables of chemical thermodynamic properties, J. Phys. Chem. Ref. Data 11, Suppl. 2, doi 10.1063/1.555845 | aqueous formation enthalpies at infinite dilution: HCl -167.16 kJ/mol, CaCl2 -877.1 kJ/mol | two single values as benzyl-chloride-1's D-006 takes from the same tables; not re-read in this work: the values are the ones that process records | the neutralisation and ring-closure heats (D-008) |
| SRC-10 | processes/allyl-chloride-1, chlor-alkali-1, lime-1 (this library) | allyl chloride 99.8 wt% from the allyl chloride column; dry chlorine at 400 kPa(a) and 313 K; commercial quicklime 93.6 wt% CaO | read (the folders' files) | the feeds (D-003) |
| SRC-11 | PubChem (CIDs 7835, 7285), the registry | epichlorohydrin BRLQWZUYTZBJKN-UHFFFAOYSA-N; 1,2,3-trichloropropane CFXQEHVMCRXUSD-UHFFFAOYSA-N, CID matched by InChIKey | read (PUG REST) | the registry entries |
| SRC-12 | Ullmann's Encyclopedia of Industrial Chemistry: Epoxides (doi 10.1002/14356007.a09_531), Chlorohydrins (doi 10.1002/14356007.a06_565.pub2) | - | not read (licensed); the issue's discovery leads only | none |

Searched and not usable: the BREF on large volume organic chemicals (LVOC 2017) was not found
to carry epichlorohydrin figures in the sections searched, and the encyclopedia chapters are
licensed. No open sales specification of epichlorohydrin and no plant's specific consumptions
were found (the benchmarks record that).

## D-001 Route and boundary (2026-12-13)

Decided: the classic allyl chloride route: hypochlorination of allyl chloride in dilute aqueous
solution (chlorine and water as hypochlorous acid, written as the overall Cl2 + H2O), ring closure
of the dichlorohydrins with lime, steam stripping, drying and finishing (SRC-1, SRC-2, SRC-5,
SRC-7). The boundary is the plant gate: allyl chloride (allyl-chloride-1), chlorine
(chlor-alkali-1), quicklime (lime-1) and water in; LP steam, cooling water and power from the site;
the calcium chloride brine to wastewater treatment and the organic phase and heavy ends to the
site's thermal oxidiser with HCl recovery, all outside the boundary (D-009).

Why: it is the route the open patents describe in numbers (SRC-1 to SRC-5), its raw materials are
three library processes (allyl-chloride-1, chlor-alkali-1, lime-1) and EPA documents this conversion at Freeport
and Norco (D-014). The open data support a concept balance.

Alternative recorded, not built: **glycerol to epichlorohydrin (Epicerol type)**. Glycerol is
hydrochlorinated with anhydrous HCl over a carboxylic acid catalyst to the dichlorohydrins, which
close with the same base (SRC-6); it avoids hypochlorous acid, uses about one equivalent of
chlorine instead of two and gives much less chlorinated waste and brine (SRC-6, and the issue's
Chlorohydrins pointer). It is not the first route here because (a) the open sources read give the
hydrochlorination's yield and by-product levels but not a per-pass balance, the catalyst loading
or the water and HCl recovery, so a concept balance would rest on more assumptions than the allyl
chloride route; (b) the library's `glycerol-1` makes USP glycerol from biodiesel crude glycerol
(99.7 wt%, vacuum distillation), a more refined and more burdened feed than the route needs, so a
fair LCI would first need a crude-glycerol entry; (c) anhydrous HCl would come from
`hydrogen-chloride-1` and its water co-product would need an HCl-water package core does not
have (L-2). It is the natural second entry: its ring closure, stripping and finishing sections
are this plant's, so only the hydrochlorination section would change.

Rejected for the first build:
- **Allyl alcohol route** (chlorination of allyl alcohol in strong HCl): minor industrially (the
  issue's pointer); allyl alcohol is not a library process.
- **NaOH instead of lime for the ring closure**: also valid (SRC-1, SRC-2, SRC-5), gives a sodium
  chloride brine that could go back to chlor-alkali-1 after purification, but needs the 50 wt%
  caustic of chlor-alkali-1 as a co-product with its own allocation; lime is the simpler feed to
  link (lime-1) and the classic Shell route (SRC-5). The NaOH variant is left for a later
  scenario (D-003).
- **Surfactant-aided hypochlorination** (SRC-4) to cut the water: not an industrial practice the
  open sources confirm; the dilute route is kept.

## D-002 Capacity, product and operating hours (2026-12-13)

One train making 6250 kg/h of epichlorohydrin, 50 kt/a in 8000 h: ASSUMED, a normalisation basis
for the inventory. D-014 compares site capacities. Individual train sizes remain OPEN. A design specification (`capacity`) sets the chlorine so that the product
stream carries 6250 kg/h. The product is the finishing column's distillate: calculated above
99.9 wt% epichlorohydrin (trichloropropane the only impurity carried) from the ASSUMED splits
(D-007); no open sales specification was found.

## D-003 Feeds and the choice of lime (2026-12-13)

- **Allyl chloride**: liquid at 298 K, pumped, taken as pure (allyl-chloride-1's product is 99.8
  wt% with 0.18 wt% 1-chloropropene, SRC-10); ASSUMED.
- **Chlorine**: dry gas at 400 kPa(a), 313 K, taken free of oxygen (SRC-10), as allyl-chloride-1
  takes it. It is mixed with the allyl chloride and the water in M101; the chlorine's dissolution
  is part of the hypochlorination's heat (D-008).
- **Lime**: quicklime counted as pure CaO, slaked on site to a 15 wt% milk of lime (SRC-1's
  example uses 9.5 wt%; ASSUMED). The LCI link to lime-1 scales to its 93.6 wt% CaO content
  (`content:` in lca/mappings.yaml, library ADR 0043), so the inert 6.4 wt% is carried in the
  burden but its grit is not modelled (L-3).
- **Water**: process water for the chlorine water and the slaking, both linked to the shared
  deionised water entry (an over-estimate of its burden, noted in lca/lca.yaml).

## D-004 Hypochlorination (2026-12-13)

Decided: equimolar chlorine and allyl chloride (SRC-3) in a large excess of water: the liquor
leaves the reactor at 4.0 wt% dichlorohydrin (SRC-3 gives 3.3-4.3 wt% and below 5 wt% for yield;
SRC-2 gives 2-12 wt% as the industrial window; a design specification `dilution` sets the water
at 0.028 of the 2,3-isomer, 70 % of 4.0 wt%). Adiabatic, feeds at 298 K, so the 5.7 MW of
reaction heat warms the liquor 19 K to 317 K (D-008), inside the 20-70 C window of SRC-2. The
dilution keeps the allyl chloride from forming an organic phase, where it adds chlorine to
trichloropropane and forms chloroethers (SRC-1, SRC-3, SRC-4).

Selectivities per mol of chlorine (all converted): 2,3-dichloro-1-propanol 0.630, 1,3-dichloro-2-
propanol 0.270 (the isomers 70:30, ASSUMED, no open ratio read), trichloropropane 0.070 and
chloroether 0.015 (two chlorine each). The dichlorohydrin selectivity of 90 % is ASSUMED: below
SRC-3's about 93 % conversion and SRC-4's 86-96 % chlorohydrin shares (laboratory, surfactant),
above the unaided laboratory 61-74 % of SRC-4 (which had no dilution control); TCP 7 % is within
SRC-4's 3.8-10.3 % with surfactant, the chloroether 3 mol% of the allyl chloride (1.5 mol% as
ether) is ASSUMED within SRC-4's 0.7-3.9 %. The chlorine converts completely (hypochlorous acid
is consumed by the double bond, ASSUMED).

A decanter takes 99 % of the trichloropropane and chloroether as a separate phase (SRC-2: the
organic phase holds most of the trichloropropane) with 0.3 % of the dichlorohydrins; no
liquid-liquid model solves it (L-4). The organic phase, 0.18 kg per kg of product, goes to
thermal oxidation (D-009); SRC-2 recycles it as extraction solvent, not modelled.

Sensitivity: at 93 % dichlorohydrin selectivity the allyl chloride use falls from 0.984 to about
0.95 kg per kg of epichlorohydrin and the organic phase halves; at the unaided laboratory 65 %
it would be about 1.4 kg and the organic waste several times larger.

## D-005 Milk of lime and the equivalents (2026-12-13)

Quicklime and water slake (CaO + H2O -> Ca(OH)2, 64.5 kJ/mol, the formation enthalpies of SRC-8)
to a 15 wt% milk (ASSUMED) at 330 K, adiabatic (D-008). The lime is 1.05 equivalents of what the
hydrochloric acid and the dichlorohydrin need, 0.5 mol Ca(OH)2 per mol of each (0.915 mol per
mol of chlorine; the 0.93 mol HCl per mol of chlorine includes the chloroether's two), so 1.0331
mol Ca(OH)2 per mol HCl is the specification `lime`; SRC-1 gives 1.0-1.5, preferably 1.03-1.3
equivalents, SRC-5 110-140 % of the theoretical base. The excess leaves in the brine (0.03 mol%
Ca(OH)2); lime is the weakest-sourced number: the 1.05 sits at the lower end to cut the
brine's alkalinity and the lime's cost, ASSUMED.

## D-006 Ring closure (2026-12-13)

The hydrochloric acid is neutralised at once (N201, 1.3 MW, 4.3 K). The two isomers close in two
steps of the model: the 1,3-isomer 99.9 % (about 30 times as fast as the 2,3-isomer, SRC-1) and
the 2,3-isomer 98 % converted, each with 97.0 % selectivity to epichlorohydrin and 3.0 % to the
chlorodiol (SRC-1's example: 97.0 % selectivity, 1.9 % glycerol and 1.1 % other products).
SRC-1's 2,3-isomer reaches 88.2 % in one stage at 100 C, so 98 % assumes the stripping column's
reactive zone with a short residence time (SRC-5: 5-25 min at 70-100 C; ASSUMED); the unconverted
dichlorohydrin and chlorodiol leave in the brine as a loss (about 0.5 %). The liquor is preheated
to 363 K against the brine (D-008); mixed with the milk it is at 358 K, the neutralisation takes
it to 363 K, inside SRC-1's 60-100 C.

## D-007 Stripping, drying and finishing (2026-12-13)

All are component separators with ASSUMED splits; only the water share is derived.
- **Stripper C-201** at 101.3 kPa(a): 98.5 % of the epichlorohydrin, 98 % of the trichloropropane
  and 2 % of each dichlorohydrin overhead with the water that makes the organic layer about 2.4
  wt% water (a share of 0.052 % of the water: the epichlorohydrin-water azeotrope is
  heterogeneous, the aqueous layer refluxed, the issue's pointer); the salts, the chlorodiol and
  the lime stay in the brine at 373.65 K (the brine's boiling-point rise ASSUMED). 1.5 kg of
  water vapour per kg of epichlorohydrin overhead is taken from SRC-1's top-distillate ratio
  (ASSUMED as the plant's steam ratio, D-008).
- **Drying column C-301**: the water leaves overhead as the azeotrope with 0.3 % of the
  epichlorohydrin, to wastewater treatment with the brine; the dry crude at 391 K.
- **Finishing column C-302** at 40 kPa(a): 99.8 % of the epichlorohydrin overhead (relative
  volatility to trichloropropane 3.4, 1.3 times the minimum reflux), with 0.368 % of the
  trichloropropane (ASSUMED from Aspen, D-013); the heavy ends (0.0038 kg per kg of product) are mostly epichlorohydrin and
  2,3-dichlorohydrin and go to the thermal oxidiser. The vacuum keeps the column below the
  temperature at which the epoxide polymerises (ASSUMED reason, not sourced here).
The overall yield on allyl chloride is 84.1 mol%; the losses are the 10 % not to dichlorohydrin
(D-004), the ring closure's 3 % to the chlorodiol and its unconverted 2 % of the 2,3-isomer, and
the columns' 0.5 % in total.

## D-008 Energy, heat integration and utilities (2026-12-13)

No property package of core covers these components with water and a calcium chloride brine
(L-2), so scripts/balance.py gives every duty and every temperature that follows from a heat,
except those of the finishing column, which DWSIM calculates (D-012), on simple data stated at its
head. Its heats of vaporization were corrected in D-012 (a Watson argument order and a unit
factor), and every number below is the corrected one:
- reaction heats from SRC-8 and SRC-9 (kJ/mol): hypochlorination -230 and -234, trichloropropane
  addition -198, neutralisation -64.6, ring closures about +0.7 to +4.5, the chlorodiol paths
  -86 to -90, slaking -64.5; the ether's is ASSUMED twice the first. The liquid allyl chloride is
  the gas value less a Riedel-Watson heat of vaporization; the aqueous values are infinite-dilution
  values, a few kJ/mol off at the plant's 0.1-3 wt% salts (a source of error of a few kelvin);
- liquors at 4.15 kJ/(kg K), organics at 2.0, both ASSUMED;
- feed-effluent exchanger E-201: the liquor from 317 K to 363 K takes 12.3 MW from the brine
  (374 K to 333 K), 10.5 K approach at the hot end: ASSUMED; without it the stripper's duty
  would be 2.3 times higher;
- stripper reboiler 9.7 MW on LP steam at 450 kPa(a) (421 K), condenser 6.8 MW; the steam is 1.81
  kWh per kg of product in all (the finishing column's reboiler, 1.0 MW, is DWSIM's), the stripper
  85 % of it. The 1.5 kg water per kg of epichlorohydrin
  in the overhead is the lever: at the azeotrope's own 0.33 the duty would fall to about 40 %.
- the brine's 7.6 MW to cooling water is not recovered further (a low-grade heat source for a
  later heat-integration study); the drying and finishing columns' condensers and the product
  cooler reject 1.7 MW; pumps and agitators 155 kW (the 222 t/h of process water to 300 kPa, ASSUMED 50 %).
The script prints its table with `cheme run scripts/balance.py` and writes the balance-output
JSON the library's CI compares to the flowsheet (ADR 0027).

## D-009 LCI boundary, effluents and allocation (2026-12-13)

Gate-to-gate, single product: the epichlorohydrin; the organic phase and the heavy ends are
wastes to thermal oxidation (the shared entry at the nearest fossil carbon level, c30, for 26
and 33 wt% carbon), so there is no allocation. The brine (42 kg per kg of product, 3.1 wt% CaCl2)
goes to the shared wastewater proxy: it counts the treatment of a water, not the discharge of
about 1.3 kg of chloride per kg of product, which no shared entry characterises; this chloride load is
the plant's main environmental issue and an open item. Chlorine is counted at the hypochlorination
only; the other chlorine of the route is in the allyl chloride feed (SRC-5, SRC-6: two per mole in
all). Emission exclusions: fugitive losses, tank breathing and the vent of the vacuum system
(lca/lca.yaml).

## D-010 Hazards and materials screening (2026-12-13)

Not a HAZOP. Chlorine, allyl chloride (flammable, toxic) and epichlorohydrin (reactive epoxide,
toxic; the issue's pointer says its carcinogen classification sets the containment basis; the
classification itself was not looked up here) need closed systems and vent treatment. Chlorine
water and hydrochloric acid call for rubber- or glass-lined or plastic equipment in the
hypochlorination; the 3 wt% calcium chloride brine scales the exchanger and the stripper trays with
lime (an open-tray or packed design). 1,2,3-Trichloropropane is a persistent, toxic by-product
(its classification not looked up here): hence the thermal oxidation. The epoxide polymerises and
hydrolyses on heating with water and base: short residence times (D-006, SRC-5).

## D-011 Simulation scope: DWSIM tried, not usable (2026-12-13), superseded by D-012

Superseded: core now registers user-defined compounds (ADR 0106) and C-302 is simulated (D-012);
the findings below stay as the record of the first attempt.

Decided: the flowsheet is solved by `cheme process propagate` and `scripts/balance.py` (D-008),
and `cheme process simulate` is not claimed. DWSIM 9.0.5 (the `cheme-dwsim:9.0.5` image) was
tried on the sections an organic, non-electrolyte package could cover: the drying column C-301
(a specified split) and the vacuum finishing column C-302 (a shortcut column, ECH and
trichloropropane as keys, the stripper's overhead S17 as feed), with NRTL and no interaction
parameters (`interaction_parameters_available: false`, liquid-liquid expected). Two findings
stopped it:
- **Compounds**: the image's compound database (1490 entries, listed by the worker) holds allyl
  chloride (107-05-1) and 1,2,3-trichloropropane (96-18-4) but not epichlorohydrin (106-89-8),
  2,3-dichloro-1-propanol (616-23-9), 1,3-dichloro-2-propanol (96-23-1), 3-chloro-1,2-propanediol
  (96-24-2) or the chloroether, which has no CAS number. The run fails with "compound D23 is not
  in the DWSIM database". A user-defined compound or a surrogate of another substance would put
  invented properties under the product, so none was mapped under `components:`.
- **Stripper**: the C-201 feed carries calcium chloride and calcium hydroxide, and core refuses
  to compute them as neutral molecules (`cheme.process-sim-electrolyte`; no route models this
  electrolyte). The stripping of epichlorohydrin from the brine therefore stays a specified
  split in any case.

Rerun when the ECH family has DWSIM compounds (or a library property route for them): the
specs sketched above (C-302 shortcut with ECH/TCP keys at 40 kPa(a), reflux 0.52, 1.3 times
the minimum of D-008) give the check against the script's duties. `process/simulation.yaml`
stays the adiabatic-mode record of the propagated model; nothing in the flowsheet is marked
simulated.

## D-012 Simulation of the finishing column C-302 in DWSIM with user-defined compounds (2026-12-13)

Decided: `cheme process simulate` runs the vacuum finishing column C-302 (DWSIM 9.0.5, image
`cheme-dwsim:9.0.5`, core ADR 0106), and nothing else; D-011's two obstacles are partly lifted:
the compound database gap by core's user-defined compounds, the electrolyte by leaving the brine
section out. `process/simulation.yaml` records the specs; `process/simulation-run.json` the run.

**Scope.** Simulated: C-302, a rigorous column (24 stages, total condenser, feed on stage 16,
40 kPa(a) at the top and 45 kPa(a) at the bottom, reflux ratio 0.63 = 1.3 times DWSIM's minimum of
0.484 from a shortcut run, bottoms flow of 0.212962 kmol/h = the flowsheet's heavy ends) on the dry
crude S22, 391 K and 150 kPa(a), which flashes as it enters (the earlier assumed feed cooler is
dropped). Excluded, each for a stated reason:
- the hypochlorination (M101, R101, S101): the liquor carries hydrochloric acid in water, which
  core refuses as a molecule (`cheme.process-sim-electrolyte`), the reactor's selectivities are not
  DWSIM conversions, and the decanter is a liquid-liquid split;
- the ring-closure section (E201, M102, R102, M201, N201, R201, R202) and the stripper C-201, E202,
  E203: calcium hydroxide and calcium chloride in water (the same refusal), and the stripper is
  reactive and heterogeneous;
- the drying column C-301: a shortcut run with Peng-Robinson asked for a minimum reflux of 21,
  where the flowsheet assumes 3 kg per kg of distillate, because PR with kij 0 does not give the
  heterogeneous water-epichlorohydrin azeotrope the drying uses (L-4); a result would not be a
  prediction;
- E301 (the new product cooler, below) and M202: sensible heat and a mixer, in the balance script.
The streams of the excluded part keep their propagated flows and compositions and their design
temperatures. The flowsheet gains the cooler E301 and the stream S26 (the distillate, 363 K and
40 kPa(a), calculated by DWSIM) ahead of S23, which stays the product to storage at 308 K, 200
kPa(a); the product pump's work is in P1, the cooler's duty Q9 from the script. Q6 and Q7 are
DWSIM's (`calculated`), Q7 is the condenser alone.

**Property package.** Peng-Robinson, kij 0. It is not qualified for this polar, chlorinated and
oxygenated system (methods.yml benchmarks the DWSIM route for N2, O2 and Ar only), and the
selection would recommend an activity-coefficient model; core refuses those with user-defined
compounds (no interaction parameters), so PR is the executable route, as for other library plants
(`method_selection.substitution` in `process/simulation.yaml`). What the column result rests on is
the ratio of the pure-component vapour pressures of epichlorohydrin and trichloropropane (3.4 in
the script's Clausius-Clapeyron estimate; DWSIM's own is lower, as its higher minimum reflux
shows), not on liquid non-ideality; a water-containing
column would rest on it and is excluded for that reason.

**Compound constants** (`process/materials.yaml`, `simulator_compound: user-defined`; core takes the
molar mass, the normal boiling point, `critical`, `ideal_gas` and `vapour_pressure` recorded
there, else chemicals 1.5.2 and thermo 0.6.1; water and 1,2,3-trichloropropane are DWSIM's own).
Single facts, with the package named, no table copied:
- epichlorohydrin (106-89-8): critical temperature, pressure and acentric factor from chemicals
  (PSRK set: 610 K, 4.90 MPa, 0.256), also its critical volume and compressibility; ideal-gas heat
  capacity Joback's (estimated, fitted as a quartic in T by core); vapour pressure: a two-constant
  fit `log10 P/bar = 5.29716 - 2068.411 / T` over 320-400 K (within 1.4 %) to the Antoine
  correlation thermo holds for it (Landolt-Boernstein set, 256-391 K), ASSUMED;
- 2,3-dichloro-1-propanol (616-23-9) and 1,3-dichloro-2-propanol (96-23-1): critical constants from
  chemicals (YAWS: 647 and 633 K, 4.5 MPa, acentric factor 0.70), Joback heat capacity (estimated),
  vapour pressure two-constant fits over 360-450 K to thermo's Antoine sets (within 1.0 % and
  1.8 %; the 2,3-isomer's set is valid only 384-420 K, so the fit is partly an extrapolation),
  ASSUMED. Both are trace components in C-302 (0.03 mol% in the feed);
- the chloroether (BCE, no CAS number; bis(2,3-dichloropropyl) ether stands for the C6H10Cl4O of
  the patents, one isomer): every constant is an estimate, ASSUMED: Joback group contribution
  (thermo) for the normal boiling point 508 K, Tc 708 K, Pc 2.65 MPa, the heat capacity and the
  formation enthalpy; the acentric factor 0.549 from Lee-Kesler; the vapour pressure a two-constant
  fit over 400-520 K to the Lee-Kesler correlation (within 4.5 %). No measured value was found.
  It is 0.004 mol% of the feed and leaves with the heavy ends. S_298 is a placeholder from Joback's
  Gibbs energy and is not used;
- 3-chloro-1,2-propanediol (96-24-2): not registered. chemicals and thermo have no vapour pressure
  for it, but the compound is absent from every simulated stream (it is formed in the ring closure
  and leaves in the brine, D-006), so DWSIM never needs it; it is not marked user-defined and no
  vapour pressure was invented.
The heat capacities of the three chlorohydrins and the ether are estimates (Joback), so the
column's duties rest on estimated liquid and vapour enthalpies. Fitting the vapour pressure with two
constants was necessary: DWSIM's bubble point of a user-defined compound fails (a top temperature of
44 K, the pole of the Antoine term) when the Antoine constant C is negative, as in the sets of
thermo for epichlorohydrin (C -44.2); the two-constant form has none (reported to core).

**Results and the earlier balance.** The energy balance of the plant boundary closes in DWSIM
(residual 6e-10 kW, tolerance 0.91 kW); no utility-level or exchanger warning. C-302: reboiler
1014 kW on LP steam, condenser 1090 kW, top 363.2 K, bottoms 372.6 K, heavy ends 23.83 kg/h of
which 0.633 mol fraction epichlorohydrin and 0.259 trichloropropane. Compared with scripts/balance.py:
- the flowsheet's assumed 1 % of the trichloropropane overhead (8.2 ppm in the product) becomes
  0.068 % (0.55 ppm): the rigorous column separates it more sharply; the recovery in
  `process/flowsheet.yaml` was initially set to DWSIM's 0.00068 (ASSUMED, superseded by D-013). The epichlorohydrin
  recovery 0.998 and the heavy-ends flow are the specs, so they agree;
- the top temperature is 363.2 K (script 360.3 K), the bottoms 372.6 K (script 373.8 K, now
  DWSIM's); DWSIM's minimum reflux is 0.484 (the script's Underwood: 0.411, relative volatility 3.43);
- the duties: the script gave a reboiler of 107 kW and a condenser block of 288 kW. DWSIM's
  1014 and 1090 kW showed the script's latent heat to be wrong: two errors, the arguments of
  chemicals' Watson relation in the wrong order (a heat of vaporization of 0.4 instead of 35 kJ/mol
  for epichlorohydrin) and a factor 1000 too much in the unit of the latent heat of C-302 and of
  the epichlorohydrin in C-201's overhead. Corrected, the script's cross-check gives 965 and
  1072 kW (5 % and 2 % below DWSIM). The same Watson error understated the heat of vaporization of
  allyl chloride in the hypochlorination heat, now -230 kJ/mol for the 2,3-isomer (was -257), so the
  liquor warms 19 K to 317 K (was 21 K to 319 K), the feed-effluent exchanger takes 12.3 MW (11.7),
  the stripper's reboiler is 9.7 MW (9.0) and its condenser 6.8 MW (6.1), the brine cooler 7.6 MW
  (8.2). The totals per kg of product: LP steam 1.81 kWh (1.56), cooling water 2.57 kWh (2.39).
  Everything the script feeds is updated in this change; the LCA files are regenerated with core.

The product cooler E301 duty (Q9, 191 kW) takes the heat capacity of 2.0 kJ/(kg K) of the script
(ASSUMED, high for epichlorohydrin liquid), so it is an upper estimate.

## D-013 Aspen Plus cross-check of the finishing column C-302 (2026-12-26)

Decided: the scope of D-012 (C-302 only, on the dry crude S22) is also solved in Aspen Plus V14 as
a cross-check (core ADR 0110, 0113). DWSIM remains the primary simulator. The balance uses
Aspen's TCP carry-over as described below.
`process/aspen/epichlorohydrin-1.inp` and `.bkp` (input only, no user or machine name) hold the
model, `process/simulation.aspen-plus.yaml` the mapping, `process/simulation-run.aspen-plus.json`
and `.md` the comparison (34 values, converged, no block warning but the chloroether not being in
a databank). The model is a RADFRAC with DWSIM's specs (24 stages, feed on 16, total condenser,
reflux ratio 0.63, bottoms 0.212962 kmol/h, 40 and 45 kPa(a)) and PENG-ROB. Not reviewed by an
engineer: a cross-check.

**Components at the time of the run.** Aspen databank (PURE40/SOLIDS/INORGANIC): epichlorohydrin (alpha-isomer, Tb 391.7 K
against 391.1 K in `materials.yaml`), 1,2,3-trichloropropane (430.0 against 431.1 K),
1,3-dichloro-2-propanol (`C3H6CL2O-D1`, 447.5 against 444.1 K), 2,3-dichloro-1-propanol
(`C3H6CL2O-D2`, 457.2 against 449.1 K), 3-chloro-1,2-propanediol (486.2 against 494.1 K), allyl
chloride, water, hydrogen chloride, chlorine, calcium oxide, hydroxide and chloride (the last six
and MCH at zero flow, so the component list equals `materials.yaml`). The chloroether BCE
(C6H10Cl4O, no CAS number) is user-defined in the input with the plant's own estimated constants
of `process/materials.yaml` (D-012, ASSUMED): molar mass, normal boiling point 508.14 K, Tc 708.32 K,
Pc 2648.83 kPa, acentric factor 0.5494, formation enthalpy, the heat-capacity polynomial and the
two-constant vapour-pressure fit, converted to Aspen's forms (`PLXANT`, `CPIG`); Aspen's own
estimation (PCES) was not used. Aspen's liquid-density model also needs Zc and Vc, which the plant
does not record: ZC = 0.247 (0.291 - 0.080 omega) and VC = Zc R Tc / Pc, ASSUMED, density only
(the PR vapour pressure, enthalpy and K-values do not use them). The plant's epichlorohydrin and
dichloropropanol constants are DWSIM user-defined compounds (refitted two-constant vapour
pressures, Joback heat capacities); Aspen uses its databank correlations for them.

**Results** (PR, kij 0 in both; script = `scripts/balance.py`, corrected in D-012):

| | Aspen | DWSIM | script |
|---|---:|---:|---:|
| reboiler duty, kW | 1019.5 | 1014.2 | 965 |
| condenser duty, kW | 1100.7 | 1089.95 | 1072 |
| top temperature, K | 361.0 | 363.2 | 360.3 |
| bottom temperature, K | 374.7 | 372.6 | 373.8 |
| epichlorohydrin in S26, mol fraction | 0.999997 | 0.999999 | not given |
| 1,2,3-trichloropropane in S26, mol/mol | 3.0e-6 | 0.55e-6 | 8.2e-6 |
| epichlorohydrin in S24, mol fraction | 0.6340 | 0.6341 | (spec) |
| epichlorohydrin lost to S24, kmol/h | 0.1350 | 0.1350 | (spec: 0.2 %) |

**Classification** (core ADR 0113):
- *Duties* (+0.5 % reboiler, +1.0 % condenser, Aspen higher): property data. Aspen uses databank
  heat capacities and vapour pressures where DWSIM's are Joback estimates and two-constant fits
  (D-012); the same specs and PR in both. Both are within a few percent of each other and of the
  corrected script.
- *Temperatures* (top 2.2 K lower, bottom 2.2 K higher in Aspen): property data, the vapour
  pressures of epichlorohydrin, trichloropropane and the chloroether (fitted, partly estimated,
  in DWSIM); the spread between top and bottom is 13.8 K in Aspen against 9.4 K in DWSIM.
- *Product purity* (library #2068, 2026-12-27). Under ADR 0113 we adopt Aspen's higher
  TCP carry-over of 3.0 mol ppm in S26 pending measured vapour pressures. DWSIM gave
  0.55 mol ppm. With only ECH and TCP overhead, the ASSUMED TCP recovery is
  `0.998 × (ECH/TCP molar ratio in S22) × 3e-6 / (1 - 3e-6)`.
  The cooled product S23 is 99.99952 wt% ECH, above the 99.9 wt% specification.
  At fixed ECH recovery, sending more TCP overhead raises the S24 ECH mole fraction
  from DWSIM's 0.6333 to 0.6346 in the balance. This explains the simulation deviation.
- *Epichlorohydrin in the bottoms*: convention, not a result: the bottoms flow is a spec (0.2 % of
  the epichlorohydrin) in both models, so the loss is the same; only its composition differs by
  0.0001.
- The revised normal boiling points in `materials.yaml` use Lecat's measurements via the
  NIST Chemistry WebBook for [D23](https://webbook.nist.gov/cgi/cbook.cgi?ID=C616239&Mask=4)
  and [D13](https://webbook.nist.gov/cgi/cbook.cgi?ID=C96231&Mask=4). With the original
  vapour-pressure fits, rerunning DWSIM gave the same duties to the precision shown.

**Sizing.** The more demanding duties are Aspen's (reboiler 1019.5, condenser 1100.7 kW), 0.5 % and
1.0 % above DWSIM's. No equipment record holds a duty or area sized from C-302's duties
(`equipment/` lists none) and the utilities in D-008 are the concept estimate; no sizing value
changes. Whoever sizes the column's condenser and reboiler takes the most demanding of the three results, the
ideal-liquid case below: 1.14 MW and 1.05 MW at least. The utilities of D-008, a concept
estimate, are not changed.

**Activity-coefficient case** (informative, `process/aspen/epichlorohydrin-1-nrtl.inp`, batch
engine only, no record): NRTL with the databank pairs of Aspen (bank VLE-IG), as D-012 recommends. The
databank holds no pair among D23, D13, TCP, BCE and ECH (its pairs are with allyl chloride and
water, absent from S22), so all pairs are left at zero and the liquid is ideal. BCE needs a heat of
vaporization for NRTL's liquid enthalpy: 5.4455e7 J/kmol at 508.14 K from the plant's vapour-pressure
fit (Clausius-Clapeyron), ASSUMED. Result: condenser 1142 kW, reboiler 1047 kW (+3.8 % and +2.7 %
against Aspen PR), top 362.1 K, bottom 375.4 K. The conclusions do not change; the model choice
cannot be tested without measured binary data (not recorded). The design is not changed on this
basis.

## D-014 Commercial route and plant boundary (2026-12-31)

Retain D-001 to D-003. The [EPA emissions report](https://19january2021snapshot.epa.gov/sites/static/files/2020-11/documents/epichlorohydrin.pdf) (September 1985,
sections 3 and 4) identifies Dow Freeport and Shell Norco as US producers in 1984.
[EPA/530-SW-86-042](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=2000EKQ0.TXT) (October 1986, profile B4, sections 3, 5 and 6)
confirms that both made allyl chloride from propylene and chlorine. The route match in
[deployments](../../deployments/epichlorohydrin.yaml) covers conversion of allyl chloride
through dichlorohydrins to ECH. We take allyl chloride at the gate and include finishing.
Shell shipped crude ECH from Norco to Deer Park for finishing and reported unspecified
differences from EPA's generic process.

B4 describes aqueous NaOH or lime for ring closure and a calcium chloride stream with
residual lime. The emissions report also allows carbonates. Which base each site used
is OPEN. Slaking quicklime on site and the D-005 dosage remain design choices.
B4's industry inputs do not establish site balances or a common feed purity basis.

The ASSUMED 50 kt/a train is smaller than Freeport (210000 tons/year, B4 Table 3-1).
Norco's separate capacity is OPEN because the table groups Shell's sites. The train is
half the reported annual scale of Map Ta Phut (100 kilotons/year,
[Solvay 2012 annual report](https://www.solvay.com/sites/solvay_solvay/files/2018-10/2012%20Annual%20Report_0_0.pdf), Emerging Biochemicals).
That plant started in 2012 on the glycerol route and serves only as a scale comparison.
Current operation, route shares and site-specific consumption remain OPEN. Keep the
concept flowsheet and LCI unchanged.

## Limits

- **L-1** Only the vacuum finishing column C-302 is simulated (D-012). The hypochlorination and
  the ring-closure section carry hydrochloric acid, calcium hydroxide and calcium chloride in
  water (core refuses them as molecules), the stripper takes the brine and the drying column
  needs the water-epichlorohydrin azeotrope; they stay propagated, with the script's duties
  (`cheme process propagate` plus a balance script, as allyl-chloride-1 does).
- **L-2** No benchmarked property package covers the chlorinated C3 compounds in water or a calcium
  chloride brine; `process/materials.yaml` declares the property method a placeholder. No
  `cheme process props` or phase result is given.
- **L-3** The inert grit of the commercial quicklime and the settling of the slaker are not
  modelled; the carbonate and silica of the lime leave with the brine unquantified.
- **L-4** The decanter and the azeotropic overhead are fixed splits, not liquid-liquid
  calculations (core's extraction model needs NRTL pairs not available here, and PR without
  interaction parameters does not give the heterogeneous water-epichlorohydrin azeotrope: the
  drying column's shortcut run asked for a minimum reflux of 21); the azeotrope's temperature
  (361 K) is an ASSUMED value.
- **L-5** The reactions have no kinetics: selectivities and conversions are given. The residence
  time of the ring closure and the epoxide's hydrolysis are the main uncertainties.
- **L-6** The NaOH variant and the glycerol route (D-001) are not modelled. No economics (TEA) at
  this stage.
- **L-7** No reviewed numbers: the isomer ratio, the dichlorohydrin selectivity, the by-product
  split, the lime excess, the separators' splits and the steam ratio are ASSUMED.

- **L-8** The finishing column's PR model is unqualified for this chlorinated, oxygenated system
  (no activity-coefficient model with user-defined compounds, no interaction parameters). The ideal-gas
  heat capacities of the dichloropropanols, epichlorohydrin and the ether are Joback estimates;
  every constant of the chloroether and the vapour-pressure fits of the three chlorohydrins are
  ASSUMED (D-012). The duties of C-302 are therefore a concept estimate, not a validated result;
  the script's independent Underwood estimate (Clausius-Clapeyron, constant relative volatility)
  agrees within 5 %.

## Core features used

`specs:` (five design specifications on feeds, core ADR 0070), `selectivity:` conversion
reactors with parallel reactions, `recovery:` component separators, `process simulate` with
DWSIM and user-defined compounds (`simulator_compound`, core ADR 0106) for a rigorous column,
`process/simulation.yaml` adiabatic modes, the generated BFD and PFD (`cheme process build`), `cheme assess lca`, the
balance-output contract (library ADR 0027).
