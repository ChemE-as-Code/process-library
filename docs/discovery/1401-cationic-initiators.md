# Cationic initiators — boron trifluoride diethyl etherate

[Issue #1401](https://github.com/ChemE-as-Code/process-library/issues/1401) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306) · P3 · **unreviewed**

No process ID reserved. Calculation maturity and review have not been assessed.

## Product and evidence

Select **liquid BF₃·O(C₂H₅)₂, CAS 109-63-7, at least 46.5 wt% BF₃**
at filling. Ether is the ligand in the 1:1 complex. No carrier solvent is added.
[Aldrich 216607](https://www.sigmaaldrich.com/CX/en/product/aldrich/216607)
provides the commercial redistilled grade benchmark. The assay measures BF₃
content, distinct from adduct purity. Free ether and moisture limits are **OPEN**.

The Ningxia Xiangmei environmental impact report (in Chinese),
[宁夏祥美新材料科技有限公司氰胺下游及高端精细化学品项目环境影响报告书](https://www.shizuishan.gov.cn/zwgk/zdlyxxgk/zdxmjs/swbcrur/202412/P020241231423621345404.pdf#page=170),
describes a dedicated 2,100 t/year batch unit selling the complex.
The project owner is 宁夏祥美新材料科技有限公司 and the preparer is
众旺达（宁夏）技术咨询有限公司. The owner published the submission draft
on 2024-12-30 ([public participation statement, §5.2](https://www.shizuishan.gov.cn/zwgk/zdlyxxgk/zdxmjs/swbcrur/202412/P020250107431765875627.pdf#page=9)).

The indexed PDF was read on 2026-12-31. The original URL returned HTTP 404
on direct access, so independent re-verification remains **OPEN**.
In §3.3.4.6 (printed pp. 154–158), p. 154 gives capacity and bulk batch mass,
pp. 154–156 describe the sequence and waste routing, and p. 155 gives BF₃
conversion and adduct mass (Table 3.3.4-37). These are design figures.
Commissioning, sustained output and compliance with the selected commercial
grade remain **OPEN**.

The complex supplies the Lewis acid component of a cationic initiation system.
[Two-Photon Polymerization, §2.2](https://doi.org/10.1002/advs.202204072)
describes BF₃ with a proton donor. Formation of the initiating ion pair belongs
to the customer's formulation. The [Kirk-Othmer](https://doi.org/10.1002/0471238961)
title *Cationic Initiators* identifies the family only. Chapter edition, DOI
and relevant sections remain **OPEN**. No design data come from the encyclopedia.

## From purchased feeds to filled liquid

Use the report's complexation and separation sequence with an **ASSUMED**
purchase boundary for BF₃ gas, 99.9% diethyl ether and purge nitrogen.
Upstream feed production and shared waste treatment lie outside the unit.

1. Purge with nitrogen, charge ether in excess and introduce BF₃ below the
   stirred liquid surface. Jacket cooling removes the heat of complexation.
2. Vacuum-distil off-spec liquid. Condense overhead ether and return it to
   complexation. Collect the middle fraction for assay and filling. The
   fraction of batches requiring this step and ether recovery are **OPEN**.
3. Send ether and adduct still bottoms to hazardous waste management.
   Route reactor vents and noncondensables to the shared cold recovery,
   caustic and water scrubbing and carbon adsorption system. No co-product
   credit is taken.

Direct addition requires no salt metathesis, extraction or solvent exchange
and generates no stoichiometric aqueous salt stream. **OPEN** — source the
fluoride and boron species, salt load and disposal route for spent scrubber
liquor, plus the fate of recovered organics. The neutral complex requires
neither a separate fluorinated counterion nor a heavy-metal reagent. A future
onium salt route would need independent sourcing for fluorinated anions and,
for hexafluoroantimonates, antimony supply and metal/metalloid waste controls.

## Stoichiometric check

Basis is 1,000 kg of pure adduct equivalent. For BF₃ + C₄H₁₀O → BF₃·C₄H₁₀O,
use the report's Table 3.3.4-37 molar masses in kg/kmol and its design
BF₃ conversion of 99%. **ASSUMED** selectivity and isolation recovery are
each 100%, giving a calculated 99% single-pass yield on charged BF₃.
Exclude nitrogen, water and circulating excess ether from this component balance.

- BF₃ incorporated = 1,000 × 67.81 / 141.93 = 477.77 kg (47.78 wt%).
- Net ether consumed = 1,000 × 74.12 / 141.93 = 522.23 kg.
- BF₃ charged = 477.77 / 0.99 ≈ 482.60 kg, leaving 4.83 kg unreacted.
- Closure in kg is 482.60 + 522.23 = 1,000.00 + 4.83 = 1,004.83.

Unreacted BF₃ is a reactor balance remainder, not a stack emission.
The filing predicts 4,090.37 kg adduct formed per batch against 4,122.53 kg
of bulk product (§3.3.4.6 and Table 3.3.4-37). The implied difference of
32.16 kg precludes treating the whole shipment as pure complex. **OPEN** —
reconcile retained ether, residual BF₃, moisture and still losses against
batch assays before assigning an actual isolated yield or fresh feed demand.

## Neighbour boundaries

| Neighbour | Where the scopes separate |
| --- | --- |
| [Printing photoresists](1347-printing-photoresists.md) | Novolac/DNQ resist formulation sells a photosensitive coating. |
| [Boron halides](1290-boron-halides.md) | Compressed BF₃ is an upstream feed here. |
| [Organic peroxides](1663-organic-peroxides.md) | Peroxide manufacture supplies radical initiators. |
| [Polybutenes](1215-polybutenes.md) | Olefin polymerization and polymer recovery are downstream uses of catalysis. |
| [AIBN](https://github.com/ChemE-as-Code/process-library/tree/main/processes/aibn-1) | Azo initiator manufacture supplies a separate radical chemistry. |
