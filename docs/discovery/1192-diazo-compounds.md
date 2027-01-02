---
stage: design-brief/v1
issue: 1192
gate: unaccepted
reviewed: false
process_id_reserved: null
process_id: null
family: out-of-taxonomy
family_note: dyes and pigments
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
# Diazo compounds and diazo reactions — Fast Red TR salt

Issue #1192 · P3 · trackers #174 and #306. **Deployment unverified.** Laboratory supplier Sigma-Aldrich lists the isolated product [1]. The manufacturing sequence below combines class-level evidence [2–5] with a proposed material balance. The supplier's production method and industrial throughput are OPEN.

## Product and route choice

Fast Red TR (CAS 89453-69-0) is 4-chloro-2-methylbenzenediazonium chloride hemi(zinc chloride), sold as powder with dye content above 90% [1]. The functional unit is **1 t dry active salt in released powder**. ASSUMED for accounting only, 95 wt% active gives *calculated* 1,052.63 kg powder including 52.63 kg unidentified remainder. The assay method, relation of dye content to mass purity, moisture and formulation are OPEN.

The precursor, 4-chloro-2-methylaniline (4-chloro-o-toluidine, CAS 95-69-2), has been used in azo dye manufacture. NTP reports two producers in China and one in India in 2009 [6]. IARC reports that US commercial production ceased in 1979 [7]. Retain Fast Red TR as a material-balance example because its formula is specified. Industrial selection requires confirmation of current feed supply, exposure controls and market access.

| Candidate | Decision |
| --- | --- |
| Direct aqueous diazotisation followed by zinc chloride double-salt precipitation | Select. The substituents identify one precursor and the commercial formula fixes the zinc equivalent. The weighed powder can leave before coupling. |
| Aromatic sulfonate precipitation [2] | Different counterion and product specification. No matching TR grade established here. |
| Continuous diazotisation feeding dye coupling [5] | The cold solution would be an internal intermediate. The measurable dye output belongs downstream. |

## Factory boundary

| Stage | Purchased or supplied | Transfer or exit |
| --- | --- | --- |
| Cooled stirred batch, controlled nitrite feed | 4-chloro-2-methylaniline, aqueous HCl, sodium nitrite, water and cooling service | Acidic diazonium solution stays inside |
| Residual nitrite check, sulfamic acid quench and clarification | Sulfamic acid | Nitrogen to vent system, clarification residue to waste |
| Zinc complex precipitation and filtration | Zinc chloride, wash water, any salting agent OPEN | Wet cake internal, zinc-bearing filtrate and washes to wastewater treatment |
| Finishing and release | Drying service and formulation inputs OPEN | Powder to customer, removed water and captured dust to recovery or treatment OPEN |

No co-product credit. Feed manufacture, off-site disposal and colour development are excluded. Treatment requirements and sludge mass remain OPEN.

