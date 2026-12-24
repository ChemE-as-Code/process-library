# Design decisions

Linear alkylbenzene (LAB) from purchased C10-C13 n-paraffins and benzene, issue
ChemE-as-Code/process-library#1417. Concept stage: route and boundary, design basis, balanced
BFD/PFD, reactor-hazard screen, preliminary cradle-to-gate LCI (foreground only). One entry per
decision: what was decided, why, what was rejected, what it assumes. The numbers live in the
YAML files (`process/*.yaml`, `lca/lca.yaml`) and `scripts/lab_balance.py`; this file keeps the
reasons. Run of 2026-12-10 (cheme-as-code v1.14.0, core commit 067587f).

A clean-room build: only open sources (patents, open-access papers, PubChem, the `chemicals` and
`thermo` packages). The encyclopedia article the issue names as a discovery source was not read
and nothing in this folder derives from it.

## Source register

Facts are restated in our own words; no table, figure or text is copied.

| id | source | locator | read | used for |
|---|---|---|---|---|
| SRC-1 | Condea Augusta (Radici, Cozzi, Giuffrida, Zatta), EP 0 589 511 B1 (1997) "Improved process for producing linear alkylbenzenes", https://patents.google.com/patent/EP0589511B1/en | Examples 1 to 4, description | full text (Google Patents) | the dehydrogenation / selective hydrogenation / alkylation / three-column scheme; dehydrogenation at 485 C, 2.0 kg/cm2, LHSV 21, H2/paraffin 8 mol/mol (general 0.5-20), Pt 0.01-2 wt% with alkali; effluent 85.0 % paraffin, 11.9 % mono-olefin, 0.6 % diolefin, 2.5 % aromatics (feed 0.25 % aromatics); feed n-C10 10.3, n-C11 31.7, n-C12 30.6, n-C13 26.1 %; selective hydrogenation on 0.25 % Pd/alumina at 80 C, 3 kg/cm2, LHSV 3, H2/diolefin 1.15, diolefins not measurable after it, selectivity up to 90 %; heavy alkylate mostly alkyl-polyalkylbenzenes with 0.8-3 % LAB, molar mass 328-389; AlCl3-route balances of 788-868 kg paraffin and 330-352 kg benzene per t LAB (not our route: used as a plausibility range only) |
| SRC-2 | UOP (Kocal), US 5 196 574 A (1993) "Detergent alkylation process using a fluorided silica-alumina", https://patents.google.com/patent/US5196574A/en | claims, general procedure, Examples 2 to 4 | full text (Google Patents) | fluorided amorphous silica-alumina (75:25, 2.5 wt% F); 80-140 C, 200-1000 psig, LHSV 0.3-6, benzene/olefin 5-30 (8-20 preferred); targets: olefin conversion at least 98 %, monoalkylbenzene selectivity at least 85 %, linearity at least 90 %; Example 4 (catalyst G, 135 C, 500 psig, 25:1): 100 % conversion, linearity 92.6 %, selectivity 91.5 %; lower temperature gives higher linearity |
| SRC-3 | He, S. et al. (2015) industrial PACOL dehydrogenation of C10-C13 n-paraffins on Pt-Sn-K-Mg/Al2O3, Chem. Eng. J., doi:10.1016/j.cej.2015.04.050 | abstract | abstract statement only, as a search engine quoted it; the University of Twente repository page returned HTTP 403 | conversion 11.6 % per pass and mono-olefin selectivity 94.1 % over a 72-day industrial run (D-007) |
| SRC-4 | Monsanto (Dyroff), US 5 324 880 A (1994) "Process for dehydrogenation of paraffin", https://patents.google.com/patent/US5324880A/en | claims, Examples 1-6 | full text to about three quarters (Google Patents) | per-pass conversion 5-15 % preferred; H2/HC 0.5-1.9 claimed against a prior teaching of at least 2; inlet up to about 450 C, 1-3 atm; endothermic, single bed or two with reheat; aromatics rise across the bed |
| SRC-5 | Shokri, A., Karimi, S. (2022) "A Review in Linear Alkylbenzene (LAB) Production Processes in the Petrochemical Industry", Russ. J. Appl. Chem. 94(11) 1546-1559, doi:10.1134/S1070427221110094, PMC8867685 (open access in PMC) | Tables 1-3, sections on HF variables, LAB market | full text (PMC) | process shares (dehydrogenation/alkylation 81 %, chlorination 10 %, olefins 9 %); Detal vs HF: LAB content, linearity, 2-phenyl; per t LAB 0.78 t paraffin, 0.33 t benzene, 281 kWh (Detal); HF at about 38 C and benzene/olefin about 10; paraffin feed above 98 % purity; world capacity 1.4 Mt (2018); Detal plants of 90-220 kt/a in Table 5 (Qatar 100 kt/a); 80 kt/a is the review's cost-comparison basis; by-product hydrogen of 95 mol%. Some table cells are garbled in the PMC text (noted where used) |
| SRC-6 | Sasol Technology, US 7 737 312 B2 (2010) "Production of linear alkyl benzene", https://patents.google.com/patent/US7737312B2/en | detailed description | about 80 % of the text (Google Patents) | Pacol at 400-500 C and 300 kPa(a), Pt on alumina, conversion limited to 10-15 %; DeFine hydrogenates dienes to mono-olefins, PEP removes cyclic compounds; Detal above 100 C, LAB linearity above 92 % |
| SRC-7 | He, S. et al. (2019) kinetics of n-dodecane dehydrogenation over a commercial Pt-Sn-K-Mg/Al2O3, Applied Catalysis A (open access, CC BY-NC-ND) | abstract | abstract statement only, as a search engine quoted it; the repository PDF returned HTTP 403 | industrial operation at 475-490 C and 0.1-0.25 MPa; experiments at 450-470 C (context for D-007; no number taken into the model) |
| SRC-8 | `chemicals` 1.5.x and `thermo` packages (Caleb Bell) via `cheme chemistry thermo` and `cheme run` | CRC, ATcT, API TDB, Yaws, WebBook formation data; TRC/Joback ideal-gas Cp; liquid Cp, Hvap, vapour pressure correlations | used | process/materials.yaml, heats of reaction, the script's enthalpies, temperatures (ADR 0037: single facts with the package named) |
| SRC-9 | PubChem PUG REST (CAS cross-references) | compounds 22170, 15597206, 31237; substance SID 135353039 | used | CAS of the surrogates and of LAB (67774-74-7, "Benzene, C10-13-alkyl derivs.") |

