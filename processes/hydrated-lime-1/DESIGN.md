# Design decisions

Dry hydrated lime (calcium hydroxide powder) by atmospheric hydration of high-calcium quicklime,
library issue ChemE-as-Code/process-library#1617. Concept stage: route and boundary, design basis,
a PFD whose mass balance core solves (`cheme process propagate`, a design specification on the
product rate and one tear), the hydrator's energy balance in `scripts/balance.py` (which sets the
water and the air), closed mass, element and energy balances, and a preliminary gate-to-gate LCI.
One entry per decision: what was decided, why, what was rejected, what it assumes. The numbers
live in the YAML files (`process/*.yaml`, `lca/lca.yaml`) and `scripts/balance.py`; this file
keeps the reasons. Run of 2026-12-17 (cheme-as-code 1.17.0).

**Open sources only.** Every value comes from the EU CLM BREF (2013), a patent, a manufacturer's
public brochure, the NASA Glenn thermochemical data and the NIST WebBook, or is marked ASSUMED.
No encyclopaedia (Ullmann's, Kirk-Othmer), no licensed database and nothing from a private
sources repository was used. Facts are restated in our own words; no table, figure or text is
copied.

## Source register

| id | source | locator | read | used for |
|---|---|---|---|---|
| SRC-1 | Schorcht, F. et al. (2013) BAT Reference Document for the Production of Cement, Lime and Magnesium Oxide (CLM BREF), JRC EUR 26129 EN, doi:10.2788/12850 | section 2.2.6.4.1, p. 198-199 (hydrator, water about twice stoichiometric, 1.14 MJ per kg CaO, classifier, coarse carbonate-rich grit to selected products or landfill); 2.3.2.2, p. 224 (5 to 30 kWh per t of quicklime for hydrators, classifiers and conveying); 2.3.2.3, p. 224 (grinding 4 to 10 kWh per t for coarser grades); section on lime hydrating dust, p. 227 (vent about 800 m3 per t of hydrate, 2 g/m3 of dust before abatement, 1.6 kg/t; wet scrubbers 10 to 30 mg/Nm3); 2.2.8.1.2, p. 218 (hydrate silos vented through filters); BAT 42 in 4.3.6.2 and Table 4.7, p. 361 (fabric filter and wet scrubber BAT-AELs, below 10 and below 10 to 20 mg/Nm3); p. 338 (hydrating plants: as emitted, no oxygen reference) | full text (EIPPCB PDF) | route, water, heat of hydration check, electricity, vent volume and dust, grit route, abatement (D-001, D-006 to D-010) |
| SRC-2 | Carmeuse Lime, US 8 673 226 B2 (priority 2011), apparatus and method for forming hydrated lime, https://patents.google.com/patent/US8673226B2/en | description and examples (Google Patents prints no column numbers): hydrator feeds of 5.5 to 8.2 tons/hr of quicklime, read as US short tons (5.0 to 7.4 t/h; the only reading that reproduces the water ratio of 0.5 to 0.76 kg per kg), with 14.4 to 19.1 US gal/min of water; hydrate exits of about 89 to 173 C (192 to 343 F) for conventional hydrators and 62 to 72 C (143 to 162 F) for the patent's own; free moisture of hydrate for SO2 removal below 2.0 % | full text (Google Patents) | single-line capacity (D-002), hydrate temperature (D-006), moisture (D-007), water order of magnitude (D-007) |
| SRC-3 | Cimprogetti (2018) Lime hydrating process, brochure, https://www.cimprogetti.com/2018_03_depliant_hydration_EN_EMAIL.pdf | p. 4 and 7 | full text | three hydrator stages (premixer, reaction chamber, seasoning chamber), bag filter on top of the hydrator returning the dust, separator for chemical and building grades (D-004, D-008, D-009); marked as manufacturer literature |
| SRC-4 | McBride, B.J., Gordon, S., Reno, M.A. (1993) NASA TM-4513, the NASA Glenn coefficients, through core's Cantera integration | species CaO(s), CaO2H2(s), CaCO3(caL), MgO(s), SiO2(Lqz), AL2O3(a), Fe2O3(s), H2O(L), H2O, N2, O2, Ar | used | all enthalpies of scripts/balance.py, including the heat of hydration (D-006) |
| SRC-5 | NIST Chemistry WebBook, SRD 69, water, Antoine parameters (Stull 1947, 255.9 to 373 K) | phase-change data | used | dew point of the vent gas (D-008) |
| SRC-6 | processes/lime-1 (this library) | flowsheet stream S9, lca/dataset.yaml | used | the quicklime feed and its composition (D-003) |

## D-001 Route and boundary (2026-12-17)
Decision: dry hydrated lime by atmospheric hydration: quicklime is milled, sprayed with water in a
premixer, reacts in an agitated hydrator and finishes in a seasoning chamber; the excess water
leaves as steam with a small air flow through a fabric filter on the hydrator; an air classifier
rejects a coarse grit. Boundary: milled-quicklime bin in, hydrate to the product silos out;
process water, air and electricity as terminals; grit to landfill, vent to atmosphere.
Reason: this is the route the CLM BREF describes for hydrated lime (SRC-1) and the one the issue
names. It is the form the library's consumers take (bromine-1, potassium-permanganate-1).
Rejected: milk of lime and lime putty (slaking in excess water to a suspension, SRC-1 2.2.6.4.2):
a different product with no water evaporation, a variant for a later folder. Dolomitic (pressure)
hydrate: needs a pressure hydrator for the MgO and dolime from another kiln; a variant. Neither
is covered here.
Assumes: the hydrate plant stands beside the lime kiln (no transport of the quicklime counted).

## D-002 Capacity and operating time (2026-12-17)
Decision: 10 t/h of hydrated lime from one hydrator line, 8000 h/a (80 kt/a). ASSUMED.
Reason: one line of about the size of the patent's hydrators, which take 5.5 to 8.2 US short
tons/h of quicklime, about 5.0 to 7.4 t/h (SRC-2); our line, at 7.95 t/h of quicklime, is about
7 % above that range. The operating time is lime-1's. The capacity is a normalisation
basis of the inventory, not a claim about a plant.
Rejected: a world-scale figure (no source); several lines (no effect on the specific inventory at
this stage).

## D-003 Feed (2026-12-17)
Decision: the quicklime is lime-1's screened product (its stream S9: 93.6 wt% CaO, 3.4 wt% CaCO3,
1.6 wt% MgO, 0.75 wt% SiO2, 0.47 wt% Al2O3, 0.16 wt% Fe2O3), at 303.15 K from the bin (ASSUMED).
Its flow, 7953.5 kg/h, is not set: core's specification `rate` varies S1 until the product is
10 t/h. In the LCI it links to lime-1's dataset kg for kg, because it is lime-1's own commercial
quicklime, not pure CaO (no `content`, ADR 0043).
Reason: the library's own quicklime keeps the chain consistent (the issue asks for it).
Assumes: no other impurities (sulphur, residual fuel), no reactivity data; the hydration is
treated as complete to 99.5 % (D-005) whatever the reactivity.

