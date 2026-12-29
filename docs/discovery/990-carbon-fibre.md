# Carbon fibre production from spun PAN

Discovery brief for [#990](https://github.com/ChemE-as-Code/process-library/issues/990).
**Unreviewed. Calculation maturity is not assessed.**

## Route decision

| Precursor | Evidence of deployment | Fit to the downstream need |
| --- | --- | --- |
| Polyacrylonitrile (PAN) | Commercial continuous tow in the supplier catalogue [A]. Actual annual output OPEN. | Available sized in the large tow format used in [the spar-cap plank brief](892-carbon-fiber-composites.md). |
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

If all missing C left in the carbon-bearing gas group, that group would need 0.3935 / 0.6 = **65.6% C** by mass. The paper groups HCN with hydrocarbons and carbon oxides, and NH₃ with bulk gases. Without speciation, net nitrogen release above purge and air nitrogen, dissolved losses and solids, neither elemental residual can be verified. Do not assign the missing N to HCN by difference.

## Energy per kg of fibre

Both comparisons start with spun PAN and exclude precursor manufacture.

- **Oxidation and carbonisation** [E, Table 12, CF row and notes e–g] use 2.08 kg PAN per kg fibre, **20.1 kWh electricity** and **2.67 m³ natural gas**. At an **ASSUMED** lower heating value of 35.8 MJ/m³ on the reported volume basis, heat input = 2.67 × 35.8 = **95.6 MJ** of fuel. Electricity = 20.1 × 3.6 MJ/kWh (unit conversion) = **72.36 MJ**, combined input ≈ **168 MJ**. Useful heat and gas reference conditions are OPEN.
- **Conversion through sizing** [D, §3.2 and Table 1] gives **170 MJ** combined electrical and thermal input and reports **11.2 MJ** recovered heat separately. Keep recovery separate until its use is known. The carrier split for this boundary is OPEN.

The close totals do not establish the same efficiency. [E] assumes more precursor and identifies only the thermal processing stages in its CF row. Finishing and abatement coverage there is unclear. [D] includes auxiliaries and discusses exhaust treatment, with an industry panel estimate for smaller tows. Furnace loading, heating method and heat integration can all change purchased energy. Use [D] for screening and [E] as a separate carrier scenario, without averaging or adding the two.

## What would close the plank inventory gap?

**Keep P3 and prioritise before #892.** The [plank balance](892-carbon-fiber-composites.md) requires 0.786 kg purchased tow per kg good plank. Supply a linked cradle-to-gate inventory per kg accepted sized tow, including the upstream spun PAN block, actual finish uptake, nitrogen supply, regional electricity, fuels, water, treatment, direct emissions and production scrap. Multiply that inventory by 0.786 once. Plank losses are already in the purchase quantity.

Before promotion, obtain line throughput and utilisation, stage yields and assays, metered utilities including oxidation of exhaust, heat reuse destinations and paired raw and treated gas analyses. Verify the finish against the plank resin and separate fibre plant rejects from pultrusion waste.

## Source register

- [A] [Zoltek PX35 brochure](https://zoltek.com/wp-content/uploads/2021-PX35-Brochure-1-1.pdf#page=6), Continuous Tow, material overview. Supplier copyright, facts only.
- [B] [Mitsubishi Chemical, short fibre products](https://www.m-chemical.co.jp/carbon-fiber/en/product/mid/), pitch product description. Supplier copyright, facts only.
- [C] [American Chemical Society, High Performance Carbon Fibers](https://www.acs.org/education/whatischemistry/landmarks/carbonfibers.html), historical discussion of commercial rayon and PAN production. ACS copyright, facts only.
- [D] Prenzel et al., [Bringing Light into the Dark](https://www.mdpi.com/2073-4360/16/1/12), §§3.1–3.2 and Table 1. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Calculations and grade extrapolation here are our own. No background database results used.
- [E] [Argonne process analysis](https://publications.anl.gov/anlpubs/2014/09/107574.pdf#page=30), Table 12, printed p. 21, conversion fuel data attributed to Das. Public report, no open reuse licence assumed. Process facts only.
