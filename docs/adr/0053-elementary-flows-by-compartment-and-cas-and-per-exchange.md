# 0053. An elementary flow is found by the exchange's compartment and CAS number, or named per exchange

- **Status:** Proposed, 2026-12-13
- **Amended by:** [ADR 0055](0055-emissions-without-a-flow-of-their-own-count-as-nmvoc-products-or-size-classes.md),
  2026-12-13: a species without a flow of its own, and dust without a stated size, are mapped by its
  rules (NMVOC, products in air or element, AP-42 size split) instead of staying gaps
- **Deciders:** the owner, as the library's maintainer (drafted by an agent session for #309 and
  #1790)
- **Scope:** the LCI pipeline: `scripts/build_lci.py` (`Linker.elementary`, `Linker.resolve`,
  `build_activities`, `Report.declared_zeros`, `DECLARED_ZERO_PROVENANCE`,
  `load_mappings`, `check_overrides`, `_stated_compartment`, `_biosphere_key`, `_cas_valid`,
  `COMPARTMENT_CATEGORY`), `lci/mappings.yaml` `biosphere:` and the exchange overrides of
  `lci/mappings.yaml` and `processes/<id>/lca/mappings.yaml`, with their schemas
  (`schemas/lci-mappings.schema.json` `biosphere`, `$defs/biosphere_id`,
  `$defs/exchange_override.biosphere`; `schemas/lci-process-mappings.schema.json`). It extends
  the per-process overrides of [ADR 0022](0022-lci-gaps-for-unpublished-processes-and-per-process-mappings.md)
  and the gap rules of [ADR 0026](0026-public-processes-may-be-preliminary.md).

## Context

