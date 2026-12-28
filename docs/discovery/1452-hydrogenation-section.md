# Catalytic hydrogenation and dehydrogenation sections

**Unreviewed discovery brief for [#1452](https://github.com/ChemE-as-Code/process-library/issues/1452).**
`hydrogenation-section` is a candidate label. No process ID is reserved, no tier
is assigned and maturity is unassessed. The proposed boundary and basis await review.

## Reference case

Start with **vapour-phase hydrogenation of mixed butanals to crude butanols**.
The open pilot example (1) gives a feed split, stage temperatures and an
outlet assay. The library already has a consumer with a hydrogen loop,
`oxo-butanols-1` (2). Together they let us check reactor performance separately
from recycle accounting. A liquid trickle bed would first need evidence for
hydrogen dissolution, bed wetting and the heat removed by circulating liquid.

**Proposed accounting basis (ASSUMED)** per tonne of combined n-butanol and
isobutanol contained in the net liquid leaving the separator. Report each
isomer separately. Exclude residual aldehydes and esters from the denominator.
Plant capacity, operating hours, geography, utility mix, fresh feed rates,
delivery pressures and saleable grades are **OPEN**.

### Pilot benchmark

Use the following as a single test case (1), keeping the pilot gas composition
separate from any future make-up specification.

| Quantity | Example 1 | US 4,762,817 A locator |
| --- | --- | --- |
| Aldehyde blend and staging | n to iso 9 to 1 in parts, equal portions to two successive adiabatic stages, total liquid feed space velocity 0.8 h⁻¹ on total catalyst volume | col. 10 lines 18–25 |
| First inlet gas | 60% H₂, balance N₂, 13 mol H₂ per mol aldehyde entering this stage | col. 10 lines 26–31 |
| Thermal profile and pressure | First stage 125 → 201 °C, second 128 → 196 °C after adding the remaining feed and adjusting temperature. Final outlet 100 psig (gauge) | col. 10 lines 31–39 |
| Catalyst and condensate | Reduced Cu/ZnO system with Ni and K promoters. Liquid contains 1.6 wt% aldehyde and 0.05 wt% mixed butyrates | col. 10 lines 39–51 |

For each isomer the main reaction is C₄H₈O + H₂ → C₄H₁₀O.
Track butyrates separately. A possible net ester balance is
2 C₄H₈O → C₈H₁₆O₂ (**ASSUMED** bookkeeping, pathway **OPEN**).
The liquid assay alone cannot establish conversion or selectivity.
Measure aldehyde in both outlet phases and account for the second feed
before comparing inlet and outlet moles. Per-bed and overall conversions,
selectivities, catalyst charge and service life remain **OPEN**.

## Boundary and stream accounting

1. Receive liquid aldehydes and gaseous hydrogen. Vaporise the feed, mix
   the first portion with circulating gas and pass through a fixed bed.
   Add the remaining feed and condition the mixture before the next bed.
   Check the dew point at each inlet. Keep hydroformylation outside.
2. Cool and condense the effluent, then separate crude liquid for downstream
   light-ends removal and isomer distillation (outside, see #823). Specify
   both alcohols, residual carbonyls, esters, water and dissolved gas at
   handoff. Acceptance limits, separator conditions and component splits
   are **OPEN**. The pilot assay is a comparison point, not a guarantee.
3. Purge part of the overhead to control inerts and recompress the rest
   (1, col. 9 lines 45–52, for condensation and recycle). Set circulation
   from the first inlet hydrogen requirement and purge from an inert balance.
   Purge fraction, compressor efficiency and pressure losses are **OPEN**.
   The purge and compressor arrangement is a proposed plant integration (2).
4. Supply make-up from purchased hydrogen or on-site reforming via
   `hydrogen-1`. Optionally send purge to external pressure-swing adsorption
   (PSA). Meter returned H₂ separately and assign residual tail gas to fuel
   or treatment once. At steady state, fresh plus recovered H₂ balances
   reaction consumption, gross purge H₂ and dissolved losses. Internal
   circulation cancels. Record PSA power and losses only once across the boundary.

For the life-cycle inventory, meter steam or other vaporiser heat, interstage
heating or cooling, condenser cooling water, pump and compressor electricity,
fuel, nitrogen, catalyst make-up and any recovered heat separately. Report
specific duties and consumptions on the same alcohol basis (**OPEN**).
Track organics in vents and drains, wastewater, off-spec liquid and spent
catalyst per campaign. Send Cu/Zn solids for assessed recovery or treatment.
For other variants distinguish precious-metal reclamation from nickel waste
disposal. Treatment routes, transport and recovery credits are **OPEN**.

## Routes compared

The alternatives below are design options from the issue scope (3–6).
Parameterise feed splits, reaction sets, bed count, heat exchange, separator
splits, gas circulation and catalyst disposition per service.

| Concept | Change to the reference boundary |
| --- | --- |
| Vapour fixed bed (reference) | Evaporator and gas compressor carry the circulation duty. Check condensation and bed hot spots. |
| Batch or continuous slurry hydrogenation | Replace the vaporiser and bed with agitation and gas dispersion. Include catalyst filtration, cake losses and batch turnaround or continuous solids return. |
| Liquid trickle or upflow fixed bed | Pump cooled liquid product back to the inlet and send the net stream to an adiabatic polishing bed. Check temperature rise on loss of circulation and bed stability for upflow. |
| Isothermal tube-bundle dehydrogenation | Supply heat through the tube wall, include the heating medium and export hydrogen-rich gas. |
| Adiabatic dehydrogenation in series | Add dilution steam, interheaters, heat recovery and condensate separation. Account for periodic coke burn-off as a separate regeneration period with oxidant, flue gas and downtime. |

For dehydrogenation reverse the hydrogen balance where appropriate.
For example, ethylbenzene C₈H₁₀ → styrene C₈H₈ + H₂. Keep oxidative
hydrogen removal, aromatics recovery, inhibitor dosing and monomer finishing
as separate decisions (4). A hydrogen outlet need not meet make-up purity.

## Overlap and reuse

Checked `coverage.yaml` and the corresponding `processes/<id>/DESIGN.md`
route decisions (2). Reuse refers to the proposed vapour train.

| Entry | Fit and required change |
| --- | --- |
| `oxo-butanols-1` (#878) | Closest fit. D-004 lumps the beds into R-201. Preserve its S17 recycle and S18 hydrogen specification as a separate comparison case. |
| `2-ethylhexanol-1` | Partial. Vapour stage followed by liquid hydrogenation. |
| `1-4-butanediol-1` | Slurry variant for aqueous butynediol with suspended catalyst. |
| `hexamethylenediamine-1` | Slurry variant with gas lift, caustic and nickel retention. |
| `aniline-1` | Partial gas loop fit. Nitrobenzene reduction produces water and needs its own heat balance. |
| `cyclohexanone-1` | Partial for phenol vapour hydrogenation. Separate cyclohexanol dehydrogenation and its hydrogen return. |
| `hydroxylamine-1` | Slurry variant with nitric oxide, acid and suspended platinum. |
| `ibuprofen-1` | Batch ketone reduction needs catalyst separation and campaign accounting. |
| `styrene-1` | Adiabatic dehydrogenation variant with steam and ethylbenzene recycle. |
| `propylene-pdh-1` | Shares interheating. Moving beds and continuous regeneration require separate catalyst accounting. |
| `formaldehyde-1` | Outside the reaction model. Formox uses oxygen for methanol oxidation. |

#1419 already has `neopentyl-glycol-1`. #1129 and #1423 have product
entries for isopropanol and hexanediol. #1426 has `cyclohexanedimethanol-1`.
The `fatty-alcohol-ethoxylates-1` design identifies #979 as an upstream
fatty alcohol supply question. Retain #880 and #940
as overlap leads from #1452 pending issue-level verification. No child
issue proposed. Coordinate reuse under #174 and #306.

## Open points and next deliverable

After review, draw a **block flow diagram** with the pilot feed split and
a separately switchable plant gas loop. Check carbon and hydrogen closure,
inert accumulation and the condensate assay before attempting a balanced PFD.
Keep the library's assumed conversion and purge out of pilot validation.

- Screen an NRTL liquid model with a gas equation of state and Henry-law
  treatment for dissolved gases. Obtain independent vapour–liquid data,
  water–organic liquid split data if wet, and catalyst-specific rate data
  for discrimination (#341). No validated property or kinetic fit yet.
- Refer hydrogen solubility, activity decay and prediction of temperature
  rise versus recycle to core. Test against measured gas uptake, time on
  stream and bed temperature profiles before extrapolation.
- Review hydrogen containment, ignition, loss of feed or cooling, compressor
  trip, catalyst exposure to air and regeneration isolation. Metallurgy,
  relief basis and safe shutdown remain **OPEN**.

Review, acceptance and Project updates remain with the maintainers.
No plant approval or progression to 3D follows from this brief.

## Source register

1. [US 4,762,817 A, Aldehyde hydrogenation catalyst](https://patents.google.com/patent/US4762817A/en)
   (1988), [grant scan](https://patentimages.storage.googleapis.com/a0/cd/b4/aa5a4c79ea5181/US4762817.pdf),
   cols. 9–10, particularly col. 9 lines 15–28 and Example 1 above.
   Read the public scan. Factual observations only, no reproduction or
   inference of industrial performance.
2. Repository coverage register and process design records listed above,
   especially `oxo-butanols-1` D-004 to D-006. Read for route and interface
   comparisons under the library data licence (CC BY 4.0).
3. Ullmann, [Hydrogenation and Dehydrogenation](https://doi.org/10.1002/14356007.a13_487.pub3),
   pub3, §§1.3, 1.5, 2.4, pp. 2–7, 16–17. Issue scope read only.
4. Ullmann, [Styrene](https://doi.org/10.1002/14356007.a25_329.pub2),
   pub2, §§4.1.1–4.1.5, 5–6, pp. 532–536, 538–539. Issue cross-reference read only.
5. Ullmann, [Catalytic Fixed-Bed Reactors](https://doi.org/10.1002/14356007.b04_199.pub2),
   pub2, §§1.3.2, 1.6, 2, pp. 17–20, 38–44, 54–64. Issue cross-reference read only.
6. Ullmann, [Stirred Tank Reactors](https://doi.org/10.1002/14356007.b04_167.pub2),
   pub2, §§6.2–6.3, 7, 8.1, pp. 423–426, 429–431. Issue cross-reference read only.

Entries 3–6 are reading pointers only. The chapters were not independently
consulted for this brief and supply no numerical inputs or reproduced material.
