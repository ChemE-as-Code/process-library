---
stage: design-brief/v1
issue: 1072
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: null
process_id: null
family: out-of-taxonomy
family_note: industrial formulation
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: absent
acceptance:
  brief:
    document: 1072-grease-production.md
    issue: 1072
    author: codex
  sha256: 2241f3689d3482791436d1cf0ff4fae9e735a210604d4c5e3e869a03baad1161
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Boundary and sequence sets an ASSUMED functional unit of 1,000 kg of accepted bulk grease
          at the deaerated holding tank discharge, and states that the tonne is a normalisation basis
          independent of vessel size.
      feeds:
        state: present
        evidence: 'Inlet table per tonne: mineral oil 885, 12-hydroxystearic acid 98.06, lithium hydroxide
          monohydrate 13.70, process water 50 and additive blend 20 kg, with the acid and hydrate calculated
          from 100 kg of soap.'
      product_grade_state:
        state: present
        evidence: Multipurpose NLGI grade 2 grease thickened with lithium 12-hydroxystearate in ISO VG
          220 mineral oil, with a measurable target of 265-295 tenths of a millimetre worked penetration,
          as accepted bulk grease before filling.
      route:
        state: present
        evidence: The route table selects the atmospheric open kettle over a pressurised contactor, continuous
          saponification and purchased dry soap, because that source connects identified feeds to a timed
          thermal cycle and a measured consistency.
      boundary:
        state: present
        evidence: Start at receipt of oil, acid, hydrate, water and purchased additive blend; include
          reaction, finishing and transfer; filling, packaging materials and upstream feed manufacture
          are outside.
      assumptions:
        state: present
        evidence: 'ASSUMED items: the functional unit itself, the screening charge of 100 soap / 20 additives
          / 885 oil / 50 water with 5 kg transfer residue, rounded atomic masses, complete conversion
          with full drying and no oil volatilisation, the ramp and hold windows, and a lumped 10 kW mill.'
      comparison:
        state: present
        evidence: Verila Lithium HD 2 is named as the benchmark for the same soap and oil combination
          and supplies the 265-295 penetration band the product is set against; the selected route's own
          demonstration is compared at 351.
      target:
        state: absent
        evidence: The brief closes by keeping P3 pending a named industrial run with grade tests, a reproducible
          formulation and measured cycle, yield and utility data. That is data to obtain; no diagram,
          stream table, run record or model is named as the next output.
    consistency:
      confirmed: true
      evidence: 'Recomputed the stoichiometry: acid 300.483 and soap 306.415 g/mol, 23.947/300.483 = 0.0797
        kg dry LiOH and 0.1396 kg monohydrate per kg of acid, 98.06 kg of acid for 100 kg of soap, 13.70
        kg of hydrate as 7.82 dry plus 5.88 hydrate water, and 5.88 kg of reaction water. The balance
        closes at 1,066.76 kg in and 1,000 + 5 + 61.76 out, and the solids 885 + 100 + 20 = 1,005 match
        product plus residue. Duties reproduce: (1,005 x 2 x 138 + 61.76 x (4.2 x 75 + 2,260))/1,000 =
        436 MJ, 1,005 x 2 x 123/1,000 = 247 MJ, and 10 kWh of milling. The items agree with one another
        on this basis.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [A] lithium 12-hydroxystearate in ISO VG 220 mineral oil and 265-295 worked
        penetration for HD 2; [E] lithium hydroxide monohydrate is corrosive to skin, eyes and airways.
        The library''s lithium hydroxide estimate is on an anhydrous basis, as stated. Unreachable: [B]
        US3015624A and [D] US4392967A (HTTP 429, host rate limit) and [C] the STLE paper (HTTP 404). [B]
        carries the selected open-kettle route, its thermal cycle and the 351 penetration, so the route
        evidence is unverified. The ABB brochure carries no claim.'
    open:
    - 'The selected route''s only demonstration does not reach the selected product grade: the open-kettle
      run gives worked penetration 351 against the 265-295 target, and the screening charge is a different,
      ASSUMED composition that the brief says does not predict penetration. A demonstrated charge and
      cycle that reach the target consistency are needed before the product and route statements hold
      together.'
    - 'Sources not reachable: [B] US3015624A (HTTP 429, host rate limit) carries the selected open-kettle
      charge, its temperatures and times and the 351 penetration; [D] US4392967A (same reason) the 38
      lb/h continuous feed; [C] the STLE paper (HTTP 404) the pressurised contactor route. Needed: a person''s
      reading of [B] with its partly legible hours, then [D], and a working link for [C].'
    deferred:
    - Acid value, alkali assay, residual moisture and free alkalinity of the real feeds, and the supplier
      additive package's temperature limits.
    - Measured reaction and drying endpoints, addition, milling and deaeration durations, and mill load,
      which the brief leaves OPEN as operating data.
    - Reaction heat, vessel cycling, agitation and vacuum power, plus cleaning inputs, wastewater loads
      and air emissions (LCI work).
