---
stage: design-brief/v1
issue: 1133
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: null
process_id: null
family: out-of-taxonomy
family_note: mechanical recycling
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: absent
acceptance:
  brief:
    document: 1133-material-recovery-facility.md
    issue: 1133
    author: codex
  sha256: 81d8f0e875dc96ae080cb1bc11a2467d4b3e0f9408f428e6544838bbb483bfe8
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Reference line and gate boundary uses 47.5 t/h and 175,000 t/a (about 3,684 h/a); Functional
          unit and allocation sets 1 t as received and accepted at the gate.
      feeds:
        state: present
        evidence: Sorting balance lists 676 kg fibre, 174 kg glass, 21 kg PET, 16 kg steel, 11 kg HDPE,
          9 kg aluminium, 6 kg film and 87 kg other material per tonne, a Seattle household mix used as
          proxy. Operating inputs adds 6.2 kWh, 0.7 L diesel and 0.6 kg wire.
      product_grade_state:
        state: present
        evidence: 'Sorting balance names seven dispatched fractions: baled fibre, PET, HDPE, steel, aluminium
          and film, and loose glass, at an assumed 100% purity. Commercial grades and assays are OPEN.'
      route:
        state: present
        evidence: 'Reference line gives five dry steps: bag opening and manual removal, screening with
          glass clean-up, ballistic separation, magnet and eddy current, then near-infrared PET and HDPE
          sorting with a final manual check.'
      boundary:
        state: present
        evidence: Gate boundary and Functional unit run from weighing accepted loads to dispatch. Collection,
          downstream reprocessing, and haulage and disposal of residue are outside.
      assumptions:
        state: present
        evidence: 'Marked in place: equipment order, transfer of the Seattle mix and of modelled capture
          rates to an English line, ideal purity, landfill for residue, dry separation and the low-end
          electricity case.'
      comparison:
        state: present
        evidence: Operating inputs compares the 6.2 kWh/t model default with 13.8 kWh/t for single-stream
          processing and 23.8 kWh/t measured at one facility.
      target:
        state: absent
        evidence: No next output is named. The text lists OPEN data (yields, grades, prices, compressor
          and dust extraction power, water) but no diagram, balance, record or model to produce next.
    consistency:
      confirmed: true
      evidence: Recomputed 3,684 h/a, the 99.26% fibre capture from 178 kg at 100% and 498 kg at 99%,
        every output row, 15.51 kg missed targets, 102.51 kg residue and closure at 1,000 kg. All agree.
        The allocation proposal matches the system model's order and its price ratio of 5. Equipment,
        products, boundary and balance use the same fractions.
    sources:
      confirmed: false
      evidence: 'Confirmed: [C] autumn 2024 opening and 175,000 t/a capacity; [S] 47.5 t/h average, up
        to 250,000 t/a, size-then-shape-then-material separation with optical sorters, and household feed
        of paper, plastics, glass and metals. Unread: [P], the Pressley study, excluded by robots.txt.
        It carries the feed composition, every capture rate, the 10% residue and all energy, diesel and
        wire figures. The operator''s page also cites robotic arms and purity up to 99%, which neither
        contradict nor verify the assumed 100%.'
    open:
    - 'Sources not confirmed. [P] (Pressley et al., robots.txt excludes it) could not be read and carries
      the whole sorting balance (Table 1 feed, Table 5 capture) and the operating inputs of 6.2, 13.8
      and 23.8 kWh/t, 0.7 L diesel and 0.6 kg wire. Needed: a reading of its Tables 1, 3, 5 and 6 and
      sections 2 and 3, or another source for these figures.'
    deferred:
    - Measured cross-contamination, moisture and grade assays replace the ideal-purity assumption in a
      later balance.
    - Gate prices and the choice between mass and economic shares can wait for the inventory.
    - Compressor, dust extraction and misting demand belong to equipment sizing.
---
# Material recovery facility for mixed household recyclables

Issue #1133 · P3 discovery brief. The service is dry sorting of commingled
household recyclables collected separately from residual refuse. The reference
line combines operating scale from England with a US sorting model. **OPEN**
for qualification are site-specific yields, product grades and utility records.

## Reference line and gate boundary

Coventry City Council [C] reports that Sherbourne MRF opened in autumn 2024
with capacity for 175,000 t/a. The operator [S] reports an average 47.5 t/h
and a maximum 250,000 t/a. Use **47.5 t/h and 175,000 t/a** as the reference
case (about 3,684 running hours per year, *calculated* by division).
The higher figure is a capacity ceiling. Actual annual receipts are **OPEN**.

**ASSUMED** arrangement based on the equipment families in [S] and [P, §2.2].
This is a proposed line, with no claim that Sherbourne uses this exact sequence.

1. Weigh accepted loads, tip and meter by loader. Open bags mechanically where present and manually remove bulky rejects and accessible film.
2. Screen by size, divert cardboard and clean the glass-rich unders with air and optical separation. Send fines and rejected glass to residue.
3. Use a ballistic separator to divide flat paper and film from rolling containers. Pick remaining film from the flat stream and check paper quality.
4. Lift steel with an overband magnet and eject aluminium by eddy current. Spread remaining containers on belts for successive near-infrared (NIR) PET and HDPE sorts with compressed-air ejection.
5. Manually check products, bale fibre, plastics and metals, and load glass loose. Collect missed targets and contaminants for hand-over to **landfill** (ASSUMED). Haulage and disposal are outside the gate.

## Functional unit and allocation

