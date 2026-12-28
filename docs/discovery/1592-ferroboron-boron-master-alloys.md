# Ferroboron and boron master alloys

[Candidate #1592](https://github.com/ChemE-as-Code/process-library/issues/1592)
under #306 and #174. P3, reference collection. Proposed discovery brief only.
No committed process ID. Calculation maturity and review **not assessed**.

## Product and boundary

Select **19.6 wt% B ferroboron** for steel addition, targeting low residual
aluminium. This is the mean tap assay in the
[US4569691A specific example](https://patents.google.com/patent/US4569691A/en#description).
Use carbothermic reduction in a low-shaft electric furnace to avoid adding
aluminium reductant. Carbon pickup limits the grades this route can serve.
Confirm maximum C and Al with a buyer before assigning a standard grade.
For a tighter carbon limit, compare aluminothermic co-reduction of boron
and iron oxides in a self-heating refractory pot or with arc assistance.
That choice introduces residual Al and an alumina-rich slag.

Use one tonne of tapped alloy, cast, cooled, crushed and screened to solid
lumps at the works gate (ASSUMED no finishing loss). Size cuts, annual
capacity, site and grid are open. Start at receipt of solid refined boric
acid, iron oxide and wood-derived reductants. Include weighing, mixing,
charging, smelting, tapping, slag separation, finishing and gas cleaning.
Exclude mining, acid refining (#772), steelmaking (#1159) and amorphous
metal production. Revisit the mine boundary if comparing local colemanite
with delivered acid or anhydrous B₂O₃. Obtain supply distances, moisture,
gangue and refining burdens before comparing furnace energy and recovery.

## Screening balance per tonne

The patent's specific example reports about **95% B yield**. Interpret this
as charged oxide B recovered in metal over the campaign (ASSUMED). Use
rounded molar masses in kg/kmol from
[CIAAW standard atomic weights](https://ciaaw.org/atomic-weights.htm).
For a binary Fe–B approximation, the target contains 196 kg B and 804 kg Fe.

- Dehydration follows 2 H₃BO₃ → B₂O₃ + 3 H₂O. At complete recovery,
  196 / (2 × 10.81) = 9.066 kmol B₂O₃, or 631.2 kg, would suffice.
  At 95%, charge 631.2 / 0.95 ≈ **664.4 kg oxide equivalent**.
  The difference represents 196 / 0.95 − 196 = **10.3 kg B** outside the alloy.
- Scale the patent's burden ratios on its reported 57.1% oxide equivalent.
  Acid feed is 664.4 / 0.571 ≈ **1,164 kg**. Per tonne, this implies
  0.935 × acid ≈ **1,088 kg iron oxide**, 0.515 × acid ≈ **599 kg charcoal**
  and 0.50 × acid ≈ **582 kg sawdust and chips**. Added flux **0 kg**
  (ASSUMED from its omission). Verify the acid assay since pure H₃BO₃
  gives only 69.62 / (2 × 61.83) ≈ 56.3% oxide equivalent.
- The example's 69.9% Fe assay supplies 1,088 × 0.699 ≈ **760 kg Fe**,
  leaving about **44 kg Fe** unexplained against the binary target even
  before losses. Use the assay pending confirmation of the printed oxide
  formula. For a separate stoichiometric check, assume pure Fe₂O₃ and full
  Fe recovery. This requires 804 × 159.69 / 111.69 ≈ **1,150 kg Fe₂O₃**.
- B₂O₃ + 3 C → 2 B + 3 CO and Fe₂O₃ + 3 C → 2 Fe + 3 CO give
  3 × (9.066 + 804 / 111.69) ≈ 48.8 kmol each of C and CO.
  That is **586 kg C** (× 12.01) and **1,367 kg CO** (× 28.01)
  before combustion, assuming lost B remains oxidised. Charcoal supplies
  only 599 × 0.7336 ≈ 440 kg fixed C. Measure wood char yield, electrode
  loss, carbide formation and gas composition before closing carbon.

These checks expose why the patent yield and recipe cannot alone define a
balanced inventory. Obtain paired charge weights, full tap assays and furnace
hold-up changes from the same run.

## Electricity and slag

[Yücel et al., INFACON 7 (1995), pp. 647–654](https://www.pyrometallurgy.co.za/InfaconVII/647-Yucel.pdf),
p. 652, Table 5, gives a DC arc experimental benchmark at 18 wt% B.
On that grade, 35.13 kWh/kg B × 180 kg B/t = **6,323 kWh/t alloy**.
Holding specific energy per kg B constant gives **6,885 kWh/t** at 19.6%
(ASSUMED extrapolation). Meter furnace and auxiliaries separately.

The same study describes an iron borate melt (pp. 652–653, Table 7).
For a sensitivity case only, ASSUMED all unrecovered B exits in slag
at a rounded 20 wt% B based on the near-18% alloy trials. This gives
10.3 / 0.20 ≈ **52 kg iron borate slag/t**. The sampled reaction layer
may differ from discarded slag. Measure tapped slag mass and chemistry,
boron-bearing fume and dust, and internal condensation or dust return
before allocating losses. Test leachability before disposal or reuse.
Assign no slag credit.

## Other products and evidence limits

The [issue's discovery notes](https://github.com/ChemE-as-Code/process-library/issues/1592)
report a production-section read of
[Ullmann’s *Boron and Boron Alloys*](https://doi.org/10.1002/14356007.a04_281),
original edition, chapter 2, pp. 209–216. Use §§2.3–2.4.2 (pp. 210–213)
for feed and reduction alternatives, §2.5 (pp. 214–215) for grade checks
and §2.8 (p. 214) for gas cleaning. The licensed chapter was not independently
rechecked here. No quantitative inputs were taken from it.

- **Nickel boron** and **cobalt boron** each follow the issue's modelling
  notes on metal substitution. Screen oxide reduction with nickel for Ni–B
  and cobalt for Co–B. Carbon versus aluminium reductant remains open for
  each pending grade-specific evidence.
- **Copper boron** can use magnesium reduction of boron oxide in molten
  copper ([CN118389867A](https://patents.google.com/patent/CN118389867A/en),
  translated claim 1, steps 1–4).
- **Aluminium boron** uses fluoride salt addition to molten aluminium
  (issue modelling notes, aluminium master alloys). **Al–Ti–B** can use
  KBF₄ and K₂TiF₆ together in the melt
  ([US7988764B2](https://patents.google.com/patent/US7988764B2/en),
  description, reactive casting discussion of GB-A-2,257,985).
- Complex steel additives require separate multielement specifications.
  Elemental amorphous boron and boride ceramics including
  [titanium diboride #1467](1467-titanium-diboride.md) are excluded.

The linked public patent passages and conference paper were consulted for
route evidence and screening calculations only. Patent examples do not
establish commercial performance. Reuse only independently written analysis
and cited facts. Exclude source text, tables, figures and licensed datasets.

## Library fit and next decision

No matching ferroboron route was found in `coverage.yaml`,
`chemicals/chemicals.yaml` or `processes/`. Revisit charge preparation
and slag handling from `ferromolybdenum-1`, electric smelting and fume
collection from `silicon-metal-1`, and the alloy addition interface with
`iron-steel-1`. No child issue or new process is proposed.

In `lci/open/feeds-w8c.yaml`, `boron` is a climate screening proxy per kg
contained B. `boric-acid-by-its-boron` scales it to acid mass (see
`lci/README.md`). A sourced acid supply inventory would replace that
shortcut for this feed. A ferroboron inventory alongside the alloys in
`lci/open/ferroalloys.yaml` would replace counting just contained B for a
steel addition, including iron, reduction, local power and emissions once.

After grade review, the next bounded deliverable is a block flow diagram
with separate CO-rich gas, captured dust, cleaned gas and slag outlets.
Resolve CO treatment, molten metal hazards, cooling water, fan loads,
electrode and refractory consumption, furnace temperature, pressure and
residence time. Check Fe–B–C phase equilibria and oxide slag activities
against tap data before fitting conversion or recycle. No balanced PFD
or 3D work is authorised by this brief.
