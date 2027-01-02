---
stage: design-brief/v1
issue: 1052
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: specialty chemicals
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
    document: 1052-ionic-liquids.md
    issue: 1052
    author: codex
  sha256: 6cc278dc46bf821ce1358c96f31fa04681ab8b1e399803865c7425b1cb3cc659
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Material balance sets 1,000 kg of dry salt equivalent at the outlet. Laboratory productivity
          of 238 g/day is given as evidence only.
      feeds:
        state: present
        evidence: Material balance lists 217.55 kg 1-methylimidazole and 893.56 kg purchased N-butyl bistriflimide
          per tonne, both neat and equimolar.
      product_grade_state:
        state: present
        evidence: Product assumes liquid BMIM TFSI at 99.9% purity or better, at most 20 ppm water and
          at most 10 ppm total halides. The buyer's electronic-grade specification is open.
      route:
        state: present
        evidence: The opening decision and Boundary select solvent-free direct quaternisation in flow
          at 120 °C with 7.5 min residence, then vacuum drying at 90 °C.
      boundary:
        state: present
        evidence: Boundary and process chain runs from receipt of both dry reagents to bulk liquid release.
          Making the alkylating agent lies upstream.
      assumptions:
        state: present
        evidence: Boundary and Material balance label as assumed the grade limits, purchase of the alkylating
          agent, pure feeds, 90% laboratory yield kept through finishing and no recycle.
      comparison:
        state: present
        evidence: Routes and Product set the flow product's 150 ppm chloride beside 160 ppm after eight
          washes in aqueous metathesis [2], both against a 10 ppm limit.
      target:
        state: present
        evidence: 'Open points asks for a feed-to-condensate balance with matched lot assays before and
          after polishing. Thin: it sits in a list of data requests.'
    consistency:
      confirmed: false
      evidence: 'Recomputed without error: 2.650 kmol of each feed, 217.55 and 893.56 kg, 111.11 kg unrecovered,
        and the 17.8, 15 and 16-fold exceedances. Mismatch: the chosen chain cannot make the stated product.
        Its reported salt carries 356 ppm water and 150 ppm chloride against 20 and 10 ppm, the brief
        says the drying step failed and filtration cannot remove halides, and no polishing step is in
        the scope.'
    sources:
      confirmed: false
      evidence: 'Confirmed in [2], main article: 7 mmol feeds, 120 °C, 7.5 min, 90% yield, 238 g/day,
        90 °C and 0.3 mbar, water below 400 ppm, purity above 99.9%, and metathesis at 160 ppm with the
        280 against 320 mL discrepancy. [1] supports identity and hazards, [4] company capacity. Unreachable:
        the supporting information of [2] (robots rule), which carries 356 ppm water, 150 ppm chloride
        and the product formula, and [3] (read timed out), which carries the H311 and H314 hazards.'
    open:
    - 'Product grade and route disagree. Needed: a selected halide and water polishing step inside the
      boundary, or a product grade the chosen route can reach.'
    - 'The supporting information of source 2 is excluded by a robots rule. It carries the 356 ppm water
      and 150 ppm chloride results that define the finishing gap. Needed: a reading of Table S1 and its
      notes.'
    deferred:
    - Calorimetry, reactor scale-up, vacuum duty and condenser load.
    - Supply inventory and commercial availability of N-butyl bistriflimide.
    - Source 3 (1-methylimidazole hazards) timed out and needs rereading before hazard review.
---
# Ionic liquids — electronic-grade BMIM TFSI

