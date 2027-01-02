---
stage: design-brief/v1
issue: 1088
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
    document: 1088-metallocene-catalysts.md
    issue: 1088
    author: claude
  sha256: a0a61b56a3bcde2970d6ddcb78a173efae211c3d97e71c328cedb7e185a386a2
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: 'Product and Boundary: 1,000 kg of dry catalyst powder. Capacity is an assumed 333 t/a
          over 7,884 h/a, as 672 batches of 496 kg.'
      feeds:
        state: present
        evidence: 'Balance 1: per tonne 731.9 kg silica, 253.9 kg MAO as 30% toluene solution, 18.7 kg
          metallocene and 4.8 kg modifier. Balance 2 adds ligand, sodium hydride and zirconium tetrachloride.'
      product_grade_state:
        state: present
        evidence: 'Product: free-flowing supported powder under nitrogen with 0.40% Zr and 12.0% Al, based
          on bis(1-butyl-3-methylcyclopentadienyl)zirconium dichloride, for polyethylene.'
      route:
        state: present
        evidence: 'Routes: sodium hydride salt formation and reaction with ZrCl4 for the complex, then
          MAO and complex premixed in toluene and added to dry silica.'
      boundary:
        state: present
        evidence: 'Boundary: salt formation to packing under nitrogen, including silica dehydration and
          toluene recovery. Ligand, MAO, ZrCl4 and silica production, off-site waste treatment and polymerisation
          are outside.'
      assumptions:
        state: present
        evidence: Labels as assumed the capacity, 90% operating time, 22 kPa drying pressure, full conversion
          of the sodium salt, zero residual toluene and the 90 to 99% toluene recovery cases.
      comparison:
        state: present
        evidence: 'Checks: charges against assays, 3.94 against 4.0 kg/t Zr and 118 against 120 kg/t Al.
          Making the metallocene compares 75% yield by the chosen route with 45% by butyllithium.'
      target:
        state: present
        evidence: 'Priority recommendation: a concept entry for the supported catalyst started from Balance
          1, with the metallocene as one lumped step.'
    consistency:
      confirmed: true
      evidence: 'The eight items agree. Recomputed: 3,000.3 kg in against 2,990.9 kg out with the 9.3
        kg residual, metal assays, 592 kg/t of imported toluene and its surplus, 74.9% yield on zirconium,
        719 and 190 MJ/t, 333 t/a, batch interval and 98 t/a for lldpe-1. The DESIGN.md files of lldpe-1
        (300 kt/a, 2.9 kg/t, metallocene rejected), polyethylene-1 (0.26 kg/t) and triethylaluminium-1
        (aluminoxanes left out) match.'
    sources:
      confirmed: false
      evidence: 'Source 1 confirmed through its record page: 15,000 lb/a of zirconocene, 735,000 lb/a
        of supported system, the 18:1 MAO ratio, $1,800 of $2,915 per lb, 75,000 lb of polymer per lb
        and the plus or minus 50% range, and that it assumes a silylene-bridged zirconocene for propylene.
        Source 7 confirms the 2013 Yeosu start-up with MAO and no capacity; source 8 the toluene latent
        heat, liquid heat capacity and vapour-pressure table and ZrCl4''s reaction with water; source
        9 the CAS number. Unreachable: sources 2, 3, 4, 5, 6 (robots rule), 12 (rate limit) and 10 and
        11 (robots rule), which carry both balances, the metal assays, the yields and every hazard class.'
    open:
    - Both balances rest on patent examples that could not be read, so the reference batch charges, the
      0.40% zirconium and 12.0% aluminium assays, the 75% metallocene yield and the productivity figure
      are unverified; readable copies of those patents are needed before the catalyst balance is built
      on.
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - 'MAO supply: the brief advises doing #1432 first. MAO is a purchased feed outside this boundary,
      so the scope is defined without it.'
    - Toluene recovery, purity and an outlet for the surplus from the MAO solution.
    - Nitrogen and power per batch, real batch time, and metallocene yield and solvent use above laboratory
      scale.
