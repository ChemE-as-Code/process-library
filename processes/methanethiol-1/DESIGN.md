# Design decisions

Methyl mercaptan (methanethiol) from methanol and hydrogen sulfide, library issue
ChemE-as-Code/process-library#1700. Concept stage: route and boundary, design basis, a PFD
solved by DWSIM, closed mass and element balances, preliminary gate-to-gate LCI. One entry per
decision: what was decided, why, what was rejected, what it assumes. The numbers live in the
YAML files (`process/*.yaml`, `lca/lca.yaml`) and the simulation run
(`process/simulation-run.json`); this file keeps the reasons. Run of 2026-12-12
(cheme-as-code 1.17.0, DWSIM 9.0.5).

**Clean-room build.** Everything here comes from open sources: patents read on Google Patents,
PubChem and the open `chemicals`/`thermo` packages. The encyclopedia chapters on thiols
(Ullmann's, Kirk-Othmer; licensed) were not read and nothing in this folder is taken from them.
Facts are restated in our own words; no table, figure or text is copied.

## Source register

| id | source | locator | read | used for |
|---|---|---|---|---|
| SRC-1 | Degussa AG, US 5,866,721 A (1999), separation of the reaction gas of methyl mercaptan synthesis, https://patents.google.com/patent/US5866721A/en | description and example | full text (Google Patents) | feed 1.8 mol H2S per mol methanol over 25 wt% caesium tungstate on alumina at about 10 bar and 360 C; reaction gas at 340-360 C and 6-12 bar, in its example about 39 wt% mercaptan, 34 % H2S, 15 % water, 5 % methanol, 2.7 % DME, 1.6 % DMS and 2.5 % inert gases; condensation in two stages (about 60 C, then about 25 C with water at about 5 C); the H2S-rich gas recycled; dissolved H2S stripped in a column at about 8 bar with a partial condenser at about 25 C that keeps the mercaptan below 10 vol% overhead; mercaptan distilled (about 98 wt%); methanol/water column at 1 bar; DMS about 2 % of the mercaptan; make-up H2S compressed from about 6 to 11 bar |
| SRC-2 | Degussa AG, US 5,852,219 A (1998), caesium tungstate on alumina catalysts for methyl mercaptan, https://patents.google.com/patent/US5852219A/en | description, examples | full text (Google Patents) | 15-40 wt% Cs2WO4 on alumina; background ranges 300-500 C and 1-25 bar; tests at 9 bar, H2S/methanol 1.5 mol/mol, GHSV 1280 per hour: 87-92 % selectivity at the temperature of 90 % conversion (about 345-353 C); DMS, DME and inert gases as by-products |
| SRC-3 | Evonik Degussa GmbH, US 8,022,254 B2 (2011), catalyst for methyl mercaptan synthesis, https://patents.google.com/patent/US8022254B2/en | Table 1, Example 5 | table and examples (Google Patents) | 320 C, 9 bar, GHSV 1300 per hour, H2S/methanol 1.9 kg/kg (about 1.8 mol/mol): 95.0 % methanol conversion, 93.7 % selectivity to the mercaptan (D-005) |
| SRC-4 | Degussa AG, US 7,569,731 B2 (2009), methyl mercaptan from carbon oxides and H2S, https://patents.google.com/patent/US7569731B2/en | description, tables | partly read | COS and CO2 occur in mercaptan synthesis gas over such catalysts (D-005, COSF); no number used |
| SRC-5 | Novus International, US 10,577,314 B2 (2020), https://patents.google.com/patent/US10577314B2/en | description | partly read | recycled dimethyl ether reacts with H2S to the mercaptan (D-005, DMET); no number used |
| SRC-6 | Evonik Degussa GmbH, US 8,021,624 B2 (2011), hydrogen sulfide from hydrogen and molten sulfur, https://patents.google.com/patent/US8021624B2/en | description | description (Google Patents) | hydrogen through molten sulfur at 300-450 C (preferably 350-360 C) and 0.5-10 bar, CoMo catalyst; exothermic, the heat evaporates sulfur; the product gas is cooled and the excess sulfur condensed back; a substantially complete reaction of the hydrogen, no conversion figure (D-004) |
| SRC-7 | PubChem (NCBI), PUG REST and PUG View | CIDs 878 (methanethiol), 402 (H2S), 887 (methanol), 1068 (DMS), 8254 (DME), 10039 (COS) | queried 2026-12-12 | formulas, InChIKeys, ChEBI ids (registry entries); GHS classes as aggregated from ECHA C&L notifications (D-016) |
| SRC-8 | `chemicals` 1.5.2 and `thermo` 0.6.1 (Caleb Bell and contributors), through `cheme chemistry thermo` and their Python API | ideal-gas formation enthalpies and entropies (ATcT, CRC), ideal-gas heat capacities (TRC fits), critical constants, boiling and melting points, liquid sulfur heat capacity | used | materials.yaml; heats of reaction; the dew point check of D-008 (`scripts/check_stripper_dew_point.py`) |
| SRC-9 | Ullmann's Encyclopedia and Kirk-Othmer, chapters on thiols and sulfur compounds | - | **not read** (licensed; clean-room build) | the issue's pointers only |

## D-001 Route and boundary (2026-12-12)
Decision: the gas-phase reaction of methanol with excess hydrogen sulfide over an alkali-promoted
tungstate on alumina (caesium tungstate, SRC-1 to SRC-3), the commercial route the issue names.
**The H2S is made inside the boundary** from hydrogen and molten sulfur (SRC-6), and the feeds
are molten sulfur, hydrogen and methanol.
Reason: an integrated mercaptan plant (as at the methionine sites) makes its H2S on purpose from
sulfur and hydrogen, because it needs about 0.7 kg pure H2S per kg of mercaptan; refinery or
gas-plant acid gas is impure (CO2, hydrocarbons, water) and is the feed of the Claus unit, not
of this synthesis. With the H2S step inside, the feeds link library producers that exist:
sulfur-recovery-1 (molten sulfur), hydrogen-1 (PSA hydrogen) and methanol-1. The library has
no producer of pure H2S as a product (sulfur-recovery-1 and natural-gas-processing-1 take acid
gas as a residue, hydrotreating-1 sends it to sulfur recovery).
Rejected: H2S as a boundary feed (no library producer of pure H2S; a gap for the largest feed);
acid gas from natural-gas-processing-1 (an impure residue, and it is the Claus feed); the CO/H2S
route of SRC-4 (not commercial at scale).
Assumptions: the site has a sulfur recovery unit that takes the loop purge (D-007) and a
hydrogen supply.

## D-002 Capacity and product (2026-12-12)
Decision: 50 kt/a of liquid methyl mercaptan, 8000 h/a: a target of 6.25 t/h, delivered at
6261 kg/h by the solved flowsheet. Product about 99.8 wt% mercaptan with traces of DMS, H2S, DME
and COS, at 400 kPa(a) and 40 C (stream S24). ASSUMED.
Reason: the main use of methyl mercaptan is methionine; dl-methionine-1 takes 0.327 kg per kg of
methionine, 49 kt/a for its 150 kt/a, so one plant of this size feeds it. The purity is above
SRC-1's distilled product (about 98 wt% with 1.5 wt% DME): here the DME stays in the gas loop
and the shortcut column sends little of it to the product.
Rejected: a world-scale merchant plant; no open capacity figure was read.

## D-003 Feeds and their producers (2026-12-12)
- Molten sulfur, taken as pure S, 140 C, pumped into the melt at 700 kPa(a) (S1): the product of
  sulfur-recovery-1.
- Hydrogen, taken as pure, 40 C, 700 kPa(a) (S2): the PSA hydrogen of hydrogen-1.
- Methanol, taken as pure Grade AA, 25 C, 300 kPa(a) (S7): the product of methanol-1.
All ASSUMED; the impurities of the real feeds (dissolved H2S in the sulfur, traces in the
hydrogen, water in the methanol) are not modelled.

## D-004 H2S generator R-101 (2026-12-12)
Decision: hydrogen bubbled through molten sulfur over a CoMo catalyst (SRC-6), modelled as a
conversion step (reaction HS) with all the sulfur fed converted and hydrogen 0.2 % above it;
outlet at 650 kPa(a) and 140 C after the excess sulfur has been condensed back (S3, about
99.8 mol% H2S). The heat of reaction (-20.6 MJ/kmol H2S from the gas-phase formation enthalpy,
SRC-8; the heat of fusion of the molten feed not counted) goes to cooling water (Q1, 0.79 MW).
Reason: SRC-6 describes the step and its conditions but gives no conversion figure; complete
conversion of the hydrogen with excess sulfur held in the melt is its aim. Molten sulfur is
outside every property package of the DWSIM route, so R-101 is solved by `cheme process
propagate` and excluded from the simulation (`exclude: [R101]`, D-011).
Rejected: steam raising from the reaction heat (SRC-6 uses it to evaporate sulfur instead; at
the concept stage the duty is sent to cooling water, conservative).
Assumptions: the pressure (650 kPa(a)) inside SRC-6's 0.5-10 bar but above its preferred
1.1-1.4 bar, so that the H2S compressor K-101 needs one stage; the 0.2 % hydrogen excess; the
outlet temperature; the cooling-water duty.

## D-005 Thiolation chemistry R-201 (2026-12-12)
Decision: a conversion reactor with four reactions keyed on methanol and two on the recycled
by-products (process/reactions.yaml):
- per pass 95 % of the methanol converts, 93.7 % of it to the mercaptan (MT, 0.890 of the inlet
  methanol): SRC-3 Example 5 (320 C, 9 bar, about 1.8 mol/mol), the best open figure at this
  feed ratio; SRC-2 reports 87-92 % at 90 % conversion and about 350 C;
- the rest: DMS 0.029 and DME 0.030 of the inlet methanol (ASSUMED split, both named by SRC-1 and
  SRC-2; SRC-1's reaction gas holds 2.7 wt% DME and 1.6 wt% DMS), and 0.001 to CO2 and H2 (the
  inert gases SRC-1 names, lumped; ASSUMED);
- the recycled DME converts half per pass back to mercaptan and methanol (DMET; SRC-5 states the
  reaction, the 0.5 is ASSUMED), and 20 % of the loop's CO2 to COS (COSF; SRC-4, ASSUMED).
Heats of reaction from the ideal-gas formation enthalpies of materials.yaml (SRC-8).
Reason: no open kinetic model was found; the conversion model carries the patent figures
directly. The per-pass selectivity is taken at 320 C while the reactor runs at 360 C outlet
(SRC-1); a hotter bed gives somewhat more DMS and less selectivity (SRC-2), so the mercaptan
yield is at the upper end.
Result: the plant's yield is 95.9 % on methanol and 95.0 % on sulfur; the DMS leaves at 2.0 %
of the mercaptan mass, as SRC-1 reports. The DME recycle closes: the net DME formed leaves with
the purge and as traces in the product.
Assumptions: the by-product split, the DME and CO2 conversions, no methane, no dimethyl
disulfide, no catalyst deactivation.

## D-006 Reaction section (2026-12-12)
Decision: fresh H2S (K-101, 650 to 1150 kPa(a)) and recycle gas (K-201) are mixed; liquid
methanol is pumped (P-201, 1300 kPa(a)) and injected into the gas (M-203), where it evaporates;
the feed (H2S/methanol 1.80 mol/mol) is heated to 170 C in the feed/effluent exchanger E-201
(2.38 MW recovered) and enters R-201 at 1100 kPa(a); the reactor outlet is 360 C, 1050 kPa(a).
R-201 is a multitubular reactor whose heat goes through a salt circuit to cooling water (Q3,
0.38 MW net of the feed heating inside the bed).
Reason: SRC-1 heats its feed to about 170 C and runs at about 10 bar and 360 C; a
feed/effluent exchanger replaces the MP steam heater of the first trial (2.3 MW of steam).
Rejected: steam raising in the salt circuit (an open item, I-03: it would turn 0.38 MW plus the
R-101 heat into export steam); an adiabatic reactor (the exotherm would overheat the bed).
Known check: core's `sim-utility-level` warns that cooling water "cannot cool" R-201, because
it reads the reactor as a stream heated from 443 to 633 K; the same finding on a cooled
exothermic reactor is recorded by ethylbenzene-1 (D-011) and methanol-1. The salt circuit runs
below the bed temperature and rejects its heat to cooling water, so the duty is servable.
Assumptions: the pressures and pressure drops (50 kPa per item), 170 C feed, compressor
efficiency 0.75 and drive 0.95, pump efficiency 0.65.

## D-007 Condensation, recycle and purge (2026-12-12)
Decision: the effluent is cooled to 45 C with cooling water (E-202, 1.58 MW) and to 25 C with
chilled water (E-203, 0.63 MW) and separated at 900 kPa(a) (V-202); the gas joins the stripper
overhead, 3 % of it is purged (S18) and the rest is recompressed to the loop (K-201). The purge
(about 70 mol% H2S, 13 % H2, 12 % mercaptan, 2 % each DME and COS; 177 kg/h) goes as acid gas to
the site's Claus unit.
Reason: SRC-1 condenses in two stages (about 60 C and about 25 C). A purge is needed to hold the
hydrogen, CO2, COS and DME of the loop; with 3 % they settle at 13 mol% H2 and 2-3 mol% each of
the others in the recycle gas. The purge's sulfur is recovered in the Claus unit, so it is a
residue to material recovery (D-012).
Rejected: SRC-1's methanol wash of the gas (absorbers that recover the mercaptan from the gas
into the methanol feed): left out at the concept stage. The mercaptan in the purge (about
0.65 kmol/h, 0.5 % of the product) is accepted as a recorded loss to the Claus unit (owner's
decision, 2026-12-12); the wash is named as an improvement this model does not include, and I-04
is closed as decided.
Assumptions: the 3 % purge share, the 45 C and 25 C stages (45 C instead of SRC-1's 60 C to
condense more in the cooling-water stage), V-202 as a two-phase flash (no second liquid, D-011).

