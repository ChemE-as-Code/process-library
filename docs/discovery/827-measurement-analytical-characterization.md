# Measurement, analytical chemistry and characterization

**Unreviewed** · P3 · Title inventory dated 2027-01-01 for
[#827](https://github.com/ChemE-as-Code/process-library/issues/827), sorted by the categories of the
[inventory #174](https://github.com/ChemE-as-Code/process-library/issues/174).

**None of the 108 records calls for a new process entry.** 97 are methods or background and out of scope.
Two already have a discovery brief, two name a production operation, and seven are deferred until a
product or duty is named.

Only titles were read. Chapter scope and edition are **OPEN** for every record, and each
disposition is our reading of the title. A title does not establish industrial or laboratory scale.

## Titles that could name a product or an operation

| Records | Subject | What the library has | Next step |
| --- | --- | --- | --- |
| U13, U15, K24 | Sensors | [#1185](1185-chemical-biochemical-sensors.md) covers a refillable glass pH probe and sets metal-oxide gas sensors aside | Continue U13 in #1185. Take up U15 or K24 only for another named device |
| K03 | Biosensors | [#1286](1286-biosensors.md) covers electrochemical glucose strips | Continue in #1286 |
| U53 | Preparative chromatography | Protein A capture and two polishing steps in [`monoclonal-antibody-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/monoclonal-antibody-1/README.md), two steps in [`cyanocobalamin-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/cyanocobalamin-1/process.yaml) | Treat as a unit operation of a host process. Mixture and duty **OPEN** |
| U31, K06 | Affinity chromatography | `monoclonal-antibody-1` uses it. [#1174](1174-bioprocess-chromatography-media.md) covers making the Protein A medium, a separate product | Check whether the chapters describe production or analysis |
| U17 | Reaction and chromatographic separation in one unit | No process found. The simulated moving bed in [`p-xylene-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/p-xylene-1/README.md) only separates, and isomerisation is a separate step | Find a named reaction with a documented plant. Both **OPEN** |
| U18 | Corrosion protection | [#931](931-corrosion.md) covers an inhibitor, [#1246](1246-steel-surface-coating.md) covers galvanising and coil coating | Take up for a protection method outside these two |
| U20 | Analytical enzymes | #1286 buys glucose oxidase and finds no producer in the library. [#969](969-enzyme-production.md) covers cellulase | Name an enzyme and grade |
| K22 | Radiolabelled products | No match sought without a named product | Name a nuclide or compound |

The other chromatography titles (U12, U27–U30, K05, K07, K08) do not
mention production, so they are not counted as preparative separations.

## Ullmann’s Encyclopedia of Industrial Chemistry

Records follow the order of the issue. Source: [Ullmann](https://doi.org/10.1002/14356007).

| Record | Title | Disposition | Reason |
| --- | --- | --- | --- |
| U01 | Activation Analysis | Out of scope | Elemental analysis by induced radioactivity. |
| U02 | Air, 5. Emission Measurements | Out of scope | Measures a release. Abatement has its own briefs, [#1337](1337-air-emission-control.md) and [#1372](1372-air-pollution-control-methods.md). |
| U03 | Analytical Chemistry: Purpose and Procedures | Out of scope | Discipline overview. |
| U04 | Analytical Voltammetry and Polarography | Out of scope | Electroanalytical method. Overlaps K11. |
| U05 | Atomic Spectroscopy | Out of scope | Elemental analysis. Parent title of the series U06–U11. |
| U06 | Atomic Spectroscopy, 1. General | Out of scope | Series part, as U05. |
| U07 | Atomic Spectroscopy, 2. Absorption Spectrometry | Out of scope | Series part, as U05. |
| U08 | Atomic Spectroscopy, 3. Emission Spectrometry | Out of scope | Series part, as U05. Possible overlap with K31. |
| U09 | Atomic Spectroscopy, 4. Mass Spectrometry | Out of scope | Series part, as U05. Possible overlap with K31. |
| U10 | Atomic Spectroscopy, 5. Fluorescence Spectrometry | Out of scope | Series part, as U05. |
| U11 | Atomic Spectroscopy, 6. Laser-Enhanced Ionization Spectrometry | Out of scope | Series part, as U05. |
| U12 | Basic Principles of Chromatography | Out of scope | Principles only. No separation duty in the title. |
| U13 | Chemical and Biochemical Sensors | Linked issue | [#1185](1185-chemical-biochemical-sensors.md) cites this title and selects a glass pH probe. |
| U14 | Chemical and Biochemical Sensors, 1. Fundamentals | Out of scope | Principles behind U13. Adds no device to #1185. |
| U15 | Chemical and Biochemical Sensors, 2. Applications | Deferred/historical | Uses of sensors, device not named. Compare a named device with #1185 and [#1286](1286-biosensors.md) first. |
| U16 | Chemical Plants: Performance Measurement of Processes | Out of scope | Evaluates a plant that already exists. |
| U17 | Chromatographic Reactors | Operation lead | Names a plant unit that reacts and separates. See [below](#titles-that-could-name-a-product-or-an-operation). |
| U18 | Corrosion, 3. Corrosion Protection and Testing | Deferred/historical | Testing is a method, protection could be a product or a coating step. Neither is named. |
| U19 | Electron Paramagnetic Resonance Spectroscopy | Out of scope | Spectroscopic method. Overlaps U44. |
| U20 | Enzymes, 7. Enzymes in Analysis | Deferred/historical | Enzymes used as reagents. An analytical enzyme could be a product, but none is named. |
| U21 | Fertilizers, 5. Analysis, Transport, Application | Out of scope | Quality control and steps after the factory gate. |
| U22 | Fibers, 16. Testing and Analysis | Out of scope | Product testing. Same subject as U23 under another part number. |
| U23 | Fibers, 6. Testing and Analysis | Out of scope | Product testing. See U22. |
| U24 | Gas Production, 6. Analysis and Quality Control | Out of scope | Checks a gas made elsewhere. |
| U25 | Infrared and Raman Spectroscopy | Out of scope | Spectroscopic method. Overlaps K14. |
| U26 | Laser Analytical Spectroscopy | Out of scope | Spectroscopic method. |
| U27 | Liquid Chromatography | Out of scope | No preparative duty in the title. Parent title of U28–U31. |
| U28 | Liquid Chromatography, 1. Fundamentals, History, Instrumentation, Materials | Out of scope | Series part, as U27. “Materials” does not name a packing product. |
| U29 | Liquid Chromatography, 2. Methods, Programmed and Coupling Techniques | Out of scope | Series part, as U27. |
| U30 | Liquid Chromatography, 3. Supercritical Fluid Chromatography | Out of scope | Series part, as U27. No preparative duty in the title. |
| U31 | Liquid Chromatography, 4. Affinity Chromatography | Deferred/historical | Used in production as well as analysis, and the title does not say which. Same subject as K06. |
| U32 | Mass Spectrometry | Out of scope | Analytical method. Same title as K16. |
| U33 | Mechanical Properties and Testing of Metallic Materials | Out of scope | Material testing. |
| U34 | Microscopy | Out of scope | Imaging method. Same title as K17. |
| U35 | Mössbauer Spectroscopy | Out of scope | Spectroscopic method. |
| U36 | Nondestructive Testing | Out of scope | Inspection of finished parts. Parent title of U37–U43, overlaps K18. |
| U37 | Nondestructive Testing, 1. General | Out of scope | Series part, as U36. |
| U38 | Nondestructive Testing, 2. Radiography | Out of scope | Series part, as U36. |
| U39 | Nondestructive Testing, 3. Ultrasonics | Out of scope | Series part, as U36. |
| U40 | Nondestructive Testing, 4. Thermography | Out of scope | Series part, as U36. |
| U41 | Nondestructive Testing, 5. Magnetic and Electromagnetic Engineering | Out of scope | Series part, as U36. |
| U42 | Nondestructive Testing, 6. Nondestructive Testing in Civil Engineering | Out of scope | Series part, as U36. |
| U43 | Nondestructive Testing, 7. Other Methods | Out of scope | Series part, as U36. |
| U44 | Nuclear Magnetic Resonance and Electron Spin Resonance Spectroscopy | Out of scope | Spectroscopic methods. Overlaps U19 and U45. |
| U45 | Nuclear Magnetic Resonance Spectroscopy | Out of scope | Spectroscopic method. See U44. |
| U46 | Oil and Gas, 5. Formation Evaluation | Out of scope | Characterises a reservoir before production. |
| U47 | Particle Size Analysis and Characterization of a Classification Process | Out of scope | Classification is a plant step, but here it is the thing being characterised. Feed and cut are not named. |
| U48 | pH Measurement and Control | Out of scope | Instrumentation inside a host process, such as loop AIC-8103 in [`penicillin-g-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/penicillin-g-1/control/loops.yaml). The probe as a product is #1185. |
| U49 | Plant and Process Safety, 6. Risk Analysis | Out of scope | Assessment method. Overlaps K13. |
| U50 | Plastics, Analysis | Out of scope | Product analysis. |
| U51 | Plastics, Properties and Testing | Out of scope | Product testing. Overlaps K20. |
| U52 | Process Systems Engineering, 4. Process and Product Synthesis, Design, and Analysis | Out of scope | Design method. “Synthesis” here means composing a flowsheet. |
| U53 | Process-Scale Chromatography | Operation lead | The only chromatography title that states a production scale. See [below](#titles-that-could-name-a-product-or-an-operation). |
| U54 | Radionuclides in Analytical Chemistry | Out of scope | Analytical use of radionuclides. Compare K22. |
| U55 | Rubber, 11. Testing | Out of scope | Product testing. Same subject as U56 under another part number. |
| U56 | Rubber, 6. Testing | Out of scope | Product testing. See U55. |
| U57 | Sample Preparation for Trace Analysis | Out of scope | Laboratory step before U68. |
| U58 | Soil, 3. Measurement and Evaluation of Soil Pollution | Out of scope | Assesses a site. Treatment has its own brief, [#1242](1242-soil-remediation.md). |
| U59 | Structure Analysis by Diffraction | Out of scope | Structure determination. |
| U60 | Surface and Thin Film Analysis, 1. General | Out of scope | Series part, as U61. Listed without the hyphen. |
| U61 | Surface and Thin-Film Analysis | Out of scope | Analyses a film, does not deposit one. Parent title of U60 and U62–U65, overlaps K26. |
| U62 | Surface and Thin-Film Analysis, 2. Electron Detection | Out of scope | Series part, as U61. |
| U63 | Surface and Thin-Film Analysis, 3. Ion Detection | Out of scope | Series part, as U61. |
| U64 | Surface and Thin-Film Analysis, 4 Photon Detection | Out of scope | Series part, as U61. Listed without the period after 4. |
| U65 | Surface and Thin-Film Analysis, 5. Scanning Probe Microscopy | Out of scope | Series part, as U61. Overlaps K02. |
| U66 | Thermal Analysis and Calorimetry | Out of scope | Measures thermal properties. |
| U67 | Toxicology, 3. Evaluation of Toxic Effects | Out of scope | Hazard assessment. Related toxicology titles are in [#833](833-regulation-management-reference.md). |
| U68 | Trace Analysis | Out of scope | Analytical method. |
| U69 | Ultraviolet and Visible Spectroscopy | Out of scope | Spectroscopic method. |
| U70 | Water, 1. Properties, Analysis and Hydrological Cycle | Out of scope | Properties and analysis, no treatment step. Same title as U71 except for a comma. |
| U71 | Water, 1. Properties, Analysis, and Hydrological Cycle | Out of scope | See U70. |
| U72 | X-Ray Fluorescence Spectrometry | Out of scope | Elemental analysis. |

## Kirk-Othmer Encyclopedia of Chemical Technology

Source: [Kirk-Othmer](https://doi.org/10.1002/0471238961).

| Record | Title | Disposition | Reason |
| --- | --- | --- | --- |
| K01 | Advanced Materials, Economic Evaluation | Out of scope | Costing method. Material not named. Compare K10. |
| K02 | Atomic Force Microscopy?AFM | Out of scope | Imaging method. The “?” is as supplied. Overlaps U65. |
| K03 | Biosensors | Linked issue | [#1286](1286-biosensors.md) cites this title and selects glucose test strips. |
| K04 | Chemiluminescence, Analytical Applications | Out of scope | Analytical use, stated in the title. |
| K05 | Chromatography | Out of scope | General title with no separation duty. |
| K06 | Chromatography, Affinity | Deferred/historical | As U31. Scale and purpose are not stated. |
| K07 | Chromatography, Gas | Out of scope | No preparative duty in the title. |
| K08 | Chromatography, Liquid | Out of scope | No preparative duty in the title. Overlaps U27. |
| K09 | Dimensional Analysis | Out of scope | Mathematical method, not a chemical analysis. |
| K10 | Economic Evaluation | Out of scope | Costing method. |
| K11 | Electroanalytical Techniques | Out of scope | Analytical methods. Overlaps U04. |
| K12 | Flow Measurement | Out of scope | Instrumentation inside a host process. |
| K13 | Hazard Analysis and Risk Assessment | Out of scope | Assessment method. Overlaps U49. |
| K14 | Infrared Spectroscopy | Out of scope | Spectroscopic method. Overlaps U25. |
| K15 | Kinetic Measurements | Out of scope | Obtains rate data. Reaction not named. |
| K16 | Mass Spectrometry | Out of scope | Analytical method. Same title as U32. |
| K17 | Microscopy | Out of scope | Imaging method. Same title as U34. |
| K18 | Nondestructive Evaluation | Out of scope | Inspection of finished parts. Overlaps U36. |
| K19 | Particle Size Measurement | Out of scope | Characterisation method. Same subject as K36. |
| K20 | Plastics Testing | Out of scope | Product testing. Overlaps U51. |
| K21 | Pressure Measurement | Out of scope | Instrumentation inside a host process. |
| K22 | Radioactive Tracers | Deferred/historical | A tracer could be a manufactured radiolabelled product, but no nuclide or compound is named. |
| K23 | Rheology and Rheological Measurements | Out of scope | Measures flow properties. |
| K24 | Sensors | Deferred/historical | Broad device family, device not named. Compare a named device with #1185 and #1286 first. |
| K25 | Spectroscopy | Out of scope | Family overview of spectroscopic methods. |
| K26 | Surface and Interface Analysis | Out of scope | Analytical methods. Overlaps U61. |
| K27 | Synthetic Organic Chemicals, Economic Evaluation | Out of scope | Costing method. Chemical not named. Compare K10. |
| K28 | Temperature Measurement | Out of scope | Instrumentation inside a host process. |
| K29 | Kinetic Measurements in Heterogeneous Catalysis | Out of scope | Obtains rate data. Narrower than K15. |
| K30 | Flow Measurement of Powders and Bulk Solids | Out of scope | Instrumentation inside a host process. Narrower than K12. |
| K31 | Inductively Coupled Plasma Spectrometry | Out of scope | Elemental analysis. Compare U08 and U09. |
| K32 | Methods in Flavor and Fragrance Analysis | Out of scope | Analyses a product. Production of one fragrance material is in [#998](998-flavours-fragrances.md). |
| K33 | Analytical Chemistry in the Life Sciences and Medicine | Out of scope | Analytical methods by field of use. |
| K34 | Pinch Analysis for Energy Optimization | Out of scope | Heat-integration method, already applied in [`p-xylene-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/p-xylene-1/DESIGN.md). |
| K35 | Three-Dimensional Electron Microscopy | Out of scope | Imaging method. Narrower than K17. |
| K36 | Size Measurement of Particles | Out of scope | Characterisation method. See K19. |

## Reconciliation

The issue states 108 records and its list holds 108: 72 from Ullmann and 36 from Kirk-Othmer.
Repeated and overlapping titles are cross-referenced above and each counted once as a source
record. Whether they are revisions of the same chapter is **OPEN**. Deferred records lack a named
product or duty. None is classed as historical.

| #174 disposition | Ullmann | Kirk-Othmer | Total |
| --- | ---: | ---: | ---: |
| Linked issue | 1 | 1 | 2 |
| Route under an existing issue | 0 | 0 | 0 |
| Operation lead | 2 | 0 | 2 |
| Deferred/historical | 4 | 3 | 7 |
| Out of scope | 65 | 32 | 97 |
| **Total** | **72** | **36** | **108** |
