# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.

Carbon black by the oil-furnace process, issue ChemE-as-Code/process-library#1111, sized on the
Port of Rotterdam dataset (Tan et al. 2024, 4TU.ResearchData, DOI
10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545, CC BY 4.0; NOTICE.md; tracker #1887). Sources,
all open: the dataset (nodes CB1 and U8-PL), the EU BREF LVIC-S 2007 chapter 4 ("BREF"), US EPA
AP-42 section 6.1 ("AP-42"), US 5,190,739 A (Cabot), the `chemicals` and `thermo` packages.
No encyclopedia or licensed database value is used. Values are cited per stream in
`process/flowsheet.yaml`; this file keeps the decisions.

## D-001 Route, boundary and the Rotterdam nodes (2026-12-17)
Decision: the oil-furnace process (the route of about 90 % of US production, AP-42 6.1.1, and
the process of the BREF's chapter 4): natural gas burnt with preheated air, oil atomised into the
hot gas, water quench, air and oil preheat on the smoke, bag filters, wet pelletising, an
indirectly heated rotary dryer fired with tail gas, and a tail-gas boiler raising MP steam. The
boiler (the dataset's separate node U8-PL, "tailgas boiler") is drawn **inside** the boundary,
and its steam leaves as an exported co-product (product:MPS), allocated by exergy (D-013).
Reason: the boiler exists only to burn this plant's tail gas, which is a waste stream with CO,
H2S and H2 that must be burnt anyway (BREF 4.3.2.2 to 4.3.2.3; venting is not BAT); a boundary
at the filter would leave the CO, H2S and SOx of the tail gas outside every dataset or need a
"tail gas" product nobody else uses. docs/system-model.md and ADR 0056 make exported steam a
co-product allocated by exergy. Site: the Port of Rotterdam (NL), as node CB1; the LCI is
labelled RER.
Rejected: tail gas as a product to U8-PL (no consumer in the library); flaring (BREF: not the
practice of European plants with energy recovery); a CHP with power export (the dataset's U8-PL
makes steam only, and no open efficiency figure for a small tail-gas turbine was read).
Assumptions: one reactor line is drawn; a plant of this size runs several (open item O-1).

## D-002 Capacity and operating time (2026-12-17)
Decision: the oil feed of node CB1, FS-CCOIL 146.4 kt/a, at 8000 h/a = 18 300 kg/h. The product,
83.8 kt/a, follows.
Reason: the issue asks for the CB1 node; the oil feed is the dataset's best-defined flow.
Assumptions: 8000 h/a ASSUMED (the dataset gives annual figures only).

## D-003 Natural gas (2026-12-17)
Decision: node CB1's FS-NG-1, 16.8 kt/a = 2100 kg/h, with the dataset's mass fractions (CH4
0.8002, C2H6 0.0883, C3H8 0.0418, C4 and C5 lumped as n-butane 0.0203, CO2 0.0411, N2 rounded to
0.0083 so the fractions sum to 1); all of it burns in the reactor's combustion zone.
Reason: given by the dataset. The result, 249 Nm3/t of black, is below the BREF's 300 to
400 Nm3/t (Table 4.11 note): the oil yield of D-005 needs less combustion gas; kept and stated.

## D-004 Feedstock oil and its supplier (2026-12-17)
Decision: a pseudo-component OIL, C524H528NS5 (C 89.9, H 7.6, S 2.29, N 0.20 wt%, M 7000 kg/kmol,
an elemental formula, not a molecule), at 90 C (node CB1 FS-CCOIL), preheated to 200 C. Lower
heating value 38.90 MJ/kg from the Channiwala-Parikh correlation (2002) on that analysis; the
formation enthalpy of the pseudo-component (+806 092 kJ/kmol) follows from it. Liquid heat
capacity 2.0 kJ/(kg K) ASSUMED. The supplier is processes/fcc-1's heavy cycle oil and slurry
(product:HCO, registry slug heavy-cycle-oil), linked kg for kg (lca/mappings.yaml).
Reason: carbon black feedstock is a highly aromatic heavy oil, mainly FCC decant (slurry) oil,
coal tar and steam-cracker residue (BREF 4.2.2); its sulfur ranges 1 to 6 wt% for decant oils
(BREF Table 4.14, Europe about 2 %). The analysis is ASSUMED: it takes the hydrogen of the
higher-hydrogen oil of US 5,190,739 A (Examples 41 to 45: C 90.6 / H 7.59 / S 1.7 wt%; the
other oil, Examples 1 to 40, is C 92.1 / H 7.19 / S 0.3 / N 0.41 wt%; BMCI 133 to 135) with the
sulfur of the fcc-1 bottoms (about 2.35 wt%), so the link to fcc-1 is consistent in sulfur. The
higher sulfur lowers the carbon: 89.9 wt% C is below both patent oils, so the H:C (1.008
atomic) is at the edge of the patent's oils, not bracketed by them. The dataset's oil carbon
fraction (0.8509) is lower than any aromatic oil and is not used.
Rejected: a gap for the oil (fcc-1 makes exactly this stream); coal tar (no library producer).
Assumptions: fcc-1's bottoms are not clarified there: the catalyst fines a carbon black plant
needs removed are not counted (open item O-4). 1.746 t oil per t black, 78.4 kg HCO per t of
FCC feed: this plant takes the bottoms of about 233 t/h of FCC feed, more than one large FCC.

## D-005 Reactor model: element balances on the BREF tail gas (2026-12-17)
Decision: R101 is core's conversion reactor on parallel reactions (process/reactions.yaml):
the natural gas burns completely; the oil gives black (C and S), CO, CO2, CH4, C2H2 and H2; part
of the H2 burns with the remaining O2. The extents are fixed by scripts/balance.py from element
balances: the black carbon from node CB1 (PS-CB 90.168 kt/a at a carbon fraction 0.9121 = 82.24
kt/a, i.e. 0.562 kg per kg oil; BREF yield range 40 to 65 %), the ratios of H2, CO2, CH4 and
C2H2 to CO at the midpoints of the BREF's typical tail-gas ranges (Table 4.8, wet basis), a
residual O2 of 0.1 vol% (ASSUMED; BREF 0 to 1.85 %), and the oxygen balance, which then gives
the process air: 73.1 t/h (585 kt/a).
Reason: no open kinetic model predicts black yield and tail gas; the BREF's composition ranges
and the dataset's yield are the open facts. The result checks against independent sources: the
overall combustion is 27 % of the stoichiometric air for oil and gas (US 5,190,739 A: 21 to
35 %), the adiabatic outlet 1941 K = 1668 C (BREF 1200 to 1900 C; AP-42 1320 to 1540 C before
quench), the tail-gas LHV 2.05 MJ/Nm3 (BREF 1.7 to 3.8) and 28.3 GJ/t (BREF 17 to 38). The
tail gas's water and nitrogen fall just outside the BREF's typical ranges (Table 4.8, wet
basis): H2O 51.0 vol% (BREF at most 50) and N2 31.1 vol% (BREF at least 32.7), because the
smoke is cooled to 250 C by a water-only secondary quench where the BREF (4.2.3.1) cools it in
exchangers against combustion air (open item O-2).
Rejected: the dataset's process air FS-AIR-1 (400 kt/a): with it the oxygen balance gives a tail
gas far below the BREF's H2 and CO (D-014).
Assumptions: the reactor is adiabatic (refractory; process/simulation.yaml mode adiabatic); the
composition is frozen at the primary quench (no water-gas shift); HCN, NH3, COS, CS2 and C2+ are
not components (D-012).

## D-006 Sulfur (2026-12-17)
Decision: 35 % of the feed sulfur stays in the black (1.41 wt% S in the product), 65 % leaves as
H2S in the tail gas and burns to SO2 in the dryer furnace and the boiler (99.6 % burnout, D-010).
H2S stands for the COS, CS2 and mercaptans of the tail gas (BREF Table 4.8). No flue-gas
desulfurisation.
Reason: BREF 4.4.2 states that the sulfur retained in the black is normally 35 to 50 % of the
feed sulfur and the rest leaves with the tail gas; its high-emission case (Figure 4.7) takes
35 %. The low end of the range is chosen, the conservative case for SO2 (51.7 kg/t); a sourced
choice inside the range, not a measured value for this oil. DeSOx is not BAT for the sector
(BREF 4.4.6 and 4.5).
Assumptions: the stack carries 51.7 kg SO2 per t of black, above the BAT level of 10 to 50 kg/t,
which is tied to a feed with 0.5 to 1.5 % S (BREF 4.5, BAT 1); this oil has 2.29 % S, like the
fcc-1 bottoms (open item O-3).

## D-007 Preheat, quench and additive (2026-12-17)
Decision: process air from a blower (to 150 kPa(a), isentropic efficiency 0.75, ASSUMED),
preheated to 650 C in E-101 and oil to 200 C in E-102 on the smoke (BREF 4.2.3.1: 500 to 700 C
air, 150 to 250 C oil); primary water quench to 800 C (BREF 500 to 800 C, below about 900 C
the surface reactions stop), a secondary quench (V-103) to 250 C before the filter. Potassium
at 26.9 g of potassium (K+) per m3 of oil (US 5,190,739 A, Examples 20 to 25; the patent's
examples span 0.74 to 43.8 g K+/m3), dosed as potassium acetate: 26.93 x 98.142/39.098 = 67.6 g
KAc per m3 of oil, 1.13 kg/h, as a 5 wt% solution (ASSUMED), carried unchanged into the black
(about 108 ppm).
Reason: the open ranges; the quench water follows from the energy balance (53.0 t/h).
Rejected: the dataset's potassium acetate FS-POTAC 7.9 kt/a (8.8 % of its product, PS-CB KAC
0.0876): potassium is a structure modifier dosed in ppm, so 8.8 % is not plausible (D-014).
Assumptions: quench water quality as process water (ASSUMED); the quench water is 5.06 kg/kg
black, above the dataset's FS-WATQ (128.2 kt/a, 1.42 kg/kg) (open item O-2).

## D-008 Filter and wet pelletising (2026-12-17)
Decision: bag filter F-201 at 250 C takes all black from the smoke (a separator with recovery 1
for C, S and KAc); pin-mixer pelletiser M-301 with water to pellets of 50 wt% water (BREF
4.2.3.1 about 50 %); the pellets reach 335 K on the black's heat.
Reason: the filtered tail gas keeps under 100 mg/m3 of black (BREF 4.2.3.1) and is burnt; the
black that leaves the plant is the dust estimate of lca/lca.yaml (D-013).
Assumptions: the pelletising water 10.4 t/h matches the dataset's FS-WAT2 (82.11 kt/a = 10.26 t/h)
within 2 %, a cross-check, not an input.

## D-009 Dryer and the steam level (2026-12-17)
Decision: an indirectly heated rotary dryer (D-301) dries the pellets to 0.5 wt% moisture at
200 C (BREF 150 to 250 C; node CB1 PS-CB 200 C). Its furnace (F301) burns the share of the tail
gas that covers the dryer's heat with 10 % losses (ASSUMED) at 15 % excess air (ASSUMED); the
flue leaves the jacket at 400 C (ASSUMED). The share is 13.7 % of the tail gas (BREF 4.3.5:
15 to 35 %). The exported steam is saturated at 2000 kPa(a), read from the dataset's MPS (1.88
MJ/kg at node U8-PL).
Reason: tail-gas fired dryers are the BREF's normal practice; a lower share than the BREF's
range follows from the wetter-than-typical tail gas (more of it per t, D-014).
Assumptions: core's conversion duty of F301 (8.75 MW) reproduces the script's dryer heat.

## D-010 Tail-gas boiler (2026-12-17)
Decision: the other 86.3 % of the tail gas fires boiler B-401 at 3 vol% O2 in the wet flue gas
(ASSUMED); burnout CO, CH4 and C2H2 99.8 %, H2 100 %, H2S 99.6 % (the destruction efficiencies
BREF 4.3.2.3 gives for tail-gas combustion devices, applied to both combustors, ASSUMED); flue gas
to the stack at 175 C (node U8-PL WS-FLUEG 175.7 C). The conversion duty of B401, 70.3 MW, all
goes to steam: boiler radiation and blowdown losses (about 1 % of the fired heat) are left out
(ASSUMED), so the steam export is an upper bound by about 1 %. 107 t/h of steam, 24.2 GJ/t
black (BREF 4.3.5: 9 to 26 GJ/t recoverable by a CHP at 80 % efficiency).
Assumptions: boiler feed water at 105 C (IAPWS-IF97 enthalpies) is not an exchange of the
dataset; no blowdown, no deaerator steam.

## D-011 Electricity (2026-12-17)
Decision: 430 kWh per t of black (BREF Table 4.10, rubber black plants above 75 kt/a), of which
the air blower (937 kW) is calculated and the rest (3570 kW) is the remainder.
Reason: no equipment-level open figures; the BREF value matches the size class.
Rejected: node CB1's electricity (1.27 TJ/a = 44 kW): not credible for 84 kt/a (D-014).

## D-012 Thermodynamics and what is left out (2026-12-17)
Decision: every energy figure is scripts/balance.py's balance on ideal-gas enthalpies (`thermo`
HeatCapacityGas, `chemicals` formation enthalpies), graphite enthalpy for the black (JANAF in
`thermo`) and the oil of D-004; core reproduces the two combustor duties from the same
formation enthalpies. No property package of core covers the smoke (solid carbon in a hot gas)
or the pseudo-component, so core does not check the reactor, quench and exchanger energies.
Left out (ASSUMED zero): the enthalpy of the potassium acetate and of the sulfur kept in the
black; reactor wall losses; the water-gas shift in the quench; HCN, NH3, COS, CS2 and C2+
(BREF Table 4.8, ppm), whose C, N and S are carried as CO, N2 and H2S. The internal stream
templates list every component the reactions can carry (most at zero), because propagation
writes the full component set downstream of a reactor.