This boundary excludes the coupling and finishing of [Acid Orange 7](863-azo-dyes.md), [Basic Blue 41](897-cationic-dyes.md) and [Disperse Red 1](953-disperse-dyes.md), the [Disperse Yellow 42](1662-nitro-nitroso-dyes.md) route and [HF diazotisation and fluorine substitution](1596-ring-fluorinated-aromatics.md). Reactive dye manufacture (#1332) and the broader dye chain (#1330) remain separate. No downstream chemistry is counted.

## Material screen

*Calculated* on 1,000 / 257.19 = 3.88818 kmol diazonium equivalents [1]. ASSUMED complete conversion and isolation, stoichiometric HCl and zinc chloride, and 1 mol% excess nitrite solely to show quench sensitivity. These are dry chemical equivalents, excluding carrier water. Actual excess, recovery and partitioning are OPEN.

For Ar = 4-chloro-2-methylphenyl, the bookkeeping reactions are

- ArNH₂ + NaNO₂ + 2 HCl → ArN₂Cl + NaCl + 2 H₂O
- 2 ArN₂Cl + ZnCl₂ → (ArN₂)₂ZnCl₄
- NaNO₂ + NH₂SO₃H → N₂ + NaHSO₄ + H₂O

| Stream | kg per functional unit, *calculated* | Basis |
| --- | ---: | --- |
| In, substituted amine | 550.566 | 1 equivalent |
| In, sodium nitrite | 270.967 | 1.01 |
| In, HCl | 283.526 | 2 |
| In, sulfamic acid | 3.775 | 0.01 |
| In, zinc chloride | 264.940 | 0.5 |
| Out, active in powder | 1,000.000 | 1 |
| Out, nitrogen | 1.089 | Quench only |
| Out, mother liquor NaCl | 227.225 | Reaction salt only |
| Out, mother liquor NaHSO₄ | 4.668 | Acid sulfate equivalent before neutralisation |
| Out, mother liquor reaction water | 140.791 | Before evaporation or cake retention |
| Out, additional liquor water | OPEN | Dilution and washes less retained and evaporated water |

The quantified streams give 1,373.774 kg in minus 1,373.773 kg out = **+0.001 kg** (rounding). **Factory residual OPEN** = −52.63 kg on the powder basis before adding unmeasured inputs and subtracting unmeasured exits. Resolve the remainder by cake assay and formulation records, then measure liquor volume, dissolved product, zinc, excess acid, vent losses and drying losses. Do not count neutralised sodium sulfate alongside acid sulfate.

## Heat and safety

[3] reports a general diazotisation enthalpy range of −65 to −150 kJ/mol. Applying that range as an ASSUMED analogue gives *calculated* heat release of 253–583 MJ per functional unit and equal isothermal reaction cooling duty. TR-specific enthalpy, dilution and quench heats, sensible loads, total refrigeration and peak kW are OPEN.

**Feed carcinogenicity.** NTP lists p-chloro-o-toluidine and its hydrochloride as “reasonably anticipated to be human carcinogens” [6]. IARC classifies the free amine as Group 2A (probably carcinogenic to humans) [7]. Residual amine in released powder and amine concentrations in filtrate and wastewater are **OPEN** even though the balance assumes complete conversion. Worker exposure controls and market restrictions, including applicability of REACH Annex XVII, are **Not assessed**.

**Product hazards.** Sigma-Aldrich [1] specifies −20 °C storage for F8764 and reports storage class 4.1A (other explosive hazardous materials) and skin corrosion category 1C. Nitrogen release during possible diazonium decomposition is **OPEN**. Process control temperature, decomposition onset, hold time, dry cake sensitivity, self-reactive classification and 49 CFR transport status are **Not assessed**. Product-specific calorimetry and isolation evidence remain gaps for #427.

## Library crosswalk

- `sodium-nitrite-1` and `hydrogen-chloride-1` are potential feed links pending concentration checks.
- `aniline-1` and `sulfanilic-acid-1` supply different amines. Neither supplies the required substituted toluidine.
- `chloronitrobenzenes-1` lacks the ring methyl group. No precursor conversion is included.
- `2-naphthol-1` is a neighbouring coupling feed outside this gate.

## Source register

Facts and original calculations only. No redistribution rights assumed for supplier, book, journal or encyclopedia material.

1. [Sigma-Aldrich F8764](https://www.sigmaaldrich.com/US/en/product/sigma/f8764), product header, molecular weight, Properties (form, quality, storage temperature) and Safety Information (storage class and hazard classifications). Laboratory-supplier listing.
2. [Textile Printing, revised second edition](https://platform.ict-tex.eu/pluginfile.php/3986/mod_folder/content/0/Textile%20PRINTING.pdf?forcedownload=1#page=173), §5.3.6, printed p. 165, Fast Colour Salt discussion of precipitation alternatives. Book reference only.
3. [Reaction mechanism and thermal hazard assessment of diazotization for 2-aminonaphthalene-1,5-disulfonic acid (2-ANDSA)](https://doi.org/10.48130/emst-0025-0010), p. 1, “Introduction”. General enthalpy range.
4. [Ullmann, Diazo Compounds and Diazo Reactions, pub2](https://doi.org/10.1002/14356007.a08_505.pub2), §3.1.2 pp. 5–7 and ch. 5 pp. 19–20. Batch isolation and effluent scope.
5. [Ullmann, Azo Dyes, 1. General, pub3](https://doi.org/10.1002/14356007.a03_245.pub3), §2.1.1 pp. 5–6 and §2.6.1 pp. 22–23. Batch and continuous alternatives.
6. NTP, *Report on Carcinogens*, 15th ed., [p-Chloro-o-toluidine and Its Hydrochloride](https://ntp.niehs.nih.gov/sites/default/files/ntp/roc/content/profiles/chlorotoluidine.pdf), p. 1, Carcinogenicity, Use and Production.
7. IARC Monographs, vol. 99, 4-Chloro-ortho-toluidine, [Exposure Data](https://www.ncbi.nlm.nih.gov/books/NBK385451/) and [Evaluation](https://www.ncbi.nlm.nih.gov/books/NBK385425/).

Both encyclopedia locators come from the #1192 chapter notes. Full chapters were not independently reviewed and no design values were taken from them.
