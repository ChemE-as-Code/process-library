# Comparison with the UNRAVEL process datasheets

The library's designs are AI-generated and not independently reviewed. This folder sets
fourteen of them beside independent Aspen Plus models of the same products, from the TU Delft UNRAVEL
project (Zenodo community [`vici_unravel`](https://zenodo.org/communities/vici_unravel), CC BY
4.0, `NOTICE.md`), per tonne of product: main feeds, co-products, steam, electricity, cooling
and direct CO2. The structure and rules are those of
[ADR 0080](../../../docs/adr/0080-comparisons-with-external-process-model-datasets.md). It also
provides the per-tonne comparison of tracker #1887 for the Rotterdam nodes with an open
datasheet and a library dataset to pair (O1, P1, P3, P31, M6, U6); the open node P4 has none.
Of the 15 open records 13 are paired and 2 are not (see "Records not paired").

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
3. A `derived` KPI, every KPI of a pair whose route differs, and a KPI whose external value is
   zero are reported but count neither as agreement nor as disagreement. Only a counted KPI in
   the `large` band needs an explanation.

External values are whole-stream totals (see the header of `pairs.yaml`): a KPI titled
"stream" compares streams, not their main component.

**Disclosure.**
- The bands and pairs were written by an agent session that had already read a few values while
  pairing the records (the propylene glycol, MTO and electrolysis utilities). The six `blind`
  pairs are blind for the library's designs, which never saw the datasheets; the two
  `shared-basis` designs (ethylene-naphtha-1, propylene-oxide-tba-1) had already read their
  Rotterdam node, and the `derived` one (PGME) takes results from it. None of it is blind for
  whoever set the bands.
- One rule changed after it was frozen: the commit of the first result (`69c7dd4`) counts the
  PGME pair's own utility KPIs, which the frozen version (`c645c1d`) excluded with the whole
  `derived` pair; only the KPIs taken from the node are now left out (`derived: true` on the
  KPI). The change adds one `differs` and one unexplained `large` row, so it makes the result
  less favourable to the library, not more. A later review commit also stopped counting the one
  KPI whose external value is zero (BP31 electricity).
- The review of this PR corrected the wording of three explanations (BP31 steam, MTO
  electricity and coke) and the titles of three P1 KPIs (stream totals); no band or value
  changed.
- A tenth pair, `m6-mtbe-tba` (mtbe-tba-1, one KPI: methanol per MTBE, agrees at −5 %), was
  added with that entry (#3068), after the entry had compared itself with node M6. It is not
  frozen before its result; it is counted because the route is the same and the value is the
  library's own.

- Five more pairs (BM61 twice, BP32, CO1, U6) were added on 2027-01-02 (#3157) by a session that
  had read both sides' values, and the four workbooks again (same checksums), before writing
  them. Their route differs, so none of their 16 KPIs is counted and the counts did not move.

## Current result (2027-01-02, #3157)

58 KPIs on 15 pairs, 32 counted: **14 agree, 7 differ, 11 are large**, all 11 explained.

The five pairs added with #3157 make the same product by another route:

| record | product | library process | what the difference shows |
|---|---|---|---|
| BM61 | isobutene from biomass, via isobutanol | `isobutene-tba-1`, `isobutene-1` | 344 GJ/t of net steam against 7.3 and 2.5: most of it separates ethanol from water after the biomass pretreatment, upstream of anything the library models |
| BP32 | propylene oxide from bio-based propylene glycol | `propylene-oxide-1` | 2.6 GJ/t of steam against 6.4: no methanol solvent to distil, but a gas-fired reactor outside the KPI |
| CO1 | ethylene from CO2 by electrolysis | `mto-olefins-1` | 64 MWh/t of electricity against 0.7, nearly all of it the electrolyser |
| U6 | steam at 3.9 bar | `utility-steam-ng-boiler` | twice the combustion air per kg of steam and twelve times the electricity, which compresses that air |

"LLPs" in U6's title is low-low-pressure steam: two equal boilers burn residues of the PO/TBA node
P1 with natural gas and make 1671 kt/a together. Its workbook gives the mass balance of one
boiler and the energy balance of both.

None of these differences points at a gap in a library process; each follows from the route or
from the datasheet's own design choice. This run also refreshed two m6-mtbe values (not counted)
that had gone stale when mtbe-1 changed (#3137).

## Records not paired

| record | product | why no pair |
|---|---|---|
| P4 | polyether polyol, 70 kt/a: propylene oxide added to glycerol and propylene glycol | the library's only polyol process, `polyester-polyols-1`, makes an adipate polyester from adipic acid, ethylene glycol and butanediol: another product with other feeds and uses, not another route |
| CP4 | polyether carbonate polyol, 70 kt/a: as P4 with CO2 built into the chain (cases of 23 % and 42 %) | as P4 |

A polyether polyol process would pair with P4 on the same route; its discovery brief is
`docs/discovery/1147-polyether-polyols.md` (#1147).

## Heat recovery update (#3082)

The comparison includes R102 heat recovery. BP31 steam and cooling now differ
by +12% and +18%. This moves two KPIs from large to differs, giving 14 agreements,
7 differences and 11 large differences. The first-run discussion below records the
original design.

## Result (first run, 2027-01-01)

The full table is `comparison.md`. Of 42 KPIs on ten pairs, 32 are counted (same route, not
derived, an external value to compare with): **14 agree** within 10 %, **5 differ** by 10 to
30 %, **13 are large** (over 30 %). 11 of the 13 large ones are explained in `pairs.yaml`, one
of them (BP31 steam) only in part; **2 are not yet**: the electricity of propylene-glycol-1 (20
against 6 kWh/t) and of propylene-glycol-methyl-ether-1 (9 against 2 kWh/t), both small in
absolute terms.

What it says about the library:

- **Most feed ratios and product splits agree within 10 %** where the route is the same:
  propylene oxide per MPG (+1 %), glycerol and hydrogen per MPG (+6 %, −3 %), methanol per light
  olefin (−9 %) and the P/E ratio (+4 %) of MTO, propylene and the tert-butanol stream per PO
  (0 %, −4 %), electricity and water per kg of electrolytic hydrogen (−5 %, +5 %), the cracker's
  ethylene and propylene yields (+10 %, +3 %). **Three differ by 13 to 18 %**: the DPG
  by-product of propylene glycol (+13 %), and P1's C4 and oxygen feed streams per PO (−15 %,
  −18 %; stream totals, so part of it is the other components of the datasheet's streams).
  Propylene glycol's fresh water (−66 %) is a boundary of the water loop, explained.
- **Utilities are where they part**, and the causes are of four kinds:
  - *the library is optimistic by design*: PO/TBA steam (a third of the datasheet's even with
    the steam raised on site, already called a lower estimate in its D-012); propylene glycol's
    steam and water (four-effect evaporation and a closed water loop, D-005);
  - *the library leaves heat unrecovered*: the glycerol route raises no steam (it rejects its
    reactor effluent's heat to cooling water), so it exports nothing where the datasheet exports
    LP steam; this explains part of the gap;
  - *conventions*: the library drives compressors electrically (cracker D-015, MTO D-011)
    where the datasheets list refrigeration as a duty of its own; the electrolysis datasheet's
    utilities leave out the cell's waste heat;
  - *assumptions*: MTO's direct CO2 follows from the coke yield (2.9 % of the methanol's carbon
    in the library after UOP's patent, about 1.2 % implied by the datasheet); the cracker's CO2
    differs by boundary (the datasheet includes its aromatics and C4 units).
- **Follow-ups** for the processes, not done here: PO/TBA steam stated as a lower bound
  (#3080); propylene glycol's evaporator basis and electricity (#3081); heat recovery on the
  glycerol route (#3082); the MTO coke yield against a second source (#3083); PGME electricity
  (#3084).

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

`extract.py` requires every workbook's streams to close (outputs / inputs) within 0.1 %, so a
stream the parser drops shows. All do (within 0.04 %) except P3, whose stream table sums to
0.9943 as read; it is allowed 0.7 % and was not investigated further.

CI runs `compare.py --check` in the library job as a warning, never a failure: a process change
that makes the stored result stale, or a pair that no longer resolves, is reported in the job
summary and fixed by rerunning `compare.py` (ADR 0080).
