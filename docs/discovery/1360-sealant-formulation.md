# Sealant formulation: one-part silyl-terminated polyether

[Issue #1360](https://github.com/ChemE-as-Code/process-library/issues/1360) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**Unreviewed · P3 · No process ID reserved · Calculation maturity not assessed**

**Proposed reference case: a one-part joint sealant based on silyl-terminated polyether, cured by moisture from the air.** The plant buys the polymer, dries the filled paste under vacuum, adds the silanes and tin catalyst after cooling, and fills cartridges. No polymer is made on site.

- **Feeds.** 1,000 kg of packed sealant takes 1,022.5 kg of dry ingredients, half of it ground calcium carbonate (*calculated*, with ASSUMED losses).
- **Cure.** About 9 kg of methanol per 1,000 kg leaves at the joint, not at the plant (*calculated*, partly from ASSUMED polymer data).
- **Largest gaps.** Measured mixing energy, batch time at plant scale, scrap from a plant making this type of sealant, and an inventory for the silyl-terminated polymer.

Letters in square brackets refer to the [source register](#source-register). **ASSUMED** marks a value chosen here, **OPEN** a value not found, and *calculated* our own arithmetic.

## Binder and curing mechanism

By-products in the table follow from the stoichiometry of each cure reaction. They are not measured emissions.

| Binder family | Cure | Released on cure | Typical use | Evidence of commercial production |
| --- | --- | --- | --- | --- |
| **Silyl-terminated polyether (selected)** | One part. Moisture hydrolyses methoxysilyl ends, which condense to siloxane links | Methanol | Building and connection joints | EGO sells a one-part sealant on this type of binder [E]. A Sika declaration covers plants in Germany making polyurethane or silane-modified sealants [S]. Split between the two binders: OPEN |
| Silicone, acetoxy type | One part. Moisture hydrolyses acetoxysilane | Acetic acid | Glass, ceramic, anodised aluminium [M] | Mapei makes an acetic-cure silicone sealant at Mediglia, Italy [M] |
| Polyurethane | One part. Moisture turns isocyanate ends into urea links | Carbon dioxide | Façade joints [S] | Same Sika declaration [S]. Plant-level split: OPEN |
| Polysulfide | Two parts. An oxidiser such as manganese dioxide couples thiol ends into disulfide [P] | Water, which stays partly in the joint | Insulating glass [P], construction joints [F] | Sold by Fosroc [F] and Sika [D]. Producing plants: OPEN |

Reasons for the choice:

1. **One public example gives both the recipe and the drying step** [A, Example 1]. No other source read for this brief does.
2. **One part means one mixing line.** Polysulfide needs separate base and curing pastes, usually used at 10:1 [P, col. 4].
3. **The finished paste needs no free isocyanate** [C, col. 13], unlike one-part polyurethane.
4. **Most of the mass has a library link.** Filler, plasticiser and pigment can be screened now. A silicone sealant would wait for a silanol-ended polymer, which [silicone polymers](1237-silicone-polymers.md) does not cover.

Silicone, polyurethane and polysulfide remain variants. [Industrial sealing materials](1233-industrial-sealing-materials.md) already covers a drying acrylic caulk, which has no cure reaction, and gaskets.

## Functional unit and boundary

**Functional unit: 1,000 kg of accepted, uncured sealant in 290 ml cartridges at the plant gate.** The mass excludes the pack.

- **Pack count.** EGO lists a density of about 1.4 g/cm³ [E], so one cartridge holds 0.290 × 1.4 = 0.406 kg and the unit needs 1,000 / 0.406 = **2,464 cartridges** (*calculated*, rounded up). At the 1.53 g/ml of another hybrid sealant [B] it would need 2,254. The density of the recipe below is OPEN.
- **Inside.** Filler drying in the mixer, mixing, cooling, deaeration, filling, vacuum and vent treatment, scrap and cleaning.
- **Packaging is inside the boundary but listed as a separate input.** A silicone sealant in 310 ml cartridges declares less than 13% polyethylene (HDPE) and less than 4% cardboard, by mass of product [M]. At its 1,030 kg/m³ [M], one pack holds 0.319 kg, which gives at most 0.0415 kg HDPE and 0.0128 kg cardboard. For 2,464 cartridges that is **at most 102 kg HDPE and 31 kg cardboard** (*calculated*, ASSUMED same pack weight). Actual pack weights are OPEN.
- **Outside.** Making the polymer, silanes, catalyst, plasticiser and filler; transport; application; cure; disposal.

## Recipe

Example 1 of [A] is given in parts by weight. The parts total 403.33. The shares below are parts / 403.33.

| Function | Ingredient | Parts [A] | wt% | kg charged per 1,000 kg packed |
| --- | --- | ---: | ---: | ---: |
| Polymer | Two silyl-terminated polyether grades, 65 + 35 parts | 100.00 | 24.794 | 253.5 |
| Filler | Surface-modified ground calcium carbonate | 200.00 | 49.587 | 507.0 |
| Plasticiser | Diisodecyl phthalate (DIDP) | 70.00 | 17.355 | 177.5 |
| Pigment | Titanium dioxide | 10.00 | 2.479 | 25.4 |
| Anti-sag agent | Aliphatic amide wax | 10.00 | 2.479 | 25.4 |
| Stabilisers | UV absorber and light stabiliser, 1 + 1 parts | 2.00 | 0.496 | 5.0 |
| Crosslinker and water scavenger | Vinyltrimethoxysilane | 3.00 | 0.744 | 7.6 |
| Adhesion promoter | N-(2-aminoethyl)-3-aminopropyltrimethoxysilane | 2.00 | 0.496 | 5.1 |
| Catalyst | Dibutyltin diacetylacetonate | 1.00 | 0.248 | 2.5 |
| Co-catalyst | 2-Ethylhexanoic acid | 2.33 | 0.578 | 5.9 |
| Co-catalyst | Laurylamine | 3.00 | 0.744 | 7.6 |
| **Total** | | **403.33** | **100.000** | **1,022.5** |

The patent calls the vinylsilane a viscosity stabiliser and the aminosilane a tackifier. The functions named here are our reading. The polymer also crosslinks through its own silyl ends.

**The example is a laboratory recipe. It does not prove current commercial use.** Two other public recipes have a similar make-up:

| wt% | This recipe | Example 21 of [C] (*calculated*) | Wacker elastic sealant guide recipe [W] |
| --- | ---: | ---: | ---: |
| Silyl-terminated polyether | 24.8 | 27.2 | 25.0 |
| Calcium carbonate | 49.6 | 45.4 | 43.6 |
| Plasticiser | 17.4 | 22.3 | 25.0 |

Example 21 adds 98.2 g of aminosilane to 9,820 g of base, a total of 9,918.2 g. Its plasticiser is 1,250 g plus the 80% in 1,200 g of thickener paste, or 2,210 g [C, col. 18–22]. It is a comparative example in that patent. Whether a producer today would accept a phthalate plasticiser and a dibutyltin catalyst is OPEN. Wacker's recipe uses polypropylene glycol and a dioctyltin catalyst instead [W].

## Mass balance

**Losses.** A Sika declaration for a silicone sealant made in Dubai estimates 2.2% production loss as leftover scrap [K]. ASSUMED here: the same fraction, applied to dry paste mixed. The split between heel, purge and off-spec is also ASSUMED.

- Paste mixed: 1,000 / (1 − 0.022) = **1,022.5 kg**. Scrap: **22.5 kg**.
- Water: ASSUMED 0.2 wt% in the filler as received, with recipe masses taken as dry. 507.0 × 0.002 / 0.998 = **1.0 kg**, all removed under vacuum.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Dry ingredients | 1,022.5 | Accepted sealant in cartridges | 1,000.0 |
| Water in filler | 1.0 | Mixer heel | 10.5 |
| | | Purge at filler start-up and changeover | 6.0 |
| | | Off-spec paste and rejected cartridges | 6.0 |
| | | Water vapour to the vacuum system | 1.0 |
| **Total** | **1,023.5** | **Total** | **1,023.5** |

The balance closes at 0.1 kg. ASSUMED zero: dust, silane and methanol in the vent, and rework. Any water left after drying reacts with the vinylsilane and forms methanol inside the closed pack. Cartridges lost with off-spec product, cleaning solvent and nitrogen are OPEN.

### Released on cure, outside the plant gate

Each methoxy group is ASSUMED to hydrolyse fully and leave as methanol (32.042 g/mol).

| Source | Basis | Methanol, kg per 1,000 kg |
| --- | --- | ---: |
| Vinyltrimethoxysilane | 7.438 kg / 148.23 g/mol × 3 groups | 4.82 |
| Aminosilane | 4.959 kg / 222.36 g/mol × 3 groups | 2.14 |
| Polymer | 247.9 kg, ASSUMED 15,000 g/mol and four methoxy groups per chain | 2.12 |
| **Total** | | **9.09** |

For a polymer of 10,000 to 20,000 g/mol the total is 10.1 to 8.6 kg. The patent prefers 1,000 to 30,000 g/mol for this polymer class [A, col. 3]; the value for the two grades used is OPEN. Forming one siloxane link consumes one water and releases two methanol, so cure takes up 9.09 / 32.042 / 2 × 18.015 = **2.6 kg of water** from the air. The cured mass is 1,000 + 2.6 − 9.1 = **993.5 kg**. Release rate and loss of plasticiser over time are OPEN.

## Steps

1. **Charge.** Polymer, plasticiser, filler, pigment, wax and stabilisers go into a jacketed planetary mixer [A, Example 1]. Dust collection is needed for the powders (ASSUMED).
2. **Dry.** Mix under vacuum at **120 °C for 2 h** [A, Example 1]. This dries the filler inside the paste, so no separate dryer is proposed. Pressure and final water content are OPEN.
3. **Cool.** Example 1 cools to room temperature [A]. A related two-part recipe adds its silane below 50 °C [H, Example 5], which would shorten the batch.
4. **Add reactive ingredients.** Vinylsilane, aminosilane, co-catalysts and tin catalyst, stirred at room temperature [A, Example 1]. Adding the vinylsilane first and the catalyst last is ASSUMED good practice.
5. **Deaerate.** Example 1 states no final vacuum step. A final stir under vacuum is ASSUMED; [H, Example 5] uses 20 min after the silane.
6. **Fill.** Press out under dry nitrogen (ASSUMED) into moisture-tight cartridges. Example 1 only reports an airtight vessel. Moisture-free cartridge filling is reported in [C, col. 21]. Filling rate, reject rate and filler power are OPEN.
7. **Handle scrap.** Heel, purge and rejects still cure in air. ASSUMED: cure in a ventilated area, then disposal. Methanol from this step is not in the balance.

**Continuous mixing** (extruder with vented zones) is a variant without a sourced recipe here.

### Batch size, time and energy

- **Mixer.** ROSS describes a production planetary mixer with a 20 to 150 US gal working range, vacuum, a jacketed can and a 40 hp drive [R]. It is a size reference, not a selected machine.
- **Batches.** 1,022.5 kg / 1.4 kg/L = 730 L, or 193 US gal. That is **two batches** of about 96 US gal each (*calculated*).
- **Batch time: OPEN.** Only the 2 h of drying is sourced. The mixing stages in [H, Example 5] add up to 10 + 45 + 20 + 20 = 95 min, without heating, cooling or discharge.
- **Measured mixing energy: OPEN.** Placeholder: 40 hp = 29.8 kW, at ASSUMED 50% load for ASSUMED 3 h, over two batches, gives 29.8 × 0.5 × 3 × 2 = **89 kWh per 1,000 kg**. Do not use it as a benchmark.
- **Heat.** Warming 993.8 kg of paste (392 of the 403.33 parts) from 20 to 120 °C at ASSUMED 1.3 kJ/(kg K) takes **129 MJ**, plus about 2.6 MJ to evaporate the water at ASSUMED 2.6 MJ/kg. The placeholder shaft work equals 322 MJ. If it is near the real value, mixing supplies much of the heat and **cooling may limit the batch**. This needs a measured power curve.
- **Vacuum, nitrogen, cooling, filling and cleaning utilities: OPEN.**

## Library interfaces

Checked in this repository on 2026-12-31. All proxies are for screening only.

| Feed, kg per unit | Library link | Gap |
| --- | --- | --- |
| Polymer, 253.5 | Backbone only: [`polyether-polyol`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/polymers.yaml), see also [polyether polyols](1147-polyether-polyols.md) | The proxy is a glycerol-started triol. End-capping and silylation are not included |
| Calcium carbonate, 507.0 | [`calcium-carbonate-ground-limestone-filler`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/inorganics-gases-fertilisers.yaml), see [ground calcium carbonate](1123-ground-calcium-carbonate.md) | Surface treatment not included |
| DIDP, 177.5 | [`plasticiser-dinp`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/mappings.yaml) as the nearest phthalate, ASSUMED kg for kg | DIDP uses a longer alcohol |
| Titanium dioxide, 25.4 | [`titanium-dioxide-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/titanium-dioxide-1) | Raw rutile, before pigment finishing |
| Aminosilane, 5.1 | Variant in [organofunctional silanes (#1704)](1704-organofunctional-silanes.md) | That brief models a different aminosilane |
| Vinyltrimethoxysilane, 7.6 | None | [#1704](1704-organofunctional-silanes.md) does not treat vinylsilanes |
| 2-Ethylhexanoic acid, 5.9 | [`2-ethylhexanoic-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/2-ethylhexanoic-acid-1) | No LCA dataset yet |
| Laurylamine, 7.6 | [`fatty-amines-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/fatty-amines-1), dodecylamine | No LCA dataset yet |
| Tin catalyst, 2.5 | None | [Organotin compounds](1703-organotin-compounds.md) leaves butyltin catalysts out |
| Amide wax 25.4, stabilisers 5.0 | None | |
| Cartridges and boxes | [`plastic-injection-moulded-part`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/plastics-conversion.yaml), [`corrugated-board-box`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/pulp-paper.yaml) | Pack weights, barrier layer and nozzles |

The polymer matters most: it is a quarter of the mass and has only a backbone proxy. One route in [A, col. 3] puts unsaturated ends on a polyether and then adds a hydrosilane. That could become its own candidate.

**Binders of the variants:** [silicone polymers](1237-silicone-polymers.md) and [dimethylsiloxane intermediates](1706-dimethylsiloxane-intermediates.md), [polyurethane prepolymers (#1516)](1516-polyurethane-prepolymers.md), and [polysulfide rubber (#1550)](1550-polysulfide-rubber.md), whose reference case is the liquid sealant grade.

## Data needed before starting a folder

1. A current recipe or supplier guide recipe with permitted plasticiser and catalyst, and its measured density.
2. Drying pressure, water content before and after, and the limit for storage in the pack.
3. A batch log with charge, torque or power, temperatures, vacuum and cooling time.
4. Heel, purge, rework and reject masses from a plant making this type of sealant.
5. Methoxy content or molar mass of the polymer grades, to settle the methanol released.
6. Vent composition and treatment, cartridge weights, and cleaning method.

## Source register

Read on 2026-12-31. Only facts and our own calculations are used. No open licence is assumed for any source.

| Key | Source | What was read |
| --- | --- | --- |
| A | [US 6,486,289 B1, Curable composition](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6486289) | Scan, col. 1–10: Example 1 text and Table 1 |
| B | [Den Braven / Bostik, Hybriseal 2PS](https://denbraven.bostik.com/assets/bostik/TDS_Hybriseal%202PS_en_WW.pdf) | Data sheet: base and density only. The binder is described only as hybrid |
| C | [US 8,399,102 B2, Moisture-hardening compositions](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8399102) | Scan, col. 13–24: thickener paste, base formulation 2, Example 21 (Table 3) |
| D | [Sika Duoflex NS](https://usa.sika.com/en/construction/adhesives-sealants/joint-sealants/chemical-resistant-sealants/sika-duoflex-ns.html) | Product description |
| E | [EGO HYBRID 818](https://www.ego.de/fileadmin/Shop/Documents/TDB/EGO_HYBRID_818_TDS_Technical-data-sheet_EN.pdf) | Data sheet, version 10/2026: use, binder, density |
| F | [Fosroc Thioflex 600, NBS Source](https://source.thenbs.com/product/thioflex-600/nPNdiLK9miFa826255YwHj) | Product description |
| H | [US 11,802,229 B2, Silane-modified polyether sealant](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11802229) | Scan, col. 11–12: Example 5, component A of a two-part sealant |
| K | [Sikasil-715 WS, EPD HUB-3790](https://manage.epdhub.com/declarations/file/download/epdSigned/lang/4291/en) | Manufacturing description and loss. A silicone, not this binder |
| M | [Mapesil AC, EPD-IES-0016986](https://cdn.byggtjeneste.no/nobb/b2fb8684-0b5b-43d7-ae3a-519ec2d8a56d) | Product, site, pack shares, density |
| P | [US 6,919,397 B2, Two-component polysulphide adhesive/sealant](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6919397) | Scan, col. 1–4: use, oxidisers, mixing ratio |
| R | [ROSS DPM-150, Adhesives & Sealants Industry](https://www.adhesivesmag.com/articles/101972-ross-double-planetary-mixer-meets-high-volume-production-requirements) | Trade article with vendor data |
| S | [Sika façade sealants, EPD-SIK-20140066-IBG1-EN](https://esp.sika.com/dms/getdocument.get/41ce00f7-34d8-3734-adbd-27b81e174dd0/Sika_Fa%C3%A7ade%20Sealants_DAP.pdf) | Sections 2.1–2.7. Expired on 2019-08-07, so it does not prove current production |
| W | [Wacker, GENIOSIL STP-E brochure](https://www.wacker.com/h/medias/6975-EN.pdf) | Elastic sealant guide recipe and equipment note |

**Not reached or not read:**

- Google Patents answered with an automated-query block. The patents were read from the USPTO instead.
- An EGO safety data sheet (404), a Wacker HS hybrid sealant sheet (410), a Brillux data sheet (no response) and Kaneka's polymer grade page (redirect, no content) gave no data.
- Kirk-Othmer *Sealants* and the two Ullmann chapters named in the issue were not read. The issue's own notes on them helped frame the comparison; no value comes from them.
