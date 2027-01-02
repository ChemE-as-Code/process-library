---
stage: design-brief/v1
issue: 1177
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: agrochemicals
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
# Biological control with Blossom Protect granules

[Issue #1177](https://github.com/ChemE-as-Code/process-library/issues/1177) · P3 · proposed, unreviewed discovery brief.
Discovery priority remains pending. No process ID or maturity assessment.

## Product and evidence

Select **Blossom Protect**, a microbial bactericide for fire blight. The
[Canadian registration label](https://pr-rp.hc-sc.gc.ca/1_1/view_label?p_ukid=454193010)
(front panel, registration 30552) identifies water-dispersible granules of
*Aureobasidium pullulans* DSM 14940 and DSM 14941 at a combined
5 × 10⁹ colony-forming units (CFU) per gram and lists **1.5 kg** net contents.
The **ASSUMED** functional unit is
**1,000 kg net packed granules** at that label strength, excluding any separately
supplied spray buffer and the mass of containers.

Ertl’s [Blossom Protect congress paper](https://sadjar.si/wp-content/uploads/2015/06/Kongres-2008.pdf#page=36)
(§§4–6) describes manufacture at the Tulln pilot plant.
It connects liquid fermentation to extrusion and fluid-bed drying for this named
product. That link and the independent grade specification motivate the choice.
**Industrial deployment of this particular route remains unverified.** Registration
does not establish the present factory, scale or continuity of the historical recipe.

[Ullmann, Biological Control, pub2](https://doi.org/10.1002/14356007.a04_077.pub2)
(§4.2 on microbial plant disease control and §7 on formulations) provides the
scope via the issue's chapter cross-reference. The chapter was not independently
reviewed. No design data come from it.

| Alternative excluded | Reason |
| --- | --- |
| Rearing insects, mites or host-reared nematodes | Husbandry and live-organism distribution require a different production model. Liquid-cultured nematodes would be a separate product. |
| Classical biological control | Release and establishment of natural enemies has no defined recurring mass of formulated output. |

## Factory boundary

The pilot paper supports the route above. Additional plant operations and stream
destinations below are **ASSUMED** for accounting.

| Stage | Inside | Outside or crossing the gate |
| --- | --- | --- |
| Supply | Medium make-up and sterilisation, seed train | Strain development and manufacture of purchased nutrients are upstream. Receive starter cultures, sugar, mineral nutrients and water. |
| Growth | Production fermenter and air supply | Import electricity and heat, draw ambient air, discharge moist exhaust containing carbon dioxide. |
| Recovery | Harvest and concentration, extrusion and drying | Separation method **OPEN**. Send separated liquor and cleaning water to external treatment, water vapour to exhaust. |
| Finishing | Formulation and packing, with addition order **OPEN** | Purchase skim milk and sugar per historical formulation and ready-made packs. Packaging manufacture, buffer preparation, field dilution and use are outside. Ship granules and send rejected solids to waste treatment. |

## Screening balance per functional unit

**OPEN** means the cited evidence does not establish a quantity for this grade.
The product carries **5 × 10¹⁵ CFU** (*calculated*, 1,000 kg × 1,000 g/kg ×
5 × 10⁹ CFU/g). This is a combined count. Neither the split by strain nor
the dry mass of viable cells follows from the label.

Ertl §4 reports **48 h per fermentation batch** under controlled temperature
and oxygen concentration, yielding approximately **1 m³ of wet yeast** before
extrusion and drying. The reported shelf life of the dried granules is 12 months
at 25 °C and 18 months at 8 °C.

**Batches per functional unit** (*calculated*). Let Y be the kg of released
granules per m³ of wet yeast, including formulation additions and processing
losses. Batch equivalents are approximately 1,000 kg ÷ (1 m³/batch × Y).
For an illustrative **ASSUMED** Y of 250 kg/m³, this gives **4 batches**
and **192 fermenter-hours** (*calculated*, 4 × 48 h), excluding turnaround.
The actual Y is **OPEN**. Ertl gives no paired wet volume and packed mass.

The shipment represents **666⅔ pack equivalents** (*calculated*, 1,000 ÷ 1.5)
on the Canadian label basis. Ertl §6 independently reports 1.5 kg of yeast
granules plus 10.5 kg of buffer per 12 kg pack (7:1 buffer to yeast by mass).
The corresponding 7,000 kg of buffer (*calculated*, 7 × 1,000 kg) falls
outside the gate. For a 2 m crown height, Ertl §6 reports one pack in
1,000 L of water per hectare for a 1.2% tank solution. The citric acid buffer
brings the tank solution to pH 3.5–4 (§5).

| Account | Basis and unresolved quantities per shipment |
| --- | --- |
| Medium | Sugar supplies carbon alongside macronutrients (pilot paper §4). Sugar identity, nutrient composition and kg of each **OPEN**. Keep formulation sugar separate from feed. |
| Harvest | Broth titre in CFU/L, recovered fraction and L of broth **OPEN**. The pilot volume lacks a corresponding released product mass. |
| Gas | Air supplied, oxygen consumed and carbon dioxide vented in kg **OPEN**. Oxygen control alone gives no flow or uptake total. |
| Utilities | Electricity for air, mixing and finishing in kWh, sterilisation and drying heat and cooling duty in MJ **OPEN**. |
| Water | Make-up and wash water, retained moisture, evaporated water and spent broth in kg **OPEN**. Count liquor water only once in the overall balance. |
| Solids | Biomass retained in granules, milk solids, sugar and biomass lost in liquor or rejects in kg **OPEN**. No saleable co-product or waste credit **ASSUMED**. |

A credible mass closure needs matched lot records for feed, harvest, residual
liquor, drying losses and packed yield. A viable count can fall during drying
without a corresponding loss of solids. Utility totals also need metered batch
consumption and the share attributable to cleaning.

## Library crosswalk

[Insect control #1047](1047-insect-control.md) ends at technical cypermethrin
after chemical synthesis. Here the active is living biomass, potency depends on
viability and the gate includes formulation. Coordinate general formulation with
#1173 and medium sterilisation with #1460.

The root `coverage.yaml` has no matching Blossom Protect or *Aureobasidium*
route. Its neighbouring entries offer reusable accounting blocks from their
respective `processes/<id>/DESIGN.md` designs.

| Precedent | Candidate reuse and limit |
| --- | --- |
| `lactic-acid-1` | Batch annualisation and centrifuge stream accounting. Track the cell-rich fraction as product. |
| `l-lysine-1` | Concentration and granulation moisture balance. Replace the spray granulation model with the documented finishing sequence. |
| `penicillin-g-1` | Staggered batch schedule and air, power and cooling accounts. Omit solvent extraction. |
| `monoclonal-antibody-1` | Harvest and formulation yield ledger. Track viable count separately from mass and omit antibody purification. |

Keep the candidate at discovery until commercial route evidence and a
grade-specific material and utility balance are available.
