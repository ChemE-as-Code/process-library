# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.

Everything in this folder is written from open sources. No table, figure, drawing or passage of a
patent, paper, encyclopedia or vendor document is reproduced: the facts and numbers are used in
our own form with the source named, and every estimate is marked ASSUMED. No value comes from a
licensed database.

## Sources

| id | source | what was taken from it |
|---|---|---|
| SRC-1 | Lonza, *Process for the preparation of nicotinamide*, US Patent 5,719,045 A (1998). <https://patents.google.com/patent/US5719045A/en> | Examples 2a to 2d: the ammoxidation catalyst (V2O5 with TiO2 and ZrO2, MoO3-promoted), the bed temperature, the ammonia per 3-picoline and the 3-cyanopyridine yield of a 600 h pilot run. Example 3b: the production biohydrolysis cascade (immobilised *Rhodococcus rhodochrous* J1, 15 wt% aqueous nitrile, 297 K, pH 7 to 8.5, above 99 % conversion, the work-up train and the purity) |
| SRC-2 | Lonza, *Process for the preparation of pyridine-carbonitriles*, US Patent 8,357,334 B2 (2013) (family member US 8,680,287 B2). <https://patents.google.com/patent/US8357334B2/en> | Its Table 1 stream table: the water quench and strip column that washes the nitrile out of the reactor gas, the eluate strength, the recovery above 98 %, the off-gas state and the purge-to-recycle ratio; from these the oxygen per 3-picoline, the per-pass conversion and the carbon dioxide and hydrogen cyanide made per kg of nitrile were derived |
| SRC-3 | Degussa, *Process for the production of nicotinic acid*, US Patent 4,959,478 A (1990). <https://patents.google.com/patent/US4959478A/en> | Examples 1 to 3: alkaline hydrolysis of 3-cyanopyridine at 453 K and 2.0 MPa with about equimolar caustic soda (10 to 40 wt% in the description, 30 wt% in the examples), the ammonia stripped off, acidification with 20 wt% sulfuric acid at 383 K to pH 3.9 to 4.0, cooling to 293 K, and the isolated yield of pharmacopoeial nicotinic acid |
| SRC-4 | Nagasawa, T., Mathew, C. D., Mauger, J., Yamada, H. (1988) Nitrile hydratase-catalyzed production of nicotinamide from 3-cyanopyridine in *Rhodococcus rhodochrous* J1. *Appl. Environ. Microbiol.* **54**, 1766-1769. <https://doi.org/10.1128/aem.54.7.1766-1769.1988> | That the enzyme converts 3-cyanopyridine to nicotinamide without hydrolysing it further to the acid, and the order of magnitude of the cell productivity |
| SRC-5 | PubChem (NIH) and ChEBI (EBI) records, read 2026-12-27 | CAS numbers, InChIKeys, PubChem CIDs, ChEBI ids and molecular formulae of nicotinamide, nicotinic acid, 3-methylpyridine and 3-cyanopyridine, for `chemicals/chemicals.yaml` |
| SRC-6 | IAPWS-IF97 saturation pressure of water | The water vapour the off-gas carries out of the recovery column at 308 K and 100 kPa(a) (D-005) |
| SRC-7 | Lonza, *Process for the production of nicotinic acid by oxidation of 2-methyl-5-ethylpyridine with nitric acid*, US Patent 4,001,257 (1977). <https://patents.google.com/patent/US4001257A/en> | The route rejected in D-001 |
| SRC-8 | `docs/system-model.md` of this library | The allocation hierarchy applied in D-011 |
| SRC-9 | *Pyridine and Pyridine Derivatives*, Ullmann's Encyclopedia of Industrial Chemistry, Wiley-VCH (original edition, 34 pp.), [doi:10.1002/14356007.a22_399](https://doi.org/10.1002/14356007.a22_399), as cited by issue #1522 (authors not recorded here: the article was not opened). Cited parts: Section 3.7 (ammoxidation of the methylpyridines with its flow sheet and catalyst table, hydrolysis of the nitriles to the amides and acids, nitric-acid oxidation of MEP), Sections 2.2.2 and 2.2.6 (the 3-picoline and MEP syntheses that supply the feeds), Table 14 (physical data of the nitriles, amides and acids, p. 572-575) | **Route identity only, and that only as the issue's pointer.** See the read status and reuse limits below: nothing in this folder is taken from it |

