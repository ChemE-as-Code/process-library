# Paste PVC by semi-batch microsuspension polymerisation · defined brief for [#1666](https://github.com/ChemE-as-Code/process-library/issues/1666)

**Recommendation.** Study a semi-batch microsuspension line making a K 70 homopolymer paste
resin: homogenise, polymerise while feeding more monomer dispersion, vent and recover the monomer, strip the latex under vacuum, spray dry,
mill and classify. This route has an open recipe and an open plant balance, and needs no seed
latex. Water evaporated in the dryer is the number that decides the energy result, so settle the
latex solids first.

`pvc-paste-1` is a candidate ID (P3), not a committed process. Calculation maturity and review
are not assessed. This is not a design approval and starts no 3D work.

## Route choice

All variants give a latex that is dried whole, so the emulsifier stays in the resin.

| Route | For | Against |
|---|---|---|
| Batch emulsion, water-soluble initiator | Simple and flexible; suits strongly shear-thinning pastes [1, Table 5.3] | Narrow, fine particles (about 0.2 µm) give viscous pastes [1, p. 96] |
| Seeded batch emulsion | Seed plus new particles give two size families and a tunable paste viscosity [1, p. 96] | Needs a seed campaign, seed storage and a second recipe |
| Continuous emulsion | High productivity, wide size distribution, low paste viscosity [1, p. 97] | Most emulsifier, so poorer clarity and water resistance [1, Table 5.3]; stripping is harder to combine with it [1, p. 228] |
| Microsuspension, monomer-soluble initiator. **Selected: semi-batch**, with dispersion fed continuously during each batch cycle [2] | Very low paste viscosity with little emulsifier [1, Table 5.3] | Needs a homogeniser; pastes tend to thicken under shear [1, p. 97] |

**Operating mode.** The reactor is filled, run and emptied once per cycle. Within the cycle it is
semi-batch: Example 1 of [2] starts with 110 kg monomer and feeds a further 16.0 kg (12.7 % of the
total) continuously as a second aqueous dispersion. The simple batch, without that feed, is the patent's
Comparative Example 1. It reached 93 % conversion, but needed full jacket cooling late in the cycle
[2, Table 1].

Semi-batch microsuspension is selected because:

- a patent example gives a full charge, conversion and work-up [2];
- a Chinese permit report gives a yearly balance for a microsuspension pilot, and describes
  microsuspension at a 200 kt/a plant [3]. The pilot charges everything before heating, so it is a
  simple batch: it checks monomer use, not the feeding policy;
- it needs no seed, so one semi-batch recipe describes the plant;
- a German microsuspension plant reported 170 g vinyl chloride per tonne to air, against 300 g/t
  for the other E-PVC reference plant [1, Table 5.8].

Seeded emulsion is the first alternative to add. Its recipe patents are [4] and [5].

## Reference grade

| Property | Basis | Evidence |
|---|---|---|
| Polymer | Vinyl chloride homopolymer, milled powder | **ASSUMED** scope |
| K-value | 70 | Two commercial paste grades list 70 [6, 7] |
| Primary particles | About 0.2–3 µm, single broad population | [2], general description. The distribution itself is **open** |
| Powder | At most 1 % retained on a 63 µm screen | Typical 1.0 % and 0.5 % [6, 7]; limit **ASSUMED** |
| Emulsifier in resin | 7.5 kg/t sodium dodecylbenzenesulfonate, plus 9.1 kg/t cetyl alcohol | Calculated from [2], all retained **ASSUMED**. Suppliers give words only: "medium" [7], "extremely low" [6] |
| Volatiles | 0.3 wt%, taken as water | [6]; 0.35 % in [7] |
| Residual vinyl chloride | At most 1 g/t | Industry charter [8] |

The emulsifier figure is in line with about 10 kg/t for emulsion PVC [1, p. 94] and with 0.75 wt% on
polymer in an emulsion example [4]. Patent [2] does not state a K-value. It polymerises at 45 °C,
while the K 70 emulsion example [4] runs at about 56 °C. A lower temperature normally gives a
longer chain, so **the temperature that gives K 70 with this recipe is open**.

