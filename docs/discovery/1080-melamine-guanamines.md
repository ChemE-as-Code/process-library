---
stage: design-brief/v1
issue: 1080
author: codex
gate: accepted
reviewed: false
process_id_reserved: false
process_id: null
family: nitrogen-organics
family_note: ''
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
acceptance:
  brief:
    document: 1080-melamine-guanamines.md
    issue: 1080
    author: codex
  sha256: a17dd3c52c1ddd65465cc6273426f8787bfd37a34fb5b2028197a33bfaa94c91
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: First flowsheet sets one tonne of contained melamine as functional unit and assumes
          60,000 t/a over 8,000 h/a, or 7.5 t/h.
      feeds:
        state: present
        evidence: Proposed battery limits take urea melt, ammonia, water, power, cooling and heat. Reaction
          balance gives 2,867.96 kg urea and 195.15 kg added ammonia per tonne from patent example P.
      product_grade_state:
        state: present
        evidence: 'First flowsheet specifies bulk powder to OCI GPH-LD: at least 99.8% melamine and at
          most 0.1% moisture.'
      route:
        state: present
        evidence: High-pressure non-catalytic synthesis beside a urea plant is selected over low-pressure
          catalysis. Stages run at 385 °C and 8 MPa, then 420 °C and 7.5 MPa. Finishing by dissolution
          and crystallisation is assumed.
      boundary:
        state: present
        evidence: Proposed battery limits run from urea melt to dry bulk powder, with ammonia recovery
          and purge pretreatment inside. Urea and ammonia manufacture, final site treatment, packaging,
          resins and guanamines are outside.
      assumptions:
        state: present
        evidence: Marked assumptions are the design rate and hours, lossless finishing for comparison,
          the crystallisation train and full off-gas return in the integration case.
      comparison:
        state: present
        evidence: Reaction balance compares the ideal reaction with example P per tonne, 2,857.02 against
          2,867.96 kg urea. Urea integration also sets demand of 21.67 t/h prill equivalent against urea-1's
          83.33 t/h.
      target:
        state: present
        evidence: Open points and next step names a publishable stream and utility schedule for one integrated
          train, reconciled on four elements and for grade, before tie-in sizing.
    consistency:
      confirmed: true
      evidence: Recomputed 7.5 t/h, both balance columns, the 156.25 and 152.63 kg/t gaps, elemental residuals
        (1.40, 5.75, 16.87, 2.62 kmol), 1.429 t/t fresh urea, 21.67 t/h and 26% of urea-1. All agree.
        Urea-1 states 2,000 t/d, 8,000 h/a and a 140 bar synthesis example, and the melamine record in
        I matches. The 99.64% intermediate misses the grade, which the brief states and covers with finishing.
    sources:
      confirmed: true
      evidence: M confirms 99.8% and 0.1%, H the accepted 60,000 t/a Longhua plant, L the 10 and 20 kt/a
        closures. P Example 1 confirms feeds, pressures, temperatures, 5,700 kg/h off-gas composition,
        220 and 75 kg/h, 2,880 kg/h and 99.64%. W, S, G, B and F support their qualitative claims; I and
        U were checked locally. VNCI, declared unread, is readable and consistent. Ullmann and the soft-SAFT
        paper gave HTTP 403 but are unread pointers with no claim.
    open: []
    deferred:
    - The 152.63 kg/t unassigned mass, second-stage gas, liquor purge and real ammonia makeup need integrated
      stream data.
    - Carbamate return, pressure lift, biuret limits and the added urea-loop duty are integration design
      work.
    - Electricity, steam and salt-heater fuel, and the allocation or credit choice, belong to utilities
      and inventory work.
---
# Melamine from urea and the separate guanamine feeds

