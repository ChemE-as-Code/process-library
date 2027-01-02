---
stage: design-brief/v1
issue: 1181
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: catalysts
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: absent
---
# Rhodium/triphenylphosphine catalyst solution for propylene hydroformylation

[Issue #1181](https://github.com/ChemE-as-Code/process-library/issues/1181) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Recommendation: model 1 t of ready-to-charge catalyst solution holding 275 ppm rhodium and 7.5 wt% triphenylphosphine (TPP),
starting from refined rhodium metal.** The library's consumer is `oxo-butanols-1`.

- **One tonne of solution** takes 0.278 kg of rhodium and 78.2 kg of TPP. The rest is butyraldehyde and a heavy ester solvent.
- **Rhodium make-up is a sensitivity case, not a correction.** One patent adds 0.5–3 g of fresh rhodium per tonne of propylene (1). Applied to
  `oxo-butanols-1`, that is 33–199 kg/a of fresh metal added, read here as gross replenishment (*calculated*). The entry counts 0.109 kg/a as metal *lost*. The two figures measure different things under
  different operating conditions, so the comparison does **not** show that the entry is too low. The net loss is **OPEN** ([details](#make-up-rate)).
- **Largest gaps:** the ligand make-up rate, plant energy, and proof that the finished solution is sold as such.

This is an unreviewed discovery brief, not a design. Maturity is **not assessed** and no process ID is reserved.
Numbers in parentheses point to the [sources](#sources). **ASSUMED** marks our own choice, **OPEN** a gap, and *calculated*
our own arithmetic from the [script](#calculation). t is a metric tonne; ppm is by mass.

## Why this catalyst

"Homogeneous catalysis" is a family of processes, not a product. We looked for one catalyst that a library process consumes and that open
sources describe from metal to finished charge.

| Candidate | Library consumer | Decision |
| --- | --- | --- |
| **Rhodium with TPP in organic solution** | `oxo-butanols-1` | **Selected.** Open recipes for the precursor (2) and the solution (3) |
| Rhodium with sulfonated TPP (TPPTS) in water | `n-butyraldehyde-1`, `2-ethylhexanol-1` | Main variant. Same metal, but another ligand and no organic solvent |
| Iridium/ruthenium with iodide | `acetic-acid-1` | Not selected. The entry has no sourced metal loss |
| Palladium with TPP | `ibuprofen-1` | Not selected. The amounts are already counted per batch |
| Cobalt and manganese acetates with bromide | `terephthalic-acid-1` | Not selected. Simple salts, close to brief #776 |
| Supported metallocene | `lldpe-1` (possible) | Covered by [brief #1088](1088-metallocene-catalysts.md) |

**Correction to the issue plan.** It names `n-butyraldehyde-1` and `2-ethylhexanol-1` as users of the rhodium/TPP solution. Their design
files specify the water-soluble TPPTS catalyst instead. Only `oxo-butanols-1` uses rhodium with TPP.

## Product

| Item | Reference case | Basis |
| --- | --- | --- |
| Functional unit | 1,000 kg of catalyst solution, drummed under nitrogen, at the plant gate | Proposed |
| Rhodium | 275 ppm, so 0.275 kg | (3, Example 5) |
| Free TPP | 7.5 wt% | (3, Example 5) |
| Butyraldehyde | 10 wt% | (3, Example 5) |
| Solvent | 2,2,4-Trimethylpentane-1,3-diol monoisobutyrate, about 82 wt% | (3, Example 5); by difference |
| Rhodium precursor | Hydridocarbonyltris(triphenylphosphine)rhodium(I), RhH(CO)(TPP)3, 11.2% Rh | (2) |

**What is really traded is OPEN.** We found no open evidence that the finished solution is sold. A plant may buy the solid precursor and TPP and
mix them on site. The solid is therefore kept as an internal product with its own balance, so it can become the functional unit instead.

**Is the composition typical?** Four used solutions from continuous propylene units held 183–387 ppm rhodium and 11–17% TPP (4, Examples I–IV). A later patent
puts industrial practice at 10–12% TPP (5, background). The reference case is therefore low on ligand; 12% is a sensitivity case.

**Scale evidence.** The same patent charged a 400 L reactor with about 163 kg of a similar solution (3, Example 3). We do not use that recipe: its 13.6 kg of TPP is
8.3% of the charge, but the text says 7.5%. The masses in Example 5 agree with its percentages (*calculated*).

## Boundary

| Stage or stream | Position | Treatment here |
| --- | --- | --- |
| Precursor salt: rhodium dissolved in hydrochloric acid and chlorine | **Inside** | Stoichiometric chlorine only; excess **OPEN** |
| Complexation with TPP and carbon monoxide; filtration, washing, drying | **Inside** | [Balance 1](#balance-1-precursor) |
| Ethanol recovery | **Inside** | Recovery and energy **OPEN** |
| Ligand addition: TPP dissolved with the precursor in aldehyde and ester | **Inside** | [Balance 2](#balance-2-solution) |
| Make-up blending, final filtration, packing under nitrogen | **Inside** | Losses **ASSUMED** zero |
| Refined rhodium, TPP, butyraldehyde, ester solvent | Entering, purchased | Quantified below |
| Potassium hydroxide, ethanol, chlorine | Entering, purchased | Quantified below; ethanol before any recycle |
| Hydrochloric acid, carbon monoxide, nitrogen, wash water, utilities | Entering, purchased | Mostly **OPEN** |
| Catalyst solution | Leaving, **product** | 1,000 kg |
| Mother liquor: potassium chloride, excess alkali, TPP and its oxide, traces of rhodium | Leaving, waste | Rhodium **ASSUMED** sent to a reclaimer |
| Wash water; vent gas with carbon monoxide | Leaving, waste | Treatment **OPEN** |
| Mining and refining of platinum group metals | **Outside** | Brief #1141 |
| Ligand synthesis | **Outside** | Brief #1656 |
| The consuming plant's reactor loop | **Outside** | `oxo-butanols-1` |
| Reclaiming rhodium from spent solution | **Outside** | No owner |

There is no co-product. Rhodium enters as new metal. Rhodium that comes back from a reclaimer is a separate input and must not be credited twice.

## Precursor routes

| Route | Evidence | Decision |
| --- | --- | --- |
| **A. RhH(CO)(TPP)3 in one pot from rhodium chloride, TPP, potassium hydroxide and carbon monoxide in ethanol** | 927 g per batch, about 99% yield on rhodium (2, Embodiment 1) | **Selected** |
| B. Rh(acac)(CO)(TPP) from rhodium chloride, acetylacetone, carbon monoxide and TPP | US 9,163,045 B2 describes it. We could not open the full text, so no figure is used | Alternative, **OPEN** |
| C. Rh(acac)(CO)(TPP) from RhCl(CO)(TPP)2 | 95.7% conversion on 2 g; 85% of the rhodium when the feed came from spent catalyst (6, Examples 1 and 3) | Recycling variant |

"acac" is acetylacetonate. **Why route A:** we could read a complete recipe, it isolates no intermediate, and the same complex is the catalyst in the propylene
example of (1). The 163 kg charge in (3) used Rh(acac)(CO)(TPP) and Example 5 used Rh(acac)(CO)2. Replacing them with an equal amount of rhodium as
RhH(CO)(TPP)3 is **ASSUMED** to give the same working catalyst.

## Balance 1: precursor

**Basis:** Embodiment 1 of (2), scaled to the 2.455 kg of precursor needed for one tonne of solution.

| Stream | Batch | Per t of solution |
| --- | ---: | ---: |
| Rhodium, as chloride solution with about 20% Rh | 105 g Rh in 525 g | 0.278 kg Rh in 1.39 kg |
| TPP | 1,200 g | 3.18 kg |
| Potassium hydroxide | 591 g | 1.57 kg |
| Ethanol, including rinses and cake wash | 9.35 L | 24.8 L |
| Carbon monoxide | Sparged for 8–16 h, amount not stated | **OPEN** |
| Wash water | Not stated | **OPEN** |
| **Precursor** | **927 g** | **2.455 kg** |

- **Yield check:** 927 × 0.112 / 105 = 98.9%, against the stated 99%. The pure complex holds 11.2% rhodium, so the assay also fits.
- **Excess ligand:** 66% of the TPP ends in the product. The other 1.08 kg per tonne of solution leaves in the liquor, as TPP or its oxide.
- **Salt:** 0.8–1.2 kg of potassium chloride, for 4 to 6 mol of chloride per mol of rhodium, the range given for such solutions (2, ¶0054).
- **Rhodium loss:** 0.003 kg. **ASSUMED** to go to a reclaimer with the liquor.
- **Chlorine to dissolve the metal:** 0.29 kg, from Rh + 1.5 Cl2 → RhCl3. The patent names the method (2, ¶0056) but gives no consumption. The excess of chlorine and acid is **OPEN**.

## Balance 2: solution

**Basis:** 1,000 kg of solution. Losses in blending are **ASSUMED** zero.

| In | kg | Status |
| --- | ---: | --- |
| RhH(CO)(TPP)3 | 2.455 | *Calculated*: 0.275 / 0.112 |
| TPP | 75.0 | (3) |
| Butyraldehyde | 100.0 | (3) |
| Ester solvent | 822.5 | By difference |
| **Total** | **1,000.0** | |

The total closes by construction, so it proves nothing. TPP for both steps is 75.0 + 3.18 = **78.2 kg**.

**The solvent matters for the first fill only.** The plant forms heavy aldehyde condensation products itself, and these serve as the solvent (1, ¶0017). Make-up can then be just rhodium,
a little aldehyde and TPP. In (1) the fresh rhodium was the 2-ethylhexanoate in butyraldehyde, not our precursor.

## Energy and climate screening

| Item | Per t of solution | Status |
| --- | ---: | --- |
| Heating the blend by 35 K | 70 MJ | **ASSUMED** heat capacity of 2.0 kJ/(kg K) and temperature rise |
| Ethanol recovery, reflux, vacuum drying, stirring, nitrogen | | **OPEN**: no source found |
| Upstream CO2 of the rhodium | 9,760 kg | *Calculated*: 0.278 kg × 35,100 kg/kg, the open library value for `rhodium` |
| Value of the contained rhodium | 51,000 USD | *Calculated* at 5,800 USD per troy ounce, the USGS estimate for 2025 (7) |

The rhodium figure covers climate change only and uses a 2008 production mix. Even so, the metal supply matters far more than blending heat, so **the first
priority is the rhodium quantity, not plant energy**.

## Make-up rate

This section is a **sensitivity calculation**. It does not estimate the net metal loss of `oxo-butanols-1`.

**One open source gives a fresh-rhodium rate for propylene.** We treat it as gross replenishment (**ASSUMED**; see limit 2). It adds 0.5–3 ppm of fresh rhodium, based on propylene fed, and 0.5–1 ppm more if the
recycled catalyst is not filtered (1, ¶0047–0048). The catalyst is rhodium with TPP in heavy aldehyde products.

Applied to `oxo-butanols-1`, which feeds 8,290.5 kg/h of propylene and makes 13,650.8 kg/h of crude aldehyde for 8,000 h/a (*calculated*):

| Case, and what it measures | Rhodium, g per t aldehyde | Rhodium, kg/a | CO2 if none is recovered, kg per t aldehyde |
| --- | ---: | ---: | ---: |
| Entry today: metal lost, assumed bound | 0.001 | 0.109 | 0.035 |
| Sensitivity, low: 0.5 ppm fresh rhodium added | 0.30 | 33 | 11 |
| Sensitivity, high: 3 ppm fresh rhodium added | 1.8 | 199 | 64 |

**A second gross figure has the same order.** In (3, Example 3) output fell from 384 to 145 mol/h in about 1,700 h. With a straight-line decline
(**ASSUMED**), the charge made 32 t of aldehyde. Discarding it then would use 1.5 g of rhodium per tonne. This too is metal charged, not metal lost: a spent charge can be reclaimed.

**Why the figures cannot be compared directly.** The entry's bound of 1 ppb describes metal lost. It comes from a secondary source about the *aqueous* process, and the
entry's files mark its transfer to this route as an assumption. The patent rate also covers fresh metal added because the catalyst loses activity, and metal that leaves
for recovery. Net loss is what remains after recovered metal is returned, and no source read here gives it. **The entry's value is therefore neither confirmed nor refuted.**

**Four limits on the sensitivity case:**

1. **Different conditions.** The patent ran at 132 °C and 5 MPa with liquid recycle. `oxo-butanols-1` runs at 95 °C and 1.8 MPa and takes the aldehyde off as vapour. Milder operation
   probably needs less rhodium.
2. **Gross or net is OPEN.** The plant drains part of its catalyst and sends it out for rhodium recovery (1, ¶0040). The patent does not say whether the recovered metal counts as fresh.
3. **It is a claim for the invention**, not a year of plant data.
4. **Another patent reports no rhodium loss.** `2-ethylhexanol-1` records a 720 h run without loss (its `DESIGN.md`, SRC-3; not reopened here). Metal can stay in the vessel and
   still lose activity.

### Ligand

**No open source gives a TPP make-up rate.** Three estimates show the scale:

| Basis | TPP, kg per t aldehyde | Status |
| --- | ---: | --- |
| TPP leaves with rhodium at the loop's ratio of 80 mol per mol, 0.5–3 ppm Rh | 0.06–0.37 | *Calculated*; **ASSUMED** that all fresh rhodium replaces drained rhodium |
| The same, if a tenth of the loop's 100 ppm Rh is drained per pass | 1.2 | *Calculated* from the 90:10 split (1, ¶0043–0046); **ASSUMED** one pass per propylene feed |
| Charge discarded after 1,700 h | 0.42 | *Calculated* from (3, Example 3) |

They leave out oxidation and the conversion of TPP to propyldiphenylphosphine, which slows the catalyst. Used solutions held 0.3–0.9% of it, and one air treatment to remove it
oxidised 11–23% of the TPP (4, Examples I–IV). **Use 0.1–1 kg per tonne only as a sensitivity range (ASSUMED).**

## Library links

| Entry or brief | Relation | Gap or proxy today |
| --- | --- | --- |
| `oxo-butanols-1` | **Direct consumer** | `rhodium-loss`: 0.1092 kg/a, linked to the metal only, so precursor making is missing. `triphenylphosphine-make-up`: cut off, no rate |
| `n-butyraldehyde-1`, `2-ethylhexanol-1` | Consumers of the TPPTS variant | `rhodium-loss`: 0.1278 and 0.1448 kg/a on the same 1 ppb bound. `tppts-make-up`: cut off. The patent rate does **not** apply to them |
| `coverage.yaml` | Lists `lp-oxo` as a variant of n-butyraldehyde | No entry for this catalyst, TPP or rhodium as a product |
| `lci/mappings.yaml` | `rhodium` and `triphenylphosphine` exist | Rhodium is one CO2 figure; TPP is a Tier 0 estimate in the open variant. No entry for a rhodium compound |
| [#1656 triphenylphosphine](1656-triphenylphosphine.md) | Supplies the ligand; names TPPTS as a variant | No process yet |
| [#1141 platinum group metals](1141-platinum-group-metals-refining.md) | Supplies the metal. Our boundary starts at its refined rhodium | No process yet |
| [#776 cobalt](776-cobalt-refining.md) | No exchange. Cobalt is the older hydroformylation metal | None |
| [#1088 metallocene](1088-metallocene-catalysts.md) | Same kind of product: a metal complex sold as a catalyst. No shared stream | None |
| [#960 catalyst regeneration](960-spent-catalyst-regeneration.md) | Burns coke off solid catalysts. **Not** usable for a dissolved complex | None |
| [#1495 catalyst reclamation](1495-spent-hydroprocessing-catalyst-reclamation.md) | Recovers Mo, V, Ni and Co from solids. **Not** a proxy for rhodium recovery | Rhodium reclamation from spent solution has no owner |

**Suggested follow-up, not done here:** run 0.5–3 ppm of fresh rhodium on propylene as a sensitivity case beside `rhodium-loss` in `oxo-butanols-1`.
Keep the baseline until a net loss for low-pressure operation is sourced.

## Hazards

- **Carbon monoxide** is sparged for hours at atmospheric pressure: toxic and flammable. The vent needs treatment and the building gas detection.
- **Chlorine and hydrochloric acid** are needed to dissolve the metal. Keep them away from the ethanol step.
- **Ethanol** is held at reflux and evaporated in drying. Exclude air, which also oxidises TPP.
- **Rhodium** is worth about 190 USD per gram. Every liquor, filter and wash needs an assay.

## Open questions

1. Is the solution sold, or only the precursor and TPP? Which precursor do present producers use?
2. What are the net rhodium and TPP make-up of a low-pressure plant with vapour take-off, after reclamation?
3. How much carbon monoxide, wash water, nitrogen and energy does precursor making need?
4. What purity limits apply to chloride, iron and TPP oxide?
5. How much rhodium does a reclaimer return, and who carries its burden?

**Next step:** settle question 2 before building a process. If the net low-pressure rate is far below the patent's gross rate, this product matters little and can stay a small
linked activity.

## Calculation

```python
RH, TPP, HYD, ACAC2, ALD = 102.906, 262.292, 918.80, 258.03, 72.107   # g/mol
# recipe checks: source 3, examples 5 (g) and 3 (kg)
print(0.416 * RH / ACAC2 / 600.416 * 1e6, 45 / 600.416, 13.6 / (0.228 + 13.6 + 26.4 + 122.8))
# precursor: source 2, embodiment 1, scaled to 0.275 kg Rh in the solution
pre = 0.275 / 0.112
f = pre / 0.927                                       # batches per t of solution
rh = 0.105 * f
kept = 3 * 0.927 / HYD * TPP                          # kg TPP in the product of one batch
print(pre, rh, 1.2 * f, 0.591 * f, 9.35 * f, (1.2 - kept) * f, 75 + 1.2 * f)
print(0.927 * 0.112 / 0.105, rh / RH * 1.5 * 70.906, [rh / RH * n * 74.551 for n in (4, 6)])
print(rh * 35100, 0.275 * 5800 / 31.1035 * 1000)      # kg CO2, USD
# make-up in oxo-butanols-1
c3, ald = 8290.5, 13650.8                             # kg/h, streams S1 and S10
for ppm in (0.5, 3, 10):                              # Rh on propylene
    g = ppm * c3 / ald                                # g Rh per t aldehyde
    print(ppm, g, ppm * 1e-6 * c3 * 8000, g * 35.1, g * 80 * TPP / RH / 1000)
# charge discarded after the decline in source 3, example 3
t = (384 + 145) / 2 * 1700 * ALD / 1e6                # t aldehyde
print(t, 228 * RH / 492.32 / t, 13.6 / t)
```

## Sources

Read on 2026-12-30. Facts are restated in our own words; no text, table or figure is copied. Patents are free to read, but no open content licence is
assumed. ¶ is a paragraph number.

| No. | Source | Used for |
| ---: | --- | --- |
| 1 | [EP 2 417 094 B1](https://data.epo.org/publication-server/rest/v1.2/patents/EP2417094NWB1/document.html), working up a liquid hydroformylation product; US equivalent US 8,445,728 B2. In German. Description and example | Fresh rhodium rate, loop, solvent |
| 2 | [US 2017/0198000 A1](https://patentimages.storage.googleapis.com/58/3e/c3/946c4e00dd68f7/US20170198000A1.pdf), preparing RhH(CO)(TPP)3. Description and Embodiments 1–4 | Precursor recipe |
| 3 | [US 4,221,743 A](https://patentimages.storage.googleapis.com/98/d7/7c/0e9adca0d65870/US4221743.pdf), Halstead and others, hydroformylation process. Examples 1–7 | Solution recipe, loss of activity |
| 4 | [EP 0 049 781 A1](https://data.epo.org/publication-server/rest/v1.2/patents/EP0049781NWA1/document.html), reactivating rhodium catalysts. Examples I–IV | Used solutions, TPP oxidation |
| 5 | [US 11,130,725 B2](https://patentimages.storage.googleapis.com/fa/81/b0/0937c8a283fa88/US11130725.pdf), slowing catalyst deactivation. Background only | Industrial TPP range |
| 6 | [EP 0 068 480 B1](https://data.epo.org/publication-server/rest/v1.2/patents/EP0068480NWB1/document.html), preparing rhodium(I) carbonyl complexes. Examples 1–7 | Route C |
| 7 | USGS, [*Mineral Commodity Summaries 2026*, platinum-group metals](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-platinum-group.pdf). US Government work, public domain | Rhodium price |

**Library files read:** design and LCA files of the entries named above, `coverage.yaml`, `lci/mappings.yaml` and `lci/open/metals-minerals.yaml`. The
35,100 kg CO2 per kg of rhodium there comes from Nuss and Eckelman (2014), CC BY 4.0, [doi:10.1371/journal.pone.0101298](https://doi.org/10.1371/journal.pone.0101298).

**Not opened, no values used:** US 9,163,045 B2 (route B) and the Ullmann chapter
[doi:10.1002/14356007.o05_o01](https://doi.org/10.1002/14356007.o05_o01), known here only from the summary in the issue.
