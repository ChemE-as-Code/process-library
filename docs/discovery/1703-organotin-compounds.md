# Organotin compounds — methyltin PVC stabiliser

[Issue #1703](https://github.com/ChemE-as-Code/process-library/issues/1703) · #306 / #174 · P3 discovery, pending review. No process ID or assessed calculation maturity.

## Product and scope

Use [Bisley Tin Stabilizer 19%, product information p. 1](https://bisleyinternational.com/wp-content/uploads/2021/09/Tin-Stabilizer-19-TDS.pdf) as the commercial comparator. A clear liquid methyltin mercaptide has both a PVC market and a public mixed-chloride finishing example. The **ASSUMED** dry surrogate below contains 29.0 mass % monomethyltin tris(2-ethylhexyl thioglycolate) and 71.0% dimethyltin bis(2-ethylhexyl thioglycolate), giving 19.80% Sn. This is a calculation target. The supplier's actual blend and release tolerances remain unknown.

[Galata's manufacturer catalogue](https://www.galatachemicals.com/products/organotin-stabilizers/) confirms commercial offerings of methyl, butyl and octyl mercaptides and carboxylates. Operating sites, volumes and routes by family remain unverified. Keep butyl and octyl chlorides, hydrolysed oxides, maleates and dibutyltin dilaurate curing catalyst as separate variants. Exclude aryl, ester-tin, hydride and triorganotin biocide lines.

No dedicated organotin route surfaced in coverage.yaml or local discovery notes. The issue index available here is partial. Keep primary metal (#801), refining and inorganic chlorides (#1259) upstream and formulation (#1390) downstream. No children proposed.

## Route evidence and selection

[Ullmann, Tin, Tin Alloys, and Tin Compounds](https://doi.org/10.1002/14356007.a27_049), original edition, §10.2 pp. 28–29 and §11 pp. 29–32 including §11.5, was read by the issue author. Only the issue summary was available for this brief. Use as a route index only. Public patent passages below were reviewed in HTML (machine translations for Japan and China). Locators refer to examples and rendered text lines where print columns were unavailable. Use factual benchmarks only, with no transfer of proprietary figures or data.

- Alkylating SnCl₄ with MeMgCl gives the ideal Me₄Sn plus MgCl₂ salt stream. Aluminium and sodium reagents change the residue train. Kocheshkov redistribution then exchanges methyl and chloride groups, e.g. Me₄Sn + SnCl₄ → 2 Me₂SnCl₂. Distinguish this exchange from initial alkylation. No verified methylation window, yield or distribution here. Defer this route because it adds dry reagent supply, solvent recovery and salt separation.
- Select direct metal synthesis for the dimethyl intermediate. [JP3849837B2, example 1, ¶0019, lines 177–180](https://patents.google.com/patent/JP3849837B2/en) reports stirred tin and chloromethane in THF with triphenylphosphine at 0.01 mol/mol Sn, 165 °C and 3.7 MPa for 8 h. Hot filtration and cooling crystallisation from xylene gave a reported 94.5% purification yield. This does not establish reactor selectivity. Onium catalysis remains an alternative.
- Adjust the dimethyl pool with dry SnCl₄. [US4269782A, description lines 231–234 and ratio table lines 327–337](https://patents.google.com/patent/US4269782A/en) describes autogenous pressure, preferably above 170 °C up to about 250 °C. The ratio table is poorly rendered in HTML. No isolated yield or measured selectivity adopted. Use the independent atom balance below for dosing and verify speciation before release.
- [CN102250136A, embodiment 5, lines 237–241](https://patents.google.com/patent/CN102250136A/en) starts with 25:75 mono/di chlorides by mass. Aqueous ammonia treatment at 50 °C for 5 h reaches pH 7. Isooctyl thioglycolate addition and reaction at 70 °C for 4.5 h precede settling, washing the lower phase, filtration and vacuum drying. Reported yield is 97.8% with 19.6% Sn. Verify ester isomer and vacuum units. The translated negative gauge pressure appears physically impossible. The chloride ratio is a feed specification, not measured reactor selectivity.

## Screening balance

**ASSUMED** Rotterdam industrial site, 1,000 t/y in 1 t packed batches across parallel vessels, purely for normalisation. All following quantities are **ASSUMED** or derived from ideal stoichiometry. Pure feeds, complete conversion and recovery, zero residual metal, zero tri species and no solvent or catalyst losses give a lower bound on purchases. Patent yields have different denominators and are excluded.

Let Me = CH₃ and HL = C₁₀H₂₀O₂S (liquid ester). Net reactions per batch in kmol:

- 1.473321 Sn(s) + 2.946643 MeCl (liquefied feed) → 1.473321 Me₂SnCl₂.
- 0.194946 Me₂SnCl₂ + 0.194946 SnCl₄(l) → 0.389892 MeSnCl₃. Retain 1.278375 kmol dimethyl chloride. This gives 93.611 kg mono and 280.833 kg di.
- For n = 1 or 2, MeₙSnCl₄₋ₙ + (4−n)(HL + NH₃) → MeₙSnL₄₋ₙ + (4−n)NH₄Cl. Water cancels across hydrolysis and ligation.

| Net stream | In, kg | Out, kg |
|---|---:|---:|
| Tin metal | 174.898 | |
| Chloromethane | 148.761 | |
| Tin tetrachloride | 50.785 | |
| Thioglycolate ester | 761.413 | |
| Aqueous ammonia as NH₃ | 63.465 | |
| Packed liquid | | 1000.000 |
| Brine as dry NH₄Cl | | 199.323 |

Total on either side is 1199.323 kg before row rounding. Reproduction basis in kg/kmol for Sn, C, H, Cl, S, O and N respectively is 118.71, 12.011, 1.008, 35.45, 32.06, 15.999 and 14.007. For a = mono and b = di product kmol, set x = 3a + 2b and y = a + 2b. Both sides contain Sn a+b, C y+10x, H 3y+23x, Cl x, S x, O 2x and N x kmol atoms. All 198.04 kg Sn enters product and all chloride enters brine in this limit.

## Interfaces and review gate

Recover excess gas to closed storage and segregate THF and xylene for distillation and reuse. Keep mother liquor purge and tin-bearing solids for recovery assessment. Separate dry chloride processing from aqueous finishing. Condense dryer vapours, scrub vents, collect wash water and brine for tin removal and licensed disposal pending analysis. Gross water, solvent inventories and purge rates remain open. Test closed drum filling with secondary containment and verify transport classification before shipment.

- `chloromethane-1` supplies the methyl feed. `chlor-alkali-1` and `hydrogen-chloride-1` are possible upstream chlorine and HCl interfaces. Neither HCl nor caustic is a net finishing feed here. Tin metal and anhydrous SnCl₄ remain supply gaps.
- [Thioglycolic acid #1651](1651-thioglycolic-acid.md) plus `2-ethylhexanol-1` needs a separate esterification and water removal step. `methanethiol-1` cannot supply that ligand directly. Lauric acid from fatty acid splitting and fractionation belongs to the dilaurate variant. Methylchlorosilane synthesis is unrelated.
- Compounding after `pvc-1` consumes this grade. Polyurethane formulation using outputs of `polyester-polyols-1` and `mdi-1` could consume a catalyst variant. No direct demand assigned to those production units.

[Biosynth FM41126 SDS §§1–2](https://www.biosynth.com/Files/MSDS/FM/41/MSDS_FM41126_5000_EN.pdf) flags suspected reproductive toxicity for a comparable blend. Require exposure review for sampling and maintenance, pressure relief and ignition review for chloromethane and ethers, and corrosion testing for wet chlorides. [ECHA REACH Annex XVII entry 20](https://echa.europa.eu/documents/10162/0979d035-4a80-0a4e-ddcc-03d31d5467d6) restricts specified antifouling uses and separately addresses trisubstituted, dibutyltin and dioctyltin compounds. Check article category, impurities and destination before sale. No food-contact clearance inferred.

Next deliverable after review is a batch BFD with sampled tin splits. Prioritise actual mono/di/tri assays, residual metal and brine tin over capacity refinement. Obtain catalyst lifetime, kinetics, calorimetry, phase splits and cycle times. Validate solvent VLE and electrolyte LLE against measurements before estimating steam, cooling, vacuum and power. No balanced PFD or 3D release.
