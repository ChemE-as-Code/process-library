---
stage: design-brief/v1
issue: 1169
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: nonferrous metallurgy
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
---
# Primary zinc by roast-leach-electrowin

**Unreviewed discovery brief for [#1169](https://github.com/ChemE-as-Code/process-library/issues/1169) under trackers #306 and #174.** Priority P3. No process ID is reserved. Maturity and review are **not assessed**.

**Recommendation: model a roast-leach-electrowin plant that treats sulfide concentrate only, with hot acid leaching and jarosite precipitation.** Take cell-house, yield and energy data from Nyrstar Budel in the Netherlands, the best documented plant found. Take the matching concentrate and residue assays from the EU reference document (BREF).

Letters in brackets point to the [source register](#source-register). **ASSUMED** marks a value chosen here, *calculated* our own arithmetic, and **OPEN** a value without a usable source.

Main findings, per tonne of cast zinc:

- **Feed and acid.** 1.92 t of dry concentrate gives 1.75 t of sulfuric acid (*calculated*, as 100 % H₂SO₄).
- **Iron sets the waste.** 463 kg of jarosite takes 25 kg of zinc with it, the largest zinc loss (*calculated*).
- **Electricity is 4,100 kWh** at Budel [P, p. 12]. The same page gives 3,600 kWh for electrolysis, which fits the plant's cell data. Its 85 % share for the cells does not.
- **By-product routes need different residue treatment.** The germanium (#790) and indium (#793) briefs start from a fumed residue, which the jarosite route does not make.

## Product and boundary

| Decision | Reference case |
| --- | --- |
| Product | Special High Grade zinc ingot, at least 99.995 % Zn, EN 1179 grade Z1 |
| Purity limits | Pb and Cd 0.003 % each, Fe 0.002 %, Sn, Cu and Al 0.001 % each, 0.005 % for all six together [N1, p. 1] |
| **Functional unit** | **1,000 kg of cast ingot at the plant gate** |
| Gate in | Zinc sulfide concentrate at receipt, dry basis. Moisture is **OPEN** |
| Inside | Blending, roasting, gas cleaning and acid plant, leaching, iron precipitation, solution purification, electrowinning, zinc dust making, melting, casting, water treatment |
| Gate out | Ingot; sulfuric acid at the tank; lead-silver residue, copper residue and cadmium cake at the filters; jarosite at transfer to disposal |
| Outside | Mining and concentration, alloying (including galvanising grades), zinc oxide, cadmium refining (#773), germanium and indium recovery (#790, #793), the Waelz kiln (#1714) |

Zinc oxide is a downstream product. It needs its own entry that buys this metal, or a secondary feed.

## Industrial relevance

- **World:** about 13.8 Mt of refined zinc in 2025, a forecast that includes secondary metal [U]. The BREF gives the hydrometallurgical route about 90 % of output [B, p. 605]; the Budel study says 95 % [P, p. 8].
- **Budel:** 248,000 t of zinc in 2017 [P, p. 7]. Its flowsheet has all five steps of this brief [P, pp. 8–12].
- **Kokkola, Finland:** 294,000 t of zinc and 316,000 t of acid in 2023 [K, p. 20]. It leaches part of its concentrate directly [B, p. 610].
- **Auby, France:** 149,000 t of zinc and 160,000 t of acid in 2016. It sells cathodes and recovers indium [N2, p. 1].

The route is therefore commercially proven. The exact combination below, sulfide feed only with Budel's cell house, is **not** one plant.

## Route choices

| Step | Reference | Alternatives |
| --- | --- | --- |
| Sulfur removal | Fluidised bed roasting with an acid plant | Direct leaching avoids the roaster but leaves a sulfur residue. In the BREF it only extends a roasting plant [B, p. 610] |
| Leach residue | Hot acid leach, which dissolves zinc ferrite | Stop after the neutral leach and fume the residue. Average net energy then rises from 15.1 to 29.4 GJ/t [B, Table 6.18, p. 648] |
| Iron outlet | **Jarosite**, 0.35–0.80 t/t zinc | Goethite, 0.30–0.35 t/t. Haematite, 0.2 t/t, did not compete [B, p. 647] |
| Feed | Sulfide only, to match the issue scope | Up to 25 % secondary oxide in the roaster [B, p. 607]; up to 30 % at Budel [P, p. 8] |

**Why not Budel's own iron route?** Budel was run on low-iron concentrate and sold one combined leach product instead of storing an iron residue. The BREF calls such concentrate scarce [B, pp. 619, 647]. Budel is therefore the source for the common steps, not for the residue.

## Process sequence

| Step | Conditions |
| --- | --- |
| 1. Roasting | 900–1,000 °C, no fuel in normal operation. Gas with about 10 % SO₂ [B, p. 607] |
| 2. Gas cleaning and acid plant | Boiler, hot electrostatic precipitator, wet cleaning, mercury removal, then conversion to acid [B, pp. 607–608] |
| 3. Neutral leach | Calcine in spent electrolyte, pH about 5.5 at Budel [P, p. 11] |
| 4. Hot acid leach | Above 90 °C to dissolve ferrite [B, p. 616]. The solids left are the lead-silver residue |
| 5. Iron precipitation | Jarosite forms with ammonium or an alkali; calcine neutralises [B, p. 616]. Solution returns to step 3 |
| 6. Purification | Zinc dust removes copper and cadmium at 72 °C, then cobalt at 87 °C [P, p. 11] |
| 7. Electrowinning | 145 g/L Zn in, 45 g/L out, 47 °C, 630 A/m² [P, p. 11]. Lead anodes, aluminium cathodes. Spent acid returns to steps 3 and 4 |
| 8. Melting and casting | Induction furnaces, 560 °C [P, Figure 4, p. 9]. Dross is recycled |

## Screening balance

### Inputs

| Quantity | Value | Basis |
| --- | --- | --- |
| Concentrate, dry | 54 % Zn, 32 % S, 6.7 % Fe, 2.1 % Pb, 0.4 % Cu, 0.2 % Cd | [B, Table 6.3, p. 635]. The other 4.6 % is not assayed here |
| Jarosite | 27 % Fe, 5.5 % Zn, 4.9 % Pb, 0.2 % Cu, 0.06 % Cd | Same table |
| Lead-silver residue | 25 % Pb, 5 % Fe, 2.5 % Zn, 0.2 % Cd | Same table |
| Copper residue | 51 % Cu, 8 % Zn, 4 % Pb, 2 % S, 1.2 % Cd, 0.3 % Fe | Same table |
| Cadmium cake | 12 % Cd, 25 % Zn | Clarksville assay used in [#773](773-cadmium-recovery.md) |
| Sulfur recovered as acid | 93 % | Budel [N3, slide 14] |
| Acid used on site | 5 % | Budel [P, p. 15] |
| Cathode made into zinc dust | 4 % | Budel [N3, slide 14]. BREF range 1.5–6 % [B, p. 612] |
| Casting dross, all recycled | 1 % | Budel [N3, slide 14] |

**ASSUMED:** steady state; residue assays on a dry basis; ingot counted as pure zinc; Zn, Fe, Pb, Cu and Cd leave only in the product and the four solids; dust and dross percentages both refer to gross cathode. Losses to air, water and sludge are left out.

### Arithmetic

Five element balances fix five masses (*calculated*, kg per functional unit): concentrate **1,916.7**, jarosite **462.9**, lead-silver residue **68.2**, copper residue **13.2**, cadmium cake **27.2**.

| Element | In with concentrate | Ingot | Jarosite | Lead-silver residue | Copper residue | Cadmium cake |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Zn | 1,916.7 × 0.54 = 1,035.0 | 1,000.0 | 25.5 | 1.7 | 1.1 | 6.8 |
| Fe | × 0.067 = 128.4 | – | 125.0 | 3.4 | 0.0 | – |
| Pb | × 0.021 = 40.3 | – | 22.7 | 17.0 | 0.5 | – |
| Cu | × 0.004 = 7.7 | – | 0.9 | – | 6.7 | – |
| Cd | × 0.002 = 3.8 | – | 0.3 | 0.1 | 0.2 | 3.3 |

These five close by construction, so closure is no proof. **Zinc recovery is 1,000 / 1,035.0 = 96.6 %.** Budel reports about 98.5 % for leaching and purification on low-iron feed [N3, slide 14]. If the cadmium plant returned all the zinc in its cake, recovery would be 1,000 / (1,035.0 − 6.8) = 97.3 %.

**Sulfur**

1. In: 1,916.7 × 0.32 = 613.3 kg S.
2. To acid: 613.3 × 0.93 = 570.4 kg S. This is 570.4 × 64.07 / 32.06 = 1,139.9 kg SO₂.
3. Gross acid: 570.4 × 98.08 / 32.06 = **1,745 kg** as 100 % H₂SO₄. After 5 % own use, **1,658 kg** is for sale.
4. Not captured: 613.3 − 570.4 = 42.9 kg S. Some is sulfate that stays in the calcine.
5. Own acid returns 570.4 × 0.05 = 28.5 kg S to the plant.
6. Jarosite binds two sulfate per three iron: 125.0 / 55.85 × 2 / 3 × 32.06 = 47.8 kg S. Lead sulfate takes 2.6 kg and the copper residue 0.3 kg.
7. **OPEN residual:** 42.9 + 28.5 − 47.8 − 2.6 − 0.3 = **20.7 kg S**, or 3.4 % of the sulfur fed. Candidates are weak acid, effluent, sulfate bleed and stack gas. The BREF range of 0.2–4 kg SO₂ per tonne [B, Table 6.11, p. 639] covers at most 2.0 kg S of it. **Do not book the residual as an air emission.**

**Loops**

- **Zinc.** Gross cathode is 1,000 / (1 − 0.04 − 0.01) = 1,052.6 kg. Of this, 42.1 kg becomes dust that dissolves again in purification, and 10.5 kg is dross.
- **Electrolyte.** Gaining 100 g/L of zinc per pass needs 1,052.6 / 100 = 10.5 m³. The cells regenerate 1,052.6 × 98.08 / 65.38 = 1,579 kg of acid, which circulates and is not a purchase.

**Other open masses**

- 88 kg of the concentrate (4.6 %) is not assigned to an outlet. Silica probably leaves with the leach residues.
- Jarosite needs 125.0 / 55.85 / 3 = 0.75 kmol of ammonium or alkali. The choice of reagent and its excess are **OPEN**.
- Oxygen, water, gypsum, water-treatment sludge and total mass are **OPEN**.

### Sensitivity

Each case changes one input and keeps all other inputs at the base case (**ASSUMED**). Cases marked ASSUMED are test values chosen here, not plant data.

| Change | Status of the changed input | Concentrate, kg | Jarosite, kg | Gross acid, kg | Zinc recovery |
| --- | --- | ---: | ---: | ---: | ---: |
| Base case | Sources under [Inputs](#inputs) | 1,917 | 463 | 1,745 | 96.6 % |
| Fe 4 % in concentrate | **ASSUMED** | 1,898 | 261 | 1,728 | 97.6 % |
| Fe 10 % in concentrate | **ASSUMED** | 1,940 | 715 | 1,766 | 95.5 % |
| Zn 50 % in concentrate | Low end of 50–55 % at Budel [P, p. 12] | 2,076 | 501 | 1,890 | 96.3 % |
| 2 % Zn in jarosite | **ASSUMED** | 1,886 | 455 | 1,717 | 98.2 % |
| 300 kg of the zinc fed as oxide | **ASSUMED** | 1,342 | 324 | 1,222 | 97.6 % |

The oxide case treats the oxide as free of sulfur, iron and lead (**ASSUMED**). At 10 % Fe the sulfur residual turns slightly negative (−2.6 kg), so more acid would have to be returned.

### Checks against other data

| Quantity per tonne of zinc | This balance | Reported |
| --- | ---: | --- |
| Concentrate | 1.92 t | 1.3–1.8 t at a German plant that can also take oxide [B, Table 6.2, p. 634] |
| Sulfuric acid | 1.75 t gross, 1.66 t net | 1.2–1.7 t [B, Table 6.16, p. 646] |
| Jarosite | 0.46 t | 0.35–0.80 t [B, p. 647] |
| Copper residue | 13 kg | 9–13 kg [B, Table 6.34, p. 675] |
| Cadmium in cake | 3.3 kg | 3.2 kg of metal at Budel [P, p. 10] |

- **Budel's acid ratio varies between sources.** 276 / 239 = 1.15 t/t in 2008 [N4, slide 8], 1.2–1.4 in 2013 [N3, slide 14] and 375 / 248 = 1.51 in 2017 [P, pp. 7, 14]. Kokkola and Auby both give 1.07. Oxide feed and direct leaching lower the ratio, but the Budel spread is **OPEN**.
- **Budel's copper does not balance.** Its 16.1 kg of cake at 80 % Cu [P, p. 10] holds 12.9 kg Cu. Concentrate with 0.3 % Cu [P, p. 8] brings only about 6 kg. Other feeds or a wet basis may explain it. We do not use this figure.

## Energy

### Electricity

| Item | kWh per tonne of ingot | Status |
| --- | ---: | --- |
| **Whole plant, alternating current** | **4,100** | Budel [P, p. 12]. The company gives the same number as an industry average [N3, slide 15] |
| **Cells, as reported** | **3,600** | Budel, printed as 3.6 MWh per tonne of primary zinc [P, p. 12]. Direct or alternating current is not stated |
| Cells, direct current | 3,619 | *Calculated* from Budel's 3.9 V and 93 % current efficiency [P, p. 12] |
| Cells, alternating current | 3,731 | *Calculated* with a rectifier efficiency of 97 %, **ASSUMED** |
| Melting | 136 | *Calculated*, with a furnace efficiency of 80 %, **ASSUMED** |
| Roasting, acid plant, leaching, purification, pumps, cooling | **233–345 together** | *Calculated* remainder, consistent with Budel's cell data. The split by section is **OPEN** |
| *Not used:* cells as 85 % of the plant total | 3,485 | *Calculated* from the share in [P, p. 12]. Below the direct current demand, so inconsistent |
| *Not used:* remainder from that share | 479 | *Calculated*. Inconsistent scenario, **not an upper bound** |

- **Cells.** 2 × 96,485 / (65.38 × 3.6) × 3.9 / 0.93 = 3,438 kWh per tonne of cathode. Times 1.0526 t gross cathode gives 3,619.
- **Melting.** Heating to 560 °C with the property data in [N1, p. 1] takes (0.460 × 399 + 100 + 0.628 × 141) / 3.6 = 103 kWh/t. Then 103 × 1.0526 / 0.80 = 136.
- **Reported against calculated.** The study derives its 3.6 MWh/t from the same voltage and efficiency [P, p. 12]. It agrees with our 3,619 kWh of direct current per tonne of ingot, within rounding. It is therefore not an independent measurement. We read it as direct current per tonne of ingot (**ASSUMED**).
- **Supported remainder.** The low end uses the 97 % rectifier: 4,100 − 3,731 − 136 = 233. The high end is the limit of a rectifier without losses: 4,100 − 3,619 − 136 = 345. Both rest on the melting estimate and on 93 % current efficiency.
- **Remainder from the reported figure.** With 97 % rectifier efficiency, 3,600 / 0.97 = 3,711 leaves 253, inside the range. Read as alternating current, 3,600 leaves 364. That is 19 above the limit, which the rounding of 3.6 (± 50 kWh) can explain.
- **Inconsistent scenario, 479 kWh.** The 85 % share gives 3,485 for the cells and 4,100 − 3,485 − 136 = 479 for the rest. The cells would then draw less alternating current than the 3,619 of direct current they need, a rectifier efficiency of 104 %. That is impossible at Budel's stated voltage and efficiency. The share may be a rounded sector figure: the company gives it as an industry average [N3, slide 15]. **Do not use 479 for auxiliary power.** Measured rectifier input is needed, **OPEN**.
- **What the other 15 % covers.** The study assigns the other 15 % to melting and casting furnaces [P, p. 12]. The company says melting **and** rotating equipment [N3, slide 15]. The melting estimate supports the company.
- **Sector check.** The BREF average for plants with full residue leaching is 12,410 MJ for electrolysis and 2,357 MJ for other power [B, Table 6.18, p. 648]. That is 3,447 + 655 = 4,102 kWh/t. The total supports Budel's 4,100. The split is an average over several plants, so it does not support 479 at Budel.

### Heat and fuel

| Item | GJ per tonne of ingot | Status |
| --- | ---: | --- |
| Heat released by roasting ZnS | 7.0 | *Calculated*: 1,035.0 / 65.38 × 0.440. Iron sulfides add more |
| Steam raised, 1.7–2.0 t | 4.8–5.6 | Steam mass from [B, Table 6.16, p. 646], given there as an upper range. Heat *calculated* for 42 bar and 420 °C [P, Figure 4, p. 9] and feed water at 105 °C, **ASSUMED** |
| Low-grade heat at 60–80 °C, rejected | 3.4 | *Calculated* from 30 MW at Budel [P, p. 16] over 8,760 h (**ASSUMED**) and 277,400 t/a |
| Natural gas | 0.44–1.1 | Budel [P, p. 10]. Backup steam, hydrogen for water treatment, ingot cooling |
| Diesel oil | 0.08–0.11 | Budel [P, p. 10]. Restart of roasters and acid plant |

The BREF prints 440 kJ/mol beside an equation for two ZnS [B, p. 607]. We read it as per mole of ZnS (**ASSUMED**). Read the other way, roasting would release 3.5 GJ, less than the steam takes up.

At Budel the roaster and gas-cooling steam goes to the leaching plant [P, p. 8]. Whether steam is left for export is **OPEN**.

### Direct CO₂

Budel reports 133 kg per tonne of zinc. Between 46 and 77 % of it comes from **carbon in the concentrate**, not from fuel [P, pp. 10, 16]. The US EPA counts an electrolytic plant as having no process emissions [E, Table 1, p. 2]. A model should carry a carbon assay of the concentrate. The IPCC guidelines could not be opened and are not used.

## Co-products and allocation

**This is a decision for the future entry. Nothing is decided here.** The [system model](../system-model.md#2-multi-functionality) sets the order.

| Stream | kg per tonne of ingot | Question |
| --- | ---: | --- |
| Sulfuric acid, net | 1,658 | Main co-product |
| Lead-silver residue | 68 | Co-product if a lead smelter pays for it, otherwise a waste |
| Copper residue | 13 | Below 1 % of output mass |
| Cadmium cake | 27, with 3.3 Cd | About 1 % of output mass. Sold, refined or stored |
| Jarosite | 463 | Waste to disposal |
| Steam | **OPEN** | Exergy rule, if exported |

1. **Subdivision.** The acid plant could be separated from the zinc line. The cut is not neutral, because gas cleaning is needed for the roaster to run at all. Solution purification raises the same question for cadmium (#773).
2. **Physical relationship.** None is clear for zinc and acid.
3. **Price rule.** Budel's acid sold at 10–30 EUR/t while zinc stood near 2,500 USD/t [P, pp. 14–15]. The ratio is about 80 to 250 without currency conversion (*calculated*), far above the limit of 5. The rule would point to economic allocation.
4. **Why it matters.** Between zinc and acid alone, acid would carry 1,658 / 2,658 = 62 % by mass, but only about 1–2 % by value (*calculated* from the same prices).
5. **A published sector rule** would override this. None was checked, **OPEN**.

## Interfaces to related briefs

| Brief | What it would take from a zinc entry |
| --- | --- |
| [Cadmium #773](773-cadmium-recovery.md) | The cadmium cake. One tonne of cadmium there needs 8,983 kg of cake, so about 330 t of zinc output (*calculated*). It returns zinc sulfate liquor, which this balance does not credit |
| [Germanium #790](790-germanium-recovery.md) | The germanium-bearing leach residue. At that brief's **ASSUMED** 120 g/t, the concentrate brings 0.23 kg Ge per tonne of zinc. It needs fuming, so it fits the pyrometallurgical variant |
| [Indium #793](793-indium-recovery.md) | Waelz oxide from the plant's own neutral leach residue. Also the pyrometallurgical variant. Indium in the concentrate is **OPEN** |
| [Waelz oxide #1714](1714-waelz-oxide.md) | Nothing. It would supply washed oxide as part of the feed, which lowers acid and jarosite |
| [Primary lead #1063](1063-primary-lead.md) | The lead-silver residue, 68 kg with 17 kg Pb. Zinc-bearing slag fume could come back |

**A zinc entry needs a second residue variant before #790 or #793 can use it.** In the jarosite case germanium and indium spread over jarosite and lead-silver residue in unknown shares.

**In the library.** `sulfuric-acid-1` burns sulfur, so it can inform the converter and absorber but not smelter gas cleaning. The open activity `zinc` in `lci/open/chemicals-feeds-w7.yaml` is one climate figure for the global mix. It is not a check on this route and gives no split by step.

## Hazards and emissions to design for

- **Sulfur dioxide and acid mist** from the roaster line, the acid plant and the cells.
- **Arsane and stibane** can form in purification. The EU level for their sum is 0.5 mg/Nm³, with 1 mg/Nm³ for zinc and below 10 mg/Nm³ for sulfuric acid [D, BAT 114].
- **Hydrogen** forms from zinc dust in acid solution and needs ventilation and monitoring [B, p. 614].
- **Jarosite is classed as hazardous waste** because cadmium, lead and arsenic can leach from it [B, p. 645]. Stabilisation with cement is one listed treatment [D, BAT 118].
- **Mercury** from gas cleaning leaves as a separate residue [B, p. 646].

This list is not complete and makes no statement on compliance.

## Open points

| Missing | Why it matters |
| --- | --- |
| One plant's matched feed, product and residue data for one year | The balance joins typical assays with Budel yields |
| Concentrate moisture, carbon, silica, mercury, germanium and indium | Dryer duty, CO₂, residue mass, minor metals |
| Measured cell-house input and power by section | Replaces the 233–345 kWh estimate for auxiliary power and settles the 85 % share |
| Outlet of the 20.7 kg sulfur residual | Emissions, effluent and gypsum |
| Water balance and evaporative cooling | The electrolyte cooling also closes the plant water balance |
| Jarosite reagent, flux, lime, strontium or manganese additions, anode wear | Not quantified in any source read |
| Full BREF plant data for jarosite plants in operation | Tests the 5.5 % Zn in jarosite, the most important loss |
| Allocation decision with #773 | Sets the burden of zinc, acid and cadmium cake |

**Next deliverable:** a block flow diagram and stream table for the reference case, with the sulfur and water balances closed. A person should first confirm the jarosite route and the sulfide-only feed.

<details>
<summary>Script for the element balance</summary>

```python
def solve(a, b):                                  # Gauss-Jordan
    n = len(b); m = [r[:] + [v] for r, v in zip(a, b)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(m[k][i])); m[i], m[p] = m[p], m[i]
        for k in range(n):
            if k != i:
                f = m[k][i] / m[i][i]; m[k] = [u - f*v for u, v in zip(m[k], m[i])]
    return [m[i][n] / m[i][i] for i in range(n)]

def case(zn=.54, fe=.067, s=.32, zn_jar=.055, oxide_zn=0.0):
    # unknowns: concentrate, jarosite, lead-silver residue, copper residue, cadmium cake
    a = [[zn, -zn_jar, -.025, -.08, -.25],        # Zn
         [fe, -.27, -.05, -.003, 0],              # Fe
         [.021, -.049, -.25, -.04, 0],            # Pb
         [.004, -.002, 0, -.51, 0],               # Cu
         [.002, -.0006, -.002, -.012, -.12]]      # Cd
    x, jar, pbag, cu, cd = solve(a, [1000 - oxide_zn, 0, 0, 0, 0])
    acid_s = .93*s*x
    s_jar = .27*jar/55.845*2/3*32.06; s_pb = .25*pbag/207.2*32.06
    residual = s*x - acid_s + .05*acid_s - s_jar - s_pb - .02*cu
    return dict(conc=x, jarosite=jar, pbag=pbag, cu_res=cu, cd_cake=cd,
                recovery=1000/(zn*x + oxide_zn), acid=acid_s/32.06*98.079, s_residual=residual)

# Sensitivity inputs are ASSUMED, except zn=.50 [P, p. 12].
for kw in ({}, {"fe": .04}, {"fe": .10}, {"zn": .50}, {"zn_jar": .02}, {"oxide_zn": 300}):
    print(kw, {k: round(v, 4) for k, v in case(**kw).items()})
```

</details>

## Source register

Read on 2026-12-30. Facts are restated in our own words. No table, figure or text is copied.

| Key | Source and locator | Read status | Used for | Reuse terms |
| --- | --- | --- | --- | --- |
| B | European Commission JRC (2017), [Non-Ferrous Metals BREF](https://publications.jrc.ec.europa.eu/repository/handle/JRC107041), read in the [archived PDF](https://web.archive.org/web/20210525024410/https://publications.jrc.ec.europa.eu/repository/bitstream/JRC107041/kjna28648enn.pdf) | §§6.1.1.3 and 6.2, parts of §6.3.1.2.7, printed pages as cited | Route, assays, residues, steam, sector energy | Reproduction authorised with acknowledgement. Some tables credit UBA or the International Zinc Association; only single facts used |
| P | Kortes and van Dril, PBL and ECN part of TNO (2019), [Decarbonisation options for the Dutch zinc industry](https://www.pbl.nl/sites/default/files/downloads/pbl-2019-decarbonisation-options-for-the-dutch-zinc-industry_3731.pdf), no. 3731 | pp. 7–16. Reviewed by the operator, authors responsible | Budel process, electricity, fuel, by-products, prices, CO₂ | Parts may be reproduced with the source stated |
| N1 | Nyrstar (2022), [Budel SHG datasheet](https://www.nyrstar.com/cdn/0c723765-6777-4dc9-873a-89d31079b4a5/-/inline/no/technical-datasheet-shg-budel-2022.pdf), p. 1 | Page 1 | Grade, purity limits, heat capacities | Operator copyright; facts only |
| N2 | Nyrstar (2017), [Auby fact sheet 2016](https://minedocs.com/17/Auby_FactSheet_2016.pdf), p. 1 | Page 1 | Output of zinc and acid | Operator copyright; facts only |
| N3 | Nyrstar (2013), [Budel field trip slides](https://www.nyrstarnv.be/~/media/Files/N/Nyrstar-IR/results-reports-and-presentations/english/2013/metal-bulletin-17th-zinc-conference-budel-field-trip-06052013.pdf), slides 14–15 | Slides 1–16 | Yields, recycle rates, electricity split | Operator copyright; facts only |
| N4 | Nyrstar (2009), [Budel analyst visit slides](https://www.nyrstarnv.be/~/media/Files/N/Nyrstar-IR/results-reports-and-presentations/english/2009/budel-analyst-site.pdf), slide 8 | Slides 5–17 | Acid and metal output in 2008 | Operator copyright; facts only |
| K | Boliden, [Annual and Sustainability Report 2023, Operations](https://investors.boliden.com/sites/boliden-ir/files/files/annual-report/2-Operations_Boliden-Annual-and-Sustainability-Report-2023.pdf), p. 20 | Site overview only | Kokkola output | Operator copyright; facts only |
| U | USGS, [Mineral Commodity Summaries 2026: Zinc](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-zinc.pdf), Events and Trends | In full | World output | US public domain |
| E | US EPA (January 2009), [Zinc production technical support document](https://19january2021snapshot.epa.gov/sites/static/files/2015-07/documents/zincproductiontsd.pdf), Table 1, p. 2 | pp. 2–3 | Process CO₂ status of an electrolytic plant | US government report; facts only |
| D | [Commission Implementing Decision (EU) 2016/1032](https://eur-lex.europa.eu/eli/dec_impl/2016/1032/oj), BAT 113–130 | [legislation.gov.uk copy](https://www.legislation.gov.uk/eudn/2016/1032/annex) | Emission levels, residue treatment | Official text; facts only |

**Leads only, no value used:** Ullmann's *Zinc* (doi 10.1002/14356007.a28_509.pub2), known here only through the scope notes on #1169; the USLCI and ProBas listings named in the issue; and the IPCC 2006 Guidelines, Volume 3, Chapter 4, whose server refused access. No licensed database was opened.
