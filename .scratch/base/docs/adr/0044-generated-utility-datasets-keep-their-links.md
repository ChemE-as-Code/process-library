# 0044. A generated utility dataset keeps its operating range and its water accounting

- **Status:** Proposed, 2026-12-03
- **Deciders:** the coordinator (overnight agent run; for the maintainer's review)
- **Scope:** the LCI pipeline (`scripts/build_lci.py`)

## Context

`utility-steam-ng-boiler` and `utility-cooling-tower` moved from hand-written Tier 1 datasets to
Tier 2 datasets that `cheme assess lca --write` derives from a balanced flowsheet. Generated
datasets are never edited by hand. Two things the hand-written datasets stated, and the build
relied on, are not in what core 1.13.0 writes:

1. **The steam product's carrier.** The build links a consumer's utility exchange to an Atlas
   utility only inside the utility's operating range: `carrier_refusal` compares the consumer's
   `carrier` with the producer's product exchange's `carrier` (steam at a pressure serves steam
   at that pressure or below, heat up to its temperature). Core writes a carrier only for an
   energy terminal (`_carrier` in `chemeascode/domains/assessment/lca/inventory.py`), not for a
   material product counted in kg, even when the product terminal is a steam utility with its
   pressure. Without it a consumer of 40 bar(a) steam would be linked to the 11 bar(a) boiler.
2. **An input taken from nature.** Core writes a raw-water feed declared `resource: true` as an
   input whose `source` begins "taken from nature: counted by its resource:* exchanges", beside
   the `resource:*` elementary exchanges that count it. The build skipped the matching case for
   outputs ("released to the environment") but not for inputs, so the feed became an unlinked
   technosphere gap besides its resource flow: the cooling tower's make-up would have become a
   gap that its Tier 1 dataset did not have (demineralised-water-1's raw water and
   direct-air-capture-1's air already were such gaps).

Options considered for 1: edit the generated dataset (refused); count the steam in kWh (changes
the unit every consumer links by kg); wait for core (the range must hold meanwhile); take the
carrier from the registry grade, which already states the grade's state.

## Decision

1. When a product exchange states no `carrier`, its chemical is `steam` and its registry grade
   (`chemicals/chemicals.yaml`) gives a pressure in bar(a), the build gives the product the
   carrier `{kind: steam, pressure, temperature}` of that grade, with a `source` that names the
   grade and this ADR (`grade_carrier` in `scripts/build_lci.py`). A carrier the dataset states
   always wins. No other chemical gets a derived carrier.
2. An input whose `source` begins with core's "taken from nature" and that has no `link` and no
   exchange override is skipped, as an output "released to the environment" is: its
   `resource:*` exchanges carry it (`Linker.resolve`).

## Consequences

- `utility-steam-ng-boiler` keeps its operating range (steam at 11 bar(a) or below, heat up to
  184.06 degC); `tests/test_utilities.py` checks the carrier and the refusals as before. The
  derived carrier has no `level`, which `carrier_refusal` does not use.
- Another steam producer counted in kg with a registry grade gets its grade's carrier too.
- The raw-water feeds of utility-cooling-tower and demineralised-water-1 and the air of
  direct-air-capture-1 are no longer gaps; their water and CO2 stay counted by their resource
  flows. Two fewer processes are preliminary in the strict build.
- Rule 1 is to be retired when core writes the carrier of a material utility product itself (a
  candidate core issue); the dataset's own carrier then wins and the rule falls silent.

## Evidence

- `scripts/build_lci.py`: `grade_carrier` (used by `_product_rows`) and the "taken from nature"
  skip in `Linker.resolve`.
- `tests/test_utilities.py`: `test_the_library_builds_strict_with_the_utilities` (the steam
  activity's carrier pressure), `test_a_consumer_outside_the_range_is_refused`,
  `test_an_explicit_link_outside_the_range_is_an_error`,
  `test_utilities_link_one_another_inside_the_atlas_and_asu_1_stays_on_its_proxy` (the tower's
  water resource).
- The process-library PR that upgrades utility-steam-ng-boiler and utility-cooling-tower to
  Tier 2 concept entries (#122, #123).

## Note: the other Tier 2 utility form (added at the batch-8 integration, 2026-12-03)

`utility-wwtp` and `utility-flare` (process-library#685) are treatment services whose reference
flow is a feed (the wastewater taken in, the gas flared). Core 1.13.0's `cheme assess lca` takes
a product of the flowsheet as its functional unit, so it cannot write their datasets (each
DESIGN.md, Core limits L-1). Each folder's `scripts/write_dataset.py` writes the dataset from
the solved flowsheet instead, in the Tier 1 form (`lca/datasets/*.yaml`, every amount a formula
of the dataset's parameters, the element balance recorded, `generation.tier: 2`), with the Tier 1
dataset's id, uuid and product key, so their activity codes and the consumers' links did not
change. `tests/test_utilities.py` (`test_tier2_utility_dataset_is_current_with_its_flowsheet`)
fails when a dataset and its flowsheet differ, in place of `cheme assess lca --check`. The two
rules above do not apply to them: their products are wastewater and waste gas counted in kg, not
steam, and they take no feed from nature. The scripts are to be retired when core can take a
treatment service (a feed) as the functional unit (a candidate core issue, not opened).
