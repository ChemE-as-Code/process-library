# Fire-resistant water-glycol hydraulic fluid

[Issue #1031](https://github.com/ChemE-as-Code/process-library/issues/1031) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Proposed, unreviewed discovery brief.** No process ID is reserved. Calculation maturity and review are unassessed.
**ASSUMED** identifies design choices, *calculated* denotes arithmetic here and **OPEN** identifies missing evidence.

## Routes and demonstrated scale

The comparison covers industrial hydraulic power transmission. Commercial offerings establish a market for each family below. **Demonstrated manufacturing throughput is OPEN for every row.** A design capacity, a catalogue listing and a sample test each answer different questions.

| Family | Service and evidence | Manufacturing distinction |
| --- | --- | --- |
| Mineral anti-wear oil | Conventional hydraulic drives (C, L). The library already covers ISO VG 46 in `lubricants-1` (L), a concept design. | Blend additives into mineral base oil. |
| HFA | Longwall roof supports and rolling mills (C) | High-water formulation. Specify whether the plant ships concentrate or working fluid. |
| HFB | Mining loaders (D) | Disperse water in a continuous oil phase. |
| HFC | Forging presses and other equipment exposed to ignition sources (B). A patent reports blending and testing with a 100 g test portion (A, ¶¶0038–0039, 0055). Batch size **OPEN**. | Thicken an aqueous glycol solution. |
| Water-free HFD | Polyol ester products for casting and forging (C). Phosphate esters are another fire-resistant option (C). | Separate ester supply from finishing. Leave phosphate ester base fluids to [#1658](https://github.com/ChemE-as-Code/process-library/issues/1658). |

## Reference product

**ASSUMED** select HFC ISO VG 46 for forging hydraulics. Castrol Anvol WG 46 establishes the commercial class, application and viscosity (B, p. 1). The independent formulation in A (¶0039) contains 41.84 mass % water and measures 46 mm²/s at 40 °C and pH 11. The viscosity matches B. The water fraction is specific to A. Neither commercial recipe identity nor fire resistance qualification of the patent example follows from that match.

**Recommend a separate entry.** The aqueous phase requires polymer dissolution and control of water content through release. Water loss affects both viscosity and fire protection (B, p. 2). A mineral oil additive variant would miss those controls and the aqueous cleaning waste.

## Proposed boundary and batch

**ASSUMED** functional unit is one tonne (1,000 kg) of released bulk fluid at the blending plant outlet. Start at receipt of purchased ingredients. Exclude upstream synthesis and water treatment, downstream packaging, transport, equipment flushing, service replenishment and spent fluid management.

A (¶0039) reports thorough mixing only. **ASSUMED** proposed sequence for trials:

- Weigh water and propylene glycol into a covered stirred vessel. Introduce the polymer gradually and check for undissolved material.
- Incorporate the fatty acids, amine, dilute caustic and inhibitor package under controlled agitation. Check compatibility and temperature rise during neutralisation.
- Sample the homogeneous batch for water, viscosity and pH. Verify filterability and recheck viscosity after filtration before bulk transfer. Hold off-spec material for review.

Charge order, blend temperature, residence time, shear limits, filter rating and release tolerances are **OPEN**. The test in A (¶0055) supplies no plant operating conditions. Include vessel rinsing, filtration and waste collection through handoff. Exclude external treatment.

## Recipe and mass balance

Use the complete charge as reported by component or package in A (¶0039). All percentages below derive from that paragraph. The equal acid split gives 0.80 / 2 = 0.40 mass % each (*calculated*). No normalisation. Each charge in kg is *calculated* as mass percent × 1,000 / 100.

| Charge | Mass % | kg per functional unit |
| --- | ---: | ---: |
| Water | 41.84 | 418.4 |
| Propylene glycol | 37.73 | 377.3 |
| Water-soluble polymer thickener | 16.10 | 161.0 |
| N,N-dibutylaminoethanol | 1.90 | 19.0 |
| Dimer fatty acid | 0.40 | 4.0 |
| Lauric acid | 0.40 | 4.0 |
| Sodium hydroxide equivalent | 0.06 | 0.6 |
| Other additives including corrosion inhibitor and defoamer | 1.57 | 15.7 |

*Calculated* sum = 100.00 mass %. **ASSUMED** ideal transfer with 0 kg losses and no rinsing charged to this illustrative batch. *Calculated* residual = (418.4 + 377.3 + 161.0 + 19.0 + 4.0 + 4.0 + 0.6 + 15.7) − 1,000 − 0 = 0 kg. Actual evaporation, samples, retained liquid, filter media, rinse water and washings are **OPEN**. Measure water losses separately before scaling charges to net output.

### Library supply

Use `demineralised-water-1` and `propylene-glycol-1` as candidate suppliers (L). Water purity is **ASSUMED**. `ethylene-glycol-1` exists but substitution would change the recipe. With 50 mass % caustic from `chlor-alkali-1` (L, process title), charge 0.6 / 0.50 = 1.2 kg solution and reduce separate water to 418.4 − 0.6 = 417.8 kg (*calculated*, assuming no other carrier corrections).

No matching supply links identified for the specific amine, fatty acid grades, thickener or additive package. The polymer grade, possible polyglycol identity, active concentrations and inhibitor split are **OPEN**. The package balance alone cannot support ingredient-level inventories.

## Energy

Mixing electricity and heating duty are **OPEN**. Record loaded agitator power over the batch and integrate over time. For heat, measure feed and batch temperatures, mixture heat capacity, neutralisation heat and vessel losses. The viscosity test temperature cannot establish a heating target. Meter transfer and filtration separately.

## Health and effluent

Caustic can burn skin and eyes (E). **ASSUMED** provide enclosed dosing and splash protection pending a handling review. Assess amine vapour, mist and additive contact using supplier safety sheets. ATSDR (F) describes exposure pathways for other hydraulic fluid families. Their toxicity cannot be assigned to this blend.

**ASSUMED** segregate alkaline glycol washings and spills for pH, oxygen demand and aquatic toxicity testing before treatment. Check inhibitor and possible biocide content with the supplier. Collect wet filters separately and account for entrained blend. Waste classification, treatment acceptance and discharge limits are **OPEN**.

## Sources

- A. [WO2021198478A1](https://patents.google.com/patent/WO2021198478A1/en), example 1, ¶¶0038–0039 and test ¶0055. Public patent disclosure, facts only. No rights to practise the invention assumed.
- B. [Castrol Anvol WG 46](https://msdspds.castrol.com/bpglis/FusionPDS.nsf/Files/BC479D08E5F29995802582660056FAEB/%24File/Anvol%20WG%2046.pdf), p. 1 description, applications and typical characteristics, p. 2 water control. Proprietary sheet, facts only.
- C. [Quaker Houghton guide](https://store.quakerhoughton.com/blog/your-guide-to-hydraulic-fluids), opening fire-risk discussion, HFA and HFDu application lists and FAQ on alternatives. Copyrighted vendor guidance, facts only.
- D. [Servosystem HFB 68](https://www.hindustanlubes.com/upload/product/imageb60b70af284023b75ba5d8f4897c297d.pdf), p. 1 description and applications. Proprietary sheet, facts only.
- E. [NIOSH sodium hydroxide](https://archive.cdc.gov/www_cdc_gov/niosh/topics/sodium-hydroxide/default.html), overview. US federal agency facts only, public domain in the US.
- F. [ATSDR hydraulic fluids](https://wwwn.cdc.gov/tsp/ToxFAQs/ToxFAQsDetails.aspx?faqid=756&toxid=141), fluid types and exposure sections. US federal agency facts only, public domain in the US.
- L. Repository process records, named folders under `processes/`, README introductions and `process.yaml` titles. Library design data under CC BY 4.0.

## Open points and next deliverable

Keep **P3** pending evidence of production scale and a reproducible thickener and inhibitor specification. Next deliverable should be a reviewed batch record with supplier grades, measured utilities and losses, rinse analyses and release results including fire resistance, pump wear and corrosion. Confirm deployment separately before claiming an industrial reference.
