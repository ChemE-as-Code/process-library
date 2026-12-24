---
topic: change
reviewed_commit: 14d7eb6dc29ac766c0e361ae4457dec1db80c0d0
scope: [DESIGN.md, PROGRESS.md, checks/checks.yaml, control/cause-effect.yaml, control/loops.yaml, control/sequences.yaml, equipment/datasheets/, equipment/equipment-list.yaml, estimate/equipment-cost.csv, estimate/equipment-cost.md, estimate/tea.md, estimate/tea-cashflow.csv, estimate/tea-sensitivity.csv, layout/plant-model.yaml, lca/dataset.yaml, piping/line-list.yaml, piping/special-items.yaml, safety/hazop/H-01/study.yaml, safety/relief/relief-study.md, scripts/check_loop_targets.py, scripts/complete_datasheets.py]
reviewer: review-agent
reviewer_kind: agent
branch: fix/ammonia-1-followups
merge: pending
basis:
  - {path: process/flowsheet.yaml, revision: 14d7eb6dc29ac766c0e361ae4457dec1db80c0d0, relation: analyses}
  - {path: process/simulation-run.json, revision: 14d7eb6dc29ac766c0e361ae4457dec1db80c0d0, relation: depends-on}
  - {path: pid/P-104.xml, revision: 14d7eb6dc29ac766c0e361ae4457dec1db80c0d0, relation: depends-on}
  - {path: safety/risk-matrix.yaml, revision: 14d7eb6dc29ac766c0e361ae4457dec1db80c0d0, relation: depends-on}
---

# Review: ammonia-1 follow-ups D-052 to D-056 (branch fix/ammonia-1-followups)

This is an independent agent review of the nine author commits cbf8ec21..f0b5595a on base
origin/main 5949d6df. They cover:
- D-052: datasheets on the D-040 balance;
- D-053: E-701 MDMT and material;
- D-054: relief loads on the D-040 case;
- D-055: loop ratios and the gate `loops-follow-flowsheet`;
- D-056: start-up bypasses, the LIC-1405 LAH and the I-104 decision;
- H-01 actions A11, A15, A19, A20, A50 and A54, kept proposed;
- line ends FL-1021 and PG-1088 re-classified as battery_limit;
- the LCA dataset fingerprint.

The reviewer then made two commits of its own:
- b7ab62dd fixes finding #1;
- 14d7eb6d reassesses H-01 and re-stamps it.

Those two commits are the reviewer's own work. They are in scope and nobody else has reviewed
them, so a human should read them before the merge.

## What was reviewed

`cheme diff main --list`: the local `main` is 815 commits behind origin/main (890c7be5), so
this output compares with an old tree:

```
process/BFD.xml:
process/PFD.xml:
```

`cheme diff origin/main --list` (the branch base):

```
No P&ID changed.
```

`git diff origin/main...HEAD --stat` lists 112 files:
- DESIGN.md (D-052 to D-056) and PROGRESS.md;
- checks/checks.yaml (gate `loops-follow-flowsheet`);
- control/cause-effect.yaml, control/loops.yaml and control/sequences.yaml;
- the 46 datasheets with their .svg drawings, and the equipment list;
- estimate (equipment cost, TEA);
- layout/plant-model.yaml (list fingerprint only) and lca/dataset.yaml (fingerprint);
- piping/line-list.yaml and piping/special-items.yaml;
- the H-01 study and safety/relief/relief-study.md;
- scripts/check_loop_targets.py (new) and scripts/complete_datasheets.py (mode `refresh`).

Every change has a reason in its commit message, in PROGRESS.md and in the D-number. Nothing
changed is `not drawn`, because no sheet changed. origin/main moved to 48ca957a during the
review, with an asu-1 change only and nothing under processes/ammonia-1.

## Checks re-run by the reviewer (cheme 1.16.0)

