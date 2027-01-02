---
stage: design-brief/v1
issue: 1077
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: null
process_id: null
family: iron-steel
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
    document: 1077-manganese-alloys.md
    issue: 1077
    author: codex
  sha256: dacd810bcaa75994c4ce16a85873b1bb1bfbb0fc827cfa8ca72ca226476f1d47
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Products and deployment uses 1 t of tapped alloy. Boundary and inventory takes the simulated
          stand-alone 40 MW furnace at 20.2 t/h as capacity basis, with annual utilisation open.
      feeds:
        state: present
        evidence: Boundary and inventory lists per tonne 990.1 kg each of Comilog and Nchwaning ore, 376.2
          kg coke, 113.9 kg moisture and no added flux. Electrode use is open with a 12 kg sensitivity.
      product_grade_state:
        state: present
        evidence: Products and deployment specifies tapped high-carbon ferromanganese with 79.4% Mn, 7.0%
          C, 13.1% Fe, 0.2% Si and a calculated upper estimate of 0.099% P.
      route:
        state: present
        evidence: The opening selects high-carbon ferromanganese from a closed submerged-arc furnace with
          Mn-rich slag practice. Silicomanganese and the blast furnace are kept as separate cases.
      boundary:
        state: present
        evidence: Boundary and inventory starts at furnace-ready ore and ends at tapped alloy and slag
          at the furnace gate, with gas cleaning and combustion inside. Mining, sintering, pretreatment,
          refining, casting and sizing are outside.
      assumptions:
        state: present
        evidence: Marked assumptions include unsintered ore, zero added flux, full 40 MW draw, all ore
          P to metal, blank assays as zero and no solid carbon loss. The source model's full operating
          time and zero losses are stated.
      comparison:
        state: present
        evidence: Library implications compares recovery, ore, coke, power and CO2 with two library records
          (78% and 82.4% Mn recovery, 2,600 and 1,803 kWh/t). Direct CO2 of 1,007 kg/t is set against
          the 1.3 t/t default in [C].
      target:
        state: present
        evidence: Open points and next step calls for a matched campaign log, then a reconciled carbon
          account and closed balances for both furnaces before either inventory changes.
    consistency:
      confirmed: true
      evidence: Recomputed the specific flows, Mn, Fe, Si and C residuals (+0.58, -0.32, +1.78, -12.23
        kg/t), 82.4% recovery, 36.4 MW implied draw, 1,007, 1,051 and 1,052 kg CO2/t and the 23% gap to
        the default. All agree. The carbon surplus and the gap between 1,803 and 1,980 kWh/t are disclosed
        and explained. Library record values in [D] and the iron-steel-1 alloy feed match the repository.
    sources:
      confirmed: false
      evidence: '[A] confirms the charge, alloy, slag, gas, ore assays, 1,803 kWh/t, 357 kg and 0.99 t
        CO2/t. [B] confirms two 42 MW furnaces at Sauda, three of 30 MW at Kvinesdal and the slag transfer.
        [C] confirms 1.3 t/t, [D] the library rows, [F] hot blast, [G] and [H] the hazards, [I] 30 and
        60-120 kg dust/t. [E] was unreachable (expired TLS certificate), so the silicomanganese grade
        range and P value are unconfirmed.'
    open:
    - '[E] could not be read (expired TLS certificate at the supplier''s site). It carries the grade 6517
      Mn and Si limits and the 0.1 wt% P used for the silicomanganese comparison product. Needed: a readable
      copy, or another open grade specification or standard that gives these limits. The selected ferromanganese
      case does not depend on it.'
    deferred:
    - Metered electricity, electrode use, dust and sludge assays and P partition need plant data in the
      balance phase.
    - The silicomanganese furnace balance and overall duplex recovery are a separate later case.
    - Ladle-yield and grade-mix changes to the iron-steel-1 alloy feed follow once an inventory is reviewed.
---
# Manganese alloys

