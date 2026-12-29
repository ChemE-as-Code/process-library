# Metal fibres — bundle-drawn 316L stainless steel tow, 12 µm

Discovery brief for [#989](https://github.com/ChemE-as-Code/process-library/issues/989), under
[#174](https://github.com/ChemE-as-Code/process-library/issues/174). Priority P3.

**Unreviewed.** No process ID is reserved and calculation maturity is not assessed. Numbers in brackets refer to the
source register. *Calculated* means derived here from the cited inputs, **ASSUMED** means our choice
without a source, and **OPEN** means no usable source was found.

## Summary

- **Product:** 1 t of continuous 316L stainless steel fibre as an untwisted bundle (tow) of 275 filaments of 12 µm, wound on bobbins. Bekaert has
  supplied it under the code VN12/1x275/no twist ([19], paras. 0043–0044).
- **Route:** clad stainless wire with copper, bundle it in a steel jacket, draw and anneal it in turns, then dissolve the copper
  and the jacket in nitric acid.
- **Deployment:** commercial. Bekaert's fibre department at Zwevegem and Harelbeke, Belgium, pickles with nitric acid and recovers the
  spent acid. The 2020 permit gives that recovery as 11,000 t/a ([1], p. 5). The fibre tonnage is **OPEN**.
- **Main finding:** in the reference geometry, 0.94 t of copper and steel is dissolved per tonne of saleable fibre. By stoichiometry
  this consumes about 3.6 t of nitric acid (100 %) and forms 0.42 t of NO before treatment (*calculated*, NO case). These figures depend on an **ASSUMED** metal pair and yield.
- **Main gaps:** the sheath share of a present-day plant, metered energy, yield, and the outlet of the metal nitrates.

## Product and why it was selected

**The selected form is a supplied commercial product.** Another company's patent application used it as purchased starting material:

| Property | Value | Location |
| --- | --- | --- |
| Supplier and code | Bekaert, VN12/1x275/no twist | [19], para. 0044 |
| Make-up | One ply of 275 filaments, 12 µm, AISI 316L | [19], para. 0043, for the twisted version. Para. 0044 says the material is the same, but untwisted |
| Mass per length | 235 mg/m, measured on the twisted version | [19], para. 0043 |
| Package | Starting yarn comes on bobbins. Bekaert's brochure offers cones, tubes or DIN bobbins | [19], paras. 0017 and 0024; [20], p. 2 |

The Bekaert brochure of 2015 lists Bekinox VN as 100 % stainless steel ([20], p. 2). The
twisted sister product, VN12/1x275/100Z, has 100 turns per metre ([19], para. 0043). It needs one more step and is a variant.

*Calculated* check: 275 filaments of 12 µm at 7.955 g/cm³ weigh 247 mg/m, 5 % above the measured 235 mg/m. That gap equals a mean diameter
of 11.7 µm. One tonne at 235 mg/m is about 4,260 km of tow.

**Limits of this evidence.** The application was published in 2011 and the brochure is from 2015. Whether this exact code is still in the range, and its
annual tonnage, are **OPEN**.

The route fits the product. A Bekaert patent strips a bundle of 12 µm 316L fibres, embedded in copper inside an iron jacket
([4], col. 4, lines 64–66). Two related forms were not selected: a stretch-broken sliver of 8 or 12 µm, whose data sheet does not name the alloy ([2], p. 2),
and sintered 316L filter media ([3], p. 2).

Twisting, cutting, stretch-breaking, web forming and sintering come after the boundary.

**Main variant, not selected: steel fibre for concrete.** This is single wire, drawn to 0.38–1.05 mm and cut to 30–60 mm ([5], p. 2). It is about
30 to 90 times thicker, has no sheath and no dissolved metal, and is made at a far larger scale. It is close to ordinary
wire drawing, which the library already covers with `steel-wire-drawn`. The bundle-drawn product has the unsolved chemical
engineering: metal dissolution, acid recovery and nitrogen oxides.

## Routes and demonstrated scale

| Route | Fibre | Demonstrated scale |
| --- | --- | --- |
| **Bundle drawing**, selected | Continuous, down to 0.2 µm ([6], p. 5) | Commercial. Brunswick started a 750,000 lb/a (340 t/a) plant in Michigan in 1966 ([6], p. 4). Bekaert operates today, with 11,000 t/a of nitric acid recovery ([1], p. 5). Present fibre output **OPEN** |
| Single-wire drawing | 0.38–1.05 mm, cut ([5], p. 2) | Commercial. 55,000 t/a at Bekaert Moen in 2011 ([7]) |
| Melt extraction or melt spinning | Typically 40–250 µm ([6], p. 6), short | Commercial for stainless steel: Fibretech sells it for brake pads and exhausts ([8]). A Chinese supplier claims 10,000 t/a on its sales page ([9]), not verified |
| Foil shaving | Down to 14 µm, near-rectangular ([6], p. 5) | Listed as a production route by Bekaert. Tonnage **OPEN** |
| Machining | Down to 10 µm, staple ([6], p. 6) | Listed as a production route by Bekaert. Tonnage **OPEN** |
| Shaving of wire (steel wool) | Uneven shavings ([10], col. 1, lines 20–29) | Established practice in a 1976 patent. About 9.6 % of a round wire cannot be shaved ([10], col. 1, lines 35–38). Tonnage **OPEN** |

**The CORDIS project in the issue is research.** It made titanium fibres by melt spinning at pilot scale for lead-acid battery
plates ([8]). It is not proof of commercial scale for titanium fibre or for the battery use.

Three limits on the Bekaert evidence:

- The permit covers a whole wire site of about 160,000 t/a ([1], p. 2). That is **not** the fibre capacity.
- The 11,000 t/a counts recovered nitric acid, on a concentration basis that is not stated. It cannot be turned into fibre output.
- The permit does not name the sheath metals. Copper and steel come from the patents.

## Boundary

- **Functional unit:** 1,000 kg net of saleable 316L tow, 275 filaments of 12 µm, untwisted, rinsed and dried, on bobbins at the factory gate. Bobbins are returned or bought in, and their mass is not counted.
- **Feed:** clean, annealed 316L wire of 6.35 mm, with copper strip and low-carbon steel strip. If the plant buys hot-rolled rod, pickling and first
  drawing come on top.
- **Inside:** cladding, drawing, annealing, bundling, stripping, rinsing, drying, winding on bobbins, acid recovery and off-gas cleaning.
- **Outside:** steel and copper production, bobbins, twisting, web forming, sintering, textile blending, concrete.

Steps: clad the wire → draw and anneal, four times → bundle 275 wires in a jacket → anneal and draw, four times → strip in acid → rinse → dry →
wind on bobbins. The step count and dimensions are from the Brunswick patent ([11], cols. 3–8), which bundles 91 wires. The scaling to 275 is explained below.

| Auxiliary | Use | Outlet |
| --- | --- | --- |
| Copper strip | Keeps the wires apart | Copper nitrate in the spent acid, and mixed scrap |
| Low-carbon steel strip | Holds the bundle | Iron nitrate in the spent acid, and mixed scrap |
| Nitric acid | Dissolves both | Metal nitrates, NO and NO₂, recovered acid |
| Borax coating and drawing lubricant ([11], col. 5, lines 43–48) | Lubricates the dies | Hot and cold rinse water. Amount **OPEN** |
| Alkaline cleaner ([11], col. 5, lines 43–46) | Cleans coils | Wastewater. Amount **OPEN** |
| Annealing gas, such as hydrogen or cracked ammonia (**ASSUMED**) | Keeps the surface bright | Burnt or vented. Type and amount **OPEN** |
| Rinse water | Removes acid | At Harelbeke, an evaporator before the water treatment ([1], p. 16). Amount **OPEN** |
| Lime or caustic | Neutralises acid vapour and purge | Sludge or salt solution. Amount **OPEN** |

## Metal balance

### Geometry

All dimensions are from one patent embodiment ([11]):

| Item | Value | Location |
| --- | --- | --- |
| Stainless wire | 0.250 in | col. 3, lines 58–62 |
| Strip around each wire | 0.018–0.020 in × 0.80 in | col. 4, lines 4–6 |
| Clad wire before bundling | 0.022 in | col. 6, lines 25–31 |
| Wires per bundle | 91 | col. 6, lines 38–43 |
| Strip around the bundle | same size (width and thickness are swapped in the text) | col. 6, lines 44–46 |
| Final bundle | 0.007 in | col. 7, lines 60–63 |

The patent uses Type 304 wire (col. 9, lines 24–27) and Monel for both strips (col. 8, lines 9–16). **ASSUMED here:** the same
dimensions with 316L wire, copper for the inner strip and low-carbon steel for the jacket. That metal pair is the one
in [4]. *Calculated* cross-sections, with the strip at 0.019 in:

1. Single clad wire: 0.04909 in² stainless and 0.01520 in² strip, so stainless is 76.36 % of the area.
2. 91 clad wires of 0.022 in, as in the patent: 0.03459 in². Of this, 0.02641 in² is stainless and 0.00818 in² is inner strip.
3. Jacket strip: 0.01520 in². The sum is 0.04979 in², of which stainless is 53.0 %.

Densities are 7.955 g/cm³ for 316L at 25 °C ([12], PDF p. 21), 8.960 for copper and 7.874 for iron ([13]). Per kg of stainless:

- copper: (0.00818 × 8.960) / (0.02641 × 7.955) = **0.3488 kg**
- steel: (0.01520 × 7.874) / (0.02641 × 7.955) = **0.5696 kg**

**From 91 to 275 filaments.** The product has 275 filaments. How a producer makes this count is **OPEN**: one bundle, or several stripped together. The reference
**ASSUMES** one bundle of 275 clad wires, with the jacket keeping the patent's ratio of jacket to core area, 0.01520 / 0.03459 = 0.439. The copper per kg does not depend on
the count. The steel per kg stays the same because of this assumption, so the balance below holds for 275 filaments. The sensitivity table shows the other choice, a jacket of the same thickness.

**Check of the geometry.** The clad wire and bundle areas of 0.0643 and 0.0498 in² fit inside the patent's loose tube of 0.290 in
(0.0661 in²; col. 5, lines 13–16, and col. 6, lines 65–67). At the patent's final bundle of 0.007 in, the fibre is 13.6 µm. For 12 µm, a
bundle of 275 must be drawn to 12 µm × √(275 / 0.5305) = 0.273 mm. The mass ratios do not change with drawing.

### Balance per tonne of saleable fibre

**ASSUMED**, because no yield was found: 3 % of the clad metal is lost as ends and breaks before stripping, 2 % of the stripped fibre is lost in
winding on bobbins, and the acid dissolves no stainless steel.

Stripped fibre is 1,000 / 0.98 = 1,020.4 kg. Stainless feed is 1,020.4 / 0.97 = 1,052.0 kg. Copper is 1,052.0 × 0.3488 and steel is 1,052.0 × 0.5696.

| kg per t fibre, *calculated* | 316L | Copper | Steel | Total |
| --- | ---: | ---: | ---: | ---: |
| **In:** wire and strip | 1,052.0 | 366.9 | 599.2 | **2,018.1** |
| Out: saleable fibre | 1,000.0 | 0 | 0 | 1,000.0 |
| Out: winding scrap, clean 316L | 20.4 | 0 | 0 | 20.4 |
| Out: mixed clad scrap | 31.6 | 11.0 | 18.0 | 60.6 |
| Out: dissolved in acid | 0 | 355.9 | 581.2 | 937.1 |
| **Total out** | **1,052.0** | **366.9** | **599.2** | **2,018.1** |

**Closure residual: 0.0 kg, by construction**, because the feeds are set from the outputs. It checks the arithmetic and is not
evidence of plant performance. The clad scrap mixes copper with stainless steel, so its buyer and value are **OPEN**.

The assumption of no stainless loss is weak. The Bekaert patent reports that acid stripping changes the chromium and nickel content of the fibre surface
([4], col. 5, lines 15–36), so some alloy dissolves. Each 1 % of stripped fibre dissolved would put about 10 kg of alloy, with chromium and nickel, in the liquor.

### Sensitivity: the sheath share

| Case, *calculated* per kg stainless | Copper, kg | Steel, kg |
| --- | ---: | ---: |
| Strip 0.018 in thick | 0.330 | 0.533 |
| Reference, 0.019 in | 0.349 | 0.570 |
| Strip 0.020 in thick | 0.367 | 0.607 |
| 275 wires, jacket kept at 0.019 in thick | 0.349 | 0.328 |
| Electroplated copper, 5 µm on 1.4 mm wire ([14], col. 7, lines 1–4) | 0.016 | **OPEN** |

For the 275-wire line with the jacket kept at 0.019 in thick, the strip width grows with the bundle diameter: 0.80 × √(275 / 91) = 1.391 in. The jacket is then 0.02642 in² around a core of 0.10454 in², of which 76.36 % is stainless.
This case dissolves 1,020.4 × (0.349 + 0.328) = **690 kg** of metal per tonne of saleable fibre instead of 937 kg, and takes 2,450 kg of HNO₃ (NO case) instead of 3,564 kg.

The last line has the largest effect on copper. A thin plated layer needs about **one twentieth** of the copper. In that patent example about 1,000 wires of 0.35 mm go into an iron
envelope, giving a composite of 5–15 mm ([14], col. 7, lines 4–9). The envelope thickness is not given. Commercial bundles hold several thousand filaments ([6], p. 4), so the
0.92 kg of sheath per kg of stainless in the composite is probably high for a present-day plant. The real figure is **OPEN**.

## Acid and spent liquor

### Reference: nitric acid

Nitric acid is the standard stripping method in the older patent ([4], col. 1, lines 18–23) and the acid in use at Harelbeke ([1], pp. 13 and 16).
Atomic masses are from [15]. Two limiting reactions, for each metal:

- Cu + 8/3 HNO₃ → Cu(NO₃)₂ + 2/3 NO + 4/3 H₂O, or with NO₂: Cu + 4 HNO₃ → Cu(NO₃)₂ + 2 NO₂ + 2 H₂O
- Fe + 4 HNO₃ → Fe(NO₃)₃ + NO + 2 H₂O, or with NO₂: Fe + 6 HNO₃ → Fe(NO₃)₃ + 3 NO₂ + 3 H₂O

Iron is **ASSUMED** to end as iron(III). 355.9 kg of copper is 5.600 kmol and 581.2 kg of iron is 10.408 kmol.

| kg per t fibre, *calculated* | All NO | All NO₂ |
| --- | ---: | ---: |
| **In:** copper and steel | 937.1 | 937.1 |
| **In:** HNO₃, 100 % basis (copper + iron) | 941.0 + 2,623.3 = **3,564.3** | 1,411.6 + 3,934.9 = 5,346.5 |
| Out: copper nitrate, anhydrous | 1,050.4 | 1,050.4 |
| Out: iron(III) nitrate, anhydrous | 2,517.2 | 2,517.2 |
| Out: nitrogen oxide formed | 424.3 | 1,951.7 |
| Out: water formed | 509.5 | 764.3 |
| **Residual, in − out** | **0.0** | **0.0** |

- These are consumptions by reaction, for the reference geometry and the assumed yield. They are not bounds for a real plant: a thinner sheath or iron(II) in solution would lower them. Plants also carry free acid, which is **OPEN**.
- Of the acid, 2,673 kg stays bound as nitrate. Evaporating the liquor returns free acid only. Bound acid comes back only if the nitrates are
  decomposed by heat. Whether the paddle dryers at Harelbeke ([1], p. 5) do this is **OPEN**, and so is the outlet of their solids.
- The NO and NO₂ figures are formed gas, not stack emissions. Absorbing the gas in water would return part of it as acid.

### Alternative: electrolytic stripping in sulphuric acid

The Bekaert patent makes the bundle the anode. The jacket dissolves in a first series of baths and the copper in a second, where it deposits
again on the cathodes ([4], col. 3, lines 35–46; claim 3, col. 7). *Calculated* for the same 1 t:

- **Iron:** Fe + H₂SO₄ → FeSO₄ + H₂. 581.2 kg of iron binds 1,021 kg of H₂SO₄ and gives 1,581 kg of FeSO₄ and 21 kg of hydrogen, if all charge at the cathode makes hydrogen.
- **Copper:** up to 356 kg of cathode metal if deposition is complete. No net acid is used then.
- **Bath purge:** the patent advises 200–400 g/L acid and a molar product of iron and acid of about 2.5 (col. 3, line 59, to col. 4, line 1). Read as free acid (**ASSUMED**), this sets the dissolved iron:

| Free H₂SO₄, g/L | Iron, g/L | Spent liquor, m³ per t | Free acid in it, kg per t |
| ---: | ---: | ---: | ---: |
| 200 | 68.5 | 8.5 | 1,698 |
| 300 | 45.6 | 12.7 | 3,820 |
| 400 | 34.2 | 17.0 | 6,791 |

Without acid recovery, the purge carries more acid than the iron consumes, at every point of the range. The electrolytic route avoids nitrogen oxides but still needs an acid
loop with iron sulphate removal. Its commercial use is **OPEN**. Example at 300 g/L: 300 / 98.08 = 3.06 mol/L, 2.5 / 3.06 = 0.817 mol/L iron, × 55.845 = 45.6 g/L, and 581.2 / 45.6 = 12.7 m³.

## Energy

**No metered energy for a metal-fibre plant was found, so the plant value is OPEN.** The permit gives connected loads, not consumption. The Harelbeke fibre
department has 237 kW of mechanical metal treatment and 1,324 kWth of thermal treatment ([1], p. 25). No wire-drawing load is listed under the fibre departments, so
drawing may be booked elsewhere.

### Drawing, calculated check

Ideal work per kg is flow stress × true strain / density. Strain is 2 ln(d₀/d₁).

| Metal | Strain | Mean flow stress, **ASSUMED** | kWh per t fibre |
| --- | ---: | ---: | ---: |
| 316L, 6.35 mm to 12 µm | 12.54 | 1,000 MPa | 461 |
| Copper, same strain | 12.54 | 350 MPa | 50 |
| Steel jacket, from bundling on (wire core 488 µm to 12 µm) | 7.41 | 600 MPa | 94 |
| **Ideal work** | | | **605** |

With 700 or 1,500 MPa for the 316L the sum is 466 or 835 kWh/t. This leaves out friction, extra shear, motor losses and winding, so it is a lower check **for the assumed flow stresses**, not a proven minimum.

**Scale of the losses.** One industrial seven-die line drawing steel wire from 5.5 to 2.2 mm used 43.51 TJ per 100,000 t at 20 m/s and a 5° die angle ([16], Table 2), or 121 kWh/t. The ideal work for that
line is 1,043 MPa × 1.833 / 7,850 kg/m³ = 244 kJ/kg, or 68 kWh/t (strengths from [16], section 2.2, plain mean). So 56 % of the power was ideal work. The same share
here would give about **1,080 kWh/t**. This is an illustration. Fine drawing and many small dies may do worse.

### Annealing, calculated check

The patent route has eight anneals: four on clad wire and four on the bundle ([11], cols. 5–7). It gives 1,900 °F (1,038 °C) for the first bundle anneal only (col. 7, lines 8–11). That
temperature is **ASSUMED** for all eight, and the enthalpy of 316L is **ASSUMED** for all metal: 573 kJ/kg from 25 to 1,038 °C ([12], Eq. 2, PDF p. 11).

- Clad wire: 4 × (1,052.0 + 366.9) = 5,675 kg heated.
- Bundle: 4 × 2,018.1 = 8,072 kg heated.
- Sensible heat: 13,748 kg × 573 kJ/kg = **7.9 GJ per t fibre** (2,190 kWh).

This counts no furnace loss, no gas heating and no heat recovery. Each anneal of the full bundle saved cuts 1.16 GJ. A newer patent uses fewer, larger reductions,
with anneals at 800–1,100 °C ([14], col. 7, lines 10–17). The number of anneals in a present-day plant is **OPEN**.

### Stripping power

Dissolving iron takes 960 Ah/kg and copper 844 Ah/kg at two electrons each (*calculated*). The patent's batch version keeps the voltage below 2.5 V ([4], col. 4, lines 55–58). At 2.5 V and full current efficiency
this is 1,395 kWh for the iron and 750 kWh for the copper, per t fibre. The iron also dissolves chemically, which lowers the charge needed (col. 4, lines 1–4). The voltage of the continuous line is not given. For the nitric route, the heat for acid
evaporation is **OPEN**.

### Comparison with concrete fibre

A producer declaration states 0.34 kWh/kg of electricity for drawn steel fibre at Petrovice ([5], p. 9). It is quoted for comparison and is not used in the
balance. The library's `steel-wire-drawn` uses 0.17 kWh/kg, which is **ASSUMED** there.

## Links to the library

| Entry | Relation |
| --- | --- |
| `stainless-steel` in `lci/open/metals-minerals.yaml` | Nearest match for the feed. It is hot-rolled 18/8 steel, so molybdenum, the higher nickel of 316L and wire making are missing |
| `steel-cold-rolled-coil` in `lci/open/steel-routes.yaml` | Nearest match for the jacket strip. Slitting is missing |
| `copper` in `lci/open/consumables-w7.yaml`, `copper-wire-rod` in `lci/open/metals-alloys.yaml` | Copper supply. No copper strip entry was found |
| `nitric-acid-1` | Makes 60 wt% acid. Harelbeke stores fresh acid at 69 % ([1], p. 13) |
| `sulfuric-acid-1`, `hydrogen-1` | Alternative stripping acid, and possible annealing gas |
| `steel-wire-rod`, `steel-wire-drawn` in `lci/open/steel-routes.yaml` | Feed and nearest process for the **concrete-fibre variant** only. Neither is a stainless feed |

No library file was changed.

## Hazards and wastes

**Not assessed.** What the sources show:

- **Nitric acid.** The fibre department's pickling plant brought the site under the lower-tier Seveso rules, with 156 t of free acid ([1], p. 13). The risk study names unloading of acid tankers as a main contributor ([1], p. 14).
- **Nitrogen oxides** form during stripping. US workplace limits are 2 ppm for nitric acid, 25 ppm for NO and a 5 ppm ceiling for NO₂ ([17]). At Harelbeke the acid vapours are extracted and neutralised ([1], p. 16).
- **Hydrogen** is stored at the site for the sintering department ([1], p. 16). If used for annealing, or formed in electrolytic stripping, it is flammable and needs its own assessment.
- **Spent liquor** holds copper and iron, and may hold chromium and nickel. US rules list spent pickle liquor from steel finishing as hazardous waste K062 ([18]). Whether a fibre plant falls under it is **OPEN**.
- **Fine fibre and dust.** Inhalation, skin and combustible-dust hazards of cut or broken 12 µm fibre are **OPEN**.

## Open points

1. Copper and jacket mass per tonne of fibre in a present-day plant, and how a 275-filament tow is bundled. This drives acid, off-gas and waste.
2. Fibre output of Harelbeke, or of any current producer, and whether VN12/1x275/no twist is still in the range.
3. Yield: ends, wire breaks and stainless steel lost to the acid.
4. Metered electricity and gas for drawing, annealing and acid recovery.
5. Free acid in circulation, recovery rate, and what leaves the paddle dryers.
6. Nitrogen oxides after cleaning.
7. Annealing gas type and consumption, and the number of anneals.
8. Rinse water, borax, lubricant and cleaner.
9. Whether electrolytic stripping runs commercially.

## Priority recommendation

**Keep P3.** The route is commercial and its stripping section is a useful chemical engineering case: dissolution, acid recovery and off-gas absorption. But the result depends on the sheath share, and the two patent
cases differ twentyfold in copper. Do not start a process folder until points 1, 4 and 5 have plant data. A good next step is the permit and environmental reporting of the
Harelbeke department. The concrete fibre is a much larger product, but it needs only a small open activity on top of `steel-wire-drawn`.

## Source register

Read on 2026-12-29. All facts are restated in our own form. The product definition uses [19] and [20]. The metal balance uses only [4], [11], [12], [13] and [15], plus the assumptions stated.

| No. | Source | Used for | Reuse terms |
| ---: | --- | --- | --- |
| 1 | Provincie West-Vlaanderen, [permit decision OMV 2019153281, N.V. Bekaert, Zwevegem and Harelbeke](https://gpbv.omgeving.vlaanderen.be/api/view/vergunningsbesluiten/bestand?uniekeSleutel=dbbd1839-18b0-47c1-9f4f-cb7b3ebda7a6), 14 May 2020 (in Dutch) | Deployment, acid recovery, connected loads, hazards | Official act of a public authority, no copyright under the Belgian Code of Economic Law, art. XI.172 § 2 |
| 2 | Bekaert, [Bekinox VS data sheet](https://www.bekaert.com/content/dam/corporate/en/products/basic-materials/textile/pdf/Bekaert-VS-fibers-datasheet.pdf), August 2017 | Sliver variant, diameters | All rights reserved. Single facts |
| 3 | Bekaert, [Marine fuel and lube oil filtration](https://www.bekaert.com/content/dam/corporate/en/products/basic-materials/filtration/pdf/Marine%20fuel%20and%20lube%20oil%20filtration.pdf), April 2015, p. 2 | Alloy of the filter-media variant | All rights reserved. Single fact |
| 4 | Francois, R., [US 4,925,539](https://patents.google.com/patent/US4925539A/en), Metal fibers obtained by bundled drawing, N.V. Bekaert, 15 May 1990 | Product, sheath metals, both stripping methods | US patent text, typically not under copyright (USPTO terms) |
| 5 | Bekaert / ITB, [EPD No. 215/2021, Dramix, Petrovice](https://www.itb.pl/wp-content/uploads/2023/07/EPD_215_Dramix_Petrovice.pdf), 1 June 2021 | Concrete-fibre variant, comparison only | No open licence. Background data from ecoinvent, so no impact results are quoted |
| 6 | De Baerdemaeker, J. and Vleurinck, J., [An introduction to Metal Fiber Technology](https://www.bekaert.com/content/dam/corporate/en/products/common-images/BFT/Bekaert-Metal-Fiber-Technology-Whitepaper.pdf), Bekaert, 2017 | Routes, diameters, 1966 plant | All rights reserved. Single facts |
| 7 | Tunnels and Tunnelling, [Holding it together: the birth and life of a fibre](https://tunnelsandtunnelling.com/?p=1904), 19 October 2011 | Scale of the variant | All rights reserved. Single fact |
| 8 | European Commission, CORDIS, [MEMLAB, project 315261, final report summary](https://cordis.europa.eu/project/id/315261/reporting) | Melt spinning, pilot scale | CORDIS states CC BY 4.0 for EU-owned content. Project text may belong to the partners |
| 9 | Ganzhou Daye Metallic Fibres, [sales page for melt-extracted stainless fibre](https://gzdymf.en.made-in-china.com/product/FJCRbesKyncw/China-Uhpc-Melt-Extract-Daye-Refractory-Concrete-Fibre-Stainless-Steel-Fiber.html) | Claimed capacity | All rights reserved. Unverified supplier claim |
| 10 | Boeckenhoff, H. J. et al., [US 3,969,085](https://patents.google.com/patent/US3969085A/en), Wire and method for making steel wool, Arbed-Felten & Guilleaume, 13 July 1976 | Steel wool route and waste | As [4] |
| 11 | Schildbach, A. J., [US 3,977,070](https://patents.google.com/patent/US3977070A/en), Method of continuously producing fine metal filaments, Brunswick Corporation, 31 August 1976 | Geometry, steps, anneals | As [4] |
| 12 | Kim, C. S., [Thermophysical properties of stainless steels, ANL-75-55](https://www.osti.gov/biblio/4152287), Argonne National Laboratory, September 1975 | Density and enthalpy of 316L | Report under US government contract W-31109-ENG-38, public on OSTI. No open licence stated. Two property equations used as facts |
| 13 | NIST, [X-ray mass attenuation coefficients, Table 1](https://physics.nist.gov/PhysRefData/XrayMassCoef/tab1.html) | Density of copper and iron | NIST standard reference data. Two values used as facts |
| 14 | De Bondt et al., [US 7,166,174 B2](https://patents.google.com/patent/US7166174B2/en), Bundle drawn stainless steel fibers, N.V. Bekaert, 23 January 2007 | Thin copper case, anneals | As [4] |
| 15 | Bell, C. and contributors, [`chemicals` 1.5.2](https://github.com/CalebBell/chemicals), `elements.periodic_table` | Atomic masses | MIT |
| 16 | Suliga, M., Wartacz, R., Kostrzewa, J., Hawryluk, M. et al., Assessment of the Possibility of Reducing Energy Consumption and Environmental Pollution in the Steel Wire Manufacturing Process, Materials 16 (2023) 1940, [doi:10.3390/ma16051940](https://doi.org/10.3390/ma16051940) | Measured drawing power | CC BY 4.0 |
| 17 | [29 CFR 1910.1000](https://www.govinfo.gov/content/pkg/CFR-2023-title29-vol6/xml/CFR-2023-title29-vol6-sec1910-1000.xml), Table Z-1, 2023 edition | Exposure limits | US government work |
| 18 | [40 CFR 261.32](https://www.govinfo.gov/content/pkg/CFR-2023-title40-vol28/xml/CFR-2023-title40-vol28-sec261-32.xml), entry K062, 2023 edition | Waste listing | US government work |
| 19 | Burke, T. F. and Haller, J. E., [US 2011/0168424 A1](https://patents.google.com/patent/US20110168424A1/en), Electrical shielding material composed of metallized stainless steel monofilament yarn, Micrometal Technologies, 14 July 2011 | Supplied product: code, make-up, alloy, mass per length | As [4] |
| 20 | Bekaert, [Conductive yarns and cables for smart textiles](https://www.bekaert.com/content/dam/corporate/en/products/basic-materials/textile/pdf/Conductive%20yarns%20and%20cables%20for%20smart%20textiles.pdf), October 2015, p. 2 | Product range and packages | All rights reserved. Single facts |

Patent expiry does not decide freedom to operate, which was not checked. The
[Ullmann chapter on metal fibres](https://doi.org/10.1002/14356007) named in the issue was not read, and no value was taken from it.
