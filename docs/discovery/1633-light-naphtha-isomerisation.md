# Light naphtha isomerisation

[Issue #1633](https://github.com/ChemE-as-Code/process-library/issues/1633) ·
[refinery tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
[#174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Proposed brief, awaiting human acceptance.** Reserve the candidate
`light-naphtha-isomerisation` for stabilised C5/C6-rich gasoline blendstock.
Use the conventional fractionation recycle case in A as the reference. It
provides a feed assay, separate product cuts, octane and a heat demand against
which to test the recycle. No process ID, plant design or model is approved.

## Interfaces and scope

The [coverage register](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml)
has no matching light isomerate route. Its
[butane-isomerisation-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/butane-isomerisation-1)
already converts normal butane to isobutane with a deisobutaniser recycle.
Keep that supply to [alkylation #1275](https://github.com/ChemE-as-Code/process-library/issues/1275)
there. Butanes carried into this unit are light ends or blend components.
Offer separated light ends to [LPG recovery #1067](https://github.com/ChemE-as-Code/process-library/issues/1067)
after treatment. These issue interfaces follow the descriptions in #1633.

For [feed #649](https://github.com/ChemE-as-Code/process-library/issues/649),
distinguish the following battery limits.

- [refinery-distillation-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/refinery-distillation-1/DESIGN.md)
  sells untreated full-range naphtha. Require upstream hydrotreating and a
  light/heavy split even though its crude assay distinguishes a light cut.
- [hydrocracking-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/hydrocracking-1/process.yaml)
  exports a separate C5/C6 cut (product LN). Check its actual isomer, cyclic,
  sulfur and water assay before substituting it for the reference feed.
- [catalytic-reforming-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/catalytic-reforming-1/DESIGN.md)
  ([#637](https://github.com/ChemE-as-Code/process-library/issues/637)) takes the
  hydrotreated heavy cut. Its upstream splitter could supply the light sister
  cut. The reformer itself supplies net gas to the hydrogen header. Confirm
  purification, pressure and available hydrogen before crediting that stream.

**ASSUMED study basis** — an integrated EU refinery at A's fresh liquid feed
rate of 52.143 t/h (52,143 kg/h divided by 1,000). Report inputs per tonne
of combined liquid isomerate delivered to blending. Annual hours, stream
delivery temperatures and pressures, feed contaminant limits, contractual
research octane number (RON) and Reid vapour pressure remain open. A's
89.8 RON is a comparison point only. Check volatility especially carefully
because the pentane-rich bypass joins the product.

## Route decision

Once-through operation avoids a recycle column but leaves equilibrium
normal paraffins in the blend. A total-isomerisation alternative would capture
straight chains on molecular sieve, return desorbed normals and export the
branched fraction (B, C). This can recover normal pentane as well as normal
hexane. Bed capacity, switching sequence, purge medium, cycle time and
regeneration duty need a matched case.

Select A's Figure 1 configuration. Bypass an isopentane-rich overhead from
a deisopentaniser to product. Combine bottoms with the deisohexaniser's
normal-hexane-rich side draw, contact with hydrogen over chlorided Pt/alumina,
stabilise the effluent, then fractionate the liquid in the deisohexaniser.
Blend its overhead and small heavy bottoms with the bypass. The side draw
also returns less branched material and increases reactor load. Normal pentane
can still escape overhead. Retain the conventional reboilers for comparison
before considering A's heat integration.

Lower temperature favours branching because skeletal branching is mildly
exothermic. B reports rising vapour equilibrium abundance of 2,2-dimethylbutane
on cooling below 400 °F and poor double branching above 600 °F. Its example
discussion gives roughly 30–45% as the equilibrium ceiling range for its
dimethylbutane index. This is neither a feed conversion nor a prediction for
A. Cooling also slows reaction. Chlorided alumina provides low-temperature
activity at the cost of strict drying and chloride management. A Pt/zeolite
alternative tolerates more water and sulfur but generally needs higher
temperature (B). Sulfated zirconia avoids continuous chloriding and the
associated effluent treatment (C). Require comparable activity, life and
yield data before switching.

A uses two serial reactors at 120 °C inlet each, respectively 35 and 33 bar
absolute, space velocity 2 h⁻¹ and inlet H₂/hydrocarbon 0.1 mol/mol.
Confirm space-velocity basis, phase and bed profiles. ASSUMED fixed beds.
The inlet ratio does not measure net hydrogen consumption.

## Reconstructed mass check

Calculated tonnes per 100 t fresh hydrocarbon from A, Tables 1–4, Figure 1
case. For each family sum each cut's mass rate times its family mass
fraction and divide by 521.43 kg/h per basis tonne. Combine the two
deisohexaniser cuts and the bypass (35,550 + 236 + 15,754 kg/h).
Use cut totals for closure because assay percentages are rounded.

| Family | Fresh feed | Combined liquid |
| --- | ---: | ---: |
| Butanes | 1.20 | 1.52 |
| Isopentane | 32.40 | 63.86 |
| Normal pentane | 43.00 | 12.01 |
| Acyclic hexanes explicitly labelled as such | 17.60 | 19.04 |
| Cyclics including feed benzene | 3.50 | 2.01 |
| Feed labelled 2-methylhexane / product C7+ | 2.30 | 0.40 |
| **Hydrocarbon stream total** | **100.00** | **98.84** |
| **Net external H₂ input** | **H, unknown** | **accounted separately below** |

A labels an unexpectedly large feed fraction 2-methylhexane. Verify that
identity before fitting a carbon balance. The calculated liquid yield
51,540 / 52,143 agrees with A's rounded 0.988 (Table 6).

- Skeletal rearrangement examples are n-C₅H₁₂ ⇌ i-C₅H₁₂ and
  n-C₆H₁₄ ⇌ 2,2-dimethylbutane (C₆H₁₄). Neither consumes net hydrogen.
- Benzene saturation follows C₆H₆ + 3 H₂ → C₆H₁₂. ASSUMED complete
  saturation of A's 0.40 t benzene with nominal atomic masses C = 12 and
  H = 1 gives 0.40 × 6 / 78 = 0.031 t H₂. Hydrocracking, for example
  C₆H₁₄ + H₂ → 2 C₃H₈, would add demand.

For the hydrocarbon and hydrogen envelope, unreported exits by difference
are 100 + H − 98.84 = 1.16 + H t. With saturation alone and no excess gas
loss (ASSUMED illustration), 100.031 t in = 98.840 liquid + 1.191 t residual
out. This closes by construction. A measured stabiliser gas assay and
hydrogen balance are still needed to verify closure independently.

## Inside the proposed unit and next check

Include feed and make-up gas drying, local compression, heating, cooling,
chloride injection, stabilisation, recycle and product cooling. Hydrogen
production, upstream treatment and splitting, downstream blending and final
waste disposal stay outside. Include an ASSUMED caustic wash for acidic gas
and track spent brine, dryer purge and spent catalyst separately. C identifies
the chloriding step. Promoter identity and dose, chloride partition and wash
consumption remain open. Safety review gaps include hydrogen release and
ignition, saturation hot spots, wet chloride corrosion, metallurgy, relief
loads and isolation of promoter storage.

A's Table 6 gives 35.3 MW total reboiler load, or 35.3 × 3.6 / 51.54 =
2.47 GJ/t liquid. Steam grade and consumption, fuel, electricity and cooling
per tonne remain open. Screen Peng–Robinson (ASSUMED) for hydrocarbon flashes
and columns. Verify close-boiling VLE, hydrogen solubility and aqueous wash
LLE separately. Reuse the butane study's stabiliser and scrubber concepts
after checking the changed composition.

**Next deliverable after review** — a block flow diagram with a stream
ledger for A's conventional case. Test combined yield, RON, reboiler load
and A's Table 6 reactor throughput of 58,223 kg/h. Obtain independent
cut recoveries, gas rates, an octane blending method, phase equilibrium
data, kinetics, per-pass and overall conversion and selectivity, and catalyst
life before attempting a balanced PFD. No automatic progression to 3D.

## Source register

Open patent sections read for this brief. Use attributed technical facts
and independent calculations only. No reproduction or patent clearance implied.

- **A** — Axens SA, [Naphtha isomerization process comprising two thermally integrated steps](https://patents.google.com/patent/US20170058203A1/en),
  US 2017/0058203 A1 (2017), Figure 1 description and Examples in Accordance
  with the Invention, Tables 1–6. Comparative example, plant validation unknown.
- **B** — Amoco Corp., [Process for the catalytic isomerization of light hydrocarbons](https://patents.google.com/patent/US5233121A/en),
  US 5233121 A (1993), Figure 1 discussion, low/high temperature catalyst
  comparison, feed drying and normal paraffin concentration paragraphs,
  performance index discussion for Examples 2–12.
- **C** — UOP LLC, [Process for increasing the concentration of normal hydrocarbons in a light naphtha stream](https://patents.google.com/patent/US20220274899A1/en),
  US 2022/0274899 A1 (2022), description of adsorber 46, isomerisation
  unit 60 and chloriding line 63. Equipment and catalyst options only.
  Its normal-paraffin product objective differs from this brief.
- **Discovery pointer only** — [Oil Refining](https://doi.org/10.1002/14356007.a18_051.pub2),
  Ullmann's Encyclopedia of Industrial Chemistry, pub2, §3.7.3, pp. 242–243.
  Read reported in #1633, not consulted here. No content or values reused.