## D-004 Equipment and steps (2026-12-17)
Decision: Z-101 quicklime mill (all solids pass; its aspiration dust returns to the feed,
ASSUMED); M-101 premixer, where the water meets the quicklime; R-101 hydrator with the air inlet
and the filter dust return; R-102 seasoning chamber, which in the flowsheet is a pass-through
(R102) plus the vent/solid split (V101); F-101 fabric filter; S-201 air classifier; T-101 quicklime
bin, T-201 hydrate silo and T-202 grit bin as equipment without a flowsheet step. The hydration is
counted in R101 alone.
Reason: the three-stage hydrator of SRC-3 (premixer, reaction chamber about twice its volume,
seasoning chamber for retention and homogenising); a step per stage shows the PFD the reader
expects. Counting the reaction in one step keeps the energy balance in one box (D-006).
Rejected: a single hydrator step (hides the premixer and seasoning stages); splitting the
reaction across the stages (no open data on how far it goes in each).

## D-005 Reaction and conversion (2026-12-17)
Decision: CaO(s) + H2O(l) -> Ca(OH)2(s), 99.5 % of the CaO converted (ASSUMED); MgO, CaCO3 and
the inert oxides do not react (ASSUMED).
Reason: high-calcium quicklime hydrates fast and almost fully at atmospheric pressure; the
unreacted share is an estimate, kept small because the classifier takes the unhydrated cores
(D-009). MgO of dead-burnt or dolomitic lime hydrates only under pressure (why the dolomitic
pressure hydrate is a separate route, D-001); at 1.6 wt% in this feed, the error is small.
Assumes: no recarbonation by the air's CO2 (the air is taken without CO2, as lime-1's).

