---
stage: design-brief/v1
issue: 1026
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
  target: present
acceptance:
  brief:
    document: 1026-hair-preparations.md
    issue: 1026
    author: claude
  sha256: 0bafed6b36ebd6b07b233b78097696140ba018c1042558af003feb5d86d970e1
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: 'Boundary: 1,000 kg of net shampoo in 3,333 bottles at the factory gate. Annual capacity
          is left open, which the functional unit makes acceptable.'
      feeds:
        state: present
        evidence: 'Balance per tonne of net shampoo: 209.4 kg of purchased ingredients, led by 102.6 kg
          of 70% laureth sulfate paste, and 816.2 kg of purified water, plus 140 kg of bottles.'
      product_grade_state:
        state: present
        evidence: 'Answer and Boundary: clear sulfate-based rinse-off consumer shampoo for the EU, without
          silicone or fragrance, 300 g per polyethylene bottle. Target pH 5.0 and 5 to 15 Pa·s.'
      route:
        state: present
        evidence: 'Routes and demonstrated scale: cold batch blending with 70% paste metered through a
          high-shear mixer, shown on a 100 kg tank. Hot blending and bought dilute solution are variants.'
      boundary:
        state: present
        evidence: 'Boundary: water treatment, weighing, blending, release, filling and cleaning are inside.
          Ingredient and bottle making, distribution, use and wastewater treatment are outside.'
      assumptions:
        state: present
        evidence: Ingredients as delivered and Balance label as assumed that recipe percentages mean active
          matter, the solution strengths, 2.5% product loss to drain and 75% water recovery.
      comparison:
        state: present
        evidence: Energy sets about 3 kWh/t of blending beside 2,463 kWh/t for a whole Swiss site, and
          the wastewater check sets 6.4 g/L oxygen demand beside 9.4 to 13.6 g/L at a Polish plant.
      target:
        state: present
        evidence: 'The stated next deliverable is a permit or environmental statement of a shampoo plant
          with annual tonnes, electricity, heat, water and wastewater load. Thin: a record to obtain,
          not work to produce.'
    consistency:
      confirmed: true
      evidence: 'The eight items do not contradict each other on basis, recipe or boundary. Recomputed:
        recipe total of 100.00%, 1,025.6 kg batch, 209.4 and 816.2 kg charges, 2,226.2 kg on both sides,
        928.5 kg cleaning water, 68, 242 and 160 MJ heat cases, 6.06 kg oxygen demand from the brief''s
        0.2364 factor, and the unit conversions of the Swiss figures. The open laureth sulfate entry is
        per kg of active matter, as stated.'
    sources:
      confirmed: false
      evidence: 'Confirmed: the cold-route pilot (100 kg tank, 30 min at 20-25 C, 11.2 plus 2.40 kg/min,
        static mixer at 10-10,000 J/kg, dilution to about 25% active), the paste data (68-73% active,
        382 g/mol, liquid only to 28%, 80 C water, salt as solution), the betaine specification, the hot
        premix at about 74 C cooled to about 35 C, the 65 C batch example, the 35% cleaning and 30% product
        water shares, 249 kWh/t and 2.61 m3/t, the Polish plant''s 9.4-13.6 g/L and 3.0-4.5 g/L with 80-92%
        removal, the 1,000 CFU limit, 300 million units at Rambouillet and 170 million at Florence, and
        the 4,000 L vessel with the 100,000 t quote.'
    open:
    - 'The brief''s own recommendation is to hold the process entry until a plant figure for energy and
      cleaning water is found. Needed: that figure, or a person''s decision to start with the assumed
      values.'
    - 'Four sources could not be read. The JRC report (1) carries the recipe and the 42 g bottle, which
      define the product, and the shampoo life-cycle study (2) carries the 2.5% loss used for the batch
      size and the whole-site energy figures; both are excluded by robots rules, as is the OECD test guideline
      (18) behind the oxygen-demand formula. The cosmetics regulation (13), carrying the 2.5% and 0.6%
      preservative limits, returned no text, and the recall report (15) broke off. Needed: a reading of
      (1) and (2) first.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Proof of the cold paste route at tonne scale, where only a 100 kg pilot is shown.
    - Cleaning water per batch, changeovers and the location of the product loss.
    - Datasets for cocamidopropyl betaine and coco glucoside, and a preservative challenge test.
---
# Hair preparations: rinse-off shampoo in a 300 g bottle