## D-013 LCA: allocation, emissions, links (2026-12-17)
Decision: exergy allocation between the black (33 771 kJ/kg: 0.981 C as graphite at 410.26
kJ/mol and 0.014 S at 609.6 kJ/mol, Szargut, Morris and Steward 1988, model II) and the exported
steam (core's Carnot factor at the mean temperature of raising it, Tm = dh/ds, about 473 K from
feed water at 105 C): 79.1 % to the black, 20.9 % to the steam (ADR 0056); the library
rule `carbon-black-1` in lci/mappings.yaml. Stack CO2, CO, CH4, C2H2, H2S and SO2 come from the
flowsheet. NOx is estimated at 10.5 kg/t (BREF Table 4.9, 6 to 15 kg/t from tail-gas
combustion): the flowsheet carries the oil's nitrogen as N2, so NOx is not balanced. Dust at
0.3 kg/t (BREF Table 4.9, 0.2 to 0.4 kg/t), counted as PM2.5 (ASSUMED size: the black's
aggregates are 10 to 500 nm, AP-42 6.1). Excluded and stated: tail-gas trace species, PAH,
storage, fugitives, wastewater. Links: oil to fcc-1 product:HCO, natural gas, water and
electricity to the shared entries; potassium acetate by an estimate proxy (D-015). Downstream, the shared
`carbon-black` entry of lci/mappings.yaml (the open tyre rubber compound's carbon black) now
links in the open build to this plant through markets/carbon-black.yaml (GLO, share 1.0
ASSUMED) instead of the Tier-0 open profile. The template components KAC and OIL, at 0 kg in the
stack, are declared zeros in lci/mappings.yaml pass_through.
Reason: the steam is about 43 % of the plant's useful energy output (70.3 MW against about
94 MW of combustion energy in the black), so energy allocation would give it about 43 % of the
burdens; exergy weighs its lower quality (20.9 %).
Assumptions: energy closure of the dataset is not meaningful (the oil and gas are raw materials
without a carrier LHV in the inventory, so only electricity counts as input).

