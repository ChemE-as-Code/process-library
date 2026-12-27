# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Case study for issue ChemE-as-Code/process-library#172. Started 2026-10-28 from library commit
11d50ef with cheme-as-code 0.8.0 (pyDEXPI 2.1.0). Stage: concept (design basis, balanced
BFD/PFD, preliminary gate-to-gate LCI). Out of scope: P&IDs, layout, HAZOP, TEA, datasheets.

## Source register

| id | source | locator | read status | reuse | used for |
|---|---|---|---|---|---|
| BREF | European Commission JRC (2017) *BAT Reference Document for the Production of Large Volume Organic Chemicals*, JRC109279, EUR 28882 EN. https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/JRC109279_LVOC_Bref.pdf | chapter 7, sections 7.2.1-7.3.6, printed pp. 361-377 (tables 7.2-7.6) | read in full for chapter 7 sections 7.2-7.3 in this run; 7.4 skimmed (no figures for energy) | EU Commission reuse policy (Decision 2011/833/EU): reuse with acknowledgement; only facts and ranges used, in our own words | route, operating windows, selectivity, purge, emissions, consumption ranges, residues (D-001, D-004 to D-006, D-010) |
| SHEH | Shehata et al. (2024) *A comparative study of mono ethylene glycol economic production via different techniques*, Sci. Rep. (open access, CC BY 4.0), doi:10.1038/s41598-024-77713-y, PMC11570614 | "Direct hydration" section, Tables 1, 3, 8 | read (first 100k characters) | CC BY 4.0; facts only | cross-check only: water:EO 10-25 mol/mol range named in its introduction, vacuum MEG column; its duties are internally inconsistent (feed heater 4.4 vs 44.5 MW between text and Table 8), so no value is taken from it |
| ASU | the library's asu-1 (processes/asu-1/process/design-basis.yaml, product GOXP) | products, GOX purity | read | own library | oxygen feed purity and link (D-003) |
| SHELL | Shell, OMEGA process web page (vendor) | product claims | search snippet only | vendor claim | cross-check of the MEG yield per t ethylene only (D-006) |
| ULL | Rebsdat, S.; Mayer, D., *Ethylene Glycol*, Ullmann's Encyclopedia, doi:10.1002/14356007.a10_101 | - | not read (licensed) | - | route lead named in the issue; no value used |

Not found open in this run: sourced rate constants of EO hydration (the consecutive-reaction
papers found, e.g. Melhem et al. on EO-water-glycol kinetics and a 2004 JKAU paper on the
analytical product distribution, were not reachable), open utility consumptions per tonne of
MEG, and a licensor heat and material balance. Those values are ASSUMED below.

## D-001 Route and boundary (2026-10-28)
Decision: Ethylene oxide by direct oxidation of ethylene with pipeline oxygen over a silver
catalyst, methane as ballast, EO absorbed in water and stripped, CO2 removed from a slip stream
by hot potassium carbonate, an inerts purge to fuel gas; glycols by thermal (uncatalysed)
hydration of the aqueous EO with excess water, water removal by multi-effect evaporation and a
vacuum drying column, MEG, DEG and TEG by vacuum distillation. A **glycols-only** plant: no
high-purity EO product, no EO storage. Boundary: ethylene, oxygen, methane and demineralised
water in; MEG, DEG, TEG, heavy glycols residue, purge gas, CO2 vent and water bleed out;
utilities MP steam, power and cooling water.
Reason: BREF 7.2.1 names direct O2 oxidation as the only EO route in EU use (air-based plants
superseded, chlorohydrin abandoned) and thermal hydrolysis as the only EG route in the EU in
2015; it lists glycols-only as one of three EO/EG configurations (7.2.2). Glycols-only keeps
the scope of #172 (ethylene glycol) and avoids EO purification and storage.
Rejected: ethylene carbonate route (Shell OMEGA and similar; BREF 7.2.1.2.2: higher MEG
selectivity, less water, used outside the EU): a distinct technology for a later case;
dimethyl oxalate (syngas) route (BREF 7.5.2): different feedstock; air-based EO: superseded;
EO as a purchased feed: the issue asks for the integrated route.
Assumptions: the organochlorine moderator, acetaldehyde/formaldehyde and organic acids are not
modelled (traces, D-006); the glycol bleed and salt purge of the EO absorbent are not modelled.

## D-002 Capacity, operating hours and product grade (2026-10-28)
Decision: 50 t/h MEG at the MEG column top (1200 t/d, 400 kt/a at 8000 h/a), ASSUMED. MEG
99.90 wt%, DEG 0.06 wt%, water 0.04 wt% (ASSUMED design grade aiming at fibre grade). Generic
site, country not chosen.
Reason: a per-unit-product normalisation for the inventory (issue #172 notes), in the size
range of world-scale EO/EG units; the inventory per kg does not depend on it in this linear
model.
Rejected: a published plant capacity: none traceable in open sources read.

## D-003 Feeds and library links (2026-10-28)
Decision: oxygen is the library's asu-1 GOX (99.5 mol% O2, the rest counted as argon, delivered
at 2400 kPa(a) after letdown from 30 barg); ethylene polymer grade 99.95 mol% with 0.05 % ethane
(ASSUMED; sulfur and acetylene below catalyst limits, not modelled), delivered at 2400 kPa(a);
methane ballast as pure CH4 (natural gas impurities neglected); demineralised make-up water.
Reason: issue case notes: ethylene and oxygen are boundary feeds; asu-1 makes oxygen at that
purity. No olefins (steam cracker) process exists in the library yet: ethylene is a plain
boundary feed. BREF 7.2.2.1 requires very pure ethylene and oxygen.
Update 2026-12-17 (D-014): the library now has ethylene-1 (ethane steam cracker), and the Atlas
LCI links feed:ETH to its polymer-grade ethylene (lca/mappings.yaml); ethylene stays a boundary
feed of this flowsheet.

## D-004 EO section: reactor, absorption, CO2 removal, purge (2026-10-28)
Decision (all ASSUMED inside the cited ranges):
- reactor inlet 30 mol% C2H4, 8 mol% O2, 1 mol% CO2, methane the balance (with the
  accumulated argon, 7.9 mol%, and ethane, 0.9 mol%); 2200 kPa(a) inlet, outlet 523 K
  (BREF 7.2.1.1.1: 200-300 C, 15-25 bar); the mixed feed gas (333 K) is preheated to 483 K in
  the E-101 feed/effluent exchanger (step E100, 40 K approach to the effluent; energy in D-008);
- per-pass ethylene conversion 9 % and EO selectivity 85 mol% (BREF 7.2.1.1.1: 8-10 % and
  75-90 % for the O2 process); in the model each reaction converts a fixed fraction of the inlet
  ethylene (EOX 0.0765, COMB 0.0135, process/reactions.yaml), the rest of the ethylene recycles;
- EO fully absorbed in water (rich absorbent 3 wt% EO), dissolved CO2, C2H4 and CH4 (0.03,
  0.015, 0.008 kmol per kmol EO) stripped and returned to the loop; the stripper overhead
  (85 wt% EO) goes to the glycol reactor after the light-gas stripper;
