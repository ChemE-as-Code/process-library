# Design decisions

Bromomethane (methyl bromide) from methanol and hydrobromic acid, library issue
ChemE-as-Code/process-library#1586. Concept stage: route and boundary, design basis, a PFD on an
independent balance script with closed mass and element balances, a DWSIM model of the
compressor and product condenser only, preliminary gate-to-gate LCI. One entry per decision:
what was decided, why, what was rejected, what it assumes. The numbers live in the YAML files
(`process/*.yaml`, `lca/lca.yaml`) and `scripts/balance.py`; this file keeps the reasons. Run of
2026-12-16 (cheme-as-code 1.17.0, DWSIM 9.0.5).

**Sources.** Open patents (read on the EPO register and Google Patents), PubChem-class identities,
the open `chemicals`/`thermo` packages, and one licensed article, Ullmann's Encyclopedia
"Bromine Compounds" (DOI 10.1002/14356007.a04_405), used for a handful of facts that are
restated in our own words with their section and page. No table, figure or passage of it is
reproduced. The issue states that the article names the route but gives no conditions, yields or
balances; that is also what the section says, so every operating number of this entry is a patent
value, a calculation or ASSUMED.

## Source register

| id | source | locator | read | used for |
|---|---|---|---|---|
| SRC-1 | Bromine Compounds Ltd., EP 0 446 537 A1 (1991), Process for preparing lower alkyl-halides, https://data.epo.org/publication-server/rest/v1.2/patents/EP0446537NWA1/document.html | claims, description, Examples 1 to 18 | full text (EPO register) | continuous reactive distillation of alcohol and aqueous HBr: HBr to alcohol above 3 mol/mol instantaneously, reactor acid 42 to 46 wt-% HBr, 118 to 123 C, water recycled to the column head, condensed distillate separated in phases; Example 13: methanol, 118 to 121 C, 44 to 46 wt-% HBr, bromomethane 99 to 99.9 %; distillates with 0.12 to 0.3 wt-% HBr and 0.3 to 0.5 wt-% alcohol; Example 18: anhydrous HBr gas cuts the distillate to 17 % of the volume |
| SRC-2 | Dow Chemical, US 3,682,805 (1972), https://patents.google.com/patent/US3682805 | description, Examples | full text (Google Patents, OCR partly garbled) | crude bromomethane carries methyl ether, methyl formate, methylal and methanol; water scrubber, calcium chloride drier or sulfuric acid scrubbing for the ether (route is a different one: photochemical bromine and methanol, not used) |
| SRC-3 | US 2,717,911 (alkyl bromides from bromine, methanol and sulfur), https://patents.google.com/patent/US2717911 | description | full text | route alternative, rejected (D-001) |
| SRC-4 | US 6,489,525 B1 (methyl chloride and sodium bromide), https://patents.google.com/patent/US6489525 | background, Examples 1 and 2 | full text | route alternative, rejected (D-001); background says methyl bromide is made from methanol, hydrobromic acid and sulfuric acid |
| SRC-5 | Bromine Compounds. Ullmann's Encyclopedia of Industrial Chemistry, Wiley-VCH, DOI 10.1002/14356007.a04_405, Sec. 1.4.6 Bromomethane, p. 11-12 | the section | read in full (local text-and-data-mining copy, used under the owner's decision of 2026-12-16; nothing copied) | the commercial route (hydrogen bromide with methanol; HBr may be generated in situ from bromine and a reducing agent; a newer continuous process with aqueous HBr over a silica-supported heteropolyacid; co-production with other brominations in methanol); boiling point 3.56 C and vapour pressure 189.3 kPa at 20 C (p. 11); solubility 1.75 g per 100 g solution at 20 C and normal pressure (p. 11); crystalline hydrate below 4 C (p. 11); consumption as an intermediate about 1 000 t in 1996, a small share of the world total (p. 11); Montreal Protocol schedule, non-agricultural use unrestricted if the compound is destroyed (Table 4, p. 12); dipole moment of the gas 1.81 D (property list, p. 11). The article's toxicology (Sec. 1.6) and exposure-limit table (p. 18) were NOT read for this entry |
| SRC-6 | Alekar et al. (2000), Indian Journal of Chemical Technology, Catalysis by heteropoly acids: a convenient route for the production of methyl chloride and methyl bromide | abstract only | abstract (the publisher page was unreachable) | the catalytic gas-phase variant SRC-5 names; no number used (D-001) |
| SRC-7 | `chemicals` 1.5.2 and `thermo` 0.6.1 (Caleb Bell and contributors), through `cheme chemistry thermo` and their Python API | formation enthalpies and entropies (ATcT, CRC), ideal-gas heat capacities (TRC fits, Poling), critical constants, vapour pressures, vaporisation enthalpies, liquid heat capacities | run 2026-12-16 | materials.yaml, scripts/balance.py |
| SRC-8 | hydrogen-bromide-1 (this library): S12 (48 wt-% acid, 313.15 K, 300 kPa(a)), D-009 (heat of solution of HBr, ASSUMED -72.0 kJ/mol, 48 wt-% acid cp 2.10 kJ/(kg K), ASSUMED) | its DESIGN.md and flowsheet | read | feed state and the acid's enthalpy |
| SRC-9 | IAPWS R7-97(2012), IF97 region 4 | saturation pressure and temperature | as used by hydrogen-bromide-1 | water vapour pressure at 313.15 K (7.385 kPa) and the LP steam level |