| command | result |
|---|---|
| `cheme validate` (author HEAD f0b5595a) | 0 errors, 309 warnings; origin/main has 0 errors, 384 warnings. Gone: 64 `datasheet-process-mismatch`, 12 `datasheet-stale`, 2 `datasheet-material-temperature`. Added: 3 `hazop-input-changed` (disclosed in D-056). The E-203 `datasheet-dimension-mismatch` was already on main; its value moved from 1.87 to 1.88 m. No new rule appears. |
| `cheme check` | Same as origin/main, plus the new gate `loops-follow-flowsheet` (ok). `design-review`, `layout-review` and `datasheets` fail on main too: the records are stale and datasheet weights are missing. |
| `cheme run scripts/check_loop_targets.py` | 19 loop targets and ratio links compared with the design case, 0 differ |
| `cheme run scripts/relief_loads.py` | Reproduces every load in D-054 and relief-study.md: S13 68,660; S24 138,686; S28 73,982; S38 65,707; S6 92,567; S68 63,727; E-202 5,178; E-502 17,765; LV-1405 355 per Kv and 126,241 full open; LV-1903 1,570 per Kv; S53 1,005 kg/h |
| `cheme safety hazop check H-01` | Before: draft, 0 errors, 3 warnings (`hazop-input-changed` on cause-effect, loops and special-items). After 14d7eb6d: draft, 0 errors, 0 warnings, 1 info (209 proposals the team has not accepted) |
| `cheme assess lca --check` | lca/* current (run on macOS) |
| `cheme validate` (after this record) | see the commit of this record |

## Engineering check

**D-052 datasheets.** Spot checks against `cheme process streams` and the D-032 rule (+28 K,
rounded up to 5 degC; MDMT -14 K, rounded down):

- **Design temperatures.**
  - E-105: S17 1272.81 K, so 1030 degC.
  - E-106: S83 636.63 K, so 391.5, giving 395 degC.
  - E-107: S84 445.94 K, so 200.8, giving 205 degC.
  - R-401 and E-402: 345 degC.
  - Every value equals the list's `UpperLimitDesignTemperature`.
- **E-106 LMTD.** Hot 636.63 -> 445.94 K, cold 293.79 -> 523.15 K, so 131.87 K, as on the sheet.
  - Flue-gas side: 178,547 kg/h x about 1.15 kJ/(kg K) x 190.7 K, about 10.9 MW.
  - Air side: 168,004 kg/h x about 1.02 x 229.4 K, about 10.9 MW.
  - Both close on the sheet's 10,897 kW.
- **K-101.** Flow 67,184 -> 68,660 kg/h (+2.20 %) and power 8,568 -> 8,756 kW (+2.19 %).
- **E-203.** The refilled area (4,454 m2) gives tube count and shell diameter by D-043.
- **Equipment cost.** E-101 to E-103 are priced live from the sheets. The bare module is
  106.52 MUSD, the fixed capital 551.3 MEUR and the LCOP 688 EUR/t, as D-052 states.
- **Refresh mode.** It refreshes only values whose source names a stream, and keeps the
  provenance. The fill values are refilled by core, not by hand.
- **Not done, disclosed.**
  - The split-unit cost basis was not re-priced.
  - The list notes still quote concept duties (carried as pids-front#6, pids-loop#3,
    datasheets#4).

**D-053 E-701.**
- **MDMT.** -33.3 degC (ammonia's normal boiling point, thermo) - 14 K = -47.3, rounded down to
  -50 degC.
  - This is the D-032 rule. It equals V-701 and K-701 on the same circuit.
  - Moving the basis from the lumped S88 to the depressuring case is sound: S88 is the K-701
    suction.
- **Material.** Impact-tested LTCS with PWHT is consistent with D-032's "impact-tested LTCS
  below -29 degC".
- **SCC measures.**
  - PWHT and oxygen exclusion are requirements.
  - The water content is ASSUMED and left open.
  - The sources are named and described in the decision's own words. No passage, table or
    figure is copied.
  - The ASME clause references are citations, not text.
- **Open item, disclosed.** The design temperature does not cover a flash-gas intercooler that
  sits in E-701. It is for the refrigeration package. Agreed.

**D-054 relief.** The script is unchanged and its re-run reproduces every number (table above).

- The fire cases depend on geometry and are unchanged.
- No design pressure changed, so no set pressure changes, and the governing cases stay.
- In special-items, line-list notes and the SG titles, only the loads and the D-number
  changed.
- The 2026-12-10 scenario notes keep the loads of that date, and they are dated.
- One study text was not a note and was stale: the S77 cause (finding #2).

**D-055 loops.**
- FIC-1006 setpoint 92,566.7 kg/h = S6, provenance assumed, as in the flowsheet.
- Ratio 92,566.7 / 27,716.6 = 3.3397, giving 3.340. FIC-1201 ratio 68,660 / 27,716.6 = 2.4772,
  giving 2.477.
- Steam to carbon: 92,566.7 / 18.015 = 5,138 kmol/h of steam. 27,716.6 / 16.856 = 1,644 kmol/h
  of gas, x 1.0416 carbon, = 1,712 kmol/h of carbon. 5,138 / 1,712 = 3.00.
- The gate script reads the flowsheet and loops directly. It fails on any ratio link whose notes
  name no `S<a>/S<b>`. That is strict but intended.
- No P&ID or instrument change: FIC-1002, FIC-1006 and FIC-1201 are on P-101 and P-103 as
  before.

**D-056 control.**
- **LIC-1405 LAH (SG61).**
  - It is an alarm on the existing transmitter, with an operator response that names only
    drawn items (LV-1405, XV-1406, FIC-1407, PDI-1402).
  - It is not credited.
  - The S24 note says it does not see the transmitter failing low.
- **Bypass texts (I-105 and I-107).** They match SEQ-START-CO2R S1 and the new
  SEQ-START-SYN S5/S5B.
  - LV-1405 and LV-1903 are held closed.
  - The shift supervisor role is ASSUMED.
  - The timed removal is unchanged.
- **I-104.**
  - Keeping it an alarm is an argued proposal (S19 is rated asset, low). It is left to the team
    and stays proposed.
  - Its LZ-1308 response had a defect: finding #1, fixed.
- **No invented items.** Every tag named exists in the instrument list or on the P&IDs (validate
  cross-checks control records against the lists and P&IDs, 0 errors).

**HAZOP H-01 entries.**
- Status:
  - A11, A15, A19, A20, A50 and A54 are `status: proposed` with a `response:` written as a
    proposed closure.
  - SG61 is `status: proposed, by: agent`.
- Unchanged: no rating, no `band:` and no team or approval entry. No frequency was written.

**Line ends.**
- FL-1021 ("stack") and PG-1088 ("synthesis loop") are re-classified utility_header ->
  battery_limit.
- These are the two ammonia-1 ends left mislabelled by the plant-formats migration, done at
  this review round as decided for the library (2026-12-10).
- The remaining described ends (CW supply and return, CW users, DMW, flare) are utility
  headers.

**H-01 reassessment** (task: are the analysed scenarios still valid?). The changed analysed
inputs were checked scenario by scenario:

- **control/loops.yaml: FIC-1006 setpoint and ratio, FIC-1201 ratio.**
  - Removes the cause of S76 (A50 answered).
  - No other scenario rests on the old ratios.
  - The N1 design intent still said the link "still reads 3.146" (finding #2, fixed).
- **control/loops.yaml: LIC-1405 LAH.**
  - Adds the proposed safeguard SG61 to S24. The study already carried it.
  - It is not independent of the S24 cause when the transmitter fails, so it is not credited
    and no rating changes.
- **control/loops.yaml: LZ-1308 response.**
  - As first written, it added a cause to S18: LV-1307 opened by hand on a false LZ-1308
    high. S18 is gas blow-by into U-801, rated people 4/C, very high.
  - Corrected in b7ab62dd before the stamp (finding #1).
  - With the correction, S18 and S19 keep their analysed causes and safeguards.
- **control/cause-effect.yaml.**
  - The I-104 note changed. I-104 is still alarm-only, as S19 and SG21 analysed it.
  - The I-105 and I-107 bypass texts are the procedure A19 asks for. They are not a safeguard
    and are not credited, so S23 and S42 are unchanged.
- **piping/special-items.yaml.**
  - Loads move by -0.5 % to +2.2 %, with the same governing cases and set pressures.
  - No relief device is credited in the study (assessment_basis), so no rating rests on the
    loads.

The study stays valid. 14d7eb6d updates the N1 design intent and the S77 cause and adds
study note (5). It then records the new revisions with `cheme safety hazop stamp H-01 --write`
(cause-effect, loops and special-items "recorded (changed)", every P&ID unchanged). This is an
agent's check, not a team reassessment: every entry stays proposed.

## Findings

| id | sheet | item | finding | severity | status | proposed action |
|---|---|---|---|---|---|---|
| 2026-12-11-change-followups#1 | P-104 | LZ-1308, LV-1307, V-201; control/loops.yaml:276 (D-056) | The new LZ-1308 LAHH response told the operator to take LIC-1307 to manual and open LV-1307 by hand whenever LIC-1307 read lower than LZ-1308. V-201 has only LT1307 and LT1308 and no gauge on P-104. On a disagreement the operator cannot tell which reading is true. Draining on a false LZ-1308 high empties V-201 into the U-801 condensate stripper. That is H-01 S18 (people 4/C, very high), reached by a cause the study never analysed. | medium | closed b7ab62dd | Done by the reviewer: both high, check LV-1307. If the readings disagree, have the instruments checked and do not drain on LZ-1308 alone. Reduce the load if the high level persists. D-056 and the A15 response follow. The team decides whether a third V-201 level indication is wanted. |
| 2026-12-11-change-followups#2 | - | safety/hazop/H-01/study.yaml N1 design_intent, S77 cause | After D-055 and D-054, two study texts misdescribed the analysed inputs. They are not dated notes. The N1 intent said the loops.yaml ratio "still reads 3.146". The S77 cause quoted PSV-1310's pre-D-040 139,409 kg/h. | low | closed 14d7eb6d | Done by the reviewer in the reassessment: 3.340 since D-055; 138,686 kg/h on the D-040 case. |
| 2026-12-11-change-followups#3 | - | control/sequences.yaml SEQ-START-SYN S5; control/cause-effect.yaml I-107 bypass | S5 waits up to 2 h for LZ-1904 above the trip point and I-107 healthy. The I-107 bypass is removed automatically after 60 min. If no level is made in 60 min, I-107 trips (latching) and S5 hangs until its 2 h abort, with the trip already acting. The mismatch was on origin/main too, and was kept when this branch rewrote S5. | low | open | Set the S5 timeout to the bypass window (60 min), or abort S5 when the bypass expires; the control engineer decides. |
| 2026-12-11-change-followups#4 | - | safety/hazop/H-01/study.yaml A15, A19, A20, A50, A54 `response` | The responses cite the change as "commit '<subject>' on branch fix/ammonia-1-followups". After a squash merge, neither the branch nor the subject finds the commit. | low | open | Cite the DESIGN.md D-number only (already given), or the merge commit once merged. |

## Previous findings

All open findings of earlier ammonia-1 records, as `cheme status` lists them. The status was
checked where this branch touches the finding.

| id | finding | severity | status | evidence |
|---|---|---|---|---|
| 2026-10-27-pfd-lci-review#3 | natural-gas composition and supply pressure not sourced | medium | open | not changed by this branch; outside its scope |
| 2026-10-27-pfd-lci-review#5 | block reaction extents not unique | low | open | not changed by this branch; outside its scope |
| 2026-10-29-concept#1 | X-601 32 m from A-900 without a separation criterion | medium | open | not changed by this branch; outside its scope |
| 2026-10-29-concept#2 | TEA: DMW, BD, CW free without `free:` | low | closed dffba82 | as recorded in 2026-10-29-design-r2; BD is under `free:` in estimate/tea.yaml and gate `tea` passes (cheme check, this branch) |
| 2026-10-29-concept#3 | steam credit omits the avoided carbon cost | low | open | not changed by this branch; outside its scope |
| 2026-10-29-concept#4 | ETS price from a secondary source | low | open | not changed by this branch; outside its scope |
| 2026-10-29-control-lists#1 | start permissives require trips reset while causes present | medium | open | not changed by this branch; outside its scope |
| 2026-10-29-control-lists#2 | no front-end pressure / K-501 capacity control; no front-end vent drawn | medium | open | unchanged by D-054 to D-056 |
| 2026-10-29-control-lists#3 | FIC-2106 LP steam setpoint basis | low | open | not changed by this branch; outside its scope |
| 2026-10-29-control-lists#4 | SEQ-TRIP-FE abort and reset inconsistent | low | open | not changed by this branch; outside its scope |
| 2026-10-29-control-lists#5 | AIC-1804 setpoint marked calculated | low | open | not changed by this branch; outside its scope |
| 2026-10-29-control-lists#6 | `sed -i` edits to loops.yaml | low | open | not changed by this branch; outside its scope |
| 2026-10-29-pids-loop#1 | E-502 riser SM-1101 smaller than downcomer | medium | open | not changed by this branch; outside its scope |
| 2026-10-29-pids-loop#2 | tube-rupture cases of E-504, E-503, E-701, E-502 not listed | medium | open | the relief loads were re-run (D-054) with the same cases; no tube-rupture case added |
| 2026-10-29-pids-loop#3 | loop equipment notes carry pre-simulation values | low | open | as pids-front#6: list notes not refreshed by D-052 |
| 2026-10-29-pids-loop#4 | PSV-2210 silencer not drawn or listed | low | open | not changed by this branch; outside its scope |
| 2026-10-29-pids-front#1 | SM-1038/SM-1040 risers smaller than downcomers | medium | open | not changed by this branch; outside its scope |
| 2026-10-29-pids-front#2 | I-101 does not close the tail-gas XV-1105 | medium | open | not changed by this branch; outside its scope |
| 2026-10-29-pids-front#3 | no V-201 low-low blow-by protection (I-104 trip-element half fixed in 410bbc7) | medium | open | unchanged; this branch keeps I-104 an alarm (D-056) and b7ab62dd keeps the LZ-1308 response from draining V-201 on one transmitter (S18) |
| 2026-10-29-pids-front#4 | CW velocity basis | low | open | not changed by this branch; outside its scope |
| 2026-10-29-pids-front#5 | FV-1108 carries PZ-1108's loop number | low | open | not changed by this branch; outside its scope |
| 2026-10-29-pids-front#6 | E-203/E-105 notes give concept duties | low | open | D-052 leaves the equipment-list notes with concept duties (E-105 73.5 MW, E-107 0.6 MW against 2,723 kW on the sheet) |
| 2026-10-29-simulation#1 | maturity-balanced fails on model-basis | medium | open | not changed by this branch; outside its scope |
| 2026-10-29-simulation#2 | D-026 maturity list omits energy closure | low | open | not changed by this branch; outside its scope |
| 2026-10-29-simulation#3 | R102B/R201/R202 bed residual duties | low | open | not changed by this branch; outside its scope |
| 2026-10-29-simulation#4 | adjust/design-spec core limit without a core issue | low | open | not changed by this branch; outside its scope |
| 2026-10-29-design#1 | S5 targets not met: lifting-study and maturity-balanced fail, no class 4 estimate | high | open | lifting-study and maturity-balanced now pass (cheme check); the class 4 estimate part not re-checked |
| 2026-10-29-pids-mid#1 | TV-1601 couples LTS and methanator inlet temperatures | medium | open | not changed by this branch; outside its scope |
| 2026-10-29-pids-mid#2 | rich solvent flashes after LV-1405 | medium | open | not changed by this branch; outside its scope |
| 2026-10-29-pids-mid#3 | S37 link vs M501 sheet | low | open | not changed by this branch; outside its scope |
| 2026-10-29-pids-mid#4 | FIC-1407 signal line along the AM-1060 pipe | low | open | not changed by this branch; outside its scope |
| 2026-10-29-pids-mid#5 | final elements carry other loops' numbers | low | open | not changed by this branch; outside its scope |
| 2026-10-29-pids-mid#6 | relief coverage of C-301 and R-401/E-402 not stated | low | open | not changed by this branch; outside its scope |
| 2026-10-29-layout#3 | take-off without pipe classes or insulation, utility piping left out | medium | open | not changed by this branch; outside its scope |
| 2026-10-29-layout#5 | ladder, cage and walkway access defects | medium | open | not changed by this branch; outside its scope |
| 2026-10-29-layout#6 | toppling criterion dropped for area racks, untracked | medium | open | not changed by this branch; outside its scope |
| 2026-10-29-layout#7 | blocked bundle pulls and valves out of reach untracked | low | open | not changed by this branch; outside its scope |
| 2026-10-29-layout#8 | hand-corrected pinned routes step up and down | low | open | not changed by this branch; outside its scope |
| 2026-10-30-datasheets#1 | high-pressure gas exchanger areas from gas-service rows (upper bounds) | medium | open | D-052 refilled the areas with the same Table 12.1 rows |
| 2026-10-30-datasheets#2 | E-502 cold-end approach 0.67 K | medium | open | E-502 hot outlet still 532.6 K against 531.93 K saturation (E-502.yaml lmtd_k source) |
| 2026-10-30-datasheets#3 | sheets made final with open fields | medium | open | gate datasheets fails on this branch as on origin/main (weights missing) |
| 2026-10-30-datasheets#4 | datasheet notes copy pre-simulation list values | low | open | D-052 leaves list and sheet notes with concept values |
| 2026-10-30-datasheets#5 | `duty_kw` of adiabatic beds is the fill residual | low | open | refilled by D-052: R-201 7.2 kW, R-501 292.4 kW, still the fill residual on adiabatic beds |
| 2026-10-30-datasheets#6 | coil bank orientation list vs layout | low | open | 12 cheme.datasheet-dimension-layout warnings on this branch as on origin/main |
| 2026-10-30-datasheets#7 | equipment-list assumed values marked only in the header | low | open | the new E-701 material entry (D-053) and the changed design temperatures are not marked ASSUMED on the entry either |
| 2026-10-30-datasheets#8 | datasheets written by a script | low | open | D-052 ran the script again (new mode `refresh`), disclosed in D-052 |
| 2026-10-30-hazop-r2#1 | tube rupture of E-302 and E-105/E-201 missing from the HAZOP | medium | open | H-01 reassessed and re-stamped on this branch (14d7eb6d); no tube-rupture scenario added |
| 2026-10-30-design-s11#1 | CW headers 3.8 m deep along PR-1 not checked against the bent footings; earthworks untracked | medium | open | not changed by this branch; outside its scope |
| 2026-10-30-design-s11#2 | P-114 tee order stretches the K-501 branches; reordering untracked | low | open | not changed by this branch; outside its scope |
| 2026-10-30-design-s11#3 | router moves of PG-1088, PG-1089 and the X-601 lift height not disclosed | low | open | not changed by this branch; outside its scope |
| 2026-10-30-detail-gates#2 | some "buried" CW branches not buried in the model | medium | open | not changed by this branch; outside its scope |
| 2026-10-30-layout-s10-r2#2 | post count 252 vs 260 in D-047; bridge proposals across the CP-211/CP-212 access not marked | low | open | not changed by this branch; outside its scope |
| 2026-10-30-detail-gates#3 | CW supply and return of K-101, K-501, K-701 share one nozzle point | medium | open | not changed by this branch; outside its scope |
| 2026-10-30-layout-s5e#1 | new tray ends sit over the K-101 motor-withdrawal space | medium | open | not changed by this branch; outside its scope |
| 2026-10-30-layout-s5e#2 | buried cooling-water lines run under crane pads, unrecorded (CWR-1116 under CP-505) | low | open | not changed by this branch; outside its scope |
| 2026-10-30-design-s5e#1 | E-503 shell no longer vents itself (S1/S2 radial at the centreline) | medium | open | not changed by this branch; outside its scope |
| 2026-10-30-design-s5e#2 | tray end to terminal box is a horizontal, unsupported run, not a drop | low | open | not changed by this branch; outside its scope |
| 2026-10-30-design-s5e#3 | D-046 names E-504, not E-502 (260 t), as the governing lift from CP-507 | low | open | not changed by this branch; outside its scope |
| 2026-10-30-design-s5e#4 | owner's accept reasons describe lifts that have changed (CP-507) | low | open | not changed by this branch; outside its scope |
| 2026-10-30-detail-gates#4 | cable count misstated (274 vs 180) | low | open | not changed by this branch; outside its scope |
| 2026-10-30-detail-gates#5 | motor ratings and cable sizes understate the electrical design | low | open | not changed by this branch; outside its scope |
| 2026-10-30-detail-gates#7 | substation yard and control-room gas protection not placed | low | open | not changed by this branch; outside its scope |
| 2026-10-30-layout-s5b-r3#1 | E-301 and V-701 lanes clear only with a pipe over the pad | medium | open | not changed by this branch; outside its scope |
| 2026-10-30-layout-s5b-r3#2 | proposal gives the withdrawn licence reason | low | open | not changed by this branch; outside its scope |
| 2026-10-30-design-s5b-r3#1 | D-035 says no bulk estimate is written, but estimate.* exist | low | open | not changed by this branch; outside its scope |
| 2026-10-30-design-s5b-r3#2 | mixed factor bases, small-project D&E | low | open | not changed by this branch; outside its scope |
| 2026-10-30-design-s5b-r3#3 | "40 kW" without a locator | low | open | not changed by this branch; outside its scope |
| 2026-10-30-design-s5b#2 | steam-system package sensitivity unexplained | medium | open | not changed by this branch; outside its scope |
| 2026-10-30-design-s5b#5 | PR #257 body is the S5 round-0 text | low | open | not changed by this branch; outside its scope |
| 2026-10-30-layout-r3#1 | Z-HAZ-FUEL misses the fuel and tail-gas valve trains | medium | open | not changed by this branch; outside its scope |
| 2026-10-30-relief#1 | three tube-rupture cases not listed (E-105/E-201 into PSV-1310's section, E-302) | medium | open | D-054 re-ran the loads with the same cases |
| 2026-10-30-relief#2 | the power-failure flare load (about 139 t/h) is the whole S24 flow, including the K-101 air that stops | medium | open | D-054 still quotes about 139 t/h for the power failure (S24 138,686 kg/h) |
| 2026-10-30-relief#3 | indicative full-open Kv assumes a linear trim | low | open | D-054 kept the method (LV-1405 Kv 249 -> full open 356) |
| 2026-10-30-design-s5b#1 | two H101 conversions `given` on sources that do not cover the duty | medium | open | not changed by this branch; outside its scope |
| 2026-10-30-design-s5b#3 | D-033's pad_search.py only in ignored build/ | low | open | not changed by this branch; outside its scope |
| 2026-10-30-design-s5b#4 | PROGRESS row describes the reverted E-504 move | low | open | not changed by this branch; outside its scope |
| 2026-10-30-design-s5b-r2#1 | bulk rates and factors left as the example on an over-broad licence reading | medium | open | not changed by this branch; outside its scope |
| 2026-10-30-design-s5b-r2#2 | crane chart ruled out with the same argument | low | open | not changed by this branch; outside its scope |
| 2026-10-30-design-s5b-r2#3 | K-102/K-103 simulated sizes not used in the equipment estimate | low | open | not changed by this branch; outside its scope |
| 2026-10-30-detail-gates#1 | S9 made layout-3d and lifting-study worse on its branch | medium | closed 4d6df0d | as recorded in 2026-10-30-design-s5e; gates layout-3d and lifting-study pass on this branch |
| 2026-10-30-detail-gates#6 | committed layout model did not reproduce | low | closed 4d6df0d | as recorded in 2026-10-30-design-s5e; gate layout-3d (model current) passes on this branch |
| 2026-10-30-layout-s5b-r3#3 | DW-1073 undrained pocket and unsupported risers | low | open | not changed by this branch; outside its scope |
| 2026-10-30-layout-s10#1 | PC-1083 sleeper route runs through the foot of V-401's ladder | high | open | not changed by this branch; outside its scope |
| 2026-10-30-layout-s10#2 | new low-point drains and the CO2-1142 drain pot only in D-047's prose | medium | open | not changed by this branch; outside its scope |
| 2026-10-30-layout-s10#3 | K-501 lift lane gains a blocker (PT-M-K-501 drop) | low | open | not changed by this branch; outside its scope |
| 2026-10-30-layout-s10#4 | grade runs cross open ground; crossings and sleepers unrecorded | low | open | not changed by this branch; outside its scope |
| 2026-10-30-layout-s10#5 | review gates go stale after S10 | low | open | not changed by this branch; outside its scope |
| 2026-10-30-layout-s11#1 | columns stand over buried CW pipes | medium | open | not changed by this branch; outside its scope |
| 2026-10-30-layout-s11#2 | voltage-class tray split stops at PR-1 | medium | open | not changed by this branch; outside its scope |
| 2026-10-30-layout-s11#3 | the 1 m hop lifts whole CW branches, not only crossings | low | open | not changed by this branch; outside its scope |

## Drawing

No P&ID changed on this branch, so the drawing counts are those of origin/main. Validate on
the branch prints 14 `drawing` lines. The non-zero counts are line crossings only, all
accepted (gate `drawing-clean` ok):

| sheet | line-crossing |
|---|---|
| P-102 | 4 |
| P-103 | 1 |
| P-104 | 2 |
| P-105 | 3 |
| P-106 | 5 |
| P-107 | 1 |
| P-110 | 2 |
| P-111 | 2 |

Every other count on every sheet is 0. No tiles were read, because no sheet changed.

## Checked and fine

- Datasheet operating values against `cheme process streams`: S3, S6, S12, S13, S17, S24,
  S28, S38, S80, S82, S83, S84, S88.
- Design temperatures by D-032 on the sheet and in the list.
- E-106 LMTD and energy balance; K-101 power scaling; the cost and TEA figures of D-052.
- The E-701 MDMT arithmetic and its material, with the D-053 sources summarised and not copied.
- The relief loads, reproduced by the unchanged script.
- The loop ratios and steam to carbon; the new gate (script read, run, passes).
- The bypass texts against the sequences. Every tag in the new control texts exists.
- HAZOP entries stay `proposed`, with no new band, rating, frequency, team or approval.
- The line-end re-classification; LCA outputs current.

## Not checked

- The 46 regenerated datasheet drawings (.svg): validate reports none stale.
- Each of the 46 datasheets field by field: spot checks above only.
- The TEA cash-flow and sensitivity rows.
- Whether the D-053 sources say what is summarised: the pages were not re-read by the reviewer.
- The class 4 estimate part of 2026-10-29-design#1.
- The two reviewer commits b7ab62dd and 14d7eb6d have no independent review: a human should
  read them.

## Verdict

Merge after the human reads b7ab62dd and 14d7eb6d.

- No critical or high finding of this review is open: #1 (medium) and #2 (low) are fixed on the
  branch, #3 and #4 are low and open.
- The carried high findings 2026-10-29-design#1 and 2026-10-30-layout-s10#1 predate the branch
  and are not touched by it.
- H-01 was reassessed by this reviewer (an agent, not a team) and re-stamped: draft, 0 errors,
  0 warnings.
- Merge: pending, by a human or the reviewer, not the author.
