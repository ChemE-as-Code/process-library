---
stage: design-brief/v1
issue: 1069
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
  target: absent
acceptance:
  brief:
    document: 1069-lithium-compounds.md
    issue: 1069
    author: claude
  sha256: 58dd945739359ae493b846115d8525feab12f100f2f624eb54a7f9ff4556db88
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Choice of product sets 1 t of dry LiOH·H2O at the plant gate. Design capacity is left
          open (point 9), but the unit basis is complete.
      feeds:
        state: present
        evidence: The plant record gives 1,023.7 kg lithium carbonate, 1,568 kg lime, 6.45 m³ water and
          87.1 kg sulfuric acid per tonne.
      product_grade_state:
        state: present
        evidence: Choice of product selects solid battery-grade monohydrate with at least 56.5 wt% LiOH.
          Sodium, calcium and magnetic particle limits are open.
      route:
        state: present
        evidence: Selection takes causticising of lithium carbonate with lime, followed by evaporation,
          crystallisation and drying.
      boundary:
        state: present
        evidence: Process boundary runs from solid carbonate and lime to dry monohydrate, washed mud and
          a liquor purge. Brine, ore, carbonate and lime production are out.
      assumptions:
        state: present
        evidence: Mass balance assumes pure CaO lime, 95% carbonate conversion, mud at 30 wt% water and
          a purge at 10 wt% LiOH.
      comparison:
        state: present
        evidence: 'Cross-check sets the Chilean plant record beside a published inventory: 1.40 against
          1.39 MWh, 30.3 against 24.0 GJ and 1,024 against 1,050 kg carbonate per tonne.'
      target:
        state: absent
        evidence: Open points lists ten gaps, and the priority section says four must close before a flowsheet
          is called balanced. No next output is assigned.
    consistency:
      confirmed: true
      evidence: Recomputed the stoichiometry, plant ratios, mud, purge and water lines, 19.4 t evaporation,
        43.7 GJ duty, cell power and fuel CO2; all agree. The 96.9% hydrate and 0.28981 lithium factor
        match hydrated-lime-1 and the open inventory entry.
    sources:
      confirmed: false
      evidence: '[Q] confirms 40,000 t/a of hydroxide in Chile, the start at the end of 2005, the 20,000
        t/a Chinese plant and Kwinana at 50,000 t/a in ramp-up; [S] the seven process steps and the 8,000
        t module; [C] Tables 2C and 3B exactly as quoted; [W] the 54.8-56.5% market range, min 56.5% measured
        and the 500 and 100 t/y phases below nameplate; [A], [V], [G] and [U] the plant statuses and the
        88% battery share. Unreachable: [N] (robots rule), which carries the whole plant record (28,700
        t, 86% yield, lime, water, acid, 30 GWh, 615,000 MMBtu), [L] (robots rule) for 4.5 V and 75%,
        [M], [F], [B], [K] (403 or rate limit) for the conversion equilibrium and liquor strength, and
        [I] and [T].'
    open:
    - 'The brief does not show that the selected single crystallisation reaches its battery grade: recrystallisation
      is an open question (point 6) and the grade of the Chilean product is not stated. Needed: evidence
      for the grade, or a decision to add a purification step or take a technical grade.'
    - Every figure of the reference plant record - output, 86% lithium yield, lime, water, sulfuric acid,
      electricity and fuel - comes from one filing that could not be read, and the 2024 report that was
      read gives a different capacity and lime tonnage; a readable copy, or a second source for the reagent
      and energy ratios, is needed before the balance rests on them.
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Form and purity of the plant's lime, and the cause of its 1.5 to 2 times excess.
    - Lithium split between mud and purge, and the outlet for 3.9 m³ of water.
    - Design capacity, reactor conditions and evaporator effects.
---
# Lithium hydroxide monohydrate from lithium carbonate and lime

