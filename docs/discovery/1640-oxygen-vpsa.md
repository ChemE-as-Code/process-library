# Oxygen by adsorptive air separation

[Issue #1640](https://github.com/ChemE-as-Code/process-library/issues/1640) · Discovery brief for review under #306 and #174. `oxygen-vpsa-1` is a candidate name for the existing oxygen gap `psa-vsa` in `coverage.yaml`. Calculation maturity and validation remain unassessed.

## Route choice

Select **two alternating LiLSX beds with vacuum pressure swing adsorption (VPSA)** for a steady local demand. Nitrogen binds preferentially to the zeolite. Oxygen and argon pass to the receiver. The alternatives differ in where the machines supply the pressure swing [1–4].

| Cycle | Adsorption and regeneration | Implication for this duty |
| --- | --- | --- |
| PSA | Compress air well above atmospheric pressure, release near atmosphere | Avoids vacuum equipment but spends compression work on all the air for a low-pressure customer. |
| VSA | Feed near atmospheric pressure, evacuate below it | Minimises feed compression but leaves little head for bed losses and delivery. |
| VPSA | Boost feed modestly and evacuate | Provides delivery head and permits adjustment of both ends of the swing. Verify power against both alternatives. |

A single bed needs stored product throughout regeneration. Two beds let one produce while the other regenerates and allow direct pressure equalisation, at the cost of more switching valves. Retain a buffer for transitions. Compare sodium X (NaX) with lithium-exchanged X (LiX) on usable nitrogen loading over the actual swing. Highly exchanged low-silica X (LiLSX) is the starting choice for nitrogen selectivity and working capacity [2,3]. Confirm the advantage against NaX with matched pellet data and replacement costs.

## Basis and battery limits

| Item | Screening definition | Basis |
| --- | --- | --- |
| Functional unit | 1,000 Nm³ dry product gas containing 94 vol% O₂, 4.4% Ar and 1.6% N₂ | O₂ target follows the pilot point [1]. ASSUMED volume and impurity split |
| Volume convention | Ideal gas at 0 °C and 1.01325 bar absolute, 22.414 Nm³/kmol | ASSUMED convention |
| Delivery | Receiver outlet at 1.15 bar absolute and 25 °C | ASSUMED local industrial use |
| Scale | 1,000 Nm³/h product for 8,000 h/year, hence 8 million Nm³/year | ASSUMED |
| Location and intake | Germany, sea level, 20 °C, 1.01325 bar absolute, 50% relative humidity | ASSUMED scenario |
| Dry air | 21 vol% O₂, 78% N₂, 1% Ar, traces omitted | ASSUMED rounded ternary approximation |
| Net O₂ recovery | 50% after purge and switching losses | ASSUMED for closure |
| Scope | Ambient intake through receiver outlet and atmospheric exhaust | ASSUMED gate-to-gate |

Filter air, boost it in a blower, aftercool, drain condensate and guard against H₂O and CO₂ before the main zeolite. Route light gas to the receiver. Equalise beds, evacuate the loaded bed through the vacuum pump to a silenced vent, purge with product and repressurise. Equalisation and purge are internal. Include switching and cooling auxiliaries. Exclude downstream compression, storage beyond the receiver, distribution and adsorbent manufacture.

The cryogenic [asu-1 design](https://github.com/ChemE-as-Code/process-library/blob/main/processes/asu-1/DESIGN.md) (#173) includes cold separation, nitrogen export and compression of ≥99.5 mol% gaseous oxygen to 30 barg. Compression alone cannot bring this stream to that purity. Check inert tolerance and pressure before considering supply to `ethylene-oxide-1` or `vcm-1`. Membrane enrichment is a separate alternative. The carbon molecular sieve in #1646 preferentially takes up oxygen kinetically for nitrogen production. Track zeolite supply separately under #759.

## Cycle-average dry balance

One functional unit exports 940 Nm³ O₂. Feed O₂ is 940 / 0.50 = 1,880 Nm³, so air intake is 1,880 / 0.21 = 8,952.38 Nm³. Subtract each product component from its feed quantity to obtain the combined exhaust.

| Stream | O₂ (Nm³) | N₂ (Nm³) | Ar (Nm³) | Total (Nm³) | Mass (kg) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Dry intake | 1,880 | 6,982.86 | 89.52 | 8,952.38 | 11,566.92 |
| Delivered | 940 | 16 | 44 | 1,000 | 1,440.53 |
| Vent | 940 | 6,966.86 | 45.52 | 7,952.38 | 10,126.39 |

Mass in kg = (32 V(O₂) + 28 V(N₂) + 40 V(Ar)) / 22.414 using unrounded volumes and ASSUMED rounded molar masses in kg/kmol. Relative residual = |11,566.92 − 1,440.53 − 10,126.39| / 11,566.92 = 0%, within 0.5%. This checks arithmetic only. Water, condensate and captured traces need a separate wet balance.

The authors identify argon as the main impurity [1, §4]. We infer that argon follows oxygen closely in this balance. With equal fractional passage and complete nitrogen removal, the assumed air gives 21 / (21 + 1) = 95.45 vol% O₂. Residual nitrogen lowers this practical ceiling. The assumed argon recovery is 44 / 89.52 ≈ 49%, close to the oxygen recovery.

## Electricity and inventory

Use **540–670 kWh per functional unit** for screening the assumed 1,000 Nm³/h plant if peripheral loads are reduced. The authors report about 1,450 MJ/t O₂ (403 kWh/t) for large optimised systems [1, §4]. They estimate that reducing peripheral energy use could achieve 1,450–1,800 MJ/t O₂ at 95% purity. We use this projection as a proxy for our 94% target. Performance at the assumed scale remains unverified.

The **small-scale, part-load upper case** comes from the pilot measurements [1, §3]. At 44.5 m³ O₂/h, under half the nominal 100 Nm³/h capacity, the pilot achieved 94.0% purity at 3,211 MJ/t O₂. At 100 m³/h, the two runs yielded 74.0% at 1,303 MJ/t O₂ and 75.5% at 1,418 MJ/t O₂.

Both cases assume a tonne of contained oxygen. Multiply MJ/t by 940 × 32 / 22.414 / 1,000 ≈ 1.342 t O₂ per functional unit and divide by 3.6 to obtain kWh. The rounded pilot figure of 3,200 MJ/t O₂ [1, §4] gives about **1,193 kWh per functional unit** (1,197 kWh using the §3 measurement). Verify the tonne convention, metering boundary and discharge pressure before scaling.

For a first split of **gas machinery work only**, use the pilot pressures of 1.5 bar absolute for adsorption and 0.5 bar absolute for evacuation [1, §3]. Assume isothermal compression, equal efficiencies, 1.0 bar ambient and all exhaust pumped from the low pressure. Work scales with normal volume times log pressure ratio. The blower share is 8,952.38 ln(1.5) / [8,952.38 ln(1.5) + 7,952.38 ln(2)] ≈ 40%, leaving 60% for vacuum. Integrate actual suction conditions over the cycle and meter auxiliaries separately before allocating the pilot total.

- **Utilities.** Reuse gas compression, heat exchange, knock-out, valve and receiver operations. Quantify electricity mix, cooling duty, water and guard regeneration. ASSUMED electric drives and no direct fuel or steam.
- **LCA.** Record the vent above without nitrogen credit, plus condensate, fines and spent guard and sieve. Initial fill needs bed volume and bulk density by layer. Allocate replacement mass per change over functional units between changes. Fill, attrition, service life, disposal and supplier burdens remain open.
- **Hazards.** Review oxygen enrichment and ignition at leaks, oxygen-service cleanliness and material compatibility, and oxygen depletion near exhausts [5]. Check vent dispersion, monitoring, cyclic fatigue, vacuum collapse, isolation and noise before equipment selection.

## Review and next step

No reaction, catalyst, conversion or reactor basis applies. After brief acceptance, propose a block flow diagram with specified component splits and a sensitivity to recovery. First seek paired purity, recovery, delivery pressure and metered power for a comparable unit. Confirm moisture and CO₂ limits and off-spec routing. A predictive model depends on core#45 and grade-specific mixture isotherms, adsorption heats, mass-transfer rates, pressure drop and valve timing. Test cyclic steady state with heat balances. Check water condensation in the aftercooler separately from the dry ideal-gas model. No 3D work is proposed.

## Source register

Public material consulted online. Only factual notes and original calculations are used. No permission to reproduce patent drawings, articles or guidance is assumed.

1. [Energy Consumption of Air-Separation Adsorption Methods](https://doi.org/10.3390/e20040232), *Entropy* 20(4), article 232 (2018). Open full text, CC BY 4.0. Read §§2–4 for cycle context, pilot measurements and argon limitation.
2. [US4859217A](https://patents.google.com/patent/US4859217A/en), public patent. Reviewed description excerpts on lithium exchange, binary adsorption and loading differences. Technical disclosure only.
3. [WO2016151264A1](https://patents.google.com/patent/WO2016151264A1/en), public patent. Reviewed translated four-bed example for LiLSX, feed and evacuation arrangements. No transfer of performance guarantees or patent rights.
4. [Optimization and analysis of the VPSA process for industrial-scale oxygen production](https://doi.org/10.1007/s10450-018-9956-z), public abstract only, publisher copyright. Two-bed LiLSX simulation at a lower purity target. Used for configuration only.
5. [UK HSE, Asphyxiation hazards in welding and allied processes](https://www.hse.gov.uk/Welding/asphyxiation-hazards.htm). Public guidance, Crown copyright. Reviewed confined-space precautions for gas displacement and enrichment only.

Issue pointers only, with no independent access or reuse of licensed material from *Ullmann’s Encyclopedia of Industrial Chemistry* — [Oxygen, pub2](https://doi.org/10.1002/14356007.a18_329.pub2), §3.2 pp. 6–11, §3.3 pp. 12–14 and §4 pp. 14–16, and [Adsorption, pub2](https://doi.org/10.1002/14356007.b03_09.pub2), §§4–6 pp. 570–596 and §§8.2–8.4 pp. 602–605.
