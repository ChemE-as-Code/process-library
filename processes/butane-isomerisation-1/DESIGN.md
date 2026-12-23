# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.

Isobutane by isomerisation of n-butane over chlorided platinum-alumina, issue
ChemE-as-Code/process-library#1889, node P11 of the TU Delft Port of Rotterdam dataset (tracker
#1887). Concept stage: a closed material balance solved by core, duties from a balance script, a
preliminary gate-to-gate LCI. Every value in the YAML carries its provenance; this file keeps the
reasons. Open sources only (see the register); no encyclopedia, handbook or licensed-database
value is used.

Numbers quoted below come from `process/flowsheet.yaml` (design case) and the printout of
`cheme run scripts/balance.py`; the flowsheet stays the reference if they ever differ.

## Source register

| id | source | what was taken | how read | used in |
|---|---|---|---|---|
| SRC-1 | Tan, M., Ibarra-Gonzalez, P., Nikolic, I., Ramirez Ramirez, A. (2024) Representative model of the Port of Rotterdam input data, 4TU.ResearchData, https://doi.org/10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545 (CC BY 4.0, NOTICE.md); paper doi:10.1007/s43615-024-00410-5 | node P11 (Isobutane): feed FS-C4 576.039 kt/a with 95.02 wt% n-butane, 3.38 wt% isobutane, 1.60 wt% isopentane at 15 C and 31 bar; hydrogen FS-H2-1 0.894 kt/a, 99.93 wt% H2 and 0.07 wt% N2 at 15 bar and 40 C; product to P1 549.0 kt/a of 99.91 wt% isobutane at 5.5 bar and 41.1 C; WS-C5+ 11.398 kt/a (68.8 wt% isopentane, 24.4 % n-butane, 6.7 % n-pentane) at 40 C; WS-FUEL 15.653 kt/a at 27.9 C and the purge WS-PRG1 0.882 kt/a to the stack, with their compositions; energy use 2008.51 TJ/a LLP steam (940.59 kt/a), 249.27 TJ/a MP steam (132.74 kt/a), 7.45 TJ/a electricity, 597.48 TJ/a cooling water and 1519.75 TJ/a chilled water | read (the 4TU files node_data.json, material_links.json and the summary built from them); individual values cited per stream, not the table copied; an Aspen Plus V12 model, not plant data | D-002, D-004 to D-006, D-008, D-011, benchmarks |
| SRC-2 | Shecterle, D.J., Shields, D.J. (UOP) US 7 638 675 B2 (2009): Processes for the isomerization of normal butane to isobutane, https://patents.google.com/patent/US7638675B2/en | the deisobutaniser with isobutane overhead, an n-butane side draw to the isomerisation and a C5 bottoms; isomerisation at 100-200 C and 0.5-4 MPa over chlorided alumina; 30-60 % of the n-butane isomerised per pass, at least 70-75 % of the way to equilibrium; effluent iC4:nC4 preferably 1.4 to 2 by mass; a reflux-to-feed ratio of 2.5-4 for conventional deisobutanisers and 0.5-3 (mole basis) in its own low-reflux scheme; the equilibrium near 60/40 by mass at its conditions | read (Google Patents full text); facts only | D-001, D-003 to D-005 |
| SRC-3 | Krupa, S.L., Shecterle, D.J. (UOP) US 10 815 166 B2 (2020), https://patents.google.com/patent/US10815166B2/en | tetrachloroethylene as the chloriding agent; the fresh butane fed to the deisobutaniser; a C5 drag of about 1 wt% of the feed with 20-100 wppm of the chloriding agent; lead and lag reactors | read (Google Patents full text); facts only | D-003, D-004 |
| SRC-4 | UOP US 4 804 803 A (1989): Isomerization with once-through hydrogen, https://patents.google.com/patent/US4804803A/en | once-through hydrogen, hydrogen to hydrocarbon below 0.05 mol/mol in the effluent (its claim 1); 0.03-0.1 at the inlet, which the patent gives as what the stoichiometric hydrogen need of feeds low in unsaturates demands; the example's lead reactor at 160 C inlet, 31 barg and a liquid hourly space velocity of 2.4; 30-300 ppm of chloride promoter in the reaction zone; stabiliser and caustic scrubber on its gas | read (Google Patents full text); facts only | D-004, D-006, D-007 |
| SRC-5 | Chen, S.S., Wilhoit, R.C., Zwolinski, B.J. (1975) Ideal gas thermodynamic properties and isomerization of n-butane and isobutane. J. Phys. Chem. Ref. Data 4, 859-869, doi:10.1063/1.555526 | standard entropies at 298.15 K (n-butane 309.95, isobutane 295.39 J/(mol K)); the enthalpy and entropy of isomerisation; the equilibrium constant at 400 and 500 K (log K 0.51 and 0.29, n-butane 23.6 and 34.1 mol% of the butanes), interpolated in 1/T | read (the NIST-hosted reprint); facts only | materials, D-004 |
| SRC-6 | Schmidt, R.J. (UOP) US 4 877 919 A (1989): Butane isomerization in the presence of C5 and C6 hydrocarbons, https://patents.google.com/patent/US4877919A/en | platinum 0.01-0.25 wt% and chloride 2-10 wt% on alumina (example 0.25 % Pt, 5.5 % Cl); 30-300 ppm of chloride promoter (carbon tetrachloride preferred there); stabiliser and caustic scrubber | read (Google Patents full text); facts only | D-004, D-007 |
| SRC-7 | Barthe, P. et al. (2015) BAT Reference Document for the Refining of Mineral Oil and Gas (REF BREF), EUR 27140 EN, doi:10.2791/010758 | section 2.16: chlorided Pt catalysts at 130-180 C and about 30 barg, organic chloride make-up, HCl in the off-gas, caustic-treated fuel gas; section 3.16: the energy use depends on the design, hydrocarbon recycle 2-2.5 times the once-through energy; Table 3.71, an unspecified example of an isomerisation unit's utilities, 20-30 kWh/t electricity, 300-600 kg/t steam, 10-15 m3/t cooling water (printed for information only, D-008); spent caustic to wastewater | read (open PDF, text extracted); facts only | D-001, D-004, D-007, D-008 |
| SRC-8 | `chemicals` 1.5.2 and `thermo` 0.6.1 (C. Bell, MIT) | ideal-gas data of process/materials.yaml (`cheme chemistry thermo`, ATcT formation enthalpies); in scripts/balance.py the Peng-Robinson flash with the ChemSep interaction parameters, read at run time and written into no file | open-source packages queried 2026-12-17; single values with their source (library ADR 0037) | materials, reactions, D-008 |

