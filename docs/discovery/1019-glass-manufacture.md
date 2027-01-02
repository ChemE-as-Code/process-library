---
stage: design-brief/v1
issue: 1019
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
    document: 1019-glass-manufacture.md
    issue: 1019
    author: claude
  sha256: bd88243f96500eef46246094abe06f65097b4270c63d0347458f56041a6435c5
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product table assumes one furnace melting 300 t/d, about 100,000 t/a saleable over 365
          days. The functional unit is 1,000 kg of saleable containers before packaging.
      feeds:
        state: present
        evidence: Raw materials and oxides gives 654 kg of dry minerals (sand 370, soda ash 111, limestone
          90, dolomite 37, feldspar 42, sulfate 3.6) plus 451 kg of purchased cullet.
      product_grade_state:
        state: present
        evidence: Product defines annealed, coated and inspected colourless bottles and jars with a full
          soda-lime oxide analysis (72.45% SiO₂, 12.77% Na₂O, 11.17% CaO). A buyer's specification is
          still open.
      route:
        state: present
        evidence: Which furnace selects a gas-fired, end-fired regenerative furnace at 50% cullet with
          individual-section forming. Oxy-fuel and hybrid melting are variants.
      boundary:
        state: present
        evidence: Boundary table runs from delivered raw materials and furnace-ready cullet to accepted
          containers, including reject return and flue-gas cleaning. Mining, cullet sorting, moulds and
          packaging are outside.
      assumptions:
        state: present
        evidence: 'Labelled: 50% cullet, cullet with product composition, pure minerals, no soda or dust
          loss, 8% electric boost and a generic European site.'
      comparison:
        state: present
        evidence: Checks compares sand, carbonates, cullet, CO₂ and energy with sector data, for example
          5.9 GJ/t sold against a mean of 6.9. Existing screening data compares line by line with glass-container.
      target:
        state: present
        evidence: Open points names a block flow diagram and stream table for one 300 t/d furnace, with
          cullet loop, combustion and regenerator balances at 33 and 50% cullet.
    consistency:
      confirmed: true
      evidence: Recomputed the oxide solution (653.85 kg raw materials, 103.2 kg carbonate CO₂), cullet
        split, 99,600 t/a, 4.95 and 0.97 GJ, 280 kg fuel CO₂, 53% efficiency and all six sensitivity cases.
        All agree within rounding, and the glass-container figures match lci/open/glass.yaml.
    sources:
      confirmed: false
      evidence: 'Confirmed: [1] gives the 300–350 t/d range, 0.91 yield, about 50% average cullet with
        a 33% flint mean (5–74), the furnace counts and pulls, 4.3 GJ/t for end-fired furnaces of 250–400
        t/d, 6.9 GJ/t whole-plant energy, and the emission means and EU levels. [3] gives the 2025 tonnages;
        [4] gives 350 t/d, 60% electric and the 80% aim. Not read: [2], repository record only (the journal
        returned HTTP 403); [5], landing page only, which confirms scope and publication number but none
        of the values; [6], excluded by robots.txt. No mismatch found in the sources read.'
    open:
    - 'Three sources could not be read. [2] carries the glass composition on which the oxide balance rests
      (F01–F08, Table 3; journal HTTP 403, repository record without the paper). [5] carries the energy
      of every step after melting, the 56.6 kg/GJ gas factor and the comparison batch (landing page only).
      [6] carries the UK benchmark of 0.290 (robots.txt exclusion). Needed: a check of these values in
      the full texts, [2] and [5] first.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Real flint batch assays, measured hot and cold reject split and recent metered energy. The brief
      wants these first, but its assumed values already define the case.
    - Combustion air, flue gas and regenerator heat balance are part of the named deliverable.
    - NOx and SOx control for a new plant, coatings, compressed air and water come with later design.
---
# Glass manufacture: colourless soda-lime bottles and jars

