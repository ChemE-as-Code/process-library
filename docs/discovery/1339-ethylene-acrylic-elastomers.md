# Ethylene-acrylic elastomers (AEM)

[Issue #1339](https://github.com/ChemE-as-Code/process-library/issues/1339) · P3 · **Unreviewed**. Maturity is not assessed. No process ID is reserved. Discovery priority and commercial route qualification remain OPEN.

## Product and route choice

Use **1,000 kg of finished raw gum at the plant gate** (issue basis). The reference grade is DuPont's historical Vamac DP dipolymer [A, B]. On a dry polymer basis the reported 41 wt% ethylene and 59 wt% methyl acrylate (MA) give **68.08 mol% ethylene and 31.92 mol% MA** of incorporated units. Calculated by dividing each mass fraction by its repeat mass and normalising, using 28.054 and 86.09 kg/kmol respectively (ASSUMED rounded masses for C2H4 and C4H6O2 from the formulas in `chemicals/chemicals.yaml`). No acid sites, fillers or curing package enter this product definition. Commercial additive content is OPEN.

[ACM brief #1548](1548-acrylate-rubber.md) excludes ethylene as a main monomer. Here ethylene supplies most repeat units. The tubular radical process in `processes/ldpe-1/README.md` offers a compression and recovery analogy. Its polyethylene product and reactor model cannot establish MA incorporation or rubber finishing.

| Candidate | Evidence and demonstrated scale |
| --- | --- |
| DP-type dipolymer, continuous high-pressure radical copolymerisation | Commercial gum identified by producer and grade [A, B]. Patent [C] permits omission of the acid monomer. Specific production site, reactor, throughput and deployment of this route for DP are OPEN. |
| Acid-functional terpolymer | Commercial Vamac G uses ethyl hydrogen maleate for cure sites [A]. Pilot autoclave demonstrated at 145 °C and 214 MPa [D]. Commercial scale for that recipe OPEN. |
| Solution polymerisation with an additional functional methacrylate | Laboratory example in a 5 L reactor at about 380 bar and 70 °C [E]. Different polymer requiring solvent recovery. Equivalent DP performance and scale-up OPEN. |

Select a stirred autoclave (ASSUMED) within the acid-optional disclosure [C], which gives 120–185 °C and approximately 186–267 MPa as printed. Use [D] only as a related pilot point. Verify pressure units against original examples before design. The key uncertainty is preferential MA consumption. Screen a well-mixed ethylene-rich feed first and compare staged MA dosing if local depletion causes composition drift. Injection locations, kinetics and sequence distribution are OPEN.

## Boundary and calculated balance

ASSUMED steady operation. Buy polymer-grade ethylene and inhibited MA. Compress fresh and recovered ethylene, pump MA, meter radical initiator and polymerise. Reduce pressure in stages, separate polymer from unreacted monomers, condense MA and return recovered feeds after a purge. Devolatilise the gum under vacuum, return captured vapours to recovery, then cool, bale and wrap. Upstream synthesis, downstream compounding, curing and external waste treatment are outside the gate.

Buy initiator and carrier, electricity, cooling and heating services, nitrogen and wrap. Transfer agent, inhibitor removal and stabiliser needs are OPEN. Gum is the sole saleable output. Send gas purge to abatement and liquid bleed to waste treatment, with no co-product credit. Uncaptured vents, condensate, cleaning effluent, spent aids, rejects and packaging waste require separate inventories. Return cooling water and reject heat. All auxiliary quantities and destinations of initiator fragments are OPEN.

The screen counts only monomer-derived mass. ASSUMED addition without mass loss, complete polymer recovery, no residual monomer in gum and complete collection of unreacted feed before bleeding **1%** of each recovered component. ASSUMED per-pass conversions of **10% ethylene and 50% MA** illustrate preferential MA uptake and the resulting compressor load. These are sensitivity inputs, independent of the patent examples.

For each component, reactor feed equals gum contribution divided by conversion. Subtract incorporation to get recovered mass, split off the bleed and recycle the remainder. Fresh makeup equals reactor feed less recycle. All entries below are calculated kg per functional unit.

| Component | Fresh | Recycle | Reactor feed | Gum | Recovered | Bleed | Loop residual | Gate residual |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Ethylene | 446.9 | 3653.1 | 4100 | 410 | 3690 | 36.9 | 0 | 0 |
| MA | 595.9 | 584.1 | 1180 | 590 | 590 | 5.9 | 0 | 0 |
| Total | 1042.8 | 4237.2 | 5280 | 1000 | 4280 | 42.8 | 0 | 0 |

Loop residual is fresh plus recycle less gum and recovered mass. Gate residual is fresh less gum and bleed. The bleed is waste before treatment, not a measured air release. Full plant closure including auxiliaries remains OPEN.

## Library interfaces

Checked against `processes/`, `lci/mappings.yaml` and `lci/open/`.

| Purchase | Foreground and open inventory findings |
| --- | --- |
| Ethylene | `ethylene-1/lca/dataset.yaml`, `product:ETHYLENE`. Shared key `ethylene` points there and `lci/open/chemicals-tier0.yaml` references the producer. |
| MA | `acrylate-esters-1/README.md` confirms the methyl case. Use `lca/datasets/*-methyl.yaml` within that process and `product:PRODUCT`. The default case makes butyl acrylate. `lci/open/coverage/candidates.yaml` records coverage. No dedicated shared methyl acrylate mapping found. Check inhibitor compatibility. |
| Ethyl hydrogen maleate (terpolymer only) | No dedicated producer, shared mapping or open inventory found under this name or monoethyl maleate. Purchase and source separately if selected. |
| Initiator and carrier | Exact formulation OPEN. Defer matching to a producer or background inventory until specified. |

Before a process entry obtain grade specifications, site evidence, continuous feed and conversion measurements, phase splits, purge composition, finishing losses, utility and waste records. Heat of polymerisation is **OPEN** pending copolymer calorimetry. Compression power is **OPEN** pending throughput, suction and recycle pressures, real-gas properties, stage efficiencies and intercooling conditions.

## Source register

Public patent passages consulted through indexed excerpts. Only factual observations are used. No patent text, artwork or tables are reproduced and no right to practise a patent is inferred.

- A — [US20050020775](https://patents.google.com/patent/US20050020775/en), comparative examples C1 and C2, commercial grade identities.
- B — [CA2984353A1](https://patents.google.com/patent/CA2984353A1/en), examples, materials entry for Vamac DP, composition.
- C — [EP1896514B1](https://patents.google.com/patent/EP1896514B1/en), process description covering optional acid derivative and continuous feeds, operating envelope.
- D — [US7608675B2](https://patents.google.com/patent/US7608675B2/en), pilot autoclave example with ethyl hydrogen maleate, scale and conditions.
- E — [US20180118866A1](https://patents.google.com/patent/US20180118866A1/en), examples on copolymer preparation, solution experiment with SR550 and ethylene.
- Bibliographic leads only from the issue, chapters not independently read. [Kirk-Othmer](https://doi.org/10.1002/0471238961), *Ethylene-Acrylic Elastomers*, chapter DOI, edition and sections OPEN. [Ullmann, Rubber, 6](https://doi.org/10.1002/14356007.o23_o03), original edition per issue, sections 1.1 and 1.2 flagged for grade and production context. Verification of shared EVA plant operation remains OPEN. No encyclopedia design data used.
