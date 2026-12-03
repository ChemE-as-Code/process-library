# 0042. An output links only to a treatment or a cut-off exclusion, never to a supply

- **Status:** Proposed, 2026-12-03
- **Deciders:** the owner, as the library's maintainer (drafted by an agent session for issue #596)
- **Scope:** the LCI pipeline: `scripts/build_lci.py` (`Linker.resolve`, `takes_output`,
  `service`, `atlas_alternative`), the shared mappings `lci/mappings.yaml` and their schema
  `schemas/lci-mappings.schema.json` (`technosphere.<id>.treatment`). It sharpens the linking
  order of [ADR 0008](0008-brightway-workbook-linked-by-name.md) and the gap rule of
  [ADR 0022](0022-lci-gaps-for-unpublished-processes-and-per-process-mappings.md) and
  [ADR 0026](0026-public-processes-may-be-preliminary.md), which stay as they are.

## Context

The build links a dataset exchange to the technosphere by, in this order, an override's `use`,
the exchange's own `link`, the chemical slug of its inventory key (`process.yaml`
`chemistry.*.inventory_key`) and its `link.factor` (ADR 0008, ADR 0022). It did so without
looking at the exchange's direction. A positive technosphere exchange in Brightway is a
consumption, so an **output** linked to a product's supply was exported as that product
**bought in**, and `--strict` passed (#596). On `main` before this decision:

- `4-aminophenol-1` `product:VENT`: the hydrogen purged to the vent stack (its inventory key
  names the chemical hydrogen) was exported as 0.000159 kg of hydrogen per kg of product bought from
  "market for hydrogen, gaseous, low pressure";
- `hydrogen-1` `product:BD`: the boiler blowdown (slug `water`) was exported as 0.190 kg per kg
  of hydrogen of "market for water, deionised" bought in;
- `mto-olefins-1` `product:HPS`: the exported HP steam, mapped explicitly with `use: steam-heat`,
  was exported as 0.285 kWh of steam heat bought in per kg of each hydrocarbon product (27.5 MWh
  per hour of operation), although its study keeps the export without a burden (D-012).

`ethylene-1` and `acrylonitrile-1` had already found the trap for their exported steam
(d53dd620) and avoided it by leaving the export unmapped; the review of #594 found it again for
an ammonia vent. Outputs that do belong in the technosphere were linked the same way and are
correct: heat rejected to cooling water, wastewater to treatment and solid waste to landfill
(over 200 outputs on `main`), each a service the plant buys for its output.

Options considered:

1. **Drop the inventory keys of outputs in `_discover`.** Fixes the implicit case only, loses
   the substance of a waste (which the registry and the properties checks use), and leaves an
   explicit `use:` of a supply for an output (mto-olefins-1) unchecked.
2. **Allow outputs only for registry utilities** (as the Atlas alternative did). Steam and
   electricity are utilities too, so an exported steam would still be booked as bought in.
3. **This design**: the mapping says which technosphere entries take outputs; every other entry
   is a supply, and an output never links to one.

## Decision

- **Treatment entries.** A shared technosphere entry that takes a plant's outputs says so with
  `treatment: true` (`schemas/lci-mappings.schema.json`). Today: `cooling-water` (heat rejected),
  `wastewater` and `wastewater-treatment`, and `inert-waste-landfill`. Every other entry is a
  **supply** (a market or a producer of a product).
- **An output links only to a treatment entry or a cut-off exclusion** (which is not exported),
  and in the substitution variant also to a credit of `substitution.technosphere`. This is the
  rule for wastes and vents. An exported utility or fuel (steam, heat, electricity, a fuel gas)
  is not resolved by a link at all: it is a co-product (docs/system-model.md section 2),
  allocated by energy or exergy in the cut-off build and credited only in the substitution
  variant; until a process does so, it is a gap. "Output"
  means a dataset exchange of type `output` with an amount of zero or more; a negative output
  linked to a supply is an avoided-burden credit, which the cut-off build refuses by its sign and
  the substitution variant takes, as before.
- **An explicit mapping to a supply is an error**, in every build: an override's `use:` or the
  dataset's `link.factor` naming a supply for an output, or an override's `dataset:` (or the
  dataset's `link.dataset`) naming an Atlas product that is not a treatment service (a utility
  of the registry whose technosphere entry is a treatment). The message names the exchange and says
  it would be booked as bought in.
- **An implicit link is a reported gap.** When an output's inventory-key slug (or registry name)
  maps to a supply, the key names the output's substance, not where it goes: the exchange is a
  gap (ADR 0022, ADR 0026), exported unlinked with the reason, listed in `lci/gaps.json`, and its
  process is marked preliminary. It is not an error, so an entry may name a vent's substance
  without breaking the build. What resolves the gap depends on the output: a waste or vent gets
  a treatment entry, a cut-off exclusion with its decision, or its emissions; an exported
  utility or fuel becomes a co-product of the allocation (or a credit in the substitution
  variant).
- **No Atlas alternative for a supplied utility.** `prefer_atlas` links an output inside the
  Atlas only when it is a service (`Linker.service`: a registry utility whose technosphere entry
  is a treatment): heat to cooling water, wastewater to treatment; never an exported steam to
  the steam boiler.
- An output's own `link.activity` (a Brightway activity named by the dataset) and
  `link.biosphere` are explicit choices of a treatment or an elementary flow and are not checked.
- `resolve` errors are reported once per exchange, not once per co-product activity.

The three entries above are corrected in the same change: `hydrogen-1`'s blowdown links to the
shared `wastewater` treatment (as `power-generation-1`'s blowdown does); `mto-olefins-1`'s
exported steam loses its `use: steam-heat` and becomes a reported gap, as `ethylene-1`'s and
`acrylonitrile-1`'s are, until it is allocated as a co-product (below); `4-aminophenol-1`'s vent is
a gap again, as its `lca.yaml` already said ("an emission of hydrogen to air", not yet modelled).

## Consequences

- An output can no longer be booked as a purchase by a slug or a mapping, and a curator sees
  the attempt as an error or a gap with the reason instead of a passing build.
- The strict and public builds of `main` gain two gaps (4-aminophenol-1 `product:VENT`,
  mto-olefins-1 `product:HPS`; 574 to 576), and hydrogen-1 `product:BD` moves from the water
  supply to wastewater treatment. 4-aminophenol-1 and mto-olefins-1 were preliminary already;
  hydrogen-1 stays without gaps. No other output of the library changes link.
- A new treatment or disposal entry (incineration, hazardous waste, a flare) must carry
  `treatment: true`, or outputs mapped to it are refused. A wrongly flagged supply would
  reintroduce the bug; the flag is reviewed with the entry.
- Exported steam stays a gap where a process keeps it outside its allocation. The library's
  rule already says how to resolve it (docs/system-model.md section 2: a co-product allocated
  by energy or exergy in the cut-off build, credited only in the substitution variant), and
  hydrogen-1 does so with its export steam (exergy, D-013). **Open maintainer decision:** whether
  mto-olefins-1 (D-007, D-012) and ethylene-1 (D-015, D-016) move their exported steam into an
  energy or exergy allocation, which changes their per-kg figures. Until then the gap stays;
  this ADR makes no such decision.
- Only a utility whose technosphere entry is a treatment is a service an output may link to
  inside the Atlas (`Linker.service`); the registry kind alone does not say which utilities are
  sinks (instrument air is a utility, but a supply). The sinks without a background entry today
  (chilled water, flare gas) stay gaps, and cannot be pinned to an Atlas utility, until their
  entry is added with `treatment: true`.
- The rule reads the exchange's type and sign only; core's `treatment:` block on an exchange
  (kind, route) is not used yet. It could later select the treatment entry by route.

## Evidence

- Issue #596 (found in the review of #594).
- `scripts/build_lci.py`: `_outgoing`, `Linker.takes_output`, `Linker.service`,
  `Linker.refuse_supply`, the direction checks in `Linker.resolve` and `atlas_alternative`.
- `schemas/lci-mappings.schema.json` (`technosphere_entry.treatment`); `lci/mappings.yaml`
  (the four treatment entries and the lookup-order comment); the fixture
  `tests/fixtures/library/lci/mappings.yaml`.
- Tests in `tests/test_build_lci.py`: an output whose slug maps to a supply is a gap, unlinked,
  with no Atlas link, in the strict and the public build; an override `use`, a `link.factor` and
  an Atlas `dataset` that link an output to a supply are errors (once per exchange); an output
  links to a treatment entry and is refused once the flag is removed; an output to a cut-off
  exclusion is left out; no override of the library links an output to a supply.
- `processes/hydrogen-1/lca/mappings.yaml`, `processes/mto-olefins-1/lca/mappings.yaml` and
  their `lca.yaml`, `DESIGN.md` (dated amendments) and regenerated `lca/` files.
