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
| SRC-1 | US 4,760,203 A (Deutsche Texaco AG, granted 1988): process for the production of isopropanol and tertiary alcohols, https://patents.google.com/patent/US4760203A/en | description and Table II: acidic cation-exchange resin in counterflow reactors, water in large excess (about 10 kg per kg of olefin feed), 150 degC mean, 100 bar, space velocity 0.2 to 3 1/h; C3 cut of 92 mol% propylene; Example 6: 97.2 % conversion of the propylene, 99.4 % selectivity to isopropanol, 0.6 % to diisopropyl ether, about 79 % of the ether in the gas phase of the high-pressure separator; Examples 1 to 4, 6, 7 | read (Google Patents full text, 2026-12); patent, facts only | D-001, D-003 to D-005, D-009 |
| SRC-2 | Falcke, H. et al. (2017) LVOC BREF, EUR 28882 EN, doi 10.2760/77304, section on isopropanol | the routes to isopropanol (direct hydration, indirect sulfuric-acid hydration, acetone hydrogenation); no figures | routes only, open (EU) | D-001 |
| SRC-3 | US 4,161,429 A (Exxon Research and Engineering, 1979): dehydration of isopropyl alcohol by azeotropic distillation with a hydrocarbon entrainer, https://patents.google.com/patent/US4161429A/en | the isopropanol/water azeotrope at about 88 wt% isopropanol; entrainer cyclohexane, a ternary heteroazeotrope overhead, a decanter returning the organic phase as reflux; product below about 500 wppm water and about 1 wppm cyclohexane | read (Google Patents, 2026-12); patent, facts only | D-006, D-007 |
| SRC-4 | Chumjam, V. (2001) M.Sc. thesis, Chulalongkorn University, https://digital.car.chula.ac.th/chulaetd/54956 | ternary liquid-liquid equilibrium isopropanol/water/cyclohexane at 26 and 30 degC (plait point at 26 degC: 27.1 wt% isopropanol, 47.0 % cyclohexane, 25.9 % water); calculated top product of the azeotropic column 12.13 wt% isopropanol, 84.16 % cyclohexane, 3.71 % water | read (open thesis, 2026-12); single values | D-007 |
| SRC-5 | processes/tert-butanol-1, propylene-pdh-1, ethanol-1 (this library) | tert-butanol-1: the structure of the balance script and of the subdivided feed; propylene-pdh-1: the producer of `product:propylene` the converted propylene links to; ethanol-1: a fermentation route, no hydration | library, internal | D-003, D-010 |
| SRC-6 | Ullmann's Encyclopedia, Isopropanol; Kirk-Othmer, 2-Propanol | indirect and direct hydration, acetone hydrogenation, commercial grades | not read (licensed); named only as route leads | D-001 |
| SRC-7 | US EPA AP-42, IPCC 2006 and other emission sources | - | not used: the plant's only emissions are the fuel-system streams, mapped as energy recovery | D-010 |
| SRC-8 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (C. Bell, MIT) | ideal-gas data of process/materials.yaml (`cheme chemistry thermo`); liquid heat capacities (HeatCapacityLiquid), heats of vaporization, vapour pressures, modified UNIFAC (Dortmund) groups and interaction parameters for the bubble points and the isopropanol/water azeotrope (an estimate near 88 wt%, the patent's value) | open-source packages queried 2026-12; single values with the package named, not open data (library ADR 0037); the underlying works were not read | materials, reactions, scripts/balance.py, D-006 to D-008 |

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

Rejected, and recorded for later work (the descriptions below are general knowledge of the
routes, ASSUMED, with no source read here beyond the BREF's naming of them):

- Indirect sulfuric-acid hydration: no open source with a closed mass balance was found; it
  needs a sulfuric-acid concentration loop and makes a diisopropyl ether and polymer by-product
  stream and a dilute-acid waste. It would also take propylene of lower purity.
- Acetone hydrogenation over a nickel or copper catalyst (about 100 degC, 20 bar): attractive
  where acetone is in surplus (cumene-1 and phenol), but it makes isopropanol from a co-product,
  not from propylene, and so belongs in an entry of its own that links acetone from cumene-1.
- Gas-phase hydration over supported phosphoric acid or a tungsten oxide catalyst (about 250 degC,
  250 bar, low per-pass conversion, a large propylene recycle): a different reactor and a
  recycle compressor; no open source with figures was read here, so it is not designed.

## D-002 Capacity, time basis and product grade

100 kt/a of isopropanol in 8000 h, 12.5 t/h (ASSUMED: no open source read here sizes a
plant of this route, and a plant of this size is a judgement within the range of world-scale
direct-hydration units). The product is isopropanol of 99.96 wt% (0.04 wt% water, about 4 wppm
cyclohexane), meeting the common 99.9 wt% grade; no commercial specification was read. It leaves
the azeotropic column at 369 K and is cooled to 313 K for storage (E-301, ASSUMED). The
functional unit is 1 kg of this product (stream S24).

## D-003 Feed: the C3 cut and its three parts

The feed is a C3 cut of 92 mol% propylene and 8 mol% propane (a two-component surrogate of the
patent's cut, SRC-1; ASSUMED to be the supplier's grade: refinery propylene of about this
purity is the usual feed, but the library's propylene-pdh-1 makes polymer-grade propylene,
L-5). The flowsheet books the one cut as three terminals, as tert-butanol-1 does with its
raffinate: the propylene the reactors convert (PRC, 0.706 kg per kg of product), the propylene
that passes the reactors unconverted (PRU, 0.0203 kg/kg, 2.8 % of the propylene) and the propane
(PRA, 0.0662 kg/kg). PRU and PRA leave in the residual gas; they carry no burden in the LCI
(D-010). The cut is liquid from storage at 1500 kPa(a) and 298 K and is pumped to the reactors
(P1).

## D-004 Reactions, conversion and selectivity

Two liquid-phase reactions: C3H6 + H2O <=> (CH3)2CHOH (heat of reaction -53.1 kJ/mol, from the
formation enthalpies of SRC-8 for the liquid-phase reaction) and 2 C3H6 + H2O -> (CH3)2CH-O-CH(CH3)2
(-106.2 kJ/mol). The train is one conversion step: 97.2 % of the propylene reacts, 99.4 % of
that to isopropanol and 0.6 % to diisopropyl ether (SRC-1, Example 6; ASSUMED to carry over to
this scale and this cut). No other by-product (hexenes, acetone, oligomers) is modelled; the
patent's example reports none, a laboratory result (L-3). The equilibrium of the hydration is
not computed: the conversion is the patent's, and its consistency with the equilibrium at
150 degC and 100 bar was not checked here.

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
cyclohexane circulates in a closed loop; only its losses are made up (4.1 mg/kg, a loss share of
1e-6 of the column feed to the bottoms, ASSUMED), which fixes its circulation at 84 wt% of the top
(SRC-4). Pressure 150 kPa(a) at the top and 170 kPa(a) at the bottom (ASSUMED: near atmospheric,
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
| Q1 | 563.6 | E-102 water trim heater (MP steam) |
| Q2 | 7313.4 | C-101 reboiler (LP steam) |
| Q3 | 9710.0 | C-101 condenser (cooling water) |
| Q4 | 9064.2 | C-301 reboiler (LP steam) |
| Q5 | 9187.7 | C-301 condenser and decanter cooler (cooling water) |
| Q6 | 615.0 | E-301 product cooler (cooling water) |
| Q7 | 23.6 | reactor train R-101 to R-104 residual heat (core's conversion duty) |
| Q8 | 2141.4 | E-101 feed/effluent exchanger (internal) |
| P1 | 522.4 | pumps of the reactor feed to 100 bar |
| P2 | 2.4 | pumps of the crude column |
| P3 | 4.1 | pumps of the azeotropic column |

Per kg of isopropanol: LP steam 1.310 kWh (Q2 + Q4), MP steam 0.0451 kWh, cooling water 1.563 kWh
(Q3 + Q5 + Q6 + Q7), electricity 0.0423 kWh (P1 to P3), all counted as heat or work delivered. The
comparison with other values for the route is in the benchmarks (no open reference found).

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
4 mg/kg, ASSUMED; amended 2026-12-17, see L-6); the residual gas and the light ends the
energy-recovery entry. The resin's replacement is cut off at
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

## Limits

- L-1 No column model: the columns are component splits with ASSUMED shares; stages, reflux
  and feed locations are not computed. C-101's reflux is a pinch estimate.
- L-2 The bubble points and duties use modified UNIFAC (Dortmund) with an ideal vapour at
  150 to 200 kPa(a), not a fitted model; the isopropanol/water azeotrope is an estimate (SRC-8).
- L-3 The decanter's split and the ternary have no liquid-liquid model; the splits are
  ASSUMED on SRC-4's plait point. No by-product beyond the ether (hexenes, acetone) is modelled.
- L-4 C-301 has no reflux beyond the organic phase; the Exxon high-pressure design (SRC-3) was not
  designed, an atmospheric azeotropic column is used.
- L-5 Polymer-grade propylene (propylene-pdh-1) stands in for the propylene of a refinery or
  steam-cracker C3 cut; the cut's real supply chain is not modelled.
- L-6 Closed 2026-12-17: the cyclohexane make-up was mapped to the generic organic estimate
  while no cyclohexane producer was in the library; since cyclohexane-1 (benzene hydrogenation,
  99.86 wt%, #1739) joined, feed:CYH links to its product:CYHP kg for kg (lca/mappings.yaml).
  Its 0.12 wt% methylcyclohexane is neglected at the 4 mg/kg make-up.
- L-7 DWSIM covers only the cold feed of the reactors (D-011): the material balance is core's, the
  energy balance is the balance script's (thermo packages), with no rigorous simulation behind the
  reactor, the separator or the splits.
- L-8 The reactor's adiabatic temperature profile, the resin volume, its life and its leaching
  are ASSUMED; no kinetics or deactivation is modelled.
- L-9 No piping, instrumentation, safety or economic study; not reviewed (`validation:
  unreviewed`).