## D-001 Route and boundary (2026-12-16)
Decision: methanol with 48 wt-% hydrobromic acid in a continuous reactive still, bromomethane
taken overhead with the water, the aqueous condensate stripped of dissolved product, the gas
dried and freed of dimethyl ether in sulfuric acid, compressed and condensed to a liquid for
pressure storage. Boundary: methanol (methanol-1), 48 wt-% acid (hydrogen-bromide-1) and
98 wt-% sulfuric acid at the fence to liquid bromomethane in storage, the aqueous effluent and
the spent sulfuric acid. No acid generation, no storage or loading, no utilities generation.
Reason: SRC-5 names methanol with hydrogen bromide as the commercial basis, and SRC-1 gives the
only open continuous process with conditions (acid strength, temperature, distillate quality).
The acid from hydrogen-bromide-1 is the library's HBr producer, so the entry closes the chain
bromine-1 -> hydrogen-bromide-1 -> bromomethane -> the two consumers that buy it
(methylmagnesium-bromide-1, methyltriphenylphosphonium-bromide-1).
Rejected: (a) HBr generated in situ from bromine and a reductant (SRC-5; a sulfur or sulfur
dioxide route, SRC-3): chemistry this library does not model and which brings a sulfate effluent;
(b) bromomethane from methyl chloride and sodium bromide (SRC-4): 30 to 36 % conversion in an hour,
a different product basis; (c) the photochemical bromine/methanol route (SRC-2): carbon monoxide
by-product, no industrial reference; (d) the continuous heteropolyacid gas-phase variant (SRC-5,
SRC-6): only an abstract was read, no conditions, so it cannot be sized; (e) co-production with
other brominations (SRC-5): a boundary question for those plants, not a stand-alone route.
Not covered: the phase-out regime. SRC-5 (Table 4, p. 12) reports that the Montreal Protocol
restricts the fumigant uses, not use as a chemical intermediate where the compound is destroyed;
this entry makes the intermediate grade only and says nothing about fumigant volumes.

## D-002 Capacity and product (2026-12-16)
Decision: 500 kg/h liquid bromomethane (4 kt/a at 8000 h/a), ASSUMED. Product 99.99 wt-%
bromomethane, 0.012 wt-% dissolved dimethyl ether (calculated), water-free, stored as a liquid
under pressure.
Reason: SRC-5 reports a world consumption as an intermediate of about 1 000 t in 1996 (p. 11),
and no open plant size was found. The methylmagnesium-bromide-1 batch recipe doses about
1.69 kmol/h (160 kg/h) of bromomethane while it doses; the annual demand of neither library
consumer was totalled. 0.5 t/h is a plausible stand-alone fine-chemical unit that would cover
both with margin, not a derived size. Owner input needed (I-01).

