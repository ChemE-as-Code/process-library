# Design decisions

Linear alpha-olefins (1-hexene, 1-octene, 1-decene and the other cuts) by the full-range
oligomerisation of ethylene on a nickel catalyst, issues #1131 and #1351 of the library. Concept
stage: route and boundary, design basis, balanced BFD/PFD, a DWSIM model of the whole plant with a
Schulz-Flory reaction, a balance script, preliminary cradle-to-gate LCI. One entry per decision:
what was decided, why, what was rejected, what it assumes. The numbers live in the YAML files
(`process/*.yaml`, `lca/lca.yaml`) and `scripts/`; this file keeps the reasons. Run of 2026-12-13
with cheme-as-code 1.17 (the library's pin).

**Clean-room build.** Everything comes from open sources (patents read on Google Patents, one open
review, the `chemicals` and `thermo` packages). Facts are restated in our own words; no table,
figure or text is copied. Encyclopedia chapters and licensed databases were not used.

## Source register

| id | source | used for |
|---|---|---|
| SRC-1 | Shell Oil, US 4,020,121 A (1977) "Oligomerization reaction system", https://patents.google.com/patent/US4020121A/en | nickel chelate catalyst with a phosphino-carboxylic acid ligand in 1,4-butanediol, biphasic reaction with a product phase, flash of dissolved ethylene, recycle (D-001, D-006, D-009) |
| SRC-2 | Keim, W. (2013) Angew. Chem. Int. Ed. 52, 12492, doi 10.1002/anie.201305308 | history and chemistry of SHOP: Schulz-Flory distribution, nickel with P-O chelate ligands, polar solvent, first plant of about 300 kt/a (D-001, D-002, D-004) |
| SRC-3 | Forestiere, Olivier-Bourbigou, Saussine (2009) Oil Gas Sci. Technol. 64, 649, doi 10.2516/ogst/2009027 | homogeneous oligomerisation catalysts and chain-growth statistics, alternatives to SHOP (D-001, D-004) |
| SRC-4 | Wikipedia, Shell higher olefin process | operating window 80 to 120 C and 70 to 140 bar (D-004, D-010); a pointer, not a primary source |
| SRC-5 | `chemicals` 1.5.2 and `thermo` (Bell et al.) through `cheme chemistry thermo` | ideal-gas formation data, critical constants, molar masses (D-004, D-011) |
| SRC-6 | Ullmann's and Kirk-Othmer chapters on olefins | **not read** (licensed); pointers only |

Library entries reused: ethylene-1 (the feed), btx-1 (allocation text and the structure of its
lca/), acrolein-1 (conventions of the balance script, DWSIM specs and `pac/` migration),
1-4-butanediol-1 (the solvent make-up).

## D-001 Route and boundary (2026-12-13)
Decision: full-range ethylene oligomerisation of the SHOP type (SRC-1, SRC-2): nickel with a P-O
chelate ligand, dissolved in 1,4-butanediol, ethylene at 8.2 MPa(a) and 363 K, a Schulz-Flory
product distribution. The flowsheet is: ethylene compression, reaction (one lumped stage), product
cooling, ethylene recovery by two flashes with compression of the gas back to the reactor, and a
six-column direct-sequence fractionation. Boundary: ethylene, power, steam and cooling water in;
seven olefin cuts out. The catalyst and solvent loop and its phase separation sit inside the
reactor block (D-009). Ethylene storage and product tanks are outside.
Rejected: the Ziegler chain-growth route with aluminium alkyls (stoichiometric, higher-pressure,
catalyst destroyed in a hydrolysis step: more material to model and no open design data read); the
on-purpose Cr trimerisation and tetramerisation (1-hexene and 1-octene at high selectivity, but
the library asks for the full range with 1-decene and the coproducts, and the on-purpose route
is a candidate for a separate entry); the SHOP isomerisation and metathesis loop for the C12 and
heavier cuts (the loop turns them into propylene-based internal olefins, not linear alpha-olefins,
and is outside the issue's scope).
Assumptions: none of the numbers of the route are given by a licensor; see D-004.

## D-002 Capacity (2026-12-13)
Decision: 200 kt/a of olefins in 8000 h/a (25 000 kg/h), ASSUMED. One train below the 300 kt/a
first SHOP plant (SRC-2); not a client figure.
Reason: sets the equipment size; the LCA is per kg and independent of it.

## D-003 Ethylene feed (2026-12-13)
Decision: polymer-grade ethylene at 2500 kPa(a) and 298 K by pipeline from ethylene-1, ASSUMED pure
(no ethane, methane, water or oxygenates). The LCA links the feed to ethylene-1's dataset.
Rejected: a guard bed for catalyst poisons (not modelled at this stage).

## D-004 Reaction model and distribution (2026-12-13)
Decision: chain growth by Schulz-Flory statistics with a constant growth ratio K = 0.75, mole
ratio of the olefin with n+2 carbon atoms to that with n (ASSUMED within the 0.7 to 0.8 typical of
SHOP-type catalysts, SRC-2, SRC-3). The mass share of the olefin with j ethylene units is
proportional to j * K^(j-2) (all values in `scripts/lao_balance.py`). One lumped reaction per even
carbon number (`process/reactions.yaml`) with conversions of the inlet ethylene that sum to 0.75
per pass, ASSUMED; the olefins C4 and heavier do not react again (no co-oligomerisation, no
isomerisation). The C20+ tail is lumped into 1-eicosene. Reaction at 363.15 K and 8200 kPa(a)
(inside the 80 to 120 C and 70 to 140 bar window of SRC-4), pressure drop 200 kPa, heat removed by
cooling water.
Consequence: the idealised distribution puts about 31 % of the mass in C12 to C18, below the 40 to
50 % Keim reports for commercial plants (SRC-2). It is a model, not agreement with a plant: a
different K moves the cuts, which is why K is ASSUMED. The C4 and C6 recycle through the reactor
as inert.

## D-005 Idealisations of conversion and purity (2026-12-13)
Decision: every ethylene molecule leaves as an olefin (no vent, no purge, no by-products, no
ethane, no polyethylene wax); every olefin is the pure 1-alkene (no internal or branched isomers,
a few per cent in practice). Product purities in the model are thus higher than a real plant's
and a comonomer grade is not checked.

## D-006 Ethylene recovery (2026-12-13)
Decision: the reactor product at 340 K is let down to 1100 kPa(a) (V-101), the gas goes to the
recycle compressor, the liquid is let down to 350 kPa(a), heated to 330 K (E-103, LP steam) and
flashed again (V-102); that gas is compressed to 1100 kPa(a) (K-103) and joined with the first
flash gas, and K-102 compresses the mixture to 8500 kPa(a). Ethylene S3 is the torn stream of the
simulation. The liquid to fractionation retains 2.8 mol% ethylene.
Rejected: a single flash at low pressure (more compression work and loss of ethylene to the
columns).

## D-007 Fractionation (2026-12-13)
Decision: six shortcut columns (Fenske-Underwood-Gilliland, total condenser) in direct sequence,
light key to the top: C4/C6, C6/C8, C8/C10, C10/C12, C14/C16 and C18/C20; the C12-C14 cut and
the C16-C18 cut are taken as the tops of C-205 and C-206 and the C20+ as the bottoms of C-206.
Key recoveries are specified (0.3 mol% of the heavy key in the distillate and 0.02 to 0.05 mol% of
the light key in the bottoms for C-201 to C-204; 2 mol% and 1 mol% for the cuts of C-205 and C-206).
The reflux ratios are 0.30, 2.02, 1.6, 1.9, 0.81 and 2.08 (C-201 to C-206), about 1.3 times the
minimum (ASSUMED). Pressures fall from 700 kPa
at C-201 to 3 kPa at C-206 so that the bottoms stay below 523 K (the HP steam reboilers).
Result: 1-hexene 99.6, 1-octene 99.5 and 1-decene 99.5 mol%.
Rejected: indirect sequence and heat-pumped columns; no heat integration at the concept stage
(the C-201 bottoms leave at 501 K).

## D-008 Ethylene in the C4 cut (2026-12-13)
Decision: left as it is, the C4 cut carries 10.5 mol% (about 4 wt%) dissolved ethylene. A shortcut
column has no partial condenser or vent and the model gives no other way to split a
non-condensable. It is declared as an LCA emission exclusion (not an emission, not zero).
Open item: a partial condenser or a deethenizer, recycling the ethylene to the reactor.

## D-009 Catalyst, solvent and the loop inside the reactor (2026-12-13)
Decision: the nickel catalyst, ligand, borohydride activator and the butanediol solvent circulate
inside the reactor block and are not flowsheet components. Their make-up is a consumable of the
LCA, ASSUMED: 0.5 kg of solvent and 0.02 kg of nickel per tonne of olefin. The ligand and the
activator are not counted separately (below the cut-off, ASSUMED). The plant has no effluent,
purge or vent (D-005): the emission list is empty, with declared exclusions for fugitive
emissions, the C4-cut ethylene (D-008), the solvent purge and storage.

## D-010 Utilities and machines (2026-12-13)
Decision, all ASSUMED: cooling water 298 to 308 K; HP steam 6000 kPa(a) (548.7 K) for the
reboilers; LP steam 500 kPa(a) for E-103; electric drives; compressor isentropic efficiency 0.75,
pump efficiency 0.65, drive efficiency 0.95; 100 to 200 kPa pressure drop per unit. The compression
is a single stage per machine, so K-101 and K-102 are large (965 and 839 kW): an intercooled train
would save power (open item).

## D-011 Simulation method (2026-12-13)
Decision: DWSIM 9.0.5 (Docker image cheme-dwsim:9.0.5), Peng-Robinson. It is not qualified for the
dense gas-liquid state at 8.5 MPa, so the numbers are screening estimates. The mixer M-104 after the
reactor (the vapour and liquid outlet ports of R-101) shows an energy imbalance of 1.95 MW of a
dense-phase artefact of the equation of state; it is accepted and documented, not used for the
design. The stream values come from `cheme process simulate --fill`; the equipment duties from
that run.

## D-012 Independent balance (2026-12-13)
Decision: `scripts/lao_balance.py` derives the Schulz-Flory shares, the conversions of
`process/reactions.yaml`, the fresh ethylene flow and the ideal-gas reaction heat (19.0 MW), and
prints the cut flows the DWSIM run reproduces (balance-output contract, ADR 0027); the flowsheet's
S1 cites it. The reaction heat in DWSIM is 20.6 MW (real-gas basis), 8 % higher.

## D-013 LCA scope (2026-12-13)
Decision: cradle-to-gate, per kg of the 1-hexene cut (S19). The ethylene links to ethylene-1's
dataset, steam to the shared heat entry, electricity and cooling water to the shared mapping, the
solvent to 1-4-butanediol-1 and nickel to the shared nickel entry. The result is a partial
carbon footprint until the Atlas build supplies the background (see `lca/results.md`).

## D-014 Allocation (2026-12-13)
Decision: mass, over the seven cuts (C4, C6, C8, C10, C12-C14, C16-C18, C20+), one reaction and one
fractionation train: no subdivision, and exergy or energy do not separate liquid hydrocarbons
of similar exergy and heating value. The WBCSD price rule needs prices; none were sourced
(`deviation` in `lca/lca.yaml`). 1-Hexene takes 11.2 % of the burden.

## Open items
- Partial condenser or deethenizer on C-201 (D-008).
- Intercooled compression and heat integration of the column bottoms (D-007, D-010).
- Co-oligomerisation of recycled C4 and C6 and isomerisation, which move the distribution (D-004).
- A distribution fit to a published plant, not an assumed K (D-004).
- A qualified property method for the reactor and flash section (D-011).
- Sourced prices to test the allocation (D-014); sourced catalyst and solvent make-up (D-009).
- Hazard decision (hazards, safety) and P&IDs: not started.
