---
stage: design-brief/v1
issue: 1039
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: nitrogen-organics
family_note: ''
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: absent
  target: present
acceptance:
  brief:
    document: 1039-imidazole.md
    issue: 1039
    author: codex
  sha256: 4637242ab7e9c84dde552511762670077dbba26917d87c44b614e3943c4ca9c8
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: 'Introduction: an assumed functional unit of one tonne of contained imidazole in bulk
          flakes at the plant gate. No annual capacity is given.'
      feeds:
        state: present
        evidence: 'Calculated balance: 3,090 kg of 40% glyoxal, 1,728 kg of 37% formaldehyde and 5,721
          kg of 19% ammonia solution per tonne contained.'
      product_grade_state:
        state: present
        evidence: 'Introduction: unsubstituted imidazole flakes of nominal 99% grade, GC purity at least
          98.5% and water at most 0.2%.'
      route:
        state: present
        evidence: 'Route evidence and selection: aqueous condensation of glyoxal, formaldehyde and ammonia
          with 69% isolated yield. Imidazoline oxidation is the rejected alternative.'
      boundary:
        state: present
        evidence: 'Battery limits: mixing, reaction at 60 °C for 3 h, atmospheric stripping, vacuum distillation
          at 165 °C and 26 mbar, and flaking. Feed production, external waste treatment and packaging
          are outside.'
      assumptions:
        state: present
        evidence: Calculated balance and Battery limits label as assumed the rounded atomic masses, binary
          feeds, negligible finishing losses and the condensing, cooling and flaking sequence.
      comparison:
        state: absent
        evidence: Checked and not found. Two routes are described, but the alternative has only a 1 g
          charge with no yield, and no benchmark is set beside the 69% yield or the feed demand.
      target:
        state: present
        evidence: 'Open points and next deliverable: one reconciled separation balance for a documented
          batch, matching the crude charge to overhead, bottoms and tested flakes.'
    consistency:
      confirmed: true
      evidence: 'The items that are stated agree. Recomputed: 14.706 and 21.313 kmol, the three solution
        masses, 10,539.26 kg of feed, 7,576.77 kg of carrier water, the 1,168.37 kg unresolved pool, closure
        of total and elements, and 9,159.26 kg for the other outlets. The feed strengths differ from the
        library''s formalin (50 wt%) and ammonia (25 wt%), which the brief already asks to verify before
        connecting.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [1] flakes, GC at least 98.5%, water at most 0.2% by Karl Fischer; [3] calcium
        oxide cyclisation of the diformyl diamine and a 1.0 g imidazoline charge with copper oxide in
        nitrobenzene. Unreachable: [2] US 4,719,309 (HTTP 429, rate limit), which carries the whole reference
        case; [4] Regulation (EU) 2015/1221 (empty response), which carries the hazard classes. The Ullmann
        chapter and the drug synthesis review are declared unread and carry no claim.'
    open:
    - 'Sources not read: [2] US 4,719,309 Examples 1 and 2 (HTTP 429), which carries the selected route,
      feed strengths, 69% yield, ammonia ratio, conditions and the 0.38 residue ratio, so the whole balance
      rests on it; [4] Regulation (EU) 2015/1221 (empty response), the hazard classes. Needed: a reader
      who checks Example 1 of [2] against the charge table and balance first, then the classes in [4].'
    deferred:
    - Evidence that product of this workup meets the purchased-flake specification, including colour and
      assay.
    - Ammonia, water, tar and by-product split between overhead and bottoms, needed for wastewater and
      steam.
    - Production scale of the route and an energy balance of the strip and the vacuum cut.
---
# Imidazole flakes from aqueous glyoxal

