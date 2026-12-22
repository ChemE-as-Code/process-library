# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes. Issue
ChemE-as-Code/process-library#1486; Port of Rotterdam tracker #1887. Concept stage, unreviewed.
Numbers live in the YAML files (`process/flowsheet.yaml`, `scripts/balance.py`); this file keeps
the decisions and their sources. Facts and numbers are in our own words with their source; no
table, figure or text passage of a source is copied.

## Source register

| id | source | used for | status |
|---|---|---|---|
| SRC-1 | Tan, Ibarra-Gonzalez, Nikolic, Ramirez Ramirez (2024), 4TU.ResearchData, DOI 10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545, CC BY 4.0 (NOTICE.md); paper DOI 10.1007/s43615-024-00410-5 | node CL8: residue streams WS-HE and WS-LE, air FS-AIR-1, 8000 h/a; the node's other values for comparison only (D-002) | read 2026-12 (the node table, individual values) |
| SRC-2 | LVOC BREF, Falcke et al. (2017), EUR 28882 EN, doi 10.2760/77304 | section 11.2.2.6 (residue incineration in EDC/VCM plants), 11.4.3.5 (incinerator with HCl recovery: complete conversion, quench, steam, aqueous absorbers giving 25 to 35 % acid, caustic polishing, 1100 C for 2 s), 11.4.1.3 (reported ranges of NOx, CO, HCl, Cl2), Table 11.4 (medians of combined EDC/VCM end-of-pipe treatment), Table 11.19 (incinerator rows, NOx, D-007), BAT 76 and 77 | read 2026-12 (open JRC PDF) |
| SRC-3 | WI BREF, Neuwahl et al. (2019), EUR 29971 EN, doi 10.2760/761437 | section 2.5.8: the de novo window of PCDD/F, about 200 to 450 C | as recorded in waste-incineration-1 |
| SRC-4 | Directive 2010/75/EU (IED), Article 50(2) | 1100 C for 2 s for hazardous waste with more than 1 % halogenated organics, as chlorine | facts as restated in SRC-2 section 11.4.3.5 |
| SRC-5 | UNEP (2013) dioxin toolkit, Part II section 1, Table II.1.4 (toolkit.pops.int) | PCDD/F emission factor of hazardous waste incineration, class 4 | read 2026-12 (web page) |
| SRC-6 | Parker (1965) NSRDS-NBS 2 | heat of solution of HCl(g) at infinite dilution, -74.84 kJ/mol | as used in scripts/balance.py |
| SRC-7 | chemicals 1.5.2, thermo 0.6.1, CoolProp 8.0.0 (open Python packages) | formation enthalpies, entropies, heat capacities; IAPWS-95 | computed |
| SRC-8 | Szargut, Morris, Steward (1988) | element exergies, reference environment model II | as in formaldehyde-1 |
| SRC-9 | PubChem CID 6574, ChEBI 36018 | identity of 1,1,2-trichloroethane (registry) | read 2026-12-17 |

## D-001 Route (2026-12-17)

Decision: one liquid/vent-gas incinerator burning the EDC/VCM light and heavy ends on air with a
natural-gas pilot; a fire-tube waste-heat boiler (MP steam); a water quench; a cooled
falling-film HCl absorber with an adiabatic tails tower giving 30 wt% hydrochloric acid; a caustic
scrubber; an induced-draught fan to the stack.
Reason: the steps are those SRC-2 (11.2.2.6, 11.4.3.5) describes for EU EDC/VCM sites (eight
EU installations incinerate in situ): complete conversion to CO2, water and HCl, a quench against
de novo PCDD/F (BAT 77), heat recovered as steam, HCl absorbed in water to commercial acid,
residual HCl and Cl2 to caustic scrubbing. The order differs: SRC-2 describes the quench as
typically placed directly after the incineration chamber; putting a waste-heat boiler (exit 773 K,
above the de novo window) ahead of the quench is this design's choice (D-006, ASSUMED). The steps
match node CL8's role in SRC-1 (chlorine recovery from the EDC/VCM plant CL5's residues).
Rejected: catalytic oxidation of the residues with the gas routed to oxychlorination (SRC-2
11.2.2.6 names it, but it needs an oxychlorination reactor in the boundary); thermal oxidiser
without HCl recovery (loses the chlorine; SRC-2 names it for sites without residue incineration);
desorption of the acid to anhydrous HCl for oxychlorination (node CL8 does it, D-002, but it
needs an azeotropic stripper whose steam the node data cannot separate from the rest; an open item).
Assumptions: none beyond those of the later decisions.