---
# Grease production with lithium 12-hydroxystearate

**Proposed · unreviewed · P3** · [Issue #1072](https://github.com/ChemE-as-Code/process-library/issues/1072) · [Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174)

## Product and route evidence

Target a multipurpose NLGI grade 2 grease thickened with lithium 12-hydroxystearate in ISO VG 220 mineral oil. Verila Lithium HD 2 [A] establishes a market for this combination and gives a measurable consistency target of 265–295 tenths of a millimetre worked penetration. Its formulation and manufacturing route remain proprietary or unknown here. The simple soap allows a direct material balance without a complexing acid.

| Route | Demonstration and limits |
| --- | --- |
| Atmospheric batch | [B] reports a run in a 300 lb capacity open kettle with a laboratory colloid mill. The 7% soap grease gave worked penetration 351, too soft for the target. |
| Pressurised contactor | Steam pressure develops during reaction, then a separate kettle finishes the batch [C]. Demonstrated batch size for this product OPEN. |
| Continuous saponification | [D] ran a screw process with 38 lb/h of solution containing 25% acid, hence 9.5 lb/h acid calculated. This is a feed rate. Sustained commercial output OPEN. |
| Purchased soap | Disperse dry soap in oil, moving neutralisation and soap drying upstream. Comparable demonstration and scale OPEN. |

Select the **open kettle** because [B] connects identified feeds to a timed thermal cycle and a measured consistency. Commercial deployment at the target grade remains unverified. The tonne below is a normalisation basis, independent of vessel size.

## Boundary and sequence

Functional unit (ASSUMED) is 1,000 kg of accepted bulk grease at the deaerated holding tank discharge. Start at receipt of mineral oil, 12-hydroxystearic acid, lithium hydroxide monohydrate, water and a purchased additive blend. Include reaction, finishing and transfer. Filling into containers follows release and is outside, along with packaging materials and upstream feed manufacture.

- In [B], dissolve the hydrate in water near 41 °C, then charge acid and part of the oil. Stir through saponification and water evaporation while heating to about 149 °C. Separate reaction and drying endpoints are OPEN.
- Hold near 163 °C while gradually blending in the balance of the oil. Allow roughly 5–6 h for the preceding ramp and 2–3 h for the hold (ASSUMED windows around the partly legible fractional hours in [B], pending scan verification).
- Cool to about 93 °C over 40 min and incorporate inhibitors below that temperature, then colloid mill [B]. Temperatures above are calculated from the Fahrenheit readings in Example I. Confirm the selected extreme-pressure and antiwear package's temperature limits separately.
- ASSUMED downstream sequence is vacuum deaeration, sampling for penetration and transfer to bulk storage. Addition, milling, deaeration and filling durations and remaining temperatures are OPEN. Trial the oil split and milling intensity before claiming grade compliance.

## Calculated mass balance

For free acid the saponification step is neutralisation [B].

`C18H36O3 + LiOH → C18H35LiO3 + H2O`

ASSUMED rounded atomic masses in g/mol are C 12.011, H 1.008, O 15.999 and Li 6.94. Calculated demand is 23.947 / 300.483 = 0.0797 kg dry LiOH per kg pure acid, or 0.1396 kg monohydrate. Each mole of hydrate also introduces a mole of water.

ASSUMED screening batch per functional unit, all masses in kg, with complete conversion, pure feeds, full drying and no oil volatilisation. Set gross soap to 100, additives to 20, oil to 885 and added water to 50. Allow 5 of homogeneous transfer residue. This trial composition does not predict penetration.

| Inlet | kg | Basis |
| --- | ---: | --- |
| Mineral oil | 885 | ASSUMED |
| Acid | 98.06 | Calculated from 100 kg soap at 306.415 g/mol |
| LiOH monohydrate | 13.70 | Calculated as 7.82 dry equivalent plus 5.88 hydrate water |
| Process water | 50 | ASSUMED |
| Additive blend | 20 | ASSUMED |

Calculated closure at displayed precision is **1,066.76 kg in** and **1,000 product + 5 residue + 61.76 vapour = 1,066.76 kg out**. Vapour comprises 50 added, 5.88 hydrate and 5.88 reaction water. Verify acid value, alkali assay, residual moisture and free alkalinity before revising the charge.

## Utility screen and releases

ASSUMED lumped model per tonne, with all dry material treated as heated from 25 to 163 °C and cooled to 40 °C. Use heat capacities of 2.0 and 4.2 kJ/(kg K) for grease and water, respectively, and evaporation at 100 °C with latent heat 2,260 kJ/kg. Calculated duties are:

- Heating = (1,005 × 2 × 138 + 61.76 × (4.2 × 75 + 2,260)) / 1,000 ≈ **436 MJ**.
- Product cooling = 1,005 × 2 × 123 / 1,000 ≈ **247 MJ** removed, excluding vent condensation.
- Milling = **10 kWh** electricity for one pass at ASSUMED 10 kW absorbed and 1 t/h net throughput.

These estimates omit reaction heat, vessel cycling, heat loss, agitation and vacuum power. Late oil addition and measured mill load could change both duties.

Screen for corrosive alkali exposure [E], hot oil burns, foaming during steam release, oil mist ignition and mill pinch points. Review vent capacity and guarding. Check condensate for entrained oil and alkali, quantify uncondensed mist and segregate oily washings and rejected grease for recovery or disposal. Cleaning inputs, wastewater loads and air emissions remain OPEN outside the ideal batch calculation.

## Library interfaces and priority

- [lube-base-oils-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/lube-base-oils-1) supplies a candidate Group II oil stream. Verify blend viscosity and thickener compatibility before linking.
- [lubricants-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/lubricants-1) ([#1071](https://github.com/ChemE-as-Code/process-library/issues/1071)) makes finished hydraulic oil and excludes greases. Share upstream oil supply only.
- [Brief #1659](1659-dialkyl-dithiophosphates.md) covers a possible zinc antiwear component. Its presence in the benchmark is unconfirmed. No matching library producer was identified for the complete package, 12-hydroxystearic acid or hydrate.
- [Open inorganic inventory](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/inorganics-gases-fertilisers.yaml#L939) offers `lithium-hydroxide-by-its-lithium` on an anhydrous basis. Apply only to the 7.82 kg equivalent. This lithium-content proxy omits downstream conversion and hydrate preparation.

Keep **P3** pending a named industrial run with grade tests, a reproducible formulation and measured cycle, yield and utility data.

## Source register

- A. [Verila Lithium HD](https://www.verila-bg.com/uploads/media/PDS%20Verila%20Lithium%20HD%20-%20NEW.pdf), supplier product sheet, opening description and worked penetration row, HD 2 column.
- B. [US3015624A](https://patents.google.com/patent/US3015624A/en), Example I, open kettle charge through milling and penetration test.
- C. [STLE, Grease manufacturing](https://www.stle.org/images/pdf/STLE_ORG/BOK/LS/Grease/Grease%20manufacturing%20-Chemistries%20and%20processes.pdf#page=5), contactor discussion by Figure 4.
- D. [US4392967A](https://patents.google.com/patent/US4392967A/en), Example 1, barrel 1 feed.
- E. [ILO/WHO ICSC 0914](https://www.ilo.org/dyn/icsc/showcard.display?p_card_id=0914&p_lang=en&p_version=2), acute hazards.
- [ABB grease plant brochure](https://library.e.abb.com/public/a05d9392e9894cb79c09bcb09aa907a1/2_FRABB_PA_GreaseManufacturingPlant_EN032018_Optimized.pdf#page=2), supplier information linked in the issue. No deployment or performance credit taken.
