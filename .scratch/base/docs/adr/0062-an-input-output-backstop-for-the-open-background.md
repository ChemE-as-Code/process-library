# 0062. The open background takes input-output estimates as a labelled backstop, from public-domain models only until another licence is accepted

- **Status:** Proposed, 2026-12-13
- **Deciders:** the owner, as the library's maintainer. An agent session drafted it for #1812, and
  the choices below are the session's, recorded for review.
- **Scope:** the LCI pipeline:
  - `scripts/build_lci.py`:
    - the constants `IO_MODELS` and `IO_LABEL`;
    - in `load_open_background`, the `input_output` and `io:` checks;
    - in `check_open_targets`, the `chemical` of an `io:` target;
    - in `Linker`, `_open_chain_of` and `open_link`;
    - `open_background_activities` and `input_output_links`;
    - `datapackage.json` `background.input_output`, `index.json` `input_output_exchanges`, and the
      build summary.
  - The schemas `lci-open-background.schema.json` (`input_output`) and `lci-mappings.schema.json`
    (`open_target.io` and `open_target.chemical`).

  It extends [ADR 0052](0052-open-background-profile-as-a-build-variant.md).

## Context

The open background variant (ADR 0052) links an input in one of four ways: an Atlas activity, a
pinned dataset, a proxy, or an open background activity built from cited data. As the open coverage
grows beyond the Atlas (#1810, #1811), many inputs will have no process dataset at all: a
specialty additive, a machine part, a service. #1812 asks for a fallback, so that a study never
stops at a gap.

The fallback is an environmentally extended input-output (EEIO) model: emissions per unit of money
spent in a sector, turned into emissions per kilogram with a price. Such a value is a sector
average. It mixes every product of the sector and every route, and its price conversion adds an
error of its own. A reader must never mistake it for process data.

The licences of the candidate models were checked on 2026-12-13:

| model | licence as stated | fits a CC BY 4.0 database? |
|---|---|---|
| USEEIO (US EPA) | EPA data licence: data produced by the US EPA are in the public domain (17 U.S.C. 105) | yes |
| EXIOBASE 3.8.2 (Zenodo 5589597) | CC BY-SA 4.0 | no: values derived from it would carry share-alike |
| EXIOBASE 3.9 and later (3.10.1: Zenodo 18937492) | a custom licence derived from CC BY-SA-NC: non-commercial use by listed institutions only; derived results may be published, but not the original or derived coefficients | no |
| BONSAI (bonsai.uno) | not confirmed: the only record found is a CC BY 4.0 mapping table, not the footprint data | not until confirmed |

The open-background schema allowed `CC-BY-SA-4.0` as a source licence (ADR 0052), but no open
activity used it. Share-alike data inside a database published under CC BY 4.0 is the same
conflict for any source, not only for input-output data.

## Decision

1. **An input-output estimate is an open background activity with an `input_output` block**
   (`lci/open/*.yaml`, schema `$defs/activity/properties/input_output`). The block names:
   - the `model` and its version;
   - the `sector` code and `sector_name`;
   - the `region`;
   - the `currency` with its price year (`USD2022`);
   - the `price` per unit of the activity, with its `source`.

   Its emissions and resources are the model's factors per currency unit times that price. The
   computation is our own, and each row's `source` records it. Such an activity:
   - has no `inputs`, because the model's factors are cradle-to-gate totals and an input would
     count the supply chain twice;
   - has `data_quality.status` `screening` (both enforced by the schema);
   - has one location, the model's region (enforced by `load_open_background`).
2. **Only the models of `IO_MODELS` may be used.** Today that is `USEEIO`, which is public domain.
   `load_open_background` refuses any other `input_output.model`, in every build. A model is added
   by a decision recorded in an ADR, with its licence, never by spelling its name differently.
   EXIOBASE is not added: version 3.8 is share-alike, and version 3.9 and later forbid publishing
   its coefficients. BONSAI is not added until its data licence is confirmed.
3. **The mappings say which link is an estimate.** A technosphere entry names an estimate with
   `open: {io: <id>}`, never with `activity:`. The build refuses both mix-ups:
   - `activity:` naming an estimate;
   - `io:` naming a process-based open activity.

   An entry that follows the site cannot take an `io:` target, because an estimate has one region.
4. **A process dataset always wins.** An `io:` target may name the registry `chemical` it stands
   for. When the build has an Atlas market or producer of that chemical, the target is an open
   gap, and its reason tells the curator to link `atlas:` or `dataset:` instead. The open variant
   therefore never takes an estimate where the library has a process, even after a process is
   added later. `check_open_targets` checks the slug in every build.
5. **Every link is labelled, and the links are counted apart.**
   - Each exchange linked to an estimate carries `atlas link: open` and an `atlas check` that
     starts with `IO_LABEL`: "input-output estimate, low resolution: a sector average, not a
     process". It names the model, sector, region, price and currency.
   - The estimate's comment and metadata (`atlas input-output`) say the same.
   - `datapackage.json` `background.input_output` lists the estimates with their blocks and the
     exchanges linked to them per consuming activity.
   - `index.json` has `input_output_exchanges`, and the build summary prints the count.

   An exchange linked to an estimate is linked, not a gap, so it is not in `gaps.json`.
6. **No share-alike source in the open background.** `CC-BY-SA-4.0` is removed from the source
   licence allow-list of ADR 0052 (schema `lci-open-background.schema.json`), so any open
   activity, an input-output estimate or not, is refused when one of its sources is share-alike.
   Facts and single numbers read in a share-alike work stay usable as `cited-facts`, as everywhere
   in the library, but never its values as a dataset. This was the maintainer's decision of
   2026-12-13.
7. **No input-output data enters the library with this decision.** It adds the machinery and its
   tests only, with a synthetic fixture. Real estimates follow in #1812 together with:
   - the crosswalk from products to USEEIO sectors;
   - open prices to convert per-dollar factors to per-kilogram ones (with their year and
     deflator);
   - a check against double counting where a process dataset covers part of a sector.

## Consequences

- An input with no process dataset can be closed with a clearly marked sector average instead of
  staying a gap. The count in `datapackage.json` shows how much of the open variant rests on such
  estimates.
- USEEIO describes US sectors in US dollars. Taking it for another region is a regional proxy, so
  the `region` and the `source` must say so. A European or global estimate needs a model whose
  licence is accepted. None is today.
- The share of each footprint that comes from estimates is not computed. The count is by exchange,
  as for screening data (`docs/background.md` section 6). A share per result needs the installer
  to compute contributions, and stays open in #1812.
- Mass-to-money conversion is the weakest step. The price must be a product price at the model's
  price year, not a sector average. Its error is not quantified, which is one more reason the
  status is always `screening`.
- A share-alike source can no longer be recorded as such, even for a small open activity. Its
  facts can still be cited as `cited-facts`.

## Evidence

- Issue #1812, the open coverage tracker #1810, and this pull request.
- Licences read on 2026-12-13: the EPA data licence (pasteur.epa.gov/license/sciencehub-license.html),
  the EXIOBASE records zenodo.org/records/5589597 (3.8.2) and zenodo.org/records/18937492 (3.10.1),
  and bonsai.uno (no data licence found).
- Tests in `tests/test_build_lci.py`:
  - `test_an_input_output_estimate_is_linked_labelled_and_counted`;
  - `test_a_process_dataset_wins_over_an_input_output_estimate`;
  - `test_input_output_estimates_and_targets_are_checked_in_every_build`, which covers the model
    allow-list, no inputs, screening only, the currency form, `io:` against `activity:`, an unknown
    `chemical`, and an entry that follows the site.
