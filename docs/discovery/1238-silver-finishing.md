---
stage: design-brief/v1
issue: 1238
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: inorganic-chemicals
family_note: ''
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
# Silver nitrate crystals and sterling silver

**Unreviewed discovery brief for [#1238](https://github.com/ChemE-as-Code/process-library/issues/1238). Maturity is not assessed.** P3, no ID reserved. Deployment of both exact flowsheets is **OPEN**.

Start either route with purchased bars or granules from [silver recovery and refining](798-silver-recovery-refining.md) (Boundary and functional unit, ≥99.99% Ag). All purchases below count contained metal. **ASSUMED** pure components for closure, with trace impurity partition **OPEN**. Exclude extraction, refining, packaging, off-site recovery and subsequent conversion to other salts, powders or fabricated goods.

**Prioritise nitrate for further discovery.** It fills the [photographic materials gap](1616-photographic-film-paper.md) (Silver nitrate input row). Checked against origin/main at `b9544a3d9`, the open `silver` activity in `lci/mappings.yaml` supplies elemental metal only. The title in `processes/nitric-acid-1/process.yaml` specifies 60 wt% acid. Use that strength for purchases, with internal dilution as needed. Keep sterling separate pending foundry data. Neither route is ready for promotion.

## Silver nitrate

Functional unit from #1238, **1,000 kg contained AgNO₃ in dry crystals** at the dryer. Target photographic grade as marketed by Ames Goldsmith (1). Customer limits on nitrite, metals and moisture are **OPEN**. The producer confirms manufacture and product forms. The proposed sequence draws on (2–4), with acid reuse **ASSUMED**.

Dissolve silver, clarify, evaporate, crystallise, separate and dry. Return mother liquor to concentration after a bleed to precious-metal recovery. Oxidise and absorb dissolver gas, return aqueous acid to dissolution and send tail gas to further treatment. Collect condensate for testing before reuse or discharge.

### Acid demand

Limiting reactions (2), coefficients *calculated* by atom balance. Actual gas split versus acid strength and temperature is **OPEN**.

- Dilute limit, 3 Ag + 4 HNO₃ → 3 AgNO₃ + NO + 2 H₂O.
- Concentrated limit, Ag + 2 HNO₃ → AgNO₃ + NO₂ + H₂O.

Per mole Ag the gross acid rises from 4/3 to 2 mol and gas from 1/3 mol NO to 1 mol NO₂ (*calculated*). Ideal recovery reactions (*calculated*) are 4 NO + 3 O₂ + 2 H₂O → 4 HNO₃ and 4 NO₂ + O₂ + 2 H₂O → 4 HNO₃. Complete recovery therefore leaves one mole of fresh acid per mole Ag before purge losses.

### Steady-state screen

All scenario inputs below are **ASSUMED** stress tests, with actual rates **OPEN**. All results and formula masses are *calculated*. Use rounded atomic masses (5) in kg/kmol, Ag 107.868, Cu 63.546, N 14.007, O 15.999 and H 1.008. Thus AgNO₃ is 169.872, HNO₃ 63.012 and water 18.015.

- Use the dilute limit and recover 90% of NO as acid. Count purchased oxygen at exact consumption, with no inert carrier. Return all absorber solvent internally from condensate. Only reaction water consumption affects net outputs.
- Take mother liquor containing 100 kg salt, 10 kg excess HNO₃ and 100 kg water. Recycle 99% uniformly (99, 9.9 and 99 kg respectively). Purge the remaining 1, 0.1 and 1 kg. Neglect entrainment, acid volatility and other losses. The circulating excess is distinct from net acid makeup.
- Fresh dissolution n = (1,000 + 1)/169.872 = 5.892672 kmol. Gross acid demand is 4n/3 × 63.012 = 495.079 kg. Send n/3 × 30.006 = 58.939 kg NO to absorption. Regenerate 0.9n/3 × 63.012 = 111.393 kg acid. Fresh pure acid F = 495.079 − 111.393 + 0.1 = 383.786 kg.

External balance in kg per functional unit, *calculated* with unrounded intermediates.

| Stream | Expression | kg |
| --- | --- | ---: |
| In, Ag | n × 107.868 | 635.631 |
| In, aqueous acid | F/0.60 | 639.643 |
| In, oxygen | 0.9n/4 × 31.998 | 42.425 |
| Out, dry salt | functional unit | 1,000 |
| Out, purge | 1 + 0.1 + 1 | 2.100 |
| Out, residual NO equivalent | 0.1n/3 × 30.006 | 5.894 |
| Out, net condensate | F × 2/3 + (2n/3 − 0.9n/6) × 18.015 − 1 | 309.705 |

Closure errors (*calculated*, inputs minus outputs before rounding) are zero kg for each check.

- Total mass, 1317.699 kg each way by summing the table.
- Ag, 635.631 kg in against 1,001 × 107.868/169.872 kg out, including 0.635 kg in purge.
- N, F × 14.007/63.012 = 85.312 kg in against (n + 0.1/63.012 + 0.1n/3) × 14.007 kg in crystals plus dissolved salt, free acid and gas.

With **ASSUMED** zero absorption credit, fresh HNO₃ rises to 495.179 kg (*calculated*, gross plus purge). Doubling the **ASSUMED** bleed to 2% at fixed liquor mass doubles Ag sent for recovery to 2 × 107.868/169.872 = 1.270 kg (*calculated*). No recovery credit is booked.

### Hazard boundaries

Nitric acid can burn tissue and dilution releases heat (6). Contain NOx through treatment and monitor for NO₂, which can cause pulmonary oedema (7). Silver nitrate intensifies combustion and is highly toxic to aquatic life (8). Segregate drains and retain silver-bearing water for recovery. Exclude ammonia and incompatible organics from silver equipment and wastes. Ammoniacal systems contaminated with acetylene can form explosive silver acetylide and alcohol contact can produce explosive silver fulminate (9).

## Sterling silver

Functional unit from #1238, **1,000 kg accepted cast sterling ingot** at the foundry. Sterling fineness is 925 parts Ag per thousand (10). **ASSUMED** binary balance of copper. Industrial producer for this ingot route **OPEN**.

Purchase Ag and Cu, induction melt with clean internal returns, cast, cool, trim and assay. Return gates and rejects to the next heat. Send collected dross and dust for external recovery. Exclude rolling. Cover gas, flux and cooling services are **OPEN** and outside this metal balance.

**ASSUMED** 100 kg cold returns and 1 kg melt loss as contained metal per functional unit, all streams at product composition. *Calculated* charge = 1,000 + 100 + 1 = 1,101 kg. Fresh metal = 1,001 kg, comprising 925.925 kg Ag and 75.075 kg Cu. Returns add 92.5 and 7.5 kg. Product takes 925 and 75 kg, residues take 0.925 and 0.075 kg. Both metal residuals are zero kg. At **ASSUMED** 2 kg loss, Ag purchase becomes 1,002 × 0.925 = 926.850 kg (*calculated*).

For a theoretical heat estimate **ASSUME** 25 °C to 1,100 °C, constant heat capacities across phases and additive pure-metal fusion heats with no mixing heat. Use Ag and Cu heat capacities of 0.234 and 0.387 kJ/(kg K) (11) and fusion heats of 11.3 and 13.1 kJ/mol (12). Including remelt, *calculated* heat in kWh is

`1101 × [0.925 × (0.234 × 1075 + 11300/107.868) + 0.075 × (0.387 × 1075 + 13100/63.546)] / 3600 = 115.07`.

Purchased melting electricity would be 115.07 divided by measured furnace efficiency (**OPEN**), plus separate auxiliaries. Check against alloy enthalpy and actual pour temperature before sizing.

## Evidence needed

**OPEN before Tier 1.** Confirm product assays, plant throughput and measured yields. Obtain dissolver strength and gas analysis, acid return concentration, crystallisation yield, liquor analyses, purge destinations and silver inventory. For sterling confirm producer, charge recipe, preferential oxidation and returns by assay.

**OPEN before Tier 2.** Close water and utility balances with evaporation, drying and cooling duties, measured NOx capture and final emissions, wastewater treatment and recovery yields. Obtain furnace power records, cycle times, atmosphere consumption, casting heat removal and independent plant checks for both routes.

## Source register

Public pages used for facts only. Commercial pages and compilations remain subject to publisher copyright. No reuse of source material implied.

1. [Ames Goldsmith](https://www.amesgoldsmith.com/products-services/silver-nitrate/), manufacturing and forms, company terms.
2. [CPM Group and Krastsvetmet](https://cpmgroup.com/files/Review%20of%20the%20Available%20Global%20Technologies%2C%20Krastsvetment%20and%20CPM%20Group%2C%20July%202022.pdf#page=33), p. 33 nitric parting, publisher copyright.
3. [EP0568259A1](https://patents.google.com/patent/EP0568259A1/en), background on conventional NOx scrubbing, public patent disclosure.
4. [WO1987005591A1](https://patents.google.com/patent/WO1987005591A1/en), description of purification and photographic nitrite concerns, public patent disclosure.
5. [CIAAW](https://ciaaw.org/abridged-atomic-weights.htm), abridged atomic weights, element rows (Ag rounded from standard weight [Ag](https://ciaaw.org/silver.htm)), CIAAW terms.
6. [NIOSH nitric acid](https://www.cdc.gov/niosh/npg/npgd0447.html), incompatibilities and symptoms, US federal work.
7. [NIOSH nitrogen dioxide](https://www.cdc.gov/niosh/docs/2017-202/pdfs/2017-202.pdf#page=18), PDF p. 18, US federal work.
8. [ICSC 1116](https://inchem.org/documents/icsc/icsc/eics1116.htm), classification and environment, ILO/WHO copyright.
9. [NOAA CAMEO](https://cameochemicals.noaa.gov/chemical/4443), reactivity profile, federal compilation with third-party references.
10. [UK Hallmarking Act](https://assets.publishing.service.gov.uk/media/5a7c5ff9e5274a7ee501a8ab/hallmarking-act-1973-with-palladium.pdf#page=24), PDF p. 24 sterling presumption, Crown copyright.
11. [OpenStax Physics](https://openstax.org/books/physics/pages/a-reference-tables), Appendix A specific heat entries, OpenStax textbook terms.
12. WebElements [Ag](https://www.webelements.com/silver/thermochemistry.html) and [Cu](https://www.webelements.com/copper/thermochemistry.html), enthalpy of fusion, WebElements copyright.