- inerts purge 0.15 % of the recycle gas after the compressor (BREF 7.2.2.1: 0.1-0.2 %), to the
  fuel gas header;
- CO2 removal: 49.6 % of the recycle gas through hot potassium carbonate, 90 % of its CO2
  absorbed (BREF 7.2.2.3 describes the absorption/atmospheric stripping); the regenerator
  overhead is vented without oxidation in the base case (BREF 7.3.1.2 allows thermal/catalytic
  oxidation or sale);
- loop water: absorber off-gas saturated at 308 K, 2000 kPa(a) (0.28 mol%).
Reason: the BREF ranges are the open, sourced basis; the inlet composition is a common
methane-ballast operating point consistent with the BREF statement that methane allows higher
oxygen levels (7.2.2.1); not a licensor value.
Rejected: nitrogen ballast (BREF: methane used by all EU sites).
Check against the BREF (Table 7.6, 7.3.6.1): ethylene 761 kg/t EO (range 700-850), oxygen
755 kg/t EO (600-1100), CO2 351 kg/t EO (0.22-0.86 t/t for 90-70 % selectivity).

## D-005 Glycol section: reaction, evaporation, purification (2026-10-28)
Decision (ASSUMED):
- water:EO 20 mol/mol at the glycol reactor inlet, full EO conversion, adiabatic pipe reactor
  at 3000 kPa(a), 423 K inlet, about 478 K outlet (BREF 7.2.2.5: 150-250 C, 10-40 barg, full
  conversion, no catalyst; SHEH names 10-25 mol/mol); the mixed feed (aqueous EO 313 K, make-up
  303 K, recycle water 393 K) comes to about 384 K and is heated to 423 K in E-401 with MP steam
  (D-008); the recycle water keeps the 393 K of the collected condensate across the bleed
  splitter;
- product split from a consecutive-reaction model (EO + water -> MEG, EO + MEG -> DEG, EO + DEG
  -> TEG, EO + TEG -> heavies, second order, integrated to full EO conversion in
  scripts/eg_balance.py) with the rate of EO with any glycol taken as 2.0 times its rate with
  water per mole (ASSUMED, not from a source read in this run; to be replaced by sourced
  kinetics). Result: 92.0 wt% MEG, 7.65 wt% DEG, 0.35 wt% TEG in the glycols, at the top of the
  BREF range for commercial crude glycols (7.2.1.2.1 and 7.2.2.5: 75-92 wt% MEG);
  selectivities per mol EO: MEG 0.9067, DEG 0.0444, TEG 0.00145, heavies 0.000036;
- four-effect evaporator to 15 wt% water, vacuum drying column; 0.1 wt% MEG carried into the
  recycle water; 0.5 % of the recycle water bled to waste water (aldehyde purge, BREF 7.2.2.5,
  7.3.2.2);
- MEG column bottoms 0.2 wt% MEG; DEG column loses 0.05 % of its DEG to the bottoms, DEG product
  0.2 wt% TEG; TEG column loses 5 % of its TEG to the heavies, TEG product 0.5 wt% heavies.
