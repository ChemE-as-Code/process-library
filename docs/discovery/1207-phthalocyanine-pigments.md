---
stage: design-brief/v1
issue: 1207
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
# Phthalocyanine pigments (copper phthalocyanine blue, C.I. Pigment Blue 15:3)

[Issue #1207](https://github.com/ChemE-as-Code/process-library/issues/1207) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
**Proposed brief, unreviewed · P3** · no process ID reserved · maturity and review status *not assessed*

Numbers in parentheses point to the [source register](#source-register). A figure is cited, *calculated*
from cited figures, **ASSUMED** (our choice) or **OPEN** (not available to us). "PA" is phthalic anhydride,
"CuPc" is copper phthalocyanine.

## Answer

- **Product:** unsubstituted CuPc in the β crystal form, **C.I. Pigment Blue 15:3, CAS 147-14-8**, as dry
  powder without resin or other additives.
- **Route:** PA, urea and copper(I) chloride react over a molybdate catalyst in a high-boiling,
  chlorine-free solvent. The solvent is distilled off and the crude is washed with dilute acid.
- **Finishing is inside the boundary:** hot dry milling, then boiling in isobutanol and water. Ink, paint
  and masterbatch making is outside.
- **Main result per 1,000 kg of pigment** (*calculated* from a laboratory example): 1,066 kg PA, 1,621 kg
  urea and 178 kg CuCl. Out go 916 kg of CO₂ and **537 kg of ammonia**, more than half the mass of the product.
- **Evidence:** one Indian producer reports making 4 t/d of crude by this chemistry since 2016 (3).
  No source gives a measured plant balance for the whole train.
- **Recommendation:** keep **P3**. Settle the first three [open items](#open-items) before starting a process folder.

## Product

| Property | Value | Basis |
| --- | --- | --- |
| Formula, molar mass | C₃₂H₁₆CuN₈, 576.08 kg/kmol | (4); mass *calculated* |
| Colour Index name | Pigment Blue 15:3, No. 74160: β form, solvent-stable, green shade | (5) |
| Crystal form | β, with less than 1 wt% α | Reached in (6), Example 1 |
| Primary particle shape | Length-to-width ratio 1.2 | (6), Example 1 |
| CuPc content | 97 wt% | **ASSUMED**. One patent sets at least 97% for washed crude (1); another finishes crude of 97–99% (7), Examples 1–4 |
| Free copper | At most 0.5 wt% | Crude target in (1), claim 3. The sales limit is **OPEN** |
| Specific surface | **OPEN** | 53 m²/g for a comparable β pigment finished in butanone and water (8), Example 1 |
| Colour strength, moisture, residual solvent, PCB limit | **OPEN** | No open sales specification found |

Other grades are variants, not part of this case:

- **15:1 and 15:2** are stabilised α forms, and **15:4** is β treated against flocculation (5).
- **Halogenated greens** (Pigment Green 7) need a separate chlorination in molten aluminium chloride and salt.
  They are a different product line.

## Route comparison

| Route | Best open evidence | Demonstrated scale | Decision |
| --- | --- | --- | --- |
| **PA and urea, in solvent** | Patent yields of 92.6–94.5% (2). Two plant documents list 1.1 t PA per t of crude (3, 9) | **Industrial.** 4 t/d reported since 2016 (3) | **Selected** |
| PA and urea, dry bake | 85% yield, 6.3 kg/h of CuPc from an 18 L kneading reactor (10). A second patent feeds 104 kg/h of PA to a 125 L reactor (11) | Continuous pilot units (10, 11). A UN report describes a Polish works that ran it for about thirty years with low yield and heavy chemical waste, and calls the route obsolete (12, PDF pp. 5, 7) | Variant. No solvent to recover, but a dirtier crude |
| Phthalonitrile, dry bake | 85% yield (*calculated*) from 75 parts nitrile and 16 parts CuCl with sodium sulfate (13), Example 1. The same figure follows from (14), Example 1 | Laboratory examples; industrial scale **OPEN** | Variant. Little gas, but a dearer feed |
| Phthalonitrile, in solvent | Slow and incomplete without pyridine or quinoline; about 5 h with them (14), description | **OPEN** | Not selected |

**Why PA and urea in solvent.** It is the only route here with a reported operating plant and with several matched
sets of charges and yields. A UN report called it general industrial practice in 1991 (12, PDF p. 7). It is also the cheaper, high-volume route; the nitrile route serves high-purity
uses (15), "Phthalocyanine Pigments".

The price is gas. Water from the anhydride destroys urea, so the PA route releases about 1,340 kg of carbon dioxide
and ammonia per tonne of pigment even at full yield ([below](#stoichiometric-balance)). The nitrile
route avoids nearly all of it.

### Choice of solvent

| Solvent | Used in | Consequence |
| --- | --- | --- |
| **Alkylbenzenes** | Patent examples (1, 2). (1) says they are usual for hygiene and cost reasons | **Selected.** No chlorine or nitro group in the solvent |
| o-Nitrotoluene, nitrobenzene | The three Indian plant documents (3, 9, 16) | Best plant evidence. Nitrobiphenyls can form (12, PDF p. 49) |
| Trichlorobenzene | (1), Example 4: 99.1% purity | Rejected: it is a source of PCBs, see [below](#trace-contaminants) |

The selected solvent therefore has **patent evidence only**. Plant operation with it is **OPEN**.

## Functional unit and boundary

**1,000 kg of dry Pigment Blue 15:3 at 97 wt% CuPc, leaving the pigment dryer, before packing.**

```text
PA, urea, CuCl, molybdate, solvent
        |
        v
[1 synthesis, 190-200 °C] ---> CO2, NH3, solvent vapour ---> condenser, scrubber
        |
        v
[2 vacuum solvent removal] ---> solvent back to 1
        |
        v
[3 dilute acid and hot water wash, filter] ---> liquor with Cu, Mo, ammonium, imide ---> Cu removal
        |
        v
[4 drying] = crude CuPc, coarse β crystals
        |
        v
[5 dry milling, 160 °C] = fine α/β mixture
        |
        v
[6 isobutanol and water at the boil, solvent distilled off] ---> isobutanol back to 6
        |
        v
[7 acid wash, filter, dry] ---> filtrate, vapour
        |
        v
   PIGMENT BLUE 15:3
```

| Stage | Steps | In or out |
| --- | --- | --- |
| Crude synthesis | 1, 2 | **In** |
| Purification | 3, 4 | **In** |
| Pigment finishing | 5–7 | **In**. Crude cannot be sold as 15:3: its crystals are about 10–200 µm, against 0.02–0.1 µm for an ink pigment (6) |
| Formulation | Resin, dispersant or CuPc derivative; ink, paint, masterbatch | **Out** |

- **Inlets:** purchased solids and solvents, acid, water, steam, hot oil, power, cooling.
- **Outlets:** pigment, scrubbed off-gas, ammonia solution, copper-bearing sludge, treated liquor, solvent residue.
- **Excluded:** making the feeds, biological wastewater treatment, packing, use and disposal.

## Finishing route

| Option | Evidence | Decision |
| --- | --- | --- |
| **Dry milling, then isobutanol and water** | Ink quality equal to a salt-milled standard (6), Example 1. Two plant documents describe milling and an alcohol reflux (9, 16) | **Selected.** No salt to buy or discharge |
| Salt kneading with diethylene glycol | 10.2 kg/h of crude with 41 kg/h of salt and 8.1 kg/h of glycol, at 28 kW (11), Example 2 | Variant. Called the most common method in (6), but it takes 4.0 kg of salt per kg |
| Acid pasting in sulfuric acid | 3.5 t of 98% acid per t of pigment (9, PDF p. 9) | Rejected. It gives the α form, a different grade |

**Milling temperature matters.** Milling at 160 °C left 8% α and gave compact particles. Milling at 70 °C gave
70% α, and the finished particles were needles (ratio 6.0) with a reddish shade and poor flow (6), Example 1 and
Comparative Example 1. One plant document mills below 55 °C for 24–30 h (16, PDF p. 5). We therefore take the
patent condition. It is a **laboratory** result, so plant throughput is **OPEN**.

## Stoichiometric balance

Urea supplies nitrogen, and it also reacts with the water set free from PA. That gives two limits.

1. **All the water destroys urea (3 mol urea per mol PA):**
   4 C₈H₄O₃ + 12 CO(NH₂)₂ + CuCl → C₃₂H₁₆CuN₈ + 12 CO₂ + 44/3 NH₃ + NH₄Cl + 1/6 N₂
2. **All the water leaves as vapour (1.17 mol urea per mol PA):**
   4 C₈H₄O₃ + 14/3 CO(NH₂)₂ + CuCl → C₃₂H₁₆CuN₈ + 14/3 CO₂ + 22/3 H₂O + NH₄Cl + 1/6 N₂

Reaction 1 is the reference: one patent says the highest yield needs at least 3 mol of urea per mol (17). Copper(I)
must give up one electron. We let ammonia supply the matching one and end as N₂, as a plant document writes it
(9, PDF p. 3). The real reductant is **OPEN**.

The crude and the pigment are 97 wt% CuPc. The other 3 wt% is **ASSUMED** to be phthalimide, made by:

3. **Phthalimide impurity:** C₈H₄O₃ + CO(NH₂)₂ → C₈H₅NO₂ + CO₂ + NH₃

**Basis: 1,000 kg of finished pigment at 97 wt% CuPc.** Finishing loses 10 kg, so the reactions must make 1,010 kg
of crude ([finishing step](#finishing-step-1010-kg-of-crude-to-1000-kg-of-pigment)):

- CuPc: 1,010 × 0.97 = 979.7 kg, / 576.08 = 1.7006 kmol (reaction 1 or 2).
- Phthalimide: 1,010 × 0.03 = 30.3 kg, / 147.13 = 0.2059 kmol (reaction 3).

Each figure below is these amounts × coefficient × molar mass, at **full yield and with no surplus urea or CuCl**.

| kg per 1,000 kg of finished pigment | Reactions 1 + 3 | Reactions 2 + 3 |
| --- | ---: | ---: |
| Phthalic anhydride (148.12) | 1,038.1 | 1,038.1 |
| Urea (60.06) | 1,238.0 | 489.0 |
| Copper(I) chloride (99.00) | 168.4 | 168.4 |
| **Total in** | **2,444.4** | **1,695.4** |
| **Finished pigment** | **1,000.0** | **1,000.0** |
| of which CuPc / phthalimide | 970.0 / 30.0 | 970.0 / 30.0 |
| **Finishing loss** | **10.0** | **10.0** |
| of which CuPc / phthalimide | 9.7 / 0.3 | 9.7 / 0.3 |
| CO₂ (44.01) | 907.2 | 358.3 |
| Ammonia (17.03) | 428.3 | 3.5 |
| Water (18.02) | 0 | 224.7 |
| Ammonium chloride (53.49) | 91.0 | 91.0 |
| Nitrogen (28.01) | 7.9 | 7.9 |
| **Total out** | **2,444.4** | **1,695.4** |

The totals are of unrounded figures.

Element check, kg in = kg out per 1,000 kg of finished pigment:

| | C | H | N | O | Cu | Cl |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Reactions 1 + 3 | 921.0 | 111.4 | 577.5 | 666.2 | 108.1 | 60.3 |
| Reactions 2 + 3 | 771.2 | 61.1 | 228.1 | 466.7 | 108.1 | 60.3 |

**Nitrile route for comparison:** 4 C₈H₄N₂ + CuCl + 4/3 NH₃ → C₃₂H₁₆CuN₈ + NH₄Cl + 1/6 N₂. For the same 979.7 kg of
CuPc it needs 871.6 kg of phthalonitrile, 168.4 kg of CuCl and 38.6 kg of ammonia, and releases only 7.9 kg of gas.
Its impurity is not counted.

## Published charges against the minimum

Charges are divided by the dry **crude** mass each source reports, not by finished pigment. Yields are on PA (on
phthalimide for (1)). The minimum in the first row is reaction 1 for 1,000 kg of pure CuPc (1.7359 kmol).

| Source | Scale | PA, kg/t | Urea, kg/t | CuCl, kg/t | Urea : PA, mol | Crude yield, *calculated* |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Reaction 1, pure CuPc | none | 1,028 | 1,251 | 172 | 3.00 | 100% |
| (2), Example 1, alkylbenzene | Laboratory | 1,012 | 1,538 | 169 | 3.75 | 101.6% |
| (1), Example 1, tert-amylbenzene | Laboratory | 1,045 as phthalimide | 981 | 171 | 2.30 | 97.8% |
| (9), PDF p. 5, o-nitrotoluene | Plant proposal | 1,100 | 1,220 | 200 | 2.74 | 93.5% |
| (3), PDF p. 17, o-nitrotoluene | Plant, consumption norms | 1,100 | 1,200 | 200 | 2.69 | 93.5% |
| (12), PDF pp. 48, 52 | Generic recipe, 385 kg batch | 1,104 | 2,078 | not legible | 4.64 | 93.2% |

- **Example 1 of (2) contradicts itself.** It prints 58.5 parts at 98.1% purity, which is a 99.7% pure yield, but
  states 94.5%. We use the **stated 94.5%**, the cautious figure.
- (1) is consistent: 97.8% crude yield at 97.6% purity, or 95.4% as pure CuPc.
- The plant documents buy 16% more CuCl than theory. If the crude were pure, 18 kg of copper per tonne would leave
  in the wash.

## Reference mass balance

Steps 1–4 use the charges of (2), Example 1: 59.2 parts PA, 90 urea, 9.9 CuCl, 0.178 ammonium molybdate, 112
alkylbenzene and 3.55 dispersing agent, 4 h at 190–200 °C and atmospheric pressure. The crude is
the same 1,010 kg at 97% CuPc as in the stoichiometric balance.

### Synthesis and crude wash: feeds to 1,010 kg of crude

CuPc made = 1.7006 kmol, as above. PA needed = 4 × 1.7006 / 0.945 = 7.199 kmol = 1,066.2 kg. The
other charges follow in proportion.

| Synthesis in | kg/t pigment | Synthesis out | kg/t pigment |
| --- | ---: | --- | ---: |
| PA | 1,066.2 | CuPc in crude | 979.7 |
| Urea | 1,620.9 | Unconverted PA, as phthalimide | 58.3 |
| CuCl | 178.3 | CO₂ | 915.5 |
| | | Ammonia | 536.9 |
| | | Isocyanic acid equivalent | 266.2 |
| | | Ammonium chloride | 91.0 |
| | | Unreacted CuCl | 9.9 |
| | | Nitrogen | 7.9 |
| **Total** | **2,865.4** | **Total** | **2,865.4** |

It closes on C 1,015.9, H 137.8, N 756.1, O 777.3, Cu 114.4 and Cl 63.9 kg. It closes **by construction**, on three
assumptions:

- **Unconverted PA ends as phthalimide (ASSUMED).** (11) found mainly phthalimide in the neutralised wash. Of the
  58.3 kg, 30.3 kg is taken as the impurity in the crude and 28.0 kg goes to the wash.
- **No free water leaves (ASSUMED).** The urea charge of 3.75 mol/mol is more than the water can destroy.
- **The surplus urea is booked as isocyanic acid**, 266 kg/t. In reality it is ammonium cyanate lost with the gas (1),
  biuret and cyanuric acid in the wash (11), or unreacted urea. The split is **OPEN**. It decides how much solid
  can block the vent and how much nitrogen reaches the wastewater.

The crude is 979.7 kg of CuPc plus 30.3 kg of phthalimide, **1,010.0 kg**. It goes to finishing.

### Finishing step: 1,010 kg of crude to 1,000 kg of pigment

(9, PDF p. 7) charges 1,010 kg of CuPc and lists 1,000 kg of product. It does not say where the 10 kg goes. No reaction
takes place, and all masses are dry. We **ASSUME** that finishing does not change the purity, so the loss has the
composition of the crude.

| kg per 1,000 kg of finished pigment | Crude in | Pigment out | Loss out |
| --- | ---: | ---: | ---: |
| CuPc | 979.7 | 970.0 | 9.7 |
| Phthalimide | 30.3 | 30.0 | 0.3 |
| **Total** | **1,010.0** | **1,000.0** | **10.0** |
| C | 673.43 | 666.76 | 6.67 |
| H | 28.47 | 28.18 | 0.28 |
| N | 193.45 | 191.53 | 1.92 |
| O | 6.59 | 6.52 | 0.07 |
| Cu | 108.07 | 107.00 | 1.07 |
| Cl | 0 | 0 | 0 |

Crude in = pigment out + loss out on both species and on every element, within 0.01 kg of rounding. This also closes by
construction: the loss is the difference between two printed masses, not a measurement.

- **Where the loss leaves is OPEN.** Likely places are fines in the filtrate and dust from the mill and dryer.
- Its 1.07 kg of copper is bound in CuPc. It is **not** part of the 6.4 kg of copper in the crude wash.
- If the acid wash of step 7 dissolves phthalimide, the pigment is purer than 97% and the loss holds more of it.
- Milling water, isobutanol, hydrochloric acid and wash water are taken to leave completely. They are listed below.

**Whole train:** 2,865.4 kg of feeds = 1,000.0 pigment + 10.0 finishing loss + 37.9 organic and copper to the crude
wash (28.0 phthalimide, 9.9 CuCl) + 91.0 ammonium chloride + 1,726.5 gas and isocyanic acid equivalent (915.5 CO₂,
536.9 ammonia, 266.2 isocyanic acid, 7.9 nitrogen). Copper: 114.4 = 107.0 pigment + 1.1 loss + 6.4 wash, within rounding.

### Auxiliary streams

| Other streams | kg/t pigment | Basis |
| --- | ---: | --- |
| Ammonium molybdate | 3.2 | (2). The plant documents list 3 (3, 9) |
| Alkylbenzene, circulating | 2,017 | (2) |
| Alkylbenzene make-up | 50 | **ASSUMED** from o-nitrotoluene: 50 (9, PDF p. 5), 40 (3) |
| Dispersing agent | 64 | (2). It keeps the mass stirrable. Its outlet is **OPEN** |
| Sulfuric acid, crude wash | 300 | (3) |
| Caustic soda | 50 | (3). This cannot neutralise all the acid, so more base is needed: **OPEN** |
| Water in milling and conditioning | 5,050 | 5 kg per kg of crude (6), Example 1. (9) gives 5,000 |
| Isobutanol, circulating | 3,030 | 3 kg per kg of crude (6), Example 1. (9) gives 3,000 of solvent |
| Isobutanol make-up | 50–85 | 50 by the flow sheet and 85 by the raw material list of (9, PDF pp. 2, 7). 98% recovery (16) gives 61 |
| Hydrochloric acid, 35% | 404 | 0.4 kg per kg of crude (6), Example 1 |
| Finishing wash water | 10,000 | (9, PDF p. 7) |

These streams are **not** in the closed balances, because no source gives matching outlets.

### Check on the plant flow sheet

The crude flow sheet of (9, PDF p. 5) totals 25,458 kg on both sides per tonne. The reaction part does not hold:

- PA, urea, CuCl and catalyst are 2,523 kg. Crude (1,000 kg) and gas (1,750 kg, less 50 kg of lost solvent) are
  2,700 kg. **The residual is 177 kg, or 7%, too much out.** Water vapour may be counted in the gas; the document
  does not say.
- Its 500 t/month of 12–15% ammonia solution for 700 t/month of crude holds 86–107 kg of ammonia per tonne. Its urea
  could release up to about 416 kg. **Most of the ammonia is not accounted for.**

So we use the document for scale and unit operations, not as a measured balance.

## Conditions

| Step | Condition | Source |
| --- | --- | --- |
| Synthesis, reference | 190–200 °C, 4 h, atmospheric | (2), Example 1; laboratory |
| Synthesis under pressure | 170 to 200 °C in 3.5 h at 2.5 kg/cm² gauge. 2–5 kg/cm² limits solvent and urea loss | (1), Example 1 and description; laboratory |
| Synthesis, plant | About 180 °C for 16–18 h in o-nitrotoluene | (3), PDF p. 12 |
| | 135 to 180 °C, 8 h in nitrobenzene | (16), PDF p. 4; proposal |
| Solvent removal | 170 °C, 100 to 5 mmHg, 3 h | (1), Example 1; laboratory |
| | About 100 °C under vacuum, 5–6 h, rotary dryer | (3), PDF p. 12; plant |
| Acid wash | About 15% sulfuric acid at 80 °C | (3), PDF p. 13; plant |
| Milling | 160 °C, 1 h, dry attritor | (6), Example 1; laboratory |
| Conditioning | Azeotropic boil 1 h, then isobutanol distilled off | (6), Example 1; laboratory |
| | Reflux 5 h (9) or 6 h (16) | Plant proposals |
| Drying | Spin flash dryer (3, 9) | Temperature **OPEN** |

## Copper and wastewater

| Case, from (1) | Wash water, t/t crude | Copper in wash | Copper, kg/t crude (*calculated*) |
| --- | ---: | ---: | ---: |
| CuCl at 97% of theory, hot water | 11.0 | 1.4 ppm | 0.015 |
| CuCl at 100%, hot water | 11.0 | 35 ppm | 0.38 |
| CuCl at 100%, dilute sulfuric acid | 16.0 | 350 ppm | 5.6 |

- **The copper charge and the acid wash decide the copper load.** Our balance sends 6.4 kg of copper per tonne to
  the crude wash, close to the third case. The finishing loss carries another 1.07 kg, bound in CuPc.
- With slightly less CuCl than theory, hot water alone gave 97.6% purity (1). That could remove the acid wash. It is
  shown from phthalimide only; for PA it is **OPEN**.
- Neutralising the acid wash of a dry-bake crude to pH 6 left 0.001% copper, 0.005% molybdenum, 0.12% nitrogen
  and 0.15% carbon in the filtrate. The solids went back to the reaction (11), Example 1.
- That residue is 10 ppm of copper. Whether it may be discharged depends on the site: **OPEN**.
- Organic load of the hot-water wash was 750 ppm BOD (1), Example 1.

## Trace contaminants

- **PCBs form when di- or trichlorobenzene is the solvent**, probably by a radical reaction that copper chloride
  and molybdate may promote (15), "Phthalocyanine Pigments".
- In 33 retail paint colourants, 15 contained PCBs at 2–200 ng/g. PCBs appeared only in azo and phthalocyanine types (15).
- US rules allow an annual average below 25 ppm and a maximum of 50 ppm of unintentionally formed PCBs in products (18).
- An alkylbenzene removes the chlorinated solvent, **not every chlorine source**: CuCl brings in 64 kg of chlorine per tonne.
  We found no PCB analysis of pigment made with this solvent. **The content is OPEN and must be measured.**
- With a nitro solvent, nitrobiphenyls are the matching concern (12, PDF p. 49). Their level is **OPEN**.

## Energy

No source gives metered energy for a CuPc plant.

| Item | Value | Basis |
| --- | --- | --- |
| Water evaporated in the two dryers | 5.4 GJ/t, minimum | *calculated*: 2 × 1,200 kg (9, PDF pp. 5, 7) × 2,256 kJ/kg at 100 °C (19) |
| Salt kneading, variant only | 2.7 kWh/kg | *calculated*: 28 kW / 10.2 kg/h (11), Example 2; pilot |
| Dry milling power | **OPEN** | |
| Reaction heat, solvent and isobutanol distillation | **OPEN** | Both distillations are large: 2.0 and 3.0 t of solvent per tonne |

The 1,000 kW site maximum in (3) covers four products and cannot be allocated.

## Links to the library

| Feed or outlet | Library entry | Fit |
| --- | --- | --- |
| Phthalic anhydride | `phthalic-anhydride-1`: melt, 99.99 wt% modelled, 40 kt/a | Fits. Flaking or melt charging to choose |
| Urea | `urea-1`: fertiliser prills, 98.9 wt% urea, 0.8% biuret, 0.3% water (ASSUMED there) | Usable. Effect of biuret on yield **OPEN** |
| Copper(I) chloride | `copper-i-chloride-1`: dry powder, 99.8 wt% as an ASSUMED upper bound, 300 t/a | Fits. Its whole output covers about 1,700 t/a of pigment (*calculated*) |
| Phthalonitrile | `phthalonitrile-1`: crystals, 98.3 wt%, 10 kt/a | Feed of the variant route only |
| Isobutanol | `oxo-butanols-1`: 99.5 wt% co-product | Fits |
| Sulfuric acid, caustic soda, demineralised water | `sulfuric-acid-1`, `chlor-alkali-1`, `demineralised-water-1` | Fit |
| Ammonium molybdate | [#1095 brief](1095-molybdenum-compounds.md): ammonium dimolybdate | Brief only; no process folder |
| Alkylbenzene solvent, dispersing agent | **No producer** | tert-Amylbenzene or a mixed cut, to be chosen |
| Hydrochloric acid, 35% | `hydrogen-chloride-1`: 33 wt% acid | Fits; charge 6% more |
| Ammonia solution | `ammonium-hydroxide-1` makes 25 wt% from fresh ammonia | Not a sink. The recovered liquor also holds carbonate |

**Scope split with other candidates**

- [Quinacridone pigments, #1661](1661-quinacridone-pigments.md): a separate chemistry (red and violet, from succinosuccinate
  and aniline). It also stops at dry finished pigment. Only the operations of cake washing, solvent conditioning and
  drying are shared.
- #1209 is the general organic pigment entry. #1330 covers dyes, including sulfonated CuPc dyes. #1506 covers phthalonitrile.
- [Paints, #1135](1135-paints-coatings.md) is a user of the pigment. Dispersing it belongs there.

## Open items

Settle before a process folder is started:

1. **Solvent.** Alkylbenzene (cleaner, patent data) or o-nitrotoluene (plant data). Get a PCB and nitrobiphenyl analysis for the one chosen.
2. **PA yield and urea surplus.** Repeat (2), Example 1, whose printed mass and yield disagree, and measure ammonia,
   CO₂, cyanate, biuret and cyanuric acid.
3. **Crystal form as product data.** The library needs a way to carry α/β content and particle size on a stream. A schema
   change would need its own decision record.
4. **Sales specification:** CuPc content, free copper, surface area, colour strength, PCBs.
5. **Finishing loss:** measure the 10 kg, its composition, and the split between filtrate and dust.
6. **Acid or hot-water wash**, and the discharge limits for copper, molybdenum and ammonium.
7. **Off-gas:** ammonia recovery as solution or salt, and solid ammonium carbonate or cyanate in the vent line.
8. **Hot dry milling at plant scale:** power, throughput, and dust explosion protection at 160 °C.
9. **Energy, batch cycle and annual capacity.** Reaction kinetics and heat of reaction are not sourced.
10. **Hazards:** not assessed. Start with flammable isobutanol vapour, ammonia, solvent decomposition and pigment dust.

## Balance script

Standard Python, no packages. It asserts closure on all six elements for the synthesis and for the finishing step.

```python
A = dict(C=12.011, H=1.008, N=14.007, O=15.999, Cu=63.546, Cl=35.453)
F = dict(PA=dict(C=8, H=4, O=3), urea=dict(C=1, H=4, N=2, O=1), CuCl=dict(Cu=1, Cl=1),
         CuPc=dict(C=32, H=16, N=8, Cu=1), imide=dict(C=8, H=5, N=1, O=2), PN=dict(C=8, H=4, N=2),
         CO2=dict(C=1, O=2), NH3=dict(N=1, H=3), N2=dict(N=2), NH4Cl=dict(N=1, H=4, Cl=1),
         HNCO=dict(H=1, N=1, C=1, O=1), H2O=dict(H=2, O=1))
M = {k: sum(A[e] * n for e, n in f.items()) for k, f in F.items()}


def show(title, feed, out):
    print(title)
    for side in (feed, out):
        print("  ", {k: round(n * M[k], 1) for k, n in side.items()},
              "total", round(sum(n * M[k] for k, n in side.items()), 1))
    for e in A:
        i, o = (sum(n * F[k].get(e, 0) for k, n in s.items()) * A[e] for s in (feed, out))
        assert abs(i - o) < 1e-6
        print("  ", e, round(i, 1), end="")
    print()


def per_kg(kg, w=0.97):                           # kmol in crude or pigment: w CuPc, rest phthalimide
    return dict(CuPc=kg * w / M["CuPc"], imide=kg * (1 - w) / M["imide"])


crude, pigment, loss = per_kg(1010), per_kg(1000), per_kg(10)
x, i = crude["CuPc"], crude["imide"]              # kmol per 1,000 kg of finished pigment

# Stoichiometric minimum: 1,010 kg of crude at full yield; i is reaction 3
show("reactions 1 + 3", dict(PA=4*x + i, urea=12*x + i, CuCl=x),
     dict(crude, CO2=12*x + i, NH3=44/3*x + i, NH4Cl=x, N2=x/6))
show("reactions 2 + 3", dict(PA=4*x + i, urea=14/3*x + i, CuCl=x),
     dict(crude, CO2=14/3*x + i, NH3=i, H2O=22/3*x, NH4Cl=x, N2=x/6))
show("dinitrile, CuPc only", dict(PN=4*x, CuCl=x, NH3=4/3*x), dict(CuPc=x, NH4Cl=x, N2=x/6))
n = 1000 / M["CuPc"]
print("reaction 1 per 1,000 kg pure CuPc",
      {k: round(v * n * M[k], 1) for k, v in dict(PA=4, urea=12, CuCl=1).items()})

# Finishing: crude = pigment + loss, by species and by element
for title, s in (("crude", crude), ("pigment", pigment), ("loss", loss)):
    print(title, {k: round(v * M[k], 2) for k, v in s.items()},
          {e: round(sum(v * F[k].get(e, 0) for k, v in s.items()) * A[e], 2) for e in A})
show("finishing", crude, {k: pigment[k] + loss[k] for k in crude})

pa = 4 * x / 0.945                                # stated yield of (2), Example 1
scale = pa * M["PA"] / 59.2                       # kg per part charged in that example
urea, cucl = 90 * scale / M["urea"], 9.9 * scale / M["CuCl"]
imide = pa - 4 * x                                # total phthalimide: i stays in the crude, the rest is washed out
co2 = 3 * pa - 2 * imide                          # all oxygen leaves as CO2 or in the imide, no free water
hnco = urea - co2                                 # urea that finds no water
nh3 = 2 * urea - 8 * x - imide - hnco - x - x / 3
show("reference", dict(PA=pa, urea=urea, CuCl=cucl),
     dict(CuPc=x, imide=imide, CO2=co2, NH3=nh3, NH4Cl=x, N2=x/6, HNCO=hnco, CuCl=cucl - x))
print("imide to wash", round((imide - i) * M["imide"], 1))
print({k: round(v * scale, 1) for k, v in dict(molybdate=.178, solvent=112, dispersant=3.55).items()},
      "Cu to wash", round((cucl - x) * A["Cu"], 1))
```

## Source register

Opened on 30 December 2026 and read in the parts cited. Facts are restated in our own words; no text, table or
figure is copied. "PDF p." counts the pages of the file. Patents were read as unpaginated web text, so examples
and claims are the locators.

| No. | Source | Taken | Reuse terms |
| ---: | --- | --- | --- |
| 1 | [US 5,153,314](https://patents.google.com/patent/US5153314A/en), *Process for producing a copper phthalocyanine compound*, Kawasaki Kasei Chemicals, 1992. Examples 1 and 4, Comparative Examples 1 and 2, claim 3, description | Charges, yield, purity, copper in wash, pressure | Public patent text; single facts only |
| 2 | [US 5,721,358](https://patents.google.com/patent/US5721358A/en), *Process for the production of copper phthalocyanine*, 1998. Example 1, Comparative Example 2 | Reference charges, conditions, yields | As 1 |
| 3 | Haryana Polymers Ltd., [*Pre-feasibility report*](https://environmentclearance.nic.in/writereaddata/Online/TOR/17_Jul_2022_22111174312999524PFR.pdf), 2022. PDF pp. 7–9, 12–13, 17, 21, 23 | Operating scale, consumption norms, conditions | Public permit file, no licence stated; single facts only |
| 4 | [PubChem, CID 6531516](https://pubchem.ncbi.nlm.nih.gov/compound/6531516), queried by CAS number | Formula | US government database; single facts only |
| 5 | PrintWiki, [*Phthalocyanine Blues*](https://printwiki.org/Phthalocyanine_Blues), undated | Colour Index grades | No licence checked; single facts only. A secondary source |
| 6 | [US 5,772,750](https://patents.google.com/patent/US5772750A/en), *Process for producing β-form copper phthalocyanine pigment*, Toyo Ink, 1998. Example 1, Comparative Example 1, description | Finishing recipe, crystal form, particle size | As 1 |
| 7 | [US 6,860,934](https://patents.google.com/patent/US6860934B2/en), *Process for the production of β type copper phthalocyanine pigment*, Toyo Ink, 2005. Examples 1–4 | Purity of crude used for finishing | As 1 |
| 8 | [US 4,104,276](https://patents.google.com/patent/US4104276A/en), *Conversion of crude copper phthalocyanines to a pigmentary form*, BASF, 1978. Example 1, comparative product | Surface area | As 1 |
| 9 | Narayan Organics / Narayan Industries, [annexure to a permit application](https://environmentclearance.nic.in/writereaddata/modification/Extension/Attach_file/19092016GCNF24N0Annexure-ifany.pdf), 2016. PDF pp. 1–9 | Proposed plant flow sheets, reaction with N₂ | As 3 |
| 10 | [US 4,102,892](https://patents.google.com/patent/US4102892A/en), *Process for the preparation of copper phthylocyanine* (spelling as printed), Bayer, 1978. Example | Dry route yield and scale | As 1 |
| 11 | [US 4,000,157](https://patents.google.com/patent/US4000157A/en), *Process for the treatment of effluent from the synthesis of copper phthalocyanine*, Bayer, 1976. Examples 1 and 2, description | Dry route scale, effluent, salt kneading | As 1 |
| 12 | UNIDO, [*Modernisation of Copper Phthalocyanine Technology at Wolskie Dyestuffs Works "Organika", Poland*](https://downloads.unido.org/ot/48/19/4819659/15001-20000_19390.pdf) final report 19390, project SI/POL/89/801, November 1991. PDF pp. 5, 7, 48–52 | Dry bake history, generic recipe, biphenyl concern | UNIDO allows quotation with credit for research and education. Facts only. A poor scan: only clearly legible figures used |
| 13 | [US 3,985,767](https://patents.google.com/patent/US3985767A/en), *Process for the preparation of copper phthalocyanine*, Ugine Kuhlmann, 1976. Example 1 | Nitrile dry bake | As 1 |
| 14 | [US 3,642,815](https://patents.google.com/patent/US3642815A/en), *Process for preparing copper phthalocyanine*, Hoechst, 1972. Example 1, description | Nitrile dry bake and solvent variant | As 1 |
| 15 | D. Hu, K. C. Hornbuckle, [*Inadvertent polychlorinated biphenyls in commercial paint pigments*](https://pmc.ncbi.nlm.nih.gov/articles/PMC2853905/), 2010. Results and "Phthalocyanine Pigments" | PCB formation and levels, route use | ACS AuthorChoice, not an open licence; single facts only |
| 16 | Sapphire Pigments Pvt. Ltd., [*Prefeasibility report*](https://environmentclearance.nic.in/writereaddata/Online/TOR/04_Jan_2017_173948993D6GMOXMNAnnexurePFR.pdf), 2016. PDF pp. 3–5 | Proposed plant conditions, solvent recovery | As 3 |
| 17 | [US 4,906,747](https://patents.google.com/patent/US4906747A/en), *Process for producing a metal phthalocyanine and/or its derivative*, Kawasaki Kasei Chemicals, 1990. Description | Urea ratio | As 1 |
| 18 | [40 CFR 761.3](https://www.law.cornell.edu/cfr/text/40/761.3), "Excluded manufacturing process", item (1), read at Cornell LII | PCB limits | US federal regulation, not under copyright |
| 19 | C. Bell et al., [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, IAPWS-95 | Heat of vaporisation of water | MIT |

**Encyclopedia record, no values used:** [Ullmann, *Phthalocyanines*](https://doi.org/10.1002/14356007.a20_213).
