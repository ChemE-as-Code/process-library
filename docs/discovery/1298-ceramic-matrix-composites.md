# Ceramic-matrix composites — SiC/SiC panel by chemical vapour infiltration

[Issue #1298](https://github.com/ChemE-as-Code/process-library/issues/1298) · trackers
[#174](https://github.com/ChemE-as-Code/process-library/issues/174) and
[#306](https://github.com/ChemE-as-Code/process-library/issues/306) · P3 · **unreviewed**.
Calculation maturity and review **not assessed**. No process ID reserved.

## Product and route choice

Count **1 kg of accepted, uncoated flat panel stock at the plant gate** for machining into test pieces.
Purchased panels in [1] establish a market for this form. **Deployment OPEN** for the selected
combination of woven SiC, pyrocarbon interphase and repeated methyltrichlorosilane (MTS)
infiltration. Supplier addresses alone do not identify a plant running this recipe.

The proposed acceptance specification is **ASSUMED**. Check finished thickness at the centre
and four corners (2.0–2.5 mm throughout, using the purchase range in [1] as a proposed tolerance).
Require no visible through-cracks and at most 15% closed porosity by volume on a lot coupon
(compare the typical woven lay-up discussion in [2]). Record dry mass after each deposition
stage. Target **ASSUMED** mass fractions are 39% continuous SiC fibre, 1% pyrocarbon and
60% deposited SiC. Customer strength limits and phase tolerances remain **OPEN**.

| Matrix route | Evidence of scale | Decision |
|---|---|---|
| Chemical vapour infiltration (CVI) | Researchers bought panels from Hyper-Therm HTC and GE Energy-Ceramic Composite Products [1]. INL’s 2012 nuclear cladding assessment flagged fabrication scalability as unresolved and described CVI as a capital-intensive batch process with low part throughput [2]. Annual output **OPEN**. | Keep. Gas deposition inside woven preforms gives a distinct matrix balance [2]. |
| Polymer infiltration and pyrolysis (PIP) | Tested SiC/SiC specimens [1] and a scalable process identified in [2]. Series production of equivalent panels **OPEN**. | Reject here. Polymer shrinkage creates pores and requires a separate ceramic yield and volatile balance. |
| Melt infiltration | GE's LEAP turbine shrouds demonstrate series production [3]. | Reject for this specification. Residual silicon introduces another phase [3]. |

## Plant boundary

- Buy unsized woven SiC cloth, methane, MTS, hydrogen carrier, inert purge gas, scrubber
  caustic, water and electricity. Exclude fibre making, weaving and chemical production.
- Cut, stack and fixture the plies. Deposit pyrocarbon from methane, then infiltrate with
  MTS in hydrogen. As surface pores close, lightly machine the faces to restore gas access
  [2]. Repeat infiltration, grind to size, inspect and release accepted panels.
- Collect trim, grinding fines, fixture deposits and rejects as solid waste. Route reactor
  exhaust through precursor capture and acid scrubbing with controlled treatment of combustible
  tail gas. Account separately for trapped chlorosilanes, chloride liquor, sludge and treated
  vent gas. No saleable co-product or recovery credit assumed. Exclude downstream cutting,
  service coatings, assembly and use.

[Continuous reinforcement belongs with #988](988-ceramic-fibre.md) if expanded to SiC yarn.
Its current aluminosilicate blanket cannot supply this panel. [#990](990-carbon-fibre.md)
could supply a carbon-fibre variant only. Methane supplies the carbon here.
[#1083](1083-metal-matrix-composites.md) disperses particles in aluminium,
[#1184](1184-ceramic-metal-systems.md) coats steel with enamel and
[#782](782-technical-ceramics.md) forms porcelain sleeves.
The library's `quartz-sand-1` could supply silica to an Acheson chain such as
`silicon-carbide-1`, whose crude SiC could be processed into particulate filler.
Neither supplies continuous cloth or the gaseous matrix precursor.

## Screening balance per accepted kilogram

Use the ideal net reaction CH₃SiCl₃ → SiC + 3 HCl for the precursor in [2].
With rounded formula masses of 149.47, 40.10 and 36.46 g/mol respectively,
the theoretical deposition yield is 40.10 / 149.47 = **26.83% by mass**.
For a loss-free panel, 600 / 40.10 = 14.96 mol of matrix requires **2.236 kg MTS**
and releases **1.637 kg HCl** before treatment (independent rounding).
The other 0.400 kg comprises 0.390 kg cloth and 0.010 kg interphase.
Ideal methane cracking (CH₄ → C + 2 H₂) requires another 13.4 g methane and
releases 3.4 g hydrogen for that interphase.

For a sensitivity case **ASSUME** 10% of each pass's MTS charge reacts exclusively
on retained material and the rest exits unchanged, without recycle. Charge
2.236 / 0.10 ≈ **22.36 kg MTS**, of which **20.13 kg** goes to capture.
Net deposition is **2.68% of charge**. Doubling utilisation halves charge at fixed
reaction HCl. Hydrolysis of captured precursor could create additional acid.
The reaction figure alone cannot size the scrubber. Conversion, wall deposition,
gas flows, machining losses, reject rate and actual waste quantities are **OPEN**.

Batch duration can span days to weeks [2]. For a scheduling example **ASSUME**
two 72 h infiltration cycles plus 24 h for coating and thermal transitions in the
same furnace, 20 kg accepted per batch and 30 kW average electrical draw.
Calculated occupancy is (2 × 72 + 24) / 20 = **8.4 furnace-hours/kg** and furnace
electricity is **252 kWh/kg**. Half loading doubles both at fixed schedule and draw.
Obtain metered batch power, stage weights, precursor and exhaust analyses and
accepted load before estimating plant demand. Machining and gas treatment power are **OPEN**.

## Sources

Public factual observations only for [1–3], paraphrased with attribution. No redistribution
of source material assumed. [4–5] are bibliographic leads only.

1. [Creep behavior and failure mechanisms of CVI and PIP SiC/SiC composites at temperatures to 1650 °C in air](https://www.sciencedirect.com/science/article/pii/S0955221921003976),
   *Journal of the European Ceramic Society*, public Materials excerpt, opening paragraph,
   and room-temperature tensile results excerpt referring to Fig. 1. Supplier and specimen facts only.
   See also [NASA/TM-20210021598](https://ntrs.nasa.gov/api/citations/20210021598/downloads/TM-20210021598.pdf?attachment=true#page=7),
   PDF p. 7, for both CVI panel suppliers and the typical 2.0–2.5 mm thickness range.
2. Idaho National Laboratory, [Advanced LWR Nuclear Fuel Cladding System technology program plan](https://lwrs.inl.gov/content/uploads/11/2024/03/AdvLWRNucFuelCladdingSys_TPP_December2012.pdf#page=29),
   December 2012, Table 2 (PDF p. 29), matrix comparison (CVI and PIP rows), Chemical Vapor Infiltration
   and Polymer Impregnation and Pyrolysis subsections. Public technical report, process facts only.
3. [NASA/TM-20240010950](https://ntrs.nasa.gov/api/citations/20240010950/downloads/TM-20240010950.pdf#page=16),
   Introduction, PDF p. 16, paragraphs on LEAP first-stage shrouds and the GE melt-infiltrated system.
   Public report, deployment and phase facts only.
4. [Kirk-Othmer](https://doi.org/10.1002/0471238961), Ceramic-Matrix Composites.
   Title from #1298. Chapter DOI, edition and section verification **OPEN**.
5. [Ullmann, High-Temperature Materials](https://doi.org/10.1002/14356007.a13_025),
   original edition, §11 pp. 690–692 per #1298, with §10 as the carbon-carbon boundary.
   Section pointers from the issue only. Direct chapter review **OPEN**.
