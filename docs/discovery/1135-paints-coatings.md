---
stage: design-brief/v1
issue: 1135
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
    document: 1135-paints-coatings.md
    issue: 1135
    author: claude
  sha256: 7ef8fbb3de2751b7d5e0de2cf852594480ab3fa2374d9ef0479fbc1b07bdf878
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Boundary sets 1,000 kg of filled paint as the functional unit and 10 t batches (ASSUMED);
          a 13,000 t/a dedicated unit, the size of one Genlis unit, would need 1,300 batches a year.
      feeds:
        state: present
        evidence: 'Batch recipe per tonne of paint: 234.3 kg TiO2, 128.0 extender, 355.3 acrylic emulsion,
          225.1 water, and smaller amounts of thickeners, coalescent, dispersants and others; 1,020.4
          kg charged with 2% loss.'
      product_grade_state:
        state: present
        evidence: 'Grade table: white acrylic wall paint, 55 wt% nonvolatile, 1.376 kg/L, 39% pigment
          volume concentration, 98 KU, in 10 L cans. Gloss and scrub resistance are OPEN; interior use
          is ASSUMED.'
      route:
        state: present
        evidence: Route choice selects waterborne emulsion paint made by disc dispersion and let-down;
          solventborne alkyd is a variant and powder coating is out of scope.
      boundary:
        state: present
        evidence: 'Boundary table: weighing, dispersion, let-down, adjustment, filtration, filling and
          same-white washing inside; binder, pigment, additive and can making, tinting, colour changes
          and use outside.'
      assumptions:
        state: present
        evidence: 'ASSUMED: batch and can size, 2% total loss, component densities, power number 0.4,
          20 m/s rim speed, step times, and one 1973 plant''s wash water for a white-after-white wash.'
      comparison:
        state: present
        evidence: 'Site electricity is compared across audited plants: 63 kWh/t proposed against 79, 168
          and 37, with a fifth at 5.8 set aside and an older census average of 330 kWh/m³.'
      target:
        state: present
        evidence: 'Next bounded deliverable: a Tier 0/1 process.yaml and DESIGN.md for the white wall
          paint, the artists'' white as a named variant and points 1, 3 and 4 as sensitivities.'
    consistency:
      confirmed: true
      evidence: 'Recomputed density, batch volume, cans per tonne, nonvolatile and pigment volume shares,
        VOC of 20.4 and 48.7 g/L, disperser geometry, 75 kW and 4.8 kWh/t, temperature rise, the audit
        intensities, wash-water and paint-loss rows, permit arithmetic and the 1,088.1 kg balance. The
        volume check gives 99.6 US gal with one average thickener density against 99.8 printed; that difference
        is small. The items agree with each other and with the #854 and #742 briefs.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [7] output, power and gas of all five audit records; [8] process steps, the
        three 1973 plant tables and the remarks on water saving and spoilage; [10] batch sizes; [12] the
        VOC formula and the 50 and 100 g/L limits; [13] both emission factors; [15] the census energy
        figure. Not read: [1], the recipe and grade, [11] batch timing and [14] disperser geometry (HTTP
        429); [2] to [6] and [16], the French plants and the Montataire water audit, whose host showed
        only a notice that it is closed from 31 December 2026 to 4 January 2027; [9], the EU VOC limits
        (robots.txt excludes the page).'
    open:
    - 'Sources still to be read: [1] carries the whole recipe and most of the grade, [11] the batch timing
      and [14] the tank ratios and rim speeds (all HTTP 429, host rate limit); [2] to [6] and [16] the
      named plants, their tonnages and the water audit (host closed for the holidays until 4 January 2027);
      [9] the EU VOC limits (robots.txt excludes the page). Needed: a reading of each cited passage, [1]
      first, and the French files once their host has reopened.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - A measured power number or metered batch for the disperser, and the real paint loss; the brief holds
      back only the sized plant for these.
    - Identity of extender, coalescent and biocides, and the gloss that sets the VOC limit.
    - Can mass, filling speed, cycle time, tank vapours and dust after the filter.
---
# Paints and coatings: white waterborne acrylic wall paint

