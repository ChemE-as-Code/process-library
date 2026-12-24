# Penicillin G (benzylpenicillin potassium) by aerobic fed-batch fermentation (concept)

A design of a plant that makes 2000 t/a of benzylpenicillin potassium as a non-sterile bulk
crystalline solid: nine aerobic fed-batch fermenters of *Penicillium chrysogenum* on glucose,
soybean oil and a phenylacetic acid precursor, drum filtration of the mycelium, acidification of
the filtrate and extraction into n-butyl acetate, vacuum evaporation, crystallisation of the
potassium salt by metathesis with potassium acetate in methanol, filtration and vacuum drying, and
recovery of both solvents by distillation. The product is the traded intermediate that is cleaved
to 6-aminopenicillanic acid for the semisynthetic penicillins, not a sterile pharmacopoeial bulk.

The calculations are a **concept** design. On top of them the folder carries a basic-engineering
drawing package — ten P&IDs, the equipment, line and instrument lists, the control loops, draft
datasheets, a 3D layout with routed piping and a material take-off — and a HAZOP.

**Not a validated process, and not signed off.** Everything here is built from the open sources
named in `DESIGN.md` and a long list of engineering assumptions. There are no fermentation
kinetics: the fed batch is four net conversions of the glucose calibrated to industrial records,
and every separation runs on an ASSUMED recovery, because no benchmarked property package covers a
mycelial broth or the partition of a beta-lactam into butyl acetate. Three findings of the reviews
are **critical and open**, on two defects: the plant as drawn has no interlocks at all
(`control/cause-effect.yaml` is empty, so no HAZOP scenario can credit a trip — raised by both the
design and the HAZOP review), and one relief device is drawn against six relief cases. Every HAZOP entry is `status: proposed` and unrated — an agent may not accept one.
The source register is itself incomplete and under repair (`DESIGN.md` open item OI-1): no citation
in these files should be reproduced before it has been checked against its source.

## The process

| | |
|---|---|
| Medium | glucose syrup (1445 kg/h of glucose), soybean oil, a complex nitrogen source, ammonium sulfate, phenylacetic acid as the side-chain precursor; continuous sterilisation with regenerative heat recovery |
| Fermentation | three seed stages, then nine production fermenters of about 337 m3, fed batch for 230 h at 298 K and pH 6.5 from 170 to 242.5 m3 of broth, 32 kg/m3 of penicillin and 45 kg/m3 of dry cells, 0.6 vvm of sterile air |
| Air | 85 270 kg/h compressed to 350 kPa(a), cooled and filtered through 0.2 µm sterile filters; 621 kmol/h of oxygen offered against the 72 kmol/h the reactions take (11.6 % utilised) |
| Filtration | rotary vacuum drum filters with wash: all the solids and 3 % of the penicillin to the cake |
| Extraction | filtrate acidified to pH 2.5 with sulfuric acid and chilled to 277 K (the free acid partitions, the salt does not, and the acid degrades warm), two countercurrent centrifugal contactors into n-butyl acetate: 95 % |
| Crystallisation | vacuum evaporation of the water at 320 K, metathesis with potassium acetate and methanol at 291 K (95 % of the penicillin), filter-dryer at 318 K (99 %), the dryer below the usual temperature because the salt is heat labile |
| Solvent | butyl acetate and methanol recovered in two columns, 98 % and 95 %, with a purge that bleeds the metathesis's acetic acid out of the loop: 40 and 12 kg/h of make-up |
| Yield | about 87 % of the penicillin in the broth reaches the dried product (0.97 × 0.95 × 0.95 × 0.99, every factor ASSUMED) |
| Plant | nine fermenters staggered, a batch harvested every 30.2 h on a 271.8 h cycle, 267 batches in 8064 h; 7760 kg of penicillin a batch. Everything from the harvest tank on runs continuously at the flowsheet's year averages |

## Per kg of product (99.5 wt% of the salt, 248 kg/h)

| | |
|---|---|
| Glucose / soybean oil / phenylacetic acid | 5.83 kg / 2.08 kg / 0.50 kg |
| Process air / process water | 344 kg / 24.9 kg |
| Electricity | 34.7 kWh, 8600 kW — the air compressors (4046 kW) and the fermenter agitators (4104 kW) are 95 % of it |
| LP steam / chilled water / cooling water | 7.3 kWh / 55.6 kWh (the fermenters take 13 456 kW of the 13 784) / 21.0 kWh |
| Mycelium cake / wastewater | 4.96 kg at an ASSUMED 60 wt% moisture / 35.9 kg to biological treatment |
| Off-gas | 85 293 kg/h at 2.05 mol% CO2 — 76 308 kg a batch of the culture's own biogenic carbon |
| Footprint | none claimed: the entry carries no LCA |

## The engineering package

| | |
|---|---|
| P&IDs | ten A3 sheets, all generated from `scripts/draft_P-*.py`: medium preparation and sterilisation, process air, seed train, production fermenters, off-gas and harvest, filtration and acidification, extraction and evaporation, crystallisation and drying, solvent recovery, clean-in-place |
| Lists | 122 equipment items, 320 lines, 80 instruments, 32 control loops (`control/loops.yaml`), 122 draft datasheets |
| Layout | site plan, steel structures, zones and placements; the model routes every line (11 637 m of pipe) and takes off 664 t of steel, 1966 m² of grating and 472 m³ of concrete (`estimate/mto.md`) |
| Dynamics | a model of the fed-batch fermentation in time (`process/workers/`, D-059), and the same model as an FMI 2.0 FMU: five states, published kinetics except one rate fitted to this design's titre. It reproduces the design's biomass to 0.2 % and says its titre needs a strain 2.85 times as productive as the published laboratory one |
| Safety | HAZOP H-01: 22 nodes, 91 scenarios, 45 candidate safeguards, 67 actions — all proposed, none rated |
| Reviews | `reviews/2026-12-16-design.md`, `-layout.md`, `-hazop.md`: 34 findings, 30 of them open, three critical. All three are `reviewer_kind: self` and so carry no gate; the basic stage is not signed off |
| Not here | the cause-and-effect matrix and the operating sequences (deliberately left for the team), a capital estimate (`estimate/rates.yaml` holds example rates only) and an LCA |

## Files

`process.yaml` the Atlas manifest; `DESIGN.md` the decisions D-001 to D-059, the limits L-1 to
L-19, the sources and the open items OI-1 onwards; `PROGRESS.md` what was done when;
`process/` design basis, materials, reactions, recipe, flowsheet, narrative, the generated BFD
and PFD, and `workers/` the dynamic model; `pid/` the ten P&IDs; `equipment/`, `piping/`, `control/` the lists; `layout/` the 3D
model and its inputs; `estimate/` the take-off; `safety/` the HAZOP and the risk matrix;
`reviews/` the review records; `checks/` the gates; `scripts/` the sheet generators.

```sh
cheme validate                       # sheets, lists and the cross-checks
cheme process propagate --check      # the balances
cheme process streams --md           # the stream table
cheme process fermenter              # oxygen uptake, kLa, air, power and heat of one batch
cheme run process/workers/penicillin_fermenter.py   # the same batch in time, against the design
cheme process recipe                 # the batch cycle against the capacity
cheme layout build --check           # the 3D model, clashes, headroom and access
cheme safety hazop report H-01       # the study as a report
cheme check --stage basic            # the gates (design-review and layout-review fail: self reviews)
```

Needs cheme-as-code 1.17.0 or newer (`plant.yaml`, `requires`).
