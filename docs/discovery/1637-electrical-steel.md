# Electrical steel

[Issue #1637](https://github.com/ChemE-as-Code/process-library/issues/1637) is a P3 discovery candidate under #306 and #174. `electrical-steel-1` is provisional. This brief is unreviewed and calculation maturity is unassessed.

## Product and gate choice

Select fully processed **non-oriented motor sheet** for the first inventory. It has a public magnetic benchmark [1] and allows a continuous finishing line without allocating a batch furnace across transformer grades.

The iron-and-steel entry in `coverage.yaml` assigns crude steel through casting to `iron-steel-1` (#659). Start at receipt of **solid cast low-impurity Fe-Si slab**. A supplier must qualify the chemistry separately. Generic cast steel cannot be assumed interchangeable. Exclude melting, refining, alloy addition and casting. Include slab reheating through inspection and recoiling of cooled, annealed, insulated sheet. Exclude packing, transport, stamping, core assembly, motor use and off-site recovery.

Using the issue descriptions in #1637, share rolling and strip handling with #1245 and coating equipment with #1246. Keep magnetic heat treatment and grade acceptance here within the broader magnetic materials topic (#1075). Send spent acid to a separate recovery boundary (#1599). No child issue proposed.

| Item | Reference basis | Evidence |
| --- | --- | --- |
| Output | 1 t dry coated coil at mill gate | ASSUMED accounting unit |
| Slab | Ambient, Fe balance, 3 wt% Si, low C, residual Al, S and N limits open | ASSUMED procurement target |
| Sheet | 0.35 mm nominal, M330-35A comparator | [1], grade equivalence unverified |
| Capacity and hours | 100,000 t/year over 8,000 operating h/year gives 12.5 t/h average | ASSUMED sizing scenario |
| Geography | EU mill, country and grid unspecified | ASSUMED for comparison with [2] |

Track **specific core loss at 1.5 T and 50 Hz**. The typical-to-maximum interval for the comparator is 2.98–3.30 W/kg [1]. Lower loss is desirable. Use 3.30 W/kg as the screening ceiling. Confirm test method, sample directions, gauge tolerance, stacking factor and interlaminar resistance before specifying purchases.

## Route selection

- **Non-oriented** [2, 3]. Reheat and hot roll, descale, pickle, rinse, cold roll to gauge and degrease. Select a moist hydrogen/nitrogen decarburising zone followed by continuous recrystallisation and grain growth, controlled cooling, insulating coating and curing. Confirm whether incoming carbon warrants the wet zone and whether hot-band annealing is needed. Aim for low loss across in-plane directions.
- **Grain-oriented** [4–6, 9]. For transformer strip, control precipitates through hot rolling and hot-band treatment. After cold reduction and decarburising primary annealing, apply MgO separator, rewind and box anneal at high temperature. Inhibitors restrain ordinary grain growth until preferential growth of Goss grains during secondary recrystallisation. MgO reacts with surface silica to form a forsterite film. Remove excess powder, flatten and apply insulating phosphate tension coating. Laser domain refinement is optional and outside the reference gate. Assess this variant separately along the rolling direction.
- **Reheat choice for oriented grades** [4, 5]. Conventional high reheat above 1,350 °C dissolves inhibitor particles for later precipitation. Lower reheat reduces furnace demand but can leave coarse precipitates. Strip nitriding after reduction can supply nitrogen for fine AlN inhibition. Compare furnace savings against nitriding duty and texture yield before selecting either variant.

## Screening mass check

ASSUMED illustrative splits in kg per tonne shipped, solely to test accounting. No grade-specific yield or coating pickup was established. Track slab-derived mass separately from externally added oxygen and liquid carriers.

| Step | Calculation (kg) |
| --- | --- |
| Slab to hot band | 1,050 feed − 20 metal equivalent in scale = 1,030 |
| Pickle and rinse | 1,030 − 5 residual scale and dissolved metal on the same basis = 1,025 |
| Cold roll and trim | 1,025 − 28 recyclable scrap = 997 |
| Anneal | 997 − 0.3 carbon to gas = 996.7 |
| Finish | 996.7 + 3.3 retained dry insulation = 1,000 |

MgO separator consumption is zero by route choice. Assume complete dry coating transfer for this check. Input 1,050 + 3.3 = 1,053.3 kg equals output 1,000 + 20 + 5 + 28 + 0.3 = 1,053.3 kg, residual 0%. Substrate yield is 996.7/1,050 = 94.9%. This excludes oxygen uptake, acid, rinse water, emulsion and gas balances. Measure gross coating use and rejects. For oriented coils obtain MgO applied, film retention and wash-off separately.

## Energy and utilities

Use rounded generic final-energy intensities [7] as ASSUMED proxies per tonne leaving each stage. Hot-strip electricity and cold rolling electricity together give (0.3 × 1.030 + 0.3 × 0.997)/0.0036 ≈ **169 kWh/t shipped**. Corresponding fuel is 1.3 × 1.030 + 0.1 × 0.997 ≈ **1.44 GJ/t shipped**. Check reduction schedule and auxiliary loads before scaling.

For continuous annealing [2], multiplying the thermal range of 0.775–1.483 GJ/t by 0.9967 gives **0.77–1.48 GJ/t shipped** as a fuel proxy. The same comparison gives about 48–66 kWh/t electrical and 0.12 GJ/t steam. Verify metering boundaries before adding these to mill duties. Neither coating cure nor oriented box annealing has a separate estimate. Hydrogen and nitrogen makeup per tonne remain unknown. Obtain purge, leakage, recycle, dew point, cooling-water return and heat recovery data.

## Review and next work

Review hydrogen ignition and air ingress, nitrogen asphyxiation, CO release, furnace burns, coil movement, roll nips, acid mist and oily effluent. Check isolation, ventilation, gas detection, acid-compatible linings and segregation of scale, spent liquor and oily sludge with the site team.

The next bounded deliverable after review is a **single-grade measured inventory**. Reconcile one slab campaign against saleable coil, weigh scrap and coating solids, and match utility meters to that campaign. Obtain carbon assays to test C + H₂O → CO + H₂ against CO₂ formation and surface oxidation. Record furnace temperature, pressure, residence time and gas composition by zone. Use solid enthalpy data and screen ideal-gas properties for the atmosphere. Carbon diffusion, texture evolution, pickling chemistry and recycle splits need independent data. No catalyst assumed. Acceptance, Project updates and any later flowsheet decision remain with maintainers.

## Source register

Public excerpts read as indicated. Unless specified, reuse licence unverified, facts and citations only. Patent disclosure gives no assurance of freedom to operate.

1. SIJ [SIWATT M330-35A](https://cms.sij.si/storage/314/SIWATT-M330-35A.pdf), technical sheet p. 1, magnetic properties. Vendor copyright.
2. European Commission [Ferrous Metals Processing BREF](https://wetswegwijzer.nl/brefs/ferrometaalbewerking.pdf#page=124), December 2001, printed p. 84, A.3-17 continuous annealing. Historical comparator only.
3. [US5803988A](https://patents.google.com/patent/US5803988A/en), examples on rolled strip, annealing and coating cure.
4. [Materials 13 (2020), 5581](https://doi.org/10.3390/ma13235581), introduction on inhibitor dissolution and slab reheating, CC BY 4.0.
5. [US6406557](https://patents.google.com/patent/US6406557), background on nitrogen addition and AlN precipitation.
6. [US20160108493A1](https://patents.google.com/patent/US20160108493A1/en), description of slab heating and separator before bell annealing.
7. Worrell et al., [LBNL-62806 Rev. 2](https://eta-publications.lbl.gov/sites/default/files/industrial_best_practice_en.pdf), February 2008, Table 2.1.3, pp. 7–8, hot strip and cold rolling.
8. [Ullmann’s Magnetic Materials](https://doi.org/10.1002/14356007.a16_001), original edition, §5.1.1, pp. 107–112 per issue. Licensed discovery pointer only, not independently accessed or used for inputs.
9. [US20140272399A1](https://patents.google.com/patent/US20140272399A1), background on forsterite formation and phosphate tension coatings.
