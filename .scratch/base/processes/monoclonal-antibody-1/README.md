# Monoclonal antibody by CHO fed-batch culture (concept)

A concept design of a small single-use biopharmaceutical plant that makes a generic IgG1
monoclonal antibody: four 500 L CHO fed-batch bioreactors in staggered mode and one downstream
train with Protein A capture, low-pH virus inactivation, two polishing chromatography steps,
virus filtration, ultrafiltration and diafiltration and formulation into a bulk drug substance.
It is the library's first biopharmaceutical entry. Issue
[#572](https://github.com/ChemE-as-Code/process-library/issues/572).

**Not a validated process.** This is an open concept study built from two open-access papers and
a long list of engineering assumptions. It is not a GMP process: there is no cell line, no
medium recipe, no resin or membrane selection, no hold-time or cleaning validation, no product
quality model (aggregates, charge and glycan variants, leached Protein A, endotoxin) and no
virus-clearance claim. `DESIGN.md` records every decision, its source and what it assumes, and
the entry has not been reviewed by a bioprocess engineer yet.

## The process

| | |
|---|---|
| Culture | Chemically defined medium, seed train of 15 d, fed batch of 14 d at 310.15 K and pH 7.0 in a 500 L single-use bioreactor, harvest titre 6.6 g/L |
| Campaign | 4 production bioreactors in staggered mode, 60 batches in 8040 h, one batch every 134 h, 2 d on the downstream train |
| Harvest | Hermetic disc-stack centrifuge (92 % of the antibody) and depth filtration (95 %) |
| Capture | Protein A affinity chromatography, 50 L column, 4 cycles, 15 g/L binding capacity (90 %) |
| Virus inactivation | pH 3.5 for 60 min, neutralised with 1 M Tris (99 %) |
| Polishing | Cation exchange, bind and elute, 65 L (90 %); anion exchange in flow-through, 10 L (95 %) |
| Virus filtration | 20 nm parvovirus-retentive filter (98 %) |
| UF/DF and formulation | 30 kDa membrane, 7 diavolumes against 20 mM histidine, 8 % sucrose, 0.02 % polysorbate 80 (97 %), sterile filtration and filling (98 %) |
| Overall | 62.0 % of the antibody in the harvest, 2.05 kg per batch, 123 kg a year |

## Numbers worth knowing

- **The product is the small stream.** 2.05 kg of antibody per batch leave in 48.27 kg of
  formulated drug substance (42.4 g/kg), against 6.3 t of water for injection, 5305 L of
  chromatography buffers and 502 L of formulation buffer per batch.
- **3082 kg of water for injection per kg of antibody**, 2615 kg of it as chromatography
  buffers. 19.6 kg of sucrose, 14.2 kg of sodium chloride and 7.3 kg of medium powder go in per
  kg of antibody, and 3093 kg of dilute salt solution comes out as wastewater. The medium figure
  is a **lower bound**: its 29.9 g per litre of culture is taken from a source running at a
  third of this titre and cannot really support 6.6 g/L, so the medium, the glucose, the oxygen
  uptake and the off-gas carbon dioxide of this entry are all on the low side (DESIGN.md D-004,
  D-005).
- **Energy is not where the burden is.** The process drives take 248 kWh per kg of antibody and
  the medium's warming 4.9 kWh; the classified rooms' air handling and the generation of the
  water for injection, both outside this battery limit, are larger in published assessments and
  are recorded as open inputs, not as zero.
- The host-cell-protein lump ends at 22 ppm of the antibody, which is the kind of number the
  capture and polishing steps are there to reach; it is a model result from assumed clearances,
  not a measured one.

## What is in the folder

- `process/` — the design basis, the components and the six lumped culture reactions, the
  flowsheet with its 6 blocks and 25 steps, the batch recipe and the generated BFD and PFD.
- `scripts/balance.py` — the batch arithmetic core cannot do: the medium charge, the column
  volumes and cycles, every buffer volume and recipe, and the year averages the flowsheet's
  boundary streams carry. Run it with `cheme run scripts/balance.py`.
- `equipment/`, `lca/`, `DESIGN.md` — the equipment list, the preliminary gate-to-gate inventory
  with its gaps and the single-use consumables, and the decision record.

## Checks

`cheme validate` reports no errors and no warnings, every block and step balance closes, and the
recipe and the flowsheet agree on the batch. The concept gates of `cheme check` pass except the
plot plan, which no concept entry in this library has. No property package covers these streams,
so no density, enthalpy or phase is calculated.

Licence: data and design CC BY 4.0 (`LICENSE-DATA` of the library), scripts AGPL-3.0-or-later.
