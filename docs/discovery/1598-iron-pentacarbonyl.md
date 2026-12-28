# Iron pentacarbonyl and carbonyl iron powder

For [#1598](https://github.com/ChemE-as-Code/process-library/issues/1598), model the iron sponge route through collected, unannealed powder. Keep synthesis and decomposition together because the decomposer supplies the CO consumed by synthesis. Liquid iron pentacarbonyl is an internal intermediate. This P3 proposal under #306 and #174 awaits review. No process ID is reserved and calculation maturity is unassessed.

## Routes and overlap

Charge reactive iron sponge in batches and circulate high-pressure CO over the metal. Cool the reactor gas to condense Fe(CO)5 and recirculate uncondensed gas. Let down the liquid pressure and distil to separate water, oil and other metal carbonyls. Vaporise the purified fraction and decompose it on circulating iron particles in an externally heated cavity. Collect the fine spherical powder and return cleaned, recompressed CO to synthesis. US20130112912A1 describes vapour decomposition in cavity decomposers and hydrogen reduction for soft powder. The circulating iron particles, external heating and integrated CO recycle come from the #1598 scope notes.

The background of [US7335343B2](https://patents.google.com/patent/US7335343B2/en) gives a conventional iron sponge synthesis window of 5–30 MPa (typically 20 MPa) and 150–200 °C. Alternative iron granules containing about 1–4 wt% S require a sulfur balance through purification. The issue also identifies aqueous ammoniacal iron(II) salts and staged fluidised beds starting from ore. Neither has a demonstrated industrial basis in the reviewed material. Both would add feed preparation and different residue streams.

- **Soft powder** adds hydrogen annealing to lower carbon, nitrogen and oxygen. Account separately for hydrogen supply, off-gas treatment and finishing losses.
- **Carbonyl iron oxide** diverts purified carbonyl to atomised combustion in air for red pigment. Controlled fluidised-bed oxidation for magnetic oxides needs a separate phase specification. Combustion consumes the carbonyl ligands, so the powder case's CO return cannot be credited. Rebalance fresh CO, air and stack carbon per tonne of specified oxide.

The local `coverage.yaml` and process records show no dedicated carbonyl iron powder train. `iron-steel-1` makes crude steel and does not establish a reactive sponge supply. `carbon-black-1` burns CO-bearing tail gas for heat. `natural-gas-processing-1` conditions natural gas, while `syngas-residue-pox-1` makes mixed synthesis gas. Neither establishes separated CO quality. Leave separation and supply to [#893](https://github.com/ChemE-as-Code/process-library/issues/893).

[Nickel carbonyl refining](1624-nickel-carbonyl-refining.md) ends its iron branch at liquid pentacarbonyl bottoms. Reuse its condensation, fractionation and gas recovery concepts. Accepting those bottoms would require an assay and would bypass iron synthesis, leaving surplus CO. The issue descriptions supplied with #1598 place #1053 and #1180 at the broader chemistry level and #1220, #1340, #1075 and #1208 downstream. No child issue is proposed.

## Proposed basis and battery limits

| Item | Proposed basis | Evidence |
| --- | --- | --- |
| Functional unit | 1 t dry, unannealed spherical carbonyl iron powder at collection, pure Fe for closure only. Buyer assay and size distribution open. | **ASSUMED** |
| Scale and location | Average over complete batches at constant inventory. Capacity, operating hours, site and geography unset. | **ASSUMED** |
| Metal | Dry activated solid sponge, pure Fe for arithmetic. Actual metallisation, surface condition and trace metals unknown. | **ASSUMED** |
| Gas | Pure dry gaseous CO at receipt for arithmetic. Delivery pressure, inerts and moisture limits open. | **ASSUMED** |
| Included | Feed receipt, compression, synthesis, purification, intermediate storage, decomposition, powder separation, gas return and on-site waste and vent treatment | **ASSUMED** |
| Excluded | Sponge production and activation, CO manufacture, optional grades, packaging, distribution and use | **ASSUMED** |

[US20130112912A1](https://patents.google.com/patent/US20130112912A1/en) reports roughly 96–97 wt% Fe in as-decomposed powder, with up to 1.5 wt% C, about 1 wt% O and up to 1 wt% N. The hydrogen-reduced grade preferably exceeds 99.5 wt% Fe. The functional unit covers the unannealed grade. The source and rate of the nitrogen-bearing feed to the decomposer remain open boundary items.

## Ideal balance per tonne of powder

Synthesis consumes Fe + 5 CO → Fe(CO)5. Decomposition reverses it, Fe(CO)5 → Fe + 5 CO. **ASSUMED** complete overall conversion, selectivity and collection, with no side reactions or change in gas inventory. These assumptions leave single-pass conversion unspecified.

Using the elemental masses below rounded to three decimals, n = 1,000 / 55.845 kmol Fe. CO has molar mass 12.011 + 15.999 = 28.010 kg/kmol.

| Stream | Calculation | kg per tonne |
| --- | --- | ---: |
| Fresh iron | 55.845 n | 1,000.000 |
| CO bound in synthesis | 5 × 28.010 n | 2,507.834 |
| Internal purified pentacarbonyl | 195.895 n | 3,507.834 |
| CO released and returned | 5 × 28.010 n | 2,507.834 |
| Collected powder | 55.845 n | 1,000.000 |

The CO figure measures reaction demand. Additional unreacted gas circulation remains unknown. Only in this pure-Fe closure with full return is fresh CO make-up zero after initial filling. External mass residual = 1,000.000 + 0 − 1,000.000 = **0.000 kg/t**. If L kg/t of CO leaves the loop through purge and recovery losses, fresh CO = L only for that ideal chemistry. Count L at the treatment inlet and reconcile its fate separately.

For unannealed powder, scale the iron balance to the measured Fe assay. Allow additional fresh CO for carbon and oxygen retained in the powder and for CO2 formed by disproportionation. For example, depositing 15 kg C/t via 2 CO → C + CO2 consumes 15 × 2 × 28.010 / 12.011 ≈ 70 kg CO/t, including the CO converted to CO2.

## Safety and emissions

Both CO and Fe(CO)5 are toxic by inhalation. Liquid pentacarbonyl also presents a skin exposure hazard and can ignite on contact with air. CO is flammable. Include closed equipment and sampling, inert blanketing of liquid storage and transfers, and continuous air monitoring for both compounds in the proposed scope. Assess powder ignition, pressure relief, isolation and materials compatibility before equipment selection.

Track let-down gas, purge, storage displacement, batch opening and relief flows to recovery or treatment. Report residual CO, carbonyls, CO2, powder dust and fugitive releases separately. Close iron across spent solids, captured fines, distillation rejects and contaminated liquids. Ideal closure gives no emissions estimate.

## Evidence needed before simulation

- Obtain sponge activation history, promoter demand and depletion, batch cycle time, equilibrium data and measured per-pass yield within the conventional synthesis window. Check selectivity against CO disproportionation (2 CO → C + CO2) and other carbonyl formation.
- Validate a high-pressure fugacity model against equilibrium and vapour–liquid data for CO and Fe(CO)5 before predicting condensation. Measure flash and column splits, intermediate purity, inert accumulation, purge composition and recovery losses.
- Relate decomposer temperature profile, residence time, vapour throughput and gas dilution to particle size distribution and collection efficiency. For soft grades obtain hydrogen consumption, treatment conditions and final impurity limits.
- Quantify compression power, synthesis cooling, condensation duty, steam for distillation and vaporisation, decomposer heat source and duty, and inert gas use per tonne. Check heat recovery against batch timing.

**Next deliverable after review** — a block flow diagram showing both gas returns, the liquid buffer and measured or unknown loss streams. The reported operating and composition ranges do not establish cycle yields or CO make-up. A balanced PFD needs matched feed, powder and purge measurements over a complete cycle.

## Sources and reuse

- [Ullmann’s *Iron Compounds*](https://doi.org/10.1002/14356007.a14_591), original edition, §3, pp. 46–52, especially §3.2 pp. 47–48, §3.4 pp. 48–49 and §3.5 pp. 49–51. The issue reports a chapter review. Only its discovery notes were consulted here. Scope pointer only, with no licensed inputs reproduced.
- [US7335343B2](https://patents.google.com/patent/US7335343B2/en), description of conventional semibatch synthesis, work-up and product uses, and [US20130112912A1](https://patents.google.com/patent/US20130112912A1/en), description of cavity decomposition and reduced powder. The descriptions supply conventional synthesis conditions, granule sulfur content and powder compositions. No experimental yields or cycle times adopted.
- CDC/NIOSH Pocket Guide entries for [iron pentacarbonyl](https://www.cdc.gov/niosh/npg/npgd0345.html) and [carbon monoxide](https://www.cdc.gov/niosh/npg/npgd0105.html), physical properties, reactivity, exposure routes and symptoms. Public hazard information reviewed for screening only.
- Christoph Gohlke, [molmass 2026.10.31, elements.py](https://github.com/cgohlke/molmass/blob/master/molmass/elements.py), BSD-3-Clause. Read the C, O and Fe mass fields in ELEMENTS for the arithmetic. No code or tables reproduced.