**SRC-9 read status and reuse limits.** The article is licensed (Wiley, all rights reserved) and
was **not read in this work**; no copy was opened and no page of it was consulted for any file
here. Issue #1522 records that its author read it for the production and process sections and
carried no numerical design input into the brief, and the issue carries the label
`source:ullmann` with the meaning "discovery/reference lead; not design evidence". It is listed
because the issue names it as the pointer that identifies the two candidate routes (a) 3-picoline
ammoxidation with nitrile hydrolysis and (b) nitric-acid oxidation of MEP, which D-001 chooses
between; that pairing is common knowledge and is also in SRC-1, SRC-2, SRC-3 and SRC-7, each of
which is open and is what every number here actually rests on. **Reuse limits:** no text, table,
figure, flow sheet or value of SRC-9 may be reproduced in this library or used as a design input,
and none is; its section and page numbers above are a citation, not content. If a later stage
needs a figure that only SRC-9 carries (its catalyst table or its Table 14 physical data), the
value must be re-sourced from an open publication or marked ASSUMED, never copied from it.

Not used as a source of values either, although the route is common knowledge in them: other
encyclopedia articles on niacin and pyridine chemistry. Their capacity figures and their nitrous
oxide figure are not reproduced here; no open source read in this work gives a plant capacity, a
niacin LCA or a niacin carbon footprint (Open).

## D-001 Route: gas-phase ammoxidation of 3-picoline, then hydrolysis of the nitrile (2026-12-27)

**Decision:** the entry models the ammoxidation of purchased 3-picoline with ammonia and air over
a vanadia catalyst to 3-cyanopyridine (SRC-1, SRC-2), and the hydrolysis of that nitrile to the
two vitamin B3 grades: enzymatically to nicotinamide (SRC-1 Example 3b, SRC-4) and with caustic
soda and sulfuric acid to nicotinic acid (SRC-3).

**Reason:** it is the route for which open sources give a complete, quantitative basis: a reactor
slate with its catalyst, temperature and feed ratios from a pilot run of 600 h; a recovery section
with a published stream table; and two hydrolysis routes each with an example that states
conversion, conditions and isolated yield. Air is the oxidant, water the only solvent, and the
only reagents besides caustic soda and sulfuric acid are made by plants this library already
covers.

**Rejected:**

- **Nitric-acid oxidation of 2-methyl-5-ethylpyridine (SRC-7).** It makes nicotinic acid only,
  consumes several moles of nitric acid per mole of product and sends the nitrogen oxides to an
  absorption and abatement train that would be most of the plant; the ammoxidation route needs
  neither. The pyridine base it starts from is also outside the library.
- Direct air oxidation of 3-picoline to nicotinic acid (US 5,728,837), ammoxidation of
  2-methyl-1,5-diaminopentane (US 6,118,003) and manganese-dioxide-catalysed hydration of the
  nitrile (US 7,345,176) were read and left out: each is one step of a chain whose other steps
  have no open quantitative basis, or needs a feedstock no library plant makes.

