---
stage: design-brief/v1
issue: 1048
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: null
process_id: null
family: out-of-taxonomy
family_note: mineral products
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
    document: 1048-insulation.md
    issue: 1048
    author: codex
  sha256: 5ab0f6db59e151635110bd722f84cf2b19974e19804d5728f6ec2d3535f891f0
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product sets 1 t of packaged, cured board at the factory gate, net of packaging, equal
          to 166.7 m². No plant rate is fixed.
      feeds:
        state: present
        evidence: Factory boundary lists basalt as screening feed, coke, aqueous binder, oil and gas.
          The balance needs 970 kg fresh rock, 30 kg binder solids and 5 kg oil.
      product_grade_state:
        state: present
        evidence: Product is unfaced stone-wool board to ROCKWOOL RW3, 100 mm thick, 60 kg/m³ and 0.034
          W/(m·K).
      route:
        state: present
        evidence: The route text selects a coke-fired cupola with rotary fibre formation and rejects glass
          wool, foams and aerogel.
      boundary:
        state: present
        evidence: Factory boundary runs from melting to wrapped board with off-cut recovery and gas treatment.
          Quarrying, binder manufacture and use are outside.
      assumptions:
        state: present
        evidence: Screening balance assumes 3% binder, 0.5% oil, 20 kg separated shot with 15 kg returned,
          and no other mineral loss.
      comparison:
        state: present
        evidence: 'Product and evidence of scale names ROCKWOOL RW3 at 100 mm, 60 kg/m3 and 0.034 W/(m
          K) as commercial benchmark. Thin: it compares grade only. No yield or energy comparison is made.'
      target:
        state: absent
        evidence: No next work output is named. The text ends with the emissions screen and lists values
          that are OPEN.
    consistency:
      confirmed: true
      evidence: Recomputed 166.7 m², 985 kg gross charge, 970 kg fresh rock, 1,040 kg cut feed, zero residual,
        164 to 197 kg coke and 0.92 to 0.95 kg NOx per tonne. All agree with the stated recycle splits.
        Route, boundary and product describe the same factory.
    sources:
      confirmed: true
      evidence: All three sources were read and support what the brief attributes to them. [S] gives RW3
        at 60 kg/m3, 0.034 W/(m K) and 100 mm. [B] gives the Bridgend site potential above 200,000 t/year,
        the melting routes with mixed fuel in Denmark, gas in the USA and electric melters in Norway,
        Russia and Canada, the cupola, spinner, binder, oil and curing-oven sequence, and 2,610,870 m3
        of natural gas for the Line 3 areas. [E] gives basalt as the mineral, about 5 to 6 parts mineral
        to 1 of coke, shot at up to half the mass of raw mineral wool, the phenol-formaldehyde binder
        and 0.8 kg NOx per Mg of total feed charged at rating E for an uncontrolled cupola.
    open: []
    deferred:
    - Commercial recipe, rock assay, measured shot and trim rates.
    - Gas use per tonne, which needs the output of Line 3.
    - Measured stack emissions and bonding value of returned trim.
---
# Insulation — unfaced stone-wool board

