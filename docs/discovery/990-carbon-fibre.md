# Carbon fibre production from spun PAN

Discovery brief for [#990](https://github.com/ChemE-as-Code/process-library/issues/990).
**Unreviewed. Calculation maturity is not assessed.**

## Route decision

| Precursor | Evidence of deployment | Fit to the downstream need |
| --- | --- | --- |
| Polyacrylonitrile (PAN) | PAN accounts for more than 90% of high-performance carbon fibre [D, §3.1]. Commercial continuous tow in the supplier catalogue [A]. Actual annual output OPEN. | Available sized in the large tow format used in [the spar-cap plank brief](892-carbon-fiber-composites.md). |
| Pitch | Commercial pitch tow derivatives sold as chopped and milled fibre [B]. Continuous grade throughput OPEN. | Thermal and friction applications in [B] do not establish suitability for continuous reinforcement. |
| Rayon | Historical commercial production from 1959 [C]. Current production and annual tonnage OPEN. | No matching qualified grade identified. |

Select **1 kg of dry, sized 50K continuous carbon fibre at the plant gate**, wound on a spool, excluding spool mass. Zoltek PX35 is the commercial benchmark (50,000 filaments per tow, tensile modulus 242 GPa [A]). Specify epoxy-compatible sizing for pultrusion. Supplier finish code and customer acceptance limits are OPEN. The calculations below represent generic PAN conversion. Deployment of this exact combination of grade, equipment and utilities remains unverified.

## Gate and outlets

Buy spun carbon-grade PAN tow. Keep polymerisation, solution spinning, drawing and solvent recovery upstream because the measured unit of feed in the published model [D, Table 1] is fibre. A later upstream block should connect to [acrylonitrile-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acrylonitrile-1) and document copolymer composition and solvent losses. [Textile acrylic fibre #994](https://github.com/ChemE-as-Code/process-library/issues/994) needs separate qualification before any substitution.

Following [D, §§3.1–3.2], stabilise the tensioned tow in air, controlling heat release as the polymer cyclises. Carbonise under nitrogen to remove volatiles and concentrate carbon. Omit a separate graphitisation stage for this grade (ASSUMED). Electrochemically oxidise the surface in aqueous electrolyte to improve wetting, wash, apply aqueous epoxy size, dry and wind. Resin impregnation and cure belong to [#892](892-carbon-fiber-composites.md). The [liquid epoxy brief](972-epoxy-resins.md) is a starting point for the sizing resin only.

Include collection and filtration of oven and furnace exhaust, regenerative thermal oxidation with support fuel, heat recovery and stack discharge [D, §3.1.4 and §3.2]. Track HCN, NH₃ and CO before and after treatment. The grouped gas flows below cannot establish stack releases. Measure residual toxic gases, CO₂ and NOₓ, including start-up and bypass conditions. Account separately for wash water, spent electrolyte, sizing bath purge, filter residues and rejected tow.

**Hazards unassessed.** Review stabilisation overheating, furnace air ingress, nitrogen displacement of oxygen, toxic gas leakage and exposure to conductive fibre dust. Containment, monitoring, interlocks, wastewater treatment, worker exposures and permit compliance remain OPEN.

## Mass and element checks

All masses below are kg per functional unit. Transfer of [D, Table 1 and §3.2] from high-tenacity 12K and 24K production to 50K is **ASSUMED**. Use the paper's foreground flows only.

- Calculated inputs = 1.95 PAN + 9.6 air + 10 nitrogen + 5.5 water + 0.03 ammonium bicarbonate + 0.02 size = **27.10**.
- Calculated outputs = 1 sized tow + 5.5 wastewater + 0.6 carbon-bearing gases + 20 other gases = **27.10**. Reported overall residual = **0.00** at displayed precision. There is no separate allowance here for rejects or oxidiser fuel and combustion air.
- **ASSUMED** all size stays on the tow as dry solids. Bare fibre = 1 − 0.02 = **0.98**, giving a calculated bare yield of 0.98 / 1.95 = **50.3%**. The gas streams gain 20.6 − 19.6 = **1.00**, equal to 1.95 − 0.98 + 0.03. This leaves electrolyte fate unresolved even though total mass closes.

Check the polymer alone, cancelling unchanged size and treating electrolyte as separately recoverable for this diagnostic. **ASSUMED** dry homopolymer repeat C₃H₃N, rounded atomic masses C = 12, H = 1, N = 14, bare fibre 95% C and 5% N by mass. Repeat mass = 3 × 12 + 3 + 14 = 53. These are screening assumptions, pending elemental assays.

| Element | Calculated in PAN | Calculated in bare fibre | Unassigned input less fibre |
| --- | --- | --- | --- |
| C | 1.95 × 36 / 53 = 1.3245 | 0.98 × 0.95 = 0.9310 | 0.3935 |
| N | 1.95 × 14 / 53 = 0.5151 | 0.98 × 0.05 = 0.0490 | 0.4661 |

### Off-gas reconciliation

[D, Appendix A, Table A4] attributes the stabilisation and carbonisation profile to Schmidt and Watson based on Griffing and Overcash. Table A5 in the same appendix gives thermal destruction efficiencies by stage.

| Species | Table A4 (kg/kg CF) | Table A5 stabilisation | Table A5 carbonisation |
| --- | ---: | ---: | ---: |
| HCN | 0.0157 | 95–99% | 95–99% |
| NH₃ | 0.00116 | 95–99% | 95–99% |
| CO | 0.00324 | 95–99% | 95–99% |
| CO₂ | 1.013 | — | — |
| C₂H₆ | 0.0000101 | — | 95–99% |

A dash means no factor reported. Whether Table A4 represents exhaust before or after treatment is **OPEN**. Do not apply Table A5 to these masses or interpret them as stack releases. **CO₂ alone exceeds the entire 0.6 kg carbon-bearing gas group in [D, Table 1].** Keep the profiles separate.

For a diagnostic only, credit all listed C and N to PAN. Using O = 16 and rounding after subtraction:

- C in HCN, CO, CO₂ and ethane = 0.0157 × 12/27 + 0.00324 × 12/28 + 1.013 × 12/44 + 0.0000101 × 24/30 = **0.2846 kg C**, leaving **0.1089 kg C** unassigned.
- N in HCN and NH₃ = 0.0157 × 14/27 + 0.00116 × 14/17 = **0.0091 kg N**, leaving **0.4570 kg N** unassigned.

Closure requires distinguishing fuel carbon from polymer carbon, measuring net nitrogen release above purge and air nitrogen, and quantifying dissolved and solid losses.

## Energy per kg of fibre

The two conversion estimates start with spun PAN and exclude precursor manufacture.

- **Oxidation and carbonisation** [E, Table 12, CF row and notes e–g] use 2.08 kg PAN per kg fibre, **2.67 m³ natural gas for oxidation** and **20.1 kWh electricity for carbonisation** [E, printed p. 21]. At an **ASSUMED** lower heating value of 35.8 MJ/m³ on the reported volume basis, heat input = 2.67 × 35.8 = **95.6 MJ** of fuel. Electricity = 20.1 × 3.6 MJ/kWh (unit conversion) = **72.36 MJ**, combined input ≈ **168 MJ**. Useful heat and gas reference conditions are OPEN.
- **Conversion through sizing** [D, §3.2 and Table 1] gives **170 MJ** combined electrical and thermal input and reports **11.2 MJ** recovered heat separately. Keep recovery separate until its use is known. [D, §3] assumes similar or slightly lower energy demand for 50K than for 12K/24K. The carrier split for this boundary is OPEN.

The close totals do not establish the same efficiency. [E] assumes more precursor and identifies only the thermal processing stages in its CF row. Finishing and abatement coverage there is unclear. [D] includes auxiliaries and discusses exhaust treatment, with an industry panel estimate for smaller tows. Furnace loading, heating method and heat integration can all change purchased energy. Use [D] for screening and [E] as a separate carrier scenario, without averaging or adding the two.

The [plank brief](892-carbon-fiber-composites.md) cites [Katsiropoulos et al., Table 1, carbon fibre production row, citing reference 22](https://www.mdpi.com/2226-4310/6/1/3) at **155 kWh/kg × 3.6 = 558 MJ/kg**, about 3.3 times the 168–170 MJ/kg conversion inputs above. Those inputs count final energy delivered to conversion. Table 1 leaves precursor inclusion and final versus primary energy **OPEN** for the 155 kWh/kg figure. Neither the upstream PAN burden nor an electricity primary energy factor can be inferred from the difference.

## What would close the plank inventory gap?

**Keep P3 and prioritise before #892.** The [plank balance](892-carbon-fiber-composites.md) requires 0.786 kg purchased tow per kg good plank. Supply a linked cradle-to-gate inventory per kg accepted sized tow, including the upstream spun PAN block, actual finish uptake, nitrogen supply, regional electricity, fuels, water, treatment, direct emissions and production scrap. Multiply that inventory by 0.786 once. Plank losses are already in the purchase quantity.

Before promotion, obtain line throughput and utilisation, stage yields and assays, metered utilities including oxidation of exhaust, heat reuse destinations and paired raw and treated gas analyses. Verify the finish against the plank resin and separate fibre plant rejects from pultrusion waste.

## Source register

- [A] [Zoltek PX35 brochure](https://zoltek.com/wp-content/uploads/2021-PX35-Brochure-1-1.pdf#page=6), Continuous Tow, material overview. Supplier copyright, facts only.
- [B] [Mitsubishi Chemical, short fibre products](https://www.m-chemical.co.jp/carbon-fiber/en/product/mid/), pitch product description. Supplier copyright, facts only.
- [C] [American Chemical Society, High Performance Carbon Fibers](https://www.acs.org/education/whatischemistry/landmarks/carbonfibers.html), historical discussion of commercial rayon and PAN production. ACS copyright, facts only.
- [D] Prenzel et al., [Bringing Light into the Dark](https://www.mdpi.com/2073-4360/16/1/12), §3, Table 1 and Appendix A, Tables A4–A5. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Calculations and grade extrapolation here are our own. No background database results used.
- [E] [Argonne process analysis](https://publications.anl.gov/anlpubs/2014/09/107574.pdf#page=30), printed p. 21 and Table 12 on printed p. 22 (PDF p. 30), conversion fuel data attributed to Das. Public report, no open reuse licence assumed. Process facts only.
- The [ScienceDirect paper linked in #990](https://www.sciencedirect.com/science/article/pii/S0959652622048661) was not read. No values were taken from it.