Not used: encyclopedias and handbooks (Ullmann's, Kirk-Othmer), licensed LCI databases,
licensor brochures. The kinetics of the chlorided-alumina catalyst are not open in the sources
read; the conversion is given (D-004).

## D-001 Route and boundary (2026-12-17)

Decision: vapour-phase isomerisation of n-butane over platinum on chlorided alumina with
once-through hydrogen, an organic chloride promoter, a deisobutaniser ahead of the reactors, a
stabiliser and a caustic scrubber on the stabiliser's net gas (SRC-2 to SRC-4, SRC-6, SRC-7). The
boundary runs from the field butane, hydrogen, tetrachloroethylene and caustic at the battery
limit to the isobutane product, the C5 drag, the scrubbed fuel gas and the spent caustic.

Why: the chlorided catalyst is active at 130-180 C, where the equilibrium is most favourable to
isobutane (about 73 mol% of the butanes at 160 C, SRC-5), and it is the technology the open
patents describe in most detail; it is the base case the issue names. Rejected: zeolitic
(platinum-mordenite) catalysts at 250-280 C, which need no chloride but reach a lower
equilibrium and need a hydrogen recycle compressor; a recycle-gas loop instead of once-through
hydrogen (SRC-4 shows the once-through scheme without a separator or recycle compressor);
isobutane from field-butane fractionation alone (it gives only the 3.4 wt% isobutane of the feed).
The feed driers (molecular sieve), which the chlorided catalyst requires, are not in the concept
flowsheet (open item, D-010).

## D-002 Capacity, product and the Rotterdam node (2026-12-17)

Decision: the feed, hydrogen and product grade of node P11 (SRC-1): 72 004.9 kg/h of field
butane (576.039 kt/a in 8000 h) and 111.7 kg/h of hydrogen, isobutane of 99.91 wt% at 5.5 bar
and 41.1 C to the PO/TBA plant (node P1). The flowsheet calculates 68 570 kg/h of 99.914 wt%
isobutane, 548.6 kt/a against node P11's 549.0 (yield 0.9523 against 0.9531 kg/kg of fresh
butane). The 8000 h are ASSUMED: the dataset gives flows per year, and 8000 h turn them into the
flowsheet's per-hour basis as the library's other entries use.

Why: the issue asks for node P11, which feeds the library's PO/TBA chain; the node is an open,
citable balance of a plant of the Rotterdam cluster's size. The node is a model (Aspen Plus
V12), not plant data; its individual values are taken with their stream names, and every
difference of this design is stated in D-011.