[Issue #1048](https://github.com/ChemE-as-Code/process-library/issues/1048) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
**Proposed, unreviewed · P3**

## Product and evidence of scale

Use **1 t of packaged, cured board at the factory gate**, measured net of
packaging. The commercial benchmark is ROCKWOOL RW3 at 100 mm thickness,
nominal density 60 kg/m³ and declared thermal conductivity 0.034 W/(m·K) [S].
At nominal dimensions each square metre weighs 60 × 0.100 = 6 kg, so
1,000 / 6 = **166.7 m²** before installation losses.

ROCKWOOL describes these operating stone-wool routes [B, p. 11].
Capacities are **OPEN** where the report gives no figure for the installations.

| Melting route | Demonstrated location | Reported capacity |
| --- | --- | --- |
| Coke-fired cupola | Bridgend, Wales | Potential site capacity above 200,000 t/year after expansion [B, pp. 8, 23] |
| Mixed-fuel furnace using coke, natural gas and biogas | Denmark | **OPEN** |
| Gas-only melting | USA | **OPEN** |
| Electric arc melters | Norway, Russia and Canada | **OPEN** |

Select the coke-fired cupola with rotary fibre formation because Bridgend
documents both industrial scale and the operating equipment on Line 3 [B].
Actual line output, the share allocated to slabs and manufacture of this
particular grade on that line remain **OPEN**.

Reject glass wool because its glass batch would require a separate melt balance.
Limit the case to thermal insulation. Electrical insulators require separate
material and service specifications. Reject EPS/XPS and PU because polymer
foaming uses different feeds and equipment (see [foamed plastics](1006-foamed-plastics.md)
and [foams](1007-foams.md)), and aerogel because gel formation and drying
would require a separate process.

## Factory boundary

Receive mineral rock (basalt as the screening feed [E]), coke, combustion air,
natural gas, aqueous resin binder, oil, water, electricity and wrapping material.
Melt the charge in the cupola, fiberise the melt on spinners, spray binder and
oil, collect and compress the web, then set the binder in a gas-heated curing
oven [B, E]. Cool, cut to size and wrap for dispatch. Include off-cut recovery,
cupola gas treatment and oven exhaust oxidation. Track stack gases, water
discharges, captured dust and unrecovered solids at the gate.

Exclude quarrying, upstream supply of fuels, binder and packaging, distribution,
installation, use and end-of-life treatment.

## Screening balance per tonne

Use a dry board-material balance. **ASSUMED** trial splits below test recycle
accounting only. The commercial recipe, measured yields and recycle equipment
are **OPEN**. Fuel, air, carrier water and wrapping are outside this subtotal.

- Set retained binder solids to 3% and oil to 0.5% for the calculation.
  With full retention, fresh binder solids = 0.03 × 1,000 = 30 kg and oil =
  5 kg. Mineral in saleable board = 1,000 − 30 − 5 = 965 kg.
- EPA reports that unfiberised mineral (shot) can account for up to half
  the mass of raw mineral wool [E, p. 11.18-2]. The **ASSUMED** 20 kg/t
  covers only separated shot. All remaining shot stays in the board and
  counts toward its 965 kg of mineral. Return 15 kg of separated shot
  to the melt and purge 5 kg. With other mineral losses set to zero,
  gross charge = 965 + 20 = 985 kg and fresh rock = 985 − 15 = 970 kg.
- Return 40 kg of shredded cured trim directly to web formation.
  Gross cut feed = 965 + 30 + 5 + 40 = 1,040 kg. Cutting yields
  1,000 kg of board and 40 kg of trim, including 1.2 kg of already cured
  binder. Its contribution to bonding remains **OPEN**.
- External residual = (970 + 30 + 5) − (1,000 + 5) = **0 kg** by construction.
  Check rock loss on ignition, coke ash transfer, dust, binder volatilisation
  and moisture before using this as a plant balance.

**Melt fuel.** EPA reports a mineral-to-coke mass ratio of about 5–6:1
for US cupolas charged with slag and rock [E]. Transfer of this ratio to
the basalt charge is **ASSUMED**.
Applying that range to gross charge gives 985 / 6 to 985 / 5 =
**164–197 kg coke/t board**. This excludes oven and afterburner gas.
ROCKWOOL reports existing natural gas use of 2,610,870 m³ for the Line 3
areas studied for fuel switching [B, Table 4.2.1, p. 46]. Gas per tonne remains
**OPEN** because actual output is unknown. Site fuel analyses are **OPEN**.

For an emissions screen, EPA gives 0.8 kg NOₓ per tonne of total feed charged
for an uncontrolled cupola (rating E) [E]. Including coke in the charge gives
0.8 × (0.985 + 0.164 to 0.197) ≈ **0.92–0.95 kg NOₓ/t board** before
controls. Each additional kilogram of separated shot per tonne raises gross
mineral charge by 1 kg. At fixed fuel ratio and emission factor, coke demand
and estimated uncontrolled NOₓ scale in proportion to gross mineral charge.
Bridgend stack performance requires site measurements.

## Source register

- [S] [ROCKWOOL UK, RW Slabs technical datasheet](https://p-cdn.rockwool.com/siteassets/rw-uk/downloads/datasheets/rw-slabs.pdf),
  p. 3, acoustic and thermal performance, and p. 5, dimensions.
  Manufacturer copyright, specification facts only.
- [B] [IHA-2A-ROC, final feasibility report, February 2023](https://assets.publishing.service.gov.uk/media/6480879d103ca60013039b1e/iha-2a-roc-final-report.pdf),
  pp. 8 and 23 for capacity, p. 11 for melting routes, §3.3.2.1, pp. 34–35
  for existing equipment and Table 4.2.1, p. 46 for gas use.
  Public project report, facts only, no rights assumed over third-party material.
- [E] [US EPA, AP-42 §11.18, Mineral Wool Manufacturing](https://www.epa.gov/sites/default/files/2020-10/documents/c11s18.pdf),
  pp. 11.18-1 to 11.18-3 for feeds, fuel ratio, shot and operations,
  p. 11.18-8, Table 11.18-5, uncontrolled cupola for NOₓ.
  US federal work, public domain in the US. Individual facts used only.
