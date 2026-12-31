# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Combined heat and power from a 10 MW class natural-gas turbine: net electricity and saturated MP
steam, a site utility of the library (issue ChemE-as-Code/process-library#1750, the gas CHP of
the coverage entry steam-generation). Concept stage, Tier 2: design basis, a BFD/PFD balanced by
core (the turbine as a conversion step) and a balance script for the water and steam side, and a
preliminary gate-to-gate LCI. Out of scope: P&IDs, layout, HAZOP, TEA, datasheets, and any change
to the open steam markets (`lci/open/steam.yaml`), which still count no CHP.

Starting point (2026-12-31): library `main` at 00aac1cda, core pin c84e4d28 (1.17.0). Templates:
`utility-steam-ng-boiler` (water side, product) and `power-generation-1` (gas turbine as a
conversion step).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work.

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | U.S. EPA Combined Heat and Power Partnership (2015) Catalog of CHP Technologies, March 2015, https://www.epa.gov/sites/default/files/2015-07/documents/catalog_of_chp_technologies.pdf | Section 3, Table 3-2 (pp. 3-6, 3-7), System 3 (rated on a Solar Mars 100, footnote 41): 9950 kW net, fuel 124.2 MMBtu/h HHV, fuel gas at 362.3 psig, exhaust 334,000 lb/h at 913 degF, HRSG exhaust 322 degF, steam 52.36 MMBtu/h (52,320 lb/h, unfired HRSG, dry saturated at 150 psig), total efficiency 69.5 % HHV; Table 3-3 (p. 3-8): pressure ratio 17.7, booster 289, 113 and 70 kW for a 55, 150 and 250 psig supply; Table 3-8 (p. 3-17): stack rates before and after SCR and oxidation catalyst; the text of p. 3-6: ratings are net of duct losses and parasitic power | read; U.S. government work, facts only | D-002 to D-004, D-006, D-007, benchmarks |
| SRC-2 | U.S. EPA (2000) AP-42, Section 3.1 Stationary Gas Turbines, April 2000, https://www.epa.gov/sites/default/files/2020-10/documents/c03s01.pdf | Table 3.1-2a, natural-gas turbines, lb/MMBtu HHV: CH4 8.6E-03 (rating C), N2O 0.003 (E, one turbine with water-steam injection), PM total 6.6E-03 (C, water-steam injection) | read; U.S. government work, facts only | D-007 |
| SRC-3 | Commission Delegated Regulation (EU) 2015/2402, https://www.legislation.gov.uk/eur/2015/2402/annex/I | Annex I, fuel G10 (natural gas), built from 2016: electricity 53.0 %, on net calorific value at ISO conditions (read 2026-12-31); Annex II, G10, steam: 87 % (read by utility-steam-ng-boiler, its SRC-1) | EU legislation, facts only | D-009 |
| SRC-4 | Directive 2012/27/EU on energy efficiency, https://www.legislation.gov.uk/eudr/2012/27/annex/I | Annex I Part I: default power-to-heat ratio 0.55 for a gas turbine with heat recovery; all electricity of such a unit counts as cogenerated from an annual overall efficiency of 75 % (read 2026-12-31) | EU legislation, facts only | D-009, benchmark |
| SRC-5 | Wagner and Pruss (2002), IAPWS-95, J. Phys. Chem. Ref. Data 31:387, evaluated with CoolProp (Bell et al. 2014) | water and steam states, as utility-steam-ng-boiler | computed in this work (scripts/balance.py) | D-002, D-004, D-005, D-008 |
| SRC-6 | `chemicals` 1.5.2 via `cheme chemistry thermo`; chemicals/chemicals.yaml | ideal-gas data of CH4, CO2, H2O, N2, O2, Ar; methane HHV 55.49 MJ/kg; dry air | library ADR 0037 | D-003, D-007 |
| SRC-7 | this library: utility-steam-ng-boiler, power-generation-1, `lci/open/electricity.yaml`, `lci/open/natural-gas-country.yaml` | numbers named in D-009 | library, internal | D-005, D-009 |

OPEN, not reached: the U.S. DOE CHP technology fact sheet on gas turbines (Better Buildings
Solution Center). The server's TLS certificate chain did not verify; it was not bypassed, and
nothing from it is used.

## D-001 Route and boundary (2026-12-31)
Decision: one industrial gas turbine generator with a dry low-NOx combustor, a fuel gas booster,
an unfired single-pressure HRSG, a deaerator heated by let-down steam, a feed pump and continuous
blowdown. Boundary: from the site's gas, demineralised water and air to the steam header, the
medium-voltage bus, the stack and the drain. The plant's own electricity comes from its generator.

