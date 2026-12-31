# Antifouling coatings – cuprous oxide bottom paint

[Issue #1308](https://github.com/ChemE-as-Code/process-library/issues/1308) · P3 · Unreviewed discovery brief. Discovery priority remains pending. Deployment of the proposed factory route is unverified.

## Product and composition

Select **Pettit Trinidad 75, 1078 Black**, a liquid antifouling finish for submerged hulls.
The [US EPA label dated 25 January 2017, registration 60061-50](https://www3.epa.gov/pesticides/chem_search/ppls/060061-00050-20170125.pdf)
includes this colour. The reference is that historical label. Current availability and registration are **OPEN**.
A marine primer sold for adhesion or corrosion protection is a separate product.

Use **1,000 kg net wet paint in sealed cans** at dispatch (ASSUMED accounting basis, excluding packaging).
The label gives 75.80% cuprous oxide by mass, hence **758 kg Cu₂O and 242 kg other ingredients**.
The declared copper equivalent of 67.30% represents 673 kg Cu within that oxide.
Counting it again would overstate the batch mass.

Two other documents constrain the interpretation of the product name.

- [Kop-Coat MSDS 1107806, revision 5, sections 1–2 and 9](https://www.bottompaintstore.com/images/File/Pettit/MSDS/Trinidad%2075%20Black%20MSDS.PDF)
  identifies 1078 Black in 2000. Its 70–75 wt% Cu₂O corresponds to 700–750 kg per tonne,
  below the selected label. It separately lists cupric oxide, copper, carbon black, xylene and
  dibutyl phthalate (CAS 84-74-2) at 1–5 wt% each, plus two petroleum distillate
  fractions at 5–10 and 1–5 wt%.
  These are hazard disclosures. The distillate can itself contain xylene, and summing all
  upper bounds would exceed 100%. Section 9 reports a density of
  22.5 lb/US gal (about 2.70 kg/L) and VOC of 331 g/L. Dividing 331 by 2,700 gives
  about 12 wt% VOC. Assuming VOC accounts for all volatiles gives roughly 88 wt%
  nonvolatile matter, a derived estimate **for the 2000 formulation only**.
- [Pettit Trinidad 75 product sheet, physical data](https://www.westmarine.com/on/demandware.static/-/Sites-wm-master-catalog/default/dw114627ec/images/legacy-pdf/Trinidad-75.pdf)
  includes 1078 but caps Cu₂O at 60.9%. It describes a single-component modified epoxy/rosin
  vehicle with theoretical solids of 79% by mass and 50% by volume, each quoted ±2%.
  The VOC maximum is 440 g/L.
  Reading those tolerances as percentage points gives 770–810 kg nonvolatile matter
  per wet tonne and 48–52 litres of solids per 100 litres **for that sheet only**.
  The active ceiling conflicts with the 2017 label. Do not combine the two specifications.

For the selected label, let S be kilograms of nonvolatile matter per wet tonne.
Retaining Cu₂O in the dry residue gives 758 ≤ S ≤ 1,000, with S − 758 kg of
other solids and 1,000 − S kg of volatiles. **OPEN** are matched gravimetric solids,
volume solids, density and the split of the 242 kg balance. Solvent shipped in cans
belongs to the product even if it later evaporates.

## Factory boundary

[US EPA AP-42 §6.4, Paint and Varnish](https://www.epa.gov/sites/default/files/2020-10/documents/c06s04.pdf)
documents physical paint manufacture and sources of dust and solvent emissions.
The following batch sequence and purchase forms are **ASSUMED** for this grade,
using the historical sheets as evidence for candidate materials.

1. Receive purchased Cu₂O active pigment, carbon black, modified epoxy/rosin vehicle,
   hydrocarbon solvents including xylene, formulation aids, cleaning solvent and empty
   cans, lids and labels. Confirm whether the 2017 grade uses dibutyl phthalate
   as a purchased plasticiser. Count solvent supplied in the vehicle once. Confirm active
   assay before converting retained oxide to purchased pigment mass.
2. Weigh powders under extraction, wet them into part of the vehicle and disperse
   under shear. Mill as needed to break agglomerates. Add remaining vehicle and
   solvent to adjust viscosity and colour.
3. Check dispersion, active content, solids and viscosity. Maintain agitation against
   settling, strain, fill by net mass, close and label. Return compatible rework to
   the batch and clean equipment between incompatible runs.

Exclude copper refining, oxide production, resin synthesis and packaging manufacture
upstream. Exclude hull preparation, priming, application, drying, copper release in
water, hull cleaning and coating removal downstream.

## Losses and evidence needed

AP-42 §6.4 reports solvent losses of about 1–2% of solvent even in well-controlled
operations and particulate emissions of 0.5–1.0% of pigment handled. Its uncontrolled
emission factors (rating C) are 10 kg particulate per Mg of pigment handled and
15 kg non-methane VOC per Mg of paint produced. Applying these generic values to
1078 Black is **ASSUMED**. Plant-specific losses remain **OPEN**.

No saleable co-product is identified. Track uncaptured powder and solvent vapour from
charging, mixing, transfers, filling and cleaning as air emissions. Collect captured
dust, strainer residues, unrecovered tank and line heels, spills, rejected paint and
contaminated wipes separately. Segregate spent solvent washes for recovery and collect
any aqueous rinses for treatment. Treat copper-bearing and solvent-contaminated wastes
as potentially hazardous pending local classification. Include dibutyl phthalate
in the waste assessment if present. Internal solvent reuse and
paint rework cancel across the gate.

**OPEN** before sizing or costing are a matched formulation and release specification,
plant confirmation of the dispersion equipment, batch size, cycle time, utilities,
fill yield, cleaning schedule, capture efficiencies and measured waste destinations.
Reconcile fresh inputs against packed output, emissions, exported residues and
inventory change over a campaign.

[Wiley’s fifth-edition index](https://www.wiley.com/en-us/shop/general-chemistry/kirk-othmer-encyclopedia-of-chemical-technology-index-to-volumes-1-26-5th-edition-p-9780471484967)
places *Coatings, Antifoulings* in volume 7 of [Kirk-Othmer](https://doi.org/10.1002/0471238961).
The article DOI and relevant sections remain **OPEN**. No design data come from the encyclopedia.
