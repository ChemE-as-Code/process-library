# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes. Values
are in `process/flowsheet.yaml` (design case) and `process/design-basis.yaml`; this file keeps
the reasons. Every value marked ASSUMED is an engineering choice of this concept study. "Per t"
means per tonne of dry coke unless stated.

## Sources

Open sources only. No table, figure or passage is copied; single figures are used as facts with
their table cited. No encyclopedia and no licensed database was used.

| id | source | used for | read |
|---|---|---|---|
| SRC-1 | Remus R. et al. (2013), Best Available Techniques Reference Document for Iron and Steel Production, JRC, EUR 25521 EN, doi:10.2791/97469 (the "BREF") | process, ranges of inputs, products and emissions, example energy balance | chapter 5 read (2026-12-23); the JRC server was down, so the archived copy of the same PDF was read |
| SRC-2 | US EPA (2008), AP-42 section 12.2 Coke Production, May 2008, <https://www.epa.gov/sites/default/files/2020-11/documents/c12s02_may08.pdf> | emission factors, CO2 of pushing, benzole recovery | read (2026-12-23) |
| SRC-3 | Sciążko M., Mertas B., Kosyrczyk L., Sobolewski A. (2020), Energies 13:4953, doi:10.3390/en13184953, CC BY 4.0 (`NOTICE.md`) | coal analyses and blend, oven temperatures, cross-checks | read (2026-12-23) |
| SRC-4 | IPCC (2006), Guidelines for National Greenhouse Gas Inventories, Vol. 2 ch. 1 and Vol. 3 ch. 4 | comparison only: coke oven gas 44.4 kg CO2/GJ, coke 0.56 t CO2/t | **not read here**: the site refused access; the two figures are those the library already records (`lci/open/coke.yaml`, `iron-steel-1`) |
| SRC-5 | NASA Glenn thermodynamic data shipped with Cantera (BSD licence) | enthalpies and heating values in `scripts/balance.py` | used |

The BREF itself warns that its Table 5.2 mixes old and new plants and is not meant for
benchmarking calculations. A value inside its range is plausible, not validated.

Library issue: ChemE-as-Code/process-library#970.

## D-001 Route and boundary (2026-12-23)

**Decision.** A by-product (slot oven) battery with gas recovery, from coking coal as charged to dry
coke. Inside the boundary: charging and carbonisation, pushing, wet quenching, gas cooling, tar
separation, H2S and NH3 scrubbing with a Claus plant, benzole wash, and underfiring with the
plant's own gas. Products: coke with its breeze, net clean gas, crude tar, crude benzole, sulfur.

**Reason.** It is the route of the BREF's chapter 5 and the one the issue asks for.

**Rejected.**
- *Heat-recovery ovens:* they burn the gas and make no gas, tar or benzole.
- *Use of the gas in the steelworks:* outside the boundary; `iron-steel-1` has its own gas network.

Outside too: coal mining and transport, coal and coke yards, tar distillation, benzole refining and
the biological waste water treatment.

## D-002 Capacity: 160 t/h of dry coke (2026-12-23)

**Decision.** 1.4 Mt/a over 8760 h/a: 160 t/h, a year average.

**Reason.** The BREF's example plant (Figure 5.11) has this size, and its energy figures are used here
(D-008). A battery stays hot all year, so 8760 h/a is ASSUMED. Single ovens work in batches; the
flowsheet shows their average.

## D-003 Coal blend (2026-12-23)

**Decision.** The ultimate analyses of nine coals (SRC-3, Table 2) mixed by the shares of one
industrial blend (Table 6), brought to the dry basis and normalised: C 82.5, H 4.4, O 3.3, N 1.3,
S 0.6, ash 7.9 wt%; volatile matter 26 % (dry, ash-free). Charged with 8 wt% moisture (Table 3).
Net calorific value 32 357 kJ/kg dry, from the same tables.

**Reason.** It is an openly licensed, complete analysis of a real coke oven blend.

**Consequence.** The blend is low in oxygen (3.3 wt%), which limits the water, CO and CO2 the ovens
can form (D-009). Coal and coke are carried as elements plus ash; the ash is lumped as silica.

## D-004 Carbonisation as a black-box yield step (2026-12-23)

**Decision.** Step CARB sends a fixed share of each coal element to each product
(`process/reactions.yaml`). All shares are **ASSUMED**; there are no pyrolysis kinetics.