Why: the variant `chp` of the coverage entry is a gas turbine CHP, and SRC-1 describes this
arrangement with steam at almost the library's MP pressure.

Rejected:
- a combined cycle with steam extraction: other size class; power-generation-1 is the power-only
  cycle;
- duct firing: raises the steam and the total efficiency, but it is a site's choice and SRC-1's
  data are unfired; a variant;
- a gas engine: most of its heat is hot water, too cold for 11 bar(a) steam;
- a back-pressure steam turbine: needs a high-pressure boiler; a separate entry.

## D-002 Size, pressure and products (2026-12-31)
Decision: SRC-1's System 3 at base load and ISO ambient. Products: S12, 19.73 t/h of saturated
steam at 1100 kPa(a) (457.21 K; the registry grade steam/mp-11bara), and Q6, 9823.6 kW of net
electricity at medium voltage. 8000 h/a and a full use of the steam are ASSUMED.

Why System 3 of the five: its steam is about the 20 t/h of utility-steam-ng-boiler, so the
two compare like for like (D-009). The steam pressure is the library's 1100 kPa(a) rather than
SRC-1's 150 psig (1136 kPa(a)): the saturation temperature is 1.4 K lower, which changes the
steam per MW by less than 0.1 %.

The vapour's temperature is written rounded up, 457.22 K: at 457.21 K and 1100 kPa(a) IAPWS-95
gives liquid water, and core's exergy check then read the export as liquid.

## D-003 Fuel, air and the turbine (2026-12-31)
Decision: natural gas taken as methane (ASSUMED, as utility-steam-ng-boiler), 124.2 MMBtu/h HHV /
55.49 MJ/kg = 2361.47 kg/h, 32,816 kW on LHV. The air is SRC-1's exhaust flow less the fuel,
149,138 kg/h, dry (ASSUMED: ISO's 60 % humidity, about 0.6 % of the air's mass, is left out).
R101 is core's conversion step: complete combustion, exhaust at SRC-1's 913 degF (762.59 K). Its
energy balance gives 11,485.7 kW leaving as power and losses. SRC-1's capacity is 9950 kW, so the
losses Q2 are 1535.7 kW, 4.7 % of the LHV input, and core writes the generator output Q1.

What this is not: a prediction. Q2 is the **residual** of SRC-1's own data and holds the
gearbox, generator, bearing and casing losses together with every rounding of the catalogue and
the methane and dry-air simplifications. Its plausible size says that SRC-1's fuel, exhaust and
power are consistent with each other; nothing more (L-2).

## D-004 HRSG and stack (2026-12-31)
Decision: the water side takes SRC-1's steam output, 52.36 MMBtu/h = 15,345.2 kW (Q7); the casing
loses 1 % of the heat the gas gives up (ASSUMED), 155.0 kW; the stack gas then leaves at 423.99 K
(151 degC, 304 degF).

Checks:
- SRC-1 states 322 degF for the stack, 10 K higher. Its steam and exhaust data therefore close
  within 10 K of gas temperature, about 1.4 % of the LHV input;
- steam raised 23,473 kg/h against SRC-1's 23,732 kg/h (-1.1 %; the catalogue's feedwater
  temperature is not known here);
- the gas is 19.2 K above saturation where the feedwater starts to boil (the evaporation takes
  13,038 kW), so the duty is possible in one pressure level;
- the stack is well above the water dew point of a gas with 5.6 mol% water.

Rejected: taking the stack temperature from SRC-1 and calculating the steam. The steam is the
product, so its stated value is kept and the stack takes the residual.

The back pressure of the HRSG and stack (2.5 kPa at S4, ASSUMED) enters no balance: SRC-1's rating
already includes duct losses.

## D-005 Deaerator, make-up, blowdown, feed pump (2026-12-31)
Decision: as utility-steam-ng-boiler, so that a comparison shows the turbine and not another
water side: make-up at 15 degC without condensate return, deaerator at 120 kPa(a) on let-down
steam with 10 % of it vented, blowdown 4 % of the feedwater, feed pump to 1250 kPa(a) at 0.60 (all
ASSUMED there with their sources, its D-004, D-005 and D-007). Result: 3745 kg/h of the steam
goes to the deaerator, 19,727.7 kg/h is exported, make-up 21,080 kg/h.

