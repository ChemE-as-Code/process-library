# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
The numbers live in `process/*.yaml`; the stream table is generated: `cheme process streams
--md` (provenance letter per value). Issues: ChemE-as-Code/process-library#171 (methylamine) and
#166 (dimethylamine), designed as one co-production plant.

Run record of this stage (2026-10-28): library branch `case/methylamines-1` from `11d50ef`;
cheme-as-code 0.8.0 (pyDEXPI 2.1.0), Python 3.15.0; thermo 0.6.1, chemicals 1.5.2 and scipy in
cheme's interpreter; DWSIM not used in this stage (a cross-check was added on 2026-12-16, D-015 to D-018). The core issues named in #171 (property/phase and
reaction-energy qualification, electrolytes) could not be read from this session
(`gh` cannot resolve them): their state is not checked here, and the gated steps below are
stated against what cheme 0.8.0 reports (`cheme maturity`, `cheme process methods`).

## 1. Route and boundary memo

- **Route**: vapour-phase amination of methanol with ammonia over an amorphous silica-alumina
  dehydration catalyst. The three methylamines form in sequence (NH3 -> MMA -> DMA -> TMA) and
  interconvert by transmethylation; on amorphous catalysts the outlet comes close to chemical
  equilibrium, which favours TMA, while the market wants mostly DMA (Corbin et al. 1997,
  abstract; US 4,485,261 A, background). The plant therefore recycles ammonia, TMA and the MMA
  not sold to the converter and sets its product slate by those recycles.
- **Alternatives not taken**: shape-selective zeolite catalysts (mordenite, chabazite) that
  suppress TMA and give a non-equilibrium distribution (US 7,435,855 B2; US 6,232,502) need a
  sourced selectivity model, not an equilibrium; dimethyl ether as a co-feed; the two-step
  process of US 4,485,261 A. All are later variants (separate branches), not this case.
- **Boundary**: from liquid methanol and liquid anhydrous ammonia at the battery limit to the
  three anhydrous amines to storage. Inside: feed drum and pumps, vaporiser, feed/effluent
  exchanger, adiabatic converter, effluent condenser, ammonia column, TMA extractive distillation
  with water, dehydration column, MMA/DMA column, methanol recovery column and the extraction
  water loop. Outside: methanol and ammonia production (methanol-1, ammonia-1 in this library:
  boundary feeds, never double counted here), storage and loading, dilution to the 40 wt%
  aqueous grades, steam and cooling-water systems, wastewater treatment, flare.
- **What crosses the boundary** (flowsheet terminals): MEOH, NH3F (raw materials); DMAP, MMAP,
  TMAP (products); WW (wastewater); POWER, MPS, LPS (utilities in), CW (heat rejected).
- **Co-production of #171 and #166**: one plant, one inventory; the two issues' products are
  co-products allocated by mass (D-014). A separate "MMA plant" and "DMA plant" would double
  count the shared converter and train.

## 2. Source register

Read status: "summary read" = the page was fetched and summarised in our own words in this
session; "description read" = the description part was read through (not only a summary); in both
no text, table or figure is copied: facts and numbers are restated in our own words, with the
locator. (Corrected 2026-12-16 review: two short verbatim fragments in the entries of SR-10 and the
D-016 text, and two older quoted fragments in SR-6 and D-005, were replaced by paraphrase.)

