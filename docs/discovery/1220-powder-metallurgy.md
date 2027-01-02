---
stage: design-brief/v1
issue: 1220
gate: unaccepted
reviewed: false
process_id_reserved: null
process_id: null
family: out-of-taxonomy
family_note: powder metallurgy
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: absent
---
# Powder metallurgy · press-and-sinter steel spacers

**Proposed, unreviewed discovery brief · P3** for [#1220](https://github.com/ChemE-as-Code/process-library/issues/1220).
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306).

**Functional unit (ASSUMED)** is 1 t of accepted, as-sintered annular spacers at inspection.
Select purchased Astaloy CrM, a water-atomised iron powder prealloyed with 3 wt% Cr and
0.5 wt% Mo. Bergman [A, abstract] reports 7.1 g/cm³ sintered density for fatigue specimens
with 0.45% graphite sintered at 1120 °C. Adopt that density as the spacer target (ASSUMED).
Graphite addition and final carbon assay are different quantities. Deployment for this part is unverified.

## Route and battery limits

[Iron and steel powder](1672-iron-and-steel-powder.md) stops upstream of pressing.
Its plain iron case would need alloy control in the melt to supply this grade.
Exclude melting, atomisation, annealing and powder finishing here. See
[cemented carbides](1609-cemented-carbides.md) for hardmetals.

| Candidate | Evidence and demonstrated scale | Decision for this geometry |
| --- | --- | --- |
| Uniaxial die pressing and continuous belt sintering | Specimens [A] and demonstrated mesh-belt furnace capacity of 206 kg/h [B, p. 61]. Throughput for this spacer remains OPEN | Straight bore and parallel faces allow axial ejection around a core rod. Residual porosity acceptable by assumption. |
| Metal injection moulding | OPEN | No intricate features to justify binder compounding, debinding and shrinkage control. |
| Hot isostatic pressing | OPEN | Encapsulation and pressure cycles would serve a near-full-density requirement absent here. |

Proposed line (ASSUMED) receives alloy powder, graphite and wax lubricant. Cr and Mo enter
in the powder only. Weigh and blend, fill the die, compact, eject and check green parts.
Segregate clean green rejects for controlled breakup, screening and return to blending
subject to flow and chemistry checks. Delubricate on the belt, sinter under nitrogen and
hydrogen, cool under protection and inspect density, dimensions and cracks. Bypass optional
sizing before inspection in this case. Send sintered rejects to external steel recycling.
Exclude machining, separate heat treatment and oil impregnation.

Route lubricant vapours and spent once-through atmosphere to controlled oxidation and
monitored exhaust (ASSUMED, treatment design OPEN). Include gas mixing, purging,
cooling utilities and exhaust treatment within the eventual equipment boundary.

## Solids balance per functional unit

Illustrative steady state in kg. All inputs and splits below are ASSUMED except the
graphite proportion from [A], interpreted here on dry blend. All sums are calculated.

- Fresh dry blend 1,020 includes graphite 1,020 × 0.0045 = 4.59 and purchased powder
  1,020 − 4.59 = 1,015.41. Add 8 lubricant. Ignore dust loss and inventory change.
- Press feed = 1,028 fresh + 12 returned green scrap = 1,040. Return 12 of unchanged
  composition and send 1,028 to the furnace.
- Remove all 8 lubricant, 0.6 carbon from graphite and 0.8 oxygen from surface oxides.
  For this illustration they leave as 8 lubricant-derived vapour equivalents and
  1.4 CO (C:O mass ratio 12:16, ASSUMED rounded atomic masses). Retained graphite-derived
  carbon = 4.59 − 0.6 = 3.99. Neglect other carbon, gas uptake and hydrogen reduction.
- Cooled solids = 1,028 − 8 − 1.4 = 1,018.6. Reject 18.6 and accept 1,000.
  **Closure** = 1,028 − (1,000 + 18.6 + 8 + 1.4) = 0 kg before exhaust oxidation.
  The internal return cancels. Gas and combustion balances remain OPEN.

## Utilities and library interfaces

Use **0.56 kWh/kg (560 kWh/t)** to screen sintering. The 600 mm mesh-belt furnace
at 206 kg/h and 1130 °C [B, p. 61] most closely matches the selected belt route at
1120 °C. At 1130 °C the roller-hearth furnace used 0.40 kWh/kg at 235 kg/h [B, p. 61].