Use **1 t as received and accepted at the gate** (ASSUMED basis). Input mass
measures the sorting service even when the mix of saleable grades changes.
Include on-site handling through dispatch. Exclude collection and downstream
reprocessing. Report the joint balance before allocating burdens.

For individual grades, first subdivide dedicated operations under the
[system-model hierarchy](../system-model.md). Neither exergy nor fuel energy
describes the shared sorting work. Propose the WBCSD rule for remaining burdens
across marketable outputs including loose glass. Use economic shares if the
highest to lowest price per kg ratio exceeds 5, otherwise mass shares.
**OPEN** for review pending comparable gate prices and confirmation of saleable
grades. Residue receives no product share or avoided-disposal credit.

## Sorting balance

The English reference plant uses Seattle household recyclables as an
**ASSUMED** feed proxy [P, Table 1 and §2.1]. Feed masses group those
fractions and assign the remainder to other material. Capture is target mass recovered
divided by target mass entering. The single-stream capture rates in
[P, Table 5] are model results based on separation efficiencies set by expert
judgement [P, §2.4 and Table 3 footnote]. They do not represent measured plant
recoveries. Their transfer to this line is **ASSUMED**. Combine
paper grades because some recovered cardboard leaves in mixed paper.
Fibre capture is *calculated* from 178 kg cardboard at 100% and 498 kg other
recyclable fibre at 99% [P]. Purity means target mass divided by shipped
material excluding wire. **ASSUMED** ideal purity throughout isolates capture
losses for this screening calculation. Actual assays are **OPEN**.

| Dispatch fraction | Feed kg/t (*calculated*) | Capture % | Purity % (ASSUMED) | Output kg/t (*calculated*) | Input % (*calculated*) |
|---|---:|---:|---:|---:|---:|
| Fibre bales combined | 676 | 99.26 (*calculated*) | 100 | 671.02 | 67.102 |
| Loose glass | 174 | 95 | 100 | 165.30 | 16.530 |
| PET bales | 21 | 98 | 100 | 20.58 | 2.058 |
| Steel bales | 16 | 98 | 100 | 15.68 | 1.568 |
| HDPE bales | 11 | 98 | 100 | 10.78 | 1.078 |
| Aluminium bales | 9 | 97 | 100 | 8.73 | 0.873 |
| Film bales | 6 | 90 | 100 | 5.40 | 0.540 |
| Residue including other feed | 87 | — | — | 102.51 | 10.251 |
| **Total** | **1000** | | | **1000.00** | **100.000** |

Output equals feed times unrounded capture divided by purity, both as fractions.
Residue is *calculated* as 87 kg other feed plus 15.51 kg missed targets,
consistent with the rounded 10% in [P, Table 5]. Decimal places show closure
only. A realistic balance needs measured cross-contamination between grades
and a moisture check before relaxing the ideal purity assumption.

## Operating inputs per accepted tonne

Electricity estimates and measurements span **6.2–23.8 kWh/t**. Use
**6.2 kWh/t** as a low-end **ASSUMED** case for the reference line. This
model default assumes modern lighting and a small office [P, §3.2 and Table 6].
Fitzgerald et al. (2012) report 13.8 kWh/t for single-stream processing
[as cited in P, §3.2]. An operating MRF recorded 23.8 kWh/t [P, §3.5].

Allow **0.7 L diesel** for mobile handling equipment and **0.6 kg baling wire**
[P, §2.5 and Table 6] (**ASSUMED** transfer to this line). Diesel is a survey-based model input.
Wire leaves with bales outside the recyclables balance. **OPEN** items include
compressor duty and its coverage in the electricity estimate, dust extraction
power, misting and housekeeping water. Assume dry separation without washing
(ASSUMED). Meter suppression water separately before closing the water balance.

## Overlap

This brief owns sorting through dispatch. Further conditioning and conversion
of plastics belong downstream with #1145, `plastic-pyrolysis-1` or
`bhet-pet-glycolysis-1` subject to feed acceptance. No polyurethane grade is
claimed for `polyurethane-recycling-1`. Recovered paper is a potential feed for
#1136, distinct from virgin pulping in `kraft-pulp-1`. A diversion of combustible
rejects to `waste-incineration-1` would replace the landfill hand-over for that
portion. No downstream conversion yields enter this balance.

## Source register

| Key and URL | Material consulted | Reuse terms applied |
|---|---|---|
| P · [Pressley et al., Analysis of material recovery facilities for use in life-cycle assessment](https://backend.orbit.dtu.dk/ws/files/127630183/2015_Pressley_et_al_Analysis_of_Material_Recovery_Facilities_for_Use_in_Life_Cycle_Assessment.pdf) | §§2.1–2.2 and Table 1 for common composition and sorting, §2.4 and Table 3 footnote for expert judgement, Table 5 for modelled capture, §2.5 and Table 6 for operating inputs, §3.2 for the electricity default and Fitzgerald comparison, §3.5 for measured electricity | Public manuscript, copyright retained. Numerical facts and independent calculations only. |
| S · [Sherbourne Recycling, Resource Park](https://www.sherbournerecycling.co.uk/sherbourne-resourcepark) and [About](https://www.sherbournerecycling.co.uk/about) | Park overview and sorting technology paragraphs, About description of household feed | Operator copyright, factual observations only. |
| C · [Coventry City Council, One Coventry Performance Plan 2023–24](https://www.coventry.gov.uk/performance-1/one-coventry-performance-plan-2023-24/26) | Circular economy section, Sherbourne opening and capacity paragraph | Council publication, dated facts only. No republication rights assumed. |

USLCI served only as a discovery lead. No database inventory or encyclopedia
data enter the estimates.