## D-006 Energy balance of the hydrator (2026-12-17)
Decision: the premixer, hydrator and seasoning chamber are one adiabatic box apart from a shell
loss of 5 % of the hydration heat (Q1, ASSUMED). The hydrate and the vent gas leave at 373.15 K
(ASSUMED, a dry atmospheric hydrator runs about at the boiling point of water; the patent reports
hydrate exits of about 89 to 173 C for conventional hydrators and 62 to 72 C for its own design,
SRC-2). The heat of hydration comes from the NASA Glenn
enthalpies (SRC-4): -65.18 kJ/mol at 298.15 K, 1.162 MJ per kg of CaO, against the BREF's 1.14
(SRC-1), 2 % apart. Of the 2392 kW released, 77 % evaporates the excess water (1853 kW), 11 %
heats the solids, 5.5 % the air, 5 % is the shell loss.
Reason: the excess water is what the hydration heat can evaporate; making it the result of the
energy balance, not a chosen ratio, is the calculation the issue asks for, and the BREF's "about
twice the stoichiometric water" (SRC-1) is then an independent check (benchmark
`hydrate-water-per-cao`: 2.08 times).
Sensitivity (scripts printed by a scratch run of balance.py): shell loss 0 or 10 % changes the
water by +/-3.5 %; hydrator 363 or 383 K by +2.0/-2.0 %; vent 600 or 1000 m3/t by +1.6/-1.6 %;
water at 278 or 303 K by -1.7/+2.6 %; moisture 0.2 or 1 % by -0.2/+0.4 %.
Limitation L-1: core's energy balance does not carry solids' enthalpies through the flowsheet
steps, so the duty is in `scripts/balance.py` (ADR 0027 output: S3, S4, P1, P2, Q1, checked by
`scripts/check_balance_scripts.py`), not in core's energy balance.

## D-007 Water and moisture (2026-12-17)
Decision: the water fed (S3, 4973 kg/h, 0.625 kg per kg of quicklime) is the water bound
(2380 kg/h) plus the free moisture the hydrate keeps (0.5 wt%, ASSUMED) plus the steam the energy
balance evaporates (2541 kg/h). The water is clean process water at 288.15 K and 300 kPa
(ASSUMED); its salts are not modelled.
Reason: a dry, free-flowing hydrate keeps well below 1 % free water (SRC-2: below 2.0 % for a
flue gas grade); 0.5 % is a choice inside that.

## D-008 Vent gas, air and dedusting (2026-12-17)
Decision: the vent is 800 m3 per t of hydrated lime (SRC-1), read as normal m3 (273.15 K,
101.325 kPa) of the wet gas (ASSUMED reading; the BREF gives "m3"). The air drawn in (S4,
6251 kg/h) is what makes the steam and air together that volume. The vent carries 2 g/m3 of dust
(1.6 kg/t, SRC-1); a pulse-jet fabric filter on the hydrator collects 99.75 % (ASSUMED) and drops
it back (S9, the tear), leaving about 5 mg/Nm3 (BAT-AEL below 10 mg/Nm3 for fabric filters,
SRC-1 Table 4.7). The vent is 39.5 mol% steam with a dew point of 349 K (SRC-5); the filter is
insulated and kept above it (ASSUMED).
Reason: the brochure's hydrator has its bag filter on top (SRC-3), and a fabric filter returns the
dust as product, while a wet scrubber turns it into a milk of lime to recycle as hydration water.
Rejected: wet scrubber (often used for hydrators because of the moisture, SRC-1 BAT 42): its water
loop and the condensation it causes need data that no open source gave; a variant.
Assumes: no condensation in the filter; the dust is of the hydrate's composition.

