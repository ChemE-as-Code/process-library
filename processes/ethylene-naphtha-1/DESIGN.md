# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.

This is a **concept** entry (issue ChemE-as-Code/process-library#1905, tracker #1887):
`maturity: concept`, `validation.status: unreviewed`. It was written by an AI agent and has had
no human review. Values marked ASSUMED are choices of this study with a one-line reason, not
client, licensor or vendor data.

**Open sources only.** Every number comes from an open source in the register below or is
calculated from them, or is marked ASSUMED. No encyclopaedia (Ullmann's, Kirk-Othmer), licensed
database (ecoinvent or commercial property data) or licensor data is used. Facts and numbers are
in our own form; no table, figure or passage is copied. The Rotterdam dataset is CC BY 4.0 and is
attributed in `NOTICE.md`.

## Source register

| id | source | what is used | kind |
|---|---|---|---|
| BREF | European Commission JRC (2017) Best Available Techniques Reference Document for the Production of Large Volume Organic Chemicals (LVOC BREF), JRC109279, doi:10.2760/77304 | Table 3.3 once-through yields of light naphtha and ethane (its gas-oil column only to show the trend with heavier feed); Table 3.2 sulfur of naphtha (average); section 3.3.4 specific energy (12 GJ/t HVC with its HVC definition, 26 GJ/t ethylene, the split between cracker, compression and separation); section 3.3.4.2 dilution steam ratio of liquid feeds (up to 0.85 kg/kg); Tables 3.4 and 13.1 flue gas NOx, CO and dust of cracking furnaces | EU BREF (reuse with attribution) |
| ROT | Tan, Ibarra-Gonzalez, Nikolic, Ramirez Ramirez (2024) Representative model of the Port of Rotterdam input data, 4TU.ResearchData, doi:10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545, CC BY 4.0 | node O1: feed rate and pseudo-cuts, steam, caustic, aromatics outputs, annual basis; for comparison only: ethylene and propylene outputs, feed carbon content, electricity supply, flue gas CO2, the Na2S of the spent caustic outputs, the C3 purge to fuel; see NOTICE.md | open dataset |
| ROT-P | Tan et al. (2024) Circular Economy and Sustainability, doi:10.1007/s43615-024-00410-5 | cited as the dataset's paper; not read beyond its metadata | peer-reviewed |
| IPCC | IPCC (2006) Guidelines for National Greenhouse Gas Inventories, Vol. 2 ch. 2, Table 2.3 (gaseous fuels, stationary combustion in manufacturing) | CH4 1 g/GJ and N2O 0.1 g/GJ of gas firing (default factors, used as a proxy for the fuel gas) | agency |
| AP42 | US EPA AP-42 section 1.4 (natural gas combustion), Table 1.4-2 note c | all particulate matter of gas firing is below 1 um (PM2.5 mapping) | agency |
| SZARGUT | Szargut, Morris, Steward (1988) Exergy analysis of thermal, chemical and metallurgical processes, reference environment model II | standard chemical exergies of the elements (D-020) | book, facts only |
| THERMO | thermo 0.6.1 and chemicals (Python, MIT), CoolProp (MIT) | ideal-gas formation enthalpies, entropies, heat capacities, vapour pressures and enthalpies of vaporisation; water and steam | open package |
| LIB | this library: processes/ethylene-1 (ethane formation reactions and lumping), refinery-distillation-1 (naphtha), chlor-alkali-1 (caustic soda), ADR 0056 (exported steam) | links and conventions | library |

## D-001 Route: naphtha steam cracking with front-end caustic wash (2026-12-17)
Decision: thermal steam cracking of full-range naphtha in fired tubular furnaces, transfer line
exchangers, oil and water quench, five-stage cracked gas compression with a caustic wash,
molecular sieve drying, a front-end demethaniser with a cold box, deethaniser, acetylene
converter and C2 splitter, depropaniser, MAPD converter, C3 splitter and debutaniser.
Reason: the issue (#1905) asks for the naphtha cracker that makes ethylene, propylene, the C4
cut, pyrolysis gasoline and fuel oil. The BREF (section 3.2.2) describes these steps and names the
front-end demethaniser as one of three usual arrangements, with drying on molecular sieves after
the last compression stage and the alkynes hydrogenated between the fractionation steps.
Rejected: a front-end deethaniser or depropaniser sequence (an equal choice at concept level, no
open data to rank them); a kinetic furnace model (no open, qualified naphtha kinetics in the
tools, D-005).
Assumptions: the sequence is not optimised.

## D-002 Capacity, operating time and product grades (2026-12-17)
Decision: 3000 kt/a of naphtha (375 t/h) at 8000 h/a, ROT node O1 FS-NAP and the model's annual
basis. The ethylene output (963.4 kt/a) follows from the yields. Polymer-grade ethylene with
0.05 mol% ethane and polymer-grade propylene with 0.5 mol% propane (ASSUMED: the usual polymer
grades, only the main impurity modelled); crude C4, raw pyrolysis gasoline and pyrolysis fuel oil
leave the boundary untreated.
Reason: the brief asks to size on the Rotterdam node; the feed is the quantity it gives directly.
Rejected: sizing on ethylene (the node's 878 kt/a would then imply its own, different yields).
Assumptions: product grades ASSUMED; product compression and storage are outside the boundary.

## D-003 Surrogate naphtha (2026-12-17)
Decision: the naphtha is a surrogate of n-C5 to n-C10 paraffins, methylcyclohexane and toluene
(design-basis feed composition). The paraffins take ROT's FS-NAP pseudo-cut mass fractions
grouped by carbon number; aromatics are 10 wt% (ASSUMED: a typical paraffinic straight-run
naphtha, the node does not split PONA); the naphthene share (21.3 wt%) is fitted so that the
feed's H/C ratio equals that of the BREF light-naphtha yield slate, which makes the lumped
reaction of D-005 close on the elements. Sulfur 0.018 wt% (BREF Table 3.2 average), carried as
methanethiol and cracked to H2S.
Reason: the tools need defined components; the H/C fit makes the yields and the feed consistent
without inventing a PONA analysis. Because the light-naphtha slate stands in for this full-range
feed (ASSUMED, D-005), the feed is fitted to the yields, not the yields to the feed.
Deviation from ROT: the node states the feed's carbon content, 83.9 wt% C (about 16 wt% H, an
essentially paraffinic feed, 2516 kt/a of carbon). The fitted surrogate has 84.9 wt% C and 15.1
wt% H (2547 kt/a of carbon, 1.2 % more): the naphthene and aromatics shares follow the BREF
slate's H/C, not the node's elemental data (D-021).
Rejected: ROT's pseudo-components as such (no properties in the library's component set).
Assumptions: aromatics 10 wt% ASSUMED; the naphthene share is a fit, not data.

## D-004 Furnace conditions (2026-12-17)
Decision: dilution steam 0.5 kg/kg naphtha (ROT FS-STEAM 1500 kt/a over FS-NAP), coil outlet
840 C and 200 kPa(a) (ASSUMED: a high-severity choice consistent with an ethylene-rich slate;
the BREF yield table states no conditions), crossover 600 C (ASSUMED), ethane recycle coil with
0.3 kg/kg steam (ASSUMED: lighter feeds take less steam; the BREF, section 3.3.4.2, says the
ratio can be lower for ethane than the up to 0.85 kg/kg of liquid feeds).
Reason: the coil outlet state sets the coil duty (sensible heat plus reaction enthalpy).
Assumptions: the number of furnaces, coil design and run length are not chosen; decoking is not
modelled.

## D-005 Yields and lumps (2026-12-17)
Decision: one conversion step per coil. The naphtha coil makes the BREF Table 3.3 once-through
light-naphtha slate (wt% of feed), keyed on n-octane with conversion 1.0 (the lump that limits
after core rounds the propagated coil inlet to 6 digits; the whole feed cracks); the ethane coil
makes the BREF ethane slate (56 wt% ethylene per pass, 70 % conversion) as the ethane formation
reactions of processes/ethylene-1. Lumps: propadiene for MAPD, 1-butene for the butylenes,
isoprene for the C5 non-aromatics, methylcyclohexane for C7+ non-aromatics, naphthalene and
chrysene for the fuel oil cuts. The BREF's 10.5 wt% aromatics are split into benzene, toluene
and C8 aromatics (as p-xylene) in the proportions ROT node O1 makes them (233.65, 99.41 and
90.47 kt/a, derived from its outputs less its pygas and reformate imports). Ethane is recycled
to extinction; propane goes to fuel.
The light-naphtha column is applied to the full-range Rotterdam feed (ROT FS-NAP has pseudo-cuts
up to about 195 C, 46 wt% from the 86 C cut up): ASSUMED, because no open full-range slate was
read. Support: the node's own ethylene and propylene per naphtha on this feed are within 3 % of
the light-naphtha slate (D-021). Sensitivity: the BREF's own columns show that heavier feeds give
less ethylene and more heavy liquids (gas oil 20.6 wt% ethylene against 28.4 for light naphtha);
the node data do not show such a shift for this feed, so no direction of error is claimed.
Reason: a sourced light-naphtha slate applied to a full-range feed (ASSUMED); a kinetic model
would need data and validation the entry does not have.
Deviation from ROT: the result is 32.1 wt% ethylene (ROT 29.3 wt%) and 17.0 wt% propylene (ROT
16.6 wt%). The BREF slate alone gives 28.4 and 16.5 wt% once through; the ethane recycle adds
3.2 wt% of ethylene and the acetylene hydrogenation 0.6 wt% (D-011). The node's own cracker
model has its own slate; we did not reproduce it (benchmarks/olefins.yaml records both values).
Assumptions: the light-naphtha slate for a full-range feed (ASSUMED, above); the lump choices;
ethane recycle to extinction; propane to fuel (ROT also burns its C3 purge, WS-FG).

## D-006 Balance script (2026-12-17)
Decision: `scripts/balance.py` (run with `cheme run`) solves the surrogate, the lumped
stoichiometry, the converged ethane recycle, the separations (specified splits) and the duties
with thermo/CoolProp data; its values are entered in `process/flowsheet.yaml` as `assumed` with
the script as source, and `cheme process propagate --fill` computes the pass-through streams.
The script closes every element (C, H, O, N, Na, S) and the total mass (1582.2 t/h in and out).
Reason: core has no qualified property package for cracked gas (D-012); a transparent script is
reviewable.
Assumptions: sharp splits by component lump.

## D-007 Heat recovery: TLE, quench, dilution steam and SHP steam (2026-12-17)
Decision: TLEs cool the cracked gas to 400 C (ASSUMED) raising SHP steam at 11500 kPa(a) and
520 C (ASSUMED) from boiler feed water at 115 C (ASSUMED), together with the convection section.
The primary fractionator recovers quench oil heat down to 200 C (ASSUMED) into the dilution
steam generator (overhead 105 C, ASSUMED); MP steam (1800 kPa(a), ASSUMED level) tops it up. The
quench water tower cools the gas to 40 C at 150 kPa(a) (ASSUMED). Dilution steam at 550 kPa(a)
(ROT FS-STEAM); process water returns at 90 C (ASSUMED); 3 % of it is purged as blowdown
(ASSUMED). The SHP steam (560 t/h, 454 MW above feed water) is exported (D-015).
Assumptions: as marked; dissolved hydrocarbons and the water-gasoline emulsion are not modelled.

## D-008 Cracked gas compression (2026-12-17)
Decision: five stages to 3600 kPa(a) (ASSUMED, the usual front-end demethaniser pressure), equal
pressure ratios, isentropic efficiency 0.78 (ASSUMED), intercooling to 40 C with cooling water,
condensate returned to the dilution steam system.
Assumptions: as marked; hydrocarbon condensate in the interstage drums is not modelled.

## D-009 Caustic wash (2026-12-17)
Decision: H2S is removed with caustic soda after the third stage (H2S + 2 NaOH -> Na2S + 2 H2O).
The caustic dose is ROT's: 17.79 kt/a of 50 wt% solution from the chlor-alkali node (PS-NAOH);
the NaOH beyond the sulfide stands for the CO2 the wash takes up, which the slate does not
carry (ASSUMED). The spent caustic goes to wastewater treatment.
Deviation: ROT's sodium balance implies about 0.084 wt% sulfur; we keep the BREF average of
0.018 wt% (D-003), so most of the caustic leaves unreacted.
Assumptions: the free NaOH as a CO2 stand-in; no spent caustic oxidation.

## D-010 Separations (2026-12-17)
Decision: specified splits. Demethaniser: 0.3 % of the ethylene lost to the overhead (ASSUMED);
hydrogen for the converters at 95 mol% (ASSUMED); C2 splitter pasteurisation vent 0.2 % of the
ethylene (ASSUMED); 1 mol% ethylene in the ethane recycle and 5 mol% propylene in the propane to
fuel (ASSUMED); debutaniser and depropaniser sharp. The tail gas, vents and propane are the
furnace fuel.
Assumptions: as marked; product specifications reduced to the main impurity.

## D-011 Acetylene and MAPD hydrogenation (2026-12-17)
Decision: tail-end acetylene converter and MAPD converter, adiabatic (process/simulation.yaml),
hydrogen 1.5 mol per mol alkyne (ASSUMED), full conversion with 80 % to ethylene / 20 % to ethane
and 90 % to propylene / 10 % to propane (ASSUMED selectivities).
Assumptions: as marked; green oil is not modelled.

## D-012 No property package (2026-12-17)
Decision: no simulation by DWSIM; core's `props` package is not qualified for this mixture.
Properties are ideal gas plus pure-component vaporisation enthalpies from thermo.
Reason: the brief allows lumped sections with calculated energy at concept level.
Assumptions: ideal mixing; no VLE.

## D-013 Firebox (2026-12-17)
Decision: the furnaces burn only the plant's own fuel gas (tail gas, vents, propane; no natural
gas import, no export), complete combustion with 15 % excess air (ASSUMED, about 3 vol% O2 dry),
stack 120 C (ASSUMED), casing loss 1.5 % of the LHV (ASSUMED). Fired duty 867.6 MW (LHV).
Reason: the fuel balance closes within the plant (the tail gas is 57.6 t/h); this is the usual
self-sufficient cracker.
Assumptions: as marked.

## D-014 Refrigeration, columns and utility levels (2026-12-17)
Decision: column condenser duties from (reflux ratio + 1) times the overhead's vaporisation
enthalpy; reflux ratios ASSUMED (demethaniser 0.5, deethaniser 1, C2 splitter 4, depropaniser 1,
C3 splitter 15, debutaniser 1); condensers at -100, -15, -30, 45, 45 and 45 C (ASSUMED);
the deethaniser, depropaniser, C3 splitter and debutaniser reboilers equal their condensers and
take LP steam. Refrigeration power from a COP of 60 % of Carnot (ASSUMED) with condensing at
40 C (ASSUMED); 70 % of the chilling duty at the propylene level (ASSUMED).
LP steam 450 kPa(a), MP steam 1800 kPa(a), cooling water 25/35 C (ASSUMED levels).
Left out: the reboilers of the C2 splitter (about 54.8 MW, equal to its condenser Q503) and the
demethaniser (about 3.2 MW) are not modelled. They work below ambient; on a cracker they are
usually heated by condensing propylene refrigerant and by chilling the feed, so the heat their
condensers take is pumped back into the column rather than rejected. As modelled, all of it goes
to cooling water (Q403) and the refrigeration lifts it to 40 C. Modelled as refrigerant
condensing, cooling water would fall by about 58 MW (Q403 from 226 to about 168 MW) and
refrigeration power by roughly 16 MW (88 to about 72 MW; an estimate with the same COP rule and
the heat delivered at 5 C instead of 40 C). Power and cooling water are therefore upper
estimates, and this is part of why the refrigeration power is 2.1 times the cracked-gas
compressor's (I-02).
Reason: no column or refrigeration cycle model at concept stage.
Assumptions: as marked. The power, LP steam and cooling water rest entirely on these.

## D-015 Electric drives and steam export (2026-12-17)
Decision: the cracked gas and refrigeration compressors are electric (129.8 MW shaft power,
ASSUMED), and the SHP steam is exported (ASSUMED). Real crackers drive the compressors with
SHP steam turbines; ROT's node takes 47 MW of electricity only, which is consistent with turbine
drives.
Reason: the library counts steam and power separately (ADR 0056); electric drives keep the
inventory transparent, and the exported steam is a co-product of the allocation (D-020). A
turbine-driven variant would roughly swap the power for part of the steam export.
Assumptions: the drive choice ASSUMED.

## D-016 LCI scope (2026-12-17)
Decision: a gate-to-gate foreground inventory of the concept flowsheet (`lca/lca.yaml`,
`cheme assess lca --write`). In: naphtha (refinery-distillation-1), caustic soda
(chlor-alkali-1), boiler feed water, combustion air (free), power, MP and LP steam (as heat),
cooling water. Out: the five hydrocarbon products and the SHP steam (allocated, D-020), flue gas
emissions (D-017), blowdown and spent caustic to wastewater treatment. Excluded and declared:
SOx (the sulfur leaves as Na2S), decoking emissions, fugitive VOC, flaring, the effluents' own
emissions after treatment. Construction, catalysts and the molecular sieves are not counted.
Reason: the brief's LCI scope; gaps are reported, never zero.

## D-017 Emissions (2026-12-17)
Decision: CO2, H2O, N2, O2 of the flue gas from the combustion balance (148.8 t/h CO2, 1.236 t
per t ethylene unallocated). NOx, CO and dust from BREF cracking-furnace concentrations
converted with the flue gas volume of this balance (268.8 Nm3 dry at 3 % O2 per GJ): NOx
26.88, CO 13.44, dust 1.91 g/GJ. CH4 1.0 and N2O 0.1 g/GJ from IPCC 2006 gas firing defaults
(a proxy: the fuel gas is not natural gas). Dust mapped to PM2.5 (AP42). Hydrocarbons lost to
fuel are burnt, not emitted; the demethaniser and vent losses are burnt too.
Assumptions: the IPCC proxy (ASSUMED); the BREF concentrations stand for this plant's furnaces.

## D-018 Energy check against the BREF (2026-12-17)
Result: fired duty 25.9 GJ/t ethylene and 11.9 GJ/t HVC on the BREF's HVC definition
(ethylene, propylene, butadiene, butylenes and aromatics; the small C5 non-aromatics left out,
which would lower it a little), 12.9 GJ/t on the narrower ethylene, propylene, butadiene and BTX
(scripts/balance.py prints both). BREF world averages: 26 GJ/t ethylene and 12 GJ/t HVC,
feedstock excluded, for the whole plant; the cracker section alone 13.5 to 16.2 GJ/t. Shaft
power 3.88 GJ/t ethylene: the cracked-gas compressor 1.25 GJ/t and the refrigeration 2.63 GJ/t.
The BREF's bands are not like for like with shaft power alone: its 3.5 to 5.2 GJ/t for the
fractionation and compression of the cracker gases and its 6.3 to 7.3 GJ/t for the separation of
products are whole-section energy uses. The refrigeration figure is an upper estimate (D-014,
reboilers of the C2 splitter and demethaniser left out). The firing is
high against the cracker-section range because the plant burns all its methane and hydrogen
and exports 454 MW of SHP steam (13.6 GJ/t); net of the export, the energy use (fired, power,
MP and LP steam) is about 21.5 GJ/t ethylene.
Reason: the BREF figures are the only open energy benchmark read; they are not converted into a
KPI because the fuel is internal (benchmarks/olefins.yaml).

## D-019 Convection-section duty written by core (2026-12-17)
Decision: H102 (the convection section raising SHP steam) has an `energy_port` (ADR 0059): core
writes Q102 from the furnace's conversion-step duty less the coil duties Q101, Q104 and the
casing loss Q105. Core's 239592.0 kW and the script's 239592.8 kW agree.

## D-020 Exergy allocation (2026-12-17)
Decision: exergy over ethylene, propylene, crude C4, pyrolysis gasoline, pyrolysis fuel oil and
the exported SHP steam (the library's rule for exported steam, ADR 0056). Standard chemical
exergies from the stream compositions: 48524, 47581, 46927, 43761 and 40802 kJ/kg (ideal-gas
formation enthalpies and entropies of THERMO, element exergies of SZARGUT, 298.15 K, mixing and
condensation neglected, about 1 %). The steam's exergy is core's (its ADR 0105): the Carnot
factor at the mean temperature Tm = dh/ds of raising the 520 C steam from the BFW at 115 C
(D-007, the HPS utility's return_temperature), Tm 570 K, 0.477 kWh or 1717 kJ per kWh.
Shares (lca/results.md): ethylene 37.6 %, propylene 19.5 %, crude C4 12.7 %, pyrolysis gasoline
16.6 %, fuel oil 8.5 %, steam 5.0 %. Climate change 0.466 kg CO2-eq per kg ethylene allocated
(1.237 unallocated, direct emissions only in the foreground). The curated entry in the library's
lci/mappings.yaml `allocation:` records the method as the library's rule (physical-exergy, ADR
0056), as for ethylene-1.
Rejected: mass (cannot include the steam in kWh); price (no sourced prices).

## D-021 Use of the Rotterdam node O1 and deviations (2026-12-17)
Used from ROT (each value cited where used, NOTICE.md): feed rate, cut distribution, feed state,
steam ratio and pressure, caustic dose, annual hours, aromatics split. Cross-checked against
the BREF: the node's ethylene and propylene per naphtha (0.293, 0.166) are within 3 % of the
BREF once-through slate (0.284, 0.165); the node's sulfur, implied by its caustic, is above the
BREF average (D-009); the node's 0.5 kg steam per kg naphtha is within the BREF's "up to 0.85"
for liquid feeds (section 3.3.4.2). Used for comparison only (NOTICE.md): the node's electricity
supply (about 47 MW, D-015), its flue gas CO2 (WS-FLUE, about 1840 kt/a), the Na2S of its spent
caustic outputs (WS-EFF, WS-WW2; the implied sulfur of D-009), its C3 purge to fuel (WS-FG,
D-005) and its feed carbon content (D-003).
Deviations: (1) yields from the BREF light-naphtha slate, not the node (D-005, ASSUMED for a
full-range feed), with ethane recycle; (2) no
butadiene extraction (crude C4 leaves; butadiene-1 takes it), no aromatics extraction or
pygas hydrotreating (issue #1906), no pygas and reformate imports, no C9+ and cyclopentadiene
products; (3) electric drives instead of the node's turbines (D-015); (4) sulfur from the BREF
(D-009); (5) the node's flue gas (about 1840 kt/a CO2) includes its aromatics and C4 units, ours
(1191 kt/a) the cracker only; (6) the surrogate feed is poorer in hydrogen than the node's
(84.9 against 83.9 wt% C; 2547 against 2516 kt/a of carbon), because its naphthene and aromatics
shares are fitted to the BREF slate's H/C (D-003).

## ASSUMED values (summary)

46 values or choices are ASSUMED, each with its reason above: aromatics 10 wt% (D-003);
coil outlet temperature, coil pressure, crossover temperature, ethane-coil steam ratio (D-004);
the BREF light-naphtha slate for the full-range feed, lump choices, ethane recycle to extinction
(D-005); polymer-grade impurities of ethylene and
propylene (D-002); TLE outlet, SHP pressure and temperature, BFW temperature, quench oil end
temperature, fractionator overhead, quench tower temperature and pressure, process water
temperature, blowdown fraction, MP steam level (D-007); CGC pressure, stage count, efficiency
(D-008); free NaOH as CO2 stand-in (D-009); demethaniser ethylene loss, hydrogen purity, vent
loss, ethylene in the recycle, propylene in the propane (D-010); hydrogen excess and the two
selectivities (D-011); excess air, stack temperature, casing loss (D-013); reflux ratios and
condenser temperatures, Carnot fraction, condensing temperature, propylene-level share, LP
steam and cooling water levels (D-014); electric drives and steam export (D-015); the IPCC
proxy (D-017).

Of the about 1175 MW of energy input, the fired duty (868 MW, 74 %) follows from the sourced
light-naphtha yields (ASSUMED for this feed) and feed with ASSUMED coil, quench and firebox conditions; the power, MP and LP steam
(about 306 MW, 26 %) rest entirely on ASSUMED efficiencies, reflux ratios and COP.

## Open items

- I-01 A kinetic or licensor-independent check of the yields at the chosen severity, and an open
  full-range naphtha slate in place of the light-naphtha one (D-005).
- I-02 Rigorous columns and refrigeration cycles with a qualified property package, including
  the C2 splitter and demethaniser reboilers heated by refrigerant and feed (D-012, D-014).
- I-03 Turbine-driven variant and the steam balance of a real cracker (D-015).
- I-04 Decoking, fugitive and flare emissions, and the effluents after treatment (D-016).
- I-05 A pyrolysis gasoline hydrotreater (issue #1906) and butadiene and aromatics extraction
  downstream, to reproduce the whole Rotterdam node.
- I-06 Sourced prices to check the exergy allocation against the price ratio (D-020).
- I-07 Equipment sizing, P&IDs, layout and safety studies (concept stage only).
