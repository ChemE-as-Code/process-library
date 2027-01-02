---
stage: design-brief/v1
issue: 1103
author: claude
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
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
    document: 1103-abs-san-resins.md
    issue: 1103
    author: claude
  sha256: 72f976556714b68c31a3a01b03f0c76d161acb7e489616e01abfbf578fb14342
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Routes section sets a model capacity of 100 kt/a (ASSUMED), below the 136 kt/a of the
          Ottawa plant in 1991; the balance is drawn per 1,000 kg of pellets.
      feeds:
        state: present
        evidence: 'Feeds table: 0.610 kg styrene, 0.208 kg acrylonitrile and 0.185 kg butadiene per kg
          ABS, 61.0, 20.8 and 18.5 kt/a at capacity, each mapped to a library producer; auxiliaries are
          0.028 kg/kg. The sulfuric acid share of the coagulant is OPEN.'
      product_grade_state:
        state: present
        evidence: 'Product: 1,000 kg of unfilled, uncoloured ABS pellets at the gate, 30 parts graft rubber
          to 70 parts SAN, 17.4 wt% polybutadiene, notched Izod 38 kg·cm/cm. A matching commercial grade
          and the flow test conditions are OPEN.'
      route:
        state: present
        evidence: Routes table selects batch emulsion graft rubber, coagulated and dried, then compounded
          with continuous mass SAN; mass ABS is a variant, and mass-suspension and all-emulsion routes
          are not taken.
      boundary:
        state: present
        evidence: Boundary lists eight inside steps from butadiene inhibitor removal to pelletising and
          collection of vents and wastewater; monomers, additives, colouring, moulding and the treatment
          units are outside.
      assumptions:
        state: present
        evidence: '''Choices that the recipe leaves open'' marks as ASSUMED the solids reading of 60 parts
          latex, 97.5% conversion on graft monomer, 25% acrylonitrile in SAN, 1% losses of powder and
          of SAN monomer, and no butadiene recycle.'
      comparison:
        state: present
        evidence: 'Library overlap compares with the abs-resin estimate: 0.589 styrene, 0.223 acrylonitrile
          and 0.203 butadiene per kg there against 0.610, 0.208 and 0.185 here, the gap explained by rubber
          content.'
      target:
        state: present
        evidence: 'The recommendation is one entry modelling general-purpose ABS, and Priority calls the
          recipe fit for a concept-level mass balance. Thin: no diagram or stream table is named, and
          the open points are otherwise data requests.'
    consistency:
      confirmed: true
      evidence: 'Rebuilt the balance from the recipe: 102.7 parts of graft powder, 300.3 kg powder, styrene
        609.8, acrylonitrile 207.9, butadiene 184.7 kg, 17.4% rubber, 474.8 kg water, losses 9.2, 2.9,
        3.0 and 7.0 kg, and all five sensitivity cases. Mercaptan and hydroperoxide come to 3.08 kg against
        3.0 printed, within the stated rounding. Also recomputed the slurry and cake water, the 76% SAN
        conversion, 374 kg of volatiles, the audit intensities (381, 166, 385, 352 kWh/t), the 581-614
        kWh/t illustration and 2,333 kJ/kg for water. Library figures agree with the entries named.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [5] captive SAN and 136 kt/a at Ottawa; [7] facility counts, though the table
        says batch suspension, not mass-suspension, and also lists one batch latex facility; [8] the graft,
        coagulate, dry and blend route, about 20% mass SAN conversion and vent treatment; [10] 600,000
        t/a at Ningbo; [11] all four audit records; [12] the latent heat, recalculated with the package.
        Not read: patents [1], [2], [3], [4] and [6] (HTTP 429); [9], where only the docket index page
        loaded, which confirms party, place and date but no paragraph; [13], an archive redirect page
        without the chapter; [14] to [17], excluded by robots.txt.'
    open:
    - 'Sources still to be read: [1] carries the whole recipe, conversions and product properties; [2]
      the SAN reactor and loop; [3] cake moisture; [4] slurry strength; [6] the solids basis and the flow
      comparison (all HTTP 429, host rate limit); [9] the Ottawa process paragraphs (only the docket index
      loaded); [13] the VOC factors (archive redirect page only); [14] to [17] the US air, water and exposure
      limits (robots.txt excludes the pages). Needed: a reading of each cited passage, [1] and [2] first
      because the balance rests on them.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Metered electricity, steam and water of an emulsion ABS plant, and the wash-water and salt load
      of coagulation.
    - Butadiene recovery from the latex, the SAN purge and the residual monomer in the pellets.
    - Batch schedule, reactor count, reaction heat removal and the hazard study.
---
# ABS resin by the emulsion route, with its SAN matrix

**Unreviewed discovery brief** for
[#1103](https://github.com/ChemE-as-Code/process-library/issues/1103) under tracker
[#174](https://github.com/ChemE-as-Code/process-library/issues/174). Priority P3. No process ID is
reserved. Calculation maturity and review: **not assessed**.

**Recommendation: one entry.** Model a general-purpose ABS moulding resin on one site: butadiene is
polymerised to a rubber latex, styrene and acrylonitrile are grafted onto it, the graft rubber is
coagulated and dried, and it is compounded with styrene–acrylonitrile copolymer (SAN) made next
door by continuous mass polymerisation.

What the evidence supports:

- **Recipe: usable for screening.** One LG Chem patent example gives every charge from butadiene to
  the pelletised blend [1]. It is a small-scale example, not a plant record.
- **SAN section: usable.** A BASF pilot example gives throughput, conversion and solvent content [2].
- **Water: weak.** Cake moisture is measured on polybutadiene graft rubber [3], but slurry strength
  is borrowed from an acrylate rubber [4]. Wash water is **OPEN**.
- **Electricity and steam: OPEN.** No openly licensed figure for an ABS plant was found.

Numbers in brackets point to the [sources](#sources). *Calculated* values follow from the arithmetic
shown here, **ASSUMED** marks our own choices, and **OPEN** marks a gap. Patent locations are given
as column:line.

## One entry, not two

- ABS is two phases: grafted rubber in a SAN matrix. In the reference recipe, SAN is 70 of 100
  parts of polymer [1, 10:35–41].
- US ABS producers all had SAN capacity, and used the SAN mostly for their own ABS [5, p. 9].
- The SAN section therefore belongs inside the boundary. A merchant SAN grade can be added later as
  a second product of the same section. SAN sold on its own then needs its own functional unit.

## Product

**Functional unit: 1,000 kg of unfilled, uncoloured, pelletised ABS at the plant gate.**

| Property | Value | Status |
|---|---|---|
| Recipe | 30 parts graft rubber, 70 parts SAN, 0.9 parts additives | [1, 10:35–41] |
| Polybutadiene content | 17.4 wt% | *Calculated* [below](#mass-balance) |
| Notched Izod impact | 38 kg·cm/cm, ASTM D256 | [1, 13:19–22, Table 1, Ex. 1] |
| Flow, ASTM D1238 | 22, printed in "g/min" | [1, 13:19–22, Table 1, Ex. 1]. The unit is probably a misprint for g/10 min; temperature and load are not given |
| Matching commercial grade | **OPEN** | No source read links a named grade to its rubber content |

A Bayer patent gives a second view of how rubber content sets flow. Its flow test is DIN 53735U, in
cm³/10 min. Rubber contents are *calculated* from the recipe: graft parts × 0.60 / 102.1 total parts.

| Bayer example | Rubber, wt% | Matrix SAN molar mass | Melt volume index | Impact strength, kJ/m² |
|---|---:|---:|---:|---:|
| 1 [6, Tables 1 and 2] | 15.9 | about 85,000 | 39.9 | 18.1 |
| 9 [6, Tables 1 and 2] | 23.5 | about 115,000 | 8.1 | 32.0 |

Rubber content and SAN molar mass change together here, so the pair does not separate their effects.
A process model must fix both before it claims a grade.

## Routes and industrial evidence

| Route | Evidence | Decision |
|---|---|---|
| **Emulsion graft rubber, compounded with mass SAN** | US facilities in 1995: 2 with continuous and 4 with batch emulsion ABS [7, Table 1]. EPA describes this route: graft, coagulate, wash, filter, dry, then blend with solid SAN [8, p. 39] | **Selected**; it is the scope of the issue |
| Continuous mass ABS: rubber dissolved in the monomers | 5 US facilities in 1995 [7, Table 1] | Separate variant. It needs dry rubber, not latex |
| Batch mass–suspension ABS | 2 US facilities in 1995 [7, Table 1] | Not taken |
| All-emulsion: graft latex mixed with SAN latex, or one-pot | Described by EPA [8, pp. 39–41] | Not taken: all SAN would go through coagulation and drying |

A facility may run more than one method, so these counts must not be added up [7, Table 1, note b].

**Named plant: Ottawa, Illinois, USA.**

- Capacity was 136 kt/a of ABS in 1991, under General Electric [5, Table 2-5].
- SABIC Innovative Plastics ran the site in 2024. An EPA settlement describes butadiene arriving
  by barge, removal of its inhibitor with caustic, and polymerisation reactors in the "latex"
  process. Acrylonitrile arrives by rail [9, ¶¶ 34–47].
- This is good evidence for on-site rubber latex and acrylonitrile use. The settlement does not
  name ABS or describe grafting, and gives no output. Present capacity and operator are **OPEN**.

**Scale evidence today.** INEOS Styrolution and Sinopec opened an ABS plant in Ningbo, China, with a
nameplate capacity of 600,000 t/a [10]. The release does not state the polymerisation route.

**Model capacity: 100 kt/a** (**ASSUMED**), below the 1991 size of Ottawa.

## Boundary

**Inside**

1. **Butadiene preparation.** Inhibitor removal with caustic, as at Ottawa [9, ¶ 41].
2. **Rubber latex.** Batch emulsion polymerisation, 68 °C for 13 h, then 75 °C for 35 h after a
   second butadiene charge [1, 9:29–42]. Unreacted butadiene is removed.
3. **Grafting.** Styrene and acrylonitrile are fed over 3 h between 70 and 80 °C, then held 1 h
   [1, 10:3–23].
4. **Coagulation** with sulfuric acid and magnesium sulfate at 71 °C, ageing at 90 °C
   [1, 10:26–29].
5. **Dewatering, washing and drying** to a powder [1, 10:26–29].
6. **SAN.** Continuous mass polymerisation at 145 °C with ethylbenzene as solvent
   [2, 3:32–42], then devolatilisation and monomer recycle [2, 2:58–62].
7. **Compounding and pelletising** in a twin-screw extruder at 200 °C [1, 10:35–41].
8. **Vent and wastewater collection** up to the treatment units.

**Outside:** monomer production, emulsifier and additive production, colouring, blends with
polycarbonate, moulding, and the treatment units themselves.

## Mass balance

### Recipe

| Step | Charge, parts by weight | Source |
|---|---|---|
| Rubber latex | Butadiene 80 + 20, water 75, potassium rosinate 1.2, potassium oleate 1.5, carbonate and bicarbonate 1.5, *tert*-dodecyl mercaptan 0.3 + 0.1, potassium persulfate 0.3 | [1, 9:29–42] |
| Rubber latex result | 95% conversion, 270 nm particles, 90% gel | [1, 9:43–45] |
| Grafting | Rubber latex 60, water 65 + 40 + 10, potassium rosinate 0.35 + 0.5 + 0.1, styrene 19.2 + 9.6, acrylonitrile 8.2 + 3.0, mercaptan 0.3 + 0.1, hydroperoxide 0.3 + 0.1, redox salts 0.335 | [1, 10:3–23] |
| Grafting result | 97.5% conversion, 40% graft ratio | [1, 10:24–25] |
| Coagulation | 1.2 parts of sulfuric acid and magnesium sulfate "aqueous solution" | [1, 10:26–29] |
| Blend | Graft 30, SAN 70, lubricant 0.5, antioxidant 0.3, light stabiliser 0.1 | [1, 10:35–41] |

### Choices that the recipe leaves open

All are **ASSUMED**:

- **"60 parts of rubber latex" means 60 parts of polybutadiene.** With 40 parts of monomer this makes
  100. A Bayer recipe with the same 60:40 split says "calculated as solids" [6, 10:39–62].
- **97.5% conversion applies to the 40 parts of graft monomer.** The patent does not define it.
- **Emulsifier, mercaptan and hydroperoxide stay in the powder.** Inorganic salts leave with the
  water. The coagulant's 1.2 parts count as salt, not as solution.
- **SAN holds 25 wt% acrylonitrile**, as in the BASF example [2, 3:32–42]. The patent recipe names
  only a grade, 80 HF.
- **Losses:** 1% of graft powder as fines and 1% of SAN monomer in the purge.
- **Unreacted butadiene is not recycled** in the base case.

### Result for 1,000 kg

| In | kg | Out | kg |
|---|---:|---|---:|
| Styrene, grafting | 84.2 | **ABS pellets** | **1,000.0** |
| Styrene, SAN | 525.6 | Butadiene, unreacted | 9.2 |
| Acrylonitrile, grafting | 32.7 | Graft monomers, unreacted | 2.9 |
| Acrylonitrile, SAN | 175.2 | Graft powder fines | 3.0 |
| Butadiene | 184.7 | SAN monomer purge | 7.0 |
| Emulsifiers | 7.8 | Salts to wastewater | 7.8 |
| Mercaptan and hydroperoxide | 3.0 | Water from the latex | 474.8 |
| Inorganic salts | 7.8 | | |
| Water in the recipes | 474.8 | | |
| Lubricant and stabilisers | 8.9 | | |
| **Total** | **1,504.8** | **Total** | **1,504.8** |

Printed rows can add up 0.1 kg differently because of rounding.

**Residual: zero by construction.** Every loss above is either a stated conversion or an assumed
fraction, so the closure is no check on the data. The patent weighs no wet cake, vent or
wastewater. A measured plant balance is **OPEN**.

**Worked lines**

- Blend: 30 / 100.9 = 297.3 kg graft powder, 70 / 100.9 = 693.8 kg SAN.
- Graft powder per batch: 60 rubber + 0.975 × 40 grafted and free SAN + 3.7 retained organics =
  102.7 parts, so 58.4% rubber.
- Rubber in ABS: 0.2973 × 0.584 = 17.4%.
- Powder made: 297.3 / 0.99 = 300.3 kg, or 2.924 kg per part.
- Butadiene: 60 / 0.95 = 63.16 parts × 2.924 = 184.7 kg.
- SAN monomer: 693.8 / 0.99 = 700.8 kg, of which 25% is acrylonitrile.

### Feeds and library producers

| Feed | kg per kg ABS | At 100 kt/a | Library producer |
|---|---:|---:|---|
| Styrene | 0.610 | 61.0 kt/a | `styrene-1`, 300 kt/a |
| Acrylonitrile | 0.208 | 20.8 kt/a | `acrylonitrile-1`, 120 kt/a |
| 1,3-Butadiene | 0.185 | 18.5 kt/a | `butadiene-1`, 100 kt/a; inhibited product |
| Sulfuric acid for coagulation | **OPEN** | **OPEN** | `sulfuric-acid-1`; the split between acid and magnesium sulfate is not given |
| Rosin and fatty-acid soaps, mercaptan, persulfate, hydroperoxide, redox salts, magnesium sulfate, additives | 0.028 with the acid | 2.8 kt/a | No producer mapped here |

**`polybutadiene-1` is not the rubber source.** It sells dry high-cis rubber made in hexane. Grafting
needs a crosslinked latex with a set particle size. That dry rubber suits the mass-ABS variant.

The rubber latex has no library producer, so it is an internal step here.

### Sensitivity

Each row reruns the whole balance. All changed inputs are **ASSUMED** cases.

| Case | Styrene, kg | Acrylonitrile, kg | Butadiene, kg | Rubber, wt% |
|---|---:|---:|---:|---:|
| **Base** | **610** | **208** | **185** | **17.4** |
| 25 parts graft, 75 parts SAN | 633 | 215 | 154 | 14.5 |
| 35 parts graft, 65 parts SAN | 586 | 201 | 216 | 20.3 |
| SAN with 28% acrylonitrile | 589 | 229 | 185 | 17.4 |
| SAN monomer loss 3% | 621 | 212 | 185 | 17.4 |
| All unreacted butadiene reused | 610 | 208 | 175 | 17.4 |

Rubber content is the choice that matters most.

## Water, dewatering and wastewater

| Quantity | Per 1,000 kg ABS | Status |
|---|---:|---|
| Water in the graft latex | 475 kg | *Calculated* from the recipe |
| Slurry at 13.6% solids | 2,208 kg | *Calculated*: 300.3 / 0.136. **Analogy**: the value was measured on an acrylate (ASA) graft rubber [4, 27–28, Table 1, E4] |
| Dilution water this implies | 1,425 kg | *Calculated*: 2,208 − 300 − 475 − 8 |
| Water left in the cake at 30% moisture | 129 kg | *Calculated*: 300.3 × 0.30 / 0.70. Moisture of polybutadiene graft rubber was 27–33% before the extruder [3, 4:32–36] |
| Water separated before the drier | 1,771 kg | *Calculated*: 475 + 1,425 − 129 |
| Wash water | **OPEN** | It adds to both the water supply and the wastewater |

- The 13.6% case is an illustration, not a limit. In the same acrylate tests, slurries of 10.2 to
  15.7% solids gave cakes with 54 to 29% moisture [4, 27–28, Table 1].
- **Conflict to resolve:** those tests used 5.5 to 10 parts of magnesium sulfate per 100 parts of
  polymer [4, 27–28, Table 1]. The ABS recipe uses 1.2 parts of coagulant [1, 10:26–29]. The salt load in the
  wastewater could be several times the 7.8 kg in the balance.
- **Drying can be partly mechanical.** A BASF twin-screw run took polybutadiene graft rubber from
  29.7% to 2.4% moisture. It removed 19.6 points as liquid and 7.7 as vapour [3, Example 1, 3–4].

## SAN loop

BASF Example 1 discharges 28.4 kg/h with 65% solids and 14.2% ethylbenzene [2, 3:32–42].

- Polymer: 28.4 × 0.65 = 18.46 kg/h.
- Unreacted monomer: 28.4 × (1 − 0.65 − 0.142) = 5.91 kg/h, by difference.
- Conversion per pass: 18.46 / (18.46 + 5.91) = 76%.
- Volatiles to remove: (28.4 − 18.46) / 18.46 = 0.54 kg per kg SAN, or **374 kg per 1,000 kg ABS**.

The patent aims for less than 0.5% volatiles in the polymer after devolatilisation [2, 2:58–62].
EPA's 1984 description gives only about 20% conversion for mass SAN [8, p. 38]. At that conversion
the recycle would be several times larger, so the choice of reactor drives the energy use.

## Energy

**Electricity and steam for ABS: OPEN.** The US industrial audit database holds no ABS resin
producer that its product descriptions identify. It does hold plants that resemble the three parts
of this process. Values are *calculated* from the audited yearly use and output [11].

| Audited plant | Output, kt/a | Electricity, kWh/t | Natural gas, GJ/t | Resembles |
|---|---:|---:|---:|---|
| AM0420, styrene–butadiene rubber | 226.8 | 381 | 2.94 | Latex, coagulation, drying |
| WV0255, polystyrene pellets | 181.4 | 166 | 0.66 | Mass SAN |
| UD0767, polypropylene compounding | 54.4 | 385 | 0.05 | Compounding |
| UM0324, compounded resin | 77.1 | 352 | 0.10 | Compounding |

Example: AM0420 reports 86,332,000 kWh and 500,000,000 lb; 86,332,000 / 226,796 t = 381 kWh/t. It also
reports 813,000 MMBtu of "other energy", 3.78 GJ/t, not included above.

**Illustration only.** Weighting these by 0.300 t graft powder, 0.694 t SAN and 1 t compounded resin
gives 581 to 614 kWh and 1.4 GJ of gas per tonne of ABS. No audit records the process route, and the
real plant may lie outside this pair of values. Do not use them as design data.

**Evaporation heat, also an illustration.** The 129 kg of cake water needs 129 × 2.333 MJ = 0.30 GJ
at 70 °C [12]. Drying at 70 °C is from [6, 11:4–5]. Hot air, solids heating and losses come on top.

**Also OPEN:** reaction heat and its removal, chilled water, vacuum for devolatilisation, nitrogen,
and any steam used to strip monomer from the latex.

## Emissions

| Item | Value | Source |
|---|---|---|
| Unconverted or purged monomer before treatment | 19.1 kg/t ABS: 9.2 butadiene, 2.9 graft monomer, 7.0 SAN monomer | *Calculated*; the 7.0 is **ASSUMED** |
| Published overall VOC factors for ABS plants | 1.4, 5 and 27.2 kg/t | [13, Table 8.1]; rated C, C and E, years 1990 to 1993, route not stated |

- The first row is a load into recovery or treatment. It is not an emission.
- **Vent treatment.** EPA describes a water scrubber on the grafting reactor vent. Gas from the
  scrubber, coagulation, washing and filters is burned. The drier exhaust was generally
  uncontrolled in 1984 [8, p. 41]. It needs its own line in the model.
- **US air rule.** 40 CFR 63 subpart JJJ covers ABS and SAN production [14].
- **US water rule.** 40 CFR 414 subpart D covers ABS and ABS–SAN resins. It limits the mass
  discharged: process wastewater flow times 24 mg/l BOD5 and 40 mg/l TSS as monthly averages (64 and
  130 mg/l for one day) [15]. The mass is **OPEN** because the flow is.
- Residual styrene and acrylonitrile in the pellets: **OPEN**.

## Hazards

**Not assessed.** The points below come from the sources and must go into a hazard study.

- **Butadiene** can form peroxides and polymer once its inhibitor is removed. This was the subject
  of the EPA case at Ottawa [9, ¶¶ 38–44, 55–58]. US exposure limits are 1 ppm over 8 h and 5 ppm
  over 15 min [16].
- **Acrylonitrile** has US exposure limits of 2 ppm over 8 h and 10 ppm over 15 min [17].
- **Quantities are large.** US accident-prevention thresholds are 10,000 lb for butadiene and
  20,000 lb for acrylonitrile [9, ¶¶ 22–23].
- **Runaway in the SAN reactor.** One BASF comparison run became uncontrollable after about 7 h and
  was stopped with inhibitor [2, Comparative Example 4].
- **Fire in the drier.** Graft powder with a low bulk density carries a fire risk during drying
  [1, Comparative Example 9].

## Library overlap

| Entry | Relation |
|---|---|
| `abs-resin` in `lci/open/polymers.yaml` | Tier-0 estimate: 0.589 styrene, 0.223 acrylonitrile and 0.203 butadiene per kg, on an assumed 20% butadiene content. This brief gives 0.610, 0.208 and 0.185 at 17.4% rubber. The gap is the product recipe, not a correction |
| `san-resin` in `lci/open/polymers.yaml` | Same assumed 25% acrylonitrile. It stays valid for merchant SAN |
| `high-impact-polystyrene-1`, `polystyrene-1` | Templates for the SAN reactor, devolatilisation and pelletising. The first is also close to mass ABS |
| `polybutadiene-1` | Not interchangeable with the latex; see [above](#feeds-and-library-producers) |
| [#1155](https://github.com/ChemE-as-Code/process-library/issues/1155), [#1345](https://github.com/ChemE-as-Code/process-library/issues/1345) | Styrene–butadiene rubber and industrial latex: shared emulsion and coagulation steps |

## Open points

1. **Plant data:** electricity, steam and water per tonne from a permit or audit of an emulsion ABS
   plant.
2. **Reference grade:** a commercial grade with rubber content, SAN molar mass and flow at stated
   conditions.
3. **Coagulation:** salt dose, slurry strength and wash water for polybutadiene graft rubber.
4. **Butadiene recovery** from the latex: stripped amount, reuse or combustion.
5. **SAN purge** and oligomer make; the 1% loss is a guess.
6. **Batch schedule.** The latex takes 48 h of reaction and the graft step 4 h. At 100 kt/a this sets
   the number of reactors.
7. **Reaction heat** of all three polymerisations, and the cooling they need.
8. **Residual monomer** in powder, SAN and pellets.

## Priority

**Keep P3.** All three monomers have library producers and the recipe is good enough for a
concept-level mass balance. Close points 1 to 3 before any energy or wastewater result is published.

## Sources

Read on 2026-12-30. Facts are restated in our own words; no table, figure or text is copied. US
patent text is usually free of copyright unless it carries a notice (USPTO terms); none was seen.
Patent expiry is a separate question and was not checked. **†** marks sources for which no open
licence was found: only single facts are cited from them.

| No. | Source | Used for | Reuse terms |
|---|---|---|---|
| 1 | LG Chem, [US 8,299,175 B2](https://patents.google.com/patent/US8299175B2/en), 30 October 2012, *Method of preparing thermoplastic resin having superior gloss, impact strength and whiteness*. Example 1, cols 9–10; Table 1, col. 13 | Recipe, conversions, conditions, properties | US patent text |
| 2 | BASF, [US 5,753,784 A](https://patents.google.com/patent/US5753784A/en), 19 May 1998, *Continuous preparation of polymers and apparatus for this purpose*. 2:58–62; Example 1, 3:32–42; Comparative Example 4 | SAN reactor and loop | US patent text |
| 3 | BASF, [US 5,817,266 A](https://patents.google.com/patent/US5817266A/en), 6 October 1998, *Dewatering of water-moist graft rubber*. Component A-1, 4:32–36; Example 1 and its table, from 4:56 | Cake moisture, mechanical dewatering | US patent text |
| 4 | INEOS Styrolution, [US 11,807,752 B2](https://patents.google.com/patent/US11807752B2/en), 7 November 2023, *Process for preparing graft rubber compositions with improved dewatering*. Table 1, cols 27–28. Its test latices are polybutyl acrylate, cols 24–26 | Slurry strength, salt dose; analogy only | US patent text |
| 5 | US EPA, [*Economic Impact Analysis for the Polymers and Resins IV NESHAP*](https://www.epa.gov/sites/production/files/2020-07/documents/polymers-resins-4_eia_neshap_final_08-1998.pdf), EPA-452/R-96-009, May 1996. Printed p. 9; Table 2-5, p. 16. Scan, read by OCR | Captive SAN, 1991 capacities | EPA report; authorship by a contractor not ruled out, so facts only |
| 6 | Bayer, [US 7,074,854 B2](https://patents.google.com/patent/US7074854B2/en), 11 July 2006, *ABS moulding material with improved workability and a high lustre*. Graft Polymer 1, 10:39–11:5; Tables 1 and 2, cols 14–15 | Solids basis, drying temperature, flow against rubber content | US patent text |
| 7 | US EPA, [proposed Group IV polymers and resins rule](https://www.govinfo.gov/content/pkg/FR-1995-03-29/html/95-7066.htm), *Federal Register* 60 (60), 29 March 1995. Table 1, p. 16092 | US facility counts by route | US Government work, public domain |
| 8 | US EPA, [*Locating and Estimating Air Emissions from Sources of Acrylonitrile*](https://19january2021snapshot.epa.gov/sites/static/files/2020-09/documents/acrylonitrile.pdf), EPA-450/4-84-007a, March 1984. Printed pp. 36–41 | Route descriptions, vent treatment | Prepared by GCA Technology for EPA; public-domain status not assumed, facts only |
| 9 | US EPA Region 5, [Consent Agreement and Final Order CAA-05-2024-0039](https://yosemite.epa.gov/oa/rhc/epaadmin.nsf/Filings/AD15F3BBF52560BF85258B9E00689174), SABIC Innovative Plastics US LLC, Ottawa, Illinois, filed 20 September 2024. Paragraphs as cited | Named plant, butadiene hazards | US Government work, public domain |
| 10 | INEOS Styrolution, [*INEOS Styrolution and Sinopec inaugurate new ABS facility in Ningbo, China*](https://www.ineos.com/businesses/ineos-styrolution/news/ineos-styrolution-and-sinopec-inaugurate-new-abs-facility-in-ningbo-china/) | Present plant size | † Company release |
| 11 | J. Smegal and M. Muller, US DOE Office of Energy Efficiency and Renewable Energy, [Industrial Assessment Centers database](https://data.openei.org/submissions/281), file of 29 December 2026 from [itac.university](https://itac.university/storage/ITAC_Database.zip). Assessments AM0420 (2002), WV0255 (2003), UD0767 (2007), UM0324 (2007) | Energy of related plants | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: units converted (1 lb = 0.45359 kg, 1 MMBtu = 1.05506 GJ) and divided by output |
| 12 | Python package [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, C. Bell and contributors, module `iapws`, functions `iapws95_Psat` and `iapws95_properties`: saturated vapour minus liquid enthalpy at 343.15 K = 2,333 kJ/kg. Underlying work, not read here: IAPWS R6-95(2018) | Latent heat of water | MIT |
| 13 | European Environment Agency, *EMEP/CORINAIR Emission Inventory Guidebook*, [chapter B4515, Acrylonitrile Butadiene Styrene (ABS) Resins](https://web.archive.org/web/2016/http://www.eea.europa.eu/publications/EMEPCORINAIR5/B4515vs1.1.pdf/at_download/file), version 1.1, December 2006, archive copy. Table 8.1, p. B4515-3 | VOC factors | EEA legal notice: reuse allowed with acknowledgement |
| 14 | [40 CFR 63 subpart JJJ](https://www.ecfr.gov/current/title-40/chapter-I/subchapter-C/part-63/subpart-JJJ), §§ 63.1310 and 63.1312, issue of 1 December 2026 | Air rule scope | US Government work, public domain |
| 15 | [40 CFR 414 subpart D](https://www.ecfr.gov/current/title-40/chapter-I/subchapter-N/part-414/subpart-D), §§ 414.40 and 414.41, issue of 1 December 2026 | Water rule | US Government work, public domain |
| 16 | [29 CFR 1910.1051](https://www.ecfr.gov/current/title-29/section-1910.1051), paragraph (c), issue of 1 December 2026 | Butadiene limits | US Government work, public domain |
| 17 | [29 CFR 1910.1045](https://www.ecfr.gov/current/title-29/section-1910.1045), paragraph (c), issue of 1 December 2026 | Acrylonitrile limits | US Government work, public domain |

**Set aside, no values used.** The USLCI and Carbon Minds entries named in the issue were not opened.
Neither was a 2022 American Chemistry Council life-cycle report on ABS, because it may be the basis
of the USLCI entry. The two Ullmann chapters were not opened either; the issue thread carries
summaries, and no number here comes from them.