## D-009 Classifier and grit (2026-12-17)
Decision: the air classifier rejects 385 kg/h of grit, 3.7 % of its feed (3.85 % of the product): the shares of each
component sent to the grit are ASSUMED (CaCO3 60 %, the inert oxides 50 %, MgO 30 %, unreacted CaO
80 %, Ca(OH)2 1 %), so the grit is coarse and carbonate-rich as the BREF describes (SRC-1). The grit
keeps the hydrate's moisture. It goes to inert landfill (`inert-waste-landfill`, in the system as
docs/system-model.md requires), not to a co-product.
Reason: the BREF names the coarse, carbonate-rich reject and says it is put into selected products
where possible, otherwise landfilled (SRC-1); without a named outlet and an open price or use, the
conservative choice is landfill and a single-output dataset.
Rejected: a co-product (would need allocation and a market for a reject of no stated use); a
grit mill returning it to the product (a variant some plants run, SRC-1 "stored, ground or
recycled").
Assumes: no open figure for the grit share was read; the shares are the largest assumption on the
product's purity (96.9 wt% Ca(OH)2).

## D-010 Electricity (2026-12-17)
Decision: P1, the mill: 7 kWh per t of quicklime, the midpoint of the BREF's 4 to 10 kWh/t for
coarser grades (55.7 kW). P2, the hydrator, classifier, conveying and the filter fan: 17.5 kWh per
t of quicklime, the midpoint of the BREF's 5 to 30 (139.2 kW). Total 19.5 kWh per t of hydrate.
Both ASSUMED.
Reason: no equipment is sized at this stage; the BREF ranges are the only open figures. The
benchmark `hydrate-electricity` is therefore not independent.

## D-011 LCI (2026-12-17)
Decision: functional unit 1 kg of hydrated lime, cradle-to-gate, RER, cut-off. feed:QL links to
lime-1's dataset (D-003); feed:WATER to the shared `water` entry; product:GRIT to
`inert-waste-landfill` (D-009); feed:POWER to the library's electricity. The vent's steam, N2, O2
and Ar are free. The stack dust (every component of S10's dust) links, by `biosphere:` overrides
in lca/mappings.yaml, to `dust.lime-hydrator-fabric-filter`, which splits it into the three
particulate-matter size classes by ADR 0055's third rule: the generic AP-42 Appendix B.2 category 4
(processed ores and nonmetallic minerals) carried through B.2-3's fabric-filter efficiencies
(46 % below 2.5 um, 42 % 2.5 to 10 um, 12 % above 10 um). ASSUMED proxy: AP-42 section 11.17's
own distribution for a hydrator, which ADR 0055 would prefer if it exists, was not read in this
session (I-05); the lime kiln's entry is not reused because it describes a combustion source.
Excluded and recorded: bin-vent dust of the silos (SRC-1 2.2.8.1.2), the mill's
aspiration filter, diffuse dust of conveying and loading (no flow per t in SRC-1).
Reason: the build reports what is not known instead of a guess (ADR 0022); dust of unknown size
counts by a cited AP-42 split instead of a gap (ADR 0055).

## D-012 Hazards (2026-12-17)
Quicklime reacts strongly with water and releases about 1.16 MJ per kg of CaO: water reaching the
quicklime bin or the mill can overheat and pressurise them, so both are kept dry and closed. The
hydrator runs at about 100 C with steam and hot caustic dust; the hydrate and the quicklime are
alkaline and harm eyes, skin and lungs. A blocked filter or vent fan pressurises the hydrator with
steam. No HAZOP at the concept stage.

## D-013 Consumers (2026-12-17)
Decision: bromine-1 and potassium-permanganate-1 counted their hydrated lime by the shared
`calcium-hydroxide` slug (a Tier-0 screening entry). Their `feed:LIME` now links to this dataset
with `content: {component: CAOH2, fraction: 0.969028}` (ADR 0043), because both count pure
Ca(OH)2 (dataset composition CaOH2 1.0) and this product is 96.9 wt% Ca(OH)2: 1.032 kg of hydrate
per kg of Ca(OH)2. Both consumers are GLO, the producer EU.
Kept only because the strict LCI build stays green (PROGRESS.md).

## D-014 Registry, market and coverage (2026-12-17)
Decision: no new registry grade: the product is the substance's ordinary dry commercial form, as
lime-1's quicklime is ungraded under `calcium-oxide`. `markets/calcium-hydroxide.yaml`: an RER
production mix with this one supplier (share 1.0, status assumed). Coverage: a new entry
`hydrated-lime`, rank 192 (provisional), because the entry `lime` names calcium-oxide and the
catalog build checks that a covering process makes its entry's chemical; lime's note now points to
it.

## ASSUMED register

| id | value | where | why |
|---|---|---|---|
| A-1 | 10 t/h of hydrate, one line | D-002 | normalisation basis, about 7 % above the patent's largest hydrator run |
| A-2 | 8000 h/a | D-002 | as lime-1 |
| A-3 | quicklime at 303.15 K | D-003 | from the bin after the mill |
| A-4 | water at 288.15 K, 300 kPa, clean | D-007 | ordinary process water |
| A-5 | 99.5 % of the CaO hydrated | D-005 | fast, near-complete hydration of high-calcium lime |
| A-6 | MgO, CaCO3, inert oxides inert | D-005 | MgO needs pressure hydration |
| A-7 | hydrate and vent at 373.15 K | D-006 | atmospheric hydrator near the boiling point |
| A-8 | shell loss 5 % of the hydration heat | D-006 | insulated vessels, no data |
| A-9 | free moisture 0.5 wt% | D-007 | inside SRC-2's below 2 % |
| A-10 | 800 m3/t read as normal m3 of wet gas | D-008 | the BREF gives the unit without a state |
| A-11 | filter collects 99.75 % | D-008 | gives about 5 mg/Nm3, under the BAT-AEL |
| A-12 | filter above the dew point, no condensation | D-008 | insulated filter |
| A-13 | grit shares per component | D-009 | no open figure |
| A-14 | grit to inert landfill | D-009 | one of the BREF's two outlets, the conservative one |
| A-15 | mill 7 kWh/t of quicklime | D-010 | BREF midpoint |
| A-16 | hydrating 17.5 kWh/t of quicklime | D-010 | BREF midpoint |
| A-17 | mill aspiration dust returned | D-004 | closed mill circuit |
| A-18 | generic EU site beside the kiln | D-001 | not chosen |

Calculated (not assumed): the quicklime flow (core's specification), the water and air flows, the
steam and vent composition, the dust loop (core's tear), the product and grit compositions, the
heat of hydration, the energy terms, the dew point. Of the purchased energy, all of it
(electricity) rests on assumptions (A-15, A-16). Of the hydration heat's sinks, the steam (77 %)
is calculated and about 23 % (solids, air, loss) rest on A-7, A-8 and A-10.

## Open items
- I-01: grit share and composition from a plant or an open measurement (A-13).
- I-02: the vent volume's state (A-10) and a wet-scrubber variant (D-008).
- I-03: equipment sizing and the electricity per drive instead of BREF midpoints (A-15, A-16).
- I-04: the hydration's progress per stage and the quicklime's reactivity (D-004, D-005).
- I-05: dust size distribution of the stack (check AP-42 section 11.17 and Table B.2-1 for a
  hydrator's own distribution, which would replace the category 4 proxy), silo vents and diffuse
  sources (D-011).
- I-06: milk of lime, lime putty and dolomitic pressure hydrate as variants (D-001).
- I-07: a rank for the coverage entry on the roadmap's criteria (D-014).
