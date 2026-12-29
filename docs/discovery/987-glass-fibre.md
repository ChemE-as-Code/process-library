# Glass fibre production from direct melt

Issue #987 · Coverage #174 · **Unreviewed. Calculation maturity is not assessed.**

Select **dry chopped E-glass strand for composite reinforcement**. Hoogezand sells this product family and PBL documents the steps through chopping (pp. 7, 11–12). Glass wool serves insulation markets and would need a different forming and collection model. A strand line preserves filament continuity until the cutter, making winding yield and retained size relevant to the buyer.

## Route evidence

| Decision | Demonstrated scale and remaining uncertainty |
| --- | --- |
| Direct draw or remelt | PBL pp. 6–7, 11 and 14 describe direct furnace-to-bushing operation at Hoogezand with about 95 kt/year melt capacity across two lines and estimated output of 75–80 kt/year. For separately formed marbles remelted at the draw station, operating scale and extra heat are OPEN. |
| Heat supply | The same plant used natural gas and oxygen at 47 and 48 kt/year nominal melt capacity. PBL p. 14 describes a planned 120 kt/year line with 25% electric boost. Actual boosted throughput is OPEN, as is comparable air–gas furnace scale. |
| Boron | PBL p. 10, Table 5 allows both boron-bearing and boron-free formulations. The split by chemistry and demonstrated tonnage of each are OPEN. The plant total cannot establish either recipe. |

Use direct oxy-fuel draw without boost and an ASSUMED boron-free batch to isolate the dolomite carbon balance. A borated case needs a boron feed assay, retention and partition between exhaust, captured solids and effluent. Deployment of the exact selected formulation remains unverified.

## Gate and product

Functional unit (ASSUMED) is 1,000 kg net dry strand at dispatch before packaging. Specify a 6 mm cut and 1% retained organic sizing solids by delivered mass (ASSUMED within PBL pp. 11–12 ranges), with zero free moisture as a dry reporting convention. Actual dispatch moisture, size chemistry, resin compatibility and acceptance limits are OPEN. Propose 75 kt/year saleable (ASSUMED), requiring 90 kt/year gross melt by the yield below, within the historical site capacity.

Include batch storage, weighing and mixing, continuous melting and refining, heated channels and forehearth, bushings, drawing and spray cooling, aqueous sizing, gathering and winding, oven drying and curing, unwinding, chopping and inspection. Include scrap segregation and return, exhaust cleaning and water treatment (PBL pp. 10–13). Import minerals, natural gas, oxygen, power, water, size and treatment agents. Exclude mining, lime burning, oxygen production, packaging, transport and composite moulding. Track stack gas, dryer vapour, rejected fibre, filter solids, sludge and water purge alongside product.

## Recomputable material balance

All quantities below are kg per functional unit. Recipe, splits and rounded formula masses are ASSUMED. Results are calculated. PBL pp. 10–14 support sand, clay, quicklime and dolomite, with dolomite the site carbonate. Represent clay by pure kaolinite and trace iron by a separate oxide equivalent.

- Product contains 990 glass and 10 dry size. Assume 17.5% gross glass loss at forming (midpoint of the combined forming and chopping range on p. 12), all before coating for this calculation. Melt = 990 / 0.825 = 1,200. Of 210 rejects return 84 clean and export 126. Fresh oxide demand = 1,116. Return is 84 / (1,206.6 + 84) = 6.51% of furnace charge, consistent with the approximate recycle fraction on p. 10.
- Charge 412.8 kaolinite as Al₂O₃·2SiO₂·2H₂O. Multiply 1.6 kmol by formula contributions 102, 120 and 36 kg/kmol to obtain 163.2 alumina, 192 silica and 57.6 water vapour.
- Charge 69 dolomite as CaMg(CO₃)₂. Multiply 0.375 kmol by 56, 40 and 88 kg/kmol to obtain 21 CaO, 15 MgO and **33 process CO₂**. Quicklime calcination belongs upstream.
- Add 432 silica sand, 286.8 CaO and 6 Fe₂O₃. Fresh glass thus contains 624 SiO₂, 163.2 Al₂O₃, 307.8 CaO, 15 MgO and 6 Fe₂O₃. Divide each by 1,116 for the product glass mass fractions (55.91%, 14.62%, 27.58%, 1.34%, 0.54% rounded). Assume uniform composition through scrap and return, no added alkali, boron or fluoride and zero net oxide volatilisation or dust loss pending measurements.
- At 10% bath solids (PBL p. 11), full pickup and solids retention require 10 / 0.10 = 100 suspension. Evaporate 90 water in drying. Assume no spray water carryover or organic loss.