## D-002 Basis: node CL8, capacity and where the design departs from the node (2026-12-17)

Decision: the feed is the EDC/VCM part of node CL8: WS-HE 6.961 kt/a (liquid at 40 C;
1,1,2-trichloroethane 0.7842 and EDC 0.2157 by mass) and WS-LE 18.832 kt/a (vapour at 62.7 C;
EDC 0.6688, N2 0.1531, chloroethane 0.0935, MECL 0.0438, CCl4 0.0176, VCM 0.0149, Ar 0.0064), each
normalised to a sum of 1 (WS-LE also carries H2O 0.0008 and CO2 0.0010 by mass, 0.18 wt% in
all; they are left out and the remaining components, sum 0.9981, renormalised), over the node's
8000 h/a: 3224 kg/h, 25.8 kt/a (SRC-1, Tan et al. 2024, 4TU dataset DOI
10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545, node CL8, streams WS-HE and WS-LE). The air's composition is the node's FS-AIR-1. MECL is read as
chloromethane: ASSUMED (the dataset gives no CAS; dichloromethane would be the other reading and
would raise the chlorine fed by about 0.7 %).
Reason: individual values of an open, CC BY 4.0 dataset of a real cluster (tracker #1887), with
the composition this design needs; the residue streams are what an EDC/VCM plant sends to such a
unit.
Deviations from node CL8 (cross-checked against SRC-2):
- Left out: the node's external tar feed FS-TAROT (35 kt/a; CCl4, chloroform, trichloropropane,
  dichloropropane, epichlorohydrin and an unidentified component MPH) and its import of 262.8 kt/a
  of 20 % hydrochloric acid. ASSUMED boundary: the tar's MPH cannot be identified, and the dilute
  acid is upgraded, not incinerated. With them out, the node's products cannot be compared one to
  one.
- Products: the node sends 48 kt/a of anhydrous HCl (99.57 %, 7.5 bar) back to CL5 and sells
  137.3 kt/a of 29.89 % acid; this design makes only 30 wt% acid, 54.4 kt/a (the strength matches
  the node's PS-HCL; the anhydrous route is an open item, D-001).
- Steam: the node is a net user of MP steam (250 kt/a) and exports 44 kt/a of LLP steam, because
  its HCl desorption needs heat; this design, without desorption, exports 65.3 kt/a of MP steam.
- Off-gas: the node's stack gas has 6.93 % O2 dry; at that air ratio the adiabatic furnace exit
  would be 1752 K (scripts/balance.py sensitivity). This design sets the air for 1473 K (D-004),
  giving 9.57 % O2 dry at the furnace exit.
- Caustic and effluent: the node takes 6.3 kt/a of 50 % NaOH and releases 10 kt/a of effluent
  (NaCl 0.42, NaOCl 0.052 by mass); this design takes 1.5 kt/a (its scrubber sees only 3.7 % of
  the chlorine, D-008) and releases 12.1 kt/a at 10 wt% salts. No natural gas in the node; 25 kg/h
  here (D-004).
- Electricity: node 6.22 TJ/a (about 216 kW); here 122 kW of fans (pumps not modelled, D-009).
  Cooling: node 710.7 TJ/a (about 24.7 MW, including the desorption's condensers); here 3.9 MW.
- The node's CAPEX and equipment cost are not used (no cost estimate at this stage).
Rejected: copying the node's outputs as the balance (they rest on inputs left out here, and the
library computes its own balance).

## D-003 Functional unit and multi-functionality (2026-12-17)

Decision: the functional unit is 1 kg of 30 wt% hydrochloric acid (product:HCLAQ). The exported MP
steam (product:MPS) is a co-product allocated by exergy: about 42 % of the burdens to the acid and
58 % to the steam. The residues (feed:HE, feed:LE) enter burden-free.
Reason: the library's cut-off model (docs/system-model.md section 3): a waste sent to material or
energy recovery leaves its producer without burden, and the recovered products carry the
treatment. Exported steam is a co-product allocated by energy or exergy, never credited (section 2,
ADR 0056); exergy because the acid's chemical exergy and the steam's heat differ in quality. The
acid's exergy is 731.8 kJ/kg: 0.300 HCl at 84.69 kJ/mol (2322.8 kJ/kg) from Hfg and S0g of
chemicals 1.5.2 and Szargut's element exergies (SRC-7, SRC-8), gas-phase basis as formaldehyde-1
counts its formalin, and 0.700 liquid water at 50 kJ/kg; the Gibbs energy of solution is not
counted. The steam's exergy is core's Carnot factor at the mean temperature of raising it,
Tm = 462.5 K for saturated steam at 1500 kPa(a) from feed water at 105 C (the feed-water
temperature ASSUMED in core, a deaerator outlet; IAPWS-IF97): about 1279 kJ/kWh.
Rejected: the treatment service (per t of residue) as the functional unit: under cut-off the
residues are free, so a per-t-of-residue dataset would carry no linkable product; mass or economic
allocation: the steam is in kWh, and no open price of the acid was read.
Assumptions: the steam leaves at 1500 kPa(a) to a site header that takes all of it (ASSUMED).
Counting the acid's Gibbs energy of solution (HCl into water releases a large part of its
exergy) would lower its share: the acid's 42 % is an upper value. The steam's size rests on this
design's boiler ahead of the quench (D-006, ASSUMED): SRC-2 11.4.3.5 reports heat recovery of only
180 to 540 GJ/a for EDC/VCM residue incinerators, against about 153 TJ/a here (5.32 MW, 8000 h),
so the 58 % share of the steam rests on that assumption (an open item).

