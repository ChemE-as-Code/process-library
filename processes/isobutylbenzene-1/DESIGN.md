# Design decisions

Isobutylbenzene (IBB, 2-methylpropylbenzene) from toluene and propylene by side-chain
alkylation, library issue ChemE-as-Code/process-library#1736. Concept stage: route and boundary,
design basis, a PFD solved by DWSIM, a closed mass balance, preliminary gate-to-gate LCI. One
entry per decision: what was decided, why, what was rejected, what it assumes. The numbers live
in the YAML files (`process/*.yaml`, `lca/lca.yaml`) and the simulation run
(`process/simulation-run.json`); this file keeps the reasons. Run of 2026-12-16
(cheme-as-code 1.17.0, DWSIM 9.0.5).

**Clean-room build.** Everything here comes from open sources: patents read on Google Patents,
PubChem and the open `chemicals`/`thermo` packages. No licensed encyclopedia chapter was read.
Facts are restated in our own words; no table, figure or text is copied.

## Source register

| id | source | locator | read | used for |
|---|---|---|---|---|
| SRC-1 | US 4,952,546 A (1990), catalyst system for selective alkylation of toluene, https://patents.google.com/patent/US4952546A/en | description, Tables 1 and 2 | full text (Google Patents) | metallic sodium (about 5 % of the carrier mass) dispersed on potassium carbonate, promoters (CeO2, Dy2O3, Fe2O3, B2O3, 1-5 wt%); 100-200 C (140-160 C preferred), 10-100 bar (40-70 bar preferred), semi-batch at constant propylene pressure; example at 164 C, 43 falling to 26 bar, propylene/toluene 1.19 mol/mol, 19 h; high pressure and olefin excess favour the propylene dimer; selectivities in its tables: isobutylbenzene 70-76 %, 4-methyl-1-pentene 4-7 %, n-butylbenzene 7-9 % (the basis of the selectivity is not stated); activity 4.1-7.5 kg isobutylbenzene per kg catalyst, 7.5 for 5 wt% Dy2O3 in the steel reactor (D-004, D-005, D-006) |
| SRC-2 | US 3,291,847 A (1966), Phillips Petroleum, catalytic alkylation of alkyl-substituted aromatics with monoolefins, https://patents.google.com/patent/US3291847A/en | description, examples | full text (Google Patents, OCR partly garbled) | potassium or sodium-potassium alloy with graphite on soda ash; 100-300 C (150-250 C preferred), pressure enough to keep the aromatic liquid (about 250-600 psig), examples at 350 F (177 C) and 450 psig; an olefin deficiency preferred; batch autoclave or fixed bed; no air, oxygen or moisture; for toluene and propylene 61.8 mol% isobutylbenzene on toluene, n-butylbenzene 12.3 mol% and 2-methylindane 1.1 mol% of the toluene products, heavies 1.5 mol%, hexenes 10.8 wt% of the isobutylbenzene; work-up: cool, vent, filter off the catalyst, quench with methanol or isopropanol, fractionally distil, recycle unreacted aromatic or olefin (D-005, D-006, D-008) |
| SRC-3 | US 2,995,610 A (1961), Standard Oil Company, isobutylbenzene preparation, https://patents.google.com/patent/US2995610A/en | search summary only | not read in full | sodium or potassium on activated carbon at 140-300 C (150-190 C preferred), toluene with propylene; confirms the route's age and that the product is mostly isobutylbenzene next to butylbenzenes; no number used |
| SRC-4 | US 12,312,290 B2 (2025), Mangalore Refinery and Petrochemicals, isobutylbenzene by alkali metal on nano-carbonate catalysts, https://patents.google.com/patent/US12312290B2/en | description, Table 5 and examples | full text (Google Patents) | 130-190 C; fresh 15 % Na on K2CO3 49 % toluene conversion at 86 % selectivity, reused three times without pretreatment 19 % to 10 % conversion: supports the single use of the catalyst in D-006 |
| SRC-5 | PubChem (NCBI) | CIDs 10870, 7705, 12724, 1140, 8252 | identifiers | registry entries n-butylbenzene and 4-methyl-1-pentene (chemicals/chemicals.yaml) |
| SRC-6 | `chemicals` 1.5.2 and `thermo` 0.6.1 (Caleb Bell and contributors), through `cheme chemistry thermo` | formation enthalpies, ideal-gas heat capacities, critical constants, boiling points | used | materials.yaml; heats of reaction (reactions.yaml) |

