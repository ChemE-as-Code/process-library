---
stage: design-brief/v1
issue: 1227
gate: unaccepted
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
  comparison: absent
  target: absent
---
# Quinoline and isoquinoline from coal tar

**Unreviewed discovery brief for [#1227](https://github.com/ChemE-as-Code/process-library/issues/1227)** under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174) and parent [#306](https://github.com/ChemE-as-Code/process-library/issues/306). Library priority **P3**. No process ID reserved. Calculation maturity not assessed. Deployment unverified.

## Decisions

1. **Select quinoline** (1-benzazine) as dry technical free base at **ASSUMED 99 wt% quinoline**. Isoquinoline (2-benzazine) has the nitrogen one position farther from the ring junction. Both are C9H7N, so a total base assay cannot qualify either product. Require an isomer-resolved assay. Keep isoquinoline in a separate side cut with saleable grade and recovery **OPEN**.
2. **Screen recovery at a coal-tar refinery.** The incoming aromatic oil already contains the target. Dedicated aniline condensation remains a synthesis variant. Recovery has an identifiable industrial intermediate and a documented liberation step. No complete open plant balance was verified for any route, so the choice is provisional.

## Route evidence

| Route | Open process evidence | Demonstrated commercial scale | Decision |
| --- | --- | --- | --- |
| Skraup / Doebner–Miller family, aniline and a C3 precursor | [NTP, methylquinolines, production discussion](https://ntp.niehs.nih.gov/sites/default/files/ntp/htdocs/chem_background/exsumpdf/methylquinolines_508.pdf) describes the parent Skraup step with glycerol, sulfuric acid and oxidant before methylation. A substituted aldehyde can change the product. | **OPEN** for parent quinoline | Retain glycerol variant pending isolated yield and acid work-up data. |
| Aniline and purchased acrolein | NTP identifies acrolein formed in situ. Direct feeding would bypass glycerol dehydration. Separate feed trials and oxidant balance **OPEN**. | **OPEN** | Keep separate from glycerol economics. |
| Tar-base extraction | [Environment Canada, sources and uses](https://www.canada.ca/en/environment-climate-change/services/evaluating-existing-substances/federal-environmental-quality-guidelines-quinoline.html) documents industrial tar processing. [US EPA, crude coal tar bases](https://cdxapps.epa.gov/oms-substance-registry-services/substance-details/351536) describes aqueous alkali freeing the extracted bases. | Commercial tar refining documented, isolated quinoline throughput **OPEN** | Reference for a conditional balance only. |

[US EPA, Potential Industrial Carcinogens and Mutagens, XI.1](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=91022F88.TXT) identifies quinoline in tar and describes the glycerol route. The encyclopedia leads were not accessed. Patent verification remains **OPEN** because Google Patents returned a challenge and USPTO limited access. No patent data enter the calculation.

## Refinery boundary

[#1253](https://github.com/ChemE-as-Code/process-library/issues/1253) supplies the distillate. [#744](744-acridine.md) retains anthracene-oil base extraction and acridine purification. This issue takes only the lighter methylnaphthalene cut. Do not charge either section for the other's feed.

**ASSUMED** sulfuric acid extraction returns hydrocarbon raffinate to the refinery. Release the bases with aqueous NaOH, separate sulfate liquor and rectify the organic phase. Test the quinoline-rich fraction for isoquinoline carryover before accepting product. Column performance and any finishing step are **OPEN**. Exclude coking, primary distillation, downstream derivatives and treatment beyond the liquor handoff.

## Conditional balance per tonne of packaged free base

**ASSUMED** screening case with 1 wt% total bases in oil, of which 90 wt% is quinoline and the remainder isoquinoline. Assume complete transfer and liberation, no neutral oil entrainment, and only isoquinoline as product impurity. Select a round charge of **ASSUMED 10 kmol** mixed bases per tonne to expose the recovery this would require. No measured feed composition or yield is implied.

For either base B, the ideal reactions are 2 B + H2SO4 → (BH)2SO4 and (BH)2SO4 + 2 NaOH → 2 B + Na2SO4 + 2 H2O. **ASSUMED** nominal atomic masses H 1, C 12, N 14, O 16, Na 23 and S 32 give *calculated* base mass 129 kg/kmol. At perfect recovery the minimum contained quinoline is *calculated* 990 kg, requiring at least *calculated* 110,000 kg oil at the assumed composition. No quinoline is synthesized.

| Input | kg | Output | kg |
| --- | ---: | --- | ---: |
| Oil | 129,000 | Raffinate | 127,710 |
| H2SO4 solution (**ASSUMED** 10 wt%) | 4,900 | Technical quinoline | 1,000 |
| NaOH solution (**ASSUMED** 20 wt%) | 2,000 | Other base cut | 290 |
| | | Sulfate liquor | 6,900 |
| **Total** | **135,900** | **Total** | **135,900** |

All stream masses are *calculated* in kg per tonne. The stoichiometric minima for the full charge are *calculated* 490 kg neat H2SO4 and 400 kg neat NaOH with no excess or recycle. The liquor contains *calculated* 710 kg Na2SO4 and 6,190 kg water including 180 kg formed. No salt credit taken.

The *calculated* split sends 990 of 1,161 kg quinoline to product (85.3% recovery) with 10 of 129 kg isoquinoline. The side cut still holds 171 kg quinoline and 119 kg isoquinoline. Its composition rules out counting it as purified isoquinoline. Before design, obtain a refinery cut assay, extraction and neutralisation titrations, phase losses, and paired product and residue analyses demonstrating this split.
