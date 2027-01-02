---
stage: design-brief/v1
issue: 1061
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: metal fabrication
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: absent
  target: present
acceptance:
  brief:
    document: 1061-lasers.md
    issue: 1061
    author: codex
  sha256: 118b081d927ce8864a2b96e9f8acaeafc6ded2cac9f50109ad6310f83ca4e347
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Functional unit is one productive hour cutting stainless sheet at full output on the
          standard 4 kW flying-optics CO2 machine, including its allocated share of non-cutting electricity;
          annual throughput is OPEN, which ADR 0083 allows once a rate basis is stated.
      feeds:
        state: present
        evidence: Battery limits name customer sheet and pattern, electricity, nitrogen, resonator gas,
          compressed air and cooling make-up, extraction air and filter media; the screening balance quantifies
          60.01 kWh, 5.4 m3 of compressed air, 0.13 L of cooling water and the reported 20.31 L of nitrogen.
      product_grade_state:
        state: present
        evidence: The output is separated, as-cut blanks and reusable remnants returned to the customer,
          with the 1 mm sheet example taken as the ASSUMED job; alloy, accepted dimensions and reject
          count are OPEN.
      route:
        state: present
        evidence: The scope-decision table selects nitrogen-assisted CO2 cutting as a contract service
          and rejects manufacture of a laser component, leaving crystal growth, fused silica grain and
          wafer processing to other briefs.
      assumptions:
        state: present
        evidence: 'ASSUMED items: the 1 mm job, zero nitrogen retention, reaction and recovery so discharge
          equals supply, and zero metal accumulation so incoming sheet equals blanks, remnants, scrap,
          dross and airborne material.'
      boundary:
        state: present
        evidence: 'Three-column table: sheet, pattern and utilities at the gate; load, pierce, cut, unload,
          beam generation, cooling, melt ejection and local fume capture inside; steelmaking, gas manufacture,
          central utilities, machine construction, deburring and downstream waste treatment excluded.'
      comparison:
        state: absent
        evidence: 'No named reference is set against a comparable quantity: the BLS service page establishes
          only that a market exists, with no figure, and the electricity, gas and aerosol numbers all
          come from the one thesis, so the checks in the balance are internal to that source rather than
          comparisons.'
      target:
        state: present
        evidence: 'The closing open point asks for a matched job log with alloy, accepted dimensions and
          yield. Thin: a run record to obtain, and the brief then recommends closing the candidate.'
    consistency:
      confirmed: true
      evidence: Recomputed 55.22 + 2.98 + 1.81 = 60.01 kWh, the 4 kW x 1 h = 4 kWh of internal beam energy
        that is correctly not added, the 3.00 kWh of extraction already inside the 55.22, and the fume
        rate 20 mg/s x 3,600 s = 72 g with its 72f, 72(1-f), 72/h and 72(1-h)/h splits. The items agree
        with each other on the hourly basis. The brief's own caveat that Table 3.7's 20.31 L for nitrogen
        sits against a correlation in m3/h is left as an unresolved unit question rather than carried
        as a verified quantity, and the mass of assist gas is marked OPEN, so it does not contradict another
        item.
    sources:
      confirmed: true
      evidence: 'Confirmed in the thesis: the 4 kW flying-optics machine with a total production load
        of 55.22 kW including the 3.00 kW exhaust sub-unit, the hourly 2.98 and 1.81 kWh of ready and
        table-change time, 5.4 m3 of compressed air, 0.13 L of cooling water, the 20.31 figure for nitrogen,
        and interpolated rates of 20 mg/s aerosols, 0.090 mg/s NOx and 0.010 mg/s ozone at 4 kW, which
        give the 324 mg and 36 mg per hour. The service page confirms nitrogen for stainless steel and
        prototype-to-series contract cutting, and the companion paper the 1 mm stainless sheet. The remaining
        entries carry no claim.'
    open:
    - 'The brief''s own disposition is to close the candidate: it states that a standalone chemical process
      entry would need a separately defined material product and production route, which this cutting
      service does not have, and positions the work as a fabrication-service input to other processes
      instead. Whether to proceed at all, or to park it, is a decision for a person before any phase-2
      scope exists.'
    deferred:
    - A matched job log with alloy, accepted dimensions and yield, plus sheet mass, kerf and metal fractions,
      which are sizing and operating data.
    - Metered cell electricity including any central extraction load, and nitrogen metered at reference
      conditions (LCI work).
    - Fugitive, filter-inlet and stack aerosol measurements to fix the capture and retention fractions
      h and f.
---
# Lasers — contract cutting of stainless steel sheet

