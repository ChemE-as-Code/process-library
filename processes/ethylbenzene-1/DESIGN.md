# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Issue: ChemE-as-Code/process-library#313 (PFD + LCI + simulation for the manifest-only pilots).
Run of 2026-11-03 (concept: design basis to balanced PFD, simulation and an LCI derived from the
flowsheet). Starting library commit dc8f2220 (origin/main), cheme-as-code 1.4.1 (the core commit
the library CI pins), DWSIM 9.0.5 in the `cheme-dwsim:9.0.5` container, thermo/chemicals as
bundled with cheme.

## Route and boundary memo

**Route.** Liquid-phase alkylation of benzene with ethylene on a large-pore zeolite (MCM-22 or
beta type) in fixed beds, C6H6 + C2H4 -> C8H10 (exothermic, -105.8 MJ/kmol at 298 K, ideal gas),
with the consecutive ethylation to polyethylbenzenes and their transalkylation with benzene back
to ethylbenzene (C10H14 + C6H6 -> 2 C8H10, nearly thermoneutral) in a second reactor. Benzene is
fed in excess and recycled; three columns separate benzene (recycle), ethylbenzene (product) and
the polyethylbenzenes (recycle to transalkylation) from a heavy residue (flux oil). The AlCl3 and
the vapour-phase ZSM-5 routes were not chosen (D-001).

**Plant boundary (battery limits).** From benzene and polymer-grade ethylene at the battery
limit to ethylbenzene, flux oil and exported 200 kPa(a) steam at the battery limit. Outside:
benzene and ethylene production, feed and product storage, feed pretreatment (benzene drying
column, guard beds: the feeds are taken as dry and pure, D-003), vents and their abatement,
utility generation (HP steam, cooling water, power), catalyst regeneration. Utilities cross the
boundary as energy streams (power, HP steam in, steam raised out, cooling water).

```
 benzene ──> V-101 ─> P-101 ─> E-101 ─┬─> R-101 alkylator ──> E-101 ─┐
 ethylene ────────────────────────────┘   (steam raised)              │
              ^ recycle benzene                                       ├─> C-201 benzene ─> C-202 EB ─> E-207 ─> ethylbenzene
              │                       ┌─> P-102 ─> E-102 ─> R-102 ────┘   column (steam)   column (steam)
              │   recycle benzene ────┤                    transalkylator     │                 │
              │                       └── PEB recycle <── P-103 <── C-203 PEB column (vacuum) <─┘
              └─────────────────────────────── C-201 top                      └─> flux oil
```

**Cross-check, not input.** The manifest-only pilot of this process carried a Tier 1 dataset
written from the EU LVOC BREF (2017, chapter 5). Its sourced ranges are this design's
cross-check (D-015). Only the tar rate is taken from it as an input (D-005), because no open
source for the heavies make was read.

## Decisions

