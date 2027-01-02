---
stage: design-brief/v1
issue: 1016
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
  target: absent
acceptance:
  brief:
    document: 1016-gallium-compounds.md
    issue: 1016
    author: claude
  sha256: 7e9c899b0cd66af5770b9058bae7526b2cae8cb35ac12c3159f24a4ef0ef5680
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Boundary and functional unit sets 1 kg of polished, cleaned and packed wafers at the
          gate, with the per-wafer equivalent 63.4 g, so 15.8 wafers. Annual output of a named VGF plant
          is OPEN.
      feeds:
        state: present
        evidence: Boundary lists purchased gallium, arsenic, boron oxide, crucibles, quartz, gases, saw
          and polishing supplies, acids, water and power; the balance fixes 0.858 kg of 6N gallium and
          0.922 kg of arsenic per kg of wafers.
      product_grade_state:
        state: present
        evidence: 'Product choice gives the 150 mm semi-insulating VGF wafer: 675 +/- 25 um thick, resistivity
          1.0-8.0e8 ohm cm, carbon 2-12e15 per cm3, etch pit density at most 10,000 per cm2.'
      route:
        state: present
        evidence: Routes and demonstrated scale selects vertical gradient freeze growth with direct high-pressure
          synthesis under boron oxide, with Bridgman, LEC and horizontal boat rejected or kept as variants.
      boundary:
        state: present
        evidence: Boundary puts synthesis, growth, shaping, slicing, etching, polishing, cleaning, scrap
          return and effluent treatment inside; gallium and arsenic refining, epitaxy, device making and
          contract sludge recovery outside.
      assumptions:
        state: present
        evidence: Basis marks the 40% wafer yield, the 48% solid return, re-entry of returned solids after
          etching, equal molar gallium and arsenic loss, and the plain-cylinder geometry with a 175 um
          saw loss.
      comparison:
        state: present
        evidence: The recycled share of the charge, 29%, is set against the producer's stated 30-70% recycled
          metal, and the geometry check (50.1% wafers) against the 40% reported yield, giving the inferred
          one-in-five reject rate.
      target:
        state: absent
        evidence: Read the whole file. 'Before building the process' is six data requests (electricity,
          step yields, loss splits, impurity limits, 6N arsenic source, crucible and acid use); no next
          output such as a BFD or stream table is named.
    consistency:
      confirmed: true
      evidence: 'Recomputed: the 48.20/51.80 wt% split from 69.723 and 74.922; the whole reference column
        (charge 2.500, return 0.720, fresh 1.780, losses 0.780 kg and their Ga and As shares), the 56%
        yield on fresh gallium and 54 g per wafer; the wafer mass 63.4 g from 5.315 g/cm3; the 187 mm
        fill height and the 62-187 h freezing time at 1-3 mm/h; the whole geometry table (grinding 2.40,
        ends 3.76, saw 2.60, etch and polish 1.22, wafers 10.03 kg, shares 12.0/18.8/13.0/6.1/50.1%) including
        the 2.03 kg of rejects and the 48% ends-plus-rejects share; the synthesis check 14.5 kg Ga needing
        15.58 kg As against 15.5 charged; the boron oxide range 0.06-0.14 kg/kg; all six sensitivity rows;
        the 0.5 kWh/kg melting floor; and the 24 kg implied by the 25 cm crystal the brief rejects. All
        agree, and the brief says itself that the zero residual follows from taking the loss stream by
        difference.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [1] 60% waste, almost half returned, arsine and lime; [2] the wafer specification;
        [3] 2.4 million wafers, trichloride plants, 98% at 7N-8N; [4] density and specific heat; [5] 20
        kg charge, 159.9 mm crucible, 6N feed, 965 g boron oxide, 70 µm polish, 20 mm tail cut; [6] 200
        mm scale; [7] 14.5 and 15.5 kg synthesis charge, 300 g boron oxide, 25 cm crystal, 50% yield;
        [8] synthesis conditions, 12 µm etch; [9] growth and cooling rates; [10] saw loss; [11] 30-70%
        recycled; [12] 95% recovery; [13] arsenic in slurries; [14] 2,000 L/day; [16] and [17] the exposure
        and arsine statements. Unreachable: [15], excluded by robots.txt. No mismatch found.'
    open:
    - 'Source not read: [15] Commission Regulation (EU) 2015/1221 (robots.txt), which carries the EU hazard
      classes of gallium arsenide. No balance or scope figure depends on it. Needed: a reader who confirms
      the classes in entry 031-001-00-4.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Electricity per wafer or per furnace run is OPEN and the brief rightly says it must be measured
      before an LCA.
    - 'Impurity limits for semi-insulating grade, and testing the #789 6N gallium against them, belong
      to feed qualification.'
    - Splitting gallium and arsenic between sludge, wastewater and exhaust, and the contract recovery
      rate, is later inventory work.
