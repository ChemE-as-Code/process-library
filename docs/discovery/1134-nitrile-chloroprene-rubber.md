---
stage: design-brief/v1
issue: 1134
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
    document: 1134-nitrile-chloroprene-rubber.md
    issue: 1134
    author: claude
  sha256: e86ed43535f34b23322c6e127b6b1081e1215938e67cfe0573680a46d5388a34
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Boundary and basis sets 1 t of dry copolymer, delivered as 1,045 kg of bales, at 40,000
          t/y and 8,000 h/y, or 5 t/h.
      feeds:
        state: present
        evidence: Recipe and the mass balance give 662.6 kg butadiene and 343.1 kg acrylonitrile fresh
          per tonne, with emulsifiers, redox chemicals, modifier, 20.1 kg magnesium chloride, water and
          732.5 kg live steam.
      product_grade_state:
        state: present
        evidence: Product definition fixes NBR with 34.1 wt% bound acrylonitrile and Mooney viscosity
          36, baled at 0.7 wt% water; residual monomer limits are OPEN.
      route:
        state: present
        evidence: Decision selects cold redox emulsion copolymerisation to 79% conversion, then flash,
          steam stripping, magnesium chloride coagulation, washing, pressing, drying and baling. Chloroprene
          rubber is a variant for its own entry.
      boundary:
        state: present
        evidence: Boundary and basis lists inputs, inside steps from emulsion make-up to baling and vent
          collection, and outputs. Monomers, final wastewater treatment, hydrogenation and compounding
          are outside.
      assumptions:
        state: present
        evidence: 'Marked: continuous operation at the batch conversion, 0.3% fines, 1% monomer loss,
          3.0 t/t wash water, overhead at latex temperature and boiler efficiency. Weakest numbers ranks
          the critical ones.'
      comparison:
        state: present
        evidence: Check against the plant compares 634 and 328 kg/t monomers with 605 and 322 at Ningbo
          Shunze, and 3.9 GJ and 307 kWh with 5.2-6.4 GJ and 640-790 kWh.
      target:
        state: present
        evidence: Next deliverable is one block flow diagram from monomer storage to bales with the latex
          outlet marked, using the balance as stream table.
    consistency:
      confirmed: true
      evidence: 'The eight items agree. Recomputed: 1,003.0 kg polymer, 1,269.6 kg charge, unreacted 164.3
        and 102.3 kg, 565 kg water carried over, the 624.7 MJ stripper balance, in and out at 7,431.2
        kg, 28.0% latex solids, 3.88 and 4.31 GJ/t, 117 kWh refrigeration, about 101 °C adiabatic rise,
        the EDTA dose and the chloroprene feeds. The hand-over values match the HNBR brief, and the supplier
        capacities match butadiene-1 and acrylonitrile-1. The dryer water gap, 0.11 against 0.9-1.1 t/t,
        is stated as OPEN.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [E] 604.97 and 322.35 kg/t monomers, the chemicals table, 11.5 t/h steam,
        3,984 kW, 40,500 t in 2020, 133 m³/d dryer evaporation and steam at 230 °C and 1.0 MPa; [F] 5-12
        h, 75-90% conversion, 43-54 °C, capacities, emission factors and the chloroprene steps; [K] the
        emulsion SBR energy range, 10-40 m³ reactors, 10% crumb water and emission levels; [L] and [M]
        40,000 t/y, and [M] the earlier 30,000; [O] 17.3 and [P] 17.4 kcal/mol. Unreachable: patents [A],
        [B], [C], [D], [G], [H] and [N], HTTP 429; [J], excluded by robots.txt. No mismatch found.'
    open:
    - 'The next deliverable is held until the grade, the 40,000 t/y and the latex outlet are confirmed.
      Needed: a person''s confirmation of these three choices.'
    - 'Sources not read: patent [A] (HTTP 429), which carries the recipe, 79% conversion, 34.1% bound
      acrylonitrile and viscosity; [B], [C] and [D] (HTTP 429), which carry the coagulant dose, acrylonitrile
      recovery and crumb and bale water; [G] and [H] (HTTP 429), the chloroprene recipes; [N] (HTTP 429),
      the solvent route; [J] (excluded by robots.txt), the reactor trains and reactivity ratios. Needed:
      a check of these passages, [A] first.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Crumb water at the dryer inlet, wash ratio, coagulant dose and serum return need operator data.
    - Residual acrylonitrile, emissions, popcorn polymer and runaway safeguards belong to design and the
      hazard study.
    - Chloroprene monomer and its rubber wait for a separate issue.
---
# Nitrile rubber (NBR) and chloroprene rubber (CR)