## D-003 Arrangement: deisobutaniser ahead of the reactors (2026-12-17)

Decision: the fresh butane and the stabiliser bottoms both enter C-101 (M101), which sends the
isobutane overhead to product, an n-butane side draw to the reactors and the isopentane to a C5
drag at the bottom (SRC-2, SRC-3). The unconverted n-butane thus recycles through C-101 until it
is converted; the only n-butane that leaves is in the product (0.086 wt%), the C5 drag and the
net gas. The stabiliser bottoms S18 are the tear (core ADR 0060), converged by Wegstein in two
iterations.

Why: the fresh feed holds isobutane (3.4 wt%) and isopentane (1.6 wt%); feeding it to the
deisobutaniser first takes them out before the reactors, which then see nearly pure n-butane at
the furthest distance from equilibrium. The C5 drag keeps isopentane (and the tetrachloroethylene
traces SRC-3 notes) from building up in the loop. Rejected: a separate feed splitter and product
column (two columns for one split).

## D-004 Reactions: conversion, equilibrium check and the chloride (2026-12-17)

Decision: R-201 A/B are one conversion step R201 (process/reactions.yaml) with four reactions,
each counted on the inlet n-butane or tetrachloroethylene:

- ISO, n-butane to isobutane, 0.60 of the n-butane per pass, ASSUMED at the top of SRC-2's
  30-60 %. With the side draw's 3.2 mol% isobutane this gives 61.9 mol% isobutane in the butanes
  at the outlet, 84 % of the way from the inlet to the equilibrium at 433 K (72.7 mol%, K 2.67,
  SRC-5 interpolated), inside SRC-2's at least 70-75 %; the effluent's iC4/nC4 is 1.62 by mass,
  inside SRC-2's 1.4-2.
- HC1 (n-butane + H2 to methane and propane) and HC2 (n-butane + H2 to two ethane), 0.00539 and
  0.00514 of the n-butane, ASSUMED, sized to the propane and ethane of node P11's fuel gas and
  purge together. The converged flowsheet makes 2.5 % more of each (propane 10.32 against 10.07
  kmol/h, ethane 19.73 against 19.26 kmol/h); the light ends in total come within 0.7 % of the
  node's (2052 against 2067 kg/h; the hydrogen in them 70.6 against 72.7 kg/h). No open source
  read gives the cracking selectivity of a butane unit.
- CLX, tetrachloroethylene + 5 H2 to ethane and 4 HCl, complete: the organic chloride is
  hydrogenolysed on the catalyst and its chlorine leaves as HCl (SRC-7).

The reactors run in the vapour phase at 3200 to 3100 kPa(a), inlet 423 K and outlet 433 K
(ASSUMED inside SRC-7's 130-180 C and near SRC-4's 160 C lead-reactor inlet and 31 barg), with an
inter-cooler between lead and lag reactor (the heat leaves to cooling water, Q6). The hydrogen
is node P11's make-up, once through (SRC-4): 2.7 mol% of the reactor feed, a hydrogen to
hydrocarbon ratio of 0.028 mol/mol at the inlet. That is just below the 0.03-0.1 that SRC-4 gives
as the stoichiometric need of feeds low in unsaturates; node P11's hydrogen is kept as given and
the shortfall is an open item. In the effluent the ratio is 0.0175 (1.7 mol%), within SRC-4's
below 0.05. The chloride is set by the design
specification `chloride`: 50 ppm(wt) of chlorine on the reactor feed as tetrachloroethylene
(ASSUMED near the low end of SRC-4's and SRC-6's 30-300 ppm; the chlorine fraction 0.8551 of
C2Cl4), 6.73 kg/h. Heats of reaction from the ATcT formation enthalpies of materials.yaml (SRC-8);
the entropies of n-butane and isobutane are SRC-5's.

Why a conversion and not an equilibrium reactor: no open kinetics, and the equilibrium is not
reached in practice (SRC-2); the conversion is held to SRC-2's range and the equilibrium is the
script's cross-check. The catalyst volume is not sized: SRC-4's space velocity 2.4 would give
about 85 m3 at this feed, an example, not a design value (open item).

## D-005 Deisobutaniser C-101 (2026-12-17)

