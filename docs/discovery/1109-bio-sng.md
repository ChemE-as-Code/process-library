---
stage: design-brief/v1
issue: 1109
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
    document: 1109-bio-sng.md
    issue: 1109
    author: claude
  sha256: 56b296acf3dc0ff9c5b42d81270a066b1ae0576579f58c3ba8f8d9a0326f427f
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product, feed and gate sets 1,000 Nm³ SNG (35.1 GJ LHV) as functional unit. The data
          belong to a 20 MW SNG plant at 80% load; no design capacity is chosen.
      feeds:
        state: present
        evidence: Product, feed and gate takes stem-wood chips at 10% moisture, CH1.44O0.66 and 0.5% ash.
          The balance needs 3.48 t dry wood, and Utilities and consumables lists 1,219 kWh, RME, olivine
          and carbon.
      product_grade_state:
        state: present
        evidence: Product, feed and gate gives dry SNG with 97.5% CH4, 1.8% H2, 0.5% CO2 and 0.2% N2 at
          10 bar(a), inside the GoBiGas grid limits.
      route:
        state: present
        evidence: Route decision selects an atmospheric dual fluidised bed steam gasifier with fixed-bed
          methanation, against fluidised-bed and VESTA methanation, pressurised oxygen-blown, waste-fed
          and air-blown options.
      boundary:
        state: present
        evidence: Product, feed and gate runs from dried wood to SNG at the plant fence. Forestry, chipping,
          drying, grid injection and CO2 use are outside.
      assumptions:
        state: present
        evidence: 'Marked in the tables: product composition, outlet pressure, ash, the reading of 80%
          load as 16 MW SNG, ethane for other C2 and C3, and zero losses. Sensitivity varies load, moisture
          and ash.'
      comparison:
        state: present
        evidence: Efficiency compares the calculated 55.6% (LHV, daf) with 50-63% reported for GoBiGas
          on pellets and 30.4% carbon retention with about 30%. Utilities compares per GJ with a 6.1 MW
          design study.
      target:
        state: present
        evidence: 'Evidence still needed asks for a steam and heat balance with shift steam, amine reboilers
          and the methanation heat. Thin: there is no section for the next output.'
    consistency:
      confirmed: true
      evidence: 'The eight items agree. Recomputed: wood HHV 19.57 and LHV 18.25 MJ/kg with the named
        package equation, gas yield near 56.9 kmol/t, 3.476 t dry wood, 0.281 kmol CH4 per kmol gas, 21%
        burnt, 55.6% efficiency, 30.4% carbon to product, mass totals of 7,444.8 kg, the C, H and O rows,
        5.98 GJ of methanation heat and the consumables per 1,000 Nm³. The chip feed against pellet data
        is stated as an extrapolation. The sensitivity rows were not rerun.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [1] Tables 2 and 3, 32 MW and 20 MW, 150 t/d, 8% moisture, 16 bar and the
        5 to 10 point penalty; [2] grid limits, 65% goal, 70% potential and 10% pellet moisture; [3] 12,000
        h, 67 GWh, 1,850 and 1,750 h, 50-63%, the 48/22/30% carbon split and 0.04% methane slip; [4] 61.8%,
        about 65%, plant sizes; [5] status of Swindon, Gaya, Güssing, Bio2G and Salamandre; [6] closure
        in 2018 and 65 GWh. [1] and [2] were read as repository copies, since the publisher links gave
        HTTP 403. Not confirmed: [3] Table 3.8 and [4] Table 5, whose cells are missing from the retrieved
        text. No mismatch found.'
    open:
    - 'Two tables could not be read in the retrieved text: [3] Table 3.8, which carries the average of
      97.1% CH4 and 2.3% H2 with single samples up to 3.6%, and [4] Table 5, which carries the per-GJ
      consumptions used as comparison. Needed: a check of both tables on the original pages.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Methanation on dried chips is unproven at scale; the chip case needs run data or a pellet reference
      case before design.
    - Dryer, natural gas use, CO2 outlet, site pressure and Wobbe limits need decisions at design basis.
    - Reactor temperatures, recycle, CO2 wash duty, excess air and the split of electricity belong to
      the model.
