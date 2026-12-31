# Drug delivery systems: metoprolol succinate extended-release tablet (coated-pellet system)

Discovery brief for [#1328](https://github.com/ChemE-as-Code/process-library/issues/1328) · P3 ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**Unreviewed.** No process ID is reserved; no folder, registry, coverage, LCI, schema or ADR change
belongs to this brief. Calculation maturity and review are **not assessed**.

**Selected product: metoprolol succinate extended-release film-coated tablets, 190 mg of metoprolol
succinate per tablet (the strength labelled as equivalent to 200 mg of metoprolol tartrate), built
as a multiple-unit pellet system (MUPS)** — drug layered on inert cores, each pellet given a
water-insoluble ethylcellulose membrane, the pellets compressed into a tablet and film-coated.
Sources were read on 2026-12-31. Numbers in square brackets point to the
[source register](#source-register); **ASSUMED** marks a screening choice, **OPEN** a fact we could
not source, and *calculated* our own arithmetic.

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

- **This is a solvent plant, not a powder plant.** On the screening formulation below, 1,000 tablets
  weigh 0.585 kg but carry about 1.52 kg of charged organic solvent (*calculated*), roughly
  **2.6 kg of solvent per kg of dosage form**, almost all of it dichloromethane in the drug-layering
  and membrane-coating steps. Recovery or oxidation of the coater and dryer exhaust — not
  compression — sets the energy and emission profile.
- **The release specification sets a very high solvent-removal duty.** The ICH Q3C Option 1 limit
  for dichloromethane, 600 ppm, allows 0.351 mg per 0.585 g tablet (*calculated* from [3]), against
  about 1,124 mg charged per tablet: **99.969 % removal** (*calculated*). Even the least demanding
  reading, Option 2 at one tablet a day, needs 99.47 %.
- **The quantitative formulation could not be verified and is the first thing to source.** The
  marketed excipient identities are confirmed from a public label [1], and the architecture and the
  blend ratio from the originator patent's readable text [2], but every per-batch amount in that
  patent sits past the point where our page reader truncated, and both routes we tried to a verbatim
  copy refused our crawler ([2], [6]). The balance below is therefore a **frame with ASSUMED
  loadings**, not a formulation.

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
| Excipients named on the label | Acetyl tributyl citrate, carnauba wax, colloidal silicon dioxide, ethylcellulose, glyceryl dibehenate, hydroxypropyl cellulose, hypromellose, microcrystalline cellulose, polyethylene glycol, sodium stearyl fumarate, titanium dioxide | Label [1] |
| Quantities of excipients | Not stated on the label | **OPEN** |
| Release test | The label notes that the approved dissolution specification differs from the USP one; the numeric acceptance criteria are not in the label | **OPEN** |
| Residual solvent limits | Dichloromethane: Class 2, PDE 6.0 mg/day, Option 1 limit 600 ppm. Ethanol, 2-propanol and acetone: Class 3, 50 mg/day or less (5,000 ppm under Option 1) acceptable without justification, higher amounts possible if realistic for GMP manufacture | ICH Q3C(R8) [3] |
| Initial US approval of the dosage form | 1992 | Label [1] |

The ICH Option 1 concentration limit is derived as 1000 × PDE (mg/day) ÷ dose (g/day) with an
assumed 10 g daily product mass; Option 2 instead applies the PDE to the actual maximum daily dose
and requires evidence that the solvent was reduced to the practical minimum [3]. A Step 2b draft of
Q3C(R10), in consultation from 11 December 2026 to 11 February 2027, revisits the dichloromethane
PDE [4], so the 6.0 mg/day figure should be re-checked before it is used for design.

## Route screen

Candidate dosage forms for "drug delivery systems", with what each one can be shown to make at
commercial scale.

| Candidate | Demonstrated scale | Decision |
| --- | --- | --- |
| **Coated-pellet (MUPS) extended-release tablet — selected** | Named plant: Granules India Limited, Hyderabad-500 081, India, manufacturing metoprolol succinate ER tablets for Granules Pharmaceuticals Inc., Chantilly, Virginia, under NDC 62207-140 to -143 [1]. The dosage form has been marketed in the US since 1992 [1]. A query of the DailyMed label API on 2026-12-31 returns **221 current label records** for the drug name "metoprolol succinate" [5], i.e. many label holders and repackagers of the same dosage form. Plant capacity in tablets or dosages per year is **OPEN**: the manufacturer's facilities page serves no text to our crawler and its exchange filing timed out ([6]) | **Selected.** Established route, named plant, excipient identities public, architecture and blend ratio in an expired patent [2], solvents that are library products or a known library gap |
| Matrix extended-release tablet (hydrophilic polymer matrix) | Same plant class and same equipment train as the selected route, minus the pellet-coating line. No separate named plant or output was sourced: **OPEN** | Not selected, but the closest second. It would share the compression and film-coating steps and drop the organic-solvent coating, which is exactly the interesting part here |
| Osmotic-pump extended-release tablet | **OPEN.** No named plant, capacity or unit output sourced | Not selected. The semipermeable cellulose-acetate coat is also applied from solvent, so it adds little new chemistry over the selected route, and no quantitative open formulation was found |
| PLGA microsphere depot injectable | **OPEN.** Open sources we reached describe the technology as hard to scale and cite gram-to-kilogram GMP pilot batches rather than plant output; no named plant with a capacity was sourced | Not selected. Aseptic, low-tonnage, and the polymer would be purchased, so the flowsheet reduces to emulsification, solvent extraction and lyophilisation with the hardest data gaps of the set |
| Transdermal patch | **OPEN.** The market-leading manufacturer names its sites but publishes no annual patch output | Not selected. Web-coating and laminating equipment has no counterpart in the library |
| Liposomal injectable | **OPEN.** No named plant, capacity or unit output sourced | Not selected. Lipid identities and quantities are proprietary; nothing could be anchored |

Prescriptions or units sold per year for the selected product were not sourced: the drug-statistics
database we tried has no record under the names we used [7]. **OPEN.**

## Gate-to-gate boundary

**In:** receipt of drug substance and excipients, drug layering, membrane coating, drying, blending,
compression, film coating, polishing, in-process and release testing, solvent handling and the
abatement or recovery of coater and dryer exhaust.

**Out, explicitly:** manufacture of the drug substance (see [#767](767-metoprolol.md)), manufacture
of any excipient, GMP systems (qualification, cleaning validation, environmental monitoring,
documentation), primary and secondary packaging, serialisation, distribution, and all clinical,
bioequivalence and medical content. Nothing in this brief is a statement about a product's quality,
safety or performance.

| Stream | Content |
| --- | --- |
| Purchased in | Metoprolol succinate USP; inert cores (colloidal silicon dioxide per the label [1]; the patent sprays the drug onto silicon dioxide cores [2]); hydroxypropyl cellulose; ethylcellulose; hypromellose; acetyl tributyl citrate; microcrystalline cellulose; sodium stearyl fumarate; glyceryl dibehenate; polyethylene glycol; titanium dioxide; carnauba wax; dichloromethane; ethanol; isopropanol; purified water |
| Product out | Released extended-release film-coated tablets |
| Co-product out | None. A pellet system has no saleable side stream |
| Solvent streams | Coater and dryer exhaust laden with dichloromethane, ethanol and isopropanol, and the condensate or scrubber liquor from it. Whether the plant recovers and re-uses the solvent or destroys it is **OPEN** and decides most of the inventory |
| Reject streams | Out-of-size pellets and fines from the fluid bed, out-of-weight or damaged tablets, line clearance and sampling losses, cleaning washings carrying drug substance and polymer |
| Aqueous waste | Granulation and film-coating condensate, equipment washings |

## Screening balance per 1,000 released tablets

Anchors: 190 mg of metoprolol succinate per tablet [1]; the drug sprayed onto silicon dioxide cores
and the coated beads mixed with the additives **in equal portions** with a lubricant at 0.1 %, then
compressed and pan-coated [2]. Everything else below is **ASSUMED**, because the patent's per-batch
amounts could not be read verbatim ([2], [6]). The arithmetic uses the mass of one tablet and is
multiplied by 1,000; figures are rounded for display but computed unrounded.

**ASSUMED** loadings: binder at 5 % of the drug mass; the inert core at 20 % of the uncoated bead;
the membrane at 12 % of the coated bead, split 76:18:6 ethylcellulose, hypromellose and acetyl
tributyl citrate; a film coat at 3 % of the tablet core, split 4:1:1 hypromellose, polyethylene
glycol and titanium dioxide; a wax polish at 0.05 %.

*Calculated* chain: layered solids = 190 + 0.05 × 190 = **199.5 mg**; uncoated bead =
199.5 ÷ 0.80 = **249.4 mg**, of which **49.9 mg** is core; coated bead = 249.4 ÷ 0.88 =
**283.4 mg**, of which **34.0 mg** is membrane; additive granules, in equal portions, **283.4 mg**;
lubricant = 0.001 × (283.4 + 283.4) = **0.57 mg**; tablet core = **567.3 mg**; film coat =
0.03 × 567.3 = **17.0 mg**; wax = **0.28 mg**; **tablet = 584.6 mg**, so 1,000 tablets weigh
**0.585 kg** and the drug is 32.5 wt% of it.

| Component, per 1,000 tablets | kg | Basis |
| --- | ---: | --- |
| Metoprolol succinate | 0.190 | Label [1] |
| Hydroxypropyl cellulose (layering binder) | 0.010 | ASSUMED 5 % of drug |
| Colloidal silicon dioxide (cores) | 0.050 | ASSUMED 20 % of uncoated bead |
| Ethylcellulose | 0.026 | ASSUMED membrane split |
| Hypromellose (membrane) | 0.006 | ASSUMED membrane split |
| Acetyl tributyl citrate | 0.002 | ASSUMED membrane split |
| Additive granules (microcrystalline cellulose, glyceryl dibehenate and the rest) | 0.283 | Equal portions [2]; the internal split is **OPEN** |
| Sodium stearyl fumarate | 0.001 | 0.1 % lubricant [2]; the patent uses magnesium stearate, the marketed product sodium stearyl fumarate [1] |
| Film coat (hypromellose, polyethylene glycol, titanium dioxide) | 0.017 | ASSUMED 3 % and 4:1:1 |
| Carnauba wax | 0.0003 | ASSUMED 0.05 % |
| **Tablet mass** | **0.585** | *Calculated* sum |

**Solvents charged** (**ASSUMED** 15 wt% solids in a 70:30 dichloromethane–ethanol layering
suspension, 8 wt% solids in an 85:15 dichloromethane–isopropanol membrane solution, 25 wt% water on
the additive granules and 12 wt% solids in the aqueous film coat):

| Stream, per 1,000 tablets | kg | *Calculated* as |
| --- | ---: | --- |
| Dichloromethane, drug layering | 0.791 | 0.1995 × (85/15) × 0.70 |
| Ethanol, drug layering | 0.339 | 0.1995 × (85/15) × 0.30 |
| Dichloromethane, membrane | 0.332 | 0.0340 × (92/8) × 0.85 |
| Isopropanol, membrane | 0.059 | 0.0340 × (92/8) × 0.15 |
| **Organic solvent total** | **1.522** | 2.60 kg per kg of dosage form |
| Purified water, granulation and film coat | 0.196 | 0.25 × 0.283 + 0.017 × (88/12) |

### Residual solvent, losses and rejects

- **Residual dichloromethane.** Option 1 allows 600 ppm [3], i.e. 600e-6 × 0.5846 g = **0.351 mg per
  tablet** (*calculated*), against **1,124 mg charged** per tablet, so **99.969 %** of the charged
  dichloromethane must leave in the exhaust or be destroyed, and only 0.031 % may stay in the solid.
  Under Option 2 at an **ASSUMED** maximum of one tablet a day, the PDE of 6.0 mg/day corresponds to
  about 10,300 ppm (*calculated*) and 99.47 % removal, but Option 2 requires demonstrating the
  practical minimum [3], and the label's maximum daily dose was not read, so the maximum daily
  number of tablets is **OPEN**.
- **Residual ethanol and isopropanol.** Class 3 [3]: 5,000 ppm, i.e. 2.9 mg per tablet each
  (*calculated*), is acceptable without justification, so they are a drying question rather than a
  release risk.
- **Coating losses.** **ASSUMED** 90 % spray efficiency, which raises the membrane solids and the
  solvent charged by 11.1 % (*calculated*: 1/0.90) and sends the rest to the filter and the walls.
  No measured coating efficiency, spray rate, inlet temperature or air volume was sourced: **OPEN**,
  and this is the figure the solvent inventory is most sensitive to.
- **Reject rate.** **OPEN.** No sourced figure for out-of-size pellets, fines, out-of-weight tablets
  or line-clearance losses. For screening we would carry an **ASSUMED** 2 % of tablets rejected and
  2 % of pellets off-specification, giving 1,042 tablets to be started for 1,000 released
  (*calculated*: 1/0.98²), but nothing supports those two numbers.
- **Aqueous-dispersion alternative.** The patent notes that the ethylcellulose membrane can also be
  applied as a latex [2]. That would remove the membrane dichloromethane entirely — 0.332 kg per
  1,000 tablets, 22 % of the organic charge — at the price of a longer, more delicate drying step.
  Worth screening as a second variant if a folder is opened.

## Fit with the library

| Input | Library status |
| --- | --- |
| Metoprolol succinate | Drug-substance sourcing brief exists, [#767](767-metoprolol.md). No process folder |
| Isopropanol | `isopropanol-1` (direct hydration of propylene) |
| Ethanol | `ethanol-1`, `bioethanol-1`, `bioethanol-sugarcane-1`, `cellulosic-ethanol-1` |
| Titanium dioxide | `titanium-dioxide-1` |
| Dichloromethane | Known library **gap**: `polycarbonate-1` already buys its dichloromethane from outside the library. This brief would be a second consumer of the same gap |
| Microcrystalline cellulose, hypromellose, hydroxypropyl cellulose, ethylcellulose | Not covered as products. There is a discovery brief for [ethylcellulose](723-ethylcellulose.md) and one for [ethyl hydroxyethylcellulose](724-ethyl-hydroxyethylcellulose.md); cellulose ethers at this purity are otherwise a gap |
| Colloidal silicon dioxide | Gap. `quartz-sand-1` is washed sand, a different material |
| Acetyl tributyl citrate, glyceryl dibehenate, sodium stearyl fumarate, polyethylene glycol, carnauba wax | Gaps |

That is the reason for choosing this dosage form over the microsphere, patch and liposome
candidates: its two bulk solvents are a library product and a gap the library already carries, and
its drug substance is the one API in the library with a sourcing brief.

## Open points, in the order they block a folder

1. **The formulation.** Per-batch or per-tablet amounts for the layering suspension, the membrane
   and the tablet blend. Every loading in the balance above is ASSUMED. A verbatim copy of the
   originator patent's examples, or any other open formulation with quantities, settles it.
2. **Coating efficiency and the solvent loop.** Measured spray efficiency, and whether the exhaust
   is condensed and the solvent re-used or sent to thermal oxidation. This decides both the purchase
   figure and the emission figure, and no sourced value exists.
3. **Plant scale.** Tablets or dosages per year for a named finished-dosage plant, and a batch size
   for a pellet line. Needed before any capacity or utility figure can be written.
4. **Release and in-process specification.** The approved dissolution criteria, the residual-solvent
   acceptance criteria actually filed, and the pellet size distribution.
5. **Reject and recovery rates** for pellets, tablets and cleaning losses.

## Recommendation

**Keep P3, and do not open a process folder yet.** The product class is unambiguously commercial and
the boundary is clean, but the one thing a Tier-0 entry needs — quantities — is entirely
unverified here, and inventing them would put ASSUMED numbers in front of a real medicine. Source
item 1 and item 2 above first. If they come in, this is a worthwhile entry: a batch dosage-form
train whose dominant flow is a solvent, with a release specification that fixes the removal duty to
four decimal places, which is a different shape of problem from every continuous flowsheet in the
library. If they do not, the matrix extended-release tablet is the fallback candidate, because an
aqueous route needs fewer unsourced numbers.

## Source register

1. [DailyMed SPL, metoprolol succinate extended-release tablets, Granules India Limited](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=aec38606-2009-4933-b9d7-5031be85e898)
   (set id `aec38606-2009-4933-b9d7-5031be85e898`, SPL effective 2026-10-07, label revision 03/2023;
   read through the public DailyMed v2 API on 2026-12-31). Used for: strengths and their tartrate
   equivalents, the pellet architecture, the inactive-ingredient identities, the manufacturer and
   site, the NDC codes and the 1992 initial US approval. Public label; facts only, no text
   reproduced.
2. [US 4,957,745 A, "Pharmaceutical preparation"](https://patents.google.com/patent/US4957745A/en)
   (priority 1985-10-11, granted 1990-09-18). Used for: the bead architecture (metoprolol salt
   sprayed onto silicon dioxide cores, ethylcellulose or ethylcellulose–hypromellose membrane), the
   0.4–0.63 mm coated-bead fraction, the equal-portions blend with 0.1 % lubricant, pan film
   coating, the fluidised bed, the latex alternative and the 190 mg preparation of its example 4.
   **The examples' amounts were not used**: they fall past the truncation point of the page reader,
   and we could not obtain a verbatim copy (see [6]). Expired public patent; facts only.
3. ICH Q3C(R8), *Impurities: guideline for residual solvents*, Step 4 text, read from the public PDF
   at `database.ich.org` on 2026-12-31. Used for: the Class 2 entry for dichloromethane
   (PDE 6.0 mg/day, 600 ppm), the Class 3 position on ethanol, 2-propanol and acetone (§4.3), and
   the Option 1 and Option 2 method (§3.3). Public guideline; numbers and section references only.
4. [EMA scientific-guideline page for ICH Q3C(R8)](https://www.ema.europa.eu/en/ich-q3c-r8-residual-solvents-scientific-guideline).
   Used for: the adopted status and 20 November 2021 effective date of R8, and the existence of the
   Q3C(R10) Step 2b draft in consultation from 11 December 2026 to 11 February 2027 that revisits
   the dichloromethane PDE. Public page; facts only.
5. DailyMed v2 label API, `spls.json?drug_name=metoprolol%20succinate`, queried 2026-12-31: 221
   records, database published 2026-12-30. Our own count of a public API response.
6. **OPEN — what we could not reach.** `patents.google.com` answered our crawler with HTTP 503 and
   `uspto.report` with HTTP 403, so no verbatim copy of [2]'s examples was obtained; the ICH and EMA
   PDFs of [3] carry no extractable text layer for the page reader, which is why that document was
   read locally instead; `granulesindia.com` serves its facilities page as script only, with no
   capacity text in the response; the manufacturer's exchange filing on `nsearchives.nseindia.com`
   timed out twice; `freepatentsonline.com` answered HTTP 403; and the drug-statistics database at
   `clincalc.com` has no record under the product names we tried [7]. Each refusal is recorded here
   and was not retried behind another identity.
7. ClinCalc DrugStats (`clincalc.com/DrugStats`), queried 2026-12-31: no record returned for the
   names used, so no prescription or unit figure is cited.
8. [Kirk-Othmer, *Drug Delivery Systems*](https://doi.org/10.1002/0471238961). Title pointer from
   the issue only. **Unread**; no content or value from it enters this brief.