**Assumptions:** none beyond the route choice itself. The pyridine-base plant that makes the
3-picoline is explicitly outside the boundary (issue #1225, coverage item `pyridine-bases`).

## D-002 One entry with two products: nicotinamide the main product, nicotinic acid the co-product (2026-12-27)

**Decision:** one library entry with two product terminals. Nicotinamide is the main product
(`role: main-product`, `inventory_key: product:NAMP`, the functional unit of the LCI); nicotinic
acid is the co-product (`role: co-product`, `product:NIAP`), and the two share the burdens by mass
(D-011).

**Reason:** both come out of one plant. The ammoxidation reactor, the recovery column and the gas
loop serve both, and a single number, the split of the nitrile solution between the two trains,
sets both rates at once. Modelling them as two entries would duplicate that shared front end and
would have to divide it by a rule no source gives. Treating one as a variant of the other would
hide that both leave the boundary and are sold.

**Rejected:** two separate entries (duplicates the front end); one product with the other as a
variant of the same entry (neither grade is a variant: both are made and sold at once).

**Assumptions:** which of the two is called the main product is a presentation choice, not a
physical one; mass allocation makes the result the same either way.

## D-003 Capacity, product grade and the feed as delivered (2026-12-27)

**Decision:** 500 kg/h of nicotinamide and, from the half-and-half split of D-006, 492.5 kg/h of
nicotinic acid: 7.94 kt/a of the two together at 8000 h/a. The 3-picoline is taken as pure and
delivered as a liquid at ambient temperature. The grade of both products is the pharmacopoeial /
food and feed grade of the two patents: above 99.7 % nicotinamide (SRC-1 Example 3b) and
pharmacopoeial nicotinic acid (SRC-3 Example 2).

**Reason:** the 500 kg/h round number sets the plant's size; 8000 h/a is the library's usual
continuous-plant year. The product purity is what the two sourced isolation trains deliver, so no
extra purification step had to be invented.

**Assumptions:** **ASSUMED** - the capacity (no open source read gives a plant capacity for this
route that may be reproduced here), the 8000 h/a, and the purity of the purchased 3-picoline (its
commercial specification is not in any open source read; Open).

## D-004 The ammoxidation reactor: a sourced slate, not kinetics (2026-12-27)

**Decision:** R-101 is a conversion step over three reactions: the ammoxidation
`C6H7N + NH3 + 1.5 O2 -> C6H4N2 + 3 H2O` at 90.4 mol% of the 3-picoline fed, a cyanide-forming
reaction at 1.38 mol% and total combustion at 6.22 mol%, together the 98 % per-pass conversion of
SRC-2. The feed carries ammonia at 1.48 and oxygen at 3.08 mol per mol of 3-picoline, the bed is
at 613 K and 140 kPa(a), and the catalyst (`process/catalysts.yaml` `VTIZRMO`) is the
MoO3-promoted V2O5 on TiO2 and ZrO2 of SRC-1 Examples 2a to 2d.

Which number comes from which source, since the two disagree about the oxygen:

| reactor input | value here | source |
|---|---|---|
| catalyst, bed temperature (613 K), nitrile yield 90.4 mol% | as stated | SRC-1 Example 2b |
| ammonia per 3-picoline | 1.48 mol/mol | SRC-1 Example 2b, from its 0.84 kg/h of ammonia on 3.1 kg/h of 3-picoline; the patent rounds the same feed gas to 1.5 |
| **oxygen per 3-picoline** | **3.08 mol/mol** | **SRC-2 Table 1** (streams 20 and 10), **not SRC-1**: Example 2b's own feed gas is 3-picoline:O2:NH3 = 1:1.9:1.5 |
| per-pass conversion 98 %, HCN and CO2 load | as stated | SRC-2 Table 1 |

**Reason:** SRC-1 Example 2b reports a 600 h pilot run with its ammonia rate, its bed temperature
and its nitrile yield; SRC-2's stream table gives the conversion and the by-product load that the
yield alone does not, and it is the only one of the two that reports an industrial unit's whole
reactor inlet, recycle gas included. Together they fix the reactor outlet without any kinetic
model, which no open source provides for this catalyst.

**Rejected:** a kinetic reactor (no open rate data); the oxygen-based feed of other examples (the
library has no oxygen plant on this boundary and air is what the recovery section's stream table
implies); running at Example 2b's own 1.9 mol of oxygen (it would leave the recovery section, the
gas recycle and the purge of SRC-2, which this entry models, on a reactor inlet they were not
reported with).

**Assumptions:** **ASSUMED, the combined operating basis itself.** No single open source gives
this reactor: SRC-1 Example 2b's yield, catalyst and temperature are carried over to an oxygen
ratio 1.6 times its own (3.08 against 1:1.9:1.5), taken from SRC-2's industrial unit. Neither
patent reports a yield at the other's oxygen, so nothing here says the 90.4 mol% survives the
richer gas; a real reactor would be re-measured at its own ratio. This slate consumes 1.89 mol of
oxygen per mol of 3-picoline fed (spec `SP-AIR`), so the 3.08 leaves 1.19 mol unreacted in the
off-gas, which the gas loop recycles and the purge carries away, while Example 2b's 1.9 would
leave the bed with no oxygen excess at all - another reason the two numbers are not
interchangeable here. The assumption therefore moves the air feed, the gas loop and the purge, not
the product rate. Also **ASSUMED** - the
split of the 9.6 mol% that is not nitrile between the cyanide and the combustion path. It is set so that the hydrogen cyanide and the carbon dioxide per kg of
nitrile match what SRC-2's stream table implies; the individual stoichiometries of the two side
reactions are a modelling choice, not a measurement. The ammonia that the side reactions consume
is in them.

## D-005 Nitrile recovery: a water quench and strip column with a gas recycle (2026-12-27)

