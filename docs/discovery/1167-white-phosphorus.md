---
stage: design-brief/v1
issue: 1167
gate: unaccepted
reviewed: false
process_id_reserved: null
process_id: null
family: inorganic-chemicals
family_note: ''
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
# White phosphorus from phosphate rock · #1167

P3 discovery brief. EPA [1] documents historical industrial production at
Pocatello, Idaho. **OPEN** current deployment and a consistent plant dataset
for the case below. The largest uncertainty for comparison with the library
is how much prepared rock replaces a tonne of the existing rock proxy.

## Product and gate

**ASSUMED** reference product is 1.000 t liquid white phosphorus at storage,
100 wt% P4 on a dry accounting basis, excluding cover water. **OPEN** measured
purity, entrained solids, water and arsenic limits for each buyer.

Start with dried, agglomerated phosphate rock, silica and coke at the
submerged-arc furnace. Include electrode consumption and iron addition.
Tap calcium-silicate slag and ferrophosphorus separately. Pass the CO and
phosphorus vapour through an electrostatic precipitator, condense phosphorus
by water contact, separate the liquid and store it under water [1, 2].
Include circulating water and mud recovery within the gate. Track net purges
separately. End the gas balance after condensation, before fuel use or flaring.

Exclude mining, beneficiation, pellet making, drying and calcination,
conversion to red phosphorus and downstream combustion to thermal phosphoric
acid. Neither upstream preparation heat nor downstream steam recovery enters
the furnace utility figure.

## Dry screening balance

Idealised phosphate reduction, omitting gangue and iron chemistry, gives

`2 Ca3(PO4)2 + 6 SiO2 + 10 C → P4 + 6 CaSiO3 + 10 CO`.

Using rounded formula masses as in the library proxy, the carbon and CO
terms per tonne are 10 × 12.011 / 123.896 = 0.9694 t C and
10 × 28.010 / 123.896 = 2.261 t CO. Total reacting silica is approximately
6 × 60.08 / 123.896 = 2.91 t. Purchased flux alone cannot meet this
requirement. **OPEN** reactive silica already in the rock and actual slag basicity.

**ASSUMED** combine the prepared charge and midpoints from [2] with the
rounded outputs from [3]. This tests compatibility across reports.
Do not add the coal or substitute the raw rock from [3] at this gate.
All quantities below are tonnes per tonne of product.

- Rock input 10.00 at **ASSUMED** 25 wt% P2O5 dry gives
  10 × 0.25 × 61.948 / 141.943 = 1.091 t P. Implied product recovery
  is 1 / 1.091 = 91.7%. **OPEN** split of the remaining 0.091 t P
  among alloy, slag, dust, mud and other losses.
- Add silica (1.4 + 1.7) / 2 = 1.55, coke (1.4 + 1.6) / 2 = 1.50
  and iron (0.10 + 0.20) / 2 = 0.15 [2]. **ASSUMED** graphite wear
  40 kg / 1,000 = 0.040 [4]. Total input = **13.240**.
- Count 1.000 P4, 8.90 slag, 0.30 ferrophosphorus and 2.80 CO [3].
  **ASSUMED** 0.050 net dust using gross collection from the adjacent
  combustion route [2] with no recycle. Total tracked output = **13.050**.
- **OPEN** input minus output = **+0.190 t**, or 1.44% of input.
  This is unassigned mass. Minor gases, net dry purge solids, recycle
  fractions and differences between source plants need reconciliation.
  Water makeup and discharge require a separate water balance.

The CO alone carries 2.80 × 12.011 / 28.010 = 1.201 t C.
At the proxy's **ASSUMED** 89% coke carbon, coke supplies 1.335 t C
before electrode wear. **OPEN** carbon assays and carbon destinations
before assigning any further fossil emissions.

### Trace carriers

The dust range in [2] implies 50 × (0.01 to 0.06) = 0.5–3 kg F
in collected dust on this basis. EPA [5] identifies uranium, thorium
and radium in slag. **OPEN** measure Cd and F in both dust and slag,
radionuclide activity by isotope in both solids, and check carryover to
gas, condenser purge and product. Reconcile Cd and F in mass units and
radionuclides in Bq against the prepared feed. These are constituents of
the streams above. No allocation to saleable slag or alloy is assumed
pending assays, disposal records and offtake evidence.

## Electricity and gas accounting

EPA [2] gives 14,300–14,500 kWh/t at the electrodes, hence
**14.3–14.5 MWh/t P4**. **ASSUMED** midpoint 14.4. Furnace motors
add 0.05–0.10 MWh/t [2]. **OPEN** total purchased power including
losses, precipitation, water circulation and storage.

