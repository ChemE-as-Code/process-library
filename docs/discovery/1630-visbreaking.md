# Visbreaking of vacuum residue

[Issue #1630](https://github.com/ChemE-as-Code/process-library/issues/1630) · Discovery brief for candidate `visbreaking`. Human acceptance remains open. Calculation maturity is unassessed.

## Reference case and interfaces

Select **single-stage soaker visbreaking of Johan Sverdrup vacuum residue** to make a lower-viscosity residual fuel blend component. The soaker puts most cracking in a drum where hold-up controls severity. A coil unit instead depends on flow through hot furnace tubes and shorter exposure [B]. The soaker has a commercial comparison case [A] and allows a later study of residence time separately from furnace outlet temperature. Atmospheric bottoms are an alternative [C], but retain gas oil that would complicate distinguishing recovered distillate from newly cracked material. Vacuum bottoms also allow comparison with other library routes on a common feed.

The two-stage option described in #1630 vacuum-flashes the heavy stream and cracks the flashed distillate in another furnace. Revisit it for a middle-distillate objective once flash recovery, incremental yields and additional fuel demand are known. The present objective is a stable residue with reduced viscosity and pour point.

**ASSUMED planning basis** — integrated EU refinery, 1.0 Mt/year fresh feed for comparison with the library delayed coker. Functional unit of 1 t fresh residue processed at the unit gate. Operating hours, hourly rate and site utility mix are open. Use 100 t for balance checks as requested in #1630.

[Refinery distillation](https://github.com/ChemE-as-Code/process-library/blob/main/processes/refinery-distillation-1/DESIGN.md)
(SRC-2 and vacuum residue lump row) offers a plausible hot, pumpable liquid feed
(transfer state ASSUMED). Its above-560 °C model cut uses 1.84 wt% sulfur
from the above-565 °C assay. The latter also reports 9.8 wt% C7 asphaltenes
and 19.0 wt% Conradson carbon. Confirm both for the actual cut. Obtain
viscosity versus temperature, pour point, stability and compatibility tests,
water, metals, transfer temperature and pressure before fitting severity.

### Proposed unit boundary

Preheat by product heat recovery, fire the heater, hold in the soaker, quench with circulating cooled gas oil, then fractionate. Condense and separate overhead water and naphtha from gas. Steam-strip the gas oil side draw and return stripper overhead to the tower. Count only net gas oil export. Assume once-through cracking without catalyst or hydrogen. Quench circulation stays inside.

Export raw gas to gas treating before fuel use, liquid cracked naphtha and stripped liquid gas oil to separate treatment, and hot liquid bottoms to blending or conversion. **Exclude cutter stock, blending and all downstream treatment** so dilution cannot mask cracking performance. Cut points, export temperatures and pressures, sulfur grades, target viscosity at a stated test temperature, pour point and allowable sediment remain open. No finished fuel grade is claimed.

Include heater emissions, pumping, cooling and decoking in the eventual inventory. Send sour water, relief gas and coke deposits to external treatment, flare and waste handling respectively. Upstream distillation and utility generation are outside.

### Coverage check

[Coverage register](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml) has no dedicated visbreaking route. Issue comparisons use the related scopes supplied in #1630.

- [#649](https://github.com/ChemE-as-Code/process-library/issues/649) supplies the distillation interface above. [#1501](https://github.com/ChemE-as-Code/process-library/issues/1501) and [delayed coking](https://github.com/ChemE-as-Code/process-library/tree/main/processes/delayed-coking-1) target solid coke and liquids. [Residue partial oxidation](https://github.com/ChemE-as-Code/process-library/tree/main/processes/syngas-residue-pox-1) consumes the same resource for syngas. These are competing sinks.
- [#856](https://github.com/ChemE-as-Code/process-library/issues/856) concerns asphalt and bitumen. No binder qualification is assumed. [#646](https://github.com/ChemE-as-Code/process-library/issues/646) and [FCC](https://github.com/ChemE-as-Code/process-library/tree/main/processes/fcc-1) cover catalytic conversion of vacuum gas oil.
- [Hydrotreating](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrotreating-1) offers a gas oil treatment template. Check cracked-feed olefins, sulfur, hydrogen demand and catalyst suitability before linking it. Cracked naphtha needs its own assessment. Keep discovery under [#174](https://github.com/ChemE-as-Code/process-library/issues/174) and [#306](https://github.com/ChemE-as-Code/process-library/issues/306).

## Commercial comparison and balance limits

Use the conventional control in [A], Example 4, as a scale check only. The petroleum residue is not identified as the proposed assay. Each mass equals 100 t times the reported mass percentage divided by 100. Cumulative masses show the closure without normalization.

| Net stream | t per 100 t feed | Running total (t) |
| --- | ---: | ---: |
| Gas | 1.05 | 1.05 |
| Naphtha | 2.67 | 3.72 |
| Gas oil | 3.29 | 7.01 |
| Visbroken residue | 93.09 | 100.10 |

The +0.10 t discrepancy falls within the ±0.5 t screen in #1630. Its cause is unresolved. The additive trial alongside the control gives 2.11 + 8.15 = 10.26 t liquid distillates versus 2.67 + 3.29 = 5.96 t conventionally [A]. Feed additions and conditions changed, so this is no conventional yield range. No independent matching split was found.

For the proposed feed, sulfur in = 100 × 0.0184 = **1.84 t**. Closure needs simultaneous net yields and total sulfur analyses for naphtha, gas oil and bottoms, gas flow and sulfur speciation including H₂S, plus sulfur in sour water and deposits. Keep combustion sulfur separate. Do not assign the difference to bottoms.

## Evidence needed before modelling

- **Severity.** [A] reports a conventional furnace outlet of 438 °C and soaker outlet pressure of 12 kgf/cm² (pressure reference unresolved). [B] paragraph 0067 prefers 5–10 min for a pipeline-feed application. Obtain actual drum temperature, liquid residence distribution, vapor fraction and pressure profile for this feed before combining any conditions.
- **Stability.** [A] Example 4 accepts P ≥ 1.05 for combined gas oil and tar. The proposed unit removes gas oil. Measure sediment and flocculation onset against severity on neat bottoms and check cutter compatibility separately. The maximum stable conversion remains unknown.
- **Model.** Start with library residue surrogates, light gases including methane (CH₄) and hydrogen sulfide (H₂S), boiling-range liquid lumps and coke. Fit element-balanced cracking and condensation reactions to time-series yields including gas and deposits. Obtain feed-specific kinetics, cut recoveries and per-pass selectivities. With no reactor recycle, per-pass and overall conversion coincide for a common cut definition. Screen Peng–Robinson for vapor–liquid splits against flash data and validate aqueous partition separately. Fit a nonlinear viscosity blending correlation to measured blends.
- **Operations and safety.** Reuse heater, fractionator, side stripper and condenser concepts from distillation. Review coke buildup, rising pressure drop, tube overheating, loss of quench, hot oil release, H₂S exposure and relief loads [A, C]. Resolve metallurgy, corrosion monitoring, isolation and decoking method, frequency, downtime and waste quantities. Obtain metered furnace fuel, stripping steam, electrical power and cooling duties per tonne, including heat recovery and cleaning cycles.

**Next deliverable after human review** — a block flow diagram with stream definitions, utility connections and sampling points. Require matched feed and product assays, stable operating runs and utility measurements before a balanced flowsheet or inventory. No automatic progression to 3D.

## Source register

Open texts below were read in the indicated sections. Use factual observations and original calculations only. No rights to reproduce source material or practise patented processes are assumed.

- **A** — [Hydrocarbon residue upgradation process, US 2016/0137931 A1](https://patents.google.com/patent/US20160137931A1/en), published 19 May 2016. Read Example 4, Table 5 and following stability discussion. Commercial comparison, patent applicant evidence.
- **B** — [Method and system for preparing a pipelineable hydrocarbon mixture, US 2016/0108324 A1](https://patents.google.com/patent/US20160108324A1/en), published 21 April 2016. Read description paragraphs 0066–0067 on coil and drum operation. Different product objective.
- **C** — US Occupational Safety and Health Administration, [OSHA Technical Manual, Section IV, Chapter 2, Petroleum Refining Process](https://www.osha.gov/otm/section-4-safety-hazards/chapter-2), online edition. Read Thermal Cracking Processes, Visbreaking Process and Delayed Coking. Qualitative process and heater hazard context only.
- **Discovery pointer** — [Oil Refining, Ullmann’s Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a18_051.pub2), pub2, §3.6.4.1, pp. 236–237. Read status reported by #1630 only. No chapter content or numerical inputs used.
