# Background data and the open background profile

> **Status: built at screening level, 2027-01-01.** The open background profile exists as a
> build variant ([ADR 0052](adr/0052-open-background-profile-as-a-build-variant.md)): every
> background entry of the library has an open target, and the open variant has no exchange
> without one. The open background activities are marked `screening`, except the three `sourced` ones of section 6. Still to come: the
> strict completeness check (#1789; a report exists, section 4), steam per region (#1750) and the comparison with ecoinvent
> (section 8). The open variant names its elementary flows from the US EPA's FEDEFL and carries
> an IPCC AR6 GWP method (#1790, section 5). Sections marked *today* describe the build on `main`; sections marked *planned*
> describe work still open. The page was first written on 2026-12-12 for the tracker #1755.

A plant dataset of the Atlas is a **foreground** dataset: it records what one plant takes in and
gives out per unit of product. To compute a footprint, its inputs (electricity, steam, steel,
transport, chemicals the Atlas does not make) must link to datasets that model their own supply
chains, down to elementary flows. That second layer is the **background**. In the default build
the user brings it: the Atlas links by name to a licensed database (ecoinvent 3.11 cut-off
conventions, [ADR 0008](adr/0008-brightway-workbook-linked-by-name.md)). The open variant links
the same foreground to open background activities the library publishes itself, so the whole
database can be computed without a licence. This page explains the interface, then the method
of the open background.

## 1. The default build: a narrow, named interface

*Today.* How an exchange finds its background is set out in `lci/mappings.yaml` and in
[LCI export](lci.md). In short:

- **By name only.** A technosphere exchange is linked through an entry of `technosphere:` in
  `lci/mappings.yaml` (or a process's own `lca/mappings.yaml`, ADR 0022) to a background activity
  named by name, reference product, unit and location. No background data is shipped
  ([ADR 0013](adr/0013-licences-and-no-third-party-content.md)). A licence holder checks the
  names with `scripts/check_mappings.py` and records the check in `lci/mapping-checks/`
  ([ADR 0017](adr/0017-recorded-check-of-background-mappings.md)).
- **Unit proxies.** Where the library counts a flow differently from the background (steam by
  mass, the background by heat; coke by mass, the background by energy), a `proxies:` entry
  converts the unit with a stated factor and links to the background entry it `use`s.
- **Site locations.** An entry with `location: site` takes the country passed to
  `install(location=...)`; without one, `default_site_location` (`DE`) is used and the install
  report says so. Today grid electricity (low, medium and high voltage) and natural gas follow the
  site. Steam does not (see [Regionalisation](regionalisation.md), section 3).
- **Atlas first.** An input that another Atlas process makes links, with `prefer_atlas` (the
  default), to the Atlas market of its grade or to the plant ([Markets](markets.md)). The
  background name stays in the mappings as the link used with `prefer_atlas=False` and as the
  fallback where no Atlas producer exists.
- **Elementary flows** are linked by their biosphere3 UUID (ecoinvent elementary flows 3.9, as
  shipped with bw2io). A flow a dataset does not name is found by its compartment and CAS
  number, or named per exchange
  ([ADR 0053](adr/0053-elementary-flows-by-compartment-and-cas-and-per-exchange.md)).
- **Wastes** link by their stated route to a treatment at the level of their carbon, or to
  recovery ([ADR 0054](adr/0054-wastes-link-by-their-route-to-treatment-or-recovery.md)).
- **Impact results** are never part of the build ([ADR 0015](adr/0015-datapackage-documents-every-activity.md)):
  the user computes them with their own background and impact method.

### The background activities the library names

On `main` at 2026-12-11, the shared mappings and the per-process mappings together named **35
distinct background activities**; the table lists them with their open target on `main` at
2026-12-13. Since then the mapping waves for #309 have added many more entries (chemical feeds,
consumables, catalysts, waste routes), each with an open target too; `lci/mappings.yaml` and
`lci/open/*.yaml` are the full list. The elementary flow list (section 5) is the other
dependency.

| group | mapping key | background activity (by name) | location in the mapping | open target (2026-12-13) | issue |
|---|---|---|---|---|---|
| chemicals and materials | `ammonia` | market for ammonia, anhydrous, liquid | RER | Atlas market of ammonia-1 | #1756 |
| | `carbon-dioxide-liquid` | market for carbon dioxide, liquid | RER | Tier-0: captured CO2 liquefied with electricity | #1756 |
| | `hydrochloric-acid` | market for hydrochloric acid, without water, in 30% solution state | RER | hydrogen-chloride-1 dataset (33 wt-% acid) | #1756 |
| | `hydrogen` | market for hydrogen, gaseous, low pressure | RER | Atlas market of hydrogen | #1756 |
| | `nitrogen` | market for nitrogen, liquid | RER | Atlas market of liquid nitrogen (asu-1) | #1756 |
| | `potassium-hydroxide` | market for potassium hydroxide | GLO | Tier-0: KCl electrolysis | #1756 |
| | `1-1-1-2-tetrafluoroethane` | market for refrigerant R134a | GLO | Tier-0: from ethylene, chlorine and HF | #1756 |
| | `sodium-carbonate` | market for soda ash, dense | GLO | Atlas market of soda ash (soda-ash-1, soda-ash-trona-1) | #1756 |
| | `sodium-chloride`, `sodium-chloride-brine` | market for sodium chloride, powder / brine solution | GLO | Tier-0: rock salt; solution-mined brine | #1756 |
| | `sodium-sulfite` | market for sodium sulfite | GLO | Tier-0: from soda ash and SO2 | #1756 |
| | `sulfur` | market for sulfur | GLO | sulfur-recovery-1 dataset | #1756 |
| | `sulfur-trioxide` | market for sulfur trioxide | RER | Tier-0: contact process | #1756 |
| | `sulfuric-acid` | market for sulfuric acid | RER | Atlas market of sulfuric acid | #1756 |
| | `toluene` | market for toluene, liquid | GLO | btx-1 dataset | #1756 |
| | `lube-oil` | market for lubricating oil | RER | lube-base-oils-1 dataset (medium neutral base oil; additives not counted) | #1756 |
| | `ferric-chloride` | market for iron(III) chloride, without water, in 40% solution state | GLO | Tier-0: scrap iron and chlorine | #1756 |
| | `adsorbent` | market for zeolite, powder | GLO | Tier-0: zeolite A from alumina, caustic soda and silica | #1756 |
| metals and minerals | `aluminium` | market for aluminium, primary, ingot | IAI Area, EU27 & EFTA | Atlas market of aluminium (aluminium-1 with alumina-1) | #1757 |
| | `steel-sections` | market for steel, low-alloyed, hot rolled | GLO | crude steel with reheating and rolling | #1757 |
| | `stainless-steel` | market for steel, chromium steel 18/8, hot rolled | GLO | stoichiometric screening estimate | #1757 |
| | `platinum`, `rhodium` | market for platinum / rhodium | GLO | Nuss and Eckelman (2014), primary and secondary mix | #1757 |
| | `limestone` | market for limestone, crushed, washed | RoW | Tier-0 quarry | #1757 |
| | `concrete` | market for concrete, normal strength | RoW | C25/30 from cement and aggregate | #1757 |
| electricity | `electricity-low-voltage`, `electricity`, `electricity-high-voltage` | market for electricity, low / medium / high voltage | site | grid mix of the site's country, 78 countries, EU and GLO. Others take their region's, else GLO (ADR 0059) | #1758 |
| fuels and heat | `natural-gas-m3` | market for natural gas, high pressure | site | gas supply of the site's country, 30 countries, EU and GLO; others take their region's, else GLO (ADR 0059) | #1759 |
| | `heat-natural-gas-furnace` | market for heat, district or industrial, natural gas | Europe without Switzerland | gas furnace heat (EU reference efficiency 84 %, factors of Regulation (EU) 2018/2066 and 40 CFR 98), `sourced` | #1759, #3162 |
| | `heat-from-steam` | market for heat, from steam, in chemical industry | site (open target only; the licensed activity stays RER) | steam market of the site's country: gas boiler, coal, fuel oil and wood boilers by the fuel mix of industrial heat, 49 locations, GLO fallback (ADR 0058) | #1750 |
| | `coke-mj` | market for coke | GLO | Tier-0 by-product coke oven (EU iron and steel BREF) | #1759 |
| water and waste | `water` | market for water, deionised | RoW | Atlas market of demineralised water | #1760 |
| | `wastewater-treatment` | treatment of wastewater, average, wastewater treatment | RoW | utility-wwtp | #1760 |
| | `inert-waste-landfill` | market for inert waste, for final disposal | RoW | UK conversion factors | #1760 |
| transport | `lorry` | market for transport, freight, lorry, unspecified | RER | UK conversion factors, HGV average (bulk sea freight added for bauxite) | #1761 |

The table is a snapshot. The list of names is in `lci/mappings.yaml` `technosphere:` and in each
`processes/<id>/lca/mappings.yaml`; a new name added there is a new background dependency and
needs an open target too.

## 2. Two profiles of one database

*Today ([ADR 0052](adr/0052-open-background-profile-as-a-build-variant.md), proposed
2026-12-12, #1755).* The foreground stays one set of datasets. What changes between profiles is only the
link target of each mapping key:

| profile | technosphere links | elementary flows | who can compute it |
|---|---|---|---|
| `ecoinvent` (today's behaviour) | background names as in section 1, Atlas first with `prefer_atlas` | biosphere3 UUIDs | users holding a licence |
| `open` | Atlas datasets, Atlas markets and open background datasets only | FEDEFL 1.4.0, with a crosswalk to biosphere3 (section 5) | anyone |

- **Selection.** Each `technosphere:` entry gets an `open:` target beside its background name (the
  provider profiles of ChemE-as-Code/core#14). The profile is a build variant (`build_lci.py
  --background open`, database `cheme-as-code-atlas-<version>-open`), not an install option; the
  `ecoinvent` profile stays the default build. An entry without an open target is a gap of link
  `open` in the variant (`lci/gaps.json` `open`), never linked to an automatically picked Atlas
  producer; `--strict` fails on it there ([LCI export](lci.md), Open background variant).
- **Same foreground, same rules.** Allocation, cut-off and the system model
  ([System model](system-model.md)) do not depend on the profile. The open background datasets
  follow the same cut-off rules.
- **Open background datasets live in the library**: Atlas processes, utilities and markets where
  they exist (an `atlas:` or `dataset:` target), and otherwise as open background activities in
  `lci/open/*.yaml` (Tier-0 estimates and statistics-based activities such as a grid mix per
  country), each with its sources, licence, reference year, geography and a data-quality status
  (`screening` or `sourced`), published under CC BY 4.0 like the rest.

## 3. Method per group

*Today, for every entry; all at screening level.* For each group, the open target is chosen in
this order: (1) an Atlas process or
market of the same grade; (2) an Atlas dataset built from open sources for the purpose (Tier 1);
(3) a Tier-0 estimate ([Coverage](coverage.md), Tiers) with its route recorded; (4) an open
third-party dataset whose licence allows republication under CC BY 4.0. A target is never derived
from or calibrated against a licensed dataset or result (section 7); a peer-reviewed result
published under an open licence may be used as published, with its citation, even when its
authors computed it on a licensed database (ADR 0052; maintainer decision of 2026-12-13).

### 3.1 Chemicals and materials (#1756)

Most of the chemical names are products the Atlas makes or plans to make. The method is the one
of [Markets](markets.md): the input links to the market of its grade, and the market's suppliers
are Atlas plants. Two checks apply in addition:

- **Grade and concentration.** A background name for a solution (hydrochloric acid 30 %, iron(III)
  chloride 40 %) is matched to an Atlas grade by the mass of the active substance, with the
  conversion recorded as a unit proxy, as `lci/mappings.yaml` does for the brine and acid
  proxies today.
- **Representativeness.** An Atlas market with a single plant stands for that plant's
  technology, not for the region's production; the market comment says so
  ([Markets](markets.md), The first markets). Production mixes per region are described in
  [Regionalisation](regionalisation.md), section 5.
- **Today.** The chemical entries link to Atlas markets or datasets where the Atlas makes the
  grade, and otherwise to Tier-0 estimates in `lci/open/chemicals-*.yaml`, each with its route,
  its stoichiometry and its ASSUMED energy stated. A few inputs without a route of their own
  (for example tetrabutylammonium bromide) take a generic reagent estimate, which says so.

### 3.2 Metals and minerals (#1757)

- **Metals made by the Atlas** (aluminium-1 with alumina-1; iron-steel-1 for crude steel) link as
  chemicals do; the steps the Atlas does not model (hot rolling, alloying) are added as Tier-0
  steps with their energy and yields sourced.
- **Metals the Atlas does not make** (stainless steel, platinum, rhodium) take cradle-to-gate
  values from the open scientific literature, each with its year, geography and system
  boundary, and the reason the boundary matches. The synthesis of Nuss and Eckelman (2014)
  covers 63 metals, the platinum group metals included. Industry association data (worldsteel,
  International Aluminium Institute) are used only where their terms allow republication.
- **Platinum group metals** have a small mass but a large impact per kilogram; a catalyst's
  make-up of them is never cut off ([System model](system-model.md), section 5) and its open
  target is flagged for review.
- **Quarried minerals and concrete** are Tier-0 estimates: diesel and electricity for
  extraction and crushing, explosives where used, and for concrete the cement from
  cement-clinker-1 or a Tier-0 clinker route.
- **Today.** `lci/open/metals-minerals.yaml` holds steel sections, stainless steel, platinum,
  rhodium and further metals from Nuss and Eckelman (2014), limestone and concrete;
  `lci/open/steel-feeds.yaml` the iron works' raw materials (ore, pellets, coal, scrap,
  ferroalloys).

### 3.3 Grid electricity per country (#1758)

The open grid mix of a country *c* and year *y* is computed, per kWh delivered at the voltage
level, as

    I(c, y) = [ sum over technologies t of  s(t, c, y) * f(t) ] / (1 - L(c, y, voltage))

where `s` is the share of technology *t* in the country's generation (Ember, CC BY 4.0), `f` the
life-cycle factor of *t* per kWh generated (open sources: IPCC AR5 WGIII Annex III, NREL life cycle
harmonisation, the UNECE 2021 life cycle assessment of electricity generation options, subject to
its terms; direct combustion factors from the IPCC 2006 guidelines), and `L` the transmission and
distribution losses up to the voltage level (open national statistics).

- **Scope first, breadth later.** Climate change first; other impact categories only where the
  technology factors support them.
- **Imports** are either neglected, with the share of imports stated per country, or handled by a
  first-order trade correction; the choice is recorded with the implementation.
- **Coverage.** The largest chemical-producing countries first, then regions and `GLO`; a
  country without data falls back to its region, and the install report says so
  ([Regionalisation](regionalisation.md), section 4).
- **Today** (`scripts/open_electricity.py`, generated `lci/open/electricity.yaml`): Ember 2025 (2024 for QA, BW, DZ, VE, LA and BH)
  generation shares for 78 countries, the EU and `GLO`, climate change only; combustion factors
  from the IPCC 2006 guidelines and upstream and non-fossil life-cycle medians from AR5 WGIII
  Annex III as cited single facts; losses from Eurostat (EU) and the US EIA (all others); net
  imports ignored, their share stated per country. A country without a version takes the version of
  its first region up the hierarchy of `lci/regions.yaml` that has one (an EU member state the EU
  mix), else `GLO` (ADR 0059).
- **Germany** (`scripts/open_electricity_balance.py`, #3162) takes the fuel its power plants burned in
  2024 from the national energy balance (Eurostat, CC BY 4.0) instead of Ember's shares and a
  standard efficiency. The fuel of combined heat and power is shared by exergy. CO2 comes from
  Regulation (EU) 2018/2066, CH4 and N2O from 40 CFR 98. The supply of each fuel, and wind,
  photovoltaic and hydro power, are inputs. Each kWh carries the power plants' own use, pumping and
  the grid loss. Another country needs an entry under `balances` of
  `lci/open/sources/electricity-factors.yaml` and its extract. Germany differs in method from the
  other 79 locations, so a comparison between them mixes method with geography.

#### Electricity expansion (Refs #1856)

All 80 locations have low, medium and high voltage screening mixes. Medium and low
voltage include the full grid loss. High voltage includes one third (ASSUMED).
The first ten additions cover countries named by markets or deployments. Ukraine
has no 2024 generation in the pinned Ember file. Next come the remaining EU members,
then the largest remaining generators by 2024 TWh, a proxy for electricity use
that ignores trade. Iraq remains excluded because EIA losses exceed 30% (51%).

On 2026-12-31, installing the strict open build with
`install(path, location="AT", leave_out_gaps=True)` in a temporary Brightway project
selected Austrian grid providers for 872 medium, 44 high and 2 low voltage links.
None fell back to the EU. The run omitted the same 81 preliminary mapping gaps
reported by the default build.

The historical 2024 comparison uses kg CO₂e/kWh throughout. MV is delivered electricity and the last
column removes losses. The percentage compares MV with [Ember Yearly Electricity
Data](https://ember-energy.org/data/yearly-electricity-data/) (CC BY 4.0, accessed
2026-12-31), 2024 total generation intensity converted from g/kWh. Both are life-cycle
intensities, not direct stack emissions. Ember intensities are for comparison only.

| Country | Reason | MV | Ember | Difference | Before losses |
| --- | --- | ---: | ---: | ---: | ---: |
| Chile (CL) | Market/deployment | 0.2648 | 0.2609 | +1.5% | 0.2490 |
| Denmark (DK) | Deployment | 0.1588 | 0.1323 | +20.1% | 0.1479 |
| Iceland (IS) | Deployment | 0.0290 | 0.0278 | +4.1% | 0.0281 |
| Nigeria (NG) | Deployment | 0.4150 | 0.4757 | -12.8% | 0.3577 |
| Portugal (PT) | Deployment | 0.1343 | 0.1106 | +21.4% | 0.1224 |
| Austria (AT) | Market | 0.1268 | 0.1035 | +22.6% | 0.1208 |
| Botswana (BW) | Market | 1.0743 | 0.8394 | +28.0% | 0.9205 |
| Finland (FI) | Market | 0.0842 | 0.0668 | +26.0% | 0.0809 |
| Kenya (KE) | Market | 0.1441 | 0.0835 | +72.5% | 0.1084 |
| Uruguay (UY) | Market | 0.0841 | 0.0688 | +22.3% | 0.0767 |
| Bulgaria (BG) | EU | 0.2913 | 0.2791 | +4.4% | 0.2714 |
| Cyprus (CY) | EU | 0.7770 | 0.5130 | +51.5% | 0.7440 |
| Czechia (CZ) | EU | 0.4214 | 0.4142 | +1.7% | 0.3985 |
| Estonia (EE) | EU | 0.5656 | 0.3442 | +64.4% | 0.4795 |
| Greece (GR) | EU | 0.3616 | 0.3218 | +12.4% | 0.3242 |
| Croatia (HR) | EU | 0.2038 | 0.1705 | +19.5% | 0.1835 |
| Hungary (HU) | EU | 0.2039 | 0.1839 | +10.9% | 0.1913 |
| Ireland (IE) | EU | 0.3204 | 0.2708 | +18.3% | 0.2973 |
| Lithuania (LT) | EU | 0.1538 | 0.1161 | +32.5% | 0.1429 |
| Luxembourg (LU) | EU | 0.1483 | 0.1217 | +21.8% | 0.1460 |
| Latvia (LV) | EU | 0.1778 | 0.1345 | +32.2% | 0.1684 |
| Malta (MT) | EU | 0.4563 | 0.4881 | -6.5% | 0.4223 |
| Romania (RO) | EU | 0.2747 | 0.2597 | +5.8% | 0.2449 |
| Slovenia (SI) | EU | 0.2465 | 0.2305 | +7.0% | 0.2304 |
| Slovakia (SK) | EU | 0.1227 | 0.0972 | +26.3% | 0.1146 |
| Bangladesh (BD) | Generation | 0.6705 | 0.6933 | -3.3% | 0.6247 |
| Algeria (DZ) | Generation | 0.5323 | 0.6332 | -15.9% | 0.4848 |
| Kuwait (KW) | Generation | 0.7091 | 0.6353 | +11.6% | 0.6459 |
| Colombia (CO) | Generation | 0.3172 | 0.2982 | +6.4% | 0.2918 |
| Uzbekistan (UZ) | Generation | 0.4764 | 1.0384 | -54.1% | 0.4536 |
| Israel (IL) | Generation | 0.5160 | 0.5407 | -4.6% | 0.4936 |
| Venezuela (VE) | Generation | 0.1078 | 0.0859 | +25.4% | 0.0857 |
| Peru (PE) | Generation | 0.2373 | 0.2555 | -7.2% | 0.2120 |
| Lao PDR (LA) | Generation | 0.3004 | 0.2321 | +29.4% | 0.2369 |
| Oman (OM) | Generation | 0.5041 | 0.5281 | -4.6% | 0.4714 |
| Belarus (BY) | Generation | 0.3573 | 0.3292 | +8.5% | 0.3305 |
| New Zealand (NZ) | Generation | 0.1219 | 0.1116 | +9.2% | 0.1136 |
| Morocco (MA) | Generation | 0.7910 | 0.5802 | +36.3% | 0.6516 |
| Paraguay (PY) | Generation | 0.0352 | 0.0249 | +41.5% | 0.0252 |
| Bahrain (BH) | Generation | 0.4991 | 0.9025 | -44.7% | 0.4864 |

Differences over 25% reflect the delivery boundary and the use of common technology
factors across countries. Compare Ember with the last column to isolate the effect of technology factors.

- VE, LA and PY agree within 3% before losses. BW and MA also include a higher coal
  factor (about 0.94 here versus 0.86 and 0.83 in Ember).
- CY, EE and KE use the oil proxy for other fossil generation (about 0.96 including
  upstream versus Ember’s 0.66). Kenya also loses nearly a quarter of grid input.
- FI and SK use 0.012 for nuclear versus about 0.005 in Ember. The other fossil
  proxy also raises Finland’s result. LT and LV use about 0.49 for gas including
  upstream versus 0.38 and 0.36.
- UZ and BH are gas dominated. Ember's intensities are 1.27 and 0.90 kg per kWh of gas generation
  against about 0.49 here. Ember takes life-cycle gas factors per country, for the year 2017, with
  upstream methane and the efficiency of the national plants ([Ember methodology](https://files.ember-energy.org/public-downloads/ember_electricity_data_methodology.pdf),
  accessed 2026-12-31). This model gives every country a modern combined cycle (55 %, AR5 median) and one
  global upstream median, so the UZ and BH mixes are probably too low. Read them as lower
  estimates until the gas factors differ by country.

### 3.4 Fuels, heat and steam (#1759, #1750)

- **Natural gas delivered at high pressure** per country or region: production, processing and
  transmission energy, and methane emitted along the chain. Today (`scripts/open_gas.py`,
  generated `lci/open/natural-gas-country.yaml`): 30 countries, the EU and `GLO`, with fossil
  CO2 and CH4 separate, from Climate TRACE (CC BY 4.0) emissions of oil and gas production, US
  EIA production and trade (public domain) and Eurostat import origins (CC BY 4.0). Not used:
  the IEA Methane Tracker and energy balances (licensed), and NETL reports, UNFCCC CRF tables
  and World Bank loss data (maintainer decision of 2026-12-13, their terms of reuse unclear).
- **Heat from a gas furnace** is a screening activity from the UK conversion factors with an
  ASSUMED efficiency; a library utility with its own combustion emissions can replace it.
- **Steam** follows the site in the open profile (ADR 0058, #1750): the steam market of the site's
  country weights the library's gas boiler (utility-steam-ng-boiler) and open coal, fuel oil and wood
  boilers by the fuel mix of industrial heat ([Regionalisation](regionalisation.md), section 3). The
  licensed profile keeps its European market. Steam heat counted in
  kWh is the condensing duty at the consumer: 1.80 kg of 11 bar(a) steam per kWh, with an ASSUMED 80 % of
  the condensate returned at 90 °C, so 4.44 MJ of heat from steam
  ([ADR 0081](adr/0081-a-kwh-of-steam-heat-is-the-condensing-duty-delivered.md), #1795).
- **Coke** (soda-ash-1's lime kiln fuel) is a Tier-0 by-product coke oven from the EU iron and
  steel BREF (`lci/open/coke.yaml`); a coke-oven process (#970) can replace it.

### 3.5 Water and end-of-pipe treatment (#1760)

Demineralised water links to its Atlas plant and market; wastewater links to utility-wwtp
(per m3 and per kg COD); inert landfill is a screening activity from the UK conversion factors.
Other wastes link by their route ([ADR 0054](adr/0054-wastes-link-by-their-route-to-treatment-or-recovery.md),
`lci/open/waste-treatment.yaml`). These follow the utility rules of `lci/README.md` (Library
utilities) and #45.

### 3.6 Freight transport (#1761)

Freight services use net tonne-kilometres. Road options include average and class-specific
lorries, refrigerated and tanker trips, vans and electric hydrogen trailers. Rail includes
diesel and electric traction and a dedicated chemical tank wagon. Other options include
inland barges, bulk, container and tanker ships, ferries, refrigerated shipping and air freight.
Fuelled modes combine direct emissions with upstream fuel supply or explicit well-to-tank
factors. Electric services draw from the study grid.

The [screening scenarios](open-coverage.md#8-batches-written) include electric pumping for
crude, refined products and dense CO₂, and electric natural gas recompression. Apply these
only to additional transport beyond the supply inventory. Gas supply already represents
transport methane. The new scenarios exclude vehicle and infrastructure construction and
maintenance pending #1824.

## 4. Completeness check

*Report only today (#1789, ADR 0052).* Under the open profile the database must solve on its own.
`scripts/check_open_background.py` reads a finished open build, changes nothing in it, and reports
whether it does:

```sh
uv run scripts/build_lci.py --library . --out dist-open --background open
uv run scripts/check_open_background.py --build dist-open --json report.json --markdown report.md
```

It reports, with the activities involved:

- **Unresolved exchanges**, each with its activity, key and reason: an `atlas gap` (a mapping gap or
  an entry without an open target), a market's route without an Atlas process (also an `atlas gap`,
  [ADR 0047](adr/0047-production-mixes-from-open-route-statistics.md), counted apart), a name of a background
  outside the open database, and a link to an activity or elementary flow the database lacks.
- **The technosphere matrix**: it must be square (every activity makes exactly one product no other
  makes) and non-singular (no loop of activities that nets to nothing). Unresolved exchanges are
  not in the matrix.
- **The install**: `install()` writes the database into an empty temporary Brightway project with no
  background, and bw2calc solves it for one activity. The gaps are left out for this
  (`leave_out_gaps=True`) and the report states how many. A solved database is therefore not yet a
  complete one: what is left out counts as nothing.
- **The share of exchanges that resolve fully**, per activity and per dataset. The numerator counts
  the exchanges linked to an elementary flow, or to an activity whose own supply chain has no
  unresolved exchange at any depth. The denominator is every exchange except the reference product,
  gaps included. Each exchange counts as 1, whatever its amount, so the share measures coverage and
  not the error of a result. A multi-output dataset's exchange counts once, and resolves only when
  it does for every co-product. Markets' missing routes count as unresolved, so one gap in a widely used
  market lowers many shares; the report lists the activities that break the most chains.

On 2026-12-31 the build has 89 mapping gaps in 38 processes and 103 market routes without an Atlas
process, no background name and no other unlinked exchange. The matrix (1699 activities) is square
and non-singular, and the database installs and solves without a background. Of the exchanges of
the plant datasets, 51 % resolve through the whole chain (5 of 290 datasets fully).

The check exits 0 whatever it finds; a crash or an input that is not an open build does not.
`--strict` exits 1 on any finding.

*Today in CI:* the library job builds the open variant and prints the exchanges without an open
target per entry. *Planned (#1789):* the check as a step after that build, report only; the share
per dataset in `datapackage.json`; and `--strict` in CI once #1756 to #1761 are done and the
long tail (catalysts, solvents, make-up chemicals) has at least Tier-0 targets, recorded in an ADR.

## 5. Elementary flows and impact methods

*Today ([ADR 0060](adr/0060-an-open-elementary-flow-list-and-method-for-the-open-background.md),
proposed 2026-12-13, #1790).* Flows are found as in the default build, by biosphere3 identity,
compartment and CAS, or named per exchange
([ADR 0053](adr/0053-elementary-flows-by-compartment-and-cas-and-per-exchange.md)); the open
variant then exports each under its open identity.

- **Flow list: FEDEFL 1.4.0**, the US Federal LCA Commons Elementary Flow List of the US EPA
  (`fedelemflowlist`, MIT licence; `lci/flows/NOTICE.md`). EF 3.1 of the JRC was not chosen: its
  download page states no licence, so redistribution under CC BY 4.0 could not be verified.
- **Crosswalk** `lci/flows/fedefl-crosswalk.yaml`: one entry per biosphere3 flow the library can
  emit (140 on 2026-12-13: 98 exact, 42 near with the reason, none unmatched), with the FEDEFL
  UUID, flowable, context and unit and a unit factor where they differ (water m3 to kg, hydrogen
  kg to MJ, fuels kg or m3 to MJ of net calorific value). FEDEFL publishes no ecoinvent mapping, so the crosswalk is the library's own: by
  curated name, same name or CAS number, and a compartment rule. A test fails on a flow the build
  can emit without an entry. What FEDEFL has no flow for (land transformation, m2) has a flow of the library's own in
  `lci/flows/library-flows.yaml`, labelled `atlas-<version>` in every output ([ADR 0075](adr/0075-open-crops-carry-direct-land-use-change-as-a-component-of-its-own.md)).
- **Both builds carry the crosswalk** (workbook sheet `elementary flows`, the multifunctional
  file, `datapackage.json` `elementary_flows`); the default build keeps biosphere3 on every
  exchange. The open variant exports FEDEFL names, contexts, units and UUIDs, with the biosphere3
  UUID beside each (`atlas biosphere3 uuid`).
- **Impact method** `lci/methods/ipcc-ar6-gwp.yaml`: GWP100 and GWP20 of IPCC AR6 (WG1 Chapter 7,
  Table 7.15 and Table 7.SM.7) for every greenhouse gas the Atlas emits, each factor with its
  table and page; biogenic carbon at 0/0 (biogenic CO2 0, non-fossil methane 27.0). Species
  without an AR6 row are listed with the reason. The open variant carries it as the sheet
  `method`; the installer writes it as the Brightway methods
  `("ChemE-as-Code", "IPCC AR6", "climate change", "GWP100")` and `GWP20`.
- **A second method**, `lci/methods/traci-2.2-particulate.yaml` (#1813): fine particulate matter of TRACI 2.2 (US EPA, public
  domain) for PM2.5, SO2, NOx, NH3 and CO, carried and installed in the same way as
  `("ChemE-as-Code", "TRACI 2.2", "human health particulate air", "PM2.5-eq")`. The published results table stays climate change only
  ([ADR 0066](adr/0066-publish-computed-gwp-results-of-the-open-variant.md)). Water is inventory only; the reasons are in
  [open-coverage.md](open-coverage.md), section 8.
- **Toxicity (#1817)** has a screening air inventory only. Human toxicity and freshwater ecotoxicity methods remain OPEN pending redistribution rights (see [open coverage](open-coverage.md)).
- **Three more of TRACI 2.2** (#1818), carried and installed in the same way: `("ChemE-as-Code", "TRACI 2.2", "acidification air", "SO2-Eq")`,
  `(..., "photochemical ozone formation air", "O3-Eq")` and `(..., "ozone depletion air", "CFC-11-Eq")`. Nutrients to water and
  minerals from the ground are inventory only: the method schema holds factors on emissions to air in kg,
  which the maintainer accepted for #1818; methods for them are open under #1791 ([open-coverage.md](open-coverage.md), section 8).
- **Cumulative energy demand 1.0** ([ADR 0074](adr/0074-the-cumulative-energy-demand-is-defined-with-the-energy-factors.md), #1813): the
  library's own sum of the energy resources in MJ (net calorific value), as fossil, nuclear, renewable and total, defined in
  `lci/open/sources/category-factors.yaml` and installed as `("ChemE-as-Code", "CED 1.0", "cumulative energy demand", "total")` and so on.
- **Install** (`python/`): the open variant installs its FEDEFL flows as the biosphere database
  `fedefl-1.4.0` and the methods, with no biosphere3 needed; `flows="biosphere3"` links the open
  technosphere to biosphere3 through the crosswalk instead, so that ecoinvent's LCIA methods
  apply. The default build installs as before.
- **No impact values in the build** still holds ([ADR 0015](adr/0015-datapackage-documents-every-activity.md)):
  the method is characterisation factors, not results. Whether results computed entirely from
  open data may be published, for example in the Atlas web pages, is a separate decision.
- **Later**: EF 3.1 flows and factors once their terms are verified, other impact categories, a
  -1/+1 biogenic carbon variant if wanted.

## 6. Data quality of the open background

Every open activity carries sources, reference year, geography and a status
in `data_quality`. `screening` covers estimates, single factors and proxies. Reserve
`sourced` for activities built from cited data specific to that activity.

Three activities are `sourced` (#3162): `electricity-mv` and `electricity-lv` of Germany, and
`heat-natural-gas-furnace`. German medium voltage and the furnace led the ranking of
[open GWP100 contributions](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/coverage/contributions.json)
with half of its total before they were rebuilt. `electricity-hv` of Germany has the same data but stays `screening`,
because the share of the loss at transmission is ASSUMED. The mark is about the activity's own
data: the supply chains these activities buy are still `screening`.

The supply chain data quality rating weights each input, including open background
activities, by its share of GWP100. It uses ASSUMED default scores for `screening`
and `sourced` activities ([ADR 0076](adr/0076-a-data-quality-rating-over-the-supply-chain.md)).

**Report open footprints as screening results** with the foreground dataset's
`screening_share` from `datapackage.json` or the install report's
`screening_shares[(process_id, dataset_id)]` after site selection.
This fraction counts direct inputs, so it cannot establish equivalence to a reviewed
background or tell how much of an impact comes from screening data.

Under [ADR 0077](adr/0077-count-direct-screening-inputs.md), result-relevant inputs
are distinct exported technosphere keys with a nonzero amount on any co-product,
including treatments and credits. Count gaps, markets, proxies and Atlas links in
the denominator. Count all direct proxies (including unit conversions) and open activities
marked `screening` in the numerator. In the default variant only direct proxies count
in the numerator. Both installers use the selected providers. Do not follow upstream
links. An empty denominator gives zero.

### Automatic plausibility checks

Run `uv run scripts/check_open_plausibility.py --build dist-open` against the same
checkout that produced the open results. Flagged rows count towards assessed.
Markdown lists exceptions and reasons for missing assessments. JSON includes every
decision. All review thresholds below are **ASSUMED**. They use no licensed results.
A screening dataset without findings remains unreviewed and `screening`.

- For one kilogram of product, flag outside 0.8–5 kg of direct material inputs.
  The wide range allows minor omissions and substantial rejects. Dataset inputs
  include dilution by the stated content fraction. Wastewater treatment,
  synthetic textile wet processing and inert waste landfill are services. Their
  throughput contributes neither material mass nor carbon. The mass check also
  excludes common fuels, even when used as feedstocks. This can explain low
  totals, as can oxygen from air, crops, allocated burdens and missing water.
- Compare incoming carbon with product plus direct emitted carbon using registry
  formulas and atomic masses from the chemicals package. Flag a difference over
  10% of the larger side to allow for rounding and minor losses. Unknown compositions,
  ambiguous fuel use and possible CO2e proxies prevent assessment.
- Sum direct electricity and delivered heat in kWh/kg (3.6 MJ/kWh). Outside
  0–100 suggests a sign or scale error. This excludes upstream and fuel energy.
- Compare IPCC AR6 GWP100 in kg CO2e/kg within identical reference products
  (at least five scores for four peers). Flag beyond five median absolute
  deviations from the median to limit sensitivity to extreme scores. When
  deviations have median zero, any difference triggers review.

## 7. Sources and licences

The rules of [ADR 0013](adr/0013-licences-and-no-third-party-content.md) and of the library's
`CLAUDE.md` apply to the open background as to everything else. In addition:

| source kind | use | examples |
|---|---|---|
| open data whose licence allows republication | values used, with source and licence recorded | Ember (CC BY 4.0), UK conversion factors (Open Government Licence), Eurostat |
| public reports and papers | facts and numbers in our own form, with the citation (`cited-facts`) | IPCC guidelines and reports (single factors) |
| peer-reviewed results under an open licence | used as published, with the citation, even when computed on a licensed database (maintainer decision of 2026-12-13) | Nuss and Eckelman (2014), CC BY 4.0 |
| terms to check first | used only after the terms are checked and recorded | UNECE 2021 report, worldsteel and IAI data, CEPII BACI |
| terms that forbid republication without permission | not used | UN Comtrade (checked 2026-12-31, [Markets](markets.md), Trade sources) |
| share-alike licences (CC BY-SA) | values not used, since the database is CC BY 4.0; facts and single numbers cited as `cited-facts` (ADR 0062) | EXIOBASE 3.8.2 |
| terms unclear, not used | not used until the terms are settled (maintainer decision of 2026-12-13) | NETL natural gas reports, UNFCCC CRF tables, World Bank loss data (IEA-derived) |
| licensed databases and their results | **never**, also not for calibration or as a "check value" in the repository | ecoinvent, commercial chemical LCI databases, IEA energy balances, EF secondary datasets (licensed for EF studies) |
| discontinued or derived databases | not used | ELCD (discontinued); databases built partly on ecoinvent |

Open fallback databases for small residual inputs (US Federal LCA Commons / USLCI, ProBas of the
German Environment Agency) may be used where their licence allows. Input-output models are a
backstop for inputs no process covers
([ADR 0062](adr/0062-an-input-output-backstop-for-the-open-background.md), #1812).
- **Accepted:** USEEIO of the US EPA (public domain).
- **Not accepted by licence:**
  - EXIOBASE 3.8 is share-alike.
  - EXIOBASE 3.9 and later are non-commercial and forbid publishing their coefficients.
  - BONSAI's data licence is not confirmed.

Each estimate is an open activity marked as such (`input_output`), named with `open: {io: ...}`,
never used where an Atlas process makes the product, and every exchange linked to it is labelled
as a low-resolution sector average and counted in `datapackage.json`.

## 8. Comparing the profiles

*Planned; blocked until a licence holder runs it.* The same foreground computed with both profiles shows how much the background choice
changes each result. A licence holder runs the comparison; what may be published from it
depends on the ecoinvent licence, and is checked before anything leaves the licence holder's
machine. Inside the repository the comparison is recorded as differences and their causes, not
as licensed values ([ADR 0017](adr/0017-recorded-check-of-background-mappings.md) records the
mapping check the same way).

## 9. Status

| item | issue | state on 2026-12-13 |
|---|---|---|
| tracker: provider profiles and comparison | #1755 | open; the profile is built (ADR 0052), the comparison waits for a licence holder |
| chemicals and materials | #1756 | done: every entry has an Atlas or Tier-0 target |
| metals and minerals | #1757 | done: Nuss and Eckelman metals, steel, minerals |
| grid electricity per country | #1758 | done for phase 1 (78 countries, EU, GLO); fallback up the region hierarchy (ADR 0059) |
| natural gas, heat, steam and coke | #1759 | done: gas per country, coke, furnace heat, steam per country (#1750, open profile); fallback up the region hierarchy (ADR 0059) |
| water and waste | #1760 | done |
| freight transport | #1761 | done: lorry and bulk sea freight; other modes as markets need them |
| completeness check in CI | #1789 | open: the check exists (`scripts/check_open_background.py`, 2026-12-31, section 4), report only; its CI step and strict mode to follow |
| elementary flows and impact methods | #1790 | done for climate: FEDEFL 1.4.0 with a crosswalk, IPCC AR6 GWP100/GWP20 (ADR 0060); EF 3.1 later |
| energy, water and particulate matter | #1813 | done at screening level (2026-12-31): every open activity carries the flows or names what it does not model; TRACI 2.2 for particulate matter, cumulative energy demand 1.0 for energy, water inventory only ([open-coverage.md](open-coverage.md), section 8) |
| acidification, ozone, eutrophication, minerals | #1818 | done at screening level (2027-01-01): TRACI 2.2 for acidification, ozone formation and ozone depletion; freshwater eutrophication, marine eutrophication and minerals inventory only, accepted by the maintainer, with their methods open under #1791; no open activity counts an ozone-depleting loss; ionising radiation not modelled ([open-coverage.md](open-coverage.md), section 8) |
| data-quality marks | #1791 | activity marks and direct screening shares built (section 6). Per-exchange pedigree for open activities remains open |
| input-output backstop | #1812 | open: the machinery (ADR 0062, USEEIO only) and, on 2026-12-31, 18 estimates with their sector crosswalk and prices ([open-coverage.md](open-coverage.md), section 8). The share of each GWP100 carried by estimates is in the flags of the results table of the open build; a share for other indicators and for a study computed with the installed database is still open |

## References

- Nuss, P., Eckelman, M. J. (2014). Life cycle assessment of metals: a scientific synthesis.
  *PLOS ONE* 9(7): e101298.
- IPCC (2006). *2006 IPCC Guidelines for National Greenhouse Gas Inventories*, and its 2019
  Refinement.
- IPCC (2014). *Climate Change 2014: Mitigation of Climate Change*, Working Group III, Annex III
  (technology-specific cost and performance parameters, life-cycle emissions).
- IPCC (2021). *Climate Change 2021: The Physical Science Basis*, Working Group I, chapter 7
  (global warming potentials).
- UNECE (2021). *Life Cycle Assessment of Electricity Generation Options*. Geneva (terms to be
  checked before values are used).
- Ember, electricity data (yearly and monthly generation by source), CC BY 4.0.
- Climate TRACE, emissions inventory (oil and gas production and transport), CC BY 4.0.
- US Energy Information Administration, natural gas production, trade and consumption data.
- UK Department for Energy Security and Net Zero, Greenhouse gas reporting: conversion factors
  2026, Open Government Licence v3.0.
- European Commission (2013). *Best Available Techniques (BAT) Reference Document for Iron and
  Steel Production*.
- US EPA (2022). *Tool for Reduction and Assessment of Chemicals and Other Environmental Impacts (TRACI)*, version 2.2.
- European Environment Agency (2023). *EMEP/EEA air pollutant emission inventory guidebook 2023*.
- European Commission (2021). Recommendation (EU) 2021/2279 on the use of the Environmental Footprint methods. OJ L 471.
- Macknick, J., Newmark, R., Heath, G., Hallett, K. C. (2011). *A Review of Operational Water Consumption and Withdrawal
  Factors for Electricity Generating Technologies*. NREL/TP-6A20-50900.
- US EPA, Federal LCA Commons Elementary Flow List (FEDEFL).
- European Commission, JRC, Environmental Footprint reference package 3.1.