For CO + ½ O2 → CO2, the NIST formation enthalpies [6, 7] give
393.51 − 110.53 = 282.98 kJ/mol released, or **10.10 MJ/kg CO**
(lower heating value). At 2.80 t CO that is **28.3 GJ/t P4**.
**ASSUMED** dry gas after removing all P4 from the raw gas in [2]
retains a CO mole fraction of 90 / (100 − 7) = 0.968 with inert
remainder. At 0 °C and 1 atm, ideal gas LHV is then
0.968 × 282.98 / 22.414 = **12.2 MJ/Nm³**. **OPEN** measured
post-condenser composition, moisture and useful heat.

**ASSUMED** no fuel credit. EPA [1] describes calciner use and flaring.
For comparison only, complete oxidation outside the gate gives
2.80 × 44.009 / 28.010 = 4.40 t fossil CO2 if all CO carbon is fossil.
Count either transferred CO with its fate downstream or the combustion
emission in an expanded boundary, never both.

## Library implications

The GLO Tier-0 record `phosphorus-white-electric-furnace` in
`lci/open/chemicals-feeds-b.yaml` uses kg/kg, numerically equal to t/t.
Its 79.11% fluorapatite rock proxy contains 14.577% P at assumed 92%
recovery. Moving to this screen would change rock from 7.4569 to 10.00
with preparation separately required, coke from 1.0892 (ideal carbon
divided by 0.89) to 1.50, and arc power from 13 to 14.4 MWh/t.
It would add silica, iron, electrodes and explicit residue streams.
The proxy burns ideal CO without credit and reports 3.5521 t fossil
CO2 versus 4.40 on the expanded comparison above.

Keep the placeholder unchanged. **OPEN** obtain matched plant assays,
metered utilities and gas destinations, close elemental and water balances,
and decide allocation and upstream pellet supply before replacing it.

### Feed connections

- [phosphorus-pentoxide-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/phosphorus-pentoxide-1) buys P4 for oxidation.
- [phosphorus-pentasulfide-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/phosphorus-pentasulfide-1) combines molten P4 with sulfur.
- [phosphorus-oxychloride-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/phosphorus-oxychloride-1) uses P4 for its chlorination step.
- [sodium-hypophosphite-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/sodium-hypophosphite-1) specifies white phosphorus for alkaline reaction.
- [#1664](https://github.com/ChemE-as-Code/process-library/issues/1664) would take white phosphorus for conversion to red.
- [#1656](1656-triphenylphosphine.md) needs PCl3 for its reference triphenylphosphine route. P4 supplies that feed indirectly via [chlorination](1138-phosphorus-trichloride.md).

## Open source register

1. US EPA, [Elemental Phosphorus](https://archive.epa.gov/epawaste/nonhaz/industrial/special/web/pdf/part5.pdf), A and B.2, White Phosphorus and FMC Facility Process, especially the condenser and storage description beside Exhibit 3. Federal report, FMC contributions treated as reserved, facts only.
2. US EPA, [Industrial Process Profiles, chapter 22](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=2000ZRGC.TXT), process 34 §§1–4, pp. 92–93, and process 35 §§1, 3, p. 94. Public report, contractor rights reserved, individual facts only.
3. US EPA, [Environmental Impact Guidelines for New Source Non-Fertilizer Phosphate Manufacturing Facilities](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=9101E6H0.TXT), p. 93, input/output comparison immediately before the drying discussion. Public report, no redistribution rights assumed, individual facts only.
4. Handan Huayuan Carbon, [FAQ](https://www.huayuancarbon.com/faqs.html?questionCateId=1), submerged furnace paragraph comparing silicon and yellow phosphorus electrode use. Vendor copyright, single estimate only. **OPEN** plant confirmation.
5. US EPA, [TENORM, Phosphate Slag](https://www.epa.gov/radiation/tenorm-fertilizer-and-fertilizer-production-wastes), paragraph on measured activity. US federal work, public domain in the US, facts only.
6. NIST Chemistry WebBook, [CO](https://webbook.nist.gov/cgi/cbook.cgi?ID=C630080&Mask=1), Gas phase thermochemistry, CODATA review formation enthalpy, Cox et al. (1984). NIST compilation rights reserved, single physical fact only.
7. NIST Chemistry WebBook, [CO2](https://webbook.nist.gov/cgi/cbook.cgi?ID=C124389&Mask=1), Gas phase thermochemistry, CODATA review formation enthalpy, Cox et al. (1984). NIST compilation rights reserved, single physical fact only.
