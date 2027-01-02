---
stage: design-brief/v1
issue: 1040
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: bio-based-chemicals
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
    document: 1040-inclusion-compounds.md
    issue: 1040
    author: codex
  sha256: ed1f748f8eff18e6cfc450e80883cc1c7a9932ca270118361959d09fd1c57ad9
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product sets a functional unit of 1,000 kg dry beta-cyclodextrin at dryer discharge.
      feeds:
        state: present
        evidence: Material balance gives 3,989 kg dry soluble starch, enzyme, water and trichloroethylene
          per tonne for the historical batch. The preferred membrane route has only 2.38 t starch per
          tonne (Recommendation).
      product_grade_state:
        state: present
        evidence: Product specifies bulk crystalline E 459 with at least 98% beta, at most 14% water and
          at most 1 mg/kg each of trichloroethylene and toluene.
      route:
        state: present
        evidence: Recommendation prefers solvent-free membrane conversion at 60 °C with aqueous crystallisation
          and keeps the trichloroethylene route as a historical yield source only.
      boundary:
        state: present
        evidence: Historical TCE batch boundary runs from purchased soluble starch to bulk crystals and
          segregated side streams, excluding packaging, guest loading and off-site waste treatment. It
          is drawn for the rejected route, none is drawn for the preferred one.
      assumptions:
        state: present
        evidence: Material balance and Energy label as assumed dry reported solids, zero solvent recovery,
          full mother liquor purge, 0.5 kg water per kg cake solids and 85% boiler efficiency.
      comparison:
        state: present
        evidence: 'Routes compares crystalline beta on starch: 42% solvent-free (US 4,477,568), 25.07%
          with trichloroethylene and 24% on hydrolysate with limonene.'
      target:
        state: present
        evidence: 'Open points asks for a plant batch record with feed hydrolysis, enzyme assay, cake
          moisture and liquor analyses, and for a solvent capture balance. Thin: the record must come
          from a producer.'
    consistency:
      confirmed: false
      evidence: 'Recomputed without error: scale factors, solvent and enzyme charges, 35.67, 70.28 and
        25.07% yields, 74% crystallisation recovery, zero closure, and heat duties of 20.87, 2.24 and
        3.76 GJ. Mismatch: the route chosen is solvent-free membrane conversion, but the boundary, feed
        table, material balance and energy all describe the trichloroethylene batch that the brief says
        cannot serve as a present-day reference.'
    sources:
      confirmed: false
      evidence: 'Confirmed: US 4,477,568 example I (58.5% rings, 42% beta, 48 h, 60 °C), US 4,738,923
        (24%), US 4,384,898 (45 g from 240 g, 92.5%), US 5,658,390 (about 90 g, 98.97%), WACKER p. 95
        (7,500 t/a), the cancer hazard, and the US rule with its postponement and the move to 31 December
        2027, which names beta-cyclodextrin. Unreachable: source 2, WO 2001/068809 (robots rule), and
        source 1, the E 459 specification, and Regulation 348/2013 (both EUR-Lex, HTTP 202 with empty
        body).'
    open:
    - 'Route and scope disagree. Needed: a boundary, feed list and balance basis for the preferred membrane
      route, or an explicit decision to model another route.'
    - 'Source 1 (Regulation 231/2012, E 459) returned an empty page. It defines the product grade: 98%
      beta, 14% water, 1 mg/kg solvent residues. Needed: a reading of p. 167.'
    - 'Source 2 (WO 2001/068809) is excluded by a robots rule. It carries the whole trichloroethylene
      batch balance and its conversion data. Needed: a reading of pp. 14 to 16, or a balance that does
      not rest on it.'
    - 'Regulation (EU) 348/2013 returned an empty page. It carries the Annex XIV entry and the 21 April
      2016 sunset date. Needed: a reading of the annex entry.'
    deferred:
    - Membrane flux, permeate concentration duty and enzyme life for the solvent-free route.
    - Plant batch assays, cake moisture and mother liquor recycle limits.