[Issue #1061](https://github.com/ChemE-as-Code/process-library/issues/1061) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Execution tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) · **P3**

**Unreviewed discovery brief**. No process ID reserved. Calculation and design maturity not assessed.

## Service and neighbours

BLS offers contract cutting from prototypes through series production and
identifies nitrogen as an assist gas for stainless steel [1]. Kellens studies
eight CO₂ sheet cutters at machine scale [2]. The offer establishes a market
for cut parts. Deployment of the exact study configuration at a service
provider and annual throughput remain **OPEN**.

| Reading | Scope decision |
| --- | --- |
| Laser processing service | Select nitrogen-assisted CO₂ cutting. The customer supplies sheet and a cutting pattern and receives separated, as-cut blanks. |
| Manufacture of a laser component | Reject for this brief. No laser-specific component grade or demonstrated production scale was established here. Keep crystal growth with [sapphire and ruby](1578-sapphire-ruby.md), distinguish [fused silica grain](1363-fused-silica.md) from finished optics and leave overlapping wafer processing to [LED manufacture](1346-led-manufacture.md). |

**Functional unit** — one productive hour cutting stainless sheet at full
output on the standard 4 kW flying-optics CO₂ machine [2], including its
allocated share of non-cutting electricity. Use the 1 mm sheet example [3]
as the **ASSUMED** job. The hour measures work supplied. Conversion to
accepted parts requires the actual pattern, speed and reject count.

## Battery limits

| Purchased or supplied at the gate | Inside the cutting cell | Outlets and exclusions |
| --- | --- | --- |
| Customer sheet and pattern | Load, position, pierce, cut, unload and separate | Return blanks and reusable remnants. Send skeleton and dross to scrap handling. Exclude steelmaking, recycling, deburring and forming. |
| Electricity, nitrogen, resonator gas, compressed air and cooling make-up | Generate and steer the beam, cool the machine and eject melt with nitrogen | Reject heat and discharge spent gases. Exclude gas manufacture, central utility generation and machine construction. |
| Extraction air and filter media | Draw off fume and collect particles locally | Account for spent filters, collected dust, stack discharge and fugitive releases. Exclude downstream waste treatment. |

## Screening balance per productive hour

- **Electricity** [2]. Cutting, ready time and table exchange sum to
  55.22 + 2.98 + 1.81 = **60.01 kWh** (*calculated*). Of this, 4 kW × 1 h =
  **4 kWh** of beam energy (*calculated*) is internal. Do not add it to the
  meter total. Table 3.3 includes the 3.00 kW exhaust system in the 55.22 kW
  production load. The 55.22 kWh cutting figure and the 60.01 kWh total
  therefore already include **3.00 kWh** of extraction during cutting (*calculated*).
- **Other utilities** [2]. Table 3.7 reports **5.4 m³** of compressed air
  and **0.13 L** of cooling water.
- **Assist gas** [2]. Table 3.7 reports 20.31 L for nitrogen, while the
  nozzle correlation in equation 3.3 gives m³/h. Retain the reported quantity
  only as a transcription of the unit basis pending verification. With
  **ASSUMED** zero retention, reaction and recovery, nitrogen discharged
  equals nitrogen supplied (*calculated* on the same basis). Actual volume
  at specified conditions and mass are **OPEN**. Keep the 10 L resonator
  mixture [2] separate from the jet.
- **Fume** [2]. The study sampled aerosols in the exhaust duct. Its
  interpolated rate gives 20 mg/s × 3,600 s = **72 g** reaching the filter
  (*calculated*). Let h be the fraction of generated aerosol reaching the
  filter (0 < h ≤ 1) and f the fraction of that load retained (0 ≤ f ≤ 1).
  Both are **OPEN**. Per productive hour, the filter collects 72f g and the
  stack releases 72(1 − f) g. Total generation is 72/h g, of which
  72(1 − h)/h g escapes as fugitive emissions (*calculated*).
- **Gaseous pollutants** [2]. Table 3.7 reports **324 mg NOₓ** and
  **36 mg ozone**. No removal credit is assigned to either gas.
- **Steel**. With **ASSUMED** zero accumulation, incoming metal equals
  metal in blanks, remnants, scrap, dross and airborne or collected material
  combined. Count the aerosol metal once, before the capture split. Its
  oxide content [2] prevents equating total particle mass with steel loss.
  Sheet mass, kerf and metal fractions are **OPEN**.

## Source register

1. [BLS Laser Technology, laser cutting](https://www.bls-lasertechnology.de/en/services/laser-cutting/).
   Read the public service description on gases and production runs. Company claims only, no material reproduced.
2. [Kellens, Energy and Resource Efficient Manufacturing](https://lirias.kuleuven.be/retrieve/94bcf94e-5af0-498d-a535-44db791424e4#page=106).
   Read chapter 3 on consumables, emission estimates and hourly allocation,
   especially equation 3.3 and Table 3.3 (production load by sub-unit) and
   Tables 3.5–3.7. Public thesis, engineering facts only.
3. [Kellens et al., Energy and Resource Efficiency of Laser Cutting Processes](https://lirias.kuleuven.be/retrieve/25d91827-eb00-47e6-b1d5-aa8ce97a2d42).
   Read the discussion of Table 2 and Figure 5 for sheet thickness. Public manuscript, factual use only.
4. [LC Lasers channel](https://www.youtube.com/channel/UC8b74S4YRMpZz2itcXfFxdw).
   Issue link only. No specific documented run identified, no video material used.
5. [Ullmann — Lasers](https://doi.org/10.1002/14356007) and
   [Kirk-Othmer — Lasers](https://doi.org/10.1002/0471238961).
   Title and DOI leads only. No entry content used.

## OPEN and disposition

**OPEN** — obtain a matched job log with alloy, accepted dimensions and yield,
metered nitrogen with reference conditions, site-metered cell electricity
including any additional central extraction load, and measurements of
fugitive, filter inlet and stack aerosols to determine h and f.

**Close the candidate.** The saleable operation changes sheet geometry.
It belongs as a fabrication service input where a process needs cut parts.
A standalone chemical process entry would require a separately defined
material product and production route.
