# Vanadium refining from steelmaking converter slag

[Issue #1265](https://github.com/ChemE-as-Code/process-library/issues/1265) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
P3 · **Unreviewed**. No process ID reserved. Calculation maturity not assessed.

**Select soda ash roasting and water leaching for screening.** Rohrmann [A] describes European plants processing Highveld's ground vanadium slag. They returned leached solids to dilute the kiln charge against sintering, roasted with sodium carbonate or sulfate in air at about 800 °C and dissolved sodium vanadate in water. Highveld separated this slag in an oxygen-blown shaking ladle before the steel furnace. This establishes historical industrial use on a related spinel slag. Throughput and deployment on the exact converter assay below remain **OPEN**. Highveld's own mill design of 15 tons/h [B] covers preparation only.

Calcium roasting instead forms calcium vanadates for dilute acid leaching [C]. It avoids adding sodium at the kiln but requires an acid balance including gangue neutralisation and, with sulfuric acid, a check on gypsum in the filter cake. The calcium evidence in [C] is laboratory work. Prefer the industrial precedent and water extraction for the first trial. Reconsider calcium if sodium limits residue reuse or chromium enters the liquor.

## Feed and gates

Converter examples [D] span 4–22 wt% V₂O₅ equivalent and 1.5–36 wt% CaO. These are individual examples, not a population distribution. Choose the rich, low-lime pair (22% and 1.5%, example 1) to limit calcium binding of vanadium. **ASSUMED** dry after metal removal. Only the assay transfers from the patent's phosphoric acid experiments. Check Fe, Si, Ti and Cr separately. Highveld reports 5% Cr₂O₃ in its own tapped slag [A], which cannot establish the converter chromium load.

**Functional unit** is 1 t contained V₂O₅ at the flaker. Adopt the [#799](799-vanadium.md) target of 98.5 wt% [C], **ASSUMED** achievable here. Rohrmann [A, p. 146] reports 95.5 wt% V₂O₅ plus 3.5 wt% V₂O₄ in flake. The lower oxide does not count toward the V₂O₅ grade. This gives 1/0.985 = 1.0152 t flake and 2 × 50.942/181.879 = 0.5602 t V [C].

| Gate | Included | Outside |
| --- | --- | --- |
| Receipt | Dry converter slag, milling, blending with returned cake | Ironmaking, selective blowing, cooling and metal separation |
| Recovery | Oxidising roast, water leach, wash, filtration, liquor purification and ammonium metavanadate precipitation | Ore processing [C] and [spent catalysts](1495-spent-hydroprocessing-catalyst-reclamation.md) |
| Dispatch | Deammoniation, fusion, flaking, gas cleaning, purge and waste treatment | Ferrovanadium reduction and sizing, separately scoped in [#799](799-vanadium.md) |

**ASSUMED finish.** Vantra discontinued ammonium chloride precipitation of ammonium metavanadate (AMV) in 1974. At publication, Vantra precipitated ammonium polyvanadate with ammonium sulfate and sulfuric acid at final pH 2 [A, pp. 145–146]. European slag converters used the same recovery method [A, p. 150]. For a direct comparison with #799, hold the downstream chemistry fixed at the Maracás sulfate-to-AMV route [C]. This isolates the effect of feed grade on solids demand. Test whether converter liquor permits silica removal at pH 8 followed by AMV precipitation below 40 °C [C].

## Screening balance

All quantities below are calculated per functional unit. **ASSUMED** net extraction of 80% across roast and wash and 95% recovery from liquor to flake are scenario inputs for testing losses. Neither is measured on this feed. Count internal returns once at the net outlet. Express all V as kg V₂O₅ equivalent regardless of oxidation state.

| Stage | In | Forward | Other outlet |
| --- | ---: | ---: | --- |
| Roast through washed cake | 1,315.79 | 1,052.63 | 263.16 in net cake |
| Purification through flake | 1,052.63 | 1,000.00 | 52.63 in purification rejects and purge (split OPEN) |

Work backwards from 1,000/0.95 = 1,052.63 and 1,052.63/0.80 ≈ 1,315.79. Residual = 1,315.79 − 263.16 − 52.63 − 1,000 = **0.00 kg equivalent** by construction. At the lean endpoint, holding recovery fixed purely for sensitivity, feed rises to 1.31579/0.04 = 32.89 t.

| kg per t contained oxide | Converter calculation [C,D] | Magnetite [C] |
| --- | --- | ---: |
| Dry fresh feed | 1,315.79/0.22 = 5,981 | 35,295 |
| Soda ash | 1,052.63 × 105.99/181.879 = 613 stoichiometric | 2,294 |
| Water | ASSUMED 1 kg water per kg gross dry solids leached gives 37,500–60,000 before wash or recycle credit | 6,200 approximate make-up with condensate recycle |
| Ammonium sulfate | 1,000 × 132.14/181.879 ≈ 727 stoichiometric | 726 |
| Sulfuric acid and aluminium sulfate | OPEN for silica removal to pH 8 only | 398 and 111 |
| Net dry leach residue | 5,981 − 1,052.63 ≈ 4,928 | 36,942 |

ASSUMED one Na₂CO₃ per dissolved V₂O₅ equivalent to form two NaVO₃. For the AMV trial [C], use ammonium sulfate without the pH 2 acidification step. Two NaVO₃ plus one (NH₄)₂SO₄ give two NH₄VO₃ and one Na₂SO₄. Count only recovered product for this ideal dose. Excess, gangue demand and salt recovery are OPEN. The small sulfate difference reflects rounding.

The richer feed explains the lower solids demand versus 3.28% concentrate [C]. The cake subtraction assumes inert gangue and ignores oxygen uptake, retained salts and other dissolution. The ore estimate uses an iron balance and its soda rate comes from plant data. Neither the apparent soda saving nor the water difference measures relative efficiency. Total mass closure remains OPEN.

### Cake return and leach load

Read the roughly 7–8% vanadium concentration in the roaster feed [A, p. 150] as **V₂O₅ equivalent** on dry slag plus cake before soda addition (ASSUMED). At steady state, assume the returned and discharged cake have the same assay, 263.16/4,928 ≈ 5.34%. For target mass fraction g and dry return R in tonnes, solve (1.31579 + 0.0534 R)/(5.981 + R) = g.

| Target | Returned cake (t) | Gross kiln feed and approximate leach solids (t) |
| --- | ---: | ---: |
| 8% | 31.5 | 37.5 |
| 7% | 54.0 | 60.0 |

Use the dry blend as a proxy for calcine, neglecting reagent mass and roast mass changes. The return rises sharply as the target approaches the cake assay. Verify both assays before sizing the kiln and filters. Net water make-up remains OPEN pending wash and recycle measurements.

## Burden and controls

Under the [system model](../system-model.md), provisionally treat deliberately recovered merchant slag as a co-product. Separate dedicated recovery operations first. For joint production without a clear physical relationship apply the producer's price test (economic above a highest/lowest unit price ratio of 5, otherwise mass, excluding outputs below 1% of mass from the test). Obtain sale terms, prices and yields. If discarded for recycling, cut off upstream burden at recovery, charge treatment to the recycler and give steel no avoided-product credit. Disposal without recovery stays with the waste producer. Ordinary aggregate slag from `iron-steel-1` lacks the selective vanadium recovery step [C].

- **Energy and stack.** OPEN kiln fuel, milling and fusion power, evaporation duty, dust and combustion emissions. Ideal carbonate conversion releases 613 × 44.01/105.99 ≈ 255 kg CO₂ [C, calculated]. Include returned solids in heat demand.
- **Liquor and gas.** Decomposition of two NH₄VO₃ yields V₂O₅, two NH₃ and water [C], giving 1,000 × 2 × 17.03/181.879 ≈ 187 kg gross NH₃ per functional unit. ASSUMED capture for recycle. Measure ammonia slip, sulfate purge, dissolved V and treatment losses before claiming any recycle credit.
- **Exposure.** Treat V(V) oxide dust and fume as an inhalation hazard [C]. ASSUMED enclosed handling and local extraction. Potential Cr(VI) formation during alkaline oxidation is an **OPEN** hazard. Speciate chromium in dust, liquor and washed solids before selecting effluent treatment or residue reuse.

**Next deliverable** should be a paired converter-feed trial and plant reconciliation sheet with matched assays, measured cake recycle, reagent excess, stage recoveries, flake impurities, utilities and emissions. Confirm sale versus waste status and a named converter-to-flake line with annual output before process qualification.

## Source register

- **A** — [Rohrmann, SAIMM, May 1985](https://www.saimm.co.za/Journal/v085n05p141.pdf), printed pp. 149–150 for slag production, composition and European processing, pp. 145–146 for Vantra precipitation history and flake analysis. Public paper, individual facts only.
- **B** — [Highveld mill prospectus](https://www.evrazhighveld.co.za/winddown/prospectuses/Vanadium%20slag%20crushing%20and%20screening%20plant%20Prospectus.pdf), PDF p. 2, executive summary. Public operator disclosure, design fact only.
- **C** — [Library brief #799](799-vanadium.md), functional unit, balance A, water estimate, safety notes, feed links and calculation script (rounded atomic masses for all formula weights). Internal reuse under repository licences. Its references 1 (pp. 351–352), 4 (glossary) and 5 (pp. 1–2, calcium route) are secondary here. Allocation thresholds follow steps 2–3 of the linked system model.
- **D** — [US4039614A](https://patents.google.com/patent/US4039614A/en), examples 1–3. Public patent disclosure, individual feed facts only. No process performance transferred.

A, B and D were opened directly. Additional full texts at PMC (browser challenge), MDPI Crystals 11/255 and EIRAI EAP1117081 (unavailable) remain OPEN. No encyclopedia design data used.
