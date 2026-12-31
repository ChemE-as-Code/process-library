# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes. The
numbers live in `process/*.yaml` and `scripts/pc_balance.py`; the stream table is generated:
`cheme process streams --md` (provenance letter per value). Issue:
ChemE-as-Code/process-library#1819 (one part of it: a coal power technology with its own
inventory).

Run record of this stage (2026-12-31): library branch `agent/issue-1819` from `00aac1cda`;
cheme-as-code 1.17.0 at core `c84e4d2`, Python 3.12; DWSIM not used.

## 1. Route and boundary memo

- **Product**: electricity, net of the plant's own use, at the high-voltage side of the generator
  step-up transformer (345 kV), registry grade `electricity/high-voltage`.
- **Route**: supercritical pulverised-coal boiler with a single-reheat steam cycle, SCR, fabric
  filter, wet limestone desulfurisation (FGD) and a wet cooling tower, without CO2 capture (D-001).
- **Inside**: pulverisers and fans, boiler, SCR, air preheater, sorbent injection, fabric filter,
  limestone milling, absorber and gypsum dewatering, steam turbine, condenser, feedwater train,
  cooling tower, transformers and all auxiliary loads.
- **Outside**: coal mining and transport (with the mine's methane), raw water treatment and the
  demineraliser, ash landfill, wastewater treatment, the use of the gypsum, the switchyard and the
  grid, construction and decommissioning (#1824).
- **What crosses the boundary**: COAL, AIR, NH3W, HLIME, PAC, LST, RW, DMW (feeds); ELEC (product,
  energy); STACK, VENT, EVAP (emissions); BA, FA, GYP (solids); BLOWDOWN (wastewater); AMBIENT
  (generator and transformer losses).
- **Normalisation**: per kWh of net electricity. 1 kWh takes 0.3301 kg of coal as received, 8,950
  kJ on HHV.

## 2. Source register

"Read" = the cited locator was read by this run. Facts are in our own words and form; no table,
figure or text is copied.

| id | source | locator | status | terms | used for |
|---|---|---|---|---|---|
| SRC-1 | Schmitt, T. et al. (2022) Cost and Performance Baseline for Fossil Energy Plants Volume 1, Revision 4a, NETL, DOE/NETL-2023/4320, https://netl.doe.gov/projects/files/CostAndPerformanceBaselineForFossilEnergyPlantsVolume1BituminousCoalAndNaturalGasToElectricity_101422.pdf | Exhibits 2-2 and 2-4 (site, coal: pp. 34, 36); sections 4.1.5 to 4.1.7 (particulate, mercury, FGD, pp. 355-366); Exhibit 4-62 (assumptions, p. 461); section 4.3.3 and Exhibit 4-64 (stream table, pp. 462-465); Exhibits 4-65 to 4-70 (performance, auxiliaries, emissions, carbon, sulfur, water, pp. 466-470); section 4.3.4.2 and Exhibits 4-71 to 4-73 (heat and mass balances, pp. 470-473); section 4.3.5 (equipment, pp. 473-478); Exhibit 4-76 (consumables, p. 483) | read | US government work; numbers used as facts with the citation | D-001 to D-011 |
| SRC-2 | U.S. EPA (1998) AP-42, Fifth Edition, Volume I, Section 1.1 Bituminous and Subbituminous Coal Combustion (9/98), https://www.epa.gov/sites/default/files/2020-09/documents/1.1_bituminous_and_subbituminous_coal_combustion.pdf | Table 1.1-3 (CO), Table 1.1-6 (dust size after a baghouse), Table 1.1-19 (CH4, TNMOC, N2O), PC dry-bottom wall-fired | read | US government work | D-010 |
| SRC-3 | Commission Implementing Decision (EU) 2017/1442, BAT conclusions for large combustion plants, https://www.legislation.gov.uk/eudn/2017/1442 | Table 2, coal-fired units of 1,000 MWth and more, net electrical efficiency, with its footnotes | read in the UK's published copy; the successor, Decision (EU) 2021/2326, not read | legal act; single facts | benchmark only |
| SRC-4 | U.S. EIA (2024) FAQ on the CO2 per kWh of US electricity, https://www.eia.gov/tools/faqs/faq.php?id=74&t=11 | the 2023 row for coal | read | US government work | benchmark only |
| OPEN | IPCC (2006) Guidelines, Vol. 2, ch. 2 (default CH4 and N2O factors of coal combustion) | - | not read: the site refuses automated download (HTTP 403) | - | not used; would be a cross-check of D-010 |

## 3. Decisions

### D-001 Route: supercritical pulverised coal with wet limestone FGD (2026-12-31)
Decision: SRC-1's Case B12A, without CO2 capture.
Reason: the most complete open design point of a coal plant: stream table, steam cycle, auxiliary
loads, element balances, consumables and stack emissions of one plant, from the same report as
power-generation-1, so the two compare on one basis.
Rejected: SRC-1's subcritical case B11A (lower efficiency, a later variant); the capture cases
B12B.90/.95 (a later variant with carbon-capture-1's scope); lignite and fluidised beds (no open
design point of this detail read).
Limit: a new US plant on a high-sulfur bituminous coal. It is not the average coal plant of any
country (benchmarks/power-generation.yaml: the US fleet emits about a third more CO2 per kWh), so
it does not replace the coal share of the grid mixes; that is left open (section 5).

### D-002 Design point and capacity (2026-12-31)
Decision: one case, full load at ISO ambient (15 degC, 101.3 kPa(a), 60 % RH): 686 MW gross, 650 MW
net. 7446 h a year: SRC-1's 85 % capacity factor x 8760 h, read as full-load hours (ASSUMED).
Reason: a published, consistent design point; the hours only convert SRC-1's annual emissions.
Rejected: part load and start-ups (no open data at the same detail).

### D-003 Coal analysis and its basis (2026-12-31)
Decision: Illinois No. 6 AS RECEIVED (Exhibit 2-4): moisture 11.12, C 63.75, H 4.50, N 1.25, Cl
0.15, S 2.51, ash 9.70, O 7.02 wt% (O by difference in the source); HHV 27,113 and LHV 26,151 kJ/kg,
as received too. H and O are without the moisture's. The combustible matter is one lumped
component, C100000H84111O8267N1681S1475Cl80; ash is lumped as SiO2.
Check: the lump gives the analysis back within 0.1 % for C, H, N, O and S and 0.4 % for Cl
(rounding of the formula). In the source, 214,574 kg/h x 63.75 % is 136,791 kg/h of carbon where
Exhibit 4-68 prints 136,780; the analysis is used.

### D-004 Combustion (2026-12-31)
Decision: 99.4 % of the coal's carbon burns to CO2 (Exhibit 4-62); the rest stays as carbon in the
ash, which splits 80/20 to fly and bottom ash with its carbon (Exhibit 4-62). All sulfur goes to SO2,
all chlorine to HCl, the fuel nitrogen to N2 apart from the NOx (ASSUMED). The furnace takes SRC-1's
fan air less the preheater leakage plus the infiltration (streams 1 - 3 + 4 - 6 + 7).
Reason: this is what SRC-1's own balances imply: its bottom ash carries 164 kg/h of carbon, as here.

### D-005 NOx and SCR (2026-12-31)
Decision: stack NOx is SRC-1's 1,622 t/a (Exhibit 4-67), taken as NO2; the furnace makes that over
(1 - 0.751), the SCR efficiency of Exhibit 4-62. The ammonia is SRC-1's 52.0 short tons a day of 19
wt% solution (Exhibit 4-76), bought as ammonium-hydroxide-1's 25 wt% solution (1,493.9 kg/h) and
diluted with demineralised water (471.7 kg/h). One NH3 reduces one NOx; 2 ppmv slip (SRC-1's limit at
the end of the catalyst's life, ASSUMED all the time, an upper value); the rest is ASSUMED oxidised to
N2.
Finding: SRC-1's ammonia is 1.5 times what the NOx removed needs; the excess is not explained there.
The consumption is kept as SRC-1 gives it, so the LCI's ammonia may be high.

### D-006 Sorbent injection, preheater and fabric filter as steps (2026-12-31)
Decision: hydrated lime (1,169 kg/h with 12 kg/h water) and activated carbon (47 kg/h) at SRC-1's
rates. The 217 kg/h of sulfur that Exhibit 4-69 finds in the filter solids is taken as SO3 caught
as CaSO4; the lime is taken as pure Ca(OH)2 (ASSUMED) and its excess leaves with the fly ash. SRC-1 lets
hydrated lime also take some HCl (section 4.1.6.1) but shows none missing in its gas streams; not
counted. R102 lumps the preheater's gas side, the injections and the spray dryer evaporator, which
evaporates the FGD blowdown in a side stream of hot gas; its CaCl2 ends in the fly ash. The heat the
preheater returns to the combustion air is not drawn as a stream (L-1). All solids are caught by the
filter; the stack dust is counted by SRC-1's rate (D-010).
Check: fly ash 19,444 kg/h (SRC-1 19,473).

### D-007 Limestone FGD, its CO2 and the gypsum (2026-12-31)
Decision: 20,757 kg/h of limestone (Exhibit 4-65) of which 17,549 kg/h CaCO3, from the reagent's carbon
of 2,106 kg/h (Exhibit 4-68); the rest is inert (ASSUMED; a little MgCO3 would count as CaCO3 here).
Stack SO2 is SRC-1's 1,503 t/a (Exhibit 4-67), so the absorber removes 98.05 % (design 98 %); each
SO2 takes one CaCO3, half an O2 and two H2O to gypsum and frees one CO2. 99 % of the HCl
is absorbed (section 4.1.7) as CaCl2, all of it purged with the blowdown (ASSUMED). The gypsum keeps SRC-1's
3,507 kg/h of moisture, the unreacted CaCO3 and the inerts.
**CO2 is kept in two components**: CO2 (the coal's carbon and the air's) and CO2L (the limestone's).
At the stack: coal 498,201 kg/h (0.7664 kg/kWh), limestone 7,155 kg/h (0.0110 kg/kWh, 1.4 %), air
1,072 kg/h (0.0016 kg/kWh); together 0.7791 kg/kWh (SRC-1 0.779).
Check: sulfur to gypsum 5,068 kg/h (SRC-1 5,056); carbon in the FGD product 153 kg/h (162); stack gas
2,659,004 kg/h (2,657,150; the ammonia solution's 1,966 kg/h is in ours and not in SRC-1's stream
table).

### D-008 Steam cycle on SRC-1's flows and enthalpies (2026-12-31)
Decision: main steam, reheat, the eight extractions, the feed pump turbines' steam and the exhaust at
SRC-1's flows (Exhibits 4-64, 4-72). Shaft work is the enthalpy balance of the turbine: 696.4 MW; x
0.985 (section 4.3.4.2) = 686.0 MW gross. The condenser takes the exhaust, the feed pump turbines'
exhaust, the LP heater drains and the make-up: 720.2 MW (2,593 GJ/h, SRC-1 2,592). The boiler's heat is
feedwater to main steam plus the reheat: 1,416.9 MW, 87.7 % of the coal's HHV (SRC-1 88.0 %; Exhibit
4-72 prints the feedwater enthalpy to three digits). The feedwater train with its steam-driven feed
pumps is one step H201. The loop is closed on the turbine's flows; SRC-1's condensate is 16 kg/h more.
Reason: core has no water/steam package or turbine model (L-2).
**From the source**: states, flows, enthalpies, generator efficiency. **Calculated here**: shaft work,
gross power, condenser duty, boiler heat, all checked against SRC-1's printed values.

### D-009 Own use, net power and cooling tower (2026-12-31)
Decision: net = gross - auxiliaries: 685,977.0 - 35,950 = 650,027.0 kW. The auxiliaries are Exhibit
4-66's items; they add to 35,900 kW where Exhibit 4-65 prints 35,950, and the 50 kW (rounding) are
added to the balance of plant so that the net is not overstated. The feed pumps are steam-driven and
not among them. Net efficiency = net / (coal x heating value): **40.22 % on HHV, 41.70 % on LHV** (SRC-1
40.2 and 41.7 %). The cooling tower is inside the boundary, with SRC-1's water balance (Exhibit 4-70:
evaporation 4,230 and blowdown 1,227 gpm, at 999.1 kg/m3, ASSUMED); raw water in all 1,374 t/h.
Rejected: linking the condenser duty to utility-cooling-tower: its power is already in the own use.

### D-010 Preliminary LCI (2026-12-31)
Decision: a gate-to-gate inventory per kWh of net electricity (`lca/lca.yaml`):
- from the balance: coal, reagents, water, CO2 (two components, D-007), SO2, NOx, HCl, NH3, ash,
  gypsum, blowdown; the air's CO2 counted as fossil with the coal's (ASSUMED, as power-generation-1);
- dust and mercury from SRC-1's stack rates (Exhibit 4-67); the dust split by AP-42's size distribution
  after a baghouse (53 % below 2.5 um, 92 % below 10 um, rating E);
- CO 0.25, CH4 0.02, N2O 0.015 and VOC 0.03 kg per t of coal from AP-42 (SRC-2); SRC-1 gives none;
- **coal supply**: the shared `hard-coal` entry, by mass as received. **Coal-mine methane is not in this
  dataset**: it belongs to the supply chain, whose open entry (DESNZ well-to-tank) carries it as far as
  DESNZ counts it. The CH4 here is unburnt methane at the stack only, so nothing is counted twice;
- **no inventory_key on the electricity**, so that this one plant does not become the library's
  supplier of grid power (process.yaml header);
- **gypsum**: cut-off at the point of recycling, burden-free, no credit for natural gypsum avoided; all
  burdens stay on the electricity. SRC-1 calls it wallboard grade and takes neither a sale nor a disposal
  cost;
- **ash**: both ashes to landfill, no credit. SRC-1 books them as waste and states that the injected
  sorbents make the fly ash unfit for concrete (section 4.1.5). Linked to the inert-waste landfill,
  ASSUMED: leaching of chloride and trace metals is not counted, a lower value for toxicity categories.
- allocation: none (one product; the gypsum is a waste to recovery).
Not counted: SCR catalyst (given by volume only), water treatment chemicals (unit not clear in SRC-1),
HF and trace metals other than mercury, SO3 slip (about 4 kg/h of sulfur), start-ups, dust of the coal
yard, construction and decommissioning.
Rejected: AP-42 for SO2, NOx and dust (uncontrolled or average plants; SRC-1 gives this plant's).

### D-011 Equipment list (2026-12-31)
Decision: the PFD's main items with SRC-1's ratings in our own words; no sizing of our own.

### D-012 Hazards at the concept stage (2026-12-31)
Decision: recorded for basic engineering: coal dust explosion and self-heating (silos, mills), furnace
explosion after a flame-out (purge), steam at 24 MPa and 593 degC, hydrogen-cooled generator, aqueous
ammonia storage, hot ash handling, confined spaces with flue gas, Legionella in the cooling tower.

## 4. Core limits

| id | limit | effect here |
|---|---|---|
| L-1 | No property data for coal and ash, no boiler model | the gas path has no energy balance: temperatures are SRC-1's, the preheater's heat is not a stream |
| L-2 | No water/steam package, steam turbine or feedwater heater model | the cycle rests on SRC-1's flows and enthalpies |
| L-3 | Energy-only steps are not balanced by `cheme validate` | tests/test_power_generation_coal_1.py closes the bus T901 |

## 5. Open items

- The coal share of the grid mixes (`lci/open/electricity.yaml`) still uses life-cycle factors; plants
  of other vintages, coals (lignite) and countries are needed before this kind of dataset can replace them.
- The coal supply per country with its mine methane (#1819).
- An open source for the SCR catalyst's mass and composition, and for HF and trace metals.
- A leaching inventory for coal ash landfill in the shared LCI vocabulary.
- Subcritical, ultra-supercritical and capture variants.
