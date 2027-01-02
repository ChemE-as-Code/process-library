---
stage: design-brief/v1
issue: 1179
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: food processing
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
# White crystalline sucrose from beet molasses

[Issue #1179](https://github.com/ChemE-as-Code/process-library/issues/1179) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
**P3 · Unreviewed discovery brief** · No process ID reserved.

## Route selection

[Ullmann, Carbohydrates: Occurrence, Structures and Chemistry](https://doi.org/10.1002/14356007.a05_079.pub2)
(15 April 2010, pub2) frames the topic through carbohydrate occurrence,
structure and reactivity. Select sucrose, a disaccharide that remains intact
during the intended separation. **OPEN** — full chapter section review and
edition mapping. No engineering values come from the encyclopedia.

The [#888 carbohydrate survey](888-carbohydrates-raw-materials.md) selects
sorbitol upgrading. Here the feed is the molasses sold at the boundary of
[#1160 beet sugar production](1160-sugar.md). Recovery avoids repeating
beet extraction or the starch hydrolysis in [#729](729-glucose-syrup-dextrose.md).

[North Dakota DEQ, permit fact sheet p. 5](https://deq.nd.gov/PublicComment/NDPDES-ACS-20200623.pdf#page=5)
dates commercial molasses desugarization at American Crystal Sugar's Hillsboro
factory to 2000. The [operator's 2002 filing](https://www.sec.gov/Archives/edgar/data/4828/000110465902006693/j6133_10k.htm)
confirms recovery of additional sugar. Deployment of the specific three-fraction
separator and separate finishing train below remains **OPEN**.

## Factory boundary

- Purchase beet molasses, water, replacement separation resin, cleaning
  chemicals and startup seed sugar. Import steam and electricity. Feed
  filtration and the purchase arrangements are **ASSUMED**.
- Separate dissolved solids by water elution through resin using the
  sequential NS2P chromatographic cycle described by
  [Burris, Bathany and Paananen](https://assbt.org/wp-content/uploads/2023/09/Burris20_Factory.pdf).
  Collect sucrose extract, betaine concentrate for sale as an intermediate
  and a salt-rich raffinate. **ASSUMED** send raffinate to waste treatment
  pending a buyer specification. Exclude further betaine refining.
- Evaporate extract, crystallize under vacuum, centrifuge, wash and dry.
  A [sugar processing review](https://doi.org/10.1007/s12355-025-01652-9)
  describes crystallizing extract with thick juice. **ASSUMED** run extract
  separately to keep imported juice sucrose out of the recovery calculation.
  Recycle wash liquor internally and purge final mother liquor to treatment.
  Send filter residues and spent resin for disposal, cleaning effluent to
  treatment and condensate to the utility system (**ASSUMED**). Exclude
  packaging, utility generation and external treatment.

The sale target at the dryer is bulk white sugar meeting
[EU Regulation 1308/2013, Annex III, Part B, II.1](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A02013R1308-20241108#page=157).
Minimum polarisation is 99.7 °Z and maximum moisture is 0.06% by mass.
At that moisture limit 1,000 kg shipped contains 0.6 kg water and
999.4 kg solids. Polarisation does not give a sucrose mass fraction.
**OPEN** — verify crystal assay, colour, ash and all grade criteria on
extract alone.

## Recovery on a purchased-feed basis

[Feedipedia](https://feedipedia.org/node/12340) reports mean dry matter
of 75.4% as fed. Its total sugars include more than sucrose. Use instead
the typical 60% sucrose in dry matter from the
[ASSBT separator paper, section 3](https://assbt.org/wp-content/uploads/2023/09/Vol31p115to123NewGenerationofChromatographicSeparatorsUsingtheFASTTechnology.pdf#page=2).
Combining these populations and neglecting filtration losses is **ASSUMED**.

For 1,000 kg as received, calculated dry solids are 1,000 × 0.754 = 754 kg,
leaving 246 kg water. Sucrose is 754 × 0.60 = 452.4 kg, or 45.24% wet basis.
Burris et al. report 90.5–93% sucrose recovery and 91.5–95% extract purity.
Taking purity as sucrose per dry solids (**ASSUMED**), the lower endpoints
together give 452.4 × 0.905 = 409.4 kg recovered sucrose and
409.4 / 0.915 ≈ 447.4 kg extract solids. This illustrative pairing is
**ASSUMED**. The remaining 43.0 kg sucrose splits between other fractions.

**OPEN** — obtain simultaneous fraction flows, water content, purity method,
betaine offtake terms and crystallizer recovery. Wet extract mass requires
dividing extract solids by the measured solids fraction. Without mother-liquor
and wash losses the separator recovery cannot establish shipped sugar yield.
