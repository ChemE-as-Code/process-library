---
stage: design-brief/v1
issue: 1240
gate: unaccepted
reviewed: false
process_id_reserved: null
process_id: null
family: out-of-taxonomy
family_note: consumer formulation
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
# Skin-care cosmetic formulation — anhydrous skin balm

[Issue #1240](https://github.com/ChemE-as-Code/process-library/issues/1240) · P3 discovery brief · **OPEN** industrial route verification.

## Product and evidence

[Badger Balm Unscented](https://www.badgerbalm.com/products/badger-balm-unscented)
(size selector and ingredient declaration) establishes a commercial skin
moisturizer made with extra virgin olive oil and beeswax in a 2 oz tin.
The manufacturer’s proportions, operating conditions and line yield remain
**OPEN**. The following independent example uses a different nominal fill.

**ASSUMED reference unit** — one released, labelled metal tin with lid
containing **50 g net** of unscented balm at the factory gate. Count the
package separately. Start with purchased oil, wax and finished packaging
components. Exclude oil extraction, wax refining and package fabrication
from site operations, but retain their upstream burdens in a future life
cycle inventory (LCI). Stop before secondary packing, distribution, use and
disposal. Include batch cleanup even if it occurs after product release.

## Batch route and cleaning

[White Earth Tribal and Community College, Plantain Salve, step 7](https://www.wetcc.edu/wp-content/uploads/pdf/plantain_salve.pdf#page=10)
documents small-scale indirect heating and stirring of wax in oil followed
by cooling while the blend can still be poured. Only the melt and fill
operations transfer here. Omit the botanical infusion. No aqueous phase,
emulsification or reaction step is required for this example.

**ASSUMED plant sequence**

1. Check ingredient lots and weigh oil and wax separately. Charge oil to
   a jacketed kettle, start agitation and add wax. Heat indirectly until
   the wax melts and the liquid is uniform.
2. Reduce heating and keep the blend mobile through transfer and metering.
   Fill clean, dry tins by mass. Check net weight against tare. Record
   unrecovered product in the transfer line and filler at shutdown.
3. Cool undisturbed until set, fit lids, label and code. Check appearance,
   texture, closure and batch records before release.
4. Isolate remaining bulk and collect accessible oily solids before washing
   the kettle, agitator, transfer path and filler. Wash with detergent,
   rinse, sanitize as required, dry and inspect before reuse. Keep wash
   water out of the formulation.

The [FDA cosmetics GMP checklist](https://www.fda.gov/cosmetics/cosmetics-guidance-documents/good-manufacturing-practice-gmp-guidelinesinspection-checklist-cosmetics)
(Equipment, Production, Laboratory Controls and Records) supports equipment
cleanliness and lot controls. The wash method above is illustrative.
Cleaning frequency, chemistry, residue limits and validation are **OPEN**.

## Illustrative material balance

**ASSUMED** round amounts for bookkeeping only. Use oil as the continuous
emollient phase and wax to give structure. Test spreadability and resistance
to softening before fixing the ratio. Assume homogeneous filling loss,
no evaporation, overfill, rework, sampling loss or rejected units.

| Ingredient | wt% | Charged (kg) | In 1,000 tins (kg) | Filling loss (kg) |
| --- | ---: | ---: | ---: | ---: |
| Extra virgin olive oil | 80 | 40.8 | 40 | 0.8 |
| Beeswax | 20 | 10.2 | 10 | 0.2 |
| Total | 100 | 51 | 50 | 1 |

Each released tin therefore requires 51 g of blend input, including 1 g
lost in transfer and filling. Net yield is 50/51 (about 98.04%).
The loss includes any blend subsequently removed during cleaning.

**ASSUMED** issue 1,000 bodies, 1,000 lids and 1,000 labels, all accepted
and shipped. No sleeve or packaging scrap in this case. If the measured
component masses sum to *p* grams per set, gross mass is (50 + *p*) g
per unit and (50 + *p*) kg per batch. **OPEN** weigh each component,
confirm metal and coating, label stock and adhesive, and verify usable
capacity at fill temperature with headspace.

## Future inventory and qualification

Normalize measured campaign exchanges by released tin count.

- Meter kettle and line heat, agitator, pump and filler electricity,
  cooling utilities and cleaning heat separately. **OPEN** batch size,
  temperature history, wax fusion duty, mixing power and duration, fill
  window, cooling time and throughput. Include heat removed during setting
  when sizing cooling.
- Log wash and rinse water, detergent and sanitizer per changeover.
  **OPEN** measure collected residue, effluent volume, oil and grease,
  chemical oxygen demand and treatment destination. Split the 1 kg loss
  between collected waste and wastewater carryover before assigning
  treatment. Counting all of it as solid waste would double count any
  fraction entering the drain.
- **OPEN** obtain production batch and packaging records to replace the
  assumed losses, including rejected packs and actual overfill. Confirm
  oxidative stability, microbial quality, texture after temperature cycling
  and package compatibility over the intended shelf life.