## D-003 Feeds (2026-12-16)
Decision: pure liquid methanol at 298.15 K, 200 kPa(a) from the methanol-1 tank farm; hydrobromic
acid 48.0 wt-% at 313.15 K, 300 kPa(a), the state of hydrogen-bromide-1's product S12; sulfuric
acid 98 wt-% at ambient. All ASSUMED states.
Reason: the feeds are the products of library plants; a real methanol carries water below 0.1 wt-%
and the acid free bromine and bromide traces, none modelled.

## D-004 Reactive still R-101 (2026-12-16)
Decision: one heated still with a packed rectifying section and a dephlegmator, pot at 121 C
and 110 kPa(a) holding about 45 wt-% HBr, column head 370 K (97 C) at 105 kPa(a). Methanol and the
48 wt-% acid are fed continuously; with the acid at 45 wt-% in the pot and fed at 48 wt-% the pot
inventory is held by the net water leaving overhead, and no pot bleed is modelled.
Reason: SRC-1 (claims and Example 13) runs exactly this: instantaneous HBr to methanol above 3,
close to the HBr/water azeotrope, with the distillate (bromomethane and water) condensed and
separated. The head temperature follows from the water partial pressure (about 85 mol-% of the
vapour is water): ASSUMED 97 C, not calculated (no electrolyte package).
Assumes: no kinetics (SRC-1 shows the reaction is fast at HBr to alcohol above 3), no corrosion
or fouling, no heavy-ends build-up (pure feeds, no pot bleed).
Rejected: an acid-free route with sulfuric acid in the pot (SRC-4's background: large acid volumes
and a sulfate effluent); anhydrous HBr gas (SRC-1 Example 18 shows the distillate shrinking to 17 %
of the volume, a large steam saving, but needs a dry HBr source this library does not have; I-06).

## D-005 Chemistry, yield and effluent quality (2026-12-16)
Decision: CH3OH + HBr -> CH3Br + H2O with a 98.5 mol-% overall yield on methanol (ASSUMED);
0.5 mol-% of the methanol fed to dimethyl ether (2 CH3OH -> CH3OCH3 + H2O, ASSUMED); the
unconverted methanol leaves in the aqueous distillate at 0.3 wt-% (ASSUMED), the HBr slip at
0.2 wt-% (ASSUMED); HBr fed equals the bromomethane formed plus that slip.
Reason: SRC-1 gives distillate qualities for other alcohols (0.12 to 0.3 wt-% HBr, 0.3 to 0.5 wt-%
alcohol, above 95 % yield for isopropanol) but no overall methanol yield; the dimethyl ether and
unreacted methanol are the side streams the issue names. The values are inside those ranges, not
derived from them.
Effect: methanol 0.343 kg/kg (stoichiometric 0.337), HBr 0.854 kg/kg (0.852); the methanol loss
goes to the effluent. A 1 % change in the assumed yield changes the methanol and acid use by 1 %.

