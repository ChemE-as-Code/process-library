---
stage: design-brief/v1
issue: 1214
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: polymers
family_note: ''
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
# Sodium polyaspartate (from maleic anhydride and ammonia, via polysuccinimide)

[Issue #1214](https://github.com/ChemE-as-Code/process-library/issues/1214) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
**Unreviewed discovery brief · P3** · no process ID reserved · calculation maturity *not assessed*

Numbers in parentheses point to the [source register](#source-register). A figure is either cited,
*calculated* from cited figures, **ASSUMED** (our choice) or **OPEN** (not available to us).

## Answer

- **Gate product:** sodium polyaspartate, the water-soluble salt. Polysuccinimide is the intermediate and stays inside
  the boundary.
- **Solids basis:** 1 t of **dry solids**, delivered as 2,500 kg of 40 wt% aqueous solution. At least 950 kg of those
  solids are the polymer salt itself.
- **Route:** maleic anhydride and aqueous ammonia, heated to polysuccinimide in a kneading reactor, then opened with
  caustic soda. LANXESS states these raw materials for its commercial product (1).
- **Main result:** 1 t of solids takes about 761 kg of maleic anhydride, 145 kg of ammonia and 292 kg of sodium hydroxide
  (*calculated* from one pilot run (2)).
- **Boundary:** it ends at the untreated vapour from the reactor. Vapour treatment and ammonia recovery are outside the
  balance and **OPEN**, so no recovered ammonia or water is credited.
- **Main problem to solve:** about 0.85 t of that vapour per tonne, holding roughly 2.5 wt% ammonia. Its condensate would be
  far too strong for `utility-wwtp`.
- **Deployment:** the raw materials of the selected route are confirmed by a producer. Its reactor type, plant site, capacity
  and present operation are not.
- **Recommendation:** keep **P3**. The chemistry and feeds are clear enough for a concept, but the yield rests on one run.

## Which polymer, and which solids basis

### Intermediate or product

| | Polysuccinimide | Sodium polyaspartate |
| --- | --- | --- |
| Decision | **Intermediate**, inside the boundary | **Gate product** |
| Repeating unit | C₄H₃NO₂, 97.07 g/mol, a closed ring | C₄H₄NO₃Na, 137.07 g/mol, the opened ring |
| In water | Practically insoluble; hydrolyses very slowly (1) | Soluble |
| Use | Mostly converted. Also sold as a powder for slow-release scale control and as a setting retarder (1) | Scale inhibitor and dispersant (1) |

One kilogram of polysuccinimide gives 1.41 kg of the salt (*calculated*). **A yield or price per kg must therefore name
the polymer.** Free polyaspartic acid (115.09 g/mol per unit) is a third basis and is not used here.

A process that sells polysuccinimide would stop after stage 2 below and use no caustic. That is a variant with its own
functional unit, not a co-product here.

### Forms sold

The limits below are restated from the maker's 2005 brochure (1).

| Form | Polymer salt | Water | Decision |
| --- | ---: | ---: | --- |
| Solution, nominal 40% | above 38 wt% | about 60 wt% | **Selected** |
| Powder | above 80 wt% | below 15 wt% | Variant with a spray dryer |
| Granules | above 87 wt% | below 10 wt% | Variant with a spray dryer and granulation |

The "40%" is close to the **total** solids. The polymer itself is guaranteed only above 38 wt%. The rest is mainly the sodium
salts of aspartic acid, asparagine, fumaric acid and maleic acid, whose separate limits add up to 2.8 wt% of the solution (1).

| Basis | Amount in the functional unit |
| --- | ---: |
| Solution delivered | 2,500 kg |
| **Dry solids (the functional unit)** | **1,000 kg** |
| Polymer salt, at the 38 wt% minimum | 950 kg |

To compare with another product on polymer content, divide the results by 0.95. Even the "solid" grades hold water, so
one tonne of powder is **not** one tonne of dry solids.

## Route choice

| Route | Evidence | Decision |
| --- | --- | --- |
| **Maleic anhydride + aqueous ammonia, kneading reactor** | Pilot run at 170–185 °C and 60–75 min with feed, output and product analysis (2) | **Selected** |
| Same feeds, jet-mixed tubular reactor under pressure | Example 5: 320–330 °C, 5 s, about 65 bar, 50 wt% ammonia (3) | Main variant: far less water to evaporate. The patent gives no carbon yield |
| Same feeds, one stirred autoclave | 200 °C for 30 min, caustic added in the same vessel; dried product tested at 72% aspartic acid after full hydrolysis (4) | Rejected: pure salt would test at 97% (*calculated*) on the same basis |
| Same feeds through isolated maleamic acid | Made in toluene, then polymerised in a screw with 91.3% yield on carbon (5) | Rejected: adds a solvent loop |
| **Thermal condensation of L-aspartic acid** | Used by Flexible Solutions in Peru, Illinois (6); polysuccinimide yield above 97% claimed (7) | Alternative. Clean and in commercial use |

Reasons for the selection:

1. **It starts from existing library products**, `maleic-anhydride-1` and `ammonia-1`. The other route needs L-aspartic
   acid, which so far is only a [brief](1610-aspartic-acid-alanine.md).
2. **It has a pilot balance** from feed to analysed intermediate (2).
3. **A producer confirms the raw materials** (1).

The selection says nothing about cost or footprint. The aspartic acid route has the stronger evidence of a working plant,
and it is the better choice if a named, operating site matters most.

### How the two routes compare

Per 1 t of dry solids, all *calculated*:

| | Selected route | Aspartic acid route |
| --- | ---: | ---: |
| Direct feed | 761 kg maleic anhydride | 1,001 kg L-aspartic acid, at 97% yield |
| Water of condensation | 131 kg, one per unit | 263 kg, two per unit |
| Sodium hydroxide | 292 kg | 292 kg |
| Maleic anhydride at the start of the chain | 761 kg | about 812 kg |

The last row follows the library's own chain: maleic anhydride to `fumaric-acid-1` (0.884 kg/kg), then the
[aspartic acid brief](1610-aspartic-acid-alanine.md) (0.918 kg fumaric acid per kg). **Both routes can start from the same
maleic anhydride**, so the choice is mainly about the steps in between. The yields come from different kinds of source, and the
gap of 7% is smaller than their uncertainty.

## Chemistry

1. C₄H₂O₃ + NH₃ → C₄H₃NO₂ + H₂O (maleic anhydride + ammonia → polysuccinimide unit + water)
2. C₄H₃NO₂ + NaOH → C₄H₄NO₃Na (ring opening; no water is released)

Step 1 passes through ammonium maleate. The anhydride first takes up one water and the salt later gives off two, so the net is
one. The aspartic acid route gives off two because it starts from the acid:
C₄H₇NO₄ → C₄H₃NO₂ + 2 H₂O.

**Caustic is a stoichiometric feed.** Step 2 needs 292 kg per functional unit. Two measurements, both *calculated* to the same
amount of polymer carbon, lie within 6% of that:

| Basis | Sodium hydroxide, kg |
| --- | ---: |
| Step 2, one per unit (**used below**) | 292 |
| Acid number of the pilot intermediate, 405 mg NaOH/g (2), on 754 kg of real intermediate | 305 |
| Charge in the maleamic acid patent, 101.3 mol for 107 mol of units (5), section 4 | 276 |

## Functional unit and boundary

**1,000 kg of sodium polyaspartate dry solids, as 2,500 kg of 40 wt% solution in the plant's storage tank.** Capacity, site
and operating hours are **OPEN**.

**The screened boundary covers stages 1 to 4.** Two streams leave it in the balance: the product solution, and the untreated vapour at the outlet of
stage 2. The vapour is a stream that still needs treatment, **not** an emission to air. The sources describe no treatment, so its
equipment, outlets and any recycle are **OPEN**. A process folder must bring this step inside its boundary.

```text
maleic anhydride, 25 wt% ammonia, water
        |
        v
 [1: make ammonium maleate solution, about 67 wt%]
        |
        v
 [2: evaporate and polymerise, kneader] ---> untreated vapour (leaves the boundary;
        |                                        treatment OPEN)
        |
        v
   polysuccinimide (intermediate)
        |
        v
 [3: open rings] <--- caustic soda, water
        |
        v
 [4: adjust and store] ---> 40 wt% solution
- - - - - - - - - - - - - - - - - - - - - - - - (gate)
 [variant: spray-dry] ---> powder or granules
```

| Stage | Inside | Conditions | Basis |
| --- | --- | --- | --- |
| 1 Salt solution | Yes | Ammonia added over 1 h at 60 °C; clear solution above 70 °C | (2) |
| 2 Polymerisation | Yes | 170–185 °C, 60–75 min; product leaves as coarse grains | (2) |
| 3 Hydrolysis | Yes | About 60 °C, 50 wt% caustic, to pH 8.5–9.0 | (2) |
| 4 Adjustment and storage | Yes | 40 wt% solids. A 10% solution of the sold product has pH 9.5–10.5 (1), above the pH of stage 3 | (1); extra caustic **OPEN** |
| Vapour treatment, such as condensing, scrubbing and ammonia recovery | **No** | **OPEN** | Boundary choice; not described in (2) |
| Spray drying | Variant | One example dries a 50% solution and loses about 10% of the carbon, on a laboratory scale (5) | (5) |
| Making the feeds, packing, transport, use | No | | Boundary choice |

## Mass balance

**Basis.** The feed recipe is that of (2) per 100 mol of maleic anhydride: 110 mol of ammonia as 25 wt% solution and 2,825 g of
added water. The pilot unit took 5 kg/h of this solution and gave 2,415 g/h of product.

**Yield.** By weight the output looks like 100% of theory, but the product was not pure: it held 46.5 wt% carbon (2) against
49.5 wt% in polysuccinimide. On carbon, **94%** of the feed is in the product (*calculated*). This figure is used below. On nitrogen
it is 84%, so about 16% of the ammonia left with the vapour. The feed rate is printed to one digit, so both yields may be
off by several per cent.

**Simplifications (ASSUMED).**

- All solids are counted as polymer salt. The by-product salts have slightly different formulas, but their amounts are known only
  as upper limits.
- The intermediate is counted as pure polysuccinimide, 708 kg. At the measured 46.5 wt% carbon the real stream weighs about
  754 kg, because it also holds opened rings, ammonium and a little water. The vapour would then be about 46 kg smaller.
- Nothing is lost in stage 3. In the laboratory test of (2), 30 g of intermediate gave about 38 g of dried salt. That is 95% of the
  39.8 g expected from its carbon (*calculated*). Whether the gap is a real loss is **OPEN**.

### Stages 1 and 2

| In, kg | | Out, kg | |
| --- | ---: | --- | ---: |
| Maleic anhydride | 761.0 | Polysuccinimide | 708.2 |
| Ammonia | 145.4 | Water of condensation | 131.4 |
| Water in the ammonia solution | 436.2 | Feed water evaporated | 655.5 |
| Added water | 219.3 | Ammonia in the vapour | 21.1 |
| | | Carbon loss, counted as maleic anhydride | 45.7 |
| **Total** | **1,561.9** | **Total** | **1,561.9** |

### Stages 3 and 4

| In, kg | | Out, kg | |
| --- | ---: | --- | ---: |
| Polysuccinimide | 708.2 | Dry solids | 1,000.0 |
| Sodium hydroxide | 291.8 | Water in the product | 1,500.0 |
| Water in the 50 wt% caustic | 291.8 | | |
| Make-up water | 1,208.2 | | |
| **Total** | **2,500.0** | **Total** | **2,500.0** |

### Whole screened boundary, stages 1 to 4

| | kg per functional unit |
| --- | ---: |
| In: 761.0 maleic anhydride + 581.6 ammonia solution + 219.3 water + 583.6 caustic solution + 1,208.2 water | 3,353.7 |
| Out: 2,500.0 product + 853.7 untreated vapour, to treatment outside the boundary | 3,353.7 |
| **Residual** | **0.0** |

The vapour is 786.9 water, 21.1 ammonia and 45.7 carbon loss counted as maleic anhydride. All feeds are **gross**, with no recycle.
Recovery could lower the ammonia feed by at most the 21.1 kg in the vapour, from 145.4 to 124.3 kg.

**The balance closes by construction.** The ammonia in the vapour and the carbon loss are found by difference, so the
zero residual is no proof of the yield. One partial check is independent: the nitrogen analysis puts the ammonia loss at about
23.5 kg against the 21.1 kg above.

**OPEN in the balance:**

- where the vapour goes after the boundary: recovered ammonia, reused water, wastewater and vent gas;
- what the lost carbon is, and whether it leaves as vapour, fouling or not at all;
- ammonia set free in stage 3. The intermediate held 1.1 wt% ammonium (2), so caustic could release up to 8 kg;
- filter residue, off-grade product and cleaning water.

### What changes the result

| Case | Maleic anhydride, kg | Ammonia, kg | Water evaporated, kg |
| --- | ---: | ---: | ---: |
| **Reference: 94% yield** | **761** | **145** | **787** |
| 100% yield (limit) | 715 | 137 | 748 |
| 90% yield | 795 | 152 | 816 |
| Tubular reactor feeds of (3), example 5; 94% yield **ASSUMED** | 761 | 135 | 266 |

The yield moves the anhydride by a few per cent. **The strength of the ammonia moves the water by a factor of three.**

## Energy

No source gives the energy use of a plant. The figures below are *calculated* from the evaporated water and its heat of
vaporisation, 2,256.5 kJ/kg at 101.325 kPa (10). Atmospheric pressure and no boiling point rise are **ASSUMED**. They are **not** steam demands: the heat released by the anhydride reacting with water and
ammonia lowers them, while heating the feed and heat losses raise them. All three are **OPEN**.

| Duty | GJ per functional unit |
| --- | ---: |
| Water evaporated in stage 2, reference | 1.8 |
| Same, tubular reactor feeds | 0.6 |
| Spray drying to zero water, added for the powder variant | 3.4 |

Two consequences for the design:

- **Drying is the largest duty.** Selling the solution avoids it, which is one more reason to state the form.
- The tubular reactor patent states that the reaction heat can be used for the polymerisation that follows (3). This makes it the
  first improvement to study.

Condensing the vapour, scrubbing it and recovering its ammonia are outside the boundary, so their duties are not in the table.

Electricity for the kneader, pumps and vacuum is **OPEN**. The pilot machine had a maximum drive power of 5.5 kW (2), which is a
rating and not a consumption.

## Vapour and wastewater

This section looks beyond the boundary to show what the treatment step must handle. Nothing here enters the mass balance.

If all vapour condenses, it gives about 854 kg of liquid with 2.5 wt% ammonia (*calculated*), about 20 g/L of nitrogen.

| | Condensate | `utility-wwtp` influent | Ratio |
| --- | ---: | ---: | ---: |
| Nitrogen, g/L | about 20 | 0.054 | about 380 |

A direct link would be wrong. Options, none of them tested in the sources:

1. **Reuse as water** in stage 1, where it replaces the added water and returns ammonia. Stage 1 needs only 219 kg.
2. **Strip the ammonia**, return it to stage 1 and use the water for dilution in stage 4, which needs 1,208 kg.
3. **Send it to treatment** after stripping. This is the fallback.

By quantity, stages 1 and 4 could take all the condensate, so a design without process wastewater may be possible. By-products
would then build up or reach the product. Their amounts, and so the choice between the options, are **OPEN**.

## Which brief or process owns which step

| Item | Owner | Relation |
| --- | --- | --- |
| Maleic anhydride, molten | `maleic-anhydride-1` | Feed |
| Ammonia, 25 wt% solution | `ammonium-hydroxide-1`, fed by `ammonia-1` | Feed. The first sells exactly this strength |
| Ammonia, liquid | `ammonia-1` | Feed for the tubular variant, which needs a stronger solution |
| Caustic soda, 50 wt% | `chlor-alkali-1` | Feed. Its product is counted by mass of solution, so link 583.6 kg, not 291.8 kg. It is a co-product there and needs an allocation choice |
| Water | `demineralised-water-1` | Feed |
| Fumaric acid to dry crystalline L-aspartic acid | [#1610 brief](1610-aspartic-acid-alanine.md) | **#1610 owns everything up to the dry crystals.** Not used by the selected route |
| L-aspartic acid to polysuccinimide | **This brief**, as the alternative route | Starts at the crystals of #1610; nothing is counted twice |
| Polysuccinimide to sodium polyaspartate | **This brief** | Same step in both routes |
| Vapour treatment and ammonia recovery | Nobody yet | Outside the screened boundary, **OPEN**. It belongs to the process folder of this product, once opened |
| Tetrasodium iminodisuccinate | Nobody yet | LANXESS makes it from the same three raw materials (1). It is a small-molecule chelant and outside this brief |
| [Phosphonate scale inhibitors](1657-phosphonate-scale-inhibitors.md), `polyacrylic-acid-1` | Their own | Compete in use. No shared step |

## Deployment evidence

| Question | Finding |
| --- | --- |
| Is the product sold? | Yes. LANXESS lists the 40% solution (8) and the granules (9) |
| Is the selected chemistry used? | Yes for the raw materials and the intermediate, by the maker's own statement of 2005 (1) |
| Is the kneader or the tubular reactor used? | **OPEN.** Both are patents of Bayer, whose chemicals business became LANXESS (1, printed p. 4). The brochure names no equipment |
| Where, how much, and still today? | **OPEN.** The brochure gives a business address in Leverkusen, not a plant |
| Is the other route used? | Yes. The 2025 annual report of Flexible Solutions describes thermal polymerisation in Peru, Illinois, and aspartic acid imported from China (6) |

The selected layout therefore **stays unverified**, as the issue states. Only its raw materials and intermediate are confirmed.

## Hazards

**Not assessed.** Points to resolve before any design:

- heat release when molten maleic anhydride meets water and ammonia, and loss of cooling in stage 1;
- skin, eye and breathing exposure to maleic anhydride vapour, ammonia and caustic soda;
- pressure, about 65 bar, and very fast reaction in the tubular variant;
- the sticky phase in the kneader: torque, blockage and blocked vapour outlets;
- ammonia set free when caustic meets the intermediate;
- dust explosion risk of polysuccinimide and of dried product. No test data were found;
- freezing of the solution at about −12 °C (1).

## Open points

1. **Yield**, from a run with a closed carbon and nitrogen balance. This is the weakest input.
2. **By-product analysis** instead of upper limits, to replace the 950 kg minimum of polymer.
3. **Vapour treatment**, now outside the boundary: the vapour composition first, then the recovery step, its outlets and any recycle.
4. **Heat of reaction** for stages 1 and 2, then steam and cooling.
5. **Reactor choice:** product quality of the tubular variant without a second reactor.
6. **A plant record** with site, capacity and permit.
7. **Freedom to operate** was not checked.

**Next step:** a block flow diagram with the reference case and the tubular case, both extended to include vapour
treatment, with and without condensate reuse. A process folder is worth opening once point 1 has a second source.

## Source register

Read on 30 December 2026, in the parts cited. Facts are restated in our own words; no text, table or figure is copied. Patents were
read as page text without printed column numbers, so examples and sections are given instead.

| No. | Source | Used for | Reuse terms |
| ---: | --- | --- | --- |
| 1 | LANXESS Deutschland GmbH, [Baypure general product information](https://aniq.org.mx/pqta/pdf/BAYPURE%20DS%2010040%20(HT).pdf), order no. LXS-FCC17D, October 2005, copy hosted by ANIQ. Company history, printed p. 4; synthesis, p. 6; supply forms and constituents of DS 100, p. 16; polysuccinimide, pp. 32–33 | Raw materials, forms, limits | Copyright of the maker. Single facts only |
| 2 | [US 5,610,255](https://patents.google.com/patent/US5610255A/en), Bayer, 11 March 1997. Example (pilot kneader), Table 1, preparation of sodium polyaspartate | Feeds, conditions, yield, hydrolysis | US patent text: typically not under copyright, apart from marked notices |
| 3 | [US 5,493,004](https://patents.google.com/patent/US5493004A/en), Bayer, 20 February 1996. Description and Example 5 | Tubular reactor variant | As 2 |
| 4 | [US 5,714,558](https://patents.google.com/patent/US5714558A/en), Bayer, 3 February 1998. First autoclave example | Autoclave variant | As 2 |
| 5 | [US 5,543,490](https://patents.google.com/patent/US5543490A/en), Bayer, 6 August 1996. Examples: maleamic acid in toluene, screw polymerisation, hydrolysis and spray drying | Maleamic acid variant, drying loss | As 2 |
| 6 | Flexible Solutions International, [Form 10-K for 2025](https://flexiblesolutions.com/wp-content/uploads//2026/04/FLEXIBLE-SOLUTIONS-INTERNATIONAL-INC-Form-10-K-December-31-2025-FINAL.pdf), PDF pp. 5, 7 and 15 | Operating plant on the aspartic acid route | Company filing. Single facts only |
| 7 | US EPA, [Presidential Green Chemistry Challenge: 1996 Small Business Award](https://19january2025snapshot.epa.gov/greenchemistry/presidential-green-chemistry-challenge-1996-small-business-award/index.html), summary of technology | Yield claimed for the aspartic acid route, by the award winner | US government page. Facts only |
| 8 | LANXESS, [product page of the 40% solution](https://lanxess.com/en/products-and-brands/products/b/baypure--ds-100-40-) | Product on sale | As 1 |
| 9 | LANXESS, [product page of the granules](https://lanxess.com/en/products-and-brands/products/b/baypure--ds-100-solid-g) | Product on sale | As 1 |
| 10 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2: `iapws95_Tsat`, `iapws95_properties` and atomic weights. The IAPWS-95 paper was not read | Heat of vaporisation, molar masses | MIT |

Library figures come from the `process.yaml` files of the processes named. The influent of `utility-wwtp` is in its `DESIGN.md`, D-002.

**Encyclopedia record, title only, no values used:** Ullmann, *Polyaspartates and Polysuccinimide*.
