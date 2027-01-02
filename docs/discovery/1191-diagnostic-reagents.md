---
stage: design-brief/v1
issue: 1191
gate: unaccepted
reviewed: false
process_id_reserved: null
process_id: null
family: out-of-taxonomy
family_note: medical devices
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
---
# Diagnostic reagents

| Candidate | Decision for [#1191](https://github.com/ChemE-as-Code/process-library/issues/1191) |
| --- | --- |
| Aqueous haematology diluent in a 20 L pack | **Select.** Dissolving bulk chemicals in water creates the saleable liquid. A named commercial pack and industrial compounding evidence are available separately. |
| Enzyme or antibody assay kit | Kit assembly would obscure the separate manufacture of its active components. For adjacent biological production boundaries see [vaccine manufacture](1611-vaccine-manufacture.md) and [plasma fractionation](1178-plasma-fractionation.md). |
| Bulk iodinated contrast active | Requires a specific synthesis and isolation balance upstream of formulation. An iodine feed alone cannot establish that route. |

## Product and evidence

**Functional unit** — one closed, labelled and boxed 20 L pack of ready-to-use
liquid diluent at the factory gate. CELLPACK DCL anchors the product category
and pack size [1, 2]. The screen represents a generic formulation.
Sysmex lists 0.7% sodium chloride, 0.2% Tris buffer and 0.02% EDTA-2K
for CELLPACK DCL [3].

Sysmex reports dispatching about **180,000 L per working day** across its
Neumünster reagent range [4]. At the selected pack size this would equal
180,000 / 20 = 9,000 pack equivalents per working day (*calculated*).
The site describes weighing, mixing and filling [5]. The share attributable
to this diluent, its production location and deployment of the full sequence
below remain **OPEN**. Keep discovery priority pending at library priority P3.

## Factory boundary

| Stage | Included | Outside |
| --- | --- | --- |
| Receipt | Purchased water, bulk formulation ingredients, filters, containers, closures, labels and cartons | Water treatment, chemical synthesis, packaging manufacture and formulation development |
| Compounding | Weigh chemicals, dissolve in part of the water, add remaining water and mix | Supplier preparation of individual ingredients |
| Finishing | Sterile filtration (**ASSUMED** unit operation), filling, closure, inspection, labelling and packing | Distribution and analyser operation |
| Changeover | Drain residual liquid, rinse equipment and segregate rejected fills, spent filters and damaged packs | Off-site treatment and disposal |

Use `tris-1` as the library feed for Tris buffer. Purchase sodium chloride
and EDTA-2K (dipotassium EDTA) externally. Neither has a dedicated library
producer. The halite leaving `potassium-chloride-1` is tailings.

Use `demineralised-water-1` as a proxy for purchased formulation and rinse
water. This boundary differs from Neumünster, where Sysmex operates on-site
reverse osmosis (RO) with reject recovery and reports 82% water yield
versus 65% for conventional systems [5]. The site uses cleaning-in-place
[4, 5] and steam-in-place sterilisation [5]. The screen counts rinse water
only for changeover. See [electronic chemicals](963-electronic-chemicals.md)
for a separate boundary involving water and chemical finishing.

## Screening balance

**ASSUMED** for arithmetic only, take 100 accepted packs per campaign,
one rejected full pack, 10 L retained in the tank, filter and lines,
100 L of rinse water and a liquid density of 1 kg/L throughout.
The declared percentages sum to 0.92% [3]. Round this to 1% by mass
for screening, increasing dry inputs and reducing formulation water by
20.30 × (0.0100 − 0.0092) ≈ 0.016 kg per accepted pack. These illustrative inputs do not describe a commercial recipe or
measured yield. Assume uniform liquid composition and no evaporation.

| Liquid account | Campaign arithmetic (*calculated*, kg) | kg per accepted pack |
| --- | ---: | ---: |
| Required blend | (100 + 1) × 20 + 10 = 2,030 | 20.30 |
| Purchased dry ingredients | 2,030 × 0.01 = 20.30 | 0.203 |
| Purchased formulation water | 2,030 − 20.30 = 2,009.70 | 20.097 |
| Additional rinse water | 100 × 1 = 100 | 1.000 |
| Saleable liquid | 100 × 20 = 2,000 | 20.000 |
| Rejected liquid to waste | 1 × 20 = 20 | 0.200 |
| Cleaning effluent including displaced hold-up | 100 + 10 = 110 | 1.100 |

Per pack, *calculated* inputs are 0.203 + 20.097 + 1 = **21.300 kg**,
matching 20 + 0.2 + 1.1 kg out. The blend subtotal enters only once.
No co-product or recovery credit. Reject before boxing and discard the
rejected container and closure (**ASSUMED**), giving 101 / 100 = 1.01
container and closure sets per accepted pack (*calculated*).
Packaging and filter masses, cleaning chemicals, utilities and actual
losses are **OPEN** and excluded from the liquid balance. Seek a line
record with batch charge, accepted fill volume, rejects and rinse meter
readings before sizing equipment.

**On-site RO scenario.** Supplying both water streams at the reported
82% yield [5] would require (20.097 + 1.000) / 0.82 ≈ **25.73 kg raw water**
per accepted pack and generate 25.73 − 21.097 ≈ **4.63 kg net RO reject**
(*calculated*). These flows replace the purchased water input in an
expanded factory boundary.

## Source register

| Reference and locator | Reuse basis |
| --- | --- |
| 1. [FDA filing K250943](https://www.accessdata.fda.gov/cdrh_docs/pdf25/K250943.pdf#page=5), PDF p. 5, related reagents | Public submission, product identity and class only |
| 2. [Medex India quotation hosted by Delhi Health](https://dhas.delhi.gov.in/sites/default/files/dhas/important-news/medex_oct_2026.pdf#page=3), PDF p. 3, item 1 | Public offer, pack size only |
| 3. [Sysmex XN-L general information](https://moodle.fondation-merieux.org/pluginfile.php/5037/mod_resource/content/1/XN-L_x30_GeneralInformation_2004_en.pdf#page=77), section 7.2, PDF p. 77, CELLPACK DCL row | Public manufacturer manual, ingredient identities and percentages |
| 4. [Sysmex Europe, reagent production](https://www.sysmex-europe.com/company/sustainability/reagent-production/), unpaginated Neumünster overview, manufacturing and daily shipment paragraphs | Public operator disclosure, site dispatch volume and cleaning-in-place |
| 5. [Sysmex UK, reagent production](https://www.sysmex.co.uk/products-1/diagnostics/haematology/reagent-production/), unpaginated Neumünster overview, raw material handling and water consumption paragraphs | Public operator disclosure, operations and RO yields |
| [Ullmann, Diagnostic Reagents](https://doi.org/10.1002/14356007.a08_455), original edition | Reading pointer only, no content or values used |
