# Synthetic leather for upholstery

Keep [#1065](https://github.com/ChemE-as-Code/process-library/issues/1065) at **P3**. Commercial coating is well evidenced. The missing link is a converter balance tied to a specified roll.

## Route evidence

These are manufacturer reports. Linear metres cannot be compared as areas without each line's usable width. Shared capacity is counted only once.

| Route | Named operation and demonstrated scale | Implication |
| --- | --- | --- |
| Wet polyurethane (PU) | Hyundai Chemical, Korea, Plant 1 [H]. Production line using PU in dimethylformamide (DMF), bath coagulation, washing and drying. Company capacity 350,000 m/month [C] across operations, wet share and actual throughput OPEN. | Requires a water and DMF separation balance. |
| Dry solvent PU | Hyundai Chemical Plant 2 [H]. Commercial release-paper skin coating, lamination and maturation within the same company capacity [C]. Dry output and solvent identity OPEN. | Verify oven vapour capture and residual solvent independently of the wet baths. |
| Waterborne PU | Zhejiang ZAKER, Lishui contact address [Z]. Reports an independent factory since 2022 and over 10 million metres cumulative production and sales in its waterborne range discussion. Factory-specific annual output and product split OPEN. | Water removal and any co-solvents need their own inventory. |
| PVC plastisol transfer | Mayur Uniquoters reports seven PVC lines and 3.5 million linear m/month across its transfer operation [M]. Jaitpura alone reports four coating lines fully utilised at 1.70 million linear m/month [J]. | Commercial transfer scale. The plastisol sequence comes from [V], with site recipe and grade allocation OPEN. |

Select **PVC transfer** because the converter reports line scale, the resin supplier describes the feed and coating sequence, and a retail grade gives a check on retained coating mass. The Ningbo tour alone cannot establish throughput.

## Product and gate

Use skai Gemini M2 imitation leather [G] as the saleable upholstery benchmark. Its listed width is 140 cm and mass is 655 ± 85 g/m². The functional unit is **1 m² of inspected, trimmed roll at nominal 655 g**, excluding packaging. On the listed mass fractions [G], polyester backing contributes 655 × 0.19 = 124.45 g and PVC compound contributes 655 × 0.81 = 530.55 g. The compound includes non-polymer ingredients.

Model a grained PVC face over foamed PVC, a bonding layer and polyester backing following [V]. This stack and the formulation below are ASSUMED for the benchmark. Neither the retailer nor the plant reports establish the actual Gemini recipe or its manufacturer’s line.

- Buy finished polyester cloth, paste-grade PVC, diisononyl phthalate (DINP, ASSUMED), additives, bonding compound and textured release paper. The gate starts at converter receiving because [V] starts with resin formulation and uses ready backing and paper. Textile manufacture stays outside even where integrated as at Mayur [J].
- Inside, mix resin into plasticiser and stabilisers, coat the face on paper, gel in the oven, overcoat and heat to expand the foam. Cool, apply adhesive, press on cloth, bake, strip and return paper. Grain transfers from the paper. Separate hot embossing, printing and lacquer finishing are excluded by assumption. Inspect, slit and wind to the finished roll outlet.
- Include oven extraction and exhaust treatment through the stack. Assume solvent-free bonding and no added process solvent, so no recovery plant. Count net process losses at the gate. Off-site waste treatment, furniture assembly and use are outside.

## Screening balance

Grams per functional unit. ASSUMED uniform trim equivalent to 2% of saleable area, no rejects, steady paper reuse with negligible wear and no captured waste. Exclude unchanged ventilation air. Decimal places preserve arithmetic only.

| Direction | Stream | g | Basis |
| --- | --- | ---: | --- |
| In | Polyester fabric | 126.939 | 124.45 × 1.02 |
| In | PVC resin solids | 320 | ASSUMED |
| In | DINP | 180 | ASSUMED |
| In | Other inputs including pigment, stabiliser, blowing agent and adhesive | 42.161 | Calculated remainder, 530.55 × 1.02 + 1 − 320 − 180 |
| Out | Finished roll share | 655 | [G] nominal |
| Out | Composite trim | 13.1 | 655 × 0.02 |
| Out | Net stack emissions | 1 | ASSUMED foaming gas, negligible DINP loss |

Input = 126.939 + 320 + 180 + 42.161 = 669.1 g. Output = 655 + 13.1 + 1 = 669.1 g. Residual = 669.1 − 669.1 = **0 g by construction**. The additive remainder cannot validate the recipe. Oven heat (MJ/m²), electricity (kWh/m²), paper replacement, measured emissions and their speciation are OPEN.

## EU market constraint

REACH Annex XVII entry 52 [R] prohibits DINP use above 0.1% by weight of plasticised material in toys and childcare articles that children can mouth, and prohibits marketing those articles above the limit. Even averaging over all compound gives 180 / (530.55 × 1.02) × 100 ≈ 33.3% DINP under the assumptions. Exclude those applications. This entry sets no general adult upholstery ceiling. Verify each layer, migration and customer restrictions before qualification.

## Supply and next decision

[PVC](https://github.com/ChemE-as-Code/process-library/tree/main/processes/pvc-1) is suspension resin, leaving dispersion-grade paste resin open. [PET](https://github.com/ChemE-as-Code/process-library/tree/main/processes/pet-1) stops before fibre spinning and fabric conversion. Other gaps include DINP, formulated additives, adhesive and reusable release stock.

For PU alternatives, [MDI](https://github.com/ChemE-as-Code/process-library/tree/main/processes/mdi-1) and [polyester polyols](https://github.com/ChemE-as-Code/process-library/tree/main/processes/polyester-polyols-1) are possible precursors. Coating resin formulation remains open. [DMF](https://github.com/ChemE-as-Code/process-library/tree/main/processes/dmf-1) could supply wet-route makeup. [Dispersion manufacture](1517-polyurethane-dispersions.md) ends upstream of coating. [Tanning](755-leather-tanning.md) converts hides and shares no feed boundary here.

Next deliver a reusable converter trial sheet reconciling weighed layer additions, paper cycles, accepted width and length, rejects, trim, exhaust measurements and metered utilities for the same run. Revisit priority once it closes independently against roll weight and verifies the intended plasticiser and upholstery performance.

## Source register

Commercial sources G, H, C, Z, M, J and V retain copyright. No open licence assumed. Only isolated product facts and attributed operating claims are used, with an original process summary. No vendor formulation or table is reproduced.

- G — [Tissu, Gemini](https://www.tissu.com/skai/6928-simili-cuir-skai-gemini-non-feu-m2-skai.html), composition, poids and largeur fields.
- H — [Hyundai Chemical capabilities](https://www.hyundaichemical.com/capabilities), wet and dry plant descriptions. C — [company overview](https://www.hyundaichemical.com/), Production Capacity.
- Z — [ZAKER waterborne leatherette](https://www.zakernm.com/product/waterbased-leatherette/), introductory order history and footer address.
- M — [Mayur overview](https://www.mayuruniquoters.com/overview.php), opening production paragraph. J — [plants](https://www.mayuruniquoters.com/our-plant.php), Jaitpura and Dhodhsar sections.
- V — [Vestolit artificial leather](https://www.vestolit.com/wp-content/uploads/2022/10/Vestolit_BR_Artificial-Leather_web_EN_2022-10.pdf), Manufacturing, plastisol preparation through backing attachment.
- R — [ECHA restriction extract](https://echa.europa.eu/documents/10162/0923c10f-5495-16ee-5c0f-dd3613fbde6d), entry 52, use and marketing clauses. EU legislative facts paraphrased with source acknowledgement, no agency content redistributed.
- Library links above refer to process manifests and discovery notes, repository data and designs under CC BY 4.0.
