# Natural gas liquefaction · defined brief for #1645

[Issue #1645](https://github.com/ChemE-as-Code/process-library/issues/1645) · priority P3 · proposed,
unreviewed, no process ID reserved. Calculation maturity: not assessed. Parents: #306 and #174.

**Recommendation: model one baseload train with propane-precooled mixed refrigerant (C3MR), driven
by gas turbines, from pretreated gas to LNG in the rundown line.** This cycle has the best public
evidence, including a US filing with train size and compressor power [1]. Cascade and expander plants stay
separate variants, because their machinery and their energy use differ.

Numbers marked [n] come from the source register at the end. ASSUMED marks our own choices.
Numbers marked "calculated" are worked out on this page from sourced and ASSUMED inputs.

## Proposed basis

| Item | Proposal | Status |
|---|---|---|
| Functional unit | 1 t LNG in the rundown line to storage | proposed |
| Capacity | one train, 5 Mt/a nominal | sourced [2] |
| Operating hours | 8,322 h/a, so about 600 t/h | ASSUMED; taken from `lng-terminal-1` |
| Geography | US Gulf Coast, warm and humid air | location of the reference filing [1]; design temperature open |
| Feed, mol% | CH4 93.11, C2H6 4.48, C3H8 1.35, i-C4H10 0.21, n-C4H10 0.29, N2 0.56 | calculated: the feed gas of [3] without CO2, He and C5+ |
| Feed limits | about 50 ppmv CO2, below 0.5 ppmv water, below 10 ppmv C5+ | sourced [4] |
| Mercury in the feed | removed upstream; limit open | no open limit found |
| Feed pressure | 6,500 kPa(a) | ASSUMED; a published C3MR study uses 6,440 kPa [5] |
| Feed temperature | near ambient, after the dryers | ASSUMED; value open |
| LNG composition | N2 0.3 mol%, about 93 mol% CH4 | ASSUMED; `lng-terminal-1` decision D-004 |
| LNG state | −161.5 °C, 215 kPa(a) | ASSUMED; `lng-terminal-1` decision D-005, at its tank inlet |

The gas analysis comes from western Canada and the train size from Mississippi. This is deliberate:
the first matches the library's terminal, the second has public power data. The person accepting
the brief should confirm the mix or pick one site.

The 0.3 mol% nitrogen is stricter than the usual ceiling. A patent describes less than 1 mol% as the
target for LNG [6]. A looser specification would shrink the end flash.

## Route comparison

Specific power is compressor or shaft work per tonne of LNG. The sources use different feeds, ambient
temperatures and boundaries, so small differences between rows are not a ranking.

| Route | Specific power, kWh/t LNG | For | Against | Decision |
|---|---|---|---|---|
| Propane-precooled mixed refrigerant | 292–300 in technical reports, 200–410 across published studies [7] | common in US export plants [4]; public train data [1] | propane inventory; refrigerant composition to optimise | **reference** |
| Cascade of pure refrigerants | 324–384 in technical reports, 205–341 across studies [7] | fixed refrigerant composition; also common in the US [4] | more compressor services | variant, next to test |
| Single mixed refrigerant | 220–480 across studies [7] | one loop, few machines | higher power than precooled cycles | variant for mid-size and peak shaving |
| Dual mixed refrigerant | 212–414 across studies [7] | precooling can follow a cold climate | two compositions to optimise | variant for a cold site |
| Closed gas-expander cycle | 320 calculated for a multi-expander design, 440 for its comparison case [8]; twice the cascade in another review [9] | gaseous refrigerant, simple to start and stop | highest power of the families in [9] | peak-shaving variant |
| Pipeline letdown expander | no added energy; at most 15.4 % of a 10 MPa feed liquefied in one simulation [10] | uses pressure otherwise lost in a regulator [11] | needs a low-pressure gas user; most gas is not liquefied | separate small-plant variant |

**Peak shaving is a different plant, not a smaller train.** It fills a tank over 50 to 300 days a year
[12], so storage, boil-off and vaporisation belong inside its boundary. Expander plants are the most
common type there [12]. For the letdown plant, the functional unit must also count the gas
delivered at low pressure.

The sources disagree on cascade against C3MR. One review puts the cascade at 330 kWh/t and C3MR 15 %
higher [9], while the technical reports in [7] show the opposite order. A fair ranking needs our own
models on one feed, one ambient temperature and one minimum approach.

## Boundary

**Inside:** propane precooling; the mixed-refrigerant loop with its separators; the main cryogenic
exchanger; refrigerant compressors and gas turbines; air or water coolers; the hydraulic turbine or valve
letdown; end-flash drum and gas compressor; rundown pumps; refrigerant storage and make-up; fuel gas
system; cold flare connection.

**Outside:** gas production; acid gas, water, mercury and heavy-hydrocarbon removal; LNG storage and
loading; boil-off compression at the tanks; shipping and regasification. Off-site power supply is a
utility.

**Storage stays outside for the baseload train.** The planning note on #1645 suggested including
storage to the gate, while the issue ends at the rundown line. We follow the issue because
`lng-terminal-1` already owns the tanks. Compressed boil-off returns to the train as a fuel input.

**Heavy hydrocarbons need care at the hand-over.** In the reference filing the scrub column sits
after propane precooling and also yields the gas for methane make-up [1]. Our boundary moves that column
upstream. This is a simplification: the first model must count the precooling duty it needs.

## Energy and mass basis

No chemical reaction takes place except fuel combustion. The figures below are per tonne of LNG.

| Quantity | Value | Basis |
|---|---|---|
| Refrigeration shaft work | 311 kWh (1,120 MJ) | calculated: 405 MW for two trains [1], 10.85 Mt/a [1, 2], 8,322 h/a |
| Same work, other readings | 311–355 kWh | calculated: 10 to 10.85 Mt/a, 8,322 to 8,760 h/a |
| Gas turbine efficiency | 40 % on LHV | calculated: 93.4 MW from 5.015 kg/s of fuel [3], 46.5 MJ/kg |
| Turbine fuel | 2,790 MJ, 5.7 % of the LNG's LHV | calculated |
| End-flash gas | 34 kg, 1,480 MJ | calculated: single flash to 0.3 mol% N2, vapour with 7.9 mol% N2 |
| Boil-off returned by the terminal | 13 kg, 570 MJ | calculated from the average case of `lng-terminal-1` |
| Fuel still drawn from the feed | 15 kg, 740 MJ | calculated: closes the fuel balance |
| Pretreated gas needed | 1,049 kg | calculated: 1,000 LNG + 34 end flash + 15 fuel; boil-off is extra |
| Combustion CO2e | about 155 kg | calculated with the turbine factor of [3], 2.57 kg CO2e per kg fuel |

**What the figures rest on.** The filing gives the power required to run the refrigeration
compressors, not measured consumption, and it does not state operating hours beside it. The turbine efficiency
comes from another project's machine, at its rated test point [3]. The flash uses the vapour
composition that `lng-terminal-1` calculated at 115 kPa(a), so the end-flash figure is a screening
value.

**Checks against other sources.**

- **Fuel.** The US national laboratory NETL uses 2.78–3.35 MJ per kg of gas liquefied, pretreatment
  included [4]. Ours excludes pretreatment and sits at the lower end.
- **Turbine CO2e.** The filing estimates 1,844,601 short tons a year for the refrigeration turbines
  [1]. That is 154 kg per tonne at 10.85 Mt/a, close to our 155 kg.
- **Whole plants.** The US average for 2020 was 248 kg CO2 per tonne of LNG, with acid gas and purchased
  electricity counted [13]. The LNG Canada application expected 150 kg CO2e per tonne [3].

**Losses.** Methane emissions of US plants averaged 0.32 kg per tonne of LNG in 2020 [13]. The LNG Canada
application counted flare CO2 as 0.3 % of LNG mass [3]. Storage boil-off of 0.02–0.1 % a day [4]
belongs to the terminal, or to the peak-shaving variant.

**Electric drive** moves the turbine fuel to the grid. The electric Freeport plant shows the effect:
0.011 kg CO2e per kg LNG on site, but 0.22 kg with its electricity [13]. End-flash and boil-off gas
then need another use. The filing names deeper subcooling or recycling to the feed, both at extra
power [1].

## Overlap with the library

- **[lng-terminal-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/lng-terminal-1)
  (#362) is an export terminal.** It stores and loads LNG and returns compressed boil-off to the
  trains. It does not regasify, as the planning note on #1645 assumed. Our product is its
  `feed:RUNDOWN`, and its `product:BOGOUT` is our fuel input. It takes 3,365 t/h from four trains, against about
  600 t/h from one of ours.
- **Technology mismatch.** The terminal is modelled on LNG Canada. A C3MR train on the Gulf Coast
  would be a proxy for that site, not its design.
- **[natural-gas-processing-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/natural-gas-processing-1)
  (#181)** delivers sales gas at 7,000 kPa(a) with CO2 removed to 50 ppmv. It has no mercury
  guard bed, and its gas analysis lacks mercury and C4+. It is a possible upstream link once those gaps are closed.
- **[asu-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/asu-1) (#173)** and
  hydrogen liquefaction (#1035) share cold-box and refrigeration-cycle methods.
- **LPG recovery (#1067)** could supply propane make-up. **Helium recovery (#1126)** and nitrogen
  rejection are optional modules for other feeds.

### What a real entry would replace in the inventory

The planning note names a proxy `lng-liquefaction`. No such key exists. The proxy in
[lci/mappings.yaml](https://github.com/ChemE-as-Code/process-library/blob/main/lci/mappings.yaml)
is **`lng-rundown`**, used by the terminal's `feed:RUNDOWN`. It has two inputs per kg of LNG:

| Proxy input | Now | With a liquefaction dataset |
|---|---|---|
| Natural gas | 1 kg, taken as methane | pretreated gas with the real composition, about 1.05 kg including fuel |
| Liquefaction heat | 4.5 MJ delivered, ASSUMED; 5.2 MJ of fuel at the furnace efficiency of 0.87 | about 2.8 MJ of turbine fuel, already part of the gas input |

The proxy's fuel is 1.5 to 1.9 times the NETL range [4], although both include pretreatment. A
future change should replace both inputs together: keeping the 1 kg of gas plus separate heat
would count the fuel twice. Pretreatment then needs its own dataset, with its vented CO2. This brief
changes no mapping.

## Equipment, materials and hazards

These points are engineering judgement to check in design, except where a source is given.

- **Exchangers.** Propane kettles for precooling and a coil-wound main exchanger. Brazed aluminium
  plate-fin units are the alternative for small plants, and the reason mercury must be removed.
- **Materials.** Carbon steel only where metal stays above its low-temperature limit. Low-temperature
  steel in the coldest propane service; aluminium, stainless steel or 9 % nickel steel in LNG service.
- **Refrigerant.** Nitrogen, methane, ethane and propane. In the filing, methane comes from the feed gas,
  ethane and propane arrive by truck, and nitrogen is made on site [1]. Leakage rates are not public.
- **Hazards.** Propane and mixed-refrigerant vapour clouds, LNG spills, brittle fracture after a
  cold leak, blocked exchangers from freezing CO2, water or benzene, and compressor surge or settle-out.

## Model needs and open points

| Need | Status |
|---|---|
| Mixture equation of state for feed and refrigerant | **Gap.** `lng-terminal-1` records that no `cheme` property package covers LNG and uses GERG-2008 through CoolProp. Compare Peng–Robinson with GERG-2008 |
| Multistream exchanger with minimum approach along its length | support in `cheme` to be checked; report composite curves |
| Refrigerant composition and pressure levels | design variables; no public composition adopted here |
| Refrigerant compressor efficiency and split of the 405 MW between loops | open |
| Design ambient temperature, cooling medium and turbine derating | open |
| Scrub column duty, end-flash pressure and flash compressor power | open; not in the 311 kWh |
| Refrigerant make-up and plant availability | open; needs operator or vendor data |

## Next deliverable

After a person accepts the boundary, draw a **block flow diagram with a balanced C3MR train**, then test
it against 292–355 kWh/t. Refrigerant composition should be solved, not copied. The cascade on the
same basis comes next. No automatic progression to 3D.

- [x] Library and issue overlap checked; boundary proposed.
- [x] Sources recorded with access and reuse limits.
- [x] Routes compared; dependencies identified.
- [ ] Capacity, feed and geography accepted by a person.
- [ ] Mercury limit, ambient design point and property method settled.

## Source register

All sources were read on 2026-12-27 in the parts named. We use facts and our own calculations only.

1. FERC (2018), [Gulf LNG Liquefaction Project, Draft Environmental Impact Statement](https://www.energy.gov/sites/default/files/2019/01/f59/draft-eis-0504-gulf-lng-2018-11_0.pdf),
   FERC/DEIS-0290D, pp. 2-4 to 2-5, 3-11 to 3-13 and 4-146 to 4-147. US federal agency document. A
   project proposal, not operating data.
2. FERC (2019), [Gulf LNG Liquefaction Project, Final Environmental Impact Statement, front matter and section 1](https://www.energy.gov/sites/prod/files/2019/04/f62/final-eis-0504-gulf-lng-2019-04-front-chp-1.pdf),
   FERC/FEIS-0290F. US federal agency document. We did not check the 405 MW against the later
   sections of the final version.
3. LNG Canada (2014), [Greenhouse Gas Management Technical Data Report](https://projects.eao.gov.bc.ca/api/document/5886905ce036fb0105768a9b/fetch/Greenhouse%20Gas%20Management%20Technical%20Data%20Report.pdf),
   Table 3.0-2 and sections 3, 5 and 6. Public filing, all rights reserved: facts only.
4. Roman-White et al. (2019), [Life Cycle Greenhouse Gas Perspective on Exporting Liquefied Natural Gas from the United States: 2019 Update](https://www.energy.gov/sites/prod/files/2019/09/f66/2019%20NETL%20LCA-GHG%20Report.pdf),
   NETL, Exhibit 5-7 (p. 16) and Appendix B.1 (p. B-1). US federal laboratory report. Its energy values
   and most feed limits cite Mallapragada et al. (2018), and the C5+ limit Smith and Doong (2016); we did not read
   either. The heating-value basis is not stated beside the values.
5. Cui et al. (2024), [A New Multi-Objective Optimization Strategy for Improved C3MR Liquefaction Process](https://doi.org/10.3390/pr12030542),
   Processes 12, 542, Table 4. CC BY 4.0. Simulation.
6. [US 11,079,176 B2](https://patents.google.com/patent/US11079176B2/en) (2021), description, background on
   nitrogen. Patent text: facts only.
7. Ghorbani et al. (2025), [Advancing Hybrid Cryogenic Natural Gas Systems](https://www.mdpi.com/1996-1073/18/6/1443),
   Energies 18, 1443, sections on the specific power of each cycle. CC BY 4.0. Its ranges collect many studies with different
   boundaries.
8. [US 9,163,873 B2](https://patents.google.com/patent/US9163873B2/en) (2015), description. Patent text: facts
   only. Values calculated by the applicant.
9. Wu et al. (2022), [A Critical Analysis of Natural Gas Liquefaction Technology](https://www.techscience.com/fdmp/v18n1/45569/html),
   FDMP 18(1), Table 1 and the text before it. CC BY 4.0. We do not use its dual-mixed-refrigerant ratio, which
   conflicts with [7].
10. International Institute of Refrigeration, [abstract record 140576](https://iifiir.org/en/fridoc/140576), on
    liquefaction at pressure-reducing stations. Abstract only; the paper was not read. Facts only.
11. [US 6,581,409 B2](https://patents.google.com/patent/US6581409B2/en) (2003), abstract and description.
    Patent text: facts only.
12. Gao et al. (2022), [The Design and Optimization of Natural Gas Liquefaction Processes: A Review](https://doi.org/10.3390/en15217895),
    Energies 15, 7895, p. 45. CC BY 4.0.
13. US DOE (2024), [Energy, Economic, and Environmental Assessment of U.S. LNG Exports, Appendix C](https://www.energy.gov/sites/default/files/2024-12/LNGUpdate_AppendixC_Dec2024.pdf),
    Table 13, p. C-18. US federal agency report.

**Discovery pointers, not read here:** the Ullmann chapters
[Natural Gas](https://doi.org/10.1002/14356007.a17_073.pub2) and
[Cryogenic Technology](https://doi.org/10.1002/14356007.b03_20.pub2). Route families come from their
scope notes in #1645. No chapter content or number is used.
