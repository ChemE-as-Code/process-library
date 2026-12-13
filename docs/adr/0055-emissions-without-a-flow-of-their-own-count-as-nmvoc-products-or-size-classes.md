# 0055. An emission without a biosphere3 flow of its own counts as NMVOC, as its products in air, or as dust split by particle size

- **Status:** Proposed, 2026-12-13
- **Deciders:** the owner, as the library's maintainer (drafted by an agent session for #309 and
  #1801, under the maintainer's authorisation for methodological decisions in this work)
- **Scope:** the LCI pipeline: `scripts/build_lci.py` (`Linker.elementary`, `build_activities`,
  `load_mappings`, `_entry_flows`, `_biosphere_entry_problem`, `SUBCOMPARTMENT_CATEGORY`,
  `ENTRY_BASIS`, the `atlas split` column, a market loss's release), `scripts/check_mappings.py`
  (`targets`), `scripts/lci_activities.py` (`flow.split`), `schemas/lci-mappings.schema.json`
  (`biosphere` entries, `$defs/subcompartment_flows`), `lci/mappings.yaml` `biosphere:` (block
  "Wave 8A") and the `biosphere:` overrides of thirteen processes' `lca/mappings.yaml`. It extends
  [ADR 0053](0053-elementary-flows-by-compartment-and-cas-and-per-exchange.md) and replaces its
  rule that a species without a flow of its own, and dust without a stated size, stay gaps.

## Context

After ADR 0053 the strict build had 85 gaps (2026-12-13), 56 of them emissions (#1801):

1. **Species without a biosphere3 air flow.** biosphere3 (ecoinvent elementary flows 3.9, as
   bw2io 0.9.17 ships it) has no air flow for diacetylene, n-undecane, diisobutylcarbinol,
   1,2,4-trimethylbenzene, dibutyl phthalate, maleic and phthalic anhydride (to water only),
   ethylene glycol, benzoic acid, caprolactam, nitromethane, urea (to water only), isobutane
   (urban air close to ground only), hydrogen cyanide, hydrogen bromide, phosphoryl chloride (to
   water only), thionyl chloride, sulfur dichloride and disulfur dichloride.
2. **Dust without a size class.** biosphere3 counts particulate matter in three classes
   (< 2.5 um, 2.5 to 10 um, > 10 um); it has no total-dust or PM10 flow. Combustion estimates
   (ethylene-1, power-generation-1, refinery-distillation-1), a sinter stack's PM10 and dust
   (iron-steel-1), and the dust of solids handling, prilling, kilns, potlines and furnaces (kraft
   recovery boiler, lime, aluminium, fertilisers, urea, silicon carbide, silicon metal) state a mass
   but no size.
3. **Emissions without a stated compartment.** aluminium-1, lime-1, npk-fertilizers-1,
   ammonium-nitrate-1, ammonium-sulfate-1 and silicon-metal-1 state no `link.elementary` for
   their dust: ADR 0053 does not look them up by CAS number.

Five more are zeros whose dataset says the release is "not estimated" or "not modelled"
(aluminium-1 `C`, pet-1 `PETU`, polyamide-6-1 `CYD` and `H2O`, polyethylene-1 `PEU`): missing
numbers by ADR 0053, not mapping questions.

Options considered:

- **Leave them gaps** (ADR 0053). Honest, but the preliminary inventories then miss most of the
  plants' VOC and particulate burden, and the missing part is unknown to a user.
- **Name another substance per process** (core's `elementary.flow`, a study's choice). The lasting
  home of a process's own choice, but core's crosswalk has only `nmvoc` and `particulate-matter-pm2.5`
  among these, and every study would decide the same question again.
- **Library rules, each a common practice with a cited basis** (chosen): organics as NMVOC by
  mass; reactive inorganics as the products they form in air, or as their element; dust split into
  the three size classes by a cited US EPA AP-42 size distribution. The mapping says which rule it
  applies, and the exported exchange says so too.

For the split, a single size class per dust stream was also considered; it is simpler but puts
all of a stream's mass in one class, which over- or understates fine particulate (the class
characterisation methods weigh most) by the whole of the other classes. A split by a published
distribution of the same kind of source is closer, and AP-42 gives one for most of these sources.

## Decision

**Organic species without a biosphere3 air flow of their own** count by their own mass as
"NMVOC, non-methane volatile organic compounds", in the sub-compartment the exchange states
(else unspecified). An organic compound is one of Directive 2010/75/EU (IED) Art. 3(44); it is
volatile if it has a vapour pressure of 0.01 kPa or more at 293.15 K, *or a corresponding
volatility under the particular conditions of use* (Art. 3(45)). The library reads that second
clause as the state at the release point: a compound that leaves a hot stack or vent in the gas
phase (phthalic anhydride and benzoic acid at about 20 ppm in a flue gas at 494 K, dibutyl
phthalate at 462 K, ethylene glycol at 483 K, caprolactam in the casting fumes) counts as NMVOC
although it is a solid or of low volatility at ambient. A compound the dataset states as solid
dust (urea of a prill tower) counts as particulate matter instead. This is the practice of the
emission inventories (the EMEP/EEA guidebook reports NMVOC as the non-methane organic compounds
that form photochemical oxidants, the UNECE CLRTAP definition; not re-read in this session): the
lump "NMVOC" stands for any of them. Not used: biosphere3's narrower lumps ("Hydrocarbons,
aliphatic, alkanes, unspecified", "Hydrocarbons, aromatic"), because methods characterise them
less consistently than NMVOC, and a species' own flow in another sub-compartment only (isobutane,
urban air close to ground), which would state a release height the dataset does not.

