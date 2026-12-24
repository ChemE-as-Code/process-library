# 0043. A dataset link may count one component of the linked product, checked against its composition

- **Status:** Proposed, 2026-12-03
- **Deciders:** the owner, as the library's maintainer (drafted by an agent session for issue #631)
- **Scope:** the LCI pipeline: the exchange overrides of `lci/mappings.yaml` and
  `processes/<id>/lca/mappings.yaml` (`schemas/lci-mappings.schema.json` `$defs/exchange_override`
  and `$defs/content`, `schemas/lci-process-mappings.schema.json`), `scripts/build_lci.py`
  (`Linker.resolve`, `Linker.counted`, `Linker.content_problem`, `CONTENT_TOLERANCE`) and
  `scripts/lci_activities.py` (`atlas.content`). It extends the per-process overrides of
  [ADR 0022](0022-lci-gaps-for-unpublished-processes-and-per-process-mappings.md) and reuses the
  `content` and its check from [ADR 0039](0039-estimate-proxies-may-name-library-products.md),
  which it leaves unchanged.

## Context

An exchange override's `dataset: {path, product}` links an exchange to an Atlas producer kg for
kg. lime-1's Tier 2 product `product:quicklime` is commercial quicklime with 93.6 wt% CaO (its
stream S9, `CAO: 0.936117` in its dataset's composition), while six consumers count pure CaO in
their own flowsheets: alumina-1 `feed:LIME`, hydrogen-fluoride-1 `feed:LIME`, kraft-pulp-1
`feed:CAO`, lactic-acid-1 `feed:LIMEF`, titanium-dioxide-1 `feed:LIME` and waste-incineration-1
`feed:CAO`. Kg for kg, each understated its lime burden by about 7 % (1/0.936 = 1.068 kg of
quicklime per kg of CaO), which their `lca.yaml` notes and mapping sources stated until this
decision (lime-1 DESIGN.md D-014, the review of #627).

Options considered (#631):

1. **An ADR 0039 estimate proxy with a `content`.** It checks the content, but it stands for a
   `chemical` (here calcium-oxide), and lime-1 is the library producer of calcium-oxide, which
   always takes precedence: the link would fall back to kg for kg, and the exchange would be
   marked an estimate although it links the real producer.
2. **An exception to ADR 0039's precedence** when the producer's grade differs from what the
   consumer counts. It would make a proxy (an estimate, penalised) of a direct link to a modelled
   plant, and complicate a rule every proxy depends on.
3. **A component basis for lime-1's functional unit** (1 kg of CaO contained). Core 1.13.0 cannot
   express it: the `lca.yaml` functional unit and the dataset's product exchange are in kg of the
   product stream, with no component basis.
4. **A free `factor` on the link.** Simple, but a number taken on trust, which drifts silently
   when the producer's composition changes.
5. **A `content` on the link** (chosen): the form of ADR 0039's proxy inputs, checked against
   the composition the producer states, so the factor follows from the producer's own data.

## Decision

- **An exchange override that links an Atlas product (`dataset:`) may add `content: {component,
  fraction}`** beside it (`$defs/exchange_override`; the schema requires `dataset` with it, so a
  `use:` link cannot carry one). `component` is the key of the component in the product
  exchange's `composition.fractions`, `fraction` its mass fraction there (`$defs/content`, now
  shared with ADR 0039's proxy inputs). It says: the exchange counts that component, and the
  product is a mixture that holds it at that fraction.
- **The build links 1/fraction kg of the product per kg the exchange counts.** The exported
  amount (workbook, `datapackage.json`, the multi-output formats) is the consumer's amount
  divided by the fraction; the exchange carries `atlas content` (workbook column) and
  `atlas.content` (`datapackage.json`) with the component, the fraction and the factor.
- **The content is checked, never taken on trust** (`Linker.counted`), each failure an error in
  every build (so `--strict` and `--public` fail too):
  - the component must be in the composition the linked product states, with that fraction
    within `CONTENT_TOLERANCE` (0.0001, the tolerance of ADR 0039, now one constant for both;
    `Linker.content_problem`, shared with `check_estimate_proxies`); a component the composition
    does not state, or a product with no composition, is refused;
  - the exchange is an input that the build links: a content on a free exchange, an output, an
    emission or a resource is refused before anything else, since it would otherwise be ignored
    silently (a free exchange is skipped, an emission or resource links the biosphere);
  - the product is in kilogram (a mass fraction scales mass);
  - the consumer's own stated composition, if it states one, is that component alone (matched
    by its key in either case, or by its formula: lime-1's `CAO` is alumina-1's `CaO`), so that
    the exchange's amount is the component's mass. A consumer that counts another grade of the
    mixture (93 % acid from a 98.5 % producer) is not this case and is refused; an exchange
    without a composition is taken at its word.
- **Without a `content` nothing changes**: a `dataset` link stays kg for kg.
- **Where the factor acts.** In the Atlas LCI build only (`scripts/build_lci.py`). The
  consumer's own `lca/dataset.yaml`, written by core (`cheme assess lca --write`), keeps its
  amount of the component and does not read the library's mappings: `cheme assess lca --write`
  changes only the consumer's note text, not its amounts or results.
- The six CaO consumers above link `product:quicklime` with `content: {component: CAO, fraction:
  0.936117}`, their mapping sources and `lca.yaml` notes say so, and the "understated by about
  7 %" wording is removed from them, from lime-1's README and from titanium-dioxide-1's stream S40
  source (a dated amendment to lime-1 DESIGN.md D-014 records the change).

## Consequences

- The six consumers' lime input rises by 1/0.936117 = 1.068243 in the strict and the public
  build (e.g. alumina-1 0.052 to 0.0555486 kg per kg of alumina, lactic-acid-1 0.372762 to
  0.398200 kg per kg); no other exchange of the library changes.
- A curator can link a purchased grade to a producer of another grade without an estimate proxy,
  and the factor follows the producer: when lime-1's CaO fraction moves by more than 0.0001 (a
  new calcination degree or stone), the build refuses the six links until their `fraction` is
  updated. That is intended (the number is stated twice, so a change must be seen), but it makes
  a producer's composition change a multi-process edit.