Result: heavy glycols residue 15 kg/h (0.37 kg/t EO), below the BREF range of 1.4-21 kg/t EO
(7.3.6.4), which also counts the EO plant's glycol purges that this model leaves out (D-001):
the residue is a lower bound. At the BREF lower bound (1.4 kg/t EO) it would be 55 kg/h,
1.1 g/kg MEG instead of 0.29 g/kg: still below 0.2 % of the product mass, so the inventory's
waste to incineration is understated but the product split and the allocation are not
materially affected (review 2026-10-28 #7).
Sensitivity (review 2026-10-28 #3; `python3 scripts/eg_balance.py build` prints it): the base
case sits at the optimistic end (relative rate 2.0 gives 92 wt% MEG, the top of the BREF
range; selectivity 85 % in 75-90 %). Rerunning the balance:

| relative rate | EO selectivity | C2H4 kg/kg MEG | MEG wt% of glycols | MEG mass share (allocation) | heavies kg/t EO | MP steam import GJ/t MEG |
|---|---|---|---|---|---|---|
| 2.0 (base) | 0.85 | 0.596 | 92.0 | 92.0 % | 0.37 | 3.95 |
| 3.0 | 0.85 | 0.623 | 88.5 | 88.6 % | 0.92 | 4.11 |
| 2.0 | 0.80 | 0.633 | 92.0 | 92.0 % | 0.37 | 2.64 |
| 3.0 | 0.80 | 0.662 | 88.5 | 88.6 % | 0.92 | 2.74 |

Ethylene per kg MEG rises by up to 11 % across these cases (1.51 t MEG/t C2H4 at 3.0 and 80 %,
below the vendor's 1.53-1.70), and the MEG share falls to 88.6 %. The steam import falls with
the selectivity because more combustion raises more steam in R-101. The relative rate is
still unsourced. The LCA carries only the base case: a foreground sensitivity in lca/lca.yaml
needs a second flowsheet case (`scenarios: case:`), left for when the rate is sourced.

## D-006 Balance method, emissions and a core issue met (2026-10-28)
Decision: an independent sequential balance, `python3 scripts/eg_balance.py build`, solves
the recycle loop (fixed-point iteration, the inerts converge slowly with a 0.15 % purge), the
glycol water recycle and the purification, scales linearly to 50 t/h MEG and writes the stream
table that process/flowsheet.yaml carries with provenance `assumed`. Overall closure 0.04 kg/h
of 71.3 t/h. cheme validates every block and step balance (tolerance 1 kg/h + 0.5 %) and the
reactors by elements and extents (cheme process streams: R-101 extents EOX 887.7, COMB
156.7 kmol/h; R-401 HYD1 845.7, HYD2 40.7, HYD3 1.32, HYD4 0.03 kmol/h, equal to the script's).
Emissions: CO2 vent carries 0.5 kg CH4 and 0.5 kg C2H4 per t EO (ASSUMED, inside BREF Table
7.4 before treatment: CH4 0.03-1.45, NMVOC 0.07-1.35 kg/t EO); EO from vents, fugitive
emissions and trace by-products are not estimated (lca.yaml emission_exclusions).
Cross-check: 1.68 t MEG per t ethylene, inside the 1.53-1.70 t/t that Shell states for
conventional plants (SHELL, vendor claim, cross-check only).
Core issue met: with a `selectivity:` block on both reactors, `cheme validate` reported that the
second reactor's reactions form nothing. In chemeascode/domains/process/model.py
`_reactor_rules`, the selectivity check overwrites the dict `declared` (reaction id -> reaction)
with a list, so every later step sees no reactions. Work-around: R-101 takes per-reaction
conversions of its key (process/reactions.yaml), R-401 keeps `selectivity:`. To report to core.

## D-007 Thermodynamic and reaction model basis; gated steps (2026-10-28)
Decision: no property package and no simulation at this stage. The reactors are conversion
models (R-101: sourced-range conversion and selectivity; R-401: full conversion with the
modelled split), not kinetics. Reaction heats: EO formation -105 kJ/mol and total combustion
-1323 kJ/mol of ethylene (gas, BREF 7.2.1.1.1); hydration -95 kJ/mol per step ASSUMED (from
standard formation enthalpies recalled, to be checked against a sourced table). Normal boiling
points in materials.yaml are rounded values to be checked.
Reason: the loop gas (CH4-C2H4-O2-Ar-CO2 with EO) needs an equation of state with qualified
binary parameters; the EO-water-glycol liquids are strongly non-ideal (activity-coefficient
model with sourced NRTL/UNIQUAC pairs). Core's benchmarked packages cover air and syngas
mixtures only; the polar/activity-coefficient benchmark and liquid-reactor energy verification
are open, so `cheme process props` and `cheme process
simulate` cannot qualify these streams. Gated steps: (1) stream enthalpies and energy closure
of blocks and steps; (2) a predictive simulation of the absorber, strippers, evaporators and
glycol columns (DWSIM with a recorded method selection); (3) R-101 energy balance from the
simulator (DWSIM also refuses R-101 as written: one conversion reactor with four energy streams,
`cheme maturity`).

## D-008 Energy estimate and steam integration (2026-10-28)
Decision: duties are a lumped estimate in scripts/eg_balance.py, all ASSUMED (gas cp
40 kJ/(kmol K); liquid cp water 4.18, EO 2.0, MEG 2.4 kJ/(kg K); heat of mixing neglected).
- EO reactor and E-101 (revised after review 2026-10-28 #1): the E-101 feed/effluent exchanger
  heats the mixed feed gas from 333 to 483 K with the reactor effluent (64.5 MW, step E100 and
  energy stream Q24; effluent 523 to 371 K); the trim cooler takes the effluent to 313 K
  (24.8 MW to cooling water). Of the R-101 reaction heat (83.5 MW), 17.2 MW heats the gas from
  483 to 523 K across the reactor; the rest, **66.3 MW (about 101 t/h of 2800 kPa(a) steam)**,
  is raised on the shell. The first estimate (83.5 MW raised, feed at 333 K) held only for an
  isothermal reactor and left the feed heating unsupplied.
- R-101 steam is used inside the plant: EO stripper 36.7 MW, CO2 regenerator 11.5 MW at
  3.0 GJ/t CO2, and the first evaporator effect with the rest, 18.2 MW.
- Glycol reactor feed (revised after review #2): the mixed feed is heated from 384 to 423 K in
  E-401 with **MP steam, 15.2 MW** (Q23). MP steam is the conservative choice. A feed/effluent
  exchanger on the 478 K reactor effluent, or vapour from the first effect, could serve it, but
  the effluent heat above the evaporator temperature is already credited to the evaporators
  (the hydration heat, below), so using it here as well would count it twice.
- MP steam imported for the rest: first evaporator effect top-up 4.6 MW, glycol feed heater
  15.2 MW, MEG column 25.6 MW, drying column 7.6 MW, DEG 1.9 MW, TEG 0.06 MW:
  **54.9 MW = 3.95 GJ/t MEG (1.10 kWh/kg)**, 2.4 times the first estimate (22.5 MW,
  1.62 GJ/t).
- Evaporator economy 3.2 (four effects) with the hydration heat (23.4 MW) credited; reflux
  ratios 0.3 (drying), 1.2 (MEG: ASSUMED; 1.7 times the DWSIM NRTL minimum and about 5 times a vapour-pressure estimate of the minimum, see D-013; measured MEG/DEG VLE gives a minimum of about 0.2-0.3, D-014), 2.0 (DEG, TEG); latent heats MEG 52, DEG 57, TEG 61 kJ/mol. Power 6.76 MW = 0.135 kWh/kg MEG: recycle
compressor 4.36 MW (1950 -> 2200 kPa(a), isentropic 0.75), lean absorbent pump 1.0 MW, glycol
feed pump 0.4 MW, auxiliaries 20 kWh/t MEG. Cooling water 170.9 MW = 3.42 kWh/kg MEG (the last
evaporator effect and the lean absorbent cooler dominate; the last-effect vapour is not used as
LP steam, a heat-integration opportunity the BREF names, 7.2.2.5).
Reason: no open per-tonne utility data found (BREF 7.3.4 declines to give energy ranges); a
transparent first estimate is better than none. BREF 7.3.4 confirms the qualitative picture:
the EO section is a net steam producer, the EG section a net consumer, the balance depends on
selectivity. Expected accuracy is poor (+/-50 %); the steam import is the difference of two
large numbers and the most uncertain LCI exchange (see the selectivity sensitivity in D-005:
2.6-4.1 GJ/t MEG).

Update 2026-12-16 (D-013): the column reboiler duties are now DWSIM values (drying 9.0, MEG 26.7,
DEG 2.0 MW; the feed heater E-401, the evaporator and the TEG column stay as above). The MP steam
import is **57.5 MW = 4.14 GJ/t MEG (1.150 kWh/kg MEG)**, cooling water 177.9 MW (3.56 kWh/kg
MEG, with the new product coolers of 3.7 MW), power 6.77 MW. Figures quoted above (54.9 MW,
3.95 GJ/t, 170.9 MW) are the earlier hand estimate; lca/ carries the new ones.

## D-009 Lists (2026-10-28)
Decision: the equipment list carries the 17 PFD items (E-401 added after review 2026-10-28 #2)
with service and the balance values in
the notes; no line or instrument list entries (no P&ID at this stage). Several parallel EO
reactors and evaporator effects are listed as one item each.

## D-010 Preliminary gate-to-gate LCI (2026-10-28)
Decision: lca/lca.yaml maps every terminal of the flowsheet: feeds (ethylene, oxygen, methane,
demineralised water), utilities (MP steam heat, electricity, cooling water), wastes (heavy
glycols to incineration, purge to combustion with energy recovery, bleed to biological
treatment) and the CO2 vent as emissions (CO2 fossil, CH4, C2H4); every background is declared
`missing:` with the activity it should connect to (a gap, never 0). Mass allocation between
MEG, DEG and TEG (MEG share 92.0 %), with the deviation from the price hierarchy declared (no
open glycol prices). Functional unit 1 kg MEG at the gate.
Consumables (revised after review 2026-10-28 #4, which found them excluded only in a comment):
the silver EO catalyst is counted as a consumable (`consumables: eo-catalyst`, 0.2 kg/t EO
ASSUMED inside the BREF 7.3.6.3 range of 0.12-0.8 kg/t EO, 62.6 t/a, 0.16 g/kg MEG; 15 wt% Ag
ASSUMED) with no background (a gap) and its disposal to silver recovery. A precious-metal
catalyst is never cut. The potassium carbonate make-up and the organochlorine moderator are
declared `cutoff:` entries with their reason. Their amounts are not known, so the 1 % rule
reports them as unchecked (`cheme.lca-cutoff-unchecked`). All three now reach the dataset's
limitations. Consequence: core takes no composition for a consumable from lca.yaml, so the
element and carbon-origin balances now report "not assessable" (they closed without the
catalyst). Counting the catalyst is the more honest choice; the balance check comes back once
core accepts a consumable composition (to report to core with D-006's item).
Result (cheme assess lca --inventory --write, --coverage), after the energy revision of D-008:
mass balance closed, element and carbon-origin balances not assessable (above); 12 gaps;
direct emissions only: 0.264 kg CO2-eq per kg MEG (mass-allocated; CO2 0.253, CH4 0.00036 kg);
ethylene has no GWP100 factor (a gap of the method). Unallocated per kg MEG: ethylene 0.596
kg, oxygen 0.591 kg, methane 0.010 kg, water 0.230 kg, MP steam 1.098 kWh (3.95 GJ/t; was
0.449 kWh before review #1/#2), power 0.135 kWh, cooling 3.42 kWh, silver catalyst 0.00016 kg;
DEG 0.0834 kg and TEG 0.0036 kg co-products; purge 0.0256 kg (about 2.2 kg CO2/kg when burnt,
corrected from 2.7 after review #5), CO2 vent 0.283 kg (CO2 0.275 kg), bleed 0.0305 kg, heavies
0.00029 kg.
Atlas build (scripts/build_lci.py --strict): no error for this process, 6 gaps reported
(ethylene, oxygen, methane, heavies, purge, C2H4 emission); lca/mappings.yaml only re-units the
steam exchange (`use: steam-heat`, as soda-ash-1).

Update 2026-12-16 (D-013): the inventory per kg MEG (unallocated) is now MP steam 1.150 kWh
(was 1.098), cooling water 3.56 kWh (was 3.42), power 0.135 kWh; the allocated climate figure
changes only in the sixth digit (direct emissions are unchanged). Every other figure above is as
written.

## D-011 Open library items (2026-10-28)
Missing in chemicals/chemicals.yaml (for the consolidated PR): ethylene, ethylene-oxide,
ethylene-glycol (MEG, with a fibre-grade grade), diethylene-glycol, triethylene-glycol, and
possibly ethane, potassium-carbonate and a glycol heavies mixture. Missing in lci/mappings.yaml
technosphere: ethylene, the glycols as products, treatment of the glycol heavies residue,
combustion of a hydrocarbon purge gas; biosphere: ethylene to air (C2H4, fossil). Core: the
`_reactor_rules` selectivity bug (D-006); a consumable composition in lca.yaml for the element
balance (D-010).

Update 2026-12-17 (D-014): ethylene, ethylene-oxide, ethylene-glycol, diethylene-glycol and
triethylene-glycol are now in chemicals/chemicals.yaml (process.yaml chemistry uses the glycol
entries); feed:ETH is linked to ethylene-1 in lca/mappings.yaml, the heavies to hazardous-waste
incineration and the purge to energy recovery (cut off), and C2H4 to air is mapped as an
elementary flow. The core items are not re-checked here.

## D-012 Review responses: concept gate scope and maturity claim (2026-10-28)
Decision (review 2026-10-28-pfd-lci-review #6, #8):
- The concept gate `layout-plot-plan` is marked `applies: false` in checks/checks.yaml with
  this reason: the layout is out of scope of the case (D-001), so no plot plan is planned. The
  concept stage can now pass `cheme check` on the gates that apply.
- The warning `cheme.maturity-claim-exceeds` (process.yaml `maturity: concept` while `cheme
  maturity` reaches no calculation level) is accepted. Concept is the lowest value the manifest
  schema allows; the evidence gap is stated in process.yaml `validation.notes`. Raising the
  level to "sourced" would need the feed flows given with a source, but they are the output of
  our own balance on assumed parameters, and calling them "given" would misstate them. To be
  named in the consolidated PR.
Reason: both are scope facts, not design defects; recording them keeps the gates and the claim
honest.

## D-013 DWSIM as primary simulator for the purification columns (2026-12-16)
Decision: the three first columns of the glycol section are simulated with DWSIM 9.0.5 through
`cheme process simulate` (ADR 0110, 0113), property package **NRTL with an ideal-gas vapour**
(selection recorded in process/simulation.yaml `method_selection`). It replaces D-007's "no
simulation" for these units only; the rest of D-007 stands. Primary simulator: DWSIM, for
reproducibility without a licence (ADR 0113); there is no Aspen cross-check of this plant.
- **Simulated**: drying column C501, MEG column C601, DEG column C602 (Fenske-Underwood-Gilliland
  shortcuts, keys from D-002 and D-005, reflux ratios as in D-008), and the new product coolers
  and pumps E-601/P-601 (MEG) and E-602/P-602 (DEG). Converged, no tears; plant energy closure ok.
- **Excluded, on the hand balance (assumed)**: the EO section (loop gas has no benchmarked
  package); the glycol feed mixer, heater and reactor M401, E401, R401; the four-effect
  evaporator EV501; the water collection and bleed M501, SP501; the TEG column C603.
  Reasons. R401/E401/M401: a first run gave a feed heater duty of 21.9 MW against the hand 15.2 MW,
  an implied mean heat capacity of 4.9 kJ/(kg K) against the 4.1-4.3 expected, probably DWSIM's
  liquid enthalpy of EO far above its boiling point; it was not isolated against another source,
  so these units and their steam are not published from DWSIM (R401 also stays a selectivity
  reactor, so the chemistry declaration is unchanged). EV501: three energy streams (DWSIM
  allows one per unit) and a four-effect vapour loss that one flash cannot show (a flash at 30 kPa
  and 360 K gave 5 wt% MEG in the condensate against the hand 0.1 wt%). M501/SP501: the recycle
  is pumped inside the lumped P-401, so the loop would not close in DWSIM. C603: the shortcut
  leaves its 15 kg/h residue 0.5 % off a mole sum of 1 (cheme limit 0.1 %). The balance tolerance
  stays 1 kg/h (a 2 kg/h trial for the TTEG rounding was reverted; with R401 on the hand
  balance there is no such residue).
- **Why NRTL** (thermodynamic-model-selection): polar non-electrolyte, no association, no
  liquid-liquid split, vapour-liquid units at 0.1-0.25 bar(a) with interaction parameters
  assumed available -> activity-coefficient model with ideal vapour. Binary parameters (checked
  2026-12-16 in the ChemSep tables of thermo 0.6.1, the database DWSIM's own sets derive from;
  DWSIM's embedded copy was not opened): for both NRTL and UNIQUAC only water/DEG is sourced;
  **water/MEG, water/TEG, MEG/DEG, MEG/TEG and DEG/TEG are missing from those tables.** DWSIM
  does not then use zero: it prints `Estimated NRTL IP set for ...` and **estimates a parameter
  set** (A12/A21 in cal/mol, alpha 0.2): water/MEG -1100.9/1540.2, water/TEG -2000/-2000 (both
  at what looks like a clamp), MEG/DEG 429.1/347.6, DEG/TEG 2.45/843.7 (found 2026-12-16 by
  running DWSIM's property package directly in the image; MEG/TEG and the TTEG pairs print no
  estimate line). The estimation method was not read. Core's NRTL
  benchmark covers ethanol-water only (`sim-method-unbenchmarked`).
- **Package sensitivity and the UNIQUAC run, read before using any stage count or reflux**: the
  minimum reflux of C-601 is 0.69 in DWSIM with NRTL and 1.88 with UNIQUAC. Tested 2026-12-16,
  the 1.88 is **not a second opinion**: the governing MEG/DEG pair has no fitted parameter in
  either model, so the two answers differ by how DWSIM estimates a missing pair (the UNIQUAC
  estimate was not printed or inspected), not by two fits of data. Against vapour pressures
  (`chemicals`; MEG gives 9.6 kPa at 405 K, matching the 10 kPa condenser state) the ratio
  MEG/DEG is 6.1 at 405 K, 5.2 at 430 K and 4.5 at 457 K. An Underwood estimate with these
  ratios, Raoult's law and a saturated liquid feed gives a minimum reflux of **0.20-0.29**.
  **Resolved 2026-12-16 (pure-component query of DWSIM, pythonnet in the image,
  `AUX_PVAPi` of the NRTL package):** DWSIM's saturation pressures agree with `chemicals`: MEG
  9.69, 18.04, 31.89, 67.75 kPa at 405.15, 420.15, 435.15, 457.15 K against 9.55-9.78, 17.6-18.1,
  31.0-31.9, 66.3-67.6 kPa from the six correlations of `chemicals` (spread about 2 %); DEG
  1.476, 3.080, 6.039, 14.66 kPa against the only `chemicals` method (Landolt) 1.583, 3.258,
  6.277, 14.84 kPa (DWSIM 7, 5, 4 and 1 % lower). The pure-component curves are therefore not
  the cause, and neither is the shortcut: DWSIM's keys match simulation.yaml and its Fenske
  and Underwood outputs agree (relative volatility about 2.5). The cause is the **estimated
  MEG/DEG NRTL set**: with 429.1/347.6 cal/mol and alpha 0.2 the infinite-dilution activity
  coefficients of DEG in MEG and MEG in DEG are about 2.5 (405 K) to 2.3 (457 K), which cuts
  the vapour-pressure ratio of 5 to the observed 2.5. Two homologous glycols are expected near
  ideal, so this positive deviation is an artefact of the estimation, not data. Consequences:
  DWSIM's minimum reflux (0.69), minimum stages and the stage counts of the MEG column are too
  pessimistic; the 0.20-0.29 estimate (itself ideal-solution, unmeasured) is the better
  indication; the water/MEG and water/TEG sets (drying column; clamped at -2000/-2000) and the
  DEG/TEG set (C-602) are estimates of unknown quality too, and no MEG/DEG or glycol-water VLE
  was fitted. DWSIM estimating missing NRTL pairs and printing it only to the worker's output is a
  property of the package that applies to every process using it with pairs missing from the
  ChemSep data (not tested outside this plant). The earlier UNIQUAC figures (C-601 42.6 MW at reflux 2.44, plant steam 75.0 MW)
  are withdrawn as an exposure; they are only the result of an estimated model. C-602
  did not converge under UNIQUAC. The published column duties rest on the ASSUMED refluxes, not on
  the package: C-601's 26.7 MW is (1 + 1.2) times its distillate; the property data point to a
  lower requirement, not a higher one. Stage counts (26.5, 31.4, 11.2) are Gilliland estimates
  at the assumed refluxes and are not design data; the duties are the plant's current
  calculated, unreviewed values (what lca/ publishes).
  **Confirmed by D-014 (2026-12-17)**: measured MEG/DEG VLE (Yang et al. 2014, J. Chem.
  Eng. Data 59, 1273; ThermoML) gives relative volatilities of 4.4-5.9 at 10 kPa and a C-601
  minimum reflux of about 0.2-0.3, so the vapour-pressure estimate above holds; D-014 also
  withdraws the 75.0 MW and states the net direction of the published 57.5 MW (E-401 open).
- **Product states**: the columns deliver MEG at 404.9 K, 10 kPa(a) and DEG at 418.6 K, 3 kPa(a).
  The earlier hand streams (313 K, 300 kPa) had no cooler or pump behind them and 3.7 MW of
  cooling was unbooked. E-601, P-601, E-602, P-602 are now steps (streams S40-S43, energy Q25-Q28);
  S32 and S34 are the pump outlets, 313.2 K, 300 kPa(a), calculated.
- **Q12 (auxiliary power)**, 1000 kW, is the lumped power of carbonate and column pumps, vacuum
  pumps and fans (D-008). It had been on C601; DWSIM allows one energy stream per column duty, so
  it now has its own step P600 (class Pumping, block PUR, power port only, excluded from the DWSIM
  run). Value unchanged; no flow passes through P600, so it is a bookkeeping step for a lumped
  load, not an equipment item.
- **R401 energy mode**: `R401: {mode: adiabatic}` stays in process/simulation.yaml although R401
  is excluded from the run, because core's balance and `cheme assess lca --check` read it
  (without it: `cheme.boundary-utility-unassigned [R401]` and an incomplete-boundary banner).
- **The simulated product compositions are not a product specification.** The column keys fix
  the split, and C601's `heavy_key_in_distillate` 0.00035 is the 0.06 wt% DEG of the D-002 grade;
  the published S32 fractions (H2O 0.0004, MEG 0.9990, DEG 0.0006) therefore restate the assumed
  grade and are not evidence that the design achieves it. Values below about 1e-6 mole fraction
  in any simulated stream (TEG 5.7e-20, TTEG 5.4e-34, H2O 1.9e-26 in S32 and the like) are
  numerical floor values of the splits, not trace analyses, and carry no information.
- **Results against the hand balance, classified (ADR 0113)** (hand -> DWSIM; "critical" =
  sized or costed from the value):

| quantity | hand | DWSIM | source class | critical unit | status |
|---|---|---|---|---|---|
| C-501 reboiler | 7.60 MW | 8.96 MW | model choice (constant latent heat and assumed reflux against shortcut with NRTL enthalpies) | yes (C-501) | open, DWSIM kept as the demanding value |
| C-601 reboiler / condenser | 25.57 / 25.57 MW | 26.71 / 27.55 MW | model choice | yes (C-601, largest steam user) | open |
| C-602 reboiler / condenser | 1.86 / 1.86 MW | 1.98 / 2.09 MW | model choice | no (2 % of the steam) | recorded |
| C-601 minimum reflux, NRTL / UNIQUAC | n/a | 0.69 / 1.88 (vapour-pressure estimate 0.20-0.29) | property data (missing MEG/DEG pair in both models; UNIQUAC not a second opinion) | yes (stages and duty of C-601) | **open, not an upward exposure**: the vapour-pressure check favours the low value, so reflux 1.2 and the duty 26.7 MW are conservative; measured MEG/DEG VLE (Yang et al. 2014, D-014) gives about 0.2-0.3 |
| bottoms temperatures S29 / S33 / S35 | 433.2 / 443.2 / 463.2 K | 428.5 / 457.3 / 460.5 K | property data (vapour pressures, activity coefficients) | no | recorded |
| product coolers E-601 / E-602 | 0 (not booked) | 3.44 / 0.29 MW | missing unit, not physics | yes (E-601 3.4 MW) | closed by the new steps |
| MEG product flow | 50 000 kg/h | 49 999 kg/h | convention (keys fix the split) | no | closed |
| E-401 duty | 15.2 MW | 21.9 MW (not published) | property data (liquid enthalpy of EO-water) | yes (E-401, 15-22 MW of steam) | **open**; hand value kept |

  MP steam import 54.9 -> 57.5 MW (3.95 -> 4.14 GJ/t MEG). That value contains the one open
  property-data difference above only through the column duties; E-401, the evaporator and the
  TEG column are the hand estimate. The plant cannot be called final while the two open
  critical-unit differences stand.
- **Known weak spots**: shortcut columns leave small mole sums off 1 (up to 2.5e-4 (S35, DEG column bottoms); warnings
  `pydexpi_composition_fractions` in BFD/PFD); core does not verify NRTL's enthalpy reference
  (reactor energy closure unsupported, moot while R401 is excluded); stage counts are Gilliland
  estimates; column reflux ratios are D-008's assumptions.

## D-014 Steam figure kept, stale texts, EO section kept in place (2026-12-17)
Issue #1895 (from the Port of Rotterdam comparison, #1887) raised four points.

1. **The LCI's MP steam stays at 57.5 MW = 4.14 GJ/t MEG** (1.150 kWh/kg MEG unallocated,
   1.058 kWh/kg mass-allocated in lca/inventory.csv). The issue asked whether it should move to
   the 75.0 MW (5.40 GJ/t) of D-013's UNIQUAC run of C-601 at reflux 2.44. It should not: that run
   is not a second opinion, because the MEG/DEG pair that governs the split has no fitted parameter
   in DWSIM's NRTL or UNIQUAC set (DWSIM estimates a missing pair; found 2026-12-16 in the ChemSep
   tables its sets derive from, recorded in D-013 by PR #1881). This decision does not rest on
   that work; D-013's UNIQUAC paragraph and table row and D-008's reflux note point here.
   Checked here, independently (calculated):
   - Vapour pressures (`thermo`, Raoult's law): MEG/DEG relative volatility 6.1 at 405 K, 5.2 at
     430 K and 4.5 at 457 K.
   - Measured isobaric MEG + DEG VLE (Yang, Sun, Qin, Feng, Zhang and Feng 2014, J. Chem. Eng.
     Data 59, 1273-1280, doi:10.1021/je401020e; open in NIST TRC's ThermoML archive): the
     relative volatility we calculate from its x-y points is 4.4 to 5.9 at 10 kPa, C-601's
     condenser pressure (one point near pure MEG gives 8.0, where the value turns on the third
     decimal of y), 4.2 to 5.2 at 20 kPa and 4.0 to 4.5 at 40 kPa. The pair is close to ideal,
     and the vapour-pressure estimate is confirmed.
   - Binary Underwood for a saturated liquid feed with S29's glycols (MEG 0.952 mol in the
     glycols) and a distillate of 0.99965 MEG: minimum reflux 0.20-0.29 at the vapour-pressure
     ratios, 0.21-0.30 at the measured 10 kPa ones.
   The assumed reflux 1.2 (D-008) is 4 to 6 times that minimum, so the published C-601 duty
   (26.7 MW) is conservative, not short. That is shown for the C-601 term only, not for the
   plant figure. As an indication (not published): at 1.3 times the minimum (reflux about 0.38)
   the boil-up scales by (1 + 0.38)/(1 + 1.2) and C-601 would need about 16.7 MW (-10 MW), the
   plant about 47.5 MW (3.4 GJ/t MEG) on that term alone. E-401 is open the other way (D-013):
   15.2 MW in the hand balance (published) against 21.9 MW in a first DWSIM run (unverified; its
   implied heat capacity of 4.9 kJ/(kg K) looks high), up to +6.7 MW. With both terms moved the
   plant would need about 54.2 MW (3.9 GJ/t); with C-601 kept at reflux 1.2 and E-401 at the
   DWSIM value, about 64.2 MW (4.6 GJ/t). So the published 57.5 MW is not shown to be
   conservative while E-401 is open; its net direction is not settled. lca/lca.yaml's feed:MPS
   says so. The reflux stays ASSUMED at 1.2 as a design choice (the measured VLE confirms it is
   conservative); stage counts still need the water-glycol pairs, which have no measured fit
   here. No inventory value changes.
2. **process.yaml** `validation.notes` said the steam import "is 3.95 GJ/t MEG"; that was the hand
   estimate after the 2026-10-28 review (D-008). It now states 4.14 GJ/t (D-013) with the history.
   The 3.95 in D-005's sensitivity table and in D-008's first part are the hand estimate of that
   date, as D-008's update says; the sensitivity was not rerun with the DWSIM columns.
3. **feed:ETH** in lca/lca.yaml (and so lca/inventory.csv and lca/dataset.yaml) said there was no
   olefins process in the library; lca/mappings.yaml has linked it to ethylene-1's
   product:ETHYLENE since the mapping step of 2026-11-01. The text now names that link, as
   ethylene-dichloride-1 and lldpe-1 do. feed:OXY had the same stale "no background linked yet"
   against its asu-1 link and is corrected with it, and so are the other exchanges the Atlas
   build links (checked in a build of 2026-12-18): feed:MET (natural gas by mass), feed:PW
   (demineralised water market), feed:POWER (electricity, medium voltage), feed:MPS (heat from
   steam), product:CW (cooling-water service), product:WW (waste water treatment), product:HVY
   (hazardous-waste incineration), product:PURGE (cut off at energy recovery) and the silver
   catalyst (a screening proxy); the lca.yaml and lca/mappings.yaml headers say so. Each stays
   `missing:` for the cheme factors run, which connects no background.
   process/design-basis.yaml's ethylene feed and D-003 are updated, and D-011's missing
   registry entries and mappings have an update line. D-010's "6 gaps (ethylene, oxygen, ...)"
   and "mappings.yaml only re-units the steam" describe the state before that mapping step (as
   lca/mappings.yaml notes).
4. **EO section: kept in this entry, not taken from ethylene-oxide-1.** Reasons:
   - The plant is glycols-only (D-001): the stripper overhead (85 wt% EO, water) goes straight to
     hydration. ethylene-oxide-1 makes 99.998 wt% EO with an EO column, chilled storage and its
     own crude-glycol bleed; linking its product:EOP would charge MEG with a purification,
     refrigeration and storage this plant does not have, and with its bleed's glycols.
   - The two sections share heat: R-101's 66.3 MW of steam serves the EO stripper, the
     carbonate regenerator and the first evaporator effect (D-008). With EO bought in, that
     steam would sit in another dataset and this plant's import would rise by about the 18.2 MW
     now credited to the evaporator; a purchased-EO case needs its own energy balance.
   - ethylene-oxide-1's stripper and its steam import are under revision on this date (its
     D-014; issue #1894); a link would carry whatever that entry's steam balance is into MEG.
   - Removing the EO section is a rebuild of the flowsheet, the balance script, the BFD/PFD and
     the DWSIM inputs, not a small change.
   Drift is held by a comparison instead (both ASSUME 9 % per pass and 85 % selectivity, inside
   BREF LVOC 2017 7.2.1.1.1's 8-10 % and 75-90 %). Basis: per kg EO formed in R-101, this entry's
   extent 887.7 kmol/h = 39.1 t/h, ethylene-oxide-1's 458.6 kmol/h = 20.2 t/h (its D-004; its
   product is 20.0 t/h, about 1 % less after its hydrolysis and bleed, so a per-kg-product basis
   would show a 1 % gap that is not drift); flows from the two lca/inventory.csv files, this entry
   first: ethylene 0.762 against 0.762 kg; oxygen 0.755 against 0.753 kg; methane make-up 0.0129
   against 0.0144 kg; CO2 vented 0.351 against 0.348 kg; purge 0.0328 against 0.0350 kg; R-101
   reaction heat 7.7 against 7.7 GJ/t EO; steam raised on R-101 6.1 against 4.8 GJ/t EO
   (different feed temperatures, 483 against 473 K, and outlet, 523 against 530 K); C2H4 and
   CH4 vented 0.50 and 0.50 against 1.06 and 0.64 g/kg; silver catalyst 0.20 against 0.30 g/kg
   (both inside BREF 7.3.6.3's 0.12-0.8 kg/t EO); ethyl chloride moderator a cut-off here, 0.20
   g/kg there (calculated). Ethylene, oxygen and CO2 agree within 0.9 %, the purge within 7 %
   (6.4 % of ethylene-oxide-1's value, 6.8 % of this entry's) and the methane make-up within
   13 % (10.9 % and 12.3 %); the differences that remain are recorded assumptions of each
   entry, not errors. When either
   entry changes its EO section, rerun this comparison. A glycols plant fed with purchased
   high-purity EO would be a separate entry (ethylene-glycol-2), not a change of this one.
Rejected: moving the LCI to 75.0 MW (point 1); linking ethylene-oxide-1 for the EO (point 4).

## D-015 C-501, C-601 and C-602 stay shortcut columns in DWSIM, which does not converge them; the rigorous design is RADFRAC in Aspen (D-016) (2026-12-19)

ADR 0118 and 0119, process-library tracker #1963: `cheme process rigorous-spec` seeded the three columns from the shortcut run of D-013 (C-501: 14 stages, feed stage 13, reflux 0.3, bottoms 846.728 kmol/h; C-601: 31 / 15 / 1.2, bottoms 40.592 kmol/h; C-602: 36 / 16 / 2.0, bottoms 1.28054 kmol/h). The rigorous column converges for none of them in DWSIM's `DistillationColumn`. Each was tried with the others kept as shortcut columns; the pressures are D-005's (20 / 25, 10 / 15 and 3 / 5 kPa(a)) and no purity was relaxed.

- **C-501** (water against the glycols), 10 set-ups (stages / feed stage / reflux): 14 / 13 / 0.3 (the seed), 14 / 13 / 1, 12 / 3 / 1, 10 / 9 / 0.5, 8 / 4 / 0.3, 20 / 10 / 0.5, 30 / 20 / 2, 40 / 10 / 1, 16 / 14 / 3 reach the maximum number of iterations; 20 / 15 / 1 fails "mass balance for Water" (relative error 0.20 %, tolerance 0.1 %).
- **C-601** (MEG against DEG), 11 set-ups: the seed 31 / 15 / 1.2, 40 / 20 / 2, 31 / 15 / 3, 25 / 12 / 1.5 and 50 / 25 / 1.5 fail "mass balance for Diethylene glycol" (0.31 to 0.45 %); 20 / 10 / 1.2 reaches the maximum iterations. The bottoms flow is the lever: at 41.0 kmol/h (31 / 15 / 1.2) the column converges but misses MEG in the bottoms (0.0084 against D-005's 0.0035), at 40.7 it fails DEG's balance (0.16 %), at 40.5 and 40.2 it reaches the maximum iterations, and at 40.6 (40 / 20 / 2) it fails again (0.41 %). The window that holds both keys is closed by the balance error: the mode of core#591.
- **C-602** (DEG against TEG), 8 set-ups: the seed 36 / 16 / 2 and 45 / 20 / 3 reach the maximum iterations; 36 / 16 / 2 with the bottoms flow at 1.25 reaches the maximum iterations too; at 1.3, 1.35 and 1.5 kmol/h (and 45 / 20 / 3 at 1.35, 25 / 12 / 2.5 at 1.4) it fails "mass balance for Triethylene glycol" (0.22 to 0.43 %). The bottoms are 2.6 % of the feed's mole flow.

The three columns therefore stay shortcut columns in `process/simulation.yaml`, unchanged (D-013). **The rigorous design is now in Aspen RADFRAC (D-016, ADR 0119)**, from a hand-edited model that works around core#580 (DSTWU with NRTL gives a negative minimum number of stages for the MEG / DEG pair, and the design-spec loops do not converge): C-501 with 20 stages, C-601 with 16 and C-602 with 14, all meeting the key fractions. The duties of D-013 (C-501 reboiler 8 959 kW and condenser 8 668 kW, C-601 26 714 and 27 552 kW, C-602 1 975 and 2 090 kW) stay the DWSIM values of the shortcut columns, which ADR 0118 treats as screening values; D-016 gives the RADFRAC duties and the more demanding value for sizing.

## D-016 C-501, C-601 and C-602 rigorous in Aspen RADFRAC; the Aspen Plus model of the simulated part (2026-12-19)

**Columns (ADR 0118, 0119).** DWSIM keeps the shortcut columns of D-013 (D-015: its rigorous column converges for none of the three); Aspen RADFRAC holds the rigorous design, with D-005's pressures, D-008's reflux ratios (kept: 0.3, 1.2, 2.0) and the key fractions of the plant as targets. Total condensers, as in the shortcut. The columns are in series with no recycle (the loop is open in the model, D-013), so the bottoms flow of each is varied (SPEC/VARY) until the bottoms hold the key, and the other key is checked. All keys are met, none relaxed.
- **C-501 (water against the glycols): 20 stages, feed stage 15, reflux ratio 0.3, 20 / 25 kPa(a).** Key: 0.0013 water in the glycols S29 (met, the specification); MEG in the water S28 1e-5 allowed, 1e-20 found. Trials (stages / feed stage, bottoms varied): 14 / 13 (the seed) holds the water key only with 0.37 MEG in the water, 15 / 13 gives 0.08, 16 / 13 gives 3e-17, so 20 / 15 is taken (+25 % on the first count that works; below it the split falls off a cliff). Top 333.2 K, bottom 428.7 K, bottoms 0.2352 kmol/s (847 kmol/h, as the seed). **Condenser 8 157 kW, reboiler 8 538 kW** (shortcut: 8 668 and 8 959 kW, -5.9 % and -4.7 %).
- **C-601 (MEG against DEG): 16 stages, feed stage 8, reflux ratio 1.2, 10 / 15 kPa(a).** Key: 0.0035 MEG in the bottoms S33 (met, the specification); DEG in the MEG product S40 3.5e-4 allowed, 2.8e-6 found. Trials: 8 / 4 gives 1.1e-2, 10 / 5 gives 6.1e-4, 12 / 6 gives 5.7e-5, 16 / 8 is taken (+33 % on the first count that works); the seed 31 / 15 gives 5.8e-10. Top 404.7 K, bottom 457.0 K. **Condenser 29 078 kW, reboiler 28 186 kW** (shortcut: 27 552 and 26 714 kW, +5.5 % and +5.5 %).
- **C-602 (DEG against TEG): 14 stages, feed stage 7, reflux ratio 2.0, 3 / 5 kPa(a).** Key: 0.0153 DEG in the bottoms S35 (met, the specification); TEG in the DEG product S42 1.4e-3 allowed, 2.0e-5 found. Trials: 10 / 5 gives 8.4e-4 (also inside the limit), 14 / 7 gives 2.2e-5 and is taken (+40 % on the first count that works); the seed 36 / 16 gives 1.3e-9. Top 418.0 K, bottom 461.3 K. **Condenser 2 253 kW, reboiler 2 135 kW** (shortcut: 2 090 and 1 975 kW, +7.8 % and +8.1 %).
Everything converges with no error and no warning, in the batch engine and in the COM run (the SPEC/VARY of a column in series converges in both; only inside a recycle is a pinned flow needed).

**The Aspen Plus model (new).** `process/aspen/ethylene-glycol-1.inp` and `.bkp` (user name removed), the mapping `process/simulation.aspen-plus.yaml`, the record `process/simulation-run.aspen-plus.json` and `.md` (ADR 0110). `cheme process aspen-input` now writes a draft (the three columns as DSTWU with two design specs each, which core#580 shows not to converge: negative minimum stage count for MEG / DEG with NRTL) and the draft was edited by hand: the columns as RADFRAC from the start. The model is the simulated part of D-013: C-501, C-601, C-602, the product coolers E-601 and E-602 and the pumps P-601 and P-602 (DWSIM's `exclude` list is kept: the EO section, R-401, EV-501, M-501, C-603). Property method NRTL as in DWSIM (D-013). Sources:
- **Compounds**, each checked with a one-component flash at 101.325 kPa against materials.yaml: MEG `C2H6O2` 470.4 K (470.5 K), DEG `C4H10O3` 518.1 K (518.0 K), TEG `C6H14O4` 561.5 K (560.5 K), TTEG `C8H18O5` 602.5 K (601.0 K), EO `C2H4O-2` 283.5 K, water 373.2 K; the formulas of the glycols are the databank's glycols, not isomers.
- **Binary parameters, not DWSIM's.** DWSIM estimates its NRTL sets for water/MEG, water/TEG, MEG/DEG and DEG/TEG (D-013) and its MEG/DEG set gives activity coefficients near 2.4, which halves the relative volatility and is why its shortcut columns need 31 and 36 stages. In Aspen the databank `VLE-IG` holds sets for water/MEG and water/DEG (activity coefficients 0.97 to 1.0, near ideal) and for MEG/DEG and DEG/TEG, whose gamma are 0.65 to 1.46 and not even monotonic in temperature (a value of the databank we do not trust for near-ideal homologous glycols); the pairs with TEG and TTEG have none. **The model uses the databank's water/MEG and water/DEG parameters **as the batch engine retrieves them** (read with `PROPERTY-REP PARAMS` from a scratch copy that has `VLE-IG` added to its databanks, 2026-12-20) and written into the input, and treats all glycol/glycol pairs as ideal (gamma 1).** They are written out because the COM run does not retrieve the databank's parameters (it ran with zero parameters there: the same finding as for dimethyl-ether-1). This is an engineering choice (ASSUMED): the real MEG/DEG pair is near ideal, which the ideal choice reproduces and DWSIM's estimate does not. a(H2O,MEG) = 0.3479, a(MEG,H2O) = -0.0567, b = 34.8234 and -147.137 K, c = 0.3, valid 303.55 to 469.85 K; a(H2O,DEG) = a(DEG,H2O) = 0, b = 241.989 and -226.383 K, c = 0.3, valid 375 to 432.5 K. The first version of this model had the same pairs refitted to Aspen's activity coefficients (330 to 480 K, a = 0.3474, -0.0564, -0.5176 and 0.5717, b = 35.15, -147.30, 278.38 and -322.38 K, c = 0.3007 and 0.1783); replacing the fit by the retrieved values changed nothing at the recorded precision (batch engine: one temperature, S29, 428.7400 against 428.7395 K; cross-check: Q6 8 538.17 against 8 538.71 kW, no other listed value). The databank also holds water/EO, MEG/DEG and DEG/TEG sets, which are deliberately not written (D-016: all glycol-glycol pairs ideal; the model's databank list has no `VLE-IG`, so the engine retrieves nothing else). No measured MEG/DEG data were fitted. Earlier (2026-12-19) cross-check statements on this page rest on that run and did not change: it already used these two pairs, not an ideal liquid, for water/glycol.

**Differences DWSIM against Aspen (ADR 0113)**, shortcut columns on the DWSIM side; 130 values compared. All key fractions agree or are tighter in Aspen (distillate impurities S28 1e-20, S40 2.8e-6, S42 2.0e-5 against 1e-5, 3.5e-4, 1.4e-3 in DWSIM), the water and glycol streams S28 and S29 agree within 0.1 % in flow.
- **Property data** (the glycol pairs above): the column duties follow the volatility. C-601 Q5 +5.5 % and Q20 +5.5 % (28 186 and 29 078 kW against 26 714 and 27 552 kW), C-602 Q7 +8.1 % and Q21 +7.8 %, C-501 Q6 -4.7 % and Q19 -5.9 %. The stage counts (16 and 14 against the shortcut's 31 and 36) are the same difference. Critical (steam, cooling water at 26 to 29 MW).
- **Model choice** (shortcut against rigorous column): the flows of the bottoms S33 +0.7 % and S35 +4.3 % (the shortcut's key recoveries against RADFRAC's mass balance: the TEG of the DEG product is 2e-5 in Aspen against 1.4e-3, so it stays in S35); the DEG product S34 +0.5 %. S42 T 418.0 K against 418.6 K. Not critical. The cooler E-602 Q27 +18.3 % (341 against 288 kW) follows the DEG product; below 400 kW, not critical.
- Sizing takes the more demanding value of each (ADR 0113): C-501 condenser 8 668 kW and reboiler 8 959 kW (DWSIM), C-601 condenser 29 078 kW and reboiler 28 186 kW (Aspen), C-602 condenser 2 253 kW and reboiler 2 135 kW (Aspen), E-601 3 439 kW (DWSIM), E-602 341 kW (Aspen).
The rigorous design needs an AspenTech licence to repeat; DWSIM reproduces only the shortcut. Core#580 is worked around here, not fixed.
