# 0066. The open variant publishes computed GWP results per activity in a results table of its own

- **Status:** Proposed, 2026-12-13
- **Deciders:** the maintainer (#1848: "People who use ecoinvent or Carbon Minds expect a ready result
  per product"); drafted by an agent session for #1848, the choices below are the session's, recorded for review
- **Scope:** publication rules and the LCI pipeline: the new `scripts/lci_results.py` (`scores`,
  `facts`, `results_rows`, `write_results`), `scripts/build_lci.py` (`build`); it qualifies
  [ADR 0015](0015-datapackage-documents-every-activity.md) (no entry holds an impact value), which stays

## Context

The Atlas LCI build publishes inventories only; ADR 0015 rules that no entry of `datapackage.json`
holds an impact value, so that placeholder factors of a study cannot leak into the Atlas pages. Since
ADR 0052 and ADR 0060 the open variant is complete in itself: its own technosphere, an open flow list
and the library's IPCC AR6 method. A climate figure per product is then a calculation of our own data
with our own method, but only someone who installs the database can see it. ecoinvent and Carbon Minds
users expect a ready result per product, without installing anything.

Options: (a) results inside each `datapackage.json` entry (breaks ADR 0015, mixes data and results);
(b) a separate results file of the open variant only (chosen); (c) results for the default variant too
(impossible: its background is the user's licensed database, which the build does not have, and its
results would be ecoinvent results, which may not be published).

## Decision

1. **The open variant writes `lci/<database>-lcia-results.csv`** (`index.json` `format: "Atlas LCIA
   results (CSV)"`, `format_version: cheme-as-code/lci-lcia-results/v1`, also a `datapackage.json`
   resource with its columns, method and description). The default and substitution builds write none.
2. **What is computed:** for every exported activity (datasets, markets, proxies, open activities), the
   cradle-to-gate IPCC AR6 GWP100 and GWP20 per unit of its reference product, with the library's method
   (`lci/methods/ipcc-ar6-gwp.yaml`, ADR 0060, biogenic carbon 0/0), on the database as `install()` links
   it with its defaults (`lci_results.network`, ADR 0065: site inputs at the default site, `DE`), from
   one sparse LU factorisation of the technosphere matrix (scipy): `A^T y = B^T c` gives every score at once.
3. **Columns** (`RESULT_COLUMNS`, fixed for the website): `code`, `activity`, `reference product`,
   `location`, `unit`, `indicator` (`IPCC AR6 GWP100`, `IPCC AR6 GWP20`), `value` (8 significant digits),
   `value unit` (`kg CO2-Eq per <unit>`), `data-quality status` (`plant design, <maturity> maturity,
   <review>`; `open background, screening`; `market, ...`; `screening proxy`; `estimate proxy`),
   `reference year`, `main sources` (shortened; the full ones are in `datapackage.json`) and `flags`. One
   row per activity and indicator, sorted by code; UTF-8 with a byte-order mark for spreadsheets.
4. **Flags** say what the result contains or leaves out anywhere in its supply chain (the same
   factorisation answers each): `mapping gap` (an exchange exported unlinked, ADR 0022: it counts no
   burden), `route cut off` (a market route without an Atlas process, ADR 0047), `input-output estimate
   N%` (ADR 0062, with its direct share of GWP100), `estimate proxy` (ADR 0039), `ASSUMED parts` (an
   ASSUMED exchange or a screening proxy's assumed amounts), `site inputs at DE`.
5. **ADR 0015 stays:** no entry holds an impact value. The results are computed results of the
   library's own CC BY 4.0 data and its own method of cited facts, published beside the data and
   labelled as results with their flags. No third-party value enters them: the open variant has no
   licensed data (ADR 0052, ADR 0063), and no ecoinvent result is computed or published.
6. **Check:** the results equal bw2calc on the installed open workbook for every activity of the test
   fixture (`tests/test_lci_brightway.py`), and our own solve over the JSON-LD package and the bw2io
   import of the EcoSpold2 archive (ADR 0064, 0065).

## Consequences

- A user without any LCA software reads a product's carbon footprint from one CSV file (spreadsheet,
  pandas) and sees at once how far to trust it.
- On the full public open build (2026-12-13): 1189 activities, 2378 rows, 1.1 MB. Cement clinker 0.91
  kg CO2-Eq/kg (its markets 0.82 to 0.90), medium-voltage grid electricity 0.38 (DE), 0.06 (FR), 0.03
  (NO), 0.60 (CN) kg CO2-Eq/kWh, hydrogen by steam reforming 10.9 kg CO2-Eq/kg. Many results carry
  flags: ASSUMED parts 940, site inputs at DE 894, route cut off 781, mapping gap 423 (the two known gaps
  of aluminium-1 and polyamide-6-1 sit in many chains), estimate proxy 152.
- A plant's result uses the grid and steam of the default site (DE), not of its own location; a study of
  another site installs the workbook with `location=` instead. The flag says so.
- The results are screening values of concept-stage designs and screening open activities; the flags
  and the data-quality status travel with every number, and docs/using-the-lci-database.md says so.
- Open: other indicators (when the library has their methods), results per install location, and
  contribution analyses on the Atlas pages (the website could compute them from the same files).

## Evidence

- Issue #1848 (tracker #1755, #1811); ADR 0015, 0022, 0039, 0047, 0052, 0060, 0062, 0063, 0065.
- `scripts/lci_results.py`, `scripts/build_lci.py`.
- `tests/test_lci_results.py` (the solve and the flags on a synthetic network, the columns and the
  CSV, the open build's file and its `index.json` and `datapackage.json` entries, none in the default
  build, no impact key in an entry), `tests/test_lci_brightway.py::test_open_results_jsonld_and_ecospold2_agree_with_brightway`.
