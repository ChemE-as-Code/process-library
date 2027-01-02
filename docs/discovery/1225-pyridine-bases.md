---
stage: design-brief/v1
issue: 1225
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: nitrogen-organics
family_note: ''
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
# Pyridine from acetaldehyde, formaldehyde and ammonia, with a picoline co-product

[Issue #1225](https://github.com/ChemE-as-Code/process-library/issues/1225) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**Recommendation: model one plant that makes refined pyridine from acetaldehyde, formalin and ammonia over a ZSM-5 catalyst in a fluidised bed, and sells the 3-methylpyridine (3-picoline) cut as a co-product.** That cut is what `niacin-1` buys today without a library supplier.

Per tonne of pyridine, from one weighed laboratory run (1) and the recoveries of a second patent (2):

- **Aldehydes: 2,267 kg of acetaldehyde and 1,473 kg of formaldehyde**, the latter as 37 wt% formalin.
- **Ammonia: 1,667 kg enters the reactor.** The make-up is 642 or 827 kg in the two recycle cases below.
- **Co-product: 487 kg of a 3-/4-picoline cut.** Its 4-picoline content was not measured.
- **Heavy bases and neutral oils: 816 kg.** Their use or disposal is the largest open question.
- **Closure of the run:** 95.5% by mass. Assigned products hold 67.9% of the carbon and 80.0% of the nitrogen. The rest is in the heavies, whose composition is **OPEN**, and in 354 kg/t of material that was not collected.

This is a proposed, unreviewed discovery brief, not a design. No process ID is reserved. Calculation maturity is *not assessed*, and deployment of the selected configuration is **unverified**.

Numbers in parentheses such as (1) point to the [source register](#source-register). **ASSUMED** marks our own choice, **OPEN** a gap, and *calculated* our own arithmetic. t is a metric tonne.

## Which substance

| | Pyridine | 2-Methylpyridine | 3-Methylpyridine | 4-Methylpyridine |
| --- | --- | --- | --- | --- |
| Other name | – | 2- or α-picoline | 3- or β-picoline | 4- or γ-picoline |
| CAS number | **110-86-1** | 109-06-8 | **108-99-6** | 108-89-4 |
| Molar mass, g/mol | 79.100 | 93.126 | 93.126 | 93.126 |
| Boiling point (3) | 115.2 °C | 129.4 °C | 144.1 °C | 145.3 °C |
| Role here | **Reference product** | Trace co-product | **Main co-product** | Impurity in the 3-picoline cut |

- **Pyridine is isolated by distillation.** It boils 14 K below 2-picoline and 29 K below 3-picoline.
- **3- and 4-picoline are not separable by ordinary distillation in practice**, because they boil 1.2 K apart (*our inference*). Their ratio is therefore set in the reactor. "Picoline cut" below means the two together.
- "Pyridine bases" is a collective name. It also covers dimethylpyridines (lutidines), trimethylpyridines (collidines) and 5-ethyl-2-methylpyridine (MEP, CAS 104-90-5). In this balance they are inside the heavies, if present.

## Reference case

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | **1 t of pyridine contained in refined pyridine at the plant gate** | Choice |
| Grade | At least 99.5 wt% pyridine, at most 0.2 wt% water | **ASSUMED**. A producer specification with open terms was not found |
| Co-product | 3-/4-picoline cut, dry | Purity **OPEN** |
| Capacity | 15 kt/a of pyridine at 8,000 h/a, or 1.88 t/h | **ASSUMED**. It gives 7.3 kt/a of picoline cut, slightly more than `niacin-1` needs |
| Reactor | 450 °C, ZSM-5 in a silica-alumina-clay matrix, weight ratio 35:65 | (1, col. 6, ll. 62–67; table, col. 7, ll. 25–50) |

UV-grade pyridine for solvent use is a different product. It needs an extra distillation as the water azeotrope (4, col. 3, ll. 40–43) and is not covered.

## Route comparison

| Route | Products | Demonstrated scale | Decision |
| --- | --- | --- | --- |
| **Acetaldehyde + formaldehyde + ammonia, gas phase** | Pyridine and 3-picoline, 2.07 to 1 by mass (1) | **Commercial as a route family**, see below. Capacity of a single plant: OPEN | **Selected** |
| Acetaldehyde + ammonia, gas phase | 2- and 4-picoline, little pyridine. One example gave a product with 16, 14 and 3 wt% of them (5, col. 10, ll. 1–5) | The same reactor type can run it. Scale OPEN | Rejected: not aimed at pyridine |
| Acrolein + propionaldehyde + ammonia | Mainly 3-picoline: **molar** yields of 60.6% 3-picoline and 6.2% pyridine on **both aldehydes fed**, counting two moles of aldehyde per mole of ring (6, col. 3, ll. 12–18; basis checked below) | Laboratory, 70 mm tube, 1.69 kg/h of 3-picoline. Industrial scale OPEN | Alternative if 3-picoline is the goal |
| 2-Methylpentane-1,5-diamine (MPDA) over an acid, then a palladium catalyst | 3-Picoline only: 99.1% of the condensate after 220 h, by gas chromatography (7, col. 6, Example 1c, ll. 37–58). This is a **composition, not a yield**. Whether it is mass, mole or peak area, and the yield on MPDA, are **OPEN** | Laboratory, grams of catalyst. Industrial scale OPEN | Alternative if 3-picoline is the goal |
| Recovery from coal tar | Pyridine in a mixture of homologues | One US producer with two sites is named in a 1992 report (8, p. 39). Tonnage OPEN | Rejected: supply is limited by coal, see below |

**Why the selected route:**

1. It is the only one aimed at pyridine that also supplies 3-picoline. The issue asks for both to be accounted for.
2. Its three feeds have library producers.
3. A complete weighed run exists (1).

**Coal tar cannot carry a dedicated plant.** The report gives 0.07–0.21 lb of pyridine bases per short ton of coal, 57% of it pyridine (8, p. 39). That is 20–60 g of pyridine per tonne of coal (*calculated*), so 1 t of pyridine needs the tar from about 17,000–50,000 t of coal. The report calls synthetic pyridine the more important source.

**The two 3-picoline routes, per tonne of 3-picoline:**

- **Acrolein:** 1,325 kg of acrolein and 686 kg of propionaldehyde, with 87 kg of pyridine as co-product (*calculated* from the hourly rates in (6), col. 2, ll. 60–68 and col. 3, ll. 12–17: 2,244 and 1,162 g in, 1,693 and 147 g out). `acrolein-1` exists. Propionaldehyde has only [a brief](835-propionaldehyde.md).
    - *Yield basis (calculated).* The feed is 40.03 mol/h of acrolein plus 20.01 mol/h of propionaldehyde, or 60.03 mol/h of aldehyde, enough for 30.02 mol/h of rings. The products are 18.18 mol/h of 3-picoline (60.6%) and 1.86 mol/h of pyridine (6.2%). Both printed yields are therefore molar, on the sum of the two aldehydes. On mass, the 3-picoline would be 49.7% of the aldehydes.
- **MPDA:** at least 1,248 kg, the stoichiometric minimum for C₆H₁₆N₂ → C₆H₇N + NH₃ + 3 H₂ (*calculated*). (7) used a commercial MPDA from DuPont (col. 6, l. 48). The library has no producer.

### Deployment evidence

- **Reactor type.** A 1993 patent from a pyridine producer says that the few commercial units then running all used fluidised beds. It describes a common layout of two beds, one for reaction and one for burning off coke, with catalyst moving between them (5, col. 1, ll. 47–52 and from l. 65).
- **Feeds.** The 1992 report describes synthesis from acetaldehyde, formaldehyde and ammonia over fluidised silica-alumina, followed by fractionation. It puts US capacity for pyridine and its derivatives at 27,216 t/a, and names two synthetic producers (8, p. 39).
- **A named plant.** An EPA order describes "Plant 27" in Indianapolis as making pyridine and picolines as primary products with formaldehyde as a reactant (9, para. 42). The company neither admitted nor denied the order's facts (para. 7). EPA reports that the site shut down in spring 2024 (10, PDF p. 8).
- **US volume of the substances, 2023** (11). These totals add imports to domestic manufacture, and the data do not state the route:

| | Million lb | kt | A site reporting manufacture |
| --- | ---: | ---: | --- |
| Pyridine | 10 to <50 | 4.5–23 | Vertellus, Indianapolis |
| 3-Picoline | 7 to <8.5 | 3.2–3.9 | Vertellus, Indianapolis |
| 2-Picoline | 1 to <8.5 | 0.5–3.9 | Vertellus, Indianapolis |
| 4-Picoline | 1 to <5 | 0.5–2.3 | Vertellus, Indianapolis |

**What is not shown:** no source read states that a plant used this ZSM-5 catalyst together with the recovery train drawn below. The configuration therefore stays unverified.

## Battery limits

```text
acetaldehyde ─┐
formalin ─────┼─> vaporiser ─> fluidised-bed reactor ─> condenser ─> ammonia stripper ─> solvent extraction ─> distillation
ammonia ──────┘      ^            │         ^            │                │                 │      ^               │
                     │        coked│         │regenerated │gas             │ammonia          │      └── solvent ────┤
                     │             v         │            v                │                 v                      ├─> pyridine
                     │           regenerator ┘        recycle, purge       │             wastewater                 ├─> 2-picoline cut
                     │             │                      │                │                                        ├─> 3-/4-picoline cut
                     │             v                      v                │                                        └─> heavy bases, oils
                     │         flue gas              thermal oxidiser      │
                     └───────────────── ammonia ──────────────────────────┘
```

| Inside the boundary | Outside the boundary |
| --- | --- |
| Feed storage and vaporisation | Production of acetaldehyde, formalin, ammonia and methanol |
| Reactor, regenerator, dust removal | Catalyst manufacture |
| Condensation, ammonia recovery, gas recycle and purge | Biological wastewater treatment |
| Extraction, solvent recovery, distillation | Conversion of the picoline cut to niacin |
| Thermal oxidiser for purge and vents | Upgrading of heavies to lutidines or collidines |

**Destination of every outlet stream:**

| Stream, kg per t of pyridine | Amount | Destination | Status |
| --- | ---: | --- | --- |
| Picoline cut | 487 | Product, sold | Purity OPEN |
| 2-Picoline | 3 | Leaves with a cut or with the heavies | OPEN |
| Heavy bases and neutral oils | 816 | Sale after fractionation, fuel, or incineration | **OPEN**. The Indianapolis site ran three boilers able to burn liquid hazardous waste (9, paras. 47–49), but the order does not say which wastes |
| Water | 4,023 | Wastewater, after ammonia and solvent are stripped | Amount measured; load OPEN |
| Unreacted aldehydes, as formaldehyde | 84 | With the wastewater or the recycle | OPEN |
| Pyridine and picolines not recovered | 19 | With the wastewater or the heavies | ASSUMED amount, OPEN place |
| Coke on catalyst | 105 | Burned in the regenerator. At most 385 kg of CO₂ if it is pure carbon and burns fully (**ASSUMED**) | NOₓ OPEN |
| Not collected | 354 | Probably gas and handling loss. Would go to the thermal oxidiser | Composition OPEN |
| Spent catalyst and fines | – | Disposal | OPEN |

### Recovery train

| Step | Evidence | Place |
| --- | --- | --- |
| Two-step cooling with circulated condensate | 50 °C, then 25 °C. Most ammonia stays in the gas and returns to the reactor | (2, col. 5, ll. 13–29) |
| Gas purge | 300 normal litres per hour burned, for 1,456 g/h of bases | (2, col. 5, ll. 25–27) |
| Ammonia stripping | At 85–95 °C, from 7.80 to 1.53 wt% NH₃ in the liquid | (12, col. 7, Example 1) |
| Extraction with benzene, countercurrent | 0.96–0.99 L of benzene per kg of condensate. Only traces of the bases stay in the water | (2, col. 5, ll. 30–34 and l. 61 to col. 6, l. 5) |
| Distillation | Benzene and water first, then pyridine at 115 °C and 3-picoline at 143 °C | (2, col. 5, ll. 35–42) |
| **Recovery** | **98.4% of the pyridine, 99.5% of the 3-picoline** | (2, col. 5, ll. 43–44) |

- **Why not plain distillation?** Pyridine and water form an azeotrope with 41.3 wt% water, boiling at 93.6 °C (4, col. 3, ll. 40–43).
- **A stripper is needed here although (2) avoids one.** The feed in (2) was dry acrolein, so its condensate was half bases. Here the formalin brings water, and the liquid has only 24% bases (*calculated*, without dissolved ammonia). More ammonia will dissolve.
- **The solvent is an open choice.** Benzene is the usual solvent (12, col. 1, ll. 60–62). It is a carcinogen under US rules (29 CFR 1910.1028). Ethyl acetate also works: nine batch extractions left less than 0.1% of bases in the water (12, col. 7, Example 2). However, only 1,246 g of the 1,813 g of ethyl acetate used was recovered (col. 8, Example 5).

## Material balance

### The reference run

(1) tested a conventional catalyst and one modified with phosphorus, each in a run with a full weighed balance. **The conventional catalyst is the reference.** The other serves as a check.

| In, g over 7 h | | Out, g over 7 h | |
| --- | ---: | --- | ---: |
| Acetaldehyde | 384.42 | Pyridine | 172.35 |
| Formaldehyde | 249.85 | 3- and 4-Picoline | 82.95 |
| Water | 391.66 | 2-Picoline | 0.51 |
| Methanol | 33.76 | Heavy bases and neutral oils | 138.35 |
| Ammonia | 282.66 | Water | 682.32 |
| | | Ammonia and alkyl amines | 173.86 |
| | | Unreacted aldehydes, as formaldehyde | 14.16 |
| | | *Collected, total* | *1,264.50* |
| | | Coke: 3.96% of 450 g of catalyst | 17.82 |
| | | **Not accounted for** | **60.03** |
| **Total** | **1,342.35** | **Total** | **1,342.35** |

All values are from (1, table in Example 4, cols. 7–8), except the coke mass, the residual and the totals with them, which are *calculated*. **The reading of the coke figure is confirmed:** (1,264.50 + 17.82)/1,342.35 = 95.53%, exactly the closure the patent prints.

**Reactions**, balanced by us:

- 2 C₂H₄O + CH₂O + NH₃ → C₅H₅N + 3 H₂O + H₂ (pyridine)
- 2 C₂H₄O + 2 CH₂O + NH₃ → C₆H₇N + 4 H₂O (3-picoline)

**Yield basis.** The patent prints 49.90% for pyridine and 20.37% for picoline. Both follow from two moles of acetaldehyde per mole of ring:

- acetaldehyde fed: 384.42/44.053 = 8.726 mol, enough for 4.363 mol of rings;
- pyridine: 172.35/79.100 = 2.179 mol, or **49.9%**;
- picoline: 82.95/93.126 = 0.891 mol, or **20.4%**.

The feed ratio was 0.95 mol of formaldehyde and 1.90 mol of ammonia per mol of acetaldehyde. Pyridine and picolines need only 3.97 of the 8.32 mol of formaldehyde. The rest is unreacted, in by-products, or lost.

### Element closure

| Reference run | Carbon, mol | Share | Nitrogen, mol | Share |
| --- | ---: | ---: | ---: | ---: |
| **In** | **26.83** | **100%** | **16.60** | **100%** |
| Pyridine | 10.89 | 40.6% | 2.18 | 13.1% |
| Picolines, all | 5.38 | 20.0% | 0.90 | 5.4% |
| Ammonia and amines, **counted as NH₃ (ASSUMED)** | 0 | 0% | 10.21 | 61.5% |
| Unreacted aldehydes, as formaldehyde | 0.47 | 1.8% | 0 | 0% |
| Coke, **as pure carbon (ASSUMED)** | 1.48 | 5.5% | 0 | 0% |
| ***Assigned*** | ***18.23*** | ***67.9%*** | ***13.28*** | ***80.0%*** |
| **OPEN: heavies and material not collected** | **8.60** | **32.1%** | **3.31** | **20.0%** |

**Can the heavies explain the gap?** As a test only, count all 138.35 g as collidine, C₈H₁₁N, 121.18 g/mol:

- **Carbon** would close at 102.0%. The heavies alone could hold all the missing carbon.
- **Nitrogen** would reach only 86.9%. The 2.17 mol still missing equal 37 g of ammonia. That fits inside the 60 g not collected, but nothing proves it was ammonia.

**Oxygen:** 39.84 mol enter. Water and unreacted aldehydes hold 38.35 mol, or 96.2%. The other 1.50 mol are OPEN.

### Per tonne of pyridine

The scale factor is 1,000/(172.35 × 0.984) = 5.8965 kg per g of the run. **Using the 98.4% and 99.5% recoveries of (2) here is ASSUMED**, because they were measured on acrolein product.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Acetaldehyde | 2,266.7 | **Pyridine, product** | **1,000.0** |
| Formaldehyde | 1,473.2 | **3-/4-Picoline cut, co-product** | **486.7** |
| Water in formalin | 2,309.4 | 2-Picoline | 3.0 |
| Methanol in formalin | 199.1 | Pyridine not recovered | 16.3 |
| *37 wt% formalin, total* | *3,981.7* | Picolines not recovered | 2.4 |
| Ammonia, into the reactor | 1,666.7 | Heavy bases and neutral oils | 815.8 |
| | | Ammonia and amines, to recovery | 1,025.2 |
| | | Water | 4,023.3 |
| | | Unreacted aldehydes, as formaldehyde | 83.5 |
| | | Coke | 105.1 |
| | | **OPEN: not accounted for** | **354.0** |
| **Total** | **7,915.2** | **Total** | **7,915.2** |

Single entries may differ from the totals by 0.2 kg through rounding. The columns balance only because the last line is a difference. The real closure is the 95.5% above.

**The second run gives nearly the same result.** The phosphorus catalyst needs 2,292 kg of acetaldehyde, 1,488 kg of formaldehyde and 1,684 kg of ammonia. It gives 484 kg of picoline cut, 824 kg of heavies and 91 kg of coke, with 384 kg not accounted for (*calculated* in the same way).

**Left out:** solvent make-up, regeneration air, catalyst make-up and effluent chemicals. All are **OPEN**. A conventional catalyst loses material by attrition: it scored 25 in the test where the modified one scored 10, and lower is better (1, col. 7, Example 3).

### Ammonia recycle

| Case | Ammonia returned | Make-up, kg/t | What it rests on |
| --- | ---: | ---: | --- |
| Full return | 1,025.2 | **642** | All "ammonia and amines" is reusable as ammonia (**ASSUMED**) |
| Single strip | 840.2 | **827** | 82.0% is returned, the share stripped in (12): 1 − (2,300 × 1.53%)/(2,500 × 7.80%). The use here is **ASSUMED** |

- These are two illustrations, not limits. The real make-up can lie outside them.
- **Pyridine and picolines bind only 309 kg/t.** Even in the first case, 333 kg/t goes to heavies, losses and unknowns.
- In the second case, 185 kg/t stays in the liquid and must be removed before discharge. Its destination is **OPEN**.
- How far amines build up in the recycle is **OPEN**.

### Heat

Gas-phase heats of formation from (3), in kJ/mol: acetaldehyde −165.37, formaldehyde −109.16, ammonia −45.56, water −241.82, pyridine 140.4, 3-picoline 106.4.

- **Pyridine:** 140.4 − 3 × 241.82 − (−2 × 165.37 − 109.16 − 45.56) = **−99.6 kJ/mol**.
- **3-Picoline:** 106.4 − 4 × 241.82 − (−2 × 165.37 − 2 × 109.16 − 45.56) = **−266.3 kJ/mol**.
- Together they release **2.7 GJ per tonne of pyridine**: 12.85 kmol × 99.6 + 5.28 kmol × 266.3. Heat from forming heavies is not included and is **OPEN**.
- **Burning the coke** releases about 3.4 GJ/t, taking it as pure carbon at 393.5 kJ/mol (**ASSUMED**).

Steam, power, cooling and fuel are **OPEN**. Vaporising the formalin water and stripping the solvent will be large loads.

## Co-products and allocation

[The system model](../system-model.md) sets the order of steps. No final allocation is claimed here.

| Step in the system model | Application here |
| --- | --- |
| 1. Subdivision | Possible only for the final columns. The reactor makes all bases together |
| 2. Physical relationship | None is clear for pyridine and picoline. If the regenerator exports steam, that steam is allocated by exergy |
| 3. WBCSD rule | **Applies to pyridine and the picoline cut.** Economic if the highest price per kg is more than 5 times the lowest, otherwise mass |
| 5. Sector rule | None identified |

- **Prices are OPEN**, so the choice between mass and economic is open too.
- For illustration, mass allocation over the two products would give 67.3% to pyridine and 32.7% to the picoline cut.
- **The heavies can change this result.** Sold as a product, their 816 kg would enter the comparison. As a waste they take no share, and their treatment is charged to the products.
- 2-Picoline is 0.2% of the product mass. It is below the 1% limit and does not enter the price test.
- Recycled ammonia is internal and is not a co-product.

## Library interfaces

Checked on `main` at `38587cfd5`. No process or brief produces pyridine or a picoline.

| Entry | What it offers or needs | Match |
| --- | --- | --- |
| `niacin-1` | **Buys 0.863 kg of 3-picoline per kg of its two products**, 856.2 kg/h or 6.85 kt/a at 8,000 h/a. It assumes pure 3-picoline and records the feed as a gap pointing to #1225 | **Quantity fits:** 15 kt/a of pyridine brings 7.30 kt/a of cut. **Grade does not yet:** see below |
| `acetaldehyde-1` | 99.9 wt%, 100 kt/a | Good. Needs 34.0 kt/a, or 34% of the plant |
| `formaldehyde-1` | Formalin with **50 wt%** formaldehyde and about 0.3 wt% methanol, 80 kt/a as formaldehyde | **Different strength.** Needs 22.1 kt/a as formaldehyde, or 28% of the plant |
| `ammonia-1` | At least 99.5 wt%, 1,500 t/d | Good. Make-up 9.6–12.4 kt/a |
| `acrolein-1` | 97.1 wt%, inhibited with hydroquinone, 60 kt/a | Not used. Needed only for the 3-picoline variant |

**Formalin.** The run used 37.0% formaldehyde, 5.0% methanol and 58.0% water (*calculated* from the feed). For the same formaldehyde, the library grade brings 845 kg/t less water and 190 kg/t less methanol.

- Less water would cut the evaporation and wastewater loads. Another patent fed 50% formalin at the same temperature over a different zeolite catalyst, and reported total yields of 83–90% (13, col. 12, ll. 26–46). That was also a laboratory run.
    - *Yield basis.* These are **molar yields on the acetaldehyde fed**, for pyridine, 2-picoline and 3-picoline together (13, col. 6, ll. 52–60). The feed was 1 mol of formaldehyde per mol of acetaldehyde.
    - We read them as counting **two moles of acetaldehyde per mole of ring**, as the patent does for earlier processes (13, col. 1, ll. 50–55). One mole per ring is impossible: at the 88.4% average, 23.9 mol of acetaldehyde would have to give 21.2 mol of rings, which need 42.3 mol (*calculated*).
    - On the same basis, the reference run gives 70.5% with 2-picoline included (*calculated*). The feed ratio and catalyst also differ, so the gain cannot be credited to the stronger formalin.
- Methanol may matter. An early patent claims better yields when it is fed (14, col. 1). Whether to add it from `methanol-1` is **OPEN**.

**The 3-picoline grade.** (1) reports 3- and 4-picoline as one number. Other patents show that the ratio of acetaldehyde to formaldehyde controls the split:

| Acetaldehyde per formaldehyde, mol | 3-Picoline in the cut | Source |
| ---: | --- | --- |
| 1.05 | **Not measured** | Reference run (1) |
| 1.5, with methanol | More than 95% | (14, col. 2, ll. 6–34) |
| 2.5 | 66%, with 34% 4-picoline | (15, col. 4, ll. 25–32) |

The trend suggests a cut rich in 3-picoline for the reference. These runs used other catalysts, so `niacin-1` should not link to this product before the split is known.

## Hazards

**No hazard study has been made.** The first table lists regulatory data only. The threshold quantities apply to the inventory held in a process, which is OPEN, so whether they apply here is OPEN too.

| Material | US workplace limit, 8 h (16) | Process safety threshold, lb (17) | Accident prevention threshold, lb (18) | Transport class (19) |
| --- | --- | ---: | ---: | --- |
| Pyridine | 5 ppm | Not found in list | Not found in list | 3, UN1282 |
| Picolines | Not found in table | Not found in list | Not found in list | 3, UN2313 |
| Acetaldehyde | 200 ppm | 2,500 | 10,000 | 3, UN1089 |
| Formaldehyde | 0.75 ppm; 2 ppm over 15 min | 1,000 | 15,000, solution | 8, UN2209, from 25% |
| Methanol, in the formalin | 200 ppm | Not found in list | Not found in list | 3, UN1230; also 6.1 in international traffic |
| Ammonia, anhydrous | 50 ppm | 10,000 | 10,000 | 2.2 in US domestic traffic, else 2.3 and 8; UN1005 |
| Benzene, if used | 1 ppm; 5 ppm over 15 min | Not found in list | Not found in list | 3, UN1114 |

- **"Not found in list" means only that the substance is not named there.** The process safety rule also covers flammable liquids with a flash point below 37.8 °C from 10,000 lb, with an exception for some atmospheric storage (17, paragraph (a)(1)(ii)). Pure acetaldehyde (−38 °C), benzene (−11 °C), methanol (11 °C) and pyridine (20 °C) are below that flash point (21). Those of the picolines and of the mixtures in the plant are **OPEN**.
- **Waste.** Discarded pyridine, 2-picoline and methanol are listed hazardous wastes, U196, U191 and U154 (20).

**Methanol** is in the formalin: 199 kg/t of pyridine, or 373 kg/h at the assumed capacity (*calculated*).

- **Fire:** it is a flammable liquid. Its vapour burns in air between 6.0 and 36 vol% (21).
- **Health:** it is taken up by inhalation, through the skin and by swallowing. It can damage the optic nerve and cause blindness. NIOSH recommends at most 200 ppm over a shift and 250 ppm short-term, with a skin warning, and lists 6,000 ppm as immediately dangerous (21).
- **Where it goes is OPEN.** The reference run reports no methanol among its products. Vents, wastewater and the recycle must be checked for it. Feeding extra methanol, as in (14), would add storage of the pure liquid.

**Process hazards a design must cover at least:**

| Hazard | Evidence | What it means here |
| --- | --- | --- |
| Flammable gas in the reactor next to air in the regenerator | After the 2018 explosion in a refinery catalytic cracker, the US Chemical Safety Board asked for an inert gas barrier between the hydrocarbon side and the air-filled regenerator during start-up, shutdown and standby (22, recommendation 1). Burning coke off a pyridine catalyst is strongly exothermic (5, col. 1, ll. 59–61) | Similar catalyst circulation, but a different process. Barrier, interlocks and heat removal are OPEN |
| Polymerisation and peroxides of acetaldehyde | It polymerises easily, and long contact with air can form explosive peroxides. Acids, bases, ammonia and amines are incompatible with it (21) | Keep air out of storage, and keep ammonia from flowing back into the feed. Control of mixing before the reactor is OPEN |
| Polymerisation of formaldehyde | Its solutions can polymerise to paraformaldehyde, which precipitates (16, 1910.1048, Appendix A) | Solids can block lines and the vaporiser (*our inference*). Storage temperature is OPEN |
| Ammonia release | Irritates the airways and can cause fluid in the lungs. 300 ppm is immediately dangerous. It burns in air between 15 and 28 vol% (21) | Applies to storage, the stripper and the recycle. Release size is OPEN |
| Odour | Pyridine has a nauseating, fish-like smell (21) | Vents, wastewater and product loading need containment. Emission rates, and data for the picolines, are OPEN |
| Benzene exposure, if it is the solvent | A potential occupational carcinogen, linked to leukaemia, that also depresses the bone marrow. It is absorbed through the skin too (21). A specific US workplace rule applies (16, 1910.1028) | A reason to test another solvent. Losses are OPEN |
| Nitrogen oxides in combustion gas | In oil firing, typically 20–90% of the nitrogen in the oil becomes nitrogen oxides (23, PDF p. 3) | The purge, vents and heavies contain nitrogen, and the coke may. The range is for oil, not for these streams, so emissions are OPEN |

## Data needed before a process folder can start

1. **Heavies:** composition, heating value and actual use. They hold up to a third of the carbon.
2. **3- to 4-picoline split** at the reference feed ratio, and the specification a niacin plant accepts.
3. **Off-gas:** amount and composition, to close the 4.5% mass gap.
4. **Solvent:** benzene or a substitute, with its loss and the pyridine left in the water.
5. **Ammonia loop:** real recovery, amine build-up and purge.
6. **Vapour-liquid and liquid-liquid data** for water, ammonia, pyridine, picolines and the solvent, with a property method checked against the azeotrope.
7. **Continuous operation.** The run was 7 h on one catalyst charge without regeneration. Yield, coke and catalyst loss with circulating catalyst are unknown.
8. **Utilities:** steam, power, cooling and fuel.
9. **Prices** of pyridine and the picoline cut, for the allocation rule.
10. **A producer specification** for refined pyridine, and a plant permit or environmental report with matched feeds and products.

**Next step:** settle points 1 and 2. If the heavies have no use, the plant's burden depends strongly on how they are burned.

## Source register

All sources were opened and read on 30 December 2026. Only facts are used, restated in our own form. Patent columns and lines were located from the page scans and can be off by a line or two.

| No. | Source | Used for |
| ---: | --- | --- |
| 1 | [US 5,994,550 A](https://patents.google.com/patent/US5994550A/en), *Pyridine/picoline production process*, 1999 | **Reference run.** Comparative Example 1, col. 6; Examples 3 and 4 with table, cols. 7–8 |
| 2 | [US 4,237,299 A](https://patents.google.com/patent/US4237299A/en), *Process for the recovery of pyridine and 3-methylpyridine*, 1980 | Condensation, benzene extraction and recoveries, Examples 1 and 2, cols. 5–6 |
| 3 | C. Bell and contributors, [`chemicals` 1.5.2](https://pypi.org/project/chemicals/1.5.2/), Python package, MIT licence | `Tb(CAS)` and `Hfg(CAS)` with default methods; atomic masses C 12.0107, H 1.00794, N 14.0067, O 15.9994 |
| 4 | [US 4,883,881 A](https://patents.google.com/patent/US4883881A/en), *Preparation of UV grade synthetic pyridine*, 1989 | Water azeotrope, UV grade, col. 3 |
| 5 | [US 5,218,122 A](https://patents.google.com/patent/US5218122A/en), *Pyridine base synthesis process and catalyst for same*, 1993 | Commercial use of fluidised beds and heat of coke burning, col. 1; acetaldehyde-only example, col. 10 |
| 6 | [US 4,163,854 A](https://patents.google.com/patent/US4163854A/en), on 3-methylpyridine from acrolein and propionaldehyde, 1979 | Example 1, cols. 2–3 |
| 7 | [US 5,719,045 A](https://patents.google.com/patent/US5719045A/en), *Process for preparing nicotinamide*, 1998 | MPDA route, Example 1c, col. 6 |
| 8 | US ATSDR, [*Toxicological Profile for Pyridine*](https://www.atsdr.cdc.gov/toxprofiles/tp52.pdf), September 1992 | Chapter 4, p. 39. The report itself cites older surveys |
| 9 | US EPA Region 5, [Consent Agreement and Final Order CAA-05-2024-0049](https://yosemite.epa.gov/OA/RHC/EPAAdmin.nsf/Filings/1F52C8A5A9BA442485258B9E0068910C/$File/CAA-06-2024-0049_CAFO_1500SouthTibbsLLCfkaVertellusIntegratedPyridinesLLC_IndianapolisIN_25PGS.pdf), 2024 | Paras. 7, 42 and 47–49 |
| 10 | US EPA, [*Community Involvement Plan, Reilly Tar and Chemical*](https://semspub.epa.gov/work/05/997265.pdf), October 2024 | Site shutdown, PDF p. 8 |
| 11 | US EPA, [2024 Chemical Data Reporting public data](https://www.epa.gov/chemical-data-reporting/access-cdr-data), [CSV archive](https://www.epa.gov/system/files/other-files/2026-04/2024-cdr-public-csv-data.zip) | Files "Nationally Aggregated Production Volumes" and "Manufacture-Import Information", by CAS number. 1 lb = 0.45359237 kg |
| 12 | [US 8,057,643 B2](https://patents.google.com/patent/US8057643B2/en), *Eco-friendly process for recovery of pyridine and/or its derivatives*, 2011 | Benzene practice, col. 1; ammonia stripping and ethyl acetate, Examples 1, 2 and 5, cols. 7–8 |
| 13 | [US 4,675,410 A](https://patents.google.com/patent/US4675410A/en), *Process for the production of pyridine or alkyl substituted pyridines*, 1987 | 50% formalin, Example 1, col. 12; yield basis, cols. 1 and 6 |
| 14 | [US 2,807,618 A](https://patents.google.com/patent/US2807618A/en), *Synthesis of pyridine and 3-picoline*, 1957 | Methanol, col. 1; picoline purity, Example I, col. 2 |
| 15 | [US 3,272,825 A](https://patents.google.com/patent/US3272825A/en), *Method of producing pyridine*, 1966 | 3-/4-picoline split, Example 1, col. 4 |
| 16 | [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000), Table Z-1; [1910.1028](https://www.ecfr.gov/current/title-29/section-1910.1028)(c); [1910.1048](https://www.ecfr.gov/current/title-29/section-1910.1048)(c) and Appendix A | Workplace limits; formaldehyde polymerisation |
| 17 | [29 CFR 1910.119](https://www.ecfr.gov/current/title-29/section-1910.119), Appendix A | Process safety thresholds |
| 18 | [40 CFR 68.130](https://www.ecfr.gov/current/title-40/section-68.130) | Accident prevention thresholds |
| 19 | [49 CFR 172.101](https://www.ecfr.gov/current/title-49/section-172.101), Hazardous Materials Table | Transport classes |
| 20 | [40 CFR 261.33](https://www.ecfr.gov/current/title-40/section-261.33) | Waste codes |
| 21 | US NIOSH, *Pocket Guide to Chemical Hazards*: [methanol](https://www.cdc.gov/niosh/npg/npgd0397.html), [acetaldehyde](https://www.cdc.gov/niosh/npg/npgd0001.html), [ammonia](https://www.cdc.gov/niosh/npg/npgd0028.html), [pyridine](https://www.cdc.gov/niosh/npg/npgd0541.html), [benzene](https://www.cdc.gov/niosh/npg/npgd0049.html) | Flash points (converted from °F), flammable ranges, health effects, incompatibilities, odour |
| 22 | US Chemical Safety Board, [Husky Energy Superior Refinery explosion and fire](https://www.csb.gov/husky-energy-superior-refinery-explosion-and-fire/), investigation page | Recommendation 2018-02-I-WI-1, on keeping hydrocarbon and regenerator air apart. The full report was not read |
| 23 | US EPA, [AP-42, section 1.3, *Fuel Oil Combustion*](https://www.epa.gov/sites/default/files/2020-09/documents/1.3_fuel_oil_combustion.pdf) | Conversion of fuel nitrogen to nitrogen oxides, PDF p. 3 |

The regulations (16–20) were read in the eCFR version of 1 December 2026. The patents were read as scans from Google's patent image store.

**Reuse.** No reuse licence is claimed for the sources, except the MIT licence of (3). Patent status was not checked.

**Not reached, so OPEN:**

- Air permits of the Indianapolis plant at the Indiana environmental agency. The site blocked automated access.
- A 2014 pre-feasibility report for a Jubilant site in India. The server's certificate could not be verified.

**Not used.** The encyclopedia chapters named in the issue were not opened. The issue comments' scope notes served as leads only.