Sourcing brief for [#1134](https://github.com/ChemE-as-Code/process-library/issues/1134), under [#306](https://github.com/ChemE-as-Code/process-library/issues/306) and [#174](https://github.com/ChemE-as-Code/process-library/issues/174). P3 candidate. Calculation maturity and review are **not assessed**. No process ID is reserved and no design is approved.

Letters in square brackets refer to the [source register](#source-register). **ASSUMED** marks a value chosen here, **OPEN** a value nobody has sourced yet, and *calculated* our own arithmetic.

## Decision

**Reference route: NBR with 34.1 wt% bound acrylonitrile (ACN), by cold redox emulsion copolymerisation of butadiene and acrylonitrile to 79% conversion. The latex is flashed and steam-stripped, coagulated with magnesium chloride, washed, squeezed, dried and baled.**

- **Why NBR.** One patent table gives the charge, the conversion and the measured ACN content of the same batch, so the monomer balance closes component by component [A]. An operating plant's published consumptions check it [E]. Both monomers are already library products.
- **CR is a documented [variant](#variant-chloroprene-rubber).** Its polymerisation is sourced. No library process makes its monomer, and no open energy, water or acid consumption was found.
- The two share only the pattern "emulsion, strip, isolate, dry". They should become **two library entries**.

Three findings matter most:

1. **The latex is the outlet to HNBR.** After stripping and before coagulation it holds about 28 wt% solids (*calculated*), not the 40 wt% the [HNBR brief](1552-hnbr.md) assumes.
2. **Heat demand depends on how dry the crumb is pressed.** Pressing to 10% water leaves 0.11 t/t to evaporate. The plant's water balance implies 0.9–1.1 t/t (*calculated*), which adds about 3 GJ/t.
3. **Conversion sets the monomer recycle.** At 56% conversion instead of 79%, unreacted ACN rises from 102 to 276 kg/t, and stripping steam with it (*calculated*).

## Product definition

| Property | Reference grade | Status |
| --- | --- | --- |
| Bound ACN | 34.1 wt% of the copolymer | A, col. 23, Table 2, rubber D |
| Mooney viscosity, ML 1+4 at 100 °C | 36 | A, same place |
| Antioxidant | 0.3 wt% of the rubber, a bisphenol type | A, col. 22, l. 16–20 |
| Water in the bale | 0.7 wt% | D, col. 8, l. 14–17 gives this as the preferred upper limit |
| Fatty and resin acids left in the bale | 2.6 wt% | *Calculated*; ASSUMED that all of it stays |
| Residual ACN and butadiene, ash | OPEN | No limit chosen |

A reaches 28.0–28.5% ACN with 27 parts of ACN in the charge, and 49.6–50.5% with 64 parts [A, Tables 1 and 2]. These are other grades of the same process. Rubber D is a comparison example in A: it uses plain *tert*-dodecyl mercaptan, the conventional modifier. A's own invention uses other mercaptans, which leave fewer volatiles in the rubber.

Carboxylated, cross-linked, PVC-blended and powder grades, and latex sold as such, are out of scope.

## Routes compared

| Route | Open evidence | Decision |
| --- | --- | --- |
| **NBR, cold emulsion, hydroperoxide/iron redox** | 79% in 6 h at 11.5 ± 1.5 °C [A, col. 21–22, Table 1, rubber D] | **Selected** |
| NBR, emulsion, persulfate/amine | 75–80% in 10–11 h at 17–18 °C [B, col. 24–25, Table 1] | Variant. More emulsifier (about 5.5 parts) |
| NBR, radical polymerisation in organic solvent | Claimed as a route to NBR that can go on to hydrogenation; solvents include chlorobenzene [N] | Not selected. No plant found |
| **CR, emulsion, redox or persulfate** | 80% in 7 h at 10 °C [G]; 90% at 40 °C [H] | Variant, below |

EPA describes batch and continuous NBR plants, with 5–12 h of reaction and 75–90% conversion [F, pp. 5-36 to 5-37]. An open model of continuous trains covers 7–16 reactors in series [J]. The reference is one batch recipe; **ASSUMED:** a continuous train reaches the same conversion and composition.

## Recipe

Basis: 100 parts of monomer by mass. Values are A, rubber D, unless marked otherwise [A, col. 21–22, Table 1].

| Item | Parts | Note |
| --- | ---: | --- |
| Butadiene / acrylonitrile | 65 / 35 | 9 of the 35 parts of ACN are added at 36% conversion |
| Water | 200 | The text of A gives 2.1 kg per 1.25 kg of monomer, or 168 parts. The table value is used |
| Oleic acid | 1.5 | Emulsifier, after neutralisation |
| Disproportionated resin acid, sodium salt | 0.6 | Emulsifier |
| Sodium α-olefin sulfonate | 0.2 | Emulsifier |
| Potassium hydroxide | 0.298 | *Calculated*, only enough to neutralise the oleic acid. The extra for pH 11 is OPEN |
| *tert*-Dodecyl mercaptan | 0.65 | Modifier; 0.23 of it is added at 36% conversion |
| *p*-Menthane hydroperoxide | 0.02 | Initiator |
| Iron(II) sulfate and sulfoxylate premix | 0.05 | Activator. ASSUMED to be the mass of the two solids, without their water of solution |
| EDTA | 0.017 | *Calculated*, equimolar to the iron, as A states [A, col. 21, l. 24–25]; see below |
| Diethylhydroxylamine | 0.4 | Shortstop |
| Antioxidant | 0.3 wt% of rubber | Added after stripping, as a 50% dispersion |

**EDTA dose.** A makes the premix from 0.986 g of iron(II) sulfate **heptahydrate**, FeSO4·7H2O, and 2.0 g of Rongalite C in 400 g of water [A, col. 22, l. 8–10]. The hydrate is therefore 0.986 / 2.986 = 33.0 wt% of the two solids (*calculated*).

- Iron salt: 0.05 × 0.330 = 0.0165 parts of FeSO4·7H2O. At 278.01 g/mol this is 0.0594 mmol of iron per 100 g of monomer.
- EDTA: 0.0594 mmol × 292.24 g/mol = 0.0174 g, or **0.017 parts**. **ASSUMED:** the free acid, because A does not name the form. The disodium salt dihydrate (372.24 g/mol) would be 0.022 parts.

| Work-up | Reference | Other evidence |
| --- | --- | --- |
| Coagulant | 2.0 wt% MgCl2 on rubber [B, col. 29, Table 8, C4.2]; as a 20% solution [B, col. 26] | 31.8 wt% NaCl [B, same table]; 13–40 parts of CaCl2 with acid [D, col. 7, l. 12–14]; 7.9 kg/t of an unnamed coagulant [E] |
| Coagulation temperature | 90 °C [B, Table 8] | A allows 10–110 °C |
| Wash water | 3.0 t/t, ASSUMED | See below |
| Crumb out of the press | 10 wt% water | D gives 7–10% [D, col. 7, l. 58–60]; the EU document about 10% for emulsion SBR [K, p. 127] |

**Two joins to note.** The coagulant dose comes from a latex with other emulsifiers than A's, so it is a starting point only. A gives its wash water as 0.5–20 parts per 100 of rubber [A, col. 17, l. 8–12]. That is less than the water the crumb already holds, so it is probably a misprint and is not used. The 3.0 t/t is chosen so that total demineralised water, 5.6 t/t, sits at the low end of the plant's 5.6–6.9 t/t [E, *calculated*].

## Boundary and basis

| Item | Reference value | Status |
| --- | --- | --- |
| Functional unit | 1 t of dry copolymer, 34.1 wt% ACN, delivered in bales at the plant gate. The bales weigh 1,045 kg | ASSUMED |
| Capacity | 40,000 t/y, 8,000 h/y, or 5 t/h | ASSUMED; the size of the plant in the next section |
| Site | Generic, no country | ASSUMED |

- **In:** monomers, demineralised water, emulsifiers, alkali, redox chemicals, modifier, shortstop, antioxidant, coagulant, nitrogen, steam, power, cooling water.
- **Inside:** emulsion make-up, polymerisation with refrigeration, flash and steam stripping, butadiene compression and recycle, acrylonitrile recovery, latex blending, coagulation, washing, pressing, drying, baling, vent collection.
- **Out:** bales, wastewater, crumb fines, vents to flare, water vapour.
- **Excluded:** monomer production, final wastewater treatment, hydrogenation ([#1552](https://github.com/ChemE-as-Code/process-library/issues/1552)), compounding and curing ([#1231](https://github.com/ChemE-as-Code/process-library/issues/1231)).

## Scale evidence

| Plant | Capacity | Date and source |
| --- | --- | --- |
| **Arlanxeo-TSRC, Nantong, China** | 40,000 t/y of NBR, up from 30,000 before the plant moved | Inauguration announced May 2025 [L, M] |
| Ningbo Shunze Rubber, Ningbo, China | 50,000 t/y of NBR; 40,500 t made in 2020 | Accepted July 2012 [E, pp. 4, 35] |

EPA listed US solid-NBR plants of 2,000–31,000 t/y in 1993 [F, p. 5-37].

## Selected process

1. **Emulsify and cool.** Mix monomers, water, soap and modifier; remove oxygen; cool to about 11 °C.
2. **Polymerise.** Dose the redox system. Add the rest of the ACN and modifier part-way to hold the composition. Remove heat with a refrigerant.
3. **Stop** at 79% conversion with diethylhydroxylamine.
4. **Flash** the butadiene in vacuum stages, compress, condense and recycle it [F, p. 5-37].
5. **Strip** the latex with steam under vacuum, at about 50 °C. EPA gives 43–54 °C for stripped latex [F, p. 5-37].
6. **Recover ACN.** Condense the vapour in two stages and decant it [C]. Strip the water phase again [F, p. 5-39].
7. **Blend** the latex and add antioxidant. **This is the outlet for latex to HNBR** if it is taken off here, before or after the antioxidant.
8. **Coagulate** with magnesium chloride solution at 90 °C, and screen the crumb.
9. **Wash and press** to 10% water.
10. **Dry** in hot air to 0.7% water, cool, bale and wrap.

At 6 h of reaction, 5 t/h needs about 116 m³ of reactor (*calculated*, at 1 t/m³). That is nine reactors of 13 m³, inside the 10–40 m³ the EU document gives for emulsion SBR [K, p. 129].

## Balance per tonne of dry copolymer

*Calculated* from the recipe. **ASSUMED:** 0.3% of the rubber is lost as fines (E reports 122 t of waste rubber for 40,500 t in 2020); 1% of each unreacted monomer is lost; oleic and resin acids stay in the rubber as magnesium salts or acids; the modifier ends up in the rubber; all other chemicals leave with the water.

**Monomers**

1. Polymer made = 1,000 / 0.997 = 1,003.0 kg: 342.0 ACN units and 661.0 butadiene units.
2. Monomer charged = 1,003.0 / 0.79 = 1,269.6 kg: 825.3 butadiene and 444.4 ACN.
3. Unreacted butadiene = 825.3 − 661.0 = **164.3 kg**. Unreacted ACN = 444.4 − 342.0 = **102.3 kg**.
4. Recovered at 99%: 162.6 kg of butadiene and 101.3 kg of ACN, returned to step 1.
5. Fresh feed: 662.6 kg of butadiene and 343.1 kg of ACN.

**Water and steam**

6. Polymerisation water = 2.00 × 1,269.6 = 2,539.3 kg.
7. Water carried over with the ACN = 102.3 × 1,976 / 358 = 565 kg. The ratio is the vapour of C, Example 1.
8. Live steam = **732.5 kg**: 564.7 kg leaves with the overhead vapour and 167.8 kg condenses in the latex. The enthalpy balance below gives the second figure.
9. Bale solids = 1,000 + 26.7 acids + 8.3 modifier + 3.0 antioxidant = 1,037.9 kg. At 10% water they hold 115.3 kg; at 0.7%, 7.3 kg. Evaporated = 108.0 kg.

**Enthalpy balance of flash and stripper**

Steam enters at 2,898 kJ/kg (1.0 MPa, 230 °C). At 50 °C, water vapour leaves at 2,591 kJ/kg and condensate stays in the latex at 209 kJ/kg.

| Heat needed | Arithmetic | MJ |
| --- | --- | ---: |
| Water in the latex, 11.5 to 50 °C | 2,539.3 kg × 4.19 × 38.5 K | 409.6 |
| Rubber and other non-volatiles | 1,050.4 kg × 2.0 × 38.5 K | 80.9 |
| Butadiene, evaporated in the flash | 164.3 kg × 0.40 MJ/kg | 65.7 |
| ACN, warmed and evaporated | 102.3 kg × 0.67 MJ/kg | 68.5 |
| **Total** | | **624.7** |

| Heat supplied by the steam | Arithmetic | MJ |
| --- | --- | ---: |
| Steam that leaves as vapour, cooling from 230 to 50 °C | 564.7 kg × (2.898 − 2.591) | 173.4 |
| Steam that condenses | 167.8 kg × (2.898 − 0.209) | 451.3 |
| **Total** | | **624.7** |

**ASSUMED:** the overhead vapour leaves at the latex temperature; it carries no spray; there are no heat losses; all other heaters, including the reboiler for ACN recovery, are indirect, so only the stripping steam enters the water balance. The two monomer heats are rounded from correlations in the `thermo` package (a fit to an equation of state for butadiene, DIPPR/Perry for ACN); the ACN figure includes warming the liquid.

**Mass balance**

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Butadiene, fresh | 662.6 | NBR copolymer in bales | 1,000.0 |
| Acrylonitrile, fresh | 343.1 | Fatty and resin acids in bales | 26.7 |
| Oleic acid | 19.0 | Modifier in bales | 8.3 |
| Resin acid salt | 7.6 | Antioxidant in bales | 3.0 |
| Olefin sulfonate | 2.5 | Water in bales | 7.3 |
| Potassium hydroxide | 3.8 | Crumb fines | 3.0 |
| *tert*-Dodecyl mercaptan | 8.3 | Water vapour from the dryer | 108.0 |
| Hydroperoxide, activator, EDTA | 1.1 | Butadiene to flare | 1.6 |
| Diethylhydroxylamine | 5.1 | Acrylonitrile to wastewater and vent | 1.0 |
| Antioxidant | 3.0 | Wastewater: water | 6,239.7 |
| Magnesium chloride | 20.1 | Wastewater: dissolved chemicals | 32.6 |
| Water: polymerisation | 2,539.3 | | |
| Water: salt solution and dispersion | 83.2 | | |
| Water: washing | 3,000.0 | | |
| Live steam | 732.5 | | |
| **Total** | **7,431.2** | **Total** | **7,431.2** |

**Residual: 0.0 kg** (rounded lines may differ by 0.1–0.2 kg). The recycled 162.6 and 101.3 kg are internal and are not counted. Nitrogen and packaging are not counted.

The water splits into serum (about 2.79 t before washing), wash water, and condensate from ACN recovery. Keep them apart: the serum carries almost all the salt.

**Check against the plant** [E, Table 3.1-4]

| kg per tonne of rubber as sold | This balance (÷ 1.045) | Plant |
| --- | ---: | ---: |
| Butadiene | 634 | 605 |
| Acrylonitrile | 328 | 322 |
| Emulsifiers and dispersant | 28 | 45 |
| Modifier | 7.9 | 5.0 |
| Shortstop | 4.9 | 1.6 |
| Antioxidant | 2.9 | 5.5 |
| Coagulant | 19 | 7.9 |

The plant makes several grades. Its monomers are 34.8% ACN, close to the reference, and total 927 kg/t. At least 7% of its product is therefore not monomer (*calculated*), which supports leaving the fatty and resin acids in the rubber. If they washed out instead, dissolved chemicals in the wastewater would rise from 33 to 59 kg/t.

**Effect of conversion** (*calculated* from A's own batches)

| Batch in A | Conversion | Bound ACN | Unreacted butadiene, kg/t | Unreacted ACN, kg/t | Water carried over, kg/t |
| --- | ---: | ---: | ---: | ---: | ---: |
| A | 56% | 35.0% | 512 | 276 | 1,523 |
| **D, reference** | **79%** | **34.1%** | **164** | **102** | **565** |

**Recovery of ACN.** C recovers 93% of the ACN from the condensed vapour in one pass, at 15% ACN in the vapour, but only 58% at 2.8% [C, cols. 5–6, Examples 1 and 3]. The 99% here therefore needs the second strip in step 6.

## Steam, heat and electricity per tonne

### Heat

*Calculated.* Steam at 1.0 MPa and 230 °C, the supply condition E prints, gives 2.81 GJ/t above water at 20 °C. **ASSUMED:** specific heats of 2.0 (rubber) and 4.19 kJ/kg·K (water); no heat recovery between streams; wash water at 60 °C, as in B, col. 29.

| Step | Arithmetic | GJ/t |
| --- | --- | ---: |
| Polymerisation | Exothermic, no steam | 0 |
| Latex stripping | 0.7325 t × 2.81 | 2.06 |
| ACN recovery | 0.2 t of steam per t of condensed vapour (ASSUMED) × 0.667 t × 2.81 | 0.38 |
| Coagulation | Latex from 50 to 90 °C, salt solution from 20 °C | 0.56 |
| Washing | 3.0 t × 4.19 × 40 K | 0.50 |
| Drying | 108.0 kg × 3.5 MJ/kg | 0.38 |
| **Sum, delivered** | | **3.88** |
| **Sum, boiler fuel** | ÷ 0.90 (ASSUMED efficiency, lower heating value) | **4.31** |

**Drying on a boiler-heat basis.** 108.0 kg of water × 3.5 MJ/kg = 378 MJ delivered, and 378 / 0.90 = **420 MJ of fuel per tonne**. The 3.5 MJ/kg is the ASSUMED duty of the [rubber finishing brief](1524-rubber-finishing.md).

**The plant dries much more water.** Its printed water balance shows 133 m³/d evaporated in drying [E, Fig. 3.3-2]. That is 0.89–1.10 t per tonne of rubber, as if the crumb entered at 47–52% water. The dryer would then need 3.1–3.8 GJ/t delivered, or 3.5–4.3 GJ/t of fuel, and the total above would become 6.6–7.3 GJ/t delivered. Either the plant does not press as dry as D describes, or the figure closes the water balance. This is **OPEN**, and is the most useful number to ask an operator for.

### Electricity

| Item | Arithmetic | kWh/t |
| --- | --- | ---: |
| Refrigeration | (1,356 MJ reaction heat + 114 MJ feed cooling) / coefficient of performance 3.5 (ASSUMED) / 3.6 | 117 |
| Stirring, pumps, vacuum, butadiene compressor | ASSUMED | 60 |
| Pressing, dryer fans, baling | ASSUMED, from the rubber finishing brief | 130 |
| **Sum** | | **307** |

The reaction heat uses 17.4 kcal/mol for butadiene [P] and 17.3 kcal/mol for ACN [O, p. 223]. **ASSUMED:** the copolymer releases the mole-weighted sum. Without cooling it would warm the batch by about 101 °C (*calculated*).

### Comparison with measured plants

| Source | Steam heat, GJ/t | Electricity, kWh/t |
| --- | ---: | ---: |
| This brief, bottom-up | 3.9 | 307 |
| NBR plant, 2020: 11.5 t/h of steam and 3,984 kW [E, Table 3.1-5] | 5.2–6.4 | 640–790 |
| European emulsion SBR plants [K, p. 130, Table 7.3] | 3–8 | 280–560 |

The plant range is *calculated*. E does not state operating hours next to these figures. The high end divides by the 2020 output over 8,000 h (5.06 t/h, ASSUMED), the low end by the full 50,000 t/y (6.25 t/h). Its power probably covers the whole site, including water treatment.

**Use the plant's values for a first inventory**, about 6 GJ/t of steam heat and 700 kWh/t, and the bottom-up split to share them among the steps. The library's open estimate `nitrile-butadiene-rubber` assumes 3 kWh/kg of steam heat (10.8 GJ/t) and 0.8 kWh/kg of power. The power agrees; the steam looks about 70% high or more. This brief does not change it.

### Emissions and wastewater

- **Butadiene to air:** EPA's process-vent factors average about 2 kg/t with controls and 8 kg/t without. EPA rates them E, its lowest quality [F, p. 5-41].
- **Emulsion SBR as a guide:** 170–370 g/t of volatile organics to air and 150–200 g/t of chemical oxygen demand (COD) to water are the EU's levels for best techniques [K, p. 266].
- **Serum:** B measured 240 g of COD per kg of rubber after MgCl2 coagulation [B, col. 29, Table 9, C4.2]. That latex used more, and more soluble, emulsifier than A's, so treat it as an upper case.

**At 40,000 t/y:** 26,500 t of butadiene, 13,700 t of ACN and about 250,000 t of wastewater a year.

## Variant: chloroprene rubber

**Route.** Three steps make the monomer from butadiene [F, pp. 5-21 to 5-23]:

1. Chlorinate butadiene in the vapour phase to 3,4-dichloro-1-butene and 1,4-dichloro-2-butene.
2. Isomerise the 1,4 to the 3,4 isomer over a catalyst under reduced pressure, and recycle butadiene.
3. Remove hydrogen chloride with sodium hydroxide solution, and refine the chloroprene.

Chloroprene is then polymerised in emulsion, stopped, stripped with steam under vacuum, coagulated as a thin film on a freezing drum, washed and dried [G, H]. The older route from acetylene is not considered.

**Boundary.** Monomer synthesis is an **upstream step, outside a CR rubber entry**. It should be its own entry, `chloroprene`, feeding this one. Of the three US sites EPA lists, two made the monomer from butadiene and one started from chloroprene [F, pp. 5-20 to 5-21]. Chloroprene is reactive in storage, so on-site monomer is the natural case (ASSUMED).

**Recipe in the open** (parts per 100 of chloroprene)

| Item | G, col. 3–4, Example 1 | H, col. 3–4, Latex A |
| --- | --- | --- |
| Water in the charge | 100 | 122.5 |
| Emulsifiers | Dimerised rosin acid 1, sodium oleate 2, naphthalene sulfonate 0.875 | Wood rosin 4.0, naphthalene sulfonate 0.5 |
| Sodium hydroxide | 0.302 | 0.75 |
| Modifier | *n*-Dodecyl mercaptan 0.150 | Sulfur 0.6 |
| Initiator | Iron, EDTA, dithionite; ammonium persulfate, amount not stated | Potassium persulfate 0.50 |
| Conditions | 10 °C, 7 h, **80%** | 40 °C, **90%** |
| Isolation | pH 6.5, drum at −20 °C, wash, dry | pH 5.5 with acetic acid, freeze drum, wash, dry |

**Screening numbers per tonne of CR** (*calculated*)

- **Monomer recycle,** from G: 1,250 kg charged and 297 kg unreacted. The second figure includes 47 kg of chloroprene added with the shortstop and stabiliser.
- **Upstream feeds:** 650 kg of butadiene, 851 kg of chlorine and 480 kg of sodium hydroxide, leaving 702 kg of salt. Stoichiometry of C4H6 + Cl2 + NaOH → C4H5Cl + NaCl + H2O. The 95% yield is the lower figure F gives for the synthesis; 99% use of chloroprene is ASSUMED.
- **Freezing:** about 0.63 GJ to take G's 1.37 t of water from 20 to −20 °C, at −20 °C or colder. NBR has no such load.

**OPEN for CR:** acid and wash water per tonne; steam and electricity; losses of chloroprene; purge of chlorinated by-products; treatment of the brine; plant capacity from a source we have read in full. EPA's 1993 capacities are too old to size a plant [F, p. 5-21].

**When to reopen the choice.** CR could become an entry once `chloroprene` exists and one plant permit or report gives its energy use.

## Overlap and supply in this library

A text search of `coverage.yaml`, `chemicals/chemicals.yaml`, `processes/` and the merged briefs found no process that makes NBR or CR. Live issue status was not checked.

### Hand-over to HNBR

The [HNBR brief](1552-hnbr.md) expects #1134 to own NBR polymerisation and to fix latex or solution as the outlet. **This brief fixes it: stripped latex, before coagulation.** Solution is not offered, because emulsion polymerisation never makes one.

| Item | HNBR brief assumes | This route gives |
| --- | --- | --- |
| Solids in the latex | 40 wt% | 28.0 wt%, of which rubber 26.7 (*calculated*) |
| Latex for 976.5 kg of NBR | 2,441 kg | 3,658 kg, with 2,636 kg of water (*calculated*) |
| Bound ACN | 34.8 wt% | 34.1 wt%. A's batches A and C give 35.0 and 34.7, at 56% conversion |
| Mooney viscosity | A low-viscosity grade is needed | 36; its example started at 29 |

- **Boundary:** steps 1–6 belong here. Coagulation, washing and serum treatment are counted in HNBR for that latex, and not here.
- **Demand:** 2,500 t/y of HNBR needs 2,441 t/y of NBR, 6% of this plant.
- **Still OPEN:** whether to concentrate the latex, whether antioxidant may be present, and whether mercaptan or soap residues harm the rhodium catalyst. The HNBR brief is not edited here.

### Other entries

| Item | Boundary against it |
| --- | --- |
| `butadiene-1` | **Supplies butadiene.** 3.3 t/h of its 12.5 t/h. Its product carries an inhibitor (TBC); removal is OPEN. |
| `acrylonitrile-1` | **Supplies ACN.** 1.7 t/h of its 15 t/h. |
| `polybutadiene-1` | **No product overlap.** Solution route in hexane. Crumb pressing, drying and baling are a reusable pattern. |
| `chlor-alkali-1` | **Supplies** chlorine and caustic for the CR variant. |
| [Rubber finishing brief](1524-rubber-finishing.md) | **Reusable operation.** It asks emulsion rubbers for latex solids, coagulant, pH, wash ratio and salt purge. This brief gives solids and coagulant; its wash ratio is ASSUMED, and pH and purge are OPEN. |
| [Acrylate rubber brief](1548-acrylate-rubber.md) | **No product overlap.** Same latex work-up, but liquid monomers and no recycle. |
| [Epichlorohydrin elastomers brief](1549-epichlorohydrin-elastomers.md) | **No overlap.** Another oil-resistant rubber, with other chemistry. |
| [Chlorinated polyethylene brief](1551-chlorinated-polyethylene.md) | **No overlap.** It chlorinates a finished polymer; CR polymerises a chlorinated monomer. |
| [#1155](https://github.com/ChemE-as-Code/process-library/issues/1155), emulsion SBR | **Closest twin.** Same flowsheet with styrene instead of ACN. Build the two on one pattern. |
| [#1345](https://github.com/ChemE-as-Code/process-library/issues/1345), industrial latex | **Out of scope here.** Latex sold as a product, such as carboxylated NBR for gloves. |
| `nitrile-butadiene-rubber`, `chloroprene-rubber-butadiene-chlorination` in `lci/open/chemicals-organics-b3.yaml` | **Interim proxies.** Not changed. |
| `magnesium-chloride-magnesia-hydrochloric-acid` in `lci/open/` | **Coagulant proxy.** |
| [Fatty acids](978-fatty-acids.md) and [rosin derivatives](1676-rosin-derivatives.md) briefs | **Possible emulsifier sources.** Other products of the same families. |

## Simulation basis

- **Reaction:** one conversion step with fixed bound ACN: *a* C4H6 + *b* C3H3N → copolymer. No by-product. Molar masses 54.092 and 53.064 g/mol.
- **Composition drift:** J lists reactivity ratios of 0.30 (butadiene) and 0.04 (ACN). Use them only when the split ACN feed is modelled.
- **Polymer:** a non-volatile solid with a stated composition.
- **Properties:** ACN and water form two liquid phases, so stripping and decanting need a method such as NRTL (a suggestion). C gives 3–7% ACN in the water phase and 90–98% in the organic phase, for a check [C, cols. 4 and 7].

## Hazards

- **Butadiene and ACN** are flammable carcinogens, and ACN is acutely toxic. Closed handling, vapour recovery and vent treatment set the layout.
- **Runaway.** The heat of reaction is enough for about 100 °C. Keep an emergency shortstop and backup cooling.
- **Peroxide and popcorn polymer.** Butadiene forms both in recovery equipment when oxygen is present. Monitor oxygen, and inhibit the recycle.
- **Cyanide.** Burning ACN or NBR can release hydrogen cyanide.
- **Dryer.** Hot rubber crumb can ignite; residual ACN leaves with the air.
- **Chloroprene** (CR variant) is volatile and toxic, and polymerises on standing. Chlorine and dichlorobutenes come with its synthesis.

These statements are our engineering judgement for a later hazard study.

## Open questions

1. How wet is the crumb entering a real NBR dryer: 10% or about 50%?
2. What do coagulant dose and wash ratio look like for A's soap system, and does the serum go back to coagulation as D describes?
3. How much of the soap and of the magnesium stays in the rubber, and what does the buyer accept?
4. Which water ratio did A use, 200 or 168 parts? At 168 parts, polymerisation water falls by 406 kg/t.
5. What are the monomer losses to air and water? The 1% is ASSUMED.
6. Does a continuous train reach 79% at this ACN content?
7. What limits apply to residual ACN in the bale and in the wastewater?

## Weakest numbers

1. **Water to the dryer.** 0.11 against 0.9–1.1 t/t.
2. **Wash water, 3.0 t/t.** ASSUMED to match a plant total.
3. **Coagulant, 20 kg/t.** Taken from another latex.
4. **Plant steam and power per tonne.** Operating hours are ASSUMED.
5. **Monomer recovery, 99%.** ASSUMED.

## Next deliverable

One block flow diagram of the NBR route from monomer storage to bales, with the latex outlet to HNBR marked. It uses the balance above as its stream table, and shows serum, wash water and ACN condensate separately. First confirm the grade, the 40,000 t/y and the latex outlet. Then open a separate issue for chloroprene and CR. Acceptance of this brief and Project updates remain with the maintainers. No automatic progression to 3D.

## Source register

US patents are cited by column and line of the printed document. Read on 2026-12-30.

| Key | Source | Exactly what was read | Reuse terms |
| --- | --- | --- | --- |
| A | [US 9,593,193 B2](https://patents.google.com/patent/US9593193B2/en), Nitrile rubbers having low emission values (Lanxess) | Work-up, col. 17, l. 1–28; examples, cols. 21–23, Tables 1 and 2; other parts searched | Patent; facts cited |
| B | [US 8,623,981 B2](https://patents.google.com/patent/US8623981B2/en), Nitrile rubbers (Lanxess) | Cols. 24–26, Tables 1–3 and Example series 1; col. 29, washing and Tables 8 and 9 | Patent; facts cited |
| C | [US 4,933,484](https://patents.google.com/patent/US4933484A/en), Reducing acrylonitrile in an aqueous vapour stream (Goodyear) | Cols. 3–8, with Examples 1–3 | Patent; facts cited |
| D | [US 5,708,132](https://patents.google.com/patent/US5708132A/en), Method for the production of nitrile rubber (Goodyear) | Cols. 7–8 as page scan; rest of the description as text | Patent; facts cited |
| E | [Environmental impact report, Ningbo Shunze Rubber, latex project, draft of May 2021](https://sevenkehu.oss-cn-hangzhou.aliyuncs.com/%E9%A1%BA%E6%B3%BD/0517%E5%AE%81%E6%B3%A2%E9%A1%BA%E6%B3%BD%E6%A9%A1%E8%83%B6%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B840%E4%B8%87%E5%90%A8%E7%BE%A7%E5%9F%BA%E4%B8%81%E8%85%88%E8%83%B6%E4%B9%B3%EF%BC%88%E6%B9%BF%E5%9F%BA%EF%BC%89%E9%A1%B9%E7%9B%AE%EF%BC%88%E5%BE%81%E6%B1%82%E6%84%8F%E8%A7%81%EF%BC%89.pdf) (in Chinese) | Printed pp. 4, 35, 41 (Tables 3.1-4 and 3.1-5), 45 (Fig. 3.3-2), 50 and 65 (steam supply condition). The process description and mass balance on pp. 42–44 are blacked out by the publisher; **nothing from them is used** | No licence stated; facts cited |
| F | [EPA-454/R-96-008](https://www.epa.gov/sites/default/files/2020-11/documents/butadien.pdf), Emissions from sources of 1,3-butadiene (1996) | Sections 5.4 and 5.6, pp. 5-20 to 5-23 and 5-36 to 5-42 | US government report |
| G | [US 3,899,459](https://patents.google.com/patent/US3899459A/en), Production of polychloroprene | Cols. 3–4, Example 1 | Patent; facts cited |
| H | [US 3,981,854](https://patents.google.com/patent/US3981854A/en), Chloroprene polymer isolation | Cols. 3–4, Latex A and B, Examples 1–4 | Patent; facts cited |
| J | [Saldívar-Guerra et al., *Processes* 2020, 8, 1508](https://doi.org/10.3390/pr8111508) | Text searched for NBR; parameter table and train description | CC BY 4.0 |
| K | [EU reference document on polymers, October 2006, French edition](https://aida.ineris.fr/sites/aida/files/documents-bref/pol_bref_1006_VF_0.pdf) | Printed pp. 126–130 (emulsion SBR, Tables 7.2 and 7.3) and 265–266 (best techniques). It has no NBR data | EU document; facts cited |
| L | [Rubber World, 20 May 2025](https://rubberworld.com/arlanxeo-and-tsrc-announce-the-inauguration-of-new-joint-venture-nbr-plant/) | Article | Trade press; facts cited |
| M | [European Rubber Journal, 19 May 2025](https://www.european-rubber-journal.com/article/2097409/arlanxeo-tsrc-relocate-nitrile-rubber-production-in-china) | Open part of the article; the rest is behind a paywall | Trade press; facts cited |
| N | [US 9,023,914 B2](https://patents.google.com/patent/US9023914B2/en), Nitrile rubbers and production thereof in organic solvents | Background and solvent list only | Patent; facts cited |
| O | [Roberts, *J. Res. Natl. Bur. Stand.* 44 (1950) 221](https://nvlpubs.nist.gov/nistpubs/jres/44/jresv44n3p221_A1b.pdf) | Table 1, p. 223, acrylonitrile | US government work |
| P | [Nelson et al., *J. Res. Natl. Bur. Stand.* 48 (1952), No. 4](https://nvlpubs.nist.gov/nistpubs/jres/048/4/V48.N04.A02.pdf) | Abstract and introduction, polybutadiene | US government work |
| Q | [Ullmann's, Rubber, 4. Emulsion Rubbers](https://doi.org/10.1002/14356007.o23_o01) | **Not accessed**; known only through the scope note in #1134 | No value taken |

Steam enthalpies are *calculated* with the IAPWS-IF97 equations. Library facts come from the `process.yaml` files of the named processes and the open LCI files named above.

Facts are restated in our own words with their source, and all balances are our own calculations. No text, table, figure or licensed-database value is reproduced. The patents' legal status and freedom to operate were not checked.
