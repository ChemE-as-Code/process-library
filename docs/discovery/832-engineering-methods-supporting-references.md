# Engineering methods and supporting references

**P3 · Unreviewed** · Title inventory dated 2027-01-01 for
[#832](https://github.com/ChemE-as-Code/process-library/issues/832), in support of the
[inventory #174](https://github.com/ChemE-as-Code/process-library/issues/174).

**All 103 records have a disposition, and none becomes a process entry.** 44 are out of scope
and 28 name an operation or utility that belongs inside a host process. The issue lists 103 records,
as its text states.

## How to read the tables

Only titles were used. No chapter was opened, so each disposition is our reading of a title.
Chapter scope and edition stay **OPEN**. A title does not show industrial or laboratory scale.

| Disposition | Meaning here |
| --- | --- |
| Linked issue | An issue already covers the subject of the title |
| Route under an existing issue | The title names a reaction class or technique. Narrower product issues already use it |
| Operation lead | A unit operation, piece of equipment or site service to use within a process |
| Deferred/historical | The title needs a named product, feed or reaction first. All such records here are deferred, and none is classed as historical |
| Out of scope | A science, method, property, effect or legal subject without a plant operation |

A linked process is an example we checked in its files. It does not show what the chapter covers.
"No match was found" refers to a text search of the process READMEs and design files and of the discovery briefs on the date above.
Issue numbers show where a subject is recorded. Whether an issue is still open was not checked.

Three related pages sort neighbouring titles:
[reaction methods and equipment (#828)](828-industrial-reaction-methods.md),
[equipment, reactors and energy utilities (#860)](860-equipment-reactors-energy-utilities.md) and
[principles and design methods (#1092)](1092-principles-and-design-methods-crosswalk.md).

## [Ullmann’s Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007)

| Record | Title | Disposition | Reason and library match |
| --- | --- | --- | --- |
| U01 | Air, 1. Emissions and Atmosphere | Out of scope | Air quality background. Emission control is a separate subject with its own briefs, [#1337](1337-air-emission-control.md) and [#1372](1372-air-pollution-control-methods.md). |
| U02 | Air, 2. Effects of Air Pollutants | Out of scope | Effects are assessment endpoints. Nothing is treated or produced. |
| U03 | Air, 4. Pollution Monitoring | Out of scope | Measurement of air quality. It names no stream to treat. |
| U04 | Air, 6. Photochemical Degradation | Out of scope | Read as the fate of pollutants in the atmosphere, not as a treatment unit. |
| U05 | Bubble Columns | Operation lead | Reactor type. [`e-fuels-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/e-fuels-1/README.md) uses a slurry bubble column and [`hydrogen-peroxide-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/hydrogen-peroxide-1/README.md) oxidises its working solution in one. [#873](873-biochemical-engineering.md) already lists this title as a lead. |
| U06 | Chemometrics | Out of scope | Data analysis method. Same title as K09. |
| U07 | Combinatorial Methods in Catalysis and Materials Science | Out of scope | Research method, as [#1312](1312-combinatorial-chemistry.md) concluded for combinatorial chemistry. Overlaps U41. |
| U08 | Condensation | Operation lead | Read as vapour condensation. The refrigerant condenser in [`utility-chiller`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/utility-chiller/README.md) is one example. If the chapter means the reaction, this match falls. |
| U09 | Construction Materials in Chemical Industry | Out of scope | Material selection for equipment. Near-identical title to U10. |
| U10 | Construction Materials in the Chemical Industry | Out of scope | As U09. Whether the two are one chapter is **OPEN**, so both are counted. |
| U11 | Cooling Tower Technology | Operation lead | Matches [`utility-cooling-tower`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/utility-cooling-tower/README.md), a mechanical-draught wet tower for water at 25/35 °C. |
| U12 | Corrosion, 1. Electrochemical | Linked issue | [#931](931-corrosion.md) already cites this chapter and selects a corrosion inhibitor as the product. |
| U13 | Corrosion, 2. High-Temperature | Out of scope | Damage mechanism that limits material choice. [#931](931-corrosion.md) does not address hot-gas attack. |
| U14 | Cryogenic Technology | Operation lead | Matches [`asu-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/asu-1/README.md), a double-column cryogenic air separation unit. Same title as K12. |
| U15 | Crystal Growth | Route under an existing issue | Technique within two crystal products: quartz from solution in [#1577](1577-hydrothermal-quartz.md) and sapphire from the melt in [#1578](1578-sapphire-ruby.md). |
| U16 | Electrochemical and Chemical Deposition | Linked issue | The two halves of the title have briefs: [#1335](1335-electroplating.md) for electroplating and [#1334](1334-electroless-deposition.md) for electroless deposition. |
| U17 | Electrochemistry | Out of scope | Parent title of U18 and U19. A science, with no cell or product named. |
| U18 | Electrochemistry, 1. Fundamentals | Out of scope | Principles for U19, K15 and K16. |
| U19 | Electrochemistry, 2. Inorganic Electrochemical Processes | Route under an existing issue | Brine electrolysis under [#121](https://github.com/ChemE-as-Code/process-library/issues/121) ([`chlor-alkali-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/chlor-alkali-1/README.md)) and [#512](https://github.com/ChemE-as-Code/process-library/issues/512) ([`sodium-chlorate-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/sodium-chlorate-1/README.md)) are two such routes. Overlaps K15. |
| U20 | Electrophoresis | Operation lead | Separation in an electric field. No modelled match: [`nitrobenzene-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/nitrobenzene-1/README.md) cites a patent with an electrophoresis step in washing and leaves it out. Same title as K17. |
| U21 | Elutriation | Operation lead | Particle classification. [`quartz-sand-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/quartz-sand-1/README.md) cites this chapter and names upcurrent classification as an option to test. Its flowsheet has no elutriator. |
| U22 | Endocrine Disruptors | Out of scope | Groups substances by biological effect. It names no product. |
| U23 | Enzymes, 6. Enzymes in Therapy | Deferred/historical | **Therapy title.** Seek a named enzyme product. The enzyme briefs [#969](969-enzyme-production.md) and [#971](971-glucoamylase.md) concern industrial grades. |
| U24 | Estimation of Physical Properties | Out of scope | Calculation method. The library uses it, for example a Joback estimate in [`mdi-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/mdi-1/README.md). |
| U25 | Evaporation | Operation lead | Concentration step: spent liquor in [`alumina-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/alumina-1/README.md), thin stillage in [`bioethanol-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/bioethanol-1/README.md). |
| U26 | Fibers, 1. Survey | Deferred/historical | Index of a product class. Specific fibres have their own entries, such as [`viscose-staple-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/viscose-staple-1/README.md) and [#991](991-polyamide-fibre.md). |
| U27 | Fibers, 11. Inorganic Fibers, Survey | Deferred/historical | Index of a subclass of U26. Specific briefs exist for glass fibre ([#987](987-glass-fibre.md)) and ceramic fibre ([#988](988-ceramic-fibre.md)). |
| U28 | Fluid Mechanics | Out of scope | Engineering science that supports pipe and equipment sizing. Same title as K22. |
| U29 | Foods, 1. Survey | Deferred/historical | Index of a product class. Use a named food, such as bread ([#758](758-bread-production.md)) or sugar ([#1160](1160-sugar.md)). |
| U30 | Gallbladder and Liver Therapy | Deferred/historical | **Therapy title.** It names an indication. A product search needs an active ingredient first. |
| U31 | Gas Production, 4. Handling of Byproducts | Deferred/historical | Gas source and byproduct are unnamed. [`coke-oven-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/coke-oven-1/README.md) (tar) and [`syngas-residue-pox-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/syngas-residue-pox-1/README.md) (soot) show two different cases. |
| U32 | Gout Remedies | Deferred/historical | **Therapy title.** It names an indication, separate from U30. The active ingredient is not stated. |
| U33 | Gravity Concentration | Operation lead | Mineral separation by density. [`hard-coal-preparation-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/hard-coal-preparation-1/README.md) selects dense-medium separation, as a design brief without a flowsheet. [#1615](1615-iron-ore-beneficiation.md) lists spirals as a route for hematite. |
| U34 | Handling of Particulate Solids | Operation lead | Conveying and storage. [`polyethylene-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/polyethylene-1/README.md) sends pellets to air-swept silos. |
| U35 | Heat Exchange | Operation lead | Equipment shared by many processes, such as the shell-and-tube condenser in [`utility-chiller`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/utility-chiller/README.md). [#860](860-equipment-reactors-energy-utilities.md) sorts the heat exchanger chapters. |
| U36 | Heterogeneous Catalysis and Solid Catalysts | Deferred/historical | Parent title of U37 to U39. It names neither a catalyst nor a reaction. [#1294](1294-catalysis.md) picks one catalyst to manufacture. |
| U37 | Heterogeneous Catalysis and Solid Catalysts, 1. Fundamentals | Out of scope | Principles for the series. |
| U38 | Heterogeneous Catalysis and Solid Catalysts, 2. Development and Types of Solid Catalysts | Route under an existing issue | Catalyst manufacture has two product briefs: nickel oxide on alumina rings ([#1294](1294-catalysis.md)) and palladium on alumina pellets ([#1296](1296-catalysts-supported.md)). |
| U39 | Heterogeneous Catalysis and Solid Catalysts, 3. Industrial Applications | Deferred/historical | Applications need a named reaction. [`fcc-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/fcc-1/README.md) and [`lldpe-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/lldpe-1/README.md) use solid catalysts for unrelated products. |
| U40 | High-Pressure Technology | Operation lead | Compression and containment. [`ldpe-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/ldpe-1/README.md) compresses ethylene to 250 MPa. Compare K29. |
| U41 | High-Throughput Experimentation in Catalysis and Materials Science | Out of scope | Screening method for laboratories. Overlaps U07, see [#1312](1312-combinatorial-chemistry.md). |
| U42 | Hydrocyclones | Operation lead | Solid–liquid separation. [`alumina-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/alumina-1/README.md) classifies hydrate with hydrocyclones, lumped with the seed thickeners in one step. |
| U43 | Hydrogen, 5. Handling | Operation lead | Storage, compression and transfer. [`hydrogen-pem-electrolysis-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/hydrogen-pem-electrolysis-1/README.md) delivers at 30 bar without a compressor. [#1035](1035-hydrogen-liquefaction.md) ends at the liquid storage tank. No process folder for handling was found. [Open transport data](../open-coverage.md) include a hydrogen tube trailer. |
| U44 | Immobilized Biocatalysts | Linked issue | [#1175](1175-biocatalysis.md) makes such a catalyst. [`niacin-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/niacin-1/README.md) uses immobilised cells. [#828](828-industrial-reaction-methods.md) lists a similar title in its row 3. |
| U45 | Insect Control, 1. Fundamentals | Out of scope | Principles only. The product search is [#1047](1047-insect-control.md). |
| U46 | Isotopes, Natural | Deferred/historical | The title names no isotope and no separation. Seek an enriched product with a stated feed. |
| U47 | Legal Aspects | Out of scope | Law. Its field is not stated in the title. |
| U48 | Lubricants, 1. Fundamentals of Lubricants and Lubrication | Out of scope | Principles only. Products are covered by [`lubricants-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/lubricants-1/README.md) (hydraulic oil) and [#1070](1070-lubricant-oil-formulation.md) (engine oil). |

## [Kirk-Othmer Encyclopedia of Chemical Technology](https://doi.org/10.1002/0471238961)

| Record | Title | Disposition | Reason and library match |
| --- | --- | --- | --- |
| K01 | Adhesion | Out of scope | Surface phenomenon. Adhesive products are screened in [#1172](1172-adhesives.md). |
| K02 | Aeration, Biotechnology | Operation lead | Oxygen supply to a culture. [`penicillin-g-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/penicillin-g-1/README.md) uses aerobic fermenters. Overlaps K52. |
| K03 | Air Pollution | Out of scope | Names the problem, not a treatment. See U01 and [#1372](1372-air-pollution-control-methods.md). |
| K04 | Antibiotic Resistance | Out of scope | Biological effect, not an antibiotic product. Overlaps K48. |
| K05 | Ceramics, Mechanical Properties | Out of scope | Material property. A ceramic product has a brief in [#782](782-technical-ceramics.md). |
| K06 | Chemical Methods in Archaeology | Out of scope | Study of finds. No product. |
| K07 | Chemical Product Design | Out of scope | Design method. The product is open by definition. |
| K08 | Chemoinformatics | Out of scope | Computing method for chemical data. |
| K09 | Chemometrics | Out of scope | Data analysis method. Same title as U06. |
| K10 | Color | Out of scope | Optical property. Dyes as products start from [#1193](1193-dyes-general-survey.md). |
| K11 | Copyrights | Out of scope | Law. |
| K12 | Cryogenic Technology | Operation lead | As U14: [`asu-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/asu-1/README.md). [`ethylene-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/ethylene-1/README.md) adds cryogenic distillation of cracked gas. |
| K13 | Electrochemical Machining | Operation lead | Shapes metal by anodic dissolution. No match was found. [#1089](1089-metal-surface-finishing.md) covers anodising, a different service. |
| K14 | Electrochemical Processing | Deferred/historical | Parent title of K15, K16 and K36. Neither a cell nor a product is named. |
| K15 | Electrochemical Processing, Inorganic | Route under an existing issue | As U19. [#146](https://github.com/ChemE-as-Code/process-library/issues/146) ([`potassium-permanganate-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/potassium-permanganate-1/README.md)) adds electrolytic oxidation of manganate. |
| K16 | Electrochemical Processing, Organic | Route under an existing issue | [#673](https://github.com/ChemE-as-Code/process-library/issues/673) ([`adiponitrile-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/adiponitrile-1/README.md)) couples acrylonitrile in an electrolysis cell. |
| K17 | Electrophoresis | Operation lead | As U20. No modelled match. |
| K18 | Environmental Impact Assessment | Out of scope | Assessment procedure for projects. Compare K53. |
| K19 | Esterification | Route under an existing issue | Reaction class. [#1476](https://github.com/ChemE-as-Code/process-library/issues/1476) ([`ethyl-acetate-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/ethyl-acetate-1/README.md)) and [#1104](https://github.com/ChemE-as-Code/process-library/issues/1104) ([`acrylate-esters-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/acrylate-esters-1/README.md)) are two resin-catalysed cases. |
| K20 | Fermentation | Operation lead | Biological conversion step. [`penicillin-g-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/penicillin-g-1/README.md) (aerobic) and [`bioethanol-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/bioethanol-1/README.md) (ethanol) are examples. Overlaps K40. |
| K21 | Flavor Characterization | Out of scope | Analysis of flavour. A fragrance product is screened in [#998](998-flavours-fragrances.md). |
| K22 | Fluid Mechanics | Out of scope | Engineering science. Same title as U28. |
| K23 | Fluidization | Operation lead | Gas–solid contacting: [`lldpe-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/lldpe-1/README.md) polymerises in a fluidised bed and [`fcc-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/fcc-1/README.md) circulates its catalyst. |
| K24 | Friedel-Crafts Reactions | Route under an existing issue | Reaction class. [#1465](https://github.com/ChemE-as-Code/process-library/issues/1465) ([`anthraquinone-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/anthraquinone-1/README.md)) acylates benzene over aluminium chloride. [#1171](1171-acylation-and-alkylation.md) lists further cases. |
| K25 | Green Chemistry | Out of scope | Set of principles for choosing routes. |
| K26 | Grignard Reactions | Route under an existing issue | [#157](https://github.com/ChemE-as-Code/process-library/issues/157) ([`methylmagnesium-bromide-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/methylmagnesium-bromide-1/README.md)) makes a reagent. [#147](https://github.com/ChemE-as-Code/process-library/issues/147) ([`tert-butyldimethylsilyl-chloride-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/tert-butyldimethylsilyl-chloride-1/README.md)) uses one. |
| K27 | Groundwater Monitoring | Out of scope | Measurement. The soil washing brief [#1242](1242-soil-remediation.md) excludes groundwater treatment. |
| K28 | Heat Pipes | Operation lead | Passive heat transfer device. No process match was found. [#1389](1389-solar-thermal-collector.md) mentions heat pipes only in a deferred collector variant. |
| K29 | High Pressure Chemistry | Deferred/historical | The reaction is unnamed. [`ldpe-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/ldpe-1/README.md) is one high-pressure case, listed at U40 for the equipment. |
| K30 | Hydroboration | Deferred/historical | Names a reaction without substrate or product. [#1032](1032-hydrides.md) makes sodium borohydride, a related boron hydride. |
| K31 | Hydrothermal Processing | Route under an existing issue | Technique in two briefs: quartz growth ([#1577](1577-hydrothermal-quartz.md)) and algae liquefaction ([#822](822-microalgae-fuels.md)). Overlaps K44. |
| K32 | Industrial Hygiene | Out of scope | Worker protection. It constrains a design and names no product. |
| K33 | Ion Exchange | Operation lead | Water treatment in [`water-softening-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/water-softening-1/README.md) and [`demineralised-water-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/demineralised-water-1/README.md). Resin manufacture is separate, [#1051](1051-ion-exchange-resins.md). |
| K34 | Ion Implantation | Linked issue | [#1050](1050-ion-beam-techniques.md) covers implantation of silicon wafers. |
| K35 | Life Cycle Assessment | Out of scope | Assessment method. The library's own is in the [methodology](../methodology.md). |
| K36 | Electrochemical Processing, Introduction | Out of scope | Introductory part of the series at K14. |
| K37 | Ceramics, Glass Structure, and Properties | Out of scope | Structure and properties. Glass manufacture has a brief, [#1019](1019-glass-manufacture.md). |
| K38 | Histamine and Histamine Receptor Ligands | Deferred/historical | **Therapy-related title.** It names a mediator and a class of ligands. No individual ligand is stated. |
| K39 | Atomic Layer Deposition | Operation lead | Thin film step. No match was found. [#1302](1302-chemical-vapor-deposition.md) and [#1367](1367-thin-film-deposition.md) use other deposition methods. |
| K40 | Fermentation and Bioprocess Development | Operation lead | As K20, with a development emphasis by title. [#873](873-biochemical-engineering.md) treats biochemical engineering as a class of operations. |
| K41 | Environmental Remediation with Electrochemical Technologies | Operation lead | Treatment service with medium and pollutant unnamed. [#958](958-textile-dye-wastewater.md) selects electrocoagulation for dye wastewater. No process folder was found. |
| K42 | Flash Vacuum Pyrolysis | Deferred/historical | Feed and product are unnamed. [#828](828-industrial-reaction-methods.md) lists an inverted form of this title in its row 32. |
| K43 | Hydroformylation (OXO) Catalysis | Route under an existing issue | Propylene route under [#878](https://github.com/ChemE-as-Code/process-library/issues/878) ([`oxo-butanols-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/oxo-butanols-1/README.md)) and [#1735](https://github.com/ChemE-as-Code/process-library/issues/1735) ([`n-butyraldehyde-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/n-butyraldehyde-1/README.md)), 1-butene route in [#1201](1201-hydroformylation.md). |
| K44 | Hydrothermal Technology for Processing of Advanced Functional Materials | Deferred/historical | The material is unnamed. [#983](983-pzt-powder.md) records a hydrothermal variant for one ceramic powder. Overlaps K31. |
| K45 | Air Conditioning Systems: Cooling and Dehumidification | Operation lead | Building service. [`utility-chiller`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/utility-chiller/README.md) supplies chilled water at 6 °C. No air-handling entry was found. |
| K46 | Geochemistry | Out of scope | Natural science. |
| K47 | Air Conditioning | Operation lead | As K45. Whether one replaces the other is **OPEN**. |
| K48 | Antibiotic Resistance: Mechanisms and Impact | Out of scope | As K04. Whether it is a revision is **OPEN**. |
| K49 | Atmospheric Chemistry | Out of scope | Natural science. Compare U04. |
| K50 | Electrosorption | Operation lead | Ion removal on charged electrodes. No match was found. [`demineralised-water-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/demineralised-water-1/README.md) uses reverse osmosis and mixed beds. |
| K51 | Expert Systems | Out of scope | Software method. |
| K52 | Aeration in Biotechnology | Operation lead | As K02. Whether it is a revision is **OPEN**. |
| K53 | Impact Assessment | Out of scope | Assessment method. The kind of impact is not stated. Compare K18 and K35. |
| K54 | Fuel Resources | Out of scope | Read as a survey of supply. It names no fuel. |
| K55 | Hydrocarbon Oxidation | Route under an existing issue | Reaction class. [#599](https://github.com/ChemE-as-Code/process-library/issues/599) ([`terephthalic-acid-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/terephthalic-acid-1/README.md)) oxidises p-xylene and [#478](https://github.com/ChemE-as-Code/process-library/issues/478) ([`maleic-anhydride-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/maleic-anhydride-1/README.md)) oxidises n-butane. |

## Misplaced therapy titles

U23, U30, U32 and K38 concern medicines, not engineering methods. They are deferred until a
named active ingredient or enzyme is chosen. This page suggests none, because the titles state none.

## Repeated and series titles

Every record is counted once, even where titles overlap. No title repeats exactly within one encyclopedia.

- **Same title in both encyclopedias:** U06 and K09, U14 and K12, U20 and K17, U28 and K22.
- **Close variants within one encyclopedia:** U09 and U10, K02 and K52, K04 and K48, K45 and K47. Whether these are revisions is **OPEN**.
- **Series with several parts here:** U01–U04, U12–U13, U17–U19, U26–U27, U36–U39, and K14–K16 with K36.

## Reconciliation

| Disposition | Ullmann | Kirk-Othmer | Total |
| --- | ---: | ---: | ---: |
| Linked issue | 3 | 1 | 4 |
| Route under an existing issue | 3 | 8 | 11 |
| Operation lead | 13 | 15 | 28 |
| Deferred/historical | 10 | 6 | 16 |
| Out of scope | 19 | 25 | 44 |
| **Total** | **48** | **55** | **103** |