## Boundary and basis

In: liquid vinyl chloride, demineralised water, emulsifier, cetyl alcohol and initiator at the
plant gate. Out: dry milled resin to the silo.

| Item | Basis | Status |
|---|---|---|
| Functional unit | 1 t resin as sold (0.3 % volatiles) | Defined |
| Included | Homogenising, polymerisation, gas holder and monomer recovery, latex stripping and storage, spray drying, bag filters, milling and classification | Defined |
| Optional product | Stripped latex at the storage tank | Defined |
| Excluded | Monomer and additive manufacture, wastewater treatment, vent incinerator, bagging, plastisol compounding (#1210) | Defined |
| Capacity | 50 kt/a, 6.25 t/h | **ASSUMED**. European sites listed separately for E-PVC had 10–110 kt/a in 1999 [1, Table 5.2] |
| Operating hours | 8000 h/a, dryers continuous behind semi-batch reactors | **ASSUMED**, as `pvc-1` |
| Geography | Western Europe; no site chosen | **ASSUMED** |
| Operating mode | Semi-batch: one initial charge, then continuous dispersion feed during part of the cycle | [2, Example 1] |
| Reactor size, cycle time, number of dryers | None selected | **Open** |

## Process sequence and reported conditions

1. **Disperse and charge.** The initial monomer, water, emulsifier and fatty alcohol pass a pressure homogeniser into the
   reactor holding the initiator [2]. Air is removed first, since oxygen forms vinyl chloride
   peroxides [3, p. 86–87].
2. **Polymerise.** 45 °C for 9.5 h, ending after a pressure drop of 1.5 kg/cm² from 6.0 kg/cm²;
   conversion 94 % (the patent's Table 1 prints 95 %) [2, Example 1]. **Semi-batch
   feed:** from 3 h to 8 h after reaching 45 °C, the second dispersion enters continuously at 6.0 kg/h
   (3.2 kg/h monomer), 30.0 kg in all. Conversion of the initial monomer is 25 % when feeding starts and
   83 % when it ends. The feed keeps the shrinking liquid against the jacket. The reaction then
   finishes without feed.
3. **Recover.** The pilot vents under its own pressure until 80 °C and 0.1 MPa gauge, then pulls
   to −0.06 MPa with a liquid-ring pump and adds defoamer [3, p. 86, 88].
4. **Strip.** Foaming and coagulation limit vacuum, temperature and time. Batch or batch-continuous
   external strippers strip best; thin-film units have a fixed residence time [1, p. 228].
5. **Dry.** An emulsion example uses air at 160 °C in and 60 °C out [5, Example 1]. The pilot
   reports about 180 °C in and 60 °C out, but in the same section heats the air to only
   130–150 °C [3, p. 88].
   Nozzles with atomising air are usual; spinning wheels save energy but are little used because
   of the paste rheology [1, 12.4.5].
6. **Mill and classify.** Dryer agglomerates of about 30 µm are broken down [1, p. 99].

## Mass balance per tonne of dry resin

### Recipe from the patent example

Example 1 of [2] is semi-batch. It charges 110 kg monomer, 110 kg water, 0.77 kg emulsifier, 1.1 kg cetyl alcohol and
0.10 kg initiator. From 3 h to 8 h it continuously adds 30.0 kg of a second dispersion made from 40 kg monomer and 35 kg of
1 % emulsifier solution.

- Monomer: 110 + 30.0 × 40/75 = 126.0 kg. Polymer at 94 %: 118.44 kg.
- Emulsifier: 0.77 + 14.0 × 0.01 = 0.91 kg. Water: 110 + 13.86 = 123.86 kg.
- Per kg polymer: emulsifier 0.007683, cetyl alcohol 0.009287, initiator 0.000844.
- Solids after monomer removal: 120.55 / (120.55 + 123.86) = **49.3 wt%** (calculated).

### Assumptions added here

| Quantity | Value | Status |
|---|---|---|
| Latex solids at the dryer | 45 wt% | **ASSUMED**: the recipe's 49.3 % diluted by rinse, seal and defoamer water |
| Solids lost as coagulum and washings | 1 % of solids formed | **ASSUMED**. The pilot lost 3.0 % of its polymer to wash water (283.9 of 9500 kg/a) [3, Table 4.2-2] |
| Vinyl chloride left in stripped latex | 0.25 kg | **ASSUMED**, inside the EU range (0.2–0.4 g/kg) [9, Table 1.11] |
| Other vinyl chloride to air | 0.05 kg | **ASSUMED** |
| Vinyl chloride to water | 0.005 kg | **ASSUMED**, inside 1–8 g/t [1, Table 13.9] |
| Recovered gas lost to the incinerator | 0.2 % | **ASSUMED**, as `pvc-1` D-006 |
| Resin dust after the filters | 0.10 kg | **ASSUMED**, inside 50–200 g/t [1, Table 13.9] |

All retained additives count as solids. Initiator nitrogen loss is ignored (**ASSUMED**).

### Total balance

Solids in the product are 1000 − 3 − 0.001 = 996.999 kg. Solids formed are
(996.999 + 0.10) / 0.99 = 1007.17 kg. Polymer formed is
1007.17 / (1 + 0.007683 + 0.009287 + 0.000844) = 989.54 kg, and the reactor charge is
989.54 / 0.94 = 1052.70 kg monomer.

| In | kg | Out | kg |
|---|---:|---|---:|
| Fresh vinyl chloride | 989.97 | Resin, including 3.00 water | 1000.00 |
| Emulsifier | 7.60 | Water evaporated in the dryer | 1215.68 |
| Cetyl alcohol | 9.19 | Solids in washings | 10.07 |
| Initiator | 0.84 | Water with those solids | 12.31 |
| Recipe water | 1034.83 | Resin dust | 0.10 |
| Added water, by difference | 196.16 | Vinyl chloride to air | 0.30 |
| | | Vinyl chloride to water | 0.005 |
| | | Vinyl chloride burnt | 0.126 |
| **Total** | **2238.59** | **Total** | **2238.59** |

The total closes to the displayed precision (0.00 %). Added water is set by the assumed solids, so
the closure checks arithmetic, not the plant.

### Vinyl chloride units

| Path | kg |
|---|---:|
| Polymer in the resin | 979.548 |
| Polymer in washings | 9.895 |
| Polymer in dust | 0.098 |
| Residual monomer in the resin | 0.001 |
| Monomer from the dryer | 0.249 |
| Monomer, other releases to air | 0.050 |
| Monomer to water | 0.005 |
| Monomer burnt | 0.126 |
| **Sum** | **989.972** |
| **Fresh monomer** | **989.973** |

The gap is 0.001 kg, or 0.0001 %. Unreacted monomer is 1052.70 − 989.54 = 63.16 kg, of which
**62.73 kg is recovered** and recycled. Lost monomer totals 0.43 kg.

**Check against the pilot** [3, Table 4.2-2]. It charges 10 000 kg/a, recovers 495.7 and makes 9210,
or 1.032 kg net monomer per kg resin against 0.990 here. About half of the gap is
its larger polymer loss; the other half is that it counts the product as pure polymer, while 2 % of the
resin here is additives and water. If all its charged water reaches the dryer, as its balance states, its latex is 43.4 % solids.
The report's raw-material table lists less water than its balance, so treat this as an indication.

## Drying load and energy

Water to the dryer = 997.10 × (1/solids − 1); 3.00 kg stays in the resin.

| Input | Value | Source or status |
|---|---|---|
| Dryer air, inlet and outlet | 160 °C and 60 °C | [5, Example 1], an emulsion latex; transfer to microsuspension **ASSUMED** |
| Ambient air | 20 °C, dry | **ASSUMED** |
| Latex inlet temperature | 60 °C, equal to the air outlet | **ASSUMED**. No source gives it; colder feed is tested below |
| Resin outlet temperature | 60 °C, equal to the air outlet | **ASSUMED** |
| Enthalpy of evaporation of water at 60 °C | 2357.7 kJ/kg | Calculated: saturated vapour 2608.8 less saturated liquid 251.2 kJ/kg (unrounded difference), IAPWS-95 [16] |
| Heat capacity of liquid water | 4.18 kJ/(kg K) at 45 °C | Calculated, IAPWS-95 [16]; constant from 25 to 60 °C **ASSUMED** |
| Heat capacity of resin | 0.9 kJ/(kg K) | `pvc-1` source register, SRC-5; use for all solids **ASSUMED** |
| Heat capacity of air | 1.01 kJ/(kg K) | Rounded from 1.0126 in `pvc-1` D-013 (`thermo` 0.6.1); constant from 20 to 160 °C **ASSUMED** |
| Density of dry air | 1.292 kg/Nm³ (0 °C) and 1.204 kg/m³ (20 °C) | Calculated, ideal gas at 101.325 kPa; molar mass 28.96 kg/kmol **ASSUMED** |
| Casing loss, atomising-air cooling, heat recovery | None | **ASSUMED** |

- Evaporation heat: 1215.68 × 2357.7 / 10⁶ = 2.87 GJ/t.
- Share of the air heat used: (160 − 60)/(160 − 20) = 0.714, so air heat is 2.866 / 0.714 = 4.01 GJ/t.
- Air: 4.01 × 10⁶ / (1.01 × 140) = 28 400 kg/t, or 22 000 Nm³/t.
- Latex at 25 °C instead of 60 °C (**ASSUMED** case): (1218.68 × 4.18 + 997.10 × 0.9) × 35 / 10⁶ =
  0.21 GJ/t more duty, or 0.29 GJ/t more air heat, giving 4.31 GJ/t.

| Latex solids | Water evaporated, kg/t | Evaporation heat, GJ/t | Air heat, GJ/t | Origin of the solids value |
|---:|---:|---:|---:|---|
| 40 % | 1493 | 3.52 | 4.93 | Stability limit claimed for microsuspension in [5] |
| **45 %** | **1216** | **2.87** | **4.01** | Reference, **ASSUMED** |
| 49.3 % | 1022 | 2.41 | 3.38 | Undiluted recipe [2], calculated |
| 55.6 % | 793 | 1.87 | 2.62 | Water content 44.38 % reached by late water addition [10, Example 2] |

From 40 to 55.6 % solids the dryer load falls by 47 %. The sources disagree on what is possible: [5]
puts the limit for microsuspension at about 40 %, while the charge in [2] implies 49 %. At 130 °C inlet
air, the pilot's lower air-heater figure [3, p. 88], the reference needs 4.50 GJ/t. Membrane concentration is a further option [11], though [10] calls
it costly and of little gain.

| Energy | This brief | E-PVC, BREF Table 5.9, p. 103 [1] | Reading |
|---|---:|---:|---|
| Heat, GJ/t | 4.0, dryer air only | 6–9, whole process | 45–67 % of the range. Stripping, heat-up, hot cleaning, dryer losses and less favourable solids are not in the 4.0 |
| Electricity, GJ/t | 0.42, dryer fans and atomising air only | 1.4–2.2 (389–611 kWh/t) | 19–30 %. Milling, homogenising, agitation, compression and refrigeration are not estimated |

The BREF values are 1999 data and assume steam-heated dryers. The electricity estimate is **ASSUMED**
throughout, except the calculated air flow. Moving 28.4 t air per tonne at 1.204 kg/m³ against 5 kPa with
65 % fan efficiency takes 51 kWh/t; 0.5 kg
atomising air per kg latex at 0.06 kWh/kg gives 66 kWh/t. The air rate is about 22 000 Nm³/t, against
"some 10 000 m³/t" for PVC dryers generally [1, 12.4.5].

Polymerisation releases 1539.7 kJ/kg (`pvc-1` D-005, from US 6 825 288 B2), so cooling is about 1.52 GJ/t resin.

## Vinyl chloride and dust emissions

| Limit | Value | Basis |
|---|---|---|
| Total to air, EU BAT 30 [9, Table 1.10] | 0.25–0.3 g/kg PVC | Yearly average. Includes drying, storage, openings, gas holder, wastewater and recovery. Up to 0.5 where thermal oxidation is not applicable and the plant is not directly associated with EDC/VCM production |
| In latex at the open system [9, Table 1.11] | 0.2–0.4 g/kg PVC | Yearly average |
| Recovery vent [9, Table 1.9] | Below 0.5 to 1 mg/Nm³ | Daily or sampling average. Up to 5 under the same two conditions |
| Dust from E-PVC drying [9, Table 1.3, note 32] | Up to 10 mg/Nm³ | Daily or sampling average |
| Industry charter, 2025 [8] | 300 g/t to air, 8 g/t to water, 400 g/t after stripping, 1 g/t in resin | Voluntary. Air and water are yearly averages; also covers microsuspension |
| US existing sources [12] | 1300 ppmw in stripped dispersion resin | Read from a reprint of Table 1. A later amendment was not checked: **confirm before use** |

The EU decision [9] is newer than the 2007 BREF (100–500 g/t to air [1, Table 13.9]) and should be the
reference. The balance releases 0.299 kg/t, at the top of the EU range and with no margin. Of that,
0.249 kg leaves in dryer air at about 11 mg/Nm³, so **the stripper, not an end-of-pipe unit, sets the
emission**. The assumed dust is about 4.6 mg/Nm³.

## Overlap with the library

- [`vcm-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/vcm-1/DESIGN.md)
  supplies the feed as 99.997 wt% liquid. Trace dienes disturb polymerisation even at mg/kg level
  [1, p. 94], so check them before linking.
- [`pvc-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/pvc-1/DESIGN.md)
  is the suspension case. D-001 leaves emulsion and microsuspension PVC "for its own entry" and quotes
  the same 6–9 GJ/t.
  - **Reusable:** heat of polymerisation, monomer and polymer properties, gas holder and recovery
    train, batch-recipe structure, thermal screening method.
  - **Different:** homogeniser, 0.2–3 µm particles instead of 50–200 µm [1, p. 95], foaming latex, vacuum
    stripping instead of a steam column, no centrifuge, spray dryer with bag filters, mill, and
    about ten times the surfactant. Its zero-order rate was fitted to a suspension batch
    and does not transfer.
- `coverage.yaml`, entry `pvc`, already has an `emulsion` variant, marked as not covered by `pvc-1`.
  A later process should fill that variant, not open a second PVC entry. No edit is made here.
- BREF [1, p. 100] notes that sites with both processes often send recovered monomer to the
  suspension plant, which tolerates it better. The reference recycles it internally (**ASSUMED**);
  export to `pvc-1` is the alternative.
- #1153 poly(vinyl alcohol) and #1369 poly(vinyl acetate) are separate products. Plasticisers are #1210.
  The emulsifier, cetyl alcohol and azo initiator have not been linked to library producers.

No child issues are proposed.

## Hazards

- **Vinyl chloride** is a human carcinogen and an extremely flammable gas, explosive at 3.6–33 vol%
  in air and heavier than air. The EU exposure limit is 1 ppm [13]. Main release points are reactor openings,
  the gas holder, the unstripped latex tank and sampling.
- **Runaway polymerisation.** Without cooling, and with the dispersion feed stopped, the adiabatic
  temperature rise is about 249 K from the start of the cycle and 189 K from 3 h, when feeding would
  begin (calculated below). Only 12.7 % of the monomer is fed, so stopping the feed does not make the
  reactor safe. Pressure would exceed any normal design value long before. The BREF lists
  inhibitor dosing, emergency cooling, backup agitator power and a controlled vent to recovery [1, p. 267].
  The backup power matters here because the initiator is monomer-soluble. Agitation failure, foaming
  relief flow and coagulated latex need their own study.
- **Peroxides** form in recovered monomer in contact with oxygen and can explode when liquid
  evaporates [1, p. 100].
- **Dust.** Fine PVC in air can explode [14]. The dryer, bag filters, mill and silos need
  ignition control and explosion protection. Ignition and explosion-severity data for this grade are open.
- **Hot resin** gives off hydrogen chloride on decomposition [14]. Avoid deposits in the dryer.

### Runaway inputs and arithmetic

| Input | Value | Source or status |
|---|---|---|
| Initial charge | 110 kg monomer, 110 kg water | [2, Example 1] |
| Conversion of that monomer at 3 h | 25 % | [2, Example 1] |
| Final conversion in the runaway | 94 % | **ASSUMED**, equal to the normal end point in [2] |
| Heat of polymerisation | 1539.7 kJ/kg | `pvc-1` D-005, from US 6 825 288 B2 |
| Heat capacity of liquid monomer | 1.634 kJ/(kg K) | 102.1 kJ/(kmol K) at 57 °C, `pvc-1` source register, SRC-6 (`thermo` 0.6.1), over 62.498 kg/kmol |
| Heat capacity of liquid water | 4.18 kJ/(kg K) | At 45 °C, IAPWS-95 [16] |
| Heat capacity of polymer | 0.9 kJ/(kg K) | `pvc-1` source register, SRC-5 |
| Heat capacity of the mixture during the rise | Constant at its starting value | **ASSUMED** |
| Vessel metal, additives, evaporation, venting, decomposition | Not counted | **ASSUMED** |

- From the start: 110 × 0.94 × 1539.7 / (110 × 1.634 + 110 × 4.18) = 249 K.
- From 3 h, with 27.5 kg polymer and 82.5 kg monomer: 110 × (0.94 − 0.25) × 1539.7 /
  (82.5 × 1.634 + 27.5 × 0.9 + 110 × 4.18) = 189 K.

These are screening figures for the size of the hazard. They give neither a peak temperature nor a
relief basis.

## Weakest numbers

1. **Latex solids, 45 %.** Drives dryer heat almost alone, and the sources conflict.
2. **Stripped-latex monomer, 0.25 g/kg.** Leaves no margin to the limit, and no open stripper data
   (time, vacuum, steam) were found.
3. **Coagulum and washing loss, 1 %.** Rounded down from a small, often-cleaned pilot at 3 %.
4. **Emulsifier retention and recipe.** One 300 L example, with no K-value or size distribution.
5. **Electricity.** Only two dryer items estimated; milling is missing.

## Simulation basis to collect

- **Feeds and product:** monomer trace limits, measured particle-size curve, paste viscosity, K-value.
- **Reaction:** n C₂H₃Cl → (C₂H₃Cl)ₙ; rate and heat-release curve for a monomer-soluble initiator at
  45–56 °C; chain-transfer data linking temperature to K-value; initiator use, and dispersion feed start, rate and end, at plant scale.
- **Reactor:** volume, homogeniser pressure and passes, jacket and condenser duty, cycle, cleaning interval.
- **Separation:** gas–latex equilibrium and diffusion of vinyl chloride in 0.2–3 µm particles, foam
  height, stripper steam, recovery pressure and temperature.
- **Drying and milling:** measured inlet and outlet air, atomiser air, heat recovery, mill power.
- **Properties:** vinyl chloride and water with polymer as a non-volatile component; Henry's law for
  dilute monomer in water; Flory–Huggins sorption in the polymer. All are proposals to test.
- **Wastes and materials:** wash-water flow and COD, coagulum outlet, clad or stainless reactor choice.

## Next deliverable

**One block flow diagram of the semi-batch reference case with a stream table**, showing the initial
charge and the continuous dispersion feed as separate streams and reproducing the balance
above at 40, 45 and 49.3 % solids. Benchmarks are the pilot balance [3] for monomer use and BREF Table 5.9 for
energy. A reviewer should first accept the K 70 microsuspension grade and the 45 % solids value. No
inventory or balanced flowsheet before that.

## Sources

"Read" means the cited passage was opened for this brief on 2026-12-28. Facts are restated in our own words.
No third-party text, table or drawing is reproduced.

| # | Source and passage | Access and reuse |
|---|---|---|
| 1 | European Commission JRC, [Polymers BREF](https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/pol_bref_0807.pdf), August 2007: chapter 5 (pp. 91–104), 12.4.3–12.4.5 (pp. 227–229), chapter 13 (p. 267 and Table 13.9) | Open; read in an Internet Archive copy. Facts only |
| 2 | [US 6 765 073 B2](https://patents.google.com/patent/US6765073B2/en), microsuspension with a second dispersion: Example 1, Table 1, background | Open; read as web text. Facts only |
| 3 | [Shenyang Chemical pilot, environmental impact report](https://sthjj.shenyang.gov.cn/files/ueditor/STHJJ/jsp/upload/file/20210922/1632277415288054857.pdf) (in Chinese), April 2020: 2.1.4.2, pp. 86–88, Tables 3.1-7, 4.1-2 and 4.2-2 | Open; read in Chinese. Design figures, not measurements. Facts only |
| 4 | [US 4 133 947](https://patents.google.com/patent/US4133947A/en), emulsion process: Comparative Example 1 (48 % solids, K 70, 0.75 % emulsifier) | Open; read as web text. Facts only |
| 5 | [US 5 378 780](https://patents.google.com/patent/US5378780A/en), batch emulsion with fatty alcohol: background, Example 1 (46.9 % solids) | Open; read as web text. Facts only |
| 6 | Westlake Vinnolit, [P 70 product information](https://www.westlakevinnolit.com/wp-content/uploads/2021/09/Westlake-Vinnolit-P-70_EN_2025.pdf), September 2025 | Open; read. Typical values, copyrighted, facts only |
| 7 | Westlake Vinnolit, [M 70 TC product information](https://westlakevinnolit.com/wp-content/uploads/2026/07/Westlake-Vinnolit-M-70-TC_EN_2026.pdf), June 2026, a microsuspension grade | Open; read. Same limits as 6 |
| 8 | ECVM, [Industry charter, 2025 version](https://pvc.org/wp-content/uploads/2026/01/ECVM-charter_01-09.pdf), annex, p. 06 | Open; read. Copyrighted, facts only |
| 9 | [Commission Implementing Decision (EU) 2022/2427](https://eur-lex.europa.eu/eli/dec_impl/2022/2427/oj), BAT 26–30, Tables 1.3 and 1.9–1.11 with notes | Open; read in an Internet Archive copy. Facts only |
| 10 | [US 9 376 514 B2](https://patents.google.com/patent/US9376514B2/en), paste latex with late water addition: background, Examples 1–3, Table 1 | Open; read as web text. Facts only |
| 11 | [US 4 340 702](https://patents.google.com/patent/US4340702A/en), ultrafiltration of vinyl resin latex before spray drying: description | Open; excerpts read. Facts only |
| 12 | [40 CFR 63 Subpart HHHHHHH, Table 1](https://www.law.cornell.edu/cfr/text/40/part-63/subpart-HHHHHHH/appendix-Table1) | Open reprint; read. US regulation; current official text not opened |
| 13 | ILO/WHO, [ICSC 0082 vinyl chloride](https://chemicalsafety.ilo.org/dyn/icsc/showcard.display?p_card_id=0082&p_lang=en&p_version=2), April 2017 | Open; read. Facts only |
| 14 | ILO/WHO, [ICSC 1487 polyvinyl chloride](https://chemicalsafety.ilo.org/dyn/icsc/showcard.display?p_card_id=1487&p_lang=en&p_version=2), April 2005 | Open; read. Facts only |
| 15 | [Ullmann's, Poly(Vinyl Chloride)](https://doi.org/10.1002/14356007.a21_717.pub2), pub2, section 4.3, pp. 15–22 | Route pointer from the issue only. Not opened here; no values used |
| 16 | IAPWS-95 water properties, computed with the Python package [`chemicals`](https://pypi.org/project/chemicals/1.5.2/) 1.5.2, module `iapws` | Open source; run for this brief at saturation (333.15 K) and for liquid at 318.15 K, 101.325 kPa. Calculated values only |
