---
stage: design-brief/v1
issue: 1020
author: claude
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
acceptance:
  brief:
    document: 1020-gluconic-acid.md
    issue: 1020
    author: claude
  sha256: 0bdbaba43443222de223039aad17d65228ef5334292558b833f4c86ba597ba20
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: 'Product and grade sets 1 t of 50 wt% solution at the gate, counted as 500 kg of acid
          equivalent. No plant capacity: the brief says a reference capacity is OPEN and lists it as open
          question 11.'
      feeds:
        state: present
        evidence: The illustrative overall balance fixes 736.15 kg of 71% DS, DX 95.5 glucose syrup, 1,172.55
          kg make-up water, 203.91 kg of 50 wt% caustic, 125.00 kg sulfuric acid, 80.42 kg oxygen and
          the four mineral nutrients per tonne.
      product_grade_state:
        state: present
        evidence: Product and grade takes the E 574 specification (assay at least 49.0% as gluconic acid,
          reducing matter at most 2.0%, ignition residue at most 1.0%, chloride 350 mg/kg) and splits
          the tonne into 444.94 kg acid, 50.00 kg lactone and 505.06 kg water.
      route:
        state: present
        evidence: Routes and demonstrated scale selects submerged A. niger oxidation with caustic pH control
          to sodium gluconate, then mycelium removal, decolourisation, evaporation, an assumed sugar cut
          and cation exchange to the free acid; electrodialysis and the enzymatic and catalytic routes
          are not selected.
      boundary:
        state: present
        evidence: Plant boundary tabulates in, utilities, out, inside and excluded; starch hydrolysis,
          caustic and acid manufacture, effluent treatment and the gluconate and lactone finishing lines
          are outside.
      assumptions:
        state: present
        evidence: 'Marked throughout: molar yield 0.92 as the mid-point of 0.90-0.94, full neutralisation,
          the cell formula CH1.8O0.5N0.2, 50 wt% delivered caustic, 5 wt% lactone, a perfect sugar separation,
          and the steam per kg evaporated.'
      comparison:
        state: present
        evidence: Overlap with the library sets this brief's 1.00 kg acid per kg glucose against the Tier-0
          estimate's assumed 0.90 kg/kg, an 11% difference, and the ion-exchange account against 640 and
          1,850 kWh/t for the two membrane cells.
      target:
        state: present
        evidence: '''Next bounded deliverable'' names a reference-case data sheet for the fermentation
          section (working volume, batch schedule, air rate, oxygen transfer, cooling duty for a 200 m3
          vessel) as the input to a process.yaml draft, with the recovery train held until Tier 1 items
          2-4 are answered.'
    consistency:
      confirmed: true
      evidence: 'Recomputed the whole chain: 500/196.155 = 2.5490 kmol, 459.22 kg glucose at full yield
        and 499.15 kg at 0.92; the lactone split (50 kg lactone = 55.06 kg acid equivalent, 5.06 kg water
        released, 505.06 kg product water); the nitrogen-limited biomass (17.4 mol N in 1,663.8 L, 11.38%
        N in the assumed cell, 2.14 kg dry cells, 1.29 g/L, 2.74 kg glucose); respiration 37.19 kg glucose
        giving 54.51 kg CO2 and 22.31 kg water; NaOH 101.95, H2SO4 125.00, Na2SO4 181.03 kg; both balance
        tables closing at 807.27 and 2,319.39 kg; the by-difference water line 1,056.83 re-derived the
        other way; the 26 wt% broth; resin capacity 1.927 eq/L, 1,321 L of resin-passes and 77.6% first-cut
        recovery; the 10 M caustic carrier water 237.03 kg and the 30.1 wt% cross-check; the three evaporator
        rows at 2,420.8 kJ/kg of steam; oxygen uptake 51.1 and 100.7 mmol/(L h) against 560.8 supplied
        at 1 vvm, so 9.1 and 18.0% utilisation; the 1,250 MJ/t and 13.9 kW/m3 heat estimates; and the
        reducing-matter factors 0.526 and 0.357 kg/kg giving 1.24 and 0.84 wt%. Every figure agrees and
        the brief itself says each closure is by construction.'
    sources:
      confirmed: false
      evidence: 'Confirmed: the 2022 review supports the 5% lactone content of the commercial 50% solution,
        the US$50-80 million market and the 1.2 x 10^5 t projection, the fed-batch figures (9-15 g/L/h,
        0.97-1 g/g, pH 6.0-6.5, about 34 C, mycelia reused up to five times), the purification chain to
        98% technical sodium gluconate with the cation exchanger for the free acid, and electrodialysis
        among the options. The producer''s pages support the 50% technical and food grade, the about 5%
        lactone and gluconate manufacture. Unchecked: every other cited source, none of which could be
        retrieved.'
    open:
    - 'Most sources carrying the design values could not be retrieved. The industrial study (1), which
      alone carries the 200 m3 vessel, the roughly 20 h batch, 20 g/L/h, the 0.90-0.94 mol/mol yield on
      which the reference case rests and the medium recipe that fixes the water and the biomass, returned
      an empty response. The patents (3), (4) and (5), carrying the flowsheet order, the resin capacity
      and first-cut recovery and the medium mass recipe, and the membrane study (6) are excluded by robots
      rules or their host did not answer. The food-additive specification (7) and the caustic density
      (11) returned only document metadata, the CDR package (8) was not found, and the property-package
      documentation (10) was not found. Needed: a reading of (1) first, then (3), (4), (5) and (7).'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - A reference plant capacity and operating hours are missing, so no kWh/t or kg/t here can yet be
      checked against a plant.
    - Whether any producer actually removes the unconverted syrup sugars, and with what rejection, is
      a later sourcing question; the brief shows the reducing-matter limit does not force the step.
    - Measured aqueous heat of reaction, fermenter cooling duty, sterilisation and off-gas load belong
      to the equipment phase.
---
# Gluconic acid: 50 wt% D-gluconic acid solution from glucose

**Proposed first flowsheet for [#1020](https://github.com/ChemE-as-Code/process-library/issues/1020)** (P2, [tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)): submerged *Aspergillus niger* oxidation of glucose with caustic soda dosing to sodium gluconate, then mycelium removal, decolourisation, clarification, evaporation, an assumed separation of the unconverted syrup sugars and cation exchange to the free acid. Candidate name `gluconic-acid-1`; **no process ID is reserved**.

**This brief is unreviewed. Maturity is not assessed and no validation status is claimed.** Numbers in parentheses point to the source register at the end, which also states each source's reuse terms. Every design value without a source is marked **ASSUMED** (a modelling choice) or **OPEN** (missing evidence). Nothing is copied from a third-party table, figure or text.

## Product and grade

The functional unit is **1 t of 50 wt% aqueous D-gluconic acid solution** at the plant gate, counted as gluconic acid equivalent, i.e. 500 kg of acid by the food-grade assay.

| Property of the reference product | Value | Basis |
| --- | --- | --- |
| Form | Aqueous solution, ~50 wt% | A 1969 patent records that the free acid normally reaches the market as a half-strength aqueous solution (3, col. 1 l. 28). The producer cited by the issue offers a 50% aqueous solution in both technical and food grade (9a) |
| Lactone content | About 5% of the commercial 50% solution is present as lactones at room temperature (2, §1 Introduction, PDF p. 1) | The producer's product page gives about 5% glucono-delta-lactone in the 50% solution at room temperature (9a). Neither source states whether the 5% is of the solution or of the dissolved acid — **OPEN** |
| Food-grade identity (E 574) | The additive is defined as a water solution holding both the acid and its delta-lactone; assay not less than 49.0% as gluconic acid; reducing matter not more than 2.0% as D-glucose; residue on ignition not more than 1.0%; chloride not more than 350 mg/kg; sulphate not more than 240 mg/kg; sulphite not more than 20 mg/kg (7, Annex Part 2, entry E 574) | Selected release criteria for the model |
| Not this product | Sodium gluconate (E 576), glucono-delta-lactone (E 575) | Separate entries in the same Annex (7). They are **separate products in the balance**, as the issue asks |

**Why the lactone matters for the balance.** The assay is expressed *as gluconic acid*, so lactone counts at its acid equivalent. At 5 wt% lactone the tonne therefore holds 444.94 kg of free acid and 50.00 kg of lactone — 494.94 kg of dissolved solids meeting a 500 kg assay — together with 505.06 kg of water, of which 5.06 kg was released when that lactone formed (*calculated*, with M = 178.14 and 196.155 kg/kmol from (10)). The overall balance below carries all three lines so that the composition the label claims is explicit. It does **not** change the evaporation demand: at a fixed acid-equivalent assay and a fixed tonne of product, lactonisation only moves mass between the lines of the product stream, as shown under the product split below.

**Sodium gluconate is an intermediate here, not a product.** It is the species actually made in the fermenter and the species the dominant commercial route sells; this brief converts all of it to the free acid. A plant that sells both splits the liquor after the evaporator (3-way split in (4), col. 2 l. 42–50) and would need a co-product allocation.

## Routes and demonstrated scale

| Route | Demonstrated scale in the sources read | Decision |
| --- | --- | --- |
| Submerged *A. niger* fermentation of glucose with sodium-base pH control, then cation exchange to the acid | **Industrial.** A 2026 study reports the normal operating profile of **200 m³** industrial sodium gluconate bioreactors running on an *A. niger* strain supplied by a Chinese producer (1, §3.1 and §2.1). An industrial glucose fermentation flowsheet with the cation-exchange branch to a 50% gluconic acid solution is drawn, and marked as prior art, in a 2008 patent (4, col. 2 l. 23–50) | **Selected.** It is the only route for which this brief found a named vessel size, a plant operating profile and a drawn industrial flowsheet |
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
| Out | 1 t of 50 wt% acid solution; mycelium cake, incinerated or re-used as inoculum (4, col. 2 l. 28–32; 5, col. 3 l. 31); spent carbon; evaporator condensate; fermenter off-gas (CO₂, spent air, moisture); sodium-salt regenerant effluent and column rinse; off-cuts of the exchange column that are recycled or purged; the sugar purge liquor carrying the unconverted syrup sugars (**ASSUMED** step, see the balance) |
| Inside the gate | Medium make-up and sterilisation, inoculum train, production fermentation with caustic dosing, mycelium filtration and washing, decolourisation, clarification, evaporation, the **ASSUMED** separation of the unconverted syrup sugars, cation exchange and its regeneration, product make-down and storage |
| Excluded (**ASSUMED**) | Starch hydrolysis to glucose, caustic and acid manufacture, resin and carbon manufacture, effluent treatment, packing and distribution, and the sodium gluconate and lactone finishing lines |

The sequence follows the prior-art industrial flowsheet of (4): fermentation, broth filtration, decolorizer, clarifier, evaporator, then either spray drying to technical sodium gluconate, crystallisation to a pure salt, or a **cation exchanger** to remove sodium ions when a 50% gluconic acid solution is wanted (4, col. 2 l. 23–50). A 2022 review gives the same chain — the cells are taken out of the culture liquid by sterile centrifuging or vacuum filtering, and the clear liquid then passes filtration, precipitation, colour removal, neutralisation, evaporation and crystallisation to reach a 98% technical sodium gluconate, while the free acid is won by running the concentrated salt solution over a cation exchanger (2, §2.1 Production Status and Recent Progress, PDF p. 5). Two further points in the same patent matter for the model: how fast gluconate is forming can be read off the caustic dosing rate, and a batch may be finished in as little as 19 hours (4, col. 2 l. 17–20); the cells removed at the broth filter are either burnt or sent back round (4, col. 2 l. 28–32), which is the fate assumed for the cake in the boundary table.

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
| Effect of re-using the mycelium (same patent) | A press-cake inoculum cut the batch from 28.5 h to 16 h, taking glucose from 23.2% to 0.3%, which the patent describes as saving twelve hours | (5), col. 4 l. 34–49 |
| Agitator power, industrial aeration rate, sterilisation duty, mycelium cake mass and moisture | **OPEN** | |

**Reference case for the balance (ASSUMED):** molar yield 0.92, the middle of the sourced 0.90–0.94 range; full neutralisation during fermentation; all sodium removed by a cation exchanger regenerated with sulfuric acid; medium water from the 1952 patent's mass recipe; biomass set by the nitrogen in the medium; feed syrup at the reference grade of [#729](https://github.com/ChemE-as-Code/process-library/issues/729); a separation that sends all of the unconverted syrup sugars to waste; 5 wt% lactone in the product.

## Mass balance per tonne of product

Two balances follow. The first checks the reaction bookkeeping on the reacting species alone. The second is the **illustrative overall balance**: it adds the feed syrup, the medium water, the nutrients, the biomass and the free-acid/lactone split of the product, so that every stream crossing the gate appears.

### Reactions

*Calculated* by atom conservation; molar masses from (10), `chemicals` 1.5.2, which carries CAS-indexed formula weights.

- C₆H₁₂O₆ + ½ O₂ → C₆H₁₂O₇ — glucose to gluconic acid
- C₆H₁₂O₇ + NaOH → NaC₆H₁₁O₇ + H₂O — neutralisation in the fermenter
- CO(NH₂)₂ + H₂O → 2 NH₃ + CO₂ and (NH₄)₂HPO₄ → 2 NH₃ + H₃PO₄ — release of the medium nitrogen
- 0.175 C₆H₁₂O₆ + 0.2 NH₃ → CH₁.₈O₀.₅N₀.₂ + 0.45 H₂O + 0.05 CO₂ — growth, per C-mol of dry biomass
- C₆H₁₂O₆ + 6 O₂ → 6 CO₂ + 6 H₂O — the glucose that is neither product nor biomass
- 2 NaC₆H₁₁O₇ + H₂SO₄ → 2 C₆H₁₂O₇ + Na₂SO₄ — sodium release across the resin and its regeneration, written as the overall change
- C₆H₁₂O₇ ⇌ C₆H₁₀O₆ + H₂O — lactonisation in the concentrated product

The biomass formula CH₁.₈O₀.₅N₀.₂ is **ASSUMED** (a conventional average cell composition; no source is claimed for it). Its coefficients above are *calculated* by atom balance with the carbon not retained in the cell leaving as CO₂.

### Fate of the glucose

Product = 500.00 kg of acid equivalent = 2.5490 kmol. Glucose at 100% molar yield would be 459.22 kg; at the reference 0.92 mol/mol the feed is **499.15 kg**, leaving 39.93 kg of non-product glucose, which the growth stoichiometry above splits:

| Fate | Glucose, kg | Share of the feed | Basis |
| --- | ---: | ---: | --- |
| Gluconic acid | 459.22 | 92.0% | 0.90–0.94 mol/mol (1), §3.1; 0.92 is the **ASSUMED** mid-point |
| Dry biomass | 2.74 | 0.55% | set by the medium nitrogen, below |
| Respired to CO₂ and water | 37.19 | 7.45% | by difference from the two rows above |

**The biomass is fixed by nitrogen, not assumed.** The fermentation medium supplies urea at 0.2 g/L and diammonium phosphate at 0.25 g/L (1, §2.1), i.e. 17.4 mol of nitrogen in the 1,663.8 L of medium that carries 499.15 kg of glucose at 300 g/L (*calculated*). With the assumed cell formula, whose nitrogen content is 11.4 wt%, that nitrogen supports **2.14 kg of dry cells per tonne of product, or 1.29 g/L** (*calculated*). The study reports maximum dry cell weights of 1.3–2.6 g/L (1, §3.4.2, §3.4.3), so the nitrogen in the baseline medium accounts for the bottom of that range and no more; the higher values come from runs in which the nitrogen source itself was varied (1, §3.4.1). Biomass is therefore a small, bounded term, and the respired remainder is the large one. Its size still moves with the yield: at 0.94 mol/mol the non-product glucose falls to 29.3 kg and at 0.90 it rises to 51.0 kg (*calculated*), and keto-acid by-products and residual sugar, which this balance does not carry, would take a share of it (**OPEN**).

### Reacting species only

| Stream | kg in | kg out |
| --- | ---: | ---: |
| Glucose | 499.15 | |
| Oxygen, to product (1.2745 kmol) | 40.78 | |
| Oxygen, to respiration (1.2387 kmol) | 39.64 | |
| Sodium hydroxide, 100% | 101.95 | |
| Sulfuric acid, 100%, stoichiometric | 125.00 | |
| Nitrogen nutrients (urea 0.33 + diammonium phosphate 0.42) | 0.75 | |
| Gluconic acid equivalent in product | | 500.00 |
| Carbon dioxide (respiration 54.51 + urea 0.24 + growth 0.19) | | 54.95 |
| Dry biomass | | 2.14 |
| Sodium sulfate | | 181.03 |
| Phosphoric acid from the diammonium phosphate | | 0.31 |
| Reaction water (neutralisation 45.92 + respiration 22.31 + growth 0.70 − urea hydrolysis 0.10) | | 68.84 |
| **Total** | **807.27** | **807.27** |

**Closure residual** (*calculated*) = **0.00 kg at the displayed precision**, 0.003 kg unrounded. Displayed components are rounded, so a column may not re-add to the last digit; the totals carry the unrounded values. The table closes **by construction**, because the respired glucose is the by-difference line of the table above it, not a measurement.

### Illustrative overall balance

Added here: the syrup that carries the glucose, the water that dilutes it, the mineral nutrients, and the product split into free acid, lactone and water. **ASSUMED** inputs are the feed syrup grade, the medium strength on a mass basis, 50 wt% delivered caustic, and 5 wt% lactone in the product.

*Medium water.* The 1952 patent's recipe mixes 100 US gal of water with 300 lb of glucose (5, col. 4 l. 20–25), which is 2.777 kg of water per kg of glucose, or 26.5 wt% glucose (*calculated*, taking 3.785 L/gal, 0.4536 kg/lb and water at 998.2 kg/m³). At a solution density near 1.11 kg/L that is about 294 g/L, within 2% of the 300 g/L industrial medium (1, §2.1), so the two sources describe a medium of much the same strength and the mass recipe can set the water. It also sits inside the 15–40% glucose the same patent gives as its medium range (5, col. 3 l. 45). Per tonne of product the medium then holds **1,386.0 kg of water** (*calculated*). That 2% also sets the accuracy of every water figure below.

*Feed syrup.* Taking the reference syrup of [#729](https://github.com/ChemE-as-Code/process-library/issues/729) — 71% dry substance at DX 95.5, i.e. 67.8 wt% glucose — the 499.15 kg of glucose arrives in **736.2 kg of syrup**, which also brings 213.5 kg of water and 23.5 kg of other sugars (*calculated*).

| Stream | kg in | kg out | Note |
| --- | ---: | ---: | --- |
| Glucose syrup, 71% DS, DX 95.5 | 736.15 | | glucose 499.15, other sugars 23.52, water 213.48 |
| Make-up water to the medium | 1,172.55 | | medium water 1,386.03 less the water in the syrup |
| Urea | 0.33 | | 0.2 g/L (1), §2.1 |
| Diammonium phosphate | 0.42 | | 0.25 g/L (1), §2.1 |
| MgSO₄·7H₂O | 0.33 | | 0.2 g/L (1), §2.1 |
| KH₂PO₄ | 0.28 | | 0.17 g/L (1), §2.1 |
| Caustic soda, 50 wt% | 203.91 | | NaOH 101.95 and carrier water 101.95 |
| Oxygen consumed from air | 80.42 | | nitrogen and unused oxygen pass through, see the aeration section |
| Sulfuric acid, 100% | 125.00 | | stoichiometric regenerant only |
| Product solution | | 1,000.00 | free gluconic acid 444.94, glucono-δ-lactone 50.00, water 505.06 |
| Carbon dioxide | | 54.95 | |
| Dry mycelium | | 2.14 | cake moisture is counted in the water line |
| Other sugars, unconverted, to the sugar purge | | 23.52 | **ASSUMED** separation keeps them out of the product, see below |
| Phosphate and mineral residues | | 0.92 | H₃PO₄ 0.31, MgSO₄·7H₂O 0.33, KH₂PO₄ 0.28 |
| Sodium sulfate in regenerant effluent | | 181.03 | |
| Water to condensate, cake moisture, sugar purge, effluent and rinses | | 1,056.83 | **by difference** |
| **Total** | **2,319.39** | **2,319.39** | |

**Closure residual** (*calculated*) = **0.00 kg**, with the water line taken by difference, so that line is not itself a check. It can still be re-derived the other way round: the water entering (syrup 213.48, make-up 1,172.55 and caustic carrier 101.95, together 1,487.99) plus the water the reactions make (68.84, as in the table above) plus the 5.06 kg released when part of the acid lactonises is 1,561.89 kg, and taking out the 505.06 kg that leaves in the product gives **1,056.83 kg**, the by-difference line to the last digit shown. Both routes use the same inputs, so this checks the arithmetic, not the assumptions. Throughout both tables the displayed figures are rounded while the totals carry the unrounded values, so a column may not re-add exactly in the last digit.

**The product split.** At 5 wt% lactone the tonne holds 444.94 kg of free acid, 50.00 kg of glucono-δ-lactone and 505.06 kg of water (*calculated*). The lactone stands for 55.06 kg of acid equivalent, which is why the assay of 500 kg as gluconic acid is met by only 494.94 kg of dissolved solids; the missing 5.06 kg is the water that lactonisation released, and it appears in the product's own water.

**Lactonisation does not move the evaporator duty.** A lactone-free product of the same assay would hold 500.00 kg of acid and 500.00 kg of water. In the 5 wt% lactone case, 55.06 kg of that acid has turned into 50.00 kg of lactone plus 5.06 kg of water *inside the product*, so the tonne holds 494.94 kg of solids and 505.06 kg of water — of which only 500.00 kg came from upstream (*calculated*). The water the plant has to take out ahead of the product is therefore **500.00 kg short of the broth water in both cases**, and the 5.06 kg row in the water table below cancels exactly against the extra 5.06 kg in the product water row. Lactone content matters for the assay, for the label and for the lactone–acid equilibrium the finishing step must hold, not for how much water is evaporated.

**The unconverted syrup sugars, and the separation this balance assumes.** A DX 95.5 syrup brings 23.52 kg of non-glucose sugars per tonne of product (*calculated*; DX counts D-glucose only, so this is the rest of the dry substance — #729 keeps DX apart from DE for exactly this reason). *A. niger*'s glucose oxidase does not convert them and they are not ionic, so the cation exchanger passes them with the acid, and nothing in the sourced flowsheet of (4) removes them. Left alone they would end up in the product, and the balance has to say which of the two cases it models:

| Treatment of the 23.52 kg | Product composition per tonne | Water to remove | Reducing matter contributed |
| --- | --- | ---: | --- |
| **Selected (ASSUMED): a separation rejects them to a waste liquor** | acid 444.94, lactone 50.00, water 505.06 | 1,056.83 kg | None from this term; the residual glucose of the batch remains, **OPEN** |
| Variant: no separation, they stay in the liquor | acid 444.94, lactone 50.00, other sugars 23.52, water 481.54 | 1,080.35 kg | About **1.2 wt% as D-glucose** on the feed brief's maltose assumption, inside the 2.0% limit of E 574 (7) but using most of its allowance — see the estimate below |

**Sugar mass is not reducing matter, and this brief does not claim a food-grade failure.** The E 574 limit is 2.0% reducing matter *as D-glucose* (7), a measure of reducing power, not of sugar mass: a DP2 or higher sugar carries one reducing end per molecule, so a kilogram of it counts as less than a kilogram of glucose. #729 counts the non-glucose 4.5% of its dry substance as maltose (**ASSUMED** there) and reports a calculated DE of about 98 against its DX of 95.5 — the same point in the feed's own numbers. On that assumption the reducing-end ratio is 180.156 ÷ 342.297 = **0.526 kg of D-glucose equivalent per kg** (*calculated*, molar masses from #729), so the 23.52 kg counts as about **12.4 kg, or 1.24 wt% of the tonne**: below the limit, with about 62% of the allowance used. Higher sugars count for still less — 0.357 kg/kg at DP3, i.e. 8.4 kg or 0.84 wt%. Only the upper bound in which every gram behaved as glucose gives 2.35 wt% and crosses the limit, and that bound is not physical for a hydrolysate. Three things are **OPEN** and would move the estimate: the syrup's real DP distribution; the response factors of the method behind the E 574 limit, which are empirical rather than stoichiometric, so no sourced factor is claimed here; and the glucose left at the end of the batch, which does count gram for gram (0.037% of the broth in a patent example, (5), col. 4 l. 10–11, would be about 0.8 kg, or 0.08 wt% of the tonne, if all of it reached the product). Reading the 23.52 kg straight off as 2.35% reducing matter would be a mass-for-reducing-power substitution, and no food-grade failure is asserted here on that basis.

The selected case is the one carried in the table above. The **ASSUMED** step is a polishing separation on the concentrated liquor — a chromatographic or membrane cut of the sugars from the gluconate — placed before the cation exchanger so that the sugars do not reach the product. No source read here names such a step on a gluconic acid plant, so the step itself is **OPEN**, and on the estimate above it is **not forced by the reducing-matter limit**: it is a modelling choice that keeps the product stream to acid, lactone and water and keeps the margin on that limit, and the variant row is the alternative. A perfect split is **ASSUMED**: all 23.52 kg to waste, no gluconate lost with it. **OPEN**: which separation a plant actually uses, if any, its sugar rejection, the gluconate it carries over (which would raise the glucose feed above 499.15 kg), and the water that leaves with the purge, which is inside the by-difference water line and whose share of it is not resolved here. A cleaner feed is the other lever: at the fixed 499.15 kg of glucose the term scales with (100 − DX)/DX, so a higher-DX syrup shrinks it in proportion. **No DX threshold follows from the E 574 limit here**, because DX 95.5 already sits inside it on the estimate above; the trade-off against syrup cost is **OPEN**. No source read here states what the industry does with these sugars; this is a modelling choice, not evidence.

**What the balance leaves out.** Air other than the oxygen consumed; the water and liquor held in the mycelium cake; the resin rinse and the dilution the exchange column adds; cleaning chemicals; carbon and resin make-up; residual glucose at the end of the batch (0.037% of the broth in a patent example, (5), col. 4 l. 10–11); and any keto-acid by-products. Each is **OPEN**.

## Sodium and the ion-exchange account

| Quantity | Value | Basis |
| --- | --- | --- |
| Sodium through the loop | 2.5490 kmol = 58.60 kg Na per tonne of product | *calculated* from the neutralisation stoichiometry |
| Resin operating capacity | **1.93 eq per litre of resin**, *calculated* from a patent example: 2500 mL of filtrate fed to a column holding 1 litre of a sulfonated styrene-divinylbenzene resin in the hydrogen form, run until sodium broke through, raised the gluconic acid content of the total effluent from 906 g to 1284 g (378 g ÷ 196.155 g/mol = 1.927 mol of gluconate converted per litre of resin) (3, col. 13 l. 53–68) | the example's own masses |
| Resin cycled per tonne of product | **1.32 m³ of resin-passes** (2,549 mol Na ÷ 1.93 eq/L = 1,321 L, *calculated*) | as above |
| Acid recovered sodium-free in the first cut | 996 g of the 1284 g in the total effluent, i.e. **77.6%** (*calculated*); the rest leaves in later, sodium-bearing cuts (3, col. 13 l. 65–68) | the same example |
| Regenerant acid | Stoichiometric minimum 125.0 kg H₂SO₄ (100%) per tonne. Plants run an excess; the factor and the rinse volume are **OPEN**, so the real acid demand and the real sulfate load are higher by an unknown margin | *calculated* |
| Effluent | At the stoichiometric minimum, 181.0 kg Na₂SO₄ per tonne of product, plus excess acid, rinse water and the organics in the off-cuts | *calculated* |

The 1.93 eq/L figure and the 77.6% first-cut recovery come from a single laboratory column in a 1969 patent and are **not plant data**; they are used here to size the step, not to specify it. The partial-neutralisation variant would reduce every line in this table in proportion to the free-acid fraction of the broth (3, col. 4 l. 71; col. 16 l. 5). The electro-membrane alternative replaces the whole table with electricity: 1.28 kWh per kg of gluconic acid in a three-compartment laboratory cell (6, Abstract) is **640 kWh per tonne of product** (*calculated*, 500 kg of acid equivalent × 1.28 kWh/kg); the bipolar-membrane cell in the same study would need 1,850 kWh/t at 3.7 kWh/kg. Both are laboratory results and scale-up losses are **OPEN**, so they are an order-of-magnitude comparison with the regenerant acid, not design values.

## Water, evaporation and steam

The water inventory comes straight from the overall balance above, so it rests on the same **ASSUMED** medium strength and feed syrup. The broth leaving the fermenter holds **1,556.8 kg of water** per tonne of product (1,487.99 entering plus 68.84 made by the reactions), against 582.6 kg of dissolved and suspended solids, i.e. a broth of about **26 wt% sodium gluconate** (*calculated*). That is the figure a plant source should be checked against first, because every duty below scales with it.

| Water stream, per tonne of product | kg | Basis |
| --- | ---: | --- |
| In with the syrup | 213.5 | 29 wt% water in a 71% DS syrup |
| Added as make-up to reach the medium strength | 1,172.6 | difference between the medium water and the syrup water |
| In with 50 wt% caustic | 102.0 | **ASSUMED** delivered strength; the 10 M solution used in (1), §2.1 would bring **237.0 kg** instead, see below |
| Made by neutralisation, respiration and growth, less urea hydrolysis | 68.8 | stoichiometry |
| Made by lactonisation in the product | 5.1 | at 5 wt% lactone; **cancels against the next row**, see below |
| Leaves in the product | −505.1 | 1 t at 50 wt%, i.e. 500.0 kg of upstream water plus the 5.1 kg the lactone released |
| **To remove, or to leave with the cake, the sugar purge, effluent and rinses** | **1,056.8** | |

**The caustic carrier water, if the plant dosed 10 M caustic.** The balance above buys 50 wt% caustic, so each 101.95 kg of NaOH comes with the same mass of water. The 10 M solution that (1), §2.1 dosed is weaker and would bring more. A 10 mol/L solution holds 10 × 39.997 g/L = **0.400 kg NaOH per litre**, and an approximately 30 wt% NaOH solution has a density of **1.33 kg/L at 20 °C** (11, Annex IV Section B, Method 2.1, reagent 4.8). The 101.95 kg of NaOH therefore occupies 101.95 / 0.400 = 254.9 L, which weighs 254.9 × 1.33 = 339.0 kg, so the carrier water is (101.95 / 0.400) × 1.33 − 101.95 = **237.03 kg** per tonne of product (*calculated*), 135.1 kg more than the 50 wt% case and about 0.13 GJ/t more boiler heat at three effects (135.1 × 0.40 × 2.4208 MJ, with the steam factor and boiler heat used in the table below). The two figures are mutually consistent: 0.400 / 1.33 = **30.1 wt% NaOH**, within 0.2% of the "approximately 30 %" the density is quoted for, so this is a round reagent specification and not a measurement — three significant figures are the most it carries. Which strength is actually delivered is **OPEN**; the balance keeps the 50 wt% assumption, and this row shows the size of the error if that is wrong.

**The two lactone rows cancel.** The 5.1 kg made by lactonisation is also part of the 505.1 kg leaving in the product, so the net draw on the upstream water is 500.0 kg, the same as for a lactone-free product of the same assay (*calculated*). The lactone content therefore sets the product's composition, not the water the plant must remove.

**The evaporator's share of that 1,056.8 kg is not yet fixed.** Water leaving with the mycelium cake, with the assumed sugar purge and with the spent liquor reduces it; the dilution the ion-exchange column adds, which must then be taken out again, increases it. All are **OPEN**, so the figure below is an illustration of the duty's size, not a bound in either direction.

Steam, on a **boiler-heat** basis throughout. Saturated steam at 6 bar absolute carries 2,756.3 kJ/kg and feedwater at 80 °C 335.5 kJ/kg, so the boiler supplies **2,420.8 kJ per kg of steam** (*calculated* with `chemicals` 1.5.2, module `iapws`, function `iapws95_properties`, i.e. the IAPWS-95 formulation of Wagner and Pruß 2002 — not read here) (10). Steam per kg of water evaporated is **ASSUMED**.

| Evaporator | Steam per kg water (ASSUMED) | Steam, kg/t | Boiler heat, MJ/t |
| --- | ---: | ---: | ---: |
| Single effect | 1.10 | 1,163 | 2,814 |
| Two effects | 0.55 | 581 | 1,407 |
| Three effects | 0.40 | 423 | 1,023 |

A plant can cut this at the fermenter rather than the evaporator: at 30 wt% sodium gluconate instead of 26 wt%, the broth would carry about 1,271 kg of water and leave about 771 kg to remove, a quarter less (*calculated*, holding the 582.6 kg of solids constant). Medium sterilisation, mycelium drying and any second concentration after the exchanger are **not** in these figures and are **OPEN**. Boiling point rise, feed preheating and heat losses are neglected (**ASSUMED**).

## Oxygen, air and heat

From the industrial maximum glucose consumption rate of 20 g/L/h (1, §3.1) = 0.1110 kmol/(m³·h) (*calculated*):

| Quantity | Value | How obtained |
| --- | --- | --- |
| Oxygen uptake, product formation only | **51.1 mmol/(L·h)** | 0.1110 × 0.5 × 0.92 |
| Oxygen uptake, adding the respired 7.45% | **100.7 mmol/(L·h)** | 0.1110 × (0.5 × 0.92 + 6 × 0.0745); growth takes no oxygen in the stoichiometry used |
| Air supplied at 1.0 vvm | 2.677 mol/(L·h), i.e. 560.8 mmol O₂/(L·h) | 60 L/(L·h) ÷ 22.414 L/mol × 0.2095 (**ASSUMED** 0 °C, 101.325 kPa and 20.95% O₂) |
| Implied oxygen utilisation at 1.0 vvm | 9.1% for product formation alone, 18.0% with respiration | ratio of the rows above |

The 1.0 vvm belongs to the 50 L scale-down vessel, matched to the industrial oxygen uptake rate (1, §3.1); applying it to the 200 m³ vessel is **ASSUMED**, and the industrial aeration rate, the vessel pressure and k_La are **OPEN**. The study gives three reasons why a plant cannot simply blow more air: the power it costs, the limits of the installed machinery, and the shear the cells will take (1, §3.1), which is the reason to carry air rate as a design variable rather than a constant.

**Heat of reaction — an estimate, not a measurement.** `chemicals` 1.5.2 returns ideal-gas standard enthalpies of formation for glucose and gluconic acid only by the **Joback group-contribution method** (`Hfg_methods` returns `['JOBACK']`), i.e. Joback and Reid 1987 as implemented in that package — not read here (10). On that basis the oxidation releases 264.7 kJ/mol and complete combustion of glucose 2,777 kJ/mol (*calculated* as 6 ΔfH°(CO₂, −393.51) + 6 ΔfH°(H₂O, g, −241.82) − ΔfH°(glucose, g), the two reference values also from (10)).

| Derived figure | Value | Caveats |
| --- | --- | --- |
| Heat released per tonne of product | **≈ 1,250 MJ** (2.549 kmol × 264.7 + 0.2064 kmol × 2,777) | **ASSUMED**: group-contribution gas-phase data used for an aqueous reaction; heats of solution, dilution and neutralisation are not included |
| Peak fermenter cooling duty | **≈ 13.9 kW/m³**, i.e. about 2.8 MW on a 200 m³ vessel at its stated working rate | the same caveats, plus agitator and compression heat, which are **OPEN** |

Neutralisation of 2.549 kmol of acid with caustic adds its own heat of neutralisation, **OPEN**. These two rows are illustrations for sizing a cooling system, not design duties.

## Overlap with the library

| Item | Found | Note |
| --- | --- | --- |
| `coverage.yaml` | No gluconic acid or sodium gluconate entry | A new entry would be unranked ([ADR 0073](../adr/0073-a-new-coverage-entry-is-unranked.md)) |
| `lci/open/chemicals-organics-b3.yaml` | `gluconic-acid-fermentation-glucose`, a Tier-0 estimate whose reference product is, like this brief's, the acid counted in a 50 wt% solution, with an **ASSUMED** 0.90 kg/kg yield on glucose and oxygen from air | Same product basis as this brief. Its yield is a *mass* ratio against a mass maximum of 1.089 kg/kg; the reference case here is a *molar* yield of 0.92, which is 1.00 kg acid per kg glucose (*calculated*), so the two differ by about 11%. A process entry would replace the estimate |
| `lci/open/coverage/candidates.yaml` | rank 889, `gluconic-acid`, 0.15 Mt/a and 2.5 kg CO₂e/kg, both **ASSUMED**, `covered_by` the Tier-0 activity | The volume assumption is of the same order as the projection in (2) but is not sourced there |
| Glucose feed | [#729](https://github.com/ChemE-as-Code/process-library/issues/729) (glucose syrup and crystalline dextrose, discovery brief only) and the Tier-0 `glucose-corn-wet-milling` in `lci/open/chemicals-feeds-c1.yaml` | The syrup is **far more concentrated than the medium**, not less: 67.8 wt% glucose at 71% DS and DX 95.5, against about 26.5 wt% in the medium, so the plant dilutes the syrup about 2.6-fold. Per tonne of product that is 736.2 kg of syrup plus 1,172.6 kg of make-up water (*calculated*, see the overall balance). Link the feed **per kg of glucose**, as #729 recommends, and carry the dilution water on this plant's side of the fence |
| Non-glucose sugars in the syrup | 4.5% of the syrup's dry substance at DX 95.5 (#729) | 23.5 kg per tonne of product, i.e. 4.2% of the gluconate made (*calculated*). Glucose oxidase does not convert them and they are not ionic, so they travel with the acid through the exchange column unless a separation takes them out. The balance **ASSUMES** a separation and sends all 23.5 kg to a waste liquor. Counted as reducing matter *as D-glucose*, the E 574 measure, the same mass is about 12.4 kg on #729's maltose assumption, i.e. 1.24 wt% of the tonne, inside the 2.0% limit, so the separation is a modelling choice and not a release requirement (see the balance). A higher-DX feed shrinks the term in proportion; the trade-off against syrup cost is **OPEN** |
| Caustic soda | `chlor-alkali-1` | 101.95 kg of 100% NaOH per tonne of product |
| Sulfuric acid | `sulfuric-acid-1` | Regenerant; the excess factor is **OPEN** |
| Neighbouring fermentations | [#923](https://github.com/ChemE-as-Code/process-library/issues/923) citric acid and [#713](https://github.com/ChemE-as-Code/process-library/issues/713) xanthan gum briefs; `l-lysine-1`, `lactic-acid-1`, `penicillin-g-1` | #923 shares the organism, the aerobic fermenter, the carbon and ion-exchange polishing steps,; its medium preparation and mycelium handling should be reused. The #923 brief records that the same producer's Pernhofen installation also makes gluconate; the report it cites for that was not read here |
| Effluent | `wwtp-mle`, `wwtp-a2o`, `anaerobic-wastewater-pretreatment-1` | The regenerant effluent is a salt load, not an organic one; compatibility is **OPEN** |

## Open questions

**Tier 1 — material balance**

1. The split of the 8% non-product glucose at plant scale. This brief fixes the biomass term from the medium nitrogen (2.14 kg/t) and puts the rest on respiration; a measured carbon balance would show how much is really keto-acid by-product and residual sugar.
2. Broth concentration in wt% at a plant, against the 26 wt% this balance derives, and the water held in the mycelium cake, the washes and the resin rinse. Each tonne of water the fermenter does not carry is about 1 GJ of boiler heat off the evaporator at three effects.
3. The regenerant excess factor, rinse volume and first-cut recovery at plant scale, and what happens to the sodium-bearing off-cuts.
4. What becomes of the unconverted syrup sugars: the separation this brief assumes (and its sugar rejection and gluconate carry-over), a higher-DX feed, or simply carrying them into the product. Deciding it needs the syrup's DP distribution and the response factors of the E 574 reducing-matter method, neither of which this brief sources; on its own estimate the 23.5 kg/t counts as about 1.24 wt% as D-glucose, inside the 2.0% limit.
5. Whether the sold 5% lactone content is of the solution or of the dissolved acid, and the crystallisation or evaporation conditions that set it.
6. Which acidification step today's producers actually use — ion exchange, electrodialysis or another — and at what scale.

**Tier 2 — equipment, utilities and emissions**

7. Industrial working volume, aeration rate, vessel pressure, agitator power and k_La for the 200 m³ class of vessel.
8. Measured heat of reaction in aqueous phase and the fermenter cooling duty, against the estimate above.
9. Sterilisation and evaporation duties, the number of effects, and whether a second concentration follows the exchanger.
10. Off-gas composition and flow, condensate load, and the organic and sulfate load of the combined effluent.
11. A reference plant capacity and annual operating hours, without which no kWh/t or kg/t conversion in this brief can be checked against a plant.

## Next bounded deliverable

A reference-case data sheet for the fermentation section alone: working volume, batch schedule, air rate, oxygen transfer and cooling duty for a 200 m³ vessel, with every value sourced or declared ASSUMED, as the input to a `process.yaml` draft. The recovery train should follow only once the questions in Tier 1 items 2, 3 and 4 are answered, because the water and salt loads dominate the inventory and currently rest on an assumed medium strength rather than a plant measurement.

## Source register

| # | Source | Reuse terms |
| --- | --- | --- |
| 1 | J. Sun, et al., [Metabolic state-driven monitoring and control of abnormal pigment formation in sodium gluconate fermentation by *Aspergillus niger*](https://doi.org/10.1016/j.synbio.2026.06.002), *Synthetic and Systems Biotechnology* **16**, 1–12, published online 2026 (issue dated February 2027). Read §2.1 Strain and culture condition, §3.1 Recapitulation of the industrial-scale yellow pigmentation phenotype in a 50 L scale-down bioreactor, §3.4.2, §3.4.3 and §3.5 | CC BY 4.0 (stated in the article and in the Crossref licence record). Numbers used |
| 2 | Y. Ma, B. Li, X. Zhang, C. Wang, W. Chen, [Production of Gluconic Acid and Its Derivatives by Microbial Fermentation: Process Improvement Based on Integrated Routes](https://doi.org/10.3389/fbioe.2022.864787), *Frontiers in Bioengineering and Biotechnology* **10**, 864787, 16 May 2022. Read §1 Introduction (PDF p. 1: lactone content of the 50% solution, market) and §2.1 Production Status and Recent Progress (PDF p. 5: fed-batch conditions, downstream purification sequence) | CC BY 4.0. Numbers used |
| 3 | J. Zilfer, A. S. Gaffney, S. Rothenberg, T. J. Cairney (Pabst Brewing Company), [US 3,454,501](https://patentimages.storage.googleapis.com/pdfs/US3454501.pdf), *Aldonic acid and aldonate compositions and production thereof*, granted 8 July 1969. Cited at col. 1 l. 28; col. 4 l. 71; col. 13 l. 53–68; col. 16 l. 5. Column numbers read from the printed column headers; line numbers from the printed gutter markers | USPTO: patent text and drawings are typically free of copyright. Numbers used |
| 4 | B.-W. Chun, A. A. Jeknavorian, C. B. Porteneuve (W. R. Grace & Co.), [US 7,462,236 B2](https://patentimages.storage.googleapis.com/pdfs/US7462236.pdf), *Gluconate broth for cement and concrete admixture*, granted 9 December 2008. Cited at col. 2 l. 17–50, the description of its FIG. 1, which the patent marks as prior art | USPTO, as above. Used for the flowsheet sequence only |
| 5 | C. K. Crocker, A. J. Moyer, V. F. Pfeifer (US Department of Agriculture), [US 2,602,768](https://patentimages.storage.googleapis.com/pdfs/US2602768.pdf), *Process for the manufacture of sodium gluconate*, granted 8 July 1952. Cited at col. 3 l. 31 and l. 40–45; col. 4 l. 6–14, l. 20–25 and l. 34–49 | USPTO, as above; granted under the act of 3 March 1883 to the US Government. Numbers used as ranges only |
| 6 | T. Chakrabarty, V. K. Shahi, [In situ ion substitution of sodium gluconate: Comparison of bipolar membrane electrodialysis and electro-membrane reactor for producing gluconic acid](https://doi.org/10.22079/jmsr.2015.12302), *Journal of Membrane Science and Research* **1**(1), 16–25, 2015. Read the Abstract, §3.2 and the Conclusions | CC BY. Numbers used, flagged as laboratory scale |
| 7 | Commission Regulation (EU) No 231/2012 laying down specifications for food additives, consolidated text [02012R0231-20240423](https://publications.europa.eu/resource/celex/02012R0231-20240423), Annex Part 2, entries E 574, E 575 and E 576 | Reuse of EU legal texts under Decision 2011/833/EU. Values used |
| 8 | US EPA, 2024 Chemical Data Reporting public database, [CSV package](https://www.epa.gov/system/files/other-files/2026-04/2024-cdr-public-csv-data.zip): (a) *Nationally Aggregated Production Volumes*, rows for CASRN 526-95-4, 527-07-1 and 90-80-2; (b) *Manufacture-Import Information*, the same CASRNs; (c) *2024 CDR Public Database Dictionary.pdf*, p. 2, definition of PV and of the nationally aggregated column | US federal work, no copyright asserted. Numbers used |
| 9 | Jungbunzlauer company pages, read 29 December 2026: (a) [Gluconic Acid product page](https://www.jungbunzlauer.com/en/products/gluconates/gluconic-acid) — 50% aqueous solution in technical and food grade, lactone content, production by fermentation of glucose; (b) [company history](https://www.jungbunzlauer.com/about/history/) — sodium gluconate production at Marckolsheim from 1996, citric acid and xanthan at Pernhofen | Company website, no open licence established. Used for qualitative statements; the lactone figure is independently carried by (2) |
| 10 | C. Bell and contributors, `chemicals` 1.5.2 (MIT licence), [documentation](https://chemicals.readthedocs.io/): `MW` for formula weights; `Hfg` with `Hfg_methods` returning only `JOBACK`, i.e. the Joback group-contribution method (Joback and Reid 1987, not read here); `chemicals.iapws.iapws95_properties` for steam enthalpies, i.e. IAPWS-95 (Wagner and Pruß 2002, not read here) | MIT. Values used, with the method named at each use |
| 11 | Regulation (EC) No 2003/2003 of the European Parliament and of the Council of 13 October 2003 relating to fertilisers, OJ L 304, 21.11.2003, [PDF](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:32003R2003) ([ELI](http://data.europa.eu/eli/reg/2003/2003/oj)). Annex IV, Section B, Method 2.1 (determination of ammoniacal nitrogen), reagent 4.8 on OJ p. L 304/78, which specifies a sodium hydroxide solution of approximately 30 % NaOH at a density d20 of 1,33 g/ml, i.e. at 20 °C as that annex uses the notation throughout. Repealed with effect from 16 July 2022 by Regulation (EU) 2019/1009 and cited here as a historical text | Reuse of EU legal texts under Decision 2011/833/EU. One value used, as a round reagent specification, not a measurement |

**Sources set aside, with no values taken from them**

- P. Ramachandran et al., *Gluconic Acid: Properties, Applications and Microbial Production*, *Food Technology and Biotechnology* **44**(2), 2006, 185–195, read in part. Open-access hosting, but no licence could be established for the 2006 issue, so it is used for nothing here.
- J. B. Odenthal and C. E. Schultz, *Productie van natriumgluconaat m.b.v. Aspergillus Niger*, TU Delft plant design report FVO 2878, 1991. A student design exercise for a 10,000 t/a plant, not plant data, and its repository record page did not resolve, so no licence could be established. No values used.
- *Gluconic Acid*, Ullmann's Encyclopedia of Industrial Chemistry — listed on the issue and summarised in its cross-reference comment. **Not read for this brief**, and in any case no encyclopedia content may be reproduced here.
