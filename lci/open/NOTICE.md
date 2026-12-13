# Third-party data in lci/open

`lorry.yaml`, `fuels-waste.yaml`, `coke.yaml`, `freight-sea.yaml`, the bauxite shipping of `metals-minerals.yaml` and the limestone diesel of `metals-minerals.yaml` use numbers from the UK Government GHG Conversion Factors for Company Reporting 2026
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
`metals-minerals.yaml` use single figures (Table S38 of the Supporting Information) of:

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
copied, and the allocation and the conversion to MJ are our own calculation.

## Lian et al. 2025

The bauxite activity of `metals-minerals.yaml` uses two single figures (Table 2: diesel 1.86 kg and
electricity 6.38 kWh per tonne of bauxite mined, global average) of:

Lian X, Gao H, Shen L, Yu Y, Wang Y, Peng Z (2025), Life Cycle Assessment of Primary Aluminum Production.
Processes 13(2): 419. https://doi.org/10.3390/pr13020419, licensed under CC BY 4.0
(https://creativecommons.org/licenses/by/4.0/). Changes: the figures are per kg, diesel burned as fossil CO2
with its supply chain added; see the activity's `source`.
