# Design decisions

Benzoic acid by liquid-phase air oxidation of toluene over cobalt, library issue
ChemE-as-Code/process-library#870. Concept stage: route, design basis, a PFD with a closed
material balance, duties from a balance script, preliminary gate-to-gate LCI. One entry per
decision: what was decided, why, what was rejected, what it assumes. The numbers live in the YAML
files (`process/*.yaml`, `lca/lca.yaml`); this file keeps the reasons. **No process simulator was
run** (D-008).

**Clean-room build.** Everything here comes from open sources: patents, an open thesis, European
merger decisions, a press notice and the open `chemicals`/`thermo` packages. The issue names
encyclopedia chapters; none was read and no value of theirs is used. Facts are restated in our own
words; no table, figure or text is copied.

## Source register

| id | source | read | used for |
|---|---|---|---|
| SRC-1 | US 4,339,599 A (Stamicarbon, 1982), https://patents.google.com/patent/US4339599A/en | full text | 433 K, 500 kPa, 80 ppm cobalt; 909 mol of acid recovered per 1000 mol of toluene with cobalt alone, 913 with a trace of manganese; ranges 413 to 438 K, 300 to 1000 kPa, 10 to 1000 ppm (D-004) |
| SRC-2 | US 4,578,511 A (Chimica del Friuli / Snia, 1986), https://patents.google.com/patent/US4578511A/en | full text | reactor liquid with 25 to 35 % acid and about 2 % benzaldehyde, the reaction stopping above about 35 % acid; light ends returned to the reactor; per 100 kg of acid a tar of 5.3 kg with 1.9 kg of acid, and 1.3 kg of by-products in the product (D-003, D-004, D-007) |
| SRC-3 | US 3,816,523 A (Tenneco, 1974) and US 4,965,406 A (Gadot, 1990), Google Patents | full text; fetched extract | toluene conversion 25 to 45 % and, for conventional plants, 30 to 45 %; distillation at 50 to 760 mm Hg (D-004, D-008) |
| SRC-4 | J.A.A. Hoorn, thesis, University of Twente (2005), chapter 2, https://ris.utwente.nl/ws/files/6070978/thesis_Hoorn.pdf | chapter 2 | continuous runs at 413 to 433 K and 4 to 7 bar with 0 to 6 vol% oxygen in the vent; autoclave runs kept below 8 vol% oxygen (D-005) |
| SRC-5 | European Commission, COMP/M.5785 (2010), https://ec.europa.eu/competition/mergers/cases/decisions/m5785_20101202_20310_1594974_EN.pdf | benzoic acid sections | the route; toluene about 80 % of the cost; grades, the technical grade of one plant 99.5 %; producers in Rotterdam, Kalama (USA) and Estonia (D-001, D-003) |
| SRC-6 | European Commission, COMP/M.5153 (2009), https://ec.europa.eu/competition/mergers/cases/decisions/m5153_20090109_20600_en.pdf | benzoic acid sections | the same route; flakes are the solidified liquid acid (D-003, D-008) |
| SRC-7 | CHEManager, 26 September 2017, https://chemanager-online.com/en/news/emerald-kalama-hikes-dutch-benzenoids-capacity | fetched extract | capacity steps at Rotterdam: 50 kt/a (2016) and about 100 kt/a (2017) (D-002) |
| SRC-8 | US 3,210,416 A (Standard Oil, 1965) and US 4,281,178 A, Google Patents | fetched extract; full text | vent below 8 % oxygen (D-005); the residue contains benzyl benzoate and is ordinarily incinerated (D-007) |
| SRC-9 | `chemicals` 1.5.2 and `thermo` 0.6.1 (Caleb Bell and contributors), partly through `cheme chemistry thermo` | used | formation enthalpies, heat capacities, vapour pressures, heats of vaporization, melting point and heat of fusion |

## Limits of the model
- L-1 The reactions are conversion specifications, not kinetics: temperature, pressure, residence
  time and cobalt do not act on them, and the reactor is not sized (I-01).