**Unreviewed discovery brief for [#1019](https://github.com/ChemE-as-Code/process-library/issues/1019) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Priority P3. No process ID is reserved. Calculation maturity and review: **not assessed**.

**Recommendation: model colourless (flint) soda-lime bottles and jars, melted at 50% cullet in a gas-fired, end-fired regenerative furnace.**

Numbers in brackets point to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated* marks our own arithmetic, and **OPEN** marks missing data. The functional unit is **1,000 kg of saleable glass containers**, before packaging. All amounts are per functional unit unless stated otherwise.

**Main results** (*calculated* for the reference case):

- **Glass melted: 1,099 kg.** The 99 kg of rejects goes back to the furnace.
- **Feed: 654 kg of dry raw materials and 451 kg of purchased cullet.**
- **Direct CO₂: 383 kg**, of which 103 kg comes from carbonates and 280 kg from natural gas.
- **Energy: 4.9 GJ of gas and 0.97 GJ (269 kWh) of electricity.** Melting takes 80% of the total.

## Product

| Item | Reference case | Basis |
| --- | --- | --- |
| Product | Annealed, coated and inspected bottles and jars for food and drink | Bottles and jars are the main products of the sector [1, p. 11] |
| Glass | Colourless soda-lime glass, composition below | Mean of eight UK-made commercial samples, F01–F08 [2, Table 3]; mean *calculated* |
| Cullet in the melt | 50% in total: 9% own rejects, 41% purchased | 50% is **ASSUMED**, at the sector average [1, p. 98]; the split is *calculated* |
| Capacity | One furnace melting 300 t/d; 273 t/d or about 100,000 t/a saleable | **ASSUMED**. The usual furnace range is 300–350 t/d [1, p. 53]. Tonnage *calculated* for 365 days |
| Geography | Generic European site | **ASSUMED** |

**Is 50% cullet realistic for colourless glass?** It is possible but above average. In 2005, European flint furnaces used 5–74% cullet, with a mean of 33% [1, Table 3.12]. The [sensitivity](#sensitivity) covers both cases.

**Glass composition used** (mass %): SiO₂ 72.45, Na₂O 12.77, CaO 11.17, Al₂O₃ 1.47, MgO 1.46, K₂O 0.41, SO₃ 0.15, other oxides 0.12. Every value lies inside the typical container range of the EU document [1, Table 2.4].

A buyer's specification (colour, bottle weight, strength, permitted metals) is **OPEN**.

## Routes and demonstrated scale

### Which glass product

| Product | Demonstrated scale | Decision |
| --- | --- | --- |
| **Container glass** | 20.3 Mt saleable in Europe in 2025 [3, p. 6]. 175 EU sites in 2007 [1, Table 1.2] | **Selected** |
| Flat glass (float) | 10.0 Mt melted in Europe in 2025 [3, p. 6]. 58 EU float tanks in 2007 [1, p. 13]; 85% of capacity is in tanks of 400–700 t/d [1, Table 1.7] | Second case. Needs a tin bath and a nitrogen and hydrogen supply |
| Tableware | 0.8 Mt in Europe in 2025 [3, p. 6] | Not selected: small and varied |
| Glass fibre, glass ceramics | See the [boundary with other briefs](#library-interfaces-and-overlaps) | Covered elsewhere |

### Which furnace

Pull rates are for European bottle and jar furnaces in 2005 [1, Table 3.11]. Melting energy is per tonne melted, for all container furnaces of that type, corrected by the source to 50% cullet [1, Table 3.13].

| Furnace | Furnaces reported | Pull, t/d: mean (range) | Melting energy, GJ/t: mean (range) | Decision |
| --- | ---: | --- | --- | --- |
| **End-fired regenerative** | 138 | 240 (56–521) | 4.8 (3.4–10.7); 4.3 at 250–400 t/d | **Selected** |
| Cross-fired regenerative | 55 | 289 (130–520) | 4.6 (3.3–6.6) | Similar energy; suits larger furnaces |
| Recuperative | 23 | 214 (80–376) | 6.3 (4.1–11.6) | Higher energy |
| Oxy-fuel | 5 | 242 (200–305) | 4.7 (3.8–5.5) with oxygen supply | First variant: low NOx, but needs oxygen |
| All-electric | 1 | 100 | 3.3 (2.9–3.6), as electricity | Not shown at the reference scale |
| Hybrid, mostly electric | 1 (Obernkirchen, Germany) | Up to 350, a company figure [4] | **OPEN** | Second variant. 60% electric heat reached in 2024, target 80% [4] |

**Why end-fired regenerative comes first:** it is the most common type, it covers the reference pull rate, and it has the best open data. Newer oxy-fuel plants exist at larger scale: the Moerdijk site has two oxy-fuel furnaces and a capacity of 200,000 t/a [5, p. 8–9].

**Forming:** individual-section machines, by blow-blow (mainly bottles) or press-blow (mainly jars) [5, p. 17]. The split does not change the oxide balance.

## Boundary

| | Limit |
| --- | --- |
| Start | Raw materials, furnace-ready cullet, natural gas, electricity and water delivered to the site |
| Inside | Batch mixing, melting and fining, conditioning, forming, hot-end coating, annealing, cold-end coating, inspection, return of rejects, flue-gas cleaning |
| End | Accepted containers after inspection |
| Outside | Mining, soda ash production, cullet collection and sorting, moulds, packaging, transport, filling, furnace rebuilds |

```text
raw materials 653.9 kg     purchased cullet 450.5 kg
          |                        |
          v                        v
 1 Batch mixing <---------------------------------------+
          |  1,203.3 kg (dry)                           |
          v                                             |
 2 Melting and fining  <- gas, electric boost           |
          |  -> carbonate CO2 103.2, SO2 1.0, O2 0.2 kg |
          v  1,098.9 kg melt                            | rejects
 3 Conditioning  <- gas, electricity                    | 98.9 kg
          v                                             |
 4 Forming and hot-end coating ------ hot rejects ------+
          v                                             |
 5 Annealing and cold-end coating                       |
          v                                             |
 6 Inspection ----------------------- cold rejects -----+
          v
 1,000 kg saleable containers
```

## Oxide and mass balance

### Inputs

| Quantity | Value | Status |
| --- | --- | --- |
| Saleable glass per tonne melted | 0.91 | Sector mean; the range is 0.75–0.97 [1, Table 3.9] |
| Rejects | All remelted on site | **ASSUMED**. Usual practice [1, p. 113] |
| Composition of all cullet | Same as the product, dry and clean | **ASSUMED** |
| Raw materials | Pure minerals. Feldspar is a mix of albite and orthoclase that supplies all Al₂O₃ and K₂O | **ASSUMED** |
| Other oxides (iron, titanium and others) | Enter with the sand | **ASSUMED** |
| Sulfur released | 0.88 kg SO₂ per tonne melted | Mean for gas-fired furnaces [1, Table 3.15, 5–95% data] |
| Soda and dust losses from the melt | Zero; filter dust is returned | **ASSUMED** |

### Calculation

- Melt: 1,000 / 0.91 = **1,098.9 kg**. Rejects: **98.9 kg**.
- Total cullet: 50% of the melt = 549.5 kg. Purchased: 549.5 − 98.9 = **450.5 kg**.
- New glass from raw materials: 1,098.9 − 549.5 = **549.5 kg**. The oxide table below covers this part only.
- Order of solution: K₂O sets orthoclase, the remaining Al₂O₃ sets albite, MgO sets dolomite, the remaining CaO sets limestone. Sodium sulfate covers the SO₃ kept in the new glass plus the SO₂ released. The remaining Na₂O sets soda ash, and the remaining SiO₂ sets sand.

### Raw materials and oxides

All values in kg, *calculated*.

| Raw material | Charge | SiO₂ | Na₂O | CaO | MgO | Al₂O₃ | K₂O | Other | Gas released |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Silica sand | 370.18 | 369.52 | | | | | | 0.66 | |
| Soda ash, Na₂CO₃ | 111.43 | | 65.16 | | | | | | 46.27 CO₂ |
| Limestone, CaCO₃ | 89.62 | | | 50.21 | | | | | 39.41 CO₂ |
| Dolomite, CaMg(CO₃)₂ | 36.70 | | | 11.16 | 8.02 | | | | 17.52 CO₂ |
| Feldspar | 42.31 | 28.56 | 3.43 | | | 8.08 | 2.25 | | |
| Sodium sulfate, Na₂SO₄ | 3.61 | | 1.57 | | | | | 0.82 SO₃ | 0.97 SO₂, 0.24 O₂ |
| **Sum** | **653.85** | **398.08** | **70.16** | **61.37** | **8.02** | **8.08** | **2.25** | **1.48** | **104.40** |
| New glass needs | 549.45 | 398.08 | 70.16 | 61.37 | 8.02 | 8.08 | 2.25 | 1.48 | |

Rows and columns can differ by 0.01 from rounding.

### Closure

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Raw materials, dry | 653.85 | Saleable containers | 1,000.00 |
| Purchased cullet | 450.55 | Carbonate CO₂ | 103.20 |
| | | SO₂ and O₂ from sulfate | 1.21 |
| **Sum** | **1,104.40** | **Sum** | **1,104.40** |

**Residual: zero within rounding, by construction.** The closure proves the arithmetic, not the plant data. The 98.9 kg of rejects circulates inside and does not appear. Combustion air, fuel and flue gas are left out; their balance is **OPEN**.

**Batch moisture** enters and leaves as steam. At 2% of the wet raw materials it is 13 kg (**ASSUMED**; the source gives 0–4% for the batch [1, p. 99]).

### CO₂ by source

| Source | kg CO₂ | Basis |
| --- | ---: | --- |
| **Carbonates** | **103.2** | Oxide balance above |
| Furnace gas | 246.1 | 4.35 GJ × 56.6 kg/GJ |
| Gas for conditioning and annealing | 34.0 | 0.60 GJ × 56.6 kg/GJ |
| **Fuel, total** | **280.0** | |
| **Direct total** | **383.2** | Carbonates are 27% |

The factor of 56.6 kg/GJ is for Dutch natural gas [5, p. 47]. CO₂ from electricity is not included.

### Checks

| Quantity | Reference | Other evidence | Result |
| --- | ---: | --- | --- |
| Sand per tonne melted | 337 kg | Mean 350, range 40–660 kg [1, Table 3.9] | Close |
| Carbonates per tonne melted | 216 kg | Mean 200, range 20–400 kg [1, Table 3.9] | Close |
| Purchased cullet per tonne melted | 410 kg | Mean 400 kg [1, Table 3.9] | Close |
| Raw materials per kg of new glass | 1.19 | About 1.2 replaced by 1 of cullet [1, p. 96] | Agrees |
| Carbonate CO₂ per tonne of new glass | 188 kg | 180 kg [1, p. 104] | Close |
| Sodium sulfate in the raw materials | 0.55% | 0.62% in a published flint batch [5, Table C1] | Close |
| Direct CO₂ per tonne melted | 349 kg | Mean 430, range 300–1,000 kg [1, Table 3.9] | Lower. That mean covers all fuels and older plants |
| Direct CO₂ per tonne sold | 383 kg | Benchmark of 0.290 allowances per tonne in the UK trading scheme [6] | Above. A benchmark reflects the best plants, not the average |

**One source does not close.** The PBL flowchart for 76% cullet shows 41 kg of process CO₂ [5, Fig. 6]. Its own carbonate inputs would release 50 kg (*calculated*). We therefore use our own balance, not that value.

## Energy

### Reference case

| Step | Gas, GJ | Electricity, GJ | Source and basis |
| --- | ---: | ---: | --- |
| Melting and fining | 4.35 | 0.38 | 4.3 GJ per tonne melted: 2005 survey mean for end-fired furnaces of 250–400 t/d at 50% cullet [1, Table 3.13]. An 8% electric share is **ASSUMED**, as in [5, Fig. 6] |
| Batch mixing | | 0.06 | [5, Fig. 6] |
| Conditioning | 0.41 | 0.10 | [5, Fig. 6] |
| **Forming** | | **0.32** | [5, Fig. 6]; mostly compressed air |
| Annealing | 0.19 | 0.06 | [5, Fig. 6] |
| Coating and inspection | | 0.05 | [5, Fig. 6] |
| **Sum** | **4.95** | **0.97** | **5.92 GJ in total**, *calculated* |

- **Basis:** energy at the point of use. Fuel is on the net calorific value in [1]; the same is **ASSUMED** for the gas values of [5].
- **Source year:** the melting value is a survey of 2005. The other steps are model estimates for an average Dutch plant at 90% yield, published in 2019. They are used without correction for our 91%.
- **Flue-gas cleaning** needs 8–11 kWh per tonne melted with an electrostatic precipitator [1, p. 264]. It is not added, because we could not tell whether [5] already counts it.

### Checks

| Quantity | Reference | Other evidence |
| --- | ---: | --- |
| Whole plant, per tonne sold | 5.9 GJ | Mean 6.9 GJ, range 4.7–8.5 GJ for bottles and jars [1, Table 3.21, 5–95% data]. 5.8–6.5 GJ for Dutch plants [5, p. 19] |
| Melting, per tonne melted | 4.3 GJ | 3.3–4.6 GJ with energy-saving techniques, above 100 t/d [1, Table 4.43] |
| The same | 4.3 GJ | One 260 t/d end-fired furnace used 3.62 GJ at 83% cullet [1, Table 3.7], or 3.9 GJ corrected to 50% (*calculated*) |
| Melting share of the total | 80% | 79% in a typical plant [1, Fig. 3.3] |
| Furnace efficiency | 53% | About 50%, at most 60% [1, p. 92] |

The efficiency is *calculated* from a theoretical need of 2.29 GJ/t. This is the midpoint of 2.68 GJ/t for raw materials and 1.89 GJ/t for heating glass alone [1, Table 3.6].

### Sensitivity

Melting energy changes by 2.5% for every 10 points of cullet, the rule used in [1, p. 101]. Downstream energy is held constant. All values are *calculated*.

| Case | Raw materials, kg | Purchased cullet, kg | Carbonate CO₂, kg | Fuel CO₂, kg | Total energy, GJ |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Reference: 50% cullet, 91% yield** | **654** | **451** | **103** | **280** | **5.92** |
| Cullet 33%, the flint mean | 876 | 264 | 139 | 290 | 6.12 |
| Cullet 74%, the flint maximum | 340 | 714 | 53 | 265 | 5.63 |
| Yield 75% | 793 | 333 | 125 | 333 | 6.92 |
| Yield 97% | 613 | 485 | 97 | 265 | 5.62 |
| Melting at 3.4 GJ/t, the best end-fired furnace | 654 | 451 | 103 | 229 | 4.93 |

**Cullet mainly cuts carbonate CO₂; yield and furnace design mainly cut fuel.** The total cullet share is fixed at 50% in the yield cases, so a lower yield also displaces purchased cullet.

## Emissions to air

Survey means for 2005 (5–95% data). They describe gas-fired furnaces for SO₂ and NOx, and all fuels for the rest.

| Pollutant | Per tonne melted, kg | Per tonne sold, kg (*calculated*) | EU performance level, kg per tonne melted |
| --- | ---: | ---: | --- |
| NOx as NO₂, with primary measures | 1.86 [1, Table 3.16] | 2.04 | 0.75–1.2 with combustion changes or special furnaces; below 0.75 with secondary treatment [1, Table 5.7] |
| SOx as SO₂ | 0.88 [1, Table 3.15] | 0.97 | From below 0.3 up to 0.75 [1, Table 5.9] |
| Dust, after a filter | 0.017 [1, Table 3.14] | 0.019 | From below 0.015 up to 0.06 [1, Table 5.6] |
| HCl, after a filter | 0.027 [1, Table 3.17] | 0.030 | From below 0.02 up to 0.03 [1, Table 5.10] |
| HF, after a filter | 0.0024 [1, Table 3.17] | 0.0026 | From below 0.001 up to 0.008 [1, Table 5.10] |

- **The survey means for NOx and SOx are above the EU levels.** A new plant would need better control than the 2005 average. Its emissions are **OPEN**.
- **Metals** come from cullet, raw materials and fuel. **Tin and HCl** come from the hot-end coating: 0.2–0.8 g of tin and 3–30 g of chlorides (as HCl) per tonne melted before treatment [1, Table 3.19].
- **Water:** 0.3–10 m³ per tonne melted, mean 1.8, mostly for cooling and cleaning [1, Table 3.9 and p. 99]. A balance is **OPEN**.
- **Solid waste** is small. Filter dust is fully or almost fully returned at 80% of the furnaces with filters [1, p. 105].

**Hazards to review** (general practice, no risk assessment made): silica dust in batch handling, hot glass and water contact, gas firing and flame reversal, furnace leaks, hot-end coating vapours, noise and broken glass.

## Library interfaces and overlaps

### Existing screening data

[`lci/open/glass.yaml`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/glass.yaml) holds a Tier 0 activity, `glass-container`, **per kilogram melted**. The file is not changed here.

| Per tonne | `glass-container`, melted | The same / 0.91, sold | This brief, sold |
| --- | ---: | ---: | ---: |
| Sand, kg | 377 | 414 | 370, plus 42 feldspar |
| Soda ash, kg | 113 | 124 | 111 |
| Limestone, kg | 81 | 89 | 90 |
| Dolomite, kg | 23 | 25 | 37 |
| Sodium sulfate, kg | Not counted | Not counted | 3.6 |
| Purchased cullet, kg | 400 | 440 | 451 |
| Gas, GJ | 3.95 | 4.34 | 4.95 |
| Electricity, kWh | 300 | 330 | 269 |
| Carbonate CO₂, kg | 93.5 | 102.8 | 103.2 |

**What this brief adds:**

- a **saleable** basis, with rejects and their return;
- a measured glass composition, with alumina and potash supplied by feldspar;
- a sulfur balance;
- gas for conditioning and annealing, which the screening activity does not list;
- sourced electricity by step in place of one assumed total;
- NOx, SOx, dust, HCl and HF.

The two carbonate results agree. That is a check on arithmetic, because both use the same stoichiometry and cullet share.

The same file also covers float, low-iron solar, tempered and tableware glass, soda-lime batch (float composition), purchased cullet, borosilicate glass, mineral wool and glass fibre at screening level.

### Other entries

| Place | Relation |
| --- | --- |
| [Glass ceramics, #757](757-glass-ceramics.md) | Lithium aluminosilicate cooktop panels, with a crystallisation step. **It can share the furnace block structure, not the recipe or the energy values.** Rolled soda-lime glass is not covered there |
| [Glass fibre, #987](987-glass-fibre.md) | Chopped E-glass strand, starting from its own low-alkali melt. **It keeps its own furnace, bushings, sizing and scrap.** No glass is passed between the two cases |
| [`soda-ash-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/soda-ash-1) and [`soda-ash-trona-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/soda-ash-trona-1) | Possible soda ash suppliers. The second makes dense ash; the grade needed is **OPEN** |
| [`asu-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/asu-1), [on-site oxygen, #1640](1640-oxygen-vpsa.md) | Oxygen for the oxy-fuel variant only |
| `coverage.yaml` | No glass product is listed |

Glass wool, optical fibre, fused silica and water glass are different products and stay outside this brief.

## Open points

1. A real flint batch with raw material assays, including iron, moisture and the alumina source.
2. Quality and price of flint cullet at 50%: colour impurities, organics, ceramics and metals.
3. Measured yield, split into hot and cold rejects, and glass lost from the site.
4. Recent metered gas and electricity by step for one plant. The melting value is about 20 years old.
5. Electric boost share for the chosen furnace.
6. Sulfur retained in the glass, returned with filter dust and released, for the same furnace.
7. Soda evaporation and batch dust.
8. Combustion air, flue gas and heat recovery balance.
9. Coating chemicals, mould lubricants, compressed air and water.
10. NOx control for a new plant, and the EU benchmark values now in force.
11. Melt viscosity as a function of temperature for the chosen composition, to set forming and annealing temperatures.

**Weakest assumption: 50% cullet in colourless glass.** It is 17 points above the 2005 flint mean and drives the raw materials and the carbonate CO₂.

**Next bounded deliverable:** a block flow diagram and stream table for one 300 t/d end-fired furnace. It should solve the cullet loop, the combustion balance and the regenerator heat balance, with 33% and 50% cullet as two cases. Points 1, 3 and 4 come first. Oxy-fuel and hybrid melting follow as variants.

## Source register

All sources were accessed on 2026-12-29. Facts are restated in our own form. No table, figure or text is copied.

1. B. M. Scalet et al., *Best Available Techniques (BAT) Reference Document for the Manufacture of Glass*, European Commission JRC, EUR 25786 EN, 2013, [JRC78091](https://publications.jrc.ec.europa.eu/repository/handle/JRC78091). © European Union; reuse allowed with acknowledgement, except third-party parts. Read in a [copy hosted by the Ukrainian environment ministry](https://mepr.gov.ua/wp-content/uploads/2023/05/GLS_Adopted_03_2012_0_ENG.pdf). Printed pages; the PDF page is 24 higher. Its container data come mainly from a 2005 survey by the producers' federation FEVE; single facts only.
2. W. Deng, E. Wakelin, E. Kilinc, P. A. Bingham, *A survey of commercial soda–lime–silica glass compositions*, International Journal of Applied Glass Science (2024), [doi:10.1111/ijag.16691](https://doi.org/10.1111/ijag.16691), [repository copy](https://shura.shu.ac.uk/34285/). Creative Commons Attribution licence. Table 3, samples F01–F08, bought in 2022–2023.
3. Glass Alliance Europe, [*Statistical Report 2025–2026*](https://www.wko.at/industrie/glasindustrie/statistical-report-glass-alliance-europe.pdf), June 2026, p. 6. No reuse licence found; single facts only. Flat glass is counted as melted, the other sectors as saleable.
4. Deutsche Umwelthilfe, [factsheet on the Ardagh NextGen furnace](https://www.duh.de/fileadmin/user_upload/download/Projektinformation/Mehrweg/reuse_conference_2025/REUSEconference2025_Steckbrief_Ardagh_final.pdf), 2025, one page. No reuse licence found; single facts only. It is an award notice, so its figures are company claims.
5. I. Papadogeorgos, K. M. Schure, [*Decarbonisation options for the Dutch container and tableware glass industry*](https://www.pbl.nl/en/publications/decarbonisation-options-for-the-dutch-container-and-tableware-glass-industry), PBL and ECN part of TNO, The Hague, 2019, publication 3720. Partial reproduction allowed with attribution (p. 2); only facts used. Pages 8–9 (sites), 14 (Figure 6), 17 (forming), 19 (plant energy), 47 (gas factor), 49 (Table C1).
6. United Kingdom, [Statutory Instrument 2023/850, Part 3](https://www.legislation.gov.uk/uksi/2023/850/part/3/made): benchmark for bottles and jars of colourless glass. Open Government Licence v3.0. Later amendments were not checked. The EU regulations could not be opened.

**Not used for values:** the [Ullmann](https://doi.org/10.1002/14356007.a12_365.pub3) and Kirk-Othmer articles (licensed, not opened; scope notes in the issue only), the life-cycle databases named in the issue (names only), and the British Glass page linked there, which by its title concerns workplace exposure (not opened).
