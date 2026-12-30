# Turpentine recovery from kraft digester relief

[Issue #1264](https://github.com/ChemE-as-Code/process-library/issues/1264) · P3 · discovery only.
Calculation maturity and review are not assessed. Hazards, including flammable vapour and reduced sulfur gases, are not assessed.

## Route decision

| Feed and joint products | Evidence of industrial operation | Scope decision |
| --- | --- | --- |
| Tapped pine oleoresin yields gum turpentine alongside gum rosin | EPA documented US gum plants [G]. | [#1229](1229-natural-resins.md) already delivers bulk gum turpentine. [#1254](1254-terpene-isolation.md) covers α-pinene isolation from that feed. |
| Kraft pulping yields crude sulfate turpentine (CST) alongside pulp | EPA describes mill recovery for external sale [M]. A company filing identifies CST fractionation equipment at Jacksonville, Florida [F]. | Select CST to cover the missing mill interface and sulfur removal before sale of individual cuts. |

These are separate industrial precedents. Deployment of the specific extraction and distillation sequence below at commercial scale is **OPEN**. Exclude sulfite liquor, stump processing and gum blending.

## Gates and interfaces

**Mill gate (selected).** Recover **1,000 kg** of decanted CST as received in the mill storage tank (ASSUMED functional unit). Use the wet mass assay from [P], Table 1-1, as a proxy pending a matched mill sample. Condense digester relief vapour and separate the organic layer [M]. Return foul aqueous condensate to mill treatment and route sulfur-bearing non-condensables to the mill gas system. Track evaporator condensate separately and exclude any contribution until measured. Relief flow, vent and water losses, wood species and kg CST per tonne of pulp on a declared moisture basis are **OPEN**.

The library's `processes/kraft-pulp-1/DESIGN.md` (D-001) sends lumped extractives to combustion and omits turpentine recovery and non-condensable gas handling. A linked model must subtract diverted material and reconcile boiler fuel and sulfur before adding CST. Keep black-liquor soap with [#810](810-tall-oil.md). **OPEN** for a future entry — how should shared mill burdens be allocated among pulp, CST and tall-oil coproducts?

**Fractionator gate.** Follow the same lot through countercurrent extraction with aqueous sulfolane and vacuum fractionation [P]. Interplant transport and transfer losses are outside this calculation. Include purchased sulfolane makeup, water, solvent recovery and purge, sulfur-rich extract treatment up to waste handoff, overhead condensation and vacuum exhaust collection. All makeup, recycle, spent solvent, aqueous discharge and gas rates are **OPEN**. Keep condensed sulfurous heads separate from off-gas. Final waste disposal and downstream synthesis are outside.

Release α-pinene and β-pinene separately against buyer assays and sulfur limits, each **OPEN**. The α cut could supply [#1536](1536-pinene-terpene-chemicals.md). Qualify a carene-rich cut and a remaining mixed terpene cut independently before claiming sales. Neither earns credit for the synthetic alcohol product of [#1712](1712-pine-oil-terpineol.md). Keep unrecovered still bottoms as residue pending a demonstrated outlet.

## Mill product balance and fractionator feed inventory

All masses below are kg per functional unit. Each named assay percentage comes from [P], Table 1-1. Masses are *calculated* as wet wt% × 1,000 / 100. The destination column identifies what to measure at the second gate. Actual cut masses and cross-contamination are **OPEN**.

| Feed inventory | Calculation | kg | Destination to sample |
| --- | --- | ---: | --- |
| α-pinene | 57.5 × 10 | 575 | α product and losses to neighbouring cuts |
| β-pinene | 4.6 × 10 | 46 | β product and adjacent cuts |
| Carene | 16.1 × 10 | 161 | Carene-rich product, isomer assay OPEN |
| Remaining organics and unidentified material | By difference below | 132 | Mixed terpene product, extract losses and residue |
| Sesquiterpenes | 3.6 × 10 | 36 | Heavy distillate or still residue |
| Light organics | 2.2 × 10 | 22 | Heads and vent |
| Water | 1.0 × 10 | 10 | Condensates and solvent loop |
| Reported sulfur | 1.8 × 10 | 18 | Extract, lights, gas, water, products and residue |

*Calculated* raw assay sum by grouping the remaining entries of [P] into a subtotal of 13.3 wt% gives
57.5 + 4.6 + 16.1 + 13.3 + 3.6 + 2.2 + 1.0 + 1.8 = 100.1 wt%.
Raw residual = 1,000 − 100.1 × 10 = −1 kg.
**ASSUMED** assign the discrepancy to the unresolved pool. Its mass is *calculated* by construction as
1,000 − (575 + 46 + 161 + 36 + 22 + 10 + 18) = 132 kg.
Reconciled residual = 1,000 − (575 + 46 + 161 + 132 + 36 + 22 + 10 + 18) = 0 kg by construction.

**ASSUMED** the reported sulfur line is independent and expressed as elemental S equivalent. Confirm that basis and possible overlap with light organics before sizing treatment. The dimethyl disulfide measurements in [P], Table 4-1, cannot establish total sulfur removal. For a steady-state plant the sulfur residual in kg S is *calculated* as 18 + sulfur in makeup sulfolane − sulfur in all net exits listed above, including solvent purge. Count internal extract recycle only at its final exit. Sulfur out and residual are **OPEN**, as is the overall fractionator mass residual. Feed component inventories alone give no saleable yields.

## Evidence needed for an entry

Steam for separation and solvent regeneration, electricity for pumps and extraction, condenser cooling and vacuum duty are each **OPEN**. Obtain a paired mill and fractionator campaign with wood and pulp records, wet tank weights, calibrated component and total sulfur assays of all cuts and rejects, solvent inventory changes and metered utilities. Reconcile mass and sulfur independently, then check buyer specifications and confirm plant throughput before proposing an entry.

## Source register

- **G** — [US EPA, gum and wood chemicals development document](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=200180WL.TXT), section III, printed p. 27, historical gum operations as identified in [#1229](1229-natural-resins.md). US federal employee work is public domain in the US. Contractor rights reserved. Facts paraphrased.
- **M** — [US EPA, Kraft Pulp Mill Compliance Assessment Guide](https://archive.epa.gov/compliance/resources/publications/assistance/sectors/web/pdf/kraftpulp.pdf), discussion of turpentine recovery from digester relief and foul condensate handling. US federal employee work is public domain in the US. Third-party rights reserved. Facts paraphrased.
- **F** — [Company filing archived by the SEC](https://www.sec.gov/Archives/edgar/vprr/0305/03056888.pdf#page=16), Jacksonville facilities discussion. Corporate material treated as all rights reserved. Site fact only.
- **P** — [US20210269672A1, Method for desulfurization of crude sulfate turpentine](https://patents.google.com/patent/US20210269672A1/en), Example 1 feed assay, Table 4-1 species analysis and claims 6–7 on fractionation. Public patent disclosure, no reuse or practice licence assumed. Selected facts and original calculations only.
