---
stage: design-brief/v1
issue: 1087
author: claude
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
acceptance:
  brief:
    document: 1087-metallic-soaps.md
    issue: 1087
    author: claude
  sha256: fdd552934e45d37f7b48cd2d8591a1e8e061ffb3b8d82c8abc376a05c6976c93
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: The balance is carried per 1,000 kg as sold and per 1,000 kg of dry solids, and 'Priority
          and next step' adds an ASSUMED 10,000 t/a sized on the Seremban announcement, needing about
          9,030 t/a of stearic acid and 1,305 t/a of lime.
      feeds:
        state: present
        evidence: Product and feeds specifies triple-pressed tallow stearic acid (2% C14, 45% C16, 52%
          C18, acid value 206-210 mg KOH/g) and hydrated lime at most 22 um with at most 1.36 wt% carbonate;
          the balance fixes 902.8 kg acid, 130.5 kg lime, 37.6 kg water and 1.5 kg surfactant per tonne
          as sold.
      product_grade_state:
        state: present
        evidence: Product and feeds fixes milled calcium stearate powder for polyolefins at 3.0 wt% total
          water including crystal water, 0.5 wt% free fatty acid and 9.5 wt% ash as CaO, each against
          a supplier's limits.
      route:
        state: present
        evidence: Route choice selects direct reaction with little water and vacuum drying over precipitation,
          excess-water and fusion routes, with precipitation kept as the quality reference and fallback
          if grit cannot be controlled.
      boundary:
        state: present
        evidence: Boundary and overlap lists in and out streams and puts acid melting, lime slurrying,
          reaction, vacuum drying, milling, classification with oversize recycle, dust collection and
          packing inside; fat splitting, lime burning, utilities, effluent treatment and blending outside.
      assumptions:
        state: present
        evidence: 'Marked: 3.0% moisture and 0.5% free acid, 2.0% lime excess, lime purity from hydrated-lime-1,
          process water and surfactant from patent Example 4, 0.5% solid waste, full oversize recycle,
          and the end states of the drying-heat calculation.'
      comparison:
        state: present
        evidence: The precipitation route is costed on the same basis for comparison (134 kg NaOH, 190
          kg CaCl2, 196 kg NaCl, 7,940 kg slurry water, 406 kg evaporated and about 1,016 MJ/t against
          169 MJ/t), and the calculated 9.5% ash is set against Example 4's reported 9.33%.
      target:
        state: present
        evidence: '''Priority and next step'' names a block flow diagram and component inventory at 10,000
          t/a, with the moisture definition to be agreed and one supplier''s lime size analysis obtained
          first.'
    consistency:
      confirmed: true
      evidence: 'Recomputed: the mean acid molar mass 269.7 both ways, from 56,106/208 and from the chain
        composition; the monohydrate water fraction 3.02%; the whole balance from the page, 1,005.0 kg
        made, 5.03 free acid, 961.1 kg of soap from 1.6642 kmol, 902.8 kg acid, 126.5 kg pure and 130.5
        kg as-fed lime, 60.0 kg of reaction water, both columns closing at 1,072.4 and 1,105.6 kg with
        zero residual; the separate items (dry solids 970.0, water leaving 97.6); the 99.4% acid conversion;
        14.0 kg of pure lime per 100 kg of acid inside the patent''s 13-17; the 9.5% ash as CaO; Example
        4''s 2.1% lime excess; the drying heat 169 MJ/t and 47 kWh/t from the IAPWS enthalpies and 1,016
        MJ/t for the precipitated cake; the moisture sensitivity to 87.5 and 57.4 kg/t; the 1.9% lime
        shift over the acid-value range; and the whole precipitation comparison including the 10.7% slurry
        and the 436 kg cake water. All agree. One small inconsistency of presentation: the lime is dosed
        on the total acid fed rather than on the acid that reacts, so the nominal 2.0% excess is fractionally
        larger in the table; the brief''s own instruction to dose on each lot''s measured acid value covers
        it and nothing in the result moves.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [L] a 10,000 t/a metal stearate line at Seremban, with no route named; [S]
        moisture at most 4.0%, free fatty acid at most 3.0%, ash 9.2-12.0%; [A] acid value 206-210 and
        2% C14, 45% C16, 52% C18; [R] the US food definition uses precipitation from calcium chloride
        and sodium stearate. Hydrated-lime-1 (96.9% Ca(OH)2, 1.1% CaCO3) matches the repository. Unreachable:
        [N], [P], [M], [F] and [D] (HTTP 429, host rate limit); [B] returned only the archive''s frame
        page, without the brochure. [N] carries the selected low-water recipe, lime fineness and excess,
        so the route evidence is unverified.'
    open:
    - 'Sources not read: [N] US 5,783,714 (HTTP 429, host rate limit) carries the selected recipe: lime
      at 22 µm, water and surfactant doses, free acid and ash results; [B] the Baerlocher brochure (only
      the archive''s frame page) the commercial use of the four routes and the crystal water; [P], [M],
      [F] (HTTP 429) the precipitation and fusion comparisons; [D] (HTTP 429) the 15 mJ ignition energy.
      Needed: a person''s reading, first [N] and [B].'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - No plant capacity, batch time, yield or energy use was found for calcium stearate on any route;
      the next step's inventory is sized on an announcement.
    - Who can supply lime at 22 um and at what milling energy is a supplier question, and hydrated-lime-1
      has no particle size.
    - Reaction heat and rheology, which size the mixer drive, jacket and vent, and a dust-explosion hazard
      study on this grade, belong to later phases.
---
# Metallic soaps: calcium stearate powder

Discovery brief for [#1087](https://github.com/ChemE-as-Code/process-library/issues/1087), tracker
[#174](https://github.com/ChemE-as-Code/process-library/issues/174), P2. Unreviewed. No process ID
reserved. **OPEN** marks missing evidence, **ASSUMED** marks screening choices and *calculated*
marks results derived here. Letters in brackets refer to the [source register](#source-register).

**Recommendation.** Model calcium stearate powder for polyolefins, made by direct reaction of molten
commercial stearic acid with fine hydrated lime in a closed mixer with little water, then vacuum
drying and milling. It forms no salt and has little water to evaporate. Its weak points are lime
fineness, the hydrate water in the product and the lack of plant data.

## Product and feeds

| Item | Basis | Status |
| --- | --- | --- |
| Product | Calcium salt of commercial C16/C18 stearic acid, milled powder, acid scavenger and lubricant grade | Choice |
| Moisture | 3.0 wt% total water as sold, crystal water included | ASSUMED, below one supplier's 4.0% maximum [S, p. 1] |
| Free fatty acid | 0.5 wt% as sold | ASSUMED. Patent runs gave 0.4–0.55% [N, Examples 1–6] and the supplier allows 3.0% [S, p. 1] |
| Ash | 9.5 wt% as CaO | *Calculated* below. Supplier range 9.2–12.0% [S, p. 1] |
| Fatty feedstock | Triple-pressed tallow stearic acid, listed as 2% C14, 45% C16, 52% C18, acid value 206–210 mg KOH/g [A] | Palm-based grades exist. Origin rules are OPEN |
| Metal feedstock | Hydrated lime, all particles at most 22 µm and at most 1.36 wt% CaCO₃ [N, cols. 5–6] | A tight specification, needed to avoid grit |

**Stearic acid is a mixture, and the balance uses its acid value.** At 208 mg KOH/g, the middle of
the listed range, the mean molar mass is 56,106 / 208 = **269.7 g/mol** (*calculated*). The listed
composition gives the same: 99 / (2/228.4 + 45/256.4 + 52/284.5) = 269.7. Pure C18 acid is 284.5.

**Moisture and hydrate cannot be specified separately.** Calcium stearate holds one mole of crystal
water, which it loses near 100 °C [B, p. 14]. The anhydrous soap of this acid is 577.5 g/mol, so the
pure monohydrate contains 18.015 / 595.6 = 3.02% water (*calculated*). A 3.0% product is therefore
nearly all monohydrate with almost no free water. The supplier sheet does not say whether its limit
includes crystal water.

## Route choice

| Route | Demonstrated use and scale | Assessment |
| --- | --- | --- |
| Precipitation through the sodium soap | Used commercially by Baerlocher [B, p. 12], capacity OPEN. Patent batch: 45 kg acid in a 500 L vessel [P, Comparative Example 3] | Fine, pure powder. Needs washing, makes salt water and has the largest drying load |
| Direct reaction in excess water | Used commercially by Baerlocher, normally with filtration and drying [B, p. 13], capacity OPEN | No salt by-product, but still a filter and a wet cake |
| Fusion | Used commercially by Baerlocher, no drying step [B, p. 13], capacity OPEN. Patent batch: 2,800 kg stearic acid in a 10 m³ vessel for a mixed zinc and calcium soap diluted with wax [F, Example 2] | Simple. The batch product is described as yellow and dense, mainly for wire drawing and metalworking [M, col. 1] |
| Direct reaction with little water | Baerlocher runs a related pressurised process, "AV", with vacuum water removal [B, p. 13] and lists a calcium grade with that name [B, p. 15], capacity OPEN. Batch recipes in [N], vessel size OPEN | **Selected** |

Baerlocher added a metal stearate line of 10,000 t/a at Seremban, Malaysia [L]. The announcement
names neither route nor calcium share, so it supports a plant size and not a route.

The low-water route is selected for three reasons. It avoids the salt and filtrate of precipitation.
It leaves a powder below its melting range, unlike fusion. It has a published recipe with product
analyses. Two limits apply. The AV process finishes near the melting point of the soap [B, p. 13],
while the recipe used here prefers 50–110 °C [N, col. 6], so one does not prove the other. The patent
is evidence of what was described, not of commercial operation or freedom to operate.

Precipitation stays the reference for quality and is the fallback if grit cannot be controlled. It
is also the route in the US food-ingredient definition [R], so this brief does not claim food grade.

## Boundary and overlap

**In:** stearic acid, fine hydrated lime, process water and surfactant. **Out:** packed powder, water
vapour or condensate, solid waste and filtered vent air.

**Inside:** acid melting and screening, lime slurrying, reaction, vacuum drying, cooling, milling,
classification with oversize recycle, dust collection and packing. **Outside:** fat splitting, lime
burning and hydration, steam and power supply, wastewater treatment, stabiliser blending and aqueous
dispersions.

| Neighbour | Relation |
| --- | --- |
| [Soap noodles, #1688](1688-soap.md) | Sodium soap from fats, no shared section with the selected route. Precipitation would also start from a sodium soap, but from fatty acid and in dilute solution |
| [Fatty acids, #978](978-fatty-acids.md) | Targets 99% lauric acid from coconut oil. Splitting and distillation carry over, the feed and cut do not. **Stearic acid has no producer here** |
| [hydrated-lime-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrated-lime-1) | Candidate metal feed: 96.9 wt% Ca(OH)₂ and 1.1 wt% CaCO₃, so it meets the carbonate limit above. It has no particle size at 22 µm. An added classifier or slurry mill is needed |
| [chlor-alkali-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chlor-alkali-1), [calcium chloride, #741](741-calcium-chloride.md) | Feeds for the precipitation variant only |
| [Grease, #1072](1072-grease-production.md) | Lithium soap made in oil. Separate product |

**Demand in the library.** `polyethylene-1`, `lldpe-1` and `polypropylene-1` name calcium stearate in
additive packages of 1.5, 1.5 and 3.0 kg/t (ASSUMED there) and record it as a missing background.
[Polyoxymethylene, #808](808-polyoxymethylene.md) uses 0.05 kg/t.
[Poly(4-methyl-1-pentene), #806](806-poly-4-methyl-1-pentene.md) uses **zinc** stearate, 0.04% of
pellets, which this product cannot supply.

## Material balance

Direct reaction, with R the mean acid chain. One of the two waters can stay as crystal water:

    2 RCOOH + Ca(OH)2 → (RCOO)2Ca + 2 H2O

| Assumption | Value | Status |
| --- | --- | --- |
| Lime excess | 2.0% over the acid fed | ASSUMED. Example 4 of [N] feeds 1,200 parts acid (276 g/mol) and 164.5 parts lime, or 2.1% excess (*calculated*) |
| Lime purity | 96.9 wt% Ca(OH)₂, remainder kept as inert solids | From `hydrated-lime-1`. Its 0.5% free water is counted with the inerts |
| Process water | 4.17 kg per 100 kg acid | 50 parts per 1,200 [N, Example 4] |
| Surfactant | 0.167 kg per 100 kg acid, stays in the product | 2 parts per 1,200 [N, Example 4] |
| Solids lost as filter and floor waste | 0.5% of material made, same composition as product | ASSUMED |
| Milling oversize | Recycled fully | ASSUMED. One trial screened out under 8% above 20 mesh [N, Example 6] |

Acid conversion is 99.4% (*calculated* from the free acid left).

| | Per 1,000 kg as sold | Per 1,000 kg dry solids in product |
| --- | ---: | ---: |
| **In:** stearic acid | 902.8 | 930.7 |
| Hydrated lime, as fed | 130.5 | 134.6 |
| Surfactant | 1.5 | 1.6 |
| Process water | 37.6 | 38.8 |
| **Inlet total** | **1,072.4** | **1,105.6** |
| **Out:** product, 3.0% water | 1,000.0 | 1,030.9 |
| Solid waste | 5.0 | 5.2 |
| Water evaporated | 67.4 | 69.5 |
| **Outlet total** | **1,072.4** | **1,105.6** |
| **Residual** | **0.0** | **0.0** |

Columns may miss their totals by 0.1 kg from rounding. Outputs are built from the reaction extent, so
closure checks the arithmetic, not the chemistry.

| Separate items, kg per 1,000 kg as sold | |
| --- | ---: |
| Dry solids in product: soap 956.3, free acid 5.0, unreacted Ca(OH)₂ 3.2, lime inerts 4.0, surfactant 1.5 | 970.0 |
| Reaction water | 60.0 |
| Process water | 37.6 |
| Wash water | 0 |
| Salt by-product | 0 |
| Water leaving: evaporated 67.4, in product 30.0, in waste 0.2 | 97.6 |

**Repeat it from the page.** Material made is 1,000 / 0.995 = 1,005.0 kg, with 5.03 kg free acid and
30.15 kg water. The 1.6642 kmol of soap weighs 1.6642 × 577.54 = 961.1 kg. Acid is
2 × 1.6642 × 269.74 + 5.03 = 902.8 kg. Lime is 902.8 / (2 × 269.74) × 1.02 × 74.09 = 126.5 kg pure,
or 126.5 / 0.969 = 130.5 kg. Reaction water is 2 × 1.6642 × 18.015 = 60.0 kg.

**Checks.** Pure lime is 14.0 kg per 100 kg acid, inside the 13–17 of [N, col. 6]. Ash from all the
calcium, soap and free lime, is 9.5% as CaO. Example 4 reports 9.33% [N].

**What moves the result.**

- Acid value 206 or 210 instead of 208 shifts the lime need by about 1%. Over the whole range the shift
  is 1.9%, as large as the full lime excess. Lime must be dosed on the measured acid value of each lot.
- Product water of 1.0% or 4.0% changes evaporation to 87.5 or 57.4 kg/t. The 1.0% case also
  removes crystal water.

### Precipitation for comparison

This uses 970 kg of pure soap per tonne as sold, with no losses. *Calculated*, with the ratios of
[P, Comparative Example 3].

| Per 1,000 kg as sold | kg |
| --- | ---: |
| NaOH, as 100% | 134 |
| CaCl₂, as 100%, 2% excess | 190 |
| NaCl formed, plus excess CaCl₂ | 196 + 4 |
| Water in the slurry, before washing | 7,940 |
| Water in the cake at 31 wt% | 436 |
| Water evaporated to reach 3.0% | 406 |

Wash water comes on top: two to five times the volume of the dry powder [P, Comparative Example 3
and Example 1]. Its mass is OPEN because no bulk density is given. The slurry works out at 10.7% soap,
inside the 5–13% quoted for the batch process [P, col. 3]. Example 1 of [P] was not used: its stated
flows give a CaCl₂ to soap ratio of 1.10, not the 1.02 it reports.

## Drying heat

Basis: 67.4 kg water per tonne as sold, heated from liquid at 25 °C to saturated vapour at 20 kPa
absolute (60 °C). The end states are ASSUMED. Enthalpies are from `iapws` 1.5.5 (IAPWS-IF97).

67.4 × (2,608.9 − 104.9) / 1,000 = **169 MJ/t, or 47 kWh/t** (*calculated*). The same basis gives about
1,016 MJ/t for the precipitated cake, six times more.

This is the heat taken up by the water, not a dryer or steam duty. OPEN: acid melting, heating of
solids, crystal water removal, wall losses, mixer and mill power, and vacuum system demand. The
reaction gives off heat and can evaporate much of its own water [N, col. 6], but no reaction heat was
found, so no credit is taken.

Keep the product below about 90 °C during drying (ASSUMED) to protect the crystal water. How fast it
leaves under vacuum at lower temperature is OPEN, and it decides whether 3.0% can be held.

## Wastewater and dust explosion

**Wastewater.** The process stream is at most 67 kg/t of condensate, with traces of fatty acid and
surfactant whose load is OPEN. Vessel cleaning water is OPEN and could exceed it. Precipitation
instead discharges roughly 200 kg/t of dissolved chlorides in about 8 t/t of water before washing.

**Dust explosion.** Fine calcium stearate is a combustible dust. Dow states that it is combustible
when handled in air and measured a minimum ignition energy of **15 mJ** for one pure grade, between
bounds of 10 and 30 mJ, without inductance to ASTM E2019 [D, Tables 1 and 12]. Static sparks from
people and ungrounded equipment can therefore matter. Explosion severity, lower explosion limit and
cloud ignition temperature are OPEN here. All of these depend on
particle size and moisture and must be measured on this grade.

Milling, classification, filters, silos and packing need a hazard study. It should cover venting or
suppression, explosion isolation, earthing and conductive filter media. Hot stearic acid burns, and
lime dust is irritating and corrosive to the eyes. The closed reactor needs overpressure relief,
because reaction water flashes as the batch heats itself.

## Open points

1. **Plant evidence.** No plant capacity, batch time, yield or energy use was found for calcium stearate on
   any route. Patent cycles run from 3 h to 5.5 h [N, Examples 1–5].
2. **Grit.** Coarser lime passed the free acid test but failed the filterability test [N, Comparison
   Example A]. Who can supply lime at 22 µm, and at what milling energy?
3. **Hydrate state** after vacuum drying, and how buyers measure moisture.
4. **Stearic acid supply**, its origin and its background data.
5. **Reaction heat and rheology**, which size the mixer drive, jacket and vent.
6. **Losses.** The 0.5% solid waste and full oversize recycle are guesses.
7. **Surfactant.** Its acceptance in the target grade and its fate are unknown.

## Priority and next step

**Keep P2.** The chemistry is simple, and three library polymer plants already lack this input. The
mass per tonne of polymer is small, so the gain is a closed gap and not a large change in results.

Next deliverable: a block flow diagram and component inventory at 10,000 t/a (ASSUMED, sized on [L]),
which needs about 9,030 t/a stearic acid and 1,305 t/a hydrated lime. Before that, agree the
moisture definition and obtain one supplier's lime size analysis.

## Source register

Facts are restated in our own words. Nothing is copied from the sources. The Ullmann article linked
in the issue was not read and supplies no value here.

| Ref | Source and part read | Reuse terms |
| --- | --- | --- |
| N | [US 5,783,714](https://patents.google.com/patent/US5783714A/en), *Manufacture of aliphatic calcium carboxylate*, 1998, cols. 5–11, Examples 1–6, Comparison Example A | Patent publication. Facts only, no licence to practise implied |
| P | [US 5,175,322](https://patents.google.com/patent/US5175322A/en), *Continuous process for preparing metallic soaps*, 1992, cols. 1–10, Examples 1–4, Comparative Example 3 | As N |
| M | [US 4,307,027](https://patents.google.com/patent/US4307027A/en), *Continuous process for preparing dry metallic salts of higher fatty acids*, 1981, cols. 1–2 | As N |
| F | [US 5,274,144](https://patents.google.com/patent/US5274144A/en), metal soaps from liquid fatty acids, 1993, Example 2 | As N |
| B | Baerlocher, *Metallic Stearates*, 2017, pp. 12–15, [archived copy](https://web.archive.org/web/2022/https://www.baerlocher.com/fileadmin/media/0.5_Service/0.5.1_brochures/0.5.1.3_product_brochures/2017/pb_metallic_stearates_24p.pdf). The original link returned an error on 2026-12-29 | Manufacturer copyright, no open licence. Facts only |
| L | Baerlocher press release, 22 May 2019, [archived copy](https://web.archive.org/web/2022/https://www.baerlocher.com/news/press/press-news/baerlocher-continues-to-expand-its-manufacturing-hub-in-malaysia/), paragraph on stearate capacity | As B |
| S | [Struktol, *Calcium Stearate* technical data](https://www.struktol.com/fileadmin/user_upload/Products/PDF/TD_Calcium_Stearate.pdf), 2022, p. 1, typical values | As B |
| A | [Acme-Hardesty, *Triple Pressed Stearic Acid, Tallow Based*](https://www.acme-hardesty.com/wp-content/uploads/Triple-Pressed-Stearic-Acid-Tallow-Spec-1.pdf), 2018, p. 1, specification | As B |
| D | [US 10,683,398](https://patents.google.com/patent/US10683398B2/en), *Polymer coatings compositions with reduced ignition sensitivity*, background, Table 1 (powder compositions) and Table 12 (ignition energy) | As N |
| R | [21 CFR 184.1229](https://www.law.cornell.edu/cfr/text/21/184.1229), paragraph (a) | US federal regulation, public domain in the US |

Atomic masses used: C 12.011, H 1.008, O 15.999, Ca 40.078, Na 22.990, Cl 35.45. Library links refer
to repository files under CC BY 4.0.