**Inorganic species without a flow** count as what carries their effect, by stoichiometry:

- a species that hydrolyses in moist air counts as its hydrolysis products that have a flow,
  by the balanced reaction (`basis: reaction`, with `reaction:`): POCl3 as H3PO4 and HCl, SOCl2 as
  SO2 and HCl (both as their datasets state), SCl2 and S2Cl2 as SO2 and HCl by the
  disproportionation of S2Cl2's hydrolysis (ASSUMED for SCl2); the elemental sulfur of the last two
  has no flow and is not counted (the entry says how much);
- a stable acid gas or a cyanide counts as its element or ion by mass (`basis: element`): HBr as
  "Bromine" (0.98754 kg per kg), HCN as "Cyanide" (0.96270 kg per kg, ecoinvent's flow for
  cyanide releases to air). Its acidity is not counted.

ADR 0053's sentence that "HCN is not counted as Cyanide, nor a diacetylene as NMVOC" is replaced
by these two rules.

**Dust and particulate matter of unknown size** splits into the three biosphere3 classes
(`basis: size`, factors summing to 1) by a size distribution of US EPA AP-42 (5th ed., Vol. I),
chosen in this order:

1. particulate matter of firing a gaseous fuel is all below 1 um (AP-42 1.4 Table 1.4-2 note c,
   natural gas; 3.1 Table 3.1-1 note a, gas turbines): the PM2.5 flow (ethylene-1,
   power-generation-1, refinery-distillation-1);
2. the AP-42 section's own distribution for the source and its control device, where given
   (10.2 recovery boiler with ESP; 11.17 lime kiln with fabric filter; 12.4 silicon metal furnace,
   uncontrolled and with baghouse; 12.5 sinter windbox with ESP, for a stated PM10 the split below
   10 um only);
3. else the uncontrolled distribution of the section (8.2 urea prilling, 8.3 ammonium nitrate
   prilling and granulation, 12.1 prebake cells) or of Appendix B.1 (8.4 ammonium sulfate dryer) or
   the generic category of Appendix B.2 (Table B.2-1 and B.2-2: category 4 for NPK granulation
   and SiC crushing), carried through the control device by Appendix B.2's own method (B.2.3:
   the mass in 0-2.5, 2.5-6 and 6-10 um times one minus Table B.2-3's collection efficiency).
   B.2 gives no efficiency above 10 um: the 6-10 um efficiency is taken (ASSUMED; a larger
   particle is collected at least as well, so the > 10 um share is if anything overstated). A
   device the dataset names as a "scrubber" without a type is B.2-3's medium-efficiency wet
   scrubber; a venturi, a fabric or bag filter and candle filters (as a mist collector) are their
   own rows. Where a section gives 5 um and not 6 um, its 5 um value stands for 6 um.

Each entry's `source` gives the table, the cumulative percentages and the arithmetic. The figures
are single facts of a US government work, in the public domain, recorded in our own form
(`lci/open/NOTICE.md`). A dust stream that sums sources of different kinds in one exchange
(iron-steel-1 `PM-unspecified`: the sinter stack's dust above 10 um, the cast house, hot stoves
and BOF) stays a gap: no single distribution describes it; the process should state one exchange
per kind of source.

**Compartment of dust without one.** Every one of these dust exchanges leaves by a vent, stack or
roof to the atmosphere (the flowsheet stream it cites), so it is an emission to air. The dataset
does not state it; the process's `lca/mappings.yaml` names the dust entry by an override
(ADR 0053: `biosphere:` with a `source` citing the stream and the decision). Its sub-compartment
is then unspecified: the build does not state a release height the dataset does not state. The
datasets are core's (`cheme assess lca`) and are not edited here; their `elementary:` is the
lasting fix.

**The capability** (`lci/mappings.yaml` `biosphere:`, schema `lci-mappings.schema.json`):