## D-006 Simulation scope, property package and cross-check (2026-12-16)
Decision: DWSIM 9.0.5 (Peng-Robinson) simulates only the compressor K-301 and the product
condenser E-301, with the dry gas S9 as a boundary stream. Everything upstream is excluded in
`process/simulation.yaml` and stays on `scripts/balance.py`, which the flowsheet cites and CI
re-runs.
Reason: `cheme process simulate --check` on the plant as drawn refuses the aqueous acids with
`cheme.process-sim-electrolyte [HBR, H2SO4]` ("no route models this electrolyte"; core's
electrolyte route covers NaCl-water and HCl-water only, `cheme process methods`). Beyond that
refusal, three further units are not modelled by this toolchain's route: (a) the overhead
condensation is a gas, water and bromomethane equilibrium with a crystalline hydrate below 4 C
(SRC-5, p. 11) and a possible second liquid, while DWSIM's flash here is vapour-liquid only;
(b) the stripper is a dissolved-gas stripping of an aqueous stream (the toolchain has only a
shortcut column); (c) the reactive still is a liquid-phase reaction in a boiling electrolyte, for
which no reactor with a boiling acid is available. No component was removed, no concentration
diluted and no recovery changed to avoid the refusal. The part that remains, a 99.97 mol-%
bromomethane gas, is a clean single-organic system.
Property package: `method_selection.facts` (pressure 4 bar(a), polar, no electrolyte, no
pseudocomponents, no interaction parameters needed, no liquid-liquid, no association; the dipole
moment of bromomethane is 1.81 D, SRC-5 p. 11) recommends, through the polar branch of the Carlson
tree, UNIFAC with a Redlich-Kwong vapour (UNIFAC-RK), Lyngby-modified UNIFAC and Dortmund-modified
UNIFAC. None of the three is executable on this route, so `simulation.yaml` records a
`substitution:` to Peng-Robinson: for a 99.97 mol-% single-component gas the activity
coefficients are unity and a cubic equation of state is equivalent. The model that runs is
Peng-Robinson; no fact is set to anything but its value for the system.
Primary simulator: DWSIM fills the plant's values where it runs (it filled none: every value
already comes from the script). The choice is one of reproducibility without a licence, not a
claim that DWSIM is more accurate (core ADR 0113).

Cross-check of the script against DWSIM, with the cause isolated by a small run (thermo 0.6.1,
the same ideal-gas heat capacities, once with the Peng-Robinson equation of state and once as an
ideal gas, same 95 to 400 kPa(a), 0.75 efficiency):

