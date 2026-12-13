# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes. Source
ids SRC-n are in the table at the end; limitations L-n follow it. Values marked ASSUMED are
engineering choices of this concept study, not owner, licensor or vendor data.

## D-001 Route and product: Group II base oils by hydrocracking, isodewaxing, hydrofinishing (2026-12-13)
Decision: the plant makes API Group II lubricating base oils (light, medium and heavy neutral)
from vacuum gas oil by once-through lube hydrocracking, catalytic dewaxing (isodewaxing),
hydrofinishing and vacuum fractionation; middle distillate, naphtha, LPG and off-gas are
co-products. Candidate issue: none named base oils (searched), #858 (lubricants) is linked.
Reason: the REF BREF describes base oil production as a refinery route with hydroprocessed
Group II (at least 90 wt-% saturates, at most 0.03 wt-% sulfur, viscosity index 80 to 120;
SRC-1 section 2.3), and the hydrocracking-1 entry already covers the fuels hydrocracker whose
modelling (surrogate lumps, component splits, balance script) is reused here. Open patents give
the conditions of the dewaxing and hydrofinishing stages (SRC-8, SRC-9).
Rejected: Group I (solvent extraction and solvent dewaxing: no open data for the solvent loops
was read, and the REF BREF's open facts support Group II better); Group III and PAO (no route
data); a recycle hydrocracker (hydrocracking-1 does that).
Assumptions: the route as one integrated plant; no lube-oil blending or additives.