A real CHP plant would preheat the make-up in the HRSG's tail and return condensate; both raise
the export and are variants. Not in the balance: boiler water chemicals and the stripped gases.

## D-006 Fuel gas booster and own use (2026-12-31)
Decision: gas supply at 150 psig (1135.5 kPa(a), ASSUMED: the middle of SRC-1's three cases),
boosted to 362.3 psig with SRC-1's 113 kW, which stays in the gas as heat (ASSUMED: no aftercooler,
362.91 K). Net electricity = 9950 - 113 - 13.4 = 9823.6 kW.

SRC-1 calls 9950 kW net of parasitic power, and it is not clear whether the booster is
one of them. It is deducted here, the cautious reading: at most 1.1 % of the electricity is
counted too low. A site with gas above 27 bar(a) needs no booster.

## D-007 Emissions (2026-12-31)
CO2 follows from the fuel's carbon: 2361.47 / 16.043 x 44.009 = 6478.0 kg/h, 54.83 kg/GJ LHV. NOx
(0.69 lb/MWh, 15 ppm at 15 % O2), CO (0.70) and non-methane hydrocarbons (0.08) are SRC-1's stack
rates of the same system **before** after-treatment; CH4, N2O and particulates, which SRC-1 does not
give, are SRC-2's factors. The conversions are in `lca/lca.yaml`. The carbon of CO, CH4 and NMVOC
(about 2 kg/h of 1768) is not taken out of the CO2, which is about 0.1 % high.

Rejected: the rates with SCR and oxidation catalyst (NOx 0.05 lb/MWh). They need ammonia and a
catalyst that SRC-1 does not quantify. Many permits require SCR; for such a site NOx here is about
14 times too high.

N2O rests on one tested turbine with water-steam injection (rating E) and is uncertain; it is 0.7 %
of the direct GWP100. SO2 is excluded (fuel without sulfur, D-003), as in the boiler.

## D-008 LCI, allocation and links (2026-12-31)
Decision: `cheme assess lca --write` per 1 t of steam; steam and net electricity are co-products
allocated by **exergy** (docs/system-model.md section 2, ADR 0056), no credit in the cut-off build.

| product | per hour | exergy | MJ/h | share |
|---|---|---|---|---|
| steam S12 | 19,727.7 kg | 830.01 kJ/kg | 16,374 | 31.65 % |
| electricity Q6 | 9823.6 kWh | 3600 kJ/kWh | 35,365 | 68.35 % |

The steam's exergy is that of raising it from the 15 degC make-up, as core ADR 0105 defines it:
dh = 2716.6 kJ/kg, thermodynamic mean temperature dh/ds = 429.32 K, 2716.6 x (1 - 298.15 / 429.32) =
830.0 kJ/kg. It is given in `lca/lca.yaml` because core computes it only for steam counted as
energy. Core's own check against the stream (IAPWS-95 plus water's chemical exergy, about 880
kJ/kg) agrees within its 10 % tolerance.

| | steam, per t | electricity, per MWh |
|---|---|---|
| natural gas | 37.88 kg | 164.3 kg |
| CO2 (stack) | 103.9 kg | 450.7 kg |

Sensitivity: by energy content the steam would carry 60.25 % (197.8 kg CO2/t), more than the
boiler's 171.3: a kWh of 184 degC steam would weigh like a kWh of work.

The choice is recorded in the study (`allocation.deviation`), not in the shared
`lci/mappings.yaml`.

Links in the Atlas build: feed:NG the shared natural-gas entry (`atlas: false`), feed:DMW
demineralised water, product:BD wastewater, NMVOC and PM2.5 the shared biosphere entries.

**Not an automatic supplier.** Neither product has an `inventory_key` in `process.yaml` (reason in its
header), so no steam or electricity input of the library links here by default; a study pins the
dataset with `link.dataset`. `tests/test_utility_chp_gas.py` checks it. Compared on 2026-12-31, the
LCI build without and with this entry (default and open background): no existing activity's
exchanges and no existing link changed, and the number of gaps stayed at 81.

## D-009 Comparison with separate production (2026-12-31)
Energy balance on LHV over the boundary (scripts/balance.py; gases against 25 degC, water against the
make-up), 32,816 kW = 100 %:

| net power | steam | stack | turbine losses | casing | blowdown | vent | cold air and fuel | residual |
|---|---|---|---|---|---|---|---|---|
| 29.94 | 45.38 | 16.80 | 4.68 | 0.47 | 0.59 | 0.83 | 1.31 | 0.0004 (0.14 kW) |

