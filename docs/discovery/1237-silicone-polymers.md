---
stage: design-brief/v1
issue: 1237
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: polymers
family_note: ''
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: absent
  target: absent
---
# Silicone polymers from cyclic siloxane to 100 cSt fluid

**Unreviewed discovery brief for [#1237](https://github.com/ChemE-as-Code/process-library/issues/1237)** under [#174](https://github.com/ChemE-as-Code/process-library/issues/174) and [#306](https://github.com/ChemE-as-Code/process-library/issues/306). Library priority P3. Discovery priority pending qualification. No process ID reserved. Calculation maturity and validation remain unassessed.

## Product and evidence

**ASSUMED reference unit** — 1,000 kg of accepted, unformulated linear polydimethylsiloxane (PDMS) fluid in the bulk product tank, including residual volatiles. Specify trimethylsiloxy ends and nominal kinematic viscosity of 100 cSt at 25 °C after stripping and cooling.

[Gelest DMS-T21](https://www.gelest.com/product/DMS-T21/) (product heading, pack sizes and Chemical Properties) establishes a commercial endpoint. Gelest describes the properties as typical. **OPEN** — obtain a sales specification with viscosity tolerance and test method, limits for individual cyclics and total volatiles, and a lot analysis before counting batches as saleable. Commercial deployment of the following route for this grade remains **OPEN**. Seek a producer disclosure or permit linking feed, catalyst and finishing train to a production line and capacity.

## Plant boundary and candidate inventory

Start with purchased octamethylcyclotetrasiloxane (D4) and hexamethyldisiloxane (MM). Exclude methylchlorosilane manufacture (`methylchlorosilanes-1`), hydrolysis, cyclisation, D4 purification and MM manufacture. Stop before packaging, emulsification, filler addition, cross-linking or cure.

1. **Equilibrate.** Charge D4 and MM to a stirred batch vessel and contact with sulfur trioxide. Acid-catalysed ring opening and siloxane redistribution produce a distribution of linear chains and cyclics. MM supplies two terminal trimethylsiloxy groups. Increasing MM relative to incorporated D units shortens the average chain.
2. **Deactivate and clarify.** Neutralise with sodium hydroxide to arrest redistribution before heating. Filter out salts and track entrained oil in the cake. Account for water introduced or formed and any aqueous waste.
3. **Finish and recover.** Heat under vacuum to remove low boilers, condense overheads and cool the bottoms for testing. **ASSUMED** — assay condensate for D4, other cyclics and short linear species. Return qualified material to the next charge, adjusting both ring and end-group feeds. Purge unsuitable fractions and track uncondensed siloxanes to vent treatment. Return off-grade bottoms for rework or record disposal.
4. **Meter utilities.** Record electricity for agitation, pumping, filtration and vacuum, heat for stripping, cooling duty for reactor, condenser and product, and cleaning water and effluent per accepted tonne. Include acid gas capture reagents and spent liquor if used. **OPEN** — utility quantities, fugitive releases, waste composition and treatment efficiencies.

[WO2007099430A1](https://patents.google.com/patent/WO2007099430A1/en) (Example 1) demonstrates the D4/MM charge, sulfur trioxide contact and caustic neutralisation. Its roughly 200 cP result measures dynamic viscosity. Comparison with the target requires density at the same temperature and a finished sample. The reported evaporation loss cannot establish D4 conversion or condenser recovery. The description immediately before “Detailed Description of Invention” gives optional filtration and vacuum finishing. **ASSUMED** — combine these operations with Example 1 and retune the recipe. **OPEN** — grade-specific charge ratio, moisture, catalyst and caustic doses, batch time, temperature, stripping pressure and endpoint.

## Material balance check

Using rounded [CIAAW abridged atomic weights](https://ciaaw.org/abridged-atomic-weights.htm) for C, H, Si and O (12.011, 1.008, 28.085 and 15.999), the calculated molar masses in g/mol are:

- One D repeat, C₂H₆OSi, weighs 2 × 12.011 + 6 × 1.008 + 15.999 + 28.085 ≈ 74.15. D4 supplies four repeats.
- The two ends together contribute MM, C₆H₁₈OSi₂, or 6 × 12.011 + 18 × 1.008 + 15.999 + 2 × 28.085 ≈ 162.38.

**ASSUMED illustration** — interpret Gelest's listed molecular weight of 5,970 as a number average in g/mol for fully capped linear chains. Confirm the averaging basis before use. The mean repeat count is (5,970 − 162.38) / 74.15 ≈ 78.3. For a hypothetical volatile-free tonne, the incorporated MM equivalent is 1,000 × 162.38 / 5,970 = 27.2 kg and the D4 equivalent is 1,000 − 27.2 = 972.8 kg. Ring opening releases no stoichiometric small molecule. These quantities describe chain composition only.

For residual volatile mass fraction v, multiply both contributions by (1 − v) and assign 1,000v kg separately by assay, assuming no other impurities. At steady inventory, fresh siloxane input equals shipped siloxane plus net siloxane losses in purge, waste and emissions. Internal returns increase gross throughput and stripping duty but cancel across the plant boundary. **OPEN** — measure feed and overhead speciation, residuals, net losses and inventory changes over complete batches to establish fresh consumption and yield.
