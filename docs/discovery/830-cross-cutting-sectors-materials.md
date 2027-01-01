# Cross-cutting industrial sectors and materials

**P3 · Unreviewed · 2027-01-01**

[Issue #830](https://github.com/ChemE-as-Code/process-library/issues/830) lists 93 titles from
[Ullmann](https://doi.org/10.1002/14356007) and [Kirk-Othmer](https://doi.org/10.1002/0471238961).
This crosswalk applies the [#174 inventory](https://github.com/ChemE-as-Code/process-library/issues/174)
dispositions to title metadata only. Chapter scope and edition remain **OPEN** for every record.
Industrial or laboratory scale requires separate evidence for a specific product and route.

I searched discovery briefs, process folders and `coverage.yaml` for sector names,
product names and variants such as fibre/fiber and fertilizer/fertiliser.
Each match identifies part of a sector. It makes no claim about chapter contents
or complete sector coverage. Plain numbers refer to rows in issue order.
Links marked # identify existing issues through their briefs or issue pages.

## Title crosswalk

| Row | Encyclopedia | Title | Disposition | Reason |
| ---: | --- | --- | --- | --- |
| 1 | Ullmann | Adhesives | linked issue | [#1172](1172-adhesives.md) — PVAc wood glue is one formulation. See 4. |
| 2 | Ullmann | Adhesives, 1. General | linked issue | [#968](968-pressure-sensitive-adhesive.md) — Pressure-sensitive formulations give a second adhesive family. See 4. |
| 3 | Ullmann | Adhesives, 2. Applications | linked issue | [#954](954-hot-melt-adhesive.md) — EVA hot melt for carton sealing narrows the end use. See 4. |
| 4 | Kirk-Othmer | Adhesives | linked issue | [#961](961-dry-mortars.md) — Cement tile adhesive adds a mineral binder to 1–3. |
| 5 | Ullmann | Agrochemical Products | linked issue | [#1173](1173-agrochemical-products.md) — Mancozeb suspension concentrate covers fungicide formulation only. |
| 6 | Ullmann | Carbohydrates | linked issue | [#1160](1160-sugar.md) — Beet sugar isolates one disaccharide. See 7. |
| 7 | Kirk-Othmer | Carbohydrates | linked issue | [#725](725-native-starch-extraction.md) — Native starch extraction adds a polysaccharide to 6 and 8. |
| 8 | Ullmann | Carbohydrates: Occurrence, Structures and Chemistry | linked issue | [#1179](1179-carbohydrates-occurrence-structures-and-chemistry.md) — Beet molasses supplies a specific sucrose recovery question. See 7. |
| 9 | Ullmann | Ceramics, Bioceramics | linked issue | [#1183](1183-bioceramics.md) — Zirconia-toughened alumina femoral heads narrow the implant class. See 66. |
| 10 | Ullmann | Ceramics, Ceramic–Metal Systems | linked issue | [#1184](1184-ceramic-metal-systems.md) — Enamelling steel sheet addresses one ceramic coating. |
| 11 | Ullmann | Ceramics, Electronic | linked issue | [#1299](1299-ceramics-as-electrical-materials.md) — Alumina substrates cover one electrical component. |
| 12 | Ullmann | Chiral Compounds | linked issue | [#1186](1186-chiral-compounds.md) — Menthyl benzoate resolution targets one menthol enantiomer. See 71. |
| 13 | Ullmann | Coal | linked issue | [#1187](1187-coal-pyrolysis.md) — Char production by pyrolysis complements feed preparation in `hard-coal-preparation-1`. See 14. |
| 14 | Kirk-Othmer | Coal | linked issue | [#1305](1305-coal-gasification.md) — Conditioned synthesis gas is a distinct conversion output from the char in 13. |
| 15 | Ullmann | Composite Materials | linked issue | [#1188](1188-composite-materials.md) — Compression moulding glass-fibre polyester defines one part family. See 16. |
| 16 | Kirk-Othmer | Composite Materials | linked issue | [#892](892-carbon-fiber-composites.md) — Pultruded carbon/epoxy planks use a different reinforcement from 15. |
| 17 | Ullmann | Construction Chemistry | linked issue | [#955](955-dispersants.md) — Concrete dispersant formulation complements the upstream binder intermediate in coverage `cement-clinker` and process `cement-clinker-1`. |
| 18 | Ullmann | Fertilizers | route under an existing issue | [#120](https://github.com/ChemE-as-Code/process-library/issues/120) — Coverage `urea` and process `urea-1` address one nitrogen product. See 21. |
| 19 | Ullmann | Fertilizers, 1. General | deferred/historical | Compare nutrient grades before assigning a route beyond 18 and 21. |
| 20 | Ullmann | Fertilizers, 2. Types | route under an existing issue | [#617](https://github.com/ChemE-as-Code/process-library/issues/617) — Nitrophosphate NPK is one compound grade in coverage `npk-fertilizers` and process `npk-fertilizers-1`. See 21. |
| 21 | Kirk-Othmer | Fertilizers | route under an existing issue | [#617](https://github.com/ChemE-as-Code/process-library/issues/617) — Use the NPK route in 20 for compound fertilizer and 18 for straight nitrogen fertilizer. |
| 22 | Ullmann | Fibers, 2. Structure | out of scope | Fibre morphology alone defines no manufacturing step. See 26. |
| 23 | Ullmann | Fibers, 3. General Production Technology | operation lead | Compare spinning and drawing for PA6 yarn in [#991](991-polyamide-fibre.md). See 26. |
| 24 | Ullmann | Fibers, 4. Synthetic Organic | linked issue | [#993](993-polyolefin-fibre.md) — Polypropylene staple is one organic fibre. See 26 and 51. |
| 25 | Ullmann | Fibers, 5. Synthetic Inorganic | linked issue | [#987](987-glass-fibre.md) — Direct-melt glass fibre gives one inorganic route. See 26. |
| 26 | Kirk-Othmer | Fibers | linked issue | [#990](990-carbon-fibre.md) — PAN-derived carbon fibre extends the comparison in 22–25. See 70 for cotton and flax. |
| 27 | Ullmann | Foods, 2. Food Technology | linked issue | [#977](977-edible-oil-refining.md) — Soybean oil refining covers one edible fat. See 73. |
| 28 | Ullmann | Foods, 3. Food Additives | linked issue | [#726](726-modified-starch.md) — Acetylated distarch adipate narrows the search to one modified starch. See 72. |
| 29 | Ullmann | Functional Foods | deferred/historical | Identify a fortified food and its processing boundary before using the ingredient leads in 77 and 90. |
| 30 | Ullmann | Gas Production | linked issue | [#1305](1305-coal-gasification.md) — Coal-derived syngas is one feed and output pair. |
| 31 | Ullmann | Gas Production, 1. Introduction | deferred/historical | Gas identity and purity are unspecified even with 30 as a possible example. |
| 32 | Ullmann | Gas Production, 2. Processes | operation lead | Compare syngas conditioning steps against [#1305](1305-coal-gasification.md). |
| 33 | Ullmann | Gas Production, 5. Examples of Complex Gas Production Plants | deferred/historical | Separate gas products from shared utilities before matching a plant to 30. |
| 34 | Ullmann | High-Temperature Materials | linked issue | [#1154](1154-refractory-bricks.md) — Refractory bricks narrow the service requirement to one lining product. |
| 35 | Ullmann | Hydrocarbons | linked issue | [#1127](1127-n-hexane-aliphatic-solvents.md) — Extraction-grade hexane represents one aliphatic fraction. See 36 and 92. |
| 36 | Kirk-Othmer | Hydrocarbons | deferred/historical | Distinguish a pure compound from a refinery cut before extending 35. See 82. |
| 37 | Ullmann | Imaging Technology | linked issue | [#1616](1616-photographic-film-paper.md) — Silver halide film supplies one imaging medium. |
| 38 | Ullmann | Imaging Technology, 1. Introduction | deferred/historical | Select a recording medium before combining film in 37 with inks in 40. |
| 39 | Ullmann | Imaging Technology, 2. Copying and Nonimpact Printing Processes | deferred/historical | A toner grade or ink formulation would distinguish consumable manufacture from copying. |
| 40 | Ullmann | Imaging Technology, 3. Imaging in Graphic Arts | linked issue | [#1221](1221-printing-inks.md) — Black news ink covers one printing consumable. |
| 41 | Ullmann | Imaging Technology, 4. Imaging for Electronics | linked issue | [#1347](1347-printing-photoresists.md) — Positive liquid photoresist covers one patterning material. |
| 42 | Ullmann | Imaging Technology, 5. Photochemical Machining | operation lead | Investigate selective etching separately from resist preparation in 41. |
| 43 | Ullmann | Metallurgy | linked issue | [#982](982-ferroalloys.md) — Ferrosilicon production covers one alloy addition. See 44 and 74. |
| 44 | Kirk-Othmer | Metallurgy | linked issue | [#1194](1194-nickel-metal-and-alloys.md) — Nickel cathode refining narrows 43 to a nonferrous product. See 74. |
| 45 | Ullmann | Nonlinear Optics | out of scope | Optical response alone specifies neither a material nor a synthesis. |
| 46 | Ullmann | Polymers, Biobased Structural | deferred/historical | Verify feedstock origin and structural application for the PA11 lead in [#1508](1508-polyamide-11.md). See 84. |
| 47 | Ullmann | Polymers, Biodegradable | linked issue | [#1144](1144-polylactic-acid.md) — Lactide polymerisation gives a PLA lead. Degradation conditions remain unresolved. See 84. |
| 48 | Ullmann | Polymers, Electrically Conducting | linked issue | [#1313](1313-conducting-polymers.md) — Polyaniline hydrochloride powder defines one conductive grade. See 84. |
| 49 | Ullmann | Polymers, High-Temperature | deferred/historical | Check the service requirement against the HBA/HNA copolyester in [#1512](1512-liquid-crystalline-polyesters.md). See 69. |
| 50 | Ullmann | Polymers, Molecularly Imprinted | linked issue | [#965](965-molecularly-imprinted-polymer-sorbents.md) — Chloramphenicol-selective sorbent defines a specific template. See 84. |
| 51 | Ullmann | Polyolefins | route under an existing issue | [#614](https://github.com/ChemE-as-Code/process-library/issues/614) — Coverage `polyethylene` includes the HDPE slurry example `polyethylene-1`. Coverage `polypropylene` has `polypropylene-1`. See 85. |
| 52 | Ullmann | Polysaccharides | linked issue | [#719](719-carboxymethylcellulose.md) — Sodium carboxymethylcellulose represents a cellulose derivative. See 53. |
| 53 | Kirk-Othmer | Polysaccharides | linked issue | [#727](727-starch-dextrins.md) — Maize starch conversion to yellow dextrin complements 52. |
| 54 | Ullmann | Proteins | linked issue | [#1668](1668-plant-protein-concentrates.md) — Plant protein concentrates narrow the feed class. See 55. |
| 55 | Kirk-Othmer | Proteins | linked issue | [#1669](1669-protein-hydrolysates.md) — Hydrolysates distinguish protein cleavage from concentration in 54. |
| 56 | Ullmann | Resins, Synthetic | linked issue | [#972](972-epoxy-resins.md) — Liquid bisphenol A epoxy is one resin grade. See 84. |
| 57 | Ullmann | Textile Technology | linked issue | [#1256](1256-textile-dyeing-finishing.md) — Reactive dyeing of cotton knit covers wet finishing. See 89. |
| 58 | Ullmann | Waste | linked issue | [#1130](1130-municipal-solid-waste-landfill.md) — Municipal landfill covers one disposal pathway. See 93. |
| 59 | Ullmann | Waste, 2. Life-Cycle Assessment | out of scope | Impact accounting evaluates routes such as 58 without specifying a treatment. |
| 60 | Ullmann | Waste, 4. Prevention | out of scope | Source reduction is a design objective without a named stream or recovery product. See 93. |
| 61 | Ullmann | Water | linked issue | [#1370](1370-water-desalination.md) — Seawater reverse osmosis covers desalination. See 62. |
| 62 | Kirk-Othmer | Water | linked issue | [#1117](1117-drinking-water-treatment.md) — Surface water treatment targets drinking water. Coverage `demineralised-water` and process `demineralised-water-1` address a separate quality target from 61. |
| 63 | Ullmann | Wood | linked issue | [#1168](1168-wood-based-panels.md) — Raw particleboard is one reconstituted wood product. See 64. |
| 64 | Kirk-Othmer | Wood | linked issue | [#1283](1283-biomass-energy.md) — Wood-chip cogeneration adds an energy use to 63. See 65. |
| 65 | Kirk-Othmer | Biomass Energy | linked issue | [#1283](1283-biomass-energy.md) — Steam and power from wood chips narrow biomass to the fuel in 64. |
| 66 | Kirk-Othmer | Biomaterials, Prosthetics, and Biomedical Devices | linked issue | [#1284](1284-biomaterials-prosthetics.md) — Machined polyethylene hip liners complement the ceramic heads in 9. |
| 67 | Kirk-Othmer | Copolymers | linked issue | [#1155](1155-styrene-butadiene-rubber.md) — Cold emulsion styrene-butadiene rubber supplies one monomer pair. See 49. |
| 68 | Kirk-Othmer | Elastomers, Synthetic | linked issue | [#1118](1118-ethylene-propylene-rubber.md) — Solution EPDM adds a distinct rubber family to 67. |
| 69 | Kirk-Othmer | Engineering Thermoplastics | linked issue | [#1508](1508-polyamide-11.md) — PA11 from aminoundecanoic acid covers one engineering nylon. See 46 and 49. |
| 70 | Kirk-Othmer | Fibers, Vegetable | linked issue | [#1318](1318-cotton-ginning.md) and [#1341](1341-flax-fibre-production.md) cover raw fibre isolation through cotton ginning (baled lint) and flax scutching (scutched flax fibre), respectively. See 57 for cotton finishing. See 22–26. |
| 71 | Kirk-Othmer | Fine Chemicals | linked issue | [#1393](1393-chiral-pharmaceuticals.md) — A single clopidogrel salt narrows the chiral product search in 12. See 91. |
| 72 | Kirk-Othmer | Food Additives | linked issue | [#726](726-modified-starch.md) — Use the modified starch in 28 for thickener production only. |
| 73 | Kirk-Othmer | Food Processing | linked issue | [#1160](1160-sugar.md) — Beet sugar production adds crystallisation to the food operations in 27. |
| 74 | Kirk-Othmer | Metallurgy, Extractive | linked issue | [#1194](1194-nickel-metal-and-alloys.md) — Matte-to-cathode nickel defines a feed boundary for 43–44. |
| 75 | Kirk-Othmer | Minerals Recovery and Processing | linked issue | [#794](794-lithium-recovery.md) — The separate Greenbushes section covers processing crushed ore into spodumene concentrate. The reference case produces lithium carbonate from Silver Peak brine. See 74. |
| 76 | Kirk-Othmer | Nanotechnology | linked issue | [#1097](1097-nanostructured-materials.md) — Fumed silica supplies a specific particulate product. |
| 77 | Kirk-Othmer | Nutraceuticals | linked issue | [#1665](1665-vitamin-d3.md) — Vitamin D3 is an ingredient lead for 29 and 90. |
| 78 | Kirk-Othmer | Ocean Raw Materials | deferred/historical | [#1074](1074-magnesium-compounds.md) lists seawater magnesia as a comparison route. Its intake, reagent and discharge balances remain open. See 61 for desalination. |
| 79 | Kirk-Othmer | Packaging, Containers for Industrial Materials | deferred/historical | Specify a drum or bulk container material separately from food preforms in 81. |
| 80 | Kirk-Othmer | Packaging, Converting | operation lead | Investigate carton sealing with the adhesive in 3 separately from glue formulation. |
| 81 | Kirk-Othmer | Packaging, Food | linked issue | [#1009](1009-food-packaging.md) — PET preforms in `pet-preform-1` cover an intermediate before bottle forming. |
| 82 | Kirk-Othmer | Petrochemicals, Feedstocks | deferred/historical | Choose a feed cut and conversion product before assigning the hydrocarbons in 35–36. |
| 83 | Kirk-Othmer | Petroleum, Enhanced Oil Recovery | operation lead | Screen injection and produced-fluid separation once the recovery agent is known. |
| 84 | Kirk-Othmer | Polymers | linked issue | [#972](972-epoxy-resins.md) — The epoxy example in 56 complements the specialist materials in 46–51. |
| 85 | Kirk-Othmer | Polymers, Higher Olefins | deferred/historical | Identify the higher monomer before reusing the polyethylene and polypropylene routes in 51. |
| 86 | Kirk-Othmer | Polymers, Water-Soluble | linked issue | [#999](999-polymer-flocculants.md) — PolyDADMAC solution is one flocculant grade. See 52. |
| 87 | Kirk-Othmer | Smart Materials | linked issue | [#921](921-chromogenic-materials.md) — Photochromic naphthopyran dye covers one light-responsive material. |
| 88 | Kirk-Othmer | Solvents, Industrial | linked issue | [#1127](1127-n-hexane-aliphatic-solvents.md) — Extraction hexane narrows 35 to one solvent application. See 92. |
| 89 | Kirk-Othmer | Textiles | linked issue | [#1257](1257-textile-printing.md) — Pigment printing cotton adds a patterned finish to 57. |
| 90 | Kirk-Othmer | Nutraceuticals: Formulations and Commercialization | deferred/historical | Ingredient manufacture in 77 leaves dosage form and blending unspecified. See 29. |
| 91 | Kirk-Othmer | Fine Chemicals: Technology and Products | linked issue | [#1186](1186-chiral-compounds.md) — Menthol resolution gives a separation example alongside the pharmaceutical in 71. |
| 92 | Kirk-Othmer | Solvents | operation lead | Compare fractionation for the hexane cut in 88 with the broader hydrocarbon leads in 35–36. |
| 93 | Kirk-Othmer | Industrial Waste | route under an existing issue | [#595](https://github.com/ChemE-as-Code/process-library/issues/595) — Coverage `waste-incineration` and process `waste-incineration-1` give a thermal treatment lead. Verify feed acceptance separately from municipal disposal in 58. |

## Candidate gap

For optical polymers (rows 69 and 84), consider a cast polythiourethane
ophthalmic lens blank. A case-insensitive search for `polythiourethane` in
`docs/discovery/`, `processes/` and `coverage.yaml` found no match before
this page was added. The dye in row 87 addresses colour response, leaving
the lens substrate as a separate product question. No issue was opened
and no ranking changed.

## Reconciliation

Overlapping titles count once per source record, including separately listed parts.

| Disposition | Ullmann | Kirk-Othmer | Total |
| --- | ---: | ---: | ---: |
| linked issue | 34 | 30 | 64 |
| route under an existing issue | 3 | 2 | 5 |
| operation lead | 3 | 3 | 6 |
| deferred/historical | 8 | 6 | 14 |
| out of scope | 4 | 0 | 4 |
| **Total** | 52 | 41 | 93 |