| id | source | locator | read status | used for |
|---|---|---|---|---|
| SR-1 | Corbin, Schwarz, Sonnichsen (1997) Methylamines synthesis: a review. Catal. Today 37, 71-102, doi:10.1016/S0920-5861(97)00003-5 | abstract (bibliographic record) | abstract only; full text not read | route context: equilibrium favours TMA, demand is DMA (D-001) |
| SR-2 | US 4,485,261 A, Process for producing methylamines | background (equilibrium at 400 C, N/C 2.0: MMA 0.288, DMA 0.279, TMA 0.433, basis not stated); prior art (DMA 0.270, TMA 0.445 by weight, 400 C, 20 atm); section 3 (four- and three-column separation trains); comparative example 1 (silica-alumina, 400 C, 20 atm) | summary read | equilibrium check (D-005), separation sequence (D-008), N/C (D-004) |
| SR-3 | US 4,283,254 A, Methylamines purification by distillation and purge | background (silica-alumina, 350-450 C, 200-350 psig; NH3 first by pressure distillation; reaction water purged); detailed description (higher-amine purge 0.1-5 % of a column feed) | summary read | converter window (D-004), by-product purge (cutoff) |
| SR-4 | US 3,387,032 A, Process for the manufacture of methylamines | description (200-500 C broad, 350-450 C and 150-300 psig preferred); example 1 (silica gel with 10-15 wt% alumina); claims 3-5 (recycle of MMA, DMA, TMA with excess NH3) | summary read; example tables poorly legible (OCR) | catalyst (SIAL), window (D-004), recycle (D-007) |
| SR-5 | US 7,435,855 B2, Process for the continuous synthesis of methylamines (zeolite) | description: 250-450 C, 5-50 bar, N/C 0.6-4.0, methanol conversion 85-99 %; examples 97.5-99.6 % conversion; coke regeneration by burn-off 350-650 C | summary read (first 100 k characters) | plausibility of conversion (D-005), N/C range (D-004), catalyst regeneration (LCI exclusions) |
| SR-6 | US 7,309,403 B2, Method for avoiding corrosion | abstract, detailed description and claim 1: column 1 NH3 overhead as an azeotrope with TMA, recycled; column 2 TMA overhead by extractive distillation with water fed above the feed; column 3 MMA + DMA overhead, water, methanol and by-products to the bottoms; column 4 MMA overhead, DMA bottoms; claims 2-3 optional column 5 methanol recovery from column 3 water; claims 1, 4-6 and summary: aqueous NaOH/KOH (about 25 %) preferably to the column 3 feed, amount stated only as the quantity that keeps free alkali in the column 3 bottoms, against corrosion by CO2, carbamate and formic acid | description read 2026-10-28 (Google Patents text, after review #5) | separation sequence (D-008), caustic dosing (cutoff) |
| SR-7 | US 2,206,584 A | background, first column, about printed lines 15-35 (OCR): NH3 and TMA form a constant-boiling mixture, so distilling off NH3 takes TMA with it; acceptable because that NH3 is returned to the reactor; no composition, pressure or temperature of the mixture given | description read 2026-10-28 (OCR text, legible in this passage; after review #5) | TMA recycle with NH3 (D-007) |
| SR-8 | CN 1229328 C | summary: NH3, TMA (with water injection, high reflux), dewatering and MMA/DMA columns | search summary only | high reflux in C-102 (D-008) |
| SR-9 | chemicals 1.5.2 / thermo 0.6.1 (ATcT formation enthalpies, CRC entropies, Poling heat capacities, vapour pressures, heats of vaporisation) | `cheme chemistry thermo`, `thermo.Chemical` | used in this session | materials.yaml, equilibrium, duties |
| SR-10 | US 2,091,630 A, Process of separating a mixture of trimethylamine and ammonia | Example 1 (a mixture of about 22 % TMA and 78 % NH3, which the example treats as roughly the constant-boiling composition; basis and pressure not stated); background (TMA forms constant-boiling mixtures with ammonia and with monomethylamine) | summary read 2026-12-16 (Google Patents text) | NH3-TMA azeotrope composition (D-016) |
| SR-11 | US 2,999,053 A (Krams, 1961), Recovery of trimethylamine by extractive distillation | description and Example 1: NH3-TMA azeotrope within 1 degC of ammonia at 200-300 psig, composition not given; no azeotrope with MMA, DMA, water or methanol stated; water-extractive column 255 psig, 60 plates, about 1.45 lb water per lb crude, open steam about 1 lb per lb crude | description read 2026-12-16 (Google Patents text) | extractive column comparison (D-016, D-017) |
| SR-12 | DWSIM 9.0.5 property databases (Peng-Robinson and SRK kij, NRTL, UNIQUAC entries), run in cheme-as-code 1.17.0 | `scripts/azeotrope_probe.py` (interaction parameters of the 15 pairs, bubble-point probe, extractive volatilities; output `process/azeotrope-probe.json`); `scripts/crosscheck_sensitivities.py` (output `process/crosscheck-sensitivities.json`, NRTL file `process/simulation.nrtl.yaml`) | used 2026-12-16 | cross-check (D-015, D-016, D-018) |

Not found in open sources in this session (open inputs): the NH3-TMA azeotrope composition
at column pressure, converter space velocity and catalyst life, column stage counts and reflux
ratios, specific steam and power consumptions of a real plant, wastewater composition, by-product
yields (DME, higher amines, CO/H2). Ullmann's "Amines, Aliphatic" (doi:10.1002/14356007.a02_001.pub2)
is the obvious next reference; it was not accessible here.

## 3. Decisions

## D-001 Route and boundary: silica-alumina amination with recycle, feeds from methanol-1 and ammonia-1 (2026-10-28)
Decision: the classical equilibrium route on amorphous silica-alumina, boundary as in section 1.
Reason: the route the issue names (methanol + ammonia over an acid catalyst, recycle of the
unwanted amines, NH3 / TMA-extractive / MMA / DMA columns), with open patent sources for its
conditions and an equilibrium model that cheme can evaluate.
Rejected: zeolite (shape-selective) catalysts: no sourced selectivity model; a separate MMA or
DMA plant (double counting).
Assumptions: methanol and ammonia arrive pure; storage outside.

## D-002 Capacity and product slate: 8 t/h, MMA/DMA/TMA 25/55/20 wt% (2026-10-28)
Decision: net 2.0 t/h MMA, 4.4 t/h DMA, 1.6 t/h TMA (64 kt/a at 8000 h/a), all anhydrous.
Reason: a mid-size single train; DMA-led slate because DMA is the main demand (SR-1); the slate
is a design choice made possible by the MMA and TMA recycles.
Rejected: the equilibrium slate without recycle (about 33/30/37 wt% at 400 C, D-005).
Assumptions: ASSUMED, not a market study or client figure. Products pure in the model (D-008).
The "DMA is the main demand" reason rests on the abstract of SR-1 only (full text not read; review
#5): unverified.

## D-003 Feeds (2026-10-28)
Decision: liquid methanol at 300 kPa(a), 303 K; liquid anhydrous ammonia at 1500 kPa(a), 298 K;
both pure. Flows stoichiometric: one ammonia per amine and one methanol per methyl group of the
slate, plus the methanol lost in the wastewater.
Reason: storage-side conditions for liquid feeds. ASSUMED.

## D-004 Converter conditions: adiabatic, inlet 625 K, outlet 713 K, 2.2/2.0 MPa(a), N/C 2.0 (2026-10-28)
Decision: one adiabatic fixed bed; outlet 440 C; feed N/C (mol N / mol methyl carbon) 2.0.
Reason: inside the sourced window 350-450 C and 150-350 psig (SR-3, SR-4); the adiabatic energy
balance (scripts/mass_balance.py) gives an inlet of 625 K (352 C), also inside the window. A first
try at 693 K outlet gave an inlet of 605 K, below the window (`cheme.process-catalyst`), and was
rejected. N/C 2.0 is the condition of the sourced equilibrium point (SR-2) and inside the ranges of
SR-5.
Rejected: a tubular cooled reactor (no source for its design here).
Assumptions: ASSUMED; the pressure has no effect on the equilibrium (the three reactions conserve
moles), so it only sets the condensation of the effluent with cooling water.

## D-005 Reaction model: ideal-gas equilibrium of three methylations; no by-products (2026-10-28)
Decision: `reactor: equilibrium` with MMA_SYN, DMA_SYN, TMA_SYN at the outlet temperature, ideal
gas, data of process/materials.yaml. cheme solves R-101 (`cheme process propagate`); the balance
script solves the same equilibrium and agrees with cheme to six digits (S7 vs S8).
Reason: amorphous silica-alumina gives a near-equilibrium distribution (SR-2, SR-3); no kinetics
are invented.
Check against the source: at 400 C and N/C 2.0 from methanol and ammonia only, the model gives
mass fractions among the amines MMA 0.326, DMA 0.302, TMA 0.372 (mole 0.447/0.285/0.268) and a
methanol conversion of 99.1 %; SR-2 reports 0.288/0.279/0.433 as thermodynamically calculated
equilibrium ratios at 400 C and N/C 2.0 (Background of the Invention, the paragraph that discusses
the final ratios of formation; Google Patents text, no column/line numbers). Basis (checked
after review 2026-10-28-pfd-lci-review#4, page re-read 2026-10-28): the patent does **not** state
whether these are weight or mole fractions. The only explicit basis in the document is in its prior
art paragraph: a conventional catalyst at 400 C, 20 atm, equal amounts of ammonia and methanol
gives DMA 0.270 and TMA 0.445 on a weight basis (of the three amines together), said to almost equal
the equilibrium values. Since those weight-basis ratios lie close to 0.279/0.433, the benchmark is
read as weight fractions: ASSUMED, an inference, not a statement of the source. On that reading the
model under-predicts TMA by about 6 points; if the basis were molar, the model's mole fractions
(TMA 0.268) would miss by about 16 points and the recycle flows and steam would be much further
off. The benchmark therefore stays weak until a second open source with a stated basis is found
(O-1). Likely causes: the formation data of DMA
and TMA (ATcT vs other compilations differ by a few kJ/mol) and ideal-gas behaviour. Effect: the
per-pass distribution and so the recycle flows and duties are uncertain by that much; the net
feeds and products (stoichiometric) are not affected. To resolve: fit an approach or the formation
data to sourced equilibrium data over a temperature range (O-1).
Per pass in the design case: methanol conversion 98.9 %, outlet amines 35.6/31.7/32.6 wt%.
Not modelled: dimethyl ether (formed and consumed on the catalyst), higher amines, decomposition to
CO/H2/CH4, coke. ASSUMED absent.

## D-006 Balance method: scripts/mass_balance.py, values ASSUMED (2026-10-28)
Decision: an independent script solves the recycle loop (least squares on the steady-state
recycles at the specified N/C), the sharp-split columns and concept duties; its column outlets,
recycles and duties enter the flowsheet as `assumed`; cheme calculates the converter outlet, the
mixer, the condenser and the splitters.
Reason: cheme 0.8.0 does not solve columns and has no qualified property package for this polar,
associating, azeotropic system (`cheme process props --coverage`: none applies); DWSIM is not run
(no benchmarked package, D-011 gated step). Since 2026-12-16 DWSIM is run as a cross-check only (D-015 to D-018); the balance remains the source of every value.
Enthalpy model: ideal gas (Poling cp) minus the heat of vaporisation of each component
(thermo 0.6.1), no mixing or solution enthalpy (amine-water mixing is strongly exothermic: not
counted); bubble points by Raoult's law. Duties +/-30 % at best was the claim of 2026-10-28; the
DWSIM cross-check of 2026-12-16 CONTRADICTS it for the separation train (C-103 reboiler -53 %,
C-105 reboiler +80 % with Peng-Robinson, -34 % and +127 % with NRTL, D-018): treat the column
duties as unsettled, not as +/-30 %. Energy cross-check (restated after
review 2026-10-28-pfd-lci-review#8): steam 35.8 MW plus the gas-phase heat of reaction (extents x
formation-enthalpy heats, about 2.5 MW) is close to the heat rejected to cooling water, 38.3 MW, but
the bases differ: feeds enter and products and water leave liquid, so the consistent heat of
reaction is the liquid-basis one, roughly 3.4 MW (reviewer estimate from heats of vaporisation, not
recalculated here), and the wastewater S23 leaves at 393 K carrying about 0.7 MW that is in no duty.
On a consistent basis heat in (35.8 + 3.4) and heat out (38.3 + 0.7) still agree within about
0.2 MW, but the earlier 0.1 MW agreement was fortuitous and the check is no better than the +/-30 %
duties. Open: a wastewater cooler to biological-treatment temperature (about 0.7 MW, about 2 % more
cooling water in the LCI) is not yet in the flowsheet (O-3).
Maturity: the boundary feeds S1 and S2 are `given` as the design specification of this study (the
capacity and slate of D-002 and the pure feeds of D-003, themselves ASSUMED choices, with the
stoichiometric flows that follow from them), so `cheme maturity` reaches **balanced** and writes
checks/maturity.json; the claim `concept` stays inside that cap. (Before review #2 the feeds were
`assumed`, the evaluation reached no level, and the run report of 20261028-145903-design wrongly
said it stopped at balanced.)

## D-007 Recycles (2026-10-28)
Decision: all ammonia and the whole TMA recycle leave the ammonia column overhead (S10, TMA 5.5
mol%); the MMA beyond the product rate is split off the MMA/DMA column distillate (SPM); the
unconverted methanol returns from C-105.
Reason: NH3 and TMA form a constant-boiling mixture and are recycled together (SR-7; SR-2 section 3,
three-column train); the TMA product is then taken in the extractive column. Recycles in the design
case: NH3 842.6, TMA 49.5, MMA 94.8, methanol 3.9 kmol/h; converter feed 34.5 t/h.
Assumptions: the azeotrope composition at 1900 kPa(a) is not sourced (O-2; SR-7 and SR-6 confirm
that the mixture exists and is recycled, neither gives its composition): a distillate with 5.5
mol% TMA is assumed feasible.

## D-008 Separation train: five sharp-split columns (2026-10-28)
Decision: C-101 ammonia column (1900 kPa(a), R = 1.0); C-102 TMA extractive distillation with
water (500 kPa(a), R = 3, 1 kg water per kg feed, from C-105 bottoms); C-103 dehydration (600
kPa(a), R = 1.0: MMA + DMA overhead, water and methanol bottoms); C-104 MMA/DMA (600 kPa(a), R = 4);
C-105 methanol recovery (150 kPa(a), R = 1.5, bottoms 100 ppm(wt) methanol); the net reaction
water leaves as wastewater (SPW).
QUESTIONED 2026-12-16 (D-017, O-10): the reflux ratios of C-102 (3) and C-105 (1.5) are the
script's inputs but are NOT the ratios behind the published condenser duties Q7 and Q13, which
imply about 15.6 and about 72 (the floor on the reboiler duty absorbs the difference); and 1.5 is
below C-105's minimum reflux in the cross-check (15.77, Peng-Robinson; 11.97, NRTL). Read the two
"R" values above as labels of the script's inputs, not as design values that were verified.
Reason: the sequence of SR-2 section 3 (four-column train) and SR-6, plus methanol recovery from the
water. Column pressures let every condenser use cooling water (top bubble point >= 315 K). Where a
column's feed is hotter than its bottoms (C-102, C-105) a minimum boil-up of 0.1 kmol per kmol
bottoms is assumed and the condenser takes the rest of the column energy balance.
Rejected: MMA column before dehydration (first draft): the MMA/DMA split on the wet stream needs
more boil-up.
Assumptions: all ASSUMED; sharp splits, products pure; no caustic dosing (SR-6 doses aqueous
NaOH/KOH to the dehydration-column feed but gives no rate: kept a cut-off flow), no higher-amine
purge (SR-3), no stage counts (O-3). After review #5 the sequence was checked against the read
description of SR-6 (columns 1-5 match C-101..C-105); C-102's high reflux still rests on SR-8, a
search summary only, and is unverified.

## D-009 Utilities (2026-10-28)
Decision: MP steam 1500 kPa(a) (471 K) to E-101, C-101, C-103; LP steam 450 kPa(a) (421 K) to
C-102, C-104, C-105; cooling water 25/35 C to E-103 and all condensers; no heat integration beyond
E-102.
Reason: each reboiler's bottoms bubble point plus at least 10 K (C-101 405 K, C-103 435 K: MP; C-102
382 K, C-104 335 K, C-105 393 K: LP). E-101 vaporises the feed to 453 K.
Open: the effluent condenses between about 400 and 313 K while the NH3-rich feed boils near 330-350
K at 2.4 MPa: integrating the two (and the C-101 condenser) could cut both steam and cooling water
substantially. The steam figures of the LCI are therefore an upper estimate (heat-integration
skill at the next stage).

## D-010 Drives (2026-10-28)
Decision: electric pumps; P-101 stands for the feed and recycle pumps, hydraulic power / 0.6.
Power 26 kW. ASSUMED. Reflux and bottoms pumps are not counted (small; O-3).

## D-011 cheme-as-code issues met (2026-10-28)
- `cheme process build` fails with "'typing.Union' object is not iterable" for steps of class
  `Pumping` or `SupplyingThermalEnergy`: their pyDEXPI `method` field is a union type that
  `step_method` iterates. Workaround: P-101 is a generic `ProcessStep` (so its outlet S4 is given,
  not propagated) and E-101 is `Evaporating`. To report to core.
- No property package covers the system (`cheme process props --coverage`); predictive simulation
  is the gated step (section 5).
- `cheme maturity` lists C-101..C-105 as "shortcut, predictive, sourced" and passes
  `balanced.model-basis`, although the columns have no model: their outlets are ASSUMED sharp-split
  stream values from scripts/mass_balance.py (D-006, D-008). Read the model-basis lines of that
  report as overstated for the columns. To report to core (review 2026-10-28-pfd-lci-review#7).

## D-012 Equipment list at concept stage (2026-10-28)
Decision: one item per PFD step with design pressure = highest operating + 10 % (at least + 2 bar)
and design temperature + 25 K, ASSUMED. Materials CS as placeholders; hot ammonia above about 300 C
(R-101, E-102: nitriding) and amine-water corrosion need a materials review. No line list or
instruments yet (no P&ID in scope).

## D-013 Registry and vocabulary entries missing (2026-10-28)
`chemicals/chemicals.yaml` has no `methanol`, `ammonia`, `methylamine`, `dimethylamine`,
`trimethylamine`; `lci/mappings.yaml` has no `methanol` technosphere entry (ammonia and steam-heat
exist). Since the review 2026-10-28-pfd-lci-review#1, process.yaml lists only registered flows in
`chemistry` (steam, electricity, cooling water, wastewater) and names the five unregistered
chemicals with their inventory keys in `validation.notes`, as ammonia-1 does, so that the library
catalog build (and CI) passes; they go back into `chemistry` with the registry PR. lca/mappings.yaml
maps only feed:NH3F, feed:MPS, feed:LPS to existing entries. To add in the consolidated PR: the five
chemicals (CAS 67-56-1, 7664-41-7, 74-89-5, 124-40-3, 75-50-3; products anhydrous, liquefied) and a
`methanol` technosphere entry. The family is `nitrogen-organics`.

## D-014 Preliminary LCI: per kg DMA, mass allocation, backgrounds unmapped (2026-10-28)
Decision: functional unit 1 kg anhydrous DMA at the gate; co-products MMA and TMA; mass allocation;
cut-off system model; every background left `missing:` with a description of the activity it
should connect to; scope declared cradle-to-gate so that the gaps are reported (the quantified
part is gate-to-gate). No direct emissions to air in the model (no vents, no fired unit; leaks not
estimated without a P&ID). The silica-alumina catalyst, caustic dosing and the higher-amine purge
are listed as cut-off flows with unknown amounts.
Reason: the amines come from one converter and train with the slate set by recycles; mass is the
simple physical basis; prices were not sourced for an economic comparison.
Result (lca/inventory.csv, per kg DMA, allocated): methanol 1.365 kg, ammonia 0.402 kg, power
0.0033 kWh, MP steam 3.47 kWh, LP steam 1.00 kWh, heat to cooling water 4.78 kWh, wastewater
0.768 kg; co-products 0.455 kg MMA and 0.364 kg TMA per kg DMA. Balance (cheme assess lca
--balance, per hour): mass 14140.2 in / 14140.0 out kg (+0.00 %), C, H, N, O closed. Coverage:
"partial screening", 7 gaps, no impact claimed.
Separate product cases (issue #171 asks to keep them when co-producing with #166; review
2026-10-28-pfd-lci-review#3): under mass allocation every product carries the same burden per kg,
so the inventory per kg anhydrous MMA (#171) and per kg anhydrous TMA is identical to the per kg
DMA one above (methanol 1.365 kg, ammonia 0.402 kg, and so on). The DMA functional unit is the
reporting choice, not a preference between the products; an economic or other non-mass
allocation would separate the cases and is then to be added as a scenario per product.
Results: every exchange is a gap, so there is no total; the `0` that `cheme assess lca --write`
puts in the total row of lca/results.csv and in the allocation table of lca/results.md means
"no total", not a zero footprint (review #6; reported to core as a tool issue).

## D-015 DWSIM cross-check of the balance: scope, package, exclusions (2026-12-16)
Decision: process/simulation.yaml now runs DWSIM 9.0.5 (`cheme process simulate`) as a CROSS-CHECK
of scripts/mass_balance.py (ADR 0113). It fills no plant value: every flowsheet value
stays the balance's (`simulate --fill` leaves process/flowsheet.yaml byte-identical);
`cheme process simulate --check` lists the differences and process/simulation-run.json records the
run. DWSIM is not the plant's primary simulator and no value of the plant is calculated by it; the
balance script stays the source (D-006).
Deviation from ADR 0110, stated: ADR 0110 defines a cross-check as `process/simulation.<label>.yaml`
run with `cheme process crosscheck <label> --record`. This entry instead rewrote the plant's primary
`process/simulation.yaml`, because the plant has no primary simulation run for `crosscheck` to clear
(its values come from the balance script) and the installed cheme-as-code 1.17.0 has no
`process crosscheck` command. The consequence is visible in `pac/simulation-basis.yaml`, derived from
that file, which presents DWSIM as the plant's simulation basis: read it as the basis of a
cross-check, not of the plant. The NRTL sensitivity does follow the labelled-file pattern
(`process/simulation.nrtl.yaml`) but is run by a script, not by `crosscheck`.
Package: Peng-Robinson. Carlson selection (cheme `select_thermo_model`): polar, no electrolytes,
no pseudocomponents, highest pressure 24 bar(a), no usable interaction parameters -> PSRK or
PR-MHV2/RKS-MHV2; with fitted parameters -> Schwartzentruber-Renon or Wong-Sandler. None runs on
this route; methods.yml names Peng-Robinson as the executable substitute (recorded as
`substitution:` in process/simulation.yaml). The separation columns run at 1.5-6 bar(a), where an
activity model (NRTL, UNIQUAC) would be the usual choice; that was run as a sensitivity (D-016,
D-018) but not adopted: DWSIM's NRTL and UNIQUAC parameters for these pairs are its own database
and estimates (the five ammonia pairs hold a placeholder of 1e-10, i.e. ideal; four NRTL pairs sit at
the +/-2000 clamp), cheme cannot replace them, and C-104 did not converge with NRTL. Binaries relied
on, with where DWSIM takes them (all reproducible: `scripts/azeotrope_probe.py`, record
`process/azeotrope-probe.json`): Peng-Robinson kij from DWSIM's database for 2 of 15 pairs
(methanol-water -0.0778, ammonia-water -0.2533); SRK for 1 of 15 (methanol-water -0.0789); the
others (every amine pair, every ammonia-amine pair, methanol-amine, water-amine) have none and are
treated as 0.
Simulated: P-101, E-101, E-102 (cold outlet at the balance's 624.79 K), E-103, C-101, C-103, C-104,
C-105 (Fenske-Underwood-Gilliland shortcut columns) and the splitters SPM and SPW.
Excluded, with the reason:
- M-101: methanol S1 is at 300 kPa(a) while the ammonia and the recycles are at 1500-1900; the
  flowsheet's methanol pump is implicit (D-006) and DWSIM's mixer takes the lowest inlet pressure,
  at which the ammonia would flash. S3 stays a boundary stream, so the NH3/TMA recycle is not
  closed: C-101's distillate is compared with the S10 inside the balance's S3.
- R-101: DWSIM's equilibrium reactor did not solve; the run reports `R101: TP Flash: One or more
  flash specification values are invalid`. The equilibrium is the ideal-gas one the script
  reproduces to six digits (D-005). S7 is a boundary stream, so the converter's adiabatic energy
  balance is NOT cross-checked (open). (With R-101 in the model cheme also tears a recycle at S7,
  which the excluded model does not have.)
- C-102 (TMA extractive distillation). The exclusion stands, but not because the route lacks a
  model. cheme's process simulation has a rigorous `distillation_column` (stages, `feed_stage` or
  `feed_stages` by inlet port so several feeds, condenser and reboiler specifications, `side_draws`
  by outlet port; `processes/asu-1/process/simulation.yaml` runs one with three feeds), which could
  take C-102's two feeds (S11 and the extraction water S13). It was not run for two reasons:
  its stage count and feed stages are open inputs (O-3), and Peng-Robinson with kij = 0 on every
  amine-water pair cannot represent the extractive effect at all (D-016, relative volatility of
  TMA/DMA 0.81 at 90 mol% water), so a rigorous column in this package would be wrong in kind; the
  NRTL package shows the effect qualitatively, but from DWSIM's own estimated parameters, some at the
  clamp (D-016). Probed instead as relative volatilities with water present (D-016). Its duties
  (Q6, Q7) and S12/S22 are not simulated.
Key specifications (ASSUMED): the shortcut needs a finite impurity in each product where the
balance has an exact zero, so each key is set at 1e-4 to 1e-3 mole fraction (see the comments in
process/simulation.yaml). No flowsheet value was changed and no component deleted, but the keys DO
move the shortcut results, and they are not neutral: the ASSUMED MMA key of C-101 puts MMA in S10 at
exactly 0.001 mole fraction (about 26 kg/h into the ammonia recycle, roughly 1.3 % of the MMA
production, where the balance has none), and relaxing C-104's two keys from 1e-4 to 1e-3 moves its
reboiler duty from 4,839 to 4,172 kW (D-018). Every shortcut-column result of the cross-check is
therefore CONDITIONAL on the assumed key fractions; only C-105's minimum reflux was shown robust
to its key (D-017). C-101's keys
are NH3 and MMA, because MMA is the more volatile amine and the balance has none in S10 (with
TMA as heavy key the distillate carries 26.6 t/h and MMA, a different split). Reflux: the design
ratios (D-008) where they are above the package's minimum (C-101 1.0, C-103 1.0, C-104 4.0); C-105
at 20.5 = 1.3 x the minimum (D-017), because 1.5 does not run.
Not validated for this mixture (core's benchmarks cover N2/O2/Ar and ethanol-water only): a
concept-level cross-check. ADR 0113 numbers are not final plant values (D-018).

## D-016 The azeotropes: no package reproduces them (2026-12-16)
Probe: `scripts/azeotrope_probe.py` (run with `cheme run`; record `process/azeotrope-probe.json`,
every number below is in it): the interaction parameters of the four packages (Peng-Robinson, SRK,
NRTL, UNIQUAC; DWSIM 9.0.5 databases) for the 15 pairs of the six components, and bubble points of
binary liquids in DWSIM through cheme's own worker. Grid: 19 compositions per pair (mole fraction
of the first-named component 0.05, 0.10 ... 0.95) plus 0.01-0.04; ammonia-TMA at 500, 1000 and
1900 kPa(a), TMA-water at 500, the amine pairs at 600 kPa(a). An azeotrope is a sign change of
y - x between neighbouring grid points; an azeotrope below x = 0.05 is NOT excluded by the 19-point
grid (the dilute points 0.01-0.04 were added for that, see below), and none is excluded between
the pressures run.
What the packages hold for the 15 pairs: Peng-Robinson kij for 2 (methanol-water -0.0778,
ammonia-water -0.2533), SRK for 1 (methanol-water -0.0789); NRTL has 5 pairs at the 1e-10
placeholder (every ammonia pair), 4 at the +/-2000 clamp (methanol-MMA, -DMA, -TMA, MMA-water) and 6
estimated; UNIQUAC has the same 5 placeholders and 10 estimated.
**Reading of the four packages (the point of this decision): they are NOT four independent
predictions.** For ammonia-trimethylamine, Peng-Robinson and SRK have no kij (treated as 0) and
NRTL and UNIQUAC hold the 1e-10 placeholder (ideal liquid): all four reduce to effectively ideal
behaviour for this pair, which is ONE result. A Peng-Robinson (or SRK, NRTL, UNIQUAC) prediction of
no azeotrope for ammonia-trimethylamine carries no weight against the literature; it is a finding
about DWSIM's missing parameters, not about the chemistry.
- Ammonia-trimethylamine: no sign change on the 19-point grid in any of the four packages at any of
  the three pressures; the vapour is richer in ammonia (relative volatility NH3/TMA 1.8 at 5 bar to
  2.1 at 19 bar in Peng-Robinson, from the ratio of K values at 10 mol% TMA). At the dilute end
  (0.01-0.04), Peng-Robinson at 500 kPa(a) changes sign at x(TMA) 0.026 and SRK at 0.015, with K(TMA)
  about 1.2 at x = 0.01 and 277 K; not at 1000 or 1900 kPa(a), nor in NRTL or UNIQUAC. That is far below
  the literature composition and at a pressure below the design's, and is read as an artefact of the
  parameter-free equation of state (not checked further), not as an azeotrope. Literature: US
  2,091,630 A (SR-10, process of separating a mixture of trimethylamine and ammonia), Example 1,
  treats a mixture of about 22 % TMA and 78 % ammonia as roughly the constant-boiling composition
  (percentage basis and pressure not stated; on a weight basis 7.5 mol% TMA, on a mole basis 22
  mol%); US 2,999,053 A (Krams, 1961, recovery of trimethylamine by extractive distillation),
  description: the ammonia-trimethylamine azeotrope boils within 1 degC of ammonia at 200-300 psig
  (1.5-2.2 MPa(a)), composition not given (SR-10, SR-11); US 7,309,403 B2 and US 2,206,584 A (SR-6,
  SR-7) confirm that it exists and is recycled. The design assumes 5.5 mol% TMA at 1900 kPa(a)
  (D-007, O-2), unsourced. So the packages MISS the azeotrope, and the existing 5.5 mol% is neither
  confirmed nor excluded by the literature read (7.5 mol% if 22 % is a weight percentage; the
  literature value is a single, unpressured, unsourced-basis point, and the grid spacing 0.05 puts it
  between the first two interior points). Classified PROPERTY DATA (no parameters for the pair:
  ammonia-TMA has no kij, and the NRTL/UNIQUAC entries are the 1e-10 placeholder) together with
  MODEL CHOICE (a shortcut column cannot hold an azeotrope).
- Trimethylamine-water: no azeotrope in any package. Peng-Robinson and SRK (kij 0) give a flat
  vapour composition (TMA about 0.965 mole fraction in the vapour from 50 mol% TMA liquid at 500
  kPa(a)), the signature of an unphysical two-liquid plateau; NRTL and UNIQUAC give smooth curves
  from DWSIM's estimated parameters. No source read states a TMA-water azeotrope (US 2,999,053 A
  states none; none in the passages of SR-6 and SR-7 read): the premise of one is
  UNVERIFIED here and the system is expected to be partially miscible (not checked).
- The extractive effect (relative volatility at 500 kPa(a), equimolar MMA/DMA/TMA dry basis, water
  added): Peng-Robinson TMA/DMA 1.03 dry and 0.81 at 90 mol% water, MMA/TMA 1.63 and 1.40: water
  does NOT act as an extractive agent in Peng-Robinson (and with kij 0 it can't). NRTL and UNIQUAC
  give TMA/DMA 1.21 rising to 1.66-1.73 and MMA/TMA falling from about 1.5 to 0.03-0.62: the
  qualitative extractive effect of US 7,309,403 B2 (TMA overhead, MMA and DMA with the water), from
  DWSIM's estimated parameters (four NRTL pairs at the +/-2000 clamp, so not data). So a Peng-Robinson
  C-102, shortcut or rigorous, would be wrong in kind (D-015).
- TMA-DMA: all four packages predict a crossover (azeotrope-like) at 600 kPa(a) near 330-333 K, at
  x(TMA) 0.12 (PR, SRK) to 0.47-0.52 (NRTL, UNIQUAC): the pure boiling points are only about 2 K
  apart in the packages (1-2 K). No literature value read; not relied on.
Consequence for the balance: the shortcut C-101 puts TMA into the bottoms (S10 TMA 1.5e-7
against the balance's 0.0555), the converter recycle of TMA then is not made by the column the
balance models. See D-018. Settling needs binary data for ammonia-TMA and the amine-water pairs
(O-9), not another package.

## D-017 Reflux ratios: C-105 infeasible, C-102 and C-105 duties do not follow from the stated ratio (2026-12-16)
Minimum reflux reported by DWSIM's Underwood step (Peng-Robinson, key specifications of
process/simulation.yaml) against the design ratio of D-008:
| column | design R | minimum R (PR) | minimum R (NRTL) | stages (Gilliland, at the run's R) |
|---|---|---|---|---|
| C-101 | 1.0 | 0.889 | 0.061 | 39.1 at 1.0 (min 14.9) |
| C-103 | 1.0 | 0.329 | 0.556 | 2.7 (min 1.4) |
| C-104 | 4.0 | 3.83 | not run | 124.5 at 4.0 (min 44.4), CONDITIONAL on the assumed keys (below) |
| C-105 | 1.5 | 15.77 | 11.97 | 13.1 at 20.5 (min 7.0) |
C-105: the design reflux 1.5 is BELOW the minimum under both packages: INFEASIBLE, a major finding.
The 100 ppm methanol bottoms and a distillate of 3.9 kmol/h against a 1300 kmol/h feed need a
large reflux per unit distillate. The simulation therefore runs C-105 at 20.5 (1.3 x 15.77, ASSUMED
factor), not at the design value; the design value was not adopted as feasible. This finding is
robust to the ASSUMED key fraction: with C-105's heavy key in the distillate relaxed from 1e-3 to
1e-2 the minimum reflux is 15.62 (from 15.77) and the reboiler 2,596 kW (from 2,573)
(`scripts/crosscheck_sensitivities.py`, record `process/crosscheck-sensitivities.json`).
Assumed keys (read before the table): every minimum reflux, stage count and duty of a shortcut
column here is conditional on the key fractions the shortcut needs, ASSUMED because the balance has
an exact zero where the shortcut needs a finite impurity. For C-104 it matters: with its two keys
relaxed from 1e-4 to 1e-3 the reboiler goes from 4,839 kW (-4.0 % against the balance, within the
threshold) to 4,172 kW (-17.2 %, beyond it), the Gilliland stage count from 124.5 to 92.9, while the
minimum reflux hardly moves (3.827 to 3.818). So C-104's agreement within the threshold, and its
stage count, are artefacts of the assumed key; its minimum reflux and the 4.5 % margin of design
reflux over minimum stand. A 10-fold change of the two keys moves the reboiler by about 14 % (667
kW). The sensitivity of C-101 and C-103 to their keys was not run.
Existing entry, an inconsistency: the script computes each condenser duty from the column's
energy balance after flooring the reboiler at the minimum boil-up (C-102, C-105), so the reflux
ratio stated in D-008 and in scripts/mass_balance.py COLUMNS is NOT the one behind Q7 and Q13.
Recomputed from the published condenser duty, the heat of vaporisation of the top stream and the
distillate flow: C-101 1.00, C-103 1.00, C-104 4.00 (they match), C-102 15.6 (stated 3.0) and C-105
72.4 (stated 1.5). The published C-105 and C-102 duties are therefore not the duties of the
stated ratios; the stated ratios are wrong labels, not design values (mechanism: where the floor
binds, `qr = max(qc + ho - hi, qmin)` and the condenser then takes `qmin + (hi - ho)`, so the
condenser carries the whole assumed floor plus the feed's sensible excess; both floored columns have
a negative energy-balance reboiler requirement, so their whole reboiler duty is the assumed floor).
C-104 is feasible by only 4.5 % over its minimum reflux (3.83); that margin is robust to its assumed
keys, but its stage count is not, so no stage count is claimed.
C-102: not simulated (D-015); its stated R = 3 and 1569 kW reboiler (a floor, not a calculated
duty) are unverified. For comparison, US 2,999,053 A (Example 1) runs its water-extractive column
at 255 psig with 60 plates, extraction water about 1.45 lb per lb crude in two inlets (250 and
1200 lb/h on about 1000 lb/h crude) and open steam about 1 lb per lb crude: a far larger energy
and stage input than the 0.1 kmol/kmol bottoms boil-up assumed here; a different feed (30-70 %
TMA, 10-25 % NH3), so not a like-for-like benchmark.
Status: the reflux assumptions of C-102 and C-105 are QUESTIONED (process/design-basis.yaml, open
input O-10: either the ratios are restated or the duties Q6/Q7/Q12/Q13 recomputed); the flowsheet
keeps the design values and duties (ADR 0110). C-105's duty is critical (D-018).

## D-018 Differences beyond the listing threshold, ADR 0113 (2026-12-16)
Threshold: 5 % relative, 5 K, 0.01 in a mole fraction. Sign = DWSIM minus balance. DWSIM: Peng-Robinson,
process/simulation.yaml, run recorded in process/simulation-run.json. `critical` = sized or costed from
the value (the equipment list and the LCI steam figures read the duties). All shortcut-column values
are conditional on the ASSUMED key fractions (D-015, D-017). Unit duties that have no energy stream
in the flowsheet (the process-to-process exchanger E-102) are not listed by `simulate --check`; they
were compared by hand against the script's printed duties (row Q-E102).
| quantity | balance | DWSIM | diff | source class | critical |
|---|---|---|---|---|---|
| S10 TMA mole fraction (C-101 distillate) | 0.0555 | 1.5e-7 | -0.0555 | PROPERTY DATA (no NH3-TMA parameters, azeotrope missed, D-016) and MODEL CHOICE (shortcut). The S10 flow, S11 flow and S11 TMA mole fraction rows below are the same one open loop, not three differences | yes: C-101, the recycle and S11 |
| S10 flow | 17,275 kg/h | 14,375 | -16.8 % | same loop | yes |
| S11 TMA mole fraction (C-102 feed) | 0.0431 | 0.113 | +0.070 | same loop | yes: C-102 load |
| S11 flow | 17,209 kg/h | 20,109 | +16.8 % | same loop | yes |
| S11 temperature | 405.1 K | 385.9 | -19.2 K | PROPERTY DATA | no (not sized) |
| Q4 C-101 reboiler | 11,282 kW | 13,869 | +22.9 % | MODEL CHOICE: the model performs a different separation (TMA goes to the bottoms, D-016); its duty is NOT a cross-check of Q4 and gives no margin for it | yes (the balance's Q4 stands; the open difference is that the separation itself is unsettled) |
| Q-E102 E-102 duty (cold side, 453 to 625 K) | 3,837 kW | 4,065 | +5.9 % | MODEL CHOICE: enthalpy model (balance: ideal-gas cp polynomials; DWSIM: equation of state); cause not isolated; hot outlet S8 also -4.0 K | yes: equipment list (design temperature 465 C), 5 % threshold passed |
| Q5 C-101 condenser | 8,976 kW | 8,860 | -1.3 % | within threshold | - |
| Q8 C-103 reboiler | 4,192 kW | 1,963 | -53.2 % | MODEL CHOICE: enthalpy model (balance: ideal gas minus heat of vaporisation, no mixing; DWSIM: equation of state with kij 0), feed state | yes |
| Q12 C-105 reboiler | 1,428 kW | 2,573 | +80.2 % | MODEL CHOICE: the balance's floor of 0.1 kmol/kmol bottoms against a feasible reflux (D-017) | yes |
| Q13 C-105 condenser | 2,771 kW | 1,783 | -35.7 % | MODEL CHOICE (reflux 72 implied by the balance, 20.5 run) | yes |
| S20 methanol recycle flow | 125.8 kg/h | 287.2 | +128 % | PROPERTY DATA (MMA-water kij 0; MMA 0.58 and DMA 0.014 of the stream) | no |
| S20 methanol mole fraction | 1.0 | 0.405 | -0.595 | same | no |
| S20 temperature | 347.9 K | 287.2 | -60.7 K | same (MMA in the distillate) | no |
| S19 temperature | 434.9 K | 382.5 | -52.4 K | PROPERTY DATA (Peng-Robinson with MMA and water, no kij: bubble points are unreliable) | no |
| S18 DMA mole fraction (product) | 1.000 | 0.961 | -0.039 | PROPERTY DATA and MODEL CHOICE: 3.6 mol% water in the DMA (S14 carries 1.4 mol% water, S19 0.4 mol% MMA); water is a non-key in C-103 (keys DMA/methanol) and C-104 (keys MMA/DMA), so this is the shortcut's non-key distribution with no amine-water kij, not the assumed keys | product purity, not a plant value |
| S14 MMA mole fraction | 0.620 | 0.603 | -0.017 | MODEL CHOICE (non-key distribution) | no |
| Q1 P-101 power | 26 kW | 23.4 | -10.0 % | CONVENTION: the script lumps the feed and recycle pumps from each stream's own pressure (methanol from 300 kPa); the cross-check lifts S3 from 1500 to 2400 | no |
Within the threshold and agreeing: Q2 E-101 +1.6 %, Q3 E-103 +3.7 %, Q9 -2.3 %, Q10 -4.0 %
(CONDITIONAL on C-104's assumed keys: -17.2 % with them relaxed to 1e-3, see D-017), Q11 -3.7 %,
S8 -4.0 K, S16/S17 flows -3.3 %, S18 +4.5 K.
NRTL sensitivity (`scripts/crosscheck_sensitivities.py`, file `process/simulation.nrtl.yaml`, record
`process/crosscheck-sensitivities.json`; C-104 and SPM excluded because C-104 did not converge;
C-105 at the same reflux 20.5 as the Peng-Robinson run, not at 1.3 times its own minimum): C-101
distillate TMA within 0.01 of the balance's but with 4.2 mol% DMA overhead, reboiler 11,248 kW
(-0.3 %), condenser 9,776 kW (+8.9 %); C-103 reboiler 2,747 kW (-34.5 %), C-105 minimum reflux 11.97 and
reboiler 3,248 kW (+127 %). The packages disagree with each other by as much as with the balance
(C-103 reboiler: -53 % Peng-Robinson, -34 % NRTL; C-105 reboiler: +80 % and +127 %), and the NRTL
parameters are DWSIM's own estimates: the duties of the separation train are not settled by this
cross-check.
Open questions (critical units; the plant is NOT final while they stand): C-101 (the separation
itself: TMA to the distillate or the bottoms; the balance's reboiler 11,282 kW stands), C-103
reboiler (4,192 kW balance; 1,963 Peng-Robinson; 2,747 NRTL), C-105 reboiler (1,428 kW balance;
2,573 Peng-Robinson; 3,248 NRTL) and its reflux, E-102 (3,837 kW balance; 4,065 DWSIM), C-102 (not
simulated; stated reflux and boil-up unverified, O-10), the TMA recycle composition.
Sizing rule (ADR 0113: both values named, the plant sized against the more demanding): only where
the two runs perform the SAME separation is the larger value a margin. C-105 reboiler: the balance's
1,428 kW is a floor (0.1 kmol/kmol bottoms), not a calculated duty, so it is not a competing result;
both DWSIM runs, at a feasible reflux, give more (2,573 Peng-Robinson, 3,248 NRTL, both at R = 20.5);
size for 3,248 kW, the highest value in this folder (a contingency, not a validated duty; the
Peng-Robinson value alone, 2,573, is exceeded by the NRTL sensitivity of this very folder, so it
cannot be the stated margin). E-102: 4,065 kW (DWSIM) against 3,837 kW (balance), size for 4,065 kW.
C-103: the balance's 4,192 kW is the more demanding of the three values (1,963 and 2,747). C-101:
NO margin derived: the DWSIM duty (13,869 kW) belongs to a different separation (TMA to the
bottoms, S10 TMA 1.5e-7) and is not comparable with Q4 (11,282 kW); any contingency on C-101 would
be an arbitrary one and none is given. The flowsheet and the equipment-list values keep the balance's
numbers (ADR 0110: a cross-check fills no plant value); the second values are named in the
equipment-list notes and in process/design-basis.yaml. Settling: fit or source binary data
(ammonia-TMA azeotrope, amine-water; O-9) and replace the shortcut columns by rigorous ones. For
C-102 the model exists (cheme's rigorous `distillation_column` with two feeds, D-015) but needs the
stage count (O-3) and binary data first; it is a limit of the inputs, not of the route.
Product composition: the cross-check changes no product value; the LCI `content:` fractions of
lci/open were checked against lca/dataset.yaml (unchanged).

## D-019 The Aspen Plus cross-check (2026-12-18)

An Aspen Plus V14 model of the simulated part (`process/aspen/methylamines-1.inp`, `.bkp`, mapping `process/simulation.aspen-plus.yaml`) was drafted by `cheme process aspen-input`, built with the batch engine and compared with DWSIM's run and the balance (`process/simulation-run.aspen-plus.md`, ADR 0110, 0113). It holds the same parts as D-015: P-101, E-101, E-102 (both sides), E-103, the shortcut columns C-101, C-103, C-104 and C-105 (DSTWU, the key specifications of `process/simulation.yaml`, design specs on the key fractions) and the two splitters; the converter R-101 and C-102 stay outside. Peng-Robinson (PENG-ROB) on both sides.

Hand edits to the draft: dimethylamine is `DIMETHYLAMINE` (`C2H7N-2`, 279.8 K; the formula is shared with ethylamine, `-1`, 289.3 K, and the bare formula is not in the databank) and trimethylamine `C3H9N-3` (276.5 K; `-1` is propylamine, 319.6 K, `-2` isopropylamine, 304.3 K; the bare formula is not in the databank); ammonia `H3N`, methanol `CH4O` (337.2 K) and methylamine `CH5N` (265.9 K) are the intended compounds. The design-spec limits are narrowed to 0.99 (0.9 for C-105) to 0.9999999999 for the light-key recovery and 1E-10 to 0.5 for the heavy-key recovery: with the drafted limits the secant iteration stepped to extreme recoveries and the bubble-point flashes of the bottoms or distillate failed (temperature driven to 120 K). The model ends with no severe error and 13 errors, all one message: C-101 and C-105 are run at a reflux ratio below Aspen's minimum (a finding of the model, not a defect of the input; Aspen then uses twice the minimum, see below).

The check lists no difference: it compares the flows and compositions of S9, S16, S17, S22 and S23 (within 1.5 %: S16 and S17 -0.6 %, S22 and S23 -1.5 %, largest mole fraction MMA -0.0001), since the temperatures, pressures and duties are authored or not mapped. The duties and minimum reflux ratios below are read from Aspen's report by hand and set against the balance's (Q2, Q3, Q4, Q8, Q10, Q12) and D-018's DWSIM values.

Classification (ADR 0113):
- C-101 (Q4, Q5): Aspen's minimum reflux ratio is 9.93 against DWSIM's 0.889 (design 1.0), so the column is infeasible at the design ratio; Aspen runs it at 2 x Rmin and the reboiler 97.6 MW and condenser 95.7 MW are not comparable with the balance's 11.3 and 9.0 MW. Aspen puts all the trimethylamine into the distillate (TMA 8.3 mol% in S10, the balance 5.55, DWSIM 1.5e-7, D-016). **Property data** (binary parameters of the NH3, MMA, TMA pairs: DWSIM has none for the amine pairs; Aspen's databank parameters were not inspected) and **model choice** (the shortcut non-key distribution); cause not settled. Critical; stays open as D-018 and D-016 have it; sizing keeps the balance's 11 282 kW; issue #1953.
- C-103 (Q8, Q9): Rmin 0.52 (DWSIM 0.33, NRTL 0.56); at R = 1.0, reboiler 2 258 against the balance's 4 192 kW (-46 %) and DWSIM's 1 963 kW (+15 %), condenser 3 748 against 3 237 kW (+16 %): **model choice**, the balance's ideal-gas enthalpies against an equation of state (D-018); Aspen sides with DWSIM. Critical; sizing keeps the balance's 4 192 kW, the more demanding.
- C-104 (Q10, Q11): Rmin 3.20 (DWSIM 3.83), reboiler 4 980 against 5 041 kW (-1.2 %), condenser 4 950 against 5 007 kW (-1.1 %): within the threshold (still conditional on the assumed keys, D-017).
- C-105 (Q12, Q13): Rmin 94 against DWSIM's 15.77 and 11.97 (NRTL); the run's R = 20.5 and the design's 1.5 are infeasible, Aspen runs it at 188 (reboiler 8.04 MW, condenser 8.99 MW against the balance's 1.43 and 2.77 MW): **property data** (methanol-water in Peng-Robinson at 100 ppm methanol) and **model choice**. The finding of D-017 (C-105 infeasible at the design reflux) is confirmed with a third result; the sizing stays at D-018's 3 248 kW (not changed by this run; Aspen's 8.04 MW at 2 x Rmin is an upper bound, not a design). Critical; issue #1953.
- E-102 (cold side, 453 to 625 K): 4 087 against 3 837 kW (+6.5 %), DWSIM +5.9 %: **model choice** (equation-of-state enthalpies against ideal-gas polynomials), as D-018; Aspen and DWSIM agree within 1 %. Critical (equipment list); sizing takes Aspen's 4 087 kW.
- E-101 12 492 against 12 305 kW (+1.5 %) and E-103 15 787 against 15 750 kW (+0.2 %): within the threshold.
- P-101: 22.5 against 26 kW (-13.4 %; DWSIM 23.4): **convention** (D-018: the script lumps the feed and recycle pumps from each stream's own pressure); not critical.

Open: O-11 (issue #1953, `needs:human`); the tracker is #1942.

Update (2026-12-19, D-020): C-104 is a rigorous column now; C-101, C-103 and C-105 stay shortcut columns (DWSIM's rigorous column does not converge to the specifications); the C-104 line above is replaced by D-020.

## D-020 C-104 as a rigorous column; C-101, C-103 and C-105 stay shortcut columns in DWSIM, rigorous in Aspen (D-021) (2026-12-19)

ADR 0118: the four shortcut columns of D-015 seeded rigorous ones (`cheme process rigorous-spec`). One is converted; DWSIM's rigorous column does not meet the specifications of the other three.

**C-104 (MMA/DMA), converted.** Seed: 138 stages (1.1 x Gilliland's 124.5, plus the condenser), feed stage 64 (Kirkbride), reflux ratio 4 (the shortcut's, 4.5 % above DWSIM's minimum 3.827, so the command warned; Aspen's minimum is 3.20), bottoms 101.386 kmol/h (distillate 153.908 kmol/h). With the reflux at 1.3 x DWSIM's minimum, 5, the keys (MMA in the bottoms 1e-4, DMA in the distillate 1e-4, D-017) are results. At 138/64: MMA 4.0e-11, DMA 5.0e-06 (seed's stages, reflux 4: also met). Fewer stages that still meet both: 110/51 at reflux 5 (MMA 6.0e-09, DMA 5.3e-05); 100/46 at 5 (DMA 1.3e-04), 90/42 at 5.5 (1.4e-04) and 80/37 at 6 (2.4e-04) miss, 90/42 at 6 (8.7e-05) meets. Final: **110 stages, feed stage 51, reflux ratio 5, bottoms 101.386 kmol/h**: MMA in the bottoms (S18) 6.0e-09, DMA in the distillate (S15) 5.3e-05. Duties against the shortcut run: condenser 5 784 against 4 820 kW (+20 %), reboiler 4 204 against 4 839 kW (-13 %); the shortcut's condenser leaves out the distillate's condensation (core#586). The rigorous column confirms the shortcut: DWSIM's minimum 3.83 is not limiting (5 is above it, and above Aspen's 3.20).

**C-101, C-103 and C-105 stay shortcut columns (ADR 0118's exception).** DWSIM's `DistillationColumn` does not converge, or converges to products that miss the specifications, in every set-up tried:
- **C-101** (NH3/MMA, 1.9 MPa; seed 44/11 at reflux 1, DWSIM's minimum 0.889, Aspen's 9.93; bottoms 677.289 kmol/h): 44/11 at 12.4 (1.25 x Aspen's minimum), 1 and 3; 30/8 at 6; 60/15 at 25: "Solver reached the maximum number of iterations without converging".
- **C-103** (MMA+DMA/methanol; the seed has 4 stages, 1.1 x Gilliland's 2.66 plus the condenser, reflux 1, minimum 0.329 DWSIM and 0.52 Aspen; bottoms 1 301.54 kmol/h): 12/6 at 0.68 (1.3 x Aspen's minimum), 20/10 at 1: maximum iterations; 8/4 at 0.5: mass balance of methylamine off by 1.5 %.
- **C-105** (methanol/water, 100 ppm methanol in the bottoms; seed 16/13 at 20.5, minimum 15.77 DWSIM and 94 Aspen; bottoms 1 292.47 kmol/h): converges at 16/13 at 21 (methanol in the bottoms 5.7e-04 against 5.6e-05, water in the distillate 0.072 against 0.001), 24/19 at 25 (2.3e-04 and 0.023), 30/24 at 25 (1.8e-04, 0.015), 40/31 at 22 (1.6e-04, 0.013, and the same with the bottoms flow moved by -0.12 to +0 kmol/h): the purities improve with the stages but are missed by a factor of 3 and 13; 30/24 at 30, 36/28 at 25, 40/30 at 40, 60/45 at 60, 24/19 at 120 and 16/13 at 117 do not converge. The purities are not relaxed.

These columns are the ones of D-016 to D-019 whose shortcut results differ from Aspen's (C-101 minimum reflux 0.889 against 9.93, C-105 15.77 against 94; the open item O-11, issue #1953), so the rigorous run does not settle them yet: for C-101 and C-105 neither shortcut minimum is confirmed. They stay the shortcut columns of D-015 unchanged; their ADR 0113 differences stay classified as property data and model choice (D-019). The conversion needs a solver that converges for them (or a different set-up: C-101's non-condensable ammonia suggests a partial condenser, C-105's extractive-like water/methanol pair more stages than DWSIM converges at) and the sourced binary data of O-9.

**Aspen Plus.** C-104 is a RADFRAC with the same stages, feed stage, reflux ratio and bottoms flow (`process/aspen/methylamines-1.inp`: the DSTWU block and its two design specifications replaced by the drafted RADFRAC block; C-101, C-103 and C-105 stay DSTWU; `.bkp` rebuilt; the mapping `process/simulation.aspen-plus.yaml` is unchanged: it carries no duty of C-104). The record lists one new difference: the products S16 and S17 (C-104's distillate and the stream to the splitter) are +13.2 % in flow and MMA is 0.087 lower in mole fraction. **Model choice**, a consequence of the specified bottoms flow, not of the column: the feed S14 of Aspen's RADFRAC comes from Aspen's own shortcut C-103, which carries 274.7 kmol/h against DWSIM's 255.3 (+7.6 %), with more DMA; the fixed bottoms flow of 101.386 kmol/h then sends 15.5 % of the DMA to the distillate (DMA key 1e-4 missed). The reboiler is 6 525 kW and the condenser 6 499 kW in Aspen (read from its report, no duty is mapped) against 4 204 and 5 784 kW in DWSIM for a different feed, so they do not compare. The specified bottoms flow is the reason (ADR 0118's consequence "product flows become specified inputs"); a design specification on the bottoms flow was tried (DMA in S15 to 1e-4 varying MOLE-B) and did not converge in Aspen, so the draft's RADFRAC stays. The cross-check of C-104 is settled once C-103 is rigorous in both simulators. The warnings of the model are those of D-019 (C-101 and C-105 reflux below Aspen's minimum) and, for C-104, "feed pressure lower than stage pressure" (the feed S14 is at 600 kPa(a), D-008, below the pressure of stage 51, about 625 kPa; no pump is modelled between them, as in DWSIM).

## D-021 C-101, C-103 and C-105 rigorous in Aspen RADFRAC; C-104 settled; DWSIM keeps the shortcuts (2026-12-19)

ADR 0118 and 0119: C-101, C-103 and C-105 take their rigorous designs from Aspen RADFRAC, because DWSIM's `DistillationColumn` does not converge for them or misses their purities (D-020: maximum iterations for C-101 and C-103, C-105 at 3x and 13x the purities). The DWSIM model keeps the shortcut columns of D-015 unchanged and fills the plant's streams; sizing takes the more demanding value (ADR 0113). The Aspen model (`process/aspen/methylamines-1.inp`: the three DSTWU blocks and their six design specifications replaced by RADFRAC; the mapping unchanged) carries all four columns as RADFRAC now, all with MAXOL = 200 outer iterations (the default 25 stops C-101 and C-103 before they converge). Key fractions are read from the Aspen run's report; the mapping carries none of these streams.

**C-101** (NH3/MMA, 1.9 MPa(a), total condenser; seed 44 stages, feed 11, reflux 1, bottoms 677.289 kmol/h): **50 stages, feed stage 13, reflux ratio 3**, the bottoms flow an internal specification (NH3 in the bottoms 9.9e-5, varying the bottoms between 600 and 700 kmol/h: 672.9). The seed misses both keys in Aspen (reflux 1: NH3 in the bottoms 0.076, MMA in the distillate 0.038; reflux 12.4: NH3 0.0022 at the pinned flow); with the flow specified at the NH3 key, the seed's 44 stages hold at reflux 3 but leave MMA in the distillate at 6.9e-4 (limit 1e-3) and fail at 2.5 (1.2e-3), so the stages went to 50: NH3 in the bottoms (S11) 9.9e-5 (limit 1e-4), MMA in the distillate (S10) 2.7e-4 (1e-3). Condenser 17 707 kW, reboiler 19 909 kW (shortcut: 8 976 / 11 282 kW, +97 % / +76 %). The shortcut's reflux 1 is far below what the rigorous column needs (Aspen's DSTWU minimum 9.93, DWSIM's 0.889: the rigorous column needs about 3, 2.5 misses at 44 stages, so Aspen's 9.93 is not confirmed either).

**C-103** (MMA+DMA/methanol, 600/650 kPa(a); seed 4 stages, feed 3, reflux 1, bottoms 1 301.54 kmol/h): **12 stages, feed stage 6, reflux ratio 3**, bottoms 1 301.54 kmol/h (pinned: the chain is not a loop and the keys hold with a wide margin): DMA in the bottoms (S19) 5e-16 (limit 1e-4), methanol in the distillate (S14) 1.3e-7 (1e-3). The seed (4/3, reflux 1) misses methanol in the distillate (1.3e-3), and the column does not solve below a reflux of about 2.5 at any stage count: the feed (381.8 K, 550 kPa(a), 83 % water) enters partly vaporised, so with a small reflux the stripping section's vapour goes to zero ("stages dried up", reflux 2 and below at 12 to 30 stages); 2.5 solves (reboiler 4 128 kW), 3 is the design. Condenser 6 390 kW, reboiler 4 929 kW (shortcut: 3 237 / 4 192 kW, +97 % / +17.6 %). The shortcut's condenser leaves out the distillate's condensation (core#586).

**C-104** (MMA/DMA, unchanged: 110 stages, feed 51, reflux 5; rigorous in DWSIM, D-020): with C-103 rigorous, Aspen's feed S14 now carries 157.7 kmol/h MMA and 97.6 kmol/h DMA (the shortcut's: 153.9 and 101.4), so the pinned bottoms flow of D-020 (101.386 kmol/h, which sent 15.5 % of the DMA to the distillate) is replaced by **97.595 kmol/h**: MMA in the bottoms (S18) 1.2e-10 (1e-4), DMA in the distillate (S15) 1.3e-5 (1e-4). The window is narrow (97.45 misses DMA at 9.3e-4, 97.58 at 1.1e-4, 97.60 misses MMA at 9.0e-5), and a design specification on the bottoms flow converged in Aspen's engine but not in its COM run ("failed to converge to the requested tolerance"), so the flow is pinned; it follows from C-103's, which is pinned too. Condenser 5 917 kW, reboiler 5 935 kW (DWSIM, rigorous: 5 007 / 5 041 kW, +18.2 % / +17.7 %): **model choice** (the feed is C-103's rigorous distillate in Aspen, the shortcut's in DWSIM). The products S16 and S17 now agree with DWSIM's (flow -0.9 %, MMA -1.3e-5), which settles D-020's open C-104 item.

**C-105** (methanol/water, 150/200 kPa(a), 5.6e-5 methanol in the bottoms; seed 16 stages, feed 13, reflux 20.5, bottoms 1 292.47 kmol/h): **40 stages, feed stage 31, reflux ratio 60**, the bottoms flow an internal specification (methanol in the bottoms 5.5e-5, varying the bottoms between 1 200 and 1 300 kmol/h: 1 296.07). Aspen's feed is C-103's rigorous bottoms, which holds 5.4 kmol/h of methanol and MMA against 9.1 in DWSIM's shortcut feed. Water in the distillate (S20) 5.8e-12 (limit 1e-3), methanol in the bottoms (S21) 5.5e-5 (5.6e-5). At the seed's 16 stages and reflux 20.5 the keys are missed by 9x and 64x (DWSIM's rigorous run: 3x and 13x); at 40 stages reflux 40 and 45 leave water in the distillate at 0.18, and at 60 stages reflux 50 at 0.05; reflux 60 meets both at 40 stages (and at 80), so the stages were left at 40 and the reflux raised. Condenser 3 383 kW, reboiler 2 356 kW (shortcut: 2 771 / 1 428 kW, +22 % / +65 %). DWSIM's shortcut minimum of 15.77 against Aspen's 94 (O-11, #1953) is thus decided in Aspen's favour: the rigorous column needs well above 50, not 21.

**Classification and sizing.** The differences to DWSIM's shortcuts are **model choice** (shortcut with a reflux below the rigorous requirement against stage-by-stage columns), and for C-101 and C-105 the property-data disagreement of the minimum refluxes (D-019, O-11) is resolved by the rigorous runs. Aspen warns of the feed pressure below the stage pressure for C-103 (550 against 600 kPa(a)) and C-104 (600 against 623 kPa(a)): convention, as in D-020. Sizing and costing take Aspen's duties (all four columns are above the shortcuts') and RADFRAC's stages and feed stages. The rigorous designs need an AspenTech licence to rerun; the DWSIM model alone reproduces the shortcuts.

## 4. Open inputs

- O-1 Equilibrium data: sourced equilibrium distributions over 350-450 C and N/C 1-4 (Ullmann,
  Corbin et al. full text) to fit or confirm the model (D-005).
- O-2 NH3-TMA (and TMA-MMA, TMA-DMA) azeotrope compositions at column pressure (D-007); the only literature value read is approximate and unpressured (SR-10, D-016).
- O-3 Column stages, reflux ratios, extraction water ratio, pump list (D-008, D-010).
- O-4 Catalyst: space velocity, volume, life, regeneration (D-004, LCI cut-off).
- O-5 By-products: DME, higher amines, decomposition gases and the vent they need (D-005).
- O-6 Caustic dosing amount and wastewater composition (amines, NaOH, COD) (D-008, D-014).
- O-7 Product specifications (anhydrous grades, water and other-amine limits) (D-002).
- O-8 Market prices for an economic allocation comparison (D-014).
- O-9 Binary data for a rigorous model: NH3-TMA, amine-water (VLE and the TMA-water liquid-liquid region), to replace the shortcut columns and settle D-018.
- O-10 Reflux ratios of C-102 and C-105 and the duties behind them (D-008, D-017): the published
  condenser duties Q7 and Q13 imply a reflux of about 15.6 (C-102) and about 72 (C-105), not the
  stated 3.0 and 1.5, and 1.5 is below C-105's minimum reflux in both packages of the cross-check
  (15.77 Peng-Robinson, 11.97 NRTL). Either the ratios are restated (and the duties recomputed from
  a feasible reflux) or the duties are recomputed; until then the C-102 and C-105 duties, the
  equipment-list notes and the LCI steam figures carry this caveat.
- O-11 Minimum reflux ratios of C-101 and C-105 under the three packages (D-019, issue #1953): Aspen's Peng-Robinson gives 9.93 and 94 against DWSIM's 0.889 and 15.77; which is right needs sourced binary data (O-9) and rigorous columns.

## 5. Method and dependency table

| step | status in cheme 0.8.0 | used here |
|---|---|---|
| element and mass balances of every block and step | supported | closed (cheme validate, process streams) |
| ideal-gas equilibrium reactor | supported (`reactor: equilibrium`) | R-101, agrees with the script |
| vapour-liquid equilibrium / columns of NH3-amines-methanol-water | no benchmarked package (polar / activity-coefficient benchmark) | sharp splits, ASSUMED |
| stream enthalpies, energy closure of blocks | not qualified for this system | script estimate (D-006); `balanced.energy-closure` MISS |
| DWSIM predictive simulation | needs a supported package (e.g. NRTL with sourced pairs) | run as a cross-check with Peng-Robinson (D-015); shortcut columns for C-101, C-103, C-104, C-105; C-102 (a rigorous column exists in cheme but needs stages and binary data) and R-101 (flash specification error) excluded; `predictive` level still fails |
| aqueous speciation (amines are weak bases) | electrolyte support limited to NaCl | not needed at this stage (no pH-dependent step modelled) |

## 6. Recommended next stage

1. Source O-1 and O-2 (Ullmann, the Corbin review full text) and refit the equilibrium (approach or
   formation data) to the published distributions; rerun scripts/mass_balance.py.
2. Heat integration (feed vaporisation against the effluent condenser and C-101): pinch targets,
   then update the LCI steam figures.
3. Method selection for the separation (NRTL/UNIQUAC with sourced binary pairs for NH3, MMA, DMA,
   TMA, methanol, water; `cheme process phase`), then shortcut or rigorous columns in DWSIM once a
   package is supported.
4. The consolidated registry PR (D-013), then map the backgrounds (methanol-1 and ammonia-1
   datasets, steam, power, cooling water, wastewater treatment).
Acceptance checks: equilibrium within the sourced data's spread; balances closed (cheme validate
0 errors); LCI mass balance closed; every gap described.
