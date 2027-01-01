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

## Result (first run, 2027-01-01)

The full table is `comparison.md`. Of 41 KPIs on nine pairs, 32 are counted (same route, not
derived): **13 agree** within 10 %, **5 differ** by 10 to 30 %, **13 are large** (over 30 %) and
1 has no base (BP31 lists no electricity). 11 of the 13 large ones are explained in
`pairs.yaml`; **2 are not yet**: the electricity of propylene-glycol-1 (20 against 6 kWh/t) and of
propylene-glycol-methyl-ether-1 (9 against 2 kWh/t), both small in absolute terms.

What it says about the library:

- **Feeds and product splits agree** wherever the route is the same: propylene oxide per MPG
  (+1 %), glycerol and hydrogen per MPG (+6 %, −3 %), methanol per light olefin (−9 %) and the
  P/E ratio (+4 %) of MTO, propylene and tert-butanol per PO (0 %, −4 %), electricity and water
  per kg of electrolytic hydrogen (−5 %, +5 %), the cracker's ethylene and propylene yields
  (+10 %, +3 %). Two independent models reach the same stoichiometry and selectivity.
- **Utilities are where they part**, and the causes are of four kinds:
  - *the library is optimistic by design*: PO/TBA steam (a third of the datasheet's even with
    the steam raised on site, already called a lower estimate in its D-012); propylene glycol's
    steam and water (four-effect evaporation and a closed water loop, D-005);
  - *the library leaves heat unrecovered*: the glycerol route raises no steam from its reaction
    heat, so it buys less steam but rejects more heat to cooling water;
  - *conventions*: the library drives compressors electrically (cracker D-015, MTO D-011)
    where the datasheets list refrigeration as a duty of its own; the electrolysis datasheet's
    utilities leave out the cell's waste heat;
  - *assumptions*: MTO's direct CO2 follows from the coke yield (2.85 % in the library after
    UOP's patent, about 1 % implied by the datasheet); the cracker's CO2 differs by boundary
    (the datasheet includes its aromatics and C4 units).
- **Follow-ups** for the processes, not done here: whether the PO/TBA and propylene glycol
  steam should carry a margin or a second case; whether the glycerol route should raise LP
  steam; the MTO coke yield against a second source; the two unexplained electricity values.

Pairs whose route differs (plastic pyrolysis, MTBE) and the derived PGME ratios are reported in
`comparison.md` and count neither way. The PGME ratios agree to within 3 %, as they must, since
the library derived them from the same node.

## How to rerun

The workbooks are not in git. Download the open records of `source.yaml` into an empty folder,
one subfolder per record id, then:

```sh
uv run --with openpyxl --with pyyaml benchmarks/comparisons/unravel/extract.py DOWNLOADS
uv run --with pyyaml --with jsonschema --with "$CORE" benchmarks/comparisons/unravel/compare.py
```

`$CORE` is core with its units extra, as in CI (`cheme-as-code[units]`).
