# Synthetic rubber finishing

Use **high-cis polybutadiene (BR) in n-hexane** from [#809](https://github.com/ChemE-as-Code/process-library/issues/809) as the first case for [#1524](https://github.com/ChemE-as-Code/process-library/issues/1524), under [#306](https://github.com/ChemE-as-Code/process-library/issues/306) and [#174](https://github.com/ChemE-as-Code/process-library/issues/174). This unreviewed brief defines a reusable operation. Maturity is unassessed and `rubber-finishing` remains a candidate name.

## Route decision

| Feed | Isolation and finishing | Decision |
| --- | --- | --- |
| Solution BR | Flash into hot water, steam strip in two stages with slurry vapour recovery, screen and press crumb, hot-air dry and bale | Reference. The library supplies a cement basis and the patent provides a steam sensitivity |
| Solution SBR, polyisoprene or EPDM | Retain the wet train where compatible | Refit solvent and monomer splits, cement solids, oil dose, crumb behaviour and drying limits |
| Emulsion SBR, nitrile or chloroprene latex | Flash and strip monomers before destabilising latex, then coagulate, wash and press | Replace the solvent loop with grade-specific monomer recovery. Specify latex solids, coagulant, pH, wash ratio and salt purge |
| Butyl slurry | Evaluate diluent flash and recovery before wet finishing | Check diluent, temperature and residual monomers independently |
| Gas-phase solids | Degas and purge, recover gas and pack | Bypass solvent stripping, coagulation and wet drying for dry feed. Specify purge gas, residuals and solids handling |

Select polymer, volatile species, feed phase and isolation route separately. Allow an expander dryer in place of the oven and pelletising in place of baling where the grade permits.

## Library overlap

`coverage.yaml` already assigns BR to `polybutadiene-1`. Its X201 through baling and overhead condensation/decanting fall inside this proposal. Replace those duties when testing the block, retain upstream synthesis and downstream solvent purification, and count antioxidant once. The existing dryer vent requires an added treatment balance.

`lldpe-1` offers a purge and vent recovery pattern for dry solids. Its underwater pelletiser handles extrudate. `expandable-polystyrene-1` finishes suspension beads with retained blowing agent. `polystyrene-1` removes monomer from a melt under vacuum. None supplies the wet rubber separation balance.

Keep product specifications with #809, #1155, #1381, #1118, #1134 and #1110 identified in the issue. Cross-reference this scope before opening children. Defer a separate operation entry until a second product demonstrates compatible stream interfaces and utility accounting.

## Proposed boundary

Start with liquid cement immediately after short-stop. Dose stabiliser and optional extender oil, flash and strip while forming crumb, condense overheads and decant. Return the organic phase to the product plant for drying, fractionation and reuse. Screen and expel water, dry, cool, bale and wrap. Include fines recovery, stripping-water recycle and purge pretreatment, vent collection and VOC control through treated gas and liquid handoff to site treatment. Track separated fines and sludge. Exclude polymerisation, quench chemistry, central utilities, final site wastewater treatment and compounding. No reactor kinetics or catalyst life enter this block.

Use the host's nominal 60 kt/year scale for context. Site, geography, operating hours, inlet temperature and pressure remain open. Specify a solid, unextended bale on a dry polymer basis. Grade acceptance, packaging mass and residual monomer limit require owner data.

## Screening balance per tonne of dry BR

All transferred operating values are **ASSUMED**. Use the host's 15 wt% butadiene charge and 98% conversion as upstream bookkeeping. Ignore catalyst residues, impurities and polymer losses. Quantities below are kg unless stated otherwise.

- Charge equivalent = 1,000 / 0.98 = 1,020.41 butadiene. Cement contains 1,000 BR, 20.41 unreacted butadiene, (1,000 / 0.98) × 85 / 15 = 5,782.31 n-hexane and 20 short-stop water. Add 3 antioxidant and zero oil.
- Send 99.95% of hexane and **ASSUMED** all butadiene overhead. Recover 5,779.42 hexane and 20.41 monomer before treatment losses.
- The [US 4,347,098 A material balance (PDF p. 5, cols. 5–6)](https://patentimages.storage.googleapis.com/ef/da/f4/01be0380bb5d2c/US4347098.pdf#page=5) feeds 20,000 kg/h hexane per 3,000 kg/h solution SBR (6.67 kg/kg versus 5.78 for BR). With vapour recovery, 10,966 kg/h fresh steam divided by 19,991 kg/h overhead hexane gives **0.549 kg steam/kg hexane stripped**. Assume this solvent ratio transfers to BR. Live steam = 5,779.42 × (10,966 / 19,991) = **3,170.28 kg**, or 3.17 kg/kg dry BR, close to the host's 2.99 kg/kg. Without recovery, the patent's existing process uses 12,260 / 19,970 = 0.614 kg/kg hexane stripped. On the same BR basis this gives 3,548.11 kg, an increase of about **378 kg/t**.
- Retain 2.89 hexane through pressing. At 12 wt% wet-basis moisture the press cake carries (1,003 + 2.89) × 12 / 88 = 137.17 water. For comparison, the [same patent table](https://patentimages.storage.googleapis.com/ef/da/f4/01be0380bb5d2c/US4347098.pdf#page=5) reports 300 kg water and 9 kg hexane per 3,000 kg polymer, about 9 wt% water in wet cake and 0.3 wt% hexane on polymer.
- With vapour recovery, internal recirculation cancelling, zero extra makeup and all overhead water condensed, combined decanter and press water to treatment = 3,170.28 + 20 − 137.17 = **3,053.11 kg** before reuse. Gross circulation and contaminant loads remain open.
- **ASSUMED** bale target = 0.30 wt% volatiles, comprising 0.25% water and 0.05% hexane. Bale mass = 1,003 / 0.997 = 1,006.02. Dryer exhaust to control carries 137.17 − 2.52 = 134.65 water and 2.89 − 0.50 = 2.39 hexane. This ideal split cannot establish monomer compliance.
- Hot-air heater input = 134.65 × 3.5 = **471 MJ/t** separately from live steam. On an **ASSUMED** dry BR basis, dewatering, fans/conveyor and baler consume 1,000 × (0.10 + 0.02 + 0.01) = **130 kWh/t**. Add pump, recovery and treatment power, condenser cooling, heater steam equivalent and any oxidiser fuel once duties are known.

## Evidence and limits

1. [US 4,347,098 A (1982), PDF p. 4, col. 4, lines 50–60](https://patentimages.storage.googleapis.com/ef/da/f4/01be0380bb5d2c/US4347098.pdf#page=4). Read the calculated two-stage example and steam comparison. The specific steam figures describe styrene-butadiene polymer in hexane. No plant performance guarantee.
2. [Library design decisions D-001 to D-010](https://github.com/ChemE-as-Code/process-library/blob/5dc41c2633ae874514403f5d8e6d2bdae6e0b2f0/processes/polybutadiene-1/DESIGN.md). Reviewed the host basis and finishing assumptions. Moisture, residual solvent, splits and specific duties are screening inputs pending independent evidence.
3. Ullmann route pointers only. [Overview, pub5](https://doi.org/10.1002/14356007.a23_239.pub5), §1.4 pp. 602–604 and §4 p. 612 per issue, [emulsion rubbers](https://doi.org/10.1002/14356007.o23_o01) and [solution rubbers](https://doi.org/10.1002/14356007.o23_o02). No independent chapter access here. Variant choices remain proposals. Use original scope notes and cited facts only, with no reproduced source material.
4. The Reference Document on Best Available Techniques in the Production of Polymers (Polymers BREF) remains unread. Check its synthetic rubber energy consumption and wastewater loads against this screening balance.

## Next deliverable

After review, draw one BR block flow diagram with the water loop, organic return and vent sinks. Reconcile steam against measured BR data and obtain bale test methods, dryer curves and effluent analyses before a balanced PFD. Check whether core can carry nonvolatile (C4H6)n in cement independently of C4H6 monomer. Test Peng–Robinson for hydrocarbon vapours and obtain water/hexane equilibrium data for a separate liquid split. Resolve polymer desorption and entrainment experimentally. Review flammable vents, butadiene exposure, hot crumb and materials compatibility with additives and wash liquor. Review and Project acceptance remain pending. No 3D work is proposed.