| quantity | script | DWSIM | difference | thermo PR run | thermo ideal-gas run | critical unit | source of the difference |
|---|---|---|---|---|---|---|---|
| Q5 K-301 shaft power | 8.344 kW | 8.196 kW | -1.8 % | 8.196 kW | 8.344 kW | yes (compressor is sized and costed from it) | model choice: the script treats the gas as ideal, DWSIM's Peng-Robinson adds the real-gas enthalpy and entropy departure; the thermo runs reproduce each side to 3 digits, so the heat-capacity data are the same |
| S11 outlet temperature | 432.0 K | 433.0 K | +1.0 K | 433.0 K | 432.1 K | yes (machine and cooler design temperature) | model choice, same cause |
| Q6 E-301 duty | 41.93 kW | 42.26 kW | +0.8 % | 42.26 kW | not run (script uses the liquid's vaporisation enthalpy at 298 K and a constant liquid heat capacity) | yes (condenser area) | model choice: real-gas gas enthalpy at 432 K and 390 kPa and the liquid's departure, against the script's ideal gas and constant-property liquid; DWSIM and thermo-PR agree to 0.002 kW |
| bubble pressure of the product at 313.15 K | 345.6 kPa (correlation, ideal solution) | 380.6 kPa (Peng-Robinson, thermo run; DWSIM condenses at 390 kPa(a)) | +10 % | | | yes (sets the compressor discharge pressure) | property data: PR with PSRK critical data overshoots bromomethane's vapour pressure; at 293.15 K it gives 199.4 kPa against 184.1 (correlation, 8.3 % high) and 189.3 kPa (SRC-5, p. 11, 5.3 % high) |

Reading (core ADR 0113): where two results differ, the unit is sized on the more demanding one and
both values are named. K-301 is sized on the script's 8.344 kW (DWSIM 8.196 kW) and its outlet
temperature on DWSIM's 433.0 K (script 432.0 K); E-301 is sized on DWSIM's 42.26 kW (script
41.93 kW). The power, duty and temperature differences are model-choice differences, open until
the real-gas departure is put into `scripts/balance.py` (I-11); the sizing values above are
written into the equipment list, the design basis and the flowsheet. Nothing from the simulation
is written into the script, the flowsheet's cited values or the LCI: that is the owner's decision.
The vapour-pressure difference is the one that matters. The bubble pressure of the product at
313.15 K is 345.6 kPa on the correlation and 380.6 kPa on Peng-Robinson. The governing figure is
Peng-Robinson's: E-301's 390 kPa(a) and K-301's 400 kPa(a) are MINIMUMS, with a margin over the
bubble pressure of 9.4 kPa (2.5 %) and 19.4 kPa (5.1 %) on PR and 44.4 kPa (13 %) and 54.4 kPa
(16 %) on the correlation. The data (SRC-5, thermo) support the correlation, but the pressures
are not lowered on that basis. It is a property-data difference to be settled with measured vapour
pressures (I-08). The plant is not called final while I-08 or I-11 is open.
Not a simulator difference: the head temperature of R-101 (97 C) is an ASSUMED value that no
package here can check; if a model later predicts another, the assumption was wrong.

## D-007 Condensation and stripping (2026-12-16)
Decision: E-101 cools the overhead to 40 C at 100 kPa(a) against cooling water; the gas leaves
saturated with water (7.385 kPa, 7.4 mol-%), the water-rich condensate carries the HBr and
methanol slip and dissolved bromomethane at 1.75 g per 100 g solution (SRC-5, p. 11, the 20 C
value applied at 40 C, an upper bound because solubility falls with temperature). C-101 is a
reboiled stripper (3 wt-% boil-up, 99.9 % of the dissolved bromomethane stripped, ASSUMED) whose
overhead returns to R-101's head. Effluent: 18 mg/kg bromomethane.
Reason: without the stripper 10 kg/h (2 % of the product) of an ozone-depleting gas would leave in
the effluent; SRC-1 only says the surplus water is discarded. The patent's reflux (water to the
column head) is the same principle: the dissolved gas is re-vaporised.
Reflux: the reflux ratio 1.0 mol/mol of the net overhead water (ASSUMED, inside the 0.4 to 1.7
of SRC-1) is not drawn as a loop; its boil-up is in Q1 (782.98 kW of 432 net plus 351 reflux) and
its condensation in Q2 (350.99 kW cooling water). Q1 and Q2 therefore rest on that ASSUMED ratio
and are not a calculated duty.
Not modelled: HBr and methanol carry-over into the gas (they are all in the condensate), a wash
tower, hydrate formation (the condenser stays above 4 C by design).

## D-008 Acid drying and dimethyl ether removal (2026-12-16)
Decision: a packed tower with circulating, cooled sulfuric acid: 98 wt-% make-up, spent at
90 wt-% (91.6 kg/h make-up, 99.7 kg/h spent), gas dry to zero water and 90 % of the dimethyl
ether absorbed (ASSUMED). Spent acid to regeneration or neutralisation outside the boundary.
Reason: SRC-2 names a calcium chloride drier and a sulfuric acid scrub for methyl ether in crude
bromomethane; it gives no efficiency or acid strength. Sulfuric acid does both jobs.
Assumes: no bromomethane lost in the spent acid; the absorbed ether is counted as dissolved
dimethyl ether, not as the methyl hydrogen sulfate it partly becomes. Duty Q7 (4.77 kW) is the
latent heat of the absorbed water only; the heat of dilution is not estimated.

## D-009 Compression and condensation (2026-12-16)
Decision: K-301 compresses the dry gas from 95 to 400 kPa(a) (isentropic efficiency 0.75
ASSUMED), E-301 condenses it at 40 C and 390 kPa(a) against cooling water 25/35 C. All of it
condenses: the dry gas holds no non-condensable, so the product's bubble pressure at 313.15 K is
below the condenser pressure. The design case therefore has no vent.
Two values for that bubble pressure exist (core ADR 0113): 345.6 kPa(a) from the thermo vapour
pressures (an ideal solution of bromomethane and dimethyl ether) and 380.6 kPa(a) from
Peng-Robinson, the model DWSIM runs (D-006; the article gives 189.3 kPa at 20 C, where PR is 5 %
high and the correlation 3 % low). The rule is the more demanding result: the Peng-Robinson value
governs, and 390 kPa(a) at E-301 and 400 kPa(a) at K-301 are MINIMUM pressures (margins 9.4 and
19.4 kPa on PR, 44.4 and 54.4 kPa on the correlation). Every item that carries these pressures
(K-301, E-301, S11, S12, the design basis) names both values and points to I-08.
Reason: bromomethane boils at 3.56 C (SRC-5, p. 11), so storing it as a gas is not practical.
Refrigerated condensation at atmospheric pressure was rejected: it needs a chilled brine below
-5 C and the compressor is only 8 kW.
Limit: a real condenser vents inerts (air in-leakage, nitrogen blanket); none is modelled, so no
vent loss is quantified (D-012).

