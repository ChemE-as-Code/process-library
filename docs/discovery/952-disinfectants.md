# Disinfectants — C12 benzalkonium chloride

**Unreviewed discovery brief for [#952](https://github.com/ChemE-as-Code/process-library/issues/952) under [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** No process ID is reserved. Calculation maturity and review are **not assessed**.

## Answer

Keep at **P3**. US manufacturers report kilotonne-scale annual output of mixed-chain benzalkonium chloride (3). For single-chain C12, the selected batch yielded 145.88 kg of dried crystals (1). The library lacks both this active and its tertiary amine feed. No existing consumer was found, so a new entry would add product coverage without closing a current feed gap. Commercial deployment of the specific route remains OPEN.

## Boundary and product

Count **1 t of active** as benzyldodecyldimethylammonium chloride (CAS 139-07-1) in dried crystals at the dryer outlet. TCI sells this single homologue as B2171 with purity above 98% (2). B2171, formerly labelled a hydrate, specifies 8.0–11.0% water (2). It confirms reagent availability but cannot benchmark the dried crystals at 0.9% moisture (1). Compliance with the supplier's tests and approval for any disinfectant use are OPEN.

Start with purchased N,N-dimethyldodecylamine, benzyl chloride and acetone. Include batch reaction in acetone, cooling crystallisation, filtration and drying (1, example 1). Track filtrate and dryer vapour at the boundary before any solvent recovery. Exclude upstream synthesis, packaging and downstream dilution. A mixed-chain concentrate or formulated surface cleaner would need its own specification and balance.

## Routes and demonstrated scale

### US commercial production

EPA’s 2024 Chemical Data Reporting (CDR) national volumes include imports (3). The bands below cover benzylalkyldimethylammonium chlorides in **million lb/year**, with the upper limit excluded. The CSV lists years newest first.

| Alkyl range and CAS | 2020 | 2021 | 2022 | 2023 |
| --- | ---: | ---: | ---: | ---: |
| C12–16 (68424-85-1) | 10–<25 | 10–<25 | 25–<40 | 10–<25 |
| C12–18 (68391-01-5) | 2.5–<4 | 2.5–<4 | 2.5–<4 | 1–<5 |

At 0.45359237 kt per million lb, the C12–16 bands correspond to about 4.5–11.3 kt/a and 11.3–18.1 kt/a respectively (*calculated*).

For C12–16, EPA identifies domestic manufacture at Lewis Chemical in Rome, GA (5,027,791 lb), Starchem in Wellford, SC (1,925,573 lb) and Arxada in Mapleton, IL (1,090,197 lb) in 2023 (3). Pilot Chemical and Nalco/Ecolab report imports. Clariant’s Charlotte record lacks a 2023 activity and Stepan’s site details are confidential. These records establish neither plant nameplate capacity nor the route or single-homologue share of output.

### Batch evidence and grade selection

| Batch route | Reported demonstration | Implication |
| --- | --- | --- |
| Benzyl chloride plus C12 tertiary amine in acetone (1, example 1) | 1,000 L vessel, 145.88 kg dried solid after crystallisation from acetone | Direct isolation with documented solvent charge |
| 1-Chlorododecane plus N,N-dimethylbenzylamine (1, comparative example 5) | 50 mL flask, 0.84 g isolated after ethanol removal and chromatography | Bench comparison only, separation at larger scale OPEN |
| Benzyl chloride plus C12 tertiary amine in petroleum ether (4) | 500–1,000 L vessels, up to 360.8 kg of C12 dihydrate at about 91% yield | Larger isolation than the acetone batch, with water of crystallisation |
| Benzyl chloride plus mixed C12/C14/C16 tertiary amines in propylene glycol (5) | 3 L flask, 603 g amine blend, 50.16 wt% active after water addition | Direct solution route in a patent covering 50–80% active |

Within CN109553539B, example 1 exceeds comparative example 5 in isolated mass and avoids chromatography. Its cited prior art (4) demonstrates a larger batch. Select the acetone route because the patent reports charges, dried mass, purity and moisture for the chosen dryer outlet. Isolation yield alone cannot establish conversion or equilibrium.

The pharmacopoeial product described in (1) is a C12/C14/C16 mixture. Commercial 50% and 80% active solutions (5) deliver 1 t active in 2.00 and 1.25 t of solution respectively (*calculated*). Modelling these grades requires a chain distribution to set amine demand and a carrier balance for retained glycol and water in the glycol route. Single C12 fixes the formula mass and allows a batch balance without assuming a commercial blend or dilution recipe.

## Balance per tonne

The Menshutkin reaction in (1) is C14H31N + C7H7Cl → C21H38ClN. Chloride stays in the salt. Use rounded formula masses of 213.41, 126.58 and 339.99 kg/kmol respectively (product checked against 2).

Example 1 reports 99.5% purity and separately 0.9% moisture (1, first comparison table). **ASSUMED** purity on dry solids gives about 98.6 wt% active as shipped. Scale the reported charges by 1,000 / (145.88 × 0.986). **ASSUMED** pure feeds, complete amine conversion and unit selectivity for the reaction check. The reported 91.5% yield is an isolation result and cannot establish conversion.

| Flow | kg per t active | Basis |
| --- | ---: | --- |
| In, tertiary amine | 695.23 | *calculated* from 100 kg |
| In, benzyl chloride | 433.82 | *calculated* from 62.4 kg |
| In, gross acetone | 2,780.91 | *calculated* from 400 kg, fresh makeup OPEN |
| Out, dried crystals including moisture and impurities | 1,014.20 | *calculated*, includes 1,000 kg active |
| Out, combined non-product mass | 2,895.76 | *calculated* by difference, allocation OPEN |
| Catalyst and stabiliser additions | OPEN | Neither specified in example 1 |
| Vent and scrubber load, liquid effluent, solvent recovery | OPEN | Individual loads unresolved, scrubber and cleaning inputs outside this calculation |

**Closure residual** (*calculated*) = 695.23 + 433.82 + 2,780.91 − 1,014.20 − 2,895.76 = **0.00 kg/t** by construction for the documented charges. This does not verify waste flows. At the assumed conversion, 412.36 kg benzyl chloride reacts and 1,107.59 kg salt forms (*calculated*). That leaves 107.59 kg active outside the crystals and 21.46 kg excess benzyl chloride to locate (*calculated*). Moisture origin is OPEN.

## Library overlap

Repository check on 2026-12-29. Mapping checks refer to direct keys in `lci/mappings.yaml`.

| Material | `processes/` and `coverage.yaml` | `chemicals/chemicals.yaml` and LCI |
| --- | --- | --- |
| C12 benzalkonium chloride | No producer, coverage entry or consuming process found by name or CAS | No registry entry or mapping found |
| Amines | `fatty-amines-1` makes primary dodecylamine. Neither tertiary feed found in coverage or as a product | Dodecylamine registered. No matching tertiary feed entry or mapping found |
| Benzyl chloride, chlorine and acetone | Coverage includes `benzyl-chloride-1`, `chlor-alkali-1` and `acetone-1`. Chlorine is upstream of benzyl chloride | All registered, no direct slug mappings found |
| Acetic acid and hydrogen peroxide | Covered by `acetic-acid-1` and `hydrogen-peroxide-1`, consumed by `peracetic-acid-1` | Both registered, direct mapping for hydrogen peroxide only |

Exclude existing actives from `peracetic-acid-1`, `glutaraldehyde-1`, `sodium-hypochlorite-1`, `chlorine-dioxide-1`, `chlor-alkali-1` and `hydrogen-peroxide-1`. Sodium chlorite and chlorinated isocyanurates have separate briefs [#909](909-chlorine-oxides-oxygen-acids.md) and [#1576](1576-chlorinated-isocyanurates.md). Chlorhexidine is a separate candidate.

## Open points

Decomposition and thermal-stability limits are **not assessed**. Obtain calorimetry, solvent vapour and residual benzyl chloride measurements, wet and dry assays, mother liquor analysis and solvent recycle data before sizing equipment or estimating emissions. Confirm commercial throughput and a buyer's release specification before promotion.

## Source register

1. Hubei Gedian Humanwell Pharmaceutical Excipients, [CN109553539B](https://patents.google.com/patent/CN109553539B/en), granted 2022-05-03. Example 1, comparative example 5 and the first analytical comparison support the batch evidence and balance. The background discusses pharmacopoeial composition and prior art.
2. Tokyo Chemical Industry, [B2171](https://www.tcichemicals.com/US/en/p/B2171). Identity, assay, formula mass, water specification and former hydrate designation.
3. US EPA, [2024 CDR public CSVs](https://www.epa.gov/system/files/other-files/2026-04/2024-cdr-public-csv-data.zip) (public domain). Filter Nationally Aggregated Production Volumes and Manufacture-Import Information by Chemical ID above. Site figures use Activity and 2023 Domestic PV.
4. [CN102807494A](https://patents.google.com/patent/CN102807494A/en), examples and results table for the dihydrate.
5. [US5414124A](https://patents.google.com/patent/US5414124A/en), commercial concentrations, glycol process and 3 L benzyl chloride example.
