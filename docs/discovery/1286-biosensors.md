# Biosensors — electrochemical glucose test strips

[Issue #1286](https://github.com/ChemE-as-Code/process-library/issues/1286) · P3 · Discovery only

The saleable product is a sealed vial of disposable enzyme-based glucose strips for a separate meter. **Functional unit** — 1,000 released strips at the factory gate, including primary packaging. Roche reports approximately **5.2 billion strips per year** at Indianapolis [1]. That establishes volume for the product family. Deployment of the specific combination of printing and converting steps below remains **OPEN**.

## Choice of manufacturing route

| Candidate | Decision and manufacturing distinction |
| --- | --- |
| Electrochemical glucose strip | Select. Repeated electrode patterns and reagent deposits on a common web give a countable product and identifiable scrap streams [2, 3]. |
| Lateral-flow strip | Separate variant requiring porous membrane, pads and capture-line deposition. |
| Optical glucose strip | Separate readout variant with a colour-forming layer in place of the printed electrode pair. |
| Continuous glucose monitor | Separate assembled product with a sensing element, housing and electronics. Strip counts cannot represent device output. |

Keep the enzyme-coated disposable and its conversion losses here. Reserve the broader transducer platforms, general chemical probes and reusable instrumentation for [#1185, Chemical and Biochemical Sensors](https://github.com/ChemE-as-Code/process-library/issues/1185). Exclude a second inventory of this strip there.

## Factory boundary

The proposed line combines the printed stack in [2] with web handling and separation concepts in [3]. The latter illustrates a gold conductor. This screen uses silver and carbon throughout the electrode printing stage.

| Stage | Inside the gate | Purchased or outside |
| --- | --- | --- |
| Electrodes | Unwind polyester, screen-print silver tracks then carbon contacts and working electrode, dry between passes, print and cure dielectric mask. | Buy PET film and formulated conductive and dielectric inks. Film extrusion, metal refining and ink production stay upstream. |
| Reagent | Mix purchased glucose oxidase and potassium ferricyanide mediator into aqueous vehicle, deposit over the exposed working area and dry. | Buy enzyme, mediator, binder, buffer and water. Exclude fermentation and reagent synthesis. |
| Conversion | Laminate adhesive spacer and cover film, trim edges, die-cut strips and inspect registration and continuity. | Buy spacer stock and cover. Exclude meter production and calibration. |
| Release | Count accepted strips into purchased vials, close, label and release. | Buy closures, desiccant and labels. Exclude secondary packing, distribution, use and disposal. |

No saleable co-product or recovery credit is assumed. Segregate clean web offcuts from printed rejects and ink residues for waste handling. Release liners, spent wipes, wash liquor and dryer vapours also leave the boundary. Silver recovery, exhaust treatment and final waste destinations are **OPEN**.

## Screening balance per functional unit

**ASSUMED** scenario for testing the arithmetic only. Use a 30 × 5 mm footprint, 5% edge trim by incoming base area, 2% rejects by cut count and 50 strips per vial. Assume rectangular nesting with no other cutting loss and trim margins free of print. All actual yields, dimensions and fill counts are **OPEN**. Fractional counts are long-run averages.

| Base web and packaging | *Calculated* |
| --- | ---: |
| Cut count | 1,000 / 0.98 = 1,020.408 strips |
| Rejects | 1,020.408 − 1,000 = 20.408 strips |
| Incoming base web | 1,000 × 0.000150 / (0.98 × 0.95) = 0.161117 m² |
| Edge trim | 0.161117 × 0.05 = 0.008056 m² |
| Base in rejected laminates | 20.408 × 0.000150 = 0.003061 m² |
| Base in released strips | 0.161117 − 0.008056 − 0.003061 = 0.150000 m² |
| Vials and matching closures | 1,000 / 50 = 20 sets |

For a measured base weight of *b* g/m², multiply each area by *b* to obtain grams. Only the base area closes here. **OPEN** before a mass or energy inventory — obtain roll weights and startup scrap, spacer cutout and liner weights, wet and dry coat loads by pass, ink transfer losses, packaging tare, dryer utilities and lot rejection records. Rejected strips carry all applied layers.

## Library supply

- `pet-1` supplies a bottle-grade resin reference. Film-grade qualification and conversion to polyester web have no matched producer.
- `carbon-black-1` offers a possible ink ingredient pending conductivity and formulation data. No matched producer covers conductive carbon ink, silver metal or silver paste.
- [Enzyme production](969-enzyme-production.md) considers liquid cellulase. It offers fermentation context only. Glucose oxidase, potassium ferricyanide and finished reagent ink lack matched producers. Keep these purchases external.

## Source register

Locators refer to unpaginated HTML. Only independently worded facts and original calculations are used.

| Source | Page locator and reuse basis |
| --- | --- |
| [1. Roche US, Indianapolis investment announcement (2025)](https://diagnostics.roche.com/us/en/news-listing/2025/roche-announces-550-million-investment-to-expand-its-indianapolis-diagnostics-manufacturing-hub.html) | Site profile paragraph on annual Accu-Chek output. Public producer figure for existing production only. |
| [2. US6241862B1](https://patents.google.com/patent/US6241862B1/en) | Examples 7–8, description accompanying Fig. 10A–D. Public patent facts on enzyme, mediator, substrate and print sequence. |
| [3. CA2530297C](https://patents.google.com/patent/CA2530297C/en) | Description of roll coating, layer list preceding storage discussion and text accompanying Figs. 13–14. Public patent facts on web construction and cutting only. |
| [4. Kirk-Othmer](https://doi.org/10.1002/0471238961), Biosensors | [Bibliographic record](https://www.researchgate.net/publication/289915843_Biosensors) lists [chapter DOI](https://doi.org/10.1002/0471238961.0209151916090520.a01.pub2). Metadata only. **OPEN** — verify edition, sections and pages against the publisher. No chapter content or design values used. |
