# Intense sweeteners — acesulfame K as the reference case

[Issue #1535](https://github.com/ChemE-as-Code/process-library/issues/1535) ·
Unreviewed discovery brief. Calculation maturity unassessed. No operating recipe,
plant design, inventory or engineering sign-off. The class issue stays open for the
other five product lines; nothing here commits a process ID, a `coverage.yaml` entry
or a chemicals registry entry.

## Selection

Select **acesulfame K (E 950) from sulfamic acid, triethylamine, diketene and sulfur
trioxide, neutralised with potassium hydroxide**. Reasons:

- The whole route is published in one open patent family with worked examples that
  give yields per step and a quantified plant stream set, so a screening balance can
  be calculated rather than assumed [1, 3].
- Four feeds already have library entries or briefs: triethylamine (`ethylamines-1`,
  Tier 2, a co-product at 99.9 wt%, #1434), diketene (`diketene-1`, brief for methyl
  acetoacetate via captive diketene, #1489), potassium hydroxide
  (`potassium-hydroxide-1`, brief, #1575) and sulfuric acid / oleum
  (`sulfuric-acid-1`, `oleum-1`, the SO₃ source).
- The product specification is a published regulation with numerical limits [2], so
  the product gate can be frozen without a vendor datasheet.
- The sequence is short (three reaction steps, one solvent, one salt by-product), and
  the dominant burden — a large sulfuric acid excess — is quantifiable from the
  patent examples, which is what a first dataset needs to show.

Saccharin was the alternative. It is kept as a variant: its ortho sulfonyl chloride
is the by-product of `p-toluenesulfonyl-chloride-1`, but that folder's own decision
record puts an ortho-isomer recovery outside its concept, so a saccharin case would
have to source its own chlorosulfonation step. Sugar alcohols and nutritive sugars
(#702–#708, #729, #730, #1160) stay out of scope.

## Boundary and basis for the selected case

| Item | Decision or gap |
| --- | --- |
| Functional unit | **Choice** — 1 t of contained acesulfame K (C₄H₄KNO₄S) at the dried product gate. |
| Product grade | **Choice** — food additive E 950. Regulation (EU) No 231/2012 sets the assay at not less than 99 % of C₄H₄KNO₄S on the anhydrous basis, loss on drying at not more than 1 % (105 °C, 2 h), fluoride at not more than 3 mg/kg, and lead and mercury at not more than 1 mg/kg each, with a pass/fail test for UV-active organic impurities at the 20 mg/kg level [2]. **OPEN** — particle size, bulk density, packaging. |
| Acetoacetamide limit | **Reference point** — a later patent sets its own target below 33 wppm, preferably below 10 wppm, acetoacetamide in the finished product and ties it to evaporation temperature and residence time [4]. Not a regulatory limit. **OPEN** — whether the design must meet it. |
| Purchased feeds | **Choice** — sulfamic acid, triethylamine, diketene, liquid SO₃ or oleum, dichloromethane make-up, potassium hydroxide solution, demineralised water. **ASSUMED** — the potassium hydroxide solution enters the neutralisation at 10 wt%: Comparison Example 1 of [3] uses a solution of approximately 10 % strength without stating the basis, read here as mass per cent. The balance below counts KOH on a 100 % basis and does not depend on it. **OPEN** — assays, states and delivery conditions for all of them. |
| Feed links | **OPEN** — diketene is a purchased feed until `diketene-1` becomes a process rather than a brief; SO₃ could come from `oleum-1`, KOH from `potassium-hydroxide-1` (a brief; its proposed 50 wt% product would be diluted). Triethylamine can be linked to `ethylamines-1` (dataset product `product:TEAP`), as `tris-1` and `neopentyl-glycol-1` already do. Sulfamic acid (#1247) has no library source. |
| Scale and location | **ASSUMED** for arithmetic only — 5 000 t/a of contained acesulfame K, 8 000 h/a, EU site. **OPEN** — real capacity, campaign or continuous operation, geography, energy mix. |
| Inside | **Choice** — sulfamate preparation, acetoacetylation, SO₃ ring closure, hydrolysis and phase separation, sweetener-acid extraction, neutralisation, evaporation, crystallisation, filtration, drying, solvent recovery column, and the hand-over of the spent acid and the aqueous effluent at the treatment interface. |
| Outside | **Choice** — diketene and SO₃ manufacture, KOH electrolysis, off-site acid re-use or neutralisation, effluent treatment, formulation and blending with other sweeteners. |

## Route survey — the six product lines

**Acesulfame K (selected).** Sulfamic acid is neutralised with triethylamine in
dichloromethane and acetoacetylated with diketene to the triethylammonium
acetoacetamide-N-sulfonate; SO₃ in dichloromethane closes the ring to acesulfame-H;
water hydrolyses the excess SO₃ and splits the batch into an organic and a sulfuric
acid phase; the sweetener acid is extracted and neutralised with potassium hydroxide,
then concentrated and crystallised [1, 3]. Diketene, SO₃ and dichloromethane set the
safety and solvent boundary. A sulfuryl fluoride route from acetoacetamide exists but
gave 36–48 % in its own examples and needs SO₂F₂ [5]; it is not a candidate here.

**Aspartame.** N-protected (preferably N-formyl) L-aspartic anhydride is coupled with
L-phenylalanine, the protecting group is removed by acid hydrolysis, and the α-ester
is formed and isolated; in one example 0.4 mol of α-L-aspartyl-L-phenylalanine in
methanol and 9 N hydrochloric acid, worked up by precipitation, redissolution at
40 °C and pH adjustment to 4.2 with 50 % sodium hydroxide, gave 51.8 g of aspartame,
a 44 % yield on the dipeptide at above 95 % purity [6, Example 1]. Both amino acid
feeds are chiral and both are used as the L-enantiomer, so the case needs an
enantiopure source of each. L-Aspartic acid has a brief (#1610); L-phenylalanine has
no library process, so this case waits on both feeds. An
enzymatic thermolysin coupling is a further variant, not sourced here.

**Sucralose.** Sucrose is selectively protected as a 6-ester, chlorinated in a
tertiary amide solvent (typically DMF) to the 6-ester of the trichloro-trideoxy
galactosucrose, quenched and neutralised, the amide removed, then deacylated at about
pH 11 and the sucralose recovered by extraction and crystallisation [7, summary of
the invention]. The route carries a chlorinated-organic by-product spectrum, a
tertiary amide recovery and a chlorinating-agent choice that the patent leaves open;
it is the largest separation problem of the six.

**Saccharin.** Two routes. Remsen–Fahlberg chlorosulfonates toluene, amidates the
ortho sulfonyl chloride and oxidises the methyl group; the ortho isomer is the
by-product of the para chlorosulfonation already modelled in
`p-toluenesulfonyl-chloride-1`. Maumee starts from anthranilic acid or its methyl
ester, by diazotisation, reaction with sulfur dioxide, chlorination and amidation; in
one example a 1:3 slurry of the methyl ester of 2,2'-dicarboxydiphenyl disulfide in
water was chlorinated below 40 °C to the ortho sulfonyl chloride ester [8,
Example 1]. Kept as the first alternative if the acesulfame feed chain stalls.

**Cyclamate.** Cyclohexylamine is sulphonated — with sulfamic acid, SO₃ or a
sulfamoyl reagent — to cyclohexylsulfamic acid and neutralised to the sodium or
calcium salt [9, process claims]. The shortest route of the six, but the product is
not authorised in every market. The cyclohexylamine feed exists in the library
(`cyclohexylamine-1`, #1438).

**Steviol glycosides.** Stevia leaves are extracted with water, the extract is
concentrated, the concentrate is extracted with a C₁–C₃ alcohol (methanol preferred)
and the solvent is removed to a syrup, which is then purified; one example took the
concentrate twice with 400 ml of methanol and gave 45 g of syrup before
chromatographic separation [10, the isolation description and Example 1]. An
agricultural feed with a leaf composition we cannot fix from an open source, and a
purification train (ion exchange, adsorption, antisolvent precipitation) whose splits
are the whole design. Needs core's `column:` steps (core#450) and antisolvent
crystallisation (core#458).

## Calculated screening balance for acesulfame K

Molar masses from `chemicals/chemicals.yaml` where an entry exists: diketene 84.074,
sulfur trioxide 80.057, potassium hydroxide 56.105, triethylamine 101.193, sulfuric
acid 98.072, dichloromethane 84.927, water 18.015, potassium sulfate 174.252 g/mol.
Sulfamic acid (H₃NO₃S, 97.088), acesulfame-H (C₄H₅NO₄S, 163.147), triethylammonium
acetoacetamide-N-sulfonate (C₁₀H₂₂N₂O₅S, 282.355), triethylammonium hydrogen sulfate
(C₆H₁₆NO₄S, 199.265) and acesulfame K (C₄H₄KNO₄S, 201.237) have no registry entry
yet; the values above are summed from the IUPAC 2021 abridged standard atomic weights
applied to the formula, the same derivation the registry uses. 201.237 g/mol agrees
with the 201,24 of the regulation [2]; 282.355 g/mol agrees with the patent's own
"28.1 g (0.1 mol)" of the triethylammonium salt [1, Example B-11].

Balanced steps, written out here:

1. H₃NO₃S + N(C₂H₅)₃ → [HN(C₂H₅)₃][H₂NSO₃]  (97.088 + 101.193 = 198.281)
2. [HN(C₂H₅)₃][H₂NSO₃] + C₄H₄O₂ → C₁₀H₂₂N₂O₅S  (198.281 + 84.074 = 282.355, no
   by-product: diketene adds)
3. C₁₀H₂₂N₂O₅S + SO₃ → C₄H₅NO₄S + [HN(C₂H₅)₃][HSO₄]  (282.355 + 80.057 = 163.147 +
   199.265 = 362.412; the ring closure expels one water, which the SO₃ takes up as
   sulfuric acid and which then binds the liberated amine)
4. excess SO₃ + H₂O → H₂SO₄ on the quench  (80.057 + 18.015 = 98.072)
5. C₄H₅NO₄S + KOH → C₄H₄KNO₄S + H₂O  (163.147 + 56.105 = 201.237 + 18.015 = 219.252)

Basis 1 t of contained acesulfame K = 1000/201.237 = 4.9693 kmol. Step yields taken
from [1]: step (a) 90–100 % of theory on the sulfamate, 95.7–99 % in its own
triethylammonium example; step (b) 85–91 %, with 91 % the best of the examples that
stage the SO₃ at −25 °C and 90 % for the example that carries the solution straight
through; step (c) "virtually 100 %". **ASSUMED** for this calculation: 0.96 for
step (a) (mid-range of its example), 0.91 for step (b), 1.00 for step (c) — overall
0.874. Reagent excesses **as used in the patent examples**: diketene 4 mol% over the
sulfamate, triethylamine 20 mol% over the sulfamic acid [1, Example A-3], SO₃ six-fold
molar over the sulfonate [1, Example B-10; the patent allows up to twenty-fold and
prefers four- to seven-fold].

Salt to cyclisation = 4.9693/0.91 = 5.4607 kmol; sulfamate and sulfamic acid =
5.4607/0.96 = 5.6883 kmol.

| Stream | Calculation | t per t contained acesulfame K |
| --- | --- | ---: |
| Sulfamic acid in | 5.6883 × 97.088 | 0.552 |
| Triethylamine in | 1.20 × 5.6883 × 101.193 | 0.691 |
| Diketene in | 1.04 × 5.6883 × 84.074 | 0.497 |
| Sulfur trioxide in | 6 × 5.4607 × 80.057 | 2.623 |
| Potassium hydroxide in (100 % basis) | 4.9693 × 56.105 | 0.279 |
| Acesulfame K out | Basis | 1.000 |
| Sulfuric acid formed, total | 6 × 5.4607 × 98.072 | 3.213 |
| — of it bound in the amine salt, as H₂SO₄ equivalent | 1.20 × 5.6883 × 98.072 | 0.669 |
| — of it free sulfuric acid | (32.764 − 6.826) × 98.072 | 2.544 |
| Triethylammonium hydrogen sulfate, as salt mass (= 0.669 acid + 0.691 amine) | 1.20 × 5.6883 × 199.265 | 1.360 |
| Quench water consumed by the excess SO₃ | (32.764 − 5.461) × 18.015 | 0.492 |

The SO₃ excess, not the yield, dominates: at six-fold excess the route makes about
3.2 t of sulfuric acid equivalent per t of sweetener: 2.54 t free and 0.67 t bound to
the amine. The bound part leaves as 1.36 t of triethylammonium hydrogen sulfate; that
salt mass includes 0.69 t of triethylamine, so it is not a share of the 3.2 t. All the
triethylamine fed is taken to leave in this salt: it is consumed by the route, not
catalytic, unless it is recovered. **OPEN** — no amine recovery step is described in
any source read here. Cutting the excess to the patent's own lower preference (four-fold)
would cut the acid by about a third; **OPEN** — the yield penalty of doing so.

Cross-check against the quantified plant arrangement of [3, Comparison Example 1 and
Example 3, with the FIG. 1 line numbers]. Its 17.6 kg of product solution at 17 %
is 2.992 kg of acesulfame K per period, against 2.5 kg sulfamic acid, 2.8 kg
triethylamine, 2.2 kg diketene, 11.0 kg SO₃ and a withdrawn acid phase of 26.0 kg
stated as 41 % sulfuric acid, 31 % water and 21 % triethylammonium hydrogen sulfate
with minor acetic acid (a 0.1 kg catalyst charge), acetone, sweetener acid, undefined
organics and dissolved solvent.

The SO₃ ratio of that example follows from its stated masses: 11.0 kg SO₃ is
11.0/80.057 = 0.1374 kmol, and the feed solution carries 6.6 kg of the triethylammonium
acetoacetamide-N-sulfonate, 6.6/282.355 = 0.02337 kmol, which gives 5.88 mol/mol, about
5.9-fold on the sulfonate — the same basis as the six-fold used above. On the sulfamic
acid charged (2.5/97.088 = 0.02575 kmol) the ratio is 5.3, because the sulfonate fed
is 90.8 % of the sulfamic acid on a molar basis.

| Quantity | From [3], t per t of contained acesulfame K | Calculated above |
| --- | ---: | ---: |
| Sulfamic acid | 0.84 | 0.55 |
| Triethylamine | 0.94 | 0.69 |
| Diketene | 0.74 | 0.50 |
| Sulfur trioxide (5.9-fold molar on the sulfonate there, 6-fold here) | 3.68 | 2.62 |
| Free sulfuric acid in the acid phase | 3.56 | 2.54 |
| Triethylammonium hydrogen sulfate, salt mass | 1.82 | 1.36 |
| — H₂SO₄ equivalent of that salt (× 98.072/199.265) | 0.90 | 0.67 |
| Total sulfuric acid equivalent, free and bound | 4.46 | 3.21 |
| Total acid phase withdrawn | 8.69 | not calculated |
| Fresh solvent to the extractor | 10.03 | not calculated |

The acid closes in the example: its SO₃, all taken as sulfuric acid, is 3.68 ×
98.072/80.057 = 4.50 t/t, against 4.46 t/t found in the acid phase.

The example's implied yield is 57.7 % on sulfamic acid, 56.8 % on diketene and 63.6 %
on the sulfonate, well below the step yields of [1]; the two columns therefore bracket the feed figures, and
the honest statement is a range, not a number. The example's 0.3 % potassium sulfate
against 17 % product (0.018 kg/kg) is the carried acid neutralised in the product
loop — it reports to the mother liquor, not to the crystal, and is the reason the
product gate here is the dried solid, not the solution.

Solvent recovery is quantified in [3]: one column, 15–50 theoretical plates
(20–30 preferred; 45 sieve plates with the side draw at plate 30 in its example),
water and low boilers overhead and decanted, pure solvent from an intermediate plate
at 140 ppm water, 40 ppm acetone and under 30 ppm triethylamine, and the
solvent-bearing bottoms returned to the sweetener-acid extraction instead of
incinerated. In that example 99.0 kg of crude solvent gave 66.0 kg of reusable
solvent and 29.7 kg of recycled bottoms per 2.992 kg of product — about 33 kg of
solvent circulation per kg of sweetener, against the up to 100 kg/kg the patent
attributes to the prior art. **OPEN** — dichloromethane losses to vent, to the acid
phase (1 % dissolved there in the example) and to the product, which is what an
emission inventory will need.

## Overlap with the library

| Check | Finding |
| --- | --- |
| `coverage.yaml` | No sweetener entry of any kind. `diketene` is present as an unranked Tier-0 entry (#1489) whose note covers only methyl acetoacetate; `potassium-hydroxide` is Tier 2 with an empty `covered_by`; `oleum` and `sulfuric-acid` are covered. Adding an `acesulfame-k` entry is for the PR that creates the process, not for this brief. |
| `diketene-1` | A brief for methyl acetoacetate via captive diketene. Its decision text already names acesulfame K as a would-be diketene consumer and explicitly gives it no share of that generator. So the reference case buys diketene; a captive link is a later decision and needs the generator to be sized for it. |
| `ethylamines-1` | Tier 2, unreviewed: mono-, di- and triethylamine from ethanol, ammonia and hydrogen (32 kt/a, ASSUMED). Triethylamine is a 99.9 wt% co-product at 0.46 t/h, 3.7 kt/a over 8 000 h/a, allocated by mass. The demand here without amine recovery, 0.691 t/t × 5 000 t/a = 3.5 kt/a, is about 93 % of that. The dataset link holds per kg; one such plant could barely supply this case beside its other consumers. |
| `p-toluenesulfonyl-chloride-1` | Tier 2, salt-modified semi-batch chlorosulfonation of toluene with an HCl vent, drown-out quench, filtration and vacuum drying. Its D-010 keeps ortho-isomer recovery outside the concept and names the dilute waste acid as the route's largest burden — the same burden shape as the acesulfame acid phase. Reuse the unit sequence (semi-batch addition with a vent, quench, filtration, dryer), not any number. |
| `sulfanilic-acid-1` | Tier 2, continuous dry baking and precipitation from sodium sulfanilate. Shares only the "sulfonate salt to a crystalline food/dye-grade solid" work-up pattern. No feed or utility link. |
| `chloroacetic-acid-1` | Tier 2 chlorination of acetic acid. No connection to this route: it supplies neither the acetoacetyl nor the sulfonating reagent. Listed because the issue asked for the check. |
| `chemicals/chemicals.yaml` | `diketene`, `sulfur-trioxide`, `triethylamine`, `potassium-hydroxide`, `dichloromethane`, `sulfuric-acid`, `potassium-sulfate` and `acetic-acid` exist. No entry for sulfamic acid, acesulfame-H or acesulfame K; these would be added with the process. |
| Related issues | #1247 (sulfamic acid) is a missing feed candidate for this class; #1438 (cyclohexylamine, for cyclamate) is covered by `cyclohexylamine-1` and #1434 (ethylamines) by `ethylamines-1`; #872 (non-alcoholic beverages) is the demand side; #838 (pharmaceutical records) is adjacent. Coordinate under #306 and #174. No child issues created. |

## Next deliverable and open items

Prepare a **block flow diagram** for the acesulfame K case after scope review:
sulfamate make-up, acetoacetylation, cooled SO₃ ring closure with staged addition,
quench and phase split, acid-phase extraction, neutralisation, evaporation,
crystallisation, filtration and drying, and the solvent column with its bottoms
recycle. Show the acid phase and the mother liquor as named exports.

Must be sourced before any dataset:

- **OPEN** — an isolated yield on a continuous or pilot basis. Everything above is
  either a stated step-yield range or a single quantified example arrangement.
- **OPEN** — the SO₃ excess actually used industrially, and the trade-off between
  excess, yield and acid load. This is the single largest lever in the balance.
- **OPEN** — the fate of the acid phase. [3] says only that it "can be further
  utilized in another place" after solvent stripping and that dilute acid from the
  extractor (2–20 wt%) returns to hydrolysis. Whether the rest is concentrated,
  sold, or neutralised to a sulfate salt decides the burden and is unresolved.
- **OPEN** — amine recovery. No source read here recovers triethylamine from its
  hydrogen sulfate; without it the amine is a stoichiometric reagent at ~0.7 t/t.
- **OPEN** — crystallisation: the evaporation end point, cooling profile, yield per
  pass, mother-liquor recycle and the acetoacetamide carry-over that [4] ties to
  evaporation temperature and residence time. No crystal size or habit data.
- **OPEN** — reaction heat and the cooling duty of the ring closure, which [3] calls
  rapid and highly exothermic, at its −25 to −35 °C window; refrigeration is likely
  the dominant utility and nothing here quantifies it. Also steam, power and the
  condenser load of the solvent column.
- **OPEN** — property model. Components would span dichloromethane/water VLE and LLE,
  concentrated sulfuric acid with an amine sulfate, and an electrolyte solubility
  model for acesulfame K. No validated property set selected; an electrolyte method
  is expected to be needed and no open solubility data has been located.
- **OPEN** — materials of construction against cold SO₃, chlorinated solvent and
  strong acid; chlorinated-solvent emissions; diketene storage and polymerisation;
  and the food-grade hygiene boundary of the finishing section.

## Source register

1. [US 4 607 100 A, "Process for the preparation of 6-methyl-3,4-dihydro-1,2,3-oxathiazin-4-one 2,2-dioxide and its non-toxic salts" (Hoechst, filed 1985-03-20, issued 1986-08-19)](https://patents.google.com/patent/US4607100A/en).
   Full text read on Google Patents. Used: step descriptions (a)–(c) and their stated
   yield ranges, the solvent and catalyst lists, the SO₃ excess range, the temperature
   windows, Example A-3 (triethylammonium salt, reagent ratios) and Examples B-8 to
   B-12 (yields on the sulfonate). Facts and the author's own reading only; no text,
   table or drawing reproduced. Expired, but the text is a third-party document:
   nothing is copied. US 5 103 046 A is the divisional with the same description.
2. [Commission Regulation (EU) No 231/2012 laying down specifications for food additives, Annex, entry E 950 (OJ L 83, 22.3.2012, p. 261)](https://www.legislation.gov.uk/eur/2012/231/adopted).
   Adopted text read as published (UK-hosted copy of the OJ PDF). Used: the E 950
   chemical formula, molecular weight, assay, loss on drying and impurity limits,
   restated here in the author's own words. EFSA has recommended changes to this
   entry (re-evaluation of E 950); the limits above are the adopted ones.
3. [US 5 744 010 A, "Process for the preparation of the non-toxic salts of 6-methyl-3,4-dihydro-1,2,3-oxathiazin-4-one 2,2-dioxide and arrangement for carrying out this process" (Hoechst, filed 1993-03-16, issued 1998-04-28)](https://patents.google.com/patent/US5744010A/en).
   Full text read on Google Patents. Used: the process and work-up description, the
   solvent column specification, the approximate potassium hydroxide strength, and the
   quantified streams of Comparison Example 1
   and of the invention example that reuses the column bottoms. The per-tonne figures
   in the table above are the author's own arithmetic on those stated masses.
4. [US 10 233 163 B2, "Acesulfame potassium compositions and processes for producing same" (Celanese, 2019)](https://patents.google.com/patent/US10233163B2/en).
   Read in part (summary and definitions; the examples were not read in full). Used
   only: the stated acetoacetamide limits and the evaporation temperature, residence
   time and pH windows. No example values taken. Other members of the same family
   (e.g. US 10 029 999, US 10 590 095) were opened but nothing is taken from them.
5. [US 4 625 024 A, "Process for the preparation of 6-methyl-3,4-dihydro-1,2,3-oxathiazin-4-one 2,2-dioxide and its non-toxic salts" (Hoechst, 1986)](https://patents.google.com/patent/US4625024A/en).
   Examples read. Cited only to rule the sulfuryl fluoride route out: its own best
   example is 48 % of theory on acetoacetamide.
6. [US 4 173 562 A, "Process for the preparation of α-L-aspartyl-L-phenylalanine methyl ester" (Monsanto, filed 1978-03-31, issued 1979-11-06)](https://patents.google.com/patent/US4173562A/en).
   Description and Example 1 read. Aspartame variant only.
7. [US 5 498 709 A, "Production of sucralose without intermediate isolation of crystalline sucralose-6-ester" (McNeil-PPC, filed 1995-05-24, issued 1996-03-12)](https://patents.google.com/patent/US5498709A/en).
   Summary of the invention read. Sucralose variant; qualitative route only, no
   numbers taken.
8. [US 2 667 503 A, "Method of preparing ortho sulfonyl chloride benzoic acid esters" (Maumee Development Co., filed 1951-07-27, issued 1954-01-26)](https://patents.google.com/patent/US2667503A/en).
   Example 1 read. Saccharin (Maumee) variant only.
9. [US 2 275 125 A, "N-cyclohexyl sulphamic acid and salts" (E. I. du Pont de Nemours, filed 1940-08-04, issued 1942-03-03)](https://patents.google.com/patent/US2275125A/en).
   Scope and process claims read. Cyclamate variant only.
10. [US 4 082 858 A, "Sweetening compound, method of recovery, and use thereof" (Suzuki F. K. International, filed 1976-06-02)](https://patents.google.com/patent/US4082858A/en).
    Isolation description and Example 1 read. Steviol glycoside variant only.
11. [Ullmann's Encyclopedia of Industrial Chemistry, "Sweeteners", DOI 10.1002/14356007.a26_023.pub2](https://doi.org/10.1002/14356007.a26_023.pub2).
    Pointer only, named in #1535 as the source of the route list (production sections
    for acesulfame K §6.1.3, aspartame §6.3.3, cyclamate §6.4.3, saccharin §6.7.3,
    steviol glycosides §6.8.3, sucralose §6.9.3). Licensed; **not read for this
    brief**, and no value, sentence, table or figure from it appears here. Every
    number above comes from [1]–[10] or the library's own files, is calculated from them,
    or is marked ASSUMED.