| element | shares |
|---|---|
| carbon | methane 5.4 %, ethylene 0.80 %, ethane 0.35 %, tar 3.4 %, benzole 1.07 %; CO and CO2 as the oxygen allows; the rest stays in the coke |
| oxygen | CO 36 %, CO2 19 %, water 45 %; none in the coke |
| sulfur | H2S 27 %; the rest in the coke |
| nitrogen | ammonia 15 %, N2 23 %; the rest in the coke |
| hydrogen | what the products take; of the remainder 16 % stays in the coke and 84 % is H2 |

Final coke temperature 1050 °C and mean gas temperature 850 °C are the averages of SRC-3's industrial
oven (section 4.4). The BREF gives 1000 to 1100 °C for the coke.

**How they were chosen.** They were tuned by hand until the gas, tar, benzole and sulfur lay inside the
BREF's ranges. Those ranges are therefore not a test of the model. The coke yield follows from the
element balance.

**Substitutes.** Tar is naphthalene and benzole is benzene, as in SRC-3. Ethylene and ethane stand for
the BREF's CxHy.

## D-005 Pushing and wet quenching (2026-12-23)

**Decision.**
- *Pushing:* 0.33 % of the coke's carbon burns, set from AP-42's 8.00 kg CO2 per t of coal (Table
  12.2-9). Only the air that reacts is carried.
- *Quenching:* water, in a tower with baffles. The amount evaporated comes from the heat of the hot
  coke, cooled to 80 °C (BREF section 5.1.2.5): 0.627 m3/t (BREF 0.5 to 1).
- The quench water is a water resource (raw or recycled plant water, ASSUMED).

**Rejected.** *Dry quenching with steam recovery:* the BREF lists it as an option with high steam
export. It is left out because the open data for wet quenching is more complete and the choice is
site-specific. It would recover part of the 1597 MJ/t that the hot coke loses here.

Water held by the quenched coke is not carried (L-4).

## D-006 Gas cooling and cleaning (2026-12-23)

**Decision.**

| step | specification | basis |
|---|---|---|
| cooling, decanter, tar precipitator | gas to 25 °C; all tar and all water removed | ASSUMED |
| H2S and NH3 scrubbers with stripper | 97 % of the H2S, 99 % of the NH3 | ASSUMED; the BREF gives above 95 % H2S for this type (section 5.1.4.4) |
| Claus plant with ammonia destruction | all NH3 to N2, 96 % of the H2S to sulfur; tail gas back to the gas | ASSUMED; the BREF gives close to 99.9 % NH3 destruction (section 5.3.12.4) |
| benzole wash | 95 % | AP-42 section 12.2.1.4 |

The ammonia outlet is N2 and water from the Claus furnace, and the sulfur outlet is liquid sulfur
(1.92 kg/t). The surplus condensate (0.133 m3/t) goes to biological treatment.

**Rejected.** Ammonium sulfate and sulfuric acid as products: the BREF describes both, but they need a
further reagent or a further plant.

## D-007 Underfiring with the plant's own gas (2026-12-23)

**Decision.** Only clean coke oven gas is burnt. Its amount is a design specification solved with
`scripts/balance.py`: heat through the walls plus waste gas loss.

| MJ/t | |
|---|---|
| hot coke at 1050 °C | 1597 |
| raw gas and vapours at 850 °C | 877 |
| moisture evaporated | 261 |
| surface losses (BREF Figure 5.11) | 545 |
| **through the walls** | **3279** |
| waste gas at 250 °C (ASSUMED), 4 vol% O2 wet (ASSUMED) | 400 |
| **underfiring** | **3679** |

The heat of the pyrolysis reactions is taken as zero (SRC-3, Table 8: -26.5 kJ/kg for the blend). The
products carry 2050 kJ per kg of coal charged; SRC-3 finds about 1900.

**Note.** This takes 50.3 % of the clean gas. AP-42 says 35 to 40 % is normally returned to the ovens.
The heat demand is inside the BREF's range and the gas energy near its lower end, so the share is
high. Steelworks often fire blast furnace gas instead and free the coke oven gas; that needs a gas
from outside the boundary.

Combustion is complete in the model. Measured CO, CH4 and NOx are estimates (D-012).

## D-008 Utilities and enthalpies (2026-12-23)

**Decision.**
- *Electricity* 63 MJ/t and *steam* 188 MJ/t: the BREF's example plant (Figure 5.11), inside 20 to 230
  and 60 to 800 MJ/t (Table 5.2). They are inputs, not results. The exhauster (15 kPa, 70 % isentropic
  efficiency, ASSUMED) is 0.40 MW of the 2.8 MW.