## D-001 Route and boundary (2026-12-16)
Decision: the liquid-phase side-chain alkylation of toluene with propylene over metallic sodium
(or potassium) dispersed on potassium carbonate, the route of the open patents SRC-1 to SRC-3
and the one the issue names. The boundary is the reaction, the catalyst separation (outside the
flowsheet), the three columns and the product cooler; the feeds are toluene (btx-1) and propylene
(propylene-pdh-1); the product is liquid isobutylbenzene for ibuprofen-1.
Reason: isobutylbenzene is made industrially for ibuprofen by this alkylation (the issue and the
patents name it); the alternative to the alkali-metal catalysis is the Friedel-Crafts route that
gives the tert-butyl and sec-butyl isomers, not the iso product, so the side-chain route is the
selective one. The library has producers for both feeds.
Rejected: Friedel-Crafts alkylation (wrong isomers); the isobutylene or isobutanol routes
(no open source read); a solid fixed-bed catalyst with continuous metal make-up (SRC-2 mentions
it but gives no data).
Assumptions: the plant takes dry toluene and propylene free of water, oxygen and CO2 (the metal
reacts with them); their drying is outside the boundary (D-003).

## D-002 Capacity and product (2026-12-16)
Decision: 5 kt/a of liquid isobutylbenzene, 8000 h/a: a target of 625 kg/h, delivered at
637.7 kg/h by the solved flowsheet (5.1 kt/a). Product 99.76 wt% isobutylbenzene, 0.20 wt%
n-butylbenzene and 0.04 wt% toluene (stream S20), 40 C. ASSUMED.
Reason: the only library consumer is ibuprofen-1 (3500 t/a, 0.967 kg of isobutylbenzene per kg,
3.4 kt/a); 5 kt/a covers it with a margin for a second use. The purity is ASSUMED to be what
an acylation feed needs; the n-butylbenzene isomer would acylate too and end in the ibuprofen
as an impurity, which is why the isomer column is in the flowsheet (D-008).
Rejected: a world-scale merchant plant; no open capacity figure was read.

## D-003 Feeds and their producers (2026-12-16)
- Toluene, taken as pure and dry, 25 C, 300 kPa(a) (S1): btx-1 (99.88 wt%).
- Propylene, taken as pure, liquid at 25 C and 1500 kPa(a) (S5): the polymer-grade propylene
  of propylene-pdh-1; its propane and the water and oxygen limits are not modelled.
- Catalyst: see D-006.
All ASSUMED. The drying of toluene and propylene (molecular sieves) and the removal of oxygen
and CO2 are outside the boundary and not counted in the LCI (I-03).

## D-004 Reaction conditions R-101 (2026-12-16)
Decision: a stirred slurry reactor, liquid full, 150 C, 5000 kPa(a), toluene/propylene 2.0
mol/mol at the reactor inlet, cooled by jacket and coils to cooling water. A conversion
reactor in the model, outlet temperature fixed at 150 C, 100 kPa pressure drop.
Reason: SRC-1 states 100-200 C (140-160 C preferred) and 10-100 bar (40-70 bar preferred) and
notes that a higher olefin share favours the propylene dimer; SRC-2 prefers an olefin
deficiency; 2.0 mol/mol is the lower edge of SRC-1's broad ratio range (olefin/aromatic 0.5) and
inside SRC-2's. 50 bar keeps the mixture liquid (propylene is near and above its critical
temperature, 91 C, and dissolves in the toluene; the model's reactor shows no vapour phase).
Heat: the reaction heat is 144 kW (Q5), 0.81 MJ per kg of product, to cooling water; the
adiabatic temperature rise would be about 180 K, so the reactor must be cooled.
Rejected: a fixed bed (no data); steam raising from the reaction heat (150 C gives only low
pressure steam for 144 kW; an open item, I-05).
Assumptions: 150 C, 5000 kPa(a), the ratio 2.0, the pressure drops (100 kPa per exchanger side
and for the reactor), the slurry reactor type, the heat sink.