Unreviewed discovery brief for [#1077](https://github.com/ChemE-as-Code/process-library/issues/1077) under [#174](https://github.com/ChemE-as-Code/process-library/issues/174). Calculation maturity is not assessed.

**Start with high-carbon ferromanganese (HC FeMn) from a closed submerged-arc furnace (SAF).** Larssen et al. [A] give simultaneous charge, metal, slag and gas rates. The manganese left in slag has an identified industrial destination [B]. Modelling silicomanganese (SiMn) first would require an upstream burden for that slag and a separate quartz balance.

## Products and deployment

The functional unit is **1 t of tapped alloy** of the specified grade. These are screening compositions in wt%, with contained Mn calculated as ten times Mn wt%. Never add the tonnes as interchangeable product.

| Product | Mn | Si | C | Fe | P | kg Mn/t |
|---|---:|---:|---:|---:|---:|---:|
| HC FeMn | 79.4 | 0.2 | 7.0 | 13.1 | 0.099 | 794 |
| SiMn | 65 | 17 | 1.5 | 16.4 | 0.1 | 650 |

HC FeMn uses [A] Table 3. P is a calculated upper estimate from Table 2 assuming all reported ore P enters metal (20 × 0.1 / 20.2), with other P inputs ASSUMED zero. The remaining 0.201 wt% by difference is unresolved traces and rounding. SiMn uses the library grade and retained C [D], consistent with the Mn and Si endpoints of grade 6517 [E]. P is ASSUMED at a listed specification value [E] and Fe is calculated by difference to 100%, neglecting traces. Neither is a certified heat analysis.

| Route | Deployment and decision |
|---|---|
| Electric HC FeMn, Mn-rich slag practice | Sauda has two 42 MW furnaces [B]. Use the closed SAF simulation [A] as a proxy. Matching plant operating data are OPEN. |
| Electric SiMn with FeMn slag | Kvinesdal has three 30 MW furnaces and takes Sauda slag [B]. Reduce residual Mn oxide with coke alongside a silica charge. Keep this second SAF separate. Scale for an ore and quartz only campaign is OPEN. |
| Blast-furnace FeMn | Hot blast and coke replace electric smelting as the heat supply for HC FeMn [F]. A named blast furnace with verified HC grade throughput is OPEN. Do not assign refined capacity to HC metal. |

## Boundary and inventory

Start at receipt of furnace-ready ore. Assign mining, beneficiation, grading and any sintering to #783 even if co-located. The reference charge uses unsintered ores (ASSUMED). Include weighing, charging, reduction, tapping, slag separation, gas cleaning, dust collection and on-site combustion of cleaned gas. Export slag at the furnace gate without credit. Captured dust or sludge leaves pending a recycle assay. Exclude pretreatment, power recovery, secondary smelting, refining, casting and sizing. Auxiliary power, water and combustion air are OPEN.

The capacity basis is the simulated stand-alone 40 MW furnace producing 20.2 t/h [A, §3.1]. Actual annual utilisation is OPEN. Rates below are *calculated* from [A] Table 3 by dividing hourly flows by 20.2, converting tonnes to kg. Gas is internal before combustion.

| Stream | Hourly basis | Per t HC FeMn |
|---|---:|---:|
| Comilog ore | 20 t | 990.1 kg |
| Nchwaning ore | 20 t | 990.1 kg |
| Coke | 7.6 t | 376.2 kg |
| Separate moisture | 2.3 t | 113.9 kg |
| Added flux | none listed | ASSUMED 0 kg, carbonates in ore |
| Electrode consumption | OPEN | OPEN, 12 kg sensitivity only [D] |
| Furnace electricity | 40 MW at ASSUMED full draw | 1,980 kWh |
| Alloy | 20.2 t | 1,000 kg |
| Mn-rich slag | 9.4 t | 465.3 kg |
| Dust | Outside simulated balance | Historical comparator below |
| Raw gas | 12,761 Nm³ | 631.7 Nm³ |

[A] §2.3 assumes 100% operating time, no losses and fixed 7 wt% alloy C. For this idealised case, Table 5 gives **1,803 kWh/t** (implied draw 1,803 × 20.2 / 1,000 = 36.4 MW). The **1,980 kWh/t** above assumes full rated draw.

[A] Table 5 labels **357 kg/t** as coke, while §3.1 reports **357 kg C/t**. Metal plus gas carbon below totals 70 + 286.81 = 356.81 kg C/t, matching 357 after rounding. This supports the carbon reading but does not establish a coke rate. Retain the Table 3 charge of 376.2 kg coke/t.

**Historical dust comparator only.** Naruse et al. [I, PDF p. 5] report about **30 kg dust/t metal** for their ferromanganese furnace using a sinter burden and **60–120 kg/t** for other furnaces. Keep these 1970s rates outside the simulated balance given their age and the assumed unsintered charge here. Dust assay and associated Mn loss remain OPEN.

## Element checks and direct emissions

All entries below are *calculated* kg per t from [A] Tables 2–3. Let a = 20,000/20.2, b = 7,600/20.2 and s = 9,400/20.2. Use ASSUMED rounded atomic masses H 1, C 12, O 16, Mg 24, Si 28, Ca 40, Mn 55 and Fe 56. Treat blank assays as zero for this check only.

- Mn input = a × 55 × (0.768/87 + 2 × 0.016/158 + 0.027/71 + 2 × 0.623/158 + 3 × 0.030/229).
- Fe input = a × 56 × (0.044/89 + 2 × 0.149/160) from FeOOH and ferric oxide.
- Si input = (a × (0.033 + 0.039) + b × 0.051) × 28/60.
- C input = 0.88b + 12a × (0.079/100 + 0.029/84) including calcium and magnesium carbonates.

| Element | Input | Metal | Other quantified output | OPEN residual by difference |
|---|---:|---:|---|---:|
| Mn | 963.29 | 794 | slag s × 0.468 × 55/71 = 168.70 | +0.58 |
| Fe | 130.68 | 131 | slag Fe OPEN | −0.32 |
| Si | 42.22 | 2 | slag s × 0.177 × 28/60 = 38.44 | +1.78 |
| C | 344.58 | 70 | gas (12,761/20.2) × (0.309 CO + 0.539 CO₂) × 12/22.414 = 286.81 | −12.23 |

Residuals use unrounded inputs minus quantified outputs. Gas assumes 22.414 Nm³/kmol. Negative residuals indicate excess reported output. The −12.23 kg C/t residual is the gap between 344.58 kg C/t in coke and carbonates and 356.81 kg C/t in metal and gas. Table 3 lists no electrode input. Check gas normalisation, assay precision and the reported carbon basis before attempting closure.

**Single-pass Mn recovery** to metal = 794/963.29 = 82.4% calculated. This model recovery depends on the empirical relation between slag basicity and slag Mn content that sets the alloy/slag Mn split [A, §2.2]. Overall duplex recovery is OPEN until the second furnace is balanced.

With complete on-site oxidation and ASSUMED negligible solid carbon loss, direct CO₂ calculated from known feeds is (344.58 − 70) × 44/12 = **1,007 kg/t** excluding electrode carbon. Adding 12 kg of ASSUMED pure carbon electrode raises this to 1,051 kg/t. The gas check gives 286.81 × 44/12 = 1,052 kg/t after combustion. Agreement under that assumption cannot establish electrode consumption. Count combustion once. Purchased electricity is indirect.

[A] Table 5 gives 0.99 t direct CO₂/t. The EPA default for 7% C FeMn [C] is 1.3 t/t. The known-feed estimate is about 23% below that default (calculated as 1 − 1.007/1.3). The default does not resolve this charge or its slag practice.

## Library implications

[D] values below are calculated per tonne by multiplying per-kg exchanges by 1,000. Recovery, coke and electricity are ASSUMED in both records.

| Record | Mn recovery | Ore kg | Coke kg | Electricity kWh | Electrode kg | Direct CO₂ kg |
|---|---:|---:|---:|---:|---:|---:|
| ferromanganese-high-carbon | 78% | 2,040.8 | 520 | 2,600 | 12 | 1,355.4 |
| silicomanganese | 80% | 1,658.2 | 450 | 4,000 | 20 | 1,374.5 |

- For HC FeMn, distinguish the library's 78% Mn grade from the richer model metal. Keep the idealised recovery, coke and electricity values as a separate scenario. They do not justify lowering the library’s 2,600 kWh/t, 520 kg coke/t or assumed losses without allowances for furnace heat losses and actual operating conditions. Include carbonate C and explicit slag export before revising emissions.
- For SiMn, retain the ore-only estimate separately. Replace part of the 49% Mn ore [D] with assayed slag in a duplex variant, deduct incoming silica from the calculated quartz requirement (current 430 kg/t [D]) and re-estimate coke and power. Avoid counting transferred Mn as fresh ore twice.
- Use #982 for shared furnace conventions. Keep elemental manganese (#1649) separate. For iron-steel-1, feed:ALLOY currently carries ladle additions as iron (process.yaml, ferroalloys feedstock). Specify the grade mix, delivery losses and ladle yields before replacing that proxy. Carry Mn, Si, C and P alongside Fe.

## Hazards

CO in the raw gas [A] can cause fatal poisoning without odour [G]. Review leak detection and isolation around cleaning equipment. Assess local extraction and exposure monitoring at tapping and dust handling because inhaled manganese fume can impair neurological function [H]. Furnace blows can eject hot material [I]. Review burden permeability, pressure excursions and personnel exclusion around the furnace.

## Source register

Accessed 2026-12-29. Calculations and selections above are original. No third-party artwork or tables are reproduced.

- [A] Larssen, Canaguier, Reuter and Ringdalen, [Metals 14, 1212](https://mdpi-res.com/d_attachment/metals/metals-14-01212/article_deploy/metals-14-01212.pdf), introduction, §§2.2–2.3, Tables 2–3 and 5, §3.1. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Simulation inputs converted to elemental and specific flows here.
- [B] Eramet Norway, [Sauda profile, p. 20](https://norway.eramet.com/wp-content/uploads/sites/19/2025/01/2023-Rapport-Mot-en-gronnere-fremtid-ENO-NO.pdf#page=20) and [Kvinesdal profile, p. 7](https://norway.eramet.com/wp-content/uploads/sites/19/2025/01/2021-Baerekraftrapport-ENO-NO.pdf#page=7). Copyright, plant facts only.
- [C] US EPA, [Ferroalloys technical support document](https://www.epa.gov/sites/default/files/2015-02/documents/tsd_ferroalloys_epa_1-22-09.pdf#page=7), Table 2. Federal publication, cited comparator only, underlying IPCC table not read.
- [D] Repository lci/open/ferroalloys.yaml, named records above, inputs and fossil CO₂ calculations, CC BY 4.0.
- [E] [Silicon manganese alloy](https://www.msmetal.cn/products/7/silicon-manganese-alloy.html), chemical composition, SiMn-6517. Commercial copyright, specification only.
- [F] IspatGuru, [Production of Ferro-Manganese](https://www.ispatguru.com/production-of-ferro-manganese/), high-carbon blast-furnace practice. Copyright, route facts only.
- [G] CDC [CO basics](https://www.cdc.gov/carbon-monoxide/about/), overview. [H] NIOSH [manganese fume](https://www.cdc.gov/niosh/welding/about/index.html), health effects, used for hazard identification only. US government guidance, factual summaries.
- [I] Naruse et al., [INFACON paper](https://pyrometallurgy.co.za/InfaconI/069-Naruse.pdf#page=5), PDF p. 1, sinter practice, and p. 5, dust generation and furnace heat losses. Copyright, observation only.

Ullmann and Kirk-Othmer chapters on manganese and manganese alloys, the non-ferrous metals BREF, USGS manganese chapter and Eramet group presentation were not read or used for values.

## Open points and next step

Obtain a matched campaign log with metered electricity, dry coke and electrode use, dust and sludge masses, P assays, gas conditions and slag receipts at the SiMn furnace. Reconcile carbon first, then close both furnace balances and verify saleable yields before changing either inventory.