The turbine losses are a residual themselves (D-003), so the closure shows that the script, core's
step and the water side fit together, not that the data are right. Electrical efficiency 29.9 %, total
75.3 % LHV (67.9 % HHV). With SRC-1's definition (9950 kW and all the heat recovered) it is 69.5 % HHV,
SRC-1's value.

Fuel for the same steam and electricity made separately (kW LHV; the boiler at 87 %, SRC-3):

| electricity from | boiler | power plant | sum | CHP saves |
|---|---|---|---|---|
| EU reference, 53 % | 17,116 | 18,535 | 35,651 | 8.0 % |
| power-generation-1, 59.35 % | 17,116 | 16,551 | 33,667 | 2.5 % |

SRC-3's corrections for climate and avoided grid losses are not applied, so 8.0 % is not the
regulation's primary energy saving.

CO2 against the boiler and the **grid**: the CHP plant emits 6478 kg/h at the stack; the boiler emits
3379 kg/h for the same steam (171.28 kg/t) and needs 34.7 kWh of electricity. The CHP is better where
the grid is above (6478 - 3379) / (9823.6 + 34.7) = **0.314 kg CO2/kWh**. With the library's open 2024
mixes at medium voltage (`lci/open/electricity.yaml`, CO2 only, their upstream included):

| grid | kg CO2/kWh | boiler + grid, kg/h | CHP, stack CO2 |
|---|---|---|---|
| FR | 0.057 | 3943 | +64 % |
| EU | 0.241 | 5757 | +13 % |
| DE | 0.375 | 7075 | -8 % |
| US | 0.382 | 7140 | -9 % |
| CN | 0.600 | 9299 | -30 % |
| IN | 0.836 | 11,625 | -44 % |

This table favours the CHP: the grid's upstream is in, the gas's is not. The CHP burns 1130 kg/h more
gas than the boiler; with the library's open EU gas supply (0.230 kg CO2 and 9.44 g CH4 per m3, GWP100
29.8, 0.7175 kg/m3) that adds 805 kg CO2e/h and the break-even rises to **0.396 kg/kWh**: Germany
and the United States then come out about even (the EU gas supply used for both). So a gas CHP lowers a site's
footprint only on a carbon-intensive grid. The allocated 103.9 kg CO2/t of steam against the
boiler's 171.3 does not show that: under exergy allocation the electricity carries the rest.

SRC-4's default power-to-heat ratio for such a unit is 0.55; this plant has 0.66 (9823.6 / 14,891).

## D-010 Hazard screening (2026-12-31)
Concept-stage screening, not a HAZOP:
- natural gas at 26 bar(a) in the turbine enclosure: gas detection, enclosure ventilation, fuel
  shut-off with a vent between two valves; purge of the exhaust duct and HRSG before each light-off,
  since unburnt gas collecting there after a failed start can explode;
- the turbine: overspeed after a load rejection, blade loss, lube oil fire;
- low water in the HRSG drum: without a bypass stack the heat stops only when the turbine trips;
- overpressure of the HRSG when the site takes no steam: safety valves for the full steam rate;
- the vent, the blowdown and the stack gas: as utility-steam-ng-boiler D-010.
Nothing here is a design of these safeguards.

## Method and dependency table

| quantity | how | provenance |
|---|---|---|
| exhaust S4, generator output Q1 | core conversion step R101 | calculated |
| booster outlet, stack gas and pumped feedwater flows, header split S13 | core pass-through and splitter | calculated |
| fuel, air, losses Q2, stack temperature, water and steam states, own use, net export | scripts/balance.py on SRC-1 and IAPWS-95 | assumed, script named |
| NOx, CO, NMVOC, CH4, N2O, PM2.5 | lca/lca.yaml emission estimate (SRC-1, SRC-2) | estimated |

## Core limits hit

- L-1 No property package for water and steam in the flowsheet: the deaerator, the HRSG's water side
  and the feed pump come from scripts/balance.py, as in utility-steam-ng-boiler.
- L-2 No gas turbine or HRSG model: the machine's performance is SRC-1's rating. Part load, other
  ambient temperatures and other sizes cannot be derived from this folder.

## Open inputs

A manufacturer's performance sheet (losses, exhaust, part load); the site's heat load over the
year, condensate return and gas supply pressure; whether SRC-1's net rating includes the
booster; a sourced pipeline gas composition with its sulfur; SCR ammonia use for a site that needs
it.