**Decision:** C-201 washes the nitrile out of the reactor gas with water (recovery 98.6 % of the
nitrile to the bottoms) and leaves the ammonia, carbon dioxide, hydrogen cyanide and unconverted
3-picoline in the off-gas; the water sent overhead is the 77.33 % split that leaves the off-gas
saturated at 308 K and 100 kPa(a) (SRC-6). 86.1 % of the off-gas returns to the reactor feed as
recycle gas and 13.9 % is purged to the thermal oxidiser. The bottoms is a 29.6 wt% aqueous
solution of the nitrile, set by the quench water (spec SP-WATER).

**Reason:** this is the arrangement and the strength SRC-2's stream table describes, and its
recovery yield above 98 % and its purge-to-recycle ratio are stated there.

**Rejected:** condensing the nitrile out of the gas (SRC-2 describes the water route); a solvent
wash (no open basis).

**Assumptions:** **ASSUMED** - the 98.6 % nitrile recovery (SRC-2 states "above 98 %"), that the
light components are stripped out completely rather than partly, and the saturation assumption for
the water split. The column has no stage count, no reflux and no duty (D-009).

## D-006 The amide train: enzymatic hydration, 15 wt% feed, half of the nitrile (2026-12-27)

**Decision:** half of the nitrile solution by mass (step SPN) goes to the amide train. It is
diluted to 15 wt% nitrile with water (spec SP-DIL), hydrated over immobilised *R. rhodochrous* J1
cells at 297 K in a three-reactor cascade (R-401 to R-403, catalyst `NHASE`) at 99 % conversion,
and the amide is isolated at 98 % over the carbon and resin treatment, the filtrations, the
ultrafiltration, the falling-film evaporation and the spray dryer.

**Reason:** SRC-1 Example 3b runs exactly this cascade for 1800 h and states the feed strength,
the temperature, the pH band, the conversion above 99.0 % and the product purity; SRC-4 confirms
that the enzyme stops at the amide.

**Rejected:** chemical hydration of the nitrile to the amide (manganese dioxide, US 7,345,176: no
open quantitative basis for a continuous unit); making all the nicotinamide from nicotinic acid
and ammonia (an extra step with no open basis here).

**Assumptions:** **ASSUMED** - the half-and-half split of the nitrile between the two trains (no
open source gives a market split between the two grades), and the 98 % isolated yield of the
work-up train, whose steps SRC-1 names but whose yield it does not state. The buffer, the acid and
the caustic that hold the pH, the activated carbon, the resin and the spent biocatalyst are
outside the inventory (D-011).

## D-007 The acid train: alkaline hydrolysis, ammonia stripping, acidification (2026-12-27)

**Decision:** the other half of the nitrile is hydrolysed in a pressure flow tube (R-501) at
453 K and 2.0 MPa with 1.002 mol of sodium hydroxide per mole of nitrile as a 30 wt% solution, the
ammonia is stripped off at ambient pressure and returned to the reactor feed as a 20 wt% aqueous
liquor, the sodium nicotinate is acidified at 383 K with 20 wt% sulfuric acid (0.5015 mol per mole
of nitrile), and 94.8 % of the nitrile is isolated as nicotinic acid by cooling crystallisation,
centrifuging, washing and drying.

**Reason:** every one of those conditions is in SRC-3 Examples 1 and 2. Its 3.85 kg/h of 30 wt%
caustic on 10 kg/h of a 30 % nitrile solution is 1.002 mol/mol, which the patent calls equimolar;
its Example 2 isolates 94.8 % of the nitrile fed as pharmacopoeial acid.

**Rejected:** hydrolysing the nitrile all the way to the acid enzymatically (SRC-4: the J1 enzyme
stops at the amide); acidifying with hydrochloric acid (SRC-3 Example 3 does, at a lower yield, and
it would put chloride in the mother liquor).

**Assumptions:** **ASSUMED** - the sulfuric acid rate. 0.5000 mol per mole of nicotinate is
stoichiometric, 0.0010 neutralises the caustic excess (reaction `NEUTR`) and 0.0005 goes past the
equivalence point; SRC-3 adds its acid to pH 3.9 to 4.0 but states no amount, so the small excess
is a choice. Also ASSUMED: the 20 wt% ammonia liquor returned, which sets how much water leaves
with the ammonia; that the hydrolysis is complete, so the whole isolated yield sits in the
crystallisation; and the vessel's single-step treatment of an addition the patent makes over
about 3 h (L-3).

## D-008 Purge gas to a thermal oxidiser, with estimated slip and NO (2026-12-27)