- *Cooling water* 25/35 °C (ASSUMED), 65.2 MW. Cooling the gas to 25 °C needs colder water for the last
  degrees; that chilling is not counted.
- *Enthalpies* from SRC-5: coke as graphite and silica, its bound hydrogen and nitrogen as gases.

**Process water (2026-12-24).** 0.107 m3/t of make-up, 17.1 t/h, counted in the LCI (`consumable:process-water`):

| m3/t of coke | |
|---|---|
| total process water, lower bound of the BREF's range (Table 5.2: 0.24 to 1.5) | 0.240 |
| of which this plant's own condensate (S25) | 0.133 |
| **make-up** | **0.107** |

The BREF's process water is not a purchase: note 10 of Table 5.2 and section 5.2.2.2 define it as the total
flow from the ammonia still, which contains the coal water. The condensate is therefore deducted, or it
would be counted twice. The lower bound is the maintainer's choice (review of #970), so the make-up is a
**low estimate**. That all of it is bought water is ASSUMED. The make-up leaves with the condensate to
waste water treatment, which counts it too. At 3 % of the input mass it is not cut off. It is not a stream
(L-3).

**Rejected.** The mean effluent of four plants (BREF Table 5.24: 0.59, 0.44, 0.69, 0.65), 0.593 m3/t, used
here first: it would give a make-up of 0.459 m3/t, but part of that flow is condensed steam and other
waste waters.

**Unknown inputs (2026-12-24).** No open figure was found for wash oil, the still's alkali, the Claus
catalyst and the refractories. They are reported gaps with a placeholder amount of 0. Before, they were
cut-offs of 0 kg, which stated a zero nobody had found.

**Cut off with an amount.** Compressed air, at most 15 Nm3/t (0.5 % of the input mass), and bottled nitrogen
and oxygen, 0.0047 and 0.0007 Nm3/t (BREF Table 5.2).

## D-009 Results against the BREF (2026-12-23)

Printed by `scripts/balance.py`. Coke and gas are on the dry basis; coal is dry unless "charged".

**Balances.** Mass and C, H, O, N, S and ash close from the feeds to all outlets within 0.001 %, against a
tolerance of 0.1 %, and every block closes in `cheme validate`. Carbon, kg/t: 1011.9 in; coke 883.5,
battery stack 40.6, exported gas 40.2, tar 34.4, benzole 10.3, pushing 2.9 out.

| | here | BREF range | |
|---|---|---|---|
| dry coal, kg/t | 1227 | 1220 to 1350 | inside |
| clean gas, Nm3/t | 410 | 360 to 518 | inside |
| clean gas, net MJ/Nm3 | 17.8 | 17 to 18 | inside |
| clean gas, MJ/t | 7319 | 7200 to 9000 | inside |
| underfiring, MJ/t | 3679 | 3200 to 3900 | inside |
| tar, kg/t | 36.7 | 26 to 48 | inside (tuned) |
| crude benzole, kg/t | 11.15 | 9.1 to 14 | inside (tuned) |
| sulfur, kg/t | 1.92 | 0.9 to 2 | inside (tuned) |
| waste water without make-up, m3/t | 0.133 | 0.1 to 0.5 | inside |
| SO2 in the stack, mg/Nm3 at 5 % O2 | 136 | 111 to 157 (Table 5.5) | inside |
| raw gas density, kg/Nm3 | 0.41 | 0.42 to 0.65 (Table 5.1) | **just below** |
| water of pyrolysis, % of dry coal | 1.7 | 3 to 5 (section 5.1.5) | **below** |
| direct CO2, kg/t | 159.5 | 160 to 860 | **just below** |

Why three values lie outside:
- *Water of pyrolysis:* the coal brings only 41 kg of oxygen per t, and 45 % of it forms water. Reaching
  3 % would take 80 % of the oxygen and push CO or CO2 below their ranges.
- *Raw gas density:* follows from the high hydrogen (62.6 vol%, near the top of 39 to 65).
- *Direct CO2:* see D-010.

The low dry coal figure means a high coke yield (81.5 % of the dry coal), near the upper end of what
the range allows.

## D-010 Energy balance and direct CO2 (2026-12-23)

Lower heating values, MJ/t. The gas burnt under the ovens is internal and is neither input nor
output.