[B, pp. 56–57, Fig. 5 and accompanying discussion] describes an average component
in an average PM plant running many processes, with a continuously operated, fully
loaded furnace. On that basis, compaction uses 0.8 kWh/kg (800 kWh/t), sintering
1.5 kWh/kg (1,500 kWh/t) and the protective atmosphere a separate 0.15 kWh/kg
(150 kWh/t). The Fig. 5 sintering estimate is about 2.7 times the mesh-belt value.
Keep it for comparison only. The different bases preclude averaging the two.

Press motor readings, furnace carrier split and accepted yield for this spacer remain
OPEN. Keep the ideal sensible heat separate.
With ASSUMED mean heat capacity 0.65 kJ/(kg K) and inlet 20 °C, heating the accepted
metal alone requires 1,000 × 0.65 × (1,120 − 20) = 715,000 kJ (about 199 kWh/t) before recovery,
excluding reactions, rejects, belt, gas and losses.

[C, p. 4, flow discussion] estimates 75–100 standard ft³ per furnace hour per inch of belt
width for nitrogen-based operation with openings at most 3 inches high. For an ASSUMED
20-inch belt that gives 1,500–2,000 standard ft³/h. Select 90 vol% nitrogen and 10 vol%
hydrogen from the CrM trial [D, Table 2], hence 150–200 standard ft³/h hydrogen
(total × 0.10). Reference state, purge demand and accepted kg/h are OPEN.
Do not infer consumption per tonne from belt width alone.

- `processes/hydrogen-1/DESIGN.md` (product gas decision) gives 99.9 mol% hydrogen,
  balance nitrogen. Correct blending for dilution. `processes/asu-1/DESIGN.md`
  (stream 9, GAN) specifies at most 10 ppm oxygen with 0.2 ppm simulated.
  Neither establishes the mixed gas dew point at the hot zone. [D, Fig. 26] gives
  −32 °C for CrM at 2.7 vol% hydrogen. Recheck oxide equilibrium at the chosen
  hydrogen fraction [D, Fig. 41], specify residual oxygen and moisture limits and
  verify drying and leakage before accepting either supply.
- `lci/open/steel-routes.yaml` includes `pig-iron`, `direct-reduced-iron` and
  `crude-steel-eaf`. `lci/open/consumables-w7.yaml` includes bulk `copper`
  (unused). None supplies press-ready powder. No matching process producer identified
  for CrM powder, PM-grade graphite or compaction wax.
- Screening backgrounds in `lci/open` include synthetic and natural flake graphite
  (`inorganics-gases-fertilisers.yaml`) and paraffin wax (`chemicals-organics-b3.yaml`).
  These entries lack PM-grade specifications.

## Before opening a process folder

- Obtain a drawing, acceptance tolerances, material certificate, lubricant formulation,
  pressure versus green density data, ejection loads and dimensional change on cooling.
- Verify line scale, belt loading, residence and cooling profiles, carbon and oxygen assays,
  exhaust speciation, scrap disposition and permissible recycle fraction. Meter utilities
  against accepted mass across idle periods and production.
- Review hydrogen ignition on air ingress, especially at cold openings. Validate purge
  sequences, gas isolation and interlocks [D, §§6.3.1 and 6.4.2]. Assess suspended metal
  dust explosion risk at blending and reclaim [E, Overview]. Obtain blend explosibility
  tests and review dust collection and ignition control before equipment selection.

## Source register

Read relevant sections on 2026-12-30. Publication year OPEN where undated.

- A · Bergman (2003), [Chromium-Alloyed PM Steels with Excellent Fatigue Properties Obtained by Different Process Routes](https://www.hoganas.com/en/powder-technologies/technical-papers/pressing-sintering/chromium-alloyed-pm-steels-with-excellent-fatigue-properties-obtained-by-different-process-routes/). Grade, graphite, temperature and specimen density.
- B · [Powder Metallurgy Review, Winter 2022](https://www.metal-powder.tech/wp-content/uploads/2022/11/PM-Review-Winter-2022.pdf#page=56). Energy allocation and loading basis (pp. 56–57), furnace comparison (p. 61).
- C · Air Products (2011), [Techniques and Tips to Optimize, Control and Stabilize the Atmosphere Inside a Continuous Sintering Furnace](https://www.airproducts.com/-/media/files/en/330/330-11-006-us-techniques-and-tips-sintering-furnace.pdf#page=4). Flow estimate and opening condition.
- D · Linde (year OPEN), [Sintering of steels](https://static.prd.echannel.linde.com/wcsstore/REN_Industrial_Gas_Store/Sintering-of-steels-brochure-EN.pdf). Atmosphere selection, oxidation and fire hazards.
- E · OSHA (undated), [Combustible Dust – An Explosion Hazard](https://www.osha.gov/combustible-dust). Dust hazard screening.