Net inputs = 1,206.6 minerals + 100 suspension = **1,306.6**. Outputs = 1,000 strand + 126 rejects + 33 CO₂ + 57.6 bound water released + 90 dryer water = **1,306.6**. Residual is zero for batch and size. Combustion, cooling and treatment circuits remain OPEN. The simplified pickup omits bath disposal and sizing on chopped rejects.

## Energy and screening comparison

PBL Table 6 and pp. 13–14 (2019 publication, 2016–17 emissions basis) infer plant gas of 8.1–9.4 GJ/t product and estimate electricity at 2.7–3.1 GJ/t product (750–861 kWh/t using 3.6 MJ/kWh). Treat product as saleable for comparison. These are estimates across operations. Oxygen supply alone is estimated at 0.5–0.7 GJ electricity/t product (p. 14). Its inclusion in the plant estimate is OPEN, so avoid adding it again.

ASSUMED allocation applies PBL's approximate 80% melting energy share (p. 14) to gas. Furnace gas = 6.48–7.52 GJ/t saleable or **5.40–6.27 GJ/t melted** after division by 1.2. Drying and curing take 15–17% of gas (p. 12), calculated 1.22–1.60 GJ/t saleable. Plant electricity expressed per melt is 625–718 kWh/t. Direct electric boost is ASSUMED zero on both bases. Furnace auxiliary power is OPEN. Obtain separate meters for furnace, forehearth, bushings, finishing and oxygen before allocating electricity.

The library activity `glass-fibre-continuous` uses a melt denominator despite its sized product name. Scaling its inputs and carbonate release by the calculated melt requirement gives the following comparison.

| Quantity | Screening per tonne melted | Screening × 1.2 per tonne sold | Proposed case per tonne sold |
| --- | ---: | ---: | ---: |
| Furnace gas, GJ | 10.5 | 12.6 | 6.48–7.52 |
| Electricity, kWh | 800 | 960 | 750–861 plant estimate |
| Carbonate CO₂, kg | 186.308 | 223.57 | 33 |

Scaling alone leaves sizing, winding, drying and filament losses unresolved. The screen uses boric acid, limestone and soda ash and lacks an explicit alumina feed. Replace its residual sand estimate with assayed minerals, include upstream lime emissions, close scrap and size balances and separate furnace and finishing utilities. The gas difference combines a generic midpoint with an uncertain site allocation and cannot establish an efficiency gain.

Candidate upstream links are [quicklime](https://github.com/ChemE-as-Code/process-library/tree/main/processes/lime-1), [gas processing](https://github.com/ChemE-as-Code/process-library/tree/main/processes/natural-gas-processing-1) and [cryogenic oxygen](https://github.com/ChemE-as-Code/process-library/tree/main/processes/asu-1) for backup. PBL p. 14 identifies vacuum swing adsorption as primary oxygen supply. Confirm delivered specifications and source sand, dolomite, clay and sizing separately.

## Releases, hazards and priority

Use PBL pp. 12–14 to scope furnace dust, fluoride including HF, volatile boron and combustion NOx. Check impurities even for nominally boron- and fluorine-free feeds. Measure capture in filters and scrubber sludge, sizing organics in oven exhaust and wastewater, and fibre fines at chopping. Keep fuel CO₂ separate from carbonate release.

Hazard review priorities are respirable crystalline silica in batch handling (OSHA), caustic lime, oxygen enrichment and fuel leaks, hot glass contact with water, electrically heated equipment, winding entanglement, cutters and exposure to sizing mixtures. Confirm controls and supplier safety sheets before design.

**Retain P3.** Commercial draw is documented. Seek a matched grade specification, batch assay, line yield and utility records before promoting this candidate. Confirm the boosted line's operating status independently.

## Source register

- Krijgsman, R. & Marsidi, M. (2019), [Decarbonisation options for the Dutch glass fibre industry](https://www.pbl.nl/uploads/default/downloads/pbl-2019-decarbonisation-options-for-the-dutch-glass-fibre-industry_3721.pdf#page=5), PBL Netherlands Environmental Assessment Agency and ECN part of TNO, The Hague, publication 3721. Scale, route, composition envelope, waste and energy at pages cited above. Page 2 permits partial reproduction with attribution. Only facts and original calculations used here.
- [OSHA, Crystalline Silica Exposure in General Industry](https://obis.osha.gov/dte/library/silicosis/si_gi.pdf), p. 1, silica inhalation hazard. US federal government work, factual reference only.
- Library `lci/open/glass.yaml`, `glass-fibre-continuous` inputs, emissions and notes, screening comparison. Library process directories linked above identify potential suppliers. Repository data under CC BY 4.0. No commercial inventory or encyclopedia values used.
