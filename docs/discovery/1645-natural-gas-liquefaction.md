# Natural gas liquefaction · defined brief for #1645

[Issue #1645](https://github.com/ChemE-as-Code/process-library/issues/1645) · priority P3 · proposed,
unreviewed, no process ID reserved. Calculation maturity: not assessed. Parents: #306 and #174.

**Recommendation: model one baseload train with propane-precooled mixed refrigerant (C3MR), driven
by gas turbines, from pretreated gas to LNG in the rundown line.** This cycle has the best public
evidence, including a US filing with train size and compressor power [1]. Cascade and expander plants stay
separate variants, because their machinery and their energy use differ.

**Two boundaries are defined.** Boundary A is the train, up to the rundown line, as the issue asks. Boundary B
is the plant from pretreated gas through storage to the loading gate, as the planning note asks. B is A plus the
existing `lng-terminal-1`, so no tank or boil-off compressor is modelled twice.

Numbers marked [n] come from the source register at the end. ASSUMED marks our own choices.
Numbers marked "calculated" are worked out on this page from sourced and ASSUMED inputs.

## Proposed basis

| Item | Proposal | Status |
|---|---|---|
| Functional unit, boundary A (train) | 1 t LNG in the rundown line to storage | proposed |
| Functional unit, boundary B (plant) | 1 t LNG delivered to the carrier, net of the vapour it returns | proposed |
| Capacity, **nominal case (proposed)** | one train, 5 Mt/a, about 601 t/h | nominal train capacity in [1, 2] |
| Capacity, alternative case | one train, 5.425 Mt/a, about 652 t/h | half of the 10.85 Mt/a that the filing's two-train balances support [1] |
| Operating hours, both cases | 8,322 h/a | ASSUMED; taken from `lng-terminal-1` |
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

| | A: rundown train | B: storage-to-gate plant |
|---|---|---|
| Starts at | pretreated gas | pretreated gas, same point |
| Ends at | LNG in the rundown line, at the terminal's battery limit (`feed:RUNDOWN`) | carrier manifold (`product:SHIP` less `feed:SHIPVAP`) |
| Contains | the train | the train and all of `lng-terminal-1` |
| Boil-off gas | fuel input from outside (`product:BOGOUT`) | internal stream, neither input nor product |
| Use | the new process entry; replaces the `lng-rundown` proxy | results for LNG delivered at the gate |

**Inside A:** propane precooling; the mixed-refrigerant loop with its separators; the main cryogenic
exchanger; refrigerant compressors and gas turbines; air or water coolers; the hydraulic turbine or valve
letdown; end-flash drum and gas compressor; rundown pumps; refrigerant storage and make-up; fuel gas
system, including the boost of returned boil-off from 600 kPa(a) to turbine pressure; cold flare connection.

**Added in B, all from `lng-terminal-1`:** LNG tanks and in-tank pumps; loading and circulation lines; berths
and loading arms; vapour return; boil-off desuperheating and compression to 600 kPa(a); the storage and loading flare.

**Outside both:** gas production; acid gas, water, mercury and heavy-hydrocarbon removal; the carrier and its
voyage; regasification. Off-site power supply is a utility.

**Why B is not a second model.** `lng-terminal-1` already owns the tanks. The new entry should therefore model A
only, and B should be the sum of the two entries. A peak-shaving plant cannot use this terminal: its own
storage-to-gate boundary ends at the gas pipeline and includes its tank, boil-off and vaporisation.

### Storage and boil-off across the interface

The flows are the average case of `lng-terminal-1`, in which the tank inventory is steady over the year. The two
right-hand columns are calculated here. Every flow is ASSUMED in the terminal's own flowsheet.

| Terminal stream | t/h | kg per t rundown (A) | kg per t net LNG (B) |
|---|---|---|---|
| Rundown, S1 | 3,364.6 | 1,000.0 | 1,013.1 |
| LNG pumped to the carrier, S4 | 3,353.9 | 996.8 | 1,009.9 |
| Vapour returned by the carrier, S5 | 33.0 | 9.8 | 9.9 |
| **Net LNG delivered, S4 − S5** | 3,320.9 | 987.0 | **1,000.0** |
| Tank boil-off and displaced vapour, S8 | 8.1 | 2.4 | 2.5 |
| LNG spray into the vapour, S7 | 2.5 | 0.8 | 0.8 |
| **Boil-off to the trains, S9 = S5 + S7 + S8** | 43.7 | **13.0** | 13.1 |

The terminal closes: 3,364.6 t/h of rundown less 43.7 t/h of boil-off is the 3,320.9 t/h delivered.
Its motors take 1.46 kWh per tonne of net LNG: 0.74 for the in-tank pumps and 0.72 for the boil-off compressors.

**Rules against double counting.**

1. **Boil-off mass.** The 13 kg already contains tank heat leak, displaced vapour, carrier return and spray. Add no
   separate storage loss or percentage per day.
2. **Boil-off as fuel.** In B the gas is made from the rundown and burnt in the train. It is not a
   second gas supply and not a product. Its combustion CO2 is counted once, in the turbines.
3. **Flash gas.** End flash happens in the train, before the rundown. The terminal receives subcooled LNG
   (decision D-005), so its boil-off is a different gas.
4. **Compressors.** The terminal compresses boil-off to 600 kPa(a) with grid power. The train counts only the
   further boost, which is still open.
5. **Net cargo.** The terminal's LCA is per tonne of *gross* LNG loaded, S4. Divide by 0.990 to reach the net tonne used
   in B.
6. **Allocation.** The terminal's LCA gives 1.1 % of its burden to the boil-off, by energy. In B that split
   disappears, because LNG is the only product. If the two entries are linked as separate datasets instead, the
   train must take the boil-off *with* that 1.1 %. Taking it as free gas would lose the burden; adding it as
   natural gas would count it twice.
7. **Methane losses.** Apply a whole-plant loss figure once to B, not to the train and the terminal separately.

**Scale.** One nominal train supplies 17.9 % of the terminal's rundown. The figures assume that every terminal
flow and power scales with rundown (ASSUMED), as one train's share of a shared terminal. A stand-alone plant would lose more:
heat leak into two full tanks makes 4.2 t/h of boil-off, or 1.3 kg per tonne at the terminal's rate, but
one such tank behind one nominal train would make 3.5 kg per tonne.

**Heavy hydrocarbons need care at the hand-over.** In the reference filing the scrub column sits
after propane precooling and also yields the gas for methane make-up [1]. Both boundaries move that column
upstream. This is a simplification: the first model must count the precooling duty it needs.

## Energy and mass basis

No chemical reaction takes place except fuel combustion.

**Two capacities, one power figure.** The filing gives each train a nominal capacity of 5 Mt/a and a
maximum above 5.4 Mt/a. Its heat and material balances support 10.85 Mt/a for two trains [1]. It
states one power, 405 MW for both trains: 387 MW from four gas turbines and 18 MW from four electric
helper motors on grid power [1]. It does not say which production rate the power belongs to. We
therefore calculate two cases with the same power, 202.5 MW per train:

- **Nominal case, the proposed basis:** 5 Mt/a per train. Pairing it with the full power is ASSUMED
  and conservative, because a train below its maximum rate should need less.
- **Alternative case:** 5.425 Mt/a per train, the maximum rate. Pairing it with the full power is also
  ASSUMED, but more likely what the filing means. If power scales with production, the nominal train
  needs 187 MW and this column's values per tonne apply to it.

### Boundary A: per tonne of LNG in the rundown line

All values are at 8,322 h/a. Both columns are calculated.

| Quantity | Nominal, 5 Mt/a | Alternative, 5.425 Mt/a | Basis |
|---|---|---|---|
| Refrigeration shaft work | 337 kWh (1,213 MJ) | 311 kWh (1,118 MJ) | 202.5 MW per train [1] |
| of which gas turbines | 322 kWh | 297 kWh | 193.5 MW per train [1] |
| of which helper motors, grid power | 15 kWh | 14 kWh | 9 MW per train [1]; motor losses not counted |
| Turbine fuel needed | 62.3 kg, 2,894 MJ | 57.4 kg, 2,667 MJ | 5.015 kg/s for 93.4 MW [3], 40.1 % on LHV |
| Turbine fuel as share of the LNG's LHV | 5.9 % | 5.4 % | heating values below |
| Supplied by end-flash gas | 34.2 kg, 1,487 MJ | 34.2 kg, 1,487 MJ | single flash to 0.3 mol% N2, vapour with 7.9 mol% N2 |
| Supplied by returned boil-off | 13.0 kg, 569 MJ | 13.0 kg, 569 MJ | average case of `lng-terminal-1` |
| Supplied by pretreated feed gas | 17.0 kg, 838 MJ | 12.4 kg, 611 MJ | closes the fuel balance |
| Pretreated gas needed | 1,051 kg | 1,047 kg | 1,000 LNG + end flash + feed gas to fuel; boil-off is extra |
| Combustion CO2e | about 160 kg | about 148 kg | turbine factor of [3], 2.57 kg CO2e per kg fuel; grid power not counted |

The balance closes on energy, not mass: the three gases total 64.2 kg (nominal) and 59.6 kg
(alternative), more than the turbine fuel in the table, because their average heating value is lower than
that of the fuel in [3].

### Boundary B: per tonne of net LNG delivered

These are the values of A times 1.0131 t of rundown per tonne delivered, plus the terminal's power. The terminal burns
no fuel in its flowsheet.

| Quantity | Nominal | Alternative | Basis |
|---|---|---|---|
| Pretreated gas, the only gas input | 1,065.1 kg | 1,060.4 kg | A × 1.0131 |
| Refrigeration shaft work | 341 kWh | 315 kWh | A × 1.0131 |
| Turbine fuel needed | 63.1 kg, 2,933 MJ | 58.1 kg, 2,703 MJ | A × 1.0131 |
| End-flash gas burnt (internal) | 34.6 kg | 34.6 kg | A × 1.0131 |
| Boil-off gas burnt (internal) | 13.1 kg | 13.1 kg | S9 of the terminal |
| Pretreated gas burnt directly | 17.3 kg | 12.6 kg | closes the fuel balance |
| Grid power | 16.6 kWh | 15.4 kWh | helper motors 15.2 or 14.0, terminal 1.46 |
| Combustion CO2e | about 162 kg | about 149 kg | turbines only; grid power not counted |

**Check for double counting.** The gas input must equal the LNG delivered plus all gas burnt. Nominal:
1,000 + 34.6 + 13.1 + 17.3 = 1,065.1 kg. Alternative: 1,000 + 34.6 + 13.1 + 12.6 = 1,060.4 kg. Both close to rounding.
Adding the boil-off as an extra gas input would overstate the gas by 13.1 kg, or 1.2 %.

**The boil-off varies with loading.** It is 6.5 kg per tonne of rundown without a carrier and 16.8 kg while loading.
Even at 16.8 kg, end flash and boil-off cover less than the turbine fuel in both capacity cases, so no surplus gas
leaves the plant. This holds for the shared terminal, with the train at full rate.

### Limits and checks

**Operating hours.** The filing states none beside the power. At 8,760 h/a the shaft work rises to
355 kWh (nominal) and 327 kWh (alternative). All readings of A together span 311–355 kWh.

**Heating values.** All are lower heating values at 25 °C. None is a measured value for the stream.

| Stream | LHV, MJ/kg | Basis |
|---|---|---|
| Turbine fuel | 46.5 | calculated from the turbine fuel analysis in [3], 95.3 mol% CH4 and 4.0 mol% N2 |
| End-flash gas | 43.5 | calculated; ASSUMED composition 92.1 mol% CH4 and 7.9 mol% N2, the vapour of `lng-terminal-1` decision D-006 |
| Returned boil-off | 43.8 | calculated from stream S9 of `lng-terminal-1`, average case, 12.3 % N2 by mass; composition ASSUMED there |
| LNG | 49.4 | calculated from the rundown composition, ASSUMED in `lng-terminal-1` decision D-004 |
| Pretreated feed gas | 49.2 | calculated from the feed composition in the proposed basis |

The component values are methane 50.01 (library registry), ethane 47.49, propane 46.35 and butanes
45.7 MJ/kg (`lng-terminal-1` decision D-024, checked against [14]). Nitrogen and CO2 count as zero. The traces of
C5+ in the turbine fuel take the butane value (ASSUMED). The terminal's LCA rounds
its two products to 49.3 and 43.6 MJ/kg; using these here would move the feed gas to fuel by less than 0.1 kg.

**What the figures rest on.** The filing gives required power, not measured consumption. The turbine
efficiency comes from another project's machine, at its rated test point [3]. The heating value of the
turbine fuel cancels out of its mass and its CO2e, but not out of the split between the three gases. The
flash uses the vapour composition that `lng-terminal-1` calculated at 115 kPa(a), so the end-flash figure
is a screening value.

**Checks of boundary A against other sources.**

- **Fuel.** The US national laboratory NETL uses 2.78–3.35 MJ per kg of gas liquefied, pretreatment
  included [4]. Ours excludes pretreatment: 2.89 MJ in the nominal case is inside that range, 2.67 MJ in the
  alternative case just below it.
- **Turbine CO2e.** The filing estimates 1,844,601 short tons a year for 386.8 MW of turbine power
  [1]. That is 167 kg per tonne at 10 Mt/a and 154 kg at 10.85 Mt/a. Ours are about 4 % lower in both
  cases. At 8,760 h/a they would be 169 and 155 kg, so the filing probably assumes year-round operation.
- **Whole plants.** The US average for 2020 was 248 kg CO2 per tonne of LNG, with acid gas and purchased
  electricity counted [13]. The LNG Canada application expected 150 kg CO2e per tonne [3].

**Losses.** Methane emissions of US plants averaged 0.32 kg per tonne of LNG in 2020 [13]. The LNG Canada
application counted flare CO2 as 0.3 % of LNG mass [3]. Neither is in the tables above. A source gives storage
boil-off as 0.02–0.1 % a day [4]; the terminal's 0.05 % (ASSUMED) lies inside that range and is already in the 13 kg.

**Electric drive** moves the turbine fuel to the grid. The electric Freeport plant shows the effect:
0.011 kg CO2e per kg LNG on site, but 0.22 kg with its electricity [13]. End-flash and boil-off gas
then need another use. The filing names deeper subcooling or recycling to the feed, both at extra
power [1].

## Overlap with the library

- **[lng-terminal-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/lng-terminal-1)
  (#362) is an export terminal.** It stores and loads LNG and returns compressed boil-off to the
  trains. It does not regasify, as the planning note on #1645 assumed. Our product is its
  `feed:RUNDOWN`, and its `product:BOGOUT` is our fuel input. Together the two entries form boundary B. It takes 3,365 t/h from four trains, against about
  601 t/h from one of ours in the nominal case.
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
is **`lng-rundown`**, used by the terminal's `feed:RUNDOWN`. Only a dataset of boundary A may replace it. One of
boundary B would count storage and loading twice, because the terminal adds them itself. The proxy has two inputs per kg of LNG:

| Proxy input | Now | With a liquefaction dataset |
|---|---|---|
| Natural gas | 1 kg, taken as methane | pretreated gas with the real composition, about 1.05 kg including fuel, in both cases |
| Liquefaction heat | 4.5 MJ delivered, ASSUMED; 5.2 MJ of fuel at the furnace efficiency of 0.87 | 2.9 MJ of turbine fuel (nominal; 2.7 MJ alternative), already part of the gas input except the returned boil-off; plus about 15 kWh of grid power per tonne |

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
| Production rate behind the 405 MW | open; not stated in [1], both pairings above are ASSUMED |
| Refrigerant compressor efficiency and split of the 202.5 MW per train between loops | open |
| Design ambient temperature, cooling medium and turbine derating | open |
| Scrub column duty, end-flash pressure and flash compressor power | open; not in the shaft work above |
| Boost of returned boil-off from 600 kPa(a) to turbine fuel pressure | open; belongs to the train, not in the shaft work above |
| Carrier vapour return | open; the terminal's average flow rests on a design envelope of 52.5 t/h while loading, but its arms pass at most about 38 t/h. At that limit, boil-off falls by about 2.7 kg per tonne of rundown and the train burns about 2.4 kg more feed gas |
| Use of boil-off when the train is stopped | open; the terminal's average case covers only the hours with rundown |
| Fuel gas for the terminal's flare pilots, purge and tank make-up | open; supplied by the trains, not in its flowsheet |
| Refrigerant make-up and plant availability | open; needs operator or vendor data |

## Next deliverable

After a person accepts the boundaries, draw a **block flow diagram with a balanced C3MR train** (boundary A), at the
nominal 5 Mt/a, with rundown and boil-off as named connections to `lng-terminal-1`. Report boundary B from the
two entries together. Test the train against 311–355 kWh/t, and against the 292–300 kWh/t of technical reports [7].
Refrigerant composition should be solved, not copied. The cascade on the same basis comes next. No
automatic progression to 3D.

- [x] Library and issue overlap checked; train and storage-to-gate boundaries proposed.
- [x] Sources recorded with access and reuse limits.
- [x] Routes compared; dependencies identified.
- [ ] Both boundaries, nominal capacity and its power pairing, feed and geography accepted by a person.
- [ ] Mercury limit, ambient design point and property method settled.

## Source register

All sources were read on 2026-12-27 in the parts named. We use facts and our own calculations only.

1. FERC (2018), [Gulf LNG Liquefaction Project, Draft Environmental Impact Statement](https://www.energy.gov/sites/default/files/2019/01/f59/draft-eis-0504-gulf-lng-2018-11_0.pdf),
   FERC/DEIS-0290D, pp. ES-2, 1-6 (footnote 6), 2-4 to 2-5, 3-11 to 3-13 and 4-146 to 4-147. US federal agency document. A
   project proposal, not operating data.
2. FERC (2019), [Gulf LNG Liquefaction Project, Final Environmental Impact Statement, front matter and section 1](https://www.energy.gov/sites/prod/files/2019/04/f62/final-eis-0504-gulf-lng-2019-04-front-chp-1.pdf),
   FERC/FEIS-0290F. US federal agency document. We did not check the 405 MW against the later
   sections of the final version.
3. LNG Canada (2014), [Greenhouse Gas Management Technical Data Report](https://projects.eao.gov.bc.ca/api/document/5886905ce036fb0105768a9b/fetch/Greenhouse%20Gas%20Management%20Technical%20Data%20Report.pdf),
   Table 3.0-2 (feed and turbine fuel analyses) and sections 3, 5 and 6. It states no heating value for the
   turbine fuel. Public filing, all rights reserved: facts only.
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
14. NIST Chemistry WebBook, SRD 69, gas-phase enthalpies of combustion of
    [ethane](https://webbook.nist.gov/cgi/cbook.cgi?ID=C74840&Mask=1),
    [propane](https://webbook.nist.gov/cgi/cbook.cgi?ID=C74986&Mask=1),
    [n-butane](https://webbook.nist.gov/cgi/cbook.cgi?ID=C106978&Mask=1) and
    [isobutane](https://webbook.nist.gov/cgi/cbook.cgi?ID=C75285&Mask=1). Converted to lower heating values with
    44.0 kJ per mol of water. Facts only.

**Discovery pointers, not read here:** the Ullmann chapters
[Natural Gas](https://doi.org/10.1002/14356007.a17_073.pub2) and
[Cryogenic Technology](https://doi.org/10.1002/14356007.b03_20.pub2). Route families come from their
scope notes in #1645. No chapter content or number is used.