- The rule counts one component on a mass basis. A consumer that counts a solution of another
  strength than the producer's (lactic-acid-1's 93 wt% acid from sulfuric-acid-1's 98.5 wt%)
  still links kg for kg with its stated overstatement;
  generalising to "consumer fraction / producer fraction" is left open, as is a content on a
  dataset's own `link.dataset` (core's contract has none).
- The burden that rides along is the producer's whole product: the 6.4 % that is not CaO
  (residual CaCO3, MgO, inerts) is bought with it, which is physically right for a plant that
  buys commercial lime but counts its CaO.
- Core's results for the consumers (`lca/results.*`) still have the lime as a declared gap with
  the note; only the Atlas build links it. Should core gain a component basis on a functional
  unit or a link, the `content` could move there.

## Evidence

- Issue #631 (found in the review of #627, lime-1 Tier 2).
- `schemas/lci-mappings.schema.json` (`$defs/exchange_override.content`, `$defs/content`),
  `schemas/lci-process-mappings.schema.json`.
- `scripts/build_lci.py`: `CONTENT_TOLERANCE`, `Linker.content_problem`, `Linker.counted`, the
  content branch of `Linker.resolve`, the `amount factor` in `build_activities`, the
  `atlas content` column; `scripts/lci_activities.py` (`atlas.content`).
- `tests/test_lci_dataset_link_content.py`: the 1/fraction scaling in the workbook and
  `datapackage.json`, a link without content kg for kg, a fraction the product contradicts, a
  component it does not state and a product without a composition (errors, once per exchange),
  the tolerance, a consumer that does not count the component alone, a match by formula, a
  content without `dataset`, a content on an output, an emission, a resource and a free input or
  emission, a product not in kilogram, and the six library consumers' contents against
  lime-1's dataset. `tests/test_lci_estimate_proxies.py` still passes on the shared check.
- The six consumers' `lca/mappings.yaml`, `lca/lca.yaml` and regenerated `lca/` outputs;
  `processes/lime-1/DESIGN.md` D-014 (amendment), `README.md`, `PROGRESS.md`;
  `processes/titanium-dioxide-1/process/flowsheet.yaml` (S40), `DESIGN.md` SRC-3, BFD/PFD.