---
# Bio-SNG from wood by dual fluidised bed gasification and methanation

**Unreviewed discovery brief · P3** for [#1109](https://github.com/ChemE-as-Code/process-library/issues/1109)
and [coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174).
No process ID is reserved. Calculation maturity and review are not assessed.

**Recommendation.** Model grid-quality synthetic natural gas (SNG) from dried wood, made by steam gasification in a
dual fluidised bed (DFB), tar and sulfur removal, water-gas shift, CO2 removal and fixed-bed methanation.

- This chain ran at GoBiGas in Gothenburg, Sweden: up to 20 MW SNG from a 32 MW gasifier [1, pp. 7–8]. The plant
  is **closed** since 2018 [6]. No commercial bio-SNG plant was found in operation.
- Two CC BY papers on this plant give a matched gas composition, plant consumptions and a grid gas limit
  [1, Tables 2–3], [2, p. 218].
- Per 1,000 Nm³ SNG the screening balance needs **3.48 t dry wood** and about **1,220 kWh electricity**. It keeps
  **30 % of the wood carbon** in the product.
- The biomass-to-SNG efficiency is **56 %** (LHV, dry ash-free wood). About 21 % of the product gas is burnt to run the
  gasifier and the off-gas burner. This share decides the result more than methanation does.
- **Main gap:** SNG was made continuously from wood pellets, not from chips. The chip feed proposed here is an extrapolation.

Numbers in square brackets point to the source register. "Calculated" values are ours. **ASSUMED** values have no source.
**OPEN** marks a missing value. Nm³ is at 0 °C and 101.325 kPa, 22.414 m³/kmol.

## Product, feed and gate

| Item | Proposed basis | Evidence |
| --- | --- | --- |
| Product | Dry SNG with 97.5 mol% CH4, 1.8 % H2, 0.5 % CO2, 0.2 % N2 | **ASSUMED**, inside the limits below |
| Grid limits | CH4 above 94, H2 below 2, CO2 below 2.5, N2 below 3.5, CO below 0.1 vol%, NH3 below 20 ppmv, dew point below −8 °C at 70 bar | [2, p. 218], project goals of GoBiGas |
| Heating value | LHV 35.1 and HHV 39.0 MJ/Nm³ | Calculated, combustion at 25 °C |
| Wobbe index | 52.5 MJ/Nm³ (14.6 kWh/Nm³), on HHV | Calculated, relative density 0.551, molar mass of air 28.96 g/mol **ASSUMED**. The buyer's Wobbe limits are **OPEN** |
| Outlet | SNG at 10 bar(a) at the plant fence | **ASSUMED**. The synthesis gas is compressed to 16 bar [1, p. 24]. The pressure drop is **OPEN** |
| Feed | Clean stem-wood chips, dried to 10 % moisture (wet basis) | **ASSUMED** design feed. 10 % is a costing value for pellets in [2, Table 4]. The plant data in the balance belong to pellets with 8 % moisture [1, p. 21] |
| Wood composition | CH1.44O0.66, dry ash-free (daf): 50.0 % C, 6.0 % H, 44.0 % O by mass | [1, p. 29]. Nitrogen, sulfur and chlorine are neglected |
| Ash | 0.5 % of dry wood | **ASSUMED** |
| Functional unit | 1,000 Nm³ SNG (35.1 GJ LHV) | **ASSUMED** |

The operator's report gives an average of 97.1 mol% CH4 and 2.3 % H2 for late 2017, with H2 up to 3.6 % in single samples
[3, p. 41]. The 2 % hydrogen limit is therefore the hard one, not methane.

**Outside the gate:** forestry, chipping, transport, drying, the grid injection station (metering, odorisation, export
compression) and CO2 use or storage. GoBiGas had no dryer either [1, p. 9]. A commercial plant needs one
[2, p. 220], so its heat and power must be added before this case is compared with plants fed with wet wood.

### Difference from existing entries

| Entry | Relation |
| --- | --- |
| [e-methane-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/e-methane-1) | Electrolytic H2 and captured CO2 in two reactors. Here H2 and CO come from the wood, about 31 % of the SNG methane leaves the gasifier as methane, and CO2 is an outlet. Its drying step and equilibrium method can be reused |
| [biogas-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/biogas-1) | Wet wastes, digestion and membranes. Same product, no gasifier and no methanation |
| [syngas-residue-pox-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/syngas-residue-pox-1) | Oxygen-blown gas from oil residue at high pressure. Not transferable to an atmospheric fluidised bed |
| [acid-gas-removal-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acid-gas-removal-1), [carbon-capture-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/carbon-capture-1) | Models for physical and amine washes. Neither is at these conditions |
| `wood-chips-supply` and wood pellets in `lci/open/` | Candidate upstream supply. Whether the chip supply includes drying to 10 % must be checked |
| #1305 (coal gasification) | Could share the shift and methanation chain |

## Route decision

| Route | Demonstrated scale found | Decision |
| --- | --- | --- |
| **Atmospheric DFB steam gasifier, fixed-bed methanation** (Haldor Topsoe) | GoBiGas, Göteborg Energi, Gothenburg: 32 MW wood, 20 MW SNG [1, pp. 7–8]. About 10,000 h of gasifier operation when [1, p. 8] was written | **Reference case.** Largest plant found, and the only one with matched open data |
| DFB gasifier, fluidised-bed methanation | Gaya, Saint-Fons, France: 0.5 MW SNG, not injected, listed as on hold. Güssing, Austria: slipstream demonstration, idle [5, pp. 7, 10] | Alternative. One reactor handles the heat, but at 0.5 MW and without open data here |
| DFB gasifier, fixed-bed methanation by the VESTA process | Design study at 6.1 to 49.1 MW SNG [4, pp. 937, 940] | Alternative and cross-check. Calculated plant, not operated |
| Pressurised oxygen-blown fluidised bed, tar reformer, methanation | Bio2G, E.ON, Sweden: 200 MW SNG planned, cancelled [5, p. 12] | Not selected. Saves gas compression but needs an air separation plant. Never built |
| Oxygen-steam fluidised bed with tar reforming, waste feed | Swindon, UK: 8,000 t/a of waste-derived fuel and waste wood, first-of-a-kind plant, on hold [5, p. 3] | Not selected. Waste feed and no operating data |
| Air-blown gasifier | – | Rejected. Its gas carries the nitrogen of the air, against a limit of 3.5 vol% N2 |

**Why the DFB fits.** Char burns with air in a separate riser. Hot bed material carries the heat to the gasifier, so the flue gas
nitrogen stays out of the product gas and no oxygen plant is needed.

**Status.** The Swedish operator's page says the project ended in 2018 and the plant is decommissioned [6]. The operator's
report names production cost against the biomethane price as the reason [3, p. 50]. The successor of Gaya, Salamandre
(20 MW SNG at Le Havre), was stopped in early 2025 [5, p. 11]. In 2018 [4, p. 943] stated that no bio-SNG plant was in
commercial operation. The three entries marked operational in the 2025 list are all pilots [5, pp. 9, 16, 18].
Deployment evidence is thus **demonstrated, not commercial**.

Records of the plant's life differ. The operator's report gives about 12,000 h and more than 67 GWh delivered [3, p. 32], its web page
65 GWh [6]. The longest run is 1,850 h in [3, p. 21] and 1,750 h in [3, p. 49]. The goal of 8,000 h/a was not reached
[3, p. 49], so an annual output from 8,000 h (16.4 million Nm³ at 20 MW) is a target, not a record.

## Block outline

```text
dried wood -> lock hoppers -> steam gasifier -> gas cooler -> bag filter -> RME scrubber -> carbon beds -> compressor, 16 bar
                               |        ^            |                         |              |              |
                          char, bed   hot bed    product gas to burner      condensate     BTX to burner     v
                               v        |                                  -> steam                    hydrogenation, COS
                             air-blown combustor -> post-combustion -> flue gas                              |
                                                                                                         H2S wash, guard bed
                                                                                                             |
SNG <- dryer <- methanation beds <- CO2 wash <- pre-methanation <- water-gas shift <--------------------------+
```

- The order follows [3, p. 13]. Figure 1 of [1] shows the same sections.
- **Tar.** Rapeseed methyl ester (RME) removes the polyaromatics. Benzene passes the scrubber and is held on activated carbon,
  which is regenerated with steam [1, Table 1, pp. 24–25]. Sending the vapour to the post-combustion chamber costs 5 to 10 percentage points
  of efficiency, because product gas must be burnt to steady it [1, p. 25].
- **Bed activity.** Tar stays low only when the olivine bed is loaded with potassium. Pellets have little ash, so potassium carbonate is added
  [1, pp. 26, 31].
- **Sulfur.** An amine wash and a guard bed protect the nickel catalyst. The operator found so little H2S after the carbon beds that sulfur had to be added
  for the hydrogenation catalyst, and asked whether the separate H2S wash is needed [3, pp. XVII–XVIII]. Keep it as an option.
- **Bed temperatures.** The gas data below belong to a gasifier bed at 870 °C [1, Table 2]. Inlet and outlet temperatures of the shift
  and methanation reactors are **OPEN**.

## Screening balance per 1,000 Nm³ SNG

Inputs come only from [1] and [2]. The operator's report [3] is used for comparison, not as an input.

### Step 1: wood heating value

Boie's equation as coded in [7] gives HHV 19.57 MJ/kg daf. Subtracting 2.442 MJ per kg of water formed gives
**LHV 18.25 MJ/kg daf**. Checks:

- 32 MW with 150 t dry wood per day [1, p. 7] is 32 × 86.4 / 150 = 18.4 MJ/kg.
- The fuel costs in [2, Table 4, forest residue at 70 %] reproduce with about 18.4 MJ/kg dry (18.1 to 18.8 from rounding).

### Step 2: gasifier data

[1, Table 2] gives the gas composition and, separately, how the wood's energy is spread over the products. Together they give the gas yield.

| Component | Dry gas, vol% | Energy, % of wood LHV | LHV, MJ/kmol | Gas yield, kmol/t daf |
| --- | ---: | ---: | ---: | ---: |
| H2 | 39.9 | 30.1 | 241.8 | 56.9 |
| CO | 24.0 | 21.3 | 282.9 | 57.3 |
| CH4 | 8.6 | 21.4 | 802.6 | 56.6 |
| C2H4 | 2.0 | 8.2 | 1,323.2 | 56.6 |
| CO2 | 19.9 | – | – | – |
| Other C2 and C3, taken as ethane (**ASSUMED**) | 0.3 | 1.4 | 1,428.6 | not used |

Yield = energy share × 18,253 MJ/t / (LHV × volume fraction). The four values agree within 1.2 %. All four together give
**56.9 kmol/t daf** (1,275 Nm³). The purge gas, 5.3 vol% of the dry gas, is left out: during production it is CO2 returned from
the CO2 wash.

**Carbon check, kmol/t daf.** Wood brings 41.63. Gas takes 32.48, benzene 1.21, tar (as naphthalene) 0.76 and char 6.63 (as pure
carbon, from its 14.3 % energy share). The sum is 41.08, or **98.7 %**. This is a real check, because the carbon content was not used
to find the yield.

The table below needs exact closure, so two quantities are set by difference and compared with [1]:

| Quantity | By difference | From [1, Table 2] |
| --- | ---: | ---: |
| Char, % of wood LHV | 15.5 | 14.3 |
| Oxygen carried by the bed, kg/kg daf | 0.042 | 0.07 |

The oxygen value is a small difference of large numbers: a 1 % change in the oxygen of the gas moves it by about 0.006 kg/kg. Water consumed in the gasifier
is 6.21 kmol/t daf, from hydrogen.

### Step 3: plant feed rate

At 80 % of capacity the plant took 6.2 t/h of pellets [1, Table 3]. We read this as 80 % of 20 MW SNG, or 16 MW (**ASSUMED**).
As 80 % of the 32 MW wood input it would be only 5.7 t/h.

- SNG: 16 MW × 3,600 / 35.106 = 1,641 Nm³/h.
- Pellets: 6.2 / 1.641 = 3.779 t per 1,000 Nm³. The fuel of the demonstration plant had 8 % moisture [1, p. 21], and the operator gives
  8 to 9 % for pellets [3, p. 33]. With 8 % this is 3.476 t dry and 3.459 t daf.
- As chips at the 10 % design moisture, the same dry wood weighs 3.86 t. The small extra evaporation in the gasifier is not included.

### Step 4: gas to methanation

Every gas is worth the methane it can form with water: H2 and CO 1/4, CH4 1, C2H4 3/2, C2H6 7/4. One kmol of dry gas gives

0.399/4 + 0.240/4 + 0.086 + 1.5 × 0.020 + 1.75 × 0.003 = **0.281 kmol CH4**.

The SNG needs 44.615 × (0.975 + 0.018/4) = 43.70 kmol, so 43.70 / 0.281 = 155.5 kmol of dry gas go to methanation. The gasifier makes
3.459 × 56.89 = 196.8 kmol. The remaining **41.3 kmol (21 %) is burnt**. Losses, flaring and dissolved gas are zero (**ASSUMED**).

### Mass balance

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Wood, dry ash-free | 3,459.1 | SNG | 711.8 |
| Ash in wood | 17.4 | CO2 from the wash | 1,983.8 |
| Moisture in wood, 8 % | 302.3 | Water condensed from the product gas | 1,629.6 |
| Steam to the gasifier | 1,714.2 | Net water from synthesis | 155.3 |
| Oxygen from air, consumed | 1,949.3 | CO2 in flue gas | 2,429.3 |
| Nitrogen ending in SNG | 2.5 | Water in flue gas, from combustion | 517.6 |
| | | Ash of the wood | 17.4 |
| **Total** | **7,444.8** | **Total** | **7,444.8** |

| Element, kmol | In | SNG | CO2 wash | Condensate and synthesis water | Flue gas | Out |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| C | 144.00 | 43.72 | 45.08 | 0 | 55.20 | 144.00 |
| H | 431.23 | 175.60 | 0 | 198.15 | 57.46 | 431.23 |
| O | 328.81 | 0.45 | 90.16 | 99.08 | 139.13 | 328.81 |

Sums are of unrounded values. The balance closes **by construction**. Its independent checks are the carbon sum, the char and oxygen comparison above and the efficiencies below.

- **Steam** follows from 30.2 vol% water in the wet gas [1, Table 2]: 0.50 kg/kg daf. The condensate covers 95 % of it, in line with zero waste water
  in stable operation [1, Table 3]. The operator reports 0.6 to 1.0 m³/h of process water [3, p. 39], so blowdown is **OPEN**.
- **Air:** only the oxygen consumed is shown. Excess air and flue gas flow are **OPEN**.
- **Left out:** the carbon of RME and carbonates, bed material, and the CO2 purge loop. The purge moves about 100 kg of CO2 from the
  wash to the flue gas through the gas that is burnt.
- **Shift steam** is **OPEN**. The synthesis water is net of the shift reaction only, not of its excess steam.

### Efficiency

| Measure | This screen | Comparison |
| --- | ---: | --- |
| SNG / wood, LHV, dry ash-free: 35.11 / 63.14 GJ | 55.6 % | 50–63 % with pellets [3, p. 33], and about 50–55 % in the longest run [3, p. XXXV]. 61.8 % quoted in [4, p. 940]. Goal 65 % [2, p. 218] |
| SNG / wood, LHV, as received at 8 % moisture: 35.11 / 62.40 GJ | 56.3 % | About 65 % in the design study, with wood at 40 % moisture [4, p. 940]. Not the same basis |
| SNG / wood, HHV: 38.97 / 67.70 GJ | 57.6 % | – |
| Cold gas to methanation, net of all burnt gas / wood, LHV, dry ash-free: 41.08 / 63.14 GJ | 65.1 % | 65–70 % in the longest run [3, p. XXXV], **on a different boundary**, see below |
| Carbon in SNG / carbon in wood | 30.4 % | About 30 % [3, p. 40] |

Electricity, RME and natural gas are not in these ratios.

**Cold gas boundary.** Our 65.1 % counts only gas that reaches methanation. The report's 65–70 % is taken before the gas burnt in the
post-combustion chamber, about 10 % of production in that run [3, p. XXXV]. The two must not be compared directly. Without that 10 % the
report's range becomes about 59 to 63 % (calculated). Our methanation step keeps 85.5 % of the gas energy, which turns this into 50 to 54 % SNG,
in line with the 50–55 % the report gives. On the same boundary our balance is therefore about 2 to 7 percentage points above that run.
Possible reasons: the run burnt more gas, or our reading of 80 % load as 16 MW is too high.

**Upper limits.** Wood of this composition can put at most (4 + 1.44 − 2 × 0.66) / 8 = 51.5 % of its carbon into methane without added
hydrogen. With the gas yield above and no product gas burnt, the efficiency would be 70.3 %. The 70 % that [2, p. 219] calls feasible therefore means almost
no gas burnt, or a better gas yield.

**A difference to resolve.** The operator's report assigns 48 % of the wood carbon to separated CO2 and 22 % to flue gas [3, p. 40]. We get 31 % and 38 %.
Its figures appear to follow from fuel stoichiometry, while ours count the CO2 inside the burnt product gas as flue gas.
Unused CO2 was also sent to the post-combustion chamber [3, p. XX]. The amount of pure CO2 a plant could sell is **OPEN**.

### Heat of methanation

| Reaction | kmol | Heat released, kJ/mol | GJ |
| --- | ---: | ---: | ---: |
| CO + 3 H2 → CH4 + H2O | 22.97 | 205.8 | 4.73 |
| CO + H2O → CO2 + H2 | 14.35 | 41.1 | 0.59 |
| C2H4 + 2 H2 → 2 CH4 | 3.11 | 201.6 | 0.63 |
| C2H6 + H2 → 2 CH4 | 0.47 | 65.3 | 0.03 |
| **Total** | | | **5.98** |

- The LHV of the gas falls by the same amount: 41.08 − 35.11 = 5.98 GJ, before rounding. This tests the reaction set, not the data.
- It is **1.66 kWh per Nm³ SNG**, or 14.5 % of the energy in the gas. Water is taken as vapour at 25 °C.
- 38 % of the CO is shifted. H2/CO before methanation is then 3.03, and the extra hydrogen leaves in the SNG.
- For comparison, CO2 methanation as in `e-methane-1` releases 164.7 kJ/mol, or 2.04 kWh per Nm³ CH4.
- How much of this heat becomes useful steam is **OPEN**.

### Sensitivity

Each row repeats the whole balance.

| Case | Dry wood, t | Product gas burnt | Efficiency, LHV daf | CO2 in flue gas, kg |
| --- | ---: | ---: | ---: | ---: |
| Base: 16 MW SNG, 8 % moisture [1, p. 21], 0.5 % ash | 3.48 | 21 % | 55.6 % | 2,429 |
| 9 % moisture, upper value for pellets [3, p. 33] | 3.44 | 20 % | 56.2 % | 2,360 |
| 10 % moisture, costing value [2, Table 4] | 3.40 | 19 % | 56.8 % | 2,292 |
| 17 MW SNG from the same wood (**ASSUMED**) | 3.27 | 16 % | 59.1 % | 2,056 |
| 15.5 MW SNG from the same wood (**ASSUMED**) | 3.59 | 23 % | 53.9 % | 2,634 |
| 1 % ash (**ASSUMED**) | 3.48 | 21 % | 55.9 % | 2,397 |

The moisture rows only change how much dry wood the measured 6.2 t/h contains. They do not show the effect of wetter wood on
the gasifier, which is negative: the operator found a strong fall of cold gas efficiency with moisture [3, p. 37].

## Utilities and consumables

Calculated from [1, Table 3], stable operation at 80 % of capacity, divided by 1.641 thousand Nm³/h. The last columns compare per GJ of SNG with the design study [4, Table 5, 6.1 MW case].

| Item | Plant rate | Per 1,000 Nm³ SNG | Per GJ SNG | Per GJ SNG, [4] |
| --- | ---: | ---: | ---: | ---: |
| Electricity | 2 MW | 1,219 kWh | 34.7 kWh | 34.6 kWh |
| Dry wood, from 6.2 t/h pellets at 8 % moisture | 5.70 t/h | 3,476 kg | 99.0 kg | 92.9 kg |
| RME | 70 kg/h | 42.7 kg | 1.22 kg | 0.91 kg |
| Olivine | 65 kg/h | 39.6 kg | 1.13 kg | 0.91 kg |
| Calcium material for the gas filter | 110 kg/h | 67.0 kg | 1.91 kg | 0.68 kg, as CaO |
| Potassium carbonate solution | 5 L/h | 3.0 L | 0.09 L | not listed |
| Activated carbon | 2.7 kg/h | 1.6 kg | 0.05 kg | not listed |
| Natural gas | 100 Nm³/h | 60.9 Nm³ | 1.74 Nm³ | not listed |
| Nitrogen | 4 Nm³/h | 2.4 Nm³ | 0.07 Nm³ | not listed |
| Ash and spent solids | 300 kg/h | 183 kg | 5.2 kg | 2.0 kg |

- **Electricity** goes mostly to gas compression [2, p. 223]. The equal result of [4] is partly chance: its plant compresses to 10 bar and dries
  wood from 40 to 20 %. The split between compressor, fans and pumps is **OPEN**.
- **Natural gas** equals about 6 % of the SNG energy. [2, p. 223] describes it as start-up fuel, [3, p. 39] as fuel for steam in
  the methanation section. A new design could avoid it by heat integration [2, p. 223]. Whether to keep it needs a decision.
- **Calcium material** is "calcine" in [1, Table 3] and calcium carbonate in [2, p. 223]. This matters for the CO2 balance.
- **Steam:** the gasifier needs 1,714 kg. Steam for shift, carbon regeneration and reboilers of the two washes is **OPEN**.
- **Cooling water, catalysts, amine make-up and dryer energy** are **OPEN**.

**CO2 leaving the plant.** The 1,984 kg from the wash and 2,429 kg in the flue gas are biogenic. Natural gas adds about 120 kg fossil CO2, taken as
pure methane. RME, carbonates and electricity come on top. Methane slip was below 0.04 % of production in a test of February 2018 [3, p. 39].

## Safety and emissions

- **Toxic and flammable gas.** The raw gas holds 24 vol% CO and 40 vol% H2 at near-atmospheric pressure, then at 16 bar after compression.
- **Benzene and polyaromatics.** Benzene is about 13 g/Nm³ before the scrubber [1, Table 1]. Condensate, spent carbon and scrubber oil carry aromatics.
- **Layout.** GoBiGas needed an explosion wall because of a neighbouring heating plant [2, p. 220].
- **Fuel storage.** A fire in the pellet silo stopped pellet operation in March 2017 [3, p. 20].
- **Ash.** The operator could not reuse the ash, because the olivine contains heavy metals [3, pp. XIV–XV].
- **Start-up.** The gasifier needs about 56 h to stable operation and methanation another 60 to 80 h, with the gas flared meanwhile [1, p. 25].

**Not assessed:** relief loads, dispersion, dust explosion, workplace limits, permits and flue gas limits.

## Evidence still needed

**Tier 1**

1. Methanation from **dried wood chips**. The operator writes that SNG was only possible with pellets [3, p. 32], but also that wood with 25 to 30 %
   moisture still allowed methanation [3, p. 21]. Yields for other fuels in [3] are estimates.
2. A steam and heat balance, including shift steam, amine reboilers and the use of 1.66 kWh/Nm³ methanation heat.
3. A decision on dryer, natural gas and CO2 outlet, and a site with its grid pressure and Wobbe limits.

**Tier 2**

1. A gasifier model fitted to [1, Table 2] with bed circulation and heat loss, to predict the 21 % of gas that is burnt.
2. Reactor temperatures, recycle and equilibrium approach of the methanation beds. Test the 2 % hydrogen limit.
3. CO2 wash in two stages (before and after pre-methanation) with amine data.
4. Sulfur, chlorine and nitrogen balances from a real wood analysis.
5. Electricity by consumer, and flue gas flow with excess air.

## Source register

All sources were read on 2026-12-30. Only facts are restated. No text, table or figure was copied and no licensed-database value was used.

| No. | Source | Read | Licence and use |
| --- | --- | --- | --- |
| 1 | H. Thunman and others, [Advanced biofuel production via gasification – lessons learned from 200 man-years of research activity with Chalmers' research gasifier and the GoBiGas demonstration plant](https://doi.org/10.1002/ese3.188), *Energy Science & Engineering* 6 (2018) 6–34 ([repository copy](https://research.chalmers.se/publication/502093/file/502093_Fulltext.pdf)) | pp. 6–31. Tables 2 and 3 checked on the page image | CC BY 4.0. Balance input |
| 2 | H. Thunman and others, [Economic assessment of advanced biofuel production via gasification using cost data from the GoBiGas plant](https://doi.org/10.1002/ese3.271), *Energy Science & Engineering* 7 (2019) 217–229 ([repository copy](https://research.chalmers.se/publication/508887/file/508887_Fulltext.pdf)) | pp. 217–226 | CC BY 4.0. Balance input |
| 3 | A. Larsson, I. Gunnarsson, F. Tengberg, [The GoBiGas Project: Demonstration of the Production of Biomethane from Biomass via Gasification](https://research.chalmers.se/publication/509030/file/509030_Fulltext.pdf), Göteborg Energi, 2018 | Sections 2–5, parts of Appendices 1, 4 and 5. Table 3.8 on the page image. Printed page = PDF page − 12 up to p. 50 | No open licence stated. Facts for comparison and history only, not in the balance |
| 4 | M. Kraussler and others, [Techno-economic assessment of biomass-based natural gas substitutes against the background of the EU 2018 renewable energy directive](https://doi.org/10.1007/s13399-018-0333-7), *Biomass Conversion and Biorefinery* 8 (2018) 935–944 | pp. 935–943 | CC BY 4.0. Cross-check. Calculated plants |
| 5 | J. Hrbek, A. Biebighäuser, [Status report on thermal gasification of biomass and waste 2025, Annex 2, SNG](https://task33.ieabioenergy.com/wp-content/uploads/sites/33/2025/09/Annex2_CHP_Plants_Status_SNG.pdf), IEA Bioenergy Task 33 | All 20 pages | No open licence stated. Plant status only |
| 6 | Göteborg Energi, [GoBiGas project page](https://goteborgenergi.se/om-oss/vad-vi-gor/forskning-utveckling/gobigas), in Swedish and English | Whole page | No open licence stated. Plant status only |
| 7 | C. Bell and others, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2 | `HHV_Boie`; `Hfg` (method `ATCT_G`, naphthalene `CRC`); `Hfl` for water; `periodic_table` | MIT |

Formation enthalpies from [7] in kJ/mol: CO −110.52, CO2 −393.47, H2O(g) −241.82, CH4 −74.53, C2H4 52.56, C2H6 −83.78, C6H6 83.18,
C10H8 150.6. Water condenses with 44.0 kJ/mol. Library facts come from the named folders, CC BY 4.0.

**Not used:** the ProBas listing and the Ullmann chapter named in the issue are leads only and were not opened. An earlier performance paper on the same
plant ([doi:10.1002/er.3758](https://doi.org/10.1002/er.3758)) is CC BY-NC-ND and gives no value here.