Not used: copies of a licensor's LAB data sheet and of a petrochemical handbook on a document
sharing site (not authorised copies); the Ullmann's article named in the issue (licensed, not
read); the Honeywell UOP web pages (no numbers).

## D-001 Route and boundary (2026-12-10)
Decision: the dehydrogenation route with a solid-acid alkylation: Pacol-type dehydrogenation of
C10-C13 n-paraffins on platinum-tin with hydrogen recycle, DeFine-type selective hydrogenation of
the diolefins, light-ends stripping, PEP-type adsorption of the aromatic by-products, Detal-type
fixed-bed alkylation of benzene on fluorided silica-alumina, then benzene, paraffin and LAB
columns, with the unconverted paraffins recycled to the dehydrogenation.

Boundary: **purchased n-paraffins** (and benzene) in; LAB, heavy alkylate, net hydrogen-rich
gas, light ends and rejected aromatics out. Why paraffins, not olefins: the dehydrogenation only
converts about 12 % of the paraffin per pass (SRC-3, SRC-6), so the alkylation is fed a dilute
olefin-in-paraffin stream (about 11 wt% olefin) and the unconverted paraffin comes back from the
paraffin column to the dehydrogenation: the two sections are one loop, and the 11 % olefin stream
is not a traded product. Cutting the boundary at "olefins" would cut that loop and need an
invented olefin feed and paraffin sink. The n-paraffins, on the other hand, are a traded raw
material priced per tonne (SRC-5, Table 3; purity above 98 %). Why not kerosene: the n-paraffin
extraction (molecular-sieve adsorption of hydrotreated kerosene) is a separate unit with its own
large return stream (denormalised kerosene to the refinery), better a library entry of its own.
Purchased linear alpha-olefins (SRC-5's "high-olefin alkylation", about 9 % of capacity) are a
different variant, not this boundary.

Why solid acid, not HF: no hydrogen fluoride handling (acutely toxic, the issue's hazard flag), no
acid regeneration and neutralisation wastes, higher linearity and 2-phenyl content (SRC-5,
Table 2), and the only route with open numerical data for the catalyst (SRC-2). The HF variant
(about 38 C, benzene/olefin about 10, acid/hydrocarbon 70:30 by volume, SRC-5) and the AlCl3 /
chlorination routes stay listed in coverage.yaml as uncovered variants.

## D-002 Capacity and operating hours (2026-12-10)
Decision: 100 kt/a LAB at 8000 h/a (12.5 t/h). ASSUMED: one train at the low end of the Detal plants
of 90-220 kt/a in SRC-5 (Table 5; Qatar 100 kt/a); the review's 80 kt/a is its cost-comparison basis, not
a plant size. 8000 h allow for catalyst changes in the dehydrogenation and swings in the
alkylation; neither is modelled.

## D-003 Feeds (2026-12-10)
Decision: n-paraffins at 313 K and 500 kPa(a), taken as pure normal paraffin (98+ % in practice,
SRC-5; iso-paraffins and aromatics of the feed not modelled); benzene at 303 K, 300 kPa(a), pure.
Both are solved by core's design specifications (D-010 for benzene).

## D-004 Surrogate components (2026-12-10)
Decision: the C10-C13 cut is one carbon number, C12: n-dodecane, dodecene, dodecadiene,
hexylbenzene (aromatic by-product), 1-phenyldodecane (LAB), 1,4-didodecylbenzene (heavy
alkylate); propane for cracked light ends. Reason: a single pseudo-component per class keeps the
balance closed on elements and lets every reaction be balanced exactly. Consequence: LAB is
246 kg/kmol against about 240 for a real C10-C13 product (SRC-1's feed averages C11.7), so the
paraffin and benzene per kg LAB are about 2 % off on that ground alone (D-016). The diolefin's and
the heavy alkylate's liquid properties are those of dodecene and of LAB (scaled by molar mass) in
the script. Rejected: four carbon numbers (C10 to C13) in parallel: four times the components, no
open data for the per-carbon-number conversions.

## D-005 Heats of reaction (2026-12-10)
Decision: from the formation enthalpies of process/materials.yaml (SRC-8) where every component
has one (dehydrogenation +124 MJ/kmol, aromatisation +235, cracking -128, alkylation -96.8).
Dodecadiene and didodecylbenzene have none in the package: their formation enthalpies are
group-increment estimates (diolefin = olefin + [olefin - paraffin] = -41.4 MJ/kmol; dialkylbenzene
= LAB + [LAB - benzene] = -441.2 MJ/kmol), ASSUMED, used for the second dehydrogenation, the
selective hydrogenation and the dialkylation. Their errors move small duties only (these
reactions are below 3 % of the extents).

## D-006 Balance method (2026-12-10)
Decision: core solves the mass balance (three conversion reactors with sourced selectivities,
six component separators with ASSUMED recoveries, a gas splitter, three tears S30, S3, S23 and
two design specifications); `scripts/lab_balance.py` solves the same balance independently (agrees
within 0.2 kg/h on every stream) and supplies the temperatures and every duty: core has no
qualified property package for C12 hydrocarbons with hydrogen (property_method placeholder). The
script uses ideal-gas enthalpies (SRC-8 polynomials) and liquid enthalpy = ideal gas minus
thermo's heat of vaporisation; the C12 range in the Pacol effluent is flashed as one
pseudo-component with dodecane's vapour pressure (Raoult); columns are energy balances with
condenser duty (1 + R) D Hvap. Plant energy balance closes within 0.22 % of the heat and work in
(the remainder: pump work not counted, the light ends taken as gas). The balance-output contract
(ADR 0027) is followed: `uv run scripts/check_balance_scripts.py` reports 30 cited values, 0 not
ok.

## D-007 Dehydrogenation (Pacol-type) (2026-12-10)
Decision: adiabatic bed R-101 with 485 C inlet (SRC-1 Example 1; SRC-7's industrial 475-490 C),
outlet 200 kPa(a) (SRC-1's 196 kPa; SRC-6's 300 kPa; SRC-7's 0.1-0.25 MPa), paraffin conversion
0.116 per pass and mono-olefin selectivity 0.941 (SRC-3). The remaining 5.9 % of the converted
paraffin is ASSUMED: 2.5 % diolefins, 2.5 % aromatics, 0.9 % hydrocracking to light ends,
guided by SRC-1 Example 1 (diolefins 0.6 % and aromatics +2.25 % of the effluent at a higher
conversion; its selectivity would be about 80 %, lower than SRC-3's industrial run). Hydrogen
recycle 6 mol per mol hydrocarbon at the inlet, ASSUMED between SRC-4's claimed 0.5-1.9 and SRC-1's
8 (general 0.5-20); the outlet cools by about 21 K (script). The feed is vaporised against the
effluent to 693 K (ASSUMED approach) and the fired heater H-101 takes it to 758 K. Separator V-101
at 313 K and 160 kPa(a): 99.95 % of the hydrogen and 95 % of the light ends to the gas, ASSUMED.
Compressor K-101 160 to 320 kPa(a). Splitter: 98.03 % of the gas recycled, 0.055 % to the
selective hydrogenation, 1.91 % net gas, the fractions from the script for the 6:1 ratio and
1.15 mol H2 per mol diolefin. The model's net gas is 99 mol% H2; SRC-5 gives 95 mol% for the
by-product hydrogen of real plants, so the real net gas is leaner (more cracking and light ends
than the ASSUMED 0.9 % split and V-101 recoveries give); no model change at the concept stage.

## D-008 Selective hydrogenation (DeFine-type) and stripper (2026-12-10)
Decision: liquid-phase fixed bed R-201 on Pd/alumina at 353 K and 300 kPa(a) with 1.15 mol H2 per
mol diolefin (SRC-1 Example 3); all diolefins converted, 90 % to mono-olefin and 10 % to paraffin
(SRC-1: selectivity up to 90 %; the split ASSUMED). The stripper C-201 takes all hydrogen, light
ends and the benzene slip overhead (sharp split, ASSUMED) with a boil-up of 0.10 mol per mol feed
(ASSUMED) on hot oil.

## D-009 Aromatics removal (PEP-type) (2026-12-10)
Decision: an adsorber A-301 rejects 95 % of the aromatics (ASSUMED); its desorbent loop is not
modelled. Without it the aromatics would accumulate in the paraffin loop (they boil with the
paraffins) and alkylate to heavy by-products (SRC-6: PEP removes the cyclics).

## D-010 Alkylation (Detal-type) (2026-12-10)
Decision: adiabatic fixed bed R-401 of fluorided silica-alumina, liquid phase, 408 K inlet and
3.55 MPa(a) (SRC-2 Example 4: 135 C, 500 psig), 20 mol benzene per mol olefin (SRC-2: 8-20
preferred, examples 15 and 25), olefin conversion 0.995 (SRC-2: at least 98 %, the examples
100 %), selectivity 0.915 mol LAB per mol olefin converted (SRC-2 Example 4), the rest taken as
dialkylbenzene: 0.0425 mol heavy alkylate per mol olefin converted. Selectivity basis: SRC-2
defines selectivity as moles of monoalkylbenzene per mole of olefin consumed, while its
examples table labels the column wt%; the definition is followed (molar reading). A wt%
reading would give 0.9006 mol LAB and about 0.095 kg heavy alkylate per kg LAB instead of 0.080.
The value was measured at 25:1 benzene/olefin and is applied at 20:1, where monoalkylate
selectivity would be somewhat lower (ASSUMED unchanged). The outlet is 420.5 K (script). The benzene ratio is a core design specification on S24's benzene
mole fraction (0.69267, from the script for 20:1) that sets the fresh benzene. The catalyst's
benzene-wash regeneration in a swing bed is not modelled (no open data on its benzene and heat
use). Rejected: the 25:1 of the examples (more benzene to distil for no modelled benefit).

## D-011 Fractionation (2026-12-10)
Decision: three columns as component splits with ASSUMED recoveries: C-501 (150 kPa(a) top)
99.99 % of the benzene overhead, the slip going with the paraffins and leaving with the stripper's
light ends (it is the benzene loop's only exit besides the reaction, so core's tear converges);
C-502 (vacuum, 20 kPa(a) top) all of the C12 range overhead to the dehydrogenation; C-503
(vacuum, 5 kPa(a) top) 99.8 % of the LAB overhead, 0.2 % in the heavy alkylate (about 2.5 wt% of
it, inside SRC-1's 0.8-3 %). Reflux ratios 0.6, 0.5, 0.5 (ASSUMED); bottoms 1.3 times the top
pressure (ASSUMED); the heavy alkylate's bottoms temperature is LAB's boiling point plus 60 K
(ASSUMED). Reboilers on hot oil (D-013), condensers and coolers on cooling water.

## D-012 Machines (2026-12-10)
Decision: compressor polytropic efficiency 0.75, pump efficiency 0.65 (ASSUMED); liquid densities
of 750-876 kg/m3 for the pump powers (ASSUMED round values). The flowsheet's 208 kWh/t of LAB
counts K-101, P-201 and P-401 only; vacuum, reflux and transfer pumps, air coolers and the
adsorber's loop are not counted (SRC-5: 281 kWh/t for a Detal complex). Open item O-05.

## D-013 Utilities and heat supply (2026-12-10)
Decision: fired heat for the charge heater and a hot-oil heater serving the four reboilers (their
bottoms are at 519-556 K), counted as heat absorbed (8.7 GJ per t LAB; steam 3.6 GJ per t); LP steam 450 kPa(a) for
the DeFine feed heater, MP steam 1500 kPa(a) for the alkylation feed heater; cooling water
298/308 K. No heat integration beyond the Pacol feed/effluent exchanger (Q1 38 MW): the
alkylation feed heater (10.1 MW of MP steam) and the benzene column's condenser (16.6 MW) could
largely be integrated (a feed/effluent exchanger on R-401, whose 420 K effluent goes straight to C-501); not studied (O-03).

## D-014 Reactor hazards (2026-12-10)
`cheme process reactor-hazards`: R-401 (alkylation) dT_ad 17.5 K, MTSR 425.7 K below the MTT of
536 K (benzene boiling at 3.55 MPa(a), given as hazard.mtt): a mild exotherm diluted by the
benzene excess; no TD24 (no calorimetry read; benzene, paraffins and LAB are not known to
decompose near 430 K). R-101 (dehydrogenation) is endothermic overall; the screen's worst single
reaction is hydrocracking (dT_ad 173 K, MTSR 931 K if all paraffin cracked), a gas-phase
temperature-excursion path that hydrogen-rich reactors share; at 0.9 % cracking selectivity it is
small in normal operation, but a hazard study must consider it with loss of feed and hydrogen
flow (O-07). R-201 cannot be screened fully (no ideal-gas data of the diolefin); its heat release
is about 1 K. Other hazards to carry to HAZOP: benzene (carcinogen), hydrogen (flammable, at
up to 758 K), fired heater, vacuum columns at up to 556 K.

## D-015 LCA (2026-12-10)
Decision: cradle-to-gate, foreground only (`cheme assess lca --write`), per kg LAB, energy (LHV)
allocation among LAB (88.1 %), heavy alkylate (7.1 %), net gas (2.5 %), rejected aromatics
(1.6 %) and light ends (0.6 %), with mass for comparison (LAB 89.6 %); an agent proposal for an
LCA practitioner to confirm. Fired heat linked as heat from natural gas, steam as heat, electricity
and cooling water by their shared entries; the n-paraffins (no library producer) and benzene
(supplier not chosen, as cumene-1) stay gaps, so `process.yaml` has `lca.source: none` and no
footprint is claimed. Catalyst and adsorbent consumption is not in the inventory (no open source,
O-04).

## D-016 Cross-check (2026-12-10)
Per t LAB: n-paraffin 0.784 t (SRC-5 Detal 0.78; SRC-1 AlCl3 route 0.79-0.87), benzene 0.333 t
(SRC-5 0.33; SRC-1 0.33-0.35), heavy alkylate 80 kg (SRC-1 52-155 kg on its AlCl3 route),
electricity 208 kWh (SRC-5 281, D-012). SRC-5 Table 2 gives 95 wt% LAB in Detal alkylate, which
implies about 50 kg of heavies per t LAB, less than the model's 80 kg: the ASSUMED dialkylate
share (SRC-2's selectivity at 25:1, no isomerisation or oligomer losses) is on the high side.
Heat is not benchmarked: SRC-5 Table 3's fuel row ("million m3", 3.04) has a unit that cannot be
read per t, and no other open figure was found. Bound as KPIs in benchmarks/aromatics.yaml.

## ASSUMED values (list)
1. Capacity 100 kt/a and 8000 h/a (D-002).
2. Feeds pure, at 313/303 K (D-003).
3. C12 surrogates (D-004).
4. Group-increment formation enthalpies of the diolefin and the dialkylbenzene (D-005).
5. Dehydrogenation by-product split 2.5/2.5/0.9 % (D-007).
6. H2/HC 6 mol/mol (D-007).
7. Feed/effluent exchanger cold outlet 693 K (D-007).
8. Pacol loop pressures 250/200/160/320 kPa(a) (D-007).
9. V-101 gas recoveries 99.95 % H2, 95 % light ends (D-007).
10. Selective hydrogenation split 90/10 (D-008).
11. Stripper sharp split and boil-up 0.10 (D-008).
12. Aromatics removal 95 % (D-009).
13. Benzene/olefin 20, olefin conversion 0.995, dialkylate as the only by-product (D-010).
14. Column recoveries, reflux ratios, pressures, bottoms temperatures (D-011).
15. Machine efficiencies and liquid densities (D-012).
16. Utility levels, hot oil, no heat integration (D-013).
17. Energy allocation (D-015).

## Open items
- O-01 Reviewer: confirm the boundary (purchased n-paraffins) and the solid-acid variant (D-001).
- O-02 Product quality (linearity, 2-phenyl content, bromine index, tetralins) cannot be shown
  with surrogates; a multi-carbon-number model with isomer data would be needed (D-004).
- O-03 Heat integration of the alkylation feed and the benzene column, and the hot-oil heater's
  efficiency (D-013).
- O-04 Catalyst and adsorbent consumption per t LAB (Pt-Sn, Pd, fluorided silica-alumina, PEP
  adsorbent and desorbent): no open source found (D-015).
- O-05 Power of vacuum, reflux and transfer pumps and air coolers (D-012).
- O-06 Fugitive emissions need P&ID component counts (lca.yaml emission_exclusions).
- O-07 Hazard study of the dehydrogenation loop (hydrocracking excursion, hydrogen at 758 K,
  fired heater) and of benzene handling (D-014).
- O-08 A full-text read of SRC-3 and SRC-7 (only their abstracts were seen) to confirm the
  industrial conversion, selectivity and conditions used in D-007.