An emission or a resource of a dataset (`lca/dataset.yaml`, written by core) links to a
biosphere3 flow by the first of: the flow identity core gives it (`flow:`, from core's curated
crosswalk by CAS number, compartment and origin), the dataset's `link.biosphere`, a curated
`biosphere:` entry of `lci/mappings.yaml` keyed by the exchange's component id
(`<component>/<origin>`, else `<component>`). Anything else is a gap. On 2026-12-13 the strict
build had 218 elementary gaps (#309).

Component ids are a process's own names. The same id means different substances in different
processes: `AA` is acrylic acid (acrolein-1, acrylic-acid-1, acrylonitrile-1), adipic acid
(adipic-acid-1), acetic acid (maleic-anhydride-1) and acetaldehyde (pet-1); `ACR` acrolein or
acrylic acid; `ACH` acetaldehyde or acetone cyanohydrin; `MA` maleic anhydride or methyl acetate;
`PCE` tetrachloroethylene or a polycarbonate end group. A library-wide entry keyed by such an id
is wrong somewhere, and a per-process override (`processes/<id>/lca/mappings.yaml`) could not
name a biosphere flow at all. A component-id entry also says nothing about the compartment: its
flow is to air, or to water, whatever the exchange states. One did go wrong: the `Na2SO4` entry
(dissolved solids to fresh water, for chlor-alkali-1's effluent) also linked kraft-pulp-1's
recovery-boiler dust, which its dataset states goes to air.

The exchange carries its own identity: core writes its `cas` (1018 of the 1078 emissions and
resources on 2026-12-13) and, when the study states the receiving compartment, `link.elementary`
(`compartment`, default air; `subcompartment`; `origin`). Core identifies a flow by exactly that
triple (`domains/assessment/lca/elementary.py`), and it never guesses a compartment: an emission
without `elementary` has none ("a drain is water, a vent is air"). The carbon origin (fossil,
biogenic) is `link.elementary.origin` only, fossil when not stated; the exchange's own `origin`
field is where its number comes from (measured, simulated, literature) and is never read as the
carbon's origin (amended 2026-12-13, after review).

Options considered:

1. **An override naming a curated entry, entries keyed by substance name** (`biosphere:
   ethylamine`). Explicit, but every exchange needs an override line in its process's
   `lca/mappings.yaml` (about 100 lines over about 50 processes for the 2026-12-13 list, each
   starting that plant's CI job), and nothing checks the named substance against the exchange.
2. **Entries keyed by CAS number alone.** One entry serves every process, but a CAS number does
   not say the compartment: the same salt can be dust to air or dissolved in an effluent.
3. **Entries keyed by receiving compartment and CAS number, matched against what the dataset
   states, plus an override for what the dataset does not state** (chosen). The key is core's own
   identity triple; the override covers an exchange without a stated compartment and any curated
   exception, and it is checked against what the exchange does state.

## Decision

- **A `biosphere:` entry may be keyed `<compartment>:<CAS>`**, optionally `/<origin>`
  (`air:79-10-7`, `water:7647-14-5`, `air:124-38-9/fossil`); compartment one of `air`, `water`,
  `soil`, `resource` (core's `Compartment`), the CAS number without leading zeros
  (`$defs/biosphere_id`). `load_mappings` refuses a key whose CAS check digit is wrong, and one
  whose flow's first category is not the compartment's (`air`, `water`, `soil`,
  `natural resource`; `COMPARTMENT_CATEGORY`). The CAS number is the exchange's: the flow may be
  another substance's when biosphere3 has none of its own and the entry's `source` says why
  (p-xylene as the isomer group "Xylene", as the existing `PX` entry).
- **The build matches it only when the exchange states both** its `cas` and its receiving
  compartment (`link.elementary`; `compartment` absent there means air, core's default;
  `_stated_compartment`). An exchange without `link.elementary` is not looked up by CAS: the build
  does not guess a compartment either. The gap's reason says which case it is.
- **Order, after the dataset's identity and `link.biosphere`:** the entry the exchange's override
  names, `<component>/<origin>`, `<component>`, `<compartment>:<CAS>/<origin>`,
  `<compartment>:<CAS>`. The component-id keys stay first, so no exchange that linked before
  links elsewhere now.
- **A curated entry to another compartment than the one the exchange states does not apply**
  when it is found by lookup (component id or CAS): the lookup goes on, and a gap names the
  entry it passed over. This is the one change to an existing link: kraft-pulp-1's `Na2SO4` dust
  is a gap now instead of dissolved solids in water.
- **An exchange override may name the entry: `biosphere: <entry id>`** (`$defs/exchange_override`,
  in `lci/mappings.yaml` `exchanges:` or `processes/<id>/lca/mappings.yaml`), with a `source`
  (required with it), not together with `use`, `dataset` or `chemical`. It is for an exchange
  whose dataset states no compartment (the curator states it by naming an entry of that
  compartment, after checking the stream), or whose component id would find the wrong entry.
  Each of these is an error, in every build: an entry that does not exist (`check_overrides`);
  an override on an exchange that is not an emission or a resource, or on a free one; on an
  exchange with a biosphere3 identity or a `link.biosphere` (the override could not apply); an
  entry to another compartment than the stated one; a `<compartment>:<CAS>` entry of another CAS
  number than the exchange's; an `/<origin>` entry of another origin than the exchange states.
- **What the library maps:** an emission to the flow of the same substance in biosphere3 as
  shipped with bw2io (ecoinvent elementary flows 3.9), in kilogram, air or water as the stream
  is, `air` unspecified for a vent or stack (as the existing entries: the build does not refine
  the subcompartment). Not mapped, left a reported gap: a species without a flow of its own
  (also when biosphere3 has it only in another compartment or only "urban air close to ground",
  as isobutane), dust without a stated size (and a total PM10, which is two biosphere3 flows),
  water in kg (biosphere3 counts it in m3; the build does not convert an entry's unit).
- The step of 2026-12-13 adds eleven `<compartment>:<CAS>` entries to `lci/mappings.yaml`
  (acrylic acid, acetaldehyde, acrolein, acrylonitrile, monoethanolamine, pyrene, acetic acid,
  methyl acetate, NOx under CAS 11104-93-1, tetrachloroethylene, p-xylene) and the first two
  overrides (catalytic-reforming-1 `emission:PCE` and `emission:A8`, regeneration vent S34).
- **A declared zero is not a gap** (amended 2026-12-13). An exchange of amount exactly 0 whose
  provenance is `calculated` or `given` (`DECLARED_ZERO_PROVENANCE`: a flowsheet's result or a
  stated datum) and that has no flow identity or mapping is a known zero, not a missing
  contribution: the build leaves it out of the export (it would carry no amount; the activity's
  comment lists it under "Not exported", as a free or pass-through exchange), records it in
  `Report.declared_zeros`, logs an advisory ("declared zero, no flow identity: not exported, not
  a gap"; it does not fail `--strict`) and a summary line, and does not count it in the gap totals,
  `lci/gaps.json`, `atlas gaps` or `preliminary`. A zero of another provenance (`assumed`,
  `estimated`, or none stated, core's default being assumed) may be a placeholder and stays a gap:
  lime-1's `consumable:refractory-lining` is 0 because "no amount sourced". A zero whose dataset
  says the release exists but is not quantified (`link.missing` says it is "not estimated" or "not
  modelled": aluminium-1's escaping CO, polymer dust of pet-1 and polyethylene-1) is a missing
  number, not a known zero, and stays a gap too (8 exchanges on 2026-12-13). Only a flow nothing
  names (no mapping, no flow identity: `GapError.unmapped`) can be a declared zero; a link the
  build refuses (an output to a supply, ADR 0042; a carrier outside its range, ADR 0048) stays a
  gap at amount 0 with its own reason. An override naming a `natural resource` entry for an
  emission, or another entry for a resource, is refused. The rule sits in the
  one handler of `GapError` in `build_activities`, which serves an emission or resource without a
  flow identity and a technosphere exchange without a mapping alike; the semantics are the same
  (an amount of 0 contributes nothing whatever it would link to), so both are handled. Not
  handled: an exchange mapped to an estimate proxy the build cannot use, and an exchange without
  an open target in the open variant (`OpenGap`): other code paths, and their gap says something
  about the mapping, not only about the exchange.

## Consequences

- One entry per substance and compartment serves every process that states its compartment and
  CAS number, without touching the processes' files and their CI jobs; an ambiguous component id
  is never decisive for those.
- The strict build's elementary gaps go from 218 to 202 (17 linked, 1 added by the compartment
  check), then to 52 with the declared-zero rule: 150 calculated zeros (template components a
  flowsheet carries at 0 kg) are advisories now; all gaps go from 750 to 584, and the preliminary
  processes from 149 to 145. No technosphere exchange qualifies today (the three zero inputs
  without a mapping, cyanocobalamin-1's two heat inputs and lime-1's refractory lining, state no
  provenance and stay gaps). One elementary gap of amount 0 stays for the same reason
  (hydrogen-peroxide-1 `emission:DIBC`). The 51 with an amount are dust without a stated size (iron-steel-1, lime-1,
  npk-fertilizers-1, aluminium-1, silicon-carbide-1, silicon-metal-1, ammonium nitrate and
  sulfate, urea, the `PM` of five combustion estimates, kraft-pulp-1's Na2SO4) and species
  without a biosphere3 flow (diacetylene, HCN, undecane, 1,2,4-trimethylbenzene, isobutane,
  ethylene glycol, maleic and phthalic anhydride, benzoic acid, dibutyl phthalate, caprolactam,
  HBr, POCl3, the sulfur chlorides, nitromethane). HCN is not counted as "Cyanide", nor a
  diacetylene as NMVOC: another substance or a lump is a choice for the process (its study's
  `elementary.flow`, core's crosswalk), not for this lookup.
- A dataset that states its compartment for more emissions makes more of them match: the lasting
  fix of a compartment-less emission is `elementary:` in the process's `lca.yaml` (core), not an
  override here.
- The CAS lookup trusts the dataset's `cas`; a wrong CAS number in a process links a wrong flow,
  as a wrong component id did before. The library's entries keyed by component id stay; moving
  them to `<compartment>:<CAS>` keys would make them compartment-checked by key too, and is left
  open.
- Consistency with [ADR 0029](0029-no-total-when-every-contribution-is-a-gap.md): that rule (no
  total where every contribution is a gap) reads core's `lca/results.csv` and `lca/gaps.csv` in
  the catalog and is not changed. It and this rule agree: a gap makes a total unknown, a declared
  zero does not, since it adds nothing to any total. A process whose only gaps were declared zeros
  is no longer preliminary in the LCI build and the catalog (`lci/gaps.json`).
- A zero that is wrong (a flowsheet that should carry the species) is no longer flagged as a gap;
  it shows as an advisory, and its process's balance and study own it, as for any other amount.
- Core's crosswalk is the better home for these identities (the dataset would carry them, and
  core's own results would count them); the entries here can move there and then be removed.

## Evidence

- Issues #309 (map all LCI gaps) and #1790.
- `scripts/build_lci.py`: `Linker.elementary`, the override checks at the top of
  `Linker.resolve`, `check_overrides`, `load_mappings`; `schemas/lci-mappings.schema.json`,
  `schemas/lci-process-mappings.schema.json`.
- `tests/test_build_lci.py`: an emission stating its compartment links by CAS, one without does
  not, a CAS or component entry of another compartment does not apply, the component entry
  still comes first, an override names an entry and comes before the component entry, the six
  errors of an override that cannot apply, a CAS key with a wrong check digit, compartment or
  prefix, and the schema errors of an override; a declared zero (calculated or given) is an
  advisory and not exported, for an emission and an input, and a zero assumed, estimated or
  without a provenance stays a gap.
- `lci/mappings.yaml` `biosphere:` (step of 2026-12-13, by compartment and CAS);
  `processes/catalytic-reforming-1/lca/mappings.yaml`.
- `lci/README.md` (Linking).
