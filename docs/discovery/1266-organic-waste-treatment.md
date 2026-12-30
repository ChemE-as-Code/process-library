# Organic waste treatment — separately collected biowaste

**Reference service (ASSUMED scope)** — treat 1 t (1,000 kg) of wet household food scraps and garden waste received at the plant gate, including contaminants. This is a waste-treatment service. Compost yield does not define the functional unit.

| Route | Industrial evidence | Library decision |
| --- | --- | --- |
| Aerobic composting | Calgary's aerated tunnels have a design basis of 100,000 t/year for source-separated organics [A]. Biosolids capacity is separate. | Select the household fraction only. This adds an aerobic route and keeps sludge and digestate out of the feed. |
| Anaerobic digestion | Toronto reports 75,000 t/year design capacity at Disco Road for Green Bin organics [B]. | Defer. The concept in `processes/biogas-1` [C] already co-digests cattle slurry with hygienised catering waste, grease trap waste and biowaste, then uses membranes to upgrade biogas to grid-quality biomethane. Its mixed feed differs from this service. |

These capacities establish industrial scale. Neither supplies a measured balance for the proposed boundary.

## Gate and outputs

Use Calgary's equipment sequence [A] as a starting point. The proposed boundary (ASSUMED) includes receipt and weighing, contaminant removal, shredding, mixing with coarse structure material, active forced-air tunnel composting, curing and final screening. Return suitable oversize to mixing. Include exhaust collection and biofiltration, fugitive releases, leachate collection, recirculation and on-site treatment up to discharge. Exclude collection and inbound transport, reject disposal, land application and fertiliser substitution.

The output is screened, cured compost. Report moisture on a wet basis (OPEN) and verify stability by respiration testing and maturity by germination testing (proposed checks, methods, thresholds and results OPEN). No grade or saleability is established. Record plastic, glass and metal in the incoming sort and finished compost (ASSUMED targets, concentrations and removal efficiencies OPEN).

## Partial balance per service

Adopt the IPCC generic moisture of 60% wet and nitrogen of 2% of dry matter [D] as **ASSUMED** proxies pending sampling. Volatile solids as a fraction of dry matter are OPEN. Total carbon is **ASSUMED** at 40% of dry matter for arithmetic only. The degradable organic carbon in [D] cannot establish total carbon.

Calculated feed water = 1,000 × 0.60 = 600 kg. Dry matter (DM) = 1,000 − 600 = 400 kg by construction. Carbon = 400 × 0.40 = 160 kg and nitrogen = 400 × 0.02 = 8 kg.

Apply [D] once to gross wet receipts (ASSUMED applicability before sorting). Wet-waste defaults of 4 g CH₄/kg and 0.24 g N₂O/kg give *calculated* emissions of 4 and 0.24 kg respectively by multiplying by 1,000 kg and dividing by 1,000 g/kg. Using ASSUMED rounded atomic masses C 12, H 1, N 14 and O 16, methane carries 4 × 12/16 = 3 kg C and nitrous oxide carries 0.24 × 28/44 ≈ 0.152727 kg N.

All columns are kg per functional unit. A dash means the species contains none of that component or the solids measure does not apply. OPEN terms are unquantified. Only numeric external lines enter the subtotal.

| Stream | Total | Water | DM | C | N |
| --- | ---: | ---: | ---: | ---: | ---: |
| In — wet feed | 1000 | 600 | 400 | 160 | 8 |
| In — fresh structure material | OPEN | OPEN | OPEN | OPEN | OPEN |
| In — make-up water | OPEN | OPEN | — | — | — |
| In — net oxygen uptake | OPEN | — | — | — | — |
| Internal — screened structure return | OPEN | OPEN | OPEN | OPEN | OPEN |
| Out — compost | OPEN | OPEN | OPEN | OPEN | OPEN |
| Out — combined rejects | OPEN | OPEN | OPEN | OPEN | OPEN |
| Out — biogenic CO₂ | OPEN | — | — | OPEN | — |
| Out — CH₄ | 4 | — | — | 3 | — |
| Out — NH₃ | OPEN | — | — | — | OPEN |
| Out — N₂O | 0.24 | — | — | — | 0.152727 |
| Out — net evaporated water | OPEN | OPEN | — | — | — |
| Out — net leachate | OPEN | OPEN | OPEN | OPEN | OPEN |
| Calculated quantified outputs | 4.24 | 0 | 0 | 3 | 0.152727 |
| Calculated residual | 995.76 | 600 | 400 | 157 | 7.847273 |