## D-008 Columns (2026-12-12)
Decision: four shortcut columns (Fenske-Underwood-Gilliland, DWSIM), all reboiled with LP steam:
- C-301 H2S stripper, 1000/1020 kPa(a), fed by the pump P-202 (900 to 1050 kPa(a)): H2S to
  0.05 mol% in the bottoms, 8 mol% mercaptan in the vapour distillate (SRC-1: below 10 vol%),
  partial condenser on chilled water, reflux 1.5; the overhead is let down into the recycle gas
  at 900 kPa(a);
- C-302 mercaptan column, 400/420 kPa(a): mercaptan overhead (0.05 mol% in the bottoms), DMS
  0.08 mol% in the distillate, reflux 1.0 (about 1.3 times the shortcut minimum), condenser on
  cooling water at 47 C;
- C-303 methanol/water column, 150/180 kPa(a): water with 0.11 mol% methanol to wastewater,
  reflux 7.6;
- C-304 DMS column, 120/140 kPa(a): DMS overhead as the by-product (about 95 mol%), methanol
  bottoms back to the methanol drum V-201, reflux 3.3.
Reason: the sequence follows SRC-1 (stripper, mercaptan column, methanol/water column) with a
small DMS column so that the DMS leaves as a product and the methanol returns. SRC-1 distils the
mercaptan extractively at 6 bar; here a plain column at 4 bar gives the purity, since the DME
stays in the loop. Doing the DMS cut before the methanol/water cut gave an invalid reflux in the
first trial (the shortcut cannot separate DMS from the wet methanol).
**The C-301 condenser temperature and pressure** (revised 2026-12-12, owner's decision to reach
at least the 5 K approach of D-010). DWSIM's shortcut column reports the partial condenser at
the bubble point of the distillate's composition (265 K, S20). The vapour distillate of a
partial condenser leaves at its dew point: `scripts/check_stripper_dew_point.py` (thermo PR,
SRC-8) gives it for S20. The first design ran C-301 at 870/890 kPa(a), where the dew point is
288.2 K, only 3 K above the chilled-water return (285.15 K). The stripper is now at
1000/1020 kPa(a), fed by P-202 from V-202: the dew point is 292.7 K, 7.5 K above the return.
The library has no colder utility level (no refrigerant or brine background), so the pressure
was the lever. Trial runs, all with S20 at 8 mol% mercaptan:

| C-301 condenser | dew point of S20 | approach to 285.15 K | C-302 minimum reflux |
|---|---|---|---|
| 870 kPa(a) (first design) | 288.2 K | 3.0 K | 0.72 |
| 1000 kPa(a) (chosen) | 292.7 K | 7.5 K | 0.75 |
| 1050 kPa(a) (trial) | 294.3 K | 9.2 K | 2.03 |

At 1050/1070 kPa(a) the hotter, partly flashing stripper bottoms raised the shortcut minimum
reflux of C-302 from 0.75 to 2.03, which needs reflux 2.7 and 1.3 MW more LP steam; 1000 kPa(a)
meets the 5 K with C-302 unchanged (reflux 1.0). The overhead now joins the recycle gas at
900 kPa(a), so K-201 compresses from 900 instead of 870 kPa(a). The S20 temperature in the
flowsheet stays low by about 28 K (the shortcut's bubble point) and with it the mixed recycle
gas S17 and K-201's power (about 7 % of it in the 870 kPa(a) design); not corrected, since
calculated values are not overwritten. (Corrected 2026-12-23, D-019: DWSIM now gives S20 at its
dew point, 292.8 K.) I-02 is closed as decided; a rigorous stripper remains
basic-engineering work.
Assumptions: every key recovery and reflux ratio; stage efficiencies are not considered
(shortcut); C-301's shortcut minimum reflux is negative, 1.5 is a converging value (0.5 did
not); the specification 0.10 for the mercaptan in C-301's distillate gave a singular matrix, so
0.08 was taken.