## D-010 Utilities (2026-12-16)
Decision: LP steam 450 kPa(a), 421.1 K (SRC-9), as hydrogen-bromide-1; cooling water 25/35 C; power
for K-301 and a 5 kW allowance for pumps, instruments and analysers (ASSUMED). Per kg of product:
steam 2.84 kg (1.67 kWh), cooling water 1.60 kWh, power 0.027 kWh. The steam is dominated by
boiling off the water of the feed acid and of the reaction (5.88 kmol per kmol of product, net of
the stripper return) and its reflux; the gross boil-up at the still head, including the stripper
return, is 6.07 kmol of water per kmol of product (scripts/balance.py, S3). The condensers return
the same heat to cooling water. No heat integration (I-06). 2.84 kg of steam per kg of product is
high because of that water and the reflux; it is this route's figure at 48 wt-% acid, not a floor.
The anhydrous-HBr variant (SRC-1 Example 18, distillate 17 % of the volume) is the obvious saving
and is not modelled.

## D-011 Preliminary LCI (2026-12-16)
Decision: per kg of liquid bromomethane (functional unit product:MEBR), every foreground exchange
of the balanced flowsheet from `scripts/balance.py`, with backgrounds linked in the Atlas build
where the library holds them (methanol-1, hydrogen-bromide-1, the site utilities) and the rest
gaps (never 0). No co-product: no allocation. Excluded with reasons: the product condenser inert
vent (not modelled), storage breathing, equipment leaks, start-up and shutdown, and the ozone-
depleting-substance emissions from them, which the issue asks to be accounted: they are NOT
estimated here (D-012, I-04). The one calculated bromomethane loss is 0.01 kg/h in the aqueous
effluent (18 mg/kg).
Cut-off consumables: none claimed; the spent sulfuric acid and the aqueous effluent are the waste
exchanges (product:SPENT, product:EFF).

## D-012 Hazards and limits (2026-12-16)
Bromomethane is an ozone-depleting substance (the Montreal Protocol schedule, SRC-5 Table 4, p. 12)
and an acutely toxic gas (the article's toxicology section, Sec. 1.6, and exposure-limit table,
p. 18, were not read for this entry; the hazard is common knowledge for the compound and is to be
sourced). GHS classes were not compiled (no PubChem query run); the equipment and lines are to be
closed, leak-tested and vented to destruction. Hot 45 wt-% hydrobromic acid at 121 C attacks most
metals: glass-lined, tantalum, graphite or fluoropolymer-lined equipment. Methanol is flammable
and toxic; concentrated sulfuric acid and hydrogen bromide are corrosive. No HAZOP, P&ID, relief
or vent-destruction study at the concept stage; the reflux loop, the inert purge, the vent
destruction and the fugitive emissions are basic-engineering work.

## D-013 Balance and key figures (2026-12-16)
Per kg of bromomethane: 0.343 kg methanol, 1.780 kg 48 wt-% acid (0.854 kg HBr), 0.183 kg
98 wt-% sulfuric acid in; 1.106 kg effluent and 0.199 kg spent acid out; 98.5 mol-% of the
methanol to bromomethane. The plant's 1152.9 kg/h in and out and its Br and C close (script
check, `cheme process streams`: every block and step closes).

