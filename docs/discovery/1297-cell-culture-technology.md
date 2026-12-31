# Cell culture technology — merchant CHO basal medium

[Issue #1297](https://github.com/ChemE-as-Code/process-library/issues/1297) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**P3 · unreviewed · maturity and review not assessed · no id reserved**

## Product decision

Retain a merchant powder candidate for discovery. The reference sale is **1 t net
of packed, chemically defined basal medium for Chinese hamster ovary (CHO) cells**
at the supplier's plant gate, sold to a biomanufacturer. Packaging has its own
inventory. The tonne is an accounting unit independent of lot size. Defer a
process entry until a representative commercial composition, losses and site
utilities are available. The encyclopedia pointers [1, 2] establish the topic.
Commercial evidence comes from suppliers [3–6].

| Route and saleable output | Evidence of commercial scale | Verdict |
| --- | --- | --- |
| Mill and blend purchased solids into basal powder | Gibco reports over 3 million kg/year across dry formats and identifies industrial mills [3]. Eminence lists a chemically defined CHO basal powder in a pack rated for 500 L [4]. | Select. The buyer's inventory measures incoming powder by mass. |
| Prepare and pack liquid basal medium | Gibco reports over 15 million L/year of liquid media [3]. Eminence offers liquid CHO basal medium [4]. | Exclude. Supplier water, liquid processing and shipping mass change the boundary. |
| Supply concentrated nutrients as a separate feed | Eminence markets companion feed powders in 12 kg and 6 kg packs [5]. Cellvento Feed-200 is another commercial concentrate [6]. | Exclude. A supplement serves a different function even when shipped dry. |

Annual figures describe supplier portfolios. Pack sizes demonstrate commercial
availability only. Feed production tonnage and deployment of the exact selected
formulation on a named milling line remain **OPEN**.

## Where the inventory changes hands

- **Purchased** — amino acids, sugars, mineral salts, vitamins, trace elements,
  other defined solids and packaging. Screen `glycine-1` and `l-lysine-1` for
  grade and chemical form before linking. The proxy [7] counts lysine as its
  hydrochloride. `dl-methionine-1` supplies a racemate and cannot directly
  represent the L form. Qualification and any conversion burdens are **OPEN**.
- **Inside** — receive and check lots, weigh, mill, blend, sample, release and
  seal packs under controlled conditions. Include dust collection and room
  conditioning. This sequence is **ASSUMED** for the screen, informed by the
  milling and packaged product evidence [3, 4].
- **Leaving** — packed powder and its container. **ASSUMED** no saleable
  co-product. Captured dust, retained or rejected material, discarded liners,
  incoming packaging and any cleaning effluent require waste accounting.
  Quantities, recovery and disposal routes are **OPEN**.
- **Outside** — component manufacture including supplier drying, water production,
  distribution, user hydration and sterile filtration, cell-line development,
  culture, downstream recovery and drug fill and finish. Carry upstream burdens
  through purchases. No bulk water is charged to the powder.

[Discovery #1460](1460-bioprocess-medium-cip-sip.md) keeps preparation, cleaning
in place and sterilisation in place (CIP and SIP) with each consuming entry.
That decision still applies after the powder changes hands.
[Microbial protein #1613](1613-recombinant-protein-microbial.md) concerns a
different host and product. [Vaccine manufacture #1611](1611-vaccine-manufacture.md)
owns the vaccine process and its substrate choice. Neither establishes demand
for this CHO grade.

In [#572](https://github.com/ChemE-as-Code/process-library/issues/572),
`processes/monoclonal-antibody-1/lca/lca.yaml` flags `feed:MEDF` under D-012
as missing a background supplier for **7.30 kg powder/kg antibody**. A qualified
inventory would supply component production, drying and powder conversion at
0.00730 t per kg antibody if the whole purchase matches. Confirm the basal
versus supplement split first. Keep the buyer's water, heat and cleaning at
the buyer. The mapping remains open.

## Screening balance per tonne

**ASSUMED proxy** — use the listed solutes of the public low-glucose DMEM
formulation [7] to illustrate purchased mass by family. It describes a liquid
medium. Count all listed solids including bicarbonate as packed, preserve the
specified salts and hydrates, and exclude solvent. Actual CHO composition and
which ingredients the customer adds separately are **OPEN**. Independent LCA
work [8] also distinguishes dry basal ingredients from supplements.

For each family divide its summed mass concentration by the total across all
four groups in [7] (13,717.75 mg/L), then multiply by 1,000 kg. Combine the
source's other components into one purchase group.

| Purchased group | kg in net powder |
| --- | ---: |
| Inorganic salts including trace mineral | 530.07 |
| Amino acid ingredients | 117.00 |
| Vitamins | 2.29 |
| Sugar, pyruvate and bicarbonate | 350.64 |
| **Total** | **1,000.00** |

Closure at displayed precision is 1,000.00 kg purchased solids minus 1,000.00 kg
packed solids = **0.00 kg**. This assumes zero loss for normalization only.
At a measured saleable mass yield of Y, gross solids would be 1,000/Y kg
and the difference requires a measured waste or recovery split.

## Electricity and HVAC

**ASSUMED** one tonne per eight occupied line hours. Use a hypothetical mean
electrical load of 15 kW for milling, handling, blending, extraction and packing
combined (120 kWh/t). Allocate another 10 kW of room HVAC electricity including
fans and cooling for those hours (80 kWh/t). Total **200 kWh/t electricity**
including HVAC. These are illustrative loads, with no measured plant basis.
If conditioning continues for 24 hours at that load for one tonne per day,
HVAC alone rises to 240 kWh/t. Metered loads, idle allocation, dehumidification
and any external heating duty are **OPEN**.

## Source register

1. [Kirk-Othmer, Cell Culture Technology](https://doi.org/10.1002/0471238961).
   Work-level identifier from #1297. Chapter DOI, edition and sections **OPEN**.
   Title only. No design data used.
2. [Ullmann, Immunotherapy and Vaccines](https://doi.org/10.1002/14356007.a14_049),
   original edition, §§3.1–3.12, pp. 670–682 per the issue cross-reference.
   Bibliographic pointer only. Direct review **OPEN**.
3. Thermo Fisher, [Scaling up with Gibco media](https://documents.thermofisher.com/TFS-Assets/BPD/brochures/scaling-gibco-media-brochure.pdf#page=3),
   p. 3, annual output paragraph and capacity comparison. Supplier facts only.
4. Eminence, [EmCD CHO 101 basal medium](https://www.eminencebio.com/EmCD-CHO-101-Basal-Medium-pd42275309.html),
   catalogue row P10100.0500, description and appearance field. Product facts only.
5. Eminence, [EmCD CHO 101 feed](https://www.eminencebio.com/EmCD-CHO-101-Feed-pd529298698.html),
   Feed A and B specification and catalogue pack sizes. Product facts only.
6. Merck, [Cellvento Feed-200](https://www.laverna-xxi.ru/upload/iblock/514/Podpitka-Feed_200.pdf#page=1),
   p. 1, product information, companion feed description. Product facts only.
7. R&D Systems, [DMEM M12850](https://resources.rndsystems.com/pdfs/datasheets/M12850.pdf?v=20250715#page=2),
   p. 2, media formulation, all four concentration groups. Original calculations
   from public facts. No vendor table reproduced.
8. [Life cycle assessment of culture media with alternative compositions for cultured meat production](https://doi.org/10.1007/s11367-024-02350-6),
   §2.2, DMEM/F12 paragraph. Methodological context only. No database values used.

Sources 3–8 are cited for factual use only. No redistribution rights in source
material are assumed. Original prose and calculations are under CC BY 4.0.