Residuals in column order are 1000 − (4 + 0.24), 600 − 0, 400 − 0, 160 − 3 and 8 − 0.152727. Zeros denote empty quantified subtotals. These differences are neither bounds nor inferred yields. All final residuals remain OPEN.

At steady state (ASSUMED), the structure return cancels by construction between screen and mixer. No output is forced to close. For each column add missing inputs and subtract missing outputs from the residual. Include net reaction water formation in water and subtract DM destroyed in the solids balance (both OPEN, internal conversions only). Net air flows exclude unchanged carrier gas. Check other losses including volatile carbon and nitrogen gas before claiming elemental closure.

## Inventory decision and next step

Electricity (kWh), diesel (L) and fossil CO₂ from equipment (kg) per service are OPEN. Keep combustion in a separate utility inventory outside the material ledger above.

The open `biowaste-composting` activity [E] carries a single mixed-organics proxy of 0.1433 kg CO₂e/kg as fossil CO₂, or *calculated* 0.1433 × 1,000 = 143.3 kg CO₂e per tonne. It bundles transport, equipment and composting gases for climate screening. Its transport scope differs and the proxy cannot serve as physical fossil CO₂. Replace the whole factor with metered electricity and fuel, combustion emissions counted once, fresh inputs, measured stack and fugitive species, and wastewater flows. Keep biogenic CO₂ separate. Give no compost, soil carbon or avoided fertiliser credit under the [cut-off rule](../system-model.md) [F].

Can one operator separate household throughput from other feeds and track oversize stocks across curing? What fractions leave in rejects, wastewater and air? Obtain a matched operating campaign with weighbridge and stock records, feed and output assays, air flow and gas measurements, water and energy meters and compost test results. Reconcile all columns over that period before proposing an entry.

Hazards including bioaerosols, dust and fire are not assessed. Calculation maturity and review are not assessed.

## Source register

- A — [Maple Reinders, Calgary facility](https://www.maple.ca/projects/city-of-calgary-composting-facility/), project overview and functional areas. Household feed, design capacity and equipment. Copyright retained, facts only.
- B — [City of Toronto, Dufferin facility update](https://www.toronto.ca/legdocs/mmis/2025/ie/bgrd/backgroundfile-254070.pdf#page=3), pp. 3–4. Disco Road process and capacity. Municipal copyright, facts only.
- C — [Biogas plant README](https://github.com/ChemE-as-Code/process-library/blob/main/processes/biogas-1/README.md), introduction and The plant. Feed and upgrading scope. Repository design, CC BY 4.0.
- D — [IPCC Guidelines, Waste, Biological Treatment](https://archive.ipcc-nggip.iges.or.jp/public/2006gl/pdf/5_Volume5/V5_4_Ch4_Bio_Treat.pdf#page=6), Table 4.1 and assumptions, opening discussion of composting. Wet factors, feed proxies and carbon origin. IPCC copyright, individual facts only.
- E — [Open waste screening](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/waste-screening.yaml), activity `biowaste-composting`, amount and source annotation. Repository data, CC BY 4.0.
- F — [System model](../system-model.md), section 3. Waste cut-off convention. Repository documentation, rule summarised only.

Ullmann’s *Waste, 5. Biowaste Treatment* remains a bibliographic lead only. Edition, chapter DOI and sections are OPEN.