**Proposed, unreviewed discovery brief** for [#1039](https://github.com/ChemE-as-Code/process-library/issues/1039)
under [#174](https://github.com/ChemE-as-Code/process-library/issues/174). Library priority P3.
Discovery priority pending qualification. Deployment unverified. No process ID reserved.

Select unsubstituted imidazole because both an isolated yield and a commercial
flake specification are available for the same molecule. Target the nominal
99% grade with GC purity at least 98.5% and water at most 0.2% by Karl Fischer
[1]. **ASSUMED** functional unit is one tonne of contained imidazole in bulk
flakes at the plant gate. Gross shipment mass is **OPEN** because GC area
alone does not establish mass fraction. Bulk sale at this specification and
conformance of the proposed process remain **OPEN**.

## Route evidence and selection

- **Aqueous Radziszewski condensation.** Glyoxal, formaldehyde and ammonia
  give distilled imidazole at 69% of theory [2, Example 1]. The example
  reports a run but omits charge mass and throughput. Scale **OPEN**.
- **Imidazoline oxidation.** The alternative starts from a diformyl diamine,
  cyclises with calcium oxide and aromatises the intermediate. Evidence for
  the latter step is laboratory scale, a 1 g imidazoline charge with copper
  oxide in nitrobenzene [3]. Integrated production scale **OPEN**.

Select the aqueous example for its feed strengths, isolated yield and
separation data. Keep the additional nickel and hydrogen treatment in
[2, Example 2] outside this case. Its purity cannot be assigned to Example 1.

## Battery limits and overlap

Start with purchased solutions. Include mixing and condensation at 60 °C
over 3 h, atmospheric removal of water and residual ammonia, then vacuum
distillation of imidazole at 165 °C and 26 mbar [2, Example 1].
Include condensation, cooling and flaking of the product cut (**ASSUMED**
finishing sequence). Separate outlets are flakes, ammonia-bearing wastewater
from overhead condensation, potential vent losses and heavy bottoms including
possible tars. No saleable by-product is demonstrated. Exclude feed production,
external waste treatment, packaging, derivatives and drug synthesis.

A search for imidazole and its CAS number in `coverage.yaml`, `processes/`,
`lci/open/` and `docs/discovery/` found no duplicate manufacturing case or
dedicated open inventory. Mentions in cyanocobalamin and polyurethane recycling
do not supply this product. Check `formaldehyde-1` for formalin and
`ammonium-hydroxide-1` for aqueous ammonia, with `ammonia-1` upstream.
Verify strengths before connecting and count ammonia only once. Glyoxal
belongs to [#1021](https://github.com/ChemE-as-Code/process-library/issues/1021),
in flight. Buy it across the boundary.

## Calculated balance per tonne contained

Net reaction derived from [2, Example 1] by atom conservation:

`C2H2O2 + CH2O + 2 NH3 → C3H4N2 + 3 H2O`

**ASSUMED** rounded atomic masses C 12, H 1, N 14 and O 16 in kg/kmol,
binary aqueous feeds and negligible finishing losses. Treat the reported
yield as recovered pure equivalent on either equimolar carbon feed. All
amounts below are calculated from [2, Example 1], before rounding.

Recovered amount p = 1,000 / 68 = 14.706 kmol. Charge basis
n = p / 0.69 = 21.313 kmol. The example charges three ammonia equivalents.

| Feed | Active mass (kg) | Solution mass (kg) |
| --- | ---: | ---: |
| Glyoxal | 58n | 58n / 0.40 = 3,090.37 |
| Formaldehyde | 30n | 30n / 0.37 = 1,728.07 |
| Ammonia | 51n | 51n / 0.19 = 5,720.82 |

Total feed = 10,539.26 kg. Carrier water W = total minus 139n =
7,576.77 kg. Formation of recovered product accounts for another
54p = 794.12 kg water.

For elemental bookkeeping, assign all material beyond the recovered
reaction extent to a single unresolved pool. Its inventory equals
(n − p) kmol each of glyoxal and formaldehyde plus (3n − 2p) kmol
ammonia equivalents, or 139n − 122p = 1,168.37 kg. These equivalents
include side products and losses. They do not predict unreacted feed.
Adding product, water and pool gives **1,000 + 8,370.89 + 1,168.37 =
10,539.26 kg**. Both sides contain 3n C, 13n + 2W/18 H, 3n N and
3n + W/18 O in kmol of atoms.

The measured bottoms ratio [2, Example 1] implies 0.38 × 1,000 =
380 kg residue, leaving 9,159.26 kg across remaining non-product outlets
on this dry product basis. Residue is part of the balance above. Its tar
fraction, actual water distribution, volatile by-products and nitrogen
split are **OPEN**. The calculated water inventory alone cannot size
wastewater treatment.

## Utilities and hazards

The atmospheric strip handles the large carrier-water load before the vacuum
cut. Reaction heat, evaporated fraction, steam, condenser cooling, vacuum
power, flaking electricity and heat recovery are **OPEN** [2, Example 1].
No plant energy figure is inferred from distillation temperature.

EU harmonised classification for imidazole [4] includes developmental
toxicity (Repr. 1B, H360D), oral acute toxicity (category 4, H302) and
skin corrosion (1C, H314). Include exposure control at flaking and transfer
in any subsequent review.

## Open points and next deliverable

**OPEN** are route-specific production scale, feed stabilisers, isolated
assay and colour, flaking recovery, waste analyses and utility consumption.
Next deliver one reconciled separation balance for a documented batch,
matching the crude charge to overhead, bottoms and tested flakes. Require
water and ammonia assays and measured heat input before estimating steam
per tonne meeting grade.

## Source register

Public access only was assumed for reuse. Factual observations are paraphrased
and calculations are original. No third-party content licence is relied on.

- [1] [Thermo Fisher Scientific, product 12202](https://assets.thermofisher.com/chem-specs-pdf/retrievePdf?countryCode=cn&erp_type=CN_E1_LCD&rootSku=12202&sku=122021000),
  p. 1, product name, appearance, GC and water limits. Vendor specification, rights retained.
- [2] [US4719309A](https://patents.google.com/patent/US4719309A/en),
  Examples 1 and 2, reference charge, conditions, yield, residue and distinction
  between workups. Public patent disclosure, facts only.
- [3] [US3629278A](https://patents.google.com/patent/US3629278A/en),
  abstract and imidazoline reflux passage read in indexed excerpts only.
  Full patent not read. Public patent disclosure, alternative chemistry and charge scale only.
- [4] [Commission Regulation (EU) 2015/1221](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A32015R1221),
  CLP entry 613-319-00-0, CAS 288-32-4. Public EU legislation, classification facts only.
- [Ullmann chapter](https://doi.org/10.1002/14356007.a13_661.pub2) and
  [drug synthesis review](https://pubmed.ncbi.nlm.nih.gov/36411575/) were
  not read. Rights unassessed, neither used as evidence.
