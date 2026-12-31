---
topic: package-audit
reviewed_commit: 00aac1cda3b97fe65c63af9127ead3f0d5848b6c
scope: [process.yaml, README.md, DESIGN.md, PROGRESS.md, process, checks/maturity.json, estimate, lca]
reviewer: Claude (audit agent for process-library#173; also made the text corrections of D-124)
reviewer_kind: self
branch: agent/issue-173
merge: pending
---
# Audit of the ASU-1 basic-engineering package against its target

**This is an agent audit, not an independent engineering review.** It checks which files exist,
what the automated checks say about them and whether the texts agree with that evidence. It
accepts nothing. `validation.status` stays `unreviewed`. It is marked `self` because the same
agent corrected the texts listed under "What was changed".

**Result.** Every deliverable of the basic-engineering target exists. The package is not ready to
be accepted as basic engineering:

- three gates of stage basic fail (`layout-3d`, `layout-rules`, `layout-review`), and a fourth
  (`issues-basic`) could not be evaluated;
- the calculation evidence reaches *balanced*, which supports design maturity *screening*, as
  claimed. All four recorded limits still hold;
- the HAZOP is a draft with no team, no accepted matrix and 94 proposed actions;
- 22 findings of earlier reviews are open, 7 of them medium, none high or critical.

## Basis

- Audited commit: `00aac1cda3b97fe65c63af9127ead3f0d5848b6c` (main).
- Core: cheme 1.17.0, commit `c84e4d28e77925ac8c07b9eefcb529dd3cc78031`, the pin of
  `.github/workflows/validate.yml`, with extras `props,units,cantera` on Python 3.12.
- Simulation evidence as recorded, not rerun: DWSIM 9.0.5.0 with Peng-Robinson
  (`process/simulation-run.json`, 2026-10-25) and the Aspen Plus 40.0 cross-check
  (`process/simulation-run.aspen-plus.json`, 2026-12-18).
- The committed design basis is unchanged: 500 t/d GOX at >= 99.5 mol% O2 and 30 barg,
  10,000 Nm3/h GAN at <= 10 ppm O2 and 8 barg, LOX / LIN backup, no argon column.

## Commands and results

"Before" is the audited commit, "after" is with the changes of this audit.

| command | before | after |
|---|---|---|
| `cheme fmt --check` | pass | pass |
| `cheme validate` | 0 errors, 77 warnings | 0 errors, 74 warnings |
| `cheme check --no-write` (all stages) | exit 1: 2 concept, 6 basic and 4 detail gates fail | exit 1: 1 concept, 4 basic and 2 detail gates fail |
| `cheme maturity` | balanced; predictive fails | the same |
| `cheme assess lca --check` | current | current |
| `cheme assess lca-scenarios --check` | current (3 records) | current |
| `cheme assess tea --check`, `cheme assess equipment --check` | current | current |
| `cheme assess mto --check`, `cheme assess estimate --check` | **not current** (model hash) | current |
| `cheme process crosscheck aspen-plus --check` | current; 4 deviations listed (S1C, S10, S11, S15) | the same |
| `cheme safety hazop check` | 0 errors, 0 warnings; 4 drafts | the same |
| `cheme process adsorption` | no `process/adsorption.yaml` | the same |

Library checks: `scripts/build_lci.py --strict` passes before and after. `scripts/build_catalog.py
--strict` **fails before and after**, with the same warnings and no error: drawing previews were
not rendered for any process, and 17 other warnings concern other processes. CI runs this build
without `--strict`, and that passes.

Library tests, all modules, run on 2026-12-31 at commit `58d223372` (this branch with `main` merged
in, after the changes of this audit; not run on the audited commit). They were run as the four
shards of the CI job `library-tests`, for `N` = 1 to 4, from the repository root:

```sh
export ATLAS_REQUIRE_BRIGHTWAY=1 ATLAS_REQUIRE_CORE=1
CORE="cheme-as-code[units] @ git+https://github.com/ChemE-as-Code/core.git@c84e4d28e77925ac8c07b9eefcb529dd3cc78031"
python3 scripts/select_tests.py --library . --shard N --shards 4 > modules.txt
uv run --python 3.12 --with pytest --with pytest-xdist --with pyyaml --with jsonschema \
  --with openpyxl --with ./python --with bw2calc --with olca-schema==2.6.2 \
  --with multifunctional==1.1.2 --with chemicals==1.5.2 --with "$CORE" \
  pytest -q $(cat modules.txt) -m "not engineering" -n 4
```

| shard | passed | skipped | failed | exit code |
|---|---:|---:|---:|---:|
| 1 | 1,270 | 47 | 0 | 0 |
| 2 | 1,883 | 0 | 0 | 0 |
| 3 | 855 | 1 | 0 | 0 |
| 4 | 780 | 1 | 0 | 0 |
| **all** | **4,788** | **49** | **0** | |

The tests marked `engineering` were not run: they regenerate other processes' designs.

Gates that still fail:

| gate | stage | why |
|---|---|---|
| `layout-3d` | basic | 8 headroom findings: WN-3003, GOX-4001, GOX-4002, GOX-4003 and VNT-4003 run through or less than 2.1 m above the stairs of VP-2, VP-3 and VP-5 |
| `layout-rules` | basic | 8 findings: AIR-3003 blocks the ladder CB-1/ladder-to-RB; the floors of VP-2, VP-3 and VP-7 have no connected way down (their stairs end 2.8 to 3.8 m short), and the two ways off the CB-1 roof arrive too close together |
| `layout-review` | basic | the newest layout review (2026-10-26, review 29) is older than files it covers (18 of them at the audited commit) |
| `issues-concept`, `issues-basic`, `issues-detail` | all | not evaluated: this run had no GitHub access |
| `layout-detail` | detail | the same 8 headroom findings |

The gates that pass again (`process-balances`, `process-basic`, `lifting-study`, `electrical`,
`hvac`) had failed only on generator hashes.

## Deliverables

| deliverable | files | check and result | gap |
|---|---|---|---|
| BFD, PFD | `process/BFD.xml`, `process/PFD.xml` | `process-basic`, `process-balances` pass | none found |
| P&IDs | `pid/P-01` .. `P-04` | `pids-valid`, `drawing-clean`, `relief-on-pid`, `hydrocarbon-on-pid` pass | PSLL-1116 is on no sheet; fail actions drawn for 3 valves only (D-109); last P&ID review 2026-10-25 |
| Equipment, line, instrument lists | `equipment/equipment-list.yaml` (40), `piping/line-list.yaml` (81), `control/instrument-list.yaml` (72) | validate: 0 errors | supplier data open |
| Datasheets | `equipment/datasheets/` (40) | `datasheets` passes; `engineering.datasheets` ok | `cheme maturity` does not compare duties with the simulation; `cheme impact` lists 12 sheets whose streams changed after them |
| Control | `control/` (33 loops, 7 sequences, 19 interlocks) | `pids-valid` passes | 59 `unresolved` entries (below) |
| Layout | `layout/`, `piping/routing.yaml` | `layout-plot-plan`, `lifting-study` pass; `layout-3d`, `layout-rules`, `layout-review` **fail** | 16 unaccepted findings; new independent layout review |
| Electrical, HVAC | `electrical/`, `layout/hvac.yaml` | `electrical`, `hvac` pass (stage detail) | no single-line diagram or starting study (D-070) |
| Estimate, TEA | `estimate/` | `mto` passes, TEA current | the bulk estimate uses example rates and prices nothing; the TEA is AACE class 5 where stage basic expects class 4, and holds no owner's cost or contingency |
| LCA | `lca/` | `lca` passes; both `--check` commands current | 18 exchanges without a factor; UK factors as proxies; C-1102 make-up water and tank emissions not in the inventory |
| HAZOP | `safety/hazop/H-01` .. `H-04` | no error, state *draft* | team empty, matrix proposed, 484 proposals and 94 actions not accepted; no HAZOP gate is set |
| Oxygen safety review | `reviews/2026-10-18-o2-safety-review.md` | `o2-safety-review` passes | the gate asks only that the file exists; the review is of 2026-10-18 and predates D-027 and everything after it |
| Stage sign-off | `checks/status.json` | six gates of an old format | no commit, signer or stage recorded; it does not cover the gates added since |

The gate `design-review` also passes on any dated file in `reviews/`. It proves no design review.

## The four recorded limits

| limit | result | evidence |
|---|---|---|
| Evaporative cooler C-1102 not simulated | **confirmed** | `predictive.coverage` fails (excluded: C1102). The chilled-water loop is not in the flowsheet as streams (D-067, D-097). The LCA therefore also misses its make-up of 563 kg/h and 791 kg/h of evaporated water (D-116) |
| TSA is a specified split | **confirmed; a way forward now exists** | `predictive.model-basis` fails (V2101 component-split). The pinned core has `cheme process adsorption`, an equilibrium cycle for CO2 on 13X from sourced isotherms. ASU-1 has no `process/adsorption.yaml`, so the split stays *specified*. Per the note on #173, water on alumina would stay a sourced split |
| Plant energy closure | **confirmed (unsupported, not failed)** | `predictive.energy-closure`: the signs of V2101's imbalance and of C3102's top residual are not established. See the energy balance below |
| Property regime | **confirmed** | `predictive.property-regime` fails: the plant sets its own Ar/O2 kij, and streams carry CO2 and water, which the benchmarked claim leaves out (D-117). `predictive.property-package` and `predictive.stream-properties` pass |

**Later work (D-117 to D-123).**

- The Aspen cross-check (D-119 to D-121, D-123) supports the DWSIM energy streams: all differ by
  1.1 % or less.
- It does not support the oxygen purity with margin. Aspen gives 99.49 % O2 in the GOX against
  99.71 % in DWSIM and 99.5 % specified. Of the argon difference, about 0.11 points are not
  attributed (D-123). The Aspen model is an unreviewed draft.
- D-122 (annual-mean power) is an estimate, not applied to the inventory. 502 kWh/t is the design
  point and an upper bound; the annual mean is estimated at 487 to 490 kWh/t.

## Balances

- **Mass, cold box:** 110,870 kg/h dry air = 20,860 GOX + 12,510 GAN + 470 LOX + 470 LIN + 76,560
  waste N2. Closes.
- **Oxygen:** 82.8 % of the O2 in the air leaves in the products.
- **Power:** 10,465 kW.

| consumer | kW | kWh per t GOX |
|---|---:|---:|
| K-1101 main air compressor | 7,288 | 349.4 |
| K-4101 GOX compressor | 2,262 | 108.5 |
| K-4102 GAN compressor | 238 | 11.4 |
| E-2101 regeneration heater, cycle average (ASSUMED) | 377 | 18.1 |
| pumps and miscellaneous (ASSUMED) | 300 | 14.4 |
| **total** | **10,465** | **501.7** |

- **Denominator:** the 20,860 kg/h are the gross stream, 500.6 t/d. Its contained O2 is 20,784 kg/h
  or 498.8 t/d, and the power per t of contained O2 is 503.5 kWh/t. The design basis does not say
  whether "500 t/d" means gross or contained.
- **Energy imbalance of K-4101 and K-4102:** `validate` reports 122.3 and 19.0 kW. These equal the
  motor and gear losses of the simulation inputs (1 - 0.946 of 2,262 kW, 1 - 0.92 of 238 kW). The
  power streams are electric, and the losses leave to the surroundings with no stream. The 141.3 kW
  of block PRD is their sum. It is a missing loss stream, not a wrong duty.
- **Cold box refrigeration:** D-104 stands. The margin to use is the ~75 kW balance, not the
  simulation's ~130 kW.

## Benchmarks

Values recalculated from `lca/inventory.csv`; ranges from `benchmarks/air-separation.yaml`, which is
unchanged. The register is public and was read for this audit, so this is not a blind validation.

| KPI | ASU-1 | reference | deviation | comparable? |
|---|---:|---|---|---|
| Specific power, unallocated, 30 barg | 501.7 kWh/t gross GOX | 400 to 600 kWh/t (Air Liquide brochure, 2017) | inside; at the middle | partly: pressure, purity and size match. The source does not say which loads or co-products it counts |
| O2 recovery | 82.8 % | 97.85 % (Pfaff and Kather 2009, one typical value) | -15.1 points | partly: near-atmospheric product, argon column not stated. Explained by D-066 |
| Cooling-water duty | 1.85 GJ/t | none found | - | no reference |

Not a register entry, for orientation only: without the GOX and GAN compressors ASU-1 takes about
382 kWh per t GOX. The register quotes about 250 kWh/t for near-atmospheric oxygen (Pfaff and
Kather). The lower recovery alone would explain a factor of about 1.18 (97.85 / 82.8), or about
295 kWh/t. The rest is not explained here: the liquids, the GAN drawn at pressure, the front end
and the assumed efficiencies all contribute. The two figures have different boundaries, so this
is a question for the reviewer and not a failed benchmark.

## Open actions

**Issue states are OPEN:** this run could not read GitHub, so it is not known which of the issues
below are closed. A person has to check that before the acceptance decision.

### `unresolved` entries

All 59 entries name an issue; none is missing.

| issue | entries | subject (D-112) | where |
|---|---:|---|---|
| #58 | 21 | vendor control data | `control/loops.yaml` |
| #103 | 15 | set points and limits from suppliers or the client | `control/loops.yaml`, `control/sequences.yaml` |
| #63 | 13 | start-up prerequisites and step times | `control/sequences.yaml`, `process/narrative.md` |
| #65 | 3 | control-system detail | `control/loops.yaml` |
| #105 | 3 | backup power and air, cold standby | `control/sequences.yaml`, `control/philosophy.md` |
| #104 | 2 | hydrocarbon action limits | `control/sequences.yaml`, `control/philosophy.md` |
| #59 | 1 | set-point window of PIC-4101 | `control/loops.yaml` |
| #62 | 1 | loop for the liquid production | `control/philosophy.md` |

Other issues the files cite as open work: #66 (tap points in the layout model), #102 (fail actions
on the P&IDs), #106 (LOPA / SIL session), #45 (cooling-tower dataset). D-109 to D-112 and D-116 say
they carry out #57, #60, #56, #61, #79 and #77; whether these were closed is OPEN.