## D-002 Capacity and operating time (2026-12-13)
Decision: 100 t/h (0.8 Mt/a) of fresh VGO, 8000 h/a, continuous.
Reason: half hydrocracking-1's scale, which is the order of a single lube hydrocracker;
ASSUMED, the REF BREF gives no lube unit capacity.
Rejected: 200 t/h (a fuels unit's scale).
Assumptions: capacity and hours ASSUMED.

## D-003 Feed and component lumps (2026-12-13)
Decision: the VGO is the Johan Sverdrup 375 to 565 degC cut of refinery-distillation-1 (SRC-2:
931 kg/m3, 1.00 wt-% S, 0.17 wt-% N, pour point 33 degC), on seven defined lumps: naphthene
(n-hexadecylcyclohexane), wax (n-triacontane), monoaromatic, polyaromatic, sulfide, thiophenic
sulfur and carbazole, with 12.63 wt-% H as in hydrocracking-1; the fuel products are the same
lumps by cut. New against hydrocracking-1: n-triacontane for the wax, and eicosane (light) and
squalane (medium and heavy) for the isoparaffins of the dewaxed oil. The hydrocarbon type split
(28 wt-% naphthene, 22 wt-% wax) is ASSUMED, the assay gives none.
Reason: core takes no pseudocomponents in a flowsheet (core#44); the lumps stand for families
and their formulas set hydrogen and stoichiometry.
Rejected: pseudocomponents (not supported); a waxier feed (the library's VGO is the one made by
refinery-distillation-1, so the chain stays consistent).
Assumptions: eicosane stands for a branched C20 (branching lowers the boiling point by 10 to 20 K,
not modelled).

## D-004 Operating pressures and product specification (2026-12-13)
Decision: hydrocracker at 17 MPa(a), cold HP separator at 16 MPa(a), the dewaxing section at the
same level (16.7 to 16.2 MPa(a) after exchanger drops); product targets are the API Group II
limits (saturates at least 90 wt-%, sulfur at most 0.03 wt-%), checked on the lumps.
Reason: inside the REF BREF's 100 to 200 barg for high-pressure hydrocracking (SRC-1 Table 2.9)
and the patents' 5.5 to 21 MPa for dewaxing (SRC-8), which lets the hydrogen cascade run without
a dewaxing recycle compressor (D-009).
Rejected: a separate low-pressure dewaxing loop.
Assumptions: the pressures ASSUMED within those ranges.

## D-005 Pretreat reactor R-101 (2026-12-13)
Decision: one conversion step with the hydrodesulfurisation of the sulfide and thiophenic lumps
(99.9 and 99.95 % per pass), hydrodenitrogenation (99.8 %) and 85 % saturation of the
monoaromatics, adiabatic, inlet 643 K, hydrogen quench; reactions in process/reactions.yaml with
heats of reaction from thermo 0.6.1 formation enthalpies.
Reason: once-through, the sulfur and nitrogen of the base oil and of the dewaxing catalyst feed
must be removed in the first reactor (SRC-6 asks 10 ppmw or less ahead of a zeolite layer).
Rejected: a separate lube hydrotreater (the pretreat bed of the hydrocracker serves).
Assumptions: all conversions ASSUMED (L-3).

## D-006 Cracking reactor R-102 (2026-12-13)
Decision: a zeolite cracking step once-through, with three cracking reactions of the wax lump
(0.32 together), three of the naphthene lump (0.25 together), dealkylation of monoaromatics and
90 % saturation and cracking of polyaromatics, inlet 639 K, adiabatic; the waxy hydrocrackate
is about half of the fresh feed.
Reason: the conversion level sets the viscosity index and the fuel by-products; the waxy half
keeps lube-range molecules.
Rejected: recycle of the unconverted oil (hydrocracking-1's mode, which would remove the waxy
bottoms the dewaxing needs).
Assumptions: conversions ASSUMED to give a waxy hydrocrackate of about 53 wt-% of the feed (L-3).

## D-007 Isodewaxing reactor R-103 (2026-12-13)
Decision: a conversion step in which 92 % of the wax lump isomerises to the branched lump
(squalane), 6 % cracks to the light isoparaffin lump and a kerosene paraffin, and 3 % of the
naphthene lump is dealkylated; adiabatic, inlet 593 K at 16.7 MPa(a).
Reason: catalytic dewaxing lowers the pour point by isomerising and cracking n-paraffins
(SRC-1 section 2.3); the inlet and pressure lie inside the patents' 240 to 420 degC and 5.5 to
20.7 MPa (SRC-8, SRC-9).
Rejected: solvent dewaxing (D-001).
Assumptions: conversions ASSUMED; the pour point and viscosity index are not predicted (L-5).

## D-008 Hydrofinishing reactor R-104 (2026-12-13)
Decision: a conversion step with 95 % saturation of the remaining monoaromatics and 90 % of the
polyaromatics, adiabatic, inlet 593 K, cooled in E-105 by the dewaxing feed.
Reason: hydrofinishing saturates aromatics and stabilises colour (SRC-1 section 2.3); the inlet
lies inside the patents' 125 to 425 degC (SRC-9) and the 260 to 360 degC of the cold hydrofinishing
stage (SRC-8).
Rejected: no hydrofinishing (the saturates limit is not met without it in the lumped model).
Assumptions: conversions ASSUMED.

## D-009 Hydrogen cascade and treat gas (2026-12-13)
Decision: all make-up hydrogen (hydrogen-1, 99.9 mol-%) is compressed by K-102 (three stages,
intercooled) to the dewaxing section first; the hydrogen-rich gas of its separator V-103 joins
the hydrocracker's recycle loop before K-101. The treat gas of the hydrocracker (feed and both
quenches) is a design specification of 1300 Nm3 H2 per m3 of fresh feed (0.12559 kg H2 per kg of
VGO at 931 kg/m3, 1396 Nm3/t), inside the REF BREF's 650 to 1700 Nm3/m3 (SRC-1 Table 2.9).
Reason: the dewaxing section consumes little hydrogen (1.8 kg/t net), so its large gas rate is
supplied by the make-up and returned, which saves a second recycle compressor.
Rejected: a dewaxing section with its own recycle gas loop; hydrogen from the reformer net gas
(an impure grade).
Assumptions: the treat gas rate ASSUMED; the make-up is solved by core's design specification
(25.8 kg/t, of which 20.6 kg/t is consumed in the hydrocracker, REF BREF Table 3.62: 23.4 to
36.0 kg/t).

## D-010 Separators, columns and grade cuts (2026-12-13)
Decision: the separators and columns are component splits (`recovery:`): the HP and LP
separators from Peng-Robinson flashes (no kij) printed by scripts/balance.py and rounded; the
amine absorbers as H2S splits (L-4); the fractionator, the atmospheric stripper and the vacuum
column as assumed splits by cut (370 degC+ bottoms to dewaxing; the vacuum column recoveries
lump by lump put the light neutral at about 31 %, the medium neutral at 44 % and the heavy
neutral at 25 % of the base oil, L-6). Wash water 50 kg/t, MP steam 10, 20, 5 and 15 kg/t to the
stripper, fractionator, atmospheric stripper and vacuum column.
Reason: the same approach as hydrocracking-1; the DWSIM route takes no pseudocomponents (D-015).
Rejected: shortcut or rigorous columns (not available for lumps).
Assumptions: recoveries and steam rates ASSUMED; sour water 105 kg/t (REF BREF 50 to 110 l/t).

## D-011 Energy balance and utilities (2026-12-13)
Decision: scripts/balance.py computes pump, compressor and mixing temperatures, the adiabatic
reactor outlets, the exchanger and heater duties, the fan power (1 % of the air-cooled duty,
ASSUMED), and the column duties, with Peng-Robinson enthalpies (thermo 0.6.1, no kij), and
checks the approaches of E-101, E-103, E-104, E-105 and E-108 (25 K hot end, 10 K cold end). The
energy balance closes within 13 kW of about 37 MW. Start of run, no heat losses, no steam
generation. Air cooling 25 degC, cooling water 25 to 42 degC (17 K rise, SRC-1 Table 3.66).
Reason: core's balance script contract (balance-output/1), checked by
scripts/check_balance_scripts.py.
Rejected: DWSIM energy balance (D-015).
Assumptions: terminal temperatures and approaches ASSUMED. Per t of fresh feed: fuel 1057 MJ
(REF BREF 400 to 1200 MJ/t), electricity 60 kWh (20 to 150 kWh/t).

## D-012 Heaters, fuel, catalysts and what is cut off (2026-12-13)
Decision: four fired heaters (F-101 charge, F-102 fractionator feed, F-103 dewaxing charge, F-104
vacuum column feed) burn natural gas taken as methane with 2.5 mol-% O2 in the flue gas
(design specifications); CH4 and N2O of the flue gas from IPCC defaults (SRC-3); catalysts: the
hydrocracking catalyst at 57.4 t per Mt of feed (SRC-1 Table 3.66 text) is 45.9 t/a, the
dewaxing and hydrofinishing catalysts 15.7 t/a (ASSUMED: two beds of about 38 t replaced every 6
and 4 years); cut-offs as in lca/lca.yaml (steam export, amine regeneration, sour water
stripping, pumps, heater margin, start-up, additives).
Reason: the library's refinery convention (hydrocracking-1).
Rejected: refinery fuel gas as a distinct fuel (no producer in the library).
Assumptions: as stated; heater NOx, SO2 and CO are not counted (no open figure).

## D-013 Functional unit, allocation and links (2026-12-13)
Decision: functional unit 1 kg of medium neutral base oil, cradle-to-gate; the seven products
share the burdens by energy (LHV, IPCC defaults, off-gas from its composition: light neutral 14.4
%, medium neutral 20.9 %, heavy neutral 11.7 %, middle distillate 38.7 %, naphtha 10.9 %, LPG 2.1
%, off-gas 1.3 %); the H2S leaves to the cut-off exclusion acid-gas-to-sulfur-recovery. VGO links
refinery-distillation-1, hydrogen to hydrogen-1; only the medium neutral carries an inventory
key (the slug has one process, with three grades).
Reason: the refinery rule (docs/system-model.md, hierarchy step 2). The lubricants LHV of 40.2
MJ/kg lies below the thermo values of the surrogates (43.8 to 43.9), a check in lca/lca.yaml.
Rejected: allocation by mass or by price (a base oil sells at a premium over fuels; the library's
rule does not use prices).
Assumptions: a value-based rule would give the base oils a larger share.

## D-014 Equipment, benchmarks and registrations (2026-12-13)
Decision: the equipment list holds the tags of the flowsheet's 29 items as far as the PFD needs
them; benchmark KPIs hydrogen, electricity and fuel per t of fresh feed are bound to the REF
BREF hydrocracking ranges (benchmarks/refining.yaml) and a base oil yield KPI is
`no_open_reference`; coverage rank 186 (provisional, renumbered on integration) and the chemical `lubricant-base-oil`
registered; a screening proxy `pt-alumina-catalyst` added to lci/mappings.yaml.
Reason: the registrations the tests check.
Assumptions: the REF BREF's hydrocracking ranges are a plausibility check for the whole plant.

## D-015 Simulation: DWSIM not run (2026-12-13)
Decision: `cheme process simulate` is not used. `cheme process simulate --check` was tried once:
it reports that the separators, columns and heaters have no unit mapping or specs in
process/simulation.yaml, and the DWSIM route takes no petroleum pseudocomponents (core#44);
no package is qualified for the heavy surrogate lumps (C20 to C30) with hydrogen, H2S and water.
Reason: the material balance comes from `cheme process propagate` and the energy balance from
scripts/balance.py, as in hydrocracking-1 and catalytic-reforming-1. The simulation file records
the adiabatic mode of the reactors only.
Rejected: forcing the lumps through DWSIM with an unqualified package.
Assumptions: Peng-Robinson without binary parameters is acceptable for the flashes at this stage.

## D-016 Not modelled and left for later stages (2026-12-13)
Decision: no P&ID, line list or instrument list yet; no sizing of vessels, beds or exchangers; no
end-of-run case; no pour point, viscosity or viscosity index; no steam system; no Group I or
Group III route; no economics (TEA) yet.
Reason: the concept stage claim is `maturity: concept`.

## Sources

| id | source |
|---|---|
| SRC-1 | Barthe et al. (2015) Best Available Techniques Reference Document for the Refining of Mineral Oil and Gas, EUR 27140 EN, doi:10.2791/010758 (sections 2.3, 2.13, 2.15, 3.13, Tables 2.9, 3.62, 3.66, 4.23.5.1, 4.24) |
| SRC-2 | TotalEnergies crude oil data sheet Johan Sverdrup (assay 2021): the 375 to 565 degC cut |
| SRC-3 | IPCC (2006) Guidelines Vol. 2, chapter 1 Table 1.2 (net calorific values) and chapter 2 Table 2.2 (emission defaults) |
| SRC-4 | UOP, EP 1326948 A1, Hydrocracking process (cut points, as hydrocracking-1) |
| SRC-5 | thermo 0.6.1 and chemicals 1.5.2 (MIT): component constants, formation enthalpies, Peng-Robinson; single values, library ADR 0037 |
| SRC-6 | Chevron, US 4,313,817 A: 10 ppmw or less organic nitrogen ahead of a zeolite layer |
| SRC-7 | the library's own refinery-distillation-1 and hydrogen-1 entries (feed and make-up) |
| SRC-8 | US 6,099,719 A: dewaxing 240 to 420 degC, 5.5 to 20.7 MPa; cold hydrofinishing 260 to 360 degC |
| SRC-9 | ExxonMobil, US 9,487,723 B2: dewaxing 200 to 450 degC, hydrofinishing 125 to 425 degC |

Patents are used for facts (ranges), never copied.

## Limitations

- L-1 Surrogate lumps stand for families; no boiling curve, viscosity, VI or pour point.
- L-2 Each reactor is one conversion step with one lumped quench; no per-bed temperatures.
- L-3 Conversions are ASSUMED, not fitted to a published slate and not predicted by kinetics.
- L-4 The amine absorbers are H2S splits; the amine circuit is outside the boundary.
- L-5 The naphthenic VGO gives base oils that are mostly the naphthene lump; the viscosity index
  is not predicted and a real Group II lube feed is waxier.
- L-6 The grade cuts are an assumed lump-by-lump split of the vacuum column, not a separation
  calculation.
