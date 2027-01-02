---
stage: design-brief/v1
issue: 1108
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
    document: 1108-lithium-ion-battery-recycling.md
    issue: 1108
    author: claude
  sha256: d485fb841ca40e46cfa35a0e33fce096f64f735285b653423979998382980909
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: 'Product and gate sets the functional unit: 1,000 kg of dry NMC black mass treated.
          No plant capacity is chosen; the Scale table only lists other plants.'
      feeds:
        state: present
        evidence: Product and gate gives the black mass assay (16.8% Ni, 6.7% Co, 6.5% Mn, 3.8% Li, rest
          listed). Streams gives acid, peroxide, caustic, soda ash, water and solvent make-up per tonne.
      product_grade_state:
        state: present
        evidence: Product and gate names nickel sulfate hexahydrate, cobalt sulfate heptahydrate and lithium
          carbonate. Battery-grade impurity limits are left open and the balance takes the salts as pure.
      route:
        state: present
        evidence: Route decision selects sulfuric acid leaching with solvent extraction and rejects smelting
          as reference. Flowsheet orders nine steps from leach to bleed.
      boundary:
        state: present
        evidence: Product and gate runs from black mass receipt to salts, sodium sulfate recovery and
          vent scrubbing. Shredding, pyrolysis, cathode making and graphite upgrading are outside.
      assumptions:
        state: present
        evidence: 'Inputs to the calculation marks the assumed values: recipe transfer to this feed, recoveries
          of 95% Ni and Co and 92% Li, loss split, solvent loading and a 0.7% loss per pass.'
      comparison:
        state: present
        evidence: Route decision compares smelting at Hoboken (7,000 t/a) and its metal split, and the
          solvent table sets 274 kg/t make-up against two design studies at 244 and 475 kg/t.
      target:
        state: present
        evidence: Open points names a water and sodium sulfate balance with liquor strength per extraction
          step, wash and condensate reuse, and evaporation per tonne.
    consistency:
      confirmed: true
      evidence: Recomputed all reagent amounts from the assay, every output stream, the four solvent circuits,
        the recovery cases, the smelter flux ratio and the scale ratios. Inputs and outputs both come
        to 6,626 kg and the printed values reproduce within rounding. Feed, route, products and boundary
        describe the same plant.
    sources:
      confirmed: false
      evidence: 'Confirmed: [4] 95% Ni and Co and 92% Li recovery; [7] 35,000 t/a plan, 12% moisture,
        bleed solids, crud and air emissions; [8] construction pause; [9] 15,000 tons a year, both electricity
        figures, water demand and reagents; [15] 30% extractant, 99.5% and 99.8% efficiencies, 0.1% oxime
        loss and Table 13 make-up. [1]: only the landing page was read. [18]: only the abstract, whose
        60 °C and 3 h belong to a case without peroxide. Not read: [2], [6], [11] (HTTP 403); [3], [10]
        (rate limit); [5], [13] (empty response); [14], [16], [17] (robots rule). The latent heat from
        [12] is unchecked.'
    open:
    - 'Sources not read: [2] (HTTP 403) carries the whole feed assay; [3] (rate limit) the leach recipe;
      [11] (HTTP 403) the extraction order and pH values; [1] (landing page only) the route shares above
      90% and about 5%; [17] (robots rule) the 40 t trial; [10] (rate limit) and [6] (HTTP 403) the smelting
      case; [5] and [13] (empty responses) the legal status and recovery targets; [14] and [16] (robots
      rule) the simulated yields and a make-up check; [18] (abstract only) the 30 kg batch and the use
      of peroxide; [12] the latent heat. Needed: a reading of each cited passage, first [2], [3] and [11],
      which define the balance and flowsheet.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Leach tests on a nickel-rich feed, which set acid and peroxide dose.
    - Fluorine and phosphorus balance, product impurity limits and solvent clean-up.
    - Metered steam and electricity, and allocation between the salts.
---
# Lithium-ion battery recycling: battery salts from NMC black mass

