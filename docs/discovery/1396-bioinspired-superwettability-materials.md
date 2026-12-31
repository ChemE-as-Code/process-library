# Bioinspired superwettability materials: lotus-effect façade paint

[Issue #1396](https://github.com/ChemE-as-Code/process-library/issues/1396) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**P3 · Unreviewed discovery brief.** No process ID reserved. Maturity and review status unassessed.

## Product and evidence

Select **StoColor Lotusan**, an aqueous exterior paint. Its textured,
water-repellent finish lets rain carry away loosely attached dirt.
[Speck et al., figure on the lotus effect](https://publica-rest.fraunhofer.de/server/api/core/bitstreams/39bf3c8d-6627-409b-b8ee-134b4d0425e6/content#page=8)
trace the biological inspiration and report commercial availability since 1999.
[Sto's StoColor Lotusan® environmental product declaration NEPD-14361-14757](https://www.sto.de/cepcom/de/Dokumente/Service-Tools/EPD/Lotusan.pdf)
(EPD-Global, issued 05.12.2025) identifies the Stühlingen plant in Germany
and a European market focused on Germany (p. 3, Product description and Market).
Annual output remains **OPEN**. The installation scenario (p. 6, A5) models
packaging waste from reusable wooden EUR pallets and polyethylene parts.
Actual pallet loads and shipping arrangements are **OPEN**.

The [authors' bibliography](https://www.xiaokai-group.cn/h-col-113.html) identifies
[Xiao, Wen and Jiang's Kirk-Othmer chapter](https://doi.org/10.1002/0471238961.koe00013)
(2016). Use the title for family identification only. Edition and section-level
review remain **OPEN**. No design inputs come from the encyclopedia.

## Factory gate and application

- **Factory** (EPD p. 3, Product description). Inputs include polymer
  dispersion, mineral fillers such as silica sand, pigments, additives and
  water. **ASSUMED** operations include weighing, mixing, checking batch
  consistency, adjusting as needed and filling purchased pails for storage.
  Pail material and size are **OPEN**. Binder synthesis and
  particle production are upstream. No separate sol preparation is documented.
  Polymer identity, surface treatment, PFAS content and mixing sequence are **OPEN**.
- **Downstream demonstration** (EPD p. 3, Product description and Technical data). The applicator supplies a
  prepared vertical rendered wall and applies paint by roller. The substrate,
  two coats and total consumption of 0.34–0.40 L/m² are **ASSUMED**.
  Allow water to evaporate between coats and
  after the final pass. At the reported density of 1.40–1.60 kg/L this brackets
  wet consumption at 0.34 × 1.40 to 0.40 × 1.60 = **0.476–0.640 kg/m²**.
  Check the dried finish for rain-driven dirt removal. The EPD gives W3 for
  liquid water permeability. Static water contact angle, roll-off limit,
  conditioning time and weathered acceptance criteria are **OPEN**. The leaf
  measurement in Speck et al. cannot qualify the paint.
- **Utilities and residues** (**ASSUMED**). Supply electricity for mixing,
  pumping and filling, cleaning water for equipment and ambient air for drying.
  Collect washings, off-spec paint, pail heels and roller residues as waste.
  Rolling avoids spray overspray. No separate organic solvent wash or saleable
  co-product is assumed. Waste solvent content, VOC emissions, utility loads
  and disposal routes are **OPEN**.

## Screening balance

Basis **ASSUMED** 1,000 kg net paint in pails, excluding packaging and cleaning.
Choose one **ASSUMED** composition within the limits in the EPD
(p. 3, Product specification), counting colourants as pigments.
Count water across all feeds once. The split between dispersion water and
added water is **OPEN**, so these are component masses, not purchase orders.

| Component | ASSUMED kg |
| --- | ---: |
| Binder | 140 |
| Mineral filler | 380 |
| Additives | 15 |
| Water | 290 |
| Colourants | 175 |

With **ASSUMED** complete transfer, 140 + 380 + 15 + 290 + 175 =
1,000 kg in = 1,000 kg packed. Actual factory losses are **OPEN**.
For a separate ideal application check, assume all paint reaches the wall
and only water evaporates. Then 1,000 kg applied = 290 kg water vapour +
710 kg dry film. Do not count the packed intermediate again as an output.
Keep this at discovery until measured losses and a reproducible wetting
test can link factory yield to accepted surface area.

## Neighbour boundaries

| Brief | Distinction |
| --- | --- |
| [Spray coating](1307-spray-coating.md) | Automotive atomisation and booth losses are outside the roller case. |
| [Powder coating](1306-powder-coating-process.md) | Dry powder deposition and fusion replace aqueous film drying there. |
| [Antifouling coatings](1308-antifouling-coatings.md) | Rain cleaning on façades gives no evidence of marine fouling resistance. |
| [Synthetic amorphous silica](1236-synthetic-amorphous-silica.md) | Particle manufacture is upstream. Silica demand is unconfirmed. |
| [Organofunctional silanes](1704-organofunctional-silanes.md) | Silane synthesis is outside mixing. No specific silane is established. |
| [Aerogels](831-aerogels.md) | No porous gel monolith or gel drying step is required by the documented route. |
