# Tracking process development

The [execution tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306)
coordinates individual process issues. [coverage.md](coverage.md) and coverage.yaml remain
the accepted coverage/ranking plan (#47); issues track execution, sources and review.

## Issue structure

Use the **Process development** form and label `type:process` for one canonical issue per
chemical/process initially. Reuse ammonia #304 and toluene HDA #302. Split route issues when
they have distinct owners, models/boundaries or evidence targets; link the parent.
Electricity mixes and regional sensitivities usually remain scenarios of the same route.
Create issues for selected work rather than inventing a full literature list.

Use the **Process development tracker** form (`scope:library`, `type:tracker`) for a batch.
Literature discovery uses `scope:library`, `type:research`. Keep existing engineering action,
hold, query, change, gate and waiting labels unchanged. Do not put a guessed process folder
in the engineering forms: their existing label workflow verifies folders on main.

Initial batch: ammonia #304; hydrogen #117; methanol #118; nitric acid #119; urea #120;
chlor-alkali #121; steam #122; cooling water #123; wastewater #124; toluene HDA #302.
The utility tickets assess/improve existing datasets. This is a working batch, not a
claim of readiness. Add the remaining coverage candidates as they are selected.

## Reference record

A real plant (operator, site, status) goes in `deployments/<id>.yaml` ([Deployments](deployments.md)),
not only in the issue.

Append references and example plants to the relevant process issue with:

- citation and link, version/date and exact table/section;
- purpose: candidate suggestion, design input, model basis or comparison;
- access/read status and numerical basis/boundary;
- reuse limits, assumptions and outstanding questions.

Keep independently held-out benchmark answers outside design-agent access, including issue
comments when agents can read GitHub. Mentioning a paper is not independent validation.

[Text-to-flowsheet candidates #115](https://github.com/ChemE-as-Code/process-library/issues/115)
use only process names/types as suggestions, not the authors' datasets, expert drawings,
graphs, code, logs or simulation files.
The [crosswalk of its 30 process names](discovery/115-text-to-flowsheet-crosswalk.md) compares them with
the library and lists the candidates.
The [LAPSE model crosswalk](discovery/314-lapse-models-crosswalk.md) maps simulation records to existing routes and identifies publications to check for design and inventory facts.
[DWSIM/FOSSEE flowsheets #313](https://github.com/ChemE-as-Code/process-library/issues/313) (CC BY-SA)
are leads only: names and references, never files, drawings or stream values.
The [triage of its 275 entries](discovery/313-dwsim-fossee-triage.md) holds the pilot outcome and the candidates.
[Future-process catalogue #174](https://github.com/ChemE-as-Code/process-library/issues/174) uses Wikipedia's
chemical-process category and Ullmann's Encyclopedia for names only. The
[Wikipedia and coverage crosswalk](discovery/174-wikipedia-coverage-crosswalk.md) sorts the names read so far, maps the
coverage plan to issues and processes, and states what is still **OPEN**.
[CRYSTAL prioritization #116](https://github.com/ChemE-as-Code/process-library/issues/116)
uses its 52 hub chemicals (section 5 / Figure 4 / Table S9), distinct from 50 hotspots.
The [CRYSTAL hub crosswalk](crystal-hub-crosswalk.md) maps the hubs to the registry, the coverage
plan, processes and issues (47 candidate tickets #126–#172 and five reused tickets). The names are
read from Figure 4b, because v1, the only version on 31 December 2026, leaves Table S9 out: the
check against it is **OPEN**. A second reading corrected three labels; #151 (chloromethane) is not a
hub ticket, and iodoethane is a hub without a ticket. No inventory import is requested.

## GitHub Project setup

The organization project [Process Library Development Project](https://github.com/orgs/ChemE-as-Code/projects/1)
is not public yet: the link opens only for people with access to the project. It is configured through signed-in Chrome, with process-library as its default repository.
It contains 57 canonical process tickets (the next-10 batch plus the 47 new hub candidates).
The Development pathway, Activity and Evidence maturity boards separate next milestones,
current work and calculation evidence; Planning is the editable process table.
The API credential still lacks Projects scopes; use an authorized browser or Projects credential
for subsequent administration. The fields below describe the intended tracking vocabulary.

| Field | Values / meaning |
| --- | --- |
| Status | Backlog, Ready, In progress, In review, Done |
| Calculation maturity | Not assessed, None, Sourced, Balanced, Predictive, Engineering |
| Target maturity | Explicit target for this scoped issue; use Not applicable for inventory-only work |
| Entry tier | 0 stoichiometric screening, 1 sourced conceptual inventory, 2 flowsheet design |
| Review status | Not assessed, Unreviewed, Review requested, Reviewed with limitations, Reviewed |
| Development priority | P1 next batch, P2 later, P3 candidate; priority is planning, not evidence |
| Next milestone | Next concrete task in the development pathway below |
| Target deliverable | References, defined brief, BFD, sourced inventory, balanced PFD, preliminary/basic engineering or optional detail/3D |
| Process ID / route | Stable IDs once chosen; unknown stays unknown |
| Evidence | Text/link to report and commit, plus pinned core/backend version |
| Assignees | Owner; leave unassigned until agreed |

### Gradual engineering pathway

The **Development pathway** board is grouped by Next milestone. Each column names the
next task, not an achieved engineering qualification. The **Activity** board remains grouped
by Status, **Evidence maturity** by Calculation maturity, and **Planning** shows priorities,
next milestones and targets.

| Next milestone | Completion check |
| --- | --- |
| 1 - Collect references | Relevant design literature reviewed with exact pages/tables, route, provenance and reuse limits; a hub citation alone is insufficient |
| 2 - Define design brief | Capacity/basis, feeds, product grade/state, route, boundary, assumptions, comparison and target agreed |
| 3 - Develop BFD | Major blocks, reactions/separations/recycles and boundary streams documented |
| 3b - Develop sourced inventory | Explicit basis, boundary, sourced exchanges, units, provenance, assumptions and checks; a separate branch for inventory work |
| 4 - Develop PFD and balances | Stream table, thermodynamics/models, material/energy closure, utilities and comparison checks |
| 5 - Preliminary engineering | Scoped equipment sizing and preliminary controls, operability and hazard review |
| 6 - Basic engineering | Agreed P&IDs, datasheets, utilities, controls, layout and cost basis, with appropriate review |
| 7 - Detail and 3D (optional) | Explicitly chosen detailed design/model deliverables and review requirements |
| 8 - Verify agreed target | Check the current deliverable against the brief; link evidence, limitations and review |
| 9 - Target reached | The current scoped target is accepted, whatever its level |

A process may stop after a brief, BFD, sourced inventory or balanced PFD. Skip phases outside
its agreed scope; detail/3D is optional. These are library planning gates, not certification
of an industrial design. A later extension needs a new scoped target/linked follow-up.
Consider limiting active development to 2–3 processes and unblocking shared utilities early.

### Initial priorities and targets

On 27 October 2026, all 57 cards received planning values and matching priority labels:

- **P1 (10):** #302, #304, #117–#124: the established core/utility batch.
- **P2 (15):** #126–#129, #131–#132, #137, #148, #164–#166, #169–#172: broader expansion candidates.
- **P3 (32):** remaining hub candidates: research backlog.

These are editable planning choices, not a replacement for the committed coverage ranking.
The seven non-utility P1 entries target a **Balanced PFD**; steam, cooling water and wastewater
target a **Sourced inventory** audit. The 47 new candidates initially target a **Defined brief**.
Five cards (#302, #304, #122–#124) start at defining their brief/audit scope; the other 52 start
at collecting references. Existing citations/datasets do not establish calculation maturity.

Ready means the next scoped work has inputs and no blocking dependency. In review means evidence
is ready for a separate reviewer. Done means that issue's declared target is verified, not that
every process is Engineering or public. Use existing `waiting:input`/`waiting:work` labels and
linked dependencies for blocked work; do not turn blocked into a maturity level.
Retain `status:in-progress` and `status:for-verification` on engineering action items where used.

The ten canonical issues above and all 52 hub crosswalk entries are backfilled (57 distinct cards).
Auto-add is enabled for open `type:process` issues in this repository. New items default to
Backlog and Calculation maturity Not assessed. Next milestone defaults to collecting references for new cards. Set priority and target explicitly
when triaging; the issue form does not automatically synchronize custom Project fields. Do not automate
calculation maturity changes from workflow state, labels, merge or closure. Update calculation
maturity only after reviewing a current `cheme maturity` report (where applicable) at a recorded commit.
Inventory-only entries record dataset evidence and leave plant calculation maturity Not assessed.
Record independent review separately. A new entry is public from the change that adds it
([ADR 0036](adr/0036-public-is-the-default-publication-status.md)); an entry kept `internal` states why.

## Maintaining the tracker

Link new process issues from #306 and their route parents. Add PRs and sources to individual
issues as work progresses. Update coverage.yaml and its generated table only through reviewed
repository changes. Close scoped issues after verification; open a linked follow-up when pursuing
a higher tier or calculation maturity or a materially different route. The Project is a planning
view, not a replacement for committed manifests, balance results, calculation maturity evidence or
review records.

## Old issue numbers

Nine issues were recreated on 2026-11-01. Run records (`processes/*/runs/`) and review records
(`processes/*/reviews/`) stay as written and still use the old numbers, as do commit messages:

| Old | New | Issue |
| --- | --- | --- |
| #42 | #302 | toluene HDA case study |
| #85 | #303 | LCI database rigour |
| #86 | #304 | ammonia-1 case study |
| #87 | #305 | maturity terminology |
| #114 | #306 | process development tracker |
| #275 | #307 | ammonia-1 control-complete rerun |
| #278 | #308 | LCI datasets for methanol-1 and urea-1 |
| #279 | #309 | LCI gaps before public release |
| #280 | #310 | LCI quality gaps |

## Design brief acceptance

An independent agent may accept a design brief for phase 2 under [ADR 0082](adr/0082-design-brief-acceptance.md).
This means the scope is clear enough to start work. It makes no claim about design quality,
numerical correctness or human review. Review status remains people-only.

1. Copy `templates/process/` for a new process. In `process.yaml`, set
   `brief: {issue: 42, author: agent-a}` using the actual parent issue number and stable
   author identity. In `DESIGN.md`, set the same issue number, leave the gate unaccepted
   and fill the eight sections. Keep the header and headings as supplied. Older free-form
   DESIGN.md files can use the same record without adding a header.
2. A different agent checks each statement against the other seven and follows every claimed
   source. In the template header and the findings use `unchecked` for unexamined,
   `absent` for checked and missing, or `present` for a statement located. Give a locator
   and finding for each checked item. Record inconsistencies, unsupported claims and anything
   that could not be confirmed within phase 2 in `open`. A missing route, a capacity awaiting
   a person's agreement or a blocking licence keeps the gate open. Later sizing, material
   selection or HAZOP goes in `deferred` when outside this scope and does not block the gate.
3. Set `consistency.confirmed` only when the eight items agree, and `sources.confirmed`
   only when all claimed sources support their statements (explain if none are claimed).
   Both must be true for acceptance. Prepare a findings JSON file. This illustrative partial check leaves the gate unaccepted.

```json
{
  "agent": "agent-b",
  "consistency": {"confirmed": false, "evidence": "Cannot compare throughput until the feeds are known."},
  "sources": {"confirmed": false, "evidence": "Only checked capacity, explicitly assumed."},
  "open": ["Capacity awaits agreement", "Feed composition missing"],
  "deferred": ["HAZOP during detailed design"],
  "items": {
    "capacity_basis": {"state": "present", "evidence": "Capacity/basis gives annual output and operating hours."},
    "feeds": {"state": "absent", "evidence": "Feeds section empty."},
    "product_grade_state": {"state": "unchecked", "evidence": ""},
    "route": {"state": "unchecked", "evidence": ""},
    "boundary": {"state": "unchecked", "evidence": ""},
    "assumptions": {"state": "unchecked", "evidence": ""},
    "comparison": {"state": "unchecked", "evidence": ""},
    "target": {"state": "unchecked", "evidence": ""}
  }
}
```

From the library root with the pinned core, substitute the actual process folder.

```sh
cheme run scripts/brief.py write processes/<id> findings.json
cheme run scripts/brief.py check processes/<id>
```

`write` records even incomplete findings in `brief-acceptance.json` alongside the brief identity
and SHA-256 of DESIGN.md. Commit the record and any updated header. Only `check` returning
zero establishes a current pass. It reads without writing. Any brief edit invalidates the
record even when the header still shows the last decision. Reset the header gate to
`unaccepted` and affected items to `unchecked` when revising. Recheck before writing again.
The public catalog shows the effective gate and names the accepting agent on a pass.

A discovery brief in `docs/discovery/` has no process folder. Add `author` to its front matter and
pass the file instead. The record goes into `acceptance` in the same front matter, and the hash
covers only the text below it ([ADR 0084](adr/0084-standalone-brief-acceptance.md)).

```sh
cheme run scripts/brief.py write docs/discovery/<issue>-<slug>.md findings.json
cheme run scripts/brief.py check docs/discovery/<issue>-<slug>.md
```