**Decision:** the purge gas goes to a thermal oxidiser (H-301) fired with natural gas, taken as
methane, and trimmed to 3 vol% oxygen in the flue gas. Hydrogen cyanide, ammonia, 3-picoline and
the nitrile are destroyed at 99 %, the support fuel at 99.9 %, and a tenth of the nitrogen of the
destroyed ammonia and cyanide leaves as nitrogen monoxide; the rest leaves as N2.

**Reason:** the purge carries hydrogen cyanide and ammonia and cannot be vented. A thermal
oxidiser is the usual answer and the only one whose material balance can be written from the
flowsheet alone.

**Rejected:** a catalytic oxidiser or a selective catalytic reduction step (either would need
vendor data); scrubbing the cyanide out (no open basis).

**Assumptions:** **ASSUMED, every number in this decision.** No open source read gives a
destruction efficiency, a fuel rate or a conversion of fuel nitrogen to NO for this gas. The NO is
carried as 10 % of the destroyed ammonia and cyanide nitrogen in total: the solver distributes that
total between the two NO-forming reactions as it likes, and only the total is meant. The thermal
NOx of the firebox, the N2O and the split between NO and NO2 are declared exclusions in
`lca/lca.yaml`. These figures are estimates, not measurements, and no abatement is designed.

## D-009 No duty, no property package, no equipment size at this stage (2026-12-27)

**Decision:** the entry stops at a converged material and element balance. No heat or power duty is
calculated, no property package is benchmarked (`process/materials.yaml` carries
`property_method: {adapter: thermo, status: placeholder}`), and the equipment list carries ASSUMED
design pressures, temperatures and materials but no sizes.

**Reason:** the plant handles aqueous electrolyte solutions (sodium nicotinate with caustic soda,
sodium sulfate with sulfuric acid), a solid-forming crystallisation and a biocatalytic reactor.
No property package in reach covers that mixture, and a duty calculated outside a validated range
would be a number with no standing. The sourced material basis is worth publishing on its own.

**Rejected:** writing duties from ideal-gas enthalpies (would read as data); guessing a property
package (would be reported as benchmarked).

**Assumptions:** the consequence is stated everywhere it matters: the LCI carries materials only,
its boundary check reports the five reactors' utilities as excluded, and `validation.notes` in
`process.yaml` says so. The evaporator of the amide train and the stripping steam of the recovery
column are expected to dominate the plant's energy and are **not** in any number here.

## D-010 Reagents bought at the strength their producers sell, diluted on site (2026-12-27)

**Decision:** the caustic soda enters the boundary as the 50 wt% solution and the sulfuric acid as
the 98.5 wt% acid, and each is diluted with demineralised water in a small mixer (M-501, M-601) to
the 30 wt% and 20 wt% that SRC-3 feeds the two steps. The dilution water is a feed of its own
(`feed:RWF`), and the two reagent exchanges link to `processes/chlor-alkali-1` (`product:NAOH`) and
`processes/sulfuric-acid-1` (`product:ACID`) kg for kg in `lca/mappings.yaml`.

**Reason:** 50 wt% caustic and 98.5 wt% acid are what those two library plants actually sell, and
what a site buys; diluting on site is what a site does. Modelling the dilute solutions as purchased
would leave the LCI with no exact link: a kg-for-kg link would count 1 kg of 98.5 % acid for every
kg of 20 % solution and overstate the acid about fivefold, ADR 0043's `content` factor does not
apply when the consumer counts another strength of the same mixture than the producer makes, and
`lci/mappings.yaml` (which this work may not edit) has no 30 wt% caustic proxy. Splitting the feed
this way makes both links exact and puts the dilution water where it belongs, in the water
inventory.

**Rejected:** linking the dilute solutions kg for kg with a stated overstatement (as
`lactic-acid-1` does for its 93 % acid: here the error would be a factor of five, not a few
per cent); moving the modelled strengths onto strengths the shared proxies already cover (would let
the inventory choose a process condition the patent sets); editing `lci/mappings.yaml` (out of
scope for this issue).

**Assumptions:** **ASSUMED** - that the two reagents are delivered at those strengths, and that the
heat of dilution is removed in each mixer's cooler; neither duty is calculated (D-009). The
reagent masses in the reactors are unchanged by this decision, so no balance moves.

## D-011 Preliminary LCI: materials only, mass allocation, 3-picoline an honest gap (2026-12-27)

