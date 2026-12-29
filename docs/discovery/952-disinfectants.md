# Disinfectants — C12 benzalkonium chloride

**Unreviewed discovery brief for [#952](https://github.com/ChemE-as-Code/process-library/issues/952) under [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** No process ID is reserved. Calculation maturity and review are **not assessed**.

## Answer

Keep at **P3**. The C12 homologue of benzalkonium chloride has a documented 145.88 kg isolation and a commercial solid grade. The library lacks both this active and its tertiary amine feed. No existing consumer was found, so a new entry would add product coverage without closing a current feed gap. Commercial deployment of the specific route remains OPEN.

## Boundary and product

Count **1 t of active** as benzyldodecyldimethylammonium chloride (CAS 139-07-1) in dried crystals at the dryer outlet. TCI sells this single homologue as B2171 with purity above 98% (2). This is a reagent market benchmark. Compliance with the supplier's tests and approval for any disinfectant use are OPEN.

Start with purchased N,N-dimethyldodecylamine, benzyl chloride and acetone. Include batch reaction in acetone, cooling crystallisation, filtration and drying (1, example 1). Track filtrate and dryer vapour at the boundary before any solvent recovery. Exclude upstream synthesis, packaging and downstream dilution. A mixed-chain concentrate or formulated surface cleaner would need its own specification and balance.

## Routes and demonstrated scale

Hubei Gedian Humanwell Pharmaceutical Excipients reports both batches in its 2022 patent grant (1). The year dates publication. Run dates, site, annual nameplate capacity and annual output are OPEN for both.

| Batch route | Reported demonstration | Implication |
| --- | --- | --- |
| Benzyl chloride plus C12 tertiary amine, example 1 | 1,000 L vessel, 145.88 kg dried solid after crystallisation from acetone | Direct isolation with documented solvent charge |
| 1-Chlorododecane plus N,N-dimethylbenzylamine, comparative example 5 | 50 mL flask, 0.84 g isolated after ethanol removal and chromatography | Bench comparison only, separation at larger scale OPEN |

Select the first route for its larger demonstrated batch and simpler isolation. Both are quaternisation reactions. Neither example establishes an equilibrium limit or measures conversion separately from isolation losses.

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

1. Hubei Gedian Humanwell Pharmaceutical Excipients, [CN109553539B](https://patents.google.com/patent/CN109553539B/en), granted 2022-05-03. Example 1, comparative example 5 and the first analytical comparison support the batch evidence and balance.
2. Tokyo Chemical Industry, [B2171](https://www.tcichemicals.com/US/en/p/B2171). Commercial identity, solid form, assay threshold and formula mass only.
