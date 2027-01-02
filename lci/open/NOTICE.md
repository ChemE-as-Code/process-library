# Third-party data in lci/open

`lorry.yaml`, `fuels-waste.yaml`, `coke.yaml`, `freight-sea.yaml`, `steel-feeds.yaml`, `chemicals-feeds-c2.yaml` (supply chains of butane, propane, petroleum coke and wood chips; landfill of char; anaerobic digestion), the bauxite shipping of `metals-minerals.yaml` the limestone diesel of `metals-minerals.yaml`, and `fuels-supply.yaml`, `water.yaml` (tap water), `heat.yaml` (the gas cubic metre and the district-heat loss) and the biogas upstream of `electricity.yaml` (#1811) use numbers from the UK Government GHG Conversion Factors for Company Reporting 2026
(Department for Energy Security and Net Zero and Department for Environment, Food and Rural Affairs):
https://www.gov.uk/government/publications/greenhouse-gas-reporting-conversion-factors-2026

Contains public sector information licensed under the Open Government Licence v3.0:
https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/

The values are facts recorded in our own form with the source row of the DESNZ file next to each
(`source:` and `data_quality.sources`); no table or file is copied. The Open Government Licence v3.0 is
compatible with CC BY 4.0 (The National Archives' statement; not re-read in this session, because the
licence page refused automated access), under which the rest of `lci/` is published.

## Nuss and Eckelman 2014

The platinum, rhodium, cobalt oxide, molybdenum trioxide and stainless steel activities of
`metals-minerals.yaml`, the palladium, iridium, silver, nickel, copper, lead, tin, antimony, vanadium, chromium, manganese, cobalt,
titanium and bismuth activities of `consumables-w7.yaml`, the tungsten, boron and lithium activities of
`feeds-w8c.yaml`, the ferroalloys of `steel-feeds.yaml` and the zinc of
`chemicals-feeds-w7.yaml` use single figures (Table S38 of the Supporting Information) of:

Nuss P, Eckelman MJ (2014), Life cycle assessment of metals: a scientific synthesis. PLOS ONE 9(7):
e101298. https://doi.org/10.1371/journal.pone.0101298, licensed under CC BY 4.0
(https://creativecommons.org/licenses/by/4.0/). Changes: the figures are carried as one flow of fossil
CO2 per kilogram, the oxides scaled by the metal's mass fraction; see each activity's `source`.

## EU Iron and Steel BREF 2013

`coke.yaml` uses single figures (coal per tonne of coke, firing energy, electricity, steam, coke, coke
oven gas, tar and benzole energy) from Table 5.2 and Figure 5.11 of: Remus R, Aguado Monsonet MA, Roudier
S, Delgado Sancho L (2013), Best Available Techniques (BAT) Reference Document for Iron and Steel
Production, Joint Research Centre, EUR 25521 EN, doi:10.2791/97469. The document states that it is
subject to free re-use under Commission Decision 2011/833/EU, except for third-party parts such as
tables and data, with acknowledgement of the source and without distortion of the meaning. The figures
are facts recorded in our own form with the table or figure cited next to each; no table or figure is
copied, and the allocation and the conversion to MJ are our own calculation. Because the re-use decision
excludes data, we rely on it for none of these numbers: each is used as a single cited fact (CLAUDE.md,
"Facts and numbers may be used, in our own form, with the source"), the basis on which the library uses
figures from any publication. `steel-feeds.yaml` also
uses two single figure ranges of the same document (Table 4.1, electricity of pellet plants, and Section
4.2.2.4, specific energy of pellet plants), of which it takes the midpoints, and `metals-minerals.yaml`
cites its Table 8.1 for scale only.

## Jackson and Brodal 2019

The liquefaction electricity of `chemicals-tier0.yaml` (carbon-dioxide-liquid-capture-liquefaction) is one
figure (Table 4: 88.7 kWh per tonne at 15 bara and 25 degC cooling) of:

Jackson S, Brodal E (2019), Optimization of the CO2 Liquefaction Process-Performance Study with Varying
Ambient Temperature. Applied Sciences 9(20): 4467. https://doi.org/10.3390/app9204467, licensed under
CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: converted to kWh per kg.

## US EIA heat rate

The oil-fired generation efficiency of `electricity.yaml` uses one figure (petroleum, 2024, 11,200 Btu per
kWh) of US Energy Information Administration, Electric Power Annual, Table 8.1
(https://www.eia.gov/electricity/annual/html/epa_08_01.html), public domain. Changes: converted to an
efficiency and to the net calorific basis.

The gas-turbine and gas-engine efficiencies of `electricity.yaml` (#1811) use two figures (natural gas, 2024:
gas turbine 10,999 and internal combustion 8,924 Btu per kWh) of US EIA, Electric Power Annual, Table 8.2
(https://www.eia.gov/electricity/annual/html/epa_08_02.html), public domain. Changes as above.

## Desalination (#1811)

`water.yaml` uses one range of each of:

- Schunke AJ, Hernandez Herrera GA, Padhye L, Berry T-A (2020), Energy Recovery in SWRO Desalination:
  Current Status and New Possibilities. Frontiers in Sustainable Cities 2:9.
  https://doi.org/10.3389/frsc.2020.00009, licensed under CC BY 4.0. Changes: the middle of the range of
  seawater reverse osmosis (3.5 to 4.5 kWh per m3) is taken.
- Thabit Q, Nassour A, Nelles M (2022), Water Desalination Using the Once-through Multi-Stage Flash Concept:
  Design and Modeling. Materials 15(17): 6131. https://doi.org/10.3390/ma15176131, licensed under CC BY 4.0.
  Changes: the middles of the thermal (80 to 120 kWh) and electrical (1.5 to 4 kWh) energy per m3 are taken,
  the heat converted to MJ.

## Lian et al. 2025

The bauxite activity of `metals-minerals.yaml` uses two single figures (Table 2: diesel 1.86 kg and
electricity 6.38 kWh per tonne of bauxite mined, global average) of:

Lian X, Gao H, Shen L, Yu Y, Wang Y, Peng Z (2025), Life Cycle Assessment of Primary Aluminum Production.
Processes 13(2): 419. https://doi.org/10.3390/pr13020419, licensed under CC BY 4.0
(https://creativecommons.org/licenses/by/4.0/). Changes: the figures are per kg, diesel burned as fossil CO2
with its supply chain added; see the activity's `source`.

## Natural gas per country

`natural-gas-country.yaml` (generated by `scripts/open_gas.py`) uses values of:

- Climate TRACE (2026), country emissions of the subsectors oil-and-gas-production and
  oil-and-gas-transport, CO2 and CH4 for 2024, https://climatetrace.org, licensed under CC BY 4.0
  (https://creativecommons.org/licenses/by/4.0/; terms read at https://climatetrace.org/terms).
  Changes: the combined oil and gas emissions are allocated to gas by energy content and divided by
  the dry gas volume, then combined with the supply mix of each country.
- US Energy Information Administration, International Energy Data (INTL), dry natural gas production,
  consumption, imports and exports, crude oil production and petroleum consumption, 2024 (public
  domain, https://www.eia.gov/opendata/bulk/INTL.zip).
- Eurostat, Imports of natural gas by partner country (nrg_ti_gas), 2024, CC BY 4.0 reuse policy,
  https://ec.europa.eu/eurostat/databrowser/view/nrg_ti_gas/default/table, accessed 2026-12-13.
  Changes: shares of the partner values of the EU members listed, combined with Climate TRACE and EIA.

## Electricity per country

`electricity.yaml` (generated by `scripts/open_electricity.py` from `sources/electricity-factors.yaml`)
uses values of:

- Ember, Yearly Electricity Data, generation by source per country, 2024 and 2025,
  https://ember-energy.org/data/yearly-electricity-data/, licensed under CC BY 4.0
  (https://creativecommons.org/licenses/by/4.0/; terms at https://ember-energy.org/creative-commons).
  Data from Ember. Changes: generation shares computed from the gross generation and combined with
  per-technology factors; no Ember logo or chart is used.
- Eurostat, Complete energy balances (nrg_bal_c), electricity distribution losses and final energy
  consumption, 2024, CC BY 4.0 reuse policy,
  https://ec.europa.eu/eurostat/databrowser/view/nrg_bal_c/default/table. Changes: a loss fraction per
  country, computed from the two series.
- US Energy Information Administration, International Energy Data (INTL), electricity distribution losses
  and net consumption, 2024 (public domain, https://www.eia.gov/international/data/world), for the
  countries outside Eurostat. Changes: a loss fraction per country.
- Single default emission factors of the IPCC 2006 Guidelines for National Greenhouse Gas Inventories
  (Vol 2, Ch 2, Tables 2.2 and 2.3; Table 2.3 also for the N2O of the biogas proxies of `lci/mappings.yaml`, Wave 8B) and single efficiency and life cycle median values of IPCC AR5 WGIII Annex III
  (Tables A.III.1 and A.III.2), each a cited fact with its table named in the file; no table is copied.
  The IPCC's reuse terms could not be read automatically (#1758). `electricity-renewable.yaml` uses
  one of these values, the onshore wind life cycle median of Table A.III.2, on the same terms.

## German electricity and gas furnace heat (#3162)

`electricity.yaml` (Germany; `scripts/open_electricity_balance.py`) and `heat-natural-gas-furnace` of
`fuels-waste.yaml` use values of:

- Eurostat, Complete energy balances (nrg_bal_c) and Electricity and derived heat production by type of
  fuel (nrg_bal_peh), Germany, 2024, CC BY 4.0
  (https://ec.europa.eu/eurostat/help/copyright-notice, read 2027-01-02), accessed 2027-01-02. Changes:
  an extract (`sources/electricity-balance-2024.csv`); fuel allocated between electricity and heat by
  exergy and divided by the net supply. Eurostat is not responsible for these results.
- Single values of consolidated EU legal texts, © European Union, CC BY 4.0
  (https://eur-lex.europa.eu/content/legal-notice/legal-notice.html, read 2027-01-02): Implementing
  Regulation (EU) 2018/2066, Annex VI, Table 1 (CO2 factors and net calorific values); Directive (EU)
  2018/2001, Annex VI (Carnot efficiency of heat, biogas from maize); Delegated Regulation (EU)
  2015/2402, Annex II (efficiency of direct heat from natural gas). Changes: converted to the
  activities' units.
- US EPA, 40 CFR Part 98, Table C-2 (CH4 and N2O factors), and US Department of Energy, Quadrennial
  Technology Review 2015, 6.I Process Heating (one figure, a cross-check): public domain.

## Poore and Nemecek 2018

The sucrose activity of `chemicals-feeds-w7.yaml` uses one figure (global mean of cane sugar, 3.2 kg CO2-eq per
kg) of: Poore J, Nemecek T (2018), Reducing food's environmental impacts through producers and consumers, Science
360(6392): 987-992, doi:10.1126/science.aaq0216, as reproduced by Our World in Data
(https://ourworldindata.org/grapher/ghg-per-kg-poore, retrieved 2026-12-13). A cited single fact in our own form;
no table or figure is copied. Used under the library's rule for single cited facts (CLAUDE.md, "Facts and numbers may be
used, in our own form, with the source"); unlike Nuss and Eckelman, not a source the maintainer has decided on separately.

## Soybean oil (refined)

The activity `soybean-oil-refined` of `soybean-oil.yaml` (#1804) uses single figures, each a cited fact in our own
form with no table copied, of: Cerri CEP et al. (2017), Assessing the greenhouse gas emissions of Brazilian soybean
biodiesel production, PLoS One 12(5): e0176948, doi:10.1371/journal.pone.0176948 (CC BY; 316 g CO2e per kg of
soybean, farm, Mato Grosso, land-use change excluded; credited to the authors); Edwards R et al. (2019), Definition of
input data to assess GHG default emissions from biofuels in EU legislation, version 1d, JRC115952, EUR 28349 EN
(reuse under Commission Decision 2011/833/EU with source acknowledged; oil yield, hexane, crude oil per refined oil
and refining chemicals of the soybean pathway, FEDIOL data, Tables 178-190); Wang M et al. (2025), Life Cycle Analysis
of Greenhouse Gas Emissions of Clean Fuels with the R&D GREET 2024 Model, Argonne National Laboratory, ANL/ESIA-24/21
(crushing energy per lb of oil, Table 15, and refining energy per lb of refined oil, Table 26, with their energy
carrier shares; fetched 2027-01-01 from https://publications.anl.gov/anlpubs/2025/02/193611.pdf under the library's
own User-Agent; a report of a US Department of Energy laboratory, free online, which names no reuse licence, so it is
used under the rule for single cited facts; the GREET model itself was not downloaded, and the NOPA survey behind the
figures was not read: its address, given in the report, returned 404); Pradhan A et al. (2009), Energy Life-Cycle Assessment of Soybean
Biodiesel, USDA Agricultural Economic Report 845 (US Government, public domain; oil yield and the 20.6 % mass
allocation). The land-use change sensitivity in the activity's note cites CARB (2009), Detailed California-Modified
GREET Pathway for Conversion of Midwest Soybeans to Biodiesel, and Alcock TD et al. (2022), Sci. Total Environ. 829:
154539 (CC BY 4.0), as single published figures; neither is a number of the activity.

## US EPA AP-42

The particle size splits of `lci/mappings.yaml` `biosphere:` (the `dust.*` entries, block "Wave 8A",
ADR 0055) and the PM2.5 overrides of ethylene-1, power-generation-1 and refinery-distillation-1 use single
figures (cumulative mass percentages at 2.5, 6 and 10 um, collection efficiencies by size range, and the
statement that particulate matter of gas firing is below 1 um) of US Environmental Protection Agency,
AP-42, Compilation of Air Pollutant Emission Factors, 5th ed., Vol. I: sections 1.4, 3.1, 8.2, 8.3, 10.2,
11.17, 12.1, 12.4, 12.5 and 13.5 (flare destruction, in the biogas proxies of Wave 8B), and Appendices B.1 and B.2 (https://gaftp.epa.gov/ap42/). A work of the US
Government, in the public domain in the United States. Changes: the distributions are carried through the
control device by Appendix B.2's method and normalised to the three biosphere3 size classes; each entry's
`source` names the table and gives the arithmetic. No table is copied.

## Steam markets and boilers (#1750, ADR 0058)

`steam.yaml` and `steam-boilers.yaml` (generated by `scripts/open_steam.py`) use:

- Eurostat, Complete energy balances (`nrg_bal_c`), final energy consumption of the chemical and
  petrochemical industry and of industry, energy use, 2024, terajoule, by product, accessed 2026-12-13
  (https://ec.europa.eu/eurostat/databrowser/view/nrg_bal_c/default/table). Eurostat's reuse policy allows
  reuse with the source stated and changes noted. Changes: fuel shares computed from the values; the
  values are committed in `lci/open/sources/steam-eurostat-2024.csv`.
- US EIA, [2022 Manufacturing Energy Consumption Survey](https://www.eia.gov/consumption/manufacturing/data/2022/),
  Tables 3.2 and 3.5, public domain US government work. We grouped regional chemical industry
  fuels and calculated heat shares for install locations `US-NORTHEAST`, `US-MIDWEST`, `US-SOUTH`
  and `US-WEST`. The national `US` market retains its 2018 basis.
- US EIA, Manufacturing Energy Consumption Survey 2018, Tables 3.2 and 3.5 (chemicals, NAICS 325), and US EIA,
  International Energy Outlook 2023, Reference case, Tables F1 and F4 to F21 (industrial sector delivered
  energy, 2022): works of the US Government, public domain, attribution requested. Changes: shares.
- Commission Delegated Regulation (EU) 2015/2402, Annex II, reference efficiencies of separate heat
  production (steam, from 2016), single values, reuse under Commission Decision 2011/833/EU with
  acknowledgement.
- IPCC 2006 Guidelines, Vol 2 Ch 2 Table 2.3 (emission factors) and Ch 1 Table 1.2 (net calorific values),
  single figures with the table cited, as for `electricity.yaml`; not re-read against the PDF.
- DESNZ and DEFRA, UK Government GHG Conversion Factors 2026, well-to-tank of fuel oil (id 11_101_1013_15_1),
  Open Government Licence v3.0, as for the other DESNZ figures above.

## Metals, ferro-alloys and steel (batch 5 of #1811)

`metals-alloys.yaml`, `ferroalloys.yaml` and `steel-routes.yaml` (#1811) use single figures, each a cited fact in our
own form with the table named and no table copied, of:

- Nuss P, Eckelman MJ (2014), PLOS ONE 9(7): e101298, doi:10.1371/journal.pone.0101298, CC BY 4.0 (credited to the
  authors, see the section above): further rows of Table S38 of the Supporting Information (gold, niobium, tantalum,
  and the other elements of `metals-alloys.yaml`, ferronickel), carried as one flow of fossil CO2 per kilogram.
- worldsteel (2023), Sustainability Indicators 2023 report, p. 3: CO2 emissions intensity and energy intensity by route
  and the route shares of 2022, as single facts for the route shares and as benchmarks.
- European Commission (2001), Reference Document on Best Available Techniques in the Ferrous Metals Processing
  Industry, Part A Chapter 3 and Part B Chapter 3: midpoints of single ranges (Tables A.3-2, A.3-4, A.3-12, A.3-17,
  A.3-21, B.3-1), reuse under Commission Decision 2011/833/EU with source acknowledged.
- Remus R et al. (2013), Iron and Steel BREF, as read for iron-steel-1: sinter, blast furnace and arc furnace
  figures (see the section above for the reuse terms).
- IPCC 2006 Guidelines, Vol 2 Tables 1.2 and 1.3 (net calorific value and carbon content of coke and coal) and Vol 3
  Ch 4 Tables 4.1 and 4.5 (benchmarks): recalled, not re-read, because the IPCC site refused the download.
## EU BREFs for large volume inorganic chemicals and for cement, lime and magnesium oxide (batch 4 of #1811)

`inorganics-gases-fertilisers.yaml` uses single figures (raw material and energy consumption per tonne of
product, with the table or section cited in each row) from:

- European Commission (2007), Reference Document on Best Available Techniques for the Manufacture of Large
  Volume Inorganic Chemicals - Ammonia, Acids and Fertilisers (LVIC-AAF), Joint Research Centre, IPPC Bureau
  (Tables 7.3, 8.12, 10.3 and 10.4).
- European Commission (2007), Reference Document on Best Available Techniques for the Manufacture of Large
  Volume Inorganic Chemicals - Solids and Others industry (LVIC-S), Joint Research Centre, IPPC Bureau
  (Tables 2.1, 5.10, 5.11, 6.6 to 6.8, 7.18, 7.34, 7.43, 7.55, 7.83, 7.85, 7.95 and Section 7.2.3.4).
- Schorcht F., Kourti I., Scalet B.M., Roudier S., Delgado Sancho L. (2013), Best Available Techniques (BAT)
  Reference Document for the Production of Cement, Lime and Magnesium Oxide, EUR 26129 EN, doi:10.2788/12850
  (the energy demand and the Table 3.5 stoichiometry of magnesia).

The documents state free re-use under Commission Decision 2011/833/EU with acknowledgement, except for
third-party data. As for the Iron and Steel BREF above, each number is used as a single cited fact in our own
form, none of the tables is copied, and the sums, mid-points and the conversion to kWh are our own calculation.
The US Geological Survey Mineral Commodity Summaries 2025 (public domain) are named as context of the mined
minerals; no figure is taken from them.

## EU BREF documents for cement, lime, glass and ceramics

`cement-concrete.yaml`, `glass.yaml` and `building-products.yaml` (#1811 batch 6) use single figures and ranges
(and their midpoints) from three Best Available Techniques Reference Documents of the Joint Research Centre: the
Glass BREF (Scalet et al. 2013, doi:10.2791/70161: Table 4.43 and Section 3.2.3), the Ceramics BREF (Schorcht et
al. 2007: Tables 1.2 and 1.3) and the Cement, Lime and Magnesium Oxide BREF (Schorcht et al. 2013,
doi:10.2791/94724: Table 1.3, Table 2.23 and the electricity range of Section 1.4). The documents state that they
are subject to free re-use under Commission Decision 2011/833/EU, except for third-party parts such as tables and
data, with acknowledgement of the source and without distortion of the meaning. As with the Iron and Steel BREF
above, each number is used as a single cited fact in our own form with its table cited next to it; no table is
copied, and the choice of a midpoint, the splits of fuel and electricity and every ASSUMED value are our own.

`wood-products.yaml`, `pulp-paper.yaml` and `fibres-textiles.yaml` (#1811 batch 9) use single figures and midpoints from three JRC Best Available Techniques Reference Documents: Pulp, Paper and Board (Suhr et al. 2015: Tables 2.9, 5.17, 6.1, 6.25), Wood-based Panels (Brinkmann et al. 2016: Tables 1.1, 3.1, 3.2) and the Textiles Industry (2003: sections 3.3.2.3 and 3.3.3.1), free to re-use under Commission Decision 2011/833/EU except third-party parts; each number is a cited fact in our own form, no table is copied. The diesel use of forest machines (1.7 L per m3) is one figure of a Skogforsk survey (2006), recorded as a fact and not re-read in the original report.

## US EPA GHG Emission Factors Hub and Europe's Rail JU (batch 2)

`transport.yaml` and `waste-screening.yaml` use single factors from the US EPA, Emission Factors for Greenhouse Gas
Inventories (GHG Emission Factors Hub, 15 January 2025: Table 8 rail and waterborne freight, Table 9 WARM waste factors),
a work of the US Government (public domain), and two single figures (electric and diesel rail traction, Table 1) from
Europe's Rail Joint Undertaking, Net-Zero Logistics: The Contribution of Rail Transport, Final Report (EY and Blue Arches,
June 2025), which states no licence; they are used as cited facts in our own form, no table copied. The DESNZ 2026 figures
are used under the Open Government Licence v3.0 as in the other open files.

For #3170, `waste-screening.yaml` converts the Hub’s Table 9 recycling factors for mixed metals and
electronics to a kilogram basis. The landfill scenario uses US EPA, [WARM v16 Management Practices](https://www.epa.gov/system/files/documents/2024-01/warm_management_practices_v16_dec.pdf),
Exhibits 6-17 and 6-18, and [Background](https://www.epa.gov/system/files/documents/2023-12/warm-background_v16_dec.pdf)
(December 2023). We remove the storage credit and recover methane mass from the scenario total.
EPA-produced data are public domain under the [agency’s data terms](https://pasteur.epa.gov/license/sciencehub-license.html),
checked 2027-01-02. No third-party tables are reproduced.

## EU Polymers BREF and the US DOE bandwidth study for plastics

`polymers.yaml` and `plastics-conversion.yaml` (#1811 batch 7) use single figures and their midpoints from the Joint
Research Centre's Best Available Techniques Reference Document for the Production of Polymers (Delgado Sancho et
al. 2007, adopted August 2007: Tables 3.10 and 3.11 for the EVA and HDPE plants, Tables 4.10, 4.12 and 4.14 for the
GPPS, HIPS and EPS plants, Table 6.6 for the unsaturated polyester plants and Table 7.3 for the ESBR plants), under
the same terms as the BREF documents above: free re-use under Commission Decision 2011/833/EU, except for
third-party parts, with acknowledgement; each number is a single cited fact in our own form with its table cited,
no table is copied, and every split, recipe and ASSUMED value is our own.

The conversion energies of the plastics-conversion activities are single figures of Table 3-2 of the U.S. Department
of Energy, Advanced Manufacturing Office, "Bandwidth Study on Energy Use and Potential Energy Saving Opportunities in
U.S. Plastics and Rubber Manufacturing" (DOE/EE-1573, 2017): a work of the US Government, public domain, attribution
requested. Changes: converted from Btu per lb of resin to kWh per kg and split into electricity and gas heat by our
own ASSUMED shares. The Plastics Europe eco-profiles and any other licensed result are not used as a value.

## Caesium from pollucite: two expired US patents (#1782)

The caesium of the `caesium-tungstate-catalyst` proxy (`lci/mappings.yaml`, `proxies:`; not an activity of
`lci/open`) is estimated from pollucite ore with single facts from two patents of Carus Corporation:

- US 4,447,406 A, Mein PG, "Process for recovering cesium from cesium ore", filed 1983, granted 1984:
  https://patents.google.com/patent/US4447406A/en
  (used: the caesium content and fineness of the ore, the acid and its amount per ore, the mass of the liquor).
- US 4,938,934 A, Pillai GC, Pisarcyzk KS, "Recovery of cesium chloride from pollucite ore", filed 1989, granted 1990:
  https://patents.google.com/patent/US4938934A/en
  (used: the caesium recovery, the residue left per liquor, the range of the extraction water).

Rights: Google Patents shows both as "Expired - Lifetime" (read 2026-12-27; Google's status, not a legal opinion), so
the patent rights in the methods have ended. The documents state no open licence for their text and drawings, and none
is assumed: only facts are used, each cited in our own words next to the amount it enters, and no passage, table or
drawing is copied.

The inventory is not in either patent. The ore, acid, electricity and heat per kg of catalyst are our own independently
calculated estimates from those facts, atomic weights and values marked ASSUMED (the mining proxy, the milling energy,
the acid density, the evaporation without heat recovery); the calculation stands in the `source:` of each input. The
caesium iodide result of Khalifa et al. 2020 (all rights reserved) is cited there as a check of scale only and enters
no amount.

## Crops per country (#1815)

`crops.yaml` (generated by `scripts/open_crops.py` from `sources/crops-factors.yaml` and
`sources/crops-2018-extract.csv`) uses:

- FAO. 2026. FAOSTAT: Crops and livestock products; Emissions from Crops; Fertilizers by Product; Fertilizers by
  Nutrient. Accessed on 31 December 2026. https://www.fao.org/faostat/en/#data Licence: CC-BY-4.0. The Statistical
  Database Terms of Use (https://www.fao.org/contact-us/terms/db-terms-of-use/en/, read 2026-12-31) add that FAO does
  not endorse any use, and that data of third parties keep their own terms: only rows of FAO's own Tier 1 estimates
  are taken from the emissions data, none reported to the UNFCCC. Changes: the rows used are committed as an extract,
  averaged, and divided by production, area or nitrogen.
- Ludemann CI, Gruere A, Heffer P, Dobermann A (2022), Global data on fertilizer use by crop and by country,
  doi:10.5061/dryad.2rbnzs7qh, read from the Zenodo copy (record 6547091), CC0 1.0. Changes: the average rates of
  report 9 for the crops and countries used.
- Single figures, with credit: Menegat et al. 2022 (doi:10.1038/s41598-022-18773-w), Paris et al. 2022
  (doi:10.1016/j.rser.2022.112098), Pereira et al. 2025 (doi:10.3390/su17188482), Nguyen-Van-Hung et al. 2019
  (doi:10.1038/s41598-019-53072-x) and Singh et al. 2023 (doi:10.7717/peerj.14815), all CC BY 4.0
  (https://creativecommons.org/licenses/by/4.0/); Mekonnen and Hoekstra 2011 (doi:10.5194/hess-15-1577-2011, CC
  Attribution 3.0) and Argonne National Laboratory 2025 (ANL/ESIA-24/23), as cited facts. Changes: converted to kg of
  diesel, MJ or kWh per kg of crop. No table is copied.
- DESNZ and DEFRA 2026 for diesel, under the Open Government Licence v3.0 as above.

Land-use change of the crops (#1816, ADR 0075), from `sources/crops-land-use-extract.csv`:

- FAO. 2026. FAOSTAT: Land Use; Crops and livestock products (area harvested). Accessed on 1 January 2027.
  https://www.fao.org/faostat/en/#data Licence: CC-BY-4.0, terms as above. Changes: the rows used are committed as an extract,
  two sums over all crops of a country are computed, and means, differences and ratios are taken.
- Bernoux M et al. (2016), EX-ACT Technical Guidelines, Version 7, FAO (all rights reserved): single IPCC 2006 Tier 1 defaults
  (reference soil carbon, stock change factors, biomass carbon) as cited facts. No table is copied.

## Input-output estimates (#1812)

`input-output-useeio.yaml` (generated by `scripts/open_input_output.py` from `sources/input-output-crosswalk.yaml`) uses:

- Ingwersen W. (2024), Supply Chain Greenhouse Gas Emission Factors v1.3 by NAICS-6, US EPA Office of Research and
  Development, computed with USEEIO v2.2.22-GHG, https://doi.org/10.23719/1531143. A work of the US EPA, public domain
  (EPA data licence, https://pasteur.epa.gov/license/sciencehub-license.html, read 2026-12-31). Changes: the factors
  of the sectors used, without margins, are multiplied by our price; the fluorinated gases are carried as CO2e.
- US Census Bureau, U.S. Imports of Merchandise, December 2022 (IMDB2212),
  https://www.census.gov/trade/downloads/2022/Merch/im_m/IMDB2212.ZIP. A work of the US Government, public domain.
  Changes: the year's CIF value, calculated duty and mass are summed over the lines named and divided to a unit value.

Neither agency endorses the result. No table is copied; the assignment of products to sectors is our own.

## Energy, water and particulate matter (#1813)

The flows that `scripts/open_categories.py` adds to the files of `lci/open/` use single figures as cited facts, in our own
form (`sources/category-factors.yaml` names the table of each). No table is copied:

- European Environment Agency, EMEP/EEA air pollutant emission inventory guidebook 2023 (default emission factors).
- US Energy Information Administration, [Thermoelectric cooling water data](https://www.eia.gov/electricity/data/water/) 2024 and
  [form EIA-923](https://www.eia.gov/electricity/data/eia923/) 2024 (final release). US government publications, in the
  [public domain](https://www.eia.gov/about/copyrights_reuse.php) (read 2027-01-02). Changes: volumes and net generation are
  summed per plant (`sources/cooling-water-2024.csv`), and the medians of the plants with cooling towers are used.
- United Nations Statistics Division, 2016 Energy Balances (efficiencies of the primary energy convention).
- IPCC 2006 Guidelines, Volume 2, Chapter 1, Tables 1.2 and 1.4 (net calorific values, CO2 per GJ).
- US EPA, Federal LCA Commons Elementary Flow List v1.4.0, MIT License (energy per kg of uranium ore and of biomass; `lci/flows/NOTICE.md`).

### Trace emissions (#1817)

European Environment Agency, [EMEP/EEA air pollutant emission inventory guidebook 2023](https://www.eea.europa.eu/en/analysis/publications/emep-eea-guidebook-2023),
chapters 1.A.1, 1.B.1.b, 2.C.1, 2.C.5 and 5.C.1.a. Individual cited facts in our
screening model, converted to mg/GJ or mg/kg in category-factors.yaml.
