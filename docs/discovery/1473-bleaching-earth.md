# Acid-activated bleaching earth (#1473)

P3 discovery brief for review under #306 and #174. `bleaching-earth` remains a candidate. Calculation maturity and review are unassessed. The decision proposed here is to study washed, sulfuric-acid-activated calcium bentonite for bleaching alkali-refined soybean oil. The oil defines the performance test. Production ends at sized bulk powder.

## Coverage and handoffs

A search of `coverage.yaml` and the process directories found no dedicated activation route. The mined-mineral proxy in [open coverage](../open-coverage.md) covers upstream bentonite. Neither epoxidized soybean oil nor lube base oil production supplies this adsorbent. The issue boundaries below follow the [#1473 description](https://github.com/ChemE-as-Code/process-library/issues/1473), with live tracker status unverified.

- #780 supplies dried crude calcium bentonite. Mining, beneficiation and sale of dry-milled grades stay upstream. Natural fuller's earth bypasses activation.
- #1287 covers chemical bleaching agents. Here the product adsorbs impurities and is filtered out by the customer.
- #977 and future refining entries own earth dosing, oil losses and spent earth, including the waste mentioned in a10_173 and a09_055. Mineral and lubricating oil applications need separate qualification.
- Acid leaching followed by calcination for cracking catalyst service needs a different finishing train and activity test. Exclude it and catalyst regeneration.

## Evidence and transfer limits

Public HTML sections read for this brief. Use cited facts and independent calculations only. No rights to republish source material or clearance to practise patents are assumed.

1. [Clay Minerals 56(2), 148–155 (2021), DOI 10.1180/clm.2021.28](https://doi.org/10.1180/clm.2021.28), abstract, materials, activation experiments and analytical procedures. Çamlıdere calcium bentonite provides a feed and soybean-oil test comparator. The authors heat a mud by their dry method, then redisperse, centrifuge and wash. Their results cannot set a wet reactor recipe.
2. [EP0398636B1](https://patents.google.com/patent/EP0398636B1/en), background, description of conventional processing around Fig. 1, spray treatment and Example 3. Supports wet sequencing, partial liquor reuse and precipitation. Example 3 tests 24 wt% volatile-free clay in slurry at 99 °C for 3 h with 5% or 10% reported acid dosage on a low-acid-demand attapulgite/bentonite clay. Both patents report much higher acid demand for ordinary bentonite. Exclude both Example 3 doses from the calcium bentonite base case. Ignition loss includes more than free water.
3. [Molecules 28(13), 5177 (2023), DOI 10.3390/molecules28135177](https://doi.org/10.3390/molecules28135177), §5.4.3. Secondary evidence for acid alternatives and finished moisture. No dryer duty or plant guarantee.
4. [Ullmann's Clays, pub2, DOI 10.1002/14356007.a07_109.pub2](https://doi.org/10.1002/14356007.a07_109.pub2), §4.2 p. 223, §5.2 p. 230 and §6 p. 232. Reading reported in #1473 only. Route and application pointer, no numerical inputs or reproduced material.

## Basis and grade

ASSUMED reporting unit is 1,000 kg of as-shipped powder at the plant gate. Site, throughput and operating hours remain open. Turkey is the origin of the study sample only. Use the 10–15% moisture range from source 3 as a screening range, ASSUMED wet basis. This gives 850–900 kg dry product and 100–150 kg water per shipment unit.

Source 1 used feed passing 74 µm dried at 105 °C for 4 h, with 14.8 wt% Al₂O₃ and 2.2 wt% CaO on that basis. These are oxide equivalents. Obtain actual crude moisture, size, grit, carbonate, mineralogy, exchange capacity and metal assay before selecting the design dose.

For comparison only, source 1 used 98 wt% H₂SO₄ stock and 30 mL prepared solution per 20 g dried feed (1.5 L/kg). At its preferred 100 °C and 2 h, acid fraction 0.35 excludes water. Thus per kg dried clay the charge is 0.35/(1 − 0.35) = 0.538 kg pure acid or 0.549 kg stock, equivalent to about 359 g pure acid/L prepared solution. Stock strength, solution concentration and dosage have different denominators.

The backgrounds of source 2 and the related [US5008226A](https://patents.google.com/patent/US5008226A/en) report conventional wet activation doses per 100 g dry calcium bentonite. Earlier patents typically used more than 40–50 g of 96 wt% H₂SO₄, and the highest-quality commercial earths required 70–90 g. Source 2 defines dosage as pure acid mass divided by volatile-free clay mass. Multiplying 0.70–0.90 by 0.96 gives 0.672–0.864 kg pure H₂SO₄/kg dry clay (about 0.67–0.86). Both patents print 67.2–87.4%, but 0.90 × 0.96 gives 86.4% at the upper end.

Use the calculated commercial range for wet-route screening. It exceeds source 1's 0.538 kg/kg, though the activation methods and clay drying bases differ. Purchased strength, dilution and final design dose remain open.

Screen against source 1's powder passing 74 µm and bleaching power 0.60 at 2 wt% earth in the oil suspension using the same assay. Compare on matched moisture and oil lots. Its pH 3.0 at 2 wt% in water is a comparator. Set release limits for residual acid, soluble salts, trace metals, filtration rate, colour improvement and oil retention with a buyer before claiming edible-oil suitability.

## Wet train and alternatives

- Disperse dried feed in process water, remove grit and measure clay carryover. Meter diluted purchased acid to an agitated heated slurry leach. ASSUMED near atmospheric pressure for screening. Obtain boiling behaviour, solids loading, residence distribution and extraction curves. Source 2 describes near-boiling conventional treatment for 5–5.5 h.
- Press-filter and displacement-wash the cake. Track mother liquor and washes separately. Source 1 checked for sulfate in the final wash. Correlate conductivity and titratable acidity with product tests before setting water demand. ASSUMED once-through water until salt buildup and recycle effects are measured.
- Break up cake, flash dry, collect fines, grind and classify. Return oversize to grinding. Measure dust losses and moisture after cooling. Reusable operations to evaluate are the stirred leach, washable filter press and flash dryer. Check steam for heating, cooling water for dilution and neutralisation, dryer fuel or hot air, and electricity for agitation, pumping, pressing, fans and milling.
- Route acidic sulfate filtrate and washes to equalisation and lime neutralisation, clarification and sludge dewatering. Test liquor for remaining dissolved salts and metals before discharge or reuse. Characterise hydroxide and possible gypsum sludge, grit and rejected fines for permitted disposal. No coproduct credit. Assess acid mist capture, dilution heat, corrosion plus abrasion, and respirable dust control before materials selection.
- Direct strong-acid blending before grinding and drying reduces slurry handling but leaves a residual acidity and salt question if washing is omitted. Source 2 instead sprays already ground material. The related US5008226A, Examples 1–2 (public HTML sections read, same reuse limits), compares three clays and uses 10–25 wt% sulfuric solution for spraying the selected powder. Treat this as overlapping evidence. Neither sequence establishes equal performance on this feed. HCl would require a separate chloride balance, vent and corrosion review.

## Balance needed before scale-up

Proton exchange releases Ca²⁺ and partial lattice dissolution releases Al, Mg and Fe. For bookkeeping, Al₂O₃ + 6 H⁺ → 2 Al³⁺ + 3 H₂O and MgO + 2 H⁺ → Mg²⁺ + H₂O represent oxide equivalents. Carbonates may consume acid and evolve CO₂. Ca(OH)₂ + H₂SO₄ → CaSO₄ + 2 H₂O accounts only for free acid. Include metal precipitation and gypsum hydration separately. No catalyst. Measure element-specific extraction and fines losses per pass and overall. Start with solid mineral fractions and an aqueous electrolyte model validated for sulfate speciation and precipitation. Kinetics and vapour losses remain unresolved.

Let m be shipment moisture and c press-cake moisture, both wet fractions. Dry product D = 1000(1 − m) kg. For overall dry yield Y, dry crude required is D/Y and delivered crude at moisture f is D/[Y(1 − f)].

The backgrounds of source 2 and US5008226A report typical yields of 75–85 wt% for conventional wet acid activation of calcium bentonite. This secondary patent evidence leaves the exact yield basis undefined and provides no plant guarantee. For screening, assume Y = 0.75–0.85 on a dry-to-dry basis. With D = 850–900 kg, D/Y ranges from 850/0.85 to 900/0.75, or about 1,000–1,200 kg dry crude per 1,000 kg shipped. Measure overall yield on the selected feed. Residual oxide percentages alone cannot determine it.

ASSUMED negligible dryer solids loss for screening gives evaporation D[c/(1 − c) − m/(1 − m)] kg per shipment unit. Multiply by measured energy per kg evaporated on the same dryer boundary. Cake moisture, exhaust losses, specific heat input and power remain unknown. Laboratory oven time cannot supply flash dryer consumption.

**Next deliverable** after review is a wet-route block flow diagram with a stream register. Require a matched-feed trial closing dry solids, water, sulfate and metals across leaching, washing and neutralisation plus cake drying data before a balanced PFD or inventory. No plant approval or 3D progression.