---
# Inclusion compounds — beta-cyclodextrin from starch

[Issue #1040](https://github.com/ChemE-as-Code/process-library/issues/1040) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · library priority P3

**Proposed brief, unreviewed.** No process ID is reserved. Calculation maturity is not assessed.

**Recommendation.** Prefer solvent-free membrane conversion and aqueous crystallisation for present-day
screening. Example I of [US 4,477,568](https://patents.google.com/patent/US4477568A/en) reports 42% crystalline
beta on starch, equivalent to **2.38 t starch/t crystals** (*calculated*, 1/0.42, **ASSUMED** dry basis).
It avoids complexant handling and gives a higher reported yield than [2], though feed and enzyme differ.
Keep priority pending plant data, membrane throughput, concentration duty and food-grade assays.
Use the trichloroethylene (TCE) route only as a historical yield data source. Its detailed balance below
illustrates the burden of that batch and cannot serve as a present-day process reference.

## Product

| Item | Reference case | Basis |
| --- | --- | --- |
| Outlet | Bulk crystalline beta-cyclodextrin, food additive E 459 | Target grade [1, p. 167] |
| Selected release limits | At least 98% beta and at most 2% other cyclodextrins on an anhydrous basis, water at most 14%, trichloroethylene and toluene each at most 1 mg/kg | [1, p. 167], full specification applies |
| Functional unit | 1,000 kg dry product at dryer discharge, treated as pure beta for accounting | **ASSUMED**, no assay or moisture correction available for [2] |

## Routes and demonstrated scale

[WACKER’s 2009 annual report, p. 95](https://cache.pressmailing.net/content/c4fb93ae-26e7-40d5-9fdb-2c5fd5beb3e0/DE000WCH8881-JA-2009-NA-E-00.pdf#page=95)
reports expanded production at Eddyville and capacity up to **7,500 t/a** across cyclodextrin types.
It gives neither beta-only output nor the process used, so it validates no specific route or yield.

| Route | Demonstration and isolation evidence | Industrial scale |
| --- | --- | --- |
| Solvent-free (no organic complexant) | US 4,477,568, example I above used an Amicon 202 ultrafiltration reactor for 48 h at 60 °C with about 20% potato starch solids. Total rings in permeate were 58.5% on starch, crystalline beta 42%. Feed mass **OPEN**. | **OPEN** |
| TCE | Bench batch of 300 g soluble starch gave 107 g mixed rings and 75.2 g dried beta (25.07% on starch). Both isolation stages are weighed [2, p. 16, lines 18–32]. | **OPEN** |
| Toluene | Alternative precipitant [2, p. 15, lines 8–15]. Batch size and isolated yield **OPEN**. It still requires solvent removal and residue testing. | **OPEN** |
| Limonene | [US 4,738,923](https://patents.google.com/patent/US4738923A/en), first conversion example, reports 24% beta on starch hydrolysate. Limonene acts as a complexant, so this is a separate route. | **OPEN** |

Other aqueous results use different bases. [US 4,384,898](https://patents.google.com/patent/US4384898A/en),
example 1, removed 45 g beta crystals from 240 g potato starch (*calculated* 18.75% as reported)
before resin separation. Its 92.5% recovery concerns mixed rings in the column feed.
[US 5,658,390](https://patents.google.com/patent/US5658390A/en), table 1, reports about 90 g
dried crystals (98.97% non-branched beta) from 250 g digest carbohydrate, without a corresponding starch charge.

## TCE hazards and regulation

The screening case charges **23.3 t TCE/t product** with zero recovery credited. Repeated or prolonged
exposure can cause [kidney cancer](https://www.cancer.gov/about-cancer/causes-prevention/risk/substances/trichloroethylene).
The E 459 residue limit establishes neither worker protection nor permission to use TCE.

- **EU.** [Regulation (EU) 348/2013](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32013R0348)
  added TCE to REACH Annex XIV, entry 15 (carcinogen category 1B). After the 21 April 2016 sunset,
  covered uses require authorisation unless an exemption or transitional provision applies. Coverage for this site and use is **OPEN**.
- **US, 29 December 2026.** EPA’s [17 December 2024 TSCA rule, 89 FR 102568, 2024-29274](https://www.govinfo.gov/app/details/FR-2024-12-17/2024-29274)
  phases out TCE with interim worker protections. [EPA’s chronology](https://www.epa.gov/assessing-and-managing-chemicals-under-tsca/risk-management-trichloroethylene-tce)
  records September 2025 extensions for nuclear fuel processing and wastewater disposal and a May 2026
  postponement of section 6(g) exemption conditions pending judicial review. Appeals were consolidated
  in the Third Circuit. EPA announced reconsideration and [extended specific deadlines on 23 December 2026](https://www.govinfo.gov/content/pkg/FR-2026-12-23/html/2026-26112.htm).
  For beta-cyclodextrin precipitation and associated specified wastewater disposal the prohibition deadline
  moved from 18 December 2026 to **31 December 2027**. Workplace protections continue during transition.

## Historical TCE batch boundary

Start with purchased soluble starch. Specify partially hydrolysed feed to match [1, p. 167] (**ASSUMED** feed equivalence).
Upstream starch preparation and enzyme production are excluded. See the [starch and glucose chain](729-glucose-syrup-dextrose.md)
for upstream context. Liquefaction here means heated dissolution of the prepared feed. The example gives no separate jet cooking step.

Adjust to pH 6.5 and convert with *Bacillus circulans* B-65 cyclodextrin glycosyltransferase (CGTase)
at 40 °C for 30 h. Heat to 100 °C for 10 min, decolourise with activated carbon and filter.
Precipitate the mixed rings with trichloroethylene, filter and dry at 70 °C. Redissolve in water at
100 °C, cool through 20–25 °C and hold overnight at 4 °C. Filter, cold wash and dry at 70 °C
[2, pp. 15–16, examples 1–2]. End at bulk crystals and segregated side streams. Exclude packaging,
guest loading and off-site waste treatment.

## Material balance

All scaled figures are *calculated* per functional unit from [2, p. 16, lines 11–32].
Treat reported solids as dry, neglect hydrolysis end-group mass and use water density 1 kg/L (**ASSUMED**).
The scale factor F = 1,000/75.2 kg per reported gram, also L per reported mL.

| Input or internal flow | Quantity and calculation |
| --- | --- |
| Dry starch | 300 F = 3,989.36 kg |
| CGTase | 6 cyclodextrinogenic U/g × 3,989.36 × 1,000 ≈ 23.94 million U. At the example 1 concentrate strength of 12 U/mL, 300 × 6/12 = 150 mL per batch or 150 F = 1,994.68 L. **ASSUMED** separate addition at 1 kg/L |
| Water | Dissolution 6,000 F = 79,787.23 kg and redissolution 500 F = 6,648.94 kg. Additional wash W kg **OPEN** |
| Complexant | 1,200 F = 15,957.45 L gross. At **ASSUMED** 1.46 kg/L, 1,752 F = 23,297.87 kg. Recovery fraction r **OPEN**, recovered mass = 23,297.87 r kg, makeup = 23,297.87 (1 − r) kg. Credit zero recovery for screening (**ASSUMED**) |
| Acid/base and filtration | pH reagent A kg and carbon C kg **OPEN**. Separate filter aid 0 kg **ASSUMED** |
| Mixed dry intermediate | 107 F = 1,422.87 kg |

**Conversion and isolation.** The conversion trials at 6 U/g report 43.3% and 44.9% total cyclodextrins
after 24 and 48 h respectively [2, p. 14, table 8]. Conversion in the isolation batch is **OPEN**.
Its recovered mixed yield is *calculated* as 107/300 = 35.67% of starch. Crystallisation and washing
recover 75.2/107 = 70.28% of mixed solids, giving 75.2/300 = 25.07% overall (*calculated*).
The rings formed were nearly 95% beta, 2–3% alpha and 0.6–3% gamma [2, p. 15, lines 16–20].
**ASSUMED** transfer of the 95% beta fraction to the isolated mixed precipitate gives indicative
beta-specific crystallisation recovery of **75.2/(107 × 0.95) ≈ 74%** (*calculated*).
Selective precipitation could change that fraction. The batch assay remains **OPEN**.

**Closure and effluents.** Assign all unrecovered starch equivalents before crystallisation to a syrup-bearing
filtrate and all subsequent losses to combined mother liquor and wash (**ASSUMED**). Dry outputs are
*calculated* as (300 − 107) F = 2,566.49 kg in filtrate, (107 − 75.2) F = 422.87 kg in liquor and
1,000 kg crystals. Mother liquor recycle is 0% and purge 100% (**ASSUMED**). Glucose/maltodextrin
content and saleability of the solvent-contacted syrup are **OPEN**.

For a total mass check, group all non-product water, enzyme preparation, reagents and solvent across
liquids, spent carbon and dryer exhaust. Assume no retention in dry product. At zero recovery their combined
mass B = (6,000 + 500 + 150 + 1,752) F + W + A + C kg. The *calculated* residual is
(300 F + B) − (1,000 + 193 F + 31.8 F + B) = **0 kg** before rounding.
This is bookkeeping closure. Wet waste flows, captured solvent and vent losses require measurements.

## Energy

**ASSUMED** for both dryers together, each filtered cake carries 0.5 kg water per kg dry solids.
Water evaporated is *calculated* as 0.5 × (1,422.87 + 1,000) = 1,211.44 kg.
Assume 2.33 MJ/kg evaporation, 75% dryer heat utilisation and saturated steam at 3 bar absolute
delivering 2.16 MJ/kg with saturated condensate returned at pressure. With no distribution losses,
*calculated* boiler heat transferred to steam is 1,211.44 × 2.33/0.75 = **3,764 MJ**,
or 3,764/2.16 ≈ 1,743 kg steam. At **ASSUMED** 85% boiler efficiency fuel heat is
3,764/0.85 ≈ 4,428 MJ.

On the same boiler-to-steam basis, **ASSUMED** no heat recovery, lossless indirect heating,
constant heat capacities of 4.18 kJ/(kg·K) for water and enzyme solution and 1.5 for dry solids.
Using Q = Σ(m × heat capacity) × temperature rise, *calculated* per tonne of product as follows.

| Duty | Boiler heat (GJ/t) |
| --- | --- |
| Broth inactivation, 40 to 100 °C | [(79,787.23 + 1,994.68) × 4.18 + 3,989.36 × 1.5] × 60 / 10⁶ = **20.87** |
| Redissolution, 25 to 100 °C | (6,648.94 × 4.18 + 1,422.87 × 1.5) × 75 / 10⁶ = **2.24** |
| Both dryers | **3.76** |
| Subtotal | **26.87** |

Broth heating dominates these duties. Drying accounts for about 14% of the subtotal.
Initial dissolution, holding losses, solvent evaporation and recovery, refrigeration and power remain **OPEN**.

## Open points

Obtain a plant batch record with feed hydrolysis, enzyme activity assay, cake moisture and liquor analyses.
Verify food-use acceptability of the processing aids and test the finished lot against [1], especially
residual solvent. Establish a solvent capture balance and disposal route before crediting recycle or syrup sales.

## Source register

1. [Commission Regulation (EU) No 231/2012, consolidation of 9 May 2026](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:02012R0231-20260509#page=167), Annex, E 459, p. 167. Product definition and specifications.
2. [WO 2001/068809 A1, B. circulans B-65 and cyclodextrin production](https://patentimages.storage.googleapis.com/16/e8/89/b6218967301748/WO2001068809A1.pdf), printed pp. 14–16. Conversion trials, precipitation alternatives, enzyme concentrate and isolation batch.