Decision: a component split (`recovery:`), ASSUMED: 94.96 % of the isobutane and 0.053 % of the
n-butane overhead, so that the product has node P11's grade (99.91 wt%); 98 % of the isopentane
and 0.305 % of the n-butane to the bottoms, so that the C5 drag carries about node P11's n-butane
(348 kg/h); everything else to the side draw, which then holds 3.2 mol% isobutane (a clean
conventional split; SRC-2's low-reflux scheme leaves at least 10 wt%). Top 700 kPa(a), so that
cooling water at 298 K condenses the isobutane at 324 K; the pressure rises down the column to
the feed tray at 740, the side draw (below the feed) at 770 and the bottom at 780 kPa(a)
(ASSUMED: 80 kPa over about 92 theoretical stages, roughly 0.6 kPa per real tray).

The script sizes it by the shortcut method on Peng-Robinson: relative volatility iC4/nC4 1.28 at
the feed tray (334 K, vapour fraction 0.13), Underwood minimum reflux 9.22 mol per mol of
distillate, reflux 10.61 (1.15 times the minimum, ASSUMED), 727 t/h of reflux; Fenske minimum
42 stages, Gilliland (Molokanov) about 92 theoretical stages. Reboiler 69.5 MW on LLP steam,
condenser 72.0 MW. Node P11's LLP steam is 69.7 MW (2008.51 TJ/a in 8000 h): the script's
reboiler is 0.3 % below it, with no parameter tuned to it. A second, independent check: SRC-2
gives a reflux-to-feed ratio of 2.5-4 for conventional deisobutanisers (0.5-3 on a mole basis in
its own low-reflux scheme); C-101's 727 t/h of reflux on 185 t/h of feed is 3.93 by mass, about
the same by moles (both streams are butanes), at the top of the conventional range and above the
low-reflux one; nothing was tuned to it. Diameter and the number of shells are not sized (open
item).

## D-006 Stabiliser C-201 (2026-12-17)

Decision: a component split, ASSUMED: hydrogen, nitrogen, C1-C3 and HCl all overhead (SRC-4),
and 1.01 % of the isobutane and 0.13 % of the n-butane with them, so that the net gas (about 710 kg/h
of isobutane and 56 kg/h of n-butane in it) comes to node P11's fuel gas and purge together
(2052 against 2067 kg/h). The
effluent leaves the feed-effluent exchanger partly condensed at 392 K (D-008); a trim cooler
E-203 on cooling water takes it to 360 K (ASSUMED) before it is let down to 2050 kPa(a) at the
feed tray, so that the feed enters almost liquid (vapour fraction 0.02) and the reboiler strips
it. Without E-203 the feed would carry 4.3 MW more than the column needs, and its balance would
call for a negative reboiler duty. Top 2000, bottom 2030 kPa(a) (ASSUMED).

The partial condenser's net gas leaves in equilibrium with the reflux, so at its own dew point:
298.7 K at 2000 kPa(a) for this net gas (the butane losses above). That is 0.6 K above the
cooling water's 298.15 K supply, which cooling water cannot reach, so the condenser runs on
chilled water at 280-288 K (ASSUMED; node P11 also uses chilled water, 1519.75 TJ/a, though not
split by consumer). The alternative, a higher stabiliser pressure that lifts the dew point to a
cooling-water temperature (about 309 K at 2800 kPa(a)), was not taken: it would move the
column's pressures away from node P11's 20 bar fuel gas for 1 MW of condenser duty. Node P11's
fuel gas leaves at 27.87 C (301.0 K), 2.3 K warmer than this net gas's dew point.

Superseded in part by D-012 (2026-12-23): the reflux of 2 mol per mol of net gas first chosen
here (reboiler 3.0 MW, condenser 0.98 MW) cannot do this split; the column is now modelled stage
by stage with 60 stages and reflux 27, its overhead condensed on cooling water to 313 K and only
the trim to the dew point on chilled water. The split, pressures, trim cooler and net-gas dew
point above stand.

## D-007 Caustic scrubber C-301 (2026-12-17)

Decision: the net gas's HCl (0.18 mol%, 5.9 kg/h) is absorbed in circulating caustic soda and
neutralised (NEU, complete); fresh 10 wt% NaOH (ASSUMED strength) is set by the design
specification `caustic` at twice the HCl (ASSUMED, so that half the caustic is spent when it is
withdrawn): 130 kg/h; the spent caustic, 136 kg/h with NaCl and the NaOH excess, goes to the
site's wastewater treatment (SRC-7). Circulation 20 m3/h (ASSUMED, for the pump power only). The
gas's water uptake and hydrocarbons dissolved in the caustic are neglected (ASSUMED). The scrubbed
gas goes to the fuel-gas header (SRC-4, SRC-6, SRC-7).

## D-008 Heat and power: every energy flow (2026-12-17)

Decision: every duty but the reactor's comes from scripts/balance.py on one Peng-Robinson
enthalpy basis (thermo 0.6.1, ChemSep interaction parameters read at run time; NaOH, NaCl and
water stay out of the flash, the scrubber is isothermal), written to the flowsheet as
`provenance: assumed` with the script as source (library ADR 0027):

| stream | what | kW | basis |
|---|---|---|---|
| Q1 | C-101 reboiler, LLP steam 350 kPa(a) | 69 542 | C-101's energy balance at reflux 10.61 (D-005) |
| Q2 | C-101 condenser | 72 034 | the top vapour at its dew point to liquid at 314.25 K (node P11's product temperature) |
| Q3 | E-101 C5 drag cooler | 56 | 365 to 313 K |
| Q4 | E-201 feed-effluent exchanger (internal) | 8 092 | the largest duty with a 10 K minimum approach (ASSUMED) anywhere inside the exchanger; the feed from 342 to 407 K (vapour fraction 0.23), the effluent from 433 to 392 K (vapour fraction 0.12) |
| Q5 | E-202 feed heater, MP steam 2000 kPa(a) | 5 341 | the rest of the feed vaporised, 407 to 423 K |
| Q6 | R-201 inter-cooler | 2 627 | core's conversion duty (ideal gas, `cheme process propagate`); the script's Peng-Robinson value is 2 112 kW, printed only |
| Q7 | C-201 reboiler, MP steam | 15 224 | C-201's stage-by-stage model, 60 stages, reflux 27 (D-012) |
| Q8 | C-201 partial trim condenser, chilled water | 1 514 | the top vapour from 313.15 K to the net gas at its dew point (298.7 K) and the reflux in equilibrium with it (D-006, D-012) |
| Q9 | E-203 stabiliser feed trim cooler | 4 252 | the effluent from 392 to 360 K (ASSUMED outlet, D-006) |
| Q10 | C-201 overhead condenser, cooling water | 11 691 | the top vapour (354 K) to 313.15 K (ASSUMED outlet, D-012) |
| P1 | C-101 reflux pump and side-draw pump to 3300 kPa(a) | 401 | V dP / 0.65 (efficiency ASSUMED) |
| P2 | K-201 hydrogen compressor | 50 | 1500 to 3300 kPa(a), isentropic efficiency 0.75, drive 0.95 (ASSUMED); discharge 419 K |
| P3 | caustic circulation and make-up pumps | 2.7 | 20 m3/h circulation (ASSUMED) |
| P4 | C-201 reflux pump | 23.6 | V dP / 0.65, 119.6 t/h of reflux (D-012) |

The feed-effluent exchanger is checked inside, not only at its ends. The cold reactor feed (94
mol% n-butane at 3300-3250 kPa(a)) boils at about 399-412 K and the effluent (60 mol% isobutane at
3100-3050 kPa(a)) condenses at about 388-400 K, below the feed's boiling range. The script walks
the duty from the hot end, flashes both sides at each point and takes the largest duty whose
curves stay 10 K apart everywhere (ASSUMED minimum approach): 8.1 MW, with the pinch inside the
exchanger where the effluent starts to condense (about 400 K against the feed's 390 K). The two
end approaches (26.5 and 50 K) would allow far more: a duty set from them alone (12.4 MW, a 20 K
hot-end approach) crosses the curves by about 9 K inside. The feed therefore leaves E-201 partly
vaporised, E-202 vaporises the rest on MP steam, and the effluent's remaining heat goes to cooling
water in E-203 (D-006).

The steam levels are ASSUMED from node P11's condensing heat per kg (2.135 GJ/t LLP steam, the
latent heat at about 3.5 bar(a); 1.878 GJ/t MP steam, about 20 bar(a)). Cooling water 298-308 K,
chilled water 280-288 K (ASSUMED). The script also writes ten temperatures (S2, S4, S5, S8, S12,
S13, S16, S17, S18, S24) and the phases of S2, S13 and S24; S14 and S15 are vapour by a
Peng-Robinson flash.

Totals per kg of isobutane (with D-012's stabiliser): LLP steam 1.0142 kWh (2003 TJ/a against
node P11's 2009), MP steam 0.2999 kWh (592 against 249 TJ/a), electricity 0.00696 kWh (13.8
against 7.5 TJ/a), cooling water 1.3221 kWh with core's inter-cooler duty Q6 (2611 TJ/a; 1.3146
kWh with the script's Peng-Robinson inter-cooler), chilled water 0.0221 kWh (43.6 TJ/a); cooling
and chilled water together 2655 TJ/a against node P11's 2117. Per t of fresh feed: 6.6 kWh of
electricity and about 2176 kg of steam at node P11's condensing heats (node P11: 1863 kg/t). SRC-7's Table 3.71 (20-30
kWh/t, 300-600 kg/t) is one unspecified example of an isomerisation unit; the section's text and
its Figure 2.23 describe C5/C6 units with a deisohexaniser or adsorption, so we read it as a
light-naphtha unit (our reading, not the source's statement). A butane unit's deisobutaniser at a
relative volatility of 1.28 dominates the steam (node P11: 1863 kg/t), so the script prints the
range for information only and it is not a check or a benchmark.

Share resting on assumptions: of the 183 MW of external energy flows (Q4 is internal), only Q6
(2.6 MW, 1.4 %) is calculated by core; the rest are script values with ASSUMED parameters. The
deisobutaniser alone (Q1, Q2: 77.5 % of the total) rests on one ASSUMED ratio, reflux 1.15 times
the minimum, and lands within 0.5 % of node P11's steam. The stabiliser (Q7, Q8, Q10: 15.6 %)
rests on its stage count, reflux and propane recovery (D-012).

## D-009 Hazards and operability (2026-12-17)

- **Flammability.** Liquefied butanes at 7-33 bar and hydrogen: a release flashes to a heavier-
  than-air cloud. Area classification and relief are for basic engineering.
- **HCl and water.** The chlorided catalyst and the HCl from it corrode carbon steel in the
  presence of water and deactivate irreversibly with water and oxygenates: the feed and hydrogen
  must be dried (driers not in the concept flowsheet), the stabiliser overhead and the scrubber
  need materials for wet HCl service.
- **Tetrachloroethylene** is a toxic liquid handled in small amounts (6.7 kg/h).
- **Caustic** 10 wt% NaOH is corrosive.
- **Runaway** is not a concern for the isomerisation itself (-9.5 kJ/mol), but cracking is more
  exothermic; the inter-cooler and the reactor outlet temperature limit it.

## D-010 Preliminary gate-to-gate LCI (2026-12-17)

Decision: `cheme assess lca --write` from lca/lca.yaml per kg of isobutane. Mass allocation among
the isobutane, the C5 drag and the fuel gas (95.08, 2.07 and 2.85 %); energy (LHV) allocation,
the rule for exported fuels, gives 94.87, 2.06 and 3.07 % (LHV from the formation enthalpies of
materials.yaml: 45.55, 45.36 and 49.22 MJ/kg), within 0.3 percentage points, so mass is kept
until prices exist (the WBCSD test needs them). The field butane is linked to the shared n-butane
background entry: no library process exports n-butane (natural-gas-processing-1 sells an
ethane-propane NGL; refinery-distillation-1 an undivided LPG), an honest gap in the library's own
supply chain. Hydrogen goes to the shared hydrogen entry with `atlas: false`, as polyethylene-1
does, because the site's supplier is not decided. Tetrachloroethylene and the 10 wt% caustic link
to their shared entries (the caustic with `atlas: false`: no market of sodium hydroxide exists,
and chlor-alkali-1's plant gate sells 50 wt% caustic, not the 10 wt% solution), both steams as
heat delivered, electricity, cooling water, chilled water and the spent caustic's treatment
through the shared mappings. Catalyst and drier adsorbent are cut off with
their amounts unknown; fugitive, storage, flare and drier-regeneration emissions are excluded
with reasons. Every gap stays a gap, never zero.

## D-011 Where the design deviates from node P11 (2026-12-17)

- **No separate purge to the stack.** Node P11 vents a purge (WS-PRG1, 0.88 kt/a) to the stack
  beside its fuel gas; here all net gas goes through the scrubber to the fuel header (the
  cracking was sized to both together, D-004).
- **Cooling water instead of chilled water** for the deisobutaniser's condenser: node P11 uses
  1519.75 TJ/a of chilled water; here C-101's top runs at 700 kPa(a) so that cooling water
  condenses it (D-005). Only the stabiliser's partial trim condenser is on chilled water (43.6
  TJ/a, D-006, D-012).
- **A chloride and caustic system** that node P11 does not have: tetrachloroethylene, the HCl
  in the net gas, the caustic scrubber and the spent caustic (D-004, D-007). The node models no
  catalyst promoter.
- **No isopentane isomerisation.** Node P11's C5+ stream holds 6.7 wt% n-pentane, which its feed
  does not: its reactor also isomerises isopentane. Here the isopentane passes to the C5 drag
  unchanged (the C5 drag is 1495 kg/h against the node's 1425).
- **Hydrogen compression.** Node P11 supplies hydrogen at 15 bar; here the reactors run at
  31-32 bar(a) (SRC-4), so K-201 compresses it (50 kW); the node's electricity is 259 kW, this
  design's 478 kW (the side-draw pump to 33 bar(a) is the largest, D-008).
- **MP steam** 20.6 MW against node P11's 8.7 MW (592 against 249 TJ/a): the node's MP steam use
  is not split by consumer in the dataset; here it vaporises and heats the reactor feed after
  the feed-effluent exchanger (5.3 MW, the exchanger limited by its internal approach, D-008) and
  reboils the stabiliser (15.2 MW). The stabiliser's reboiler is set by its propane / isobutane
  split at 2000 kPa(a), which needs a reflux of about 21 at the least (D-012); how node P11's
  model reaches its lower steam is not known from the dataset.
- **A trim cooler** E-203 (4.3 MW to cooling water) on the stabiliser feed, which the node's
  balance does not show separately (D-006).
- **Hydrogen at 0.028 mol per mol of hydrocarbon** at the reactor inlet, node P11's make-up as
  given, just below SRC-4's 0.03-0.1 (D-004, open item).

## D-012 C-201 stage by stage: a reflux of 2 could not do the split (2026-12-23)

Finding: a library-wide screen of minimum reflux (Underwood on ideal-solution K-values) flagged
C-201: its design reflux of 2 lay far below the screened minimum (13.6 first, 19.9 once the feed's
q came from an enthalpy balance). The reflux was stated per mol of net gas S17, the vapour
distillate of the partial condenser and the column's only distillate (all condensate is
refluxed), so the screen compared like with like.

Our own checks, on the script's Peng-Robinson package (thermo 0.6.1, ChemSep kij):
- Underwood with light key propane and heavy key isobutane, the flowsheet's split and q = 0.88
  (the feed's enthalpy between its bubble point, 347.4 K, and dew point, 377.5 K): relative
  volatility C3/iC4 1.55 at the feed's 358 K on Peng-Robinson, Rmin 36.6 (40.5 at the bottom's
  volatility). On Raoult K-values the volatility is 2.31 and Rmin 16.3: propane at 358 K is close
  to its critical temperature (369.8 K), where the ideal-solution K-values overstate it. Both
  shortcuts put the minimum far above 2.
- A stage-by-stage model (MESH equations on every stage, inside-out method: local models of ln K
  and the enthalpies in T fitted to Peng-Robinson at each stage, a Newton inner loop; every stage
  then rechecked on Peng-Robinson to 1e-6), written into scripts/balance.py. Specs: the reflux
  and the bottoms flow of the flowsheet. At reflux 2 (30 or 60 stages) only 12 % of the propane,
  46 % of the ethane and 60 % of the HCl go overhead; 9 kmol/h (about 400 kg/h) of propane would
  stay in the bottoms and go to C-101 and the product. The model reproduces the old duties at
  reflux 2 (reboiler 2.91 against 2.99 MW, condenser 0.97 against 0.98 MW): the energy basis was
  right, the split was not.
- The minimum reflux by the stage-by-stage model at many stages (90 and 120 stages): 97-98 % of
  the propane overhead at reflux 20, 99.1-99.6 % at 22; so about 21 for 99.5 %, between the two
  shortcuts.

Decision: 60 equilibrium stages including the condenser and the reboiler, feed on stage 12,
reflux 27 mol per mol of net gas (about 1.3 times the minimum), so that at least 99.5 % of the
propane goes overhead (ASSUMED specification, checked by the script, which stops below it). The
model gives 99.65 % of the propane overhead (0.04 kmol/h, 1.6 kg/h left in the bottoms, about 23
ppm(wt) of the product if C-101 sends it all overhead), and 1.02 % of the isobutane and 0.12 %
of the n-butane overhead, against the flowsheet's ASSUMED 1.01 and 0.13 %; the lights and the
HCl are fully overhead. The flowsheet keeps its component split (D-006); the model checks it.
Condenser stage 298.7 K (the net gas's dew point), top stage 354 K, feed stage 376 K, bottoms
379 K. Reflux 119.6 t/h; reboiler 15.2 MW on MP steam (Q7); the top vapour is condensed on
cooling water to 313.15 K (11.7 MW, Q10, outlet ASSUMED, a 5 K approach to the cooling water's
return) and only the trim to the dew point is on chilled water (1.5 MW, Q8); reflux pump 24 kW.

Rejected: fewer stages and more reflux (45 stages need more than reflux 30; 60 stages at reflux
30 give 99.88 % for 16.7 MW of reboiler); more stages and less reflux (75 stages at reflux 25
give 99.73 % for 14.2 MW, 90 stages at 24 give 99.79 % for 13.7 MW), a trade-off of shell height
against steam not costed (open item). The feed stage matters little (stages 8, 12 and 18 at
reflux 27: 99.53, 99.65 and 99.54 %). DWSIM was not used: no installation or simulation.yaml on
this machine, so the model is the script's own (L-1).

Consequences: MP steam 0.300 kWh/kg instead of 0.122 (2.4 times node P11's), cooling water 1.32
instead of 1.15 kWh/kg, chilled water 0.022 instead of 0.014 kWh/kg, electricity 0.0070 instead
of 0.0066 kWh/kg (D-008, D-011). The product (99.914 wt% isobutane, 548.6 kt/a) does not change.

## Method and dependency table

| quantity | method | where |
|---|---|---|
| flows and compositions | core propagate: conversion steps, component splits, two design specifications, one tear | process/flowsheet.yaml |
| element balances | core validate | process/flowsheet.yaml |
| temperatures of S2, S4, S5, S8, S12, S13, S16, S17, S18, S24, phases of S2, S13, S24 | script: adiabatic mixing, bubble and dew points, compression, the exchanger's temperature profile on Peng-Robinson | scripts/balance.py |
| duties, pumps, compressor | script, D-008; Q6 by core | scripts/balance.py |
| C-201 stages, reflux, duties and split check | script: stage-by-stage MESH model (inside-out) on Peng-Robinson, D-012 | scripts/balance.py |
| equilibrium cross-check | script, SRC-5 | scripts/balance.py |
| LCI | core assess lca, library build_lci | lca/ |

## Core features used (core 1.17)

- Conversion reactor with four reactions counted on the inlet key flows (`reactions.yaml`), a
  second for the neutralisation, component separators (`recovery:`) with a side draw, mixers;
  a tear stream (ADR 0060) and two design specifications (ADR 0070), one of them a component
  ratio, solved by `cheme process propagate --fill`; core's conversion duty for R201.
- An internal energy stream between the two sides of the feed-effluent exchanger (its internal
  temperature profile checked by the script, not by core).
- Balance-output contract (library ADR 0027) for the script's values.
- BFD and PFD by `cheme process build`; LCI by `cheme assess lca --write`.

## Core limits hit (each a candidate core issue)

- **L-1** No column model in core for C-101 and C-201 (DWSIM not installed here): component
  splits with ASSUMED splits; C-101 sized by the script's shortcut, C-201 by the script's own
  stage-by-stage model (D-012), which checks its split.
- **L-2** `cheme process props` has no Peng-Robinson package for this mixture in its validated
  range; the script calls thermo directly, and core's conversion duty uses ideal-gas heat
  capacities (2.63 MW against Peng-Robinson's 2.11 MW for the inter-cooler).
- **L-3** No equilibrium reactor with a temperature-dependent constant from the materials' data
  for a vapour-phase isomerisation: the conversion is given, the equilibrium only cross-checked.

## Open items

- Feed and hydrogen driers (molecular sieve), their regeneration and adsorbent (D-001, D-010).
- Catalyst volume, charge and life; platinum recovery (D-004, D-010).
- C-101 hydraulics: diameter, two shells, a heat pump on its condenser and reboiler (the 1.28
  relative volatility and a 41 K lift make it a classic candidate), not studied.
- Hydrogen at 0.028 mol per mol of hydrocarbon at the reactor inlet, just below the 0.03 that
  SRC-4 gives as the stoichiometric need (D-004): raise the make-up above node P11's, or show the
  side reactions need less.
- C-201's trim condenser on chilled water (D-006): a higher stabiliser pressure would allow
  cooling water; the trade-off with the fuel-gas pressure and the reboiler temperature is not
  studied. A lower pressure, further from propane's critical point, would raise the volatility
  and cut the 15.2 MW reboiler (D-012), but needs colder condensing; not studied.
- C-201's stages against reflux (D-012): 60 stages at reflux 27 chosen, more stages save steam;
  tray efficiency, diameter and shells not sized. Heat integration of its 11.7 MW overhead
  condenser (354-313 K) and 15.2 MW reboiler (379 K) with the rest of the plant not studied.
- The cracking selectivity (D-004): fitted to node P11's light ends, no open measurement.
- Heat integration beyond E-201: E-203 rejects 4.3 MW at 392-360 K that could reboil part of
  C-101 (bottoms 365 K, a small approach) or preheat its feed; E-202 then still needs MP steam.