**Unreviewed discovery brief for [#1069](https://github.com/ChemE-as-Code/process-library/issues/1069) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Proposed only. No process ID is reserved and no maturity is claimed. Letters in brackets point to the [source register](#source-register). *Calculated* marks our own arithmetic, ASSUMED an estimate and **OPEN** a missing value.

## Choice of product

"Lithium and lithium compounds" is a family. Three members already have a brief:

| Member | Where it is covered |
| --- | --- |
| Technical lithium carbonate from brine | [Lithium recovery](794-lithium-recovery.md), which leaves the hydroxide operation out |
| Lithium metal from lithium chloride | [Lithium metal](1643-lithium-metal.md) |
| Butyllithium and related reagents | [Organolithium reagents](1644-organolithium-reagents.md) |

Select **solid lithium hydroxide monohydrate (LiOH·H₂O), battery grade**. It is sold in its own right, has no brief, and goes into nickel-rich battery cathodes and lubricating greases [M, p. 23575]. Lithium chloride, bromide and other salts made from the carbonate and an acid stay outside this brief.

**Functional unit: 1 t of dry LiOH·H₂O at the plant gate, packaging excluded.** The product is counted as the *monohydrate*, not as anhydrous LiOH. One tonne holds 570.7 kg LiOH and 165.4 kg Li (*calculated*). The balance treats it as pure (ASSUMED).

**Assay.** A 2019 survey of published product lists gives 54.8–56.5 wt% LiOH across market specifications, with at most 0.035–0.35 wt% CO₂, depending on the supplier. The Shawinigan demonstration plant measured at least 56.5% LiOH [W, Table 1.4, p. 19]. Pure monohydrate is 57.07% (*calculated*). Use **at least 56.5 wt% LiOH** as the proposed grade. A present-day producer specification with sodium, calcium and magnetic-particle limits is **OPEN**.

## Routes and demonstrated scale

| Route | Named plant and scale | Status found | Class |
| --- | --- | --- | --- |
| **Carbonate and lime** (causticising) | Lithium Chemical Plant near Antofagasta, Chile: 40,000 t/a capacity [N, §14.1.2.2, p. 148], **28,700 t made in 2025** [N, Table 14-4, p. 149] | Operating since the end of 2005 [Q, PDF p. 63]. A 60,000 t/a module was planned for mid-2026 [N, p. 148]. Its start is **OPEN** | Commercial |
| Spodumene to lithium sulfate, then caustic soda | Kwinana, Western Australia: 50,000 t/a design [Q, PDF p. 65] | First product July 2025, still ramping up in the report for 2025 [Q, PDF p. 103] | Commercial, ramp-up |
| Same feed type, Kemerton, Western Australia | Nameplate and reagent route not confirmed, **OPEN** | Last train idled in February 2026 [A] | Commercial scale, idle |
| Membrane electrolysis of lithium sulfate | Shawinigan Phase 1, Canada: 500 t/a from recycled sulfate, 100 t/a from spodumene [W, p. 16] | Over 100 t made in total by May 2019, run below nameplate [W, pp. 17 and 19]. Later status **OPEN** | Demonstration |
| Membrane electrolysis of lithium chloride | Höchst, Germany: optimisation plant, capacity **OPEN** | Running since November 2024, makes sample quantities [V] | Pilot |
| Electrochemical refining, feed not stated | Delta, Canada: 1,000 t/a "of lithium", product basis **OPEN** | Opened April 2026 [G]. Output so far **OPEN** | First commercial unit |

A producer can also make the hydroxide from lithium sulfate by way of the carbonate. The Chilean company describes this for its 20,000 t/a plant in China [Q, PDF p. 63].

### What each route needs

| Per t LiOH·H₂O | Carbonate and lime | Sulfate and caustic soda | Electrolysis of chloride |
| --- | --- | --- | --- |
| Lithium feed | 1,024 kg Li₂CO₃ at 86% yield (*calculated* below) | 6.42 t spodumene concentrate [C, Table 3B] | LiCl brine, amount **OPEN** |
| Main reagent | 1,568 kg lime (*calculated* below) | 1.18 t NaOH and 1.52 t H₂SO₄ [C, Table 3B]. Reaction minimum for NaOH 953 kg (*calculated*) | None in the net reaction |
| Electricity | 1.40 MWh (*calculated* below) | 3.50 MWh [C, Table 3B] | 3.83 MWh DC for the cells alone (*calculated* below) |
| Heat | 30.3 GJ fuel (*calculated* below) | 71.3 GJ, including the ore kiln [C, Table 3B] | Evaporation duty **OPEN** |
| Co-product or residue | Lime mud | 1,692 kg Na₂SO₄ (*calculated* from the reaction) and leached ore residue | 845 kg Cl₂ and 24 kg H₂ (*calculated* from the reaction) |

The columns **do not start at the same gate**: the first buys refined carbonate, the second buys ore concentrate. They cannot be ranked against each other without the burden of the carbonate.

The cell figure uses 4.5 V and 75% current efficiency, which a 146-hour laboratory test on a 150 cm² cell suggested for a commercial unit [L, pp. 97–98]: 10⁶ / 41.964 mol × 96,485 C/mol × 4.5 V / 0.75 / 3.6×10⁶ J/kWh = 3,832 kWh. A patent application gives 3–3.5 V without a current efficiency [F, ¶0100].

### Selection

**Take carbonate and lime.** It is the only route here with a named plant that publishes its output, lithium yield, lime, water and energy. It also connects to a feed the library already has a brief for. Keep the sulfate route as the main alternative, because it avoids isolating carbonate. The electrochemical route lacks a plant record.

## Reactions

1. CaO + H₂O → Ca(OH)₂
2. Li₂CO₃ + Ca(OH)₂ → 2 LiOH + CaCO₃
3. LiOH + H₂O → LiOH·H₂O

Overall: **Li₂CO₃ + CaO + 3 H₂O → 2 LiOH·H₂O + CaCO₃**. For 1 t of product this takes 880.4 kg Li₂CO₃, 668.2 kg CaO and 644.0 kg H₂O and gives 1,192.5 kg CaCO₃ (*calculated*). In against out: 2,192.6 and 2,192.5 kg, equal within rounding.

The alternatives are Li₂SO₄ + 2 NaOH → 2 LiOH + Na₂SO₄ and 2 LiCl + 2 H₂O → 2 LiOH + Cl₂ + H₂.

## Process boundary and steps

**In:** solid Li₂CO₃, lime, water, a little sulfuric acid, electricity and fuel. **Out:** dry monohydrate, washed lime mud, a liquor purge, water vapour and flue gas. Brine, ore, carbonate and lime production are outside.

**Documented feed.** Technical carbonate holds at least about 99% Li₂CO₃, with up to 0.05% Ca and 0.4% sulfate [B, col. 2, lines 33–35]. The Chilean plant uses carbonate from the plant next door [Q, PDF p. 63]. Which grade it sends across is **OPEN**.

| Step | What happens | Conditions |
| --- | --- | --- |
| 1. Slaking and slurrying | Lime is mixed with water. Carbonate is slurried in water [S, §14.1.2.2, p. 145] | Lime grade and solids content **OPEN** |
| 2. Causticising | Carbonate and slaked lime react in a battery of stirred tanks [S, p. 145] | Plant temperature and residence time **OPEN**. In the laboratory, 2 h at 30 °C comes close to the plateau [M, p. 23577] |
| 3. Clarifying and filtering | The clear liquor is polished to remove CaCO₃ [S, p. 145] | Liquor about 3 wt% LiOH [F, ¶0003], or 2–4 wt% [K, col. 4, lines 62–65] |
| 4. Mud washing | The mud is washed in countercurrent, dewatered and discarded [S, p. 145] | Wash ratio and lithium left in the mud **OPEN** |
| 5. Evaporation and crystallisation | A multiple-effect evaporator crystallises the monohydrate [S, p. 145] | Number of effects and pressures **OPEN** |
| 6. Centrifuging | Removes liquor carrying chloride and sulfate [S, p. 146] | Purge rate **OPEN** |
| 7. Drying and cooling | Vibrating fluidised bed in closed equipment [S, pp. 145–146] | Temperature **OPEN** |

**Dilute liquor sets the energy use.** The reaction stops at an equilibrium. At 30 °C and after 2 h the liquor levels off at 1.48 mol/L, about 3.4 wt% LiOH, however much solid is added [M, p. 23578]. With 10 g/L lithium in the slurry, conversion is 88% after 2 h and 96% after two weeks. With 30 g/L it falls to 35% after 2 h [M, p. 23578]. Nearly all the water must therefore be evaporated.

## Plant record used

All figures are for the hydroxide unit of the Chilean plant.

| Item | Plant total | Production | Per t product (*calculated*) |
| --- | ---: | ---: | ---: |
| Lime | 45,000 t, 2025 [N, p. 154] | 28,700 t [N, p. 149] | **1,568 kg** |
| Water | 185,000 m³, 2025 [N, p. 154] | 28,700 t | **6.45 m³** |
| Sulfuric acid | 2,500 t, 2025 [N, p. 154] | 28,700 t | **87.1 kg** |
| Electricity | 30 GWh, reference year 2024 [N, Table 14-8, p. 152] | 21,400 t [N, p. 149] | **1.40 MWh** |
| Fuel, all types | 615,000 MMBtu, reference year 2024 [N, p. 152] | 21,400 t | **30.3 GJ** |
| Lithium yield | 86%, last year [N, p. 149] | – | **1,023.7 kg Li₂CO₃** |

- Carbonate: 880.4 / 0.86 = 1,023.7 kg. Fuel: 615,000 × 1.05506 GJ / 21,400 = 30.3 GJ.
- The plant calls its reagent and energy totals approximate. That "lithium hydroxide" output means monohydrate is ASSUMED. If it meant anhydrous LiOH, every figure except the yield would fall by 43%.
- The reagent table carries the caption "Table 14-11" in the text and 14-12 in the report's table list.

**Cross-check.** A published inventory for hydroxide made from Atacama carbonate gives, per tonne, 1.05 t Li₂CO₃, 1.15 t lime, 1.39 MWh, 24.0 GJ and 0.5 m³ water [C, Table 2C]. It is based on producer data, so it may describe the same plant and is not independent.

- Electricity agrees, and carbonate is within 3%. Its yield is 880.4 / 1,050 = 83.8%.
- Lime is 27% lower and heat 21% lower than in the plant record.
- **Its water cannot be complete if the lime is CaO.** The reaction alone binds 644 kg, more than the 500 kg stated. If the lime is already Ca(OH)₂, the reaction binds 429 kg, which fits but leaves almost nothing for wet mud and purge.

## Mass balance per tonne of product

Inputs come from the plant record. The split of the outputs rests on these ASSUMED values:

- Lime counts as pure CaO. Carbonate is pure.
- 95% of the carbonate reacts. This is the usual maximum quoted for industry [M, pp. 23575–23576]. The rest leaves with the mud.
- The mud leaves with 30 wt% water and no dissolved lithium.
- All other lithium losses leave in a purge at 10 wt% LiOH.
- Crystals enter the dryer with 5 wt% water.
- Sulfuric acid is followed by mass only. Its use and its sulfate are **OPEN**.

| kg per t LiOH·H₂O | In | Out |
| --- | ---: | ---: |
| Lithium carbonate | 1,023.7 | |
| Lime, as CaO | 1,567.9 | |
| Water | 6,446.0 | |
| Sulfuric acid | 87.1 | |
| **LiOH·H₂O** | | **1,000.0** |
| Mud: CaCO₃ | | 1,317.3 |
| Mud: excess Ca(OH)₂ | | 1,096.4 |
| Mud: unreacted Li₂CO₃ | | 51.2 |
| Mud: water | | 1,056.4 |
| Purge: LiOH | | 59.7 |
| Purge: water | | 537.5 |
| Dryer vapour | | 52.6 |
| Sulfuric acid, form **OPEN** | | 87.1 |
| Other water leaving, by difference | | 3,866.4 |
| **Total** | **9,124.7** | **9,124.6** |

The 0.1 kg gap is rounding. The water line closes **by construction**, so it proves nothing about the plant.

**How the lines follow**

- Li₂CO₃ fed: 1,023.7 / 73.891 = 13.855 kmol. Reacted: × 0.95 = 13.162 kmol.
- CaCO₃: 13.162 × 100.087 = 1,317.3 kg.
- Excess lime: 1,567.9 / 56.077 − 13.162 = 14.798 kmol, or 1,096.4 kg Ca(OH)₂. The plant feeds **2.0 mol lime per mol carbonate** on this basis.
- LiOH formed: 2 × 13.162 = 26.324 kmol. Product: 23.830 kmol. Purge: 2.494 kmol, or 59.7 kg.
- Water needed: 503.7 for slaking + 429.3 in the crystals + 1,056.4 in the mud + 537.5 in the purge + 52.6 from the dryer = 2,579.6 kg. The plant takes in 6,446 kg. The other 3,866 kg may go to cooling, cleaning, vents or effluent, which is **OPEN**.

### Lithium

| kg Li per t LiOH·H₂O | In | Out |
| --- | ---: | ---: |
| Lithium carbonate | 192.3 | |
| Product | | 165.4 |
| Mud, as Li₂CO₃ | | 9.6 |
| Purge, as LiOH | | 17.3 |
| **Total** | **192.3** | **192.3** |

The **26.9 kg Li lost (14%)** follows from the plant yield. How it divides between mud and purge is only an illustration. Whether the site recovers part of it elsewhere is **OPEN**.

### Sensitivity

Each row reruns the whole balance and changes only what is named. All rows close.

| Case | Li₂CO₃ in, kg | Dry mud, kg | Water needed, kg | Water evaporated, t |
| --- | ---: | ---: | ---: | ---: |
| **Reference** | 1,024 | 2,465 | 2,580 | 19.4 |
| Lime is Ca(OH)₂, same mass (1.5 mol per mol carbonate) | 1,024 | 1,961 | 1,860 | 19.4 |
| Carbonate and lime from the inventory [C] | 1,050 | 1,923 | 2,359 | 19.7 |
| Liquor at 2 wt% LiOH | 1,024 | 2,465 | 2,580 | 29.9 |
| Liquor at 3.5 wt% LiOH | 1,024 | 2,465 | 2,580 | 16.4 |
| Mud at 20 / 40 wt% water | 1,024 | 2,465 | 2,139 / 3,166 | 19.4 |

## Utilities

**Evaporation.** At 3 wt% LiOH, the 630.4 kg of dissolved LiOH arrives in 21,014 kg of liquor holding 20,383 kg water. Taking away the water in the crystals, purge and dryer vapour (429.3 + 537.5 + 52.6) leaves **19,364 kg to evaporate**. The balance ASSUMES this condensate returns to slurrying and washing, so it does not appear as an input or output.

**Check against the fuel.** At 2,256.5 kJ/kg [H] this is 43.7 GJ in a single effect. This ASSUMES atmospheric pressure, no boiling point rise, no feed heating and no losses. The plant burns 30.3 GJ of fuel, or 27.3 GJ of steam heat at an ASSUMED 90% boiler efficiency. Each unit of steam must therefore evaporate at least 43.7 / 27.3 = 1.6 units of water. That is consistent with the multiple-effect evaporator reported [S, p. 145]. Drying and slurry heating would raise the ratio.

| Utility per t LiOH·H₂O | Value |
| --- | --- |
| Electricity | 1.40 MWh, from the plant record |
| Fuel | 30.3 GJ, mostly natural gas (581,000 of 615,000 MMBtu) [N, Table 14-8, p. 152] |
| Water | 6.45 m³, from the plant record |
| Cooling water, steam pressure, compressed air | **OPEN** |

## Residues and emissions

- **Lime mud** is the largest residue: about 2.5 t dry or 3.5 t wet in the reference case. The site discards it [S, p. 145]. Its assay and any sale to cement or lime works are **OPEN**. The excess Ca(OH)₂ makes it alkaline.
- **Carbon.** The carbonate's CO₂ leaves as solid CaCO₃ and unreacted Li₂CO₃, so the reaction itself releases none. The lime kiln upstream does.
- **Fuel CO₂:** 30.3 GJ × 56.1 kg/GJ [I, Table 2.3] = **1.70 t CO₂**. This ASSUMES all fuel is natural gas and the plant's figure is a net heating value. On a gross basis the result would be about a tenth lower (ASSUMED).
- **Purge.** Its volume, composition and treatment are **OPEN**, as are dust and other emissions to air.

## Hazards

**Not assessed.** Solid lithium hydroxide is a corrosive substance for transport, UN 2680, class 8, packing group II [T]. A later study must cover hot alkaline liquor, heat released when quicklime is slaked, corrosive dust at the dryer and packing station, and uptake of CO₂ from air, which spoils the grade. Workplace limits and the reproductive toxicity of lithium salts are **OPEN**. The Nordic Expert Group report linked in the issue is the place to start and was not read here.

## Fit with the library

| Entry | Link | What does not match |
| --- | --- | --- |
| [Lithium recovery](794-lithium-recovery.md) (#794) | Supplies technical Li₂CO₃, 1,024 kg/t | Its case is Silver Peak, not the Atacama brine. Do not count carbonate production again |
| [hydrated-lime-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrated-lime-1) | Slaked lime. 1,568 kg CaO equals 1,568 / 56.077 × 74.093 / 0.969 = 2,138 kg of its product at 96.9% Ca(OH)₂ | Dry hydrate. The plant may slake quicklime on site, which would link to [lime-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/lime-1) instead |
| [chlor-alkali-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chlor-alkali-1) | Caustic soda for the sulfate route: at least 953 / 0.50 = 1,906 kg of its 50% solution | Not used in the reference case |
| [LFP battery cells](864-lfp-battery-cells.md) (#864) | None direct. That cell uses an iron phosphate cathode | Hydroxide belongs with nickel-rich cathodes in [#1112](https://github.com/ChemE-as-Code/process-library/issues/1112) |

**Screening data.** [`inorganics-gases-fertilisers.yaml`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/inorganics-gases-fertilisers.yaml) holds `lithium-carbonate-by-its-lithium` and `lithium-hydroxide-by-its-lithium`. The second counts only contained lithium, at 0.28981 kg Li per kg of **anhydrous** LiOH, and says that conversion is left out. A sourced entry would replace that proxy with carbonate at the real yield, lime, water, electricity, fuel and mud. It would keep the carbonate activity as its feed until #794 has a dataset. One kilogram of anhydrous LiOH equals 1.752 kg of monohydrate (*calculated*), so state the basis on every exchange. Neither activity is changed here.

**Allocation.** Lime mud has no demonstrated sale, so treat the hydroxide as the only product. The sulfate route would need a decision on sodium sulfate.

## Open points

1. Whether the plant's "lime" is CaO or Ca(OH)₂, its purity, and why it uses 1.5–2 times the reaction amount.
2. Whether its hydroxide output is reported as monohydrate.
3. Where the lost 14% of the lithium goes, with assays of mud and purge.
4. Where about 3.9 m³ of water per tonne leaves, and what the sulfuric acid is for.
5. Causticising temperature, residence time, number of stages and wash ratio.
6. Number of evaporator effects, steam use, and any recrystallisation needed for battery grade.
7. Energy and production for the *same* year. The report gives energy for 2024 and reagents for 2025.
8. A current producer specification for battery grade.
9. Design capacity. The site grew by a module of 8,000 t/a [S, p. 146] and planned one of 60,000 t/a [N, p. 148].
10. Metered output, power and feed from an electrochemical plant.

## Priority recommendation

**Consider raising from P3 to P2.** The route runs at commercial scale, one named plant reports output, yield, reagents and energy, and the main feed and reagent already have library entries. Batteries took 88% of world lithium use in the 2026 estimate [U, p. 1], although that covers all lithium compounds. Points 1–4 must be settled before a flowsheet is called balanced against plant data. The priority itself is the maintainers' decision.

## Source register

Accessed 29 December 2026. Facts are restated in our own words. No text, table or figure is reproduced.

| ID | Source | Used for | Reuse terms |
| --- | --- | --- | --- |
| N | Novandino Litio SpA (formerly SQM Salar), *Technical Report Summary, Salar de Atacama*, 13 April 2026, [SEC exhibit 96.1](https://www.sec.gov/Archives/edgar/data/909037/000090903726000020/exhibit961-technicalrepo.htm), read as a web archive copy. Printed page numbers | Capacity, output, yield, reagents, energy | Public company filing. No open licence found, facts only |
| S | SQM, *Technical Report Summary, Salar de Atacama*, April 2024, [copy at minedocs.com](https://minedocs.com/26/Salar-de-Atacama-TR-04052024.pdf). Printed page numbers | Process steps | As N |
| Q | SQM, *Form 20-F for 2025*, [copy at minedocs.com](https://minedocs.com/32/SQM-20-F-2025.pdf). PDF page numbers | Start date, Kwinana, sulfate conversion in China | As N |
| C | M. Chordia et al., *Life cycle environmental impacts of current and future battery-grade lithium supply from brine and spodumene*, Resources, Conservation & Recycling 187 (2022) 106634, [open copy](https://research.chalmers.se/publication/532017/file/532017_Fulltext.pdf), Tables 2C and 3B. Only its columns taken from Kelly et al. (2021) are used, not the ecoinvent columns | Cross-check, sulfate route | CC BY 4.0. The underlying Kelly paper ([OSTI copy](https://www.osti.gov/servlets/purl/1868964)) is all rights reserved |
| M | P. Török et al., *Lithium Carbonate Conversion to Lithium Hydroxide Using Calcium Hydroxide: Equilibrium is Governed by Vaterite Formation*, Inorg. Chem. 64 (2025) 23575–23585, [doi:10.1021/acs.inorgchem.5c04057](https://doi.org/10.1021/acs.inorgchem.5c04057) | Conversion, liquor strength, uses | CC BY 4.0 |
| W | DRA/Met-Chem for Nemaska Lithium, *NI 43-101 Technical Report, Whabouchi Mine and Shawinigan Electrochemical Plant*, August 2019, [copy at minedocs.com](https://minedocs.com/22/Whabouchi-TR-05312019.pdf). Printed page numbers | Assay range, sulfate electrolysis | No open licence found, facts only |
| L | Standard Lithium, *South West Arkansas Project Pre-Feasibility Study*, 23 July 2025, [SEC exhibit 99.1](https://www.sec.gov/Archives/edgar/data/1537137/000110465925072513/tm2521695d1_ex99-1.htm), read as a web archive copy | Cell voltage and efficiency | No open licence found, facts only |
| F | [US 2011/0044882 A1](https://patents.google.com/patent/US20110044882A1/en), *Method of making high purity lithium hydroxide and hydrochloric acid* | Liquor strength, cell voltage | US patent text, generally free of copyright |
| B | [US 4,207,297](https://patents.google.com/patent/US4207297A/en), Foote Mineral, *Process for producing high purity lithium carbonate*, 1980 | Feed grade | As F |
| K | [US 7,157,065 B2](https://patents.google.com/patent/US7157065B2/en), background section | Liquor strength in commercial practice | As F |
| A | [Albemarle, 11 February 2026](https://www.albemarle.com/us/en/news/albemarle-announces-plans-to-idle-its-kemerton-lithium-hydroxide-processing-plant-a) | Kemerton status | Company release, facts only |
| V | [Powtech Technopharm, 2025](https://www.powtech-technopharm.com/en/industry-insights/2025/article/how-does-lithium-extraction-work-part-2) | Höchst status | Trade article, facts only |
| G | [Mangrove Lithium, April 2026](https://www.mangrovelithium.com/mangrove-lithium-opens-north-americas-first-commercial-electrochemical-lithium-refining-facility/) | Delta plant | Company release, facts only |
| U | US Geological Survey, [*Mineral Commodity Summaries 2026: Lithium*](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-lithium.pdf) | End uses | US public domain |
| I | IPCC, *2006 Guidelines*, [Vol. 2, Ch. 2](https://www.ipcc-nggip.iges.or.jp/public/2006gl/pdf/2_Volume2/V2_2_Ch2_Stationary_Combustion.pdf), Table 2.3 | Natural gas factor | Facts only |
| T | [49 CFR 172.101](https://www.ecfr.gov/current/title-49/section-172.101), Hazardous Materials Table | Transport class | US federal regulation |
| H | [`chemicals` 1.5.2](https://github.com/CalebBell/chemicals): atomic masses (`elements.periodic_table`) and water enthalpy at 101.325 kPa (`iapws`, IAPWS-95). The original water papers were not read | Molar masses, latent heat | MIT |

**Not used.** The Ullmann and Kirk-Othmer chapters named in the issue were not opened. The CC BY study on carbonate from dilute brine quoted there ([doi:10.1021/acs.iecr.2c01397](https://doi.org/10.1021/acs.iecr.2c01397)) concerns the feed and belongs to #794.
