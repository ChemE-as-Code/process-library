# Glass ceramics: lithium aluminosilicate cooktop panel

**Reference case proposed for [#757](https://github.com/ChemE-as-Code/process-library/issues/757)**: 1 t of finished black cooktop panels, 4 mm thick, from a rolled lithium aluminosilicate glass. The glass is crystallised to a β-quartz solid solution. The parent tracker is #174.

This is an unreviewed brief. No process ID is reserved, and tier, maturity and review status are not assessed. Numbers in parentheses such as (1) point to the [source register](#source-register). Every value without a source is **ASSUMED**, *calculated* here, or **OPEN**. Percentages are by mass.

**Main results:**

- **Raw materials: about 1,202 kg per tonne of panels**, including 94 kg of lithium carbonate. Of this, 191 kg leaves as gas in melting.
- **Glass melted: about 1.68 t per tonne of panels**, because 40% of the melt is returned scrap. This share is the middle of an industry range.
- **Melting energy: about 21 GJ per tonne of panels**, from one reported glass-ceramic furnace. The industry range gives 11–32 GJ.
- **Energy for the crystallisation kiln is OPEN.** Heating the glass alone takes about 0.9 GJ/t; no measured kiln value was found.

## Product and evidence

| Item | Choice | Evidence |
| --- | --- | --- |
| Product form | Flat panel, rolled, cut and edged, 4 mm | SCHOTT gives 4 mm for its CERAN cooktops (2). Reference glass was rolled to 4 mm (1, Table 3) |
| Target phase | β-quartz solid solution | Main crystal phase of the reference glass family (1) |
| Nucleating agents | 2.9% TiO₂ and 1.3% ZrO₂ | (1, Table 3, Example 8). The first nuclei are usually mixed TiO₂/ZrO₂ crystals (3) |
| Fining agent | 0.41% SnO₂, no arsenic or antimony | (1). SnO₂ can also take part in nucleation (3) |
| Colour | Oxides of vanadium, iron, chromium and cobalt, 0.15% in total | (1) |

**Industrial scale is established.** The EU glass reference document reports 55,000 t of glass ceramics made in 2005, with a capacity of 120,000 t/a (4, Table 1.13, p. 26). It names SCHOTT (Germany) and Keraglass (France) as the European melters (4, p. 27).

**Variants, not modelled:**

- **β-spodumene:** opaque or translucent cookware, from a similar glass crystallised at a higher temperature (scope notes in #757).
- **Pressed cookware:** same melt, different forming and scrap rate.
- **Cordierite, machinable mica and dental grades:** other compositions, each needing its own balance.
- **Lower-lithium glass:** 2.0–3.0% Li₂O (3, claim 1).

## Boundary

**Inside:** batch mixing, melting and fining, rolling, annealing, cutting and edging, crystallisation (ceramming), inspection and scrap return. **Outside:** mining and refining of raw materials, oxygen production, decoration, packing, transport and the finished cooktop appliance.

**Annealed "green" glass is a tradable intermediate.** European makers ship it and have it ceramised and decorated near the appliance maker (4, p. 27). A process entry should therefore keep melting and ceramming as separate blocks.

## Parent glass

The composition is Example 8 of a Eurokera patent. **It was melted in an industrial furnace** and then rolled, annealed and cut; the crystallisation was done on a sample (1, text before Table 3).

| Oxide | Share, % | Oxide | Share, % |
| --- | ---: | --- | ---: |
| SiO₂ | 65.163 | CaO | 0.48 |
| Al₂O₃ | 20.7 | Na₂O | 0.6 |
| Li₂O | 3.75 | K₂O | 0.23 |
| TiO₂ | 2.9 | MgO | 0.33 |
| ZrO₂ | 1.3 | SnO₂ | 0.41 |
| BaO | 2.5 | V₂O₅ + Fe₂O₃ + Cr₂O₃ + CoO | 0.147 |
| ZnO | 1.5 | **Sum** | **100.01** |

The balance scales the sum to 100%. An analysis of commercial cooktop glasses supports this family: it also found lithium, titanium, barium and tin (5).

## Heat treatment

Two stages are needed: **nucleation**, which forms many small seeds, and **crystal growth** at a higher temperature. The sources run nucleation either as a true hold or as a slow ramp.

| Programme | Nucleation | Crystal growth | Glass |
| --- | --- | --- | --- |
| **A. Matched to the reference glass** (1) | Ramp from 650 to 820 °C at 5 °C/min, **34 min** (*calculated*) | 15 °C/min to **920 °C, held 8 min** | Reference composition |
| **B. Two true holds** (3, Table 3, Example 4) | **765 °C, held 30 min** | **898 °C, held 15 min** | Similar lithium content (3.71% Li₂O), but clear and fined with arsenic |
| B, coloured glass (3, Table 4, Example 5) | 775 °C, held 30 min | 899 °C, held 15 min | Fined with tin, but only 2.85% Li₂O |
| Patent range (6) | 650–850 °C, 15 min to 4 h | 860–935 °C, 10 min to 2 h | Clear, tin-fined glasses |

- **Use programme A for the reference case.** It is the only one published for this exact glass.
- **Use programme B as the starting point if the kiln has two fixed-temperature zones.** It has not been shown on the reference glass, so it needs a trial.
- **Programme A takes about 49 min** from 650 °C to the end of growth (*calculated*). Heating to 650 °C and cooling come on top. A SCHOTT patent on a roller kiln claims 0.5–4 h for the whole cycle (7, claim 1).
- **Annealing comes before ceramming.** The laboratory samples were held at 650 °C for 1 h (1). The industrial annealing time is **OPEN**.

**Expected structure.** A sister glass (Example 1, 3.8% Li₂O), also held 8 min at 920 °C, had 96% β-quartz solid solution, 29 nm crystals and an expansion of 1.8 × 10⁻⁷ per K from 25 to 700 °C (1, Table 2). **The 96% is a share of the crystals, not of the panel.** The rest of the panel is residual glass. Programme B, Example 4, gave 71% of the crystal phase and 34 nm crystals (3, Table 3).

**Main control risks:** crystallisation releases heat and shrinks the glass, which can bend the panel (scope notes in #757). The roller-kiln patent keeps the temperature within ±5 °C across the width (7, claim 4). Growing too hot risks larger crystals, haze and β-spodumene.

## Process steps

1. **Batch mixing** of sand, aluminium hydroxide, lithium carbonate, minor oxides and scrap glass.
2. **Melting and fining** in an oxy-fuel furnace with electric boost, above 1,650 °C (4, p. 140). Reported furnaces melt 30–65 t/d (4, Table 3.34, p. 139).
3. **Rolling** to a 4 mm sheet.
4. **Annealing** and cooling.
5. **Cutting and edging.** Offcuts return to the furnace.
6. **Ceramming** in a continuous kiln, on support plates or directly on rollers (7).
7. **Inspection.** Rejects return to the furnace.

## Raw materials

*Calculated* by stoichiometry for pure materials. The choice of carriers is **ASSUMED** from the materials that the EU document lists for this sector (4, Tables 3.33 and 3.34, pp. 138–139).

| Raw material | kg per t of new glass | kg per t of panels | EU range, kg/t (4) |
| --- | ---: | ---: | ---: |
| Silica sand | 651.6 | 658.5 | 660–685 |
| Aluminium hydroxide | 316.7 | 320.1 | 310–340 |
| Lithium carbonate | 92.7 | 93.7 | 85–110 |
| Barium carbonate | 32.2 | 32.5 | not listed |
| Titanium dioxide | 29.0 | 29.3 | 12–45 |
| Zinc oxide | 15.0 | 15.2 | 12–45 |
| Dolomite | 15.1 | 15.3 | not listed |
| Zirconium dioxide | 13.0 | 13.1 | 12–45 |
| Sodium and potassium nitrate | 12.0 | 12.1 | 9.5–15 |
| Sodium carbonate | 5.9 | 5.9 | not listed |
| Tin dioxide | 4.1 | 4.1 | within "minor", 3.5–10 |
| Colouring oxides and limestone | 1.8 | 1.9 | within "minor" |
| **Total** | **1,189.0** | **1,201.7** | |

- **"New glass"** means glass made from raw materials, without scrap. The EU ranges are given per tonne of melted glass, but they add up to more than 1 t without scrap, so they are read as new-glass values.
- **The main materials agree.** Sand is about 1% below the range, which fits a glass with 2.5% BaO.
- **Nitrate is ASSUMED at 12 kg**, near the middle of the range: all K₂O as potassium nitrate (4.9 kg) and the rest as sodium nitrate (7.1 kg). The remaining Na₂O comes from soda ash.
- **Dolomite supplies all MgO** and 96% of the CaO.
- Purity, moisture, dust loss and evaporation of lithium or tin are not included. Iron in the sand would replace part of the added Fe₂O₃.

**If spodumene replaces lithium carbonate**, it also brings Al₂O₃ and SiO₂, so sand and aluminium hydroxide fall. The EU document lists spodumene as a sector material (4, Table 3.33). This case is not calculated.

## Balance per tonne of panels

| Input | Value | Status |
| --- | ---: | --- |
| Returned scrap in the melt | 40% | **ASSUMED**: middle of 250–550 kg per t of melted glass (4, Table 3.34). One 40 t/d glass-ceramic furnace ran at 50% (4, Table 4.17, p. 234) |
| Rejects after ceramming | 5% of kiln input | **ASSUMED** |
| Glass fines lost in cutting and edging | 1% of net plate | **ASSUMED** |
| Return of ceramised rejects to the melt | All | **ASSUMED**; a patent mentions scrap from old glass ceramics as a feed (6) |

**Melting:**

| Stream, kg | In | Out |
| --- | ---: | ---: |
| Raw materials | 1,201.7 | |
| Returned scrap | 673.8 | |
| Melted glass | | 1,684.4 |
| Carbon dioxide from carbonates | | 73.0 |
| Water vapour from aluminium hydroxide | | 110.9 |
| Nitrate gases, counted as N₂O₅ | | 7.2 |
| **Total** | **1,875.5** | **1,875.5** |

**Forming, cutting and ceramming:**

| Stream, kg | In | Out |
| --- | ---: | ---: |
| Melted glass | 1,684.4 | |
| Finished panels | | 1,000.0 |
| Rolling, trimming and cutting scrap, returned | | 621.1 |
| Ceramming rejects, returned | | 52.6 |
| Cutting and edging fines, lost | | 10.6 |
| **Total** | **1,684.4** | **1,684.4** |

**Closure:** plant inputs of 1,201.7 kg equal panels (1,000.0), fines (10.6) and gases (191.1). The residual is 0.0 kg. Totals use unrounded values, so sums of rounded rows can differ by 0.1 kg. **It closes by construction**, so it does not test the scrap and loss assumptions.

- **The 621 kg of green scrap is a result, not a measurement.** It is what remains once 40% scrap is assumed. The EU figure may also include glass from start-ups and colour changes.
- **Tin fining releases oxygen**, at most 0.4 kg per tonne of new glass if all SnO₂ became SnO. It is left out.
- **Panel area** is about 96 m² per tonne, at 4 mm and 2.6 g/cm³ (8).

**Sensitivity**, *calculated*, using 12.31 GJ per t melted throughout:

| Change | Melted glass, kg | Raw materials, kg | Melting energy, GJ |
| --- | ---: | ---: | ---: |
| **Reference: 40% scrap** | **1,684** | **1,202** | **20.7** |
| 25% scrap | 1,348 | 1,202 | 16.6 |
| 50% scrap | 2,021 | 1,202 | 24.9 |
| 55% scrap | 2,246 | 1,202 | 27.6 |
| Fines lost 3% instead of 1% | 1,721 | 1,228 | 21.2 |

**Forming yield drives energy, not raw materials**, because scrap returns to the furnace. The real furnace energy per tonne melted should fall somewhat with more scrap; this is not included. A 2% or 10% reject rate leaves the melted glass almost unchanged, because the scrap share is fixed.

## Energy

| Step | Per t of melted glass | Per t of panels, *calculated* | Basis |
| --- | ---: | ---: | --- |
| **Melting, reference** | **12.31 GJ** | **20.7 GJ** | One oxy-fuel glass-ceramic furnace, 40 t/d, 50% scrap, electric boost; energy at the point of use (4, Table 4.17, p. 234) |
| Melting, gas range | 5.5–11 GJ | 9.3–18.5 GJ | (4, Table 3.34, p. 139) |
| Melting, electricity range | 1–8 GJ | 1.7–13.5 GJ | (4, Table 3.34, p. 139) |
| Ceramming, glass only | | 0.94 GJ | Minimum, see below |
| Ceramming, glass and support plates | | at least 1.9 GJ | Minimum, see below |
| Annealing, rolling, cutting, fans, abatement | | **OPEN** | |

The gas and electricity split of the 12.31 GJ is not given. Oxygen production comes on top: the EU document uses 0.07 GJ of electricity per GJ of fuel (4, pp. 101–102).

**Own check of the melting energy.** This is a rough minimum per tonne of new glass, not a design value:

| Part | GJ/t | Basis |
| --- | ---: | --- |
| Heating the glass from 25 to 1,650 °C | 2.08 | Soda-lime value of 1.89 GJ/t for 20–1,500 °C (4, Table 3.6, p. 92), scaled by temperature. Use for this glass is **ASSUMED** |
| Splitting aluminium hydroxide | 0.38 | Heats of formation (9, 10) |
| Splitting lithium carbonate | 0.28 | Heats of formation (10) |
| Hot CO₂ and steam leaving at 1,650 °C | 0.56 | Gas heat capacities (10) |
| **Total** | **3.29** | |

Smaller reactions and the heat released when silicates form are left out. With 50% scrap the total is 2.7 GJ/t, or **22% of the reported 12.31 GJ**. A low efficiency is expected for a small, very hot furnace, so the reported value is plausible.

**Ceramming minimum.** Heating 1,052.6 kg of glass from 25 to 920 °C at 1.0 kJ/(kg·K), **ASSUMED**, takes 0.94 GJ. The roller-kiln patent says that removing the support plates saves at least half of the heated mass (7). With plates, the minimum is therefore at least twice as high if they have a similar heat capacity. Wall losses and heat recovery are not included, so **neither value may be used as a kiln consumption**.

## Emissions and hazards

| Topic | Per t of melted glass (4, Table 3.34) | Per t of panels, *calculated* |
| --- | ---: | ---: |
| CO₂ | 410–500 kg | 691–842 kg |
| NOₓ as NO₂ | 3.6–6.5 kg | 6.1–10.9 kg |
| Dust after a bag filter | 0.001–0.08 kg | up to 0.13 kg |
| Water use | 1.5–2.5 m³ | 2.5–4.2 m³ |
| Waste water | 0.8–1.5 m³ | 1.3–2.5 m³ |

- **The CO₂ range is a separate data set.** It does not match the 12.31 GJ furnace one to one. Carbonates give 73 kg per tonne of panels; the rest is from fuel.
- **Nitrate can explain up to 6.1 kg of NO₂ per tonne of panels** if all of it converts. The furnace above emitted 5.59 kg per t melted, or 9.4 kg per t of panels, with nitrate in its batch (4, Table 4.17). The EU limit range for special glass with nitrate in the batch is below 1–6 kg per t melted (4, Table 5.40, p. 365).
- **Hazards are not assessed.** Points to cover first are crystalline silica dust, lithium carbonate, vanadium pentoxide, oxygen firing and older scrap that contains arsenic.

## Library interfaces

| Entry | Relation |
| --- | --- |
| Glass manufacture #1019 | Should share the melting block, not the composition or energy values |
| `quartz-sand-1` | Sand; the iron limit for this glass is **OPEN** |
| `alumina-1` | Aluminium hydroxide is an intermediate there, not a product |
| [Lithium recovery, #794](794-lithium-recovery.md) | Lithium carbonate |
| `titanium-dioxide-1`, `soda-ash-1`, `asu-1`, [oxygen VPSA, #1640](1640-oxygen-vpsa.md) | Titanium dioxide, soda ash and furnace oxygen |
| [Barite, #769](769-barite.md), [hafnium, #792](792-hafnium.md) | Upstream of barium carbonate and zirconium dioxide |
| Dental materials #945, [whiteware, #1470](1470-whiteware-ceramics.md) | Separate products; no shared balance |

**Chemical registry.** `silicon-dioxide`, `aluminium-hydroxide`, `titanium-dioxide`, `calcium-carbonate`, `sodium-carbonate` and `sodium-nitrate` exist. The open inventory data has a screening estimate for lithium carbonate. The other raw materials need a check, and a process entry needs a **green glass** and a **glass-ceramic panel** product. Nothing is added here.

## Open points

1. Measured energy of an industrial ceramming kiln, with and without support plates.
2. Real scrap rates for rolling, cutting and ceramming, to replace the 40%, 5% and 1%.
3. Split of the 12.31 GJ between gas and electricity, and whether newer furnaces do better. The furnace data are from 2007.
4. An industrial ceramming cycle for the reference glass. Programme A was run on a sample.
5. Annealing time and energy for 4 mm sheet.
6. Lithium source used by producers: carbonate or spodumene.
7. Evaporation of lithium and tin from the melt, and the fate of filter dust.
8. Product limits for flatness, strength, expansion and optical transmission.

**Next deliverable:** a block flow diagram with a stream table for a 40 t/d furnace, which would give about 24 t/d of panels (*calculated*), with melting and ceramming as separate blocks. Point 1 should come first.

## Source register

All sources were accessed on 2026-12-28. Patents are cited for single facts only; an example in a patent shows what was tried, not what a plant runs.

1. [US 9,650,286 B2](https://patents.google.com/patent/US9650286B2/en), Eurokera: glass Examples 1 and 8 (Tables 2 and 3), heat treatment, rolling and annealing. Table 3 was checked against the patent PDF.
2. SCHOTT, [CERAN service page](https://www.schott-ceran.com/en/service): product form and 4 mm thickness. All rights reserved; facts only.
3. [US 9,446,982 B2](https://patents.google.com/patent/US9446982B2/en), SCHOTT: role of nucleating agents, ceramming programmes and Tables 1–4. The tables were read in the patent PDF.
4. B. M. Scalet et al., *Best Available Techniques Reference Document for the Manufacture of Glass*, European Commission JRC, EUR 25786 EN, 2013, [JRC78091](https://publications.jrc.ec.europa.eu/repository/handle/JRC78091). © European Union; reuse allowed with acknowledgement, except third-party parts. **Read in a [copy hosted by the Ukrainian environment ministry](https://mepr.gov.ua/wp-content/uploads/2023/05/GLS_Adopted_03_2012_0_ENG.pdf)**, because the JRC file server was unavailable. Printed pages; the PDF page is 24 higher.
5. P. Gómez et al., *Influence of the Material Composition on the Environmental Impact of Ceramic Glasses*, [University of Zaragoza repository, record 129612](https://zaguan.unizar.es/record/129612). Used only for the elements found. Its impact results rest on ecoinvent and are not used.
6. [US 9,067,820 B2](https://patents.google.com/patent/US9067820B2/en), Eurokera: ranges for both heat-treatment stages, and scrap from earlier glass ceramics as a feed.
7. [US 9,302,931 B2](https://patents.google.com/patent/US9302931B2/en), SCHOTT: ceramming directly on rollers.
8. SCHOTT, [CERAN technical details](https://www.schott.com/en-gb/products/ceran/technical-details): density of about 2.6 g/cm³. All rights reserved; fact only.
9. R. A. Robie and B. S. Hemingway, [US Geological Survey Bulletin 2131](https://pubs.usgs.gov/bul/2131/report.pdf), 1995: gibbsite, −1,293.1 kJ/mol. US Government work.
10. [NIST Chemistry WebBook](https://webbook.nist.gov/chemistry/): heats of formation of Al₂O₃ (−1,675.7), Li₂CO₃ (−1,216.04), Li₂O (−598.73), CO₂ (−393.51) and steam (−241.83 kJ/mol), and gas heat-capacity equations for CO₂ and steam.

**Not used for values:** the [Ullmann article](https://doi.org/10.1002/14356007.a12_433.pub2) named in #757 (all rights reserved, not read; scope notes in the issue only).
