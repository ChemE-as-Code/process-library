# Reactive dyes — C.I. Reactive Blue 19

[Issue #1332](https://github.com/ChemE-as-Code/process-library/issues/1332) · P3 · trackers #174 and #306. **Unreviewed.** Discovery priority pending qualification. Maturity is not assessed. No process ID is reserved. Industrial deployment of this route is OPEN.

## Which dye and which gate?

Select **C.I. Reactive Blue 19** (C.I. 61200, CAS 2580-78-1), the disodium sulfate ester C22H16N2Na2O11S3 (nominal 626 kg/kmol). Sigma R8001 [S] establishes a commercial powder with approximately 40–65% dye. The functional unit is **1,000 kg of powder at 50 wt% active disodium ester and 50 wt% NaCl** (ASSUMED target within that range). The assay basis and filler of any particular supplier lot are OPEN. The sulfate ester carries the latent vinyl sulfone functionality. Conversion in the alkaline dyebath and fibre fixation lie beyond the gate [U].

| Chromophore and anchor | Demonstration | Decision |
|---|---|---|
| Anthraquinone with a sulfate ester precursor | [P] laboratory batch, 0.1 mol of each organic reactant, clarified liquor with alternative finishing routes | Select for direct aryl amination using an already sulfated side chain. This avoids an on-site esterification step and adds a copper separation problem. |
| Disazo with two sulfate ester precursors | [Reactive Black 5, brief 1193](1193-dyes-general-survey.md), route decision, bench batch giving 61.1 g of dried powder | Leave this route and its balance in 1193. Plant scale remains OPEN for both cases. |

[863](863-azo-dyes.md) covers Acid Orange 7, [1192](1192-diazo-compounds.md) isolates Fast Red TR diazonium salt and [1498](1498-h-acid.md) makes H acid. None of those products or diazotisation steps enters this batch.

## Reaction and separation

[P] starts with the meta-substituted aniline solution at pH 6.3, disperses bromamine acid and adds sodium phosphates and copper powder. At 90 °C the pH falls to 5.6 and stabilises within the reported 15 min reaction. This laboratory time excludes batch turnaround. Clarification with filter aid precedes either spray drying or KCl precipitation. [P] states that KCl salting out produces the less soluble potassium salt. To retain the disodium product, **ASSUME** salting out with NaCl, followed by filtration, washing, drying and blending with fresh NaCl. [P] does not establish recovery with NaCl. Salt dose, precipitation temperature, cake washing and dryer conditions are OPEN experimentally.

Calculated formal equations from [P] and [S]. For consistent sodium accounting, purchase both organic feeds as anhydrous monosodium salts (ASSUMED). The patent's charged masses and assays are not used as salt specifications. B is sodium bromaminate, A is sodium 3-(2-sulfatoethylsulfonyl)aniline and D is the disodium product.

```text
B + A → D + HBr
C14H7BrNNaO5S + C8H10NNaO6S2 → C22H16N2Na2O11S3 + HBr
HBr + Na2HPO4 → NaBr + NaH2PO4
```

HBr denotes acid equivalents taken up by buffer in the same vessel. The equations describe net substitution and neutralisation. Actual phosphate speciation and the pH trajectory with these salt feeds require testing. [P] reports a maximum sulfate ester yield of 70% on bromamine acid and detects both ester and vinyl dye in the filtrate. **ASSUMED** ester yield is 70% on B, using that yield only as a scenario anchor. Treat the balance as unreacted feeds and neglect vinyl formation and copper oxidation for closure. This overstates recoverable starting material if side reactions occur. HPLC percentages cannot establish isolated ester mass.

## Calculated batch per tonne sold

Use ASSUMED nominal atomic masses (kg/kmol of atoms) H 1, C 12, N 14, O 16, Na 23, P 31, S 32 and Br 80. The calculated net reaction in kg per kmol is 404 + 303 + 142 = 626 + 103 + 120. ASSUME 95% ester recovery through isolation and quantitative drying and blending. Thus equal organic charges are n = 500 / (626 × 0.70 × 0.95) = 1.201086 kmol each. Phosphate and copper ratios scale from [P]. All other doses and splits below are ASSUMED, with calculated masses in kg per functional unit.

| Purchased input | kg | Basis |
|---|---:|---|
| B | 485.24 | 404n |
| A | 363.93 | 303n |
| NaH2PO4 | 172.96 | 1.2n kmol, anhydrous |
| Na2HPO4 | 341.11 | 2n kmol, anhydrous |
| Copper powder | 72.07 | 60n kg |
| Filter aid | 10.00 | ASSUMED dry |
| Process and wash water | 6,000.00 | ASSUMED combined |
| NaCl for precipitation | 1,000.00 | ASSUMED salting agent |
| NaCl for blending | 500.00 | ASSUMED dry standardiser |
| **Total before rounding** | **8,945.30** | |

| Leaving stream | kg | Destination and calculated contents |
|---|---:|---|
| Standardised powder | 1,000.00 | Sale, 500 disodium ester plus 500 blending NaCl |
| Wet clarification residue | 327.64 | Metals treatment, all Cu and aid, 145.57 residual B and 100 water |
| Mother liquor and washings | 7,117.66 | Wastewater treatment, 5,400 water, 109.18 residual A, 26.32 lost disodium ester and 1,582.17 inorganic salts including 1,000 NaCl |
| Dryer vent | 500.00 | Water evaporated from isolated cake, excluding carrier air |
| **Total** | **8,945.30** | No credited co-product or recycle |

Calculated residual before rounding = **0 kg/t** by stoichiometry and complete allocation (rounded input rows give +0.01 kg/t). Dissolved inorganic salt to aqueous treatment = 1,000 NaCl + 103 × 0.70n NaBr + 120 × 1.90n NaH2PO4 + 142 × 1.30n Na2HPO4 = **1,582.17 kg/t** in **7.118 t/t** of liquid. This excludes organic sodium salts and product diluent. Each additional kg of NaCl used for precipitation adds one kg to both loads at fixed recovery and water use.

These ideal splits assume complete displacement of cake salts, no dissolved Cu or phosphate in clarification solids and no dust losses. [P] describes phosphate in residue and partial copper oxidation, so actual metal and phosphorus loads are OPEN. Dryer energy is **OPEN** pending cake moisture, inlet temperature, exhaust humidity and heat losses. Packaging, feed manufacture, waste treatment and textile use are outside the gate.

## Library interfaces

Checked process directories and discovery titles/content against `lci/mappings.yaml` and `lci/open/`. Mapping names identify potential connections only. No background factors enter the balance.

| Interface | Process or discovery coverage | Mapping and open supply gap |
|---|---|---|
| B | `anthraquinone-1` and [850](850-1-aminoanthraquinone.md) stop upstream of sulfonation and bromination | No matched bromaminate mapping or open inventory |
| A | No matching meta ester process or brief. The para isomer in 1193 cannot substitute. | Both mapping and open synthesis missing |
| Phosphate salts | No matching standalone process found | `sodium-dihydrogen-phosphate` and `disodium-hydrogen-phosphate` have open estimates in `chemicals-feeds-c2.yaml` and `chemicals-feeds-w7.yaml` respectively. Hydration and grades OPEN. |
| Acids and caustic, upstream only | `phosphoric-acid-1`, `sulfuric-acid-1`, `chlor-alkali-1` | `phosphoric-acid` and `sodium-hydroxide` link to process datasets, `sulfuric-acid` to an Atlas market. No separate direct charge. Any pH correction is OPEN. |
| NaCl (1,500 kg per tonne for precipitation and blending combined) | [1157](1157-sodium-chloride.md) | `sodium-chloride` uses rock salt in `chemicals-tier0.yaml`. Purification to dye grade OPEN. |
| Cu and filter aid | `copper-sx-ew-1` and [777](777-primary-copper-smelting.md) concern bulk metal | `copper` has an open estimate. Powder preparation and grade-specific filter aid supply OPEN. |

Before a process entry, obtain a representative plant batch sheet and throughput, feed assays and counterions, a calibrated ester/vinyl/by-product analysis, isolated recoveries, copper recycle and purge measurements, salt solubility and wash trials, effluent analyses, cycle and utility logs, dust control data and a release specification covering moisture, strength and residual metals.

## Source register and reuse limits

- **[U]** [Ullmann, Reactive Dyes, pub2](https://doi.org/10.1002/14356007.a22_651.pub2), sections 2–5 via the issue's scope notes only. Used for classification and application boundary. Direct chapter review OPEN. Kirk-Othmer *Dyes, Reactive* is a title lead only, edition and chapter DOI OPEN. No encyclopedia design data used.
- **[P]** [DE4422160A1](https://patents.google.com/patent/DE4422160A1/en), description of conventional synthesis, copper discussion, Synthesebeispiel and residue reuse paragraph. Experimental facts only. No inference of commercial operation or patent clearance.
- **[S]** [Sigma R8001](https://www.sigmaaldrich.com/PW/en/product/sigma/r8001), About This Item and Properties, form and composition. Product identity and approximate assay range only. No attribution of the patent route to this supplier.

Linked library briefs supply the comparison and scope checks. Equations and scenario calculations are original. No third-party prose, tables, figures or licensed inventory values are reused.