## D-014 The Rotterdam nodes CB1 and U8-PL: what was used, where the design departs (2026-12-17)
Used as given: the oil feed (FS-CCOIL 146.4 kt/a, 90 C), the natural gas (FS-NG-1, flow and
mass fractions), the black yield (PS-CB flow times its carbon fraction), the product temperature
(200 C), the boiler flue temperature (U8-PL WS-FLUEG 175.7 C) and the steam level (MPS). The
pelletising water is reproduced within 2 % (FS-WAT2). Where the design departs, each because the
dataset does not close a balance or conflicts with an open source:

| item | dataset | this design | why |
|---|---|---|---|
| process air | FS-AIR-1 400 kt/a | 585 kt/a | oxygen balance at the BREF tail gas (D-005); 27 % overall combustion is inside the patent's 21-35 % |
| other air | FS-AIR-2 5063 kt/a | dryer 101, boiler 839 kt/a | combustion air at 15 % excess and 3 % O2 (D-009, D-010); the dataset's figure is not reproducible |
| potassium acetate | FS-POTAC 7.9 kt/a, 8.8 % of the product | 9.0 t/a | ppm dosing of US 5,190,739 A (D-007) |
| product | PS-CB 90.168 kt/a (CABB 0.9121, KAC 0.0876) | 83.8 kt/a (C 98.1, S 1.4 wt%) | same carbon; no KAc mass, sulfur and moisture kept (D-005 to D-008) |
| quench water | FS-WATQ 128.2 kt/a | 424 kt/a | energy balance of the quench to 250 C (D-007, O-2) |
| tail gas | WS-FUEL 182.7 kt/a, H2 3.0, CO 12.1 mol% | 1089 kt/a, H2 8.0, CO 7.0 vol% | element balance on the BREF ranges (D-005); the dataset's H2 is below the BREF's 6.6-14 % |
| steam | CB1 imports 508 kt/a MPS from U8-PL; U8-PL makes 550 kt/a | none imported; 859 kt/a exported | the dryer is fired with tail gas (BREF practice) and no steam user in the plant is known; all the boiler's steam is exported (D-009, D-010) |
| electricity | CB1 1.27 TJ/a (44 kW); U8-PL 13.67 TJ/a | 36 GWh/a (4.5 MW) | BREF Table 4.10 (D-011) |

