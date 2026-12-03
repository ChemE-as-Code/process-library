# Waste incineration with energy recovery

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A concept-stage design of one 20 t/h line burning mixed municipal solid waste (MSW) on a moving
grate, with a heat-oriented combined heat and power (CHP) plant. The entry has a flowsheet, a
material balance solved by core, an energy balance of the furnace, boiler and steam cycle, and a
preliminary gate-to-gate LCI per kWh of net electricity. Until 2026-12-03 it was a manifest with
a hand-written Tier 1 dataset per t of waste; that dataset is removed and its sources are kept
in DESIGN.md (D-012). Needs cheme-as-code 1.13.0 or later.

## Route

The grate is the route of about 90 % of European MSW installations, and CHP is the
configuration most European waste is burnt in (WI BREF 2019, section 2.3.1; CEWEP Energy Report
III, Table 2):

1. **Grate furnace** (F-101): the waste burns out on a moving grate in ambient air, 7 mol% O2 at
   the boiler inlet. Natural-gas support burners (a year average of 12.25 Nm3/t) keep the
   secondary combustion zone hot. The bottom ash leaves through a wet quench.
2. **SNCR** (R-102): 25 wt% ammonia water from `ammonium-hydroxide-1` (2.25 kg/t) is injected into
   the upper furnace and takes the NOx to 100 mg/Nm3.
3. **Boiler** (H-101): 2.94 kg of steam per kg of waste at 4.0 MPa(a) and 673 K. The gas leaves at
   473 K, and the boiler ash is collected in its hoppers.
4. **Back-pressure turbine** (X-201): expands the steam to 1.7 bar(a). The exhaust condenses in the
   district-heating condenser (E-201), and the condensate goes back to the boiler.
5. **Semi-wet flue-gas cleaning**: quicklime from `lime-1` is slaked (R-302). The slurry is
   sprayed into the absorber (R-301), where it neutralises HCl, SO2 and HF while its water cools
   the gas to 413 K. Activated carbon is injected for mercury and PCDD/F. A bag filter (F-301)
   retains the residue, and an ID fan (K-301) sends the gas to the stack.

## Key numbers (per t of waste)

| | value | reference |
|---|---|---|
| waste LHV | 9.0 GJ | WI BREF Table 2.10 average |
| combustion air | 5.61 t | |
| flue gas, dry at 11 % O2 | 5600 Nm3 | BREF 4000-7000 |
| steam (4.0 MPa(a), 673 K) | 2.94 t | |
| net electricity | 312.5 kWh | CEWEP CHP plants 7-899 (mean 338) |
| net heat to district heating | 1639.5 kWh | CEWEP 4-3267 (mean 938); design case at full heat load |
| gross efficiency (BREF definition, support gas in the input) | 84.9 % | BAT-AEEL 72-91 %; FR53 91.8 % |
| own electricity / own heat | 107 / 163 kWh | BREF average / CEWEP CHP mean |
| CO2 fossil / biogenic | 439.5 / 587.1 kg | BREF 0.7-1.7 t in total |
| quicklime / ammonia water / activated carbon | 8.5 / 2.25 / 1.75 kg | BREF midpoints |
| process water | 159 kg | |
| bottom ash (dry) / boiler ash / FGC residue | 234 / 30 / 37.5 kg | BREF 150-350 / 20-40 / 25-50 |

Per kWh of net electricity, 3.20 kg of waste is treated. Exergy allocation gives 45.1 % of the
burdens to the electricity and 54.9 % to the heat. A screening footprint with the open DESNZ 2026
factors (climate only, partial) is 0.665 kg CO2-eq per kWh, mostly the direct fossil CO2.

## How it is built

- **The waste** is one average waste, as the Tier 1 entry defined it. It uses the midpoints of
  the WI BREF's ranges for German municipal waste, with the carbon closed on the 9 GJ/t LHV by
  the Channiwala and Parikh correlation. 41.5 % of the carbon is fossil. Core carries the waste
  as two lumped components with one nominal formula, `C10000H9462O3676N193S30Cl49F4` (fossil and
  biogenic carbon), and a mineral lump. This is how `kraft-pulp-1` carries wood (D-003).
- **Core** solves the material balance (`cheme process propagate`). It uses conversion steps for
  the furnace, SNCR, slaker and absorber, component separators for the bottom ash, boiler ash
  and bag filter, and one design specification for the combustion air.
- **`scripts/balance.py`** gives what core cannot calculate. It sets the conversions and splits
  that put the cleaned gas at the BAT-AEL midpoints and the residues at the BREF midpoints. It
  also gives the spray water, the gas-side energy balance (thermo 0.6.1) and the steam cycle
  (IAPWS-95). Its 23 values are re-checked by the library's `scripts/check_balance_scripts.py`.
- **The element balance** (`cheme assess lca --balance`) closes C, H, O, N, S, Cl, F, Ca, Si and
  Ar.

## How the library models it (system model)

Under the library's cut-off model, waste sent to incineration with energy recovery leaves its
producer without burden (`docs/system-model.md` section 3). So the waste is a free input, and
the **products are the net electricity and the net heat**. The LCI is per kWh of electricity,
with the heat allocated by exergy (as `lci/mappings.yaml` `allocation.waste-incineration-1` does
for the database). This entry is not a treatment service that other plants' wastes link to (no
`treatment: true` entry, ADR 0042). Core's `Treatment` documentation and the usual ecoinvent
cut-off practice use the other convention, where the waste producer carries the incineration;
reconciling the two is a library decision (D-002).

## What is weak

- **One average waste, not a model per fraction.** The carbon is closed on the LHV and sits near
  the top of its range. All of the waste's S, Cl and F go to the gas. The raw HCl, SO2, NOx and
  dust are inside the WI BREF's raw-gas ranges (Table 3.6), but the HF (33 mg/Nm3) is above its
  5-20. The lime's stoichiometric ratio, 1.18, is below the 1.4-2.5 of semi-wet FGC (Table
  4.23): with the BREF's lime midpoint, the modelled acid-gas removal is optimistic.
- **The design case is at full district-heating load.** Every kWh of exhaust heat is sold, so the
  heat export is a design value. It is well above CEWEP's mean, and the annual export of a real
  plant is lower. The steam parameters, turbine efficiency, excess air and temperatures are
  ASSUMED.
- **The emissions are BAT-AEL midpoints** (permit levels, not measured means). HF uses the upper
  bound. The SNCR ammonia use (about twice the stoichiometry) is ASSUMED at the low end of the
  BREF's 2-3 (Table 4.33). CO, CH4 and
  TVOC are written against the support gas's carbon so that the balance closes, and they are
  counted fossil.
- **The FGC residue is set to the BREF midpoint** through the fly ash, so it is not an
  independent result.
- **LCI gaps:** activated carbon and the three residue treatments. The stack dust is linked to
  PM2.5 in the Atlas build (size ASSUMED), but core's own LCA cannot characterise it.

## Linking

- `feed:NH3W` links `ammonium-hydroxide-1` (`product:AQ`) kg for kg of the 25 wt% solution, as
  issue #595 asked. Its water is in the flue gas. Before, the Tier 1 dataset linked ammonia-1's
  anhydrous NH3 for the NH3 contained.
- `feed:CAO` links `lime-1` (quicklime as CaO). The natural gas links by mass to the shared
  entry, and the process water to water.
- The products carry no `inventory_key` (`process.yaml` header). A study that wants this plant's
  energy pins it with `link.dataset`. No library plant consumes them.