**Decision:** `lca/lca.yaml` declares a gate-to-gate foreground inventory of the materials only,
per kg of nicotinamide, with the burdens shared by mass between nicotinamide (50.4 % of the product
mass) and nicotinic acid (49.6 %). The ammonia, the caustic soda and the sulfuric acid link to
their library producers (D-010); the water, the wastewater and the natural gas are left for the
Atlas build's shared mappings; the 3-picoline carries a `missing:` note that names what it should
connect to and is **never** mapped to a guess. The ammoxidation catalyst is a consumable with an
ASSUMED replacement rate.

**Reason:** mass is the physical basis the allocation hierarchy of SRC-8 reaches when subdivision
is not available and no open, dated price is. Subdivision fails here for the reason in D-002: the
shared front end cannot be divided by any rule a source gives, and the library's datasets are one
per plant. Both grades are vitamin B3 sold by mass and neither is below 1 % of the output mass, so
the mass basis is defensible; `ethylene-glycol-1` and `propylene-glycol-1` do the same for their
glycols.

**Rejected:** `deviation` without a stated reason (the hierarchy is followed, and the step that is
skipped is named); economic allocation (no open, dated price of either vitamin was found);
substitution (no substitute for either grade); mapping the 3-picoline to a nearby chemical to close
the gap (a guessed burden reported as data).

**Assumptions:** **ASSUMED** - the catalyst replacement rate (an order of magnitude from SRC-1's
charge per 3-picoline rate and its claimed bed life, to be sourced); the exclusions listed in
`lca/lca.yaml`. The result is a partial screening carbon footprint: the only characterised flows
are the plant's own CO2 and methane slip, 0.255 kg CO2-eq per kg, with seventeen exchanges carrying
no burden at all: eleven real ones, the 3-picoline among them, and six dissolved components that
the inventory lists for the flue gas although each of them is zero there. It is not a
cradle-to-gate footprint of niacin and must not be read as one.

The mass allocation is recorded with a `deviation:` and its reason, as `ethylene-glycol-1` does:
the hierarchy asks for the price ratio at that step, and no open, dated price of either vitamin
exists to apply it with.

## Limits of this entry

- **L-1 One patent example is not a design envelope.** The reactor slate, the recovery splits and
  the two isolation yields each come from one example of one patent. Nothing here says how the
  plant behaves off that point, and no open source gives a range to bound it with.
- **L-2 No kinetics, no sizes.** Residence times, bed volumes, tube counts, stage counts and
  exchanger areas are not calculated; the equipment list is a list of the PFD's items with ASSUMED
  design conditions (D-009).
- **L-3 Continuous models of batch-like steps.** The acidification SRC-3 performs over about 3 h
  and the crystallisation it cools to 293 K are carried as continuous steps. A real train would be
  semi-batch, and the crystal habit the patent's pH band protects is outside this model.
- **L-4 Solution chemistry is not modelled.** The sodium nicotinate, sodium sulfate and nicotinic
  acid solutions are carried as ideal component mixtures; no solubility, activity or phase split is
  calculated, so the mother liquor's dissolved acid rests on the patent's isolated yield alone. The
  chemicals that hold the pH of the biocatalytic cascade at 7 to 8.5 (the phosphate buffer and the
  acid and caustic dosed with it) are in no stream and in no inventory either: SRC-1 names them but
  gives no rate.
- **L-5 Emissions are incomplete.** Fugitives, tank breathing, dryer dust, start-up vents, thermal
  NOx and N2O are declared exclusions, not estimates (`lca/lca.yaml`).

## Open

- The purchased 3-picoline's commercial specification (D-003) and a library or open background for
  it (D-011).
- An open plant capacity, an open LCA and an open carbon footprint for niacin: none was found. The
  entry has nothing to benchmark its inventory against (`benchmarks/nitrogen-organics.yaml` records
  this as `no_open_reference` for both KPIs).
- An open source that reports one reactor at one oxygen ratio with its yield: this entry runs
  SRC-1 Example 2b's slate at SRC-2's oxygen (D-004), and neither patent measures the other's
  point. A licensor paper or patent that states conversion and selectivity against the O2 ratio
  would replace that assumption.
- The destruction efficiencies, the support-fuel rate and the fuel-nitrogen conversion of the
  thermal oxidiser (D-008).
- Energy: every duty of the plant (D-009), starting with the falling-film evaporator of the amide
  train and the stripping steam of the recovery column.
- Control: no loops, sequences or interlocks are defined; `process/narrative.md` carries that as an
  open point.
- The fate of 3-cyanopyridine, which is toxic to aquatic life, in a biological wastewater plant,
  and the salt load of the acid train's mother liquor, which a biological plant does not remove.
- No HAZOP.