The steam difference matters most for the LCI: the dataset's CB1 is a steam consumer, this
design a steam exporter that hands 20.9 % of its burdens to the steam (D-013).

## D-015 Potassium acetate by an estimate proxy (2026-12-24)
Decision: `feed:KAC` links the shared estimate proxy `potassium-acetate-5`: potassium hydroxide and
acetic acid at stoichiometry (CH3COOH + KOH -> CH3COOK + H2O) plus water, per kg of the 5 wt%
solution, the basis on which this exchange counts it. This closes O-5 and supersedes the gap of D-013.
Reason: both reactants are library entries, and 0.11 g of the salt per kg of black changes little.
Assumptions: the route, demineralised water. Not counted: yield loss, energy, packaging, transport.

## ASSUMED items
Operating time 8000 h/a; one reactor line; oil analysis, heat capacity and heating value (from
a correlation); 35 % of the sulfur kept (the low end of the BREF's 35 to 50 %); residual O2 0.1 vol%; air and oil preheat, quench and
filter temperatures (inside BREF ranges); blower pressure and efficiency; potassium acetate
solution strength; pellets of 50 wt% water, 0.5 wt% product moisture; dryer losses 10 %, excess
air 15 %, flue 400 C; boiler O2 3 %, losses left out; burnout efficiencies; steam level; boiler
feed water temperature; electricity 430 kWh/t; quench and pelletising water quality; dust size
PM2.5; NOx and dust at BREF midpoints; 25 a service life. In the flowsheet 69 values carry
provenance assumed (most from scripts/balance.py), 14 given, 36 calculated by core. Of the stated
duties (97.5 MW), 19 % are the script's (air and oil preheat, blower, other drives) and 81 %
core's conversion duties (dryer furnace, boiler), which rest on the script's reactor extents.

## Open items
- O-1 Several reactor lines in parallel and their turndown; not drawn.
- O-2 Quench water 3.3 times the dataset's and the tail gas about 38 % above the BREF's
  approximate 10 000 Nm3/t, with H2O 51.0 and N2 31.1 vol% just outside the BREF Table 4.8
  ranges (at most 50, at least 32.7): plants cool the smoke to 250 to 350 C in exchangers against
  combustion air (BREF 4.2.3.1) or raise waste-heat steam before the filter, which would cut all
  three; not modelled (water-only secondary quench).
- O-3 SO2 above the BAT level with a 2.3 % S oil: a desulphurised or hydrotreated FCC residue
  (BREF 9.4.1, emerging techniques, and the cross-media effects of 4.4.2) or deSOx would be
  needed in the EU; European plants report annual average feedstock sulfur of 0.3 to 0.7 %
  (BREF Table 4.15). The LCI states the emission as modelled.
- O-4 fcc-1's slurry is not clarified (catalyst fines); a clarifier or a decant-oil grade of the
  registry would make the link exact.
- O-5 Closed by D-015: potassium acetate (about 0.11 g per kg of black) links an estimate proxy.
- O-6 Kinetics, product grades (surface area), reactor size and refractory: not covered.
- O-7 No P&IDs (concept stage).