**Unreviewed discovery brief for [#1052](https://github.com/ChemE-as-Code/process-library/issues/1052) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Priority P3. No process ID is reserved. Calculation maturity is **not assessed**.

**Select direct quaternisation in flow for further study.** Flow avoids aqueous washing, but both routes exceeded the proposed chloride threshold [2]. Industrial production at the target grade by this route remains **OPEN**.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** identifies modelling choices, *calculated* identifies arithmetic and **OPEN** identifies missing evidence.

## Product

The target is 1-butyl-3-methylimidazolium bis(trifluoromethylsulfonyl)imide, also written [BMIM][NTf₂]. Proionic identifies this salt as BMIM TFSI [1]. The electronic-grade specification is **OPEN**. Use **ASSUMED** screening targets of ≥99.9% purity, ≤20 ppm water and ≤10 ppm total halides by mass. That allows **20 g water and 10 g halides per tonne** (*calculated*).

The reported purity above 99.9% [2, Table 4] does not establish release quality. All ionic liquids contained <400 ppm water by Karl Fischer titration [2], an upper bound 20 times the proposed water limit. For BMIM TFSI (2a), supporting Table S1 reports **356 ppm water** after drying and **150 ppm chloride** by ion chromatography. These are 17.8 and 15 times the respective targets (*calculated*). Chloride alone exceeds the total halide allowance.

## Product selection

- **1-Ethyl-3-methylimidazolium ethyl sulfate.** Direct alkylation of 1-methylimidazole with diethyl sulfate installs both the ethyl group and the ethyl sulfate counterion in one step [2, introduction, citing Holbrey et al.]. This avoids preparing a fluorinated alkylating agent. Demonstrated scale and comparable trace assays for this salt are **OPEN**.
- **EMIM TFSI.** The ethyl analogue retains the TFSI anion. Demonstrated scale is **OPEN**. Proionic's company-wide capacity [4] does not verify tonne-scale production of this particular salt.
- **BMIM TFSI.** Choose 2a for modelling because [2] provides reactor conditions, yield, productivity, trace assays and a metathesis comparison for the same salt. These data allow a material balance and quantify the finishing gap even though industrial scale is **OPEN**.

## Routes and demonstrated scale

- **Direct, continuous.** Stagel et al. charged 7 mmol of each reagent to separate syringes in their laboratory procedure. For product 2a the 1 mL PTFE reactor gave 90% yield at a reported productivity of 238 g/day [2, Table 3 and experimental section]. This rate extrapolates a timed collection. Sustained daily output is **OPEN**.
- **Direct, batch.** The equimolar laboratory procedure used 2 mmol per reactant and took 24 h at 80 °C [2, experimental section]. The faster screening experiment used 30% excess alkylating agent [2, Figure 2], increasing the separation burden.
- **Aqueous metathesis.** The laboratory comparison used BMIM chloride and 1.20 equivalents of lithium bistriflimide, then three 30 mL dichloromethane extractions. After eight washes, chloride alone was still 160 ppm [2, Table 4], *calculated* as 16 times the proposed total halide limit. The table gives 280 mL cumulative water while its footnote implies 320 mL. Product mass for this test and water per tonne are **OPEN**.

Industrial throughput is **OPEN** for all three. Flow combines equimolar feeds with a measured yield and avoids introducing chloride in the final reaction.

## Boundary and process chain

1. Receive dry 1-methylimidazole and N-butyl bistriflimide. Purchasing the latter is **ASSUMED**. Its manufacture lies upstream. The laboratory preparation uses butylamine, triflic anhydride and a base, with 110 mL initial dichloromethane per 40 mmol amine plus additional extraction solvent and aqueous washes [2, experimental section].
2. Meter the neat feeds in equal molar amounts. Quaternise at 120 °C with 7.5 minutes residence [2, Table 3]. The butyl group transfers to the imidazole and the remaining anion stays in the salt.
3. Segregate startup material. Strip residual reactants and dry overnight at 90 °C and 0.3 mbar [2, experimental section]. The <400 ppm Karl Fischer bound is 20 times the 20 ppm target. After this treatment, 2a averaged 356 ppm water over three consecutive measurements [2, SI Table S1, note b]. This drying step failed the proposed water target. Collect condensate separately. No reaction solvent needs removal.
4. **ASSUMED** finishing includes dry filtration for particles, closed transfer and sampling before release at the bulk liquid outlet. Filtration cannot remove dissolved halides. Hold wet lots for redrying and isolate other off-spec lots pending a validated purity polish or disposal decision.

## Material balance

Basis of **1,000 kg dry salt equivalent** at the outlet. **ASSUMED** pure feeds, negligible trace mass, unchanged laboratory yield through finishing and no recycle. This estimates reagent demand before any grade rejection.

The reaction adds C₄H₆N₂ and C₆H₉F₆NO₄S₂ to give C₁₀H₁₅F₆N₃O₄S₂ [2, supporting information, §6.1]. Using rounded formula masses of 82.11, 337.25 and 419.36 kg/kmol (*calculated*), each feed requires 1,000 / (419.36 × 0.90) = 2.650 kmol (*calculated*). Neither is in excess [2].

| Stream | kg per tonne, *calculated* |
| --- | ---: |
| 1-methylimidazole in | 217.55 |
| N-butyl bistriflimide in | 893.56 |
| Added solvent and wash water in [2] | 0.00 |
| Dry salt out | 1,000.00 |
| Unrecovered material out by difference | 111.11 |

**Residual** = 217.55 + 893.56 − 1,000.00 − 111.11 = **0.00 kg**. Closure is by construction. Yield alone cannot split the difference between stripped feed, side products and handling losses. Startup and cleaning loads are **OPEN**.

## Utilities, wastes and hazards

Heating the feeds, removing the quaternisation exotherm and maintaining hot vacuum drying require separate duties. Heat of reaction, cooling capacity on loss of flow, vacuum power and condenser load are **OPEN**. Obtain calorimetry before sizing a larger reactor. Account for vacuum exhaust, condensate, spent filters and rejected fluorinated liquid. Cleaning solvent losses and upstream dichloromethane recovery are **OPEN**. The zero wash load applies only inside the selected boundary.

1-Methylimidazole is corrosive and toxic through skin contact [3]. N-butyl bistriflimide acts as an alkylating agent [2]. Its contact toxicity and exposure limits are **OPEN**. If manufacture moves upstream, assess triflic anhydride corrosivity and heat release on water contact (**OPEN**). BMIM TFSI is toxic if swallowed and harmful to aquatic life with long-lasting effects [1]. Identify fluorinated decomposition products under overheating or fire conditions before specifying exhaust treatment. Hydrogen fluoride formation and release rates are **OPEN**.

## Links to the library

No existing folder under `processes/` or other brief under `docs/discovery/` covers BMIM TFSI. `methylamines-1` supplies context for methylamine chemistry but does not supply 1-methylimidazole. Both the [imidazole heterocycle](1039-imidazole.md) and the butylating agent require separate supply inventories. Include [dichloromethane](915-chloromethanes.md) supply and recovery if extending upstream or comparing metathesis.

## Source register

1. [Proionic, BMIM TFSI safety data sheet, sections 1–2](https://www.proionic.com/wp-content/uploads/2024/03/SDS-1-Butyl-3-methyl_imidazolium_bis_trifluoromethylsulfonyl_imide-AT-en_PI-4.0.pdf). Identity and hazards only. Specification PI.PS.00216.1000 remains **OPEN**.
2. K. Stagel et al., [Halide-Free Continuous Synthesis of Hydrophobic Ionic Liquids](https://pmc.ncbi.nlm.nih.gov/articles/PMC9428890/), ACS Sustainable Chemistry & Engineering 10 (2022), 11215–11222, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Figure 2, Tables 3–4 and experimental procedures for reagent preparation, batch and continuous synthesis. [Supporting information](https://ndownloader.figshare.com/files/36693183), Table S1 and notes, pp. S19–S20.
3. [Sigma-Aldrich, 1-methylimidazole, MX1123](https://www.sigmaaldrich.com/US/en/product/mm/mx1123), H311 and H314.
4. [Proionic, company history](https://proionic.com/company/).

## Open points

Confirm buyer limits and obtain campaign size and duration, matched flow-lot water and total halide assays before and after further polishing, a feed-to-condensate balance and the fraction released after finishing. Verify that dry N-butyl bistriflimide can be purchased at scale or expand the boundary to include its synthesis.

## Priority recommendation

**Retain P3.** Reconsider once a sustained run demonstrates saleable recovery and quantifies the upstream solvent burden. The laboratory rate alone cannot establish plant capacity.
