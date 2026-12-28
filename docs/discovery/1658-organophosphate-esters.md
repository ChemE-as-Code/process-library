# Organophosphate esters

Discovery brief for [#1658](https://github.com/ChemE-as-Code/process-library/issues/1658), P3 under #306 and #174. No process ID reserved. Calculation maturity and review are unassessed. Acceptance remains with the reviewer.

## Reference choice and overlap

Select **triethyl phosphate (TEP) from ethanol and phosphorus oxychloride**. Both ketene units buy this particular cracking catalyst. The respective `process.yaml` files under `chemistry.inputs` specify 1.6 g/kg in `acetic-anhydride-1` and 2.8 g/kg in `acetylacetone-1`. Neither establishes a merchant plant capacity or purchase specification.

The coverage register (`coverage.yaml`) covers the upstream reagent through `phosphorus-oxychloride-1`. No dedicated TEP producer was found there or in the process manifests. Keep flame retardants (#997) and plastic additives (#1210) as application cross-references. The supplied issue identifies #1138 as related but its boundary remains unverified. No child proposed.

The global Tier 0 activity `triethyl-phosphate-from-pocl3-ethanol` in `lci/open/chemicals-feeds-w7.yaml` links that supplier and `ethanol-1`, correcting ethanol for content. It counts theoretical reactants and ASSUMED electricity and steam. It omits yield losses, actual HCl removal and treatment, acid credit, infrastructure and transport. Retain it for screening pending better separation and recovery data.

## Route comparison

These are calculated reaction identities from the route descriptions in #1658. Only TEP receives a stream balance. R denotes alkyl and Ar denotes aryl.

| Family and example | Feed and net chemistry | Process distinction and use |
| --- | --- | --- |
| Trialkyl, TEP | POCl₃ + 3 C₂H₅OH → OP(OC₂H₅)₃ + 3 HCl | Strip HCl under vacuum and absorb in water. An acid acceptor would instead generate a salt stream. Cracking catalyst or plasticiser. |
| Tri(chloroalkyl), tris(2-chloroethyl) phosphate | POCl₃ + 3 C₂H₄O → OP(OC₂H₄Cl)₃ | Lewis acid promotes epoxide addition. Chlorine stays in the flame retardant. No stoichiometric HCl. Propylene oxide gives a different grade. |
| Triaryl, triphenyl phosphate | POCl₃ + 3 ArOH → OP(OAr)₃ + 3 HCl | Recover HCl and separate residual phenol for hydraulic fluid or flame retardant grades. Technical cresol or alkylphenol feeds require an isomer specification, including ortho-cresyl limits for cresyl grades. |
| Acid mono-/diesters, alcohol ethoxylate phosphates | P₂O₅ or polyphosphoric acid plus alcohol ethoxylates | Chain distribution, hydration and ester ratio preclude a unique equation. No chloride by-product. Control residual acidity or neutralise for emulsifiers. |

Keep the branched octyl dialkyl acid extractant separate. Precursor hydrolysis and acid purity govern that separation. Alcohol recovery and vacuum systems may transfer across grades. The chloride scrubber load does not transfer to epoxide addition.

## Proposed gate and basis

ASSUMED global generic location and dry liquid feeds on a pure-component basis. Delivered water and impurity limits remain open. Capacity and annual operating hours are open. Use one tonne of contained TEP in purified liquid product. Example 2 of [GB2383795A](https://patents.google.com/patent/GB2383795A/en) demonstrates above 99 wt% TEP. Adopt that as an ASSUMED screening grade pending customer limits on water, acidity and chloride.

Include feed conditioning, cooled stirred vessels under vacuum with reflux, volatile removal in a degassing column and final ester distillation. Scrub residual gas with water and combine scrub liquor with volatile condensate for ethanol recovery and aqueous hydrochloric acid withdrawal. Include drying before ethanol reuse, purge, heavy ends, vent control and effluent collection. Exclude reagent manufacture, transport, downstream use and offsite disposal. Carry acid without credit until quality and outlet are known.

## Calculated balance per tonne of contained TEP

Use the Tier 0 activity's molecular masses in kg/kmol for POCl₃, ethanol, TEP and HCl respectively (153.323, 46.069, 182.156, 36.458). For the nonideal case use GB2383795A Example 2, which charges 307 g/h POCl₃ and 598 g/h ethanol. Its reported molar rates give r = 13/2 = 6.5 mol ethanol per mol POCl₃, or (6.5/3 − 1) × 100 = 116.67% excess. Isolated yield Y is 0.963 on POCl₃. The ideal comparison sets r = 3 and Y = 1.

ASSUMED complete esterification with all yield loss as TEP in residues, complete HCl capture and quantitative recovery of excess ethanol (zero ethanol loss). These simplifications close the balance. GB2383795A Example 1 reports a different outcome. The purification residue contained 67 wt% diethyl phosphate, and ethanol losses averaged about 2.3 wt% of the ethanol added. Neither figure establishes the corresponding loss rate for Example 2. Show gross charge and dry recovered ethanol separately. At steady state subtract the recovered amount from both sides for net purchases. ASSUMED all net water leaves in acid at the example's 18 wt% HCl in both cases.

| Calculated stream or quantity | Ideal | Example-based |
| --- | ---: | ---: |
| n = 1000/(182.156 Y), kmol POCl₃ | 5.48980 | 5.70073 |
| In, POCl₃ = 153.323 n, kg | 841.71 | 874.05 |
| In, ethanol = 46.069 r n, kg | 758.73 | 1707.07 |
| In, water = 109.374 n × 0.82/0.18, kg | 2735.34 | 2840.44 |
| Out, contained TEP, kg | 1000.00 | 1000.00 |
| Out, TEP loss = 182.156 n − 1000, kg | 0.00 | 38.42 |
| Out, ethanol = 46.069 (r − 3) n, kg | 0.00 | 919.19 |
| Out, acid solution = 3 × 36.458 n/0.18, kg | 3335.79 | 3463.95 |

Calculated checks using unrounded flows, with water cancelling on both sides:

- Total dry input = n(153.323 + 46.069 r) = n[182.156 + 46.069(r − 3) + 109.374] dry output. Wet totals each way are 4335.79 and 5421.57 kg respectively, rounded independently.
- P in = n = (product + lost TEP)/182.156 out, giving 5.48980 and 5.70073 kmol P.
- Cl in = 3n = acid mass × 0.18/36.458 out, giving 16.46940 and 17.10218 kmol Cl.
- Each relative residual is zero before rounding, within 0.1%. Closure tests bookkeeping only.

## Hazards and evidence limits

Open sources below were read in the indicated sections. Use factual observations and original calculations only for each. No licence to republish source material assumed.

- [GB2383795A](https://patents.google.com/patent/GB2383795A/en), process description and Examples 1 and 2, open patent text. The ethanol overhead contains 10 wt% water. Direct return would violate the dry-feed assumption. Example 2 benchmarks yield and assay only at its reported scale.
- [NIOSH Pocket Guide, phosphorus oxychloride](https://www.cdc.gov/niosh/npg/npgd0508.html), incompatibilities and symptoms. Water forms hydrochloric and phosphoric acids. Isolate dry storage from wet scrubber backflow and assess accidental hydrolysis loads.
- [NIOSH Pocket Guide, hydrogen chloride](https://www.cdc.gov/niosh/npg/npgd0332.html), incompatibilities and symptoms. Gas exposure can injure airways and acid can burn eyes and skin. Verify containment, absorber cooling and corrosion resistance for wet service.
- [Environment and Climate Change Canada and Health Canada, draft screening assessment, Flame Retardants Group](https://www.canada.ca/en/environment-climate-change/services/evaluating-existing-substances/draft-screening-assessment-flame-retardants-group.html), synopsis and §3.7.2. TEP appears on Canada's Domestic Substances List. The November 2021 draft identified liver effects as the critical health effect for TEP and found that exposure margins for prolonged skin contact with TEP-containing foam may be inadequate. It proposed that TEP poses a danger to human life or health under paragraph 64(c) of the Canadian Environmental Protection Act (CEPA) and meets the persistence criterion but falls short of the bioaccumulation criterion. High doses can also depress the central nervous system. The final assessment remains open according to [Canada's group update](https://www.canada.ca/en/health-canada/services/chemical-substances/fact-sheets/chemicals-glance/flame-retardants-group.html). A draft assessment and inventory listing do not establish use approval. Confirm current local classification and discharge obligations once geography is selected.

[Ullmann’s, Phosphorus Compounds, Organic](https://doi.org/10.1002/14356007.a19_545.pub2), pub2, §10, pp. 36–39 as cited in #1658. Issue author reports reading the production sections. Pagination and licensed text were not independently checked. Route pointer only, no data or content reused.

## Gaps and next decision

The weakest estimates are zero ethanol loss, the allocation of missing phosphorus and the Tier 0 utility assumptions. Under Example 2 conditions, what fraction of feed phosphorus leaves as diethyl phosphate or other partial esters? How much material is lost to hydrolysis or ethyl chloride formation? Can the acid meet an outlet specification after organics removal?

For later simulation collect feed assays and rates, liquid reactor temperature, pressure, residence time, kinetic data, per-pass and overall conversion and selectivity, side reactions and confirmation of catalyst requirements and life if applicable. Measure column splits, recycle water, purge and waste composition. Test electrolyte NRTL against ethanol–water–HCl VLE and ester–water LLE data. Obtain reaction heat, steam, cooling, vacuum power and fuel per tonne, corrosion data and relief and vent loads.

**One next deliverable after reviewer acceptance** is a TEP block flow diagram showing the dry recycle, water boundary, acid outlet and waste streams. No automatic progression to 3D.