[Issue #1080](https://github.com/ChemE-as-Code/process-library/issues/1080) · [Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) · P2 · **Unreviewed. Calculation maturity is not assessed.** Discovery only, no process ID reserved.

## First flowsheet

Select **high-pressure non-catalytic synthesis beside a urea plant**. The functional unit is one tonne of contained melamine leaving in powder meeting the OCI GPH-LD specification (M, minimum 99.8% melamine, maximum 0.1% moisture). At the purity limit that means *calculated* 1/0.998 = 1.002 t powder. ASSUMED design basis is 60,000 t/a contained over 8,000 h/a (7.5 t/h calculated), borrowing the scale from H and operating hours from U.

- **High pressure.** Proman reports acceptance of the Shaanxi Longhua G5 Euromel plant in China at 60,000 t/a (H). Pressurised gas recovery and a quantified melt reaction example (P) make this the better starting point for integration. The patent does not establish Longhua's actual design.
- **Low pressure.** Catalytic conversion (P, col. 1, lines 10–40) also has industrial precedent. Borealis reported closing Linz lines of 10 and 20 kt/a (L). A lower gas pressure increases the pressure lift to urea synthesis or requires an absorption step. Catalyst handling and gas recovery would need separate balances. The exact Linz catalyst is OPEN.

VNCI's Geleen evidence as described in #1080 supports integrated melamine and fertilizer production only. Route, capacity and any guanamine production there remain OPEN.

**Proposed battery limits.** Take urea melt, ammonia, water, power, cooling and heat at the fence. Wash reactor gas with incoming urea, return captured melamine to synthesis, heat the stirred melt with molten salt, add ammonia for tubular conversion and separate gas (P, Example 1). Route cleaned gas to the adjacent urea unit. ASSUMED finishing combines aqueous dissolution, crystallisation and mother-liquor recycle with purge (W), solid separation, washing and drying to bulk powder. Include ammonia recovery and purge pretreatment. Export residual water to site treatment and account for vents and residues. Exclude upstream ammonia and urea manufacture, final site treatment, packaging and resin production.

## Reaction balance

P, col. 1, reaction A and col. 7, lines 1–65 (Example 1), with molecular masses from I or derived by mass conservation. For 6 CH4N2O → C3H6N6 + 6 NH3 + 3 CO2, both sides contain C6 N12 H24 O6. Use kg/kmol of 60.056, 126.123, 17.031 and 44.009 respectively. The ideal column below is *calculated* as coefficient × molecular mass × 1,000 / 126.123.

The patent feeds 8,230 kg/h urea and 410 kg/h ammonia at the first stage (385 °C, 8 MPa), then adds 150 kg/h ammonia before the second (420 °C, 7.5 MPa). Interpret the reported 2,880 kg/h degassed material at 99.64% as *calculated* D = 2.869632 t/h contained. This intermediate misses the grade target. ASSUMED lossless finishing for comparison only.

| kg per tonne contained, calculated | Ideal minimum-feed reaction | P, known streams only |
|---|---:|---:|
| Urea in | 2,857.02 | 8,230/D = 2,867.96 |
| Added ammonia in | 0 | 560/D = 195.15 |
| Melamine out | 1,000 | 1,000 |
| Ammonia out | 810.21 | 5,700 × 0.46/D = 913.71 |
| Carbon dioxide out | 1,046.81 | 5,700 × 0.50/D = 993.16 |
| Unassigned input less output | 0 | 156.25 |

P gives approximately 5,700 kg/h raw first-stage gas at reactor pressure, including about 4 wt% melamine (calculated 228 kg/h versus about 220 reported recovered). Treat this as internal circulation. The remaining *calculated* 5,472 kg/h (1,906.86 kg/t) is about 47.9 wt% NH3 and 52.1 wt% CO2 on a binary basis. Additional separator gas, transfer pressure, temperature, water and actual losses are OPEN. The 75 kg/h unconverted urea continues into the second stage with oxoaminotriazines and polycondensates (P, col. 7). No separate unreacted urea recycle is credited.

**Residual check.** Let u = 8230/(D × 60.056), m = 1000/126.123, a = (560 − 5700 × 0.46)/(D × 17.031) and b = −5700 × 0.50/(D × 44.009). Calculated unassigned kmol of atoms per tonne are C = u − 3m + b = 1.40, N = 2u − 6m + a = 5.75, H = 4u − 6m + 3a = 16.87 and O = u + 2b = 2.62. The mass gap includes 2880 × 0.0036/D = 3.61 kg/t unspecified solids equivalent. Even after subtracting that fraction, (8230 + 560 − 5472 − 2880)/D = 152.63 kg/t remains OPEN across unquantified gas, other streams and rounding. Do not book it as an emission.

## Urea integration and inventory

For the ideal reaction, without return the site needs **2.857 t fresh urea equivalent/t**. With ASSUMED full recovery, 2 NH3 + CO2 → CH4N2O + H2O regenerates three of six urea molecules. Calculated fresh equivalent falls to **1.429 t/t** (3 × 60.056/126.123), with an equal amount regenerated. Gross melt throughput stays fixed. Actual net consumption remains OPEN given the residual and added ammonia. Whether to allocate shared burdens or credit displaced upstream production is a library decision. Avoid counting both benefits.

U assumes 2,000 t/d prills (83.33 t/h). At I's 0.989 urea fraction, calculated gross requirement is 7.5 × 2.85702/0.989 = **21.67 t/h prill equivalent**, about 26% of capacity. Divert concentrated melt before prilling and verify water and biuret limits. Capacity fits nominally. The first reactor's 80 bar (calculated) is below U's 140 bar synthesis example. Evaluate carbamate absorption and pumping or compression before accepting the return, including the effect on loop water and stripper duty.

**Proposed changes to I only after reconciliation.** Retain its 2.85702 kg/kg contained urea as a lower bound. Replace the prill supply with a melt inventory, add ammonia makeup and finishing losses, and replace the 1.04681 kg/kg fossil CO2 vent with a paired NH3/CO2 transfer and measured purge emissions. I's ASSUMED electricity and steam heat convert to 900 and 2,000 kWh/t respectively (0.9 and 2.0 kWh/kg × 1,000). Electricity, steam mass and grade, and fuel per tonne are all **OPEN**. Separate high-temperature salt heating from evaporation and drying before estimating fuel.

## Other products and releases

- [#846 amino resins](846-amino-resins.md) can test this powder for the melamine–urea–formaldehyde variant. Keep resin conversion downstream.
- [#937 triazines](937-cyanuric-acid-cyanuric-chloride.md) shares urea demand. Neither cyanuric acid nor cyanuric chloride is interchangeable with melamine.
- [#1024 guanidine derivatives](1024-guanidine-derivatives.md) identifies potential guanidine carbonate recovery from melamine liquor. Sample the purge for guanidine before assigning a coproduct or recycling to urea.
- W identifies dissolved melamine and oxygenated triazines in crystalliser liquor. Quantify nitrogen, ammonia and organic loading, recover reusable liquor and test treatment of the bleed before discharge. Ammonia can damage lungs, eyes and skin (S). Review containment, leak detection and relief to scrubbing for pressurised ammonia service, plus thermal isolation around hot salt and melt (P).

**Guanamines.** Alzchem lists commercial products based on dicyandiamide and nitriles (G). Scope benzoguanamine (benzonitrile) and acetoguanamine (acetonitrile) in separate issues, one each, since their solvent recovery and reactor conditions differ (B, examples 2 and 1). Defer a separate caprinoguanamine issue pending scale data (nonyl substituent implies decanenitrile, inferred from G and B). Defer formoguanamine pending industrial evidence for dicyandiamide hydrogenation with nickel (F). None belongs in this urea balance.

## Source register

Consulted 2026-12-29. External publications are treated as copyrighted, with only factual observations used and calculations made here. Public patent disclosures supply the example facts, no patent licence or right to practise is inferred. Library data and designs are CC BY 4.0.

- M — [OCI GPH-LD specification](https://documentation.oci-global.com/wp-content/uploads/2022/07/OCI-Nitrogen-MelaminebyOCI-Product-Specification-Sheet-GPH-LD-3.pdf), p. 1, quality limits.
- H — [Proman, Euromel acceptance](https://proman.org/news/eurotecnica-extends-euromel-leadership-with-new-60000-t-y-contract-and-first-g5-plant-acceptance-in-china/), opening paragraph. L — [Borealis, Linz closure](https://www.borealisgroup.com/news/borealis-to-close-two-melamine-low-pressure-plants-in-linz-availability-and-quality-are-secured), opening paragraphs.
- P — [US6252074B1](https://patents.google.com/patent/US6252074B1/en), PDF pp. 4 and 7. W — [US7723516B2](https://patents.google.com/patent/US7723516B2/en), description paragraphs 6, 10 and 12.
- S — [NIOSH ammonia pocket guide](https://www.cdc.gov/niosh/npg/npgd0028.html), symptoms. G — [Alzchem](https://www.alzchem.com/en/brands/guanamine/), guanamine product list.
- B — [US2302162A](https://patents.google.com/patent/US2302162A/en), PDF p. 1. F — [US2653938A](https://patents.google.com/patent/US2653938A/en), examples 1–2.
- I — `lci/open/chemicals-organics-b3.yaml`, `melamine-from-urea`, inputs and emissions. U — `processes/urea-1/DESIGN.md`, D-002 and CO2 stripping design conditions.
- Not read directly — [VNCI](https://www.vnci.nl/leden/lid?organisationid=196659), [Ullmann chapter](https://doi.org/10.1002/14356007.a16_171.pub2), EU BREF, [soft-SAFT screening paper](https://doi.org/10.1021/acssuschemeng.5c06167) and licensor design packages. No balance inputs taken from these.

## Open points and next step

Obtain a publishable stream and utility schedule for one integrated train, including both gas outlets, scrubber discharge, ammonia makeup, liquor purge and dryer product assay. Reconcile all four elements and confirm grade recovery before sizing the urea tie-in or revising the inventory.