## D-005 Reactions and conversions (2026-12-16)
Decision: three reactions keyed on propylene (process/reactions.yaml): toluene + propylene to
isobutylbenzene (ALK), to n-butylbenzene (NBB) and 2 propylene to a hexene (DIM, lumped as
4-methyl-1-pentene). Per pass 99 % of the propylene converts (0.7227 to isobutylbenzene, 0.0792
to n-butylbenzene, 0.1881 to the dimer); toluene conversion 40 %.
Reason: the selectivity split follows SRC-1 Table 1 (isobutylbenzene 73 %, n-butylbenzene 8 %)
and takes 19 % for the dimers: SRC-1 names 4-methyl-1-pentene at 4-7 %, SRC-2 reports hexenes
at 10.8 wt% of the isobutylbenzene, which is about 23 % of the propylene; the other hexene
isomers are lumped with 4-methyl-1-pentene. The patents give selectivities without stating a
basis; they are taken per mol of propylene converted. The 99 % per-pass conversion is the
design intent of a batch run to the end of the propylene feed (SRC-1: 19 h, pressure falling from
43 to 26 bar) and of an olefin-deficient feed (SRC-2); it also keeps the unconverted propylene
at a trace (D-007).
Result: 4.75 kmol/h isobutylbenzene, 0.52 kmol/h n-butylbenzene, 0.62 kmol/h dimer; the plant's
molar yield on propylene is 72 %, on toluene 90 % (isobutylbenzene per toluene converted
90.1 %, per fresh toluene fed 89.8 %; the loss to the dimers and the by-product streams not
counted).
Assumptions: all splits; the 0.99 conversion; no 2-methylindane, no heavy alkylates
(SRC-2's 1.1 and 1.5 mol% are not carried); no catalyst deactivation inside the pass. Heats of
reaction from the ideal-gas formation enthalpies (-92.7 MJ/kmol for the main reaction).

## D-006 Catalyst (2026-12-16)
Decision: metallic sodium (about 5 wt%) on potassium carbonate with a Dy2O3 promoter, used once:
0.133 kg per kg of isobutylbenzene (7.5 kg of product per kg of catalyst, SRC-1 Table 1 run 2),
85 kg/h, 680 t/a. It is a solid slurried in R-101; after the reactor it is filtered off, quenched
with an alcohol (SRC-2) and sent to hazardous-waste deposit. The filter, the quench and the
catalyst make-up are outside the flowsheet and the DWSIM model (no alkali-metal compound
together with water in the route, and no solids). The catalyst appears in lca/lca.yaml as a
consumable (680 t/a, a gap in the background) with its disposal, so the LCI mass balance closes.
Reason: SRC-1's activities are batch figures of a 19 h run; a continuous reactor with a long
catalyst life would use much less; SRC-4 shows the reused catalyst losing most of its
conversion in three runs, so a once-through charge is the conservative concept figure.
Rejected: catalyst regeneration or sodium make-up (no open data); an in-flowsheet filter (a
component separator with no catalyst component would do nothing).
Assumptions: the activity (7.5 kg/kg, a batch figure used for a continuous plant), once-through
use, the 5 wt% sodium, the disposal route, no organic carried out in the cake (the cake's
liquid retention is not modelled).

## D-007 Feed preparation, the toluene loop and the let-down (2026-12-16)
Decision: toluene (fresh plus recycle) is pumped to 5300 kPa(a) (P-101), propylene to the same
pressure (P-102), the two mixed and heated against the reactor effluent to 135 C (E-101, 79 kW)
and by MP steam to 150 C (E-102, 14 kW). The effluent is cooled by the feed and then by cooling
water to 40 C (E-103), let down to 250 kPa(a) (VL-101) and sent to C-201. The unconverted
propylene (0.07 kmol/h, 2.9 kg/h, 0.5 mol% of the effluent) stays dissolved in the liquid at
250 kPa(a) and 40 C and leaves with the hexene light ends; no off-gas flash is used.
The toluene loop is closed by hand: the drum M-101 is excluded from DWSIM, the drum outflow S3
(1211.4 kg/h, toluene/propylene 2 mol/mol, composition the fresh toluene plus the recycle) is
assumed and DWSIM computes the recycle S17/S2; the fresh toluene S1 (486.2 kg/h) is the value at
which S1 + S2 = S3 (the fixed point, found by iterating, as cumene-1 does for its benzene loop;
the check is the M101 balance).
Reason: a torn loop with a fresh feed that does not equal the consumption has no steady state;
the plant sets it by the drum level. A first trial at 95 % propylene conversion left 2.3 mol% of
propylene in the effluent, which a total condenser could not condense with cooling water at the
200 kPa(a) of C-201 (distillate bubble point 272 K) and which a flash at 250 kPa(a) did not
remove either (the propylene stays dissolved, as its partial pressure in the model is below the
total); the conversion of D-005 removes the problem.
Assumptions: the pressures and pressure drops, the 135 C and 150 C feed temperatures, the pump
efficiency 0.65 and drive 0.95, the pure-propylene feed; the recycle's traces of isobutylbenzene
(0.12 mol%) and dimer (0.10 mol%) re-enter the reactor and are unchanged there.

## D-008 Columns (2026-12-16)
Decision: three shortcut columns (Fenske-Underwood-Gilliland, DWSIM), all reboiled with MP steam:
- C-201 light ends, 200/220 kPa(a): 4-methyl-1-pentene to 0.1 mol% in the bottoms, toluene 0.5
  mol% in the distillate (the hexenes with the last propylene, 55 kg/h, 94 wt% dimer,
  5 wt% propylene, 0.6 wt% toluene), reflux 0.5 (the floor; the DWSIM minimum is 0.24);
- C-202 toluene, 40/55 kPa(a) (vacuum so that the isobutylbenzene bottoms, 424 K, stay below
  MP steam): 0.05 mol% toluene in the bottoms, 0.2 mol% isobutylbenzene in the recycle toluene,
  reflux 0.61 (1.25 x the DWSIM minimum 0.486); the distillate (99.6 mol% toluene) is pumped to the drum;
- C-203 isomer, 30/40 kPa(a): 2 mol% isobutylbenzene in the n-butylbenzene bottoms (70 kg/h,
  98 wt% n-butylbenzene), 0.2 mol% n-butylbenzene in the product, reflux 4.5 (1.3 x the minimum
  3.47), about 70 theoretical stages by the shortcut estimate.
Reason: the boiling points of toluene (384 K), isobutylbenzene (445.9 K) and n-butylbenzene
(456.5 K) set the order; the two isomers differ by 10.6 K, so the isomer column is the
expensive one (0.3 MW reboiler, 60 % of the plant's steam); SRC-2 separates by fractional
distillation. The reflux ratios are 1.25 (C-202) to 1.3 (C-203) times the minimum found by DWSIM, except C-201.
Rejected: crystallisation or adsorption for the isomers (no data); a toluene purge (the traces
of the recycle are small).
Assumptions: every key specification and reflux ratio (ASSUMED); no azeotropes; the vacuum levels.
Known weak spots: the shortcut column does not close the outlet mole fractions to 1e-6 (sums
within 1e-4: `cheme process simulate` warns `cheme.process-composition-sum` and `cheme validate`
warns `pydexpi_composition_fractions` on the BFD/PFD export; all 12 validate warnings are
composition-fraction warnings (8 in the PFD, 4 repeated in the BFD, over 8 distinct streams:
S2 and S15-S21)).

## D-009 Heat integration (2026-12-16)
Decision: one process/process exchanger E-101 (feed against effluent, 79 kW) and no other
integration; the column condensers and the reactor heat go to cooling water.
Reason: concept stage; the hot side (150 C effluent, 144 kW of reaction heat) leaves a low-grade
heat source for LP steam or for the toluene column's reboiler, an open item (I-05).
Rejected: pinch analysis (not run).

## D-010 Utilities and machines (2026-12-16)
Cooling water 25/35 C, MP steam 1000 kPa(a) (453.0 K), electric drives, pump efficiency 0.65 and
drive 0.95 (all ASSUMED, the levels of the other library concept plants). Totals per kg of
product: MP steam 0.785 kWh (the trim heater 0.022, the three reboilers 0.763), cooling water
0.975 kWh removed, power 0.0067 kWh.
Known check: the C-201 condenser sits at about 315 K against cooling water returning at 308 K; the
approach is small and the column pressure or the condenser temperature would be raised in a
design.

## D-011 DWSIM as primary simulator (2026-12-16)
Decision: the flowsheet is solved by DWSIM 9.0.5 through `cheme process simulate` (ADR 0110),
Peng-Robinson as the property package. method_selection: nonpolar hydrocarbons, no electrolyte
or pseudocomponents, no liquid-liquid split, 53 bar(a), interaction parameters not checked.
Scope: all steps but the toluene drum M-101 (excluded: the loop is closed by hand, D-007). One
tear stream (S10, the reactor effluent, for the feed/effluent exchanger E-101) with a guess from the hand balance.
The reactor is a conversion reactor with a liquid outlet and an empty vapour outlet (S11) that
checks that it stays liquid. Outside the model: the catalyst, its filtration and quench (solids,
alkali metal) (D-006).
Package limits (ADR 0113): the selection tree recommends an activity-coefficient model or
Peng-Robinson for nonpolar hydrocarbons, so none is substituted; but core's simulation benchmarks
cover N2/O2/Ar and ethanol-water only, so the results for this mixture are a concept balance,
not a validated model. Known weak spots: the solubility of propylene in toluene at 40-150 C
and 50 bar (supercritical propylene, no fitted interaction parameters), the 10.6 K
isobutyl/n-butylbenzene separation of the shortcut column, and DWSIM's formation enthalpies of
toluene and propylene (50170 and 20230 kJ/kmol) against the declared ATcT values (50410 and
20370): a warning `sim-formation-data`, 2.6 kW of 144 kW (1.8 %), recorded here and not edited
(both are ATcT-class data; the design rests on the declared values for the reaction heat in
reactions.yaml, the simulation on DWSIM's).
Result: converged (feed/effluent recycle, 0 failed units); plant energy closure 0.001 kW, reactor
closure 8e-6 kW; the mass balance 762.8 kg/h in and out (feeds 486.2 and 276.6; products 637.7,
70.0 and 55.1); the M101 balance within tolerance.
Comparison with the library's Tier-0 estimate (lci/open/chemicals-feeds-c1.yaml, entry
isobutylbenzene-toluene-propylene-alkylation, shared entry `isobutylbenzene` of lci/mappings.yaml).
The estimate's 0.686 kg toluene and 0.314 kg propylene per kg are exactly the stoichiometric
requirement (92.138 / 134.218 = 0.6865 and 42.08 / 134.218 = 0.3135): it is a yield-free
proxy that assumes 100 % selectivity and no by-products (its own note says so), plus 0.2 kWh
electricity and 0.8 kWh steam heat per kg, and no catalyst. This design needs 0.762 kg toluene
and 0.434 kg propylene per kg, that is a toluene utilisation of about 90 % (0.6865 / 0.762, on the product-stream mass; 90.1 % per toluene converted and 89.8 % per fresh toluene by mole, as in D-005) and a
propylene utilisation of 72.3 % (0.3135 / 0.434), which is what the 73/8/19 selectivity split of
D-005 gives. The by-product sinks, in mol/h of propylene units per 6.574 kmol/h fed: the product stream
4.750 (72.2 %: isobutylbenzene 4.740 and n-butylbenzene 0.010); n-butylbenzene-rich heavy ends 0.522 (7.9 %, of which 0.011 is
isobutylbenzene lost in C-203); the hexene light ends 1.302 (19.8 %: the dimers and 0.07 kmol/h
of unconverted propylene). The same sinks take the toluene: 0.522 kmol/h (9.9 %) to the heavy
ends, 0.003 kmol/h to the hexene stream. The rise over the proxy is therefore the
by-product formation, not an unexplained disagreement; the energy figures differ too (steam
0.785 against 0.8 kWh/kg, close; power 0.0067 against 0.2 kWh/kg because this flowsheet has
pumps only and no compressor) and the catalyst (0.133 kg/kg) is new.

## D-012 LCI (2026-12-16)
Decision: `cheme assess lca --write` per kg of isobutylbenzene (functional unit S20), gate to
gate. The n-butylbenzene-rich ends and the hexene light ends are wastes burnt with heat recovery
(the energy-recovery cut-off exclusion), not co-products: the first could be sold as a solvent, in
which case mass allocation (9.9 % of the output mass) would apply and I-06 records it. The
catalyst is a consumable (680 t/a) with its disposal to hazardous-waste deposit and is a gap in
the background (sodium dispersed on potassium carbonate; no ADR 0039 proxy in the shared
background). The toluene, propylene, power, cooling water and steam link through
lca/mappings.yaml and the shared lci/mappings.yaml in the Atlas build.
Assumptions: the energy-recovery route of both organic streams, the disposal route of the
catalyst, no emissions from the drying and quench steps, no fugitive losses (I-04).

## D-013 Link to ibuprofen-1 (2026-12-16)
ibuprofen-1 takes `isobutylbenzene` (registry slug, formula C10H14, CAS 538-93-2) as its feed
`feed:IBBF`, 0.967 kg per kg of ibuprofen, and today links it to the shared lci/mappings.yaml
entry `isobutylbenzene`, an open Tier-0 estimate by this same route. This process carries the same
slug and product key family (`product:IBBP`) and the same name "Isobutylbenzene". It is not
edited into ibuprofen-1 here; relinking `feed:IBBF` to `processes/isobutylbenzene-1/lca/dataset.yaml`
(`product:IBBP`) in lca/mappings.yaml of ibuprofen-1, or replacing the shared entry, is a
library-level change for the reviewer (I-01).
The 5 kt/a plant covers ibuprofen-1's 3.4 kt/a. The n-butylbenzene isomer (0.2 wt% of the product)
is not modelled in ibuprofen-1.

## D-014 Hazards (2026-12-16)
Metallic sodium on carbonate is water-reactive and pyrophoric in air (the catalyst is handled
under nitrogen, and quenched with an alcohol, SRC-2); propylene at 50 bar and 150 C with toluene
is a flammable liquid system above its critical temperature in the vapour space; the reactor
needs relief and a dry, oxygen-free feed. No HAZOP or relief study at the concept stage; the
equipment list records the service. Not a safety assessment.

## D-015 The Aspen Plus cross-check (2026-12-23)
An Aspen Plus V14 model of the DWSIM flowsheet (`process/aspen/isobutylbenzene-1.inp`, `.bkp`, mapping `process/simulation.aspen-plus.yaml`, record `process/simulation-run.aspen-plus.json` and `.md`; ADR 0109, 0110) was drafted by `cheme process aspen-input`. Two hand changes:
- **Aliases** the draft cannot choose (shared formulas): isobutylbenzene `C10H14-2`, n-butylbenzene `C10H14-1`, 4-methyl-1-pentene `C6H12-D3`, each checked by the name Aspen's databank prints for it.
- **C-201's reflux.** The case's 0.5 lies below Aspen's Underwood minimum, 0.687 (DWSIM's is 0.24, D-008), so DSTWU refused it. The model takes D-008's rule instead, 1.3 times its own minimum (`RR=-1.3`, 0.89).

Peng-Robinson (PENG-ROB) as in DWSIM, R-101 an RSTOIC with the conversions in parallel on the inlet (as `process/reactions.yaml` defines them). Converged with no error or warning. Of 145 values, every flow agrees within 0.1 %, every temperature within 1.6 K, every mole fraction within 1e-4, and every duty within 5 % but one:
- **C-201's condenser (Q8), model choice:** 9.7 against 8.6 kW (+12.6 %), from the higher reflux above; the reboiler (Q7) is +2.6 %. The minimum reflux of the hexene/toluene split differs by a factor of almost 3 between the two Underwood calculations; the cause was not traced. Not critical (below 10 kW); C-201's condenser is sized for 9.7 kW.

## D-016 The catalyst by a screening proxy (2026-12-24)
Decision: `consumable:alkylation-catalyst` links the shared screening proxy
`sodium-potassium-carbonate-catalyst`, per kg of catalyst: 0.05 kg of sodium (rock salt and
electrolysis power) and 0.95 kg of potassium carbonate (potassium hydroxide, carbon dioxide, steam
heat, power). This supersedes the gap of D-012; the disposal link is unchanged.
Reason: 0.133 kg of catalyst per kg of product is too much to leave uncounted, and both
components have open estimates in the library.
Assumptions: 10 kWh per kg of sodium and the carbonate's energy have no source; the electrolysis is
charged to the sodium alone, its chlorine takes no share. Not counted: the Dy2O3 promoter (its mass
counts as carrier; a rare earth, so the omission may matter), calcination, dispersion, inert gas.
The result scales with the ASSUMED once-through use (D-006), its largest uncertainty.

## Open items for the reviewer
- I-01 Recommendation, to be decided and merged on its own (a decision record and a PR, as it
  changes the published footprint of ibuprofen-1; not done here): link ibuprofen-1's
  `feed:IBBF` in processes/ibuprofen-1/lca/mappings.yaml to
  `{dataset: {path: processes/isobutylbenzene-1/lca/dataset.yaml, product: "product:IBBP"}}`
  (or replace the shared `isobutylbenzene` entry of lci/mappings.yaml by it). Expected direction:
  ibuprofen-1's footprint rises, because the real route consumes 11 % more toluene and 38 % more
  propylene per kg than the yield-free proxy (D-011) and adds the catalyst, partly offset by the
  lower electricity (0.0067 against 0.2 kWh/kg); the net sign has to be read from the rebuilt
  LCI. coverage.yaml and benchmarks/aromatics.yaml were extended here (rank 187; two KPIs
  recorded as no_open_reference).
- I-02 The selectivities are per propylene by assumption; the patents do not state the basis.
  The per-pass 99 % propylene conversion, the 19 % dimer share and the catalyst activity
  (a batch figure) are the largest uncertainties, together with the catalyst loss.
  Adverse datapoint: the SRC-2 run behind the 61.8 mol% isobutylbenzene on toluene also
  states, in the same sentence of its text, a yield of 39.1 mol% on the propylene charged. The
  patent charged propylene in excess (about 12.6-13.3 mol against 8.3 mol toluene, from its table,
  OCR partly garbled), which explains the low propylene basis (0.618 x 8.3 / 12.6-13.3 is
  0.39-0.41), so it is not like for like with the olefin-deficient design (toluene/propylene
  2 mol/mol, 73 % of the converted propylene). The sentence was read from the patent text; the
  mapping of the run to a column of its garbled table is unresolved, and the 39.1 % is not used
  in the model. It is the lowest propylene-basis figure found and needs a clean copy of the
  patent table to settle.
- I-03 Drying and purification of toluene and propylene, and the oxygen, water and CO2 limits of
  the metal catalyst are outside the boundary.
- I-04 Fugitive emissions, start-up releases and the nitrogen blanket are not estimated.
- I-05 Reactor heat (144 kW at 150 C) and the 0.3 MW isomer column: heat integration or a heat
  pump not studied.
- I-06 Whether the n-butylbenzene ends are sold (co-product) or burnt; a sale would need an
  allocation decision.
- I-07 The property package is unvalidated for propylene in toluene at 50 bar; a check against
  the pressure drop of SRC-1's run (43 to 26 bar) or a measured solubility would settle it.
