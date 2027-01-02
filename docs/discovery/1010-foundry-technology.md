---
stage: design-brief/v1
issue: 1010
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
    document: 1010-foundry-technology.md
    issue: 1010
    author: claude
  sha256: 349945c28fdbbbf571782ecda3d9f2d75b30d301a2e6e5ba287ae43fe3f4d141
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product table gives 1,000 kg of good castings as the functional unit and an ASSUMED
          25,000 t/a capacity at the size of US plant DC2; the next deliverable repeats that rate.
      feeds:
        state: present
        evidence: Boundary and Metal balance name alloy ingot 1,049.9 kg/t of the stated EN AC-46000 analysis,
          plus natural gas, electricity, release agent 8.26 L and water 935 L per tonne.
      product_grade_state:
        state: present
        evidence: 'Product: trimmed, uninspected-for-machining castings in EN AC-46000 with a measured
          melt analysis (8.227 Si, 2.825 Cu, 0.799 Fe, 0.895 Zn), as cast and trimmed before machining,
          heat treatment or coating.'
      route:
        state: present
        evidence: Routes table selects cold-chamber high-pressure die casting (59% of European aluminium
          castings, plants at 24,983 and 6,713 t/a) over low-pressure, gravity, sand and lost foam, because
          it has metal cores only and the best open yield and energy data.
      boundary:
        state: present
        evidence: 'Boundary table: start at ingot, gas, power, release agent and water; inside melting
          to remelting of returns and fume extraction; end at good castings after trimming and inspection;
          ingot making, die making and dross recovery outside.'
      assumptions:
        state: present
        evidence: Inputs table marks the 3% metal loss as ASSUMED to refer to the furnace charge, dross
          at 37.5% metal with the rest as oxide, all returns remelted on site, and 720 kWh/t of melting
          gas as the middle of 540-900.
      comparison:
        state: present
        evidence: Checks table sets the case's 62.0% good castings per liquid metal against the European
          median of 60.8% and DC1's 63.2%, and the 67% shot yield against 45-55% for structural parts.
      target:
        state: present
        evidence: '''Next bounded deliverable'': a block flow diagram and stream table for 25,000 t/a
          from cold ingot for one named casting, with the return loop solved and dross, spills and oxidation
          as separate streams.'
    consistency:
      confirmed: true
      evidence: 'Recomputed the whole loop: 1,081.1 trimmed, 1,613.6 shot, 1,663.5 charged, 613.6 returns,
        1,049.9 fresh ingot; dross 40.3 kg at 37.5% gives 15.1 metal, 25.2 oxide, 13.3 burnt Al and 11.9
        O, and 49.9 - 15.1 - 13.3 = 21.5 by difference, closing both sides at 1,061.8 kg. Also 62.0%,
        1.66 kg melted per kg sold, 1.7% loss in furnace dross, melting 720 x 1,635 = 1,177 kWh, holding
        28 x 36.2 kW over 24,983 t = 355, machines 525 x 1.081 = 568, 937 kWh/t molten, CO2 232 kg, dilution
        1:113, water 0.58 m3/t liquid, 13% spray to waste water, the Btu/lb factor 0.646, facility 2''s
        1,991 vs 2,133 kWh/t, the #841 feed 1,502 kg and all four sensitivity rows at a constant 57% furnace
        share. The element gap of 1.1 kg Si and 0.4 kg Cu is named in the brief and follows from burning
        pure aluminium.'
    sources:
      confirmed: false
      evidence: 'Confirmed: source 4 (DC1 and DC2 tonnages and energy, 68% and 67% yield, 7% and 7.5%
        rejects, 4.75% and 3% loss with no basis given, holding furnaces at 39.8 and 32.6 kW, 198% melted
        per sale); source 2 (four plants'' tonnage and energy, six tabulated machines giving 525 kWh/t,
        1.99 million kWh); source 6 (2.1 million wheels); source 7 (45-55% trimming yield, 875, 531 and
        121 kWh/t); source 8 (861 Btu/lb, 556 kWh/t); source 5 (20,000 t/a company claim). Unreachable:
        source 1 (robots.txt excludes the page); source 3 (the DOI gives only a catalogue page and robots.txt
        excludes the Czech copy). No mismatch in what was read. The brief itself leaves the Ullmann chapter
        and the USLCI entry unread.'
    open:
    - 'Two sources could not be read. Source 3 (EU foundry reference document: catalogue page only, copy
      excluded by robots.txt) carries the 59% route share, metal cores, the 540-900 kWh/t shaft-furnace
      range, the 40.3 kg dross at 35-40% metal, release agent, water, and the 60.8% median yield. Source
      1 (Metals 8, 348: excluded by robots.txt) carries the alloy limits and the melt analysis behind
      the feed and product. Needed: someone reads both at the cited pages and confirms the figures, source
      3 and source 1 first.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - A weighed split of the 3% metal loss into furnace dross, holding dross and spills, and one named
      casting with shot weight, cycle time and machine size (open points 1 and 2, which the brief itself
      puts before the diagram).
    - Metered energy for an ingot-fed foundry including compressed air, extraction and die heating, and
      release-agent composition with its carbon fate (LCI work).
    - Die steel, fluxes, degassing gas and lining per tonne, which need a die mass and shot weight.
---
# Foundry technology: aluminium die castings from alloy ingot

**Unreviewed discovery brief for [#1010](https://github.com/ChemE-as-Code/process-library/issues/1010) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Priority P3. No process ID is reserved. Calculation maturity and review: **not assessed**.

**Recommendation: model trimmed, unmachined castings in EN AC-46000 (AlSi9Cu3(Fe)), made from alloy ingot by cold-chamber high-pressure die casting.** This is the non-ferrous case of the foundry topic. The iron case, with its sand loop, is [Cast iron and cast steel, #896](896-cast-iron-and-cast-steel.md) and is not repeated here.

Numbers in brackets point to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated* marks our own arithmetic, and **OPEN** marks missing data. The functional unit is **1,000 kg of good castings**, and all amounts are per functional unit unless stated otherwise.

**Main results** (*calculated* for the reference case):

- **Alloy ingot: 1,050 kg.** Another 614 kg of runners and rejects goes round inside the foundry.
- **Metal leaving as loss: 50 kg**, of which only about 13 kg is shown to be oxidised. Much of the rest could be recovered elsewhere.
- **Melting gas: about 1,180 kWh. Holding and casting electricity: about 920 kWh.**
- **Whole-foundry energy is OPEN.** Four US plants report 2.4 to 19 MWh, and the lowest buys its metal already molten.

## Product

| Item | Reference case | Basis |
| --- | --- | --- |
| Alloy | EN AC-46000. Limits include 8.0–11.0% Si, 2.0–4.0% Cu, below 1.3% Fe and below 1.2% Zn | EN 1706 limits as quoted in [1, Table 1]; the standard was not read |
| Analysis for the balance | 8.227% Si, 2.825% Cu, 0.799% Fe, 0.895% Zn, 0.827% others, 86.427% Al | One measured melt [1, Table 1]; aluminium and the sum of others *calculated* |
| Feed | Pre-alloyed ingot of the same analysis, delivered cold | One audited die caster works this way [2, p. 47] |
| Capacity | 25,000 t/a | **ASSUMED**, at the size of US plant DC2 |
| Condition | As cast and trimmed, before machining | Our choice; both yield figures used below stop there |
| Geography | Generic European site | **ASSUMED** |

The issue links a trade-directory entry whose title describes a machinery supplier. It was not opened and supports no value here.

## Routes and demonstrated scale

US figures are converted from pounds or short tons and describe plants surveyed before 2005.

| Route | Share of European aluminium castings [3, p. 75] | Demonstrated scale, castings | Decision |
| --- | ---: | --- | --- |
| **High-pressure die casting** | 59% | 24,983 and 6,713 t/a, two US plants [4, Table 1]. 1,553 and 999 t/a, two smaller US plants [2, p. v]. A Chinese foundry claims 20,000 t/a of capacity [5] | **Selected** |
| Low-pressure die casting | 37%, together with gravity | A Czech wheel plant states a capacity of 2.1 million wheels [6]. Tonnage **OPEN** | Later variant, for wheels |
| Gravity die casting | See above | 1,263 t/a, one US plant that also uses green sand [2, p. v] | Later variant, with sand cores |
| Sand casting | 3% | Same US plant. Tonnage by sand alone **OPEN** | Not selected; the sand loop is in #896 |
| Lost foam | Within the 1% for others, by our reading | 15,328 t/a, one US plant [2, p. v] | Not selected |

**Why high-pressure die casting comes first:**

- it is the largest route;
- it has the best open data on yield, metered electricity, release agent and water;
- it uses metal cores only [3, p. 141], so there is no sand or binder to balance.

**The other routes solve a different problem.** High-pressure castings trap gas, and only about 1% of them are heat-treated [3, p. 152]. Parts that need full heat treatment or sand cores belong to the other routes. One French plant reports that 51% of its liquid metal becomes good castings by gravity casting and 66% by lost foam [3, p. 407].

## Boundary

| | Limit |
| --- | --- |
| Start | Alloy ingot, natural gas, electricity, release agent and water delivered to the foundry |
| Inside | Melting, transfer, holding, die spraying, casting, trimming, inspection, remelting of returns, fume extraction |
| End | Good castings after trimming and inspection, **before machining, heat treatment or coating** |
| Leaving | Dross, spilled metal, spray waste water, oil mist, furnace gas |
| Outside | Ingot making, scrap collection, die making, dross recovery, off-site water treatment |

**Molten delivery is a variant, and it matters.** Plants DC1 and DC2 buy most or all of their metal molten [4, p. 3]. Their meters then miss the first melting, so their energy cannot be compared directly with an ingot-fed foundry.

```text
alloy ingot 1,049.9 kg
       |
       v
 1 Shaft melting <--------------------------------------+
       |  -> dross 40.3 kg (with oxygen from the air)   |
       v                                                |
 2 Transfer and holding at the machine                  |
       |  -> spills, holding dross 21.5 kg              |
       v  1,613.6 kg shot into the dies                 |
 3 Die casting  <- release agent, water                 | returns
       |  -> oil mist, steam, waste water               | 613.6 kg
       v                                                |
 4 Trimming ------- runners, biscuits, flash 532.5 kg --+
       |                                                |
       v                                                |
 5 Inspection ----------------- rejects 81.1 kg --------+
       |
       v
 1,000 kg good castings
```

## Metal balance

### Inputs

| Quantity | Value | Status |
| --- | --- | --- |
| Casting yield: trimmed casting over shot weight | 67% | Plant DC2. DC1 reports 68% [4, Table 2] |
| Rejects before machining, of trimmed castings | 7.5% | Plant DC2. DC1 reports 7.0% [4, Table 2] |
| Metal loss, of all metal charged | 3% | Plant DC2, dross and floor spillage together [4, Table 2]. **ASSUMED** to refer to the furnace charge, because the source gives no basis |
| Furnace dross | 40.3 kg, with 35–40% aluminium metal | Estimate for shaft furnaces [3, p. 292]. We use 37.5% |
| Rest of the dross | Aluminium oxide | **ASSUMED** |
| Runners, flash and rejects | All remelted on site | **ASSUMED**. A US scheme sends undersize scrap to a smelter [2, p. 45] |

### Calculation

- Trimmed castings: 1,000 / (1 − 0.075) = **1,081.1 kg**.
- Shot metal: 1,081.1 / 0.67 = **1,613.6 kg**.
- Furnace charge: 1,613.6 / (1 − 0.03) = **1,663.5 kg**.
- Returns: 532.5 kg from trimming + 81.1 kg of rejects = **613.6 kg**.
- Fresh ingot: 1,663.5 − 613.6 = **1,049.9 kg**.

### Internal recycle

| Stream | kg | Share of the charge |
| --- | ---: | ---: |
| Runners, biscuits, overflows and flash | 532.5 | 32.0% |
| Rejected castings | 81.1 | 4.9% |
| **Returns to the furnace** | **613.6** | **36.9%** |

These streams never cross the boundary. They cost energy and melt loss, not alloy.

### Across the boundary

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Alloy ingot | 1,049.9 | Good castings | 1,000.0 |
| Oxygen from the air, held in the dross | 11.9 | Dross: metal | 15.1 |
| | | Dross: aluminium oxide | 25.2 |
| | | Spills, holding dross and unexplained loss | 21.5 |
| **Sum** | **1,061.8** | **Sum** | **1,061.8** |

**Residual: 0.0 kg, by construction.** The 21.5 kg is found by difference: a 49.9 kg loss, less 15.1 kg of metal in dross and 13.3 kg of aluminium burnt to oxide. The closure proves the arithmetic, not the loss.

**What the 49.9 kg net loss means:**

- **Burnt: 13.3 kg.** This aluminium is gone.
- **Metal in dross: 15.1 kg.** Part can be recovered. Dross is one of the feeds of the [#841](841-aluminium-alloys.md) recycler.
- **By difference: 21.5 kg.** The split between clean spills, oxide and measuring error is **OPEN**.

**By element.** All metal streams are given the ingot's analysis, so silicon and copper split like the alloy. The ingot brings 86.4 kg Si and 29.7 kg Cu; the castings hold 82.3 and 28.3 kg. Metal in dross and the 21.5 kg stream hold 3.0 kg Si and 1.0 kg Cu. The other 1.1 kg Si and 0.4 kg Cu show up as a gap, because the balance burns pure aluminium and yet removes it as alloy. Preferential loss of magnesium is **OPEN**.

### Checks

| Quantity | Reference | Other evidence | Result |
| --- | ---: | --- | --- |
| Good castings per liquid metal | 62.0% | Median 60.8% for European die-casting foundries [3, Table 2.92] | Close |
| The same | 62.0% | 63.2% for plant DC1 (*calculated* from [4, Table 2]) | Close |
| Metal loss | 3.0% | 1–3% burnt in shaft furnaces [3, Table 2.26]; 4.75% at plant DC1 [4, Table 2] | Inside |
| Loss explained by furnace dross | 1.7% | The same 1–3% | Inside; the rest must be spills or holding dross |
| Metal melted per kg sold | 1.66 | 1.98 in a model of DC2 (*calculated* from [4, p. 10]) | Lower. The model also covers machining and scrap sold |
| Shot yield after trimming | 67% | 45–55% in three studies of structural parts, quoted in [7, Table 2] | **Above** |

**The European median is weak evidence.** The plant values run from under 1% to 98% [3, Table 2.92, Figure 2.141], so some plants probably used another definition or unit.

### Sensitivity

| Case | Charge, kg | Ingot, kg | Melting gas, kWh |
| --- | ---: | ---: | ---: |
| **Reference: yield 67%, rejects 7.5%, loss 3%** | **1,663** | **1,050** | **1,177** |
| Yield 50%, as for thin structural parts | 2,229 | 1,067 | 1,578 |
| Yield 75% | 1,486 | 1,045 | 1,052 |
| Rejects 15% | 1,810 | 1,054 | 1,281 |
| Loss 4.75%, as at DC1 | 1,694 | 1,081 | 1,187 |

For the melting gas, furnace losses are kept at 57% of the total loss, as in the reference. **Yield drives energy; loss drives the ingot demand.**

## Energy

### Reference case

| Step | Basis | kWh per 1,000 kg of castings | Status |
| --- | --- | ---: | --- |
| Melting, natural gas | 720 kWh/t × 1,635 kg tapped | **1,177** | 720 is **ASSUMED**, the middle of 540–900 for shaft furnaces [3, Table 2.26] |
| Holding at the machines, electricity | 28 furnaces at 36.2 kW, all year, over 24,983 t | **355** | *Calculated* from [4, Tables 1, 2 and 4] |
| Die-casting machines, electricity | 525 kWh/t of trimmed castings, for 1,081 kg | **568** | *Calculated* from six metered machines [2, Exhibit 4.8] |
| Trim presses, spray air, fume extraction, die heating, lighting | | **OPEN** | |

- **Holding** uses the average of two metered furnaces, 39.8 and 32.6 kW, and **ASSUMES** that all 28 behave like them. The source says machine furnaces stay on around the clock [4, p. 7].
- **Machines** run from 420 to 686 kWh/t. We divide the summed average power by the summed net output. The kWh-per-pound column printed in the exhibit does not follow from its own power and output columns, so it is not used.
- **Direct CO₂ from the melting gas: about 230 kg** (*calculated* for pure methane at 0.197 kg/kWh, the factor derived in [#841](841-aluminium-alloys.md)). That the furnace range uses the lower heating value is **ASSUMED**.

### Checks

| Quantity | Reference | Other evidence |
| --- | ---: | --- |
| Melting, per tonne molten | 720 kWh | 875 kWh of gas in a Chinese industry survey, quoted in [7, Table 4]. 556 kWh for a US shaft furnace with idle time included [8, Table 21]. 340 kWh is the theoretical need [3, p. 101] |
| Melting and holding, per tonne molten | 937 kWh | EU performance level 600–2,000 kWh [3, Table 4.3] |
| Holding and casting electricity | 923 kWh | 652, 1,103 and 1,380 kWh at three foundries [3, Table 2.70]; what they include is not stated |
| Casting electricity, per tonne of trimmed castings | 525 kWh | 531 kWh in the survey quoted in [7, Table 4], which also covers holding and adds 121 kWh of gas |

### Whole foundries

| Plant | Metal bought | Electricity, kWh | Gas, kWh | Total, kWh |
| --- | --- | ---: | ---: | ---: |
| DC2, 24,983 t/a [4, Table 1] | Molten | 1,241 | 1,179 | 2,419 |
| DC1, 6,713 t/a [4, Table 1] | 90% molten | 1,455 | 17,598 | 19,053 |
| Facility 1, 1,553 t/a [2, p. v] | Molten | 3,955 | 10,855 | 14,810 |
| Facility 2, 999 t/a [2, p. v] | Ingot | 2,133 | 8,167 | 10,300 |

Values are *calculated* at 1 Btu/lb = 0.646 kWh/t. Totals can differ by 1 from rounding.

- **The spread is eightfold, so no average is given.** DC1 shares its meters with machining and assembly and had to estimate its share [4, p. 2–3].
- **Our 2,100 kWh is a partial sum, not a foundry total.** It agrees with DC2 only by chance: DC2 excludes the first melting, and we exclude the auxiliaries.
- **Facility 2 is inconsistent.** Its text gives 1.99 million kWh a year [2, p. 47], or 1,991 kWh/t (*calculated*), 7% below its summary table.

## Release agent, water and waste

**Reference: foundry B of the EU document,** the only one of three with inputs, waste water and air emissions together [3, Table 2.70]. The data date from about 2002.

| Flow, per 1,000 kg of good castings | Reference | Range over the three foundries | Status |
| --- | ---: | --- | --- |
| Release agent, as delivered | 8.26 L | 1.12–16 L | [3, Table 2.70] |
| Water | 935 L | 802–1,709 L | [3, Table 2.70] |
| Waste water | 122 L | Given for B only | [3, Table 2.70] |
| Water evaporated, carried off or otherwise lost | 813 L | | *Calculated* by difference; release agent left out |
| Organic vapour | 0.28 kg | 0.14–0.28 kg | [3, Table 2.70]; before or after cleaning not stated |
| Dust | 1.8 kg | 0.03–1.8 kg | [3, Table 2.70]; the same gap |
| Furnace dross | 40.3 kg | | [3, p. 292] |
| Spills and holding dross | 21.5 kg | | *Calculated* by difference |
| Fluxes, degassing gas, furnace lining, hydraulic fluid, plunger lubricant, die steel | | | **OPEN** |

- **Dilution is about 1:113** (*calculated*), inside the usual 1:50–1:200 [3, p. 238]. Foundry C would be at 1:1,526, so its water probably has other uses too.
- **Whether the 935 L includes closed-loop cooling make-up is OPEN.** The EU performance level for these foundries is 0.5–7 m³ per tonne of liquid metal [3, Table 4.15]. The reference is at 0.58 (*calculated*).
- **Up to 40% of the spray can reach the waste water** [3, p. 238]. Foundry B's share is 13% (*calculated*).
- **Untreated spray water is strong.** Foundry A reports 18,000 mg/L COD and 3,000 mg/L oil and grease. Foundry C reports 126 mg/L COD after distillation [3, Table 2.70]. B's own water quality is **OPEN**.
- **Savings are possible.** Spraying water and agent separately can cut the agent by about 25% and the water by about 15% [3, p. 395]. Dry electrostatic powder needs 0.3–0.5 g per kg of metal injected and makes no waste water [3, p. 142].
- **Dies last 150,000 shots or more** [3, p. 142]. Steel per tonne of castings needs a die mass and a shot weight, both **OPEN**.

**Hazards** (general practice, no source value, no risk assessment made):

- Water under molten aluminium can cause a steam explosion. Returns wet with spray must be dried; a shaft furnace does this as it preheats the charge [3, p. 102].
- Dross can release flammable gas when wet. See the hazard notes in [#841](841-aluminium-alloys.md).
- Machines work at up to about 700 bar [3, p. 141]. Hydraulic oil near molten metal is a fire risk.

## Library interfaces and overlaps

`coverage.yaml`, `processes/`, `docs/` and `lci/open/` were searched for aluminium, castings, foundry and dross.

| Place | Found | Relation |
| --- | --- | --- |
| `docs/discovery/` | [Aluminium alloys, #841](841-aluminium-alloys.md) | **The alloy supplier.** It ends at AlSi9Cu3 ingot, where this brief starts. At its 1.431 kg of scrap and dross per kg, our ingot needs 1,502 kg of feed (*calculated*). It is a brief, not a process |
| `lci/open/` | [`aluminium-secondary`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/metals-alloys.yaml) | Usable stand-in for the ingot. Tier 0 screening on assumed energy, with no alloying metals |
| `lci/open/` | `aluminium-semis-rolled`, `aluminium-extrusion` | Wrought products from primary ingot. No casting activity exists |
| `processes/` | [`aluminium-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/aluminium-1) | Unalloyed primary ingot. Not a direct feed; would supply a low-iron variant after alloying |
| `processes/` | [`silicon-metal-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/silicon-metal-1) | Alloying silicon, used upstream in #841 |
| `coverage.yaml` | `aluminium` (primary) | No entry for secondary aluminium or for castings |
| `lci/mappings.yaml` | `aluminium-recycling` decision | Covers end-of-life scrap, cut off without credit. Whether it applies to foundry dross must be decided |
| `docs/processes/` | [Brass mill, #1474](../processes/1474-brass-mill.md) | Leaves shaped castings to this issue. Copper alloys stay open |
| `docs/discovery/` | [Cast iron and cast steel, #896](896-cast-iron-and-cast-steel.md) | Iron case, with the sand and binder loop |

**No existing entry makes aluminium castings,** so nothing is duplicated.

## Open points

1. Basis of the 3% metal loss, and a weighed split into furnace dross, holding dross and spills.
2. One named casting with shot weight, cycle time and machine size. These set yield, machine power and die life.
3. Metered energy for an ingot-fed foundry, including compressed air, extraction and die heating.
4. Release agent composition, and where its carbon goes: mist, waste water or the casting.
5. Water use split into spray and cooling, with waste water quality for the same plant.
6. Fluxes, degassing gas, lining and die steel per tonne.
7. Magnesium loss and iron pick-up as returns go round.
8. A European plant with recent data. The plant figures used here are about 20 years old.
9. Tonnage of a low-pressure and a pure gravity foundry.

**Weakest number: the 3% loss,** because its basis is not stated and 43% of it is found by difference.

**Next bounded deliverable:** a block flow diagram and stream table for 25,000 t/a from cold ingot, for one named casting, with the return loop solved and dross, spills and oxidation as separate streams. Points 1 and 2 come first. It should take its ingot from the #841 case.

## Source register

All sources were accessed on 2026-12-29. Facts are restated in our own form. No table, figure or text is copied.

1. E. Gariboldi and co-authors, *High-Temperature Behavior of High-Pressure Diecast Alloys Based on the Al-Si-Cu System*, Metals 8 (2018) 348, [doi:10.3390/met8050348](https://doi.org/10.3390/met8050348). CC BY 4.0. Table 1, p. 3.
2. R. E. Eppich (Eppich Technologies) for the US Department of Energy, [*Energy Use in Selected Metalcasting Facilities*](https://www.energy.gov/sites/default/files/2013/11/f4/energyuseinselectedmetalcasting_5_28_04.pdf), May 2004. Printed p. v (Exhibit ii), 44–49. No licence statement checked; single facts only.
3. E. Aries, G. Chronopoulos, F. Schorcht, S. Roudier, *Best Available Techniques (BAT) Reference Document for the Smitheries and Foundries Industry*, European Commission JRC, EUR 40127, 2024, [doi:10.2760/4805267](https://doi.org/10.2760/4805267). © European Union; reuse under Decision 2011/833/EU, with acknowledgement. Read in the [copy of the Czech Ministry of Industry and Trade](https://mpo.gov.cz/assets/cz/prumysl/ippc-integrovana-prevence-a-omezovani-znecisteni/referencni-dokumenty-bref/2024/12/SF_BREF_2024-bref_compressed.pdf). Printed page numbers: 75 (Table 2.9), 101–102 (shaft furnace), 141–142 (die casting), 152 (heat treatment), 161 (Table 2.26), 237–238 (Table 2.70), 283 (Table 2.92), 288 (Figure 2.141), 292 (dross), 395 (separate spraying), 407 (lost foam), 653 (Table 4.3), 674 (Table 4.15).
4. J. Brevick, C. Mount-Campbell, C. Mobley (Ohio State University), [*Energy Consumption of Die Casting Operations*](https://www.osti.gov/servlets/purl/822409), final report to the US Department of Energy, DE-FC07-00ID13843, March 2004. Printed p. 2–4 (Tables 1 and 2), 7 (Table 4), 10 (plant model). No licence statement checked; single facts only.
5. Shanghai Metals Market, [Zonsen Power foundry news](https://news.metal.com/newscontent/103073941/Zonsen-Powers-New-Foundry-Achieves-Full-Operation-with-Annual-Capacity-of-20000-mt-of-Aluminum-Alloy-Castings), 5 December 2024. All rights reserved; one fact only. A company claim; the alloy is not given.
6. Ronal Group, [Pardubice site page](https://www.ronalgroup.com/en/location/ronal-cr-s-r-o-pardubice-tschechien/). All rights reserved; one fact only. A company claim.
7. B. Sebastian, R. Balzer, SAE International Journal of Sustainable Transportation, Energy, Environment, & Policy 7(1) (2026), article 13-07-01-0004, [copy on WorldAutoSteel](https://www.worldautosteel.org/wp-content/uploads/2026/07/LCI-of-HPDC-SAE-Journal-article-13-07-01-0004-Published-version.pdf). © World Steel Association; single facts only. Printed p. 5 (Table 2) and 7 (Table 4). It is a steel-industry study of very large castings. Its energy values come from Liu et al., Applied Energy 304 (2021), which was not read. **Used for checks only.**
8. J. F. Schifo, J. T. Radia (KERAMIDA Environmental), [*Theoretical/Best Practice Energy Use in Metalcasting Operations*](https://www.energy.gov/sites/default/files/2013/11/f4/doebestpractice_052804.pdf), for the US Department of Energy, 2004. Table 21, printed p. 39. No licence statement checked; single facts only.

**Not used for values:** the [Ullmann chapter](https://doi.org/10.1002/14356007.a12_035.pub2) named in the issue (licensed, not opened; scope notes in the issue only) and the USLCI entry *Aluminum casting* (name only, not opened).