- an entry keeps `flow` (the first flow) and may add `factor` (kg of the flow per kg of the
  exchange, default 1) and `with:` (further flows, each `{flow, factor}`); either needs `basis:`
  (`size`, `reaction` with `reaction:`, `element`). `load_mappings` refuses an entry whose flows are
  to different compartments, a size split not summing to 1 within 1e-6, an element basis with
  more than one flow or a factor of 1 or more, and a basis on an entry that neither scales nor
  splits;
- an entry, and each item of `with`, may list `subcompartments:` (core's sub-compartment ids to the
  biosphere3 UUID of the same flow there); an exchange that states one of them
  (`link.elementary.subcompartment`) takes that flow, with biosphere3's categories, any other the
  entry's own flow, which must then be the unspecified one;
- the build exports one exchange per flow, each with the exchange's key, pedigree and lognormal
  spread around its own amount, and the column `atlas split` ("0.075 kg per kg of Na2SO4
  (biosphere.dust.kraft-recovery-boiler-esp, particle size split; ADR 0055)"), which
  `datapackage.json` carries as `flow.split`; an entry that scales or splits needs an exchange in
  kg; a market's loss may not name such an entry (an error);
- `check_mappings.targets` lists every flow and sub-compartment variant, so a recorded mapping
  check covers them.

## Consequences

- The strict build's gaps go from 85 to 35 (2026-12-13): 50 of the 56 emission gaps link. Left:
  the five "not estimated"/"not modelled" zeros and iron-steel-1 `PM-unspecified`. Eight declared
  zeros of other processes (HCN of dl-methionine-1, hydrogen-cyanide-1, methyl-methacrylate-1 and
  sodium-cyanide-1; ethylene glycol of ethylene-oxide-1; isobutane of fcc-1; phthalic anhydride of
  phthalimide-1; benzoic acid of plastic-pyrolysis-1) now link by CAS at amount 0 instead of being
  advisories.
- NMVOC is a lump: a method that characterises a species (phthalic anhydride's toxicity, ethylene
  glycol's) sees only its photochemical ozone formation. Species-specific flows would be better
  where a method has them; biosphere3 does not.
- A size split is an estimate from a generic distribution of the same kind of source, rated C or
  D by AP-42 and from the 1980s; the plant's own measurements, when a study has them, belong in its
  dataset (core) and replace it. The fertiliser and urea splits rest on assumed scrubber
  efficiencies. The lime split uses a rotary kiln's distribution for a shaft kiln.
- The species counted as their products or element lose what the products do not carry
  (the elemental sulfur of the sulfur chlorides, HBr's acidity).
- Thirteen processes' `lca/mappings.yaml` gain overrides: each starts that plant's CI job.
- Core's crosswalk could hold the NMVOC and size rules as crosswalk entries with `elementary.flow`
  per study, and a split as a crosswalk feature; the library's entries would then move there.

## Amendment (2026-12-13): basis volume

biosphere3's Water to air is in m3, not kg. An exchange of water vapour in kg therefore needs a fourth
basis, `volume`. It counts the mass as the volume of liquid water, as one flow at `factor` 0.001 m3
per kg, exported in cubic meter. The entry is refused if it has more than one flow. The first user is
`water-vapour-air`, named by polyamide-6-1's dryer purge (#309, wave 9). Tests:
`tests/test_lci_biosphere_split.py` (the volume cases, and the unit check that expects m3 for
`basis: volume`).

## Evidence

- Issues #309, #1801.
- `scripts/build_lci.py`: `_entry_flows`, `_biosphere_entry_problem` (called by `load_mappings`),
  the end of `Linker.elementary`, the `more` parts in `build_activities`, the market loss check;
  `scripts/check_mappings.py` `targets`; `scripts/lci_activities.py`;
  `schemas/lci-mappings.schema.json`.
- `tests/test_lci_biosphere_split.py`: a size split exports one exchange per class with its share
  and the `atlas split` text; a stated sub-compartment takes its flow, an unlisted one the entry's
  own; a reaction and an element scale the exchange; the datapackage and the unallocated form carry
  every part; the nine refusals of `load_mappings`; a split needs an exchange in kg; the mapping
  check lists every part and variant; every flow and variant of the library's entries is the
  biosphere3 flow (name, categories, kg) its UUID names in bw2io's bundled list.
- `lci/mappings.yaml` `biosphere:` block "Wave 8A"; `lci/open/NOTICE.md` (AP-42).
- US EPA AP-42, 5th ed., Vol. I: sections 1.4 (7/98; revised 4/26), 3.1 (10/96), 8.2, 8.3, 10.2,
  11.17, 12.1, 12.4, 12.5 (reformatted 1/95) and Appendices B.1 and B.2 (9/90, reformatted 1/95),
  https://gaftp.epa.gov/ap42/ (read as PDF text, 2026-12-13).
- Directive 2010/75/EU, Art. 3(44) and 3(45), https://www.legislation.gov.uk/eudr/2010/75/article/3/adopted
  (read 2026-12-13).