| in | | out | |
|---|---|---|---|
| coal | 39 703 | coke | 29 516 |
| steam | 188 | exported gas | 3639 |
| electricity | 63 | tar | 1447 |
| | | benzole | 452 |
| | | sulfur | 18 |
| | | losses (hot coke 1597, raw gas cooling 877, surface 545, waste gas 400, moisture 261, steam and power 251, Claus and coke burnt 164) | 4095 |
| **total** | **39 954** | **total** | **39 167** |

787 MJ/t (2.0 %) is not accounted for. It is the difference between a measured coal heating value and
products built from pure compounds (graphite, naphthalene, benzene) with ASSUMED yields.

**Direct CO2:** 148.8 kg/t from the underfiring and 10.7 from pushing, 159.5 in all. It is counted here
once; the carbon of the exported gas and of the products is emitted by their users. The gas emits 40.4
kg CO2/GJ, below the IPCC default of 44.4 (SRC-4), because it is rich in hydrogen. The BREF's range
includes plants fired with blast furnace gas. AP-42's factor for coke oven gas firing (Table 12.2-16) is
143 kg per t of coal charged, against 112 here. SRC-4's Tier 1 figure of 560 kg/t has another
boundary and is not comparable.

## D-011 Allocation: energy (2026-12-23)

**Decision.** By energy (LHV) between the products that leave the plant (`docs/system-model.md` section
2, step 2: coke, gas, tar and benzole are fuels made in one step from one coal). The process cannot be
subdivided, no curated rule covers it, and no sourced prices exist for a price ratio; this is recorded
as `allocation.deviation` in `lca/lca.yaml`.

| | energy share | mass share |
|---|---|---|
| coke | 0.8416 | 0.8815 |
| exported gas | 0.1038 | 0.0746 |
| tar | 0.0413 | 0.0324 |
| benzole | 0.0129 | 0.0098 |
| sulfur | 0.0005 | 0.0017 |

**Against the shared open entry.** `lci/open/coke.yaml` gives coke 0.735, because it counts all the gas
as a product; it states 0.81 if the firing gas comes from that gas. Counting the underfiring gas as a
product here would give 0.762. The rest of the difference is the smaller gas, tar and benzole energy
of this blend. The gas burnt under the ovens gets no share here, since it never leaves the plant.

## D-012 Preliminary LCI and emission estimates (2026-12-23)

**Decision.** `lca/lca.yaml` per kg of dry coke; CO2 and the stack's SO2 come from the flowsheet, the
rest are estimates (method "activity times factor"). Midpoints of BREF ranges are our choice, not
averages. Per t of coke, before allocation:

| | here | BREF Table 5.2 | source |
|---|---|---|---|
| CO2 | 159.5 kg | 160 to 860 kg | flowsheet (D-010) |
| SO2 | 208 g | 80 to 900 g | flowsheet 142 g, pushing AP-42 |
| NOx | 399 g | 336 to 1783 g | stack BREF Table 5.5 (midpoint 368 mg/Nm3), pushing AP-42 |
| CO | 1546 g | 200 to 4460 g | stack and pushing AP-42, quenching BREF Table 5.7 |
| CH4 | 161 g | 1 to 80 g (one plant) | stack and leaks AP-42 |
| dust | 329 g | 15.7 to 298 g | stack and pushing AP-42, quenching BREF Table 5.7 |
| benzene | 48 g | 0.1 to 45 g | AP-42; by-product plant BREF Table 5.8 (12 g) |
| 16 PAH | 0.60 g | 0.115 to 1.091 g | midpoint of Table 5.2 |
| H2S | 88 g | 12 to 100 g | quenching BREF Table 5.7 |
| NH3 | 12.5 g | 0.5 to 24.7 g | pushing AP-42, quenching BREF Table 5.7 |
| waste water | 0.240 m3 | 0.24 to 1.5 m3 (process water) | set to the lower bound: condensate 0.133 from the flowsheet, make-up 0.107 (D-008); its pollutants not counted |

- Dust and benzene lie above the BREF because it leaves out uncaptured and by-product plant emissions,
  which AP-42's factors and Table 5.8 include. CH4 lies above a range that rests on one plant.
- AP-42's NOx factor for the stack (0.82 kg per t of coal) would give about 1090 g/t; the European
  concentration was chosen for an EU site.
- The estimates are not deducted from the material balance; their carbon and sulfur are below 0.1 % and
  1.5 % of the plant's.

