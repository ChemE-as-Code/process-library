# Aquaculture chemicals — ground calcitic limestone

[Issue #1281](https://github.com/ChemE-as-Code/process-library/issues/1281) · P3 ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

Unreviewed discovery brief. Deployment for this grade remains **OPEN**.
The Kirk-Othmer title covers several markets. FAO identifies limestone as
a pond conditioning material and gives a fineness criterion [1]. EPA describes
how a mineral mill can deliver a classified bulk powder [2]. Together they
support screening a physical manufacturing route without assuming a farm recipe.

## Product selection

| Candidate | Decision and boundary |
| --- | --- |
| Ground calcitic agricultural limestone for pond alkalinity management | Select. Assay and sieve analysis can define a saleable lot at the mill. |
| Functional feed premix | Defer pending a documented formulation and carrier. Mixing complete rations belongs with [compound feed](980-compound-feed.md). Rendering fish into meal and oil belongs with [seafood processing](1156-fish-seafood-processing.md). |
| Oxygen-releasing granules | Defer. A bulk oxidant balance would leave granule coating and stability specifications unresolved. |
| Peracetic acid disinfectant solution | Defer pending a distinct commercial grade beyond the existing acid route. [Disinfectants](952-disinfectants.md) covers C12 benzalkonium chloride and [biocides](1176-biocides.md) covers CMIT/MIT preservation. Neither supplies a specification for this solution. |
| Quicklime or hydrated lime | Exclude. Calcination and hydration change the active and already have library routes. |

## Functional unit and gate

Treat the coarse agricultural grade for ponds as a **grade variant** of
[#1123 ground calcium carbonate](1123-ground-calcium-carbonate.md).
That route takes purchased crushed limestone through a dry ball mill
(with a table roller mill option), air classifier and fabric filter to a
bulk silo per 1,000 kg of product. The filler targets d97 = 20 ± 2 µm.
The pond grade uses a coarser sieve limit and a minimum carbonate assay.
These acceptance tests do not justify a separate process.

One metric tonne of dry ground limestone loaded into a bulk truck at the mill.
**ASSUMED** screening specification of at least 90 mass % CaCO₃ on dry solids
and all solids passing a 0.25 mm sieve. These translate the limestone range
and sieve discussion in [1] into proposed acceptance tests. **OPEN** buyer
limits for moisture, sieve residue, neutralizing value and trace contaminants.

| Stage | Included at mill | Outside gate or crossing it |
| --- | --- | --- |
| Supply | Receive and check dry crushed calcitic stone | Purchase stone and grid electricity. Quarrying, crushing, screening and any feed drying are upstream. Carbonate occurs in the rock. No active synthesis or kiln is required. |
| Finish [2] | Roller mill, air classification, coarse return to mill, dust collection | Air enters and filtered air leaves. Residual particulate emissions are **OPEN**. |
| Dispatch | Silo, lot testing and bulk loading | Powder leaves as sole product. Unusable collected fines leave as solid waste for external management. No co-product credit. Transport and pond operations are downstream. |

No process folder produces limestone. The library maps crushed stone to
the open quarry activity `limestone` [4]. The open LCI activity
`agricultural-lime-ground-limestone` already represents ground agricultural
limestone using 1.0 kg of quarry product plus milling electricity per kg
sold [4]. This brief adds pond-grade acceptance tests, bulk truck loading
and a sensitivity case for solids losses.
`power-generation-1` could represent a specific gas-fired supply scenario
only. The purchased grid mix remains **OPEN** [4].

## Screening balance

**ASSUMED** dry feed at the lower assay in [1], no preferential separation,
99% net solids recovery after internal recycle and all losses collected.
The 1% rejection is a sensitivity case, with no measured yield implied.
Air and electricity are outside this dry-solids calculation.

- *Calculated* fresh feed = 1,000 / 0.99 = 1,010.10 kg.
- *Calculated* waste = 1,010.10 − 1,000 = 10.10 kg. Classifier returns cancel across the gate.
- *Calculated* CaCO₃ = 0.90 × 1,010.10 = 909.09 kg in, split between 900 kg sold and 9.09 kg discarded.
- *Calculated* other minerals = 101.01 kg in, 100 kg sold and 1.01 kg discarded.

The existing agricultural lime milling proxy [4] is **ASSUMED** and
unsourced at 0.02 kWh/kg of product (20 kWh/t). The loss case changes
fresh stone demand while retaining this product-based electricity estimate.

At this limiting assay, carbonate enrichment in the rejects would put the
product below specification. **OPEN** paired feed and product assays, dust
measurements, recycle load and metered mill and fan energy per tonne.

## Scale and evidence

USGS estimates 2023 US crushed stone output at 1.5 billion metric tonnes,
with roughly 1% going to agriculture [3]. That implies *calculated* agricultural
use of about 15 million tonnes across all stone types (1.5 billion × 0.01).
The survey gives no pond share. Keep discovery priority pending an operator
disclosure linking a mill, annual dispatches and a pond product specification.

### Source register

| Source and locator | Use and reuse basis |
| --- | --- |
| [1] [FAO fish pond manual, chapter 5](https://www.fao.org/fishery/docs/CDrom/FAO_Training/FAO_Training/General/x6709e/x6709e05.htm), §5.2 paragraph 3 and table 12 | Material identity, assay range and sieve fact only, independently expressed. |
| [2] [US EPA AP-42, August 2004](https://www.epa.gov/sites/default/files/2020-10/documents/c11s1902.pdf), §11.19.2.1, pp. 11.19.2-1–2 | Federal process description, unit operations summarized independently. |
| [3] [USGS Mineral Commodity Summaries 2024, crushed stone](https://pubs.usgs.gov/periodicals/mcs2024/mcs2024-stone-crushed.pdf), PDF p. 1, domestic production and use | Federal statistical facts only. Agricultural subtotal calculated here. |
| [4] Library registry (`chemicals/chemicals.yaml`), process product declarations, `limestone` in `lci/open/metals-minerals.yaml` and `lci/mappings.yaml`, and `agricultural-lime-ground-limestone` in `lci/open/inorganics-gases-fertilisers.yaml` | Repository data under CC BY 4.0, used for supply matching and the assumed milling proxy. |
| [Kirk-Othmer](https://doi.org/10.1002/0471238961), Aquaculture Chemicals | Issue title only. Edition, chapter DOI, pages and sections **OPEN**. No design data used. |
| [UF/IFAS FA028](https://edis.ifas.ufl.edu/publication/FA028) and [Mississippi State Extension](https://extension.msstate.edu/publications/liming-fish-ponds) | **OPEN** redirect loop and HTTP 404 respectively. No pages or data used. |
