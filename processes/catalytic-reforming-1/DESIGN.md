# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.

Catalytic reforming of hydrotreated heavy naphtha with continuous catalyst regeneration (CCR),
concept stage, issue ChemE-as-Code/process-library#637. This folder was a Tier 1 manifest-only
entry (a hand-written LCI from REF BREF ranges and a hydrogen balance over pseudo-formulas); D-011
says what changed. Numbers in this file are quoted from the solved flowsheet
(`process/flowsheet.yaml`, `cheme process streams`) and from `scripts/balance.py`; where they
differ, those files win.

## Source register

| id | source | used for |
|---|---|---|
| SRC-1 | Atarianshandiz, M., McAuley, K.B., Shahsavand, A. (2023) Modeling and Parameter Tuning for Continuous Catalytic Reforming of Naphtha in an Industrial Reactor System. Processes 11(10):2838, doi:10.3390/pr11102838, CC BY 4.0, with its supplementary material | Table 2: 515 degC at every reactor inlet, H2/hydrocarbon 1.63 mol/mol, inlet pressures 5.4, 4.9, 4.5 bar of a three-reactor industrial CCR; supplementary Table S6: mole fractions of the industrial reactor-1 inlet (H2 0.570733 and 31 hydrocarbon lumps); Table S3: the reaction network (Iranshahi et al.), its hydrocracking stoichiometry |
| SRC-2 | Hameed, S.A. (2017) Improving of design parameters of an industrial continuous catalytic reforming reactors. Iraqi J. Chem. Petrol. Eng. 18(2):109-123, Table 1 | four reactors: catalyst distribution 12/18/25/45 wt%, outlet temperatures 434/452/470/488 degC, outlet pressures 581/535/490/446 kPa; Pt 0.3 and Sn 0.3 wt%; bulk density 680 kg/m3; H2/HC 2.193; feed 233 637.01 kg/h |
| SRC-3 | ExxonMobil Research and Engineering (2014) US 8,668,824 B2, Example, Tables A and B, run 1 (standard CCR conditions, simulated from pilot plant data) | RON 100 at 933 degF/501 degC EIT, 189 psig/1300 kPa, H2/HC 4.5, LHSV 1: C5+ yield 87.4 wt%, H2 1160 SCF/B, C1 + C2 3.18 wt%, BTX 31.1 wt%, overall heat duty 321 MMBTU/H at 67 KBD, total aromatic yield 65.4 wt% |
| SRC-4 | Saudi Arabian Oil Company (2023) US 11,834,615 B2, Tables 1 and 2 | heavy naphtha (MW 104.79, SG 0.7902) at 8 bar, H2/HC 7, LHSV 1: Example 1 (460 degC) C1+C2 1.41, C3+C4 5.55, C5+ 89.09, hydrogen 3.31 wt%; Example 2 (520 degC, RON 106.49) C1+C2 2.3, C3+C4 5.4, C5+ 87.2, hydrogen 5.1 wt% |
| SRC-5 | Barthe, P. et al. (2015) REF BREF, EUR 27140 EN, doi:10.2791/010758, sections 2.6 and 3.6, Table 3.42 | CCR description; per t of feed for all reformer types: 25 to 50 kWh electricity, 1400 to 2900 MJ fuel, 1 to 3 m3 cooling water, 50 to 90 kg steam produced, catalyst 1.35 t per Mt/yr; coke burnt 0.05 to 0.5 kg/t; scrubber waste water 1 to 3 L/t (the figures as the Tier 1 dataset read them, merged in #374) |
| SRC-6 | ppPLUS (2025) UOP CCR Platforming #T280 (manufacturer figures compiled by a third party) | benchmarks only: H2 300 to 600 Nm3/t, C5+ 82 to 86 wt% at RON 100 to 106 |
| SRC-7 | chemicals 1.5.2 and thermo 0.6.1 (Bell et al., MIT) | formation enthalpies, entropies, Poling ideal-gas heat capacities; Peng-Robinson with ChemSep kij (others zero) in scripts/balance.py |

Each figure above was read in the open source itself for this entry (SRC-1 to SRC-4 on 2026-12-03,
from the article, the supplementary PDF and the patents' full text); SRC-5's figures are those the
merged Tier 1 dataset recorded with their page numbers.

## D-001 Route and boundary (2026-12-03)

Decision: CCR reforming (moving-bed reactors with continuous catalyst regeneration) of
hydrotreated heavy naphtha, the route the coverage entry names and the stub covered. The boundary
starts at the hydrotreated naphtha (the naphtha hydrotreater upstream is a separate unit) and ends
at stabilised reformate, net gas to the hydrogen header, LPG and off-gas to the fuel gas header.
Four reactors stacked on one another (the UOP arrangement; SRC-2 has four), one regenerator with
burn, oxychlorination and drying zones lumped.
Reason: the REF BREF (SRC-5, section 2.6) says new units above about 2400 m3/d are typically CCR,
and the open data that give a feed by lump and an industrial reactor train (SRC-1, SRC-2) are of
CCR units.
Rejected: semi-regenerative reforming (fixed beds regenerated off-line every 3 to 24 months; a
second entry if ever needed); cyclic reforming with a swing reactor; side-by-side reactors (same
model, other layout).
Assumptions: the naphtha arrives clean (sulfur, nitrogen, water and metals below the catalyst's
limits), so no poison and no chloride guard on the feed is modelled.

## D-002 Capacity and basis (2026-12-03)

Decision: 200 t/h of naphtha (1.6 Mt/a in 8000 h, about 40 kbbl/d at 750 kg/m3), ASSUMED, a
normalisation basis between SRC-2's 234 t/h and the many 30 to 50 kbbl/d units. The functional unit
is 1 kg of C5+ reformate (176.2 t/h).

## D-003 Feed: a lumped naphtha from an open industrial data set (2026-12-03)

Decision: the naphtha is the C6+ part of SRC-1's reactor-1 inlet (supplementary Table S6), its
normal and iso paraffins summed per carbon number (P6 to P9+), its alkylcyclohexanes and
alkylcyclopentanes summed (N6 to N9+), the aromatics as given (benzene, toluene, the four C8
aromatics summed, A9+), renormalised to 1 without the H2 and C1 to C5 of the recycle gas: 53.4 mol%
paraffins, 29.5 mol% naphthenes, 18.7 mol% aromatics (53.2, 29.1, 17.7 wt%), MW 111.1, 750 kg/m3 at
15 degC (thermo's liquid density). Each lump is carried as one real compound: n-hexane to n-nonane,
cyclohexane, methylcyclohexane, trans-1,4-dimethylcyclohexane, n-propylcyclohexane, benzene,
toluene, p-xylene, n-propylbenzene (process/materials.yaml).
Reason: the brief asks for a defined composition by class and carbon number from an open source;
SRC-1 is the one open (CC BY) industrial CCR data set found with it. Real compounds keep the
element, enthalpy and phase balances inside what core and thermo can calculate (L-1).
Rejected: the Tier 1 pseudo-formulas (C9H20 naphtha, C9H15 reformate), whose yields moved by 9 %
per half point of reformate hydrogen; core's assay characterisation (core#44: it makes
pseudo-components from a TBP curve, but the flowsheet's phase and simulation routes refuse them, and
the open sources give no TBP curve with the lumps); a feed by class only (SRC-4's Table 1, the US
DOE and the textbooks' ranges), which cannot carry carbon-number-specific reactions.
Assumptions: the lumping of iso into normal paraffins and of cyclopentanes into cyclohexanes is
ASSUMED (iso paraffins are about 6 kJ/mol more stable, a methylcyclopentane about 16 kJ/mol less
stable than its cyclohexane: the reaction heats move by a few percent); the C4 and C5 of SRC-1's
inlet are counted as recycle gas, not as feed.

## D-004 Reaction model: lumped conversions tied to open yields (2026-12-03)

Decision: per carbon number, naphthene dehydrogenation (DHn), paraffin dehydrocyclisation to the
aromatic (DCn) and paraffin hydrocracking to C1 to C5 in equal moles (HCn, SRC-1 Table S3's
stoichiometry), plus coke (CK); conversion steps, not kinetics (process/reactions.yaml). Overall
conversions of the fresh lumps: naphthenes 0.90/0.97/0.98/0.98 (C6 to C9+), dehydrocyclisation
0.18/0.36/0.47/0.51, hydrocracking 0.35/0.26/0.22/0.18. The naphthene values are ASSUMED
(near-complete, C6 lower); the paraffin values are an ASSUMED shape (heavier paraffins cyclise more
and crack less) scaled by two factors so that the reformate holds 75 wt% aromatics (SRC-3 run 1 at
RON 100: 65.4 wt% total aromatic yield over 87.4 wt% C5+ yield, 74.8 wt%, our arithmetic) and 5.5
wt% of the feed is cracked to C3 + C4 (SRC-4: 5.55 and 5.4 wt%). The solved flowsheet lands at 75.8
wt% aromatics and 5.6 wt% C3 + C4, both just above their targets (the recycle gas carries some
lights round).
Result, per t of naphtha: C5+ reformate 881 kg (SRC-3 87.4 wt% at 1300 kPa, SRC-4 89.09 and 87.2 wt%
at 8 bar, SRC-6 82 to 86 wt%: the yield lies between SRC-4's two examples and above SRC-3 and
SRC-6), H2 28.8 kg (320 Nm3/t; SRC-6 300 to 600 Nm3/t, SRC-3's 1160 SCF/B about 260 Nm3/t at an
ASSUMED 0.75 t/m3, the REF BREF "around 350"), C1 + C2 25 kg (2.5 wt%; SRC-3 3.18, SRC-4 1.41 and
2.3 wt%), C3 + C4 56 kg.
Reason: the two scaled figures are those whose definition is clear in an open source (aromatics at
a stated RON; the light-ends split at a CCR pressure); the C5+, hydrogen and C1 + C2 then stay
independent checks.
Rejected: SRC-1's kinetics (32 lumps, isomerisation, transalkylation, deactivation) at the concept
stage; core's `pfr` bed would need every rate law and a catalyst description; tuning to SRC-2's
reactor outputs (its feed composition is not given, so its aromatics and paraffins per reactor
cannot be reproduced).
Assumptions: no paraffin or naphthene isomerisation, no dealkylation or transalkylation; the RON is
read from the aromatics, not computed (no open blending model used); the aromatics content of
SRC-3's run is per feed (the patent states no basis), our reading.

## D-005 Reactor train and coke (2026-12-03)

Decision: four adiabatic radial-flow moving beds, each fed at 515 degC (SRC-1 Table 2) by its fired
heater, outlet pressures 581/535/490/446 kPa(a) (SRC-2), inlet pressures ASSUMED with bed and heater
drops; catalyst 12/18/25/45 wt% over the reactors (SRC-2). The cumulative share of each overall
conversion reached after R-101 to R-104 is 0.55/0.90/0.99/1 for dehydrogenation, 0.10/0.30/0.70/1
for dehydrocyclisation and 0.05/0.255/0.644/1 for hydrocracking (ASSUMED; naphthenes react first).
With them the adiabatic outlets (scripts/balance.py) are 698, 718, 732 and 756 K (425, 444, 459, 483
degC), 9, 8, 11 and 5 K below SRC-2's 434/452/470/488 degC, whose inlet temperatures are not given;
the temperature drops are 90, 71, 56 and 32 K. The hydrogen at R-101's inlet is SRC-1's 0.5707 mol
fraction (a design specification on the net gas split, D-006), 1.70 mol H2 per mol of naphtha
(SRC-1 Table 2 states 1.63 for its own feed rate).
Coke: 0.275 kg per t of naphtha, the midpoint of SRC-5's 0.05 to 0.5 kg/t burnt off, laid down in
R-104 from the C9+ aromatics and taken as carbon (CK, ASSUMED); it leaves with the catalyst (L101).
Assumptions: the catalyst inventory (about 110 t at an LHSV of about 1.6 1/h) is not sized from
kinetics; the reactors lose no heat; the lift and purge gas of the catalyst transfer is not
modelled.

## D-006 Separation: product separator, recycle, recontacting, stabiliser (2026-12-03)

Decision: the effluent gives its heat to the combined feed in a welded-plate exchanger (hot-end
approach 33 K, ASSUMED) and is cooled to 313 K at 380 kPa(a) (D-101). Its gas (85.9 mol% H2) is split
between the recycle compressor (to 800 kPa(a)) and the net gas compressor; the split is solved by
core for SRC-1's reactor-1 hydrogen fraction (0.486 of the gas to the net gas). The net gas is
compressed in two intercooled stages to 2450 kPa(a) and recontacted with the pumped separator liquid
at 2400 kPa(a), 313 K (D-102): the liquid takes up most of its C3+, the net gas leaves at 90.7 mol% H2
(15.7 t/h). The recontacted liquid is preheated against the reformate to 433 K and stabilised at
1450 to 1500 kPa(a): off-gas (H2, C1, C2) and LPG (C3, C4) from a partial condenser at reflux 1.5,
reformate at its bubble point (526 K).
D-101 and D-102 split by the vapour share of each lump in a Peng-Robinson flash at their conditions
(thermo 0.6.1, ChemSep kij, others zero), computed by scripts/balance.py on the solved streams and
written into the flowsheet's `recovery:` (the script prints the largest difference, 0.0000 at
convergence). The stabiliser and the scrubber split by ASSUMED shares (98 % of the C2 to the
off-gas, 95 % of the C3 and 98 % of the C4 to the LPG, 2 % of the C5 to the LPG).
Rejected: a PSA on the net gas (a refinery-wide choice, outside the unit); chilling of the net gas;
the stabiliser as a rigorous column (L-4).
Assumptions: pressures, temperatures and approaches as stated, ASSUMED; no ammonium chloride
salting or chloride treaters modelled.

## D-007 Regeneration, chlorination and vent (2026-12-03)

Decision: R-201 burns the coke completely to CO2 (CB) with air (1285 kg/h, solved so that half the
air's oxygen leaves, ASSUMED) and burns the chloriding agent, tetrachloroethylene, to CO2 and HCl
(CL) with the air's moisture (1 mol%, ASSUMED); the regeneration gas is cooled to 313 K (Q11, core's
conversion duty) and water-washed in C-201 (400 kg/h, SRC-5's 2 L/t midpoint), which takes 99 % of
the HCl (ASSUMED) to the refinery's waste water treatment. The vent (N2, 10 mol% O2, 10 mol% CO2,
water vapour, traces of HCl) goes to atmosphere.
Reason: the brief asks for the coke burn and the chlorination to be represented; the REF BREF names
a water or caustic scrubber on the regeneration vent (SRC-5).
Assumptions: the chloriding agent's dose, 1.5 g of chlorine per t of naphtha, is an ASSUMED order of
magnitude (no open figure found); at steady state the chlorine the catalyst takes up it loses again,
so it all leaves as HCl from the regenerator (in real units part leaves with the reactor effluent and
is caught in chloride treaters on the net gas and LPG, not modelled). The regenerator's real
recirculating gas loop (low oxygen in the burn zone), its electric heaters and the nitrogen of the
lock hoppers are lumped or left out; dioxins (PCDD/F), Cl2, CO and SO2 in the vent are not estimated
(lca/lca.yaml emission_exclusions).

## D-008 Heat and power (2026-12-03)

Decision: scripts/balance.py gives every duty core does not write. Reactor outlet temperatures and
the heater duties are on the ideal-gas basis of process/materials.yaml (the basis of the heats of
reaction); everything with a liquid in it is Peng-Robinson (thermo 0.6.1). Compressors: isentropic
efficiency 0.75, drives 0.95; pumps 0.65; electric drives (ASSUMED). Every cooler is on cooling water
(ASSUMED; air coolers in practice). The stabiliser reboiler is fired.
Result per t of naphtha: fired heat absorbed 1348 MJ (charge heater 258, interheaters 354, 280,
223, stabiliser reboiler 234 MJ), electricity 52.6 kWh (recycle compressor 14.7, net gas compressor
35.1, pumps 1.3, regeneration blowers 1.5, ASSUMED), cooling 161 kWh; the feed/effluent exchanger
moves 1573 MJ.
Benchmarks: the REF BREF's 1400 to 2900 MJ/t of fuel fired for all reformer types is fuel, the
dataset's 1348 MJ/t heat absorbed: at a fired efficiency of 0.85 to 0.90 it would be about 1500 to
1590 MJ/t, inside the range. The heaters' convection sections raise steam in real units (SRC-5: 50
to 90 kg/t produced), not counted. SRC-3's overall heat duty, about 1020 MJ/t at an ASSUMED 0.75 t/m3,
compares with the dataset's 1114 MJ/t in the charge heater and interheaters. The electricity is
just above SRC-5's 25 to 50 kWh/t (electric drives, recontacting at 2.45 MPa(a)). The cooling water
is far above SRC-5's 1 to 3 m3/t at 10 K (12 to 35 kWh/t), because no air cooler is counted. Each
gap is in the LCI's `system_boundary.excluded` (lca/lca.yaml) and in the benchmark reasons.

## D-009 Hazards and operability (2026-12-03)

- Hydrogen-rich gas at up to 515 degC and 0.6 MPa(a) in the reactor section and 2.45 MPa(a) after
  the net gas compressor: fire and explosion on loss of containment; high-temperature hydrogen
  attack governs the steels of the hot section (to be checked in basic engineering). Hydrogen
  relief goes to the flare, never to atmosphere.
- The catalyst moves between a hydrogen atmosphere (reactors) and an oxygen-containing one
  (regenerator): the lock hoppers and nitrogen purges that keep hydrogen and hydrocarbons out of the
  regenerator and oxygen out of the reactors are the unit's key safeguard (not modelled, D-007).
- Coke burn: too much oxygen or coke overheats and sinters the catalyst; the burn zone runs at low
  oxygen in a recirculating gas loop (lumped here). The model's vent holds no hydrocarbons; it is not
  flammable.
- Chlorides: HCl and chlorine in the wet regeneration gas are corrosive and toxic; the scrubbed vent
  still carries traces (and possibly dioxins, SRC-5), so it is released at height after the scrubber,
  not at grade. Chloride carried to the reactor effluent forms ammonium chloride deposits with any
  nitrogen slip (fouling and corrosion in coolers and the stabiliser overhead).
- Fired heaters: tube rupture or flow loss to a heater pass, flame impingement; each heater outlet on
  its own temperature control, low-flow trips (basic engineering).
- Substances: the reformate holds 0.9 wt% benzene (a carcinogen, IARC group 1) and 76 wt%
  aromatics; tetrachloroethylene is toxic (IARC group 2A) and handled closed; LPG and off-gas are
  extremely flammable.
- Green oil: the chloride on the catalyst and the HCl carried into the reactor effluent, net gas and
  LPG make chlorinated oligomers ("green oil") that foul and plug the chloride treaters, coolers and
  the stabiliser overhead and make spent adsorbents and drains a chlorinated organic waste; handled
  closed and sent for treatment as hazardous waste (not modelled, D-007).
No HAZOP at this stage.

## D-010 Preliminary gate-to-gate LCI (2026-12-03)

Decision: `cheme assess lca --write` from the flowsheet; functional unit 1 kg of reformate; energy
(LHV) allocation between reformate, net gas, LPG and off-gas (hierarchy step 2, the curated rule
`allocation.catalytic-reforming-1` of lci/mappings.yaml; ADR 0042: the exported fuel gas and
hydrogen are co-products, never credits in the cut-off model). LHVs from the formation enthalpies of
the flowsheet compositions, gas basis: reformate 42.13, net gas 73.64, LPG 45.91, off-gas 53.06 MJ/kg;
shares 82.9, 12.9, 3.6 and 0.6 %. The net gas is the registry grade `hydrogen/reformer-net-gas`,
counted by the mass of the gas.
Links (lca/mappings.yaml): fired heat to the shared natural-gas heat entry (its combustion in the
background); scrubber water as process water; electricity, cooling water and waste water through
the shared vocabulary. Gaps: the naphtha (no producer of hydrotreated heavy naphtha:
refinery-distillation-1's naphtha is untreated full range, another grade), tetrachloroethylene, the
catalyst make-up (2.16 t/a, SRC-5's 1.35 t per Mt/yr read as the yearly make-up), and the zero vent
components of the template.
Consumers: btx-1 links the reformate (`feed:RFF` to `product:reformate` of lca/dataset.yaml, since
the batch integration of 2026-12-03; D-011). No library plant links this entry's hydrogen, LPG or
fuel gas.

## D-011 What changed from the Tier 1 entry (2026-12-03)

Per t of reformate, Tier 1 (hand-written) to Tier 2 (flowsheet): naphtha 1154 to 1135 kg; hydrogen
36.3 kg counted as pure H2 to 88.9 kg of net gas (32.7 kg H2); LPG 80.9 (the closing term) to 39.9
kg; fuel gas 36.7 (C1 + C2 of SRC-3) to 5.7 kg of off-gas (most C1 and C2 now leave in the net gas);
CO2 1.16 to 1.14 kg; electricity 43.3 to 59.6 kWh; fuel 689 kWh fired to 425 kWh absorbed; cooling
26.8 to 183 kWh. The Tier 1 dataset (`lca/datasets/catalytic-reforming-ccr.yaml`) is superseded but
kept unchanged in this change: btx-1 links it by path, and btx-1 is upgraded in parallel (its folder
is not edited here). It is to be removed once btx-1 links `lca/dataset.yaml` (`product:reformate`);
until then the Atlas lists both, and the benchmarks are bound to the Tier 2 dataset only.
Done at the batch integration of 2026-12-03: btx-1 was relinked to `lca/dataset.yaml` and the Tier 1
dataset was removed, with its two mapping overrides (`feed:fuel`, `feed:naphtha`).

## Method and dependency table

| quantity | method | depends on |
|---|---|---|
| feed flows, splits, recycle | core propagate (design specs, tear) | SRC-1 hydrogen fraction, D-006/D-007 splits |
| reactor outlets | core propagate (conversion steps) | D-004/D-005 conversions |
| reactor outlet temperatures, heater duties | scripts/balance.py, ideal gas | materials.yaml data |
| separator splits | scripts/balance.py Peng-Robinson flash | thermo 0.6.1, ChemSep kij |
| exchanger, cooler, compressor, pump, column duties | scripts/balance.py Peng-Robinson | D-008 efficiencies, reflux |
| regenerator duty | core propagate (conversion duty) | P5 ASSUMED |
| LCI | cheme assess lca | lca/lca.yaml |

## Core features used (core 1.13.0)

Conversion steps with many parallel reactions per key (ADR 0059 duty on R201), design
specifications on a splitter fraction and on a feed (ADR 0070), a tear (ADR 0060), component
separators, `process/simulation.yaml` adiabatic modes, the balance-output contract (library ADR 0027),
LCI with energy allocation.

## Core limits hit (each a candidate core issue)

- **L-1 Petroleum pseudo-components in a flowsheet** (core#44, open): the assay module characterises
  pseudo-components, but the flowsheet's phase and simulation routes refuse them, so the naphtha is
  twelve lumps carried as representative real compounds (D-003). Commented on core#44.
- **L-2 No property package for a hydrogen-hydrocarbon mixture**: `cheme process props --coverage`
  covers none of the streams; the separators' splits and every duty with a liquid come from
  Peng-Robinson in scripts/balance.py. Related: core#397 (an isothermal flash separator in
  propagate; Raoult would not do for hydrogen at these pressures). Commented.
- **L-3 Adiabatic outlet temperature of a vapour conversion reactor**: core writes a conversion
  step's duty for given temperatures, not the temperature of an adiabatic step; scripts/balance.py
  solves it (core#399 asks for it on the liquid basis; commented with this vapour case).
- **L-4 Column duties**: the stabiliser is a component split; reboiler and condenser from the script
  (core#400). Commented.
- **L-5 Compressor power and discharge temperature**: from the script (core#411). Commented.
- **L-6 A solid on a circulating catalyst**: the coke rides in the gas template from R104 to the
  regenerator (a separator L101 stands for the catalyst withdrawal); core has no catalyst circulation.
  Minor at 55 kg/h; not raised.

## Open inputs

The naphtha's source composition per carbon number of the iso paraffins and cyclopentanes (to
lift the lumping); a reformer's open yield set on the same feed; the chloriding agent's dose; the
catalyst's circulation rate and coke on catalyst for this unit; the heaters' efficiency and
convection-section duty; air coolers.