### D-001 Independent concept design of liquid-phase zeolite alkylation (2026-11-03)
Decision: design the plant from the route chemistry and openly cited facts with the units of the
issue: alkylator, transalkylator, benzene recycle, benzene, EB and PEB columns, tar (flux oil).
Reason: the route the issue names; in the BREF's data collection four of five EB plants use
zeolites (Table 5.9), and large-pore zeolites are named for the liquid phase (5.2.2.1.3.4).
Zeolite plants need no catalyst handling and washing units and run in carbon steel (5.2.2.1.2).
Rejected: AlCl3 (catalyst preparation, washes and their effluents), vapour-phase ZSM-5 (higher
temperature, not the issue's route). No DWSIM or FOSSEE flowsheet file was used for the design
(one was compared afterwards, D-022).

### D-002 Capacity and product specification (2026-11-03)
Decision: 400 kt/a EB product stream at 8000 h/a = 50 t/h; EB with benzene and DEB traces as the
column specifications give them (D-008): DEB 20 ppm mol (the styrene feed limits
polyethylbenzenes because they become divinylbenzene), benzene about 0.05 mol%.
Reason: a single train of the size that feeds a world-scale styrene unit (ASSUMED, no client
figure). Turndown 60 % not checked.

### D-003 Feeds (2026-11-03)
Decision: pure, dry benzene at 303 K, 500 kPa(a); pure ethylene at 298 K, 4000 kPa(a), above the
alkylator pressure, so no ethylene compressor.
Reason: the BREF's plants all use feeds above 99.5 % purity (Table 5.9); modelling the impurities
(water, sulphur, nitrogen compounds, ethane, non-aromatics) needs a drying column, guard beds and
a vent that the concept leaves out (open input I-01).
Assumptions: ASSUMED values; with ethane in the ethylene a vent from the benzene column is needed.

### D-004 Reactor conditions and ratios (2026-11-03)
Decision: alkylator R-101 at 513.15 K outlet, 3850/3750 kPa(a), benzene/ethylene 4.0 mol/mol at
its inlet; feed preheated to 473 K against the effluent in E-101; the multi-bed reactor with
ethylene distributed over the beds and interbed steam generators is modelled as one conversion
reactor held at its outlet temperature, whose heat raises 200 kPa(a) steam. Transalkylator
R-102 adiabatic, inlet 503.15 K (E-102, HP steam), 3850/3750 kPa(a), benzene/DEB 3.0 mol/mol.
Pressure drops 50 kPa per exchanger side, 100 kPa per reactor (ASSUMED).
Reason: benzene/ethylene inside the BREF's plant range 3.27 to 8 (Table 5.9) and at the 3 to 4
it names for MCM-22 and about 4 for beta (5.2.2.1.3.4). The temperatures sit inside the 160 to
320 C range of the patent example used in D-005; at 3750 kPa(a) the effluent is liquid
(benzene's vapour pressure at 513 K is about 2.6 MPa). The pressure is above the 20 to 40 bar
of the BREF's liquid-phase catalyst wash (5.2.2.1.3.5) at its low end, a plausibility check only.
Assumptions: the alkylator inlet is two-phase (about 15 % vapour, ethylene, scripts/eb_balance.py)
because all ethylene is added at one point in the model; the reactions are therefore declared
`phase: mixed`. Real reactors inject the ethylene between beds so that it dissolves.

### D-005 Reaction model (2026-11-03)
Decision: R-101 converts all ethylene (ASSUMED) through three lumped reactions from benzene and
ethylene: ALK (to EB) 0.886792, DIALK (to DEB) 0.102987 and PENTA (to the flux oil) 0.010220 of
the inlet ethylene. R-102 converts 0.65 of the DEB per pass (TRANS, ASSUMED). The lumping lets
DWSIM's conversion reactor (one conversion per reaction, on the inlet) reproduce the shares.
Reason: the ethylene shares come from the product distribution of US5493065A Example 7 (MCM-22,
220 C, benzene/ethylene 5.5, 97 % ethylene conversion: EB 94.0, DEB 5.7, TEB 0.2 mol% of the
products; process/reaction-evidence.yaml O1): (2 x 5.7 + 3 x 0.2)/(94.0 + 11.4 + 0.6) = 0.1132
of the ethylene ends in polyethylbenzenes. PENTA takes its share so that the flux oil is 4.3 kg
per t EB, the midpoint of the BREF's 3 to 5.6 kg/t for zeolite plants (5.3.6.1.2), solved in
scripts/eb_balance.py. TEB is lumped with DEB (both are transalkylated).
Model compounds (ASSUMED): 1,4-diethylbenzene for all polyethylbenzenes;
1,2,3,4,5-pentaethylbenzene for the flux oil, which the BREF describes only as mono- and
polycyclic aromatics of 10 carbons or more. Pentaethylbenzene forms from benzene and ethylene
without hydrogen, so the element balance closes without the invented hydrogen off-gas that the
Tier 1 dataset's 1,1-diphenylethane needed; DWSIM has both model compounds (ChemSep, ChEDL), it
has no diphenylethane.
Consequence: pentaethylbenzene carries more ethylene per kg than diphenylethane, so the ethylene
use comes out 0.7 % above the BREF's range (D-015).
Rejected: kinetics (none read with a validity range); an equilibrium transalkylator (no
equilibrium data checked for the DEB isomers).
Assumptions: the O1 shares, measured at ratio 5.5 in one lab bed, hold at ratio 4.0 in a
multi-bed reactor; a lower ratio makes more polyethylbenzenes, so DEB is likely under-predicted
(open input I-02). Side products of O1 below 0.1 mol% (sec-butylbenzene, other C9+) are left
out; xylenes are not formed.

### D-006 Independent balance script; property method not qualified (2026-11-03)
Decision: scripts/eb_balance.py solves the plant independently (thermo 0.6 Peng-Robinson with
the ChemSep kij set, which has only the ethylene-benzene pair; ideal-gas heat capacities of
thermo; formation enthalpies of process/materials.yaml), with the column splits from the D-008
specifications, Underwood minimum reflux at constant relative volatility and column energy
balances on the arriving feed. The flowsheet cites from it only the feed flows S1 and S6 (and
the split fraction of SPL1); everything else is calculated by cheme (simulate, propagate).
Reason: core has no qualified property package for aromatics (its packages cover air and
syngas): `cheme process props --fill` refuses every stream and `cheme maturity` fails
predictive.property-regime. As in hda-1, the DWSIM run (D-014) is a second implementation of
Peng-Robinson checked against this script, not validated data.
Results: loop residual below 1e-13 (27 iterations); mass 50215.0 kg/h in and out; overall energy
closure 38264.4 kW in and out (formation enthalpies included, the pump temperature rise counted).

### D-007 Recycles (2026-11-03)
Decision: the benzene column distillate (99.9 mol% benzene, 0.1 % EB) is split: 92.68 % to the
alkylator (benzene/ethylene 4.0), the rest to the transalkylator (benzene/DEB 3.0); the PEB
column distillate is recycled to the transalkylator. No purge: the feeds carry no inerts (D-003).
Results: recycle benzene 120.7 t/h (2.6 kg per kg EB), PEB recycle 5.1 t/h.

### D-008 Separation train (2026-11-03)
Decision: three columns in the BREF's common sequence (5.2.2.1.4): C-201 benzene column at
450/480 kPa(a) (EB 0.1 mol% in the distillate, benzene 0.05 mol% in the bottoms); C-202 EB column
at 150/170 kPa(a) (DEB 20 ppm mol in the EB, EB 0.5 mol% in the bottoms); C-203 PEB column under
vacuum at 20/30 kPa(a) (heavies 0.01 mol% in the PEB recycle, DEB 2 mol% in the flux oil).
Reflux 1.3 x the Underwood minimum, at least 0.3; total condensers; the EB product cooled to
313 K in E-207 (cooling water).
Reason: C-201's pressure puts its condensing temperature at about 411 K, so its condenser raises
200 kPa(a) steam (the BREF's 2 bar steam from this condenser, 5.3.5) with a 17 K approach; C-202
inside the BREF's 1.1 to 1.7 bar for the EB column, also condensing above 420 K; C-203 under
vacuum so that its bottoms stay below 300 C (5.2.2.1.4: about 494 K here). All three reboilers
take HP steam (526 K saturation).
Assumptions: ASSUMED values; stage counts are DWSIM's shortcut estimates where usable (D-014);
the reflux and distillate pumps are implicit (not PFD steps, their power was a cut-off, D-013;
counted as electricity consumables since D-020).
The BREF's benzene drag (lights) column is not needed with pure feeds.

### D-009 By-product and heat dispositions (2026-11-03)
Decision: the flux oil leaves as a by-product (flux oil in a styrene plant or fuel, both uses the
BREF reports, 5.3.6.1.2); the heat of R-101 and of the C-201 and C-202 condensers raises
200 kPa(a) steam that is exported (to the site or the styrene unit, 5.3.5).
Reason: the BREF's plants recover the alkylation heat and the overhead heat as steam; the
reaction heat could raise a higher level than 200 kPa(a) (open input I-05).

### D-010 Utilities and machines (2026-11-03)
Decision: HP steam 4200 kPa(a) (526.4 K) for all reboilers and E-102; steam raised at 200 kPa(a)
(393.4 K); cooling water 298/308 K; electric pumps with efficiency 0.65; minimum approaches 10 K
(steam) and 5 K (cooling water). All ASSUMED.

### D-011 Core findings met in this run (2026-11-03)
For core: (1) DWSIM's conversion reactor needs a vapour outlet even for a liquid-phase reactor,
and the empty outlet gets an all-zero composition that `cheme validate` then refuses
(placeholder used, D-014); (2) the `sim-utility-level` check reads a cooled exothermic reactor as
a stream heated from inlet to outlet and reports that the cooling utility "cannot cool it";
(3) the DWSIM mixer temperatures of D-014 (I-07); (4) DWSIM's shortcut column gives an Underwood
minimum of -154 for a hot, partly flashing feed. None is filed yet: to report with the PR.

### D-012 Lists (2026-11-03)
Decision: the equipment list holds the 18 items the PFD links (no P&ID, no sizes, no plot plan
at this stage, as the issue's scope says). Design pressures and temperatures are ASSUMED concept
values: the highest operating value + 10 % (at least + 2 bar) and + 25 K, one design pressure
(43 barg) for the reactor section; carbon steel throughout (BREF 5.2.2.1.2). The line and
instrument lists stay empty until the P&IDs. The concept gate `layout-plot-plan` fails: no plot
plan in scope (open input I-08).

### D-013 LCI from the flowsheet replaces the Tier 1 dataset (2026-11-03)
Decision: `lca/lca.yaml` with functional unit 1 kg ethylbenzene at the gate (product
`ethylbenzene`), design case, cradle-to-gate study with the foreground inventory only: every
exchange from the simulated flowsheet, every background `missing:` with the activity it should
connect to. Co-products flux oil and exported steam by `shares` 1/0/0 (all burdens to EB, no
credit), `dataset.system_model: cutoff`; substitution listed for comparison with its backgrounds
open. `cheme assess lca --write` writes `lca/dataset.yaml`, which becomes the process's LCI.
The hand-written Tier 1 dataset `lca/datasets/ethylbenzene-zeolite-liquid-phase.yaml` is
**removed**.
Reason for removing it: every plant folder of the library carries one flowsheet-derived
`lca/dataset.yaml` and no `lca/datasets/` (only manifest-only processes have those);
`scripts/build_lci.py` reads both, so keeping it would export two activities of
`ethylbenzene` from one process; it was never in a release (no release exists), so the
governance rule that keeps released datasets with `superseded_by` (docs/governance.md 5) does
not apply. Its sourced facts are kept as the cross-check (D-015) and in
`benchmarks/styrenics.yaml`; its inventory keys are kept (`feed:benzene`, `feed:ethylene`,
`feed:electricity`, `feed:steam`, `product:ethylbenzene`: the flowsheet's terminal ids are lower
case on purpose), so styrene-1's link changes only its path and the benchmark bindings keep their
expressions. The steam stays `feed:steam` with the shared `steam-heat` mapping (heat delivered,
kWh), as before.
Shares 1/0/0: the Tier 1 dataset credited no heat recovery either; nitric-acid-1 and
sulfuric-acid-1 treat exported steam the same way. The `allocation.deviation` states why energy
or exergy allocation is not used. Omissions declared: fugitive leaks (the BREF's upper bounds
10 g benzene and 50 g VOC per t are quoted, not counted), storage, no process effluent (drying
column outside the boundary; the BREF's 0.117 to 0.144 m3/t is quoted), no combustion, catalyst
regeneration; cut-offs: implicit column pumps (about 0.8 kWh/t) and the vacuum system (about
0.4 kWh/t) (both counted as electricity consumables since D-020), and the zeolite (7.5 g/t, the BREF midpoint, with no background yet).
Results: see the LCI summary below. `cheme assess lca --balance`: mass, C and H closed; the
energy closure reads 123.6 % because the reaction heat (and the feeds' and products' heating
values) are not in its basis: the exported steam exceeds the steam bought by the alkylation heat.
The catalog gets no LCA result while every background is a gap (process.yaml `lca.source: none`).

### D-014 DWSIM simulation of the whole plant, an unqualified cross-check (2026-11-03)
Decision: `cheme process simulate` runs the whole flowsheet with nothing excluded (core v1.4.1,
DWSIM 9.0.5, Peng-Robinson); every stream value and duty downstream of the feeds is DWSIM's
(`calculated`), the specs are in `process/simulation.yaml`, each repeating a D-004, D-008 or
D-010 choice. Tears S8 (feed/effluent loop), S19 (recycle benzene) and S12 (PEB recycle) with the
script's values as first guesses. The run converged; enthalpy closures: plant -0.10 kW
(tolerance 152 kW), R-101 and R-102 on the formation basis below 0.001 kW. Run record
`process/simulation-run.json`.
Status: Peng-Robinson is **not qualified by core for these aromatics** (`cheme maturity`
predictive.property-regime fails; `interaction_parameters_available: false`). The simulation is a
second implementation's check of scripts/eb_balance.py, not validated data.
Changes the run needed (none moves a design target):
- R-101 and R-102 have a liquid and a vapour outlet (S9, S17): DWSIM's conversion reactor with one
  outlet is taken as all vapour. Both vapour outlets carry no flow. DWSIM writes an all-zero
  composition for an empty outlet, which `cheme validate` refuses (composition sum 0), so S9 and
  S17 carry an ASSUMED placeholder composition (pure benzene) with the reason; a core finding.
- C-202 reflux: the D-008 rule 1.3 x Rmin is kept but applied to DWSIM's Underwood minimum, 0.742,
  so R = 0.97 instead of the script's 0.67 (Rmin 0.519): the C-201 bottoms arrive at 480 kPa(a)
  and 482 K and partly flash in the 150 kPa(a) column; the script's constant-volatility Underwood
  gives a lower minimum. R = 0.67 does not converge in DWSIM. The script reports C-202 at R = 0.97
  as well for the comparison.
- C-201: DWSIM's shortcut reports a meaningless minimum reflux (-154) and stage count (418) for
  the hot feed letting down from 3700 kPa(a); its duties follow from the given reflux and agree
  with the script. A rigorous column (40 stages) failed in DWSIM's PR flash. Stage count open
  (I-06; the BREF names about 60 trays).
- C-203: the shortcut with 0.1 mol% heavies in the distillate gave flux-oil fractions summing to
  0.9986 (an error); with 0.01 mol% (D-008 as now written) the sum is 0.9993, accepted as a
  `pydexpi_composition_fractions` warning like hda-1's. A rigorous C-203 did not converge
  (10 and 14 stages, reflux 0.3 and 0.5). DWSIM estimates 13.2 theoretical stages at R 0.3.
- Pressures of S7, S8, S9, S10, S18 follow DWSIM's mixer convention (the lowest inlet pressure).
Comparison with the independent script (same specs; C-202 at R 0.97):

| quantity | DWSIM | script | deviation |
|---|---|---|---|
| R-101 heat to steam (Q4) | 8706 kW | 8767 kW | -0.7 % |
| C-201 condenser / reboiler (Q7 / Q6) | 19417 / 17711 kW | 19453 / 17618 kW | -0.2 / +0.5 % |
| C-202 condenser / reboiler (Q9 / Q8) | 8980 / 7234 kW | 8986 / 7157 kW | -0.1 / +1.1 % |
| C-203 condenser / reboiler (Q11 / Q10) | 604 / 352 kW | 607 / 353 kW | -0.5 / -0.2 % |
| E-207 product cooler (Q12) | 3058 kW | 2965 kW | +3.1 % |
| E-101 feed/effluent (internal) | 6093 kW | 7463 kW | -18.4 % |
| E-102 transalkylator heater (Q5) | 732 kW | 841 kW | -12.9 % |
| pumps P-101 / P-102 / P-103 (Q1-Q3) | 289.8 / 27.7 / 1.2 kW | 270.8 / 26.9 / 1.3 kW | +7.0 / +2.9 % |
| C-201 bottoms S20, C-202 bottoms S23 | 55296 / 5296 kg/h | 55288 / 5288 kg/h | +0.01 / +0.14 % |
| recycle benzene S19, flux oil S25 | 120741 / 215.0 kg/h | 120741 / 215.0 kg/h | 0.0 % |
| EB product purity S22 | 99.944 mol% | 99.944 mol% | 0.0 |
| column tops C-201 / C-202, bottom C-203 | 411.1 / 424.7 / 494.5 K | 411.2 / 424.6 / 494.6 K | < 0.1 K |
| mixers M101 / M103 outlet | 403.3 / 419.0 K | 387.3 / 406.3 K | +16 / +13 K |

The reactor heat, every column and the material balance agree within about 1 %. The two
mixers do not: DWSIM's adiabatic mixer M103 returns 419.0 K from inlets at 411.1 and 400.5 K,
above both, which is not possible for nearly ideal liquid aromatics, and M101 is 16 K hotter
than a heat-capacity-weighted mix (about 384 K). The E-101 and E-102 duties, and the pump power,
follow from these inlet temperatures. Not resolved in this run (I-07): the LCI takes DWSIM's
values (E-102 is the only one that reaches a utility; its 109 kW difference is 2.2 kWh/t of HP
steam). Other findings of the run: `sim-formation-data` for R-102 (DWSIM's ChemSep DEB -22300
against the declared -20370 kJ/kmol, API TDB; the transalkylation heat is only -3 MJ/kmol, so the
1 % tolerance is 0.1 kW; the declared value is kept); `sim-utility-level` for R-101 (the
utility check treats the reactor as a stream heated from 453 to 513 K while it is cooled, so the
200 kPa(a) steam cannot "cool" it on paper; the real interbed coolers see 513 K against 393 K
steam).

### D-015 Utilities and yields against the EU LVOC BREF (2026-11-03)
Decision: the BREF's ranges (chapter 5, the facts the Tier 1 pilot carried) are the cross-check of
the flowsheet-derived LCI; each is a KPI in `benchmarks/styrenics.yaml`, with an
`out_of_range_reason` where the design falls outside. Per t EB (from the DWSIM-filled flowsheet,
`lca/inventory.csv`; the script's figures in brackets):

| KPI | design | BREF range (locator) | status | why |
|---|---|---|---|---|
| benzene | 0.7374 t/t (0.7374) | 0.735 to 0.746 (5.3.4.1) | inside | near stoichiometry (0.7358) plus the flux oil's benzene; not independent |
| ethylene | 0.2669 t/t (0.2669) | 0.254 to 0.265 (5.3.4.1) | 0.7 % above | the flux oil is modelled as pentaethylbenzene (5 ethylenes per benzene); the Tier 1 model's diphenylethane gave 0.2649 |
| flux oil (tar) | 4.30 kg/t | 3 to 5.6 (5.3.6.1.2) | midpoint by design | an input (D-005) |
| electricity | 6.4 kWh/t (6.0); 7.8 with the consumables of D-020 | 25 to 32 (5.3.5) | far below, a lower bound | only the three feed pumps are steps; the reflux, distillate and flux oil pumps (1.0 kWh/t) and the C-203 vacuum pump (0.4 kWh/t) are consumables since D-020 (cut-offs before); cooling-water and drying-column duties and feed compression are outside the model (ethylene arrives at pressure, D-003) |
| steam used | 521 kWh/t (492 at the script's own C-202 reflux, 519 at DWSIM's) | 100 to 2600 (5.3.5) | inside, low third | three columns at 1.3 x minimum reflux, the hot alkylator effluent preheats the C-201 feed |
| heat recovered (steam raised) | 742 kWh/t (717; 744 at DWSIM's C-202 reflux) | 700 to 2600 (5.3.5) | inside, low end | reaction heat 174 kWh/t, C-201 condenser 388 kWh/t, C-202 condenser 180 kWh/t, all at 200 kPa(a) |
| electricity + steam | 527 kWh/t; 528 with the consumables of D-020 | total 760 to 2600 (5.3.5) | below | follows from the two rows above; how the BREF nets recovery in its total is not stated |
| zeolite spent | 7.5 g/t (cut-off) | 3 to 12 (5.3.4.2) | midpoint by choice | not a design result |
| wastewater | none in the model | 0.117 to 0.144 m3/t (5.3.3.1) | excluded | drying column outside the boundary (D-013) |

Reading: the design is a well heat-integrated plant: it exports more steam (742 kWh/t, at low
pressure) than it buys (521 kWh/t, HP), which is what the BREF's recovery range says integrated
plants do. Its gross steam is a third of the Tier 1 midpoint (1350 kWh/t), which had no design
behind it. The electricity is not comparable until the pumps and the vacuum system are sized
and the cooling-water circulation is counted. The yields are close to stoichiometry in both
the BREF and the design, so they check the balance, not the chemistry.

### D-016 Aspen Plus cross-check of the DWSIM model (2026-12-15)
Decision: the design case is solved a second time in Aspen Plus V14 as a cross-check (core ADR 0110, ADR 0112), not as the plant's simulator. Every stream value stays the DWSIM run's.
- Model: `process/aspen/ethylbenzene-1.inp`, drafted by `cheme process aspen-input` from the same translated model DWSIM gets (core ADR 0109, ADR 0112), and `process/aspen/ethylbenzene-1.bkp`, written from it by Aspen's batch engine (`aspen ethylbenzene-1.inp /mmbackup`), with the user name removed from its header. Property method PENG-ROB with Aspen's own binary parameters (EOS-LIT). The columns are `DSTWU` with design specs on their key recoveries, the reactors `RSTOIC` followed by an adiabatic flash for their vapour outlets; tears S19 and S12. Drafted, not reviewed by an engineer: it is a check on the DWSIM model, and the record names it as such.
- `process/simulation.aspen-plus.yaml` writes the feeds and reads back every value the design case does not author. `cheme process crosscheck aspen-plus --record` writes `process/simulation-run.aspen-plus.json` and `.md` (156 values).
- Result: converged. Flows agree within 0.05 % and compositions within 0.0007. The vapour outlets S9 and S17 carry no flow, so only their flow is read back. The benzene feed trains are 12-16 K colder in Aspen (S3, S4, S10, S13, S14, S18), and E-102 needs 14.8 % more heat; C-203's reboiler is 9.3 % and its condenser 5.8 % above DWSIM.
- Reading: the difference starts at mixer M-101, whose inlets agree (the recycle S2 at 411.1 K in DWSIM, 411.5 K in Aspen) while its outlet S3 is 403.3 K in DWSIM and 387.5 K in Aspen. Not traced yet: the mixer's outlet pressure (Aspen's `MIXER` takes the lowest inlet pressure) and the liquid enthalpies are the candidates. Open: trace M-101 in both models before E-101 and E-102 are sized.

### D-017 Classification of the Aspen cross-check differences (2026-12-16)
Decision: each difference D-016 lists is classified by its source (core ADR 0113), with the value that sizes the equipment until it is settled. ethylbenzene-1 is not called final while the first stays open. This completes D-016's reading: the mixer difference is the one D-014 already found against the script (I-07).
- Primary simulator: DWSIM 9.0.5 fills the plant's values. It reruns without a licence, in CI and for any reader, and the plant's specs and decisions were written for it. This is a choice of reproducibility, not a claim that DWSIM is the more accurate of the two (ADR 0113).
- Feed trains 12-16 K colder (S3, S4, S10, S13, S14, S18) and E-102 +14.8 %. **Model choice**: the result of DWSIM's mixers, critical (E-101, E-102). Aspen agrees with the hand balance of D-014: M-101 387.5 K (script 387.3 K, DWSIM 403.3 K), M-103 406.2 K (script 406.3 K, DWSIM 419.0 K, above both of its inlets), E-102 841 kW (script 841 kW). Two independent calculations against one, and DWSIM's M-103 is not possible for nearly ideal liquid aromatics. Settle: find the cause in the DWSIM model (I-07) so the plant's values follow. Until then E-102 is sized on 841 kW and E-101 on the script's 7463 kW (the cross-check does not compare E-101's internal duty; DWSIM gives 6093 kW), both the more demanding.
- C-203 reboiler (+9.3 %) and condenser (+5.8 %). **Not yet separated between property data and model choice**, critical (C-203). Feed S23, distillate S24 and flux oil S25 agree within 0.03 K and 0.01 %, and the reboiler minus condenser agrees (-252 kW in DWSIM, -254 kW in Aspen). Only the vapour traffic at the same reflux ratio (0.3) differs: either the heat of vaporisation of the diethylbenzene distillate at 20 kPa, or the energy balance of the two shortcut methods. Settle: compare both programs' heat of vaporisation of diethylbenzene with measured data; if they agree, the rigorous C-203 of I-06. Sizing on Aspen's values, the more demanding: reboiler 385 kW, condenser 639 kW.

### D-018 C-203's heat of vaporisation compared (2026-12-16)
Decision: C-203's difference (D-017's second item) is **property data**: the heat of vaporisation of the 1,4-diethylbenzene distillate. It leans towards DWSIM but stays open, since no measured value was at hand. Sizing stays on Aspen's values (reboiler 385 kW, condenser 639 kW).
- Both programs use the same compound (CAS 105-05-5, Aspen's `C10H14-8`). The distillate S24 (0.9948 DEB) condenses at 20 kPa(a) and 400 K, with a reflux ratio of 0.3. DWSIM's condenser duty implies 44.2 kJ/mol, Aspen's 46.7 kJ/mol. The databanks bundled with cheme hold no measured correlation for this compound. Seven corresponding-states and group methods (thermo: Pitzer, Morgan-Kobayashi, Sivaraman-Magee-Kobayashi, Vetere, Liu, Chen, Velasco) give 43.7-44.7 kJ/mol at 400 K; an ideal-solution reference on Morgan-Kobayashi gives 598 kW, DWSIM 604 kW (+1.0 %), Aspen 639 kW (+6.9 %).
- Settle: a measured heat of vaporisation (or vapour pressures over a range, through Clapeyron) of 1,4-diethylbenzene; then, if the programs still differ, the rigorous C-203 of I-06.
- The share rule (ADR 0113) lists no further value on this plant.

### D-019 C-203 settled by measured vapour pressures; the cause of the mixer difference found (2026-12-18)
Decision: C-203's difference (D-018) is settled in DWSIM's favour by measured data, and C-203 goes back to DWSIM's values: reboiler 352 kW, condenser 604 kW (the margin of D-017 and D-018 is withdrawn). The mixer difference (D-017's first item, I-07) has a found cause in DWSIM's C-201 distillate; it stays open until the DWSIM run is repeated with the fix, so ethylbenzene-1 is still not called final.
- C-203, **property data, settled**. Forziati, Norris and Rossini (J. Res. Natl. Bur. Stand. 43 (1949) 555, doi:10.6028/jres.043.050) measured the vapour pressure of 1,4-diethylbenzene from 370 to 458 K: log10(P/bar) = 4.12544 - 1589.273/(T/K - 71.131), as the NIST Chemistry WebBook lists it (read in this run). At C-203's condenser, 400 K, it gives 19.6 kPa(a) (the column runs at 20 kPa(a)) and, through Clapeyron with the vapour's second virial coefficient (Tsonopoulos, -2756 cm3/mol) and the liquid volume, a heat of vaporisation of **44.2 kJ/mol** (45.0 kJ/mol as an ideal gas). DWSIM's condenser implies 44.2 kJ/mol, Aspen's 46.7 kJ/mol (+5.6 %). Check: the same calculation at 384 K gives 45.3 kJ/mol, against the 45.8 kJ/mol the WebBook lists there (Stephenson and Malanowski 1987, from the same data).
- The mixers M-101 and M-103, **model choice, cause found**. Both inlets of M-101 are nearly pure benzene, so no heat of mixing can make 16 K. An energy balance with Peng-Robinson (thermo, ChemSep kij) of DWSIM's mixer outlets gives the cause: DWSIM's distillate of C-201 (S19, split into S2 and S11) carries vapour. M-101's outlet at 403.3 K needs 12.2 % of S2 as vapour (1.33 MW), M-103's at 419.0 K needs 12.3 % of S11 (0.11 MW): one vapour fraction closes both, since S2 and S11 are the same stream. S19 leaves at 411.13 K and 450 kPa(a), the bubble point of 99.9 % benzene, from a total condenser (`TotalCond` is set). The vapour condenses in the mixers, which is why M-103 ends above both of its inlets. The fix belongs to core's DWSIM worker (a shortcut column's total-condenser distillate as a saturated liquid, core#573); then the plant's DWSIM run is repeated (process-library#1924). Until then E-102 stays sized on 841 kW and E-101 on 7463 kW (D-017).
### D-020 Implicit machines into the inventory; electricity a lower bound, exported steam an upper bound (2026-12-17)
Decision (issue #1904, from the Port of Rotterdam comparison #1887): the machines that are not
PFD steps move from `cutoff:` into the inventory as `consumables:` in kWh, linked like
`feed:electricity` (lca/mappings.yaml `use: electricity`), and lca.yaml states the plant's
electricity as a lower bound and the exported steam as an upper bound of any credit.
- **Implicit pumps, calculated** (replaces the ASSUMED 40 kW of D-013): reflux of C-201 (0.66 x
  S19, 79.7 t/h), C-202 (0.97 x S21, 48.5 t/h) and C-203 (0.3 x S24, 1.5 t/h); the distillates
  S19 (120.7 t/h, to M-101) and S21 (50.0 t/h, the product to storage); the flux oil S25 out of
  the vacuum (0.2 t/h). C-203's distillate is P-103's (a PFD step) and the bottoms of C-201 and
  C-202 flow on their own pressure. 300.7 t/h at thermo 0.6.1's liquid densities at each
  stream's temperature (734 to 759 kg/m3), over 300 kPa (ASSUMED: static head to the column top plus control
  valve, the middle of the 200 to 400 kPa order of magnitude the former cut-off assumed), efficiency 0.65 (D-010): 51.7 kW,
  413 300 kWh/a, 1.03 kWh/t.
- **C-203 vacuum pump, ASSUMED**: 20 kW as before (0.40 kWh/t). Its load is the air leaking into
  a 20 kPa(a) column, which needs the column's volume (not sized); the feeds carry no
  non-condensables (D-003).
- **Electricity a lower bound.** The dataset now counts 6.37 + 1.03 + 0.40 = 7.8 kWh/t, against
  the LVOC BREF's 25 to 32 kWh/t (5.3.5): 17 to 24 kWh/t are not in it. Not modelled: the
  benzene drying column and guard beds (outside the boundary, D-003), ethylene compression where
  the pipeline delivers below 4000 kPa(a), instrument air, lighting, buildings and tracing. The
  cooling water's pumps and fans are not missing but sit in the `product:cw` service: 73 kWh/t
  rejected at the Atlas cooling-water proxy's 0.01 kWh per kWh is about 0.7 kWh/t. No open
  source splits the BREF's figure by consumer, so the gap is stated (feed:electricity `notes`)
  rather than filled with a number by difference.
- **Exported steam an upper bound of a credit.** The design raises 742 kWh/t of 200 kPa(a) steam
  from R-101 (174), C-201's condenser (388) and C-202's condenser (180), 91 % of the 815 kWh/t it
  rejects; only 73 kWh/t go to cooling water. Raising it is feasible (C-201 condenses at about
  411 K and C-202 above 420 K against 393 K steam, D-008), but a credit needs a site user for
  all of it all year. Without one, the two condensers (568 kWh/t) reject to cooling water and
  only the reaction heat remains exportable. The dataset's shares 1/0/0 give the steam no burden
  and no credit, so its result does not change; the `substitution.steam_export.notes` say so
  for a substitution variant.
Results per t EB: electricity 6.37 kWh (feed) + 1.03 + 0.40 kWh (consumables) = 7.8 kWh (was
6.4 in the inventory with 1.2 cut off); every other exchange unchanged. Benchmarks
`eb-electricity` and `eb-total-energy` add the two consumables (7.8 and 528 kWh/t).

### D-021 C-202 rigorous in DWSIM; C-201 and C-203 rigorous in Aspen RADFRAC (2026-12-19)

ADR 0118 and 0119: the design models every column stage by stage. `cheme process rigorous-spec` seeded the three columns from the shortcut run (D-008, D-011); each was tried alone in DWSIM, the others kept as shortcut columns. The ends are the reflux ratio and the shortcut run's bottoms flow; the key fractions are results checked against D-008's.

**C-202 (EB column) is rigorous in DWSIM.** Seed: 45 stages (1.1 x Gilliland's 39.15, plus the condenser), feed stage 36, reflux 0.97, bottoms 38.8301 kmol/h. The seed stops at a DEB mass-balance error of 0.11 % (tolerance 0.1 %), and so does every reflux from 0.97 to 7.8 at 45 stages (0.12 to 0.15 %). More stages converge: 68 stages, feed stage 54, reflux 0.97 gives EB in the bottoms 0.0052 (limit 0.005); 90 stages 0.0051; the bottoms flow is the lever, as the bottoms hold DEB, PETB and the EB slip: 38.82 kmol/h 0.00504, 38.80 **0.00466**, 38.78 0.00430, while 38.70 and 38.60 fail DEB's balance. Final: **68 stages (1.5 x the seed), feed stage 54, reflux ratio 0.97 (the shortcut's, 1.31 x its minimum 0.74), bottoms 38.80 kmol/h** (seed 38.8301); pressures 150/170 kPa(a) unchanged. Purities: EB in the bottoms 0.00466 (limit 0.005), DEB in the distillate 9e-13 (limit 2e-05). DWSIM condenser 8 966 kW, reboiler 7 095 kW (shortcut 8 980 / 7 234 kW, -0.2 % / -1.9 %).

**C-201 (benzene column) and C-203 (DEB column) do not converge in DWSIM (ADR 0119's exception) and stay shortcut columns in the DWSIM model.** C-201: the rigorous-spec seed is 461 stages (the shortcut's minimum reflux is negative, -153.8, for the benzene/EB keys: the Gilliland count is not usable), so 40 to 60 stages were tried at reflux 0.66 to 3.96 and bottoms 508.5 to 512 kmol/h (18 attempts): maximum iterations, or an ethylbenzene (or, once, ethylene) mass-balance error of 0.1 to 0.3 %; the relative error changes sign between 510.5 (+0.0013) and 512 (-0.0016) kmol/h, and from 511.0 to 511.4 the run does not finish (150 s; once 918 s). C-203: seed 16 stages, feed 12, reflux 0.3, bottoms 0.992872 kmol/h (2.6 % of the feed): maximum iterations in every one of 22 set-ups (12 to 48 stages, feed stages 6 to 36, reflux 0.3 to 1.2, bottoms 0.8 to 1.2 kmol/h; one hung worker, killed).

**Aspen RADFRAC designs** (same keys, flowsheet's pressures; the whole loop runs in the cross-check). C-201: **50 stages, feed stage 25, reflux 0.7, distillate 1 547.44 kmol/h** (the benzene recycle of the DWSIM solution). The recycle is a neutral loop (the fresh benzene is balanced by consumption and the benzene lost to the bottoms, so only a fixed flow pins it; with the bottoms flow fixed instead, the recycle drifted to half). Benzene in the bottoms 4.9e-04 (limit 5e-04), EB in the distillate 2.4e-05 (limit 1e-03). In a standalone check at the DWSIM feed: 40 stages need reflux 1.32, 45 to 60 stages 0.7 to 0.66, 40 stages at 0.66 miss both keys. Condenser 19 994 kW, reboiler 18 162 kW (shortcut 19 446 / 17 734, +2.8 % / +2.4 %). C-202: the DWSIM design, bottoms flow varied by a RADFRAC spec to hold EB at 0.005 (a fixed bottoms flow of 38.8 does not converge the loop): EB 0.0050, DEB in the distillate 8e-13; condenser 8 977 kW, reboiler 7 125 kW (DWSIM rigorous 8 966 / 7 095, +0.1 % / +0.4 %). C-203: the seed, 16 stages, feed 12, reflux 0.3, bottoms by spec to hold DEB at 0.02: PETB in the distillate 1.7e-10 (limit 1e-04); condenser 607 kW (shortcut 603, +0.6 %), reboiler 353 kW (shortcut 423 in the DWSIM run with the rigorous C-202 feed, -16.6 %). The remaining differences of the cross-check are those of D-017 to D-019 (E-102 +14.9 %, temperatures of the C-202 bottoms +20 K: property data); the column differences above are **model choice** (the DWSIM shortcut against the stage-by-stage column). Sizing takes the more demanding value: C-201 19 994 / 18 162 kW (Aspen), C-202 8 977 / 7 125 kW (Aspen), C-203 607 kW condenser (Aspen) and 423 kW reboiler (DWSIM). The rigorous design of C-201 and C-203 needs an Aspen Plus licence to rerun; the DWSIM model alone reproduces their shortcut.

### D-022 Blind comparison with the DWSIM/FOSSEE entry 557 (2027-01-01)
Decision: the comparison that #313 plans was made after the design was complete, on a private copy
of the file kept outside the repository. Stored results were read; nothing was rerun. **No value
or topology of this design changes**, and none of the file's values is recorded here.
Agrees: liquid-phase alkylation followed by three columns; benzene and ethylene use per t of EB
within about 2 %. Both lie close to the stoichiometric need, so this is a weak check.
Deviates:
- The file feeds benzene and ethylene in equal moles. This design keeps benzene in fourfold
  excess (D-004), inside the BREF's plant range.
- The file fixes one conversion and has no polyethylbenzenes, no transalkylator and no heavy
  residue. It cannot check the yield loss, the flux oil or the PEB loop (D-005, D-007, D-008).
- Unreacted ethylene reaches the file's columns, whose stored overhead temperatures are far
  below what cooling water can reach. Its recycle carries mostly product.
- The file's product is less pure than this design's.
Consequence: the file adds no evidence to I-02. The paper it cites (Luyben 2011, AIChE J.,
doi:10.1002/aic.12289) has no open copy listed in OpenAlex and was not read.

## LCI summary (lca/inventory.csv, per kg ethylbenzene)

| exchange | amount | unit | provenance (flowsheet) | background to link later |
|---|---|---|---|---|
| feed:benzene | 0.737412 | kg | S1 (assumed, script) | benzene, aromatics complex or hda-1 |
| feed:ethylene | 0.266888 | kg | S6 (assumed, script) | ethylene, steam cracker (ethylene-1) |
| feed:electricity | 0.006373 | kWh | Q1 to Q3 (DWSIM) | electricity, medium voltage |
| feed:steam | 0.520573 | kWh | Q5, Q6, Q8, Q10 (DWSIM) | HP steam, site boiler |
| product:ethylbenzene | 1 | kg | S22 (design basis) | functional unit |
| product:flux_oil | 0.004300 | kg | S25 (DWSIM) | co-product, share 0 |
| product:steam_export | 0.742063 | kWh | Q4, Q7, Q9 (DWSIM) | co-product, share 0 (substitution: LP steam) |
| product:cw | 0.073243 | kWh | Q11, Q12 (DWSIM) | cooling water circulation |
| consumable:column-pumps-power | 0.001033 | kWh | reflux, distillate and flux oil pumps, calculated (D-020) | electricity, medium voltage |
| consumable:c203-vacuum-power | 0.000400 | kWh | C-203 vacuum pump, ASSUMED (D-020) | electricity, medium voltage |

Checks: `cheme assess lca --balance` mass 50215 kg/h in and out, C 45442.4 and H 4772.6 kg/h
closed. `--coverage`: partial screening carbon footprint, 7 gaps, no total; DQR 2.33.

## Reaction and model evidence

`process/reaction-evidence.yaml` (skills reaction-evidence-search and route-selection): sources
S1 (LVOC BREF, read in full for chapter 5) and S2 (US5493065A, read in full text), observations
O1 to O3, route LIQ-ZEO selected, model basis D-005. `cheme chemistry evidence` lists the gaps:
G1 shares at the design ratio, G2 transalkylation conversion, G3 flux oil composition, G4
catalyst deactivation.

| item | value used | source | status |
|---|---|---|---|
| Stoichiometry ALK, DIALK, PENTA, TRANS | reactions.yaml | route chemistry | sourced (textbook chemistry) |
| Heats of reaction | -105.84, -208.67, -521.18, -3.01 MJ/kmol | formation enthalpies (chemicals: ATcT, CRC, API TDB, TRC) | calculated |
| Ethylene shares EB / PEB | 0.8868 / 0.1132 | US5493065A Example 7 (O1), at ratio 5.5 | transferred to ratio 4.0, ASSUMED |
| Ethylene conversion | 1.0 | O1 has 0.97 in one lab bed | ASSUMED |
| Flux oil | 4.3 kg/t EB | LVOC BREF 5.3.6.1.2 (3 to 5.6, midpoint) | sourced amount, ASSUMED compound |
| Benzene/ethylene | 4.0 | BREF Table 5.9 (3.27 to 8), 5.2.2.1.3.4 (3 to 4 MCM-22) | inside the sourced range |
| Transalkylation | X(DEB) 0.65 at benzene/DEB 3 | none read | ASSUMED (G2) |

## Source register

| source | locator | access in this run | terms | use |
|---|---|---|---|---|
| Falcke, H. et al. (2017) LVOC BREF, EUR 28882 EN, doi:10.2760/77304 | chapter 5: 5.2.2.1 to 5.2.2.1.4 (pp. 242-253), 5.3.4.1 and Table 5.9 (p. 280), 5.3.4.2 (p. 281), 5.3.5 (p. 282), 5.3.6.1 (pp. 283-284) | full text of the JRC PDF | EU reuse policy; facts and numbers in our own form | route, ratios, column conditions, tar rate, cross-check ranges |
| US5493065A (1996) Liquid phase ethylbenzene synthesis with MCM-49 | Example 7 | full text (Google Patents) | patent; facts only | ethylene shares (O1) |
| `chemicals`/`thermo` Python packages (bundled with cheme) | ATcT, CRC, API TDB, TRC, Yaws, HEOS, IUPAC, PinaMartines, ChemSep PR kij | used | MIT; underlying data facts | formation data, critical constants, PR flash |
| DWSIM 9.0.5 compound databases (ChemSep, ChEDL Thermo) | p-diethylbenzene, pentaethylbenzene | used inside the simulation | GPL v3 software; no flowsheet file used | simulation |

No DWSIM or FOSSEE flowsheet file and no licensed database value is used in the design. Entry 557
was opened only for the blind comparison (D-022).

## Open inputs

- I-01 Feed specifications (benzene water and non-aromatics, ethylene ethane and methane) and the
  pretreatment they need: drying column, guard beds, a lights vent.
- I-02 Ethylene shares and conversion at the design ratio and conditions (licensor or plant
  data); the transalkylator conversion and its approach to equilibrium.
- I-03 Flux oil composition and its model compound.
- I-04 Capacity and operating hours from an owner (400 kt/a, 8000 h/a are assumed).
- I-05 Steam levels: the reaction heat could raise MP steam; where the exported steam is used.
- I-06 Stage counts and a rigorous model of C-201 and C-203 (DWSIM's shortcut is unusable for
  C-201's stage count; rigorous runs failed, D-014).
- I-07 The DWSIM mixer temperatures M101 and M103 (16 and 13 K above the script and Aspen): the cause is
  the vapour in DWSIM's C-201 distillate (D-019); repeat the DWSIM run once core's worker delivers a
  total condenser's distillate as saturated liquid (core#573, process-library#1924).
- I-08 Concept economics and plot plan (gate `layout-plot-plan`, class 5 estimate, screening TEA):
  not in this run's scope.