## D-014 Library entries (2026-12-16)
`coverage.yaml` rank 187 (`bromomethane`, family chlorinated-organics, the halogenated organics as
carbon-tetrabromide-1 and benzyl-bromide-1; 187 is the next contiguous rank on this branch;
other unmerged branches claim 187 to 189 too, so it renumbers to the first free rank at merge). `chemicals/chemicals.yaml` already held bromomethane,
methanol, hydrogen bromide, dimethyl ether and sulfuric acid: no registry change. Two KPIs
(methanol and 48 wt-% acid per kg) are added to `benchmarks/chlorinated-organics.yaml` as
`no_open_reference`: no open independent consumption figure was found (the patent gives no
consumptions), so only the stoichiometric floors are stated.

## D-015 The spent sulfuric acid leaves at the cut-off (2026-12-24)
Decision: `product:SPENT` (90 wt% acid with 0.56 wt% dimethyl ether) goes to the cut-off exclusion
`spent-sulfuric-acid`: the regenerator carries the regeneration and no acid credit is given.
Reason: regeneration is the first route D-008 names, and ADR 0054 takes the first route. An
output may not link to the acid supply (ADR 0042).
Not counted: the burden of neutralising the acid, the second route. If I-09 settles on it, the
link must change to a treatment (the library has none for this acid yet).

## D-016 Aspen Plus V14 cross-check of K-301 and E-301 and the bubble pressure (2026-12-25)
Decision: no design value changes. Aspen Plus V14 (Peng-Robinson, `process/aspen/bromomethane-1.inp`
and `.bkp`, core ADR 0097) models the same scope as DWSIM (D-006): the boundary stream S9 (500 kg/h,
313.15 K, 95 kPa(a), 99.97 mol-% bromomethane), K-301 (COMPR, isentropic, 400 kPa(a), 0.75) and E-301
(HEATER, 313.15 K, 10 kPa drop). Aspen found both compounds in its databank (METHYL-BROMIDE, DIMETHYL-ETHER).
The run had no error or warning.

| value | Aspen | DWSIM | script | Aspen against DWSIM | against script |
|---|---|---|---|---|---|
| K-301 shaft power | 8.173 kW | 8.196 kW | 8.344 kW | -0.3 % | -2.1 % |
| S11 temperature | 433.27 K | 433.02 K | 432.0 K | +0.25 K | +1.3 K |
| E-301 duty | 41.47 kW | 42.26 kW | 41.93 kW | -1.9 % | -1.1 % |
| bubble pressure, S12 at 313.15 K, Peng-Robinson | 349.0 kPa | 380.6 kPa | - | -8.3 % | - |
| bubble pressure, S12 at 313.15 K, Aspen databank vapour pressure (IDEAL) | 349.9 kPa | - | 345.6 kPa (correlation) | - | +1.2 % |

Classification (core ADR 0113):
- Power, against the script (-2.1 %) and S11 temperature against the script (+1.3 K): model choice,
  the script's ideal gas against the real-gas Peng-Robinson of both simulators (I-11). Against DWSIM
  (-0.3 %, +0.25 K): property data, small, below the listing threshold.
- E-301 duty: -1.9 % against DWSIM is property data (the two Peng-Robinson implementations take
  different pure-component constants for the liquid and the vapour enthalpy); -1.1 % against the
  script is model choice (I-11). The more demanding value for sizing stays DWSIM's 42.26 kW for
  E-301 and the script's 8.344 kW for K-301 (D-006), both unchanged.
- Bubble pressure: Aspen's Peng-Robinson, 349.0 kPa, is 8.3 % below DWSIM's 380.6 kPa and 1 % above
  the correlation; Aspen's databank vapour pressure gives 349.9 kPa, 1.2 % above the correlation.
  The difference between the two Peng-Robinson results is property data: Aspen's databank
  constants of bromomethane against the PSRK critical data DWSIM takes (D-006). Three sources
  (correlation, Aspen Peng-Robinson, Aspen databank) lie within 1.3 % of each other, DWSIM's is the outlier.
  The more demanding value, DWSIM's 380.6 kPa, still governs the sizing, so 390 and 400 kPa(a) stay.