[Issue #1108](https://github.com/ChemE-as-Code/process-library/issues/1108) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
**Unreviewed discovery brief. No process ID reserved.** Library priority P3.
Maturity not assessed.

**Proposal: leach bought-in nickel-manganese-cobalt (NMC) black mass in sulfuric acid, separate the metals by solvent extraction, and sell nickel sulfate, cobalt sulfate and lithium carbonate.** Smelting whole cells is the rejected route and stays a named variant.

Numbers in brackets point to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated* marks our own arithmetic, and **OPEN** marks missing data.

What the evidence supports:

- **Route: settled.** Hydrometallurgy held over 90% of world battery recycling capacity in 2023 [1, p. 56].
- **Demonstrated scale: 40 t of black mass in a 12-month trial**, at Electra's refinery in Ontario [17]. It made a mixed nickel-cobalt hydroxide, not separate sulfates. The larger tonnages in this brief are plans or capacity (see [Scale](#scale-demonstrated-proposed-and-aggregate)).
- **Mass balance: usable for screening.** It joins a measured feed assay [2] to a laboratory leach recipe [3] and an assumed recovery [4]. We found no matching set from one plant.
- **Sodium sulfate is the largest product by mass**, at about 1.5 t per tonne of black mass (*calculated*). It decides the water and energy design.
- **Solvent: about 40 t circulates per tonne of black mass, and 274 kg of it is replaced** (*calculated* from **ASSUMED** loading and loss rates). Measured plant consumption is **OPEN** (see [Solvent](#solvent-circulation-and-make-up)).
- **Energy: OPEN.** The two public figures we found cannot be used for design (see [Energy and water](#energy-and-water)).

## Product and gate

| Item | Proposal | Status |
| --- | --- | --- |
| Feed | 1,000 kg dry NMC black mass: 16.8% Ni, 6.7% Co, 6.5% Mn, 3.8% Li, 0.5% Al, 0.9% Fe, 0.9% Cu, 63.9% other (oxygen, graphite, organics) | Industrial sample made by dry shredding and sieving, no heat treatment [2, §2.1, Table 1] |
| Main products | NiSO4·6H2O, CoSO4·7H2O, Li2CO3 | Choice of hydrates **ASSUMED** |
| Other outputs | MnSO4·H2O, copper sulfate, anhydrous Na2SO4, graphite residue | Whether each is sold is **OPEN** |
| Product purity | Battery-grade limits for Na, Ca, Fe, Cu, Zn, F and organics | **OPEN**. The balance treats the salts as pure |
| Functional unit | 1,000 kg dry black mass treated | Choice. For 1 t of nickel recovered, multiply by 6.266 (*calculated*, 1,000 / 159.6) |

**Inside the gate:** black mass receipt, leaching, purification, solvent extraction, crystallisation, sodium sulfate recovery and vent scrubbing.

**Outside:** collection, transport, discharge, dismantling, shredding, black mass drying or pyrolysis, cathode synthesis, and upgrading of graphite.

EU rules class black mass as an intermediate fraction. The metals in it count as recovered only after further processing [5, Annex, definition of black mass]. A shredding plant alone therefore does not meet the recovery targets, which supports setting the gate at salts.

## Route decision

| | Hydrometallurgy | Smelting, then hydrometallurgy |
| --- | --- | --- |
| Share of world capacity, 2023 | Over 90% [1, p. 56] | About 5% [1, p. 56] |
| Capacity (not output) | World material recovery capacity of all routes was 2,100 kt/a of cell equivalent [1, p. 55], so over 1,890 kt/a (*calculated*) | Umicore, Hoboken, Belgium: 7,000 t/a of batteries [6, "Recycling of End-Of-life Li-Ion Batteries"] |
| Feed | Black mass, with limits on impurities such as Cu and Al [1, p. 54] | Cells, modules or black mass with little pretreatment [1, p. 53] |
| Lithium | Recovered in the same plant | Goes to slag and dust (below) |
| Graphite | Leaves as a filter residue [7, p. 8] | Burnt [1, p. 53] |
| Decision | **Reference case** | Rejected as reference, kept as a variant |

### Scale: demonstrated, proposed and aggregate

Only the first group shows that a plant ran.

| Kind | Plant or total | Scale | What it shows |
| --- | --- | --- | --- |
| **Demonstrated** | Electra Battery Materials, refinery complex in Ontario, Canada. Trial from December 2022 through 2023 | 40 t of black mass processed, about 28 t of mixed hydroxide shipped [17] | Semi-continuous hydrometallurgical operation at plant scale, as reported by the operator |
| **Demonstrated** | LIFE DRONE pilot plant, Italy | 30 kg of black mass per leach batch [18, §2.1.1] | Leaching with sulfuric acid and peroxide at 60 °C for 3 h, then purification with caustic |
| **Demonstrated, tonnage not given** | Redwood Materials, Nevada, 2021 | Called industrial scale; no throughput in the article [4, "Methodology"] | Operating data for a route that combines reductive calcination with hydrometallurgy |
| **Proposed** | Li-Cycle, Rochester, New York | Up to 35,000 t/a of black mass [7, Appendix report of July 2021, p. 1] | A plan. Construction was later paused [8]. Present status is **OPEN** |
| **Proposed** | Cirba Solutions, Lancaster, Ohio | 15,000 US tons a year of black mass, or 13,608 t/a [9, p. 9] | A plan for nickel, cobalt and manganese sulfates and lithium carbonate |
| **Aggregate capacity** | World, hydrometallurgy, 2023 | Over 1,890 kt/a of cell equivalent (*calculated* above) | Installed capacity of many plants, not output, and counted in cells, not black mass |

**What the Electra trial does and does not prove.** Its products included nickel-cobalt mixed hydroxide and lithium carbonate [17]. The release does not mention solvent extraction or separate nickel and cobalt sulfates. It therefore supports leaching, precipitation and lithium recovery from black mass, but not the solvent extraction steps of the flowsheet below (2 and 4 to 6) or the sulfate crystallisers. It gives a total, not a design rate. Spread over the 12 months, 40 t is about 40 t/a, so the Lancaster plan is about 340 times larger and the Rochester plan 875 times (*calculated*).

**Still OPEN:** the measured output of a named plant that runs the whole proposed route to separate sulfates.

**Capacity is not output.** China could fill only about 20% of its capacity with domestic material in 2023, even if all of it were collected [1, p. 65].

### Why smelting is not the reference

A Umicore patent reports one charge in a furnace of 1.5 m diameter at about 1450 °C, run on oxygen without added coke or gas [10, col. 4 l. 26–46]. Our check of its Table 1 [10, cols. 3–6]:

| Metal | In charge, kg | In alloy | In slag | In flue dust |
| --- | ---: | ---: | ---: | ---: |
| Co | 171.3 | 96% | 3% | 1% |
| Ni | 88.8 | 99% | 1% | 1% |
| Li | 25.8 | 0% | 86% | 14% |

Shares are *calculated* from the printed masses and assays. The patent prints 98% for nickel in alloy, and the nickel row sums to 101% through rounding. **Do not use the iron assay of the alloy.** At the printed 27.8% the alloy would hold 103 kg of iron from a charge with 51 kg, and the alloy assays would sum to 113.5%.

Three reasons follow:

1. The smelter's product is an alloy. It still needs leaching and solvent extraction to give battery salts [1, p. 54].
2. No lithium reaches the alloy in this example. Newer processes are reported to recover it from flue dust [1, p. 54], and one review says that Umicore's process recovers most of it [6, "Recycling of End-Of-life Li-Ion Batteries"]. A measured yield from a running plant is **OPEN**.
3. The charge needed 0.40 kg of sand and limestone per kg of lithium-ion material (*calculated*, 394 / 983), which leaves as slag.

Smelting remains attractive where cells arrive mixed or undismantled, because it needs little pretreatment [1, pp. 53–54]. An older shaft-furnace route used coke at 30–40% of the feed [10, col. 1 l. 46–48].

## Flowsheet

The separation order follows a published flowsheet for NMC black mass [11, Fig. 5 and Conclusion]. Its pH values come from laboratory tests with synthetic solutions. The Lancaster plan lists several of the same reagents: sulfuric acid, hydrogen peroxide, D2EHPA and Cyanex 272 [9, pp. 47–48].

1. **Leach** with sulfuric acid and hydrogen peroxide. The recipe used below was run at 90 °C for 3 h [3, Example 2]. Peroxide reduces the trivalent metals so that they dissolve. Filter off graphite.
2. **Extract copper** with an oxime (Acorga M5640) at pH 1.5 [11].
3. **Precipitate aluminium** with caustic at pH 4.6 [11]. We assume that iron leaves here too.
4. **Extract manganese** with D2EHPA at pH 4.6 [11].
5. **Extract cobalt** with Cyanex 272 at pH 4.8, leaving nickel [11].
6. **Extract nickel** with Cyanex 272 at pH 6.3 [11].
7. **Strip** each loaded organic with sulfuric acid and crystallise the sulfate.
8. **Crystallise sodium sulfate**, then **precipitate lithium carbonate** with soda ash. This order follows the Rochester plan [7, p. 9].
9. **Bleed** a small stream to control impurities, evaporate it to a solid, and reuse the condensate [7, p. 9].

**Named variants:** mixed nickel-cobalt hydroxide instead of separate sulfates, which avoids the nickel and cobalt strip acid; lithium removed first; LFP black mass, which has no nickel or cobalt and needs its own brief.

## Screening balance

**Basis: 1,000 kg dry black mass.** Atomic masses are from [12].

### Inputs to the calculation

| Quantity | Value | Status |
| --- | --- | --- |
| Sulfuric acid to leach | 1,050 kg as H2SO4 | [3, Example 2]: 300 g of 35% acid per 100 g |
| Peroxide to leach | 152.5 kg as H2O2, in 50% solution | [3, Example 2]: 30.5 g of 50% solution per 100 g |
| Water with the leach acid | 1,950 kg | [3, Example 2] |
| Transfer of that recipe to this feed | Same kg per kg | **ASSUMED**. The patent's black mass is rich in cobalt, not nickel |
| Overall recovery, Ni and Co | 95% | Value used in a life cycle study of industrial recycling [4, "Defining functional units"]. Applied here from black mass to salt: **ASSUMED** |
| Overall recovery, Li | 92% | As above |
| Overall recovery, Mn | 95% | **ASSUMED** equal to Ni |
| Where Ni, Co and Mn are lost | 2% undissolved, 3% in the hydroxide cake | **ASSUMED** |
| Al, Fe and Cu | Metallic in the feed, dissolve fully; Al and Fe to cake, Cu to sulfate | **ASSUMED** |
| Ni, Co and Mn | Trivalent, as LiMO2. Lithium above that ratio counted as Li2O | **ASSUMED** |
| Caustic | 50% solution | **ASSUMED** |
| Solvent | 30 wt% extractant in kerosene-type diluent, loaded to half its capacity, 0.7% lost per pass (0.1% for the oxime) | **ASSUMED**, see [Solvent](#solvent-circulation-and-make-up) |
| Soda ash and strip acid | Exact stoichiometry, no excess | **ASSUMED**. Real excess is **OPEN** |

### Reactions

M stands for Ni, Co and Mn together.

```text
Leach, peroxide     2 LiMO2 + 3 H2SO4 + H2O2 → Li2SO4 + 2 MSO4 + 4 H2O + O2
Leach, metal        2 M(III) + Cu → 2 M(II) + Cu(II)     (Al and Fe likewise, to +3)
Lost peroxide       2 H2O2 → 2 H2O + O2
Extract and strip   MSO4 + 2 NaOH + H2SO4 → MSO4 (pure) + Na2SO4 + 2 H2O
Impurities          Al2(SO4)3 + 6 NaOH → 2 Al(OH)3 + 3 Na2SO4     (Fe likewise)
Lithium             Li2SO4 + Na2CO3 → Li2CO3 + Na2SO4
```

### Reagent arithmetic

In kmol, the feed holds Ni 2.8623, Co 1.1369, Mn 1.1832 (together 5.1824), Li 5.4747, Al 0.1853, Fe 0.1612 and Cu 0.1416. Of the 5.1824, 98% dissolves, which is 5.0787, together with 5.3711 of Li.

- **Acid bound as sulfate:** 5.0787 + 5.3711/2 + 1.5 × (0.1853 + 0.1612) + 0.1416 = 8.426 kmol. The dose is 1,050 / 98.078 = 10.706 kmol, so 2.280 kmol stays free and must be neutralised.
- **Peroxide needed:** the metals supply 3 × 0.1853 + 3 × 0.1612 + 2 × 0.1416 = 1.323 kmol of electrons. The rest needs (5.0787 − 1.3227) / 2 = 1.878 kmol, or 63.9 kg. The remaining 88.6 kg of the dose decomposes.
- **Caustic:** free acid 2 × 2.280, impurities 3 × 0.1853 + 3 × 0.1612 + 2 × 0.1416, and dissolved M 2 × 5.0787, together 16.040 kmol or 641.6 kg.
- **Strip acid:** 0.95 × 5.1824 + 0.1416 = 5.065 kmol, or 496.8 kg.
- **Soda ash:** 0.92 × 5.4747 / 2 = 2.518 kmol, or 266.9 kg.
- **Sodium sulfate:** 16.040 / 2 + 2.518 = 10.539 kmol, or 1,496.9 kg.

### Solvent circulation and make-up

The solvent is an extractant dissolved in a diluent. It loads metal, is stripped with acid and returns. Three quantities must be kept apart:

- **Circulating solvent** is the flow through the extraction circuits. It is not a purchase and does not cross the gate.
- **Net make-up** replaces what is lost. Only this enters the stream balance.
- **First fill** is the stock held in the plant. It depends on plant size and residence time and is **OPEN**.

| Input | Value | Status |
| --- | --- | --- |
| Metal extracted | Copper 0.1416, manganese 1.1240, cobalt 1.0801, nickel 2.7192 kmol | *Calculated*, the amounts stripped above |
| Extractant at full loading | 4 mol per mol of Mn, Co or Ni; 2 mol of oxime per mol of Cu | **ASSUMED**, usual complex stoichiometry |
| Loading reached | 50% of that | **ASSUMED** |
| Molar mass, kg/kmol | D2EHPA 322.43, Cyanex 272 290.43, oxime 263.38 | *Calculated* from [12]. Oxime taken as 5-nonylsalicylaldoxime; commercial grades counted as pure (**ASSUMED**) |
| Solvent strength | 30 wt% extractant, 70 wt% kerosene | Design value in [15, p. 35], applied here to every circuit: **ASSUMED** |
| Loss per pass, D2EHPA and Cyanex 272 circuits | 0.7% of extractant and diluent alike | **ASSUMED**, from the model efficiencies in [15, p. 35]: 1 − 0.995 (centrifuge) × 0.998 (stripping) |
| Loss per pass, copper circuit | 0.1% | **ASSUMED**, as in [15, p. 34] |

For example, nickel needs 2.7192 × 4 / 0.50 × 290.43 = 6,318 kg of Cyanex 272, carried in 6,318 × 70/30 = 14,742 kg of diluent. Of this, 0.7% is lost.

| Circuit, kg per 1,000 kg black mass | Extractant circulating | Diluent circulating | Extractant make-up | Diluent make-up |
| --- | ---: | ---: | ---: | ---: |
| Copper, oxime | 149 | 348 | 0.1 | 0.3 |
| Manganese, D2EHPA | 2,899 | 6,765 | 20.3 | 47.4 |
| Cobalt, Cyanex 272 | 2,509 | 5,855 | 17.6 | 41.0 |
| Nickel, Cyanex 272 | 6,318 | 14,742 | 44.2 | 103.2 |
| **Total** | **11,876** | **27,710** | **82.2** | **191.9** |

So **39,586 kg circulates and 274.1 kg is bought**, a ratio of 144 to 1. At steady state the stock does not change, so 274.1 kg also leaves. We assume that all of it leaves with the aqueous liquors, as droplets or dissolved. The split between liquors, crud, vent and degradation is **OPEN**. It includes 8.5 kg of phosphorus from the extractants (*calculated*), which must be kept out of the salts.

| Case | Extractant make-up, kg | Diluent make-up, kg | Total, kg |
| --- | ---: | ---: | ---: |
| Low: 0.1% lost in every circuit (**ASSUMED**) | 11.9 | 27.7 | 39.6 |
| **Reference** | **82.2** | **191.9** | **274.1** |
| Loading 25% instead of 50% | 164.5 | 383.8 | 548.2 |
| Dutch design study [15, Table 13] | 73.7 | 170.0 | 243.7 |
| Canadian design study [16, Table 2] | 55 | 420 | 475 |

The last two rows are *calculated* from printed make-up flows: [15] at 6,000 t/a and [16] at 2 t/h of black mass. Both are models with other flowsheets, not plant records. They agree with the reference only in order of magnitude, and the comparison with [15] is not independent because we took its loss rate.

**The reference loss may be too high for a real plant.** The Rochester plan expects 12 t/a of volatile organics and about 5 US tons a year of crud [7, pp. 12, 25]. At 35,000 t/a these are 0.34 and 0.13 kg per tonne of black mass (*calculated*). They do not cover solvent carried in liquors. Solvent recovered from the liquors and returned would lower the make-up.

### Streams

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Black mass, dry | 1,000.0 | NiSO4·6H2O | 714.7 |
| H2SO4 to leach | 1,050.0 | CoSO4·7H2O | 303.6 |
| H2SO4 to strip | 496.8 | Li2CO3 | 186.1 |
| H2O2 | 152.5 | MnSO4·H2O | 190.0 |
| NaOH | 641.6 | Copper as CuSO4·5H2O | 35.4 |
| Na2CO3 | 266.9 | Na2SO4, anhydrous | 1,496.9 |
| Water with leach acid | 1,950.0 | Li2SO4 in bleed solids | 18.4 |
| Water with peroxide | 152.5 | Graphite and other inert solids | 470.8 |
| Water with caustic | 641.6 | Undissolved oxide in that residue | 10.0 |
| D2EHPA make-up | 20.3 | Hydroxide cake, dry | 46.0 |
| Cyanex 272 make-up | 61.8 | Oxygen to vent | 101.8 |
| Oxime make-up | 0.1 | Water, by hydrogen balance | 2,778.1 |
| Diluent make-up | 191.9 | Lost extractant, in liquors | 82.2 |
| | | Lost diluent, in liquors | 191.9 |
| **Total** | **6,625.9** | **Total** | **6,625.9** |

Residual (in − out): **0.0 kg**. Rows are rounded. Every output except the lost solvent comes from the reactions above, and none is found by mass difference of the whole balance. Lost solvent is set equal to make-up, because the stock is constant, and takes no part in the reactions. The 39,586 kg of circulating solvent is internal and not listed. The closure checks our arithmetic only. It does not confirm the recoveries or the solvent loss.

### Element balance

| kg | In feed | Product | Leach residue | Hydroxide cake | Bleed solids | Out |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Ni | 168.00 | 159.60 | 3.36 | 5.04 | 0 | 168.00 |
| Co | 67.00 | 63.65 | 1.34 | 2.01 | 0 | 67.00 |
| Li | 38.00 | 34.96 | 0.72 | 0 | 2.32 | 38.00 |

Sulfate closes separately: 10.706 + 5.065 = 15.771 kmol in. Out go 4.923 in M sulfates, 0.142 in copper sulfate, 0.167 in the bleed and 10.539 in sodium sulfate, again 15.771.

### What the balance leaves out

- **Moisture.** Black mass is shipped as a wet cake with at least 12% water in the Rochester plan [7, p. 8]. Moisture in the residues and wash water are **OPEN**.
- **Fluorine and phosphorus** from electrolyte salt and binder, counted inside "other". The feed assay does not report them. Their split between liquor, cake and vent is **OPEN**.
- **Measured solvent consumption: OPEN.** The balance carries an assumed loss. The Rochester plan gives no solvent make-up.
- **Solvent clean-up.** Filters, carbon or other means of removing solvent from the liquors, and the waste they make, are **OPEN**.
- **Dilution water.** The leach recipe gives a strong liquor. Extra water for solvent extraction would circulate and add evaporation.

### Sensitivity to recovery

| Case | Ni | Co | Li | Ni out, kg | Co out, kg | Li2CO3, kg |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Reference [4] | 95% | 95% | 92% | 159.6 | 63.7 | 186.1 |
| EU targets for end 2027 [13, Annex XII, Part C] | 90% | 90% | 50% | 151.2 | 60.3 | 101.1 |
| EU targets for end 2031 [13, Annex XII, Part C] | 95% | 95% | 80% | 159.6 | 63.7 | 161.8 |
| Plant simulation [14, Table 2] | 82.61% | 79.26% | 94.84% | 138.8 | 53.1 | 191.8 |

All output masses are *calculated*. The EU targets apply to the whole recycling chain, including losses before the black mass stage, so a refinery must do better than the figures shown. The simulation starts from whole cells, so its yields also include shredding losses.

## Energy and water

**Electricity and steam per tonne: OPEN.** What is public:

- The Lancaster plan gives 4,800,000 kWh/a for facility operations [9, p. 27] and 2,400,000 kWh/a for the upgrades and new buildings [9, p. 43]. On 13,608 t/a that is 353 or 176 kWh per tonne of black mass (*calculated*). The two figures are not reconciled in the document, are forecasts, and cover shredding as well. **Do not use them for design.**
- A simulated plant without heat integration uses 13,647 MJ/h of heat for 1,314 kg/h of cells, or 10.4 GJ per tonne of cells (*calculated* from [14, Table 5]). It uses other steps than ours, so it is only an order of magnitude.

**Evaporation, illustration only.** Boiling off the 2,778 kg of water in a single stage takes 2,778 × 2,256.5 kJ/kg = 6.3 GJ per tonne of black mass. The latent heat is for pure water at 101.325 kPa [12]. No heat recovery, boiling point rise, feed heating, dilution water or heat loss is counted (**ASSUMED**). Mechanical vapour recompression would replace most of this heat with electricity. Its power demand is **OPEN**.

**Water.** With 50% caustic and full condensate reuse, the balance releases 2,778 kg of water and needs 1,950 kg for the leach. The surplus of 828 kg would shrink or vanish with wash water, cake moisture and cooling losses. The Lancaster plan, which discharges to a sewer, expects 332,266 US gallons a day of extra water [9, p. 44], or about 34 m³ per tonne of black mass (*calculated*, 365 days, shredding and staff included). The choice between discharge and full recycle therefore dominates water use.

## Residues, emissions and safety

**Not assessed.** What the sources show:

- **Bleed solids.** The Rochester plan expects 4–9 US tons a day, possibly hazardous waste [7, p. 25]. At 35,000 t/a that is 38–85 kg per tonne of black mass (*calculated*). Our balance counts only the 18.4 kg of lithium sulfate in this stream.
- **Air.** The same plan estimates 38 t/a of particulates, 12 t/a of volatile organics, 6.7 t/a of nickel compounds, 3.7 t/a of cobalt compounds and 0.34 t/a of hydrofluoric acid [7, p. 12]. Scrubbers and carbon beds are planned [7, p. 9].
- **Hydrogen.** Metallic aluminium and iron can release hydrogen in acid. If none of it reduced the oxides, the feed could give 1.5 × 0.1853 + 0.1612 = 0.439 kmol, or 9.8 Nm³ per tonne (*calculated*, iron to +2). Peroxide also releases oxygen in the same vessel. Vent design and inerting are **OPEN**.
- **Lost solvent.** The reference case sends 274.1 kg per tonne of black mass into the liquors. It must be removed before crystallisation and any discharge.
- **To assess before design:** nickel and cobalt dust exposure, fluoride in liquor and vent, peroxide storage and decomposition, and fire risk of solvent extraction diluents.

## Allocation

The plant has several products. Under [system model §2](../system-model.md#2-multi-functionality), first divide the plant: the strip and crystallisation of each metal belong to that metal. Leaching and purification are shared. The method for the shared part needs prices and is **OPEN**. Sodium sulfate gets no credit unless a sale is shown. Whether black mass enters free of burden also needs a decision.

## Overlap check

| Repository item | Relation |
| --- | --- |
| [Cobalt refining #776](776-cobalt-refining.md) | Same cobalt extraction and crystallisation. Reuse that section |
| [Primary nickel #786](786-primary-nickel.md) | Mined nickel. Compare at the nickel salt |
| [Lithium recovery #794](794-lithium-recovery.md), [lithium compounds #1069](1069-lithium-compounds.md) | Lithium carbonate from brine, and its conversion to hydroxide |
| [LFP cells #864](864-lfp-battery-cells.md) | Source of LFP scrap, which this NMC case does not take |
| [Manganese sulfate #1629](1629-manganese-sulfate.md), [sodium sulfate #1364](1364-sodium-sulfate-sodium-sulfide.md) | Possible owners of the by-products |
| [Natural graphite #779](779-natural-graphite.md) | The recovered graphite is a leach residue, not a substitute for its product |
| `sulfuric-acid-1`, `hydrogen-peroxide-1`, `chlor-alkali-1`, `soda-ash-1` | Reagent supply |

## Open points

1. A matched plant record: black mass assay, reagents, products and residues for the same period.
2. Metered electricity and steam, with the water evaporated.
3. Leach tests on a nickel-rich feed. They should set the acid and peroxide dose, because 21% of the leach acid here stays free and then consumes caustic.
4. Fluorine and phosphorus balance.
5. Measured extractant and diluent make-up, first fill, and where the lost solvent goes.
6. Product specifications, and proof that the sodium sulfate and graphite are sold.
7. Measured output of a named plant that runs solvent extraction through to separate nickel and cobalt sulfates. The demonstrated 40 t stopped at a mixed hydroxide.

**Next bounded deliverable:** a water and sodium sulfate balance that sets liquor strength at each extraction step, wash water and condensate reuse, and gives evaporation per tonne. **Retain P3** until points 1 and 2 are filled for one plant.

## Source register

All sources were accessed on 2026-12-30. Facts are restated in our own form. No text, table or figure is reproduced.

| # | Source | Used for | Licence and reuse |
| --- | --- | --- | --- |
| 1 | IEA, [*Recycling of Critical Minerals*](https://www.iea.org/reports/recycling-of-critical-minerals), revised version, December 2025, printed page numbers | Capacity, route shares, route comparison | CC BY 4.0. Capacity figures are IEA analysis of Circular Energy Storage data |
| 2 | van de Ven et al., *Leaching & electrochemical purification of mixed industrial LFP- & NMC type lithium-ion battery waste*, RSC Advances 16, 48513 (2026), [doi:10.1039/d6ra04652e](https://doi.org/10.1039/d6ra04652e) | Feed assay | CC BY 3.0 |
| 3 | [US 12,553,108 B2](https://patents.google.com/patent/US12553108B2/en), Albemarle Corp., 17 February 2026, *Processes for extracting metals from lithium-ion batteries* | Leach recipe | US patent text, facts only; no licence to practise inferred. Page images were not available to us, so no column and line are given. Example 2 is the patent's comparison example, at 100 g scale |
| 4 | Machala et al., *Life cycle comparison of industrial-scale lithium-ion battery recycling and mining supply chains*, Nature Communications 16, 988 (2025), [doi:10.1038/s41467-025-56063-x](https://doi.org/10.1038/s41467-025-56063-x) | Recoveries; industrial operation in 2021 | CC BY 4.0. No values derived from its licensed background database are used |
| 5 | [Commission Delegated Regulation (EU) 2025/606](https://eur-lex.europa.eu/eli/reg_del/2025/606/oj/eng) | Status of black mass | EU law, reuse under Decision 2011/833/EU |
| 6 | K. Hantanasirisakul and M. Sawangphruk, *Sustainable Reuse and Recycling of Spent Li-Ion Batteries from Electric Vehicles: Chemical, Environmental, and Economical Perspectives*, Global Challenges 7, 2200212 (2023), [doi:10.1002/gch2.202200212](https://doi.org/10.1002/gch2.202200212) | Capacity of the Hoboken plant | CC BY 4.0. Second-hand figure |
| 7 | US Department of Energy, Loan Programs Office, [*Environmental Assessment, Project Forward, Rochester, New York*](https://www.energy.gov/sites/default/files/2023-02/Li-Cycle_Project_Forward_EA_and_Draft_FONSI.pdf), February 2023, printed page numbers | Process steps, scale, wastes, air emissions | US government document. The 35,000 t/a figure is from an appended contractor report (PDF p. 52). Facts only |
| 8 | T. Choi, [*Li-Cycle seeks restart on Rochester Hub after 2023 woes*](https://sustainablebiz.ca/li-cycle-seeks-restart-on-rochester-hub-after-2023-woes), SustainableBiz Canada | Construction pause | All rights reserved. Used for one qualitative fact, no numbers |
| 9 | US Department of Energy, [*Final Environmental Assessment DOE/EA-2213*](https://netl.doe.gov/sites/default/files/2023-09/Cirba%20Solutions_Comprehensive%20Final%20EA.pdf), Cirba Solutions, Lancaster, Ohio, September 2023, printed page numbers | Scale, reagents, electricity, water | US government document. Facts only |
| 10 | [US 8,840,702 B2](https://patents.google.com/patent/US8840702B2/en), Umicore, *Process for the valorization of metals from Li-ion batteries* | Smelting charge and metal split | US patent text, facts only; no licence to practise inferred |
| 11 | Ahamed et al., *Low-carbon footprint diluents in solvent extraction for lithium-ion battery recycling*, RSC Advances 13, 23334 (2023), [doi:10.1039/d3ra04679f](https://doi.org/10.1039/d3ra04679f) | Separation order and pH | CC BY 3.0 |
| 12 | `chemicals` 1.5.2 (C. Bell and contributors), `periodic_table` and [`chemicals.iapws`](https://chemicals.readthedocs.io/chemicals.iapws.html) (IAPWS-95) | Atomic masses, latent heat of water | MIT |
| 13 | [Regulation (EU) 2023/1542](https://eur-lex.europa.eu/eli/reg/2023/1542/oj/eng) on batteries and waste batteries | Recovery targets | EU law, reuse under Decision 2011/833/EU |
| 14 | Imre-Lucaci et al., *Modeling, Simulation, and Techno-Economic Assessment of a Spent Li-Ion Battery Recycling Plant*, Materials 18(15), 3715 (2025), [doi:10.3390/ma18153715](https://doi.org/10.3390/ma18153715) | Simulated yields and heat demand | CC BY 4.0. Simulation, not plant data |
| 15 | M. Jovicic et al., TNO, [*D6.4 Blueprint and techno-economic analysis of the NMC battery recycling processes*](https://publications.tno.nl/publication/34643256/5QrWAW8n/jovicic-2024-blueprint.pdf), Green Transport Delta – Electrification, 22 October 2024, printed page numbers | Solvent strength, loss rates, make-up comparison | No open licence found. Facts only. Model study. Make-up is from Table 13; Table 22 prints different figures for D2EHPA and kerosene, which do not fit the stated loss rates |
| 16 | Gonzales-Calienes et al., *Economic and Environmental Viability of Lithium-Ion Battery Recycling—Case Study in Two Canadian Regions with Different Energy Mixes*, Batteries 9(7), 375 (2023), [doi:10.3390/batteries9070375](https://doi.org/10.3390/batteries9070375) | Make-up comparison only | CC BY 4.0. Model study. Table 2 was read through an automated page extraction, not checked against the page image. Its rows add up to the printed total, but it lists no black mass row |
| 17 | Electra Battery Materials, [*Electra Provides Update on Black Mass Recycling*](https://www.sec.gov/Archives/edgar/data/1907184/000115752324000166/a53891756ex99_1.htm), 5 February 2024, exhibit 99.1 filed with the US Securities and Exchange Commission | Demonstrated scale | Free to read in a public filing, no open licence found. Facts only. Operator's statement, not independently checked. Read through an automated page extraction |
| 18 | F. Pagnanelli et al., *Li-ion battery recycling at pilot scale: demonstrating the resynthesis route also for NMC-LFP mixed black mass*, Detritus 28, 129–134 (2024), [doi:10.31025/2611-4135/2024.19412](https://doi.org/10.31025/2611-4135/2024.19412) | Pilot batch size and leach conditions | Free to read, all rights reserved. Facts only. The pilot makes cathode material, not separate salts |

**Set aside, no values used.** The HiQLCD listing named in the issue is a discovery pointer only and was not opened. A [process simulation of both routes](https://doi.org/10.1007/s11367-024-02304-y) is licensed CC BY-NC-ND. A [comparison of recycling methods and locations](https://doi.org/10.1021/acs.est.4c13838) is CC BY, but takes part of its inventory from a licensed database.
