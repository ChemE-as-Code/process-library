# 1,4-Dioxane/water separation

Discovery proposal for [#2037](https://github.com/ChemE-as-Code/process-library/issues/2037)
under #306 and #174. Candidate `dioxane-water-separation` awaits review.
No process ID assigned. Calculation maturity and validation remain unassessed.

## Product and boundary

Adopt the atmospheric case in [Kruber and Skiborowski (2022), §3.3](https://www.mdpi.com/2227-9717/10/8/1482)
as a continuous comparison basis. Feed 10 mol/s of aqueous solvent at
30 mol% 1,4-dioxane. With molar masses 88.10 and 18.015 g/mol this gives
951.5 kg/h dioxane and 454.0 kg/h water, or 67.7 wt% dioxane.
This is a solvent recovery case. Dilute wastewater needs a separate assessment.

**ASSUMED** for a European site running 8,000 h/y (about 7,610 t/y
contained dioxane before losses), propose these acceptance tests:

- Recovered liquid at least 99.9 wt% 1,4-dioxane, water at most 0.1 wt%.
- Water to on-site treatment at most 10 mg dioxane/kg water stream.
  At roughly 454 kg/h this allows only 4.54 g/h in that stream.
  Confirm treatment acceptance separately from the site's discharge permit.

Include feed conditioning, columns, condensers, reboilers, vacuum or
decanter equipment, internal recovery loops and polishing to both targets.
Meter utilities and any entrainer makeup. Account separately for vents,
purges, spent media and off-spec material. Exclude synthesis, final
wastewater treatment and product distribution.

The coverage and manifest check found no standalone equivalent.
`processes/dioxane-1/DESIGN.md` already flags the azeotrope in DEG-based
manufacture (#1583). Require an impurity assay before using its output
here or accepting ethoxylate residues (#1534). The column, overhead
decanter and organic return in `acetic-acid-recovery-1` (#1459) provide
a useful layout precedent. Its solvent split is system-specific.

## Route decision

Advance **heteroazeotropic distillation for the next modelling study**.
The homogeneous minimum-boiling binary azeotrope at atmospheric pressure
(101.325 kPa absolute) contains about 47.2 mol% dioxane at 87.5 °C
(§3.3 above). A water-side column can approach it overhead while rejecting
water below. Further ordinary rectification at that pressure cannot cross it.

Kruber and Skiborowski (§3.3) identify two **primary-source leads**.
Both accounts below are secondary citations. The originals remain unread.

- Wu et al. (ref. 67) compared heteroazeotropic and pressure-swing
  distillation for dioxane/water with triethylamine impurities. They
  reported about 43% lower total annual cost (TAC) for the dividing-wall
  heteroazeotropic design than for pressure swing.
- Skouras and Skogestad (ref. 37) studied batch dehydration of dioxane
  with benzene.

Check the effects of impurities and operating mode before projecting
savings for this continuous binary feed.

Use the paper's water-immiscible benzene as a **simulation benchmark only**.
Test a dehydration column with overhead condensation, organic reflux and
aqueous phase recovery back through the water column. Verify that the
condensate actually splits at the proposed cooling temperature.
The published ternary study gives a specific starting point and the
binary alternative requires substantial recirculation even at ideal cuts.
Entrainer selection remains **OPEN**. Pressure swing avoids a third
component and becomes the preferred fallback if no acceptable solvent
passes screening or heat recovery reverses the duty comparison.

## Pressure sensitivity and recycle

**ASSUMED** ideal vapour, negligible liquid pressure correction and
temperature-independent van Laar parameters. This single-point extrapolation
needs vacuum VLE measurements. Use Python thermo 0.6.1 with chemicals 1.5.2
(MIT packages), Chemical.VaporPressure methods DIPPR_PERRY_8E for dioxane
and IAPWS_PSAT for water. Report individual computed facts under
[ADR 0037](../adr/0037-package-property-values-are-single-facts.md).
The bundled Perry correlation has a licensed source.

For liquid dioxane mole fraction x, set r = Ax / (Ax + B(1 − x)).
At an azeotrope solve both equations simultaneously with T in kelvin
and pressures in Pa:

- ln(P / Psat_dioxane(T)) = A(1 − r)²
- ln(P / Psat_water(T)) = Br²

At x = 0.472 and T = 360.65 K the left sides are 0.43877 and
0.46295. Fitting gives A = 2.08576 and B = 1.57973. At 25 kPa
absolute the same equations give 52.64 °C and x = 0.53535, a rise of
6.33 mole percentage points on reducing pressure. Convert with
w = 88.10x / (88.10x + 18.015(1 − x)). The vacuum overhead is
then 0.84927 mass fraction versus 0.81384 at atmosphere.

**ASSUMED** pure bottoms and azeotropic overheads as limiting cuts.
Feed the vacuum column with fresh solution and atmospheric overhead.
Its distillate feeds the atmospheric column on the dioxane-rich side.
Per tonne of dry dioxane bottoms, the atmospheric column takes 1 + R
tonnes and returns R tonnes to vacuum. Its dioxane balance gives
R = (1 − 0.84927) / (0.84927 − 0.81384) = **4.25 t/t**.
Finite approaches shrink the denominator and increase recycle.

## Energy screen per tonne of dry dioxane

**ASSUMED** saturated feeds, zero reflux allowance, no integration,
losses or sensible heat. Use mass-weighted latent heat at 361 K for
both pressures. The same package's Chemical.EnthalpyVaporization
gives about 0.399 GJ/t dioxane (DIPPR_PERRY_8E) and 2.288 GJ/t water
(HEOS_FIT). Compare vaporisation loads before vacuum work, polishing
and cooling. These estimates cannot size reboilers.

- **Pressure swing, ASSUMED** — vaporising both overheads takes
  5.25 × 0.684 + 4.25 × 0.751 ≈ **6.78 GJ/t**.
- **Heteroazeotropic, ASSUMED** — atmospheric preconcentration requires
  1 / 0.81384 = 1.229 t overhead, costing 1.229 × 0.751 = 0.92 GJ/t.
  Removing the remaining 0.229 t water once adds 0.229 × 2.288 =
  0.52 GJ/t. Additional circulation and recovery beyond the two single
  passes could consume up to 6.78 − 0.92 − 0.52 = **5.34 GJ/t** before
  parity with the binary screen. Match reflux, phase splits and heat
  integration before ranking actual utilities.

**Simulated benchmark.** Kruber and Skiborowski (§3.3) report reboiler
duties at 99.8 mol% purity for each product. Dividing by the dioxane
feed rate (951.5 kg/h) and converting units gives **1.52 GJ/t** for
401.5 kW with condensed distillate and **0.62 GJ/t** for 163.3 kW when
distillate enters the second column as vapour. The text leaves unclear
which reboilers these figures cover. Confirm that boundary before
comparing them with the two-column pressure-swing estimate.

**Water specification gap.** If the remaining 0.2 mol% is all dioxane,
the mass-fraction equation above gives w ≈ 0.0097. The water product
could therefore contain up to about 1 wt% dioxane (10 g/kg), roughly
1,000 times the proposed 10 mg/kg limit. The benchmark duties exclude
the extra stripping or polishing needed to meet that limit.

## Evidence and review gates

- Reviewed open article excerpts from Kruber and Skiborowski, introduction,
  §3 and §3.3, and Appendix A captions. The other cases concern ethanol
  dehydration and ethyl acetate/isooctane. The benzene case is a design
  calculation. Obtain independent ternary vapour–liquid and liquid–liquid
  equilibrium data, including tie lines and trace partitioning. Check
  solvent losses and residual limits in both products.
- [Ullmann's Dioxane](https://doi.org/10.1002/14356007.a08_545.pub2) and
  [Skiborowski et al., conceptual design chapter](https://doi.org/10.1016/B978-0-12-386547-2.00008-9)
  remain bibliographic pointers. Full chapters unreviewed. Only individual
  facts and original calculations used here. No rights assumed to republish
  source figures, tables or simulator data.
- [NIOSH, benzene, exposure discussion](https://www.cdc.gov/niosh/idlh/71432.html)
  flags occupational carcinogenicity. Require substitution, exposure,
  flammability, emissions and containment review for any entrainer.
  Resolve peroxide testing, storage history, inhibitor compatibility,
  concentration limits and safe residue handling before heating trials.
  Site and product owners must confirm capacity, specifications and
  safeguards before brief acceptance.
