# Merchant liquid carbon dioxide from ammonia-plant vent gas

[Issue #890](https://github.com/ChemE-as-Code/process-library/issues/890) · [Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · Priority P3 · **Unreviewed discovery brief.** No process ID is committed. Calculation maturity and review are not assessed.

**Proposed reference case.** Purify and liquefy the CO₂ stripper vent of a
natural-gas ammonia plant and sell refrigerated liquid of food and beverage grade.
The boundary starts at the vent, after the ammonia plant has already separated the
CO₂, so no capture step belongs to this unit. One plant of this type, rated at
300 t/d, was inaugurated in October 2026, and the trade press reports its maximum
electricity use [5, 6].

Bracketed numbers refer to the source register. ASSUMED marks our own choices.
"Calculated" marks results of the arithmetic shown here.

## Product, feed and outlet

| Item | Definition | Basis |
| --- | --- | --- |
| Product | Liquid CO₂, at least 99.9 vol% | EIGA food and beverage specification [1, Appendix A]. A Linde data sheet offers the same purity as E 290 [2] |
| Limits that shape this design | Water 20 ppmv, oxygen 30 ppmv and total sulfur 0.1 ppmv, all maxima | [1, Appendix A], which holds the complete list |
| Outlet | Saturated liquid in the plant's storage tank at −25 °C and 16.8 bar absolute | Temperature ASSUMED, pressure calculated [11]. Bulk liquid is commonly held between about 12 and 25 bar [1, §3.2.2], and the supplier's insulated tanks work at up to 15 to 20 bar at −22 °C [2] |
| Raw gas | 97.09 mol% CO₂ and 2.91 mol% water at 21 °C and 0.16 MPa | Ammonia stream table in [4, Exhibit 5-3], as recorded in the `carbon-capture-1` Tier 1 dataset |
| Permanent gases in the raw gas | 0.3 mol% of the dry gas, H₂ and N₂ at 2:1 | ASSUMED. [4] lists none, and `ammonia-1` neglects them (D-009) |
| Functional unit | 1 t of liquid in the storage tank | ASSUMED gate-to-gate |

The water content in [4] exceeds saturation at the stated temperature, so part of it
arrives as liquid. The same report also gives a design input of 99 vol% CO₂ with water
as the balance [4, §5.1.3]. A real project needs a measured vent analysis.

## Raw-gas sources compared

| Source | Demonstrated scale found | Consequence for the plant |
| --- | --- | --- |
| Ammonia or hydrogen plant, CO₂ removal vent | 300 t/d of food-grade liquid at Kaltim Parna Industri, Bontang, Indonesia, inaugurated 22 October 2026 [5, 6]. Operating output not found | Concentrated gas with a stable composition and long industrial experience [1, §6.1.1]. Supply stops with the ammonia plant. **Selected** |
| Ethanol fermentation | About 500 short tons/d (454 t/d) of liquid at Airgas, Stockton, California [7] | Composition varies through the fermentation, so the source needs a detailed risk assessment [1, §6.4.1]. Biogenic carbon |
| Natural wells | About 750 million ft³/d piped from south-west Colorado for oil recovery [8], roughly 39,500 t/d (calculated, gas at 60 °F and 1 atm ASSUMED). No sourced capacity was found for a merchant liquid plant | Ranges from nearly pure gas to gas that needs sweetening and methane removal [1, §6.2]. Geological carbon is brought to the surface |
| Flue-gas capture | 365 short tons/d (331 t/d) from gas-turbine exhaust at Bellingham, Massachusetts, 1991 to 2005 [9]. A US report describes the product as food grade [10] | Needs a solvent plant and regeneration heat before this boundary starts |

In the United States, ethanol plants are the largest source of purified CO₂, followed by
ammonia plants, according to EPA [3, p. 1]. EPA reports 33,657 million kg of domestic
production in 2018, a figure that is not limited to merchant liquid [3, p. 3]. Ethanol
is therefore the first alternative case to develop. The ammonia vent comes first here
because its stream data are open and the library already holds the upstream plant.

A `hydrogen-1` type plant does not offer this feed. It has no solvent CO₂ removal, and
its CO₂ leaves diluted in the reformer flue gas.

## Overlap and where the boundary starts

Checked against `coverage.yaml`, `processes/` and `lci/open/` on 2026-12-29.

| Existing entry | What it covers | Relation to this brief |
| --- | --- | --- |
| `carbon-capture-1`, Tier 2 | Amine capture from flue gas, delivered dense at 15.3 MPa | Different source and product |
| `carbon-capture-1`, Tier 1 high-purity dataset | The same ammonia vent, compressed and glycol-dried to 15.3 MPa | Same feed, alternative outlet. **Use one or the other, never in series** |
| `direct-air-capture-1` | CO₂ from air, about 97 wt% at 15.1 MPa | Different source. Its nitrogen and oxygen would need removal |
| `ammonia-1` | Vents 74.0 t/h of wet CO₂ (stream S28), about 1,780 t/d | Upstream plant. Its solvent regeneration stays there |
| `hydrogen-1` | Steam reforming with pressure swing adsorption | No concentrated CO₂ stream |
| `bioethanol-1` | Vents 8,633 kg/h of fermentation CO₂ (D-008), about 207 t/d | Feed for the ethanol alternative |
| `urea-1` | Consumes ammonia-plant CO₂ | Competes for the same gas |
| Coverage entry `carbon-capture` (rank 39) | Variant `high-purity` | Natural home for this case. Whether to extend it or add an entry is open |
| Open estimate `carbon-dioxide-ammonia-plant-byproduct-gas` | By-product gas at 0.02 kWh/kg transfer electricity | Possible feed link. Avoid counting the blower and the first compression stage twice |
| Open estimate `carbon-dioxide-liquid-capture-liquefaction` | `carbon-capture-1` product plus liquefaction electricity | Same product, but it carries a flue-gas capture burden |
| Open estimate `dry-ice-from-liquid-carbon-dioxide` | 1.15 kg liquid and 0.15 kWh per kg of dry ice | Downstream of this outlet |

The unit starts at the vent flange of the ammonia plant's CO₂ regenerator. Absorption,
solvent regeneration and solvent losses stay upstream. For a flue-gas or air source the
same rule holds: capture ends at the low-pressure CO₂ stream, and this unit begins there.
A source already compressed to pipeline pressure must be let down, and its compression
must not be added again.

The registry keeps `carbon-dioxide/liquid` apart from the pipeline grade
`carbon-dioxide/dense-153bara-99.95`, and the build refuses a link between them
([registry](../registry.md)). This unit would supply the liquid grade.

## Battery limits and block outline

```text
ammonia-plant CO2 vent
        |
   inlet knockout ------------------------> condensate
        |
   3-stage compression, intercooled ------> condensate
        |
   sulfur guard and carbon beds ----------> spent media
        |
   molecular-sieve dryers ----------------> regeneration purge
        |
   ammonia-cooled condenser --------------> permanent-gas vent
        |            ^
        v            | overhead vapour
   stripping column -+
        |
   subcooling and let-down
        |
   refrigerated storage ------------------> road or rail loading
```

- **Inside:** the blocks above, the ammonia refrigeration loop, cooling-water pumps,
  dryer regeneration and storage up to the loading flange.
- **Outside:** the ammonia plant, delivery, customer tanks, dry ice and cylinder filling.
- **Purification choice (ASSUMED).** Sulfur guard, activated carbon and molecular sieve.
  Confirm it against the source-specific impurities in [1, Appendix B]. Catalytic
  oxidation is left out until the vent analysis shows hydrocarbons or CO that need it.
- **Why a stripping column.** At 20 bar absolute and −30 °C, a Peng–Robinson flash [12]
  puts about 0.6 mol% of H₂ and N₂ in the condensed liquid when the vent holds 25 mol%
  of them. That liquid would fail the 99.9 vol% purity.

## Mass balance per tonne of liquid

Basis of the calculation:

- Molar masses in kg/kmol: CO₂ 44.009, H₂O 18.015, H₂ 2.016, N₂ 28.014.
- The product holds 20 ppmv water, the specification limit, and 50 ppmv H₂ and N₂
  (ASSUMED), at the feed's 2:1 ratio.
- The vent leaves the condenser at 20 bar absolute and −30 °C (ASSUMED) with 75 mol% CO₂.
  This is the rounded result of the Peng–Robinson flash (75.3 mol%). Ideal behaviour gives
  the CO₂ vapour pressure over the total pressure, 14.28 / 20 = 71.4 mol% [11].
- Dryer regeneration, loading and seals lose CO₂ equal to 1% of the product (ASSUMED).
  This also stands in for CO₂ dissolved in the condensate.
- All water not in the product leaves as condensate, including the dryers' share.

With product, loss and vent flows P, L and V in kmol, the permanent gases close as
0.003 / 0.997 × (CO₂ in P + L + 0.75 V) = permanent gases in P + 0.25 V. The product is
P = 22.724 kmol, L = 0.2272 kmol, and the solution is V = 0.2742 kmol.

| Component (kg) | Raw gas in | Liquid product | Permanent-gas vent | Other CO₂ losses | Condensate | Residual |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| CO₂ | 1,019.028 | 999.980 | 9.049 | 10.000 | 0 | −0.001 |
| Water | 12.540 | 0.008 | 0 | 0 | 12.532 | 0.000 |
| H₂ | 0.094 | 0.002 | 0.092 | 0 | 0 | 0.000 |
| N₂ | 0.651 | 0.011 | 0.640 | 0 | 0 | 0.000 |
| Total | 1,032.313 | 1,000.000 | 9.781 | 10.000 | 12.532 | 0.000 |

The residual is inlet minus all outlets. The 1 g on CO₂ comes from rounding, and the
balance closes before rounding. The totals are rounded separately. CO₂ recovery is
999.980 / 1,019.028 = 98.1%. Closure checks the arithmetic only and does not validate
the assumed gas composition or losses.

**Sensitivity.** The permanent-gas content drives the vent. With 0.1, 0.3 and 1.0 mol% in
the dry raw gas, the vent carries 2.9, 9.0 and 31.4 kg of CO₂ per tonne, and recovery is
98.7, 98.1 and 96.0%.

The calculated vent is about 17 mol% H₂. Check its flammability before choosing the
discharge.

## Electricity

**Calculated for this case.** Properties come from CoolProp [11] for pure CO₂ and ammonia.
ASSUMED: three equal-ratio stages from 1.6 to 20.5 bar absolute, first suction at 21 °C,
intercooling to 35 °C, isentropic efficiency 80% for both gases, one-stage ammonia cycle
evaporating at −35 °C and condensing at 40 °C, and 95% motor efficiency.

| Step | Arithmetic | kWh/t liquid |
| --- | --- | ---: |
| CO₂ compression | 54.5 kWh/t CO₂ × 1.019 | 55.5 |
| Refrigeration | 363.3 kJ/kg (gas at 35 °C to liquid at −30 °C) / 3.6 × 1.019 / COP 1.833 | 56.1 |
| Motor losses | (55.5 + 56.1) × (1 / 0.95 − 1) | 5.9 |
| Pumps, fans, dryer heat, controls | ASSUMED | 15.0 |
| **Total** | | **132.5** |

The calculated part applies the CO₂ entering the plant to both steps, which slightly
overstates refrigeration. It leaves out the recycled stripper overhead, which would raise it.
With cooling to 25 °C and ammonia condensing at 30 °C, the total falls to about 120 kWh/t.

| Comparison | kWh/t | Difference in basis |
| --- | ---: | --- |
| This calculation | 132.5 | Vent at 1.6 bar absolute, 35 °C cooling, purification and losses included |
| Bontang ammonia-vent plant [5] | 188 at most | Design maximum per tonne of product as reported by the trade press. Metering boundary not stated |
| Vendor's packaged units for biogas CO₂ [13] | 200 to 220 | Per tonne of **input** gas at 0.1 bar gauge or more, 550 to 2,300 kg/h |
| Existing open estimate, from [14, Table 4] | 88.7 | Optimised cycle to 15 bar absolute with 25 °C cooling, pure CO₂, no purification |
| Same vent compressed to 15.3 MPa, from [4] | 105.6 | Dense phase in the `carbon-capture-1` Tier 1 dataset, no refrigeration |

The existing estimate is 43.8 kWh/t below this calculation. Warmer cooling, a simpler cycle,
motor losses and auxiliaries explain the direction. It also takes a feed at 153 bar absolute
that needs no compression, as its own note says. This brief does not change it. For
screening, use 130 to 190 kWh/t until a metered figure is available.

## Open accounting question

[System model](../system-model.md), section 2 step 4, cuts co-product CO₂ from ammonia
before conditioning. The CO₂ then carries only its own purification, drying and compression.
That fits the proposed boundary. These points need a decision by the maintainers:

- **By-product fossil CO₂.** The open background keeps the vented CO₂ as an emission of the
  ammonia plant, whether or not it is sold. If the user of the liquid also reports its
  release, the same carbon appears twice. The library needs to say where it is counted.
- **Captured CO₂.** The existing liquid estimate gives the CO₂ the whole flue-gas capture
  burden. The same grade would then have two burdens depending on its source, and a
  market mix would need source shares.
- **Biogenic CO₂.** The system model states that the biogenic carbon rules await their
  implementation in core. Fermentation CO₂ should carry its origin with the flow, since
  the substance record is shared by all sources.
- **Losses.** The 19.0 kg of CO₂ lost per tonne here is an emission of either the ammonia
  plant or this unit. The answer follows from the first point.

This brief records the questions and changes no rule.

## Hazards to carry forward

CO₂ is an asphyxiant that collects at low points. Loss of pressure in a liquid tank below
the triple point (5.17 bar absolute and −56.6 °C [14, §1]) forms solid and can chill the
vessel steel. The ammonia refrigerant is toxic. Review relief lines for blockage by dry ice,
trapped liquid between valves, wet-CO₂ corrosion upstream of the dryers and hydrogen in
the vent.

## What is still missing

**For Tier 1** (a sourced inventory):

- A measured vent analysis with H₂, N₂, CH₄, CO, methanol, amine, ammonia and sulfur.
- Metered electricity with its boundary, or the design basis behind the 188 kWh/t figure.
- Make-up and life of guard, carbon and sieve beds, cooling-water use and refrigerant loss.
- Measured CO₂ losses from the vent, regeneration and loading.
- The decision on counting by-product CO₂.

**For Tier 2** (a flowsheet with equipment):

- A design capacity. The 300 t/d plant is the obvious candidate.
- A mixture property method checked against CO₂–H₂–N₂ equilibrium data near −30 °C.
- A converged condenser, stripper and recycle, with the refrigeration cycle integrated.
- Dryer cycle design with water loading, regeneration flow and heat.
- Impurity removal shown against each limit of the specification, not only purity.
- Storage volume, relief cases and a loading schedule.

## Source register

Facts and numbers are restated in our own words. No table, figure or passage is reproduced,
and no value comes from a licensed database. Links were read on 2026-12-29 unless noted.

| No. | Source and what was read | Reuse |
| --- | --- | --- |
| 1 | [EIGA Doc 70/26](https://www.eiga.eu/uploads/documents/DOC070.pdf), food and beverage CO₂. §3.2.2, §6 source descriptions, Appendix A | Reproduction permitted with acknowledgement of EIGA. Selected limits cited only |
| 2 | [Linde Gas Benelux, NL-PIB-0187](https://www.linde-gas.nl/wcsstore/NL_RES_Industrial_Gas_Store/Attachment/PDS/EN-PIB-0187.pdf), liquid CO₂ E 290. Purity and storage sections | Publisher copyright. Facts only |
| 3 | [EPA 817-F-22-019](https://www.epa.gov/system/files/documents/2023-03/Carbon%20Dioxide%20Supply%20Chain%20Profile.pdf), CO₂ supply chain profile, 2022. Whole document. Page numbers count PDF pages | US government publication. Facts only |
| 4 | [NETL, DOE/NETL-2023/3907](https://netl.doe.gov/projects/files/CostofCapturingCO2fromIndustrialSources_033123.pdf), industrial CO₂ capture. §5.1.3. Exhibits 5-3 and 5-4 through the library's Tier 1 dataset | US government report. Facts only |
| 5 | [Dunia Energi, 30 October 2026](https://www.dunia-energi.com/ubah-limbah-jadi-cuan-tripatra-dan-kaltim-parna-industri-bangun-pabrik-pencairan-co2-terbesar-di-ri/) (Indonesian). Capacity, inauguration, product grade, electricity | News copyright. Facts only |
| 6 | [Carbon Herald](https://carbonherald.com/largest-indonesia-lco2-facility-commences-production/) on the same plant. Capacity, source gas, start of commercial operation | News copyright. Facts only |
| 7 | [Transport Topics](https://ttnews.com/articles/airgas-expands-stockton-calif-new-co2-plant) on Airgas, Stockton. Capacity and source gas, from the company's release | News copyright. Facts only |
| 8 | [Kinder Morgan, CO₂ operations](https://www.kindermorgan.com/Operations/CO2/Index). Transported volume and use | Publisher copyright. Facts only |
| 9 | [POWER magazine](https://www.powermag.com/commercially-available-co2-capture-technology/) on Fluor's solvent process. Bellingham capacity and dates, supplied by the vendor | Publisher copyright. Facts only |
| 10 | [Meeting the Dual Challenge, chapter 5](https://www.energy.gov/sites/default/files/2022-10/CCUS-Chap_5-030521.pdf), p. 5-2. Food-grade use of the Massachusetts plant | Hosted by the US Department of Energy. Facts only |
| 11 | CoolProp 8.0.0, CO₂ and ammonia properties calculated for this brief | MIT licence |
| 12 | `thermo` 0.6.1, Peng–Robinson flash of CO₂, H₂ and N₂ with the package's ChemSep interaction parameters, calculated for this brief | MIT licence. Results only |
| 13 | [Kanadevia Inova data sheet](https://a.storyblok.com/f/286725409036389/x/335ae315ec/datasheet_co2-liquefaction_en.pdf), CO₂ liquefaction, 2025. Performance data, p. 3 | Publisher copyright. Facts only |
| 14 | [Jackson and Brodal (2019)](https://doi.org/10.3390/app9204467), *Applied Sciences* 9(20), 4467. Tables 1 to 4 and Appendix A | CC BY 4.0 |
| 15 | Library records: `carbon-capture-1`, `direct-air-capture-1`, `ammonia-1`, `hydrogen-1`, `bioethanol-1`, `lci/open/`, `docs/registry.md`, `docs/system-model.md` | CC BY 4.0 |

Leads only, not opened for this brief: the Ullmann and Kirk-Othmer chapters named in #890.