**Unreviewed discovery brief for [#1135](https://github.com/ChemE-as-Code/process-library/issues/1135) (Paints and coatings formulation, P3) under trackers [#174](https://github.com/ChemE-as-Code/process-library/issues/174) and [#306](https://github.com/ChemE-as-Code/process-library/issues/306).** Candidate ID: **not committed**. Calculation maturity and review are **not assessed**.

**Reference case proposed: white decorative wall paint on an acrylic emulsion, 55 wt% nonvolatile, made in batches of 10 t from bought-in pigment and bought-in emulsion, and filled into 10 L cans.** Nothing reacts. The steps are weighing, dispersing, letting down, adjusting, filtering and filling.

Numbers in brackets point to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated* marks our own arithmetic, and **OPEN** marks missing data.

What the evidence supports:

- **Recipe: good.** A US patent gives a complete standard white by weight per 100 US gal [1]. Its volume adds up to within 0.3% (*calculated*, with assumed densities).
- **Scale: good.** French permit files name plants that make mainly waterborne paint, with tonnages [2–6].
- **Site energy: usable.** US audits of three latex-paint plants and one house-paint plant give 37–168 kWh/t (*calculated*) [7]. A fifth record is far lower and is set aside.
- **Dispersion energy: an estimate only.** No open source with a measured value for wall paint was found. The figure here rests on an **ASSUMED** power number.
- **Wash water and paint loss: old or indirect.** They come from 1973 plant measurements [8] and one plant's 2023 water audit [4].

## Route choice

| Route | Evidence | Decision |
| --- | --- | --- |
| **Waterborne emulsion paint** | Genlis makes only waterborne paint, and its order forbids solventborne production on site [2, p. 6]. Wormhout makes essentially waterborne paint [3, p. 2]. Montataire makes waterborne paint for consumers and the building trade [4, p. 2] | **Selected**: an open recipe, named plants and a plant water balance |
| Solventborne alkyd paint | At Mérignac, solventborne paint is 13% of output [6, p. 14]. The EU limit for matt interior wall paint has been 30 g/L since 2010, the same for solventborne as for waterborne [9, Annex II A]. The binder solution in [#742](742-alkyd-resins.md) is 60 wt% resin, so 1 kg of resin brings 0.67 kg of white spirit (*calculated*) | Rejected as reference. Variant for trim and metal paint; needs solvent vapour control and explosion protection |
| Powder coating | Tracked separately in [#1398](https://github.com/ChemE-as-Code/process-library/issues/1398). Dry blending, melt extrusion, milling and sieving replace the dispersion tank, and the film needs a cure oven, so it does not serve as wall paint (our judgement, not sourced here) | Out of scope: no shared unit beyond weighing and packing |

Curing by ultraviolet light or electron beam belongs to the use of a coating, not to making it, and stays outside this brief.

## Grade

| Property | Reference case | Basis |
| --- | --- | --- |
| Product | Standard white acrylic architectural paint | Example 2 of [1]. The patent does not say whether it is an interior or exterior paint; use as an interior wall paint is **ASSUMED** |
| Density | 1.376 kg/L | *Calculated*: 1,148.17 lb per 100 US gal |
| Nonvolatile content | 55 wt% | *Calculated* from stated solids; biocides and defoamer are left out because their solids are not given. Counting them as solid gives 56 wt% |
| Pigment volume concentration (PVC) | 39% | *Calculated* with **ASSUMED** densities (below) |
| Viscosity | 98 KU (Krebs units) | [1, col. 10 l. 25] |
| Volatile organic compounds (VOC) | At most 20.4 g/L from the coalescent | *Calculated*, see [VOC content](#voc-content) |
| Hiding | Dry contrast ratio 0.972–0.975 | [1, col. 11, Table 1] |
| Gloss, scrub resistance, fineness of grind | — | **OPEN**. The gloss decides which VOC limit applies |

Cheaper ceiling paints usually hold more extender and less binder (our judgement, not sourced here). The footprint of this recipe should therefore not stand for all wall paint.

**Variant recipe.** Example 6 of the same patent is a second standard white with a vinyl acrylic emulsion instead of the acrylic one [1, col. 12 l. 10–44]. Its items add up to 1,101.5 lb per 100 US gal (*calculated*), while the patent later gives 1,106 lb; the 0.4% gap is not explained. It can test how the binder type changes the result.

## Boundary

| Item | Reference case |
| --- | --- |
| Functional unit | 1,000 kg of paint, net, filled in 10 L cans at the plant gate |
| Mode | Batch on a dedicated white train, 10 t filled per batch (7,270 L, *calculated*) |
| Feeds, bought in | Finished (surface-treated) TiO2 pigment, mineral extender, acrylic emulsion (50% solids), water, dispersants, cellulosic and associative thickeners, coalescent, surfactants, defoamer, biocides, ammonia solution; empty cans, lids and pallets |
| **Inside** | Weighing and dust collection; dispersion; let-down; adjustment; filtration; filling; washing between batches of the same white |
| **Outside** | Making of binder, pigment, extender, solvent and additives; **can making**; tinting in the shop; colour changes; application, drying and disposal |
| Outlets | Filled cans; waste paint and filter residue; wash water; collected dust; vapour from open tanks |

**Batch size.** The US EPA reports 200–3,000 US gal batches in larger paint plants and 10,000 gal runs for stock items [10, p. 2-14]. With losses, a 10 t batch is a charge of 7,417 L, or about 1,960 US gal (*calculated*). The choice of 10 t inside that range is **ASSUMED**.

**Can size.** 10 L is **ASSUMED**. It needs 72.7 cans per tonne (*calculated*, 1,000 / 1.3758 / 10). Can mass and material are **OPEN**; an inventory must state them or say that they are missing.

**Dedicated train.** [ADR 0035](../adr/0035-batch-processes-on-a-dedicated-train.md) keeps changeovers between products out of a batch folder. Real plants make many colours, so their washing includes colour changes. Water and waste of the dedicated case should be lower for that reason.

## Named plants

| Plant | What the public file states |
| --- | --- |
| PPG Architectural, Genlis (France) | Average output of three units, all waterborne paint: 17,000, 13,000 and 3,000 t/a. The 13,000 t/a unit has nine 30 m³ tanks for aqueous dispersions [2, p. 6]. Order of 2010 |
| Cromology, Wormhout (France) | Capacity 45,000 t/a, essentially waterborne [3, p. 2]. Inspection of 2025 |
| AkzoNobel Decorative Paints, Montataire (France) | Waterborne paint; water use split by purpose [4, pp. 2 and 7]. The files read give no tonnage (**OPEN**) |
| PPG AC France, Moreuil (France) | Makes and packs waterborne paint; uses 15 t/d of TiO2 and other pigments; returns its treated wastewater to production and no longer discharges it to the town sewer [5, pp. 2–3]. Order of 2013 |

A dedicated 13,000 t/a unit, the size of the second Genlis unit, would need 1,300 batches of 10 t a year (*calculated*). Operating hours and the number of parallel lines are **OPEN**.

## Process chain

| Step | What happens | Data |
| --- | --- | --- |
| 1. Grind | Water, biocide, part of the cellulosic thickener, dispersants, TiO2, extender and part of the defoamer go into a high-speed disperser with a toothed disc | 53.5% of the batch mass is in this step (*calculated* from [1]). EPA describes the same machine for waterborne paint and says that pigments normally arrive fine enough [8, p. 19] |
| 2. Let down | Coalescent, surfactants, emulsion, associative thickeners, the rest of the thickener and defoamer, ammonia, biocide and water are stirred in at low shear | In larger plants this happens in a separate tank [8, p. 19] |
| 3. Adjust | Viscosity and colour are checked and corrected | Number of corrections and laboratory time **OPEN** |
| 4. Filter and fill | Paint is filtered, filled and labelled [8, p. 20] | Filter mesh, line speed and overfill **OPEN** |
| 5. Wash | Tanks and lines are rinsed; water is reused, treated or sent out [8, p. 20] | See [Wash water](#wash-water-and-lost-paint) |

**Timing.** A disc disperser made 300 US gal of a white alkyd enamel in one hour: 15 min adding 1,000 lb of TiO2, 30 min at high speed, 15 min of let-down [11, col. 4 l. 3–17]. That is a solventborne paint and a batch about one sixth of ours, so the times are **ASSUMED** to carry over. Charging a 10 t batch will probably take longer. Filling, testing and washing are not in that hour, so the full cycle time is **OPEN**.

## Batch recipe

The patent lists every item in pounds per 100 US gal [1, col. 9 l. 53 to col. 10 l. 24]. It is regrouped here by function. The total, 1,148.17 lb, matches the 1,148 lb that the patent itself states [1, col. 10 l. 60–61].

| Function | wt% | kg per t of paint | kg charged per 10 t batch, 2% loss | Source |
| --- | ---: | ---: | ---: | --- |
| TiO2 pigment | 23.43 | 234.3 | 2,390.7 | [1] |
| Extender (minerals not named) | 12.80 | 128.0 | 1,306.4 | [1] |
| Acrylic emulsion, 50% solids | 35.53 | 355.3 | 3,626.0 | [1] |
| Water added | 22.51 | 225.1 | 2,297.1 | [1] |
| Thickeners, as supplied | 1.58 | 15.8 | 160.9 | [1] |
| Coalescent | 1.48 | 14.8 | 151.1 | [1] |
| Dispersants, 25% and 42% solutions | 1.03 | 10.3 | 104.9 | [1] |
| Defoamer | 0.78 | 7.8 | 79.1 | [1] |
| Surfactants | 0.48 | 4.8 | 48.9 | [1] |
| Biocides | 0.30 | 3.0 | 31.1 | [1] |
| Ammonia solution, 28% | 0.08 | 0.8 | 8.0 | [1] |
| **Total** | **100.00** | **1,000.0** | **10,204.1** | *Calculated*; the rounded batch entries add up to 10,204.2 |

The total loss of 2% of the charge is **ASSUMED**. The emulsion brings 177.7 kg of polymer and, taking its other half as water, 177.7 kg of water per tonne of paint (*calculated*).

**Volume check** (*calculated*). With **ASSUMED** densities in kg/L (TiO2 4.1, extender 2.7, emulsion 1.05, coalescent 0.95, dispersants 1.1, associative thickeners 1.03, cellulosic thickener 1.3, surfactants 1.05, defoamer and ammonia solution 0.9, biocides and water 1.0) the items fill 99.8 US gal. The patent says 100. This is a real check, because the patent gives the weights and the volume separately; it is limited by the assumed densities. With dry binder at 1.1 kg/L (**ASSUMED**) the PVC is 65.6 + 54.4 = 120.0 volume parts of pigment and extender against 185.5 of binder, so 39%.

**Limits of the recipe.** The extender package, coalescent, biocides, dispersants, surfactants and defoamer are coded names in the patent, so their chemistry is **OPEN**. TiO2 is the trade grade Tronox CR-826.

### VOC content

- The coalescent is 17 lb per 100 US gal, which is **20.4 g/L** of paint (*calculated*).
- **EU:** the limit for matt interior wall and ceiling paint is 30 g/L of ready-to-use paint, and 100 g/L for glossy ones [9, Annex II A]. Only compounds boiling at or below 250 °C count [9, Art. 2(5)]. If the coalescent boils above that, it does not count; its identity is **OPEN**. Even if all of it counts, the paint is under 30 g/L.
- **California:** the model rule allows 50 g/L for flat and 100 g/L for nonflat coatings, with the water volume left out of the denominator [12, Table 1 and § 4.66]. Total water is 485 lb, or 58.2 US gal, per 100 US gal of paint, so the result is 20.4 / (1 − 0.582) = **48.7 g/L** (*calculated*).
- Both results leave out any VOC in the other additives, which the patent does not give. The California margin is only 1.3 g/L, so a flat paint could fail once they are known.

VOC emitted in the plant is **OPEN**. The AP-42 factor of 15 kg/t of paint [13, Table 6.4-1] does not separate waterborne paint and would equal the whole coalescent charge here, so it is not used.

## Dispersion power and electricity

**Tank and disc** (*calculated*). The grind charge is 10,204 × 0.5354 = 5,464 kg. Its density from the values above is 1.935 kg/L, so it fills 2.82 m³. A disperser patent recommends a tank diameter of 2.8 and a liquid depth of 2.0 disc diameters *D* [14, col. 5 table]. Volume = (π/4)(2.8 *D*)²(2.0 *D*) = 12.32 *D*³, so *D* = 0.61 m, with a tank 1.71 m wide and 1.22 m of liquid.

**Shaft power** (*calculated*), P = Np ρ N³ D⁵:

- Rim speed 20 m/s, **ASSUMED**. It lies inside the very wide range of 2.5–61 m/s in [14, col. 5 l. 9–12]; that patent's own test ran at 16 m/s [14, col. 6 l. 54–56]. It gives N = 20 / (π × 0.612) = 10.4 per second, or 624 rpm.
- Power number Np = 0.4, **ASSUMED**. No open value for this disc in paint was found.
- P = 0.4 × 1,935 × 10.4³ × 0.612⁵ = **75 kW**.

**Energy** (*calculated*):

| Item | Arithmetic | kWh per batch | kWh/t |
| --- | --- | ---: | ---: |
| Dispersing, 30 min at full speed | 74.8 × 0.5 | 37.4 | 3.7 |
| Charging powder, 15 min at half speed (**ASSUMED**) | 74.8 / 8 × 0.25 | 2.3 | 0.2 |
| Let-down stirring, 1 kW/m³ for 30 min (both **ASSUMED**) | 7.42 × 0.5 | 3.7 | 0.4 |
| **Shaft energy** | | **43.4** | **4.3** |
| **Motor electricity** at 90% efficiency (**ASSUMED**) | 43.4 / 0.9 | **48.3** | **4.8** |

**Sensitivity of the disperser shaft energy, 4.0 kWh/t** (*calculated*): Np of 0.2 or 0.8 gives 2.0 or 7.9 kWh/t; a rim speed of 16 or 25 m/s gives 2.0 or 7.8 kWh/t. Energy also rises in proportion to the time.

**Two comparisons:**

- *Heat.* With a grind heat capacity of 1.83 kJ/(kg K) (**ASSUMED**), 39.7 kWh warms 5,464 kg by 14 K if no heat is lost. The upper sensitivity cases reach about 28 K and may need a cooled jacket. Montataire did use 9,485 m³ of water in 2023 to cool finished-product tanks [4, p. 7], so cooling cannot be ruled out.
- *A harder pigment.* A 10 hp disperser ran one hour on 465 lb of a phthalocyanine blue and clay colorant [14, col. 6 l. 31–59]. At full motor load that is at most 35 kWh per tonne of grind, or 19 kWh per tonne of our paint (*calculated*). It is a colorant ground to a fine gauge reading, not wall paint.

### Site electricity

The US audit database gives output in thousand US gallons (Tgal) and yearly electricity [7]. The per-tonne values are *calculated* with 3.7854 L per US gal and our density of 1.376 kg/L.

| Record | Product, year | Output, Tgal/a | Electricity, kWh/a | kWh/m³ | kWh/t |
| --- | --- | ---: | ---: | ---: | ---: |
| DL0049 | Latex paints, 2010 | 15,000 | 4,935,386 | 86.9 | 63 |
| DL0170 | Latex paints, 2016 | 12,000 | 4,959,127 | 109.2 | 79 |
| DL0019 | Latex paint, 2008 | 4,627 | 4,060,276 | 231.8 | 168 |
| LE0294 | House paint, 2010 | 24,000 | 4,597,500 | 50.6 | 37 |
| GT0349 | Latex paint, 1988 | 11,500 | 344,959 | 7.9 | 5.8 |

- DL0049 and DL0170 report the same state, sales and staff, so they may be the same site six years apart.
- GT0349 leaves only about 1 kWh/t beyond our dispersion and let-down estimate. Either its output or its electricity may be wrong, or its grinding differs. It is **not used**.
- **Proposed inventory value: 63 kWh/t** (DL0049), range 37–168. Taking one US site as typical is **ASSUMED**.
- On that basis the mixing motors take about 8% of site electricity (*calculated*, 4.8 / 63). The rest would be pumps, dust extraction, compressed air, filling, lighting and climate control, but the records do not split it (**OPEN**).
- Older work derives 1.25 kWh per US gal, or 330 kWh/m³, from the 2002 US census over all paints and coatings [15, p. 4]. That is 1.4 times the highest latex-paint record above (*calculated*). It covers other products too and is not used.

**Heat.** The four records in use burned 2,009–13,217 MMBtu of natural gas a year [7], which is 34–136 MJ/t (*calculated*, 1 MMBtu = 1,055 MJ). The process has no heated step, so this is probably space heating and hot water. That reading is **ASSUMED**.

## Wash water and lost paint

| Source | Water, L per L of paint | L per t (*calculated*) | Solids in the water, kg per 1,000 L of paint | Paint lost (*calculated*) |
| --- | ---: | ---: | ---: | ---: |
| Large latex plant, 1973: 26,500 L/d of paint [8, Table V-7, p. 38] | 0.82 | 598 | 9.32 | 1.2% |
| Small latex plant, 1973: 4,820 L/d [8, Table V-9, p. 40] | 0.093 | 68 | 1.8 | 0.24% |
| Small latex plant, low water use, 1973: 2,840 L/d [8, Table V-8, p. 39] | 0.02 | 15 | 0.63 | 0.08% |

"Paint lost" divides the suspended solids by the 0.759 kg of nonvolatiles in 1 L of our paint. It assumes that all the solids are paint and that those plants made a similar paint. EPA puts tenfold differences between similar plants down to water-saving practice [8, p. 56].

**A present-day plant.** Montataire's 2023 audit splits 52,767 m³ of water into 17,516 m³ as raw material, 15,728 m³ for cleaning, 9,485 m³ for cooling, 4,820 m³ for sanitary use and 5,219 m³ for other uses [4, p. 7]. Cleaning takes 0.90 L per litre of water that goes into product (*calculated*). If its paints held as much added water as our recipe (225 kg/t, **ASSUMED**), cleaning would be about 200 L/t. That includes colour changes.

**A permit ceiling.** Wormhout may take 12,250 m³ of mains water a year [16, p. 7]. At its full 45,000 t/a that is 272 L/t for everything (*calculated*). Our recipe alone needs 230 L/t with losses, so a plant like ours would have about 40 L/t left for washing, cooling and staff. Actual output and water use at Wormhout are **OPEN**.

**Reference values, per 10 t batch:**

- Wash water **680 L** (68 L/t), the middle 1973 plant. Its use for a white-after-white wash is **ASSUMED**; the range is 150–6,000 L.
- Paint in the wash water: 13.1 kg of solids, or 23.7 kg of paint (*calculated* from the same plant).
- Other waste paint (filter residue, heels, filling losses, rejects): 180.4 kg, found by difference from the **ASSUMED** 2% total loss.

**Reuse.** The wash water would cover about 30% of the added water of the next batch (*calculated*, 677 / 2,297), so all of it could go back in by volume. Moreuil returns its treated wastewater to production [5, p. 2]. The limit is microbial spoilage, which made some producers avoid reuse [8, p. 56]. The reference case sends the water to treatment; reuse is a variant.

## Balance per tonne of filled paint

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Raw materials (recipe / 0.98) | 1,020.4 | Paint in cans | 1,000.0 |
| Wash water | 67.7 | Wash water | 67.7 |
| | | Paint carried in the wash water | 2.4 |
| | | Other waste paint | 18.0 |
| **Total** | **1,088.1** | **Total** | **1,088.1** |

All values are *calculated*. **The balance closes by construction**, because the other waste is a difference. Dust and vapour are not shown as separate outlets; until they are known, they sit inside the 2%. Cans come on top: 72.7 per tonne, mass **OPEN**.

| Other flows | Value | Basis |
| --- | --- | --- |
| Electricity | 63 kWh/t | One site record [7]; range 37–168 |
| Natural gas | 81 MJ/t, range 34–136 | *Calculated* from DL0049, 5,998 MMBtu/a [7] |
| Pigment dust before the filter | 2.4 kg/t | *Calculated*: 10 kg per t of pigment [13, Table 6.4-1, rating C] × 0.239 t of TiO2. Extender would add 1.3 kg/t if the factor covers it. Dust to air after the filter is **OPEN** |
| Cooling water | **OPEN** | Used at Montataire [4, p. 7]; need not shown for our batch |

Pigment delivered as a slurry would remove most of the dust and part of the dispersion work. That is a variant, not the reference.

**Hazards: not assessed.** Topics to cover: TiO2 and mineral dust at the bag station, sensitising biocides, ammonia solution, entanglement at the disc, and toxicity of paint and biocides in wash water.

## Overlap check

Checked against `coverage.yaml`, the process folders and the discovery pages. No library process makes a paint.

| Repository item | Relation |
| --- | --- |
| [#854 artists' colours](854-artists-colors.md) | **Decision proposed: one waterborne paint process carries both.** The steps and feeds are the same, and only the recipe, batch size, dispersion time and package differ. The wall paint of this brief is the reference case, because it has the larger documented scale. Artists' titanium white becomes a named variant with its own recipe, 500 kg batch and 40 mL tubes; it gets **no second folder**. Under [ADR 0035](../adr/0035-batch-processes-on-a-dedicated-train.md) the folder's dataset stays that of the wall paint, and the variant is reported beside it, not blended in. Oil colours stay outside: they use a drying oil and roll mills |
| [#742 alkyd resins](742-alkyd-resins.md) | Binder solution for the rejected solventborne route. It feeds that variant, not the reference |
| [#1517 polyurethane dispersions](1517-polyurethane-dispersions.md) | A bought-in waterborne binder for other coatings. That brief leaves pigment grinding and blending to the formulator, so the boundaries meet without overlap. It does not replace the acrylic emulsion in this recipe |
| `titanium-dioxide-1` | Makes raw TiO2 only; the finishing plant is outside it. This paint needs finished pigment, so a direct link would leave out surface treatment, drying and milling |
| `polyacrylic-acid-1` | Makes a sodium polyacrylate dispersant solution with about 37 wt% dry polymer. A possible dispersant supply, but [1] does not name its dispersants and uses 25% and 42% solutions. Convert on dry polymer, and mark the match **ASSUMED** |
| `acrylate-esters-1`, `methyl-methacrylate-1`, `acrylic-acid-1`, `vinyl-acetate-1` | Likely monomers of the emulsion. **Emulsion polymerisation of the binder is missing from the library.** At 355 kg/t it is the largest upstream gap by mass |
| [#721 hydroxyethylcellulose](721-hydroxyethylcellulose.md), [#1702 talc](1702-talc.md) | Possible cellulosic thickener and extender; [1] names neither |
| `ammonia-1`, `demineralised-water-1` | Ammonia, after dilution, and water if mains water is not good enough |
| [#1221](https://github.com/ChemE-as-Code/process-library/issues/1221) printing inks, [#1398](https://github.com/ChemE-as-Code/process-library/issues/1398) powder coatings, [#1172](https://github.com/ChemE-as-Code/process-library/issues/1172) adhesives | Separate products. Inks share the dispersion step but need finer milling; powder coatings share almost nothing |

## Open points

1. **Dispersion power:** a metered batch or a published power number for a toothed disc in a paint grind, to replace Np = 0.4.
2. **Recipe identity:** extender minerals, coalescent and biocides; the gloss, which sets the VOC limit.
3. **Loss:** filter residue, heels, overfill and rejects, to replace the 2%.
4. **Washing:** water and solids for one white-after-white wash, apart from colour changes.
5. **Site electricity by use:** dust extraction, compressed air, filling and building services.
6. **Cans:** mass, material and filling speed.
7. **Emissions:** VOC from tanks and filling; dust after the filter.
8. **Cycle time and hours:** charging a 10 t batch, laboratory release, filling and washing.
9. **Upstream links:** a finished pigment and an acrylic emulsion.

**Next bounded deliverable:** a Tier 0/1 `process.yaml` and DESIGN.md for the white wall paint with the recipe above, the artists' white as a named variant, and points 1, 3 and 4 as stated sensitivities. A sized plant should wait until the dispersion power and the loss have a source.

## Source register

All sources were read on 2026-12-30. Facts are restated in our own form. No text, figure or table is reproduced; the recipe is regrouped and converted.

| # | Source | What was read | Licence and reuse |
| --- | --- | --- | --- |
| 1 | G. Dandreaux and others, Columbia Insurance Company, [US 9,453,133 B2, *Additives for improved hiding and paint compositions containing same*](https://patents.google.com/patent/US9453133B2/en), 2016 | Example 2 (col. 9 l. 53 to col. 10 l. 25), its total (col. 10 l. 60–61), hiding (col. 11, Table 1), Example 6 (col. 12 l. 10–44). Columns read on the page scan | US patent † |
| 2 | Prefecture of Côte-d'Or, [authorisation order of 11 August 2010 for PPG Architectural, Genlis](https://www.georisques.gouv.fr/webappReport/ws/installations/document/4166f233d79b4caa9dfa624c40e0cc42) | Article 1.2.3, p. 6 of 38 (scan) | Licence Ouverte ‡ |
| 3 | DREAL Hauts-de-France, [report on the inspection of 25 April 2025 at Cromology, Wormhout](https://www.georisques.gouv.fr/webappReport/ws/installations/inspection/uvXqPWegeVnDDrTk1A8535GrTi2fbHDI) | Context, p. 2 | Licence Ouverte ‡ |
| 4 | DREAL Hauts-de-France, [report on the inspection of 13 February 2025 at AkzoNobel Decorative Paints, Montataire](https://www.georisques.gouv.fr/webappReport/ws/installations/inspection/YuWKznmHeerqjx1axbbJQRPf9zcEIPbK) | Activity, p. 2; water audit for 2023, p. 7 | Licence Ouverte ‡. The audit was made by a contractor and is quoted in the state report |
| 5 | Prefecture of the Somme, [order of 16 December 2013 for PPG AC France, Moreuil](https://www.georisques.gouv.fr/webappReport/ws/installations/document/8ad03a1943330d4f01433311d2490005) | Recitals and Article 1.1.1, p. 2; pigment use, Article 1.2.1, p. 3 (scan) | Licence Ouverte ‡ |
| 6 | DREAL Nouvelle-Aquitaine, [report on the inspection of 8 October 2026 at Unikalo, Mérignac](https://www.georisques.gouv.fr/webappReport/ws/installations/inspection/EGFr5Y3TZjC75sgCnsn4q61a48ItuZ1R) | Solventborne share, p. 14 | Licence Ouverte ‡ |
| 7 | J. Smegal and M. Muller, US DOE Office of Energy Efficiency and Renewable Energy, [Industrial Assessment Centers database](https://data.openei.org/submissions/281), [file of 29 December 2026](https://itac.university/storage/ITAC_Database.zip) | Records [DL0049](https://itac.university/assessment/DL0049), [DL0170](https://itac.university/assessment/DL0170), [DL0019](https://itac.university/assessment/DL0019), [LE0294](https://itac.university/assessment/LE0294), [GT0349](https://itac.university/assessment/GT0349). The output unit is stated on the record pages | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), stated in the OpenEI record. Changes: units converted and divided by output |
| 8 | US EPA, [*Development Document … Paint Formulating and the Ink Formulating Point Source Categories*](https://19january2021snapshot.epa.gov/sites/static/files/2020-02/documents/paint-formulating_ink-formulating_dd_1975.pdf), EPA 440/1-75/050-a, July 1975 | Process, printed pp. 19–20; Tables V-7 to V-9, pp. 38–40; water saving, p. 56 | US government report issued by the agency. Facts only |
| 9 | [Directive 2004/42/EC](https://www.legislation.gov.uk/eudr/2004/42/data.html), in the version kept by legislation.gov.uk | Article 2 definitions; Annex I 1.1; Annex II A | EU legal text, reuse under [Decision 2011/833/EU](https://eur-lex.europa.eu/eli/dec/2011/833/oj) |
| 10 | US EPA, [*Control of VOC Emissions from Ink and Paint Manufacturing Processes*](https://www3.epa.gov/airquality/ctg_act/199204_voc_epa453_3-92-013_ink_paint_manufacture.pdf), EPA-450/3-92-013, April 1992 | Batch sizes, p. 2-14 | US government report issued by the agency. Facts only |
| 11 | [US 3,100,628, *Dispersing apparatus*](https://patents.google.com/patent/US3100628A/en), 1963 | Example 1, col. 4 l. 3–17, on the page scan | US patent † |
| 12 | California Air Resources Board, [*Suggested Control Measure for Architectural Coatings*](https://ww2.arb.ca.gov/sites/default/files/2020-10/2007%20SCM.pdf), 2007, file dated 1 February 2008 | VOC definition, § 4.66; Table 1 | State regulatory text; no open licence found. Limits cited as facts. It is a model rule: districts set their own |
| 13 | US EPA, [AP-42, section 6.4, *Paint and Varnish*](https://gaftp.epa.gov/ap42/ch06/s04/final/c06s04_1995.pdf), 1983, reformatted 1995 | Table 6.4-1 | US government publication. Facts only |
| 14 | [US 4,630,932, *Dispersing apparatus with wire wheel impeller*](https://patents.google.com/patent/US4630932A/en), 1986 | Rim speeds and geometry, col. 5 l. 9–24; example, col. 6 l. 31–59, on the page scan | US patent †. The geometry table is adapted there from a pigment maker's booklet; only the two ratios are used |
| 15 | NIST, [BEES documentation, *Generic Latex Paint Products*](https://ws680.nist.gov/Bees/ProductListFiles/Generic%20Latex%20Paint%20Products.pdf), PDF dated 2010 | Census-average energy, p. 4, as already registered in the [#854 brief](854-artists-colors.md) | US government publication; foreign rights may apply |
| 16 | Prefecture of Nord, [supplementary order of 13 February 2025 for Cromology, Wormhout](https://www.georisques.gouv.fr/webappReport/ws/installations/document/MGOwTEZmjsoV9SpRwO10eQaJZeHji6cy) | Article 3, water limit, p. 7 (scan) | Licence Ouverte ‡ |

† The [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) say that patent text is typically not under copyright, apart from marked exceptions. Freedom to operate was not checked.

‡ Published by the French state on Géorisques, whose [legal notice](https://www.georisques.gouv.fr/mentions-legales) applies the Licence Ouverte to the data it offers for download.

**Not used for values:** the Ullmann article on radiation chemistry and the HiQLCD listing named in the issue served only as pointers. No licensed database value is used.