**Unreviewed discovery brief for [#1026](https://github.com/ChemE-as-Code/process-library/issues/1026) under [#174](https://github.com/ChemE-as-Code/process-library/issues/174), priority P3.** No process ID is reserved. Calculation maturity and review are **not assessed**.

## Answer

- **Product:** a clear, sulfate-based rinse-off shampoo without silicone or fragrance, 300 g in a polyethylene bottle.
- **Reference route:** cold batch blending of purchased surfactants with purified water, then pH and viscosity adjustment, release and filling. There is no intended reaction.
- **Main result:** 1 t of shampoo in bottles takes **209 kg of purchased ingredients** and **816 kg of purified water**, with 2.5% product loss (*calculated*). Cleaning takes roughly another **0.93 m³ of water**, a weak estimate.
- **Energy:** the blending itself needs very little, about **3 kWh/t** (*calculated* from an ASSUMED power). The one whole-site figure found is about 2,460 kWh of electricity and 27 GJ of heat per tonne, at a small Swiss maker (2). The gap is far too large to blame on mixing.
- **Deployment:** L'Oréal stated that its Rambouillet plant in France makes **300 million units a year** and is the group's largest shampoo factory (3). Tonnage is **OPEN**.
- **Recommendation:** hold the process entry until a plant figure for energy and cleaning water is found. The largest feed, laureth sulfate, already has an open estimate in the library. Datasets for the other two surfactants are missing.

**ASSUMED** marks our own choices, *calculated* marks our arithmetic, and **OPEN** marks what we could not source. Numbers in brackets point to the [source register](#source-register).

## Why shampoo

"Hair preparations" is a class of products. The reasons in the last column are our own process judgement, except where cited.

| Member of the class | Decision | Reason |
| --- | --- | --- |
| **Rinse-off shampoo** | **Selected** | A complete recipe under CC BY 4.0 (1), a producer's loss and energy figures (2) and a named large plant (3) |
| Conditioner | Second choice | A recipe exists (1, table 72), but it is an emulsion of fatty alcohols that must be melted, a different process |
| Hair dye | Not selected | Reactive dye precursors and a separate oxidant, with their own toxicology |
| Hair spray | Not selected | Flammable solvent and propellant, filled under pressure |
| Waving lotion | Not selected | Built on a thiol active. The feed is covered by the [thioglycolic acid brief](1651-thioglycolic-acid.md) |

## Boundary

| Decision | Reference case |
| --- | --- |
| Grade | Consumer cosmetic, rinse-off, for sale in the EU |
| Pack | 300 mL high-density polyethylene bottle of 42 g (1, p. 95), filled with 300 g. Density of 1.00 kg/L **ASSUMED** |
| **Functional unit** | **1,000 kg of net shampoo in 3,333 bottles, at the factory gate** |
| Feeds | Surfactant paste and solutions, glycerine, preservatives, salt, citric acid, city water, bottles |
| Out | Filled bottles, product lost to the drain, cleaning water, water-treatment reject |
| Inside | Water treatment, weighing, blending, adjustment, hold and release, filling, cleaning |
| Outside | Making the ingredients and bottles, distribution, use, wastewater treatment |
| Capacity | **OPEN** |

Bulk shampoo in a tote is the same balance without the bottles.

```text
 city water --> [water treatment] --> reject
                      |
                      v purified water
 preservatives,  --> [blending tank] <--- betaine, glucoside, glycerine
 surfactant paste     |        ^
                      |        +--- citric acid (pH), then salt (viscosity)
                      v
                [hold and release] --> off-spec batch: rework or waste
                      |
                      v
 bottles, caps --> [filling] --> SHAMPOO, 300 g bottles
                      |
 cleaning water --> [cleaning of tank, lines, filler] --> wastewater
```

## Scale

| Evidence | Figure | Kind |
| --- | --- | --- |
| L'Oréal, Rambouillet, France (3) | 300 million units a year, 85% of them Elvive | Company statement, 2020. At 250–300 g per unit, **ASSUMED**, that is 75,000–90,000 t/a (*calculated*) |
| L'Oréal, Florence, Kentucky, USA (4) | More than 170 million units a year | Company statement, 2011. Hair care of all kinds, so the shampoo share is **OPEN** |
| Herb UK, Lymington, UK (5) | A 4,000 L vessel. The article quotes 100,000 t a year | Trade press. **Tonnage not used** |

The Herb UK tonnage does not fit its own article. Mixing took three days and was then halved. One 4 t batch every 1.5 days is about 970 t a year (*calculated*, running all year).

**None of these sources gives the recipe or the mixing route of the plant.** That the reference route runs at this scale is **OPEN**.

## Batch process

| Step | What happens | Basis |
| --- | --- | --- |
| 1. Water treatment | Reverse osmosis and disinfection | **ASSUMED**. Water recovery 75% **ASSUMED** |
| 2. Aqueous phase | Preservatives, betaine and other solubles stirred into the water for 30 min at 20–25 °C | (6, p. 10, para. 95), 100 kg pilot tank |
| 3. Surfactant paste | 70% laureth sulfate paste metered in through a high-shear or static mixer | (6, p. 10, para. 95 and claims 7–9) |
| 4. pH | Citric acid. Target pH 5.0 **ASSUMED** | The preservatives need an acid product |
| 5. Viscosity | Salt added as a solution, not dry | (7, p. 3). Target 5–15 Pa·s, the range preferred in another shampoo patent (8, col. 16, ll. 41–45) |
| 6. Hold and release | pH, viscosity, appearance, microbial count | Time **OPEN** |
| 7. Filling | Bottles filled, capped and labelled | Line speed and overfill **OPEN** |
| 8. Cleaning | Rinse, wash, rinse, disinfect | Sequence **ASSUMED** |

**The paste is the difficult step.** Diluted laureth sulfate forms gels, and it becomes an easy liquid only at 28% active matter or less (7, p. 2). There are three ways around this.

### Routes and demonstrated scale

| Route | Largest scale found | Annual output | Decision |
| --- | --- | --- | --- |
| **Cold, 70% paste through a high-shear mixer** | **Pilot:** 100 kg tank. The composition that was finished as product ran at 13.6 kg/min, 11.2 of aqueous phase and 2.40 of paste (6, p. 10, para. 95 and table 3, row 2) | **OPEN** | **Reference**: nothing in this recipe has to be melted |
| Hot, in a heated tank | **One batch of 1,814 kg** (4,000 lb), partly heated to about 65 °C, cooled below 35 °C and sent to the packing line (17, col. 11, l. 54 to col. 12, l. 13) | **OPEN** | Variant. Needed for waxes and similar ingredients |
| Purchased dilute solution | **The same 1,814 kg batch.** It took 363 kg (800 lb) of laureth sulfate at 27% active (17, col. 11, table 1; col. 12, ll. 3–5) | **OPEN** | Variant. More water is shipped |

- **The two alternatives have the larger demonstrated batch.** We keep the cold route as reference because this recipe has no ingredient to melt. Its use at tonne scale is **OPEN**.
- **The batch size is *calculated*:** the 15 charges in the example add up to exactly 4,000 lb, at 0.4536 kg/lb. The patent does not call it commercial production.
- **That one batch shows both alternatives together.** Only its water, polymers and betaine were heated, 823 kg or 45% of the batch. The laureth sulfate went in after heating had stopped. A hot dilution of 70% paste at a stated scale is **OPEN**.
- A second patent heats a laureth sulfate premix to about 74 °C and cools it to about 35 °C (8, col. 15, ll. 38–51). It gives no batch size, so its scale is **OPEN**. The paste supplier suggests water at about 80 °C (7, p. 2).
- The cold pilot also used a 28% solution, next to the 70% paste (6, p. 9, table 2).

## Recipe

The recipe is the Ecolabel scenario in table 42 of (1), a report under CC BY 4.0. It is a model recipe built by its authors, not a plant recipe. **It sums to 100.00%.**

| Ingredient | wt% | Role |
| --- | ---: | --- |
| Water | 88.05 | Solvent |
| Sodium laureth sulfate | 7.00 | Main surfactant |
| Cocamidopropyl betaine | 2.00 | Second surfactant |
| Glycerine | 1.50 | Humectant, viscosity |
| Coco glucoside | 0.80 | Third surfactant |
| Sodium benzoate | 0.30 | Preservative |
| Potassium sorbate | 0.15 | Preservative |
| Sodium chloride | 0.10 | Thickener |
| Citric acid | 0.10 | pH |
| **Total** | **100.00** | |

The source prints the two benzoate columns swapped: 0.765% and 0.30 g. The table only sums to 100% with 0.30%, so we use that.

### Ingredients as delivered

We read the surfactant percentages as **active matter** (**ASSUMED**). The source does not say.

| Raw material | Active | Other solids | Water | Basis |
| --- | ---: | ---: | ---: | --- |
| Laureth sulfate paste | 70% | 3% | 27% | Active 68–73% (7, p. 1). The split of the rest is **ASSUMED** |
| Betaine solution | 30% | 6% | 64% | Active 29–32%, dry matter 35–38%, salt at most 6.0% (9). Values inside these ranges **ASSUMED** |
| Coco glucoside solution | 50% | 0% | 50% | **ASSUMED** |
| All others | 100% | 0% | 0% | **ASSUMED** |

**The betaine brings four times more salt than the recipe adds:** 4.0 kg against 1.0 kg per tonne (*calculated*). In our balance these 7.0 kg of other solids replace water, so the product holds 87.35% water instead of 88.05%.

## Balance per tonne of net shampoo

**ASSUMED:** 2.5% of the batch is lost, and all of it goes to the drain at changeover and cleaning. The 2.5% is the estimate of a small Swiss producer (2, p. 5), who does not say where it is lost. The batch is therefore 1,000 / 0.975 = 1,025.6 kg.

| Batch charge | In sold product, kg | Charged, kg | of which active, kg | of which water, kg |
| --- | ---: | ---: | ---: | ---: |
| Laureth sulfate paste, 70% | 100.0 | 102.6 | 71.8 | 27.7 |
| Betaine solution, 30% | 66.7 | 68.4 | 20.5 | 43.8 |
| Coco glucoside solution, 50% | 16.0 | 16.4 | 8.2 | 8.2 |
| Glycerine | 15.0 | 15.4 | 15.4 | 0 |
| Sodium benzoate | 3.0 | 3.1 | 3.1 | 0 |
| Potassium sorbate | 1.5 | 1.5 | 1.5 | 0 |
| Sodium chloride | 1.0 | 1.0 | 1.0 | 0 |
| Citric acid | 1.0 | 1.0 | 1.0 | 0 |
| *Purchased ingredients* | *204.2* | *209.4* | *122.6* | *79.7* |
| Purified make-up water | 795.8 | 816.2 | 0 | 816.2 |
| **Total** | **1,000.0** | **1,025.6** | **122.6** | **895.9** |

The other solids are 7.2 kg, so 122.6 + 895.9 + 7.2 = 1,025.7, which matches the total within rounding.

### Whole site

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Purchased ingredients | 209.4 | Shampoo in bottles | 1,000.0 |
| City water to treatment | 1,088.3 | Shampoo lost to drain | 25.6 |
| Cleaning water | 928.5 | Cleaning water | 928.5 |
| | | Treatment reject | 272.1 |
| **Total** | **2,226.2** | **Total** | **2,226.2** |

All flows are *calculated*. **Closure residual: 0.0 kg**, by construction. It does not confirm any plant's balance. Cooling water, boiler water and cleaning chemicals are not included.

**Recipe water and cleaning water are separate flows.** L'Oréal reported for its own sites that cleaning of equipment and packing lines takes 35% of the water used (10, p. 2) and that about 30% goes into the product (10, p. 3). We apply the ratio 35/30 to the 795.8 kg of make-up water sold. These are averages over all its cosmetics from about 2017, so the result is an order of magnitude.

**Packaging:** 3,333 bottles at 42 g are **140 kg of polyethylene per tonne** (*calculated*). Whether the 42 g includes the cap is not stated. Labels, cartons and pallets are **OPEN**.

### Sensitivity

Each case changes one input and keeps cleaning water at 928.5 kg unless stated.

| Case | Ingredients, kg | Make-up water, kg | Total in, kg | Total out, kg |
| --- | ---: | ---: | ---: | ---: |
| **Reference** | **209.4** | **816.2** | **2,226.2** | **2,226.2** |
| No product loss | 204.2 | 795.8 | 2,193.8 | 2,193.8 |
| 5% product loss | 214.9 | 837.7 | 2,260.3 | 2,260.3 |
| Cleaning water halved | 209.4 | 816.2 | 1,762.0 | 1,762.0 |
| Cleaning water doubled | 209.4 | 816.2 | 3,154.7 | 3,154.7 |
| Laureth sulfate bought as 28% solution | 363.2 | 662.4 | 2,174.9 | 2,174.9 |
| Betaine at 32% active and 3% salt | 205.1 | 820.5 | 2,227.6 | 2,227.6 |
| Water recovery 60% | 209.4 | 816.2 | 2,498.3 | 2,498.3 |

- **Cleaning water moves the water demand most.** It is also the weakest number here.
- The 28% solution is taken with 1.2% other solids, the same ratio as in the paste (**ASSUMED**). It adds 154 kg of purchased mass per tonne, nearly all water.

## Energy

| Item | Per tonne | Calculation |
| --- | ---: | --- |
| Blending, cold reference | 3.1 kWh | 1 kW/m³ for 3 h on 1.026 m³. Power and time **ASSUMED** |
| Check: high-shear mixer | at most 2.9 kWh | Upper end of 10–10,000 J/kg (6, p. 10, claim 10), on the whole batch |
| Process heat, cold reference | 0 | Feeds enter at room temperature |
| Hot variant, dilution step only | 68 MJ | 287.2 kg at 25% active, 15 to 74 °C, 4.0 kJ/(kg K). See below |
| Hot variant, whole batch | 242 MJ, then 160 MJ of cooling | 1,025.6 kg, 15 to 74 °C, then to 35 °C |
| Hot cleaning water | up to 175 MJ | 928.5 kg, 15 to 60 °C, if all of it is hot |
| Water treatment, pumps, filling, compressed air, room ventilation | **OPEN** | No source |

**Where the 25% comes from.** A patent states that conventional processing dilutes the paste to about 25% active before the other ingredients go in (6, p. 10, para. 94). It says so for laureth-1 sulfate and calls the case of laureth-3 sulfate similar. Using it for our paste, which has about two ethylene oxide units, is **ASSUMED**. The value fits the supplier's limit of 28% for a stable liquid (7, p. 2).

- Active matter in the batch: 71.8 kg. Diluted mass: 71.8 / 0.25 = 287.2 kg, made of 102.6 kg paste and 184.6 kg water.
- Heat: 287.2 × 4.0 × (74 − 15) = 67.8 MJ.
- At 28% active the step takes 60.5 MJ, and at 20% it takes 84.7 MJ. The product balance does not change, because this water is part of the 816.2 kg of make-up water.

The 74 °C and 35 °C are from (8, col. 15, ll. 38–51). Inlet temperature, heat capacity and the 60 °C are **ASSUMED**. The heats leave out losses and heat recovery. So **hot cleaning can need more heat than a hot dilution step**, and the cold route saves less than it seems.

**Whole-site figures, for comparison only:**

| Site | Electricity | Heat | Note |
| --- | ---: | ---: | --- |
| Small Swiss shampoo maker, 2019 (2, p. 5) | 2,463 kWh/t | 27.4 GJ/t | *Calculated* from 23.4 Wh and 0.26 MJ per 9.5 g. Total site use divided by total output. The authors call the site small and less efficient than large ones |
| Schülke, Norderstedt, Germany, 2021 (11, p. 2) | 249 kWh/t | not used | Disinfectants and similar liquids, not shampoo. Water use 2.61 m³/t |

The two electricity figures differ by a factor of ten. Neither describes a large shampoo plant, whose energy use is **OPEN**.

## Wastewater

| Quantity | Per tonne | Basis |
| --- | ---: | --- |
| Cleaning water with lost shampoo | 954 kg | *Calculated* |
| Reject from water treatment | 272 kg | *Calculated*. Salty but not organic |
| Oxygen demand of the lost shampoo | 6.1 kg | *Calculated* theoretical demand, 0.236 kg per kg of shampoo |
| Concentration | 6.4 g/L | *Calculated* |
| Anionic surfactant | 1.8 kg, or 1.9 g/L | *Calculated* |

### Oxygen demand calculation

We use the OECD formula without nitrification, so nitrogen leaves as ammonia (18, annex IV, p. 60). For a compound with c carbon, h hydrogen, n nitrogen, s sulfur, na sodium and o oxygen atoms:

`ThOD = 16 × [2c + (h − 3n)/2 + 3s + na/2 − o] / M`, in kg of oxygen per kg.

Potassium is counted like sodium, which is our extension. Molar masses are *calculated* with the IUPAC 2021 abridged atomic weights that `chemicals/chemicals.yaml` uses. **Each formula is ASSUMED** to stand for a commercial mixture, except for the single compounds from glycerine down.

| Ingredient | Formula used | M, g/mol | ThOD, kg/kg | In 1 t of shampoo, kg | Oxygen, kg/t |
| --- | --- | ---: | ---: | ---: | ---: |
| Laureth sulfate, C12 with 2 ethylene oxide units | C16H33NaO6S | 376.48 | 1.955 | 70.0 | 136.9 |
| Other solids in the paste, as the unsulfated alcohol | C16H34O3 | 274.44 | 2.682 | 3.0 | 8.0 |
| Betaine, lauric chain | C19H38N2O3 | 342.52 | 2.382 | 20.0 | 47.6 |
| Coco glucoside, as lauryl glucoside | C18H36O6 | 348.48 | 2.204 | 8.0 | 17.6 |
| Glycerine | C3H8O3 | 92.09 | 1.216 | 15.0 | 18.2 |
| Sodium benzoate | C7H5NaO2 | 144.10 | 1.665 | 3.0 | 5.0 |
| Potassium sorbate | C6H7KO2 | 150.22 | 1.491 | 1.5 | 2.2 |
| Citric acid, anhydrous | C6H8O7 | 192.12 | 0.750 | 1.0 | 0.7 |
| Salt | NaCl | – | 0 | 5.0 | 0 |
| **Total** | | | | | **236.4** |

- The lines are rounded, the total is not.
- **Load:** 0.2364 kg/kg × 25.64 kg lost = 6.06 kg.
- **Concentration:** 6.06 kg in 928.5 + 25.6 = 954.1 kg of wastewater, at 1 kg/L (**ASSUMED**), is 6.35 g/L.
- **Anionic surfactant:** 7.0% of 25.64 kg is 1.79 kg, or 1.88 g/L.
- The supplier gives 382 g/mol for its laureth sulfate with 2 ethylene oxide units (7, p. 1), close to our 376.
- Cleaning agents are not included, so the real load is higher. A measured chemical oxygen demand can also fall below the theoretical one.

### Check against a real plant

Three samples from a Polish cosmetics plant that mainly made detergents had a chemical oxygen demand of 9.4–13.6 g/L and 3.0–4.5 g/L of anionic surfactant (12, table 2). Our figures are about half of that. A loss of 5%, or half the cleaning water, would give about 12–13 g/L. **So real losses may be higher, or real water use lower, than assumed here.**

Two of those three samples had a biological oxygen demand below 12% of the chemical one (*calculated*). Coagulation removed 80–92% of the chemical demand with the better coagulants (12, p. 25). Pretreatment before a biological plant is therefore likely.

## Preservation and hygiene

- **The product is about 87% water**, so microbes can grow without a preservative.
- **Legal limits** for rinse-off products are 2.5% benzoic acid and 0.6% sorbic acid (13, annex V, entries 1 and 4). The recipe holds 0.25% and 0.11%, counted as acid (*calculated*).
- **pH decides whether they work.** Only the undissociated acids are active. At pH 5.0 that is about 14% of the benzoic and 37% of the sorbic acid (*calculated* with pKa values of 4.2 and 4.76, **ASSUMED**). The citric acid needed to reach this pH is **OPEN**.
- **Microbial limits** for products of this type are 1,000 CFU per g or mL, with four named organisms absent in 1 g or 1 mL: *E. coli*, *P. aeruginosa*, *S. aureus* and *C. albicans* (14, appendix 9). CFU means colony-forming units.
- **The risk is real.** In 2026 Kao USA recalled lots of a shampoo after *Pluralibacter gergoviae* was found (15).
- **Likely entry points** are the purified-water loop, unpreserved surfactant solutions, dead legs and wet hoses (our judgement). A preservative challenge test of this recipe is **OPEN**.

## Hazards

A first list from our own judgement. A check against safety data sheets is **OPEN**.

| Hazard | Where | Measure |
| --- | --- | --- |
| Irritation of eyes and skin | Concentrated surfactants | Closed transfer, goggles and gloves |
| Skin sensitisation | Amine residues in betaine | Purchase specification |
| 1,4-Dioxane traces | By-product in ethoxylated sulfates | Purchase specification and supplier analysis |
| Dust | Benzoate, sorbate and citric acid | Local extraction, dissolve early |
| Foam and trapped air | Blending and filling | Submerged inlets, slow stirring |
| Slips | Spilled paste and shampoo | Bunding and drains |
| Hot water, caustic and disinfectants | Cleaning | Interlocks, separate storage of acid and chlorine products |
| Entry into tanks | Manual cleaning | Fixed spray cleaning, entry permit |

## Library overlap

Checked against `docs/discovery/`, `processes/`, `coverage.yaml`, `chemicals/chemicals.yaml` and `lci/` on 29 December 2026. **No process or brief covers a shampoo or another liquid surfactant blend.**

| Library item | Role | What it means here |
| --- | --- | --- |
| [Cleansing agents (#924)](924-cleansing-agents.md) | Nearest brief | A pressed tablet. It leaves hand dishwashing liquid as second choice, and that would share this flowsheet |
| [Dermatologicals (#946)](946-dermatologicals.md) | Batch filling | A water-free ointment. It names medicated shampoo as a separate variant |
| [Ultrapure water (#815)](815-ultrapure-water-semiconductor.md) | Water treatment | Far purer than needed. Only the first reverse-osmosis pass is comparable |
| [`demineralised-water-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/demineralised-water-1/DESIGN.md) | Purified water | Boiler-feed quality. It sets no microbial limit for cosmetics |
| [`fatty-alcohol-ethoxylates-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/fatty-alcohol-ethoxylates-1/DESIGN.md) | Upstream of laureth sulfate | Design brief only, for 7 ethylene oxide units. Laureth sulfate needs 2 to 3, then sulfation |
| `sodium-lauryl-ether-sulfate-3eo` in `lci/open/` | Largest feed | Open screening estimate per kg of **active matter**: use 71.8 kg/t, not the 102.6 kg of paste. It has 3 ethylene oxide units, and the paste in (7) has 2. The production route belongs to [#1252](https://github.com/ChemE-as-Code/process-library/issues/1252) |
| [Thioglycolic acid (#1651)](1651-thioglycolic-acid.md) | Waving lotions | Not a feed of shampoo |
| [`glycerol-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/glycerol-1/DESIGN.md) | Glycerine | Refined grade, usable |
| [`benzoic-acid-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/benzoic-acid-1/DESIGN.md), [sorbic acid (#813)](813-sorbic-acid.md) | Preservatives | Sodium benzoate needs a neutralisation step. Sorbate is a brief only |
| [Citric acid (#923)](923-citric-acid.md) | pH | Brief, and the open estimate `citric-acid-fermentation-glucose` |
| [`polyethylene-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/polyethylene-1/DESIGN.md) | Bottle resin | High-density grade. The open estimate `plastic-blow-moulded-bottle-hdpe` covers the bottle |

**Missing datasets, largest first:** cocamidopropyl betaine (68.4 kg/t as solution), coco glucoside (16.4 kg/t as solution), sodium benzoate and potassium sorbate. The `betaine` in the registry is glycine betaine, a different substance, and must not be used in its place.

## Open points

- **OPEN:** electricity, heat and water per tonne at a large shampoo plant.
- **OPEN:** cleaning water per batch, batch size and number of changeovers.
- **OPEN:** where the product loss occurs, and how much is reworked.
- **OPEN:** whether the recipe percentages mean active matter or delivered material.
- **OPEN:** viscosity, pH and preservation of this recipe as blended here. It was not tested in the source.
- **OPEN:** tonnage, recipe and mixing route of any named plant.

**Next deliverable:** a permit or environmental statement of a shampoo plant with annual tonnes, electricity, heat, water and wastewater load. An open dataset for cocamidopropyl betaine would come second.

## Source register

Facts are restated in our own words. No table, figure or text is copied. "No open licence" means that we found none and use single facts only.

1. Castellani et al., [Consumer Footprint: Basket of Products indicator on Household goods](https://eplca.jrc.ec.europa.eu/uploads/Consumer_BoP_householdgoods.pdf), EUR 29710 EN, European Union, 2019. **CC BY 4.0.** Table 42 (p. 94), bottle (p. 95), table 72 (p. 154). Changes made: benzoate columns corrected, percentages converted to kg per tonne. Its background dataset names and results were not used.
2. Kröhnert and Stucki, [Life Cycle Assessment of a Plant-Based, Regionally Marketed Shampoo and Analysis of Refill Options](https://doi.org/10.3390/su13158478), Sustainability 13, 8478, 2021. **CC BY 4.0.** Loss and energy on p. 5. Its recipe is sulfate-free and differs from ours.
3. L'Oréal Paris, [2020 sustainability report](https://www.lorealparis.co.in/-/media/project/loreal/brand-sites/oap/apac/in/because-our-planet-is-worth-it/landing-page/pr-loreal-for-the-future---because-the-planet-is-worth-it.pdf), PDF page 17. No open licence.
4. L'Oréal USA, [Florence plant announcement](https://www.3blmedia.com/news/loreal-usa-launches-innovative-approach-bottle-supply-florence-kentucky-plant), 24 October 2011. No open licence.
5. Process Engineering, [Impellers help shampoo manufacturer to double capacity](https://processengineering.co.uk/article/2003528/shampoo-manufacturer). No open licence.
6. Wise, [US 2011/0053826 A1](https://patents.google.com/patent/US20110053826A1/en), 3 March 2011, patent application. Tables 1 and 2 (p. 9), paragraphs 94 and 95, table 3 and claims 7–10 (all p. 10). [Patent terms](#patent-reuse-terms).
7. BASF, [Texapon N 70 technical information](https://promo.basf.com/campaign/Projetos/CaringForYou/Documentos/Geral/Texapon%C2%AE%20N%2070.pdf), revision 12.2, 2015. No open licence.
8. Johnson et al., Procter & Gamble, [US 8,361,448 B2](https://patents.google.com/patent/US8361448B2/en), 29 January 2013. Hot premix: col. 15, ll. 38–51. Viscosity: col. 16, ll. 41–45. [Patent terms](#patent-reuse-terms).
9. PCC Group, [ROKAmina K30 MB product sheet](https://www.products.pcc.eu/wp-content/uploads/import/product/broszura/917eb826-bf7e-48b6-b7f3-8546b749603d/rokamina-k30-mb_broszura_en.pdf). No open licence.
10. WBCSD, [Circular water management case study: L'Oréal](https://docs.wbcsd.org/2017/09/Water/Circular_Water_Management_Case_study_LOREAL.pdf), 2017. PDF pages 2–3. No open licence.
11. Schülke & Mayr, [EMAS environmental declaration 2022](https://www.schuelke.com/wMedia/docs/ueber-uns/nachhaltigkeit/Schuelke_EMAS-Environment-Declaration-2022.pdf), PDF page 2. No open licence.
12. Naumczyk et al., [Treatment of highly polluted cosmetic wastewater](https://epe.pwr.edu.pl/2017/2-2017/Naumczyk_2-2017.pdf), Environment Protection Engineering 43(2), 2017. Abstract (p. 25) and table 2 (p. 29). Free to read, licence not established.
13. [Regulation (EC) No 1223/2009](https://eur-lex.europa.eu/eli/reg/2009/1223/oj/eng) on cosmetic products, annex V, entries 1 and 4, as published in 2009. Later amendments to these entries were not checked. EU law.
14. Scientific Committee on Consumer Safety, [Notes of Guidance, 12th revision](https://health.ec.europa.eu/system/files/2023-12/sccs_o_273_final.pdf), SCCS/1647/22, 2023. Appendix 9 (pp. 148–149), which cites EN ISO 17516:2014. Licence not established.
15. NBC, [report on the Oribe shampoo recall](https://www.nbcdfw.com/news/local/recall-alert/oribe-shampoo-recalled-pluralibacter-gergoviae-bacteria/4045668/), July 2026. No open licence.
16. [Ullmann's Hair Preparations](https://doi.org/10.1002/14356007.a12_571.pub2), licensed discovery pointer only. Not read. No value, table, figure or wording taken from it.
17. Brennan et al., Neutrogena, [US 6,200,937 B1](https://patents.google.com/patent/US6200937B1/en), 13 March 2001. Example 1: table 1 (col. 11), charges and temperatures (col. 11, l. 54 to col. 12, l. 13). [Patent terms](#patent-reuse-terms).
18. OECD, [Test No. 301: Ready Biodegradability](https://www.oecd.org/content/dam/oecd/en/publications/reports/1992/07/test-no-301-ready-biodegradability_g1gh2913/9789264070349-en.pdf), 1992. Annex IV, section 2 (p. 60). Reuse terms not stated in the document. Only the formula is used, in our own notation.

### Patent reuse terms

This applies to sources 6, 8 and 17.

- The US patent office states that the text and drawings of a patent are typically not subject to copyright, with limited exceptions under 37 CFR 1.71(d) and (e) and 1.84(s) ([USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites), "Patent information", read 29 December 2026). Those exceptions let an owner place a copyright notice in the patent.
- We saw no such notice on the pages we cite, but did not check every page. We therefore use **single facts in our own words** and copy no text, table or drawing.
- **This is not a licence to practise the inventions.** The patent office makes the same point. Whether each patent is still in force is **OPEN**.
