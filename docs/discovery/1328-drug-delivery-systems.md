# Drug delivery systems: metoprolol succinate extended-release tablet (coated-pellet system)

Discovery brief for [#1328](https://github.com/ChemE-as-Code/process-library/issues/1328) · P3 ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**Unreviewed.** No process ID is reserved; no folder, registry, coverage, LCI, schema or ADR change
belongs to this brief. Calculation maturity and review are **not assessed**.

**Selected product: metoprolol succinate extended-release tablets, 190 mg of metoprolol succinate
per tablet (the strength labelled as equivalent to 200 mg of metoprolol tartrate), built as a
multiple-unit pellet system** — a sub-coated inert sugar sphere, a drug layer sprayed on from
aqueous dispersion, an ethylcellulose rate-controlling film sprayed on from 95 % alcohol, acetone and water,
and the pellets blended with an external powder phase and compressed. Sources were read on
2026-12-31. Numbers in square brackets point to the [source register](#source-register);
**ASSUMED** marks a screening choice, **OPEN** a fact we could not source, and *calculated* our own
arithmetic.

**The boundary starts at purchased drug substance and ends at the released dosage form.** No API
synthesis is in scope. This brief therefore does not overlap
[#767 metoprolol](767-metoprolol.md) (bulk metoprolol succinate drug substance),
[#882 calcium antagonist](882-calcium-antagonist.md) (bulk nifedipine),
[#1206 peptide manufacture](1206-peptide-manufacture.md) or
[#1174 bioprocess chromatography media](1174-bioprocess-chromatography-media.md): those make or
purify active or stationary-phase material, this one converts a purchased powder into dosed units.
#767 states that formulation is outside its boundary, so the two briefs meet at the drug-substance
handover and share no unit operation.

Three findings matter most:

- **A complete quantitative recipe exists in the open literature.** The working example of a
  published European application [2, Table 6.1] gives every charge of a 5,750-dose batch, including
  the three spray solvents, and its layer percentages and per-unit amounts reproduce exactly when
  recomputed (*calculated*; see [the balance](#screening-balance-per-1000-released-tablets)). The
  balance below is built on those documented charges, not on assumed loadings.
- **The solvent mass is about the mass of the product, and it is a Class 3 solvent duty.** Per 1,000
  released tablets the documented recipe charges **0.716 kg of acetone and 0.568 kg of 95 % alcohol
  — 1.256 kg of organic solvent once the alcohol's water is taken out — plus 0.544 kg of purified
  water**, against 1.160 kg of tablets (*calculated*). Acetone and ethanol are ICH Q3C Class 3 [3],
  so the release limit is 5,000 ppm — about 5.8 mg per tablet (*calculated*) — which needs
  **99.2 % removal of the acetone charged** rather than the near-complete removal a chlorinated
  route would demand. No dichloromethane appears anywhere in this recipe.
- **Two process losses are documented, and together they put 6.6 % of the drug into waste.** The
  same application reports 5 % of pellets rejected as agglomerates at the screen after the
  rate-controlling coating, for exactly the solvent ratio its working example uses [2, Tables 5.1,
  6.1], and an assay of 98.3 % of the labelled amount when the drug is layered at the fine particle
  size [2, Table 4.1]. Applying both in process order gives **203.5 g of drug substance purchased
  for 190 g in product** (*calculated*): 3.5 g lost at layering, then 10.0 g on the agglomerates
  screened out downstream. Tablet rejection at compression is **OPEN** and is not in that figure.

## How the encyclopedia title was read

The issue cites one Kirk-Othmer record, "Drug Delivery Systems", by title only. **The chapter was
not read and no value in this brief comes from it.** "Drug delivery systems" names a class of
products — oral extended release, transdermal, depot injection, liposome, implant — and not a
product, so the first job of this brief is to pick one saleable dosage form with a documented
manufacturing route.

## Product and release specification

| Item | Value | Source |
| --- | --- | --- |
| Dosage form | Extended-release film-coated tablet for oral use, once daily | Label [1] |
| Release architecture | A multitude of controlled-release pellets, each pellet acting as a separate delivery unit | Label [1] |
| Strengths marketed | 23.75, 47.5, 95 and 190 mg of metoprolol succinate, labelled as equivalent to 25, 50, 100 and 200 mg of metoprolol tartrate USP | Label [1] |
| Functional unit here | 1,000 released tablets of the 190 mg strength | Our choice |
| Drug substance | Metoprolol succinate USP, molecular weight 652.8, freely soluble in water | Label [1] |
| Drug substance particle size | d(0.9) not more than 30 µm in the recipe used below; the application shows assay falling from 98.3 % to 90.7 % of the labelled amount when d(0.9) is relaxed from 25 µm to 80 µm | Application [2, Table 4.1 and Ex. 6] |
| Excipients named on the marketed label | Acetyl tributyl citrate, carnauba wax, colloidal silicon dioxide, ethylcellulose, glyceryl dibehenate, hydroxypropyl cellulose, hypromellose, microcrystalline cellulose, polyethylene glycol, sodium stearyl fumarate, titanium dioxide | Label [1] |
| Quantities of the marketed excipients | Not stated on the label | **OPEN** |
| Release test | The label notes that the approved dissolution specification differs from the USP one; the numeric acceptance criteria are not in the label. The application's own in-process target is 20–50 % of the drug dissolved at 8 h (paddle, 50 rpm, 500 mL of 0.05 M phosphate buffer pH 6.8, 37 °C), and its working-example tablets gave 4, 22, 48 and 87 % at 1, 4, 8 and 24 h | Label [1]; application [2, §0049 and Table 6.2] |
| Blend uniformity criterion cited for the example | Average assay of ten samples 90–110 % of the dose, RSD not more than 5 % | Application [2, Ex. 6] |
| Residual solvent limits | Acetone, ethanol and 2-propanol: Class 3, 50 mg/day or less (5,000 ppm under Option 1) acceptable without justification, higher amounts possible if realistic for GMP manufacture. For comparison, dichloromethane is Class 2 with a PDE of 6.0 mg/day and an Option 1 limit of 600 ppm | ICH Q3C(R8) [3] |
| Initial US approval of the dosage form | 1992; the label read here is an approved abbreviated application, ANDA 216916 | Label [1] |

The ICH Option 1 concentration limit is 1000 × PDE (mg/day) ÷ dose (g/day) with an assumed 10 g
daily product mass; Option 2 instead applies the PDE to the actual maximum daily dose and requires
evidence that the solvent was reduced to the practical minimum [3].

**The recipe used for the balance is not the marketed product's.** It comes from a published
application by a different company [2]. It matches the marketed label on architecture
(sub-coated inert core, drug layer, ethylcellulose rate-controlling layer), on the strengths and on
several excipient identities (ethylcellulose, polyethylene glycol, colloidal silicon dioxide), but
it uses povidone where the label names hydroxypropyl cellulose, dibutyl sebacate where the label
names acetyl tributyl citrate, a lactose–starch filler where the label names microcrystalline
cellulose, magnesium stearate where the label names sodium stearyl fumarate, and it has **no outer
cosmetic film coat**, which the marketed product must have because the label names titanium dioxide
and carnauba wax. The composition of that outer coat is **OPEN** and is not in the balance.

## Route screen

Candidate dosage forms for "drug delivery systems", with the scale evidence we could actually cite.
Where a cell says **OPEN**, we searched and did not find a figure; the screening reason in the last
column is our judgement against this library's needs, not a claim about the technology.

| Candidate | Scale evidence we could cite | Quantitative open formulation found | Decision |
| --- | --- | --- | --- |
| **Coated-pellet (MUPS) extended-release tablet — selected** | The dosage form has been marketed in the US since 1992, and the label read here is an approved US abbreviated application (ANDA 216916) whose stated manufacturer is Granules India Limited [1]. A query of the DailyMed label API on 2026-12-31 returned **221 current label records** for the drug name "metoprolol succinate" [5], i.e. many label holders and repackagers of the same dosage form. **No plant output or capacity**: see the note on sites below. **OPEN** | Yes: a full batch with all charges and process solvents [2, Table 6.1], at 5,750 doses — a laboratory or small-pilot fluid-bed batch, not a production batch | **Selected.** Documented charges, documented losses, and two of its three spray solvents are library products |
| Matrix extended-release tablet (hydrophilic polymer matrix) | **OPEN** | Not searched in detail | Not selected, but the closest second: it would share the blending and compression train and avoid organic spray solvent altogether |
| Osmotic-pump extended-release tablet | **OPEN** | None found | Not selected. No quantitative open recipe was found during this brief |
| PLGA microsphere depot injectable | **OPEN.** We searched for a named plant with a capacity or unit output and found none | None found | Not selected. The polymer would be purchased and the aseptic core of the process sits outside what this library models, so little of the flowsheet would be ours |
| Transdermal patch | **OPEN.** We searched for a named plant with an annual patch output and found none; no manufacturer claim is made here | None found | Not selected. Web coating and laminating have no counterpart anywhere in `processes/` |
| Liposomal injectable | **OPEN** | None found | Not selected. Nothing quantitative could be anchored |

**The manufacturer's address is not a verified production site.** The label names Granules India
Limited, Hyderabad-500 081, India as manufacturer and Granules Pharmaceuticals Inc., Chantilly,
Virginia as the party it is manufactured for, and the SPL carries two organisation identifiers
(DUNS 915000087 for the labeller and 918609236 for a nested establishment, both under the same
company name) [1]. That is a labelled company and a city-level postal address: **the SPL records no
business-operation code, no plant address and no site activity**, and we did not verify any
establishment against FDA establishment data. Which plant makes these tablets, and its output, are
**OPEN**. The manufacturer's own facilities page serves no text to our crawler and its exchange
filing timed out [6], so no capacity figure is cited anywhere in this brief.

## Gate-to-gate boundary

**In:** receipt of drug substance and excipients, sub-coating of the inert cores, drug layering,
rate-controlling coating, drying, screening, blending, compression, in-process and release testing,
solvent handling, and the recovery or abatement of fluid-bed exhaust.

**Out, explicitly:** manufacture of the drug substance (see [#767](767-metoprolol.md)), manufacture
of any excipient or of the sugar spheres, GMP systems (qualification, cleaning validation,
environmental monitoring, documentation), the outer cosmetic film coat of the marketed product,
primary and secondary packaging, serialisation, distribution, and all clinical, bioequivalence and
medical content. Nothing in this brief is a statement about a product's quality, safety or
performance.

| Stream | Content |
| --- | --- |
| Purchased in | Metoprolol succinate; sugar spheres 250–355 µm; ethylcellulose 7 cps and 100 cps; polyethylene glycol 400; dibutyl sebacate; povidone K-30; a spray-dried lactose–maize-starch filler; colloidal silicon dioxide; crospovidone; magnesium stearate; 95 % alcohol; acetone; purified water [2, Table 6.1] |
| Product out | Released extended-release tablets |
| Co-product out | None. A pellet system has no saleable side stream |
| Solvent streams | Fluid-bed exhaust carrying the evaporated acetone, ethanol and water, and the condensate or scrubber liquor from it. Whether a plant recovers and re-uses the solvent or destroys it is **OPEN** and decides most of the purchase figure |
| Reject streams | Agglomerates screened out after the rate-controlling coating (quantified below), drug that does not deposit during layering (quantified below), fines, out-of-weight tablets and line clearance (**OPEN**), cleaning washings carrying drug substance and polymer |
| Aqueous waste | Equipment washings; the drug-layer water leaves with the exhaust, not as liquid effluent |

## Screening balance per 1,000 released tablets

**Basis.** Working example 6 of [2], a batch charging 1,092.5 g of metoprolol succinate. At the
190 mg strength [1, 2] that batch is *calculated* to be 1,092.5 ÷ 0.190 = **5,750 doses** exactly.
Three internal checks confirm the reading of the table: the layer solids sum to 713.00, 1,368.50 and
592.26 g, i.e. 26.67 %, 51.18 % and 22.15 % of the 2,673.76 g of pellets against the 26.6 %, 51.2 %
and 22.2 % printed in the source (*calculated*); the final-blend items are 51.1 %, 2.6 %, 5.1 % and
1.2 % of the 6,671.16 g blend as printed (*calculated*); and dividing the batch by 5,750 reproduces
the per-unit amounts of the application's other examples exactly — 104 mg of sugar spheres, 16 mg of
ethylcellulose 7 cps, 3 mg of PEG 400, 1 mg of dibutyl sebacate, 190 mg of drug and 48 mg of
povidone [2, Tables 3.1 and 4.1].

**Theoretical quantities** are what the 1,000 tablets contain: the batch scaled by
1,000 ÷ 5,750 = 0.173913. The *calculated* tablet mass is 6,671.16 ÷ 5,750 = **1.1602 g**, of which
the drug is 16.38 wt%. The application states no tablet mass, so this is our arithmetic on its
composition.

| Component | Batch [2], g | Theoretical, g per 1,000 tablets |
| --- | ---: | ---: |
| Sugar spheres 250–355 µm | 598.00 | 104.0 |
| Ethylcellulose 7 cps (sub-coat) | 92.00 | 16.0 |
| Polyethylene glycol 400 (sub-coat) | 17.25 | 3.0 |
| Dibutyl sebacate (sub-coat) | 5.75 | 1.0 |
| Metoprolol succinate | 1,092.50 | 190.0 |
| Povidone K-30 | 276.00 | 48.0 |
| Ethylcellulose 100 cps (rate-controlling) | 473.80 | 82.4 |
| Polyethylene glycol 400 (rate-controlling) | 59.23 | 10.3 |
| Dibutyl sebacate (rate-controlling) | 59.23 | 10.3 |
| Lactose–maize-starch filler | 3,408.60 | 592.8 |
| Colloidal silicon dioxide | 170.20 | 29.6 |
| Crospovidone | 338.10 | 58.8 |
| Magnesium stearate | 80.50 | 14.0 |
| **Tablet mass** | **6,671.16** | **1,160.2** |

Process solvents, scaled the same way (as charged in the example, per 1,000 doses of it):
**95 % alcohol** 60.0 g to the sub-coat and 480.0 g to the rate-controlling coat; acetone 80.0 g and
600.0 g; purified water 20.0 g to the sub-coat, 370.0 g to the drug dispersion and 120.0 g to the
rate-controlling coat (*calculated*). All of it evaporates; none is in the product.

**The alcohol is a solution, not pure ethanol.** The source charges "Alcohol 95% (Ethanol)" [2,
Table 6.1], so each 540.0 g charged per 1,000 doses carries **513.0 g of ethanol and 27.0 g of
water** at an **ASSUMED** 95 % w/w. Whether the source means 95 % by mass or by volume is not
stated — and on the volume reading the mass fraction would be lower, **ASSUMED** about 92 % w/w,
since converting a volume fraction of ethanol in water needs a mixture-density table that we did not
source (**OPEN**; ethanol and water contract on mixing, so the conversion is not arithmetic). That
split is therefore **OPEN**; the solution mass itself is the documented figure. Totals, therefore: **0.680 kg of
acetone and 0.540 kg of 95 % alcohol charged, containing 1.193 kg of organic solvent, with
0.537 kg of water** (0.510 kg purified plus 0.027 kg carried in the alcohol) (*calculated*).

### Theoretical quantities versus purchases

Two losses are documented in the same application and both fall on the pellet train. They happen in
process order — layering first, rate-controlling coating second — and the balance applies them in
that order.

- **Layering assay, 98.3 % (first).** Table 4.1 reports an assay of 98.3 % of the labelled amount
  for drug layered at d(0.9) not more than 25 µm, against 90.7 % at 80 µm [2, Ex. 4]. The working
  example specifies not more than 30 µm, so **ASSUMED** the 98.3 % applies; the 1.7 % shortfall is
  treated as drug and binder that never reach the pellets.
- **Agglomerates, 5 % (second).** Table 5.1 reports the percentage of pellets agglomerating
  **during the rate-controlling coating**, screened on about 25 mesh and rejected from the batch,
  for seven solvent compositions: 5 % at alcohol 40 / acetone 50 / water 10, rising to 34–73 % for
  the others [2, Ex. 5]. The working example's rate-controlling solvent is 2,760 : 3,450 : 690 g,
  i.e. exactly 40 : 50 : 10 (*calculated*), so the 5 % figure is the one that belongs with this
  recipe.

**Where the 5 % is applied, and what it does not cover.** Agglomerates rejected at that screen are
finished pellets: each one carries its core, its sub-coat, its drug layer and its rate-controlling
film, and the solvent that was sprayed to put them there was spent. So the single 0.95 divisor
applies to *everything already in the pellet at that point* — sugar spheres, both ethylcellulose
grades, both plasticiser charges, drug, binder, and all three spray solvents — and not because the
sub-coating step itself is assumed to lose 5 %. **Agglomeration during the sub-coating step is not
reported for this solvent ratio and is OPEN** (the sub-coat solvent, 37.5 : 50 : 12.5, is close to
but not identical with the 40 : 50 : 10 entry, and Table 5.1's figures are for the rate-controlling
coating). A sub-coat-stage rejection of *x* would multiply every sub-coat and upstream purchase by a
further 1/(1 − *x*); the earlier draft of this brief asserted 5 % there without putting it in the
arithmetic, and that assumption is now withdrawn rather than double-counted.

Purchases are therefore the theoretical quantities divided by 0.95 for everything that passes
through the rate-controlling coating, and additionally by 0.983 for the drug and its binder.
Everything added after the coating — filler, silica, crospovidone, lubricant — is unchanged, because
**tablet rejection at compression is OPEN**: no sourced figure exists, and none is invented here.
With that and the unquantified sub-coat stage, the purchase column is a lower bound.

| Stream | Theoretical, g | Purchased, g per 1,000 **released** tablets | Divisor |
| --- | ---: | ---: | --- |
| Metoprolol succinate | 190.0 | **203.5** | 0.95 × 0.983 |
| Povidone K-30 | 48.0 | 51.4 | 0.95 × 0.983 |
| Sugar spheres | 104.0 | 109.5 | 0.95 |
| Ethylcellulose 7 cps | 16.0 | 16.8 | 0.95 |
| Ethylcellulose 100 cps | 82.4 | 86.7 | 0.95 |
| Polyethylene glycol 400 (both coats) | 13.3 | 14.0 | 0.95 |
| Dibutyl sebacate (both coats) | 11.3 | 11.9 | 0.95 |
| Lactose–maize-starch filler | 592.8 | 592.8 | 1 (**OPEN**) |
| Colloidal silicon dioxide | 29.6 | 29.6 | 1 (**OPEN**) |
| Crospovidone | 58.8 | 58.8 | 1 (**OPEN**) |
| Magnesium stearate | 14.0 | 14.0 | 1 (**OPEN**) |
| 95 % alcohol, as the solution charged | 540.0 | 568.4 | 0.95 |
| — of which ethanol (**ASSUMED** 95 % w/w) | 513.0 | 540.0 | 0.95 |
| — of which water | 27.0 | 28.4 | 0.95 |
| Acetone | 680.0 | 715.8 | 0.95 |
| Purified water (sub-coat, drug dispersion, coating) | 510.0 | 543.6 | 0.95, drug-layer water also 0.983 |

*Calculated* consequences per 1,000 released tablets:

- **Drug substance purchased 203.5 g for 190 g in product**, so **13.5 g (6.6 %) leaves as waste**.
  In process order: 203.5 g charged, of which 1.7 % — **3.5 g** — does not deposit during layering,
  leaving 200.0 g on the pellets; the 5 % agglomerate rejection then takes **10.0 g** out with the
  screened pellets, leaving 190.0 g (203.5 × 0.983 = 200.0, 200.0 × 0.95 = 190.0).
- **Pellet solids charged 493.8 g against 465.0 g in product**, so **28.8 g is rejected or lost**: of
  that, 24.5 g leaves as finished agglomerates (5 % of the 489.5 g that reaches the screen) and
  4.3 g as drug and binder that never deposited. The agglomerate stream carries drug, polymer and
  plasticiser and would need its own disposal or recovery route.
- **Organic solvent purchased 1.256 kg** (0.540 kg of ethanol inside 0.568 kg of 95 % alcohol, plus
  0.716 kg of acetone), i.e. **1.08 kg per kg of tablets**, with 0.572 kg of water alongside it
  (0.544 kg purified, 0.028 kg carried in the alcohol).

### Residual solvent and the removal duty

The tablet is 1.1602 g (*calculated*), so the Class 3 Option 1 ceiling of 5,000 ppm is **5.80 mg per
tablet** for each solvent (*calculated* from [3]).

The charge column counts the solvent itself, so the alcohol row is its ethanol content (540 mg),
not the 568 mg of 95 % solution it arrives in.

| Solvent | Charged, mg per tablet | Removal to reach 5,000 ppm | Removal to reach 50 mg/day at one tablet a day |
| --- | ---: | ---: | ---: |
| Acetone | 716 | **99.19 %** | 93.0 % |
| Ethanol | 540 | **98.93 %** | 90.7 % |

Both are Class 3, where the guideline accepts 50 mg/day or less without justification and allows
higher amounts if they are realistic for GMP manufacture [3]. The duty is therefore demanding but
ordinary for a fluid-bed dryer, and far below what a Class 2 chlorinated solvent would require
(600 ppm, i.e. 0.70 mg per tablet of this mass, *calculated*) — one concrete reason to prefer this
recipe over the originator's methylene-chloride route. The maximum daily number of tablets was not
read from the label, so the Option 2 column rests on an **ASSUMED** one tablet a day; the filed
residual-solvent acceptance criteria are **OPEN**.

### What cannot be concluded about energy

The example's own process data are an inlet air temperature of about 45–50 °C for both coating steps
and 55–65 °C for the drug layer, with an air flow of 30–60 m³/h in a named bench-scale fluid-bed
coater, for a batch of 6.67 kg of blend [2, Ex. 6]. **That is a laboratory or small-pilot machine**,
so those figures size nothing. What the balance does establish is the evaporation load: about
**1.83 kg of liquid removed per 1.16 kg of tablets** (*calculated*: 0.716 kg of acetone, 0.568 kg of
95 % alcohol and 0.544 kg of purified water, on the purchase basis), spread over three spraying
steps. Whether drying and solvent abatement dominate the energy of a commercial line, and what the
specific energy is, are **OPEN** — no commercial batch size, air rate or recovery scheme was
sourced, and none is estimated here.

## Fit with the library

| Input | Library status |
| --- | --- |
| Metoprolol succinate | Drug-substance sourcing brief exists, [#767](767-metoprolol.md). No process folder |
| Acetone | `acetone-1` (cumene route) and `acetone-ipa-1` (isopropanol dehydrogenation) |
| Ethanol (bought as 95 % alcohol) | `ethanol-1`, `bioethanol-1`, `bioethanol-sugarcane-1`, `cellulosic-ethanol-1`; the dilution to 95 % is not a library step |
| Isopropanol (an alternative spray solvent tested in [2, Ex. 5]) | `isopropanol-1` |
| Dibutyl sebacate | The ester is not covered; both its building blocks are: `sebacic-acid-1` and the butanols of `oxo-butanols-1` |
| Ethylcellulose | Not a product. Discovery briefs exist for [ethylcellulose](723-ethylcellulose.md) and [ethyl hydroxyethylcellulose](724-ethyl-hydroxyethylcellulose.md) |
| Polyethylene glycol 400, povidone, crospovidone, colloidal silicon dioxide, magnesium stearate, sugar spheres, lactose–starch filler | Gaps. `quartz-sand-1` is washed sand, a different material from colloidal silica |

Compared with the originator's bead patent, which sprays from methylene chloride and ethanol [4],
this recipe replaces the chlorinated solvent with two solvents the library already makes. That, and
the fact that its charges are documented, is why it was chosen as the basis.

## Open points, in the order they block a folder

1. **Commercial scale.** A production batch size for a pellet line, and tablets or dosages per year
   for an identified plant. The only documented batch is 5,750 doses in a bench-scale coater, so
   every equipment and utility figure would be an extrapolation today.
2. **The solvent loop.** Whether the fluid-bed exhaust is condensed and the acetone–alcohol mixture
   re-used, or oxidised. This decides both the purchase figure (1.284 kg of acetone and 95 % alcohol
   per 1,000 tablets) and the emission figure, and no sourced value exists.
3. **Losses the balance cannot close.** Agglomeration during the *sub-coating* step, which Table 5.1
   does not report for this solvent ratio, and rejection at compression, fines, sampling and line
   clearance. Each one raises the purchase column, which is a lower bound until they are known.
4. **The strength of the alcohol.** Whether the charged "Alcohol 95%" is 95 % by mass or by volume.
   The three-percentage-point difference applies to **the purchased alcohol**, not to the mixed
   spray solutions: on the **ASSUMED** 92 % w/w reading, the 568.4 g of alcohol bought per 1,000
   released tablets carries 522.9 g of ethanol instead of 540.0 g and 45.5 g of water instead of
   28.4 g (*calculated*), so the organic total falls from 1.256 to 1.239 kg and the ethanol removal
   duty from 98.93 % to 98.89 %. Inside a spray solution the shift is smaller still, scaled by the
   alcohol's share of that solution — 40 % of the rate-controlling solvent and 37.5 % of the
   sub-coat solvent (*calculated*), so about 1.2 and 1.1 percentage points of ethanol respectively.
   No conclusion in this brief turns on it.
5. **Release and in-process specification.** The approved dissolution criteria, the filed
   residual-solvent limits, and the pellet size distribution and friability.
6. **The marketed formulation.** Quantities for the marketed product, including the outer film
   coat, if the entry is ever to represent a specific product rather than a published example.

## Recommendation

**Keep P3, and open no process folder yet.** The product class is unambiguously commercial, the
boundary is clean, and — unlike at the first draft of this brief — the formulation is now
documented end to end, with two quantified process losses. What is still missing is the scale:
every charge here comes from a bench-scale batch of 5,750 doses, and a Tier-0 entry would have to
invent a production batch size, an air rate and a solvent-recovery scheme to get from here to a
flowsheet. Source items 1 and 2 before opening a folder. If they arrive, this is a worthwhile
entry: a batch dosage-form train whose dominant flow is a solvent that is removed three times and
whose release specification fixes how completely, which is a different shape of problem from every
continuous flowsheet in the library.

## Source register

1. [DailyMed SPL, metoprolol succinate extended-release tablets, Granules India Limited](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=aec38606-2009-4933-b9d7-5031be85e898)
   (set id `aec38606-2009-4933-b9d7-5031be85e898`, SPL effective 2026-10-07, label revision 03/2023,
   ANDA 216916, NDC 62207-140 to -143; read through the public DailyMed v2 API on 2026-12-31). Used
   for: strengths and their tartrate equivalents, the pellet architecture, the inactive-ingredient
   identities, the labelled manufacturer and its address, the organisation identifiers, the
   dissolution-specification note and the 1992 initial US approval. Public label; facts only, no
   text reproduced.
2. [EP 1 842 534 A1, "Metoprolol succinate extended release tablets and methods for their
   preparation"](https://data.epo.org/publication-server/rest/v1.2/patents/EP1842534NWA1/document.pdf)
   (Teva Pharmaceutical Industries Ltd., application 06252598.5, filed 18 May 2006, priority
   24 February 2006, published 10 October 2007, Bulletin 2007/41). Read
   by us as the PDF served by the EPO publication server on 2026-12-31 and extracted locally, so
   every number taken from it is from the document itself. Used for: the working example's charges
   and process solvents (Table 6.1), the manufacturing sequence and its air temperatures and flows,
   the agglomeration rejection percentages by solvent composition (Table 5.1), the assay against
   drug particle size (Table 4.1), the per-unit formulations (Tables 1.1 and 3.1), the dissolution
   target and profile, and the strengths. Published patent application; facts and numbers only, no
   text reproduced.
3. ICH Q3C(R8), *Impurities: guideline for residual solvents*, Step 4 text, read from the public PDF
   at `database.ich.org` on 2026-12-31. Used for: the Class 3 position on acetone, ethanol and
   2-propanol (§4.3), the Class 2 entry for dichloromethane (PDE 6.0 mg/day, 600 ppm) used only for
   comparison, and the Option 1 and Option 2 method (§3.3). Public guideline; numbers and section
   references only. [The EMA page for the same guideline](https://www.ema.europa.eu/en/ich-q3c-r8-residual-solvents-scientific-guideline)
   gives its adopted status and 20 November 2021 effective date, and records a Q3C(R10) Step 2b
   draft in consultation from 11 December 2026 to 11 February 2027 that revisits the dichloromethane
   PDE.
4. [US 4,957,745 A, "Pharmaceutical preparation"](https://patents.google.com/patent/US4957745A/en)
   (priority 1985-10-11, granted 1990-09-18). Used only for the statement that the originator bead
   route sprays from methylene chloride and ethanol and that the ethylcellulose membrane can also be
   applied as a latex. **None of its example amounts is used**: they fall past the truncation point
   of the page reader we could use, and no verbatim copy was obtainable (see [6]). Expired public
   patent; facts only.
5. DailyMed v2 label API, `spls.json?drug_name=metoprolol%20succinate`, queried 2026-12-31: 221
   records, database published 2026-12-30. Our own count of a public API response.
6. **OPEN — what we could not reach.** `patents.google.com` answered our crawler with HTTP 503 and
   `uspto.report` with HTTP 403, so no verbatim copy of [4]'s examples was obtained;
   `freepatentsonline.com` answered HTTP 403; `granulesindia.com` serves its facilities page as
   script only, with no capacity text in the response; the manufacturer's exchange filing on
   `nsearchives.nseindia.com` timed out twice; and the drug-statistics database at `clincalc.com`
   returned no record under the product names we tried, so no prescription or unit figure is cited.
   Each refusal is recorded here and was not retried behind another identity.
7. [Kirk-Othmer, *Drug Delivery Systems*](https://doi.org/10.1002/0471238961). Title pointer from
   the issue only. **Unread**; no content or value from it enters this brief.
