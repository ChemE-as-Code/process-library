---
stage: design-brief/v1
issue: 1209
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: dyes and pigments
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: absent
---
# Organic pigments (copper phthalocyanine blue, C.I. Pigment Blue 15:3)

[Issue #1209](https://github.com/ChemE-as-Code/process-library/issues/1209) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
**Unreviewed discovery brief · P3** · no process ID reserved · calculation maturity *not assessed*

Numbers in parentheses point to the source register. A figure is either cited, *calculated* from cited
figures, **ASSUMED** (our choice) or **OPEN** (not available to us). For patents, *c.* and *l.* are the
printed column and line.

## Answer

- **Product:** unsubstituted copper phthalocyanine, C₃₂H₁₆CuN₈, **CAS 147-14-8** (22), in the **β crystal form**
  (Pigment Blue 15:3), as dry powder for offset ink. Functional unit: **1,000 kg of dry finished pigment**.
- **Synthesis:** phthalic anhydride, urea and copper(I) chloride in a chlorine-free aromatic solvent, with
  ammonium molybdate as catalyst. This gives a coarse *crude blue*.
- **Finishing:** dry ball milling, then boiling in butanone (MEK) and water. No milling salt.
- **Per tonne of pigment:** 1,092 kg phthalic anhydride, 1,660 kg urea and 183 kg copper(I) chloride
  (*calculated* from one patent example and an **ASSUMED** finishing loss).
- **Urea decides the waste.** The recipe charges 3.75 mol of urea per mol of anhydride; the reactions need
  1.2. The excess leaves as ammonia, CO₂ and solid by-products such as cyanuric acid.
- **Copper:** about 5 kg/t dissolves in the acid wash (*calculated*).
- **Deployment:** Meghmani Organics (India) describes this route and this finishing sequence for its Dahej plant
  (1, pp. 71, 75). The exact combination of patent recipes used below is not verified at any plant.
- **Main gap:** no source gives a measured mass balance over both sections. The finishing recipe was
  tested on crude made from phthalonitrile, not on urea-route crude.

**Overlap:** [#1207](https://github.com/ChemE-as-Code/process-library/issues/1207) is a separate candidate for
phthalocyanine pigments. Decide which issue owns a process folder before opening one.

## Product and grade

| Item | Decision |
| --- | --- |
| Pigment | **Selected:** copper phthalocyanine blue. Its main feeds already have library processes. Quinacridones are in the [#1661 brief](1661-quinacridone-pigments.md) |
| Crystal form | **Selected:** β, a greenish blue (1, p. 72). The α form (redder) needs a sulfuric acid step (1, p. 75) and is a variant |
| Use | Offset ink. One producer sells a β-form Pigment Blue 15:3 powder for this use (2) |
| CuPc content | 96.9 wt%, carried over from the crude (3, c. 6 l. 51). Finished-grade limit **OPEN** |
| Surface area | 53.1 m²/g by nitrogen adsorption, from the finishing recipe (4, c. 7 l. 13–15) |
| Particle size | **Release limit OPEN.** Useful pigment is described as 0.005–0.2 µm (5, c. 1 l. 42). The surface area corresponds to spheres of about 0.07 µm (*calculated*, 6/(density × area), density **ASSUMED** 1.6 g/cm³) |
| Residual copper, moisture, rosin content | **OPEN** |

Crude from an organic solvent consists of needles 10–200 µm long, with little or no value as a pigment (5, c. 1 l. 35).
So **a tonne of crude and a tonne of pigment are different products**, although they have the same formula.

## Route selection

### Synthesis

| Route | Yield on the phthalic feed | Demonstrated scale found | Decision |
| --- | --- | --- | --- |
| **A. Phthalic anhydride + urea in solvent** | **93.0%** without additive, 95.5% with a surfactant (3, c. 6 l. 43–51; c. 4 l. 64–65) | Industrial: Meghmani, Dahej and Panoli (1, pp. 71, 74–75). Called industrially widely used in (3, c. 1 l. 19–20) | **Selected** |
| A2. As A, with the ammonia sent back to a first reactor | 89.0% (*calculated* from 6, c. 3 l. 45–65) | Two linked laboratory-type reactors in the example. Plant **OPEN** | Variant. Cuts urea by a third |
| B. Phthalic anhydride + urea, solvent-free | 40–80% in the older baking process (7, c. 1 l. 48); 97% in a stirred reactor under ammonia pressure, but at only 85.4% purity (7, c. 4 l. 10–13) | A patent example. Plant **OPEN** | Not selected: low purity or special reactor |
| C. Phthalonitrile + CuCl in solvent | Over 95% (7, c. 1 l. 63–64, background statement) | Used as the source of crude in BASF's finishing patent (4, c. 6 l. 58–61). Named plant **OPEN** | Not selected |
| D. Phthalonitrile + CuCl, solvent-free | 84.8% on pure product (*calculated* from 8, c. 2 l. 27–41); the patent states 86–92% (8, c. 2 l. 18–19) | Patent examples. Plant **OPEN** | Not selected |

**Why A:** it is the only route for which we found a named plant that also finishes to β pigment. Route C avoids
the urea excess and its ammonia, but uses a dearer feed (7, c. 1 l. 64–67). It deserves a comparison case, because
`phthalonitrile-1` exists: it needs at least 890 kg phthalonitrile per tonne of CuPc (*calculated*, 100% yield).

**Why a chlorine-free solvent:** trichlorobenzene can form PCBs in this reaction, because copper is present
(9, c. 1 l. 35–40). The Dahej plant uses Solvesso-150 (1, p. 75), an aromatic hydrocarbon solvent. The recipe
below uses an alkylbenzene (Hisol P). We treat the two as equivalent (**ASSUMED**).

### Finishing

| Method | Recipe | Result | Decision |
| --- | --- | --- | --- |
| **Ball milling, then solvent and water** | 30 h dry milling, then 5 h at the boil in 240 parts MEK and 200 parts water per 100 parts (4, c. 6 l. 58 to c. 7 l. 2) | β form, 53.1 m²/g without additive (4, c. 7 l. 13–15) | **Selected.** Same sequence as Dahej, which lists xylene, MEK or isobutanol (1, p. 75) |
| Salt kneading | 500 parts NaCl and 100 parts diethylene glycol per 100 parts crude, 10 h (5, Table 1, Comparative Example 2) | 0.02–0.06 µm (5, Table 2) | Variant for a controlled fine grade |
| Milling, then a shorter salt kneading | 40 min milling, then 500 parts NaCl and 80 parts glycol, 3 h at 100–110 °C (5, c. 6 l. 63 to c. 7 l. 5) | 0.02–0.06 µm; 93 parts pigment from 100 (5, c. 7 l. 9–12) | Variant |

Salt kneading would need **5.4 t of salt and about 1.1 t of glycol per tonne of pigment** (*calculated*: 500/93 and
100/93, **ASSUMING** that the 93-part recovery also holds for the 10 h recipe). It gives the better-documented
particle size. The brine makes salt and glycol recovery part of the process.

## Boundary

```text
phthalic anhydride, urea, CuCl, molybdate, make-up solvent
        |
        v
 [A1 reactor, 190-200 C] ----> NH3, CO2, water, N2 --|--> [scrubber: NOT QUANTIFIED, OPEN]
        |
        v
 [A2 vacuum dryer] ---> solvent, back to A1
        |
        v
 [A3 acid wash, filter, rinse] ---> acid liquor: copper, ammonium salts, organics
        |
        v
 [A4 dryer] ---> water vapour
        |
   CRUDE BLUE  ------------- end of section (a), start of section (b) -------------
        |
        v
 [B1 ball mill, 30 h]
        |
        v
 [B2 boil in MEK + water, 5 h] ---> MEK/water distillate, back to B2 (100 kg/t MEK lost)
        |
        v
 [B3 filter, rinse] ---> filtrate
        |
        v
 [B4 dryer] ---> water vapour, dust to bag filter
        |
        v
   PIGMENT BLUE 15:3
```

| Position | Streams |
| --- | --- |
| Purchased | Phthalic anhydride, urea, copper(I) chloride, ammonium molybdate, aromatic solvent, MEK, sulfuric acid, water, energy |
| Inside and quantified | Both sections, both solvent loops, both dryers. The gas side is quantified **up to the reactor outlet** (the bar in the drawing) |
| Part of the plant, but **excluded from the quantified balance** | The ammonia scrubber. All its streams are **OPEN**, see [the scrubber](#the-ammonia-scrubber) |
| Leaves as product | Pigment. Ammonia solution from the scrubber is a possible co-product: amount **OPEN**, no credit taken |
| Leaves as waste | Raw reactor gas to the scrubber (scrubbed gas **OPEN**), acid liquor, filtrates, solvent residues, dust |
| Outside | Copper removal and wastewater treatment, making the feeds, packing, dispersing in ink |

## (a) Synthesis and recovery of crude

### Conditions

| Step | Conditions | Source |
| --- | --- | --- |
| Reaction | 190–200 °C, atmospheric pressure, 4 h | (3, c. 4 l. 56–57), applied to Comparative Example 2 at (3, c. 6 l. 47–48) |
| Charge, parts | 59.2 phthalic anhydride, 90 urea, 9.9 CuCl, 0.178 ammonium molybdate, 112 alkylbenzene | (3, c. 6 l. 43–46) |
| Molar ratio | Anhydride : urea : CuCl = 1 : 3.75 : 0.250 | *calculated* |
| Product | 55.3 parts at 96.9% purity, 93.0% yield | (3, c. 6 l. 49–51) |
| Solvent removal | 175 °C, 5 mmHg, 3 h | (10, c. 5 l. 5–6) |
| Acid wash | 1,200 g of 1% sulfuric acid on the residue that gave 171 g of crude, 60 °C, 2 h, then rinse with 60 °C water | (10, c. 5 l. 15–20; 171 g: c. 8 l. 1–2) |

**Two recipes are combined here (ASSUMED).** Source (3) washes with 1% caustic soda (c. 4 l. 60–63). We use the acid wash
of (10), because the Dahej plant leaches with spent acid at 85 °C (1, p. 75). Dahej also differs from this recipe in
two points: 183 °C for 2 h, and copper(II) chloride instead of copper(I) (1, p. 75). Panoli uses copper(I) chloride
(1, p. 74).

The example without surfactant is the reference because its printed mass, purity and yield agree: we recalculate 93.1%.
Its weakness is mixing: a gummy intermediate stuck to the wall (3, c. 6 l. 51–54).

### Reactions

| Step | Reaction |
| --- | --- |
| Urea releases ammonia | CO(NH₂)₂ + H₂O → 2 NH₃ + CO₂ |
| Ring formation | 4 C₈H₄O₃ + 8 NH₃ + Cu → C₃₂H₁₆CuN₈ + 12 H₂O |
| Copper(I) chloride supplies the copper | CuCl + 4/3 NH₃ → Cu + NH₄Cl + 1/6 N₂ |
| **Overall** | **24 C₈H₄O₃ + 28 CO(NH₂)₂ + 6 CuCl → 6 C₃₂H₁₆CuN₈ + 28 CO₂ + 44 H₂O + 6 NH₄Cl + N₂** |

These are bookkeeping reactions, not a mechanism. The third row is needed for the electron balance: starting
from CuCl, one electron per copper must come from somewhere. A producer's filing writes the same products,
NH₄Cl and N₂ (11, p. 3). Chlorination of the ring is another way to close it, and its share is **OPEN**.

### Balance of the reactor feeds

Per 1,000 kg of finished pigment, so **1,020 kg of crude**. The off-gas was not measured. The table shows two
**named cases**, not limits:

- *Case 1:* the excess urea turns only into cyanuric acid and ammonia (3 urea → C₃H₃N₃O₃ + 3 NH₃).
- *Case 2:* the excess urea first uses up all reaction water by hydrolysis; the rest goes as in case 1.

| In | kg/t | Out | Case 1, kg/t | Case 2, kg/t |
| --- | ---: | --- | ---: | ---: |
| Phthalic anhydride | 1,091.9 | **Crude blue** (988.4 CuPc, 2.9 free copper, 28.8 organics) | 1,020.0 | 1,020.0 |
| Urea | 1,660.0 | Ammonia | 329.5 | 547.7 |
| Copper(I) chloride | 182.6 | CO₂ | 364.9 | 928.5 |
| Ammonium molybdate | 3.3 | Water | 230.7 | 0.0 |
| | | Nitrogen | 8.2 | 8.2 |
| | | Ammonium chloride | 94.2 | 94.2 |
| | | Dissolved copper, as CuCl | 8.3 | 8.3 |
| | | Cyanuric acid | 832.5 | 281.5 |
| | | Unconverted anhydride, as phthalimide | 46.2 | 46.2 |
| | | Molybdate | 3.3 | 3.3 |
| **Total** | **2,937.8** | **Total** | **2,937.8** | **2,937.8** |

Rows are rounded; the unrounded totals are 2,937.9 kg. The residual is zero **by construction**, because the by-products are derived from the feeds. Carbon and nitrogen
also balance atom by atom in both cases (script below).

**ASSUMED in this table:** 6.9% of the anhydride does not reach the pigment, and all of it is counted as phthalimide. Free copper
is 0.28% of the crude (10, c. 8 l. 1–4). Printed organics are the rest of the impurity. Cyanuric acid does form
from urea here and stays in the reaction product (12, c. 6 l. 41–44), but its amount is **OPEN**.

The gas rows are **raw gas at the reactor outlet, before the scrubber**. They are not emissions and not a product.

### The ammonia scrubber

A plant needs one: Dahej has a three-stage water scrubber (1, p. 75). It is **excluded from every total in this brief**, because the raw
gas is known only as two cases and no source gives matched scrubber flows.

| Scrubber stream | Value |
| --- | --- |
| In: raw reactor gas | 933 kg/t in case 1, 1,484 kg/t in case 2 (*calculated*: ammonia, CO₂, water and nitrogen above); solvent vapour and phthalimide **OPEN** |
| In: water | **OPEN** |
| In: acid, if a last acid stage is used | **OPEN** |
| Out: ammonia or ammonium carbonate solution | **OPEN** amount and CO₂ content. One plant design states 12–15% ammonia (11, p. 9) |
| Out: ammonium salt from an acid stage | **OPEN** |
| Out: scrubbed gas with residual ammonia, CO₂, nitrogen and solvent | **OPEN** |
| Cooling and power | **OPEN** |

### Washing, solvent and losses

| Stream | kg/t pigment | Basis |
| --- | ---: | --- |
| Solvent charged | 2,066 | *calculated*: 2,015 returned + 51 make-up |
| Solvent lost | 51 | **ASSUMED**, from a plant design with 3,250 kg in and 3,200 kg recovered per 1,000 kg crude (11, p. 5). Split between off-gas, liquor and crude **OPEN** |
| Dilute acid, 1% | 7,158 | *calculated*, 1,200/171 × 1,020; holds 72 kg H₂SO₄ |
| Water evaporated from the crude cake | 1,224 | **ASSUMED** 1.2 kg/kg, as in (11, p. 5) |
| Acid liquor to treatment | 5,934 plus dissolved by-products | *calculated* by difference |
| Rinse water | **OPEN** | The patent rinses until acid-free and gives no volume |

**Will the by-products dissolve?** The wash would have to remove 280–830 kg of cyanuric acid per tonne in 7.2 t of
liquor. We have no solubility source, so this is **OPEN**, and it may decide the wash volume.

### Check against plant filings

| Feed, kg per kg crude | This brief | Meghmani, Panoli (13, p. 1) | Narayan design (11, p. 5) |
| --- | ---: | ---: | ---: |
| Phthalic anhydride | 1.071 | 1.075 | 1.100 |
| Urea | 1.627 | 1.584 | 1.220 |
| Copper(I) chloride | 0.179 | 0.196 | 0.200 |
| Ammonium molybdate | 0.0032 | 0.0035 | 0.003 |

The Meghmani column is *calculated* from the monthly tonnages for 1,125 t of blue, existing plus proposed. The laboratory recipe agrees
well with it. Urea varies between plants, so the urea excess is a design choice, not a constant.

## (b) Finishing to pigment

### Conditions

| Step | Conditions | Source |
| --- | --- | --- |
| B1 mill | Ball mill, 30 h, no milling aid. Gives 0.02 µm primary particles stuck together in lumps of up to 150 µm | (4, c. 6 l. 58–67) |
| B2 solvent | 240 parts MEK and 200 parts water per 100 parts milled blue; 5 h at the boil | (4, c. 6 l. 67 to c. 7 l. 1) |
| B2 recovery | MEK distilled off as its azeotrope with water | (4, c. 7 l. 1–2) |
| B3, B4 | Filter from the water and dry. Drying temperature **OPEN** | (4, c. 7 l. 2–4) |

Dry milling breaks the crystals but also turns part of the β form into α and locks the particles into lumps.
The solvent turns α back into β and frees the particles (10, c. 4 l. 34–45).

**The feed purity matters.** Urea-route crude made without a sulfur additive was milled for 10 h and put in isopropanol at
35 °C. The acid-washed crude still held 16% α after one hour; the water-washed crude held 35% (10, Tables 1 and 2,
Comparative Example 1). So the acid wash belongs to the finishing result, not only to effluent control. Whether
5 h in boiling MEK gives pure β from this crude is **OPEN**.

Example 1 of (4) also used 2 parts of a pigment derivative. We take its comparison product, made without it.

### Balance

Of the 2,448 kg MEK charged per tonne, **100 kg is lost and 2,348 kg returns**. Where it is lost is **OPEN**, so the table
shows two **named cases**, not limits:

- *Vent case:* all MEK distils, and 100 kg of it escapes as vapour before or in the condenser, with the water that belongs to it.
- *Slurry case:* 100 kg MEK is not distilled and stays in the slurry. It leaves with the filtrate and the dryer vapour.

| In | kg/t | Out | Vent case, kg/t | Slurry case, kg/t |
| --- | ---: | --- | ---: | ---: |
| Crude blue | 1,020.0 | **Pigment Blue 15:3** | **1,000.0** | **1,000.0** |
| MEK make-up | 100.0 | Blue lost: dust, fines in filtrate, dissolved impurities | 20.0 | 20.0 |
| Fresh water | 1,773.3 | MEK lost to the vent | 100.0 | 0.0 |
| | | Water lost with that vapour | 11.4 | 0.0 |
| | | MEK lost with filtrate and dryer vapour | 0.0 | 100.0 |
| | | Water evaporated in the dryer | 1,200.0 | 1,200.0 |
| | | Water in the filtrate, before rinsing | 561.9 | 573.3 |
| **Total** | **2,893.3** | **Total** | **2,893.3** | **2,893.3** |

The MEK loop (*calculated*; azeotrope at 89.8 wt% MEK and 74 °C from UNIFAC (16)):

| kg/t | Vent case | Slurry case |
| --- | ---: | ---: |
| MEK charged: 2,348.0 returned + 100.0 fresh | 2,448.0 | 2,448.0 |
| Water charged: 266.7 returned + 1,773.3 fresh | 2,040.0 | 2,040.0 |
| Vapour distilled: MEK + water | 2,448.0 + 278.1 | 2,348.0 + 266.7 |
| Lost from that vapour: MEK + water | 100.0 + 11.4 | 0.0 |
| Distillate returned to the next batch: MEK + water | 2,348.0 + 266.7 | 2,348.0 + 266.7 |
| Water left in the slurry | 1,761.9 | 1,773.3 |

Both cases return the same distillate, so the fresh water is the same. It can go back undried, because the next batch
needs 2,040 kg water anyway.

- **Crude demand is ASSUMED at 1,020 kg/t**, the middle of three plant designs: 1,010 (11, p. 7), 1,020 (14, p. 32) and
  1,030 (15, p. 17). The patent recovers 99.8 parts from 100 at laboratory size (4, c. 7 l. 4). We **ASSUME** the
  product keeps the 96.9% CuPc content of the crude.
- **MEK make-up is ASSUMED at 100 kg/t**, from the Panoli tonnage of 42.5 t MEK per month for 425 t of β blue
  (13, p. 1), or 4.1% of the charge. That plant lists isobutanol and xylene as well, so its real solvent split is **OPEN**.
- **Dryer water is ASSUMED** at 1,200 kg/t, as in (11, p. 7). Other designs give 1,730 (15, p. 17) and 1,800 (14, p. 32).
- **Rinse water is OPEN** and is not in the table. It enters and leaves in equal amount. Plant designs use
  4,930 (15, p. 17) to 25,000 kg/t (14, p. 32).

Those three designs use xylene or isobutanol, and two of them add 100–150 kg/t of salt to the mill (14, p. 32; 15, p. 17).
Meghmani also buys 90 kg of rosin per tonne of β blue (*calculated* from 13, p. 1). A rosin-treated grade contains less CuPc
per tonne, so it is a different product.

## Whole process

| Per tonne of pigment | Value |
| --- | ---: |
| CuPc in pigment | 969 kg |
| Yield, phthalic anhydride to finished CuPc | 91.3% (*calculated*: 93.1% × 1,000/1,020) |
| Material lost between crude and pigment | 20 kg |
| Dryings | 2 |
| Solvent use | 2.07 t aromatic + 2.45 t MEK charged; 2.01 t + 2.35 t returned |

### Sensitivity

| Case | Anhydride, kg/t | Urea, kg/t | CuCl, kg/t |
| --- | ---: | ---: | ---: |
| **Reference** | 1,092 | 1,660 | 183 |
| Surfactant in the reactor (3, c. 4 l. 49–65); crude is 98.2% pure | 1,078 | 1,421 | 177 |
| Ammonia returned to a first reactor (6, c. 3 l. 45–65); crude is 97% pure | 1,144 | 1,066 | 191 |
| Finishing needs 1,010 kg crude | 1,081 | 1,644 | 181 |
| Finishing needs 1,030 kg crude | 1,103 | 1,676 | 184 |

**The ammonia recycle is the largest lever:** it saves about 590 kg of urea per tonne and costs about 50 kg more anhydride.

## Emissions and effluent

| Issue | What we can say |
| --- | --- |
| **Ammonia** | 330–548 kg/t in the raw gas in the two cases (*calculated*). Capture and emission are **OPEN**, because the scrubber is not quantified. Plants scrub it with water (1, pp. 74–75). Panoli's by-product tonnage, 653 t/month of ammonium sulfate for 1,125 t of blue (13, p. 1), holds only about 150 kg NH₃ per tonne of blue (*calculated*). Where the rest goes is **OPEN** |
| **CO₂** | 365–929 kg/t in the raw gas, from urea. Part is absorbed with the ammonia as ammonium carbonate (1, p. 74) |
| **Phthalimide** | Leaves with the reaction gases (7, c. 1 l. 50–53). It can deposit and block the off-gas line. Amount **OPEN** |
| **Copper** | 117.2 kg/t is fed; 109.0 is in the CuPc, 2.9 is free copper in the crude and **5.3 dissolves**. In the acid wash alone that is about 740 mg/kg (*calculated*) |
| **Copper limits** | US rules for organic chemicals list blue crude and phthalocyanine pigments as complexed copper wastes, and exempt such copper from their numeric limits (17, §414.11(f), Appendix B). A permit must therefore set the limit. For scale, the general limit is 3,380 µg/L daily and 1,450 µg/L monthly (17, §414.91) |
| **Molybdenum** | 3.3 kg/t of ammonium molybdate, **ASSUMED** to leave with the liquor |
| **Finishing salt** | None in the selected route. Salt kneading would add about 5.4 t/t |
| **PCBs** | Avoided at the source by using no chlorinated solvent. US limits for unintended PCBs in products are 25 ppm as annual average and 50 ppm maximum (18, §761.3). Test the purchased solvent and the recycle loop |

## Energy

**No source we read gives metered steam or power for a plant.** This is a screening estimate from the recipe.

| Duty | Heat, GJ/t | Basis (*calculated*) |
| --- | ---: | --- |
| Heat the reactor charge, 25 → 195 °C | 1.59 | 2,938 kg solids at 1.7 and 2,066 kg solvent at 2.1 kJ/(kg K), both **ASSUMED**; melting not counted |
| Evaporate the aromatic solvent | 0.62 | The full charge of 2,066 kg at 300 kJ/kg, **ASSUMED** |
| Heat the acid wash, 25 → 60 °C | 1.05 | 7,158 kg as water (16) |
| Dry the crude | 3.15 | 1,224 kg water, heated to and evaporated at 100 °C (16) |
| Heat the finishing slurry, 25 → 74 °C | 0.70 | 2,040 kg water (16), 2,448 kg MEK at 1.98 (16), returned and fresh liquid both taken at 25 °C (**ASSUMED**), and 1,020 kg crude at 1.0 kJ/(kg K) (**ASSUMED**) |
| Distil the MEK azeotrope | 1.72 | Vent case: 2,448 kg MEK at 439 and 278 kg water at 2,323 kJ/kg (16). Slurry case: 2,348 and 267 kg, 1.65 GJ/t |
| Dry the pigment | 3.08 | 1,200 kg water, as above |
| **Sum** | **11.9** | Vent case; 11.8 in the slurry case. About 14 GJ fuel in both, at 85% boiler efficiency (**ASSUMED**) |

- **The two dryings are half of the heat.** The first exists only because the mill needs dry crude.
- **Reaction heat is not included.** Splitting urea with water takes about 134 kJ/mol (*calculated* (16)), or 1.1 to
  2.8 GJ/t for the urea hydrolysed in cases 1 and 2. The heat of ring formation is **OPEN**.
- Also **OPEN**: rinse-water heating, vessel losses during the 4 h and 5 h holds, dryer air losses, vacuum, cooling, and
  the ammonia scrubber (pumps, fan, heat of absorption).
- **Milling power is OPEN.** One patent runs a 180 kW, 10 m³ ball mill for 12 h and gives 2,160 kWh per tonne of
  product (19). *Illustration only:* the same mill running for 30 h at full motor load would use 5,400 kWh/t. Mill
  power may therefore matter more than any single heat duty. The same patent claims that salt kneading takes many times
  more, but it compares with its own method and we did not verify this.

## Library crosswalk

| Feed | Producer in the library | Remark |
| --- | --- | --- |
| Phthalic anhydride | `phthalic-anhydride-1` | 99.99 wt% melt; direct fit |
| Urea | `urea-1` | Prilled fertiliser grade. Plants specify a "T G" grade (13, p. 1), which we read as technical grade; limits on biuret and coating are **OPEN** |
| Copper(I) chloride | `copper-i-chloride-1` | 300 t/a covers about 1,640 t/a of pigment (*calculated*) |
| Phthalonitrile (routes C, D) | `phthalonitrile-1` | Not used in the reference |
| Ammonium molybdate | [#1095 brief](1095-molybdenum-compounds.md) | No process. Small flow |
| MEK | `butanone-1` | Fit |
| Sulfuric acid | `sulfuric-acid-1` | Fit. Spent acid from an α-blue plant is the usual source (1, p. 75) |
| Aromatic solvent, Hisol P or Solvesso-150 type | **Gap** | Purchased |
| Ammonia solution | `ammonium-hydroxide-1` | Same kind of product, but this one contains carbonate. Amount and strength **OPEN** |
| Users | [#1135 paints brief](1135-paints-coatings.md) | Could take pigment; that brief covers wall paint |

## Deployment

| Plant | Evidence | What it supports |
| --- | --- | --- |
| **Meghmani Organics, Dahej, India** | 12,600 t/a for crude, α and β blue together, running since 2013 (1, p. 71). Process text: anhydride and urea in Solvesso-150, vacuum dryer, acid leach, spin-flash dryer, ball mill, reflux with xylene, MEK or isobutanol (1, p. 75) | The selected synthesis **and** finishing sequence |
| Meghmani Organics, Panoli, India | 17,400 t/a for the same three products (1, p. 71). Uses o-nitrotoluene as solvent (1, p. 74) | The synthesis chemistry, with another solvent |

Both rows are statements by the company. The capacity is not split by product, and output is not given. The 2026 investor
presentation still lists both plants (20, p. 7). Sources 11, 14 and 15 are designs for proposed plants, not proof of operation.

## Hazards

**Not assessed.** Points to resolve before any design:

- hot aromatic solvent at 190–200 °C, with ammonia, CO₂ and foam released during the reaction;
- blocked vent lines from phthalimide and ammonium salts;
- MEK vapour above its boiling point, in the same building as a fine organic powder;
- opening a ball mill that holds very fine dry pigment: dust explosion and self-heating data **OPEN**;
- workplace limits in the US (8 h average): phthalic anhydride 2 ppm, ammonia 50 ppm, MEK 200 ppm (21, Table Z-1);
- if route C or D is chosen: the ring formation starts at 140–150 °C, ends within minutes and releases much heat (8, c. 2 l. 5–9).

## Open points

1. **A matched trial:** urea-route crude through ball mill and MEK/water, with weighed product, X-ray crystal form,
   surface area and particle size.
2. **Fate of the excess urea:** off-gas analysis, and cyanuric acid in the residue and the wash. Then a **scrubber balance**:
   water, solution strength, CO₂ capture and residual ammonia.
3. **Rinse volumes** after both filters, with copper, ammonium and organics in each liquor.
4. **Solvent losses** in both loops: size, and split between vent, filtrate and dryer. Also solvent left in the pigment.
5. **Plant energy:** mill power, both dryers, steam.
6. **Product specification** for offset ink: particle size, colour strength, free copper, rosin.
7. **Batch size, cycle time and annual output.**
8. **A phthalonitrile comparison case** with a named plant.

**Recommendation:** keep **P3**. Settle the overlap with #1207 first, then close points 1 to 3. The deployment evidence covers the
route at Dahej; it does not cover the recipe numbers.

## Balance script

Reproduces the reactor balance, the copper account, both MEK cases and the energy table. Run it with
`uv run --no-project --with chemicals==1.5.2 python <file>`.

```python
from chemicals import iapws
from chemicals.elements import periodic_table as pt

mw = lambda **f: sum(pt[e].MW * n for e, n in f.items())
PA, UREA, CUCL = mw(C=8, H=4, O=3), mw(C=1, H=4, N=2, O=1), mw(Cu=1, Cl=1)
PC, PI, CU = mw(C=32, H=16, Cu=1, N=8), mw(C=8, H=5, N=1, O=2), pt["Cu"].MW
NH3, CO2, W, SAL = mw(N=1, H=3), mw(C=1, O=2), mw(H=2, O=1), mw(N=1, H=4, Cl=1)
CYA, N2 = mw(C=3, H=3, N=3, O=3), mw(N=2)

crude = 1020.0                                                # kg per 1,000 kg pigment
pa, urea, cucl, mo, solv = (crude / 55.3 * m for m in (59.2, 90, 9.9, .178, 112))
pc, cu0 = crude * .969 / PC, crude * .0028 / CU               # kmol CuPc, free copper
lost = pa / PA - 4 * pc                                       # kmol anhydride, as phthalimide
leach = cucl / CUCL - pc - cu0                                # kmol copper dissolved
red = pc + cu0                                                # kmol Cu(I) reduced by ammonia
hyd = (8 * pc + lost + 4 / 3 * red) / 2                       # kmol urea hydrolysed for the reactions
water, excess = 12 * pc + lost - hyd, urea / UREA - hyd
wash = crude * 1200 / 171
print("feeds", pa, urea, cucl, mo, solv, "sum", pa + urea + cucl + mo)
print("yield", 55.3 * .969 / PC / (59.2 / PA / 4), "lost", lost / (pa / PA))
print("Cu fed, in CuPc, free, dissolved", *(n * CU for n in (cucl / CUCL, pc, cu0, leach)))
print("Cu in wash, mg/kg", leach * CU / wash * 1e6)
for case, h in ((1, 0.0), (2, water)):                        # h: excess urea hydrolysed
    cya, nh3, co2 = (excess - h) / 3, excess + h, hyd + h
    out = dict(crude=crude, NH3=nh3 * NH3, CO2=co2 * CO2, water=(water - h) * W, N2=red / 6 * N2,
               NH4Cl=red * SAL, CuCl=leach * CUCL, cyanuric=cya * CYA,
               phthalimide=lost * PI - crude * (1 - .969 - .0028), molybdate=mo)
    print("case", case, {k: round(v, 1) for k, v in out.items()}, "sum", round(sum(out.values()), 1))
    print("  N in-out", 2 * urea / UREA - (8 * pc + lost + 4 / 3 * red + 3 * cya + nh3),
          "C in-out", 8 * pa / PA + urea / UREA - (32 * pc + 8 * lost + 3 * cya + co2))


def h(T, vapour=False):                                       # saturated water or steam, kJ/kg
    rho = iapws.iapws95_rhog_sat(T) if vapour else iapws.iapws95_rhol_sat(T)
    tau, d = 647.096 / T, rho / 322.
    return .46151805 * T * (1 + tau * (iapws.iapws95_dA0_dtau(tau, d) + iapws.iapws95_dAr_dtau(tau, d))
                            + d * iapws.iapws95_dAr_ddelta(tau, d))


mek, wat = 2.4 * crude, 2.0 * crude
loss, ratio = 100.0, 1 / .898 - 1                            # MEK lost; kg water per kg MEK distilled
back = (mek - loss) * ratio                                   # water returned with the MEK
fresh = wat - back
lat_mek = {}
for case, distilled in (("vent", mek), ("slurry", mek - loss)):
    vap_w = distilled * ratio                                 # water distilled
    vent, vent_w = distilled - (mek - loss), vap_w - back     # MEK and water not condensed
    filtrate_w, stays = wat - vap_w - 1200, mek - distilled   # water and MEK left in the slurry
    out = 1000 + 20 + vent + vent_w + stays + 1200 + filtrate_w
    lat_mek[case] = distilled * 439 + vap_w * (h(347.08, True) - h(347.08))
    print(case, "distilled", distilled, vap_w, "vent", vent, vent_w, "in slurry", stays, "filtrate water", filtrate_w,
          "in-out", crude + loss + fresh - out, "GJ/t", lat_mek[case] / 1e6)
print("returned water", back, "fresh water", fresh, "total in", crude + loss + fresh)
dry = h(373.15, True) - h(298.15)
E = dict(charge=((pa + urea + cucl + mo) * 1.7 + solv * 2.1) * 170, solvent=solv * 300,
         wash=wash * (h(333.15) - h(298.15)), dry_crude=1.2 * crude * dry,
         slurry=(crude + mek * 1.98) * 48.9 + wat * (h(347.08) - h(298.15)),
         mek=lat_mek["vent"], dry_pigment=1200 * dry)
print({k: round(v / 1e6, 2) for k, v in E.items()}, "sum", round(sum(E.values()) / 1e6, 1), "GJ/t")
print("sum in the slurry case", round((sum(E.values()) - lat_mek["vent"] + lat_mek["slurry"]) / 1e6, 1), "GJ/t")
```

## Source register

Read on 30 December 2026, in the parts cited. No source was read only as an abstract. Facts are restated in our own words; no text, table or
figure is copied. US patent text is typically not under copyright, apart from marked notices ("US patent" below).
"Facts only" means: no open licence found, so single facts are restated with their source.

| No. | Source | Used for | Reuse terms |
| ---: | --- | --- | --- |
| 1 | Meghmani Organics Ltd, [*Information Memorandum*](https://meghmani.com/wp-content/uploads/2021/08/Information-Memorandum-dated-03-08-2021-MOL.pdf), 3 August 2021, pp. 71–76 | Plants, capacity, process description | Facts only |
| 2 | hubergroup, [*UMP-0815308 Pigment Blue 15:3*](https://www.hubergroup.com/fileadmin/shared/Chemicals/Products_Chemicals/Colourants/Powder_Pigments/PB15-3_UMP-0815308__Technical_info_2023-03.pdf), technical data sheet, March 2023, p. 1 | A commercial β-form offset-ink powder | Facts only |
| 3 | [US 5,602,249](https://patents.google.com/patent/US5602249A/en), *Process for the production of copper phthalocyanine pigment*, Toyo Ink, 11 February 1997. Example 1, Comparative Example 2 | Reference synthesis | US patent |
| 4 | [US 4,104,276](https://patents.google.com/patent/US4104276A/en), *Conversion of crude copper phthalocyanines to a pigmentary form*, BASF, 1 August 1978. Example 1 | Reference finishing | US patent |
| 5 | [US 5,281,268](https://patents.google.com/patent/US5281268A/en), *Process for the production of β-form copper phthalocyanine pigment*, Toyo Ink, 25 January 1994. Example 1, Tables 1 and 2 (cols. 7–8) | Particle sizes, salt kneading | US patent |
| 6 | [US 5,910,585](https://patents.google.com/patent/US5910585A/en), *Process for the production of copper phthalocyanine*, Toyo Ink, 8 June 1999. Example 1 | Ammonia recycle | US patent |
| 7 | [US 4,320,059](https://patents.google.com/patent/US4320059A/en), *Process for the manufacture of phthalocyanines*, American Cyanamid, 16 March 1982 | Solvent-free route, route comparison | US patent |
| 8 | [US 3,985,767](https://patents.google.com/patent/US3985767A/en), *Process for the preparation of copper phthalocyanine*, Produits Chimiques Ugine Kuhlmann, 12 October 1976. Example 1 | Phthalonitrile route | US patent |
| 9 | [US 4,140,695](https://patents.google.com/patent/US4140695A/en), *Process for producing copper phthalocyanines*, Ihara Chemical, 20 February 1979 | PCB formation in trichlorobenzene | US patent |
| 10 | [US 5,834,608](https://patents.google.com/patent/US5834608A/en), *Method for producing copper phthalocyanine in a reaction medium containing sulfur*, Kawasaki Kasei, 10 November 1998. Example 1, Comparative Example 1, Tables 1 and 2 (cols. 5–8) | Solvent removal, acid wash, free copper, crystal change | US patent |
| 11 | Narayan Industries, [pre-feasibility annexure](https://environmentclearance.nic.in/writereaddata/modification/Extension/Attach_file/19092016GCNF24N0Annexure-ifany.pdf), 2016, pp. 1–9. Proposed plant | Design balances | Facts only |
| 12 | [US 4,906,747](https://patents.google.com/patent/US4906747A/en), *Process for producing a metal phthalocyanine and/or its derivative*, Kawasaki Kasei, 6 March 1990 | Cyanuric acid from urea | US patent |
| 13 | Meghmani Organics Ltd, Panoli, [application annexure](https://environmentclearance.nic.in/DownloadPfdFile.aspx?FileName=S+8qsXlSOrIWxOWWkXh3KUuOB2ol3Nn9NWKEboNe8cXpA1bZGBROk4nDZ01N4l2s6eG76KS64DdArd1NEcwBW3Uy8e+0yGuau+aNmnTLHtdI+OvjiuT5KnF2pkPIvKLp&FilePath=93ZZBm8LWEXfg+HAlQix2fE2t8z%2FpgnoBhDlYdZCxzUlDadBGu7t8v4JoQvNU6UBZ1E4iyolUmnsbALWHBrgd%2FPltEFsXwmul8du0no2AENaRKNFsRTD%2F82MKLX9hZhL), undated, p. 1. Existing plant and expansion | Raw material tonnages | Facts only |
| 14 | Kunder Chemicals, [pre-feasibility report annexure](https://environmentclearance.nic.in/writereaddata/Online/TOR/10_Apr_2017_182853690QW7QDMETPrefeasibilityreport.pdf), 2017, p. 32. Proposed plant | Design balance of finishing | Facts only |
| 15 | Supreme Chemical Industries, [application annexure](https://environmentclearance.nic.in/writereaddata/Online/TOR/08_Jun_2017_175138540UBYIXFH5Annexure-AdditionalAttachmentsFile.pdf), 2017, PDF p. 17. Proposed plant | Design balance of finishing | Facts only |
| 16 | C. Bell et al., [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2 and [`thermo`](https://github.com/CalebBell/thermo) 0.6.1. Atomic masses from `elements.periodic_table`; water from `iapws` (IAPWS-95); MEK vapour pressure `WAGNER_MCGARRY`, heat of vaporisation `CRC_HVAP_TB`, heat capacity `DADGOSTAR_SHAW`; azeotrope from original UNIFAC; urea hydrolysis from formation enthalpies `CRC` (urea) and `ATCT` (NH₃, CO₂, liquid water). The works behind these methods were not read | Molar masses, properties | MIT |
| 17 | US EPA, [40 CFR Part 414](https://www.ecfr.gov/current/title-40/chapter-I/subchapter-N/part-414), §§414.11(f), 414.91, Appendix B | Copper in effluent | US government work |
| 18 | US EPA, [40 CFR Part 761](https://www.ecfr.gov/current/title-40/chapter-I/subchapter-R/part-761), §761.3, "Excluded manufacturing process" | PCB limits | US government work |
| 19 | [CN 103146253 B](https://patents.google.com/patent/CN103146253B/en), preparation of phthalocyanine blue 15:4 for toluene ink. Machine translation; list of advantages, item 2, and mill description before Example 1 | Mill power | Facts only |
| 20 | Meghmani Organics Ltd, [*Q4 FY26 Investor Presentation*](https://meghmani.com/wp-content/uploads/2026/05/Q4-FY26-Investor-Presentation-1.pdf), 14 May 2026, printed p. 7 | Plants still listed | Facts only |
| 21 | US OSHA, [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/subtitle-B/chapter-XVII/part-1910/subpart-Z/section-1910.1000), Table Z-1 | Workplace limits | US government work |
| 22 | PubChem, [CID 6531516](https://pubchem.ncbi.nlm.nih.gov/compound/6531516), found by CAS number | Identity and formula | NCBI sets no restriction of its own |

**Encyclopedia records, titles only, not read here and no values used:** [Ullmann, *Pigments, Organic*](https://doi.org/10.1002/14356007.a20_371)
and Kirk-Othmer, *Pigments, Organic*.
