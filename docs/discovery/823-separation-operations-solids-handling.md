# Separation operations and solids handling

[Issue #823](https://github.com/ChemE-as-Code/process-library/issues/823) ·
[Inventory #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
**P3 · unreviewed** · 2027-01-01

This page sorts 62 encyclopedia records by title. Most name an operation used inside a process, not a product,
so they lead to an example in the library and not to a new entry. **No new process is proposed.**
Four records name a product or service that already has an issue: waste gases, drying oils, lithium from minerals
and dye wastewater.

## Count by disposition

The issue lists 62 records, as it states.

| Disposition | Ullmann | Kirk-Othmer | Total | Rows |
|---|---:|---:|---:|---|
| Linked issue | 1 | 1 | 2 | 5, 48 |
| Route under an existing issue | 0 | 2 | 2 | 56, 61 |
| Operation lead | 29 | 22 | 51 | All others |
| Deferred/historical | 4 | 1 | 5 | 22, 28, 31, 33, 41 |
| Out of scope | 1 | 1 | 2 | 9, 55 |
| **Total** | **35** | **27** | **62** | |

- **Linked issue:** the subject already has an issue.
- **Route under an existing issue:** a variant to assess in that issue.
- **Operation lead:** a reusable operation. The row names a process that uses it, or says that no match was found.
- **Deferred/historical:** the title is too broad or unclear to act on. All five are deferred; none is judged historical.
- **Out of scope:** a method with nothing to model as a process.

Operation leads without a match in the process folders are rows 14, 18, 23, 27 and 43.

## How to read the matches

- Only titles were used from [Ullmann](https://doi.org/10.1002/14356007) (U) and
  [Kirk-Othmer](https://doi.org/10.1002/0471238961) (K). Chapter scope and edition are **OPEN** for every row.
- A title does not show industrial or laboratory scale. Neither does a match.
- Process names were checked in `process.yaml`, the flowsheet or DESIGN.md. Each is one example, not a full list.
  Many of these models use assumed splits, so a match does not mean the operation is modelled in detail.
- "No match found" refers to a text search of those files on the date above. It does not prove absence.
- Overlapping and repeated titles stay separate records and are all counted.

## Records

Numbers follow the order in the issue.

| # | Source | Title | Disposition | Reason and match |
|---:|---|---|---|---|
| 1 | U | Absorption | Operation lead | `formaldehyde-1` absorbs formaldehyde from reaction gas in water. Same subject as rows 2 and 36. |
| 2 | U | Absorption, 1. Fundamentals | Operation lead | Theory part of row 1 by its title. `acid-gas-removal-1` (design brief, no flowsheet) is a second absorption case. |
| 3 | U | Adsorption | Operation lead | `asu-1` removes water and CO₂ from air by temperature-swing adsorption. Overlaps rows 37–39. |
| 4 | U | Air Classifying | Operation lead | `hydrated-lime-1` has an air classifier that rejects coarse grit. |
| 5 | U | Air, 7. Waste Gases, Separation and Purification | Linked issue | Waste-gas treatment already has [#1337](1337-air-emission-control.md) and [#1372](1372-air-pollution-control-methods.md), both on wet limestone desulfurisation. Other pollutants in this title are not covered by those two. |
| 6 | U | Biochemical Separations | Operation lead | `monoclonal-antibody-1` combines centrifugation, chromatography and membrane steps. Overlaps rows 7 and 40. |
| 7 | U | Bioseparation | Operation lead | `cyanocobalamin-1` recovers a fermentation product by centrifuge, ultrafiltration and chromatography. Overlaps rows 6 and 40. |
| 8 | U | Centrifuges, Sedimenting | Operation lead | `monoclonal-antibody-1` uses a disc-stack centrifuge and `pvc-1` a decanter centrifuge. Narrower than row 42. |
| 9 | U | Characterization of a Classification or Separation Process | Out of scope | The title names an evaluation method. There is no feed, product or equipment to model. |
| 10 | U | Crystallization and Precipitation | Operation lead | `potassium-chloride-1` uses vacuum cooling crystallisation. Overlaps row 44. |
| 11 | U | Dense-Medium Separation | Operation lead | `hard-coal-preparation-1` (design brief, no flowsheet) selects a dense-medium vessel and cyclone with a magnetite circuit. [#783](783-manganese-ore.md) proposes ferrosilicon medium for manganese ore. |
| 12 | U | Drying of Solid Materials | Operation lead | `ammonium-sulfate-1` dries crystals in a fluid-bed dryer. Overlaps row 47. |
| 13 | U | Dust Separation | Operation lead | `cement-clinker-1` collects raw meal and kiln dust in a bag filter. |
| 14 | U | Electrostatic Separation | Operation lead | No match found. `quartz-sand-1` mentions dry triboelectric separation in DESIGN.md only as an option it does not use. Electrostatic precipitators, as in `iron-steel-1`, belong with row 13. |
| 15 | U | Filtration | Operation lead | `penicillin-g-1` removes mycelium on a rotary vacuum drum filter. Parent title of rows 16 and 17. Same title as row 50. |
| 16 | U | Filtration, 1. Fundamentals | Operation lead | Theory part of row 15 by its title. Use the same example. |
| 17 | U | Filtration, 2. Equipment | Operation lead | Equipment part of row 15 by its title. `alumina-1` adds filter presses for bauxite residue. |
| 18 | U | Freeze-Drying | Operation lead | No match found in the process folders. [#1206](1206-peptide-manufacture.md) and [#1611](1611-vaccine-manufacture.md) mention it but leave it outside their reference cases. |
| 19 | U | Liquid–Liquid Extraction | Operation lead | `btx-1` extracts aromatics from reformate with sulfolane. Overlaps rows 49 and 59. |
| 20 | U | Liquid–Solid Extraction | Operation lead | `potassium-chloride-1` leaches sylvinite ore with hot brine. |
| 21 | U | Magnetic Separation | Operation lead | `hard-coal-preparation-1` (design brief, no flowsheet) recovers magnetite with magnetic separators. [#1615](1615-iron-ore-beneficiation.md) proposes it as the main step for iron ore. Same title as row 51. |
| 22 | U | Mechanical Solid–Liquid Separation, Introduction | Deferred/historical | Introduction to a group of operations. Follow up through rows 8, 15 and 26. Overlaps rows 31 and 57. |
| 23 | U | Mineral Sorting | Operation lead | No match found for a sorting step in a mineral process. Overlaps row 27. Density and magnetic methods are in rows 11 and 21. |
| 24 | U | Reactive Distillation | Operation lead | `mtbe-1` lists reactive distillation and models the column as a conversion step followed by a separation. |
| 25 | U | Screening | Operation lead | `quartz-sand-1` has a dry screening step. Overlaps row 54. |
| 26 | U | Sedimentation | Operation lead | `alumina-1` settles bauxite residue in a thickener. Same title as row 53. |
| 27 | U | Sensor-Based Sorting | Operation lead | No match found in the process folders. [#1133](1133-material-recovery-facility.md) proposes near-infrared sorting of plastics. Overlaps row 23. |
| 28 | U | Separation Processes, Introduction | Deferred/historical | Introduction to the whole field. No single operation can be taken from the title. |
| 29 | U | Size Enlargement | Operation lead | `diammonium-phosphate-1` granulates in a rotary ammoniator-granulator. Prilling in `urea-1` is another case. |
| 30 | U | Size Reduction | Operation lead | `phosphoric-acid-1` grinds phosphate rock in a ball mill. Same title as row 58. |
| 31 | U | Solid–Liquid Separation, Introduction | Deferred/historical | Introduction to a group of operations. Overlaps rows 22 and 57. Whether it is an earlier version of row 22 is OPEN. |
| 32 | U | Solid–Solid Separation | Operation lead | `hard-coal-preparation-1` (design brief, no flowsheet) combines dense-medium separation and flotation. Row 33 is its introduction by title. |
| 33 | U | Solid–Solid Separation, Introduction | Deferred/historical | Introduction to a group of operations. Follow up through rows 4, 11, 14, 21, 23 and 25. |
| 34 | U | Solids Handling | Operation lead | `polyethylene-1` includes pellet blending and degassing silos. Overlaps row 62. |
| 35 | U | Sublimation | Operation lead | `phthalic-anhydride-1` desublimes the crude product in switch condensers. No example that sublimes a solid feed was confirmed. |
| 36 | K | Absorption | Operation lead | Same title as row 1. `ammonia-1` removes CO₂ from synthesis gas in an amine absorber. |
| 37 | K | Adsorption | Operation lead | Same title as row 3. Use rows 38 and 39 for the gas and liquid cases. |
| 38 | K | Adsorption, Gas Separation | Operation lead | `hydrogen-1` purifies hydrogen by pressure swing adsorption. |
| 39 | K | Adsorption, Liquid Separation | Operation lead | `p-xylene-1` separates xylenes in a simulated moving bed. `linear-paraffins-1` treats kerosene on molecular sieves. |
| 40 | K | Bioseparations | Operation lead | Overlaps rows 6 and 7. Use the `monoclonal-antibody-1` and `cyanocobalamin-1` examples. |
| 41 | K | Capillary Separations | Deferred/historical | No match found. The title does not say whether this is an analytical method or a production step, so it waits for a scope check. |
| 42 | K | Centrifugal Separation | Operation lead | `ammonium-sulfate-1` uses a pusher centrifuge with water wash, a filtering type that row 8 does not name. |
| 43 | K | Chiral Separations | Operation lead | No match found in the process folders. [#1186](1186-chiral-compounds.md) proposes resolving a menthol ester by crystallisation, and [#1393](1393-chiral-pharmaceuticals.md) resolves a clopidogrel intermediate. |
| 44 | K | Crystallization | Operation lead | `sodium-chlorate-1` has a crystalliser. Overlaps row 10. |
| 45 | K | Distillation | Operation lead | `methanol-1` has a topping and a refining column. No Ullmann record in this list has the same title. |
| 46 | K | Distillation, Azeotropic, and Extractive | Operation lead | `butadiene-1` uses extractive distillation with aqueous NMP. [#2035](2035-ethanol-extractive-distillation.md) compares extractive distillation for ethanol. `acrylic-acid-1` covers the azeotropic case, with toluene. |
| 47 | K | Drying | Operation lead | `pvc-1` dries resin in a fluid bed. Overlaps row 12. |
| 48 | K | Drying Oils | Linked issue | A product, not a drying operation. Covered by [#964](964-drying-oils.md) (refined linseed oil) and [#1329](1329-drying-oils.md) (dehydrated castor oil). Propose no third brief. |
| 49 | K | Extraction, Liquid?Liquid | Operation lead | `caprolactam-1` extracts lactam with benzene and back-extracts it into water. Overlaps row 19. The "?" is kept from the issue and is probably a lost dash. |
| 50 | K | Filtration | Operation lead | Same title as row 15. Use the examples in rows 15 and 17. |
| 51 | K | Magnetic Separation | Operation lead | Same title as row 21. Use the same examples. |
| 52 | K | Membrane Technology | Operation lead | `demineralised-water-1` uses reverse osmosis and `biogas-1` a membrane unit for gas. Making the membrane is a separate product, see [#1349](1349-hollow-fiber-membranes.md). |
| 53 | K | Sedimentation | Operation lead | Same title as row 26. `utility-wwtp` adds a secondary clarifier. |
| 54 | K | Separation, Size | Operation lead | Overlaps rows 4 and 25. `diammonium-phosphate-1` screens granules and returns fines and crushed oversize. |
| 55 | K | Separations Process Synthesis | Out of scope | A design method for choosing separation sequences, not a process. Methods are collected in [#1092](1092-principles-and-design-methods-crosswalk.md). |
| 56 | K | Extraction and Purification of Lithium from Minerals | Route under an existing issue | [#794](794-lithium-recovery.md) selects brine but describes spodumene concentration as a separate route. [#1069](1069-lithium-compounds.md) compares a spodumene route to lithium hydroxide. Add the mineral route there, not in a new issue. |
| 57 | K | Mechanical Solid-Liquid Separation | Operation lead | `potassium-chloride-1` separates tailings with cyclones, a thickener and a filter, lumped in one step. Overlaps rows 22 and 31. |
| 58 | K | Size Reduction | Operation lead | Same title as row 30. `cement-clinker-1` adds a vertical roller mill. |
| 59 | K | Application and Fundamentals of Liquid–Liquid Extraction Processes: Purification of Biologicals, Botanicals, and Strategic Metals | Operation lead | `penicillin-g-1` extracts a biological product into butyl acetate. `copper-sx-ew-1` (design brief, no flowsheet) and [#1228](1228-rare-earth-separation.md) cover metals. No botanical example was confirmed. Overlaps rows 19 and 49. |
| 60 | K | Ultrafiltration | Operation lead | `cyanocobalamin-1` has a ceramic ultrafiltration step. A subset of row 52. [#1349](1349-hollow-fiber-membranes.md) covers making ultrafiltration fibre. |
| 61 | K | Dye Wastewater Treatment by Adsorption | Route under an existing issue | [#958](958-textile-dye-wastewater.md) selects electrocoagulation followed by activated carbon. Adsorption alone is a variant to assess there. |
| 62 | K | Bulk Solids Handling | Operation lead | `diammonium-phosphate-1` has a conveyor returning fines and crushed oversize to the granulator. Overlaps row 34. |
