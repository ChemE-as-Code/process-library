# Asphalt and bitumen: oxidised roofing bitumen

[Issue #856](https://github.com/ChemE-as-Code/process-library/issues/856) ·
parent trackers [#306](https://github.com/ChemE-as-Code/process-library/issues/306)
and [#174](https://github.com/ChemE-as-Code/process-library/issues/174).
Discovery brief, priority P3. No process ID is selected or reserved. Calculation
maturity and review are **not assessed**.

**Recommendation: model batch air blowing of a soft vacuum residue blend to
roofing coating-grade bitumen.** One tonne of product needs about 1,040 kg of
charge and 738 kg of air, and sends about 778 kg of off-gas to scrubbing and
incineration. Straight-run paving bitumen has the larger market, but it is
already a stream of `refinery-distillation-1`. Blowing is the reacting step the
library lacks.

In this brief *bitumen* is the binder (US: asphalt). *Asphalt mix* is binder
plus stone and is out of scope.

## Product and routes

**Grade.** Roofing coating bitumen with a softening point of 88–113 °C and a
penetration above 15 dmm at 25 °C (1 dmm = 0.1 mm). These are the ASTM D3462-96
limits as recited in [2, col. 2 ll. 4–9]. The standard itself was not read. The
design target is **105 °C**, the end point of the reference batches
[1, col. 8 ll. 51–52].

| Route | Demonstrated scale | Decision |
| --- | --- | --- |
| Vacuum distillation, straight-run bitumen | Refinery scale. Eastham (UK) makes bitumen by two-stage distillation and processed 978,472 t of feed oil in 2015 [5, introductory note]. Bitumen output is not stated | Upstream of this entry, already modelled as vacuum residue |
| Air blowing to oxidised grades | Commercial. EPA held control data for 91 US blowing stills [6, p. 58619]. A patent refers to a 40 t vessel [4, col. 2 ll. 49–51] | **Reference** |
| Mild blowing (air rectification) of paving grades | Practised with selected crudes [3, col. 3 ll. 52–57]. No plant size found | Variant of the same unit at lower severity |
| Solvent deasphalting pitch as a blend component | See the [#1631 brief](1631-solvent-deasphalting.md). Its use in bitumen was not demonstrated there | Alternative feed |
| Natural and oil sands bitumen | See the [#817 brief](817-oil-sands.md), which ends at diluted bitumen | Outside |

About 45 % of EU refineries make bitumen, and most blowing units make the harder
roof and pipe-coating grades and run all year [7, §2.4, pp. 50–51]. US refineries
and blenders made 329,000 barrels per day of asphalt and road oil in 2025, all
routes together [8]. The split between straight-run and blown product is **OPEN**.
A trade report gives 400,000 t/a for a new bitumen plant at Baku [9], without
saying how much of it is blown. It is a scale pointer only and enters no
calculation.

**Batch or continuous.** Continuous units are the most common in refineries
[7, §2.4, p. 50]. Batch is still the reference, because the only source found that
gives feed, end point, air, time and temperature for one converter is a batch
[1]. A continuous unit is the first variant to add.

## Boundary

| | Streams |
| --- | --- |
| **In** | Hot vacuum residue, vacuum gas oil as flux, air, injection water, scrubber gas oil, electricity, incinerator fuel |
| **Inside** | Flux blending, charge heating, blowing stills, air blower, water cooling, knockout and gas oil scrubber, off-gas incinerator, product cooling with steam raising, heated storage |
| **Out** | Oxidised bitumen, hot liquid at the loading arm. Steam. Slop oil and blowing distillate. Sour water. Incinerator flue gas |
| **Outside** | Crude and vacuum distillation, sour water stripping, slop oil reprocessing, polymer modification, emulsions and cutbacks, asphalt-mix plants, shingle making, road laying |

The functional unit is **1 t of oxidised roofing bitumen, softening point 105 °C,
at the storage outlet**. The bulk storage named in the issue's New Zealand land
use guide [10, category E2, p. 183] is inside as heated tanks. Terminals that
only store bitumen are outside.

## Overlap with the library

[Coverage](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml)
has no bitumen entry.

| Entry | Relation |
| --- | --- |
| [`refinery-distillation-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/refinery-distillation-1) | Feeds this entry with `vacuum-residue` and `vacuum-gas-oil`. Link to it, do not model the column again |
| [`delayed-coking-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/delayed-coking-1), [`syngas-residue-pox-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/syngas-residue-pox-1) | Rival uses of the same residue |
| [`lube-base-oils-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/lube-base-oils-1) | Rival use of the vacuum gas oil. No shared unit |
| [Visbreaking brief](1630-visbreaking.md) | Makes fuel oil from the residue. It assumes no binder quality |
| [Solvent deasphalting brief](1631-solvent-deasphalting.md) | Its pitch could be blended if a binder specification is met |
| Open background activity `bitumen-supply` | Uses residual fuel oil as a proxy and leaves out blowing and heated storage. A finished entry could replace it for oxidised grades |

The refinery makes 208.6 t/h of vacuum residue and this unit would take about
11.7 t/h, or 6 %. Coking (125 t/h) and partial oxidation (25 t/h) leave room for
it. Adding the 100 t/h of the deasphalting brief would exceed the supply, so not
all four can run on one refinery.

## Proposed basis

| Quantity | Value | Source or status |
| --- | --- | --- |
| Product capacity | 100,000 t/a | ASSUMED |
| Operating time | 8,000 h/a | ASSUMED, as in `refinery-distillation-1` |
| Site | Generic EU refinery | ASSUMED |
| Charge softening point | about 38 °C | [1, col. 8 ll. 49–50] |
| Charge penetration at 25 °C | 250–400 dmm | [2, col. 8 ll. 13–16], a different flux |
| Charge blend | 90 % vacuum residue, 10 % vacuum gas oil by mass | ASSUMED. Blending short residue with a heavy distillate is conventional [3, col. 3 ll. 63–65], the ratio is not given |
| Temperature | 205 °C rising to 260 °C in about 1.5 h, then held (hold ASSUMED) | [1, col. 9 ll. 26–29] |
| Blowing time | about 6 h | [1, col. 9 ll. 29–31] |
| Air | 0.549 Nm³/kg charge | Calculated below from [1, col. 9 ll. 22–31], converted from 25 °C |
| Blow loss | 3.85 % of charge | [2, Table 1, run A1] |
| Oxygen taken up | 67 g/kg charge | ASSUMED, extrapolated below from [3, Table 2] |
| Catalyst | none | ASSUMED. Some feeds need one [6, p. 58612], and a chlorinated one adds HCl to the flue gas |
| Vessels | 3 of 40 t | ASSUMED count, size from [4] |

**Is the library residue suitable? OPEN.** The Johan Sverdrup residue above
565 °C has 1,033 kg/m³, 1.84 wt% sulfur and 9.8 wt% C7 asphaltenes, as recorded
in [`delayed-coking-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/delayed-coking-1/DESIGN.md).
Neither entry records its penetration or softening point, or how it blows.
Feed origin matters: in one laboratory study three fluxes reached coating grade
and a Californian one did not under any condition tried [11, pp. 12–13]. A
measured blowing curve for the chosen crude is the first benchmark to obtain.

**Air.** The converter held 2,724 kg. Air ran at 2,300 L/min for 10 min and
4,600 L/min for the remaining 350 min. The patent defines STP as 25 °C and 1 atm
[1, col. 4 ll. 1–3] and gives both air flows at STP [1, col. 9 ll. 22–26].
Nm³ in this brief means 0 °C and 101.325 kPa:

```text
(2,300 × 10 + 4,600 × 350) / 1,000 = 1,633 m³ at 25 °C and 1 atm
1,633 / 2,724 = 0.5995 m³/kg at 25 °C and 1 atm
0.5995 × 273.15 / 298.15 = 0.5492 Nm³/kg
```

| Source | Air, m³/kg | What it describes |
| --- | --- | --- |
| [7, Table 3.32, p. 163] | 0.07–0.30 | Overhead flow of refinery units, per kg of feed |
| [1], reference | 0.549 (Nm³) | 2.7 t batch, 38 to 105 °C |
| [2, Table 1, run A1] | 2.25 | 2.3 kg laboratory still, no plates, to 108 °C |
| [2, Table 1, run A3] | 1.26 | The same still with perforated plates, to 109 °C |

Patent [2] states no temperature or pressure for its air volumes, so its rows
are as printed. The BREF figure is taken as Nm³ (ASSUMED).

Small stills use oxygen poorly, so laboratory air rates must not be scaled up.

**Oxygen taken up.** The stirred pilot run at 250 °C received 100 L/kg of air.
Its off-gas held 5.7, 8.1 and 9.5 % oxygen at 0, 50 and 100 L/kg, while the
softening point rose from 39.1 to 59.3 °C [3, Table 2, run 1]. Taking the off-gas
analysis as dry, ignoring product gases, averaging between the points, and
taking the litres at 0 °C and 1 atm, which the patent does not state (all
ASSUMED):

```text
uptake = 14.2 L O₂/kg = 20.3 g/kg for 20.2 °C, or 1.00 g/kg per °C
38 → 105 °C: 67 × 1.00 = 67 g/kg
```

The jet-ejector run in the same patent, at its last reading of 1.4 % oxygen,
gives 28.3 g/kg for its 19.6 °C rise if that reading held throughout (ASSUMED),
or 1.44 g/kg per °C and hence 97 g/kg. This is the high case. Neither run went
beyond 60 °C, so the straight-line extrapolation is the weakest step here. If
the litres in [3] were also at 25 °C, both uptakes would be 8 % lower.

## Mass balance per tonne of product

```text
charge = 1,000 / (1 − 0.0385) = 1,040.0 kg
air    = 1,040.0 × 0.5492 Nm³/kg / 22.414 × 28.96 = 738.0 kg (dry air ASSUMED)
```

| In, kg | | Out, kg | |
| --- | --- | --- | --- |
| Vacuum residue | 936.0 | Oxidised bitumen | 1,000.0 |
| Vacuum gas oil flux | 104.0 | Nitrogen and argon | 567.2 |
| Air | 738.0 | Oxygen, unreacted | 100.9 |
| | | Water formed | 66.9 |
| | | Carbon dioxide | 9.6 |
| | | Oil vapour and mist | 33.4 |
| **Total** | **1,778.0** | **Total** | **1,778.0** |

The residual is 0.0 kg, but **by construction**: oil vapour is obtained by
difference, so the closure is not a check on the data. It includes the small
amounts of sulfur compounds and carbon monoxide.

The oxygen split is ASSUMED: 85 % to water, 10 % to carbon dioxide and 5 % bound
in the product. Patent [4, col. 2 ll. 28–33] names water, carbon dioxide and
light hydrocarbons as by-products without amounts. The 69.9 kg taken up then
gives 66.9 kg of water, 9.6 kg of CO₂ and 3.5 kg of bound oxygen. Total off-gas,
778.0 kg, does not depend on this split.

**Independent check on the oil.** AP-42 gives uncontrolled emissions for a
coating blow of 12 kg filterable particulate and 1.7 kg organic compounds per
tonne of asphalt [12, Tables 11.2-1 and 11.2-3], together 14.3 kg per tonne of
product. That is under half of the 33.4 kg above. Oil dropping out before the
sampling point could explain the gap, but no source confirms it. Both factors
carry the lowest AP-42 rating, E.

**Cooling water** is left out of the table because it enters and leaves
unchanged. Patent [4, col. 2 ll. 49–52] allows up to 120 kg per tonne of bitumen
in a 40 t vessel. The amount needed here is OPEN until the reaction heat is known.

**Upstream.** At the refinery's yields of 316.4 kg vacuum gas oil and 208.6 kg
vacuum residue per tonne of crude:

```text
936.0 kg residue comes with 936.0 × 316.4 / 208.6 = 1,419.8 kg gas oil
atmospheric residue = 936.0 + 1,419.8 = 2,355.8 kg
gas oil left after fluxing = 1,419.8 − 104.0 = 1,315.8 kg
overall: 2,355.8 + 738.0 = 1,000.0 + 1,315.8 + 778.0 = 3,093.8 kg
```

### Sensitivity

| Case | Charge, kg | Air, kg | Off-gas, kg | Oil, kg | Batch-average oxygen in off-gas, vol% wet |
| --- | --- | --- | --- | --- | --- |
| Reference | 1,040.0 | 738.0 | 778.0 | 33.4 | 11.6 |
| Air 0.30 Nm³/kg, top of the BREF range | 1,040.0 | 403.1 | 443.2 | 33.4 | 4.7 |
| Oxygen uptake 97 g/kg | 1,040.0 | 738.0 | 778.0 | 30.5 | 7.8 |
| Loss 2.96 % [2, run A6] | 1,030.5 | 731.3 | 761.8 | 23.9 | 11.6 |
| Loss 6.49 % [2, Table 2, run B1] | 1,069.4 | 758.9 | 828.3 | 62.6 | 11.6 |

The loss range is that of the unplated runs in [2, Tables 1–4]. A separate study
found from under 0.5 to 10 %, depending mostly on the flux and on stirring
[11, pp. 5–13].

**Steam injection is OPEN.** The BREF says steam is injected in most units to
hold oxygen in the vapour space below a limit of 5–6 vol% [7, §2.4, p. 51]. The
table gives only batch averages, before any steam is added, and they rest on the
extrapolated oxygen uptake. Diluting those averages to 5 vol% gives:

| Case | Batch-average oxygen, vol% wet | Batch-average dilution steam, kg per tonne of product |
| --- | --- | --- |
| Reference, 0.549 Nm³/kg | 11.6 | about 650 |
| Air 0.30 Nm³/kg, same uptake | 4.7 | 0, as the average is already below 5 vol% |

Both steam figures are batch-average dilution calculations, not steam
requirements. The limit applies at every moment of the blow, and an average below
it does not show that the peak is. In the pilot run above, off-gas oxygen rose
from 5.7 to 9.5 % as blowing went on [3, Table 2, run 1]. The zero for the lower
air rate therefore does not mean that case can run without steam. The actual
steam requirement of both cases stays **OPEN** until time-resolved off-gas data
are available.

A lower air rate with good gas distribution lowers the average oxygen if the
uptake holds, which is untested here. The reference keeps 0.549 Nm³/kg because it is
measured for this feed and end point.

## Capacity check

100,000 t/a of product is 104,000 t/a of charge, or 13.0 t/h. In 40 t batches
that is 7.8 a day, or 2.6 per vessel. Six hours of blowing each leaves 8.4 h a day
per vessel for filling, heating, draining and cleaning. AP-42 reports four to six
batches a day for a typical plant and 1–10 h per blow [12, p. 11.2-1]. At
the reference's steady rate, one 40 t vessel under air needs about 3,710 Nm³/h
(4,600 L/min per 2,724 kg, converted from 25 °C).

## Energy

| Item, per tonne | Value | Basis |
| --- | --- | --- |
| Electricity | 15–35 kWh | [7, §3.4, p. 163] |
| Steam raised | 100–200 kg | [7, §3.4, p. 163] |
| Steam as boiler heat | 242–484 MJ | × 2,421 kJ/kg |
| Steam as boiler fuel | 269–538 MJ | ÷ 0.90 boiler efficiency (ASSUMED) |
| Heating off-gas from 70 to 800 °C | about 640 MJ | Calculated below |

- **Steam.** The conversion is for saturated steam at 5 bar gauge from water at
  80 °C (both ASSUMED), with enthalpies from CoolProp [13]. The BREF does not say
  whether its tonne is feed or product.
- **Blower check.** Compressing 738 kg of air from 15 °C and 1.013 bar to
  2 bar gauge, the vessel bottom pressure in [7, p. 51], at 75 % efficiency
  (ASSUMED) takes 141 kJ/kg, or 29 kWh per tonne. This falls within the BREF
  range but leaves little for pumps, another sign that 0.549 Nm³/kg is high.
- **Incinerator.** BAT is thermal oxidation above 800 °C, wet scrubbing of the
  overhead, or both [7, BAT 23, p. 601]. Heating the gas in the balance, without
  its oil and added water, takes about 640 MJ [13]. The 70 °C start follows the
  71 °C filter temperature in [1, col. 8 ll. 65–67]. The 14.3 kg of organics from
  AP-42 would supply about 570 MJ at 40 MJ/kg (ASSUMED). Fuel use, heat recovery
  and the furnace's own flue gas losses are OPEN.
- **Reaction heat.** Blowing is exothermic and needs cooling [12, p. 11.2-1]. No
  measured value was found in the sources read. **OPEN**, and needed before the
  water rate or steam credit can be calculated.
- **Heated storage.** Duty is OPEN.

## Emissions, wastes and hazards

- **Sulfur oxides.** Four untreated batches gave 0.300, 0.276, 0.220 and
  0.276 lb per ton at the incinerator [1, col. 9, table]. With short tons
  (ASSUMED) the mean is 0.134 kg per tonne. The patent prints the metric figures
  as 110–150 kg per 1,000 kg, which fits grams, not kilograms. The value belongs
  to that feed and must not be used for the library crude.
- **After an afterburner**, AP-42 gives 0.41 kg particulate and 0.085 kg organic
  compounds per tonne of asphalt for a coating blow
  [12, Tables 11.2-1 and 11.2-3], rating D.
- **Sour water** is up to 5 m³ per tonne of feed and holds H₂S, oil, aromatics and
  polycyclic aromatics. Slop oil emulsion is the main solid waste entry
  [7, Table 3.32, p. 163].
- **Hazards: not assessed.** The sources name explosive mixtures in the vapour
  space, afterburning and coking in the overhead line [7, p. 51], and foam-over
  when liquid water meets hot bitumen [4, col. 1 ll. 45–53]. Tanks of oxidised bitumen are
  nitrogen-blanketed against autoignition of condensed vapours [7, §4.4.1, p. 262].
  Fume exposure limits and H₂S in tank headspace are OPEN.

## What a library entry still needs

**Tier 1** (inventory of one route):

1. a named unit or permit with throughput, air, fuel and steam on one basis,
2. a flux ratio and blowing curve for the reference crude,
3. a decision on allocation. Bitumen is the main product, and steam and slop oil
   are minor outputs. The refinery's energy allocation would carry through to
   the residue and gas oil.

**Tier 2** (calculated flowsheet), in addition:

1. reaction heat and an oxidation rate law, with softening point as the state
   variable. Pilot data in [3] and laboratory data in [2] and [11] can test one,
2. measured off-gas composition through the blow: oxygen against time, to set the
   steam injection, and water, CO₂, CO, H₂S, SO₂ and oil,
3. a property model with saturates, aromatics, resins and asphaltenes, since the
   refinery's four residue lumps cannot represent hardening,
4. batch scheduling, or data for a continuous column.

**Decisions for a person:** whether oxidised roofing bitumen is the right first
grade, batch or continuous, the reference crude, and whether straight-run paving
bitumen should be a product label on `refinery-distillation-1`.

## Source register

Read on 2026-12-29. Facts are restated and calculations are ours. No table,
figure or text is reproduced. The Ullmann article and the ProBas record named in
the issue were not used for any value here.

| No. | Source | Reuse status |
| --- | --- | --- |
| 1 | [US 6,383,464 B1](https://patents.google.com/patent/US6383464B1/en), reducing sulfur-oxide emissions from asphalt air blowing. Col. 4, 8–9 and table, checked on the scan | US patent text, facts only |
| 2 | [US 10,703,980 B2](https://patents.google.com/patent/US10703980B2/en), asphalt blow still with sectionalized columns. Col. 1–2, 7–10, Tables 1–4 | US patent text, facts only |
| 3 | [US 9,447,327 B2](https://patents.google.com/patent/US9447327B2/en), asphalt oxidation using liquid jet ejection. Col. 3–8, Tables 1–2, read on the scan | US patent text, facts only |
| 4 | [US 4,001,091 A](https://patents.google.com/patent/US4001091A/en), asphalt blowing vessel. Col. 1–4 | US patent text, facts only |
| 5 | Environment Agency, [variation and consolidation notice, Eastham Refinery](https://assets.publishing.service.gov.uk/media/5a81e903ed915d74e3400b66/Variation_and_consolidation_notice.pdf). Introductory note | GOV.UK publication. Licence statement not checked in the file, facts only |
| 6 | US EPA, [proposed NESHAP for asphalt processing and roofing](https://www.govinfo.gov/link/fr/66/58615), 66 FR 58610, 21 November 2001 | US government work |
| 7 | Barthe et al., [REF BREF, EUR 27140 EN, 2015](https://doi.org/10.2791/010758), read as [this archived copy](https://web.archive.org/web/2020id_/https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/REF_BREF_2015.pdf). §§2.4, 3.4, 4.4 and 5.4 | Free reuse with acknowledgement (Decision 2011/833/EU), third-party parts excepted |
| 8 | US EIA, [refinery and blender net production of asphalt and road oil](https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET&s=MAPRPUS2&f=A), release of 30 November 2026 | US government work |
| 9 | Oil & Gas Journal, [Baku refinery bitumen plant](https://www.ogj.com/refining-processing/refining/article/17222645/socar-commissions-unit-wraps-phase-1-of-baku-refinery-revamp), 14 January 2019 | Copyright of the publisher. One fact cited |
| 10 | New Zealand Ministry for the Environment, [HAIL guide](https://environment.govt.nz/assets/publications/HAIL-guide.pdf), category E2, PDF p. 183, read as an [archived copy](https://web.archive.org/web/2023id_/https://environment.govt.nz/assets/publications/HAIL-guide.pdf) | Reuse terms not checked. Scope only, no values |
| 11 | Greenfeld, S. H., [Air Oxidation of Asphalts, NBS Report 7420](https://nvlpubs.nist.gov/nistpubs/Legacy/RPT/nbsreport7420.pdf), 1962. Text pp. 1–13. The scanned tables were not legible as text and are not used | Cleared for public release by NIST in 2015. Co-sponsored by an industry bureau, facts only |
| 12 | US EPA, [AP-42 Section 11.2, Asphalt Roofing](https://19january2021snapshot.epa.gov/sites/static/files/2020-10/documents/c11s02.pdf), January 1995 | US government publication |
| 13 | [CoolProp](https://doi.org/10.1021/ie4033999), run for steam and combustion gas enthalpies. Paper not read | MIT licence |