---
# Gallium compounds: gallium arsenide wafers

[Issue #1016](https://github.com/ChemE-as-Code/process-library/issues/1016) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** Discovery only: no process ID is reserved and no maturity is claimed.

**Recommendation: model semi-insulating gallium arsenide (GaAs) wafers, 150 mm across, from purchased gallium and
arsenic by vertical gradient freeze (VGF) crystal growth.** Recovery and refining of gallium stay in the
[gallium brief (#789)](789-gallium.md).

**Main findings**

- Only about 40% of the gallium charged leaves in wafers [1]. One kilogram of wafers needs 2.5 kg of GaAs in the
  furnace and, with solid scrap returned, about 0.86 kg of fresh gallium (*calculated*).
- About 0.40 kg of arsenic per kg of wafers leaves in sludge and wastewater (*calculated*). Its treatment belongs
  inside the boundary.
- The feed should be 6N gallium (99.9999%) or better. The 4N product of the #789 brief does not qualify. Its 6N product
  matches a patent example for conductive GaAs; for semi-insulating GaAs its suitability is **OPEN**.
- **Electricity is OPEN.** No usable measured value was found, and it must be known before an LCA.

**ASSUMED** marks a value chosen here, *calculated* our own arithmetic, and **OPEN** a value not found. Patent
locations are column:line. Numbers in square brackets refer to the [source register](#source-register).

## Product choice

| Compound | Evidence | Decision |
| --- | --- | --- |
| **GaAs wafer** | Sold to a published specification [2]. World use about 2.4 million wafers in 2019, counted as 6-inch equivalents, a market estimate quoted by USGS [3, p. 27.2] | **Selected.** Defined grade, producer's route description and patent charges are public |
| Gallium trichloride | Two plants named, in Oklahoma and Korea [3, p. 27.1]. Capacity **OPEN** | Not selected. An intermediate for other gallium compounds [3, p. 27.1] |
| Trimethylgallium | Used to grow thin semiconductor layers [3, p. 27.2]. Plant scale **OPEN** | Not selected. No open plant balance found |
| Gallium oxide powder | Plant scale and grade **OPEN** | Not selected. No open plant data found |

**Grade.** Freiberger's 150 mm semi-insulating VGF wafer [2]:

| Property | Value |
| --- | --- |
| Diameter | 150.0 ± 0.1 mm |
| Thickness | 675 ± 25 µm |
| Resistivity | (1.0–8.0) × 10⁸ Ω·cm |
| Carbon content | (2.0–12.0) × 10¹⁵ cm⁻³ |
| Etch pit density | 10,000 cm⁻² or less |

## Boundary and functional unit

**Functional unit:** 1 kg of polished, cleaned and packed wafers at the plant gate. At a density of 5.315 g/cm³ [4],
one wafer weighs 63.4 g, so 1 kg is 15.8 wafers (*calculated*, notch ignored). Report results per wafer as well.

- **Inside:** GaAs synthesis, crystal growth, grinding, slicing, etching, polishing, cleaning, inspection, return of
  solid scrap, wastewater and exhaust treatment.
- **Purchased:** gallium, arsenic, boron oxide, crucibles, quartz, gases, saw and polishing supplies, acids, water,
  power.
- **Outside:** gallium recovery and refining, arsenic refining, thin-layer growth (epitaxy), device making, contract
  recovery of gallium from sludge.

## Routes and demonstrated scale

### Crystal growth

| Route | Demonstrated scale | Decision |
| --- | --- | --- |
| **VGF**, melt frozen upwards in a still crucible | Sold at 150 mm [2]. 20 kg charge in a 159.9 mm crucible, conductive grade [5, 11:9-13]. Charge above 20 kg for 200 mm crystals at least 90 mm long [6, 3:59-61] | **Reference.** Matches the selected product and gives few crystal defects |
| Vertical Bridgman, crucible moved instead | 20 kg charge [7, 9:45-47]; 6-inch crystal 25 cm long [7, 11:44-47] | Close variant. The same balance can be used |
| Liquid-encapsulated Czochralski, crystal pulled from the melt | Offered by the same producer up to 150 mm [8, section 2.2]. 6-inch crystal, 15 cm long [7, 13–14, Table 1] | Alternative. Steeper temperature gradients give more defects [7, 12:20-24] |
| Horizontal boat | Industrial [7, column 1, background]. Charge **OPEN** | Not selected. The crystal is not round, so more is cut away to make round wafers [7, column 1, background] |

Annual output of a named VGF plant is **OPEN**.

### Synthesis of polycrystalline GaAs

| Route | Demonstrated scale and conditions | Decision |
| --- | --- | --- |
| **Direct, high pressure**: both elements in one crucible under boron oxide | Producer's description: ingots up to 10 inches, gas pressure rising to nearly 100 bar [8, section 1.2]. Charge **OPEN** | **Reference.** Used by the producer of the selected wafer |
| Arsenic vapour injected into liquid gallium | 14.5 kg Ga and 15.5 kg As gave about 30 kg, at about 2 atm [7, 10:26-48; 11:63 to 12:1] | Alternative, and the source of the mass check below |
| Boat in a quartz tube | Named for 6-inch semi-insulating crystals [9, 3:13-16]. Charge **OPEN** | Alternative |

## Process chain

| Step | What happens | Known conditions |
| --- | --- | --- |
| 1. Synthesis | Ga + As → GaAs, under liquid boron oxide | Arsenic melts at about 817 °C and reacts with release of heat. The product is then heated above 1,238 °C [8, section 1.2] |
| 2. Preparation | Ingot removed, boron oxide separated, GaAs etched [8, section 1.2] | Etch loss **OPEN** |
| 3. Growth | GaAs, seed, boron oxide and a carbon source sealed in a boron nitride crucible and quartz ampoule [9, 6:59-64] | 1–3 mm/h, 0.5–2.5 °C/cm at the growth front [9, 3:41-45] |
| 4. Cooling | Slow, in stages | 0.1–0.8 °C/h first, faster later [9, 3:56-65] |
| 5. Shaping | Ends cut off, crystal ground round, notch cut [8, section 3.1] | – |
| 6. Slicing | Wire saw or inner-diameter saw [8, section 3.2] | Wire-saw loss 150–200 µm per cut, for semiconductor crystals generally [10, 1:35-41] |
| 7. Etching | Edges rounded, damaged layer removed | Thickness falls by 12 µm [8, section 3.3] |
| 8. Polishing | Two steps with an oxidising fluid [8, section 4.1] | Removal **OPEN** for this product; 70 µm or more advised in [5, 5:44-46] |
| 9. Finishing | Cleaning, inspection, packing in sealed bags [8, sections 4.2–4.4] | – |

**Furnace time.** A 20 kg charge fills 187 mm of a 159.9 mm crucible. At 1–3 mm/h, freezing alone takes 62–187 h
(*calculated*). Heating and cooling come on top.

## Material balance

### Basis

- GaAs is 48.20% gallium and 51.80% arsenic by mass (*calculated* from atomic masses 69.723 and 74.922).
- **Wafer yield 40%.** A research centre working with Freiberger reports that about 60% of the gallium used in wafer
  making becomes waste [1]. **ASSUMED** here: "used" means charged to the furnace.
- **Solid return 48% of the waste.** The same source says almost half goes back into production, such as crystal ends
  and faulty wafers [1]. The exact 48% is **ASSUMED**; the geometry check below supports it.
- **ASSUMED:** returned solids re-enter crystal growth after etching, and gallium and arsenic are lost in equal molar
  amounts.

### Reference case, per kg of wafers

| Stream | GaAs, kg | Ga, kg | As, kg |
| --- | ---: | ---: | ---: |
| Fresh elements, made into GaAs | 1.780 | 0.858 | 0.922 |
| Returned solid scrap | 0.720 | 0.347 | 0.373 |
| **Charged to growth** | **2.500** | **1.205** | **1.295** |
| Wafers | 1.000 | 0.482 | 0.518 |
| Returned solid scrap | 0.720 | 0.347 | 0.373 |
| Sludge, wastewater and exhaust | 0.780 | 0.376 | 0.404 |
| **Leaving** | **2.500** | **1.205** | **1.295** |

**Residual: 0.000 kg for GaAs, gallium and arsenic.** It is zero by construction, because the lost stream is found by
difference. It does not show that a real plant closes.

- **Plant boundary:** 1.780 kg of elements in; 1.000 kg of wafers and 0.780 kg of losses out.
- **Yield on fresh gallium:** 0.482 / 0.858 = 56%.
- **Per wafer:** 54 g of fresh gallium.
- **Recycled share of the charge:** 29%. Freiberger covers about 30–70% of its metal demand from recycled GaAs,
  including scrap from customers [11], so 29% sits at the low end.

**Boron oxide** is kept out of the balance above. The patent charges are 300 g per 30 kg in synthesis
[7, 10:26-28; 11:66 to 12:1] and 300 g [7, 9:45-46] to 965 g [5, 11:24-25] per 20 kg in growth. That is 0.06–0.14 kg per
kg of wafers, leaving as spent glass (*calculated*, no reuse **ASSUMED**). Its arsenic content is **OPEN**.

**Extra arsenic** is sealed in the ampoule to hold the composition [9, 3:20-22]. The amount and its fate are **OPEN**.

### Independent checks

**Synthesis charge.** 14.5 kg of gallium needs 15.58 kg of arsenic. The patent charged 15.5 kg, a difference of 0.5%,
which rounding can explain. The 30.0 kg charged matches the reported ingot of about 30 kg.

**Geometry.** One 20 kg crystal is followed from crucible to wafers. **ASSUMED:** the crystal is a plain 159.9 mm
cylinder, 20 mm is cut from the seed end, the saw loss is 175 µm, and etching and polishing remove 12 + 70 = 82 µm in
total. The tail cut of 20 mm is from [5, 11:65-67].

| Destination | kg | Share |
| --- | ---: | ---: |
| Ground off to reach 150 mm | 2.40 | 12.0% |
| Crystal ends | 3.76 | 18.8% |
| Saw loss | 2.60 | 13.0% |
| Etching and polishing | 1.22 | 6.1% |
| Wafers before rejects | 10.03 | 50.1% |
| **Total** | **20.00** | **100%** |

- Geometry alone limits the yield to about 50%. A saw loss of 150–200 µm moves this only between 52% and 49%.
- Reaching the reported 40% means that a further 2.03 kg, one wafer in five, is rejected. This is inferred, not
  measured.
- Ends plus rejects are then 5.78 kg of the 12.00 kg of waste, or 48%. That agrees with "almost half" in [1].
- One crystal gives 8.0 kg, or about 126 good wafers.

**Source conflict.** Source [7] charges 20 kg but reports a 6-inch crystal 25 cm long, which would weigh about 24 kg
(*calculated*). Its 50% average "yield" over six runs [7, 11:51-52] is not defined. Neither value is used.

### Sensitivity

Each case is balanced again from the wafer back to the feed.

| Case | GaAs charged, kg | Fresh Ga, kg | Fresh As, kg | Ga lost, kg | As lost, kg | Residual, kg |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **Reference: 40% yield, 48% return** | **2.500** | **0.858** | **0.922** | **0.376** | **0.404** | **0.000** |
| Yield 35% | 2.857 | 0.948 | 1.018 | 0.466 | 0.500 | 0.000 |
| Yield 50% | 2.000 | 0.733 | 0.787 | 0.251 | 0.269 | 0.000 |
| Return 40% of waste | 2.500 | 0.916 | 0.984 | 0.434 | 0.466 | 0.000 |
| No return | 2.500 | 1.205 | 1.295 | 0.723 | 0.777 | 0.000 |
| Bound: 95% of lost Ga also recovered | 2.500 | 0.501 | 0.922 | 0.019 | 0.404 | 0.000 |

The last case credits 0.357 kg of recovered gallium against fresh feed. The 95% is a laboratory result for wastewater
[12]; applying it to all sludge and wastewater is an **ASSUMED** upper bound. Arsenic losses do not change.

## Gallium purity and the #789 product

- **Needed:** one VGF patent makes its GaAs from 6N gallium and 6N arsenic, for a conductive grade [5, 11:12-13]. In
  the United States, about 98% of gallium metal used in 2019, for all purposes, was 7N to 8N [3, p. 27.1].
- **#789 section A, 4N:** not suitable without refining.
- **#789 section B, 6N:** matches the nominal purity in [5]. That brief rests on laboratory evidence of about 3 kg. For
  semi-insulating wafers, limits on single impurities, above all those that make the crystal conduct, are **OPEN**.
- **Handoff:** 0.858 kg of 6N gallium per kg of wafers. Count it once, as purchased metal or as #789 output.

## Energy

| Item | Value |
| --- | --- |
| Electricity for synthesis, growth, wafering and clean rooms | **OPEN** |
| Cooling water, process gas, ultrapure water | **OPEN** |
| Floor for heating GaAs to its melting point | About 0.5 kWh per kg of wafers (*calculated*) |

The floor takes 0.325 kJ/(kg·K) [4] as constant from 25 to 1,238 °C, for 1.780 kg in synthesis and 2.500 kg in growth.
It leaves out melting heat, reaction heat and furnace losses. **Do not use it as an energy estimate:** a furnace that
stays hot for days will need far more.

## Effluent and waste

| Stream | Content per kg of wafers | Route |
| --- | --- | --- |
| Crystal ends, faulty wafers | 0.720 kg GaAs | Returned inside the plant |
| Grinding, sawing, etching and polishing losses | 0.780 kg GaAs equivalent: 0.376 kg Ga, 0.404 kg As | Sludge and wastewater. Split **OPEN** |
| Spent boron oxide | 0.06–0.14 kg | Arsenic content and disposal **OPEN** |
| Used crucibles, quartz, saw slurry, pads, acids | **OPEN** | **OPEN** |

- **Sludge** is collected, and partners recover its gallium under contract [11]. The recovery rate is **OPEN**.
- **Arsenic dissolves most in polishing.** Raw polishing slurries held more than 1,000 ppm of arsenic, lapping slurries
  10–100 ppm [13, p. 2].
- **Recovery by electrolysis can release arsine**, a very toxic gas, unless arsenic acid is removed first. Lime is used
  for this [1].
- **A pilot plant** at Freiberger recovers gallium from up to 2,000 L of wastewater per day [14]. Its cost and scale-up
  are still being studied.

## Hazards

| Substance | Hazard | Consequence |
| --- | --- | --- |
| GaAs | EU: may cause cancer (1B), may damage fertility (1B), damages lungs and blood-forming system on repeated exposure [15] | Wet cutting, enclosure, dust extraction |
| GaAs dust | NIOSH advises its limit for inorganic arsenic, 2 µg/m³ over 15 minutes [16] | Monitor arsenic in air. National legal limits need a separate check |
| Arsenic | Vapour pressure 35.8 bar at its triple point, 817 °C [8, section 1.2] | Pressure vessel, relief to a scrubber |
| Arsine | May form slowly from GaAs and water or moisture [17]; also in electrolysis [1] | Separate gas detection. See the [arsenic trioxide brief](1584-arsenic-trioxide.md) for limits |
| Ampoule or vessel failure | Hot melt and arsenic vapour | Containment; hazard study needed |

## Library links and overlap

| Entry | Relation |
| --- | --- |
| [Gallium, #789](789-gallium.md) | Upstream. Supplies the metal; no step is repeated here |
| [Arsenic trioxide, #1584](1584-arsenic-trioxide.md) | Upstream. Covers the oxide and commercial arsenic metal; refining to 6N arsenic is out of its scope and is a gap |
| [Thin-film modules, #1660](1660-thin-film-pv-modules.md) | No shared stream. Its CIGS variant uses gallium but no GaAs wafer |
| [Ultrapure water, #815](815-ultrapure-water-semiconductor.md) | Possible utility for etching and cleaning |
| [#1235](https://github.com/ChemE-as-Code/process-library/issues/1235) semiconductor fabrication | Downstream. Starts from the packed wafer |

## Before building the process

1. Obtain measured electricity per wafer or per furnace run, with charge and good wafers stated.
2. Confirm what "gallium used" means in [1], and get yields by step for 150 mm semi-insulating wafers.
3. Obtain the split of gallium and arsenic between sludge, wastewater and exhaust, and the contract recovery rate.
4. Set impurity limits for gallium and arsenic feeds, then test the #789 6N product against them.
5. Find a source for 6N arsenic.
6. Obtain the extra arsenic charge, crucible life, and acid, slurry and water use.

## Source register

Read on 2026-12-29, in the parts named. Facts are restated in our own words; no text, table or figure is copied.
"No open licence" means that only facts are used and nothing may be redistributed. US patents are used for facts only;
freedom to operate was not assessed.

| No. | Source | Used for | Reuse terms |
| --- | --- | --- | --- |
| 1 | HZDR, [*discovered* 02.2015, page 28](https://hzdr.de/FZD/epaper/entdeckt_2_2015_EN/page28.html) | Waste share, solid return, arsine | No open licence stated |
| 2 | Freiberger, [150 mm SI VGF GaAs data sheet](https://freiberger.com/site/assets/files/1597/150mm_si_vgf_gaas.pdf), one page | Grade | No open licence stated |
| 3 | USGS, [Minerals Yearbook 2019, Gallium](https://pubs.usgs.gov/myb/vol1/2019/myb1-2019-gallium.pdf), advance release | Market, producers, purity in use | US government work. The wafer count is a cited third-party estimate |
| 4 | Freiberger, [physical properties](https://freiberger.com/en/products/physical-properties/) | Density, specific heat | No open licence stated |
| 5 | [US 12,467,160 B2](https://patents.google.com/patent/US12467160B2/en), *GaAs wafer and method of producing GaAs ingot* | 20 kg VGF charge, feed purity, polishing | US patent |
| 6 | [US 12,398,486 B2](https://patents.google.com/patent/US12398486B2/en), 8-inch VGF substrates | Scale at 200 mm | US patent |
| 7 | [US 6,254,677 B1](https://patents.google.com/patent/US6254677B1/en), *Semiconductor crystal, and method and apparatus of production thereof* | Synthesis charge, route comparison | US patent |
| 8 | Freiberger, [technology](https://freiberger.com/en/technology) | Process chain and conditions | No open licence stated |
| 9 | [US 11,680,340 B2](https://patents.google.com/patent/US11680340B2/en), 6-inch semi-insulating wafers | Growth and cooling conditions | US patent |
| 10 | [US 9,452,495 B1](https://patents.google.com/patent/US9452495B1/en), laser slicer | General wire-saw loss | US patent |
| 11 | Freiberger, [environment](https://freiberger.com/en/company/sustainability/environment) | Recycled share, sludge | No open licence stated |
| 12 | Silicon Saxony, [gallium recovery pilot](https://silicon-saxony.de/en/hzdr-and-freiberg-compound-materials-pilot-plant-for-gallium-recovery-goes-into-operation-in-freiberg/), 30 September 2025 | 95% recovery from wastewater, laboratory | No open licence stated |
| 13 | Torrance et al., [arsenic-rich slurries from GaAs lapping and polishing](https://strathprints.strath.ac.uk/13839/1/Characterization_of_arsenic_slurries_GaAs_Mantech_extended_abstract5.pdf) | Arsenic in slurries | Author copy, no open licence stated |
| 14 | HZDR Innovation, [Siderogain](https://hzdr-innovation.de/en/?p=6587) | Pilot capacity and status | No open licence stated |
| 15 | [Commission Regulation (EU) 2015/1221](https://www.legislation.gov.uk/eur/2015/1221/data.htm?view=plain), Annex, entry 031-001-00-4 | Hazard classes. Later amendments not checked | Legislation, reuse with acknowledgement |
| 16 | NIOSH, [publication 88-100](https://archive.cdc.gov/www_cdc_gov/niosh/docs/88-100/default.html), October 1987 | Exposure advice. Old; current limits not checked | US government work |
| 17 | NOAA, [CAMEO Chemicals, gallium arsenide](https://cameochemicals.noaa.gov/chemical/20428) | Arsine from water contact | US government site, facts only |

The Ullmann chapters on [gallium](https://doi.org/10.1002/14356007.a12_163) and
[semiconductors](https://doi.org/10.1002/14356007.a23_537) are pointers only. No value from them is used.
