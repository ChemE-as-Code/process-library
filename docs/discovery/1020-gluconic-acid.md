# Gluconic acid: 50 wt% D-gluconic acid solution from glucose

**Proposed first flowsheet for [#1020](https://github.com/ChemE-as-Code/process-library/issues/1020)** (P2, [tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)): submerged *Aspergillus niger* oxidation of glucose with caustic soda dosing to sodium gluconate, then mycelium removal, decolourisation, clarification, evaporation and cation exchange to the free acid. Candidate name `gluconic-acid-1`; **no process ID is reserved**.

**This brief is unreviewed. Maturity is not assessed and no validation status is claimed.** Numbers in parentheses point to the source register at the end, which also states each source's reuse terms. Every design value without a source is marked **ASSUMED** (a modelling choice) or **OPEN** (missing evidence). Nothing is copied from a third-party table, figure or text.

## Product and grade

The functional unit is **1 t of 50 wt% aqueous D-gluconic acid solution** at the plant gate, counted as gluconic acid equivalent, i.e. 500 kg of acid by the food-grade assay.

| Property of the reference product | Value | Basis |
| --- | --- | --- |
| Form | Aqueous solution, ~50 wt% | The free acid "is usually sold as a 50% by weight solution in water" (3, col. 1 l. 28). The producer cited by the issue offers a 50% aqueous solution in both technical and food grade (9a) |
| Lactone content | About 5% of the commercial 50% solution is present as lactones at room temperature (2, §1 Introduction, PDF p. 1) | The producer's product page gives about 5% glucono-delta-lactone in the 50% solution at room temperature (9a). Neither source states whether the 5% is of the solution or of the dissolved acid — **OPEN** |
| Food-grade identity (E 574) | "Gluconic acid is an aqueous solution of gluconic acid and glucono-delta-lactone"; assay not less than 49.0% as gluconic acid; reducing matter not more than 2.0% as D-glucose; residue on ignition not more than 1.0%; chloride not more than 350 mg/kg; sulphate not more than 240 mg/kg; sulphite not more than 20 mg/kg (7, Annex Part 2, entry E 574) | Selected release criteria for the model |
| Not this product | Sodium gluconate (E 576), glucono-delta-lactone (E 575) | Separate entries in the same Annex (7). They are **separate products in the balance**, as the issue asks |

**Why the lactone matters for the balance.** The assay is expressed *as gluconic acid*, so lactone is counted at its acid equivalent. If 5 wt% of the solution is glucono-delta-lactone, then (*calculated*, with M = 178.14 and 196.155 kg/kmol from (10)) 50 kg of lactone stands for 55.06 kg of acid equivalent, so the physical solute mass is 494.94 kg and the free water 505.06 kg, not 500/500. The elemental balance below is unaffected; the distinction only moves 5.06 kg between "solute" and "water".

**Sodium gluconate is an intermediate here, not a product.** It is the species actually made in the fermenter and the species the dominant commercial route sells; this brief converts all of it to the free acid. A plant that sells both splits the liquor after the evaporator (3-way split in (4), col. 2 l. 42–50) and would need a co-product allocation.

## Routes and demonstrated scale

| Route | Demonstrated scale in the sources read | Decision |
| --- | --- | --- |
| Submerged *A. niger* fermentation of glucose with sodium-base pH control, then cation exchange to the acid | **Industrial.** A 2026 study reports the normal operating profile of **200 m³** industrial sodium gluconate bioreactors running on an *A. niger* strain supplied by a Chinese producer (1, §3.1 and §2.1). An industrial glucose fermentation flowsheet with the cation-exchange branch to a 50% gluconic acid solution is drawn as prior art in a 2008 patent (4, col. 2 l. 23–50) | **Selected.** It is the only route for which this brief found a named vessel size, a plant operating profile and a drawn industrial flowsheet |
| Direct fermentation with sodium base (the same chemistry, batch recipe level) | A 1952 USDA patent runs it on 100 US gal of water with 300 lb of glucose and prefers 20–40 psig (5, col. 3 l. 40–45 and col. 4 l. 20–25). That is a patent example, **not** plant data | Used only for operating ranges |
| Partial neutralisation, giving a mixed acid/gluconate broth | A 1969 patent describes final fermentation mixtures of about 2 parts gluconic acid to 1 part sodium gluconate (3, col. 4 l. 71) and claims acid-to-gluconate ratios of 0.06:1 to 44:1 (3, col. 16 l. 5). Industrial deployment **OPEN** | **Variant worth modelling:** it cuts the ion-exchange duty in proportion to the free-acid fraction |
| Salt splitting by bipolar-membrane electrodialysis instead of ion exchange | Laboratory cells only in the source read: 1.28 kWh per kg of gluconic acid at 93% current efficiency in a three-compartment electro-membrane reactor, against 3.7 kWh/kg at 87.2% current efficiency and 87% recovery for bipolar-membrane electrodialysis (6, Abstract and §3.2) | Not selected. A review names electrodialysis among the downstream options (2, §2.1 Production Status and Recent Progress, PDF p. 5), but no plant using it was found |
| *Gluconobacter* / bacterial oxidation, glucose oxidase on free or immobilised enzyme, catalytic oxidation over supported noble metals, electrochemical oxidation | Not established at plant scale by any source read here | Not selected. Their industrial deployment is **OPEN** in this brief; the encyclopedia entry listed on the issue treats them and was not read |

**Scale of the substance, which is not the scale of the route.** EPA's 2024 Chemical Data Reporting cycle gives a nationally aggregated volume for D-gluconic acid of 10–25 million lb for both 2022 and 2023, and 50–100 million lb for sodium gluconate in 2023 (8a). That column is *domestic manufacture plus imports*, a per-chemical calculated value or range, so it is neither production nor domestic-only (8c, p. 2). The site table names **Proviron Inc, Friendly WV** as reporting Manufacture of D-gluconic acid (16,779 lb in 2023) and **PMP Fermentation Products Inc, Peoria IL** as reporting D-gluconic acid with its activity claimed confidential; Hydrite Chemical, Ecolab and MacDermid sites report manufacturing sodium gluconate (8b). CDR carries **no route, process or technology field**, so a Manufacture row evidences that the substance is made at that site, never how. A 2022 review reports an annual world market of US$ 50–80 million and projects industrial consumption above 1.2 × 10⁵ t by 2024 (2, §1 Introduction, PDF p. 1); the tonnage is a projection, not an observation. A reference plant capacity is **OPEN**.

## Plant boundary

| Direction | Streams |
| --- | --- |
| In | Glucose syrup (see the overlap section), sodium hydroxide solution, inorganic nutrients and urea, antifoam, inoculum, sterile air, process and wash water, activated carbon, ion-exchange resin make-up, regenerant acid, cleaning chemicals |
| Utilities | Steam, electricity (air compression, agitation, pumps), cooling water in; condensate, warmed cooling water and losses out |
| Out | 1 t of 50 wt% acid solution; mycelium cake, incinerated or re-used as inoculum (4, col. 2 l. 28–32; 5, col. 3 l. 31); spent carbon; evaporator condensate; fermenter off-gas (CO₂, spent air, moisture); sodium-salt regenerant effluent and column rinse; off-cuts of the exchange column that are recycled or purged |
| Inside the gate | Medium make-up and sterilisation, inoculum train, production fermentation with caustic dosing, mycelium filtration and washing, decolourisation, clarification, evaporation, cation exchange and its regeneration, product make-down and storage |
| Excluded (**ASSUMED**) | Starch hydrolysis to glucose, caustic and acid manufacture, resin and carbon manufacture, effluent treatment, packing and distribution, and the sodium gluconate and lactone finishing lines |

The sequence follows the prior-art industrial flowsheet of (4): fermentation, broth filtration, decolorizer, clarifier, evaporator, then either spray drying to technical sodium gluconate, crystallisation to a pure salt, or a **cation exchanger** to remove sodium ions when a 50% gluconic acid solution is wanted (4, col. 2 l. 23–50). A 2022 review gives the same chain — mycelium separation by aseptic centrifugation or vacuum filtration, then filtration, precipitation, decolorization, neutralization, evaporation and crystallization for technical-grade (98%) sodium gluconate, with free acid recovered by passing the concentrated sodium gluconate through a cation exchange column (2, §2.1 Production Status and Recent Progress, PDF p. 5). The same patent records two facts the model needs: the progress of gluconate production may be gauged by observing the rate of sodium hydroxide addition, and the fermentation can be completed in as little as 19 hours (4, col. 2 l. 17–20); the mycelium taken out at the broth filter is destroyed by incineration or re-used (4, col. 2 l. 28–32), which is the fate assumed for the cake in the boundary table.

**Both place the exchanger after the evaporator**, so the diluted acid leaving the column is at a lower strength than the liquor fed to it; whether the drawn flowsheet has a second concentration step before sale is **OPEN**.

## Reference operating data

All of the industrial-scale entries come from one study of 200 m³ bioreactors (1); none has been confirmed against a second plant.

| Quantity | Value | Source |
| --- | --- | --- |
| Industrial vessel size | 200 m³ bioreactor; working volume **OPEN** | (1), §3.1 |
| Batch time | Process concluded within approximately 20 h under standard conditions | (1), §3.1 |
| Maximum glucose consumption rate | 20 g/L/h | (1), §3.1 |
| Conversion yield, glucose to sodium gluconate | 0.90–0.94 mol/mol over most of the batch | (1), §3.1 |
| Fermentation medium | Glucose 300 g/L, with MgSO₄·7H₂O 0.2, KH₂PO₄ 0.17, (NH₄)₂HPO₄ 0.25 and urea 0.2 g/L plus antifoam, pH adjusted to 6.5–7.0 before sterilisation | (1), §2.1 |
| Temperature and pH control | 38 °C; pH about 5.50 held with 10 M NaOH (stated for the seed stage of the same process) | (1), §2.1 |
| Product quality gate | Broth pigment OD₄₀₅ ≤ 0.30 as the industrial quality-control threshold | (1), §3.5 |
| Biomass | Maximum dry cell weight 1.3–2.6 g/L in the 50 L experiments on the same medium | (1), §3.4.2 and §3.4.3 |
| Aeration | 1.0 vvm in the 50 L scale-down vessel, set to match the industrial oxygen uptake rate, not measured industrially. Raising it to 1.2 vvm shortened that run from 28 h to 24 h | (1), §2.1 and §3.1 |
| Fed-batch conditions reported by a review (not tied to a named plant) | Glucose conversion about 9–15 g/L/h at a yield of 0.97–1 g/g, pH 6.0–6.5, around 34 °C, pH held with NaOH, mycelia reused up to 5 times with intermittent glucose addition | (2), §2.1, PDF p. 5 |
| Fermentation pressure (patent range, not plant data) | Preferably 20–40 psig, 25–40 °C, 15–40% glucose medium, pH 5.0–7.5 with sodium base; mycelium from a completed fermentation reused as inoculum | (5), col. 3 l. 31 and l. 40–45 |
| Patent batch end point | 0.037% residual glucose after 33 h at 33 °C, pH held between 5.4 and 7.4, air at slightly more than 30 cubic feet per minute | (5), col. 4 l. 6–14, on the 100 gal water / 300 lb glucose charge of (5), col. 4 l. 20–25 |
| Effect of re-using the mycelium (same patent) | A press-cake inoculum cut the batch from 28.5 h to 16 h, taking glucose from 23.2% to 0.3%, "a 12-hour decrease in fermentation time" | (5), col. 4 l. 34–49 |
| Agitator power, industrial aeration rate, sterilisation duty, mycelium cake mass and moisture | **OPEN** | |

**Reference case for the balance (ASSUMED):** molar yield 0.92, the middle of the sourced 0.90–0.94 range; full neutralisation during fermentation; all sodium removed by a cation exchanger regenerated with sulfuric acid.

## Mass balance per tonne of product

Reactions (*calculated* by atom conservation; molar masses from (10), `chemicals` 1.5.2, which carries CAS-indexed formula weights):

- C₆H₁₂O₆ + ½ O₂ → C₆H₁₂O₇ (glucose to gluconic acid)
- C₆H₁₂O₆ + 6 O₂ → 6 CO₂ + 6 H₂O (the non-product glucose, **full-respiration case**)
- C₆H₁₂O₇ + NaOH → NaC₆H₁₁O₇ + H₂O (neutralisation in the fermenter)
- 2 NaC₆H₁₁O₇ + H₂SO₄ → 2 C₆H₁₂O₇ + Na₂SO₄ (sodium release across the resin and its regeneration, written as the overall change)

Product = 500.00 kg of acid equivalent = 2.5490 kmol (500/196.155). Glucose at 100% molar yield would be 2.5490 × 180.156 = 459.22 kg; at 0.92 the feed is 459.22/0.92 = **499.15 kg**, leaving 39.93 kg (0.2217 kmol) of non-product glucose.

| Stream | kmol/t | kg in | kg out | Basis |
| --- | ---: | ---: | ---: | --- |
| Glucose (anhydrous, 100%) | 2.7707 | 499.15 | | 0.92 mol/mol (1), §3.1 |
| Oxygen, to product | 1.2745 | 40.78 | | stoichiometry |
| Oxygen, to respiration | 1.3301 | 42.56 | | full-respiration case |
| Sodium hydroxide (100%) | 2.5490 | 101.95 | | stoichiometry |
| Sulfuric acid (100%, stoichiometric) | 1.2745 | 125.00 | | stoichiometry |
| Gluconic acid equivalent in product | 2.5490 | | 500.00 | functional unit |
| Carbon dioxide | 1.3301 | | 58.53 | full-respiration case |
| Sodium sulfate in regenerant effluent | 1.2745 | | 181.03 | stoichiometry |
| Reaction water (45.92 neutralisation + 23.96 respiration) | 3.8791 | | 69.88 | stoichiometry |
| **Total** | | **809.44** | **809.44** | |

**Closure residual** (*calculated*) = in − out = **0.00 kg, 0.00% of inputs**. This checks reaction bookkeeping only; it closes **by construction**, because the non-product glucose was assigned to a reaction rather than measured.

**How strong the full-respiration case is.** The study's maximum dry cell weight of 1.3–2.6 g/L on a 300 g/L glucose medium (1, §3.4.2, §3.4.3) is 0.4–0.9% of the glucose charged, so biomass cannot account for the 8% gap at the reference yield; maintenance respiration, by-product keto-acids (2, §1 Introduction, PDF p. 1) and residual sugar carry the rest in unknown proportion. The split is **OPEN**, and the oxygen, CO₂ and water lines above move with it: at the 0.94 end of the sourced range the non-product glucose falls to 29.3 kg and at 0.90 it rises to 51.0 kg (*calculated*).

## Sodium and the ion-exchange account

| Quantity | Value | Basis |
| --- | --- | --- |
| Sodium through the loop | 2.5490 kmol = 58.60 kg Na per tonne of product | *calculated* from the neutralisation stoichiometry |
| Resin operating capacity | **1.93 eq per litre of resin**, *calculated* from a patent example: 2500 mL of filtrate fed to a column holding 1 litre of a sulfonated styrene-divinylbenzene resin in the hydrogen form, run until the effluent tested positive for sodium, raised the gluconic acid content of the total effluent from 906 g to 1284 g (378 g ÷ 196.155 g/mol = 1.927 mol of gluconate converted per litre of resin) (3, col. 13 l. 53–68) | the example's own masses |
| Resin cycled per tonne of product | **1.32 m³ of resin-passes** (2,549 mol Na ÷ 1.93 eq/L = 1,321 L, *calculated*) | as above |
| Acid recovered sodium-free in the first cut | 996 g of the 1284 g in the total effluent, i.e. **77.6%** (*calculated*); the rest leaves in later, sodium-bearing cuts (3, col. 13 l. 65–68) | the same example |
| Regenerant acid | Stoichiometric minimum 125.0 kg H₂SO₄ (100%) per tonne. Plants run an excess; the factor and the rinse volume are **OPEN**, so the real acid demand and the real sulfate load are higher by an unknown margin | *calculated* |
| Effluent | At the stoichiometric minimum, 181.0 kg Na₂SO₄ per tonne of product, plus excess acid, rinse water and the organics in the off-cuts | *calculated* |

The 1.93 eq/L figure and the 77.6% first-cut recovery come from a single laboratory column in a 1969 patent and are **not plant data**; they are used here to size the step, not to specify it. The partial-neutralisation variant would reduce every line in this table in proportion to the free-acid fraction of the broth (3, col. 4 l. 71; col. 16 l. 5). The electro-membrane alternative replaces the whole table with electricity: 1.28 kWh per kg of gluconic acid in a three-compartment laboratory cell (6, Abstract) is **640 kWh per tonne of product** (*calculated*, 500 kg of acid equivalent × 1.28 kWh/kg); the bipolar-membrane cell in the same study would need 1,850 kWh/t at 3.7 kWh/kg. Both are laboratory results and scale-up losses are **OPEN**, so they are an order-of-magnitude comparison with the regenerant acid, not design values.

## Water, evaporation and steam

The broth concentration in wt% is not given by any source read here; only the medium strength in g/L is (1, §2.1). The water load is therefore given as two **ASSUMED** illustrative cases bracketing a plausible broth, and the true value may lie outside them in either direction.

Sodium gluconate in the broth per tonne of product = 2.5490 × 218.137 = **556.03 kg** (*calculated*).

| Case (ASSUMED broth strength) | Broth mass, kg | Broth water, kg | Water to evaporate to 500 kg in the product, kg |
| ---: | ---: | ---: | ---: |
| 30 wt% sodium gluconate | 1,853 | 1,297 | **797** |
| 35 wt% sodium gluconate | 1,589 | 1,033 | **533** |

Not counted here, each **OPEN**: mycelium cake moisture, carbon and filter washings, resin rinse water, and the dilution added by the cation-exchange column itself, which must be removed again if the exchanger sits after the evaporator as drawn in (4).

Steam, on a **boiler-heat** basis throughout. Saturated steam at 6 bar absolute carries 2,756.3 kJ/kg and feedwater at 80 °C 335.5 kJ/kg, so the boiler supplies **2,420.8 kJ per kg of steam** (*calculated* with `chemicals` 1.5.2, module `iapws`, function `iapws95_properties`, i.e. the IAPWS-95 formulation of Wagner and Pruß 2002 — not read here) (10). Steam per kg of water evaporated is **ASSUMED**: 1.1 for a single effect, 0.55 for two effects, 0.40 for three.

| Case | Effects (ASSUMED) | Steam, kg/t | Boiler heat, MJ/t |
| --- | --- | ---: | ---: |
| 30 wt% broth, 797 kg evaporated | 1 | 877 | 2,123 |
| 30 wt% broth | 3 | 319 | 772 |
| 35 wt% broth, 533 kg evaporated | 1 | 586 | 1,418 |
| 35 wt% broth | 3 | 213 | 516 |

Medium sterilisation, mycelium drying and any second concentration after the exchanger are **not** in these figures and are **OPEN**. Boiling point rise, feed preheating and losses are neglected (**ASSUMED**).

## Oxygen, air and heat

From the industrial maximum glucose consumption rate of 20 g/L/h (1, §3.1) = 0.1110 kmol/(m³·h) (*calculated*):

| Quantity | Value | How obtained |
| --- | --- | --- |
| Oxygen uptake, product formation only | **51.1 mmol/(L·h)** | 0.1110 × 0.5 × 0.92 |
| Oxygen uptake, full-respiration case | **104.4 mmol/(L·h)** | 0.1110 × (0.5 × 0.92 + 6 × 0.08) |
| Air supplied at 1.0 vvm | 2.677 mol/(L·h), i.e. 560.8 mmol O₂/(L·h) | 60 L/(L·h) ÷ 22.414 L/mol × 0.2095 (**ASSUMED** 0 °C, 101.325 kPa and 20.95% O₂) |
| Implied oxygen utilisation at 1.0 vvm | 9.1% (product only) to 18.6% (full respiration) | ratio of the two rows above |

The 1.0 vvm belongs to the 50 L scale-down vessel, matched to the industrial oxygen uptake rate (1, §3.1); applying it to the 200 m³ vessel is **ASSUMED**, and the industrial aeration rate, the vessel pressure and k_La are **OPEN**. The study states that excessive aeration is constrained by energy consumption, equipment capacity and shear sensitivity (1, §3.1), which is the reason to carry air rate as a design variable rather than a constant.

**Heat of reaction — an estimate, not a measurement.** `chemicals` 1.5.2 returns ideal-gas standard enthalpies of formation for glucose and gluconic acid only by the **Joback group-contribution method** (`Hfg_methods` returns `['JOBACK']`), i.e. Joback and Reid 1987 as implemented in that package — not read here (10). On that basis the oxidation releases 264.7 kJ/mol and complete combustion of glucose 2,777 kJ/mol (*calculated* as 6 ΔfH°(CO₂, −393.51) + 6 ΔfH°(H₂O, g, −241.82) − ΔfH°(glucose, g), the two reference values also from (10)).

| Derived figure | Value | Caveats |
| --- | --- | --- |
| Heat released per tonne of product | **≈ 1,290 MJ** (2.549 kmol × 264.7 + 0.2217 kmol × 2,777) | **ASSUMED**: group-contribution gas-phase data used for an aqueous reaction; heats of solution, dilution and neutralisation are not included |
| Peak fermenter cooling duty | **≈ 14 kW/m³**, i.e. about 2.9 MW on a 200 m³ vessel at its stated working rate | the same caveats, plus agitator and compression heat, which are **OPEN** |

Neutralisation of 2.549 kmol of acid with caustic adds its own heat of neutralisation, **OPEN**. These two rows are illustrations for sizing a cooling system, not design duties.

## Overlap with the library

| Item | Found | Note |
| --- | --- | --- |
| `coverage.yaml` | No gluconic acid or sodium gluconate entry | A new entry would be unranked ([ADR 0073](../adr/0073-a-new-coverage-entry-is-unranked.md)) |
| `lci/open/chemicals-organics-b3.yaml` | `gluconic-acid-fermentation-glucose`, a Tier-0 estimate "counted as the acid in a 50 wt% solution", with an **ASSUMED** 0.90 kg/kg yield on glucose and oxygen from air | Same product basis as this brief. Its yield is a *mass* ratio against a mass maximum of 1.089 kg/kg; the reference case here is a *molar* yield of 0.92, which is 1.00 kg acid per kg glucose (*calculated*), so the two differ by about 11%. A process entry would replace the estimate |
| `lci/open/coverage/candidates.yaml` | rank 889, `gluconic-acid`, 0.15 Mt/a and 2.5 kg CO₂e/kg, both **ASSUMED**, `covered_by` the Tier-0 activity | The volume assumption is of the same order as the projection in (2) but is not sourced there |
| Glucose feed | [#729](https://github.com/ChemE-as-Code/process-library/issues/729) (glucose syrup and crystalline dextrose, discovery brief only) and the Tier-0 `glucose-corn-wet-milling` in `lci/open/chemicals-feeds-c1.yaml` | The 300 g/L medium (1, §2.1) is well above the ~71% DS syrup of #729, so the feed must be linked **per kg of glucose** with its dilution water adjusted, as that brief recommends |
| Caustic soda | `chlor-alkali-1` | 101.95 kg of 100% NaOH per tonne of product |
| Sulfuric acid | `sulfuric-acid-1` | Regenerant; the excess factor is **OPEN** |
| Neighbouring fermentations | [#923](https://github.com/ChemE-as-Code/process-library/issues/923) citric acid and [#713](https://github.com/ChemE-as-Code/process-library/issues/713) xanthan gum briefs; `l-lysine-1`, `lactic-acid-1`, `penicillin-g-1` | #923 shares the organism, the aerobic fermenter, the carbon and ion-exchange polishing steps,; its medium preparation and mycelium handling should be reused. The #923 brief records that the same producer's Pernhofen installation also makes gluconate; the report it cites for that was not read here |
| Effluent | `wwtp-mle`, `wwtp-a2o`, `anaerobic-wastewater-pretreatment-1` | The regenerant effluent is a salt load, not an organic one; compatibility is **OPEN** |

## Open questions

**Tier 1 — material balance**

1. The split of the 8% non-product glucose between biomass, respiration, keto-acid by-products and residual sugar, at plant scale.
2. Broth concentration in wt%, broth density, and the water in the mycelium cake, the washes and the resin rinse.
3. The regenerant excess factor, rinse volume and first-cut recovery at plant scale, and what happens to the sodium-bearing off-cuts.
4. Whether the sold 5% lactone content is of the solution or of the dissolved acid, and the crystallisation or evaporation conditions that set it.
5. Which acidification step today's producers actually use — ion exchange, electrodialysis or another — and at what scale.

**Tier 2 — equipment, utilities and emissions**

6. Industrial working volume, aeration rate, vessel pressure, agitator power and k_La for the 200 m³ class of vessel.
7. Measured heat of reaction in aqueous phase and the fermenter cooling duty, against the estimate above.
8. Sterilisation and evaporation duties, the number of effects, and whether a second concentration follows the exchanger.
9. Off-gas composition and flow, condensate load, and the organic and sulfate load of the combined effluent.
10. A reference plant capacity and annual operating hours, without which no kWh/t or kg/t conversion in this brief can be checked against a plant.

## Next bounded deliverable

A reference-case data sheet for the fermentation section alone: working volume, batch schedule, air rate, oxygen transfer and cooling duty for a 200 m³ vessel, with every value sourced or declared ASSUMED, as the input to a `process.yaml` draft. The recovery train should follow only once the questions in Tier 1 items 2 and 3 are answered, because the water and salt loads dominate the inventory and are currently unsourced.

## Source register

| # | Source | Reuse terms |
| --- | --- | --- |
| 1 | J. Sun, et al., [Metabolic state-driven monitoring and control of abnormal pigment formation in sodium gluconate fermentation by *Aspergillus niger*](https://doi.org/10.1016/j.synbio.2026.06.002), *Synthetic and Systems Biotechnology* **16**, 1–12, published online 2026 (issue dated February 2027). Read §2.1 Strain and culture condition, §3.1 Recapitulation of the industrial-scale yellow pigmentation phenotype in a 50 L scale-down bioreactor, §3.4.2, §3.4.3 and §3.5 | CC BY 4.0 (stated in the article and in the Crossref licence record). Numbers used |
| 2 | Y. Ma, B. Li, X. Zhang, C. Wang, W. Chen, [Production of Gluconic Acid and Its Derivatives by Microbial Fermentation: Process Improvement Based on Integrated Routes](https://doi.org/10.3389/fbioe.2022.864787), *Frontiers in Bioengineering and Biotechnology* **10**, 864787, 16 May 2022. Read §1 Introduction (PDF p. 1: lactone content of the 50% solution, market) and §2.1 Production Status and Recent Progress (PDF p. 5: fed-batch conditions, downstream purification sequence) | CC BY 4.0. Numbers used |
| 3 | J. Zilfer, A. S. Gaffney, S. Rothenberg, T. J. Cairney (Pabst Brewing Company), [US 3,454,501](https://patentimages.storage.googleapis.com/pdfs/US3454501.pdf), *Aldonic acid and aldonate compositions and production thereof*, granted 8 July 1969. Cited at col. 1 l. 28; col. 4 l. 71; col. 13 l. 53–68; col. 16 l. 5. Column numbers read from the printed column headers; line numbers from the printed gutter markers | USPTO: patent text and drawings are typically free of copyright. Numbers used |
| 4 | B.-W. Chun, A. A. Jeknavorian, C. B. Porteneuve (W. R. Grace & Co.), [US 7,462,236 B2](https://patentimages.storage.googleapis.com/pdfs/US7462236.pdf), *Gluconate broth for cement and concrete admixture*, granted 9 December 2008. Cited at col. 2 l. 17–50, the description of FIG. 1, which the patent itself labels PRIOR ART | USPTO, as above. Used for the flowsheet sequence only |
| 5 | C. K. Crocker, A. J. Moyer, V. F. Pfeifer (US Department of Agriculture), [US 2,602,768](https://patentimages.storage.googleapis.com/pdfs/US2602768.pdf), *Process for the manufacture of sodium gluconate*, granted 8 July 1952. Cited at col. 3 l. 31 and l. 40–45; col. 4 l. 6–14, l. 20–25 and l. 34–49 | USPTO, as above; granted under the act of 3 March 1883 to the US Government. Numbers used as ranges only |
| 6 | T. Chakrabarty, V. K. Shahi, [In situ ion substitution of sodium gluconate: Comparison of bipolar membrane electrodialysis and electro-membrane reactor for producing gluconic acid](https://doi.org/10.22079/jmsr.2015.12302), *Journal of Membrane Science and Research* **1**(1), 16–25, 2015. Read the Abstract, §3.2 and the Conclusions | CC BY. Numbers used, flagged as laboratory scale |
| 7 | Commission Regulation (EU) No 231/2012 laying down specifications for food additives, consolidated text [02012R0231-20240423](https://publications.europa.eu/resource/celex/02012R0231-20240423), Annex Part 2, entries E 574, E 575 and E 576 | Reuse of EU legal texts under Decision 2011/833/EU. Values used |
| 8 | US EPA, 2024 Chemical Data Reporting public database, [CSV package](https://www.epa.gov/system/files/other-files/2026-04/2024-cdr-public-csv-data.zip): (a) *Nationally Aggregated Production Volumes*, rows for CASRN 526-95-4, 527-07-1 and 90-80-2; (b) *Manufacture-Import Information*, the same CASRNs; (c) *2024 CDR Public Database Dictionary.pdf*, p. 2, definition of PV and of the nationally aggregated column | US federal work, no copyright asserted. Numbers used |
| 9 | Jungbunzlauer company pages, read 29 December 2026: (a) [Gluconic Acid product page](https://www.jungbunzlauer.com/en/products/gluconates/gluconic-acid) — 50% aqueous solution in technical and food grade, lactone content, production by fermentation of glucose; (b) [company history](https://www.jungbunzlauer.com/about/history/) — sodium gluconate production at Marckolsheim from 1996, citric acid and xanthan at Pernhofen | Company website, no open licence established. Used for qualitative statements; the lactone figure is independently carried by (2) |
| 10 | C. Bell and contributors, `chemicals` 1.5.2 (MIT licence), [documentation](https://chemicals.readthedocs.io/): `MW` for formula weights; `Hfg` with `Hfg_methods` returning only `JOBACK`, i.e. the Joback group-contribution method (Joback and Reid 1987, not read here); `chemicals.iapws.iapws95_properties` for steam enthalpies, i.e. IAPWS-95 (Wagner and Pruß 2002, not read here) | MIT. Values used, with the method named at each use |

**Sources set aside, with no values taken from them**

- P. Ramachandran et al., *Gluconic Acid: Properties, Applications and Microbial Production*, *Food Technology and Biotechnology* **44**(2), 2006, 185–195, read in part. Open-access hosting, but no licence could be established for the 2006 issue, so it is used for nothing here.
- J. B. Odenthal and C. E. Schultz, *Productie van natriumgluconaat m.b.v. Aspergillus Niger*, TU Delft plant design report FVO 2878, 1991. A student design exercise for a 10,000 t/a plant, not plant data, and its repository record page did not resolve, so no licence could be established. No values used.
- *Gluconic Acid*, Ullmann's Encyclopedia of Industrial Chemistry — listed on the issue and summarised in its cross-reference comment. **Not read for this brief**, and in any case no encyclopedia content may be reproduced here.