**Listed as not counted:** HCN, phenols, toluene, other volatile organics, condensable dust, metals,
PCDD/F, flaring, tanks (other than the benzene above), effluent pollutants, coal and coke handling
dust. **PAH** has an amount but no elementary flow in the shared vocabulary, so it is a reported gap.

## D-013 Links (2026-12-23)

**Coal (#1843, 2027-01-01).** The open build now uses DESNZ 2026 coking coal supply
(0.49773658 kg CO2e/kg delivered, cited in lci/open/steel-feeds.yaml). The former industrial
proxy gave 0.41815. At 213396/160000 kg charged per kg dry coke and the D-011 coke share,
the change adds 0.089 kg CO2e/kg coke. ASSUMED the UK factor applies at the charge moisture
and the other impact categories follow hard coal. The default background retains generic coal.

**Users.** `iron-steel-1` and `soda-ash-1` take `feed:COKE` from here, kg for kg. Coke is dry with 88.4 wt%
C here and dry with 88 wt% C in the steelworks. The lime kiln fires coke with 2 wt% moisture; since 2026-12-24
`soda-ash-1` counts it dry, 0.98 kg per kg as fired, with the moisture as its own feed (its D-005). The
remaining difference in carbon (90.8 wt% dry in the lime kiln) is not corrected. The breeze feed of `iron-steel-1` stays on the shared
entry, because breeze is not a separate product here.

**Effect at the original link date, before #1843.** In the open-background build (IPCC AR6 GWP100) coke from this entry is 0.627 kg CO2e/kg
against 0.600 for the shared entry (+4 %). Crude steel moves by +0.4 % and soda ash by +0.1 %.

**Loops.** No direct input of this plant takes coke from it, and in the default LCI build no path leads
back to it (traced through the exported links). In the open-background build one long path does: waste
water treatment, ferric chloride, chlor-alkali, soda ash, coke. It is a real feedback of the economy with
a very small flow; the matrix solution handles it, and the build reports no circular link (it checks
estimate proxies only).

**Follow-up, separate change.** Replace the shared `coke` proxy (`lci/open/coke.yaml`) with this
producer, and add a coking coal entry.

## D-014 Registry, benchmarks and coverage (2026-12-23)

- New slugs `coke-oven-gas` and `crude-benzole`, without a composition.
- `benchmarks/iron-steel.yaml`: dry coal, tar, benzole, electricity and direct CO2, all from Table 5.2.
  Tar, benzole and electricity are not independent of the model (D-004, D-008); dry coal is only partly so.
- `coverage.yaml`: entry `metallurgical-coke`, not ranked yet (ADR 0073).

## D-015 Main items and a notional plot plan (2026-12-23)

**Decision.** Ten main items and a small plot plan (`equipment/`, `layout/`), because the concept gate asks
for them. **Every size and distance is ASSUMED**, except what follows from open figures: 213.4 t/h of
coal, 18 h coking time (AP-42: 15 to 18 h) and 30 t per oven (BREF section 5.1: up to 30 t) need 128
ovens, placed as two batteries of 64 (BREF: up to 70 each) at 1.3 m pitch (ASSUMED).

Not placed: coal yard, coke screening, tar and benzole tanks, waste water treatment. The plot is not a
basis for spacing or safety decisions.

## Limits

- **L-1.** No property package covers coal, coke and tar. The balance is specified yields and splits, with
  heats from a script. Neither Aspen nor DWSIM was run.
- **L-2.** HCN, COS, CS2, phenol, pyridine bases, chlorine and naphthalene in the gas are not carried.
- **L-3.** Flushing liquor, wash liquors, wash oil and the quench water basin are internal circuits, not
  streams.
- **L-4.** Coke and gas are stated dry. Quenched coke holds water and the real gas is water-saturated.
- **L-5.** The yields are valid for this blend only; the model does not predict those of another coal.
- **L-6.** No hazard study was made. The gas is toxic (CO, H2S), carcinogenic (benzene, PAH) and
  explosive (more than half hydrogen); these come first at the next stage.

## Open items

- Measured yields for one coal and one battery, to replace the ASSUMED shares and close the 2 % energy
  gap.
- A coking coal supply entry with its mine methane.
- Dry quenching and firing with blast furnace gas as variants.
- Waste water pollutants, and an elementary flow for PAH.
- Amounts for wash oil, alkali, Claus catalyst and refractories (D-008).
- IPCC 2006 figures to be re-read at the source.