Finding, not a change: on Aspen's values E-301 at 390 kPa(a) has 40 kPa (11 %) and K-301 at
400 kPa(a) 51 kPa (14 %) over the bubble pressure, against 9.4 kPa (2.5 %) and 19.4 kPa (5.1 %)
on DWSIM's. Lower pressures are possible only if the property data are settled on measured data
(I-08); the pressures are not changed here.
Aspen's flashes `BP-PR` and `BP-ID` are in the input file. The mapped record
(`cheme process crosscheck aspen-plus --record`) is not written: every value of S11, S12, Q5 and
Q6 is `assumed` (the balance script), so the Aspen outputs hit `cheme.aspen-mapping-target-protected`
and no cell is cleared for the comparison (library #2066, open: how to record it).

## ASSUMED values (summary)
1. Capacity 4 kt/a, 8000 h/a (D-002). 2. Feed purities and states (D-003). 3. Pot 121 C, head 97 C,
pressures (D-004). 4. Overall yield 98.5 %, 0.5 % to dimethyl ether, distillate HBr 0.2 and
methanol 0.3 wt-% (D-005). 5. Reflux ratio 1.0, not drawn (D-007). 6. Dissolved bromomethane at the
20 C solubility (D-007). 7. Stripper 3 wt-% boil-up and 99.9 % stripped (D-007). 8. Dryer: 98 to
90 wt-%, water and 90 % of the ether absorbed, no bromomethane lost (D-008). 9. Compressor
efficiency 0.75, discharge 400 kPa(a), condenser 40 C and 10 kPa drop (D-009). 10. Heat of solution
of HBr -72.0 kJ/mol and acid cp 2.10 kJ/(kg K), as hydrogen-bromide-1 D-009 (SRC-8). 11. Utility levels
and the 5 kW allowance (D-010). 12. Stream temperatures and pressures between units (flowsheet).

## Open items
- I-01 Capacity and product specification: owner input (D-002).
- I-02 Yield and distillate quality: no open overall methanol yield or dimethyl ether selectivity
  (D-005); measured or licensor data replace them.
- I-03 Carry-over of HBr and methanol into the gas, a wash tower or a caustic polish, and the
  hydrate risk at the condenser; no vapour-liquid-liquid model here (D-007).
- I-04 Ozone-depleting-substance accounting: inert vent, storage breathing, loading, fugitives,
  start-up (D-009, D-011, D-012). The issue asks for it; not estimated here.
- I-05 Hazards: GHS compilation, HAZOP, vent destruction, relief (D-012).
- I-06 Steam use and heat integration; anhydrous-HBr operation (SRC-1 Example 18) (D-004, D-010).
- I-07 An electrolyte package in the toolchain for HBr-water and sulfuric acid-water, so that
  R-101, E-101, C-101 and C-201 can be simulated; until then they stay on the script (D-006).
- I-08 Settle the bromomethane vapour pressure of Peng-Robinson against measured data before the
  compressor discharge pressure is fixed (D-006). Aspen Plus evidence (D-016): bubble pressure
  at 313.15 K 349.0 kPa (Peng-Robinson) and 349.9 kPa (databank vapour pressure), next to 345.6 kPa
  on the correlation and 380.6 kPa in DWSIM; DWSIM is the outlier. Still open: not settled on
  measured data, the pressures stay.
- I-09 Fate of the spent sulfuric acid and of the absorbed dimethyl ether (D-008).
- I-10 Draw the reflux loop and the stripper return explicitly (D-007).
- I-11 Ideal-gas against real-gas basis of the compressor power, outlet temperature and condenser
  duty (script 8.344 kW, 432.0 K, 41.93 kW; DWSIM 8.196 kW, 433.0 K, 42.26 kW; D-006). Settle by
  putting the Peng-Robinson departure functions into `scripts/balance.py`, then size on the result.
