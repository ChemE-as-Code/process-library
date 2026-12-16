# 0068. A process that re-delivers a product is not its producer

- **Status:** Proposed, 2026-12-16
- **Deciders:** the maintainer asked for the fix (#1869, CI); drafted by an agent session, the
  details below are the session's, recorded for review
- **Scope:** the LCI pipeline: `scripts/build_lci.py` (`build_activities`, `atlas_alternative`),
  `schemas/lci-mappings.schema.json`, docs/markets.md

## Context

Adding ammonia-terminal-1 (a refrigerated storage and ship-loading terminal) put a second
process with an ammonia product beside ammonia-1. The build then saw two Atlas producers of
ammonia, and every consumer that names the slug `ammonia` without a plant (nitric-acid-1 and
three brine and ice-water utilities) was told "several Atlas producers: the market is used, and
does not take ammonia-terminal-1". The strict build failed four times.

A terminal receives ammonia that a synthesis plant made and delivers it again. What the
library's markets model is exactly that step, from the plant gate to the consumer (docs/markets.md),
so the terminal is distribution, not production. The library already has one such exclusion,
ADR 0059 decision 8: a plant's exported electricity or steam is never an automatic producer of the
grid or site commodity, found by the product's chemical (`exported_energy`). That rule is
specific to two energy carriers and cannot be declared by a process.

Options: (a) list the terminal as a supplier of the ammonia markets: its stock already contains
the ammonia that ammonia-1 produced, so a production mix would count it twice, and the market's
own transport leg would be counted again; (b) let a process declare that its product is not an
automatic producer; (c) pin ammonia-1 in each of the four consumers, which hides the symptom,
edits unrelated processes, and fails again at the next ammonia consumer.

## Decision

1. **A product exchange with `atlas: false`** in a process's `lca/mappings.yaml` is never an
   automatic Atlas producer of its chemical. `build_activities` marks its row `not_producer`;
   `atlas_alternative` (`prefer_atlas`) and the open background's Atlas plants
   (`_open_atlas_plants`) skip such rows, as they skip `exported_energy` rows. The key is the
   same `atlas: false` an input already uses to say "never linked inside the Atlas": on an input
   it keeps the exchange out of the Atlas, on a product it keeps the product out of the default
   supply.
2. **Only an explicit pin links it** (`link.dataset`), as for exported energy. The dataset,
   its flows and its LCI export are unchanged.
3. **Use it for a process that does not make what it delivers**: storage, transfer and loading
   terminals. The process declares it with a `source:` saying so; a conversion plant or a
   purification plant that makes its product is a producer and does not use it. A market never
   takes such a process as a supplier, which stays an explicit `process:` entry of a market
   file, so the same ammonia is not counted in a mix and again in the terminal.
4. ammonia-terminal-1 declares `product:SHIP` this way (its DESIGN.md D-014).

## Consequences

The next ammonia consumer links to the ammonia market without any change, and a further
terminal (LNG, hydrogen, chlorine) needs one line in its own mappings, not edits to its
consumers. The mark is declared by a person; the build does not infer it, because a
purification plant also takes a chemical in and gives it out. A terminal that is the only
supplier of a chemical in the library is then not found by an automatic link either, and a
consumer that wants it pins it; that is intended, since the build does not know the ammonia's
origin.

## Evidence

`scripts/build_lci.py` (`build_activities`, `atlas_alternative`, `_open_atlas_plants`);
`processes/ammonia-terminal-1/lca/mappings.yaml`; `tests/test_utilities.py::test_the_library_builds_strict_with_the_utilities`
(0 errors, 0 strict failures); `tests/test_build_lci.py` (`test_a_product_marked_not_a_producer_is_not_a_default_link`).