- L-2 Liquids are ideal (Raoult's law, no interaction parameters). Benzoic acid forms dimers in the
  vapour and in toluene; that and the heat of solution are left out. The splits of D-201 and the
  stages of the columns depend on it (I-02).
- L-3 The flakes are a liquid in the flowsheet, because a stream has no solid phase in core; the
  heat of solidification is counted in the flaker's duty.
- L-4 The cobalt acetate (10.0 kg/h, 2.4 kg/h of it cobalt) is not a component of the flowsheet. The
  LCI counts it as a consumable and, in the same amount, as a waste (D-007).

## D-001 Route and boundary (2026-12-24)
Decision: liquid-phase oxidation of toluene with air over a dissolved cobalt salt, without solvent
or bromide. Boundary: oxidation, vent treatment, toluene recovery, rectification, flaking.
Reason: both merger decisions describe commercial benzoic acid as made by the partial oxidation of
toluene (SRC-5, SRC-6), and the issue names this route.
Rejected: hydrolysis of benzotrichloride and decarboxylation of phthalic anhydride (no sign of
present commercial use in the sources read); benzaldehyde, benzyl alcohol, benzoates and the other
derivatives as products (outside this issue).

## D-002 Capacity and feed (2026-12-24)
Decision: 75 kt/a in 8000 h/a, 9375 kg/h, ASSUMED. Toluene from btx-1 (99.88 wt%), taken as pure.
Reason: 75 kt/a lies between the two capacity steps reported for Rotterdam (SRC-7).
Assumptions: sulfur compounds and olefins, which inhibit the oxidation, are not modelled.

## D-003 Product and co-products (2026-12-24)
Decision: one product, technical benzoic acid flakes of at least 99.5 wt% (99.56 wt% calculated,
the rest mostly high boilers).

| stream | fate |
|---|---|
| benzaldehyde, benzyl alcohol | returned to the oxidiser until they become acid (S15, S13); not sold |
| high boilers | 91 % to the tar, 9 % with the product |
| tar | incinerated as waste (D-007) |
| reaction water | wastewater (D-005) |

Reason: 99.5 % is the technical grade SRC-5 states for one plant and enough for benzoyl-chloride-1.
SRC-2 returns its light ends in the same way. With one product no allocation is needed.
Rejected: the 99.9 % feed and 99.98 % food grades, which need a further purification; drawing
benzaldehyde as a co-product, which would need an allocation (`docs/system-model.md`) and a
selectivity for which no plant figure was read.

## D-004 Oxidation, R-101 (2026-12-24)
Decision: 433 K, 500 kPa(a), 80 ppm(wt) cobalt in the liquid feed (SRC-1, Example I). 27.0 % of the
toluene converts per pass: 24.24 % to acid, 0.95 % to benzaldehyde, 0.17 % to benzyl alcohol,
1.35 % to high boilers lumped as benzyl benzoate, 0.29 % burnt to CO2 and CO. 60 % of the recycled
benzaldehyde and benzyl alcohol reacts on per pass. All conversions ASSUMED.
Reason: they are set to three figures of the patents.

| | this plant | source |
|---|---|---|
| acid recovered per 1000 mol of toluene | 902 mol | 909 mol (SRC-1) |
| acid in the reactor liquid | 31.7 wt% | 25 to 35 % (SRC-2) |
| benzaldehyde in the reactor liquid | 1.9 wt% | about 2 % (SRC-2) |
| high boilers leaving per 100 kg of acid | 4.7 kg | 4.7 kg (SRC-2: 3.4 in the tar, 1.3 in the product) |

So these agreements are a calibration, not a validation. 27 % is at the low end of the 25 to 45 % of
SRC-3 because the acid in the liquid stays below the 35 % at which the reaction stops (SRC-2).
The 902 mol are below SRC-1's 909 mainly because the toluene left in the vent (20 mol) is counted
as a loss; whether SRC-1 counts it is not stated.

Where 1000 mol of toluene go: 902.5 product acid, 44.6 high boilers in the tar, 4.4 high boilers in
the product, 19.8 vent, 17.5 acid in the tar, 10.5 burnt, 0.6 wastewater and traces.

Reaction heat: 13.6 MW, 1.45 kWh per kg of acid, after heating the feeds to 433 K. It leaves by
evaporating toluene (10.6 MW), as LP steam (1.3 MW) and to cooling water (1.7 MW).

## D-005 Air, overhead and vent oxygen (2026-12-24)
Decision: air is set for 4 mol% oxygen in the vent (2.23 kg/kg), compressed in two stages with an
intercooler to 600 kPa(a) (1.34 MW at the motor, isentropic efficiency 0.80, drive 0.95). The
overhead is condensed at 313 K with cooling water, the gas then cooled to 278 K with ice water; the
water is decanted and the toluene returned.
Reason: 4 % is inside the 0 to 6 vol% of SRC-4's continuous runs and half the 8 % that SRC-4 and
SRC-8 keep to for safety. At 313 K the vent would carry several times more toluene.
Assumptions: 100 kPa for liquid head and sparger, 50 kPa for the condensers; toluene and water
condense as two immiscible liquids; 3 % of the water stays in the crude; the decanted water carries
0.2 wt% benzoic acid. Surfaces that carry acid melt or could freeze it (melting point 395.6 K) run
on tempered water that rejects its heat to cooling water.

## D-006 Vent treatment, E-103 and R-102 (2026-12-24)
Decision: the vent is heated to 523 K against its own effluent and oxidised over a Pt/Pd catalyst,
adiabatic, without support fuel.
Reason: the vent holds 0.28 mol% toluene (16.5 g per kg of acid) and 0.32 mol% CO, enough to run on
its own heat.

| per kg of acid, or in the dry stack gas | value |
|---|---|
| toluene in the vent before the oxidiser | 16.5 g/kg |
| organic carbon at the stack | 21 mg/Nm3 |
| toluene at the stack | 0.033 g/kg |
| CO at the stack | 40 mg/Nm3, 0.058 g/kg |
| CO2 at the stack | 84 g/kg |

Assumptions: 99.8 % conversion of the organics and 99 % of the CO; no supplier's figure. The outlet
is 883 K and the oxygen falls to 1.4 mol%: both are tight for a catalyst and need a supplier (I-03).
The catalyst charge (0.6 t, 4 years) is an order of magnitude on the basis of
terephthalic-acid-1's oxidiser.
Rejected: activated-carbon recovery, which would return about 2 % of the toluene and save its CO2;
worth a comparison at the next stage (I-06).

## D-007 Catalyst and tar (2026-12-24)
Decision: the cobalt is used once and leaves with the tar, 0.062 kg/kg with 31 wt% acid, which is
incinerated. 80 ppm of cobalt are 10.0 kg/h of cobalt(II) acetate tetrahydrate, 80 t/a, 1.07 g/kg.
Stream S18 is the tar's organics only (581.53 kg/h); the spent salt is a waste exchange of its own in
the LCI (`disposal:consumable.cobalt-acetate`), so 591.53 kg/h go to the incinerator.
Assumptions: the salt is counted as the tetrahydrate fed; where its acetate and water really leave is
not followed. Its incineration is linked at level c15 (19 wt% carbon).
Reason: SRC-8 says such residues are ordinarily incinerated. 1.9 % of the acid stays in the tar, as
in SRC-2, to keep it liquid.
Rejected: recovering cobalt from the tar, for which no open balance was read. This makes the cobalt
use an upper bound. No credit is taken for the tar's heat of combustion.

## D-008 Separation, energy and how it is calculated (2026-12-24)
Decision: vacuum flash D-201 at 400 K and 40 kPa(a) on the oxidiser's LP steam (413 K); light-ends
column C-201 at 20 kPa(a); acid column C-202 at 10 kPa(a); reboilers on HP steam; flaker X-201.
Reason: the flash takes 88 % of the toluene out on reaction heat, so bought steam only serves the
two columns. Vacuum keeps the bottoms at 478 K; SRC-3's pressures go down to 50 mm Hg (6.7 kPa).
Assumptions: all pressures, recoveries and approaches. Both columns need about 10 theoretical stages
at a reflux ratio of 0.30, a floor to wet the packing (1.2 times the minimum would be lower), by
Fenske, Underwood and Gilliland on ideal liquids. 150 kW for the vacuum system, flaker and small
pumps is an allowance without a source.

Method: DWSIM was not available, so no simulation is claimed. `cheme process propagate --fill`
solves every flow and composition (tear S2, design specifications for capacity and vent oxygen) and
the oxidiser's cooling-water duty Q1. `scripts/balance.py` gives the other duties and temperatures
under the balance-output contract (library ADR 0027), so CI compares them with the flowsheet. The
script also stops when a recovery typed into the flowsheet is more than 3 % off its phase
equilibrium. `process/simulation.yaml` only declares R-102 adiabatic.

Closure of the flowsheet, without the catalyst: 28 737.5 kg/h in and out; carbon, hydrogen and
oxygen close within 0.01 %. Closure of the plant with the catalyst, as in the LCI: 28 747.5 kg/h in
and out, the 10.0 kg/h of cobalt acetate entering as a consumable and leaving as waste (D-007). The
element balance leaves the salt out on both sides.

| kWh per kg of acid | value | where |
|---|---|---|
| HP steam | 0.266 | reboilers of C-201 (0.085) and C-202 (0.180) |
| electricity | 0.160 | air compressor (0.143), pumps and drives (0.017) |
| ice water | 0.043 | E-102 |
| cooling water | 2.05 | E-101 (1.19), the rest at the oxidiser, columns, flash, flaker, intercooler |

Not recovered: the overhead's 10.6 MW between 433 and 313 K could raise LP steam or preheat the
feed, and the stack gas leaves at 654 K (I-04).

## D-009 LCI and the open estimate (2026-12-24)
Decision: preliminary gate-to-gate inventory per kg of flakes, `cheme assess lca`. In the Atlas
build toluene links to btx-1; steam, ice water, tar (level c75, 76 wt% fossil carbon), cobalt
acetate and the vent catalyst link to shared entries (`lca/mappings.yaml`); electricity, cooling
water and wastewater link by their slugs. benzoyl-chloride-1's `feed:BA` now links to the market of
benzoic acid (`markets/benzoic-acid.yaml`), whose only supplier is this entry (share ASSUMED); its
files are not changed. The benzaldehyde trace at the stack uses biosphere3's own flow (ADR 0055).
Gaps: the spent vent catalyst's refining, vacuum-system vent, flaker dust, NOx, fugitive losses and
infrastructure.

Comparison with the library's open estimate `benzoic-acid-toluene-oxidation`
(`lci/open/chemicals-feeds-c1.yaml`), which this entry replaces for its consumer:

| per kg | this entry | open estimate | why they differ |
|---|---|---|---|
| toluene, kg | 0.832 | 0.754 | the estimate is stoichiometric; here 9.7 % of the toluene does not become product acid (list in D-004) |
| steam, kWh | 0.266 | 0.8 | the estimate is an order of magnitude with a crystalliser; here the toluene flash runs on reaction heat and there is no crystallisation. No heat losses, start-up or tracing are counted, so 0.266 is a low figure |
| electricity, kWh | 0.160 | 0.25 | 1.34 MW for 2.23 kg/kg of air is 0.064 kWh per kg of air, against the 0.1 assumed there; no crystalliser |

The estimate also leaves out the catalyst, the tar and the stack CO2, which are counted here.

## D-010 Hazards (2026-12-24)
Named, not assessed: no HAZOP exists.
- Air and hot toluene in one vessel. The vent's oxygen limit is the main safeguard; it needs an
  analyser and a trip, and loss of cooling or of reaction raises the oxygen (I-05).
- Vacuum columns above 450 K with organics: air leaking in.
- Benzoic acid freezes at 395.6 K and sublimes: plugged vents and condensers.
- Combustible dust at the flaker.
- Cobalt salts in the tar and the wastewater: toxic; the tar is hazardous waste.

## Open items for the reviewer
- I-01 Kinetics (SRC-4 has rate data) to size R-101 and to replace the assumed conversions.
- I-02 Measured vapour-liquid equilibria of toluene and benzoic acid, with the dimers, for D-201 and
  the columns; then a simulator run.
- I-03 A supplier's figures for R-102 at 883 K and 1.4 mol% oxygen, or dilution air.
- I-04 Heat recovery from the overhead and stack gas, and the vent pressure (410 kPa(a) let down
  without an expander).
- I-05 Vent oxygen trip and the flaker's dust and sublimate; no open emission figure was read.
- I-06 Vent toluene recovery on carbon against burning it.
- I-07 No open plant figure for toluene, steam or power per kg was found: the benchmark KPIs record
  `no_open_reference`.
