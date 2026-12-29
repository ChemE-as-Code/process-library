# Shoe polish: black solvent wax paste in a 50 ml tin

[Issue #821](https://github.com/ChemE-as-Code/process-library/issues/821) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** Calculation maturity is not assessed and no process ID is reserved.

**Recommendation: model black, water-free wax paste, filled hot into a 50 ml tinplate tin.** Waxes are melted,
dyed, let down with a resin solution in turpentine and mineral spirits, poured and cooled. There is no reaction.
Per tonne of polish the recipe needs about 1,020 kg of ingredients, loses about 10 kg of solvent to air and needs
about 218 MJ of ideal heat. The loss rates behind these figures are assumptions. No plant data were found for this
product alone.

Letters in brackets refer to the [source register](#source-register). Patents are cited as column:line. **ASSUMED**
marks our own choices, *calculated* marks our arithmetic, and **OPEN** marks what we could not source.

## Product and boundary

| Item | Reference case | Basis |
| --- | --- | --- |
| Form | Water-free wax paste, sets to a hard cake | Patent process [A, 4:27–52] |
| Sales grade | Black consumer paste for smooth leather | Choice. A producer sells this type in many shades [C] |
| Pack | 50 ml round tinplate tin with press-on lid | 50 ml from [C]; tin type ASSUMED |
| Net content | 40 g per tin | *Calculated*: 50 ml × 0.80 g/cm³, see below |
| Functional unit | **1,000 kg of net polish, in 25,000 filled and closed tins, at the factory gate** | *Calculated*: 1,000 kg / 0.040 kg |
| Container | **Inside** the boundary as a purchased finished tin, 18.8 g each | Mass *calculated* from ASSUMED dimensions |

- **Net content is uncertain.** Safety data sheets give 0.77 to 0.80 g/cm³ for Saphir paste [D, p. 5] and 0.8 for
  Kiwi [E, p. 5]. Ideal mixing of the recipe below gives about 0.86 g/cm³ (*calculated*; ASSUMED densities of
  0.95 for waxes and ester, 1.05 for resin and 1.2 for dye; solvents from [A, 4:15] and [H]). At 0.86 a tin holds 43 g
  and the unit needs about 23,100 tins. Weigh a real tin before Tier 1.
- **Tin mass:** 65 mm diameter, 17 mm body, 9 mm lid rim and 0.20 mm sheet (all ASSUMED) give 119.5 cm² of sheet.
  At 7.85 g/cm³ (ASSUMED) this is 18.8 g. Seams and curls are ignored.
- **Inside:** ingredient receipt, wax melting, resin dissolving, mixing, filling, cooling, closing, cleaning.
- **Outside:** making the ingredients and the tin (upstream datasets), distribution, use and disposal. Labels,
  cartons and pallets are left out and OPEN.
- **The use phase matters.** The solvent evaporates after the polish is applied [B, 3:5–9], so about 649 kg per tonne
  is released later by the user. A gate result does not show this.

### Forms not chosen

| Form | Why not now |
| --- | --- |
| Emulsion cream (water and solvent) | Needs an emulsifying step and a second recipe. No complete, usable recipe for a shoe cream was found in this pass. Best second variant |
| Liquid (polymer and wax dispersion) | A different product: cold blending of purchased dispersions. Grangers fills it on a separate cold line [G]. The burden sits in dispersions that the library would first need |
| Petroleum-jelly soft paste | A complete recipe exists, 73.5 % petroleum jelly [K, col. 2], but no producer was identified |

The patent [B] calls its product "shoe cream", but it is water-free and belongs to the chosen form.

## Commercial evidence

| Source | What it proves | What it does not prove |
| --- | --- | --- |
| **Avel**, Magnac-Lavalette, France, maker of Saphir | The importer named in the issue states that Avel makes its products [L]. Avel melts waxes in solvent, then colours them [F1]. A 2025 report gives 1,100 t of products a year [F2] | The tonnage covers **all** products, not paste in tins. Batch size, yield and solvent loss are OPEN |
| **Saphir Pâte de Luxe** safety data sheet, 2015 | Over 20 and under 30 % turpentine, over 50 and under 75 % C9–C11 hydrocarbons [D, p. 2] | The rest of the recipe. The sheet may be out of date |
| **Grangers**, Alfreton, UK, maker of Cherry Blossom | Steam-jacketed mixing pots, about one hour of heating, a sample check, pumping, cooling, then machine filling into tins. About 1.2 million pieces a month of all kinds in 2016 [G] | Share of paste tins, tonnes, energy |
| **S.C. Johnson**, Kiwi black paste, 2015 | A different modern grade: 30 to 60 % hydrotreated light distillate, 10 to 30 % paraffin and hydrocarbon waxes, 5 to 10 % chlorinated solvent (CAS 98-56-6) [E, p. 2] | The exact recipe. The factory is not named |

The product is commercial, and at least two named factories make it. **The capacity of a paste line is OPEN.**

## Recipe

The base is Example 1 of US 2,776,268, which sums to 100.00 % as printed [A, 4:61–75]. One change is **ASSUMED**: the
0.25 % nitrobenzene is replaced by mineral spirits. Nitrobenzene has a workplace limit of 1 ppm with a skin
notation, and NIOSH describes its smell as like paste shoe polish [J]. We take it to be there as an odorant and leave it out.

| Ingredient | wt% | Role |
| --- | ---: | --- |
| Carnauba wax | 5.00 | Hard, glossy wax |
| Ouricury wax | 3.50 | Hard wax |
| Candelilla wax | 8.25 | Hard wax |
| Paraffin wax, melting at 54 to 57 °C (130 to 135 °F) | 10.00 | Mineral wax |
| Glycerol monostearate, 90 % pure | 2.25 | Helps dissolve the dye |
| Terpene phenolic resin | 3.00 | Film former |
| Sulfate wood turpentine | 30.30 | Solvent |
| Mineral spirits (Stoddard solvent) | 34.97 | Solvent; 34.72 + 0.25 |
| Soya lecithin | 0.03 | Dispersant |
| Spirit-soluble nigrosine | 2.70 | Black dye |
| **Sum** | **100.00** | Waxes 26.75, solvents 65.27 |

**Is it still representative?** The recipe dates from 1952, so we compared it with two later sources:

- A 1980 patent has 26.1 % waxes and wax additives, 33.5 % turpentine and 40.0 % petroleum benzin [B, 4:20–38]. Its solvent share is 73.5 %.
- The minimum solvent content on the Saphir sheet is above 70 % (over 20 plus over 50) [D, p. 2]. Our 65.3 % is lower, so
  the recipe is similar in type but **not** the Saphir formula.
- Avel reports up to 32 % waxes in its polishes [F2].

## Process outline

| Step | Conditions | Source |
| --- | --- | --- |
| 1. Melt waxes and ester in a stirred, jacketed kettle | Then add dye and heat to 104 to 121 °C | [A, 4:30–35] |
| 2. Cool the melt and add lecithin | 90 to 93 °C | [A, 4:35–37] |
| 3. Cool further | 80 to 83 °C | [A, 4:37–39] |
| 4. Dissolve the resin in the solvents in a second vessel | Heat to 70 to 73 °C, cool to 20 to 25 °C | [A, 4:39–44] |
| 5. Add the solution to the melt while stirring | Batch ends at 43 to 52 °C | [A, 4:44–49] |
| 6. Reheat and pour into tins | 52 to 57 °C | [A, 4:49–51] |
| 7. Cool in air or in a tunnel, then close | Order from a patent on wax polish [N, p. 1 left, p. 2 left] | Cooling time OPEN |

- **A later patent confirms the pattern.** It melts at 100 to 110 °C in steam or electric jacketed tanks, adds
  room-temperature solvent at 70 to 80 °C [B, 3:51–66], cools to 28 to 33 °C and pours at 38 to 45 °C [B, 4:1–12]. It adds the
  solvent cold, which would save the heating in step 4 if the resin still dissolves.
- **Cooling affects quality.** For a paraffin and carnauba paste, S.C. Johnson poured just above the setting point,
  let the cans rest for about three hours [M, 3:1–11] and found that turbulence during cooling made the paste too soft
  [M, col. 3–4]. Three hours of standing means a long tunnel or a holding area.
- **Closing after cooling** means open tins lose solvent. A visitor to Avel also saw hot filling, controlled cooling
  and then closing, for polish in jars [F3].

## Mass balance (calculated)

ASSUMED: 1.5 % of the charged solvent evaporates; 1.0 % of the charge is lost as filling and cleaning waste with
the recipe's composition; 0.5 % of the tins are scrapped. The solvent figure is the middle of the 1 to 2 % that EPA gives for
well-controlled **paint** making near room temperature [O, p. 6.4-1]. Polish is poured hot, so it may lose more.

Charge = 1,000 / (1 − 0.015 × 0.6527 − 0.010) = **1,020.19 kg**.

| Stream | kg per 1,000 kg net polish |
| --- | ---: |
| **In:** carnauba, ouricury and candelilla wax | 51.01 + 35.71 + 84.17 = 170.89 |
| **In:** paraffin wax | 102.02 |
| **In:** glycerol monostearate | 22.95 |
| **In:** terpene phenolic resin | 30.61 |
| **In:** turpentine | 309.12 |
| **In:** mineral spirits | 356.76 |
| **In:** lecithin | 0.31 |
| **In:** nigrosine | 27.55 |
| **Total in** | **1,020.21** |
| **Out:** polish in tins | 1,000.00 |
| **Out:** solvent to air, 0.015 × 0.6527 × 1,020.19 | 9.99 |
| **Out:** filling and cleaning waste, 0.010 × 1,020.19 | 10.20 |
| **Total out** | **1,020.19** |
| **Residual** (in − out) | **0.02**, rounding only |

- The balance closes **by construction**, because the charge is calculated from the losses. It is not evidence for
  the loss rates.
- **Tins:** 25,000 filled plus 126 scrapped, or 471 kg in, 469 kg out with the product and 2 kg of scrap. That is
  0.47 kg of tinplate per kg of polish, so the tin mass deserves a real measurement.
- The polish holds 64.9 % solvent after evaporation, against 65.3 % in the recipe. No top-up is modelled.
- Cleaning solvent and water are OPEN. The waste line covers only product left in equipment.

| Case | Solvent evaporated | Waste | Charge, kg | Solvent to air, kg |
| --- | ---: | ---: | ---: | ---: |
| Low | 1.0 % | 0.5 % | 1,011.7 | 6.6 |
| **Reference** | **1.5 %** | **1.0 %** | **1,020.2** | **10.0** |
| High | 2.0 % | 2.0 % | 1,034.2 | 13.5 |
| Hot, open filling | 5.0 % | 1.0 % | 1,044.5 | 34.1 |

As a second reference point, EPA's uncontrolled factor for paint is 15 kg of organic compounds per tonne of product
[O, Table 6.4-1].

## Energy

**Property values.** Waxes are treated as paraffin: 2.10 kJ/(kg K) solid, 2.49 kJ/(kg K) liquid and 189 kJ/kg fusion, melting
at 60 °C, the values used in the [candle brief](884-candles.md) from [P, Tables 1 and 3]. Solvents and resin use liquid
n-decane, 315.46 J/(mol K) at 298.15 K [Q] or 2.217 kJ/(kg K). Ester, lecithin and dye are counted with the liquid wax
value and no fusion heat. All of these substitutions are ASSUMED; hard waxes melt higher than 60 °C. Feeds arrive at 20 °C,
and midpoints of the patent's temperature ranges are used.

| Heating, per 1,000 kg polish (*calculated*, no losses) | Arithmetic | MJ |
| --- | --- | ---: |
| Heat and melt 272.9 kg wax to 112.5 °C | 272.9 × (2.10 × 40 + 189 + 2.49 × 52.5) | 110.2 |
| Heat 50.8 kg ester, lecithin and dye | 50.8 × 2.49 × 92.5 | 11.7 |
| Heat 696.5 kg resin solution to 71.5 °C | 696.5 × 2.217 × 51.5 | 79.5 |
| Reheat the batch from 47.5 to 54.5 °C | (323.7 × 2.49 + 696.5 × 2.217) × 7 | 16.5 |
| **Total heating** | | **217.9** (60.5 kWh) |

Cooling needs about 233 MJ: 25 for the melt (112.5 to 81.5 °C), 76 for the resin solution (71.5 to 22.5 °C) and
133 for the poured paste down to 20 °C, including solidification of all the wax.

- **Independent check.** Mixing the melt at 80 to 83 °C with solution at 20 to 25 °C gives 41 to 45 °C (*calculated*,
  no wax solidifying). The patent reports 43 to 52 °C [A, 4:48–49]. The upper end fits if up to about half of the wax
  solidifies and releases heat. The heat data are therefore plausible, not proven.
- Remelting any wax that solidified in step 5 adds to the reheat. With 30 % solid it would add 15 MJ.
- With cold solvent added directly, as in [B], the 79.5 MJ would drop out.
- **Real heat use is OPEN.** Losses from kettles, pipes and hot holding may exceed these small duties.
- **Electricity is OPEN.** Mixers, pumps, filler, cooling tunnel, chiller and ventilation have no source.

## Links to the library

`coverage.yaml`, `chemicals/chemicals.yaml`, `processes/` and `lci/open/` have no shoe polish entry.

| Feed | Library record | Status |
| --- | --- | --- |
| Paraffin wax | [`paraffin-wax-slack-wax-hydrofinishing`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/chemicals-organics-b3.yaml) | Screening only, built on vacuum gas oil as a proxy. No process; see [#1267](https://github.com/ChemE-as-Code/process-library/issues/1267) |
| Carnauba, ouricury, candelilla wax | none | **Gap**, 171 kg/t. Farming and extraction data are needed |
| Turpentine | [`turpentine-sulfate-digester-relief`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/chemicals-organics-b3.yaml) | Usable for screening. Crude grade; sulfur removal is not modelled. [Brief 1536](1536-pinene-terpene-chemicals.md) covers pinene chemistry, not this product |
| Mineral spirits | none | **Gap**, 357 kg/t, the largest feed. [refinery-distillation-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/refinery-distillation-1) makes a kerosene cut, which would be a proxy. `aromatic-solvent-naphtha-c9-distillation` is aromatic and unsuitable |
| Terpene phenolic resin | none | **Gap.** `hydrocarbon-resin-c9-cationic-polymerisation` ([brief 1523](1523-hydrocarbon-resins.md)) is a different resin and only a proxy |
| Glycerol monostearate | none | **Gap.** [glycerol-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/glycerol-1) could supply the glycerol; stearic acid is missing |
| Lecithin | none | **Gap**, 0.3 kg/t, negligible mass |
| Nigrosine | none | [Brief 861](861-azine-dyes.md) defines the same spirit-soluble dye, but no dataset exists |
| Tin | [`tinplate`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/steel-routes.yaml) | Sheet only. Stamping, lacquer and scrap are a gap |
| Polish waste | [`incineration-c75` or `incineration-c90`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/waste-treatment.yaml) | Candidates by carbon content. The match is OPEN |

The [candle brief](884-candles.md) shares paraffin melting, hot filling and cooling, and the same paraffin gap. The
solvent, the dye and the fire hazard are new here. Mineral spirits and the plant waxes should come before a polish entry,
because they and the turpentine make up most of the feed.

## Safety and emissions

- **The paste is poured above the flash point of its solvents.** Pouring is at 52 to 57 °C [A, 4:49–51]. The flash point is
  35 °C (95 °F) for turpentine and 39 to 43 °C (102 to 110 °F) for Stoddard solvent [H, I]. Kiwi paste itself flashes at
  35.6 °C [E, p. 5]. Kettles, filler and cooling line need closed or extracted equipment, earthing and equipment
  rated for explosive atmospheres (our recommendation).
- **The let-down step is the worst point.** Solvent enters a melt at 80 to 83 °C. Interlock the melt temperature before
  the solvent valve opens (our recommendation).
- **Ventilation, screening.** The 10.0 kg of vapour is about 1.7 m³ at 20 °C (138 g/mol ASSUMED). Keeping it below a
  quarter of turpentine's lower explosive limit of 0.8 % [H] takes about 870 m³ of air per tonne, evenly mixed. Peaks
  and exposure limits will need more.
- **Exposure:** turpentine 100 ppm and Stoddard solvent 350 mg/m³ as NIOSH time-weighted limits [H, I]. Turpentine also
  sensitises skin [D, p. 2].
- **Transport:** the Saphir sheet classes the paste as a flammable solid, UN 3175 [D, p. 8].
- **California would not allow this recipe.** The limit for footwear care products is 55 % volatile organic compounds
  for solids and 15 % for other non-aerosol forms [R, PDF p. 83]. Turpentine and Stoddard solvent boil below the 216 °C exemption
  point [H; A, 4:12–14; R, PDF pp. 60–61], so all 65.3 % counts. Kiwi reports 2.8 % [E, p. 6]. Its chlorinated solvent is
  exempt [R, PDF p. 74]; heavier distillate is probably the other reason (our inference). A low-emission grade is therefore a different recipe.
- **EU plant limits:** the solvent rules for making coatings, varnishes, inks and adhesives start above 100 t of solvent a year. They
  allow total emissions of 5 % of solvent input up to 1,000 t and 3 % above that [S, Part 2, row 17]. Whether polish counts as such a
  mixture is OPEN. A plant making 1,000 t/a of this paste would use about 666 t/a of solvent.
- **Solvent recovery or abatement in polish plants is OPEN.**

## Open questions

**Blocking a Tier 1 entry**

1. Weighed net content and empty mass of a real 50 ml tin.
2. Datasets for mineral spirits, carnauba, ouricury and candelilla wax, and terpene phenolic resin.
3. Solvent loss and filling waste from a hot-fill polish or paste wax plant.
4. Measured heat and electricity per tonne.
5. A current recipe. This one is from 1952, and ouricury wax or this resin may no longer be used.

**Blocking a Tier 2 entry**

1. A named paste line with batch size, tins per minute, operating hours and yearly tonnes.
2. Cooling time and tunnel air conditions, and when the lid goes on.
3. Heat capacity, melting range and fusion heat of the real wax blend, and wax solubility in the solvent.
4. Cleaning between colours, vapour treatment and waste route.
5. Whether EU solvent rules apply, and which consumer limits apply in the chosen market.
6. A product standard. The Indian standard IS 1746 for shoe polish paste exists but was not read.

## Source register

Opened on 2026-12-29. Only single facts are used, restated in our own form; no text, table or figure is reproduced. No open
licence was found or claimed for the company sheets, web pages and press articles. US patents and US agency pages are
cited for facts.

| Source | Locator used | Type |
| --- | --- | --- |
| **A** Morrill and Landwerlen, The Best Foods, Inc., [US 2,776,268](https://patents.google.com/patent/US2776268), Leather paste polish containing wax and a monoglyceride, 1957 | 4:11–15 (solvent), 4:27–52 (process), 4:61–75 (Example 1) | Patent, not plant data |
| **B** Müller and Tailfer, Degussa, [US 4,208,213](https://patents.google.com/patent/US4208213), Shoe cream polish composition, 1980 | 3:5–9, 3:51–68, 4:1–12, 4:20–43 (Example 1) | Patent, not plant data |
| **C** Saphir, [Pâte de Luxe](https://saphir.com/products/pate-de-luxe) | Pack size, shades, wax types | Producer page |
| **D** Avel, [Safety data sheet, Pâte de Luxe Saphir](https://skindhuset.dk/upload_dir/shop/Pate-de-Luxe-Saphir.pdf), revision 2, 22 June 2015 | pp. 2, 5 and 8 | Producer sheet, hosted by a retailer |
| **E** S.C. Johnson, [Safety data sheet, Kiwi Shoe Polish – Black](https://www.webstaurantstore.com/documents/sds/721672873_sds.pdf), version 1.0, 14 April 2015 | pp. 2, 5 and 6 | Producer sheet, hosted by a retailer |
| **F1** France 3 Nouvelle-Aquitaine, [Report on Avel](https://france3-regions.franceinfo.fr/nouvelle-aquitaine/charente/angouleme/societe-du-sud-charente-perpetue-vieille-tradition-fabrication-cire-chaussures-1500823.html), 25 June 2018 | Statement of the company chemist | Press |
| **F2** France 3 Nouvelle-Aquitaine, [Report on Avel](https://france3-regions.franceinfo.fr/nouvelle-aquitaine/charente/angouleme/nous-suivons-des-recettes-des-annees-20-le-cirage-un-produit-de-luxe-a-succes-cette-entreprise-est-une-vitrine-du-savoir-faire-a-la-francaise-3094984.html), 22 January 2025 | Yearly tonnage, highest wax share | Press |
| **F3** Les Indispensables, [Visit to Avel](https://www.lesindispensablesparis.com/mode/saphir), 28 October 2025 | Filling and cooling paragraphs | Press |
| **G** Mosley, Great British Life, [Inside the Alfreton factory](https://www.greatbritishlife.co.uk/magazines/derbyshire/22631696.inside-alfreton-factory-uks-shoe-polish-manufacturer/), 26 September 2016 | Blending, filling and output paragraphs | Press |
| **H** NIOSH Pocket Guide, [Turpentine](https://www.cdc.gov/niosh/npg/npgd0648.html) | Boiling range, density, flash point, explosive limit, exposure limit | US agency page, read as an archived copy |
| **I** NIOSH Pocket Guide, [Stoddard solvent](https://www.cdc.gov/niosh/npg/npgd0569.html) | Flash point, exposure limit | As above |
| **J** NIOSH Pocket Guide, [Nitrobenzene](https://www.cdc.gov/niosh/npg/npgd0450.html) | Exposure limit, physical description | As above |
| **K** Lee, [US 4,804,413](https://patents.google.com/patent/US4804413), Shoe polish composition, 1989 | Col. 2, composition table | Patent |
| **L** Saphir India, [About us](https://www.saphirindia.com/pages/about-us) (link in the issue) | Manufacturer statement | Importer page |
| **M** Pressing, Lawless and Pettibone, S.C. Johnson, [US 2,592,466](https://patents.google.com/patent/US2592466), Process for the preparation of paste wax, 1952 | 3:1–11, col. 3–4 | Patent; general paste wax, not shoe polish |
| **N** Kaufman, The Texas Company, [US 2,167,438](https://patents.google.com/patent/US2167438), Apparatus for manufacture of wax polishing compositions, 1939 | Text p. 1 left, p. 2 left | Patent; emulsion polish, used only for the order of cooling and closing |
| **O** US EPA, [AP-42, Section 6.4, Paint and Varnish](https://www.epa.gov/sites/default/files/2020-10/documents/c06s04.pdf), 1983, reformatted 1995 | p. 6.4-1; Table 6.4-1, rating C | US agency report; paint used as an analogue |
| **P** Ukrainczyk, Kurajica and Šipušić, [Thermophysical Comparison of Five Commercial Paraffin Waxes](https://hrcak.srce.hr/file/83716), Chem. Biochem. Eng. Q. 24 (2), 2010 | Tables 1 and 3, values as read for the candle brief | Journal article, free to read |
| **Q** NIST Chemistry WebBook, [Decane](https://webbook.nist.gov/cgi/cbook.cgi?ID=C124185&Units=SI&Mask=2) | Liquid heat capacity at 298.15 K, attributed there to Trejo, Costas et al., 1991 (not read) | Data page |
| **R** California Air Resources Board, [Consumer Products Regulation, final order](https://ww2.arb.ca.gov/sites/default/files/2023-01/Consumer%20Products%20Final%20Reg%20Order_1-20-2023.pdf), 2023, unofficial version | PDF pp. 60–61, 73–74 and 83 | Regulation; later changes not checked |
| **S** European Union, [Directive 2010/75/EU, Annex VII](https://www.legislation.gov.uk/eudr/2010/75/annex/VII) | Part 1, point 7; Part 2, row 17 | Legal text as of end 2020; later changes not checked |

**Not read:** the Ullmann chapter [Shoe Polishes](https://doi.org/10.1002/14356007.a23_575). Only the notes in the issue were
seen, and no content or values from it are used. No licensed database was used.
