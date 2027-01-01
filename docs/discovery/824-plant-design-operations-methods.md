# Plant design, operations and engineering methods

**P3 · Unreviewed · 2027-01-01**  
[Issue #824](https://github.com/ChemE-as-Code/process-library/issues/824) supplies 65 titles for
[inventory #174](https://github.com/ChemE-as-Code/process-library/issues/174).
Only absorption identifies a specific unit operation. Plant growth regulators warrant a separate product search.
The other 63 titles describe methods, disciplines or plant concerns that can span routes.

This screen uses encyclopedia title metadata only. Chapter scope and edition remain **OPEN** for every row.
Industrial or laboratory scale requires evidence for a concrete product and route.
File links illustrate library practice only. Row numbers follow the issue within each encyclopedia.
Series references point to other rows and each listed title counts once.

## [Ullmann](https://doi.org/10.1002/14356007)

| ID | Title | Disposition | Reason |
| --- | --- | --- | --- |
| U01 | Absorption, 2. Design of Systems and Equipment | Operation lead | Match the gas and solvent before selecting equipment. [Acetic acid vent scrubbing][abs] uses methanol in T-101. |
| U02 | Biotechnology, 5. Monitoring and Modeling of Bioprocesses | Out of scope | Monitoring leaves the organism, conversion and product unspecified. |
| U03 | Chemical Plant Design and Construction | Out of scope | Project delivery spans routes. The [air separation design][design] illustrates equipment and plot decisions. |
| U04 | Chemical Products: Safety Regulations | Out of scope | Product compliance depends on substance and jurisdiction. |
| U05 | Computational Fluid Dynamics | Out of scope | A flow solver needs a physical domain and duty. See K17. |
| U06 | Design of Experiments | Out of scope | Experimental planning leaves factors and response unspecified. See K02. |
| U07 | Mathematical Modeling | Out of scope | Model formulation depends on the system, as in the [methanol equilibrium model][reactor]. |
| U08 | Mathematics in Chemical Engineering | Out of scope | Mathematical tools span balances and design calculations across products. |
| U09 | Microreactors – Modeling and Simulation | Out of scope | Reactor geometry alone leaves the reaction and throughput open. |
| U10 | Model Reactors and Their Design Equations | Out of scope | A reactor model needs a conversion basis. The [methanol converter][reactor] uses an equilibrium approach. |
| U11 | Molecular Dynamics Simulation | Out of scope | Molecular trajectories alone define no bulk processing step. |
| U12 | Molecular Modeling | Out of scope | Molecular representation leaves the target property open. See K04. |
| U13 | Occupational Health and Safety | Out of scope | Worker protection spans operations. See U19 for the corresponding safety chapter. |
| U14 | Oil and Gas, 9. Health, Safety, Environmental and Economic Aspects | Out of scope | Sector-wide assessment leaves the extraction or refining step open. |
| U15 | Pilot Plants | Out of scope | A facility label supplies neither a test route nor scale evidence. See K06. |
| U16 | Plant and Process Safety | Out of scope | Parent of U17–U24. The [draft compressor HAZOP][hazop] illustrates a specific hazard study. |
| U17 | Plant and Process Safety, 1. Introduction | Out of scope | Entry point to U16 without a defined hazard scenario. |
| U18 | Plant and Process Safety, 2. Hazardous Materials and Process Conditions | Out of scope | U16 hazard identification depends on service, as in the [oxygen service decisions][design]. |
| U19 | Plant and Process Safety, 3. Occupational Hazards and Personnel Protection | Out of scope | U16 worker exposure concerns depend on the task and material. |
| U20 | Plant and Process Safety, 4. Chemical Process Safety Regulation | Out of scope | U16 regulatory applicability requires a location and facility basis. |
| U21 | Plant and Process Safety, 5. Engineered Safety Measures | Out of scope | U16 safeguards depend on failure cases. See the [preliminary relief cases][design]. |
| U22 | Plant and Process Safety, 7. Risk Calculations | Out of scope | U16 risk assessment needs scenario data. The [proposed risk matrix][risk] illustrates qualitative grading only. |
| U23 | Plant and Process Safety, 8. Management of Safety in the Chemical and Petrochemical Industry | Out of scope | U16 organisational responsibility extends across plant units. |
| U24 | Plant and Process Safety, 9. Risk Communication | Out of scope | U16 communication concerns how findings reach affected people. |
| U25 | Plant Growth Regulators | Deferred/historical | Product family. Like [#833 K03](833-regulation-management-reference.md), seek a named plant active and synthesis or isolation route. K02 there concerns animal actives and distinguishes manufacture from feed use. |
| U26 | Polymerization Processes, 2. Modeling of Processes and Reactors | Out of scope | Reactor modeling leaves monomer, polymer grade and reaction pathway open. |
| U27 | Process Control Engineering | Out of scope | Loop objectives depend on the plant. See [oxygen delivery control][control] and K09. |
| U28 | Process Intensification, 4. Plant Level | Out of scope | Evaluating a redesign requires a baseline flowsheet and proposed change. |
| U29 | Process Systems Engineering, 1. Introduction | Out of scope | Overview of the field named in K16 and developed under U30–U36. |
| U30 | Process Systems Engineering, 2. Modeling and Simulation | Out of scope | K16 modeling requires a flowsheet. The [DWSIM specification][sim] identifies the excluded cooler. |
| U31 | Process Systems Engineering, 3. Mathematical Programming (Optimization) | Out of scope | K16 optimization leaves the objective and feasible decisions open. |
| U32 | Process Systems Engineering, 5. Process Dynamics, Control, Monitoring, and Identification | Out of scope | K16 control needs measured variables. See the [refrigeration balance loops][control]. |
| U33 | Process Systems Engineering, 6. Cyberinfrastructure and Decision Support Systems | Out of scope | K16 computing infrastructure can support decisions across many plants. |
| U34 | Process Systems Engineering, 7. Abnormal Events Management and Process Safety | Out of scope | K16 upset response depends on a deviation. See the [low-level pump trip][trip]. |
| U35 | Process Systems Engineering, 8. Plant Operation, Integration, Planning, Scheduling, and Supply Chain | Out of scope | K16 planning spans assets. The [operating narrative][modes] lists modes for individual units. |
| U36 | Process Systems Engineering, 9. Domain Engineering | Out of scope | K16 domain methods leave the particular system to be represented open. |
| U37 | Transport Phenomena | Out of scope | Parent of U38–U41. A transport mechanism can occur in many operations. |
| U38 | Transport Phenomena, 1. Foundations | Out of scope | U37 fundamentals leave the driving force and physical boundary open. |
| U39 | Transport Phenomena, 2. Transport in Compositionally Uniform Systems | Out of scope | U37 composition uniformity constrains the model without selecting equipment. |
| U40 | Transport Phenomena, 3. Transport in Multicomponent Systems | Out of scope | U37 mixture transport needs a species and phase basis, as in [vent scrubbing][abs]. |
| U41 | Transport Phenomena, 4. Macroscopic Systems | Out of scope | U37 bulk balances require a defined control volume. |
| U42 | Visualization Techniques in Process Engineering | Out of scope | Display methods depend on the underlying design. See the [3D layout documentation][layout]. |

## [Kirk-Othmer](https://doi.org/10.1002/0471238961)

| ID | Title | Disposition | Reason |
| --- | --- | --- | --- |
| K01 | Computer-Aided Chemical Engineering | Out of scope | Software supports multiple design tasks including [flowsheet simulation][sim]. |
| K02 | Design of Experiments | Out of scope | As in U06, the experimental method leaves the process under study open. |
| K03 | Maintenance | Out of scope | Servicing depends on installed equipment. See [pump isolation for maintenance][design]. |
| K04 | Molecular Modeling | Out of scope | Like U12, the method names no molecule or production target. |
| K05 | Nuclear Power Facilities, Safety | Out of scope | Facility safety leaves fuel processing and waste treatment routes unspecified. |
| K06 | Pilot Plants | Out of scope | Like U15, the facility type gives no product-specific trial evidence. |
| K07 | Plant Layout | Out of scope | Equipment placement follows the design basis. See the [air separation plot areas][site]. |
| K08 | Plant Location | Out of scope | Siting requires local evidence. The [site plan][site] assumes a coastal location. |
| K09 | Process Control | Out of scope | Control maintains operating targets such as [nitrogen purity][control]. See U27. |
| K10 | Process Design | Out of scope | Design starts with a production objective, as in the [air separation flowsheet decisions][design]. |
| K11 | Process Integration Technology | Out of scope | Integration links existing duties. The [condenser-reboiler][design] couples two columns. |
| K12 | Safety | Out of scope | The broad heading leaves the hazard open. A [draft HAZOP][hazop] narrows it to compression and precooling. |
| K13 | Thermodynamics | Out of scope | Property methods apply across routes. See the [Peng–Robinson selection][sim]. |
| K14 | Transport Phenomena for Chemical Reactor Design | Out of scope | Reactor transport needs a reaction and geometry. Compare U37–U41. |
| K15 | Reliability | Out of scope | Availability depends on failure modes and backup arrangements such as [supply from storage][control]. |
| K16 | Process Systems Engineering | Out of scope | Broad counterpart to Ullmann U29–U36, a separate record across encyclopedias. |
| K17 | Computational Fluid Dynamics | Out of scope | As in U05, no vessel, fluid or flow boundary is specified. |
| K18 | Smart Manufacturing | Out of scope | Digital manufacturing leaves the physical transformation unspecified. |
| K19 | Safety Instrumented Systems | Out of scope | Protection functions depend on hazards. The [interlock list][trip] documents trips without establishing safety integrity certification. |
| K20 | Plant Safety | Out of scope | Plant safeguards depend on equipment inventories. See [relief screening][design] and U16. |
| K21 | Maintenance Management | Out of scope | Planning maintenance across assets differs from the individual service tasks in K03. |
| K22 | Chemical Process Design | Out of scope | A design discipline spans many chemistry choices. See the [converter model decision][reactor] and K10. |
| K23 | Energy Management: Optimization Strategy | Out of scope | Choosing energy targets requires a utility baseline and operating constraints. |

## Reconciliation

| Disposition | Ullmann | Kirk-Othmer | Total |
| --- | ---: | ---: | ---: |
| Linked issue | 0 | 0 | 0 |
| Route under an existing issue | 0 | 0 | 0 |
| Operation lead | 1 | 0 | 1 |
| Deferred/historical | 1 | 0 | 1 |
| Out of scope | 40 | 23 | 63 |
| **Total** | **42** | **23** | **65** |

[abs]: https://github.com/ChemE-as-Code/process-library/blob/main/processes/acetic-acid-1/DESIGN.md
[reactor]: https://github.com/ChemE-as-Code/process-library/blob/main/processes/methanol-1/DESIGN.md
[design]: https://github.com/ChemE-as-Code/process-library/blob/main/processes/asu-1/DESIGN.md
[hazop]: https://github.com/ChemE-as-Code/process-library/blob/main/processes/asu-1/safety/hazop/H-01/study.yaml
[risk]: https://github.com/ChemE-as-Code/process-library/blob/main/processes/asu-1/safety/risk-matrix.yaml
[control]: https://github.com/ChemE-as-Code/process-library/blob/main/processes/asu-1/control/philosophy.md
[trip]: https://github.com/ChemE-as-Code/process-library/blob/main/processes/asu-1/control/cause-effect.yaml
[sim]: https://github.com/ChemE-as-Code/process-library/blob/main/processes/asu-1/process/simulation.yaml
[modes]: https://github.com/ChemE-as-Code/process-library/blob/main/processes/asu-1/process/narrative.md
[layout]: https://github.com/ChemE-as-Code/process-library/blob/main/processes/asu-1/layout/README.md
[site]: https://github.com/ChemE-as-Code/process-library/blob/main/processes/asu-1/layout/site-plan.yaml
