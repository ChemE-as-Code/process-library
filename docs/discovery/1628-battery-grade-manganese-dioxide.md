# Battery-grade manganese dioxide · proposed brief for #1628

**Start with electrolytic manganese dioxide (EMD) from purified aqueous MnSO4.**
Take the [#1629 solution handover](1629-manganese-sulfate.md#boundary) before evaporation
and return acidic spent electrolyte to its leach [1]. This avoids crystallising, drying and
redissolving sulfate. The proposed gate product is washed, pH-adjusted, dried and ground
powder for evaluation in alkaline primary cells.

**Battery activity is a cell-test performance property.** An MnO2 assay cannot establish it.
Compare discharge capacity and voltage against a reference powder at agreed loading, electrolyte,
temperature, load and cutoff. The protocol, acceptance limits, phase distribution, particle size,
moisture, extract pH and trace-metal limits remain open. No battery or electronics grade is claimed.

## Scope and alternatives

The [coverage register](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml)
has no battery dioxide route. The #146 potassium permanganate process consumes oxide ore and
oxidises it further. Based on the issue descriptions in #1628 and #1629, keep ore supply (#783),
alloys (#1077) and cathode materials (#1112) separate. Live issue status was not checked.
This P3 proposal under #306 and #174 reserves no process ID.

The alternatives below follow the route descriptions in #1628 [5]. Energy comparisons identify
duties only. There is no common measured utility basis for ranking them.

| Route | Product question and material outlets | Main energy demand |
|---|---|---|
| Sulfate electrolysis | Test stripped anode deposit after finishing. Return acid and dissolved Mn, collect cathodic H2. | DC power, hot bath and drying |
| Carbonate CMD from sulfate | Precipitate MnCO3 with ammonium carbonate, calcine and finish oxidation with chlorate. Check activity and residual salts. Separate ammonium sulfate liquor and CO2. | Calcination, drying and possible salt recovery |
| Carbonate CMD via nitrate | A nitrogen oxide leach changes the upstream boundary. Precipitation gives ammonium nitrate instead of sulfate. Qualify the oxidised powder separately. | Gas handling, calcination and liquor concentration |
| Thermal nitrate decomposition | Target high-purity beta-MnO2. Return NO2 to ore leaching and account for O2 and residual NOx. Purity alone gives no discharge guarantee. | Nitrate concentration, decomposition heat and gas recovery |
| Activated natural ore | Roast and hot acid treatment give a semi-synthetic powder sensitive to ore variability. Manage insolubles and acidic liquor. | Roasting and hot leaching |

Only the sulfate CMD variant shares the proposed feed directly. Compare filtration, cake washing,
drying and milling across routes. The library's ammonium-sulfate-1 offers a crystallisation example
if a market and impurity limits justify salt recovery. Assign no co-product credits.

## Reference boundary

ASSUMED for comparison with #1629, an EU site produces 10 kt/a over 8000 h/a (1.25 t/h).
This is an independent powder capacity. Size the upstream liquor supply from the Mn demand below.
Use **1 t dry EMD at the gate**, represented as pure MnO2 for bookkeeping only (ASSUMED).
Real powder needs measured water, Mn and oxidation state before rescaling.

1. Receive filtered liquor. Ore reduction, rhodochrosite processing, leaching, bulk purification
   and associated heavy-metal sludge stay upstream. Agree Fe, Pb, Ni, Co and alkali limits with
   #1629. Test oxidative Fe removal and any required sulfide polishing upstream. Include any
   additional guard filtration and its residues here.
2. Feed staggered hot aqueous cells at near-atmospheric pressure (ASSUMED). Use titanium anodes
   and graphite cathodes [3]. Track Ti passivation by voltage over each stripping cycle. Alternative
   lead alloys risk Pb carryover and graphite anodes wear and shed carbon. Measure electrode losses
   and service life. No catalyst is specified.
3. Drain electrolyte back to the circuit, strip periodically, crush, wash, neutralise with aqueous
   NaOH [4], dewater, dry, grind and classify. Return oversize to the mill. Include dust collection,
   wash effluent treatment and residue handling. Exclude packaging, cell manufacture and disposal.
4. Model cycle averages initially. Resolve deposition time, stripping downtime, bath circulation,
   gas separation and ventilation before sizing. Review hydrogen ignition, oxygen crossover,
   hot acid mist, caustic exposure and Mn dust. Check corrosion and abrasion separately.

## Per-tonne screening balance

Patent background [2] reports conventional sulfate cells at 95–100 °C, 50–80 A/m²,
2.5–4.0 V and 95–98 % current efficiency. **ASSUMED simultaneous point** of 95 °C,
70 A/m² anode area, 3.2 V and 96 % anodic efficiency. These are independent choices
within ranges. Example 1 of [3] reports about 97 % on Ti.

~~~text
Anode     Mn2+ + 2 H2O -> MnO2 + 4 H+ + 2 e-
Cathode   2 H+ + 2 e- -> H2
Net       MnSO4 + 2 H2O -> MnO2 + H2SO4 + H2
Side      2 H2O -> O2 + 4 H+ + 4 e-    (anode)
~~~

ASSUMED 99 % recovery of deposited solids through finishing, all other anodic charge to oxygen,
all cathodic charge to hydrogen. Use rounded molar masses [6] in kg/kmol and Faraday constant
96,485 C/mol [7]. Deposit 1000/0.99 kg, or n = 1000/(0.99 × 86.936) = 11.619 kmol.

- **DC electricity** = 2 × n × 96,485 × 3.2 / (3600 × 0.96) = **2076 kWh/t**.
  This falls near the low end of the 2000–4000 kWh/t cited in [2]. Its meter boundary is unclear.
  Obtain rectifier losses, bath heating and cooling, steam or dryer fuel, pumping and milling separately.
- **Gas** = n/0.96 × 2.016 = **24.4 kg H2/t** and n × (1/0.96 − 1) × 15.999 =
  **7.75 kg O2/t**. Side current splits water without producing additional net acid.
- **Acid** = n × 98.072 = **1139.5 kg H2SO4/t** generated and returned as free acid.
  ASSUMED negligible inlet free acid, complete liquor recovery and no purge or acid entrainment.
  Credit the return only once in the upstream leach. Actual makeup depends on losses and gangue.
- **Liquor**. ASSUMED well-mixed outlet at 37.5 kg/m³ free acid and 100 kg/m³ MnSO4
  (anhydrous equivalent), within [2]. Return 1139.5/37.5 = **30.39 m³/t**.
  At equal feed and return volumes (ASSUMED with water adjustment), inlet concentration is
  100 + 37.5 × 150.994/98.072 = **157.74 kg/m³ MnSO4**. About 36.6 % of incoming Mn
  deposits per boundary pass. Internal cell circulation and overall ore recovery are unknown.

| Mn stream | kg Mn/t dry EMD |
|---|---:|
| Purified feed, including circulating Mn | 1743.904 |
| Dissolved return to #1629 | 1105.585 |
| Finished powder | 631.936 |
| Unrecovered fines and sludge | 6.383 |

**Closure** using unrounded flows gives 1743.904 = 1105.585 + 631.936 + 6.383.
Net supply is 638.319 kg Mn/t before upstream losses. Calculate dissolved return from
return volume × 100 × 54.938/150.994 and divide deposited Mn between powder and fines.

**Finishing water**. Example 1 of [8] uses two washes totalling 10 L per 3 kg deposit.
Applying that ratio before finishing losses gives **3.37 m³ wash water/t** (ASSUMED
linear scale-up, all fines lost after washing). Add **1.0 m³/t** for neutralisation
including caustic dilution (ASSUMED), giving 4.37 m³/t once through. The example uses
different neutralisation chemistry and provides no plant water balance.
Measure cake retention, residual acidity, base titration and sulfate in filtrate before
setting the rinse endpoint or recycling water. The acid balance excludes retained acidity.
Bath evaporation, reaction water, dryer vapour and liquid densities still need a water balance.

## Decision requested

Review the sulfate interface, test cell, capacity and return assumptions before accepting the
brief. Next propose a block flow diagram with a stream table closing Mn, sulfur and water across
one averaged cycle, varying bleed and wash recovery. Start with specified conversion and ideal
off-gas. Validate an aqueous electrolyte model for Mn²⁺, H⁺, HSO4⁻, SO4²⁻, Na⁺, OH⁻ and H2O
against solubility and vapour-pressure data. No liquid–liquid split is proposed. Bath kinetics,
current efficiency versus impurities and a matched plant balance remain missing.

Calculation maturity and review remain unassessed. Maintainers retain acceptance and Project
updates. No child issue, implemented process, approved design or 3D work follows automatically.

## Evidence and reuse

Access checked 2026-12-27. Patent disclosures are public, with no text reuse licence assumed.
Only facts and original calculations are used. Examples do not establish current plant performance.

1. [US4489043A](https://patents.google.com/patent/US4489043A/en), description of primary and
   secondary leaching zones, read in part for the spent electrolyte connection.
2. [CN102031532A](https://patents.google.com/patent/CN102031532A/en), background paragraph
   on conventional industrial electrolysis, read in part in Chinese and machine translation.
   The proposed gas electrode is excluded.
3. [US3436323A](https://patents.google.com/patent/US3436323A/en), description and Examples 1–2,
   read in part for titanium, repeated stripping and efficiency.
4. [US20150214546A1](https://patents.google.com/patent/US20150214546A1/en), neutralisation and
   water washing examples, indexed excerpts only. Lithium primary application, no numerical transfer.
5. *Manganese Compounds*, Ullmann's Encyclopedia of Industrial Chemistry, original edition,
   [doi:10.1002/14356007.a16_123](https://doi.org/10.1002/14356007.a16_123), §2.1 pp. 224–226,
   §2.1.3.1 pp. 225–226 and §2.1.3.2 pp. 226–230 per #1628. Issue author reports reading these
   sections. Chapter not independently accessed, citation only, no licensed data reused.
6. [CIAAW abridged atomic weights](https://ciaaw.org/abridged-atomic-weights.htm), H, O, S and Mn
   via the [#1629 calculation basis](1629-manganese-sulfate.md), numerical facts only.
7. [NIST CODATA Faraday constant](https://physics.nist.gov/cgi-bin/cuu/Value?f), rounded physical
   constant only.
8. [EP0782972B1](https://patents.google.com/patent/EP0782972B1/en), Example 1, read in part
   for washing and dry-cell discharge testing. Its cell chemistry and test limits do not
   define the proposed alkaline product.
