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
three library processes (allyl-chloride-1, chlor-alkali-1, lime-1) and the issue's first named
route; the open data are enough for a concept balance.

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
for the inventory and a size inside the range of one large plant's train, not a claim about a
commercial plant. A design specification (`capacity`) sets the chlorine so that the product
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
reaction heat warms the liquor 21 K to 319 K (D-008), inside the 20-70 C window of SRC-2. The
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
  volatility to trichloropropane 3.4, 1.3 times the minimum reflux), with 1 % of the
  trichloropropane; the heavy ends (0.0038 kg per kg of product) are mostly epichlorohydrin and
  2,3-dichlorohydrin and go to the thermal oxidiser. The vacuum keeps the column below the
  temperature at which the epoxide polymerises (ASSUMED reason, not sourced here).
The overall yield on allyl chloride is 84.1 mol%; the losses are the 10 % not to dichlorohydrin
(D-004), the ring closure's 3 % to the chlorodiol and its unconverted 2 % of the 2,3-isomer, and
the columns' 0.5 % in total.

## D-008 Energy, heat integration and utilities (2026-12-13)

No property package of core covers these components with water and a calcium chloride brine
(L-2), so scripts/balance.py gives every duty and every temperature that follows from a heat, on
simple data stated at its head:
- reaction heats from SRC-8 and SRC-9 (kJ/mol): hypochlorination -257 and -261, trichloropropane
  addition -225, neutralisation -64.6, ring closures about +0.7 to +4.5, the chlorodiol paths
  -86 to -90, slaking -64.5; the ether's is ASSUMED twice the first. The liquid allyl chloride is
  the gas value less a Riedel-Watson heat of vaporization; the aqueous values are infinite-dilution
  values, a few kJ/mol off at the plant's 0.1-3 wt% salts (a source of error of a few kelvin);
- liquors at 4.15 kJ/(kg K), organics at 2.0, both ASSUMED;
- feed-effluent exchanger E-201: the liquor from 319 K to 363 K takes 11.7 MW from the brine
  (374 K to 335 K), 10.5 K approach at the hot end: ASSUMED; without it the stripper's duty
  would be 2.3 times higher;
- stripper reboiler 9.0 MW on LP steam at 450 kPa(a) (421 K), condenser 6.1 MW; the steam is 1.56
  kWh per kg of product in all, the stripper 92 % of it. The 1.5 kg water per kg of epichlorohydrin
  in the overhead is the lever: at the azeotrope's own 0.33 the duty would fall to about 40 %.
- the brine's 8.2 MW to cooling water is not recovered further (a low-grade heat source for a
  later heat-integration study); the three columns' condensers and the product coolers reject 0.74
  MW; pumps and agitators 155 kW (the 222 t/h of process water to 300 kPa, ASSUMED 50 %).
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

## D-011 Simulation scope: DWSIM tried, not usable (2026-12-13)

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

## Limits

- **L-1** DWSIM is available here (Docker), but cannot run this system: epichlorohydrin, the
  dichloropropanols, the chlorodiol and the chloroether are not in its compound database, and
  the stripper feed is a calcium chloride electrolyte (D-011). The library's other route
  (`cheme process propagate` plus a balance script) was used, as allyl-chloride-1 does.
  `cheme process simulate` is not claimed.
- **L-2** No benchmarked property package covers the chlorinated C3 compounds in water or a calcium
  chloride brine; `process/materials.yaml` declares the property method a placeholder. No
  `cheme process props` or phase result is given.
- **L-3** The inert grit of the commercial quicklime and the settling of the slaker are not
  modelled; the carbonate and silica of the lime leave with the brine unquantified.
- **L-4** The decanter and the azeotropic overhead are fixed splits, not liquid-liquid
  calculations (core's extraction model needs NRTL pairs not available here); the azeotrope's
  temperature (361 K) is an ASSUMED value.
- **L-5** The reactions have no kinetics: selectivities and conversions are given. The residence
  time of the ring closure and the epoxide's hydrolysis are the main uncertainties.
- **L-6** The NaOH variant and the glycerol route (D-001) are not modelled. No economics (TEA) at
  this stage.
- **L-7** No reviewed numbers: the isomer ratio, the dichlorohydrin selectivity, the by-product
  split, the lime excess, the separators' splits and the steam ratio are ASSUMED.

## Core features used

`specs:` (five design specifications on feeds, core ADR 0070), `selectivity:` conversion
reactors with parallel reactions, `recovery:` component separators, `process/simulation.yaml`
adiabatic modes, the generated BFD and PFD (`cheme process build`), `cheme assess lca`, the
balance-output contract (library ADR 0027).
