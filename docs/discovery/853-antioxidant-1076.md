# Antioxidant 1076 from stearyl alcohol

[Candidate #853](https://github.com/ChemE-as-Code/process-library/issues/853) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · Library priority **P3**

Unreviewed discovery brief. No process ID is reserved. Calculation maturity and review: **not assessed**.

Target **octadecyl 3-(3,5-di-tert-butyl-4-hydroxyphenyl)propionate** (AO 1076),
a hindered phenol sold for polymer stabilisation. Wellnox 1076 [1] provides a
commercial assay benchmark. The patent [2] measures over 98% ester in the
stripped melt. Release testing of the solid, including optical transmission,
remains **OPEN**.

## Route selection

| Candidate | Demonstrated scale and commercial evidence | Verdict |
| --- | --- | --- |
| Methyl ester exchange with stearyl alcohol, lithium acetate dihydrate [2, Example 1] | 201.6 g charge. Product marketed [1], commercial use of this catalyst **OPEN**. | **Selected** for quantified charges, overhead separation, melt assay and crystallised yield. |
| Same exchange with sodium formate [2, Example 2] | 201.7 g charge including 0.2 g catalyst. Same commercial product [1], industrial route **OPEN**. | **Variant**. Same 96.5% yield and assay threshold with twice the catalyst mass. |
| BHT by alkylating p-cresol with isobutene [3] | Gram-scale initial reaction and roughly 1 kg of distillate in the recovery experiment. Commercial scale **OPEN** in this evidence. | **Rejected** for this balance. The reported recovery concerns reworked mother liquor and the initial run lacks an isolated mass and assay. |

BASF's Shanghai opening [4] establishes industrial antioxidant production.
It gives no basis for assigning plant throughput to either catalyst here.

## Gate and operation

| Item | Scope |
| --- | --- |
| Functional unit | 1 kg bulk crystallised AO 1076 at the vessel outlet, minimum 98% assay [1]. **ASSUMED** 98.0% by mass for arithmetic. |
| Inside | Melt preparation, reaction under vacuum, methanol collection, stripping of excess methyl ester, cooling and crystallisation [2]. |
| Outside | Manufacture of feeds, catalyst and utilities, off-site waste treatment, powder finishing, packing and polymer compounding. No direct library supplier identified for either organic feed. `isobutene-1` supplies the olefin type for the BHT alternative only. |
| Scale | **ASSUMED** batch operation as in Example 1. Industrial batch size, cycle time and annual capacity **OPEN**. |

In [2], Example 1, melt the charges under nitrogen at 100 °C. Raise the
temperature to 150–160 °C while lowering pressure and trapping distilled
methanol. Below 10 mbar, heat to 170–180 °C and continue evacuation.
Hold at 180 °C below 1 mbar for one hour. Distil excess methyl ester
at 200–210 °C over 1–2 hours. Cool the remaining melt and allow it to
crystallise. The reported yield after crystallisation is 96.5% (melting
point 51 °C). The example gives no separate crystal mass or yield correction
for purity.

## Material screen per kilogram

**Calculated** from the structures in [2], one mole of methyl
3-(3,5-di-tert-butyl-4-hydroxyphenyl)propionate exchanges its methyl group
for the octadecyl group of stearyl alcohol.

C₁₈H₂₈O₃ + C₁₈H₃₈O → C₃₅H₆₂O₃ + CH₄O

**ASSUMED** the 96.5% yield applies to active ester on the patent's
0.34 mol limiting alcohol basis. This implies 0.34 × 530.878 × 0.965 / 0.98
= 177.74 g bulk solid per experiment. Use the reported grams for charges
and the stated moles for yield because the patent rounds its mole amounts.

| Material | Calculated g/mol | Ideal kg for 0.980 kg active | Example 1 charge (g) [2] | Calculated gross kg/kg |
| --- | ---: | ---: | ---: | ---: |
| Methyl ester | 292.419 | 0.53981 | 109 | 0.61327 |
| Stearyl alcohol | 270.501 | 0.49934 | 92.5 | 0.52044 |
| Lithium acetate dihydrate | — | — | 0.1 | 0.000563 |
| AO 1076 active | 530.878 | 0.98000 | — | 0.98000 assumed in solid |
| Methanol | 32.042 | 0.05915 | — | **OPEN** collected |

Formula masses use rounded atomic weights (C 12.011, H 1.008, O 15.999).
The ideal methanol quantity corresponds only to ester in the product.
The gross charges total 1.13427 kg before nitrogen. After subtracting the
solid and ideal methanol, **0.07512 kg remains unallocated**. This difference
cannot establish the amount of recovered methyl ester.

- **Recovery.** [2] reports less than 0.2% starting materials in the melt.
  Distillate masses, reusable fractions, purge and fresh makeup are **OPEN**.
  Overall yield cannot resolve crystallisation recovery independently.
- **Circulation.** Catalyst charge is per batch. Catalyst partition, recycle
  and net consumption are **OPEN**. No added solvent or solvent loop appears
  in Example 1. Nitrogen use and vacuum exhaust composition are **OPEN**.
- **Waste.** No aqueous wash or separate mother liquor draw is described.
  Residue, condensate disposal, cleaning wastewater and treatment loads are
  **OPEN**. Obtain measured stream splits and solid assay before scale-up.

## Sources and reuse

1. [Welltchem, Wellnox 1076 technical sheet](https://welltchemicals.com/wp-content/uploads/2024/01/TDSWellnox-1076-.pdf), p. 1, chemical identity and assay specification. Supplier facts only.
2. [US 6,878,843 B2, printed patent](https://patentimages.storage.googleapis.com/47/6e/8f/b6c5efdee74555/US6878843.pdf), Example 1, col. 5 lines 57–65 through col. 6 lines 1–16, and Example 2, col. 6 lines 18–43. [Searchable text](https://patents.google.com/patent/US6878843B2/en), paragraphs 64–65. Public patent disclosure, experimental facts only.
3. [US 3,940,451 A](https://patents.google.com/patent/US3940451A/en), worked example, initial alkylation and realkylation of steam distillate. Public patent disclosure, experimental facts only.
4. [BASF, Shanghai first phase opening](https://www.basf.com/global/en/media/news-releases/2019/01/p-19-117), opening announcement, plant existence only.

No third-party text or graphics reused. Public access implies no licence to
practise a patented process.
