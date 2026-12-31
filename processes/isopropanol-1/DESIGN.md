# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Isopropanol (2-propanol) by direct hydration of propylene, issues
ChemE-as-Code/process-library#1129 and #1223, a continuous Tier 2 entry of the library.
Concept stage: design basis, balanced BFD/PFD solved by core, duties, equipment list and a
preliminary cradle-to-gate LCI. Out of scope here: P&IDs, layout, HAZOP, TEA, datasheets.

Judgements are marked ASSUMED; sources are cited facts restated in our own words, never
copied. Requires cheme-as-code 1.17 (plant.yaml). Closest library entries: `tert-butanol-1`
(liquid-phase hydration of an olefin over the same kind of resin, subdivision of a mixed feed in
the LCI, balance script) and `ethanol-1` (checked: a fermentation entry, not a hydration
process, so not a template for the reactor).

## Source register

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | US 4,760,203 A (Deutsche Texaco AG, granted 1988): process for the production of isopropanol and tertiary alcohols, https://patents.google.com/patent/US4760203A/en | description and Table II: acidic cation-exchange resin in counterflow reactors, water in large excess (about 10 kg per kg of olefin feed), 150 degC mean, 100 bar, space velocity 0.2 to 3 1/h; C3 cut of 92 mol% propylene; Example 6: 97.2 % conversion of the propylene, 99.4 % selectivity to isopropanol, 0.6 % to diisopropyl ether, about 79 % of the ether in the gas phase of the high-pressure separator; Examples 1 to 4, 6, 7; the ether selectivity of all fourteen examples (counterflow Examples 1 to 8: 0.5 to 1.5 %; co-current comparisons 9 to 14: 7 to 12 %); the row for isohexenes plus n-propanol in Tables I to IV: 0.1 mol% in Example 1, below 0.1 mol% in Examples 2 to 8 (Example 6 included), 0.6 to 1.0 mol% in the co-current Examples 9 to 14 | read (Google Patents full text, 2026-12); patent, facts only | D-001, D-003 to D-005, D-009, D-012 |
| SRC-2 | Falcke, H. et al. (2017) LVOC BREF, EUR 28882 EN, doi 10.2760/77304, section on isopropanol | the routes to isopropanol (direct hydration, indirect sulfuric-acid hydration, acetone hydrogenation); no figures | routes only, open (EU) | D-001 |
| SRC-3 | US 4,161,429 A (Exxon Research and Engineering, 1979): dehydration of isopropyl alcohol by azeotropic distillation with a hydrocarbon entrainer, https://patents.google.com/patent/US4161429A/en | the isopropanol/water azeotrope at about 88 wt% isopropanol; entrainer cyclohexane, a ternary heteroazeotrope overhead, a decanter returning the organic phase as reflux; product below about 500 wppm water and about 1 wppm cyclohexane; Example 1, Table I (plant test scaled to 100 lb/h of isopropanol in a feed of 88 wt%, column at 135 psig): 215 lb/h of 175 psig steam to the reboiler, 188 lb/h of 22 psig steam regenerated in the condenser, cyclohexane listed only in the overhead and the organic recycle (408 lb/h each), none in the product and water streams at the table's 0.01 lb/h resolution | read (Google Patents, 2026-12); patent, facts only | D-006, D-007, D-012 |
| SRC-4 | Chumjam, A. (2001) Purification of isopropyl alcohol by heterogeneous azeotropic distillation, M.Sc. thesis, Chulalongkorn University, https://digital.car.chula.ac.th/chulaetd/54956 | ternary liquid-liquid equilibrium isopropanol/water/cyclohexane at 26 and 30 degC (plait point at 26 degC: 27.1 wt% isopropanol, 47.0 % cyclohexane, 25.9 % water); calculated top product of the azeotropic column 12.13 wt% isopropanol, 84.16 % cyclohexane, 3.71 % water (by material balance at the thesis's chosen operating point, not the azeotrope itself) | read (open thesis, 2026-12); CC BY-NC-ND 4.0: single values cited in our own words only, no tables or figures | D-007, D-012 |
| SRC-5 | processes/tert-butanol-1, propylene-pdh-1, ethanol-1 (this library) | tert-butanol-1: the structure of the balance script and of the subdivided feed; propylene-pdh-1: the producer of `product:propylene` the converted propylene links to; ethanol-1: a fermentation route, no hydration | library, internal | D-003, D-010 |
| SRC-6 | Ullmann's Encyclopedia, Isopropanol; Kirk-Othmer, 2-Propanol | indirect and direct hydration, acetone hydrogenation, commercial grades | not read (licensed); named only as route leads | D-001 |
| SRC-7 | US EPA AP-42, IPCC 2006 and other emission sources | - | not used: the plant's only emissions are the fuel-system streams, mapped as energy recovery | D-010 |
| SRC-8 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (C. Bell, MIT) | ideal-gas data of process/materials.yaml (`cheme chemistry thermo`); liquid heat capacities (HeatCapacityLiquid), heats of vaporization, vapour pressures, modified UNIFAC (Dortmund) groups and interaction parameters for the bubble points and the isopropanol/water azeotrope (an estimate near 88 wt%, the patent's value) | open-source packages queried 2026-12; single values with the package named, not open data (library ADR 0037); the underlying works were not read | materials, reactions, scripts/balance.py, D-006 to D-008 |
| SRC-9 | Tan, M.; Ibarra-Gonzalez, P.; Nikolic, I.; Ramirez Ramirez, A. (2024) Data from: Understanding the Level of Integration in Existing Chemical Clusters: Case Study in the Port of Rotterdam (record title: Representative model of the Port of Rotterdam input data), 4TU.ResearchData, doi 10.4121/2103f9fb-2030-44a9-96f3-93a46ba2d545 (related article doi 10.1007/s43615-024-00410-5) | node P7 (isopropyl alcohol) of node_data.json and its material links: cyclohexane make-up 2.648 kt/a, LP steam 1973 TJ/a, the light ends (56.7 wt% ether) and the purge streams, on about 156.5 kt/a of isopropanol in its two product streams (104.7 kt/a dried to 99.9 wt%, 51.8 kt/a sent on as about 87 wt% aqueous isopropanol to node P8; about 160 kt/a with the isopropanol in its light ends, purge and waste water) (our arithmetic: 16.9 kg/t cyclohexane, 12.6 GJ/t LP steam, about 6 % of the converted propylene to the ether) | CC BY 4.0, open; single values cited with attribution (NOTICE.md); an Aspen Plus model, not plant data, its route not stated to be the counterflow train | D-012 |
| SRC-10 | US 4,340,769 A (Deutsche Texaco AG, 1982): continuous production of lower aliphatic alcohols over a sulfonated styrene-divinylbenzene resin, https://patents.google.com/patent/US4340769A/en | description of the prior art: an earlier resin process, DE 1 210 768 (flow mode not stated), at its best (135 degC, 22 % conversion) 69 mol% of the propylene to isopropanol, 28 mol% to the ether and 3 mol% to propylene polymers | read (Google Patents full text, 2026-12); patent, facts only | D-012 |
| SRC-11 | Kailing Chemical (Zhangjiagang) Co., Ltd. (2023): environmental acceptance monitoring report of its isopropanol project, http://www.jsxrhjjc.com/UpLoad/202307/2023071758957929.pdf (in Chinese) | tables of products, equipment, raw materials and solid waste, process description (section 3.5), operation on the test days (section 9): a 50 kt/a propylene hydration plant with a resin catalyst | read (2026-12); company document, facts only | D-014 |
| SRC-12 | Block, T. J.; Gamboa Palacios, S.; van Dril, A. W. N. (2020) Decarbonisation options for large volume organic chemical production, Shell Pernis. PBL and TNO, no. 4274, https://www.pbl.nl/sites/default/files/downloads/pbl-2020-decarbonisation-options-for-large-volume-organic-chemical-production-shell-pernis_4274.pdf | section on isopropanol: direct hydration, its liquid-phase and vapour-phase conditions, the Pernis plant's separation; indirect hydration as the older route on refinery-grade propylene; acetone hydrogenation where acetone is in excess | read (2026-12); open report, facts only | D-001, D-014 |
| SRC-13 | Liu Zhongmin et al. (2005) review of isopropanol by direct hydration of propylene, Fine and Specialty Chemicals 13 (15), https://dmto.dicp.ac.cn/dnl12eng/2005-15.PDF (in Chinese) | the three direct-hydration processes in industrial use and their conditions; drawbacks of the indirect route; DICP's own catalyst, a modified beta zeolite | read (2026-12); facts only | D-001, D-014 |
| SRC-14 | Request for correction no. 05002 to the US EPA on the listing of isopropyl alcohol (2005), https://www.epa.gov/sites/production/files/2019-04/documents/05002.pdf | the industry's description of the strong-acid, weak-acid and catalytic processes and of where each is used | read (2026-12); an industry submission, not an EPA finding; facts only | D-001 |
| SRC-15 | Technip Energies / Badger Licensing: isopropyl alcohol technology leaflet, https://ten.com/sites/energies/files/2025-01/badger_ipa_flysheet.pdf | acetone hydrogenation in a trickle bed over supported nickel, distillation near the azeotrope | read (2026-12); licensor's leaflet, facts only | D-001 |
| SRC-16 | `deployments/isopropanol.yaml` (this library) | eleven plant records with their own sources | library | D-002, D-014 |

## D-001 Route: direct hydration of propylene over acidic resin

Isopropanol is made by three industrial routes (SRC-2): the indirect hydration (propylene
absorbed in 60 to 85 % sulfuric acid, hydrolysed, stripped), the direct hydration of propylene
over an acidic catalyst, and the hydrogenation of acetone (which comes from the cumene-hydroperoxide
route of cumene-1, so it is a surplus-acetone route, not a propylene route). We choose the
direct hydration over a strongly acidic ion-exchange resin, in the liquid phase with a large
excess of water (SRC-1), for three reasons. It needs no sulfuric acid, so no acid
re-concentration and no acid-sludge or spent-acid stream (corrosion, ASSUMED to lower the capital
cost; not quantified). Its open source is a complete patent with the conditions, the conversion
and the by-product (SRC-1), where the others are named in the BREF without figures (SRC-2). And it
uses a 92 mol% propylene cut, which is what a refinery or steam-cracker C3 splitter supplies
cheaply (D-003).

Rejected, and recorded for later work (descriptions sourced on 2026-12-31 where a source is
named, else still ASSUMED general knowledge):

- Indirect sulfuric-acid hydration: propylene is absorbed in sulfuric acid (about 60 % in the
  weak-acid process) and the sulfates are hydrolysed; the crude contains diisopropyl ether, acetone
  and polymer oils (SRC-14). It takes refinery-grade propylene (SRC-12) of low concentration, and
  the hydrolysis and the acid regeneration use much steam, with corrosion and waste-water
  problems (SRC-13). No open source with a closed mass balance was found.
- Acetone hydrogenation: in a trickle bed over supported nickel (SRC-15), suited to sites with
  excess acetone (SRC-12; cumene-1 and phenol). About 100 degC and 20 bar and a copper catalyst
  stay ASSUMED. It makes isopropanol from a co-product, not from propylene, and so belongs in an
  entry of its own that links acetone from cumene-1.
- Gas-phase hydration over supported phosphoric acid: 180 to 260 degC at about 2.0 to 2.5 MPa with
  5 to 7 % conversion per pass (SRC-13), or about 180 degC and 35 bar (SRC-12), so a large
  propylene recycle. The text before 2026-12-31 gave 250 bar for this route, ASSUMED; that was
  wrong for it. About 20 MPa belongs to the liquid-phase process with a dissolved tungsten
  catalyst at 240 to 280 degC (SRC-13). A supported tungsten oxide variant stays ASSUMED. These
  are different reactors and recycles and are not designed.

## D-002 Capacity, time basis and product grade

100 kt/a of isopropanol in 8000 h, 12.5 t/h (ASSUMED: a judgement; D-014 compares it with
recorded plants). The product is isopropanol of 99.96 wt% (0.04 wt% water, about 4 wppm
cyclohexane), meeting the common 99.9 wt% grade; no commercial specification was read. It leaves
the azeotropic column at 369 K and is cooled to 313 K for storage (E-301, ASSUMED). The
functional unit is 1 kg of this product (stream S24).

## D-003 Feed: the C3 cut and its three parts

The feed is a C3 cut of 92 mol% propylene and 8 mol% propane (a two-component surrogate of the
patent's cut, SRC-1; ASSUMED to be the supplier's grade: refinery propylene of about this
purity is the usual feed, but the library's propylene-pdh-1 makes polymer-grade propylene,
L-5). The flowsheet books the one cut as three terminals, as tert-butanol-1 does with its
raffinate: the propylene the reactors convert (PRC, 0.7065 kg per kg of product, D-012), the propylene
that passes the reactors unconverted (PRU, 0.0204 kg/kg, 2.8 % of the propylene) and the propane
(PRA, 0.0662 kg/kg). PRU and PRA leave in the residual gas; they carry no burden in the LCI
(D-010). The cut is liquid from storage at 1500 kPa(a) and 298 K and is pumped to the reactors
(P1).

## D-004 Reactions, conversion and selectivity

Two liquid-phase reactions: C3H6 + H2O <=> (CH3)2CHOH (heat of reaction -53.1 kJ/mol, from the
formation enthalpies of SRC-8 for the liquid-phase reaction) and 2 C3H6 + H2O -> (CH3)2CH-O-CH(CH3)2
(-106.2 kJ/mol). The train is one conversion step: 97.2 % of the propylene reacts, 99.4 % of
that to isopropanol and 0.6 % to diisopropyl ether (SRC-1, Example 6; ASSUMED to carry over to
this scale and this cut). No other by-product (hexenes, n-propanol, acetone, oligomers) is modelled: the
patent reports isohexenes plus n-propanol below 0.1 mol% of the converted propylene in Example 6
(0.1 mol% in Example 1), a laboratory result; they enter only the sizing of the entrainer purge
(D-012, L-3). The equilibrium of the hydration is
not computed: the conversion is the patent's, and its consistency with the equilibrium at
150 degC and 100 bar was not checked here. The ether selectivity is bounded from the same
patent in D-012 (0.5 to 1.0 % in its counterflow examples on the 92 mol% cut, 7 to 8 % in its
co-current comparisons); the design keeps Example 6's 0.6 %.

## D-005 Reactor train, pressure and the high-pressure separator

Four resin reactors in counterflow of water and C3 cut at 100 bar and a mean 150 degC, with 10 kg
of water per kg of cut at the inlet (SRC-1, Examples 1 and 6; ASSUMED the same ratio). The
water enters at 407.95 K, the cut at 298 K; the mixed feed S6 at 400.7 K (ASSUMED) is chosen so
that core's conversion-step energy balance leaves only 24 kW (Q7) for the reactors' cooling
water at an effluent of 423 K, so the train is nearly adiabatic. The effluent flashes in a
high-pressure separator V-101: the residual gas (all the propane, 79 % of the ether, 2.8 % of
the propylene, with water vapour at 25 wt%) goes to the fuel system, the aqueous crude (3.8 mol%
isopropanol) to the feed/effluent exchanger. There is no propylene recycle: the counterflow
train converts the propylene almost completely (SRC-1), so the passing propylene leaves with
the propane. The resin volume (about 165 m3 in all, a space velocity of 0.5 to 1 1/h inside the
patent's 0.2 to 3 1/h on the train's feed) and its life (two years) are ASSUMED; the patent
sizes a laboratory reactor only.

## D-006 Crude column C-101

The crude (after E-101, let down to 200 kPa(a) and mixed with the decanter's aqueous phase) goes
to a column at 150 kPa(a) at the top and 170 kPa(a) at the bottom. The bottoms are water (99.997 wt%)
and return to the reactors (S16); the distillate S12 holds 86 wt% isopropanol, just below the
azeotrope (SRC-3), with the cyclohexane of the decanter's aqueous phase; a small side draw (44 kg/h)
takes the ether, with some isopropanol and water, to the fuel system (S13). The splits are
ASSUMED (a component separator, no column model: L-1). The reflux is 1.3 times the minimum
reflux found from the pinch of the isopropanol/water binary at the feed's flash (Rmin 1.155,
reflux 1.50; the cyclohexane and ether traces left out; ASSUMED factor 1.3, scripts/balance.py).
The water recycle of 95 t/h is the large flow of this design; it carries 3.0e-5 isopropanol
mole fraction back to the reactors (a closed recycle, the tear S16).

## D-007 Azeotropic column C-301 and decanter

The distillate S12 (86 wt% isopropanol) is dried with cyclohexane (SRC-3): the feed to C-301 is
the distillate and the decanter's organic phase. The dry isopropanol leaves at the bottom
(99.96 wt%); the top, near the ternary heteroazeotrope (about 12 wt% isopropanol, 84 wt% cyclohexane,
4 wt% water in SRC-4's calculated top product), is condensed and cooled to 313 K, and a decanter
splits it into an aqueous phase (back to the crude column, S15) and an organic phase (back to
C-301, S14). The split of C-301 (99.95 % of the water and practically all the cyclohexane
overhead) and the decanter's split (most of the water and a majority of the isopropanol in the
aqueous phase) are ASSUMED, on the plait point of SRC-4 for the position; there is no liquid-liquid
model in the flowsheet (L-3). C-301 has no reflux beyond the organic phase (L-4). The
cyclohexane circulates in a loop with a purge: X301 bleeds 0.155 % of the organic phase to the
fuel system (D-012), and the make-up (6.34 g/kg, 2026-12-17; 4.1 mg/kg of trace losses before)
replaces what the purge and the product (4 wppm, a loss share of 1e-6 of the column feed to the
bottoms, ASSUMED) take; the make-up's design specification fixes the circulation at 84 wt% of
the top (SRC-4). Pressure 150 kPa(a) at the top and 170 kPa(a) at the bottom (ASSUMED: near atmospheric,
on LP steam; the Exxon high-pressure scheme, SRC-3, was not designed).

## D-008 Heat integration, utilities and duties

LP steam (450 kPa(a), 421 K, ASSUMED level) heats the reboilers of C-101 (388 K) and C-301
(369 K); MP steam (1500 kPa(a), 471 K, ASSUMED) the trim heater E-102 of the reactor water; cooling
water (298 to 308 K, ASSUMED) the condensers, the product cooler and the reactors' residual heat; electric drives for
the pumps. One heat integration is taken: the feed/effluent exchanger E-101 heats the
reactor water (S17 to S18, 403 K) with the aqueous crude (S9 to S10), a hot-inlet to cold-outlet
approach of 20 K (ASSUMED); E-102 trims the water to the 407.95 K that S6 needs (the 4.8 K
that E-101's approach cannot reach). The columns are not heat-integrated with each other
(ASSUMED; the steam is the plant's main energy item). Core calculates the reactor train's
duty (Q7, the conversion step, 23.6 kW); scripts/balance.py gives the others and writes them
into the flowsheet as assumed values citing the script. Duties per stream, kW:

| stream | kW | item |
|---|---|---|
| Q1 | 564.0 | E-102 water trim heater (MP steam) |
| Q2 | 7317.9 | C-101 reboiler (LP steam) |
| Q3 | 9716.3 | C-101 condenser (cooling water) |
| Q4 | 9065.3 | C-301 reboiler (LP steam) |
| Q5 | 9188.7 | C-301 condenser and decanter cooler (cooling water) |
| Q6 | 615.0 | E-301 product cooler (cooling water) |
| Q7 | 23.6 | reactor train R-101 to R-104 residual heat (core's conversion duty) |
| Q8 | 2142.9 | E-101 feed/effluent exchanger (internal) |
| P1 | 522.7 | pumps of the reactor feed to 100 bar |
| P2 | 2.4 | pumps of the crude column |
| P3 | 4.1 | pumps of the azeotropic column |

Per kg of isopropanol: LP steam 1.311 kWh (Q2 + Q4, 4.72 GJ/t), MP steam 0.0451 kWh, cooling water
1.563 kWh (Q3 + Q5 + Q6 + Q7), electricity 0.0423 kWh (P1 to P3), all counted as heat or work
delivered (2026-12-17, with the entrainer purge of D-012). The LP steam is a lower bound (D-012):
both columns are taken at or near their minimum energy. The comparison with other values for the
route is in D-012 and the benchmarks.

## D-009 Equipment

Eight items (equipment/equipment-list.yaml): the reactor train, the high-pressure separator,
the feed/effluent exchanger and trim heater, the two columns, the decanter and the product
cooler. Materials and sizes are not set at this stage; the notes record the resin volume range
(D-005) and that the crude column's feed needs stainless steel or a lined carbon steel (resin
leachate). No pump or compressor is listed (the pumps are energy streams only).

## D-010 LCI

Preliminary cradle-to-gate inventory (lca/lca.yaml), as the foreground of a library study. The
converted propylene (feed:PRC) is linked to the `product:propylene` of propylene-pdh-1; the
passing propylene (PRU) and the propane (PRA) are free: they leave in the residual gas, which goes to the fuel system
and is cut off at energy recovery without credit (ADR 0054). Demineralised water links the
shared water entry; steam (LP, MP) the shared steam-heat entry; electricity and cooling water
the shared proxies; cyclohexane the library producer cyclohexane-1 (product:CYHP, kg for kg,
6.34 g/kg since D-012; linked 2026-12-18, see L-6); the residual gas and the light ends with the
entrainer purge the energy-recovery entry. The resin's replacement is cut off at
58 t/a (0.58 g per kg of product, 0.007 % of the input mass). Fugitive losses, storage breathing and
column vents are excluded as zero without an amount (an emission_exclusion). No values from
ecoinvent, GaBi or Carbon Minds are used; the factors are the library's open ones.

## D-011 DWSIM scope

DWSIM 9.0.5 (Peng-Robinson, DWSIM's own kij, in core's container) simulates only the cold
feed of the reactor train (process/simulation.yaml): the cut mixer M100, the trim heater E-102 and
the feed mixer M101. Everything else is excluded and keeps its propagated flows and the balance
script's duties: the feed/effluent exchanger (its one energy stream Q8 joins two units, which core's
DWSIM mapping does not take), the reactor train (core's DWSIM reactor has one outlet, the train
makes a liquid and a gas), V-101, and the distillation blocks (the azeotropes need a fitted
activity-coefficient model that is not recorded here). The pumps are energy streams, not units, so
DWSIM mixes at 1500 kPa(a). Result of the recorded run (process/simulation-run.json): the
reactor feed S6 at 394.7 K against the assumed 400.7 K, and the trim duty 613 kW against the script's
564 kW (+9 %); both are checks of the script's liquid heat capacities on a different package, at a
lower pressure, and are not adopted. The assumed values stay (the flowsheet's S6 is the point at
which core's conversion duty closes, D-005).

## D-012 Entrainer purge, ether bound and the steam as a lower bound (2026-12-17)

Issue #1901, from the Port of Rotterdam comparison (tracker #1887), found three values
optimistic. Before: cyclohexane make-up 4.1 mg/kg with a closed loop, ether selectivity 0.6 %
from one example, LP steam 4.72 GJ/t from shortcut columns. Decided:

**Entrainer purge (changed).** A closed hydrocarbon loop would collect any hydrocarbon
by-product of the reactors that boils near the entrainer and stays in the organic phase:
propylene dimers (C6 olefins). SRC-1 reports isohexenes plus n-propanol at below 0.1 mol% of the
converted propylene in Example 6 (0.1 mol% in Example 1, 0.6 to 1.0 mol% in its co-current
comparisons), and an earlier resin process (DE 1 210 768, flow mode not stated) lost 3 mol% of
its propylene to polymers (SRC-10). X301 now bleeds 0.155 % of the organic phase (S27, 88 kg/h,
90 wt% cyclohexane) to the fuel system with the light ends (M103, S28 to LTE). C6 is not a
component of the flowsheet, so the purge is sized by hand on three assumptions:

- C6 formation: 0.05 % of the converted propylene, 4.4 kg/h (ASSUMED: half of SRC-1's bound of
  below 0.1 mol% for isohexenes plus n-propanol in Example 6, since that row counts the
  n-propanol too). At the full 0.1 % the purge would be about 177 kg/h (a split of about 0.31 %)
  and the make-up about 12.7 g/kg.
- Where it goes: all of it overhead with the azeotrope in C-101 and into the decanter's organic
  phase (ASSUMED, a worst case). The model's own splits point the other way: 79 % of the ether
  (boiling at 68.4 degC) leaves V-101 with the residual gas and the rest leaves C-101 in the light
  ends S13, none reaches the loop; the hexene isomers boil at 54 to 73 degC (SRC-8), so most of
  them would likely leave the same way, and the n-propanol of the patent's row (97 degC) would
  follow the isopropanol and the water. On this count the purge and the make-up are upper
  estimates.
- Its limit in the circulating organic phase: 5 wt% (ASSUMED, no source: low enough for the
  heteroazeotrope and the decanter split of D-007, set for cyclohexane, to stay valid).

Result: the make-up is 6.34 g/kg (79 kg/h, calculated by the design specification `entrainer`),
and the purge carries 8.5 kg/h of isopropanol, which raises the converted propylene by 0.07 % to
0.7065 kg/kg. The cyclohexane balance closes: the make-up S25 (79.19 kg/h) equals the cyclohexane
in the purge (79.14 kg/h) and in the product (0.05 kg/h). The make-up scales with the C6 rate
(about 12.7 g/kg at the full 0.1 %) and with the inverse of the assumed limit (3.2 g/kg at
10 wt%, 15.8 g/kg at 2 wt%); it would be much smaller if most of the C6 left with the residual
gas and the light ends. Open range: SRC-3's plant test lists cyclohexane only in the overhead and
the organic recycle, none in the product and water streams at its 0.01 lb per 100 lb
resolution (below 0.1 g/kg; vents and purges are not listed). The Port of Rotterdam model needs
16.9 g/kg (SRC-9, per t of the isopropanol in its two product streams, a third of which leaves
as about 87 wt% aqueous isopropanol without passing its dehydration), most of it in a purge of
67 wt% cyclohexane, and puts 0.1 wt% cyclohexane in
its product, a thousand times SRC-3's 1 wppm. Our value lies between the two.

Rejected: a vent loss calculated from an inert flow, since no inert flow is sourced (the vents
stay an emission exclusion, D-010). Also rejected: an aqueous purge. The crude column's bottoms
are all recycled (D-006), and no open source for the resin process gives a purge of the water
recycle; the Rotterdam model purges 0.114 t of water per t with 9 % isopropanol (L-10).
cyclohexane-1 (#1739) will supply the entrainer once it is in the library; the mapping target
of feed:CYH in lca/mappings.yaml is not changed (its text gives the new make-up).

**Ether selectivity (kept, bounded).** The design keeps Example 6's 0.6 %: it is the
counterflow trickle mode on the 92 mol% cut that D-005 follows. The same patent bounds it
(SRC-1):

| examples | mode | ether selectivity |
|---|---|---|
| 1 to 4, 6, 7 (92 mol% cut) | counterflow | 0.5 to 1.0 %, the higher values at lower conversion |
| 5, 8 (58 mol% cut) | counterflow | 1.1 and 1.5 % |
| 9, 10, 12, 13 (92 mol% cut) | co-current comparison | 7 to 8 %, at 72 to 78 % conversion |
| 11, 14 (58 mol% cut) | co-current comparison | 11 and 12 % |

The Rotterdam model's 6 % (SRC-9) is of the co-current order; its route is not stated to be the
counterflow train. Calculated effect: the converted propylene per kg of isopropanol scales with
the inverse of the isopropanol selectivity. At 1.0 % ether it is 0.709 kg/kg (+0.4 %); at the
co-current 8 % it is 0.763 kg/kg (+8 %), and the extra ether goes to the fuel system. The bound
is recorded in feed:PRC's notes in lca/lca.yaml.

**LP steam (kept, labelled a lower bound).** 1.311 kWh/kg (4.72 GJ/t) is a lower bound. Both
columns are taken at or near their minimum energy:

- C-101 runs at 1.3 times the minimum reflux of the isopropanol/water binary's pinch, without
  the cyclohexane, the ether and heats of mixing (D-006).
- C-301's top is fixed at SRC-4's calculated top product (84.16 wt% cyclohexane), with no reflux
  beyond the decanter's organic phase (D-007, L-4); stages and reflux are not computed.

Stages, feed conditions, heat losses and tracing are not counted. Open comparisons:

- SRC-3's plant test of a pressurised azeotropic column (135 psig) on a like feed (88 wt%)
  takes 2.15 kg of 175 psig steam per kg of isopropanol. That is about 4.2 GJ/t at the steam's
  condensing heat (1.97 MJ/kg at 1308 kPa(a), IAPWS, our arithmetic), gross, before the
  22 psig steam the column regenerates in its condenser (1.88 kg per kg of isopropanol, 0.87 kg
  per kg of the 175 psig steam). Our C-301 takes 2.61 GJ/t, 0.62 of it.
- The Rotterdam model takes about 12.6 GJ/t of LP steam for its whole plant (SRC-9), per t of
  the isopropanol in its two product streams, of which it dries only about two thirds.

The figure stays in the flowsheet and the LCI, marked a lower bound in lca/lca.yaml (feed:LPS
notes, dataset system_boundary.excluded) and in the flowsheet's reboiler duties. Not done here:
a rigorous model of both columns with a fitted ternary liquid-liquid model (NRTL or UNIQUAC).
It would replace the bound and is the open item of L-1.

## D-013 The Aspen Plus cross-check (2026-12-18)

An Aspen Plus V14 model of the simulated part (`process/aspen/isopropanol-1.inp`, `.bkp`, mapping
`process/simulation.aspen-plus.yaml`) was drafted by `cheme process aspen-input`, built with the
batch engine and compared with DWSIM's run (`process/simulation-run.aspen-plus.md`, ADR 0110,
0113). It is the scope of D-011: the cut mixer M100, the water trim heater E102 (403.15 K to
407.95 K, 50 kPa pressure drop) and the feed mixer M101; everything else stays outside.
Peng-Robinson (PENG-ROB) on both sides.

Hand edits to the draft: the bare formulas of isopropanol, diisopropyl ether and cyclohexane are
not found in the databank (Aspen names the isomers `FORMULA-n`), so the aliases are `C3H8O-2`
(isopropanol, the isomer that is neither n-propanol, `C3H8O-1`, 369.4 K, nor methyl ethyl ether,
`C3H8O-3`, 279.5 K), `C6H14O-3` (diisopropyl ether, normal boiling point 341.6 K against 341.5 K)
and `C6H12-1` (cyclohexane, 354.6 K against 353.9 K); each checked by its boiling point under
Peng-Robinson. Isopropanol's is 348.5 K under Peng-Robinson against 355.4 K measured, which is
the package's, not an alias error, and matters for the excluded columns (D-006, D-007), not for
this scope. With the three aliases Aspen ends with no error and no warning.

Result: no listed difference. The three compared streams (S4, S19 and S6, the reactor feed) agree
in flow within 0.01 % and in mole fraction within 1e-6. The case authors the temperatures,
pressures and the trim duty Q1 (D-011), so they are not compared and Aspen's E102 duty is not
read back; the check of the reactor feed temperature and of Q1 that D-011 names stays with
DWSIM. The cross-check therefore tests the mixing arithmetic and the feed definition only, not
the property data. No difference is critical and none stays open.

## D-014 Industrial evidence for the route, the capacity and the boundary (2026-12-31)

Issue #1129 left the deployment of the chosen route unverified. `deployments/isopropanol.yaml`
(SRC-16) now records eleven plants, a sample and not a census.

**Route: evidenced in kind, not in this form.** Direct hydration of propylene is stated by the
sources for five plants (Dongying, Zhangjiagang and Binhai in China, Pernis, Taloja). For the
resin:

- Dongying (Haike Xinyuan, 30 kt/a, started November 2005): the operator names a dedicated resin
  catalyst and places the plant in the gas-liquid route over a cation-exchange resin. This is the
  only plant marked `same_route_as`. The evidence is contested: the licensor's review of the same
  year describes its catalyst as a modified beta zeolite (SRC-13).
- Zhangjiagang (Kailing, 50 kt/a, built 2023): the acceptance report lists the spent hydration
  catalyst as a resin (SRC-11). It does not say ion-exchange resin, so the plant is not marked,
  but it is the best documented one and close to this design in its reactor: propylene vapour and
  liquid water at 8.4 MPa and 140 to 170 degC over staged fixed beds.

Moers, Herne and Yeosu make isopropanol from propylene, but their sources do not state direct
hydration or do not name a catalyst; Taloja doses phosphoric acid, which points to another
catalyst.

**How the documented resin plant differs from this design.** Kailing (SRC-11; ratios are our
arithmetic on the report's annual figures):

| item | Kailing | this design |
|---|---|---|
| propylene conversion per pass | about 65 %, unconverted propylene recycled | 97.2 % in counterflow, no recycle (D-005) |
| propylene feed | at least 99.9 %, 0.749 kg/kg | 92 mol% cut, 0.7065 kg/kg converted (D-003) |
| propylene to the ether | about 6.6 % (3 kt/a of ether sold) | 0.6 %, ether to fuel (D-012) |
| drying | a column with an organic reflux phase rich in the ether; no cyclohexane among the raw materials | cyclohexane (D-007) |
| water | recycled, about 1.3 kt/a discharged | recycled, no purge (L-10) |

The counterflow train of US 4,760,203 with 97 % conversion was not found in a plant. The 6.6 %
lies near the patent's co-current 7 to 8 % and the Rotterdam model's 6 % (D-012), so 0.6 % is
optimistic for a plant like Kailing's. The numbers stay: they are the patent's for the
counterflow mode this entry describes, D-012 already bounds the effect (0.763 kg/kg at 8 %
ether), and Kailing runs another flow scheme, so its report does not show an error in them. The
cyclohexane drying does have a plant: Pernis uses it in a closed cycle (SRC-12).

**Capacity.** 100 kt/a stays ASSUMED. It is about three and two times the plants with a resin stated by a
source (30 and 50 kt/a) and below the largest propylene-based plants recorded (150 to 165 kt/a at
Pernis, Moers and Yeosu, catalyst not stated); Taloja has 70.2 kt/a and Herne 85 kt/a. DICP lists
a 2017 licence for 100 kt/a (Taloja's operator); no evidence was found that it was built.

**Boundary.** Confirmed as the issue asks: from propylene and water at the plant's inlet, through
hydration and distillation, to solvent-grade isopropanol (99.96 wt%, D-002) cooled to storage.
Pernis and Zhangjiagang end the same way, with dried isopropanol from a distillation train.
Outside: propylene production (linked, D-010), further purification to electronic grade, and
recovery of the ether for sale. Zhangjiagang also has a light-ends and a heavy-ends column after
the drying, which this design does not (L-11).

**OPEN:**

- a plant with the counterflow train of US 4,760,203, and any tie of Moers to that process;
- the catalysts of Moers, Herne, Pernis, Yeosu and Binhai, and the conflict on Dongying's;
- a plant record for indirect hydration (none of the sources read states it for a named site);
- a commercial specification for the solvent grade;
- not reached: the pages of ExxonMobil and S&P Global (robots.txt refused, HTTP 403), the Indian
  clearance portal's process description for the Taloja expansion (certificate not verifiable),
  and the J-STAGE papers on the Tokuyama process and on the history of the routes (connection
  closed).

## Limits

- L-1 No column model: the columns are component splits with ASSUMED shares; stages, reflux
  and feed locations are not computed. C-101's reflux is a pinch estimate. The steam is
  therefore a lower bound (D-012).
- L-2 The bubble points and duties use modified UNIFAC (Dortmund) with an ideal vapour at
  150 to 200 kPa(a), not a fitted model; the isopropanol/water azeotrope is an estimate (SRC-8).
- L-3 The decanter's split and the ternary have no liquid-liquid model; the splits are
  ASSUMED on SRC-4's plait point. No by-product beyond the ether (hexenes, n-propanol, acetone) is
  modelled; the entrainer purge is sized on an ASSUMED C6 rate (half of SRC-1's bound), all of
  it ASSUMED to reach the loop, a worst case (D-012).
- L-4 C-301 has no reflux beyond the organic phase; the Exxon high-pressure design (SRC-3) was not
  designed, an atmospheric azeotropic column is used.
- L-5 Polymer-grade propylene (propylene-pdh-1) stands in for the propylene of a refinery or
  steam-cracker C3 cut; the cut's real supply chain is not modelled.
- L-6 Link closed 2026-12-18: the cyclohexane make-up was mapped to the generic organic estimate
  while no cyclohexane producer was in the library; since cyclohexane-1 (benzene hydrogenation,
  99.86 wt%, #1739) joined, feed:CYH links to its product:CYHP kg for kg (lca/mappings.yaml).
  The make-up itself (6.34 g/kg) still rests on an ASSUMED C6 rate, an ASSUMED worst-case routing
  of the C6 to the loop and an ASSUMED limit of C6 hydrocarbons in the loop (D-012). The
  producer's 0.12 wt% methylcyclohexane (about 8 mg/kg of isopropanol) is neglected.
- L-7 DWSIM covers only the cold feed of the reactors (D-011): the material balance is core's, the
  energy balance is the balance script's (thermo packages), with no rigorous simulation behind the
  reactor, the separator or the splits.
- L-8 The reactor's adiabatic temperature profile, the resin volume, its life and its leaching
  are ASSUMED; no kinetics or deactivation is modelled.
- L-9 No piping, instrumentation, safety or economic study; not reviewed (`validation:
  unreviewed`).
- L-10 No purge of the water recycle and no aqueous waste water: the crude column's bottoms are
  all recycled (D-006, D-012); resin leachates and acids that would build up in the water loop
  are not modelled.
- L-11 No light-ends or heavy-ends column after the drying, which the plant at Zhangjiagang has
  (D-014): the product's purity rests on the ASSUMED splits, with no other organic by-products in
  the flowsheet.
