# 0076. Every activity carries a data quality rating over its supply chain

- **Status:** Proposed, 2027-01-01
- **Deciders:** the maintainer (#1854 asks for the rating and a stated definition); drafted by an agent
  session for #1854, the choices and the ASSUMED defaults below are the session's, recorded for review
- **Scope:** the LCI pipeline and what the build publishes: `scripts/lci_results.py` (`own_ratings`,
  `supply_chain_quality`), `scripts/build_lci.py` (`quality_network`, `build`). It adds columns to the
  results table of [ADR 0066](0066-publish-computed-gwp-results-of-the-open-variant.md) and a field to
  the entries of [ADR 0015](0015-datapackage-documents-every-activity.md)

## Context

The rating a dataset publishes (`data_quality`, from `lca/manifest.json`) describes its own process. A
well-documented plant whose footprint comes from a screening background input looks better than it is,
and the reverse. The TfS PCF Guideline (v3) defines a rating that weights each input by its share of the
footprint; Carbon Minds (V2.03) publishes the last process's rating as a simplification.

Questions to settle: one level or recursive; what happens in loops; what rates an input that states no
rating; and what weights the default variant, whose background is only named, so that its GWP100 cannot be
computed from the database alone (and may not be computed from ecoinvent here).

## Decision

1. **Definition.** With `d` the IPCC AR6 GWP100 of an activity's own elementary exchanges and `c_i` the
   amount times the GWP100 of its technosphere exchange `i`, each of TeR, GeR, TiR and P is
   `Q = (|d| own + sum |c_i| Q_i) / (|d| + sum |c_i|)`. The TfS DQR is the mean of TeR, GeR and TiR, the
   PEF-style DQR the mean of all four. Absolute values, taken per exchange, so that a
   credit counts as a contribution and never cancels a purchase from the same provider (`Node.input_amounts`);
   the solve itself uses the net amounts.
2. **Recursive:** `Q_i` is the input's own supply-chain rating, not its own-process rating: otherwise a
   market, which has no process of its own, would hide every plant behind it.
3. **Cycle-safe:** the ratings are the fixed point of these equations, found by iteration. It is unique:
   the weights of an activity sum to 1, and activities that only feed each other without any burden have
   GWP100 0, so they get no weights. An activity without GWP100 keeps its own rating
   (`weighted: false`, and `basis` says so).
4. **An estimate is never better than itself.** A proxy, an input-output estimate or a screening open
   activity takes, per indicator, at least its own rating; `raised_to_own` names the indicators. Without
   this rule a proxy made of well-rated library products would pass as well rated.
5. **Own ratings**, in this order: the dataset's `data_quality` (with the penalty of ADR 0039); the mean
   of its exchanges' pedigrees; a default. The defaults are ASSUMED conventions of this library until
   #1791 settles the scale of the open background (`QUALITY_DEFAULTS`):

   | activity | TeR | P | TiR | never better than this |
   |---|---|---|---|---|
   | open background, `sourced` | 2 | 3 | age of its reference year | no |
   | open background, `screening` | 4 | 4 | age of its reference year | yes |
   | input-output estimate (ADR 0062) | 5 | 4 | age of its reference year | yes |
   | estimate proxy (ADR 0039), screening proxy | 4 | 4 | 3 | yes |
   | market | 3 | 3 | 5 | no |
   | dataset without a rating or a pedigree | 5 | 5 | 5 | no |

   GeR follows the declared location as in core: 1 for a country or a part of one, 3 for a region, 5
   undeclared. TiR by age uses the steps of the ecoinvent pedigree (less than 3, 6, 10 and 15 years;
   Weidema et al. 2013) against the fixed year 2026 (`QUALITY_YEAR`), so that a rebuild of the same data
   gives the same rating. Open activities have no pedigrees today. A market's own rating has a weight
   only if the market has emissions of its own, which none has today.
6. **A gap has no rating that could count.** A mapping gap or a market route without an Atlas process has
   no known GWP100, so no weight, and any default score would change nothing. Its stated default is to be
   left out and named: `incomplete` lists `mapping gap` and `route cut off` when the chain holds one. The
   chain is walked over every nonzero exchange, not solved with net amounts, so a gap behind a credit, or
   behind a credit that cancels a purchase, is named too (`lci_results.reaching`). The flags of ADR 0066
   come from the same walk.
7. **The weights of each variant.** The open variant uses its own network, the solve of its results table.
   The default and the substitution builds link the same foreground, with their own system model, to the
   open background in memory and use that. `basis` says which. Their rating therefore describes the open
   background standing in for the named one; it is **not** a rating of ecoinvent data.
8. **Where:** `supply_chain_quality` in every `activities[]` entry of `datapackage.json`, with
   `own_process` (the rating, its source, its share) and `inputs` (each direct input's share; one that
   rounds to 0 at four decimals is left out); and seven columns appended to the results table. The
   own-process rating in `processes[].datasets[].data_quality` is unchanged. ADR 0015 stays: a share is
   dimensionless, and no entry holds an impact value.

## Consequences

- Full builds of 2027-01-01: every activity of all three builds is rated (725 default, 730 substitution,
  1710 open), and the default and the open variant agree on every activity they share. Of the 491 dataset
  activities 439 rate worse over the supply chain than by their own process and 50 better; the median DQR
  goes from 2.33 to 2.77.
- Example: hydrogen by PEM electrolysis (`hydrogen-pem-electrolysis-1`) rates 1.67 by its own process and
  3.66 over its supply chain, because 97 % of its GWP100 is screening wind power (TeR 4, GeR 3,
  and TiR 4 for its reference year 2014).
- A process without direct emissions has an own share of 0: the quality of its amounts shows in
  `own_process` only. Read the two ratings together.
- The rating weights by GWP100; it says nothing about data that matter for another category.
- `incomplete` is set on most activities (689 of 725 in the default build), because one small gap deep in
  a chain is enough, like the flags of ADR 0066. It does not say how much is missing.
- GeR reads the declared location, not the free-text `geography`: an open activity at `GLO` built from one
  country's data scores 3. All open activities are `screening` today, so TeR hardly tells them apart
  (#1791).
- A change of an `open:` target can change ratings of the default build, and nothing else in it.
- Every build now solves the network, so the default build, and `build_catalog.py`, which runs it, need
  scipy (declared in both scripts).
- The own ratings weighted by a study's contributions (`basis: climate-change`) and the unweighted ones
  are both used as they are.

## Evidence

- Issue #1854; #1791, #1827; ADR 0015, 0039, 0047, 0052, 0062, 0066.
- `tests/test_lci_results.py`: a hand-computed chain with an estimate, a credit and a gap; a purchase and a
  credit from one provider; gaps behind credits; a loop solved
  by hand; the defaults; every activity of the default, substitution and open fixture builds.
  `tests/test_build_lci.py::test_open_targets_leave_the_default_build_unchanged`.
- Together for Sustainability, *The Product Carbon Footprint Guideline for the Chemical Industry*,
  version 3 (the method only; no text or table reproduced).
