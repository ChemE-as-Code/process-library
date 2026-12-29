# Polyvinyl fibre: polyvinyl alcohol staple for cement

[Issue #995](https://github.com/ChemE-as-Code/process-library/issues/995) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** Calculation maturity is not assessed and no process ID is reserved.

**Recommendation: model high-tenacity polyvinyl alcohol (PVA) staple, cut to 6 mm for reinforcing cement sheet.** The
route is wet spinning of a water solution with boric acid into an alkaline sodium sulfate bath. One tonne of fibre takes
about **1.01 t of PVA powder**, **0.25 t of sodium sulfate**, **0.13 t of sulfuric acid** and **0.10 t of caustic
soda** if the salt in the rinse water is not recovered. PVA fibre is made commercially, but we could not verify that any
plant uses this route.

**Water removal decides the energy result.** The solution brings 4.7 t of water per tonne of fibre into the bath, and
3.8 t must be evaporated to hold the bath strength. This takes 8.5 GJ in a single effect. The main uncertainty is how
much bath liquor the fibre carries out, because it sets the salt, acid and caustic demand.

**The PVA powder also brings in about 15 kg of solvent per tonne of fibre**, mostly methanol. Where it leaves the plant is
**OPEN**, see [residual volatiles](#residual-volatiles-in-the-powder).

Numbers in brackets refer to the [source register](#source-register). Patents are cited by column and line. **ASSUMED**
marks our own choices, *calculated* marks our arithmetic, and **OPEN** marks what we could not source. Tonnes are metric.

## Which polyvinyl fibre

| Fibre | Uses | Demonstrated scale | Decision |
| --- | --- | --- | --- |
| **Polyvinyl alcohol**, also called vinylon | Cement, rubber, paper, nonwovens, ropes and nets [5] | Japan made **36,693 t** of staple in 2008 and 31,198 t in 2009 [4, p. 46]. Kuraray stated 40,000 t/a of capacity at the end of 2008 [5] | **Reference** |
| Polyvinyl chloride, homopolymer | Textile use, details **OPEN** | One French plant was licensed and still operating in 2023, with long stoppages and low activity [7, pp. 1–3]. Output **OPEN** | Not selected |
| Vinyl chloride with 12% vinyl acetate, called vinyon | **OPEN** | Once commercial in the United States [6, p. 6.9-17]. Output **OPEN** | Not selected |
| Polyvinylidene chloride | Doll hair, filters, wastewater treatment [8] | Sold by Asahi Kasei [8]. Output **OPEN** | Not selected |

**Scale check.** Japan's vinylon staple capacity was 165,870 kg/d at the end of 2008 [4, p. 223]. Over 366 days this is
60,700 t, so the 2008 output was about 60% of nameplate (*calculated*). The same yearbook puts all staple
outside its named fibre types at 3,294 t in 2008 [4, p. 48]. Chloride staple, if any was made, should be within that
figure. Filament is counted separately.

**The figures are old.** Japan has withheld vinylon output since 2010 [4, p. 46], so the present output is **OPEN**. The
product is still offered for cement [9]. A 2014 newspaper report gives 35,000 t/a for one Chinese maker [10], which we
could not confirm.

**Why polyvinyl alcohol.** It has the largest scale we could document, a published recipe with all bath strengths, and a
feed that is already in the library. The chloride fibres have none of the three.

### Routes to PVA fibre

| Route | Evidence | Decision |
| --- | --- | --- |
| **Boric acid dope into a caustic and sulfate bath** | Full recipe [1, 8:48–65]. Named as a known way to fibre strong enough for cement [2, 7:18–22] | **Reference** |
| Plain dope into a sulfate bath, then treatment with formaldehyde | The general route to vinylon [11, 1:18–20]. Bath strengths in [2, 7:1–3] | Variant, see [below](#formaldehyde-variant) |
| Solution in an organic solvent, spun into methanol | Named as a known way to strong fibre [2, 7:22–26] | Variant. Solvent recovery replaces salt recovery |
| Dry spinning into hot air | Known for PVA [19, 1:20–24] | Not selected |

The tonnage of each route is **OPEN**. The Japanese figures are not split by route, so they show that PVA fibre is made
commercially, not that the reference route is. We found no source that ties a plant to it.

## Product

| Item | Reference case | Basis |
| --- | --- | --- |
| Form | Staple cut to 6 mm | Length used in the cement sheet test [2, 10:5–8] |
| Tenacity | At least 11 g/denier | Needed for good reinforcement [2, 3:33–34]. A similar caustic and sulfate bath with a small chelant dose gave 11.1–11.4 g/denier [3, 5:49–54] |
| Diameter | 7.5–20 µm | *Calculated* from the preferred length to diameter ratio of 300–800 [2, 8:13–15] |
| Boric acid | 0.45% of the PVA | [1, 8:61–62] |
| Finish | 0.5% of the PVA | **ASSUMED**, identity **OPEN** |
| Moisture | 5% of the dry mass | EU trade allowance for vinylal fibre [13, Annex IX, no. 40]. Use for untreated PVA fibre **ASSUMED** |
| Dose in the sheet | 1–3% by mass | Preferred range [2, 8:43–46] |
| **Functional unit** | **1,000 kg of cut fibre at 5% moisture, packed, at the plant gate** | 952.4 kg dry |

**This grade is for sheet cured at room temperature.** Untreated fibre dissolves in wet heat from about 130 °C, so it
cannot go through an autoclave [2, 1:26–31]. That use needs the formaldehyde variant.

The recipe in [1] was written for strong yarn, not cement staple. We combine it with the product data in [2]
(**ASSUMED**). Its own tenacity is given only at 120 °C, as 9.3 g/denier [1, 8:65–66].

## Boundary and process chain

**In:** PVA powder, boric acid, caustic soda, sulfuric acid, sodium sulfate, finish, water, steam and electricity.
**Out:** packed fibre, polymer waste, rinse effluent, evaporator condensate, dryer exhaust and residual solvent from the
powder.
**Outside:** PVA manufacture, cement sheet, and acrylic fibre ([#994](https://github.com/ChemE-as-Code/process-library/issues/994)).

| Step | What happens | Reference value |
| --- | --- | --- |
| Dissolving | Powder and boric acid dissolve in hot water, with a little acid. The solution is filtered and degassed | 17% PVA, boric acid 2% of the PVA, pH 4.3 with nitric acid [1, 8:48–52]. At 95 °C (**ASSUMED**, within the 90–130 °C preferred for spinning from water [14, 6:17–20]) |
| Spinning and coagulation | Filaments form in the bath, which draws water out of them | 30 g/l caustic soda, 230 g/l sodium sulfate [1, 8:54–57]. Temperature **OPEN** here, 60 °C in [2, 10:47–50] |
| Roller drawing | Stretched to twice the length | [1, 8:58] |
| Neutralising | Acid bath removes the caustic soda | 70 g/l sulfuric acid, 300 g/l sodium sulfate [1, 8:58–60] |
| Wet hot drawing | Stretched to 2.5 times | [1, 8:60–61]. Medium and temperature **OPEN** |
| Rinsing | Water removes salt, acid and part of the boric acid | Boric acid falls to 0.45% of the PVA [1, 8:61–62]. Water use **OPEN** |
| Finish, squeezing, drying | Finish is applied and the tow is dried | 1.0 kg of water per kg of PVA before the dryer (**ASSUMED**) |
| Dry hot drawing | Stretched to 3.2 times | [1, 8:62–63]. At 230 °C in [2, 10:54–55] |
| Heat treatment | Optional setting step | Used in [3, 4:35]. Not in [1] |
| Cutting and packing | Cut to 6 mm, conditioned and packed | – |

The three draws multiply to 2 × 2.5 × 3.2 = 16, which matches the stated total stretch of 1,500% [1, 8:63–65].

### Does the library's PVA suit fibre?

| Property | Fibre need | `polyvinyl-alcohol-1` | Result |
| --- | --- | --- | --- |
| Degree of hydrolysis | 99.5 mol% in the reference recipe [1, 8:50–51]. At least 98, better 99.5 [2, 7:39–42] | 98.5 mol% (`DESIGN.md`, D-003) | **Usable, not ideal.** Fibre of 10.7–11.6 g/denier was made from 98.5 mol% polymer, but in a bath with an ammonium salt, printed as sulfide and probably sulfate [3, 4:56–68 and 5:18–22] |
| Degree of polymerisation | 1,750 in the reference recipe [1, 8:49–50]. At least 1,500 [2, 7:37–39] | Not stated. The process has no molar mass model | **OPEN**. Must be settled before linking |
| Purity | **OPEN** | 98.17% polymer, 1.5% volatiles, 0.33% sodium acetate (D-003, D-007) | Used as it is. The volatiles are [solvent](#residual-volatiles-in-the-powder) |

The bath may also convert the remaining 1.5 mol% of acetate units. That would take up to 13 kg of caustic soda per tonne
of fibre (*calculated*: 972.6 kg / 44.68 kg/kmol × 0.015 × 40.0). It is not in the balance.

## Material balance

All values are *calculated* per 1,000 kg of fibre. Digits are kept so the table can be checked, not because the inputs
are that exact.

### Assumptions

- **Waste:** 2% of the PVA is lost as solution before spinning and 3% of the spun PVA as dry fibre (**ASSUMED**).
- **Carry-over:** the fibre leaves both baths with 1.0 kg of water per kg of PVA (**ASSUMED**). Yarn from a sulfate bath
  held about 30–60% water and more than 5%, sometimes more than 10%, salt [12, 4:37–41]. Our case gives 44% water and
  12% salt and caustic, which fits.
- **Bath density:** 1.209 kg/l for the spin bath and 1.272 kg/l for the acid bath at 20 °C [15]. This leaves 0.949 and
  0.902 kg of water per litre.
- **Rinse:** three ideal countercurrent stages cut the salt to 0.5% of the PVA (both **ASSUMED**). The salt and acid left
  on the fibre, at most 4.9 and 1.1 kg, are not deducted.
- **Residual volatiles:** none stays in the fibre, none reacts, and all that is not lost with the solution waste leaves
  through an outlet of its own (**ASSUMED**). The real outlet is **OPEN**.
- **Sodium acetate** in the powder leaves with the rinse effluent (**ASSUMED**).
- Acid and caustic soda are counted at 100%. The nitric acid in the solution is **OPEN** and left out.

### Polymer

1. PVA in the product: 952.4 / (1 + 0.0045 + 0.005) = **943.4 kg**.
2. PVA spun: 943.4 / 0.97 = **972.6 kg**, so 29.2 kg is dry waste.
3. PVA dissolved: 972.6 / 0.98 = **992.4 kg**, so 19.8 kg is solution waste.
4. Powder: 992.4 / 0.9817 = **1,010.9 kg**.
5. Boric acid: 992.4 × 0.02 = **19.8 kg**.
6. Solution: 992.4 / 0.17 = 5,837.9 kg. Water added: 5,837.9 − 1,010.9 − 19.8 = **4,807.1 kg**.

### Residual volatiles in the powder

`polyvinyl-alcohol-1` sets 1.5% volatiles as a design value (D-007), not a measurement. The split below is the
composition of its powder stream S24 in `process/flowsheet.yaml`. Rounded rows can differ from the totals by 0.01.

| kg per t of fibre | Share of the powder | In with 1,010.9 kg | In the 2% solution waste | Left to leave the plant |
| --- | ---: | ---: | ---: | ---: |
| Methanol | 1.290% | 13.04 | 0.26 | 12.78 |
| Methyl acetate | 0.209% | 2.12 | 0.04 | 2.07 |
| Water and acetaldehyde | 0.001% | 0.01 | 0.00 | 0.01 |
| **Total volatiles** | **1.500%** | **15.16** | **0.30** | **14.86** |

**Where the 14.9 kg goes is OPEN.** The balance shows it in a separate column so that it is not counted as clean water
vapour or as rinse effluent. Methanol and methyl acetate are more volatile than water, so we expect them to leave mainly
in the vents of hot dissolving and degassing and in the bath evaporator. Some may follow the fibre to the rinse and
dryer. We found no data for the split. These limits each put all of it in one place (*calculated*):

| If all of it goes to | Result |
| --- | --- |
| Air, from the vents of dissolving, degassing, baths and dryer | **14.9 kg of solvent vapour per tonne of fibre**, before any abatement |
| Evaporator condensate | 14.86 / 3,757.9 = **4.0 g per kg of condensate**, of which 3.4 g is methanol. Its oxygen demand is about 22 kg of O₂ per tonne of fibre (1.50 kg per kg of methanol, 1.51 per kg of methyl acetate) |

**The caustic bath may split the methyl acetate** into methanol and sodium acetate. If all 2.07 kg reacts, it takes
1.1 kg of caustic soda and gives 0.9 kg of methanol and 2.3 kg of sodium acetate (*calculated*, one to one). Methanol
would then be 13.7 kg. How much reacts is **OPEN**, and it is not in the balance.

### Spin bath

| Item | Amount | Arithmetic |
| --- | ---: | --- |
| Water in with the solution | 4,711.0 kg | 4,807.1 × 0.98 |
| Water out with the fibre | 972.6 kg | 1.0 kg/kg |
| **Water to evaporate** | **3,738.4 kg** | Difference |
| Liquor out with the fibre | 1,024.5 l | 972.6 / 0.9493 |
| Sodium sulfate carried out, so make-up | 235.6 kg | 230 g/l |
| Caustic soda carried out | 30.7 kg | 30 g/l |
| Caustic soda bound by boric acid | 12.6 kg | 19.45 × 40.00 / 61.83, one to one (**ASSUMED**) |

**Circulating liquor is about 100 times the make-up.** If the sulfate may fall from 230 to 220 g/l in one pass
(**ASSUMED**), the bath needs 220 × 4.711 / 10 = **104 m³ of liquor per tonne**. It carries 23.8 t of sulfate, against
0.24 t of make-up. This treats volumes as additive.

### Acid bath

| Item | kg | Arithmetic |
| --- | ---: | --- |
| Acid that neutralises caustic soda | 53.1 | (30.7 + 12.6) × 98.08 / (2 × 40.00) |
| Sodium sulfate formed | 76.9 | 43.3 × 142.04 / (2 × 40.00) |
| Water formed, to evaporate | 19.5 | 43.3 × 18.02 / 40.00 |
| Acid carried out | 75.5 | 70 g/l × 1,078.4 l |
| Sodium sulfate carried out | 323.5 | 300 g/l × 1,078.4 l |
| Sodium sulfate make-up | 11.0 | 323.5 − 235.6 − 76.9 |

The fibre carries out more acid than it consumes, so squeezing before the rinse saves acid and caustic soda together.

### Rinse

- **Water:** 3,548 kg for three stages, or 3.65 kg per kg of water in the fibre. The salt left is
  (R − 1) / (R⁴ − 1) of the inlet for a ratio R of 3.65, or 1.5%. One mixing stage would need about 64 t.
- **Neutralising the effluent:** 75.5 × 2 × 40.00 / 98.08 = 61.6 kg of caustic soda. It forms 109.3 kg of sodium sulfate
  and 27.7 kg of water.
- **Boric acid removed:** 19.45 − 0.0045 × 972.6 = **15.1 kg**, or 2.6 kg of boron. The table puts all of it in the
  rinse. In reality part stays in the two baths, so they need a purge.

### Whole process

| kg per t of fibre | In | Fibre | Polymer waste | Evaporator water | Dryer water | Rinse effluent | Volatiles, outlet **OPEN** |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| PVA | 992.4 | 943.4 | 49.0 | – | – | – | – |
| Residual volatiles in the powder | 15.2 | – | 0.3 | – | – | – | 14.9 |
| Sodium acetate in the powder | 3.3 | – | 0.1 | – | – | 3.3 | – |
| Boric acid | 19.8 | 4.2 | 0.5 | – | – | 15.1 | – |
| Finish | 4.9 | 4.7 | 0.1 | – | – | – | – |
| Caustic soda | 104.9 | – | – | – | – | – | – |
| Sulfuric acid | 128.6 | – | – | – | – | – | – |
| Sodium sulfate | 246.6 | – | – | – | – | 432.8 | – |
| Water for the solution | 4,807.1 | – | 96.1 | 3,757.9 | 972.6 | 27.7 | – |
| Rinse water | 3,548.5 | – | – | – | – | 3,548.5 | – |
| Moisture taken up from air | 49.1 | 47.6 | 1.5 | – | – | – | – |
| **Total** | **9,920.4** | **1,000.0** | **147.7** | **3,757.9** | **972.6** | **4,027.4** | **14.9** |

**Residual: 0.0 kg on the full figures; the rounded columns differ by 0.1 kg.** This is no proof of the inputs, because
make-up and evaporation are found by difference. In the water row, 4,807.1 kg enters and 47.2 kg forms in the two
neutralisations (19.5 + 27.7), which adds up to the 4,854.3 kg leaving. Sulfate also closes: 246.6 / 142.04 +
128.6 / 98.08 = 3.05 kmol in, and 432.8 / 142.04 = 3.05 kmol out.

**The condensate could supply the rinse.** It is 3.76 t against 3.55 t of rinse water. Fresh water would then be mainly
the 4.8 t for the solution. Whether the condensate is clean enough is **OPEN**: it may hold up to 4.0 g/kg of
[residual solvent](#residual-volatiles-in-the-powder), which would then end in the rinse effluent or the dryer exhaust.

### Recovering the rinse salt

Without recovery, 433 kg of sodium sulfate leaves per tonne of fibre. Full recovery means evaporating another 3.58 t of
water, or 8.1 GJ in a single effect. The plant would then stop buying 247 kg of sulfate and have **186 kg to sell**
(*calculated*: 128.6 × 142.04 / 98.08), since every kilogram of acid ends as sulfate. Boric acid would build up in the
loop, so a boron outlet is needed. Actual plant practice is **OPEN**.

### Sensitivity

| Change from the reference (**ASSUMED** unless cited) | PVA powder, kg | Sodium sulfate, kg | Sulfuric acid, kg | Caustic soda, kg | Evaporation, kg |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Reference** | **1,011** | **247** | **129** | **105** | **3,758** |
| Carry-over 0.5 kg/kg, acid bath surplus purged to the effluent | 1,011 | 118 | 73 | 60 | 4,225 |
| Carry-over 0.5 kg/kg, acid bath surplus returned to the spin bath | 1,011 | 110 | 73 | 60 | 4,242 |
| Carry-over 2.0 kg/kg | 1,011 | 516 | 242 | 197 | 2,799 |
| Solution at 15% PVA, as in [2, 10:41–43] | 1,011 | 247 | 129 | 105 | 4,521 |
| Both losses halved | 985 | 243 | 127 | 103 | 3,701 |
| Both losses doubled | 1,065 | 255 | 133 | 108 | 3,878 |

**Less carry-over saves chemicals but raises evaporation**, because more water stays behind in the bath.

**At half the carry-over the acid bath has too much sulfate.** The spin bath still loses 117.8 kg, which must be made
up. The acid bath receives these 117.8 kg and forms 49.6 kg, but only 161.8 kg leave with the fibre. Its make-up is
therefore zero, and a **surplus of about 5.7 kg/t** must leave another way. The surplus starts below a carry-over of
about 0.67 kg/kg. The other rows have none. The two rows show the two outlets:

- **Purge to the effluent.** The surplus leaves as 19.0 l of acid bath liquor with 1.3 kg of acid and 17.1 kg of water.
  The acid is replaced, and neutralising it takes 1.1 kg of caustic soda. The surplus saves no make-up, so the plant buys
  the full 118 kg. The purge takes more water than the 12.6 kg formed in the bath, so nothing is evaporated there and
  4.5 kg of water is added.
- **Return to the spin bath.** The same liquor replaces 5.7 kg of make-up, and its acid forms another 1.9 kg of sulfate
  with caustic soda. Make-up falls to 117.8 − 5.7 − 1.9 = 110.2 kg. Evaporation rises to 4,242 kg, as shown
  below. The liquor may also bring boric acid and dissolved PVA back, so whether a plant can do this is **OPEN**.

**Water balance of the return case** (*calculated*, kg per tonne of fibre):

| Step | Water, kg | Arithmetic |
| --- | ---: | --- |
| Acid bath: carried in by the fibre | 486.3 | 972.6 × 0.5 |
| Acid bath: formed by neutralisation | 12.6 | (15.4 + 12.6) × 18.02 / 40.00 |
| Acid bath: carried out by the fibre | −486.3 | 972.6 × 0.5 |
| Acid bath: returned with the surplus liquor | −17.1 | 19.0 l × 0.902 kg/l |
| **Acid bath: fresh water to add** | **4.5** | 17.1 − 12.6 |
| Spin bath: solution water less fibre water | 4,224.7 | 4,711.0 − 486.3 |
| Spin bath: returned liquor water | 17.1 | 12.6 formed + 4.5 added |
| Spin bath: formed when the returned acid is neutralised | 0.5 | 1.3 × 2 × 18.02 / 98.08 |
| **Total evaporation, all in the spin bath** | **4,242.3** | 4,224.7 + 17.1 + 0.5 |

Over both baths, 4,711.0 + 12.6 + 4.5 + 0.5 = 4,728.6 kg enters or forms, and 4,242.3 + 486.3 = 4,728.6 kg leaves.

**The 12.6 kg is already in the total**, because it leaves the acid bath as part of the 17.1 kg. Adding it again would
give 4,254.9 kg. That total is right only if the acid bath also evaporates its 12.6 kg. It would then need 17.1 kg of
fresh water instead of 4.5 kg, so the extra evaporation gains nothing.

Use the purge row unless the return is shown to work.

## Energy

| Heat demand, before losses | GJ per t | Arithmetic |
| --- | ---: | --- |
| Warming the solution water from 20 to 95 °C | 1.51 | 4,807.1 kg × 314.1 kJ/kg |
| Bath evaporation, single effect | 8.48 | 3,757.9 kg × 2,256.5 kJ/kg |
| Fibre drying | 2.52 | 972.6 kg × (2,256.5 + 335.1) kJ/kg |
| **Total, single effect** | **12.51** | |
| **Total, three effects** | **7.42** | Bath evaporation divided by a steam economy of 2.5 (**ASSUMED**) |

- **Property values:** IAPWS-95 at 101.325 kPa, where water boils at 99.97 °C [15].
- **Simplified (all ASSUMED):** no boiling-point rise, no heating of the bath liquor to boiling, no heat recovery between
  steps, and evaporation at atmospheric pressure.
- **Left out and OPEN:** heating the polymer, holding 104 m³ of liquor at temperature, wet and dry hot drawing, and
  hot-air losses in the dryer.
- **Electricity is OPEN.** So is measured plant energy: we found no usable source for either.

These are heat demands, not steam or fuel. Do not use them as a plant energy figure.

## Formaldehyde variant

This variant makes the fibre stand up to hot water. Formaldehyde links pairs of hydroxyl groups under acid.

| Item | Value | Basis |
| --- | --- | --- |
| Usual bath | 20–50 g/l formaldehyde, 200–270 g/l sulfuric acid | [2, 7:1–3] |
| Bath for autoclaved cement | 100–250 g/l formaldehyde, 30–80 g/l sulfuric acid, 70–100 °C | [2, 6:62–68] |
| Groups converted | 20–35 mol% preferred | [2, 6:59–61] |
| Formaldehyde bound | **68–119 kg per tonne of PVA** | *Calculated*: 0.20 or 0.35 / 2 × 30.03 / 44.05 |
| Formaldehyde carried out, usual bath | 20–50 kg per tonne of PVA | *Calculated* at 1 l of liquor per kg of PVA (**ASSUMED**) |

The carried-out aldehyde is of the same order as the bound aldehyde. Rinse recovery and off-gas treatment would therefore
belong inside the boundary. Recovery practice and air losses are **OPEN**. `formaldehyde-1` and
`formaldehyde-silver-1` could supply the feed.

## If a chloride fibre is wanted later

- **Vinyon** is spun from a 23% solution in acetone or methyl ethyl ketone into warm air [6, p. 6.9-17]. That is 3.35 kg
  of solvent per kg of polymer (*calculated*: 77 / 23). The emission factor is **150 kg of organic vapour per tonne of
  fibre after recovery** [6, Table 6.9-2 and note m, pp. 6.9-7 and 6.9-8], or about 4.5% of the solvent (*calculated*).
- **The French PVC fibre plant** stores carbon disulfide, acetone and their mixture [7, p. 2], which points to a mixed
  solvent.
- **`pvc-1` makes suspension PVC.** Whether its chain length and solubility suit fibre is **OPEN**. It makes no copolymer,
  so it cannot supply vinyon.
- **Polyvinylidene chloride:** `vinylidene-chloride-1` makes the monomer only. The fibre process is **OPEN**.

## Library interfaces

This brief changes none of these files.

| Interface | Use |
| --- | --- |
| `polyvinyl-alcohol-1` | Supplies the feed once its degree of polymerisation is set |
| `chlor-alkali-1`, `sulfuric-acid-1` | Caustic soda and sulfuric acid, converted from their product strengths |
| [Sodium sulfate brief](1364-sodium-sulfate-sodium-sulfide.md), `viscose-staple-1` | By-product sulfate that could meet the 247 kg/t. With full recovery this plant competes as a seller |
| `boric-acid-by-its-boron` in `lci/open/feeds-w8c.yaml` | Open screening data for boric acid |
| `lci/open/fibres-textiles.yaml` | Holds polyester, nylon, acrylic and viscose fibre, but no polyvinyl fibre |

Fibre is the only product. If waste fibre or recovered sulfate is sold,
[system model §2](../system-model.md#2-multi-functionality) applies.

## Hazards and emissions

- **Boric acid** may damage fertility and the unborn child (EU class Repr. 1B, H360FD) [16]. The fibre itself holds
  0.42% (*calculated*). Duties for the product under chemicals law are **not assessed**.
- **Boron in the effluent** is about 2.6 kg/t. A patent notes that water with much boric acid needs a special treatment
  process [17, 1:61–66]. Limits and removal are **OPEN**.
- **Sulfate** leaves at 433 kg/t without recovery. Discharge limits are **not assessed**.
- **Solvent emissions are OPEN.** The powder releases up to 14.9 kg/t of methanol and methyl acetate to air, condensate or
  effluent. Both are flammable and methanol is toxic (`polyvinyl-alcohol-1`, `README.md`). Vapour in the dissolver and
  degassing vents, the need for abatement and condensate treatment are **not assessed**.
- **Dissolved PVA** in the effluent is **OPEN**. The balance puts all PVA losses in the waste.
- **Corrosives and heat.** Caustic soda and sulfuric acid baths stand next to each other, and mixing them releases heat.
  The solution, hot baths and 230 °C drawing add burn risks.
- **Dust and fire.** Powder handling, drying and cutting can release combustible dust. Dust load and ignition data are
  **not assessed**.
- **Formaldehyde, variant only.** The US workplace limit is 0.75 ppm over eight hours and 2 ppm over 15 minutes [18]. Air
  emissions are **OPEN**.
- **Chloride fibres** bring flammable solvents and, for the French plant, toxic carbon disulfide. **Not assessed** further.

## Open points

1. Bath liquor carried out by the fibre after squeezing.
2. Evaporator type, steam use and salt recovery at a real plant.
3. Rinse water use and number of stages.
4. Where the boron goes, and how it is removed.
5. Polymer losses in spinning, drawing and cutting.
6. Degree of polymerisation of the `polyvinyl-alcohol-1` product.
7. Electricity, and heat for hot drawing.
8. Output since 2010, the share of each spinning route, and whether any plant runs the selected one.
9. A cement-grade fibre recipe with both bath data and room-temperature strength.
10. Where the residual volatiles of the powder leave: vents, condensate, effluent or dryer. This also needs a measured
    solvent content of the powder.

**Priority: keep P3.** Making PVA fibre is commercial: output, capacity and cement grades are documented [4, 5, 9]. **That
a plant uses the selected route is not verified.** The boric acid recipe comes from a patent example [1], and [2] only names
the route as known. The sources on production do not say which route they cover. The feed exists in the library, so this
is still a sound candidate, but as a patent-based design and not as a model of a known plant. The tonnage is also small,
and salt and energy use rest on assumptions. Start a process folder once points 1, 2 and 6 are settled. Settle point 8
before calling the route commercial.

## Source register

Read on 29 December 2026. Only facts were taken, restated in our own words. No text, table or figure is copied.
"USPTO text" means that, by the office's own terms, patent text is typically free of copyright unless it carries a notice.

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | [US 3,850,901](https://patents.google.com/patent/US3850901A/en), Polyvinyl alcohol fibers, 26 November 1974. Example 1 | Reference recipe | USPTO text |
| 2 | [US 5,380,588](https://patents.google.com/patent/US5380588A/en), Polyvinyl alcohol-based synthetic fiber, 10 January 1995 | Cement use, polymer needs, formaldehyde baths | USPTO text |
| 3 | [US 3,776,994](https://patents.google.com/patent/US3776994A/en), Method of manufacturing polyvinyl alcohol fiber of improved property, 4 December 1973. Tables II and III | Fibre strength | USPTO text |
| 4 | Japan METI, [2010 Yearbook of Textiles and Consumer Goods Statistics](https://www.meti.go.jp/statistics/tyo/seidou/archives/pdf/H22/seni-seikatu_H22.pdf), printed page numbers, read as the web.archive.org copy | Output and capacity | Reuse requires naming the yearbook. The ministry's terms page did not load. Terms of [e-Stat](https://www.e-stat.go.jp/en/terms-of-use), the government portal that lists this survey, are compatible with CC BY 4.0 |
| 5 | Kuraray, [Enhanced KURALON fiber manufacturing facilities completed](https://www.kuraray.com/global-en/news/2008/1205_2/), 5 December 2008 | Uses, capacity | Company copyright, facts only |
| 6 | US EPA, [AP-42, section 6.9, Synthetic Fibers](https://gaftp.epa.gov/ap42/ch06/s09/final/c06s09_1995.pdf), September 1990, reformatted January 1995 | Vinyon process and emissions | US government publication |
| 7 | French state inspectorate, [inspection report on Rhovyl, Tronville-en-Barrois](https://www.georisques.gouv.fr/webappReport/ws/installations/inspection/sHGah5AQGZFBVyxVcaQZYl2q4yUA7kSq), visit of 25 September 2023 | PVC fibre plant | Géorisques site, which applies the French Licence Ouverte to its downloadable data |
| 8 | Asahi Kasei Home Products, [PVDC fiber SARAN](https://www.asahi-kasei.co.jp/sarannet/en/) | Product is sold | Company copyright, facts only |
| 9 | Kuraray, [KURALON for cement reinforcement](https://kuralon.kuraray.com/en/products/kuralon/cement-reinforcement/) | Product is sold | Company copyright, facts only |
| 10 | China Daily, [article on Wanwei Group](https://www.chinadaily.com.cn/a/201409/26/WS5a2a41f9a3101a51ddf8fe52.html), 26 September 2014 | Unconfirmed output claim | Publisher copyright, fact only |
| 11 | [US 3,167,604](https://patents.google.com/patent/US3167604A/en), Process for the production of fibrous products consisting of polyvinyl alcohol or its derivatives, 26 January 1965 | General vinylon route | USPTO text |
| 12 | [US 2,994,576](https://patents.google.com/patent/US2994576A/en), Process for spinning polyvinyl alcohol filaments and remaining impurities therefrom, 1 August 1961 | Water and salt in wet yarn | USPTO text |
| 13 | [Regulation (EU) No 1007/2011](https://www.legislation.gov.uk/eur/2011/1007/annex/IX) on textile fibre names, UK-hosted text | Moisture allowance | EU law, reuse with acknowledgement under Decision 2011/833/EU |
| 14 | [US 5,110,678](https://patents.google.com/patent/US5110678A/en), Synthetic polyvinyl alcohol fiber and process for its production, 5 May 1992 | Solution temperature | USPTO text |
| 15 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2 (`iapws95_Tsat`, `iapws95_properties`, atomic weights) and [`thermo`](https://github.com/CalebBell/thermo) 0.6.1 (`Laliberte_density`). The IAPWS-95 and Laliberté papers were not read | Water enthalpies, bath densities, molar masses | MIT |
| 16 | [Commission Delegated Regulation (EU) 2021/849](https://eur-lex.europa.eu/eli/reg_del/2021/849/oj), Annex, index no. 005-007-00-2 | Boric acid class | EU law, reuse with acknowledgement under Decision 2011/833/EU |
| 17 | [US 5,455,114](https://patents.google.com/patent/US5455114A/en), Water soluble polyvinyl alcohol-based fiber, 3 October 1995 | Boric acid in effluent | USPTO text |
| 18 | [29 CFR 1910.1048](https://www.ecfr.gov/current/title-29/section-1910.1048), paragraph (c) | Formaldehyde limits | US regulation |
| 19 | [US 2,906,594](https://patents.google.com/patent/US2906594A/en), Polyvinyl alcohol filaments of improved dye affinity and method of preparation, 29 September 1959 | Dry spinning is known | USPTO text |

**Not used:** [Fibers, 9. Polyvinyl Fibers, Ullmann's Encyclopedia](https://doi.org/10.1002/14356007) was not read and is
a discovery pointer only.
