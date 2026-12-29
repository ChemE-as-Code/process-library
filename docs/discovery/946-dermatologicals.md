# Dermatologicals: 20 % zinc oxide ointment in a 57 g tube

[Issue #946](https://github.com/ChemE-as-Code/process-library/issues/946) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** Calculation maturity is not assessed and no process ID is reserved.

**Recommendation: model a water-free ointment of zinc oxide, white petrolatum and mineral oil, made in batches and
filled into 57 g tubes.** The route is melt, disperse, cool and fill, with no reaction. Per tonne of net product the
screening case needs about 1,041 kg of ingredients, 177 kg of tubes and 134 MJ of ideal process heat. If the vessel is
washed after every batch, hot cleaning water needs about 479 MJ more, so **cleaning matters more than melting**. The
loss rates and cleaning volumes behind these figures are assumptions.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated*
marks our arithmetic, and **OPEN** marks what we could not source.

## Product and boundary

| Item | Reference case | Basis |
| --- | --- | --- |
| Group | ATC D02AB, zinc products, within emollients and protectives (D02) | [1] |
| Strength | 200 mg zinc oxide per g (20 wt%) | Label [2, active ingredient and strength fields] |
| Other ingredients | Mineral oil and petrolatum only | Label [2, inactive ingredients] |
| Pack | 57 g tube in a box | Label [2, package field]. Laminate tube ASSUMED |
| **Functional unit** | **1,000 kg of declared net ointment in 17,544 closed tubes, at the factory gate** | *Calculated*: 1,000 / 0.057 |

- **Inside:** weighing, melting, dispersing, homogenising, cooling, filling, sealing and equipment cleaning. The tube
  enters as a purchased part.
- **Outside:** making the ingredients and the tube, distribution, use and disposal. Boxes, cases and pallets are **OPEN**.
- **Synthesis of active ingredients is outside.** It is left to
  [#947](https://github.com/ChemE-as-Code/process-library/issues/947) or to issues for single products.
- This brief makes no statement on medical use or effect.

**Why this product.** It has three ingredients, all of them bulk materials. It needs no water phase, preservative or
emulsifier. Its label states the strength and names the manufacturer. The label ties it to a regulated drug, not a cosmetic.

### Groups not chosen

| Group on the issue | Example form | What it would add |
| --- | --- | --- |
| Emollients (D02), cream | Oil-in-water emulsion | Purified water, emulsifier, preservative and droplet-size control. Best second variant |
| Antifungals (D01) | Cream with a small share of active | An active that needs its own synthesis route |
| Antipruritics (D04) | Cream, lotion or gel | As above |
| Antiseptics (D08) | Iodine ointment or solution | Reactive or corrosive ingredients and other materials of construction |
| Anti-acne preparations (D10) | Gel | A polymer gel base, and a heat-sensitive active in some products |
| Other dermatological preparations (D11) | Medicated shampoo with a suspended selenium compound (D11AC03) [1] | A water-based surfactant blend instead of a melted base: purified water, thickener to keep the powder suspended, pH control, slow mixing to limit foam, and bottle filling. The selenium compound needs dust containment and separate collection of wash water |

D11 is a mixed group. It also holds, for example, antihidrotics, wart preparations and non-steroid agents for dermatitis
[1], so the shampoo stands for one product type and not for the whole group.

The last column is our own process judgement. Demonstrated scale for each group is **OPEN**.

## Commercial evidence and scale

The supplier directory linked in the issue lists sellers. It does not prove manufacturing scale, so it is not used here.

| Source | What it shows | What it does not show |
| --- | --- | --- |
| Quality Choice zinc oxide ointment label, 2024 [2] | A current 57 g product. Zhejiang Jingwei Pharmaceutical is the listed manufacturer | Batch size, yield, tonnes |
| CVS zinc oxide ointment label, 2024 [3] | The same three ingredients and strength in a 28 g tube, made by Sheffield Pharmaceuticals, USA | Batch size, yield, tonnes |
| Draft discharge permit for Sheffield, New London, 2017 [4, PDF pp. 13, 15] | The site mixes and packs creams, ointments, toothpastes and gels. It made zinc oxide formulations only "on rare occasions" | Output. The draft may differ from the final permit |

So the product is commercial, and at least two manufacturers are named. **No tonnage for this ointment was found.**

| Route | Demonstrated scale | Decision |
| --- | --- | --- |
| **Batch**: melt base, mill powder in oil, combine, cool, fill | A patent example described as a commercial run adds up to 1,500 kg (*calculated*) [5, 3:34–51]. Dr. Kade states 200 to 2,000 litre batches for creams, ointments, pastes and gels [6]. DPT states 0.3 to 25,000 kg for semi-solids and liquids together [7]. UPM states a capacity of 1,300,000 kg a year of creams and ointments on one shift [8] | **Selected.** 1,000 kg batch, ASSUMED |
| **Batch with vacuum homogeniser** | A 500 kg vessel is used as the industrial reference in a study of cosmetic emulsions [9, Table 3] | Same route with air removal. Vacuum for this ointment is **OPEN** |
| **Continuous or recirculating**: in-line mixer, homogeniser and heat exchanger | A cosmetic cream pilot ran at 200 lb/h, or 91 kg/h [10, p. 647]. Its heat exchangers were tested at 1,400 to 2,600 lb/h, or 635 to 1,179 kg/h [10, pp. 651–652]. A patent describes a recirculating loop that can be run continuously but gives no throughput [11, 3:29–33] | Variant. These are water-containing creams. No commercial ointment line was found: **OPEN** |

Items [6] to [8] are statements by the companies and cover all their products.

**The patent example has a flaw.** It gives 5,000 one-ounce tubes, which would hold only 142 kg (*calculated*). Its masses
add up to 1,500 kg and agree with its own 1.10 % active content (16.5 / 1,500). We use the masses and ignore the tube count.

## Recipe and feeds

| Ingredient | wt% | Role | Grade needed |
| --- | ---: | --- | --- |
| Zinc oxide | 20 | Active ingredient | Pharmaceutical grade, fine powder. Particle size limit **OPEN** |
| White petrolatum | 65 | Base | Pharmaceutical grade with known refining history |
| Mineral oil | 15 | Wets the powder, softens the base | Pharmaceutical grade. Viscosity **OPEN** |
| **Sum** | **100** | | |

The split comes from the product page of a US seller that lists the same three ingredients [12]. The labels [2] and [3]
confirm the 20 % and the ingredient names, but not the 65 to 15 split. No pharmacopoeia text or recipe is used.

**Other recipes exist.** One 20 % ointment also contains cetostearyl alcohol and an ethoxylated emulsifier [13], so "zinc
oxide ointment" is not one fixed formula.

## Process outline

| Step | Reference conditions | Basis |
| --- | --- | --- |
| 1. Melt petrolatum in a jacketed, stirred vessel | 75 °C | 75 ± 5 °C for a white petrolatum ointment at laboratory scale [14, section 2.2, step 1] |
| 2. Wet zinc oxide in the mineral oil and pass it through a colloid mill | Slurry of 57 wt% or 16 vol% solids (*calculated*) | Order from [5, 3:41–44]. The patent does this with another powder |
| 3. Rinse the mill with part of the oil into the vessel | Oil held back from step 2; amount **OPEN** | [5, 3:44–48] |
| 4. Mix and homogenise | 20 min | Time from [9, Table 3], for an emulsion |
| 5. Cool while stirring | 75 to 30 °C | End point from [5, 3:49–50] |
| 6. Fill and seal tubes, check weight, code and box | 30 °C | [5, 3:50–51] |
| 7. Recover residue, wash and rinse | After each batch, ASSUMED | See cleaning |

- **The slurry may be too stiff to mill.** At 57 wt% solids it must be tested. If it fails, part of the melted base
  can join the oil. Holding oil back for the rinse makes the slurry thicker still.
- **Cooling affects the product.** In a CC BY study, cooling and homogenising conditions were varied because they shape
  ointment structure and stability. The base cooled at 0.8 to 1.5 °C/min [14, Table 2].
- **A 1,000 kg batch cannot cool that fast through its jacket.** The laboratory rates imply 30 to 56 min for 45 K. Our estimate
  below gives about 2.2 h. Cooling is therefore the scale-up question for this product.

## Mass balance (calculated)

ASSUMED: 2.0 % of the ointment stays in vessel and lines; 1.0 % is lost as start-up product and rejected tubes; tubes are
overfilled by 1.0 %; 0.1 % of the zinc oxide is lost as dust. No plant source was found for any of them.

Charge = 1,010 / [(1 − 0.001 × 0.20) × (1 − 0.020 − 0.010)] ≈ **1,041.4 kg**.

| Stream | Ointment, kg | Zinc oxide in it, kg |
| --- | ---: | ---: |
| **In:** zinc oxide | 208.3 | 208.3 |
| **In:** white petrolatum | 676.9 | |
| **In:** mineral oil | 156.2 | |
| **Total in** | **1,041.4** | **208.3** |
| **Out:** ointment in good tubes, of which 10.0 kg is overfill | 1,010.0 | 201.8 |
| **Out:** residue in vessel and lines | 20.8 | 4.2 |
| **Out:** start-up product and rejected tubes | 10.4 | 2.1 |
| **Out:** dust to filter | 0.2 | 0.2 |
| **Total out** | **1,041.4** | **208.3** |
| **Residual** (in − out) | **0.0** | **0.0** |

- The balance closes **by construction**, because the charge is calculated from the losses. It does not support the loss rates.
- **Tubes:** 17,544 good and 181 rejected, if all of the 10.4 kg is lost in filled tubes. At 10 g each (ASSUMED) that is
  177 kg. As a rough check, the seller lists about 0.284 lb for its 4 oz product [12]. This leaves about 15 g for the
  larger empty tube (*calculated*).

**Is 2 % residue reasonable?** A 1,000 kg batch at 1.03 kg/L (*calculated* from [15] to [17]) fills a vessel 1.07 m wide and
1.07 m deep. That wets 4.5 m². A 2 mm film (ASSUMED) holds 9 kg, or 0.9 %. Ten metres of 50 mm pipe (ASSUMED) holds 20 kg,
or 2.0 %. The reference case thus needs a scraper and recovery of about half the pipe contents. **The pipe matters more than the wall.**

| Case | Residue | Rejects | Overfill | Charge, kg | Residue to waste, kg |
| --- | ---: | ---: | ---: | ---: | ---: |
| Low | 1.0 % | 0.5 % | 0.5 % | 1,020.5 | 10.2 |
| **Reference** | **2.0 %** | **1.0 %** | **1.0 %** | **1,041.4** | **20.8** |
| High | 3.0 % | 3.0 % | 2.0 % | 1,085.3 | 32.6 |

## Heating and cooling (calculated)

ASSUMED: feeds at 20 °C, constant heat capacities, no losses, and the full melting heat both ways. Petrolatum is already partly
liquid at 20 °C and partly solid at 30 °C, so both melting terms are upper values.

| Material | Heat capacity, kJ/(kg K) | Melting heat, kJ/kg | Heat to 75 °C, MJ | Cooling to 30 °C, MJ |
| --- | ---: | ---: | ---: | ---: |
| Petrolatum, 676.9 kg | 2.00 (0.478 Btu/(lb °F)) [15] | 54.3 [18, para. 0052, table] | 74.5 + 36.8 | 61.0 + 36.8 |
| Mineral oil, 156.2 kg | 2.04 (0.487 Btu/(lb °F)) [16] | none | 17.5 | 14.3 |
| Zinc oxide, 208.3 kg | 0.497 (40.42 J/(mol K) at 298 K) [17] | none | 5.7 | 4.7 |
| **Sum per tonne of net product** | | | **134.5** (37 kWh) | **116.7** |

- **Homogenising adds heat to remove.** Its 25 MJ per tonne raises the cooling load to about 142 MJ.
- **Cooling time.** One batch gives off 136 MJ: 112 from the ointment and 24 from the homogeniser. With 4.5 m² of jacket, water at 10 °C and
  100 W/(m² K) (all ASSUMED), the mean temperature difference is 38 K and the rate 17 kW. That takes 2.2 h. The coefficient of
  a stiffening ointment is **OPEN** and may be lower.
- Real heat use, with hot holding of base and heat loss from pipes, is **OPEN**.

## Electricity

| Use | kWh per tonne | Basis |
| --- | ---: | --- |
| Homogeniser | 6.9 | 10 kW for 20 min on 500 kg [9, Table 3], times 1.041. An emulsion vessel, not this ointment |
| Anchor stirrer | 20.8 | 5 kW for 4 h per batch, ASSUMED |
| Tube filler and sealer | 25 | 5 kW at 60 tubes a minute for about 4.9 h, ASSUMED |
| Colloid mill, vacuum pump, pumps, chiller, compressed air | **OPEN** | |
| Ventilation of clean production rooms | **OPEN** | Could exceed all the lines above |

No measured electricity figure for an ointment plant was found. Do not add these lines up as a plant total.

## Cleaning and waste

ASSUMED per 1,000 kg batch: scrape out, then two hot washes with 1 % detergent and two hot rinses of 500 kg each, all heated
from 15 to 70 °C. Drying air is left out.

| Per tonne of net product (*calculated*) | Value |
| --- | ---: |
| Water, 2,000 kg × 1.041 | 2,083 kg |
| Detergent, 1 % of the two washes | 10.4 kg |
| Heat, 2,083 × 4.18 × 55 (heat capacity ASSUMED) | 479 MJ |
| Zinc in the water if all residue is washed out, 4.16 kg ZnO × 0.803 | 3.3 kg, or about 1,600 mg/L |

- **This wash water may not go to the sewer.** The Sheffield draft permit requires water from cleaning zinc oxide tanks to be
  collected and taken away by a licensed hauler [4, PDF p. 6]. That could mean about 2.1 t of hauled liquid per tonne of product.
- **Dry recovery comes first.** Scraping and pigging reduce the zinc, the detergent and the lost product together.
- **Fewer washes help.** One wash after five batches of the same product cuts water to about 420 kg and heat to about 96 MJ
  per tonne. Whether validated cleaning allows this is **OPEN**.
- EPA says that wastewater from ointment production comes from equipment cleaning [19, section 3.4.2.4, PDF p. 79].
  Water volumes per batch are **OPEN**.
- Following [ADR 0035](../adr/0035-batch-processes-on-a-dedicated-train.md), count washes between batches of this product.
  Leave out changeovers to other products.
- Rejects (10.4 kg plus tubes) and recovered residue go to waste treatment. Reuse in later batches is **not** assumed.

## Links to the library

`coverage.yaml`, `chemicals/chemicals.yaml`, `processes/` and `lci/open/` have no ointment or cream entry.

| Need | Library record | Status |
| --- | --- | --- |
| Zinc oxide, 208 kg/t | [`zinc-oxide-zinc-metal-indirect-process`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/inorganics-gases-fertilisers.yaml) | Usable for screening. Pharmaceutical purification is not included |
| White petrolatum, 677 kg/t | none | **Gap, and the largest feed.** `paraffin-wax-slack-wax-hydrofinishing` is a possible proxy. [#1267](https://github.com/ChemE-as-Code/process-library/issues/1267) covers waxes |
| Mineral oil, 156 kg/t | `white-mineral-oil` in [`lci/mappings.yaml`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/mappings.yaml) | Proxy from [lube-base-oils-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/lube-base-oils-1). The last hydrotreating step is not counted |
| Laminate tube, 177 kg/t | [`polyethylene-film`, `plastic-injection-moulded-part`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/plastics-conversion.yaml) and [`aluminium-semis-rolled`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/metals-alloys.yaml) | Parts only. Layer masses and tube making are a gap |
| Cleaning water | [`water-tap`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/water.yaml) | Final rinse quality is **OPEN** |
| Oily zinc wash water | none that fits | `wastewater-treatment` is for biological treatment. Do not use it for this stream without a check |
| Rejects and residue | [`incineration-c60` or `incineration-c75`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/waste-treatment.yaml) | Candidates by carbon content. Fate of the zinc is **OPEN** |

**Shared steps.** The [toothpaste brief](1638-toothpaste.md) has the same powder wetting, vacuum mixing and tube filling, but in
water. The [cleaning brief](1460-bioprocess-medium-cip-sip.md) gives a way to count cleaning cycles. Its solutions suit
water-soluble soils and do not transfer to petrolatum. Skin care
([#1240](https://github.com/ChemE-as-Code/process-library/issues/1240)) and cosmetics
([#1317](https://github.com/ChemE-as-Code/process-library/issues/1317)) could reuse the melting, cooling and filling steps.

## Rules for making and releasing the product

- **United States:** over-the-counter monograph M016 covers zinc oxide at 1 to 25 % [20, item (u)]. 21 CFR Part 211 sets
  manufacturing practice, for example for equipment cleaning (211.67), yield calculation (211.103), in-process control
  (211.110), release testing (211.165) and stability (211.166) [21].
- **Scale-up:** FDA has guidance for changes to semi-solid products after approval, including batch size [22, PDF p. 17].
  Whether it applies to a monograph product is **OPEN**.
- **European Union:** Directive 2001/83/EC requires a manufacturing authorisation for medicinal products [23, Article 40].
  Whether a given zinc oxide product is a medicine, a medical device or a cosmetic there is **OPEN**.
- **Release tests** would cover zinc oxide content, uniformity, particle size, consistency, microbial quality and fill weight
  (our list). Limits are in the pharmacopoeias, which were not used here.

## Hazards

**Not assessed.** This list shows what a hazard study should start from.

- **Hot petrolatum and oil.** Flash points are 182 to 221 °C (360 to 430 °F) for petrolatum [15, item 4.1] and 193 °C (380 °F) for
  mineral oil [16, item 4.1], against 75 °C in the vessel. Heater surface temperature and overheating still need limits. The melt can cause burns.
- **Zinc oxide dust.** The US limits are 15 mg/m³ total and 5 mg/m³ respirable dust [24, Table Z-1]. Dose it under extraction or by vacuum.
- **Oil mist.** The US limit is 5 mg/m³ [24, Table Z-1].
- **Zinc in water.** The aquatic hazard class of zinc oxide was not checked in a primary source: **OPEN**. Keep it out of drains.
- **Petrolatum purity.** Aromatic residues depend on refining. Ask suppliers for the full refining history.
- **Machines:** rotating mill, stirrer and tube sealer, and vessel entry for cleaning.

## Open questions

**Blocking a Tier 1 entry**

1. A dataset for white petrolatum, 65 % of the product.
2. Weighed empty tube and its layers.
3. Real residue, reject and overfill rates from an ointment line.
4. Cleaning water, temperature, detergent and washes per batch.
5. A second source for the 65 to 15 split between petrolatum and mineral oil.

**Blocking a Tier 2 entry**

1. A named line with batch size, cycle time, tubes per minute and yearly tonnes.
2. Flow behaviour of the slurry, and of the ointment between 75 and 30 °C.
3. Heat transfer coefficient while the ointment stiffens, and the cooling rate the product needs.
4. Particle size before and after milling, and whether vacuum is needed.
5. Measured electricity, including room ventilation.
6. Treatment of the oily zinc wash water.

## Source register

Opened on 2026-12-29. Only single facts are used, restated in our own form. No text, table or figure is copied. No open licence
was found or claimed for company pages, labels, patents or the 1972 article, which are cited for facts only.

| No. | Source | Location used | Type and reuse |
| --- | --- | --- | --- |
| 1 | WHO Collaborating Centre for Drug Statistics Methodology, [ATC/DDD Index, D02AB](https://atcddd.fhi.no/atc_ddd_index/?code=D02AB), 2026; also [D11A](https://atcddd.fhi.no/atc_ddd_index/?code=D11A) and [D11AC](https://atcddd.fhi.no/atc_ddd_index/?code=D11AC) | Group codes, names and scope | Web pages. Codes and scope only |
| 2 | DailyMed, [Quality Choice Zinc Oxide 20 % ointment](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=262f8cab-c7b8-b07e-e063-6294a90a1289), NDC 83324-052, version 1, 5 November 2024 | Active and inactive ingredients, strength, package, manufacturer | Company label on a US government site. Facts only |
| 3 | DailyMed, [CVS Zinc Oxide ointment](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=d67533b1-ae3f-4c9a-a6c9-a742290c90e9), 11 November 2024 | As above | As above |
| 4 | Connecticut DEEP, [Draft permit SP0002442, Sheffield Pharmaceuticals](https://19january2021snapshot.epa.gov/sites/static/files/2017-06/documents/draftctsp0002442permit.pdf), 2017, archived by US EPA | PDF p. 6, section 4(E); PDF p. 13, nature of business; PDF p. 15, zinc oxide paragraph | State agency document. Facts only. Final version not read |
| 5 | Stirn and Carstensen, American Cyanamid, [US 2,804,421](https://patentimages.storage.googleapis.com/pdfs/US2804421.pdf), 1957 | 3:34–51, Example 1 | Patent, another active. Facts only |
| 6 | Dr. Kade, [Contract manufacturing](https://www.kade.de/en/company/contract-manufacturing/) | Manufacturing section | Company statement |
| 7 | DPT Laboratories, [Company profile](https://www.pharmaceutical-technology.com/contractors/contract/dpt-laboratories) | Manufacturing services list | Company statement on a trade site |
| 8 | UPM Pharmaceuticals, [Semi-solid dosage](https://www.pharmaceutical-tech.com/products/upm-pharmaceuticals/semi-solid-dosage) | Operations paragraph. The page writes "kilogram units", read here as kilograms | Company statement on a trade site |
| 9 | Tamburic et al., [Sustainability by Reduced Energy Consumption during Manufacturing: The Case of Cosmetic Emulsions](https://doi.org/10.3390/cosmetics10050132), Cosmetics 10, 132, 2023 | Table 3, p. 5 | Article, CC BY 4.0 |
| 10 | Redmond and Haltenberger, The Design of a Continuous Manufacturing Process for an Oil-in-Water Cosmetic Cream, J. Soc. Cosmet. Chem. 23, 637–655, 1972 | [p. 647](https://library.scconline.org/v023n10/55) and [pp. 651–652](https://library.scconline.org/v023n10/59) | Article, copyright. Facts only |
| 11 | Patil and Van Buskirk, Ortho Pharmaceutical, [US 4,299,501](https://patentimages.storage.googleapis.com/pdfs/US4299501.pdf), 1981 | 3:29–33 | Patent. Facts only |
| 12 | Vive Health, [20 % Zinc Oxide Ointment](https://www.vivehealth.com/products/zinc-oxide-20) | Material and weight lines | Seller page. Facts only |
| 13 | DailyMed, [Nivagen Zinc Oxide ointment](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=7b42655b-2163-4637-9f5d-1d2efa1bdf1d), NDC 75834-170 | Inactive ingredients | As 2 |
| 14 | Chow et al., [Influence of Manufacturing Process on the Microstructure, Stability, and Sensorial Properties of a Topical Ointment Formulation](https://doi.org/10.3390/pharmaceutics15092219), Pharmaceutics 15, 2219, 2023 | Section 2.2, steps 1 to 7; Table 2 | Article, CC BY 4.0. Laboratory scale, another recipe |
| 15 | US Coast Guard CHRIS sheet, [Petrolatum](https://m.cameochemicals.noaa.gov/chris/PTL.pdf), June 1999 | Items 4.1, 9.7 and 9.21 | US government work |
| 16 | US Coast Guard CHRIS sheet, [Oils, miscellaneous: mineral](https://m.cameochemicals.noaa.gov/chris/OMN.pdf), June 1999 | Items 4.1, 9.7 and 9.21 | US government work |
| 17 | Robie and Hemingway, [USGS Bulletin 2131](https://pubs.usgs.gov/bul/2131/report.pdf), 1995 | Zincite: heat capacity at 298.15 K, printed p. 227 (PDF p. 233); molar volume, PDF p. 56 | US government work |
| 18 | Lips and Litvin, [US 2013/0183360 A1](https://patentimages.storage.googleapis.com/00/6a/b7/cfae737c9f14ad/US20130183360A1.pdf), 2013 | Table after para. 0052, white petrolatum control | Patent application. One sample, facts only |
| 19 | US EPA, [Development document for pharmaceutical manufacturing, EPA-821-R-98-005](https://www.epa.gov/sites/default/files/2015-11/documents/pharmaceutical-manufacturing_dd_1998.pdf), 1998 | Section 3.4.2.4, PDF p. 79 | US agency report. Qualitative use only |
| 20 | US FDA, [Order OTC000005, monograph M016](https://www.accessdata.fda.gov/drugsatfda_docs/omuf/Order/Final%20Administrative%20Order%20OTC000005_M016-Skin%20Protectant%20Drug%20Products%20for%20OTC%20Human%20Use.pdf), 2021 | List of active ingredients, items (u) and (v) | US government work |
| 21 | [21 CFR Part 211](https://www.ecfr.gov/current/title-21/chapter-I/subchapter-C/part-211), as of 23 December 2026 | Sections named in the text | US government work |
| 22 | US FDA, [SUPAC-SS guidance for nonsterile semisolid dosage forms](https://www.fda.gov/media/71141/download), 1997 | PDF p. 17, section V | US government work |
| 23 | [Directive 2001/83/EC](https://www.legislation.gov.uk/eudr/2001/83/article/40) | Article 40 | EU law, UK archive copy. Later changes not checked |
| 24 | [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000), as of 23 December 2026 | Table Z-1, zinc oxide and mineral oil mist | US government work |

**Not read:** the three [Ullmann](https://doi.org/10.1002/14356007) chapters named in the issue. No content or values from them are
used. No licensed database was used.