## D-004 Furnace: temperature, air and pilot gas (2026-12-17)

Decision: the air is set so that the gas leaves the furnace at 1473 K (1200 C), after a wall loss
of 2 % of the heat input; the pilot and support gas is 25 kg/h of natural gas as a year average,
taken as methane; every organic burns out completely to CO2, water and HCl (CCl4 by hydrolysis with
the combustion water), the pilot gas but for the CO and TVOC of D-007.
Reason: SRC-2 11.4.3.5 and SRC-4: at least 1100 C for 2 s for waste above 1 % organic chlorine;
1200 C is a 100 K margin. SRC-2 states complete conversion as the basis of HCl recovery. With the
residues' 9.34 MJ/kg (LHV, formation enthalpies of SRC-7) the furnace needs no support fuel at
this temperature; the gas keeps a pilot flame and covers start-up.
Rejected: the node's off-gas O2 (6.93 % dry) as the air ratio: it gives 1752 K, above what a
refractory-lined incinerator of this kind is normally run at (D-002 sensitivity). Oxygen or
oxygen-enriched firing (issue #1486 asks for the comparison): it would cut the flue-gas volume, the
fans and the thermal NOx, but needs an oxygen supply (an ASU such as asu-1, with its power) and
raises the flame temperature, so more dilution or a cooler-burning feed would be needed to hold
1473 K; air is the firing of SRC-2's EU practice and of node CL8 (FS-AIR-1). No open source with
an oxygen-fired balance of such a unit was read; a quantified comparison is an open item.
Assumptions: furnace exit 1473 K, wall loss 2 %, 25 kg/h of gas, complete destruction, residence
time not modelled, carbon all fossil: all ASSUMED.

## D-005 HCl/Cl2 split: the Deacon equilibrium (2026-12-17)

Decision: the split of chlorine between HCl and Cl2 is the ideal-gas Deacon equilibrium
(4 HCl + O2 = 2 Cl2 + 2 H2O) at the furnace exit, 1473 K and 100.8 kPa(a), with K from the
formation enthalpies, entropies and heat capacities of SRC-7 (K = 0.0014): 3.6 % of the chlorine
as Cl2. It is taken as frozen through the boiler and the quench.
Reason: Cl2 is not absorbed by the acid and loads the caustic scrubber, so its share sets the
caustic and the hypochlorite in the effluent; the equilibrium is the only open basis at this stage.
Rejected: zero Cl2 (would understate the caustic); the equilibrium at the boiler exit (more Cl2;
the reaction is slow below about 900 K without a catalyst).
Assumptions: equilibrium reached at the exit and frozen afterwards: ASSUMED.

## D-006 Boiler, quench and HCl absorber (2026-12-17)

Decision: the boiler cools the gas from 1473 to 773 K and raises saturated steam at 1500 kPa(a)
from feed water at 378 K (8.16 t/h, 5.32 MW); a water quench takes the gas to its adiabatic
saturation at 97 kPa(a) (339 K); a cooled falling-film absorber with a tails tower absorbs 99.9 %
of the HCl into 30 wt% acid, the gas leaving saturated at 313 K, the heat (absorption, condensation
and gas cooling, 3.89 MW) to cooling water at 298/308 K.
Reason: SRC-2 11.4.3.5 names heat recovery as steam and a quench against de novo PCDD/F, the
quench typically directly after the incineration chamber; BAT 77 asks for rapid quenching. Placing
the waste-heat boiler ahead of the quench, stopping above the de novo window of 200 to 450 C
(SRC-3), is this design's choice (ASSUMED), made to recover the heat as MP steam; the quench then
takes the gas through the window. The time it takes is not computed (the quench is not sized) and
is ASSUMED under about 1 s. 30 wt% is inside SRC-2's 25 to 35 % for aqueous absorbers and equals
the node's PS-HCL (29.89 %). The heat of solution is SRC-6's value at infinite dilution, an upper
bound for 30 wt% acid (the integral heat at the acid's 4.7 mol of water per mol of HCl is smaller
in magnitude, by an estimated 0.15 to 0.2 MW of Q3, not read from a table here). The acid is
taken at 298.15 K and warmed to 313 K with one heat capacity for the whole acid.
Rejected: a boiler down to 473 K (more steam, but the gas would sit in the de novo window on the
tubes); the quench directly after the chamber, which SRC-2 calls typical: it is the safer
arrangement against de novo PCDD/F and needs no boiler surface in the hot acid gas, but recovers
little or no steam (SRC-2 reports only 180 to 540 GJ/a of heat recovered at such units). The
trade-off taken here, steam against a boiler in hot HCl-laden gas, is an open item.
Assumptions: boiler ahead of the quench (this design's order, not SRC-2's typical one), time
through the de novo window under about 1 s (quench not sized), 773 K boiler exit, 1500 kPa(a)
steam, 378 K feed water, 97 kPa(a) at the quench, 99.9 % absorption, 30 wt% acid, 313 K at the
absorber top, cooling water 298/308 K, acid cp 2.8 kJ/kg K: all ASSUMED. That 30 wt% acid can be made from a gas of 7.2 mol% HCl at 313 K is not
checked against vapour-liquid data (the HCl partial pressure over 30 % acid at 313 K is a few
kPa): an open item; a cooler absorber top or a weaker acid may be needed.

## D-007 Stack emissions (2026-12-17)

Decision: the stack gas carries, dry at 11 % O2, HCl 3, Cl2 1.2, NOx (as NO2) 36, CO 1.7 mg/Nm3 and
TVOC 0.2 mg C/Nm3 (counted as NMVOC, C3H6): the medians of SRC-2 Table 11.4 for combined EDC/VCM
end-of-pipe treatment. scripts/balance.py sets the minor conversions (PIC_CO, PIC_VOC, NOX) and the
scrubber's conversions so that the flowsheet meets them, iterated with the flue-gas volume
(16 316 Nm3/h dry at 11 % O2). EDC and VCM are below detection in that table and set to zero.
Reason: measured EU data of the plant type, open; the BAT-AELs of BAT 76 (HCl 2 to 10, Cl2 below
1 to 4, TVOC 0.5 to 5 mg/Nm3) are met. NOx sits inside SRC-2 11.4.1.3's 8 to 101 mg/Nm3 for
incinerators without a DeNOx stage. Table 11.4 pools incinerators with thermal and catalytic
oxidisers: its NOx median (36) sits below that of the incinerator rows of SRC-2 Table 11.19
(about 56 mg/Nm3 over 14 incinerators), so the NOx here is low for an incinerator; its CO median
is about the same for the incinerator rows. Kept at the pooled median for this concept (an open
item).
Rejected: a design of each abatement step (no open performance data per step at this stage).
Assumptions: the medians stand for this plant (cited values, not a design result).

## D-008 Caustic scrubber (2026-12-17)

Decision: the scrubber takes the HCl the absorber leaves and the Cl2 (to NaCl and NaOCl) with 50 wt%
caustic soda from chlor-alkali-1, 10 % over the stoichiometric need; a bleed of 10 wt% salts
(NaCl, NaOCl, NaOH) leaves to wastewater treatment; the scrubber is taken as isothermal at 313 K and
its heat of neutralisation (about 0.1 MW) is not counted (process/simulation.yaml: adiabatic).
Reason: SRC-2 11.4.3.5: residual HCl and Cl2 go to caustic scrubbing.
Assumptions: 10 % excess, 10 wt% salts, isothermal: ASSUMED.

## D-009 Fans, pressures and power (2026-12-17)

Decision: a forced-draught fan (6 kPa) and an induced-draught fan (10 kPa), both 70 % efficient
(38.6 and 83.6 kW); the pressures along the gas path (102 kPa(a) intake, 100.8 in the furnace, 97
at the quench, 93 at the absorber top, 92 at the fan inlet). Pumps (acid, quench, scrubber
circulation, feed water) are not modelled.
Assumptions: every pressure, pressure rise and efficiency: ASSUMED. The electricity is low by the
pumps (the node's 216 kW against 122 kW here).

## D-010 Equipment and materials (2026-12-17)

Decision: equipment/equipment-list.yaml lists K-101, F-101, H-101, Q-101, C-101, C-201 and K-201;
the absorber in graphite or lined steel, the scrubber in FRP, the furnace refractory-lined, the
boiler with tube walls above the acid dew point. No sizing at this stage.
Assumptions: the materials: ASSUMED from the service (wet HCl).

## D-011 Preliminary gate-to-gate LCI (2026-12-17)

Decision: `cheme assess lca --write` writes the LCI per kg of acid (lca/lca.yaml); the Atlas links
the caustic to chlor-alkali-1, the pilot gas to natural gas, the waters to water, the bleed to
wastewater, the absorber heat to cooling water and the fans to electricity (lca/mappings.yaml and
registry slugs). PCDD/F to air are an emission estimate: 0.75 ug TEQ per t of residue, SRC-5's
class 4 factor for hazardous waste incineration (2.4 ug/h). Cross-check: SRC-2 Table 11.4's median
of 0.008 ng TEQ/Nm3 times 16 316 Nm3/h gives 0.13 ug/h, the BAT-AEL top (0.08 ng/Nm3) 1.3 ug/h: the
factor is the conservative choice. N2O, chlorinated organics other than PCDD/F and non-routine
operation are recorded exclusions; boiler water and refractory are cut off.
Reason: SRC-5 is an open per-tonne factor for the plant class, independent of the stack volume
model.
Assumptions: TEQ counted as 2,3,7,8-TCDD (as waste-incineration-1).

## D-012 Benchmarks (2026-12-17)

Decision: two KPIs in benchmarks/waste-treatment.yaml: PCDD/F to air per t of residue (SRC-5, the
factor the dataset uses, so a check of arithmetic) and acid per t of residue (no open reference).

## D-013 Consumers and market (2026-12-17)

Decision: no existing process is linked to this treatment. vcm-1 and ethylene-dichloride-1 burn
their own residues and vents in-house with caustic scrubbing (their lca.yaml and flowsheets) and
export no chlorinated residue; waste-incineration-1 takes municipal waste. The acid is the registry
grade hydrogen-chloride/acid-30 with a market (markets/hydrogen-chloride.yaml) whose only supplier
is this process, share 1 ASSUMED (no open route statistic read).
Reason: a correct gap beats a doubtful link; re-pointing vcm-1's in-house incinerator would change
its design.

## Assumptions register

Every ASSUMED item, with the decision that carries it (26 items):

| id | assumption | decision |
|---|---|---|
| A-01 | MECL is chloromethane | D-002 |
| A-02 | node's external tar and dilute-acid import outside the boundary | D-002 |
| A-03 | furnace exit 1473 K | D-004 |
| A-04 | wall loss 2 % of the heat input | D-004 |
| A-05 | pilot gas 25 kg/h, as methane | D-004 |
| A-06 | complete destruction of the organics; residence time not modelled | D-004 |
| A-07 | Deacon equilibrium at the exit, frozen afterwards | D-005 |
| A-08 | boiler exit 773 K | D-006 |
| A-09 | MP steam 1500 kPa(a), saturated; feed water 378 K | D-006 |
| A-10 | quench outlet at 97 kPa(a), adiabatic saturation | D-006 |
| A-11 | 99.9 % of the HCl absorbed | D-006 |
| A-12 | acid 30 wt% HCl | D-006 |
| A-13 | absorber top 313 K, gas saturated | D-006 |
| A-14 | acid cp 2.8 kJ/kg K | D-006 |
| A-15 | cooling water 298/308 K | D-006 |
| A-16 | caustic 10 % over stoichiometric | D-008 |
| A-17 | bleed 10 wt% salts | D-008 |
| A-18 | scrubber isothermal, heat of neutralisation not counted | D-008 |
| A-19 | fan pressure rises 6 and 10 kPa, efficiency 70 % | D-009 |
| A-20 | gas-path pressures | D-009 |
| A-21 | pumps not modelled | D-009 |
| A-22 | materials of construction | D-010 |
| A-23 | service life 25 a | D-011 |
| A-24 | market share 1 for this route | D-013 |
| A-25 | waste-heat boiler ahead of the quench (SRC-2's typical order is the quench directly after the chamber) | D-001, D-006 |
| A-26 | gas through the de novo window (723 to 473 K) in under about 1 s; quench not sized | D-006 |

Energy resting on assumptions: of the 8.83 MW going in, the residues' 8.36 MW (94.7 %) follows from
the given compositions; the pilot gas (0.35 MW) and the fan power (0.12 MW), 5.3 %, rest directly
on assumed values. On the output side, the split between steam (5.32 MW) and cooling water (3.89
MW) rests on the assumed set points A-03, A-08 and A-13 and on the boiler-ahead-of-quench order
A-25.

## Core features used (core 1.17.0)

Conversion steps, component separators (`recovery: outlets`), `cheme process propagate --fill`,
the balance-output contract (ADR 0027), `cheme process build`, `cheme assess lca` with
`emission_estimates` (method combustion, factor in mg/t) and exergy allocation.

## Core limits hit (L-1)

L-1: core has no adiabatic furnace, waste-heat boiler, quench-to-saturation or HCl absorber energy
balance, and no property package covers aqueous HCl with the scrubber's salts; scripts/balance.py
does these with single facts (ADR 0037).

## Open items

- The anhydrous HCl route of node CL8 (desorption for oxychlorination) and its steam (D-001, D-002).
- Vapour-liquid check of the 30 wt% acid at 313 K against the gas's HCl partial pressure (D-006).
- Pumps and their power (D-009); the node's 216 kW suggests about 90 kW more.
- The Deacon reaction's freezing temperature (D-005).
- An open route statistic for hydrochloric acid to replace the ASSUMED market share (D-013).
- The tar feed: identify MPH and add the tar as a second case (D-002).
- The boiler ahead of the quench (A-25): SRC-2 describes the quench directly after the chamber
  and much smaller heat recovery (180 to 540 GJ/a) than the 153 TJ/a of steam here; find an open
  source for a boiler ahead of the quench at a chlorinated-waste incinerator, or model the
  quench-first arrangement as a case. The steam's 58 % exergy share rests on it (D-003, D-006).
- Size the quench (volume, spray, residence time from 723 to 473 K) to back A-26 (D-006).
- The integral heat of solution of HCl at the acid's strength from an open table, to replace the
  infinite-dilution upper bound in Q3 (D-006).
- NOx at the incinerator-only median of SRC-2 Table 11.19 instead of the pooled Table 11.4 (D-007).
- A quantified comparison of oxygen or oxygen-enriched firing with air firing (D-004, #1486).
