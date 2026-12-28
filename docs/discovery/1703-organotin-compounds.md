# Organotin compounds — methyltin PVC stabiliser

[Issue #1703](https://github.com/ChemE-as-Code/process-library/issues/1703) · #306 / #174 · P3 discovery, pending review. No process ID or assessed calculation maturity.

## Product and scope

Use [Bisley Tin Stabilizer 19%, product information p. 1](https://bisleyinternational.com/wp-content/uploads/2021/09/Tin-Stabilizer-19-TDS.pdf) as the commercial comparator. The clear liquid grade specifies 18.7–19.7 mass % Sn, 11.5–12.5 mass % S, density 1.160–1.190 g/cm³ and acid value < 4.0 mg KOH/g. The **ASSUMED** dry surrogate contains 40.0 mass % monomethyltin tris(2-ethylhexyl thioglycolate) and 60.0% dimethyltin bis(2-ethylhexyl thioglycolate). This targets the tin midpoint and gives 19.21% Sn and 12.10% S. Measure density and acid value separately. The supplier's actual blend remains unknown.

[Galata's manufacturer catalogue](https://www.galatachemicals.com/products/organotin-stabilizers/) confirms commercial offerings of methyl, butyl and octyl mercaptides and carboxylates. Operating sites, volumes and routes by family remain unverified. Keep butyl and octyl chlorides, hydrolysed oxides, maleates and dibutyltin dilaurate curing catalyst as separate variants. Exclude aryl, ester-tin, hydride and triorganotin biocide lines.

No dedicated organotin route surfaced in coverage.yaml or local discovery notes. The issue index available here is partial. Keep primary metal (#801), refining and inorganic chlorides (#1259) upstream and formulation (#1390) downstream. No children proposed.

## Route evidence and selection

[Ullmann, Tin, Tin Alloys, and Tin Compounds](https://doi.org/10.1002/14356007.a27_049), original edition, §10.2 pp. 28–29 and §11 pp. 29–32 including §11.5, was read by the issue author. Only the issue summary was available for this brief. Use as a route index only. Public patent passages below were reviewed in HTML and the US patent PDF (machine translations for Japan and China). Locators refer to examples and rendered text lines where print columns were unavailable. Use factual benchmarks only, with no transfer of proprietary figures or data.

- Alkylating SnCl₄ with MeMgCl gives the ideal Me₄Sn plus MgCl₂ salt stream. Aluminium and sodium reagents change the residue train. Kocheshkov redistribution then exchanges methyl and chloride groups, e.g. Me₄Sn + SnCl₄ → 2 Me₂SnCl₂. Distinguish this exchange from initial alkylation. No verified methylation window, yield or distribution here. Defer this route because it adds dry reagent supply, solvent recovery and salt separation.
- Select direct metal synthesis for the dimethyl intermediate. [JP3849837B2, example 1, ¶0019, lines 177–180](https://patents.google.com/patent/JP3849837B2/en) reports stirred tin and chloromethane in THF with triphenylphosphine at 0.01 mol/mol Sn, 165 °C and 3.7 MPa for 8 h. The 1,600 g Sn charge corresponds to 2,960.9 g theoretical Me₂SnCl₂. Crude mass (2,946.5 g) is 99.5% of theoretical. Hot filtration and cooling crystallisation from xylene gave 2,799.2 g, or 95.0% recovery on crude and 94.5% overall yield on charged tin. Crude mass alone cannot establish conversion or selectivity. Onium catalysis remains an alternative.
- Adjust the dimethyl pool with dry SnCl₄. [US4269782A, PDF col. 3 lines 12–48](https://patentimages.storage.googleapis.com/4c/b4/fc/376371eda70488/US4269782.pdf#page=3) describes autogenous pressure, preferably above 170 °C up to about 250 °C, and typically about 90% or more SnCl₄ conversion. Use the measured distributions below as selectivity benchmarks. The examples give no isolated yields.
- [CN102250136A, embodiment 5, lines 237–241](https://patents.google.com/patent/CN102250136A/en) starts with 25:75 mono/di chlorides by mass. Aqueous ammonia treatment at 50 °C for 5 h reaches pH 7. Isooctyl thioglycolate addition and reaction at 70 °C for 4.5 h precede settling, washing the lower phase, filtration and vacuum drying. Reported yield is 97.8% with 19.6% Sn. Verify ester isomer and vacuum units. The translated negative gauge pressure appears physically impossible. The chloride ratio is a feed specification, not measured reactor selectivity.

### Redistribution benchmarks

[US4269782A, PDF col. 6](https://patentimages.storage.googleapis.com/4c/b4/fc/376371eda70488/US4269782.pdf#page=4) reports NMR percentages without specifying a mass or mole basis. For a charge of 3 mol Me₂SnCl₂ and r mol SnCl₄, complete exchange gives 2r mol mono and 3−r mol di chloride.

| Example (lines) | r, mol | °C | psig | h | NMR mono/di, % | Ideal mono, mol % | Ideal mono, mass % |
|---|---:|---:|---:|---:|---:|---:|---:|
| I (10–19) | 1.8 | 220–229 | 57–68 | 3.5 | 73.3/26.7 | 75 | 76.6 |
| II (20–27) | 0.75 | 220–228 | 41–49 | 1 | 46.5/53.5 | 40 | 42.2 |
| III (28–37) | 0.75 | 171–174 | 13–16 | 18 | 40.4/59.6 | 40 | 42.2 |

Example III also reports 0.2% residual SnCl₄ by chemical analysis. At the same charge, II exceeds both ideal mono estimates and III is close to the molar prediction. The batch below requires less mono chloride (33.2 mol %, 35.2 mass %) at a Me₂SnCl₂/SnCl₄ molar ratio of 5.017. Verify the split and residual SnCl₄ by assay before finishing.

## Screening balance

**ASSUMED** Rotterdam industrial site, 1,000 t/y in 1 t packed batches across parallel vessels, purely for normalisation. All following quantities are **ASSUMED** or derived from ideal stoichiometry. Pure feeds, complete conversion and recovery, zero residual metal, zero tri species and no solvent or catalyst losses give a lower bound on purchases. The near-theoretical crude mass in JP Example 1 motivates rounding unreacted tin to zero for this ideal limit only. Measure metal in filter solids before setting a practical allowance. The model assumes full recovery of mother liquor tin and excludes patent yield losses.

Let Me = CH₃ and HL = C₁₀H₂₀O₂S (liquid ester). Net reactions per batch in kmol:

- 1.349187 Sn(s) + 2.698375 MeCl (liquefied feed) → 1.349187 Me₂SnCl₂.
- 0.268924 Me₂SnCl₂ + 0.268924 SnCl₄(l) → 0.537848 MeSnCl₃. Retain 1.080264 kmol dimethyl chloride. This gives 129.135 kg mono and 237.312 kg di.
- For n = 1 or 2, MeₙSnCl₄₋ₙ + (4−n)(HL + NH₃) → MeₙSnL₄₋ₙ + (4−n)NH₄Cl. Water cancels across hydrolysis and ligation.

| Net stream | In, kg | Out, kg |
|---|---:|---:|
| Tin metal | 160.162 | |
| Chloromethane | 136.227 | |
| Tin tetrachloride | 70.057 | |
| Thioglycolate ester | 771.148 | |
| Aqueous ammonia as NH₃ | 64.276 | |
| Packed liquid | | 1000.000 |
| Brine as dry NH₄Cl | | 201.871 |

Total on either side is 1201.871 kg before row rounding. Reproduction basis in kg/kmol for Sn, C, H, Cl, S, O and N respectively is 118.71, 12.011, 1.008, 35.45, 32.06, 15.999 and 14.007. For a = mono and b = di product kmol, set x = 3a + 2b and y = a + 2b. Both sides contain Sn a+b, C y+10x, H 3y+23x, Cl x, S x, O 2x and N x kmol atoms. All 192.086 kg Sn enters product and all chloride enters brine in this limit.

## Interfaces and review gate

Recover excess gas to closed storage and segregate THF and xylene for distillation and reuse. Keep mother liquor purge and tin-bearing solids for recovery assessment. Separate dry chloride processing from aqueous finishing. Condense dryer vapours, scrub vents, collect wash water and brine for tin removal and licensed disposal pending analysis. Gross water, solvent inventories and purge rates remain open. Test closed drum filling with secondary containment and verify transport classification before shipment.

- `chloromethane-1` supplies the methyl feed. `chlor-alkali-1` and `hydrogen-chloride-1` are possible upstream chlorine and HCl interfaces. Neither HCl nor caustic is a net finishing feed here. Tin metal and anhydrous SnCl₄ remain supply gaps.
- [Thioglycolic acid #1651](1651-thioglycolic-acid.md) plus `2-ethylhexanol-1` needs a separate esterification and water removal step. `methanethiol-1` cannot supply that ligand directly. Lauric acid from fatty acid splitting and fractionation belongs to the dilaurate variant. Methylchlorosilane synthesis is unrelated.
- Compounding after `pvc-1` consumes this grade. Polyurethane formulation using outputs of `polyester-polyols-1` and `mdi-1` could consume a catalyst variant. No direct demand assigned to those production units.

[TCI D1338, Safety & Regulations](https://www.tcichemicals.com/US/en/p/D1338) classifies dimethyltin dichloride as toxic by ingestion and skin contact and identifies organ damage from prolonged or repeated exposure. [Thermo Fisher A71156 SDS §2](https://assets.thermofisher.com/DirectWebViewer/private/results.aspx?LANGUAGE=d__EN&PLANT=d__ALF&SKU=ALFAA71156&SUBFORMAT=d__CGV4&page=NewSearch) identifies methyltin trichloride as harmful if swallowed. Use closed chloride transfers and contained sampling. [Combi-Blocks HB-0274 SDS §2](https://combi-blocks.com/msds/HB-0274.pdf) flags suspected developmental toxicity for methyltin mercaptide. Confirm classification against the actual blend SDS.

Require exposure review for sampling and maintenance, pressure relief and ignition review for chloromethane and ethers, and corrosion testing for wet chlorides. [REACH Annex XVII entry 20, paragraphs 1–3](https://eur-lex.europa.eu/eli/reg/2009/552/oj/eng/pdf#page=10) restricts specified antifouling uses. [Regulation (EU) 276/2010, Annex, entry 20 paragraphs 4–6](https://eur-lex.europa.eu/eli/reg/2010/276/oj/eng) separately addresses trisubstituted, dibutyltin and dioctyltin compounds. Check article category, impurities and destination before sale. No food-contact clearance inferred.

Next deliverable after review is a batch BFD with sampled tin splits. Prioritise actual mono/di/tri assays, residual metal and brine tin over capacity refinement. Obtain catalyst lifetime, kinetics, calorimetry, phase splits and cycle times. Validate solvent VLE and electrolyte LLE against measurements before estimating steam, cooling, vacuum and power. No balanced PFD or 3D release.
