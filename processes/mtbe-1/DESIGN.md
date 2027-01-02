# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Methyl tert-butyl ether by catalytic distillation, issue ChemE-as-Code/process-library#509, a
continuous Tier 2 entry of the library. Concept stage: design basis, balanced BFD/PFD solved by
core, duties, equipment list and a preliminary gate-to-gate LCI. Out of scope here: P&IDs,
layout, HAZOP, TEA, datasheets.

Starting point (2026-11-19): library `main` at c04ed69 with the core pin b97a833 (v1.13.0).
Core solves a loop with design specifications and component separators (core ADR 0070) together
with tear streams (ADR 0060); this entry uses both, so the whole material balance is calculated
by `cheme process propagate`. Templates: `vinyl-acetate-1` (continuous structure, source
register, balance-output script), `oxalyl-chloride-1` (depth and register), `isobutene-1` (the
reverse reaction, MTBE cracking, and its components). Requires cheme-as-code 1.13 (plant.yaml).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | Murat, M.N.; Mohamed, A.R.; Bhatia, S. (2003) Modeling of a reactive distillation column: methyl tertiary butyl ether (MTBE) simulation studies. IIUM Engineering Journal 4(2), 13-30, https://journals.iium.edu.my/ejournal/index.php/iiumej/article/download/371/319/1573 | section 2 (equilibrium-stage model, liquid-phase reaction, UNIQUAC liquid, ideal vapour; the activity-based rate law of Rehfinger and Hoffmann with 4.9 equiv H+ per kg of resin, a forward rate constant 3.67e12 exp(-11110/T) mol/(s equiv) and an equilibrium constant 284 exp(f(T)), equations 7 to 11); section 3.1 and Table 1 (basis 197 mol/s of MTBE, 500 000 t/a; 17 stages numbered from the top with the total condenser 0 and the partial reboiler 16; reactive stages 3 to 10 with 800 kg of catalyst each, 6400 kg; 11 bar; reflux ratio 7; methanol 206 mol/s liquid at 320 K and butenes 549 mol/s vapour at 350 K with 0.356 isobutene and 0.644 1-butene, both on stage 10; bottoms 197 mol/s); section 3.2 (1-butene stands for every inert C4; by-products neglected); Table 2 (their model against Nijhuis et al. 1993: top 348.8 K, bottom 423.8 K; distillate 363.7 mol/s with 0.032 methanol, 0.003 isobutene, 0.965 1-butene; bottoms 0.986 MTBE, 0.014 1-butene; condenser 49.7 MW, reboiler 39.3 MW (35.1 MW in Nijhuis et al.); isobutene conversion 99.5 % (98.5 %); reflux 2.55 kmol/s); Figure 6 text (methanol activity coefficients up to 11.6); Tables 3 and 4 (Bao et al.'s 2002 industrial column: distillate 5494 kg/h with 4.61 wt% methanol, bottoms 5428 kg/h at 98.64 wt% MTBE, isobutene conversion 99.62 %; top 336 K, bottom 417 K; distillate 28.14 mol/s and reflux 14.13 mol/s (reflux ratio about 0.5); a pre-reactor upstream of the column) | read (open access PDF, text extracted); facts only | D-001, D-002, D-004, D-005, D-008, D-012, benchmarks |
| SRC-2 | Svandova, Z.; Labovsky, J.; Markos, J.; Jelemensky, L. (2007) Impact of mathematical model selection on prediction of steady state and dynamic behaviour of a reactive distillation column. ESCAPE17, https://skoge.folk.ntnu.no/prost/proceedings/escape17/papers/T5-410.pdf | section 2.2 (MTBE from isobutene and methanol on strong ion-exchange resin, Rehfinger and Hoffmann kinetics, 1-butene as the inert, side reactions ignored, UNIQUAC); section 2.3 (Jacobs and Krishna's column: total condenser, 15 trays as 2 rectifying, 8 reactive with 1000 kg of catalyst each and 5 stripping, partial reboiler; 1110 kPa; methanol 775.8 kmol/h and butenes 1976.4 kmol/h on stage 10; reflux ratio 7; bottoms 675 kmol/h; 60 % stage efficiency); section 2.4 (three steady states at the operating feeds in both the equilibrium and the rate-based model; isolated branches of solutions; transitions between steady states after feed disturbances) | read (open PDF, text extracted); facts only | D-001, D-004, D-009 |
| SRC-3 | US 4 918 243 A, L.A. Smith, E.M. Jones, D. Hearn (Chemical Research and Licensing Co.), priority 1988-10-28: Heat integration process, https://patents.google.com/patent/US4918243A/en | detailed description and claims: the worked example with a fixed-bed reactor (a mixed C4 feed with 11 wt% isobutene, methanol at a 38 % stoichiometric excess, 93 % of the isobutene converted, about 0.85 % isobutene left in the unreacted C4); C4 raffinate from the MTBE unit with about 3 wt% methanol washed with water at 0.21 kg/kg (preferably 0.1-0.4) in a mixer and decanter, the water leaving with about 15 wt% methanol; methanol/water column, 99.9+ wt% methanol overhead, the water back to the wash with make-up; the conventional column at about 5 psig with an overhead of about 74 C (the invention raises it to 40-60 psig for heat recovery); feed of 5-60 wt% isobutene, methanol 10 % below to 100 % above stoichiometric, acidic cation-exchange resin | read (Google Patents, via a fetch summary of the full text; title and worked example re-read in the page text 2026-11-20); patent, facts only | D-001, D-006, D-007 |
| SRC-4 | US 5 336 841 A, J.R. Adams (Chemical Research and Licensing Co.), priority 1993-04-05: Oxygenate removal in MTBE process, https://patents.google.com/patent/US5336841A/en | background (water washing of the C4 raffinate leaves methanol, DME and MTBE traces); description of the figure (the washed C4, stream 27, with about 10 wppm methanol and 400 wppm water); claims 1 to 4 (the oxygenate-removal distillation column reactor downstream of the wash, at 200-300 psig, its liquid overhead cooled to 20-50 C: not the wash feed, for which the patent gives no temperature); MTBE units commercially at 85 %+ conversion | read (Google Patents, via a fetch summary of the full text; claims 1 to 4 re-read in the page text 2026-11-20); patent, facts only | D-001, D-006 |
| SRC-5 | processes/methanol-1, butadiene-1, isobutene-1 (this library) | methanol-1's Grade AA product; butadiene-1's raffinate-1 co-product (mass allocation); isobutene-1 cracks MTBE back to isobutene | library, internal | D-003, D-010 |
| SRC-6 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (core's environment, C. Bell, MIT) | ideal-gas data of process/materials.yaml (`cheme chemistry thermo`); liquid heat capacities (HeatCapacityLiquid: HEOS_FIT for methanol, water, isobutene and 1-butene; ZABRANSKY_SPLINE for MTBE) integrated over each stream's own temperature range in scripts/balance.py, for example 1-butene 138.8 and isobutene 143.0 kJ/(kmol K) as means over 298-350 K, methanol 87.2 (298-350 K), MTBE 215.4 (313-424 K); heats of vaporization (EnthalpyVaporization, HEOS_FIT): isobutene 16.23, 1-butene 16.37 kJ/mol at 350 K, methanol 34.79 and water 41.93 kJ/mol at 345.3 K, and at 298.15 K for the C-101 cross-check (MTBE there DIPPR_PERRY_8E); vapour pressures (VaporPressure): 1-butene boils at 349.3 K at 1100 kPa(a) and methanol at 345.3 K at 136 kPa(a) (HEOS_FIT), MTBE at 426.5 K at 1100 kPa(a) (DIPPR_PERRY_8E), water at 386.5 K at 160 kPa(a) (IAPWS_PSAT); liquid densities at 313 K (VolumeLiquid: HEOS_FIT for 1-butene, methanol and water; DIPPR_PERRY_8E for MTBE, 720.4 kg/m3); the bubble point of C-202's condensate, 336.6 K at 136 kPa(a), with thermo's modified UNIFAC (Dortmund) group parameters and the vapour pressures above, ideal vapour (an estimate) | open-source packages queried 2026-11-19 and 2026-11-20; single values, facts only, with their source; not open data (library ADR 0037); the underlying works (ATcT, CRC, NIST WebBook, Yaws, the TRC tables, Zabransky et al., the HEOS correlations, the IAPWS vapour-pressure equation, Perry's Chemical Engineers' Handbook 8th ed. drawing on DIPPR 801 for MTBE's DIPPR_PERRY_8E coefficients, the Dortmund UNIFAC parameter tables) were not read here | materials, scripts/balance.py, D-005, D-007, D-008, D-012 |
| SRC-7 | Rehfinger and Hoffmann (1990) Chem. Eng. Sci. 45(6); Nijhuis, Kerkhof and Mak (1993) Ind. Eng. Chem. Res. 32; Bao et al. (2002) Chem. Eng. J. 90(3); Ullmann's, Methyl tert-butyl ether | - | not read (licensed); the primary works behind SRC-1 and SRC-2 | route lead only |

## D-001 Route and boundary (2026-11-19)

Decided: etherification of the isobutene of a C4 raffinate with methanol over a strongly acidic
ion-exchange resin in one catalytic (reactive) distillation column, as SRC-1 and SRC-2 model it:
C4H8 + CH3OH <=> C5H12O. The reaction removes the isobutene from the C4 while the column takes
the MTBE away to the bottom, so the equilibrium-limited conversion goes to 99.5 % (SRC-1). The
C4 distillate carries the excess methanol (its azeotrope with the C4); a water wash takes it out
and a methanol column recovers it for recycle (SRC-3, SRC-4), which the column sources do not
model. The boundary is the plant gate: the raffinate from a C4 supplier (butadiene-1's
raffinate-1, steam cracker or FCC C4) and its inert C4 back as raffinate-2; methanol from
methanol-1; utilities from the site.

Rejected:
- **Fixed-bed reactors followed by conventional distillation** (the older layout; SRC-3's
  background: fixed-bed resin reactors and a debutaniser). SRC-3's worked example converts 93 %
  of the isobutene in a fixed-bed reactor (11 wt% isobutene in the C4, 38 % methanol excess),
  and SRC-4 puts commercial MTBE units at 85 %+; a second stage would be needed to approach the
  column's conversion. Catalytic distillation reaches 99.5 % in one column with open numbers
  (SRC-1), and SRC-1 gives the whole column; neither patent gives the duties of a fixed-bed
  plant.
- **A pre-reactor ahead of the catalytic distillation column** (the industrial arrangement
  SRC-1 names for Bao et al.'s plant): it would take most of the conversion and leave the column
  the polishing, but no open source read here gives the pre-reactor's conversion or the column
  that follows it at that duty; the open column of SRC-1 takes the whole conversion and is
  designed here.
- **ETBE with ethanol, or TAME from C5 isoamylenes**: other products, not the issue's.
- **Isobutene from isobutane dehydrogenation as the feed**: changes the feed, not the
  etherification; the raffinate route is the one the sources model.

## D-002 Capacity, product and operating hours (2026-11-19)

The capacity is SRC-1's basis: 197 mol/s of bottoms, which SRC-1 equates with 500 000 t/a of
MTBE. With the source's conversion and bottoms composition the product is 62.27 t/h, 498 kt/a in
8000 h (ASSUMED hours), 99.10 wt% MTBE (98.6 mol%) with 0.90 wt% C4, SRC-1's bottoms; for
comparison, SRC-1 reports Bao et al.'s industrial column at 98.64 wt% MTBE. No product
specification was read here, so whether this composition meets a given commercial grade is
open. Cooled to 313 K for storage (ASSUMED).

## D-003 Feeds (2026-11-19)

The raffinate is SRC-1's two-component surrogate: 549 mol/s with 35.6 mol% isobutene and the
rest 1-butene, which stands for every inert C4 (SRC-1 section 3.2). A real raffinate-1 holds
butanes and 2-butenes too, and traces of butadiene, water and nitriles that poison the resin;
none is modelled. It arrives liquid at 298 K and 1300 kPa(a) (ASSUMED) and is vaporised in
E-104 to the source's 350 K vapour at 1100 kPa(a) (1-butene's dew point there is 349.3 K,
SRC-6). The raffinate is booked as two feed terminals, its isobutene (IBC, S1) and its inert C4
(C4I, S2), joined in M100: one stream physically, two exchanges for the LCI (D-010).
The methanol is methanol-1's Grade AA product taken as pure; the column receives SRC-1's
206 mol/s, fresh and recycled together, set by the design specification `methanol`.

## D-004 Reaction model: conversion, not kinetics (2026-11-19)

R101, the reactive zone of C-101, converts 99.5 % of the isobutene it receives (SRC-1 Table 2,
their model; 98.5 % in Nijhuis et al.'s), with no side reaction (both sources neglect them).
The methanol excess over the isobutene is 5.4 % (206 against 195.4 mol/s), about 11.5 mol/s of
methanol leaving with the distillate. SRC-1 states the activity-based rate law on the resin's
acid capacity (4.9 equiv/kg) with its forward rate constant and equilibrium constant; core has
no reactive-distillation model to integrate it stage by stage (L-1), so it is recorded and not
used. The heat of reaction from the ideal-gas data is -65.4 kJ/mol (materials.yaml); in the
liquid it is smaller, and it stays inside the column (D-008).

## D-005 The column's separation (2026-11-19)

C101 splits the reactive zone's outlet as SRC-1's Table 2 gives the products: all MTBE to the
bottoms with 0.781 % of the 1-butene (9.94 kmol/h, so 1.4 mol% C4 in the bottoms), the methanol
and the unconverted isobutene overhead. The result reproduces the source's distillate (363.6
mol/s, 3.2 mol% methanol, 0.3 mol% isobutene) and bottoms (197.2 mol/s). The trace water of the
recycle methanol (1.3 kg/h) goes with the MTBE (ASSUMED; 21 ppm(wt)). Temperatures: top 348.8 K
and bottom 423.8 K (SRC-1), consistent with the boiling points of 1-butene and MTBE at 1100
kPa(a) (349.3 and 426.5 K, SRC-6). The 1-butene sent to the bottoms (557.8 kg/h, 0.0090 kg per
kg of product) is inert C4 of the raffinate that leaves in the MTBE, not in the raffinate-2
(D-010). The internal stream S8 between the two steps has no duty of its own and an ASSUMED
temperature (370 K); it is set, not calculated as R101's adiabatic outlet (D-008).

## D-006 Water wash (2026-11-19)

The cooled distillate (313 K, ASSUMED: a cooling-water cooler's outlet; no source read here
gives the wash feed's temperature, and SRC-4's 20-50 C is the overhead of a different, downstream
column) is washed countercurrently with 0.15 kg of water per kg (ASSUMED inside SRC-3's
0.1-0.4; design specification `wash`). The washed raffinate-2 keeps 0.05 % of the methanol (about 9 ppm(wt)) and 400 ppm(wt) water, the washed C4
of SRC-4; 0.02 % of the C4 dissolve in the extract (ASSUMED). The extract holds 10.9 wt%
methanol (SRC-3's example: about 15 wt% from a 3 wt% raffinate at 0.21 kg/kg). The stages are
not sized: core has no liquid-liquid equilibrium system for methanol, water and C4 (L-3); a
mixer-settler is SRC-3's layout, a countercurrent column is chosen here for the lower methanol
left (ASSUMED).

## D-007 Methanol column and wash loop (2026-11-19)

C-202 runs at about atmospheric pressure, the usual column SRC-3 names (top 136 kPa(a) and
345.3 K, bottom 160 kPa(a) and 386.5 K, SRC-6; ASSUMED), so LP steam heats it. It takes 99.9 %
of the methanol overhead at 99.9 wt% on a C4-free basis (SRC-3: 99.9+ wt%), with the dissolved
C4 (1.05 wt% of the overhead, 0.60 mol% 1-butene), back to the methanol feed. With that C4 the
condensate's bubble pressure at 345.3 K is above the top's 136 kPa (141 kPa by Raoult's law
alone, higher with the C4's activity coefficients of about 8 in methanol), so the total
condenser subcools it: the reflux drum runs at the condensate's bubble point at 136 kPa(a),
336.6 K (modified UNIFAC, SRC-6; an estimate), where the C4 stays dissolved, and S16 and the
reflux leave at that temperature. Q8 includes the subcooling. A vent from the drum for
non-condensables to fuel gas is a next-stage detail. The bottoms water (about
120 ppm(wt) methanol) is cooled and 2 % of it purged (ASSUMED) to keep non-volatile impurities
out of the loop; make-up demineralised water closes it. Reflux ratio 2.5 (D-014). The heat
recovery of SRC-3 (the column pressurised so that its overhead reboils another column) is not
taken: an open improvement.

## D-008 Heat and power: every energy flow (2026-11-19)

C-101's reboiler (Q3, 39.3 MW) and condenser (Q4, 49.7 MW) are SRC-1's values for the whole
column with its reaction (its own model; Nijhuis et al.'s reboiler 35.1 MW). The reaction's heat
stays inside the column (R101 declared adiabatic in process/simulation.yaml): it boils liquid
and leaves through the condenser, which is why Q4 exceeds Q3 by 10.4 MW. The outlet temperature
of R101 (S8, 370 K) is ASSUMED, not calculated, so `cheme process reactors` reports a duty of
-11.1 MW for R101 from it (the gas-basis reaction heat, 700.08 kmol/h x 65.1 MJ/kmol = 12.7 MW,
less the sensible heat to 370 K). That figure is for information and is not booked: the
reaction heat is already inside SRC-1's Q3 and Q4. The reboiler needs
MP steam: the bottoms boil at 423.8 K, above LP steam's 421 K. Every other duty comes from
`scripts/balance.py` (balance-output contract, library ADR 0027):

| stream | duty, kW | basis |
|---|---|---|
| Q1 | 12954.5 | E-104: the raffinate heated as liquid to 350 K and vaporised |
| Q2 | 337.9 | E-103: methanol from the mixer's 300.4 K to 320 K |
| Q3 | 39300.0 | C-101's reboiler, SRC-1 Table 2 |
| Q4 | 49700.0 | C-101's condenser, SRC-1 Table 2 |
| Q5 | 4686.8 | E-101: MTBE from 423.8 to 313.15 K |
| Q6 | 1809.3 | E-102: distillate from 348.8 to 313.15 K |
| Q7 | 2392.8 | C-202's reboiler, from its balance with the condenser |
| Q8 | 1443.3 | C-202's condenser, reflux 2.5 (D-014), the condensate subcooled to its bubble point (D-007) |
| Q9 | 925.7 | E-201: wash water from 386.45 to 313.15 K |
| P1 | 232.3 | pumps of C-101 (raffinate and methanol feeds, reflux, bottoms), efficiency 0.65 (ASSUMED) |
| P2 | 5.6 | pumps of the methanol recovery |

The enthalpy basis: liquids from 298.15 K with thermo's liquid heat capacity integrated over
each stream's own temperature range, vaporisation at the temperature named, no heats of mixing
(SRC-6; L-2). A constant heat capacity averaged up to the column bottom's 424 K would pass the
critical temperatures of 1-butene and isobutene (419 and 418 K), where the pure liquid's heat
capacity diverges, and overstate the duties of streams that stay at 298-350 K. The vaporiser
E-104 is the largest steam user after C-101: the source feeds the C4 as vapour, which lowers
the column's reboiler. Per kg of product: 0.631 kWh MP steam, 0.252 kWh LP steam, 0.941 kWh to
cooling water, 0.0038 kWh of electricity. No heat integration: the bottoms (Q5, 4.7 MW at
424-313 K) could preheat the raffinate, and C-202 could run on the condensing duty of a
pressurised column (SRC-3); both open.

C-101 is not closed on one enthalpy basis. With the source's Q3 and Q4 and this script's
basis (liquids at 298.15 K; the liquid heat of reaction -37.98 kJ/mol, the gas value corrected
by thermo's heats of vaporization), the column's inputs (the vapour feed S4 12.95 MW, the
methanol S7 0.38 MW, Q3 39.3 MW, the reaction heat 7.39 MW) exceed its outputs (the distillate
2.52 MW, the bottoms 5.25 MW, Q4 49.7 MW) by about 2.5 MW, 4 % of the input. The cause is the
mix of the source's own enthalpy model (UNIQUAC, SRC-1) with the script's; the gap is smaller
than the spread of the two reboiler duties SRC-1 reports (39.3 against 35.1 MW). The script
prints this cross-check; no flowsheet or LCI number depends on it.

## D-009 Hazards and operability (2026-11-19)

- **Multiple steady states.** SRC-2 finds three steady states, in both the equilibrium and the
  rate-based model, and isolated branches when the butenes feed varies, for a closely similar
  column: Jacobs and Krishna's, with the same butenes feed (549 mol/s) and reflux ratio (7) at
  1110 kPa, but 15 trays at 60 % efficiency, 8000 kg of catalyst (here 6400 kg) and 215.5 mol/s
  of methanol (here 206 mol/s). A feed disturbance can move that column to another state with a
  far lower isobutene conversion. Whether this column at its own feeds has the same
  multiplicity is unchecked (L-1); the warning is taken over as a precaution. For the next
  stage: a start-up procedure that reaches the high-conversion branch,
  control of the methanol-to-isobutene ratio (the design specification here), and the
  continuation check of a stage-by-stage model (L-1).
- **Flammability.** Isobutene, 1-butene, methanol and MTBE are highly flammable; the column
  takes about 135 t/h of C4 and methanol at 11 bar and runs up to 424 K. Pressure relief on fire
  and on loss of condenser cooling (49.7 MW) are the governing cases for the next stage; core's
  relief scenarios are not run at the concept stage.
- **Thermal.** The etherification is exothermic but the column is self-limiting: the heat boils
  liquid at the column's pressure, so the temperature is fixed by the boiling points. Core's
  thermal screening (`reactor-hazards`) needs kinetics and a reactor model; a conversion step
  gives neither (L-4). A hot spot in the resin above its upper service temperature would degrade
  it (not sourced here).
- **MTBE in water.** MTBE is highly soluble in water and persistent in groundwater; the purge and
  any leak are handled as an environmental hazard (tank bunds, the purge to biological
  treatment).

## D-010 Preliminary gate-to-gate LCI (2026-11-19)

`lca/lca.yaml` takes every exchange of the design case per kg of product (`cheme assess lca
--write`). The raffinate is subdivided: the etherification takes only its isobutene, and of its
inert C4 (1.147 kg/kg) 1.138 kg/kg pass the plant and return to the supplier as raffinate-2,
while 0.0090 kg/kg leave dissolved in the MTBE product (D-005). So the raffinate's isobutene
(feed:IBC) carries the burden, and the inert C4 feed (feed:C4I) and the raffinate-2
(product:RAF2) are outside the system (`free`); MTBE is the one product, with no allocation. In
the Atlas LCI, lca/mappings.yaml links feed:IBC to butadiene-1's raffinate-1 by mass: that
dataset allocates by mass, so a kg of its raffinate's isobutene carries the burden of a kg of
raffinate-1. The unconverted isobutene (0.32 % of the product mass) and the methanol in the
raffinate-2 are charged to MTBE (conservative). The inert C4 that ends in the product enters
with the free feed:C4I, so its raffinate-1 burden is not charged: it is declared as the cut-off
`c4-in-product` (557.8 kg/h, 0.42 % of the input mass). Net of the charged isobutene in the
raffinate-2 (0.0032 kg/kg), about 0.006 kg/kg of raffinate burden goes uncharged, about 0.9 % of
feed:IBC. Splitting feed:C4I to link this part to the raffinate-1 is open. Methanol is linked
to methanol-1, both steams
counted as heat (kWh), the make-up water to deionised water; the shared lci/mappings.yaml links
electricity, cooling water and the purge's treatment. The core study links no background, so
lca/gaps.csv lists every input as missing with the activity it should connect to.

Inputs not in the inventory: the ion-exchange resin (6400 kg in the column, SRC-1) is cut off
with an ASSUMED 2-year life (3.2 t/a, 3.0 ppm of the input mass of 133 567 kg/h; 6.4 ppm of the
product mass): no open source read here gives
its life. Fugitive and storage losses are declared exclusions (no P&ID yet).

## D-011 DWSIM cross-check of the exchanger duties (2026-12-16)

Decided: `process/simulation.yaml` runs the flowsheet's feed mixers and heaters (M100, E104,
M101, E103) and the two product coolers (E101, E102) in DWSIM 9.0.5 (`cheme process simulate`),
Peng-Robinson (PR), converged, no recycle in the simulated part. The package follows the
thermodynamic-model selection (Carlson tree: polar mixture at 13 bar(a), pair parameters not
known, a water/C4 liquid-liquid split in the wash): it recommends PSRK or an equation of state
with Huron-Vidal mixing rules (PR-MHV2, RKS-MHV2), and core's methods table names
Peng-Robinson as the executable substitute of PR-MHV2. The facts and the substitution are
recorded in `method_selection`. Activity-coefficient packages (NRTL, UNIQUAC) were considered
for the methanol/C4 and methanol/MTBE azeotropes and not used: the tree does not recommend them
above 10 bar, and the pair parameters of methanol with isobutene, 1-butene and MTBE are not at
hand (DWSIM's database coverage was not checked, so a missing pair would silently count as
ideal, which hides exactly the azeotropes).

Left out of the DWSIM model, with their values from `cheme process propagate` and the source:
- **R101** (the reactive zone): no reactive-distillation model (L-1). Its adiabatic energy mode
  stays declared for `cheme process reactors` (D-008).
- **C101 and C202**, the columns: not a stage-by-stage column, because the package represents
  none of the methanol azeotropes (with kij of 0 the methanol/C4 volatility is wrong in the
  direction that matters for the distillate's methanol). (The pumps' power streams P1 and P2 also
  sit on the columns, which DWSIM's column units refuse; moving them onto pump steps would fix
  that, but would not fix the azeotropes, so the exclusion rests on the property argument.) A specified-split unit was tried and rejected: it returns the inlet's
  temperature and pressure, which contradicts the column's given 348.8 and 423.8 K.
- **C201**, the water wash: a liquid-liquid extraction with two inlets; DWSIM's flash here is
  VLE only (L-3).
- **E201, X201, M201**, the wash-water loop: water only, with the pumps implicit between the
  steps, so the pressures of the flowsheet (160 kPa(a) after the column, 1100 after the wash
  pump) are not a chain DWSIM can follow; nothing is learned from simulating it.

The pressure of the flowsheet is not conserved along the chain because the pumps and
let-down valves are implicit (the pumps' power is the lumped P1 and P2): the heaters and
coolers therefore carry the flowsheet's pressure step as a `pressure_drop` spec (E104 and E103
1300 to 1100, E101 1110 to 800, E102 1100 to 1050 kPa(a)). Where DWSIM's value contradicts a
given, assumed or propagate-calculated value it reports a `sim-deviation` and never overwrites
it; `--fill` wrote no stream value (the flowsheet already holds every one) and recorded the run
in `process/simulation-run.json`. The duties of `scripts/balance.py` (D-008) stay the
flowsheet's values: the Peng-Robinson figures are a cross-check, labelled as such.

| duty | scripts/balance.py (D-008), kW | DWSIM PR, kW | difference |
|---|---|---|---|
| Q1 E-104, raffinate vaporised to 350 K | 12954.5 | 13216.9 | +2.0 % |
| Q2 E-103, methanol 299-300 K to 320 K | 337.9 | 461.1 | +36 % |
| Q5 E-101, MTBE 423.8 to 313.15 K | 4686.8 | 4492.0 | -4.2 % |
| Q6 E-102, distillate 348.8 to 313.15 K | 1809.3 | 1851.5 | +2.3 % |

Classification of the four differences (ADR 0113). Critical units: the equipment list cites the
duties Q1, Q2, Q5 and Q6 for E-104, E-103, E-101 and E-102 (nothing is sized yet), so, as
nitrobenzene-1 does, they are read conservatively as critical. Both values are in the table above.
- **Q1, +2.0 %: property data.** Liquid heat capacity and heat of vaporization of the C4 near
  their critical region (350 K, 1100 kPa(a)): PR against thermo's correlations. Not isolated by
  a run.
- **Q2, +36 %: property data.** Isolated with a scratch run, not committed (E-103 alone in
  DWSIM, S6 at the script's 300.43 K and 1300 kPa(a)): it gives 461.1 kW again, so the mixer is
  not the cause; with no pressure drop 462.3 kW, so the 200 kPa step is not the cause; the
  stream is liquid in and out, so no phase is assumed by one side. DWSIM's value implies a mean
  liquid heat capacity of about 114 J/(mol K) for methanol between 300 and 320 K, while thermo's
  HeatCapacityLiquid (a fit of measured data) integrated over the same range gives 337.9 kW
  (83.8 J/(mol K)), the script's figure. PR's liquid heat capacity of polar methanol is the known
  weakness; the difference is therefore arguably already settled in the script's favour, whose
  value stays. Q2 is 0.12 MW of the 15.3 MW of LP steam booked in the LCI (0.8 %).
- **Q5, -4.2 %: property data.** MTBE's liquid heat capacity from 424 to 313 K (PR against
  thermo's Zabransky spline); not isolated.
- **Q6, +2.3 %: property data.** The distillate (mostly 1-butene with 1.8 wt% methanol) cooled
  from 348.8 K; PR against thermo; not isolated.
No difference is a model choice (both sides run the same specified states) or a convention. For
the open ones (Q1, Q5, Q6, not isolated) ADR 0113 applies: the plant is not called final while
they stand, and an exchanger sized from these duties is sized against the larger of the two
values (Q1 13216.9, Q2 461.1, Q5 4686.8, Q6 1851.5 kW) with both named in the design basis.
Contrast with nitrobenzene-1: its cross-check differs by +22 % in the other direction because
its script holds a constant 298 K heat capacity, while this script integrates a data-fitted
heat capacity over each stream's range, so the two plants reach opposite conclusions for a
good reason. The duties agree within the package's accuracy; nothing moved.

Known weak spots (ADR 0113): PR with default or zero kij does not represent the methanol/C4
and methanol/MTBE azeotropes (activity coefficients of methanol up to about 12 in the C4), is
poor for liquid methanol's and water's heat capacity and density, and the VLE-only flash gives
no liquid-liquid split. Core has no benchmark for this mixture (its simulation benchmarks cover
N2/O2/Ar, ethanol-water and a few packages); the run is a concept-level cross-check on a
second implementation, not a validated model, and `validation.status` stays `unreviewed`.
Open for the reviewer: a rigorous C-101 and C-202 need the pumps' power moved off the columns
(own pump steps) and a package with qualified methanol/C4/MTBE pair parameters; then the
distillate's methanol (3.2 mol% in SRC-1) and the columns' duties (D-008) can be predicted
instead of taken from the source.

## D-012 C-101's reflux against its minimum; the steam an upper estimate (2026-12-17)

Issue #1904 asked whether SRC-1's reflux ratio 7, an academic simulation's setting, makes the
MP steam (39.3 MW, 0.631 kWh/kg, 2.27 GJ/t) too high, whether the vapour C4 feed adds the LP
vaporiser (0.75 GJ/t) on top, and whether the electricity is only the pumps.

Minimum reflux, calculated (Underwood; K-values from modified UNIFAC, Dortmund 2016 parameters,
and the pure vapour pressures of `thermo` 0.6.1, SRC-6; 1100 kPa(a); the column taken as a
non-reactive split of its reacted feed into SRC-1's distillate and bottoms, D-005). The bubble
points come out 348.2 K at the top and 425.1 K at the bottom (SRC-1: 348.8 and 423.8 K). The
relative volatilities to MTBE (1-butene, isobutene, methanol) are 7.1, 7.3 and 10.8 at the top
and 2.8, 3.2 and 3.2 at the bottom; their geometric means 4.45, 4.82 and 5.88. The feed's
thermal state from D-008's enthalpies: the feed side (vapour C4 12.95 MW, methanol 0.38 MW, the
reaction heat 7.39 MW) against the liquid products (7.77 MW) and one reflux unit's condensing
duty (49.7 MW / 8 = 6.21 MW), q = -0.28. Then Rmin = 1.3 (1.15 with the top's volatilities,
1.67 with the bottom's); with a liquid C4 feed (q = 1), Rmin = 0.44 (0.25 to 0.86). SRC-1's
reflux of 7 is about 5 times the minimum.

Reboiler at a lower reflux: at a fixed feed every unit of reflux less takes one unit of
condensing duty (6.21 MW) off both the reboiler and the condenser. At 1.3 x Rmin = 1.7 the
reboiler is about 6.4 MW (0.10 kWh/kg, 0.37 GJ/t; 5.1 to 9.3 MW over the volatility range) and
the condenser 16.8 MW. The one open plant figure points the same way: Bao et al.'s column (with
a pre-reactor upstream), as SRC-1's Table 4 gives it, has a distillate of 28.14 mol/s and a
reflux of 14.13 mol/s, a reflux ratio of about 0.5.

The vaporiser: at the source's fixed reflux, a liquid C4 feed would make the reboiler supply the
heat the vaporiser gives now, so E-104 moves duty from MP to LP steam rather than adding it. At a
reflux set from the separation it does add: a liquid feed lowers Rmin to 0.44, and C-101 at 1.3
times that needs about 10 to 12 MW of MP steam (0.56 to 0.71 GJ/t, the range being D-008's 2.5
MW enthalpy gap), against 6.4 MW plus the 12.95 MW vaporiser (1.12 GJ/t in all) with the vapour
feed, and against 52.3 MW (3.02 GJ/t) in the design case.

Decision: the design case keeps SRC-1's reflux 7 and its 39.3 and 49.7 MW. The minimum reflux
above is for the separation only: in a reactive column the reflux also carries isobutene and
methanol back through the catalyst, and the 99.5 % conversion is SRC-1's result at reflux 7;
core has no stage-by-stage reactive-distillation model to find the reflux the reaction needs
(L-1), and SRC-2 reports several steady states for this column at that reflux (D-009). So
lca/lca.yaml states feed:MPS and product:CW as upper estimates and gives the lower bounds in
their notes, and the LP steam's note explains the vaporiser. The LCI's numbers do not change.
Electricity: P1 and P2 hold every pump of the stream table, C-101's reflux included (at ratio 7,
so it too is an upper estimate of its part); nothing calculable is missing. 3.8 kWh/t is stated
as a lower bound of a plant's power; the cooling water's pumps and fans (about 9.4 kWh/t at the
Atlas proxy) sit in the product:CW service.
Reason: the issue asked to compute the minimum reflux and decide; changing the reflux without a
model of the reaction would trade a sourced conversion for an unsourced one.

## D-013 The Aspen Plus cross-check (2026-12-18)

An Aspen Plus V14 model of the simulated part (`process/aspen/mtbe-1.inp`, `.bkp`, mapping
`process/simulation.aspen-plus.yaml`) was drafted by `cheme process aspen-input`, built with the
batch engine and compared with DWSIM's run (`process/simulation-run.aspen-plus.md`, ADR 0110,
0113). It is the scope of D-011: the feed mixers M100 and M101, the heaters E104 and E103 and the
two product coolers E101 and E102; the reactive column, the two columns, the wash and the
wash-water loop stay outside. Peng-Robinson (PENG-ROB) on both sides.

Hand edits to the draft: the draft refused isobutene and 1-butene (both `C4H8`), so the aliases
were given with `--alias`: isobutene `C4H8-5` (Aspen's `ISOBUTYLENE`, 266.2 K), 1-butene `C4H8-1`
(`1-BUTENE`, 266.8 K); MTBE is the databank name `METHYL-TERT-BUTYL-ETHER` (327.7 K against 328.4 K
measured), because the bare `C5H12O` resolves to a compound that boils at 332.3 K. With these
Aspen ends with no error and no warning.

Result of the recorded cross-check: no listed difference. The six compared streams agree in
flow within 0.01 % and in mole fraction within 3e-7. The case authors every temperature and
pressure and the four duties (D-011), so the cross-check cannot compare them and does not read
them back; it tests the mixing arithmetic and the feed definition only.

The duties, read by hand from Aspen's report (not recorded by `crosscheck`, which leaves
authored values alone): Q1 13166 kW, Q2 455.7 kW, Q5 4613.6 kW, Q6 1848.8 kW, against DWSIM's
13216.9, 461.1, 4492.0 and 1851.5 kW (-0.4 %, -1.2 %, +2.7 %, -0.1 %) and the script's 12954.5,
337.9, 4686.8 and 1809.3 kW (D-011). Aspen therefore agrees with DWSIM within 3 % and repeats its
differences from the script: **property data** (Peng-Robinson's liquid heat capacities of
methanol and MTBE and the C4 heat of vaporisation near their critical region; both simulators
use the same equation of state, so this is not an independent check of D-011's classification).
Q2 in particular: Aspen's 455.7 kW against the script's 337.9 kW (+35 %) is the same PR methanol
heat capacity (about 113 J/(mol K), thermo's measured fit 83.8) that D-011 identified; D-011's
settlement stands (the script's value, the fit of measured data, is kept). None of the four
changes the sizing basis of D-011; the more demanding values stay as D-011 lists them.
No difference is open.

## D-014 Methanol recovery column C-202 (#3137, 2027-01-02)

S15 is liquid at 313.15 K and 1000 kPa(a), 0.06463 mole fraction methanol after
excluding C4. Assume isenthalpic letdown and negligible liquid pressure correction.
At the mean tower pressure of 148 kPa(a) its binary bubble point is 374.63 K.
The feed stays subcooled. Using saturated vapour and liquid at the feed composition,
q = (Hsat - hfeed)/(Hsat - hsat) = 1.117. The cold feed condenses some rising vapour.

D-011 qualifies only exchanger calculations. Run `cheme run scripts/c202_column.py`
for the independent binary MESH check. ASSUMED constant mean pressure, ideal vapour,
Dortmund modified UNIFAC (2016 interactions), pure vapour pressures and additive
enthalpies as in SRC-6 and D-008. Interpolate bubble solutions on 501 compositions.
The C4 in D-007 goes overhead in the balance. Omitting its traffic and partitioning
in the stages neglects possible flashing and vent losses. Retain the colder 336.58 K
reflux, which increases internal condensation. Use the actual S16 mixture and top
pressure for sizing duties in balance.py.

Set binary D/F from the two 99.9 % targets. Starting with total condensation, invert
equilibrium for each tray liquid. Solve the overall, methanol and energy balances
around all stages above the next vapour inlet for its composition and flow, including
S15 from the feed tray down. Switch to stripping when that gives the lower required
vapour methanol fraction. Bisect reflux for passage to the target bottoms within
300 stages, treating stalled stepping as a pinch. Repeating at constant top and bottom
pressures brackets the pressure sensitivity.

At the limiting pinch both operating lines meet the equilibrium curve. Subtracting
the two section balances gives (x-z)(H-h) = (y-x)(h-hfeed) for the equilibrium
pair x, y and its liquid and vapour enthalpies h, H. At 148 kPa this gives
x = 0.10243, above z because the feed is subcooled. Waiting until x falls below
z creates a false rectifying pinch. The reflux from the rectifying balance at
this crossing agrees with the stage minimum within 0.0001 at all three pressures.

Reflux 1.5 pinches. The constant-alpha (7) hand estimate of 2.5 overstates the
minimum because it gives no credit for feed subcooling. Choose reflux 2.5 for
operation (ASSUMED margin of 1.22 times the 148 kPa minimum). The free search
at this reflux counts the partial reboiler and excludes the total condenser.
For the fixed D/F closure, use 26 equilibrium stages with S15 on stage 13 from
the top at every pressure and solve for overhead composition on the binary basis.

| Pressure kPa(a) | Minimum reflux | Free stages / feed | Fixed recovery % | Fixed purity wt% |
|---|---|---|---|---|
| 136 | 2.054 | 25 / 13 | 99.929 | 99.916 |
| 148 | 2.043 | 26 / 13 | 99.918 | 99.910 |
| 160 | 2.033 | 26 / 14 | 99.907 | 99.904 |

Keep the specified methanol recovery in
the flowsheet. Reduce water recovery overhead from 0.000123 to 0.0001229 so the
unrounded binary purity clears 99.9 wt%. This changes S16. The recorded DWSIM
exchanger comparison in D-011 predates that adjustment and is now stale. DWSIM
was unavailable to repeat it. The extra circulation adds 412.4 kW each to Q7 and
Q8 and 0.1 kW to P2.

## Method and dependency table

| value | from | changes when |
|---|---|---|
| S5, S21 and every flow and composition but the feeds' | propagate: specs, R101, separators, tears | reactions.yaml, the splits, the targets |
| Q3, Q4, the column's temperatures | SRC-1 | the column basis |
| Q1, Q2, Q5 to Q9, P1, P2, the temperatures of S6 and S16 | scripts/balance.py | any stream (rerun the script after propagate) |
| LCA outputs | cheme assess lca --write | the flowsheet or lca.yaml |
| process/simulation-run.json, the DWSIM cross-check of Q1, Q2, Q5, Q6 | cheme process simulate --fill | the flowsheet, the exchangers' specs or the package (D-011) |

## Core features used (core 1.13.0)

- `specs:` with two design specifications, a feed's flow for a component flow and a feed's flow
  for a mass ratio (ADR 0070)
- `recovery:` component separators on three steps (ADR 0070)
- `tears:` on two streams, converged with the specifications (ADR 0060)
- `reactor: conversion` with a reversible reaction on its key; `mode: adiabatic` in
  process/simulation.yaml
- `ideal_gas` data for every component

## Core limits hit (each a candidate core issue)

- **L-1** No reactive-distillation model: C-101 is a conversion step followed by a component
  split, its duties the source's. An equilibrium-stage model with a kinetic or equilibrium
  reaction on the catalytic stages (SRC-1's model) would derive the conversion, the profile and
  the duties, and a continuation over a feed would show SRC-2's multiple steady states.
- **L-2** No property package covers methanol, C4, MTBE and water (UNIQUAC with methanol
  activity coefficients up to 11.6, the methanol/C4 and methanol/MTBE azeotropes, two liquid
  phases in the wash): the liquid and phase-change duties stay in the script; DWSIM's Peng-Robinson (D-011) cross-checks the exchangers only, not the columns.
- **L-3** No liquid-liquid equilibrium system for methanol, water and C4 in `cheme process
  extract`: the wash's split is ASSUMED and its stages are not sized.
- **L-4** No thermal or hot-spot screening for a catalytic packing inside a column:
  `reactor-hazards` needs a reactor model with kinetics.
- **L-5** C-202 uses the binary equilibrium check in D-014. Tray efficiencies, hydraulics
  and multicomponent vent behaviour remain open.

## Open inputs

- The resin's life and replacement (D-010), and its poisons in a real raffinate.
- A real raffinate composition (butanes, 2-butenes) and the column's response to it.
- Heat integration (D-008) and the pressurised methanol column of SRC-3 (D-007).
- C-101's reflux: a reactive-distillation model (or a pre-reactor, as in Bao et al.'s plant) to
  set the reflux from the conversion; at 1.3 times the separation's minimum the MP steam would
  fall from 2.27 to about 0.37 GJ/t, and a liquid C4 feed would save the vaporiser (D-012).
- The start-up path to the high-conversion steady state (D-009).