---
# Supported metallocene catalyst for polyethylene

[Issue #1088](https://github.com/ChemE-as-Code/process-library/issues/1088) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Recommendation: model the supported catalyst powder, not the bare metallocene.** The reference grade is
bis(1-butyl-3-methylcyclopentadienyl)zirconium dichloride with methylaluminoxane (MAO) on silica, for
polyethylene. A patent describes a "commercial scale" batch of it, with every charge, the product
weight and the metal assays (2, 15:18–40).

- **One tonne of catalyst** takes about 732 kg of silica, 254 kg of MAO and only 19 kg of metallocene.
- **Toluene is the largest stream:** 1,991 kg are charged and evaporated per tonne.
- **The metallocene step is included.** It uses sodium hydride and zirconium tetrachloride, with a 75% yield
  in a laboratory example of the same compound (4).
- **Largest gaps:** toluene recovery, nitrogen use, the metallocene step at plant scale, and a source of MAO in the library.

This is a proposed, unreviewed discovery brief, not a design. Maturity is **not assessed** and no process ID
is reserved.

Numbers in parentheses point to the [sources](#sources); "15:18" means column 15, line 18 of a patent.
**ASSUMED** marks our own choice, **OPEN** a gap, and *calculated* a value from the [script](#calculation).
t is a metric tonne.

## Product

| Item | Reference case | Basis |
| --- | --- | --- |
| Functional unit | 1,000 kg of dry, free-flowing catalyst powder under nitrogen at the plant gate | Proposed |
| Metallocene | Bis(1-butyl-3-methylcyclopentadienyl)zirconium dichloride, C20H30Cl2Zr, CAS 151840-68-5 | Compound (2); CAS number (9) |
| Activator | MAO, repeat unit CH3AlO | (2) |
| Support | Silica, Davison grade 948, dehydrated at 600 °C | (2, 15:18–19) |
| Surface modifier | Kemamine AS-990, C18H37N(CH2CH2OH)2, against reactor fouling | (2, 8:24–26; 15:31–34) |
| Zirconium; aluminium | 0.40%; 12.0% of the catalyst mass | (2, 15:38–40) |
| Aluminium to zirconium | 101 mol/mol | *Calculated* from the assays |
| Residual toluene, particle size, activity limits | | **OPEN** |
| Ratio of the racemic to the meso form | | **OPEN**; (4) does not report it |

**Why not the isolated metallocene?** Three reasons:

- The powder is what a gas-phase polyethylene plant feeds: this batch went into a commercial reactor (2, 15:43–44).
- It is the only form for which we found a plant-size balance.
- Most of the mass is silica, MAO and toluene. A study of the bare complex would miss them.

The isolated complex stays visible as an internal product with its own balance, so it can become a second entry.

**This grade is not for isotactic polypropylene.** The report linked in the issue assumes a different,
silylene-bridged zirconocene for that (1, PDF p. 4). Treat it as a variant with its own ligand and yield.

## What the linked report supports

[Brockmeier's paper](https://digital.library.unt.edu/ark%3A/67531/metadc1312352/) of 26 May 1994 was opened and
read in full (1). **It contains estimates, not plant data.** The author gives about ±50% (1, PDF p. 4).

| It supports | It does not support |
| --- | --- |
| A sensible plant size: 15,000 lb/a of zirconocene in 735,000 lb/a of supported catalyst (1, PDF p. 10) | That such a plant existed. The capacity comes from a demand forecast (1, PDF p. 6) |
| The step sequence, the inert atmosphere and the need to recover solvent (1, PDF p. 10) | Reactions, yields or conditions. The early steps are lumped into a price for one "zirconium compound" (1, PDF pp. 9–10) |
| The role of MAO: $1,800 of the $2,915 per lb of contained zirconocene (1, PDF p. 11) | Present prices. These are 1994 dollars |
| Assumed recipe: 18 lb MAO and 30 lb silica per lb of zirconocene (1, PDF p. 6) | The recipe of a real catalyst. The batch used here has 13.6 and 39.2 (*calculated*) |

**One number to avoid:** it states about 2,000 lb of polymer per lb of supported solids (1, PDF pp. 10–11).
Its own basis of 75,000 lb per lb of zirconocene (1, PDF p. 4) gives 1,531 (75,000 / 49, *calculated*).

## Routes

### Making the metallocene

All routes start from a substituted cyclopentadiene, except where noted.

| Route | Evidence | Demonstrated scale | Decision |
| --- | --- | --- | --- |
| **A. Sodium hydride, then ZrCl4** (salt metathesis) | **Same compound.** Sodium salt 97% (4, 13:21–34); metallocene 75% on zirconium (4, 13:60 to 14:13) | 8.11 g; plant scale **OPEN** | **Selected** |
| B. Butyllithium, then ZrCl4 (salt metathesis) | Same ligand: lithium salt 82%, but 26% in a warmer run (4, 14:20–44). **Same compound:** 45% (12). Butyl-only analogue: 75% (5, 5:39–57) | 20.6 g (5); plant scale **OPEN** | Alternative |
| C. Sodium metal, then ZrCl4 (salt metathesis) | Butyl-only analogue made in one pot from cyclopentadiene: 76% (5, 4:28–53). With our ligand, sodium did not react in 23 h at 25 °C (4, 14:51–61) | 19.9 g (5); plant scale **OPEN** | Not selected |
| D. Amine elimination from Zr(NMe2)4 | A bridged bis(indenyl) complex: 73% as the amide, then 92% to the dichloride (6, 5:41 to 6:17) | 0.59 g (6); plant scale **OPEN** | Not selected |

**Why route A:**

- It has the higher of the two yields we found for **this** compound: 75% (4) against 45% by route B (12).
- It avoids butyllithium solution, which brings hexane with it. The sodium hydride brings mineral oil instead.
- Its by-products are common salt and hydrogen.
- Route D was developed to raise the racemic share of **bridged** complexes. Our complex has no bridge. The route also
  needs a zirconium amide, a second step to the chloride, and disposal of dimethylamine.

**Two limits.** Which route a producer uses is **OPEN**. The sodium result in route C is one test at 25 °C, while the
butyl-only analogue was metallated at 170 °C (5, 4:42–44), so it does not prove that sodium cannot work.

### Putting it on silica

| Route | Demonstrated scale | Decision |
| --- | --- | --- |
| **MAO and metallocene mixed in toluene, then added to dry silica** | 1,093 lb (496 kg) of catalyst, called commercial scale (2, 15:18–40) | **Selected** |
| Trimethylaluminium on hydrated silica, so that the activator forms in place; metallocene added after | 4.5 kg in a ten-gallon reactor (2, 16:19–37) | Variant. It avoids buying MAO, but its metal assays are not given |

### Is it made commercially?

- **The batch above** went into a commercial gas-phase reactor (2, 15:43–44; 3, 12:35–60). Both patents belong to Exxon and
  report the same numbers, so they count as **one** piece of evidence.
- **Albemarle** started a plant in Yeosu, South Korea, in 2013 for commercial quantities of metallocene catalysts and MAO,
  beside its production in Baton Rouge (7). It gives no capacity or route.
- **Annual capacity of any plant: OPEN.**

## Boundary

- **Inside:** sodium salt formation; reaction with ZrCl4; salt filtration; heptane crystallisation; silica
  dehydration; mixing with MAO; vacuum drying; toluene condensation and purification; vent treatment; packing under nitrogen.
- **Entering:** 3-butyl-1-methylcyclopentadiene, sodium hydride in oil, ZrCl4, MAO in toluene, silica, modifier,
  tetrahydrofuran (THF), heptane, toluene make-up, nitrogen, power, heat, cooling.
- **Leaving:** catalyst; salt cake; mother liquor with zirconium; surplus toluene; hydrogen; treated vent gas.
- **Outside:** making the ligand, MAO, ZrCl4 and silica; treating waste off site; **polymerisation**.

| Basis | Value | Status |
| --- | --- | --- |
| Capacity | 333 t/a of catalyst, holding 6.2 t/a of metallocene | **ASSUMED**: the report's 735,000 lb/a (1, PDF p. 10) |
| Operation | Batch, 7,884 h/a | **ASSUMED**: 90%, as in the report (1, PDF p. 7) |
| Batches | 672 a year of 496 kg, so one every 11.7 h | *Calculated*. Real batch time is **OPEN** |

## Balance 1: catalyst on silica

**Basis:** 1,000 kg of catalyst. Data: the commercial batch in pounds (2, 15:18–40), each value multiplied by
1,000 / 1,093. We use pounds because some conversions in the patents are wrong (see [below](#checks)).

| Charge | Batch, lb | Solids, kg/t | Toluene, kg/t |
| --- | ---: | ---: | ---: |
| Silica, dehydrated | 800 | 731.9 | |
| MAO solution, 30% | 925 | 253.9 | 592.4 |
| Metallocene solution, 20% (20.4 lb contained) | 100 | 18.7 | 72.8 |
| Modifier solution (5.3 lb contained) | 54.3 | 4.8 | 44.8 |
| Toluene: first charge 1,156, rinses 144 and 100 | 1,400 | | 1,280.9 |
| **Total** | **3,279.3** | **1,009.3** | **1,990.9** |

| Overall | kg/t |
| --- | ---: |
| **Total in** | **3,000.3** |
| Catalyst | 1,000.0 |
| Toluene evaporated, if none stays in the powder (**ASSUMED**) | 1,990.9 |
| **Total out** | **2,990.9** |
| **Residual** (0.9% of the solids) | **9.3** |

The residual is **OPEN**. Dust, material left in the vessel and rounding of the solution strengths could each explain it.
Toluene left in the powder would make it larger.

### Checks

| Check | From the charges | From the assay | Difference |
| --- | ---: | ---: | ---: |
| Zirconium, kg/t | 18.66 × 91.224 / 432.58 = 3.94 | 4.0 | 1.6% |
| Aluminium, kg/t, with MAO taken as CH3AlO | 253.9 × 26.982 / 58.015 = 118.1 | 120 | 1.6% |
| Aluminium to zirconium, mol/mol | 101.4 | 101.4 | 0% |

**The metals close.** The weights and the assays are separate statements in the patent, so this is a real check.

**Two unit errors in the patents:**

- One converts 1,156 lb of toluene to 462 kg (3, 12:39), the other to 525 kg (2, 15:21–22). The second is right.
- Both give the drying pressure as 3.2 psia and 70.6 kPa (2, 15:36–37; 3, 12:53). But 3.2 psia is 22 kPa. Toluene has a vapour
  pressure of about 38 kPa at the drying temperature of 79 °C (interpolated from 8, item 9.25), so it boils at 22 kPa but
  not at 70.6 kPa. We take **22 kPa** (**ASSUMED**).

### Toluene must be exported or returned

MAO arrives as a 30% solution, so **each tonne of catalyst brings 592 kg of new toluene into the plant.** If all other
toluene comes from the recycle, a surplus builds up:

| Recovery (**ASSUMED**) | Lost, kg/t | Surplus to remove, kg/t |
| --- | ---: | ---: |
| 90% | 199 | 393 |
| 95% | 100 | 493 |
| 99% | 20 | 573 |

Surplus = 592.4 − loss. Real recovery is **OPEN**. The model needs an outlet for this toluene, for example back to the
MAO supplier. It also needs drying, because water destroys MAO.

The report charges 32 lb of solvents and 80 lb of organic waste per lb of zirconocene (1, PDF p. 20, Table A-III). That is 1.6 kg
of waste per kg of catalyst (80 / 49). It does not say what the waste contains, so we do not use it to set the recovery.

## Balance 2: the metallocene

```text
2 C10H16 + 2 NaH  → 2 C10H15Na + 2 H2         in THF, reflux, 23 h
2 C10H15Na + ZrCl4 → C20H30Cl2Zr + 2 NaCl     in THF and toluene, 0–7 °C, then 25 °C, then reflux
```

**Basis:** Examples 3 and 4 of (4, 13:21 to 14:13), which end with 8.11 g of recrystallised product. **ASSUMED:** all of the
sodium salt reacts to metallocene and NaCl, and all product that is not isolated ends in liquors and solids.

| Stream | Laboratory, g | kg per kg of metallocene | kg per t of catalyst |
| --- | ---: | ---: | ---: |
| 3-Butyl-1-methylcyclopentadiene | 7.01 | 0.864 | 16.13 |
| Sodium hydride (60% of 2.06 g) | 1.236 | 0.152 | 2.84 |
| Mineral oil in the hydride | 0.824 | 0.102 | 1.90 |
| Zirconium tetrachloride | 5.83 | 0.719 | 13.42 |
| **Total in** | **14.90** | **1.837** | **34.29** |
| Metallocene, isolated | 8.11 | 1.000 | 18.66 |
| Metallocene not isolated | 2.71 | 0.334 | 6.23 |
| Sodium chloride | 2.92 | 0.360 | 6.73 |
| Hydrogen | 0.10 | 0.012 | 0.23 |
| Ligand and hydride left | 0.23 | 0.029 | 0.54 |
| Mineral oil | 0.82 | 0.102 | 1.90 |
| **Total out** | **14.90** | **1.837** | **34.29** |
| **Residual** | **0.0** | **0.0** | **0.0** |

**The zero residual is no evidence.** It follows from the assumptions. The measured values are the charges, the
salt solution (15.2 g at 3.29 mmol/g) and the product weight.

- **Excess:** almost none. Hydride to ligand is 1.00 mol/mol, and sodium salt to zirconium is 2.00.
- **Yield:** 18.75 mmol from 25.02 mmol of ZrCl4 is 74.9%; the patent states 75%.
- **Where the rest goes is OPEN.** One quarter of the zirconium, 1.3 kg per tonne of catalyst, is not in the product. The crude
  crystals weighed 11.25 g (4, 14:7), 104% of theory, so they still held something else. A second crystallisation from the liquor could raise the yield.
- **Mineral oil** must be washed out or removed with the heptane. Where it goes is **OPEN**.

| Solvent | Charged, kg per kg of metallocene | Recovered |
| --- | ---: | --- |
| THF | At least 0.90: the salt solution holds 7.3 g | **OPEN** |
| Toluene | 2.47: 20 g (4, 13:63) | **OPEN** |
| Heptane | 2.47: 20 g (4, 14:5), plus an unstated amount for recrystallisation | **OPEN** |

**THF is uncertain.** The patent charges 36 mL (4, 13:24), but its 15.2 g of filtered solution can hold only about 7.3 g of solvent.
It does not explain the difference.

These solvents are small beside the 1,991 kg of toluene. Even so, 1 kg of metallocene needs at least 5.8 kg of them.

## Utilities

| Item | Value | Status |
| --- | --- | --- |
| Heat to evaporate the toluene | 1,990.9 × 0.361 MJ/kg = **719 MJ/t** | *Calculated*; latent heat at the normal boiling point (8, item 9.12) |
| Heat to warm it from 25 to 79.4 °C | 1,990.9 × 1.758 kJ/(kg K) × 54.4 K = **190 MJ/t** | *Calculated*; 0.42 Btu/(lb °F), read from (8, item 9.21) at about 85–90 °F |
| Cooling to condense it | At least the 719 MJ/t | *Calculated*, for full condensation |
| Silica dehydration at 600 °C | Fuel, purge gas and water removed | **OPEN** |
| Nitrogen for blanketing, purging, drying and packing | | **OPEN**; the report gives a cost but no volume (1, PDF p. 20) |
| Vacuum, stirring, refrigeration, solvent distillation | | **OPEN** |

The two heat figures leave out the solids, the vessel and losses, so real use is higher. For a batch plant this small, **nitrogen
and solvent purification may matter more than reaction heat**. Measure them first.

## Library links

| Link | Fit today |
| --- | --- |
| **MAO** | **Missing.** [`triethylaluminium-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/triethylaluminium-1/DESIGN.md) makes triethylaluminium and leaves aluminoxanes out. MAO needs trimethylaluminium. Owner: [#1432](https://github.com/ChemE-as-Code/process-library/issues/1432) |
| **Ligand** | **Missing.** [Brief #942](942-cyclopentadiene-cyclopentene.md) keeps cyclopentadiene inside its plant and leaves the monomer and its dimer to #1321. Adding the methyl and butyl groups has no owner |
| **Sodium hydride** | [Brief #1032](1032-hydrides.md) treats the oil dispersion as a variant; no process yet |
| **Zirconium tetrachloride** | An intermediate in [brief #792](792-hafnium.md); zirconium compounds belong to #1270 |
| **Butyllithium** (route B only) | [Brief #1644](1644-organolithium-reagents.md), 15–20% in hexane |
| **Silica gel support** | No process or brief found |
| **Toluene; nitrogen** | `btx-1` or `toluene-disproportionation-1`; `asu-1`. Moisture and oxygen limits for this use are **OPEN** |

| Possible consumer | Catalyst today | Could it use this one? |
| --- | --- | --- |
| `lldpe-1`, gas phase, 300 kt/a | Ziegler-Natta, 2.9 kg/t | **Best match.** Its `DESIGN.md` rejects a metallocene for lack of an open consumption figure |
| `polyethylene-1`, slurry loop, 300 kt/a | Ziegler-Natta, 0.26 kg/t | Possible as a new grade. No data for this process found |
| `polypropylene-1`, bulk loops | Ziegler-Natta | **No.** It needs a bridged metallocene |
| Ethylene-propylene rubber, [#1118](https://github.com/ChemE-as-Code/process-library/issues/1118) | Not built | Different, usually unsupported system. Not assessed |

**A first consumption figure for `lldpe-1`:** a continuous gas-phase unit made 28 kg/h of polymer at 3,050 kg per kg of catalyst
(2, 16:53–54). That is 0.33 kg/t, or 98 t/a for 300 kt/a (*calculated*). It is only a guide: that catalyst had the same metallocene but was
made by the trimethylaluminium variant, and the unit was small.

The library's screening entry `ziegler-natta-catalyst` stands for titanium on a chloride support. **Do not use it for this product.**

## Safety and waste

**Not assessed.** This list is for a later hazard review.

| Material | Hazard | Source |
| --- | --- | --- |
| MAO in toluene | Treat as pyrophoric and water-reactive. US rules class such liquids as UN3394, division 4.2 with 4.3, packing group I. Whether this solution falls there is **OPEN** | (10) for the class |
| Finished catalyst | Holds 12% aluminium, mostly as MAO. Classification, including UN3393 for solids, is **OPEN** | (2); (10) |
| Sodium hydride | UN1427, division 4.3, packing group I. Releases hydrogen during the reaction too | (10) |
| Zirconium tetrachloride | Reacts vigorously with water to hydrogen chloride. UN2503, class 8 | (8b, item 5.1); (10) |
| Toluene | UN1294, class 3. US limit 200 ppm over 8 h | (10); (11, table Z-2) |
| Zirconium compounds | US limit 5 mg/m³ as Zr | (11, table Z-1) |
| Silica dust | Exposure during charging and packing is **OPEN** | |

**Scenarios to study first:** water or air entering a vessel with MAO; a hydrogen vent blocked during salt formation; loss of
nitrogen in the dryer; quenching of residues.

**Waste streams:** salt cake with metallocene and some hydride; mother liquor with zirconium, ligand and mineral oil; spent
filters; quenched MAO residues, which give methane and aluminium hydroxide; purge toluene. Amounts beyond the two balances
are **OPEN**.

## Open points

1. Toluene recovery, purity after recycling, and the outlet for the surplus.
2. Nitrogen and power per batch, and the real batch time.
3. Yield, solvent use and filtration of the metallocene step above laboratory scale.
4. The route, capacity and product limits of a named producer.
5. An MAO process: feeds, aluminium yield, and the free trimethylaluminium in the solution.
6. Productivity of this catalyst in a plant at steady state.
7. Water, fuel and purge gas of silica dehydration.

## Priority recommendation

**Keep P3. Do MAO under #1432 first.** MAO is a quarter of the catalyst mass and dominated the 1994 cost estimate, and the library cannot
supply it. After that:

1. A concept entry for the supported catalyst can start from Balance 1, which rests on a plant-size batch.
2. The metallocene section should stay a lumped step until open point 3 is answered. It carries under 2% of the mass.
3. A metallocene grade of `lldpe-1` is the natural first consumer.

## Calculation

```python
# uv run --with chemicals==1.5.2 python metallocene.py
from chemicals.elements import periodic_table as P
def M(**f): return sum(getattr(P, k).MW * n for k, n in f.items())
LIG, NAH, ZRCL4, MET = M(C=10, H=16), M(Na=1, H=1), M(Zr=1, Cl=4), M(C=20, H=30, Cl=2, Zr=1)
NACL, H2, MAO, SALT = M(Na=1, Cl=1), M(H=2), M(C=1, H=3, Al=1, O=1), M(C=10, H=15, Na=1)

# Balance 1: pounds from (2, 15:18-40), scaled to 1,000 kg of catalyst
f = 1000 / 1093
solids = {"silica": 800, "MAO": 925 * .30, "metallocene": 20.4, "modifier": 5.3}
toluene = {"MAO solution": 925 * .70, "metallocene solution": 100 - 20.4,
           "modifier solution": 54.3 - 5.3, "charge and rinses": 1156 + 144 + 100}
s, t = sum(solids.values()) * f, sum(toluene.values()) * f
for k, v in {**solids, **toluene}.items(): print(k, round(v * f, 1))
print("solids", s, "toluene", t, "in", s + t, "residual", s - 1000)
met, mao = solids["metallocene"] * f, solids["MAO"] * f
print("Zr", met * P.Zr.MW / MET, "Al", mao * P.Al.MW / MAO)
print("Al/Zr charged", mao / MAO / (met / MET), "assay", 120 / P.Al.MW / (4 / P.Zr.MW))
print("per kg metallocene: MAO", mao / met, "silica", 800 / 20.4)
for r in (.90, .95, .99): print("recovery", r, "loss", t * (1 - r), "surplus", 925 * .70 * f - t * (1 - r))

# Balance 2: grams from (4, 13:21 to 14:13)
p, na = 8.11, 15.2 * 3.29                       # product, g; sodium salt, mmol
made = na / 2 * MET / 1e3                       # ASSUMED: all salt reacts
feed = {"ligand": 7.01, "NaH": 2.06 * .6, "oil": 2.06 * .4, "ZrCl4": 5.83}
out = {"product": p, "not isolated": made - p, "NaCl": na * NACL / 1e3, "H2": na * H2 / 1e3,
       "ligand left": 7.01 - na * LIG / 1e3, "NaH left": 2.06 * .6 - na * NAH / 1e3,
       "oil": 2.06 * .4, "ZrCl4 left": 5.83 - na / 2 * ZRCL4 / 1e3}
for d in (feed, out):
    for k, v in d.items(): print(k, round(v, 3), round(v / p, 3), round(v / p * met, 2))
    print("total", sum(d.values()), sum(d.values()) / p, sum(d.values()) / p * met)
print("yield on Zr", p / MET / (5.83 / ZRCL4), "crude/theory", 11.25 / made)
print("Zr not in product, kg/t", met * P.Zr.MW / MET * (5.83 / ZRCL4 / (p / MET) - 1))
print("THF in salt solution, g", 15.2 - na * SALT / 1e3)

# Scale, heat, demand
lb = 0.45359237
cap, batch = 735000 * lb, 1093 * lb
print("t/a", cap / 1e3, "metallocene", cap * met / 1e6, "batches", cap / batch, "h", 7884 * batch / cap)
print("latent MJ/t", t * .361, "sensible", t * .42 * 4.1868 * (79.4 - 25) / 1e3)
print("toluene psat at 175 F, kPa", (5.018 * 6.083) ** .5 * 6.894757, "3.2 psia", 3.2 * 6.894757)
print("report: polymer per solids", 75000 / 49, "waste", 80 / 49)
print("lldpe-1: kg/t", 1000 / 3050, "t/a", 300e3 / 3050)
```

## Sources

Read on 2026-12-29. Facts are restated in our own form; no text, table or figure is copied. Atomic masses come from the
Python package `chemicals` 1.5.2 (C. Bell and contributors, MIT licence), `chemicals.elements.periodic_table`.

| No. | Source | Used for | Reuse terms |
| ---: | --- | --- | --- |
| 1 | N. F. Brockmeier, [Scoping Economics for the Commercial Manufacture of Metallocene Catalysts](https://digital.library.unt.edu/ark%3A/67531/metadc1312352/), MetCon '94, Argonne National Laboratory, 26 May 1994, ANL/ES/CP-82657. Also [OSTI 10149262](https://www.osti.gov/biblio/10149262). Cited by PDF page of the 24-page scan | Plant size, steps, 1994 estimates | Title page: author's copyright, with a licence for the US government only. No open licence; single facts only |
| 2 | [US 6,140,432](https://patentimages.storage.googleapis.com/pdfs/US6140432.pdf), Exxon Chemical Patents, 31 October 2000. Examples 21 and 22 | Reference batch, variant, productivity | US patent text † |
| 3 | [US 5,763,543](https://patentimages.storage.googleapis.com/pdfs/US5763543.pdf), Exxon Chemical Patents, 9 June 1998. Comparative Example 1 | Same batch, unit check | US patent text † |
| 4 | [US 6,046,346](https://patentimages.storage.googleapis.com/pdfs/US6046346.pdf), Honshu Chemical Industry, 4 April 2000. Examples 3 and 4, Comparative Examples 1 to 3 | Metallocene balance, choice of base | US patent text † |
| 5 | [US 5,336,795](https://patentimages.storage.googleapis.com/pdfs/US5336795.pdf), Witco GmbH, 9 August 1994. Examples 1 and 2 | Butyl-only analogue | US patent text † |
| 6 | [US 5,495,035](https://patentimages.storage.googleapis.com/pdfs/US5495035.pdf), University of Iowa Research Foundation, 27 February 1996 | Amine elimination | US patent text † |
| 7 | Albemarle, [press release on the Yeosu plant](https://www.prnewswire.com/news-releases/albemarle-starts-up-new-single-site-catalyst-commercial-plant-in-south-korea-218729601.html), 7 August 2013 | Commercial production | No open licence. Company's statement, facts only |
| 8 | US Coast Guard CHRIS data sheets, hosted by NOAA: [toluene](https://cameochemicals.noaa.gov/chris/TOL.pdf); (8b) [zirconium tetrachloride](https://cameochemicals.noaa.gov/chris/ZCT.pdf) | Toluene properties, reaction with water | US government work |
| 9 | Ereztech, [CAS Number 151840-68-5](https://ereztech.com/?p=8795), supplier page | CAS number only | No open licence; one fact |
| 10 | [49 CFR 172.101](https://www.ecfr.gov/current/title-49/section-172.101), Hazardous Materials Table, version of 1 December 2026 | Transport classes | US government work |
| 11 | [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000), tables Z-1 and Z-2, version of 1 December 2026 | Exposure limits | US government work |
| 12 | [CN 105315389 A](https://patents.google.com/patent/CN105315389A/en), bis(1-butyl-3-methyl)cyclopentadienyl metallocene catalysts, 10 February 2016. Zirconium example, read in machine translation without page numbers | Comparison yield of route B | No open licence established; one fact, not used in a calculation |

† The [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) say that patent text is typically not under copyright, apart
from marked exceptions. Whether a patent is still in force was not checked, nor was freedom to operate.

**Not read, no values used:** the Ullmann and Kirk-Othmer articles named in the issue. The summaries in the issue served only
as pointers.