## D-009 Simulation: tears and the hand-set feeds (2026-12-12)
Decision: three tear streams (S5 recycle gas, S9 methanol, S11 heated reactor feed) with first
guesses from trial runs; all converged. The two flows that close the design are set by hand,
not by a design specification: the sulfur feed (S1, 136.75 kmol/h) so that the reactor feed
holds 1.80 mol H2S per mol methanol, and the fresh methanol (S7, 4340 kg/h) so that the product
is about 6.25 t/h.
Reason: core's simulation file has no design-specification (adjust) element, and the design
specifications of `cheme process propagate` act on its own solve, not inside the DWSIM loop
(R-101 is outside DWSIM as well); two trial runs, the first at 1.64 mol/mol, fixed the value.
Rejected: a propagate design specification on the ratio (it does not reach into the DWSIM loop).
Assumptions: the guesses (never stream values).

## D-010 Utilities (2026-12-12)
Cooling water 25/35 C (minimum approach 5 K); chilled water 6/12 C, the level of
processes/utility-chiller (minimum approach 5 K); LP steam 450
kPa(a), 420.8 K saturated (minimum approach 10 K); electric drives (compressors 0.75
isentropic, pumps 0.65, drives 0.95); a process/process exchanger approach of at least 10 K.
All ASSUMED. Per kg of product: 0.546 kWh LP steam, 0.022 kWh power, 0.863 kWh to cooling water,
0.228 kWh to chilled water (with C-301 at 1000 kPa(a), D-008). Revised by D-019 (2026-12-23):
0.597 kWh LP steam, 0.0244 kWh power, 0.915 kWh to cooling water, 0.228 kWh to chilled water.
Chilled water (revised 2026-12-12): linked in the Atlas build through the shared treatment entry
`chilled-water` of `lci/mappings.yaml` (library ADR 0048), which links the Atlas utility-chiller
(cold at 6 C or warmer; this plant's 6 C is inside its range) and, as the background
alternative, a screening proxy of the same chiller. No override is needed here. Before ADR 0048
it was a gap, as in every plant that names chilled water.

## D-011 Property package and the limits of the simulation (2026-12-12)
Decision: Peng-Robinson for the whole flowsheet, without interaction parameters, as the
executable substitute of PR-MHV2 that core's method selection recommends for this polar mixture
(the substitution text in simulation.yaml).
Reason: one package serves the gas loop (H2 and H2S above their critical temperatures) and the
liquid separations; DWSIM's activity-coefficient packages would need interaction parameters for
H2S and the mercaptan that were not checked.
Known limits, reported by core and accepted for the concept stage:
- no liquid-liquid split in V-202 and the columns (water with mercaptan and DMS); the H2S
  solubility in the condensate and the DMS/methanol azeotrope are not represented;
- the shortcut columns do not re-close their outlet compositions (`process-composition-sum`
  warnings, up to 7e-5 off 1, as cumene-1 and hda-1 record; the BFD/PFD carry the same values);
- `sim-formation-data` on R-201: the reaction heat DWSIM simulates differs by -21.5 kW from the
  formation enthalpies of materials.yaml (tolerance 16.1 kW, 1 % of the reaction heat), mainly
  methanol (DWSIM's ChemSep -200.94 against -200.70 MJ/kmol, -9.0 kW) and the mercaptan (-22.60
  against -22.90 MJ/kmol, -10.9 kW); the COS value differs by 3.6 MJ/kmol but its flow is small.
  The values in materials.yaml (ATcT and CRC, SRC-8) are kept; the difference is 0.5 % of the
  reactor's heat release and does not change the design;
- the C-301 condenser temperature (D-008) and the R-201 utility-level reading (D-006).

## D-012 Preliminary LCI (2026-12-12)
Decision: `lca/lca.yaml` with functional unit 1 kg methyl mercaptan (product MESH), design
case, `boundary: gate-to-gate`; every foreground exchange from the solved flowsheet, every
background `missing:` in core's study. `lca/mappings.yaml` links, in the Atlas build, the sulfur
to sulfur-recovery-1, the hydrogen to hydrogen-1, the methanol to methanol-1, the LP steam as
heat from steam, and maps the purge to the cut-off exclusion acid-gas-to-sulfur-recovery (a
residue to material recovery, burden-free under cut-off, as hydrotreating-1); power, cooling
water, chilled water (D-010) and wastewater link through their registry slugs. Gaps in the
Atlas build: the two catalysts (`consumables:`, ASSUMED amounts). The catalysts stay gaps by
decision (2026-12-12, checked again the same day for an ADR 0039 estimate proxy by components):
alumina-1 could give the carrier, but the shared vocabulary has no background entry for
tungsten, caesium, cobalt or molybdenum (nor the registry slugs), and the loadings are not
sourced; a proxy of the carrier alone would leave out the metals that carry most of the burden,
so none is mapped to a guess.
Revised 2026-12-12 (library catalyst proxies): the shared vocabulary now has MoO3 and cobalt
oxide (names confirmed in ecoinvent's public correspondence file v3.10.1 - v3.11, cut-off) and
the estimate proxy cobalt-molybdenum-catalyst: 14 wt% MoO3 and 3.5 wt% CoO, the midpoints of the
12-16 and 2-5 wt% that US 4,097,413 A gives for virtually all commercial CoMo-alumina catalysts
(ASSUMED), the rest alumina from alumina-1, the support counted. The H2S generator's catalyst
(consumable:h2s-catalyst, SRC-6 names CoMo) links it; its amount stays ASSUMED. The caesium
tungstate catalyst stays a gap: the background has no caesium compound, and caesium is about
half the mass of the Cs2WO4 (25 wt% on alumina, SRC-1); a proxy of the tungsten and the carrier
alone would leave out the caesium.
Revised 2026-12-27 (library #1782): the catalyst links the shared screening proxy
caesium-tungstate-catalyst, whose caesium is now estimated from pollucite ore (hydrochloric acid
digestion, evaporation, baking, water extraction: US 4,447,406 A and US 4,938,934 A, bench
examples) and no longer counted as lithium. No open caesium inventory was found: ecoinvent's
public correspondence file has no caesium compound, Nuss and Eckelman 2014 has no caesium, and the
published caesium iodide result of Khalifa et al. 2020 is not openly licensed. The conversion to the
tungstate is not counted and the amount stays ASSUMED (D-005): a screening figure, likely low.
Allocation: mass between the mercaptan and the DMS (2.0 % of the output mass), with a
`deviation` text: no open prices for the WBCSD price-ratio rule, no physical relationship, no
system expansion (DMS is also made on purpose from methanol and H2S). Agent proposal, for the
LCA practitioner to confirm.
Excluded emissions: fugitive leaks (I-05), storage breathing (outside the boundary), start-up and
relief releases (no flare study). No construction inventory. `lca.source: auto` in process.yaml:
the generated result is a gap list (every contribution a gap in core's study); the Atlas build
gives the linked footprint.

## D-013 Balance and key figures (2026-12-12)
Per kg of mercaptan (unallocated): 0.693 kg methanol (stoichiometric 0.666), 0.700 kg sulfur
(0.667) and 0.044 kg hydrogen in; 0.020 kg DMS, 0.028 kg purge and 0.389 kg wastewater out. The
plant's 9001 kg/h in and out and its C, H, O and S close within 0.01 % (`cheme assess lca
--balance`); every block and step closes (`cheme process streams`); the energy closure of the
plant and of R-201 is within tolerance (simulation run). Sulfur leaves 95.1 % in the product,
1.5 % in the DMS and 3.4 % in the purge.

## D-014 Family and benchmarks (2026-12-12, family revised the same day)
Decision: a new family `sulfur-organics` ("Sulfur-containing organics", group petrochemicals,
ISIC Rev.4 2011, NACE 20.14), beside chlorinated-organics and nitrogen-organics, added to
`taxonomy/families.yaml` and the `process.schema.json` enum together (owner's decision; the
earlier family additions came without an ADR, e.g. biopharmaceuticals). The first draft filed
the entry under `sulfuric-acid` (inorganic, NACE 20.13), which does not fit an organic product.
Two KPIs in `benchmarks/sulfur-organics.yaml` (methanol and sulfur per kg of mercaptan) record
`no_open_reference`: the patents read give the dataset's own basis (conversion, selectivity, feed
ratio), not independent plant consumptions. Stoichiometric floors are stated as limits, not
ranges.

## D-015 Consumer link (2026-12-12)
dl-methionine-1's methyl mercaptan feed (feed:MESHF) links this dataset's product:MESH in its
`lca/mappings.yaml`, in a separate change: the methionine plant's feed is the liquid mercaptan
this plant makes (both pure in the models).

## D-016 Hazardous substances (2026-12-12)
GHS classes as PubChem aggregates them from ECHA C&L notifications (SRC-7), the main ones:
- Hydrogen sulfide (R-101 to the whole gas loop, purge): extremely flammable gas (H220), fatal if
  inhaled (H330), very toxic to aquatic life (H400). The loop holds H2S at up to 1150 kPa(a);
  the inventory should be kept small, with gas detection, a closed purge and relief to a flare
  or the Claus unit. Moist H2S causes sulfide stress cracking: materials for wet sour service.
- Methyl mercaptan (product, C-302, storage): extremely flammable gas (H220), toxic if inhaled
  (H331), very toxic to aquatic life (H400, H410); it boils at 6 C, so it is handled as a liquid
  under pressure, and its odour threshold is very low (odour nuisance at any leak).
- Carbonyl sulfide (loop, purge): extremely flammable gas (H220), toxic if inhaled (H331).
- Methanol: highly flammable liquid (H225), toxic (H301, H311, H331), damages organs (H370).
- Dimethyl sulfide (by-product): highly flammable liquid (H225), toxic if swallowed (H301),
  serious eye damage (H318). Dimethyl ether: extremely flammable gas (H220).
- Molten sulfur (R-101 feed, 140 C and the melt at 350 C): burns, sulfur fires (SO2), and H2S
  released from the melt; heat-traced lines.
- Hydrogen (R-101): extremely flammable gas.
Decision: no HAZOP, P&ID or relief study at the concept stage; containment, detection, the
relief and flare concept, and the toxic-gas zones are basic-engineering work (I-05). The H2S
generator and the reaction loop sit on one plot with the Claus unit that takes the purge.

## D-017 Columns C-301 to C-304: stay shortcut columns, no rigorous design yet; no Aspen model (2026-12-19)

ADR 0118 asked for rigorous columns; `cheme process rigorous-spec` seeded C-302 (33 stages, feed 10, reflux 1.0, bottoms 146.19 kmol/h), C-303 (15 / 11 / 7.6, 135.055) and C-304 (24 / 9 / 3.3, 9.03328); C-301 (partial condenser) was seeded by hand (8 stages, feed 2, reflux 1.5, vapour 64.673 kmol/h, bottoms 276.352). All four stay shortcut columns in DWSIM, and the plant has **no Aspen Plus model** (core#583, core#584 for the other plants): the model was built but its recycle loops do not converge, see below. Nothing of the attempts is committed except this entry.

**DWSIM.** C-301: not possible. A partial condenser in the rigorous column needs a vapour product and a liquid distillate port (`outlets` names each connected port once as vapour, distillate and bottoms, `cheme.process-sim-spec`); the flowsheet's C-301 has only the vapour S20 (ADR 0119: the flowsheet gets the second outlet once DWSIM can produce it). C-302: eight set-ups (stages / feed / reflux ratio: 33 / 10 / 1.0, 40 / 12 / 1.5, 30 / 10 / 1.2, 45 / 15 / 2.0 with bottoms 146.5, 33 / 12 / 3.0, 20 / 8 / 1.0, 60 / 20 / 1.5, 33 / 10 / 0.9 with bottoms 146.4) end with the maximum number of iterations, the 33 / 12 / 3.0 one with the mass balance of methanol (12.5 %, core#591). C-303: seven (15 / 11 / 7.6, 20 / 14 / 9, 25 / 17 / 8, 30 / 20 / 7.6, 15 / 11 / 12, 18 / 13 / 10 with bottoms 135.5, 12 / 9 / 7.6): maximum iterations in all. C-304: nine; 30 / 11 / 4.0 converged once (methanol in the DMS product 0.0181, DMS in the methanol 4.1e-5, condenser 78 kW, reboiler 76 kW) and not again from the same files in three reruns, so it is not a reproducible design; 24 / 9 / 3.3, 28 / 10 / 4.0 stop on C-302's shortcut ("reflux ratio 1 lower than the calculated minimum 2.009": the minimum of C-302's shortcut moves with the methanol loop's state), 20 / 7 / 5, 30 / 11 / 4.5, 32 / 12 / 4.0, 36 / 14 / 6.0 (bottoms 9.1) end with the maximum number of iterations. The water, methanol and DMS columns carry a second liquid (water with DMS and mercaptan) that DWSIM's VLE-only flash cannot hold (D-011); the shortcut columns stay.

**Aspen Plus (not built).** `cheme process aspen-input` drafted the model of the whole plant (all columns RADFRAC, the aliases `DMS` = `C2H6S-2`, `DME` = `C2H6O-1` by hand as in core#583) and it translates and runs, with the tears S5 and S9 converging on Aspen's side. What was found:
- **C-301 alone** (RADFRAC, PARTIAL-V, the feed S30 of the DWSIM run): 8 stages, feed on stage 2, reflux ratio 1.5, vapour distillate 64.67 kmol/h meets both key fractions: H2S in the bottoms 2.5e-4 (limit 5e-4), mercaptan in the vapour 0.0776 (limit 0.08); condenser 571 kW, reboiler 1 288 kW (the shortcut: 802 and 1 183 kW; its minimum reflux is negative here, so the shortcut's duties are not a design basis). In the loop its vapour distillate has to be 73.7 kmol/h (0.0205 kmol/s) for H2S in the bottoms 5e-4: Aspen's 30 bar liquid S30 holds more H2S than DWSIM's.
- **C-302 alone** (the feed from the loop, 33 stages, feed on 10): with `PARAM NPHASE=3` and `L2-STAGES 1 33`, `L2-COMPS H2O` (three-phase RADFRAC) it solves; without them the bottoms stage has no bubble point (the temperature falls to 47 K, "stages dried up"), which is core#583's failure in RADFRAC form. The seed's reflux 1.0 misses the keys (mercaptan in the bottoms 0.0021, DMS in the product 0.0018); **reflux 1.75 meets them** (mercaptan in the bottoms 5.0e-4, DMS in the distillate 1.5e-4; condenser 2 243 kW, 38 % above the shortcut's 1 629 kW). C-303 needs the same options.
- **The loop does not converge.** With the four columns joined, the methanol loop (S9) and the gas loop (S5) end with C-302, C-303 or C-304 "stages dried up" or "not in mass balance" in the first tear iterations, and the DMS, which only C-304's distillate (S28, 2.1 kmol/h) lets out, accumulates in the methanol loop (DMS 0.4 to 0.86 mole fraction in S27) whenever C-304's distillate is not held at the reactor's DMS make (5.8e-4 kmol/s). Internal mole-fraction specs (SPEC/VARY) and pinned flows were tried on each column, five combinations, none ran without a block error. Not tried: a good initial state for all columns' internal profiles, a sequential build-up (loops opened and closed one by one), another property method for the water / sulfide liquids.
Next step (needs an engineer with Aspen): build the loop step by step in the GUI from the three-phase columns above, then save the `.bkp`. Until then the plant's cross-check against Aspen does not exist and ADR 0113 has no Aspen value for these columns.
*Superseded for Aspen by D-018 (2026-12-21): the model is built and the columns are designed in Aspen RADFRAC; the DWSIM part of this entry stands.*

## D-018 The Aspen Plus model; C-301 to C-304 rigorous in Aspen RADFRAC (2026-12-21)

**The model.** `process/aspen/methanethiol-1.inp` and `.bkp` (user name removed), the mapping `process/simulation.aspen-plus.yaml`, the record `process/simulation-run.aspen-plus.json` and `.md` (ADR 0110). `cheme process aspen-input` drafted it (aliases `DMS` = `C2H6S-2`, `DME` = `C2H6O-1` by hand, core#583) and it was built up by hand, as D-017 proposed, without the GUI:
1. **Loops open.** The recycles S5 and S27 entered as feeds at the DWSIM values and the computed recycles left as separate streams. With fixed distillate rates the plant solved once through, but showed why the loop of D-017 failed: C-302's distillate (D:F 0.471) left 2.1 kmol/h of mercaptan in its bottoms, which went over the top of C-303 and filled C-304's fixed distillate, so the DMS went back with the methanol (23 mol% in the recycle).
2. **Each column holds its light-key spec of `process/simulation.yaml`** (`SPEC`/`VARY`) by varying its distillate (C-303: bottoms) to feed ratio, not a flow: H2S 5e-4 in C-301's bottoms, mercaptan 5e-4 in C-302's bottoms, methanol 0.00113 in C-303's water, DMS 5e-4 in C-304's methanol. The distillates then follow the loop, and the DMS made in R-201 leaves with C-304's distillate. The open loop solved with no error and gave back recycles close to DWSIM's (S5 170.8 against 176.4 kmol/h, S27 9.02 against 9.03 kmol/h).
3. **Loops closed**, the tears S5 and S27 (Wegstein) started from those values: converged in 23 iterations, no error or warning. The cross-check through COM converges too.
C-302 and C-303 are three-phase RADFRAC (`NPHASE=3`, water as the second liquid on all stages, D-017). Peng-Robinson (PENG-ROB) as in DWSIM, Aspen's databank interaction parameters.

**Columns (ADR 0118, 0119).** DWSIM keeps the shortcut columns of D-008 (D-017); Aspen RADFRAC holds the rigorous design (stages counting the condenser and reboiler / feed stage / reflux ratio):
- **C-301** 8 / 2 / 1.5, partial condenser (vapour only), D:F 0.2134 (74.9 kmol/h vapour). Mercaptan in the vapour 0.036 (limit 0.08). Condenser 618 kW, reboiler 1 361 kW.
- **C-302** 33 / 10 / 1.0, the seed of `rigorous-spec`. DMS in the product 6.3e-4 (limit 8e-4); the product S22 is 99.67 mol% mercaptan, 130.2 kmol/h. D-017's reflux 1.75 is not needed: it was found with a fixed distillate. Condenser 1 644 kW, reboiler 1 171 kW.
- **C-303** 15 / 11 / 7.6, the seed. Water in the methanol 3.0e-4 (limit 0.00356). Condenser 913 kW, reboiler 992 kW.
- **C-304** 30 / 12 / 4.0. The seed 24 / 9 / 3.3 puts 7.9 mol% methanol into the DMS (limit 0.02); 30 / 12 / 4.0 gives 1.0 mol%. Condenser 78 kW, reboiler 77 kW.

**Differences DWSIM against Aspen (ADR 0113).** Reaction loop and reactor agree: K-101 +0.0 %, reactor heat Q3 +3.0 %, effluent cooler E-202 Q4 -1.3 %, loop flows S10 to S14 -0.1 %, methanol feed and product S22 within 0.1 %, the water S26 within 0.1 %.
- **Condensation, property data.** E-203 Q5 1 029 against 625 kW (+64.7 %), V-201's gas S15 -9.1 %, the crude S16 +2.7 % with H2S +0.032: Aspen's Peng-Robinson with its databank interaction parameters dissolves more H2S in the 298 K condensate than DWSIM's (I-07). Critical (chilled water): E-203 is sized for 1 029 kW.
- **Stripper overhead and recycle gas, model choice.** C-301's vapour S20 is 13.4 % larger and 20.5 K warmer (285.4 against 264.9 K, H2S +0.053) because the rigorous column holds 5e-4 H2S in the bottoms against the larger H2S load of S16; the recycle gas S17 to S19 follows (+17 K) and so do S5 (+30.9 K) and K-201: 39.6 against 23.7 kW (+67 %). Aspen's power agrees with an isentropic estimate (0.049 kmol/s, pressure ratio 1.28, efficiency 0.75: about 22 K and 40 kW); DWSIM's S5 is only 8.6 K above its S19. Not critical (below 40 kW); K-201 is sized for 40 kW.
- **Mixer M-201, not isolated.** S6, the mix of the compressed make-up S4 (490 K, the same in both) and the recycle S5, is 389.5 K in Aspen and 294.2 K in DWSIM (+95 K); an enthalpy-weighted estimate gives about 380 K. DWSIM's mixer closes its own balance (residual 4e-5 kW), so the difference lies in DWSIM's enthalpy of S4 or S5 (I-09). It does not reach the reactor (E-201 heats to 443.15 K in both); S10 +12 K and S29 +8.5 K follow from it.
- **Columns, model choice** (shortcut against three-phase rigorous). C-301 reboiler Q6 +15.0 %, condenser Q7 -23.0 %; C-302 reboiler Q8 -37.7 %, condenser Q9 +0.9 %; C-303 reboiler Q11 992 against 291 kW (+241 %), condenser Q12 -1.9 %; C-304 Q13 +15.7 %, Q14 +16.4 %. C-302's bottoms S23 leave at 360.6 K in Aspen (the bubble point with the second liquid) against 412.9 K in DWSIM, so C-303 gets a cold feed: its reboiler takes 0.70 MW more and C-302's 0.71 MW less; the two reboilers together agree (2 163 against 2 170 kW). Critical (LP steam and cooling water); sizing takes the more demanding value of each (ADR 0113): C-301 reboiler 1.36 MW (Aspen), condenser 0.80 MW (DWSIM); C-302 reboiler 1.88 MW (DWSIM), condenser 1.64 MW (Aspen); C-303 reboiler 0.99 MW (Aspen), condenser 0.93 MW (DWSIM); C-304 reboiler 77 kW and condenser 78 kW (Aspen).
The plant's balance, utilities and LCA stay on DWSIM (ADR 0110: the cross-check fills no plant value). The rigorous design needs an AspenTech licence to repeat; DWSIM reproduces only the shortcut.
(2026-12-23: the recycle-gas, M-201, E-202 and C-301 points are superseded by D-019.)

## D-019 C-301's overhead at its dew point in DWSIM; I-09 closed (2026-12-23)

**Cause.** DWSIM 9.0.5's shortcut column with a partial condenser computes the distillate's temperature at vapour fraction 1 and then flashes the distillate at that temperature and pressure, which returned S20 as liquid at its bubble point (264.9 K, the "bubble point" of D-008). The liquid S20 carried its low enthalpy through the recycle gas S17 to S19, K-201 and the mixer M-201, so S6 came out 95 K below Aspen (I-09); and C-301's reboiler, which DWSIM closes from the overall balance, was low by the latent heat of the overhead. core#596 (cheme-as-code PR #597) gives a partial condenser's distillate to DWSIM at vapour fraction 1, and core#598 judges a trace key of R-201's conversion check against the resolution of the flows. The values were refilled with `cheme process simulate --fill` (the model inputs did not change, so the calculated values were marked stale by hand first: the fingerprint covers the model, not the worker).

**What changed in the plant** (DWSIM, before -> now): S20 264.9 -> 292.8 K (the dew point of D-008's table, 292.7 K); S17 to S19 275.5 -> 295.6 K; S5 284.1 -> 318.3 K; S6 294.2 -> 391.0 K; S10 323.3 -> 336.6 K; S29 386.6 -> 394.7 K; K-201 (P2) 23.7 -> 39.4 kW; C-301 reboiler (Q6) 1 183 -> 1 504 kW (condenser Q7 unchanged, 802 kW); E-202 (Q4) 1 588 -> 1 914 kW. Flows and compositions are unchanged. LP steam 3.42 -> 3.74 MW (0.597 kWh/kg of product; 0.585 in `lca/` after D-012's mass allocation), power 137 -> 153 kW (0.024 kWh/kg), cooling water 5.41 -> 5.73 MW (0.915 kWh/kg), chilled water 1.43 MW; `lca/` was rewritten (`cheme assess lca --write`).

**Against Aspen** (the cross-check re-recorded, ADR 0113), replacing the corresponding points of D-018:
- **Recycle gas and M-201: now agree.** S6 391.0 against 389.5 K, S5 -3.3 K, S17 to S19 -3.1 K, S10 -1.1 K, S29 +0.4 K; K-201 39.4 against 39.6 kW (+0.7 %). S20 is 7.4 K warmer and 13.4 % larger in DWSIM: model choice (shortcut against RADFRAC holding 5e-4 H2S in the bottoms, D-018).
- **E-202 and E-203, property data.** Q4 1 914 against 1 568 kW (-18.1 %), Q5 625 against 1 029 kW (+64.6 %): Aspen keeps more vapour at E-202's outlet S13 (318.15 K: vapour fraction 0.69 against 0.47) and condenses it in E-203; the two coolers together agree (2 539 against 2 598 kW, -2.2 %). Before this fix Q4 agreed only because DWSIM's S29 was too cold and too wet. The cause is I-07 (H2S solubility). Critical (cooling water): E-202 is sized for 1.91 MW (DWSIM), E-203 stays at 1.03 MW (Aspen).
- **C-301 reboiler.** Q6 1 504 against 1 361 kW (Aspen -9.5 %), condenser 802 against 618 kW: model choice. Sizing takes DWSIM's 1.50 MW reboiler now (was Aspen's 1.36 MW).

## ASSUMED values (summary)
1. Capacity 50 kt/a, 8000 h/a, product purity (D-002). 2. Feed purities and states (D-003).
3. R-101: complete sulfur conversion, 0.2 % H2 excess, 650 kPa(a), 140 C outlet (D-004).
4. By-product split DMS/DME/CO2, DME and CO2 conversions (D-005). 5. Selectivity of 320 C
applied at 360 C. 6. Pressures, pressure drops, 170 C feed, 10 K exchanger approach (D-006).
7. Compressor, pump and drive efficiencies (D-010). 8. Purge 3 %, condensation at 45 and 25 C
(D-007). 9. Column key recoveries, reflux ratios and pressures (D-008). 10. Sulfur and methanol
feeds set by hand (D-009). 11. Utility levels (D-010). 12. Reactor and R-101 heat to cooling
water. 13. Allocation by mass (D-012). 14. Catalyst amounts. 15. Service life 25 a.

## Open items
- I-01 Product specification and capacity: owner input (D-002).
- I-02 C-301 condenser: closed as decided (2026-12-12): stripper at 1000/1020 kPa(a) with the
  feed pump P-202, 7.5 K approach on chilled water (D-008). A rigorous column instead of the
  shortcut stays basic-engineering work.
- I-03 Heat integration: steam raising from the R-201 salt circuit and R-101 (1.2 MW together)
  against the 3.7 MW of LP steam (D-019); C-303's condenser (0.93 MW) and the hot C-302 bottoms.
- I-04 Mercaptan in the purge: closed as decided (2026-12-12): 0.5 % of the product accepted as
  a recorded loss to the Claus unit; SRC-1's methanol wash is an improvement not modelled (D-007).
- I-05 Hazards: HAZOP, toxic gas detection, relief and flare concept, fugitive emissions (need
  P&ID component counts) (D-016).
- I-06 Library: plant data for the caesium of the caesium tungstate catalyst (estimated from
  patents since 2026-12-27, D-012); the CoMo catalyst is linked to an estimate since
  2026-12-12; an open plant figure for the benchmarks. Done: the
  organic sulfur family (`sulfur-organics`, D-014) and the shared chilled-water entry (D-010).
- I-07 Property package: interaction parameters for H2S, mercaptan, DMS, methanol and water and a
  liquid-liquid check of V-202 and the columns (D-011).
- I-09 DWSIM's mixer M-201 gave S6 at 294 K where Aspen and an enthalpy-weighted estimate give
  about 380 to 390 K (D-018): closed (2026-12-23, D-019). The cause was C-301's distillate S20,
  which DWSIM 9.0.5 returned as liquid at its bubble point (core#596); S6 is now 391.0 K.
- I-08 Kinetics: a rate model for R-201 instead of the conversion model, and the temperature
  dependence of the selectivity (D-005).
