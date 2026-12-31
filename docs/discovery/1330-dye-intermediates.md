# Dye intermediates: vinyl sulfone para-ester from acetanilide

[Issue #1330](https://github.com/ChemE-as-Code/process-library/issues/1330) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · **P3**.
Unreviewed discovery brief. No process ID reserved. Calculation maturity and review **not assessed**.

**Proposal: narrow the survey chapter to one intermediate, 4-(2-sulfatoethylsulfonyl)aniline
(vinyl sulfone para-ester, CAS 2494-89-5), made from purchased acetanilide by chlorosulfonation,
bisulfite reduction, reaction with ethylene oxide and esterification with sulfuric acid.**

- One Indian producer names this product and this feed in its annual report [1], so the product is commercial.
  Its unit operations, throughput and yields are not public.
- 1 kg of product takes about **0.55 kg acetanilide, 2.5 kg chlorosulfonic acid and 0.25 kg ethylene oxide**
  on a permit batch sheet [2]. The acid excess dominates the waste.
- The batch sheet closes on total mass but shows no hydrogen chloride leaving, and its caustic looks too small.
  It is a starting point, not a design basis.

**ASSUMED** marks our choice or estimate, *calculated* our arithmetic, **OPEN** a missing value.
Numbers in brackets refer to the [source register](#source-register).

## Why this intermediate

Brief 1193 buys this compound to make Reactive Black 5 and notes that it has no producer in the library.

| Checked | What it covers | Why the para-ester is distinct |
| --- | --- | --- |
| [1498](1498-h-acid.md) | H acid, a naphthalene coupling component | H acid is already owned, so it was not chosen. The two meet only in the dye vessel. |
| [1193](1193-dyes-general-survey.md), [1332](1332-reactive-dyes.md), [863](863-azo-dyes.md) | Reactive Black 5, Reactive Blue 19, Acid Orange 7 | Finished dyes. 1193 purchases the para-ester; 1332 purchases its meta isomer. |
| [867](867-benzenesulfonic-acids.md), `sulfanilic-acid-1` | Benzenesulfonic acid; sulfanilic acid from aniline | Sulfonic acids. Neither makes a sulfonyl chloride, a sulfinate or a sulfone. |
| [847](847-aminophenols.md), [850](850-1-aminoanthraquinone.md), [868](868-dichlorobenzidine.md), [1261](1261-toluidines.md), `m-phenylenediamine-1` | Other aromatic amines | None carries the sulfatoethylsulfone group. |
| [919](919-chlorosulfuric-acid.md), `p-toluenesulfonyl-chloride-1` | The chlorosulfonating acid; a related sulfonyl chloride | A feed, and a different aryl chloride that is itself the product. |
| `aniline-1`, `nitrobenzene-1`, `chloronitrobenzenes-1` | Upstream aromatics | Possible sources of the feeds here and in the deferred route. |
| `1-naphthol-1`, `2-naphthol-1`, `anthraquinone-1`, `benzoic-acid-1` | Other dye-chain feeds | No shared reaction step. |

## Route screen

| Route | Commercial evidence | Decision |
| --- | --- | --- |
| A. Acetanilide, chlorosulfonic acid in excess, bisulfite, ethylene oxide, sulfuric acid | [Bodal Chemicals, Annual Report 2017-18](https://www.bseindia.com/bseplus/AnnualReport/524370/5243700318.pdf) says its business began with the acetanilide-based ester at Vatva, Ahmedabad [1, PDF p. 13]. [IS-Dyestuff permit form](https://environmentclearance.nic.in/writereaddata/modification/previousTOR/09052016ME80Q8BMForm-1.pdf) gives a batch sheet for a proposed expansion [2, PDF pp. 27–29]. Bodal's step sequence **OPEN**. | **Keep.** Product and feed match a named producer, and a batch sheet is public. |
| A′. As A, with thionyl chloride replacing part of the chlorosulfonic acid | A second batch sheet in the same form [2, PDF p. 71]. [Panoli Intermediates, pre-feasibility report](https://environmentclearance.nic.in/writereaddata/Online/TOR/07_Aug_2022_12315983328838453Annexure-Pre-feasibilityReport(PFR)file.pdf) lists 100 t/month of existing vinyl sulfone capacity and nearly the same feed list [3, PDF pp. 3–4]. | **Defer as a variant.** It cuts acid use by about 44% but adds sulfur dioxide capture. The matching feed lists suggest a shared template, so do not count them as two measurements. |
| B. 4-Chloronitrobenzene and 2-mercaptoethanol, then peroxide oxidation, hydrogenation and esterification | [EP0092909A2](https://data.epo.org/publication-server/rest/v1.2/patents/EP0092909NWA2/document.pdf), Example 1, reports 91% yield to the amino alcohol sulfone [4]. Patent example only; plant operation **OPEN**. | **Defer.** It avoids chlorosulfonic acid and could use `chloronitrobenzenes-1`, but no operating plant was found and 2-mercaptoethanol has no library source. |
| C. Route A with the amino alcohol sulfone isolated before a separate esterification | [US4482501](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4482501), col. 1, describes this older practice as low-yielding and of little industrial use [5]. | **Reject.** |

## Product, purchases and boundary

**Product.** Free sulfuric acid half-ester (inner-salt form **ASSUMED**), C8H11NO6S2, 281.30 g/mol: a dry white
to grey powder in lined bags. A [Vini Industries listing](https://viniind.com/product/vinyl-sulphone-ester-vs/)
gives a nitrite value of 96%, a hydrolysis value of at least 93%, HPLC purity of at least 95% and insolubles of at
most 0.5% [6]. A [Celpoly data sheet](http://celpoly.com/upload/Dyestuff/CELPOLY%20Para%20Base%20Vinyl%20Sulphone.pdf)
gives at least 96% by its N.V. assay, at least 93.5% by HPLC and at most 0.2% insolubles [7].
The reference grade is **93 wt% ester** (**ASSUMED**, reading the hydrolysis value as ester content).
Moisture and free sulfuric acid limits are **OPEN**.

**Functional unit.** 1 kg of dry powder at that grade, at the plant gate.

| Purchased feed | Library source |
| --- | --- |
| Acetanilide | None. Its precursors are `aniline-1` and `acetic-anhydride-1`; the acetylation step is a gap. |
| Chlorosulfonic acid | No process. Brief [919](919-chlorosulfuric-acid.md) proposes one. |
| Ethylene oxide | `ethylene-oxide-1` |
| Sodium bisulfite, about 30% slurry | No process. Sulfur dioxide supply is in brief [1249](1249-sulfur-dioxide-supply.md). |
| Caustic soda | `chlor-alkali-1` |
| Sulfuric acid | `sulfuric-acid-1` |

**Inside the gate**

1. Chlorosulfonation: add acetanilide below 80 °C, hold at 50–60 °C [2].
2. Drowning in ice water, hydrogen chloride absorption, filtration of the sulfonyl chloride [2].
3. Reduction to the sulfinate in bisulfite at neutral pH, finishing at 50 °C [2].
4. Ethylene oxide addition at 50 °C, holding pH 5–7 with dilute sulfuric acid; filtration, washing, drying [2].
5. Esterification and loss of the acetyl group in one vessel, with acetic acid drawn off under vacuum [2].
6. Grinding and packing.

The permit sheet heats step 5 to 160 °C for 4 h [2]. The patent reaches 96% yield at 100–105 °C and 400 mmHg in
6 h in a kneader [5, Example 2]. Take the patent conditions as the reference (**ASSUMED**), because they come with
an analysis.

**Leaving the gate**

| Stream | Disposition |
| --- | --- |
| Hydrochloric acid from the absorber | Co-product if it reaches a saleable strength. The proposal in [8, PDF p. 19] puts this at 30%. No credit until shown. |
| Spent sulfuric acid, 35–40% on the sheet [2] | Leaves as spent acid. Part may set the pH in step 4 (**ASSUMED**). Organic content **OPEN**; see brief [1687](1687-spent-sulfuric-acid-regeneration.md). |
| Salt liquor from step 4 | Wastewater with sodium sulfate, sodium chloride and glycols [8, PDF p. 18]. Glauber salt recovery is described for a proposed plant [8, PDF p. 10]. No credit. |
| Acetic acid condensate | Dilute co-product. `acetic-acid-recovery-1` is a possible outlet; strength **OPEN**. |
| Dryer vapour, filter residues, ethylene oxide vent | Exhaust, solid waste and scrubber load, amounts **OPEN**. |

Outside: acetanilide manufacture, acid regeneration, wastewater treatment and dye synthesis.

## Chemistry

Ar is the 4-acetamidophenyl group, and Ar′ the 4-aminophenyl group. Equations balanced here; the bisulfite
step is written at neutral pH.

```text
R1  ArH + 2 ClSO3H                 -> ArSO2Cl + H2SO4 + HCl
    ClSO3H (excess) + H2O          -> H2SO4 + HCl
R2  ArSO2Cl + NaHSO3 + 3 NaOH      -> ArSO2Na + Na2SO4 + NaCl + 2 H2O
R3  ArSO2Na + C2H4O + 1/2 H2SO4    -> ArSO2C2H4OH + 1/2 Na2SO4
R4  ArSO2C2H4OH + H2SO4            -> Ar'SO2C2H4OSO3H + CH3COOH
```

R4 is water-neutral overall: removing the acetyl group uses the water that esterification releases.

## Material balance per kg of product

### Yields

The sheet charges 2,182 kg acetanilide for 4,000 kg product [2, PDF p. 29]. At 93 wt% ester this is an overall molar
yield of **81.9%** (*calculated*: 4,000 × 0.93 / 281.30 ÷ 2,182 / 135.17). No source found gives the individual
steps on this route except the last.

| Step | Yield | Basis |
| --- | ---: | --- |
| Chlorosulfonation, drowning and filtration | 90% | **ASSUMED** |
| Reduction to sulfinate | 98% | **ASSUMED** |
| Ethylene oxide reaction, filtration, washing | 96.7% | **ASSUMED**, set so that the first three rows give 85.3% |
| Esterification with loss of acetyl | 96% | [5, Example 2], by liquid chromatography |
| **Overall** | **81.9%** | *Calculated* from [2] and the assumed grade |

### Feeds

Charges are the sheet's masses [2, PDF p. 29] divided by 4,000 kg. The last column is *calculated* per mol of acetanilide charged.

| Input | kg/kg product | mol/mol acetanilide |
| --- | ---: | ---: |
| Acetanilide | 0.546 | 1.00 |
| Chlorosulfonic acid | 2.546 | 5.41 |
| Ice | 3.636 | – |
| Bisulfite slurry, 30% | 1.636 | 1.17 as NaHSO3 |
| Caustic lye, strength not stated | 0.546 | **OPEN** |
| Ethylene oxide | 0.255 | 1.43 |
| Sulfuric acid for pH control, strength not stated | 0.567 | **OPEN** |
| Sulfuric acid for esterification | 0.364 | 0.90 at **ASSUMED** 98% |
| **Total** | **10.09** | |

A stoichiometric floor at 100% yield for 0.93 kg of ester is 0.447 kg acetanilide, 0.770 kg chlorosulfonic acid,
0.146 kg ethylene oxide and 0.324 kg sulfuric acid in the last step (*calculated*).

### Outputs on the sheet

| Output [2] | kg/kg product |
| --- | ---: |
| Product | 1.000 |
| Spent sulfuric acid, 35–40% | 3.636 |
| Salt | 2.075 |
| Liquor to effluent treatment | 2.364 |
| Dryer moisture | 0.566 |
| Acetic acid condensate | 0.455 |
| **Total** | **10.09** |

### What the stoichiometry says about the sheet

All values here are *calculated* from the yields and charges above.

- **Hydrogen chloride is missing.** Chlorine not bound in the sulfonyl chloride gives **0.66 kg HCl**. The process
  text sends it to a water absorber, but the sheet has no HCl stream, so its spent acid mass, its cake mass or both are overstated.
- **Sulfuric acid from the chlorosulfonic acid is about 1.75 kg** (counting one sulfur retained per acetanilide).
  The spent acid stream carries only 1.27–1.45 kg at 35–40%, so the rest stays on the wet cake unless it is washed.
- **Caustic looks too small.** With a fully washed cake, the reduction plus the excess bisulfite needs 0.47 kg NaOH.
  The sheet's 0.546 kg of lye holds 0.26 kg at an **ASSUMED** 48%. Acid left on the cake widens the gap.
- **Salt is plausible.** R2 and R3 form 0.75 kg sodium sulfate and 0.21 kg sodium chloride, and leave 0.15 kg
  sodium sulfite. With the sulfate as decahydrate the total is 2.06 kg, close to the sheet's 2.075 kg. The
  agreement may be coincidental, because the sheet does not state the hydrate.
- **Ethylene oxide loss.** Of 0.255 kg charged, 0.10 kg does not reach the sulfone. If it all hydrolyses it gives
  0.14 kg ethylene glycol to the salt liquor.
- **The dried sulfone is not dry.** The sheet feeds 1.09 kg to esterification, against 0.84 kg of pure sulfone here.
  Pure sulfone plus 0.364 kg acid, less 0.21 kg acetic acid, leaves 0.99 kg, so nearly the whole reaction mass is
  sold. The 0.25 kg difference is probably water, which would leave in the 0.455 kg condensate.
- **Esterification acid agrees with the patent.** The charge is 1.06 mol per mol of that sulfone; the patent uses
  1.05 [5, Example 2]. Earlier practice needed 8.4–15.6 mol [5, col. 1], which is why this step
  needs no drowning or salting-out.

### Comparison with the deferred routes

| | A [2, p. 29] | A′ [2, p. 71] | B, *calculated* from [4, 5] |
| --- | ---: | ---: | ---: |
| Aromatic feed, kg/kg | 0.546 acetanilide | 0.541 acetanilide | 0.60 4-chloronitrobenzene |
| Chlorosulfonic acid, kg/kg | 2.55 | 1.43 | 0 |
| Thionyl chloride, kg/kg | 0 | 0.49 | 0 |
| Side-chain feed, kg/kg | 0.255 ethylene oxide | 0.256 ethylene oxide | 0.34 2-mercaptoethanol |
| 35% hydrogen peroxide, kg/kg | 0 | 0 | 0.79 |

Route B uses the 91% yield of [4, Example 1] and an **ASSUMED** 96% esterification, for the same 0.93 kg of ester.
Route A′ charges `thionyl-chloride-1` product, 1.02 mol per mol of acetanilide (*calculated*).

## Hazards and open data

- Chlorosulfonic acid releases hydrogen chloride violently on contact with water. Drowning sets the cooling duty and
  the absorber size; heat release and rate are **OPEN**.
- Ethylene oxide is flammable and toxic, and is dosed into an aqueous batch. The headspace, relief and scrubber
  basis is **OPEN**.
- The powder forms explosible dust, and one supplier reports decomposition from about 200 °C [7]. The permit
  sheet's 160 °C esterification leaves little margin. Calorimetry is needed.
- **OPEN**: actual plant throughput, batch cycle, steam, power, brine duty, wash water, effluent analysis, spent acid
  organics and sale, acetic acid strength, Bodal's current output on this route.
- **OPEN**: the Kirk-Othmer *Dyes and Dye Intermediates* edition, chapter DOI and sections. No design value comes
  from it, nor from the Ullmann nitro aromatics article named in the issue.

## Recommendation

Keep **P3**. The product and boundary are settled well enough for a process entry, but the balance is not. Before
opening a folder, obtain a batch record with HCl recovered, caustic strength and use, cake washing, and assays of the
sulfonyl chloride, sulfone and product. Model brief 919 first, since chlorosulfonic acid is the largest purchased
reagent by mass. Aqueous speciation is needed for the pH-controlled reduction and ethylene oxide steps.

## Source register

Consulted 2026-12-31. PDF pages are counted from the file's first page. Only facts and numbers are used, in our own
words and arithmetic; no text, table or figure is reproduced.

| Key | Source and URL | Part consulted | Reuse terms applied |
| --- | --- | --- | --- |
| 1 | [Bodal Chemicals, Annual Report 2017-18](https://www.bseindia.com/bseplus/AnnualReport/524370/5243700318.pdf) | PDF p. 13, dye intermediates segment | Company copyright. Product and feed identity only. |
| 2 | [IS-Dyestuff Industries, Form 1, proposed expansion at Dudhwada](https://environmentclearance.nic.in/writereaddata/modification/previousTOR/09052016ME80Q8BMForm-1.pdf) | PDF pp. 27–29 (vinyl sulfone) and 71 (para base vinyl sulfone) | Public permit filing, no open licence found. Charges rescaled per kg. A plan, not plant data. |
| 3 | [Panoli Intermediates, pre-feasibility report](https://environmentclearance.nic.in/writereaddata/Online/TOR/07_Aug_2022_12315983328838453Annexure-Pre-feasibilityReport(PFR)file.pdf) | PDF pp. 3–4, capacity and raw materials | As 2. |
| 4 | [EP0092909A2](https://data.epo.org/publication-server/rest/v1.2/patents/EP0092909NWA2/document.pdf) | Example 1 | Patent document. Charges and yields only. |
| 5 | [US4482501](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4482501), Sumitomo Chemical, 1984 | Cols. 1–2, Example 2 | Patent document. Conditions and yields only. |
| 6 | [Vini Industries, product page](https://viniind.com/product/vinyl-sulphone-ester-vs/) | Technical specifications | Company copyright. Specification limits as facts. |
| 7 | [Celpoly DSI209 data sheet](http://celpoly.com/upload/Dyestuff/CELPOLY%20Para%20Base%20Vinyl%20Sulphone.pdf) | Specification and storage notes | Company copyright. Specification limits as facts. |
| 8 | [Spectrum Dyeing, pre-feasibility report](https://environmentclearance.nic.in/writereaddata/Online/TOR/0_0_28_Nov_2014_1757359771Annexure-Pre-FeasibilityReport(PFR)File.pdf), October 2014 | PDF pp. 10, 18–19 | As 2. A proposed plant. |

**Not reached (OPEN).** Google Patents refused automated access, so CN101255128A, a Chinese patent on a
mercaptoethanol route, was not read. TCI's product page was also refused. Neither was retried.