### Open items in `DESIGN.md`

Covers the "Open" paragraphs and the open lists of D-050, D-091 and D-116 to D-123. Read against the
later decisions, not against the vendors' or the owner's files.

| open item | decisions | state in the files | issue |
|---|---|---|---|
| Humidity, drains, subcooler, 99.5 % GOX, front-end pressure, DN700 lines, draft datasheets | D-027, D-053, D-057 to D-059, D-063, D-066, D-073, D-079, D-080 | settled by D-058, D-064, D-066, D-080, D-089, D-090 | not needed |
| Valves out of reach, lifting study, rack steel | D-034, D-040, D-047 | settled by D-048, D-060, D-084 (XV-3105 accepted); `lifting-study` passes | not needed |
| Chimney-tray trip, blow-by case, E-3105 drawn | D-067, D-069 | settled by D-069, D-076, D-083; the SIL waits for the session | #106 |
| Product control, draw limits, fail positions | D-095, D-096, D-098, D-101 | settled by D-101, D-109 to D-111; the rest is in `unresolved` | #58, #59, #65 |
| HAZOP session, matrix, human review | D-093, D-098, D-102, D-106, D-113, D-115 | open: owner and team | #106 for LOPA / SIL; **none named for the HAZOP session** |
| Client's choice of the liquid rate (470 or 600 kg/h) | D-017 | open: client | **none** |
| Site survey for the design air | D-099 | open: owner | **none** |
| Role of PV-4105 | D-096, D-105 | open: HAZOP action H04-A31 | #65 |
| Cold-box vendor: heat leak, 2 K warm end, LOX / LIN subcooling, waste-passage drops | D-067, D-071, D-103, D-104 | open: vendor | **none** |
| Adsorber supplier: bed and filter drops, heat of adsorption, top piping | D-047, D-072, D-079, D-084, D-089, D-097 | open: vendor | **none** |
| Machine suppliers: motor ratings and weights, efficiencies | D-057, D-066, D-068, D-070, D-075 | open: vendor | **none** (#58 covers control data only) |
| C-1101 / C-1102 / E-3105 suppliers: wetting, packing, tray, drains | D-067 to D-069, D-071, D-076, D-077, D-083 | open: vendor | **none** |
| Chilled-water loop as streams, C-1102 in the simulation | D-097, D-103, D-116 | open: model work | **none** (#45 covers the site tower) |
| Pipe stress, supports, relief tailpipes O1 to O6 | D-033, D-044, D-050, D-074, D-085, D-091 | open: detail engineering | **none** |
| Vent dispersion study | D-031, D-033, D-071, D-074 | open | **none** |
| Load list, single-line diagram, starting study, HVAC loads | D-036, D-037, D-070 | open: detail engineering | **none** |
| Unit rates, OSBL, costs of the 10 items the equipment estimate does not cover | D-035, D-043 | open; example rates still in use | **none** |
| Fire, noise and building details of B1 / B2 | D-032, D-038 | open: detail engineering | **none** |
| P-1102A/B on one set rating | D-118 (3) | open: next datasheet revision | **none** |
| Core: column top without a residual duty | D-066, D-103, D-104 | open: core work | **none named** |
| Aspen: stage convention; approach analysis of E-3101 / E-3102 | D-119, D-123 | open | core#576; **none** for the approach analysis |

## Findings

Findings of this audit. Those that would change a design value are only recorded.

| id | sheet | item | finding | severity | status | proposed action |
|---|---|---|---|---|---|---|
| 2026-12-31-basic-package-audit#1 | layout | VP-2, VP-3, VP-5, VP-7, CB-1 | 16 headroom, ladder and escape findings are neither fixed nor accepted, so `layout-3d` and `layout-rules` fail. Three platforms have no connected stair. | medium | open | layout revision, then an independent layout review |
| 2026-12-31-basic-package-audit#2 | - | `process/design-basis.yaml` liquid production | **Unresolved, pending client confirmation under D-017.** The committed capacity (`process.yaml`, design basis) is 600 kg/h each of LOX and LIN, with a refill of 17 / 21 days. The flowsheet and the simulation make 470 kg/h each (22 / 27 days), the rate D-017 proposes. | medium | open | the client confirms the rate; then either the capacity or the flowsheet and simulation change |
| 2026-12-31-basic-package-audit#3 | - | GOX purity | The purity margin rests on one simulator: 99.71 % in DWSIM, 99.49 % in the Aspen draft, 99.5 % specified. | medium | open | settle core#576, have the Aspen model reviewed, then repeat the cross-check |
| 2026-12-31-basic-package-audit#4 | - | specific power | Separation-only power is about 382 kWh/t, more than the lower recovery explains against the near-atmospheric figure in the register. | low | open | reviewer checks the MAC basis and the split of the remaining loads |
| 2026-12-31-basic-package-audit#5 | - | "500 t/d GOX" | The basis does not say gross or contained O2 (500.6 against 498.8 t/d). | low | open | owner states the denominator |
| 2026-12-31-basic-package-audit#6 | - | `process/design-basis.yaml` assumptions | The text still gives MAC discharge 5.8 bara and HP column top 5.4 bara. The simulation uses 6.02 (D-089) and 5.3 bara. DESIGN.md section 1 repeats the old values. | low | open | update the texts with the next design-basis revision |
| 2026-12-31-basic-package-audit#7 | - | K-4101, K-4102 | Motor and gear losses (141 kW) have no stream, so three energy-balance warnings stay. | low | open | add a loss stream to the flowsheet |
| 2026-12-31-basic-package-audit#8 | - | `lca/mappings.yaml` product:CW | The override waits until ASU-1 decides its cooling configuration. D-116 decided it, so the link to `utility-cooling-tower` is due. It may change LCI results. | low | open | make the link under #45 |
| 2026-12-31-basic-package-audit#9 | - | `checks/status.json` | The sign-off of stage basic is in an old format without commit or signer and covers six gates. | low | open | new sign-off by a person once the gates pass |
| 2026-12-31-basic-package-audit#10 | - | gate `design-review` | It passes on any dated file in `reviews/`. | low | open | make it a `kind: review` gate |
| 2026-12-31-basic-package-audit#11 | - | DESIGN.md D-110 | Two entries have this number (turndown; regional scenarios). | low | open | renumber the scenario entry with its citations |
| 2026-12-31-basic-package-audit#12 | - | open items | The rows marked "none" above have no issue. | low | open | open one issue per group, or accept them as detail engineering |

## Previous findings

Carried forward from the newest records and not re-examined here.

| id | finding | severity | status | evidence |
|---|---|---|---|---|
| 2026-10-24-layout-review23#2 | The model has no tap point per line-mounted instrument; no rule checks reach of line-mounted transmitters. | low | open | reviews/2026-10-26-layout-review29.md |
| 2026-10-24-control-review5#3 | PIC-4101's tap drawn on S2 but modelled on S1. | low | open | reviews/2026-10-26-layout-review29.md |
| 2026-10-24-layout-review24#1 | The AI-3104 and FIC-4148 bubbles on P-04 are 0.5 mm apart and read as touching. | low | open | reviews/2026-10-26-layout-review29.md |
| 2026-10-26-control-review6#5 | D-111 asset tolerable frequencies disagree with the proposed risk matrix and D-083. | medium | open | reviews/2026-10-26-layout-review29.md |
| 2026-10-26-control-review6#6 | BPCS layers credited in the LOPA, contrary to the records and the independence rules. | medium | open | reviews/2026-10-26-layout-review29.md |
| 2026-10-26-control-review6#7 | I-08 and I-10 are credited for each other and each is left without a SIL. | medium | open | reviews/2026-10-26-layout-review29.md |
| 2026-10-26-layout-review28#3 | PSHH-4152 modelled at the PT-4102 point, out of reach of VP-5, no operator declared. | medium | open | reviews/2026-10-26-layout-review29.md |
| 2026-10-26-layout-review28#4 | FSLL-2117 modelled at 5.7 m on RG-2001 S2 with no platform or operator. | low | open | reviews/2026-10-26-layout-review29.md |
| 2026-10-26-control-review7#1 | The post-trip boil-off from the HP column inventory keeps E-3103 boiling after I-14 stops the air. | medium | open | reviews/2026-10-26-layout-review29.md |
| 2026-10-26-control-review7#2 | LOPA row 10 still takes its initiating frequency from the ratio limit that does not cover the cause. | medium | open | reviews/2026-10-26-layout-review29.md |
| 2026-10-26-control-review7#3 | A new ignition modifier replaces each removed credit in rows 3 and 10. | medium | open | reviews/2026-10-26-layout-review29.md |
| 2026-10-26-control-review7#4 | No stated restart after a genuine I-14 trip; F-GOXC `interlocks:` lacks I-19. | low | open | reviews/2026-10-26-layout-review29.md |
| 2026-10-26-control-review7#5 | D-114 (5) leaves out several D-109 elements (XV-3105, XV-3117, ...). | low | open | reviews/2026-10-26-layout-review29.md |
| 2026-10-26-control-review7#6 | The validated air flow's second measurement is untagged; no LIN correction on the GAN clamp. | low | open | reviews/2026-10-26-layout-review29.md |
| 2026-10-26-control-review7#7 | PSLL-1116 (I-19) exists only in lists; no issue for the utility P&ID or the set point. | low | open | reviews/2026-10-26-layout-review29.md |
| 2026-10-26-hazop-review7#1 | The I-14 credits rest on E-3103 no longer boiling once the air stops, which control-review7#1 disputes. | low | open | reviews/2026-10-26-hazop-review7.md |
| 2026-10-26-hazop-review7#2 | No scenario studies a spurious I-19 (PSLL-1116) trip, which stops the whole plant. | low | open | reviews/2026-10-26-hazop-review7.md |
| 2026-10-26-hazop-review7#3 | Scenarios for air failure with power on are tagged `power-fail`, a mode defined as loss of power. | low | open | reviews/2026-10-26-hazop-review7.md |
| 2026-10-26-hazop-review7#4 | The H04-S95 note puts the asset targets in the matrix's medium band; they lie in the high band. | low | open | reviews/2026-10-26-hazop-review7.md |
| 2026-10-26-layout-review29#1 | C-3102 level tappings (I1, I3, I4): the modelled stands do not match the routing `operators:` text. | low | open | reviews/2026-10-26-layout-review29.md |
| 2026-10-26-layout-review29#2 | Two unaccepted `layout-tray-span` warnings on the SIS trays IT-JB-A1-S1 and IT-JB-A3-S1. | low | open | reviews/2026-10-26-layout-review29.md |
| 2026-10-26-layout-review29#3 | The SIS segregation of D-114 (6) is incomplete: SIS sensors share junction boxes with control instruments. | low | open | reviews/2026-10-26-layout-review29.md |

## Proposed acceptance scope

**A proposal for a person to accept, change or reject.** Nothing here is accepted yet.

Accept ASU-1 as a **basic-engineering reference package at design maturity screening**, with the
limits above stated, when:

1. findings 1 and 2 are closed, and an independent layout review is recorded;
2. the seven older medium findings (LOPA credits, post-trip boil-off, PSHH-4152) are closed or
   handed to the LOPA / SIL session (#106) by name;
3. the states of the cited issues are checked, and the groups without an issue get one or are
   declared detail engineering;
4. an engineer has reviewed the balances, the GOX purity margin (finding 3) and the benchmark
   comparison, and has signed a record with `reviewer_kind: human`;
5. a person signs stage basic off again with the current gates.

Outside this scope: predictive maturity (needs C-1102 and the TSA modelled, and core work), HAZOP
acceptance, vendor data, detail engineering, 3D detailing, and any new LCI release or rise in
maturity. Each is a separate decision.

**Smallest next step:** the layout revision of finding 1. Of the open
work on failing basic gates, it needs no input from the client, a vendor or the HAZOP team.

## What was changed

- `process.yaml`: the claim that all basic gates pass is removed; the committed LOX / LIN capacity
  of 600 kg/h each is kept and the simulated 470 kg/h named as unresolved (D-017); the LCA factors
  are no longer called placeholders. `maturity` and `validation.status` are unchanged.
- `README.md`: a sentence on LCA records still to be regenerated is replaced; pointer to this record.
- `DESIGN.md` D-124, one line in `PROGRESS.md`.
- `checks/maturity.json` rewritten with cheme 1.17.0: same level, same unmet requirements.
- BFD, PFD, layout model, take-off, bulk estimate and the LCA records rebuilt: only hashes differ. The
  LCA records went out of date with the `process.yaml` text, which they fingerprint.
- No design value, benchmark range or `accept` entry was changed or added.

## Not checked

- The simulations were not rerun, and no datasheet was recalculated.
- Sources, vendor data and standards were not reopened. Benchmark sources are quoted from the
  register.
- Drawings and layout were not looked at as images.
- GitHub issue states.
