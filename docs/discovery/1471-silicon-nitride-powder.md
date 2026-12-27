# Silicon nitride powder · discovery brief [#1471](https://github.com/ChemE-as-Code/process-library/issues/1471)

**Recommendation.** Carry direct nitridation of purchased silicon powder through
fine milling and purification to dry, alpha-rich Si₃N₄. A worked patent example
connects feed quality to finished particle size and impurities across this train.
It gives no basis for claiming the lowest cost or energy demand.

`silicon-nitride-powder-1` remains a candidate. Defined brief for review, P3,
calculation maturity unassessed. No design approval or automatic progression to 3D.

## Coverage and gates

[Coverage](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml) has no silicon nitride powder entry. Against the
issue scopes supplied for parent trackers #306 and #174, stop at packed powder
for silicon nitride or SiAlON manufacture. Leave additive blending, shaping,
reaction bonding of silicon compacts, sintering (including gas pressure), hot
pressing and HIP to #782. Boron nitride (#747) and aluminium nitride are
separate products. Live tracker changes have not been checked. No children proposed.

- [Silicon metal](https://github.com/ChemE-as-Code/process-library/blob/main/processes/silicon-metal-1/DESIGN.md), S22, supplies
  crushed 99.27 wt% Si. Qualify an upgraded source and micronisation separately.
  Grinding alone cannot close the purity gap.
- [Air separation](https://github.com/ChemE-as-Code/process-library/blob/main/processes/asu-1/DESIGN.md), D-004, offers gaseous
  nitrogen with up to 10 ppm O₂. Check moisture, pressure and oxygen tolerance
  before connecting. Exclude air separation, hydrogen manufacture and silicon
  production from the gate balance.
- [Silicon carbide](https://github.com/ChemE-as-Code/process-library/tree/main/processes/silicon-carbide-1/) offers a furnace and
  solids-handling comparison for the carbon route. Its Acheson power and yield
  do not apply here.

## Alternatives screened

Using the route descriptions indexed in #1471, the following are engineering
implications for separate cases.

- Carbothermal nitridation, SiO₂ powder and carbon under N₂, avoids metal feed.
  The ideal reaction 3 SiO₂ + 6 C + 2 N₂ → Si₃N₄ + 6 CO requires CO collection
  and treatment. Check residual carbon removal, SiC formation and oxidation
  during cleanup before comparing grades.
- Silicon tetrachloride plus ammonia can precipitate silicon diimide.
  Separate ammonium chloride, decompose the precursor and crystallise the powder.
  [UBE's product introduction](https://ube.com/ube/en/contents/chemical/ceramics/ceramics.html)
  confirms commercial imide decomposition. Only the indexed introduction was
  reviewed. It does not establish a plant balance or this particular salt split.
- Gas-phase chlorosilane ammonolysis replaces precipitation with hot gas
  reaction, quenching and fine particle capture. Allow for crystallisation,
  HCl scrubbing and NH₄Cl deposition. Both chemical options extend the gate
  to purchased halides and ammonia and require chloride accounting.

## Reference case and evidence

**ASSUMED accounting basis** — one tonne of dry accepted powder at the packing
gate, site and geography unspecified. No annual throughput, operating schedule
or regional utility mix selected. Keep packaging tare separate.

[EP0581080B1](https://patents.google.com/patent/EP0581080B1/en), granted
publication, description on nitriding and chemical treatment, Example and
Table 1, Example column, read in public HTML. Use these experimental benchmarks
to frame qualification, with no inference of continuous production capacity.

1. Specify solid Si at 99.5 wt% purity and 5 µm mean size. Use a pusher furnace
   with 15 vol% H₂ in N₂ at 1380 °C for one hour as the example point.
   The patent description gives typical ranges of 1350–1450 °C and 1–5 h
   and a preferred reaction pressure of about 10–100 mmAq.
   Design pressure, gas excess, bed loading and scale-dependent temperature profile
   remain open. No catalyst proposed.
2. Cool and crush the nitrided solid. The example reports 93 wt% alpha at
   this intermediate stage. Dry mill then wet mill in water. Track iron wear
   from grinding media through mixed HF/HNO₃ treatment, filtration, washing
   and drying. Include final classification and enclosed packing (ASSUMED).
   Test coarse material before returning it to milling. Count rejects, filter
   losses and spent liquor separately. No recycle credit yet.
3. **ASSUMED release targets** based on the example and claim 1 — laser
   diffraction mean 0.4–0.6 µm (example 0.54 µm), oxygen ≤0.7 wt%, carbon
   ≤0.1 wt% and other metallic impurities ≤0.1 wt% on dry powder. Require
   ≥90% alpha among crystalline alpha plus beta by quantitative XRD, with
   beta the balance. Verify after finishing. Measure free Si, amorphous
   fraction, individual metals, moisture, BET area, morphology and coarse tail
   before accepting a lot. Total nitride assay and customer sinterability
   criteria remain open. Impurity limits alone cannot establish assay.

### Finishing batch in the EP0581080B1 Example

The Example wet milled 40 kg of dry-milled powder for 10 h with 1 t of
1/4-inch iron balls in 100 L of water. The acid addition took 1.5 h and
used 40 kg of 55% HF and 50 kg of 73% HNO₃. After 4 h at 80 °C, filtration,
washing and drying, the batch yielded 31 kg of dry powder.

Apparent finishing mass recovery was 31/40 ≈ **78%**. Per tonne of dry
product, the charges correspond to about **1.3 t of 55% HF** (40/31)
and **1.6 t of 73% HNO₃** (50/31). These single-batch experimental values
cover wet milling through drying only. They establish neither nitridation
yield nor industrial acid consumption.

## Independent mass check

For 3 Si(s) + 2 N₂(g) → Si₃N₄(s), use [CIAAW abridged atomic
weights](https://ciaaw.org/abridged-atomic-weights.htm), entries 14 and 7
reviewed, Si 28.085 and N 14.007. Formula mass is 140.283 kg/kmol.
For **1000 kg of pure nitride** the ideal inputs are

- Si = 1000 × 84.255 / 140.283 = 600.61 kg
- N₂ = 1000 × 56.028 / 140.283 = 399.39 kg

Sum = 1000.00 kg at complete conversion, selectivity and recovery. Hydrogen
has no coefficient in this reaction. For a tonne of saleable powder multiply
both incorporated masses by the measured nitride mass fraction. Divide the
Si result by feed assay and overall Si-to-accepted-nitride yield for purchases.
Measure single-pass conversion, oxide formation (Si + O₂ → SiO₂), free Si,
selectivity and finishing recovery separately. Determine actual N₂ and H₂
flows from furnace sweep, purge and vent analyses. No industrial consumption
or yield follows from the mass check.

## Evidence needed before modelling

- Reconcile the 9 kg finishing mass difference across impurity removal,
  dissolved solids and powder losses. Measure nitride recovery by assay
  across repeated batches before combining it with furnace yield.
- Use the Example’s acid charges to start fluoride and nitrogen balances.
  Measure spent liquor and wash water flows and compositions, sludge
  inventories and NOx emissions before sizing effluent or gas treatment.
- Start with separate solids and ideal hot gases for screening. Obtain solid
  heat capacities, formation enthalpies and bed kinetics versus particle size
  and gas composition. Use aqueous electrolyte speciation for the acid wash.
  Fluoride complexes, gas evolution and vapour equilibrium need data. No
  liquid-liquid split proposed.
- Meter furnace heating and cooling across the nitridation exotherm, mill,
  blower and dryer electricity, cooling water, wash water and drying heat per
  accepted tonne. Steam versus fuel supply remains undecided. No complete
  material or energy balance was found in the reviewed sources.
- Review combustible Si dust, hydrogen ignition, oxygen displacement and
  thermal excursions. Separate dusty furnace exhaust from acid mist and
  potential NOx treatment. Account for fluoride, nitrate and dissolved metals
  in wastewater and sludge. Qualify refractory, mill liners and acid-contact
  materials for corrosion and contamination. No saleable by-product assumed.

**Source limits.** Public patent and producer information support factual
notes only. No licence to reproduce their material or clearance to practise
is inferred. Ullmann references below were reviewed only through the issue's
reading notes, with no numerical inputs taken from them.

- [Nitrides](https://doi.org/10.1002/14356007.a17_341), original edition,
  §3.4, pp. 235–238, especially p. 236 for powder routes.
- [Ceramics, Advanced Structural Products](https://doi.org/10.1002/14356007.a06_043.pub2),
  pub2, §4.4, pp. 17–20 for the component boundary.
- [Ceramics, General Survey](https://doi.org/10.1002/14356007.a06_001),
  overview only, edition and page locator unverified.

**Next deliverable after reviewer acceptance** — a direct-route block flow
diagram identifying sampling points and loss streams. Confirm grade and feed
availability first. Defer inventory and balanced PFD until measured yields,
gas demand and duties are available. Tracker acceptance and Project updates
remain with maintainers.
