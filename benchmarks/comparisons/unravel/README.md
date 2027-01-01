# Comparison with the UNRAVEL process datasheets

The library's designs are AI-generated and not independently reviewed. This folder sets nine of
them beside independent Aspen Plus models of the same products, from the TU Delft UNRAVEL
project (Zenodo community [`vici_unravel`](https://zenodo.org/communities/vici_unravel), CC BY
4.0, `NOTICE.md`), per tonne of product: main feeds, co-products, steam, electricity, cooling
and direct CO2. The structure and rules are those of
[ADR 0080](../../../docs/adr/0080-comparisons-with-external-process-model-datasets.md). It also
provides the per-tonne comparison of tracker #1887 for the Rotterdam nodes with an open
datasheet (O1, P1, P3, P31, M6).

A comparison between two models is not validation against a plant. Agreement means that two
independent models reach the same number. A difference means that one side, or the convention
between them, needs a look.

## Files

| file | what |
|---|---|
| `source.yaml` | all 20 records of the community (15 open, 5 restricted), DOI, licence, the checksum of each workbook read |
| `bands.yaml` | the agreement bands, frozen before the first result |
| `pairs.yaml` | each workbook set beside a library dataset: independence, route, KPIs as two expressions, explanations |
| `extract.py` | workbooks to `reference.json` (stream flows, net utilities, stated indicators); checks the checksums |
| `reference.json` | the extracted values, with the sheet they come from |
| `compare.py` | computes every KPI on both sides, writes `comparison.json` and `comparison.md`; `--check` reports a stale stored result |

## Protocol

1. The pairs, their independence and route, and the bands are committed before any stored
   result; `git log -- benchmarks/comparisons/unravel/` shows the order.
2. The relative difference of a KPI is (library − external) / |external|, placed in a band of
   `bands.yaml`. A KPI in the widest band (`large`) needs an explanation in `pairs.yaml`:
   route, boundary, convention, or an error on either side. An error on the library side is
   fixed by a decision in that process's DESIGN.md, never by copying the external value.
3. A `derived` KPI, and every KPI of a pair whose route differs, is reported but counts neither
   as agreement nor as disagreement.

**Disclosure.** The bands and pairs were written by an agent session that had already read a
few values while pairing the records (the propylene glycol, MTO and electrolysis utilities). The
comparison is therefore blind for the library's designs, which never saw the datasheets, but not
for whoever set the bands.

## How to rerun

The workbooks are not in git. Download the open records of `source.yaml` into an empty folder,
one subfolder per record id, then:

```sh
uv run --with openpyxl --with pyyaml benchmarks/comparisons/unravel/extract.py DOWNLOADS
uv run --with pyyaml --with jsonschema --with "$CORE" benchmarks/comparisons/unravel/compare.py
```

`$CORE` is core with its units extra, as in CI (`cheme-as-code[units]`).
