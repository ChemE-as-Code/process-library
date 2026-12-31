# Air emission control: wet limestone flue-gas desulfurisation

[Issue #1337](https://github.com/ChemE-as-Code/process-library/issues/1337) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) · priority P3

**Proposed brief, unreviewed.** Maturity is not assessed. No process ID is reserved. Sources were read on 2026-12-31.

**Recommendation: model a treatment service that removes sulfur dioxide (SO₂) from coal flue gas with a limestone
slurry, and oxidises the product to gypsum.** This is wet flue-gas desulfurisation (FGD) with forced oxidation. The gas
case comes from a public design study by the US National Energy Technology Laboratory (NETL) [1].

**Main results, per 1,000 kg of SO₂ removed** (*calculated* below):

- **Limestone:** 1,726 kg as delivered, at an **ASSUMED** 96% calcium carbonate.
- **Gypsum cake:** 3,114 kg with 10% moisture. The dry solids are 95.9% gypsum.
- **Process CO₂:** 701 kg, released from the limestone.
- **Water:** 13.4 m³, of which 85% evaporates into the gas.
- **Electricity:** about 790 kWh from the design study. A second public method gives about 1,160 kWh.

**The main gaps** are metered electricity, the size of the wastewater purge, and a limestone analysis from a real plant.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated*
marks our arithmetic, and **OPEN** marks what we could not source. Tonnes are metric. Nm³ means 0 °C and 101.325 kPa.

## Which service?

"Emission control" is a group of services, so one has to be chosen.

| Pollutant | Main techniques | Already in the library | Decision |
| --- | --- | --- | --- |
| Particulates | Electrostatic precipitators and bag filters [2, BAT 22]. Cyclones and wet scrubbers also exist | No separate entry. Filters appear inside processes such as `lime-1` | Not selected. The design depends on each dust |
| **SO₂** | Wet FGD, spray-dry absorption, dry sorbent injection [2, BAT 21] | `claus-tail-gas-treating-1` treats sulfur-plant tail gas, a different gas and route. `waste-incineration-1` has semi-wet lime cleaning inside it | **Selected: wet limestone FGD** |
| NOₓ | Combustion changes, and reduction with or without a catalyst [2, BAT 20] | `nox-n2o-abatement-1` covers catalytic treatment of nitric acid tail gas | Not selected |
| Volatile organics | Thermal or catalytic oxidation, adsorption, condensation (scope note, no source read) | `utility-flare` and `chlorinated-residue-incineration-1` burn particular streams. No general service for solvent-laden air | Not selected. A good second candidate |

Wet limestone FGD is the best first case. It has a defined reaction, public design data and a solid product that other
briefs can use. No existing brief selects it.

## Gas case

One supercritical coal unit of 686 MW gross, Case B12A in [1]. NOₓ and dust are removed upstream.

| Item | Inlet | Outlet | Basis |
| --- | ---: | ---: | --- |
| Wet gas flow, kmol/h | 82,702 | 92,454 | [1, Exh. 4-64, streams 17 and 20] |
| Wet gas flow, Nm³/h | 1,854,000 | 2,072,000 | *Calculated* at 22.414 Nm³/kmol |
| Temperature, °C | 156 | 57 | [1, Exh. 4-64] |
| Moisture, vol% | 9.11 | 15.08 | [1, Exh. 4-64] |
| Oxygen, vol% dry | 3.62 | 4.27 | *Calculated* from the wet values |
| Sulfur in the gas, kg/h | 5,161 | 105 | [1, Exh. 4-69]. The inlet is the sum of FGD product and stack gas |
| SO₂, kg/h | 10,312 | 210 | *Calculated* |
| SO₂, mg/Nm³ dry, at the actual oxygen | 6,121 | 119 | *Calculated* |
| **SO₂, mg/Nm³ dry, at 6 vol% oxygen** | **5,282** | **107** | *Calculated* |

Removal is 1 − 105 / 5,161 = 98.0% (*calculated*), the same as the study's design value [1, p. 363].

**This case would not meet the strictest EU level.** For coal boilers of 300 MW thermal or more, the EU yearly
range is 10–75 mg/Nm³ for new plants and 10–130 for existing ones [2, Table 4]. At 107 mg/Nm³ the case fits only the
second. Reaching 75 would need 98.6% removal (*calculated*).

## Functional unit

**1,000 kg of SO₂ removed** from this gas. That takes 183,500 Nm³ of wet gas, or 166,800 Nm³ dry (*calculated*).

The reverse is 5.45 kg of SO₂ removed per 1,000 Nm³ of wet inlet gas. The two units are only equivalent for this inlet
concentration: water and fan power follow the gas flow, while limestone and gypsum follow the sulfur.

At the study's 85% capacity factor [1, Exh. 4-67], one unit removes about 75,000 t of SO₂ and makes about 234,000 t of
wet cake a year (*calculated*).

## Boundary

| Group | Items |
| --- | --- |
| **Purchased** | Crushed limestone, water, electricity |
| **Free inputs** | Flue gas from the ID (induced-draft) fan outlet, oxidation air |
| **Inside** | Limestone milling and slurry, absorber and mist eliminator, slurry pumps, oxidation air blower, hydrocyclones, vacuum belt filter. Also the share of ID fan power that overcomes the absorber |
| **Leaving** | Treated gas with process CO₂ and evaporated water, gypsum cake, chloride purge |
| **Outside, upstream** | Boiler, NOₓ and dust removal, limestone quarrying |
| **Outside, downstream** | Purge treatment, gypsum transport and use, CO₂ capture |

**Gypsum is a co-product when it meets the buyer's specification and is sold. Otherwise it is a waste.** The base case
treats it as a co-product and gives **no credit** for it. EU rules also favour use as a by-product, within quality and market
limits [2, BAT 16]. NETL calls its gypsum potentially saleable but also takes no credit [1, p. 468]. A landfill
variant should be run beside the base case.

## Process chain

1. **Mill** the limestone in water to 90–95% below 44 µm [1, p. 365].
2. **Absorb** SO₂ by spraying recirculated slurry against the rising gas [1, p. 366]. One plant ran at pH 5.4–5.6 [3, p. 23].
3. **Oxidise** sulfite to sulfate with air blown into the absorber sump.
4. **Thicken** the bleed from about 20% to 50% solids in hydrocyclones, then filter it to about 90% [1, pp. 367–368].
5. **Purge** some liquor to hold chloride at 20,000 ppm by weight [1, p. 368].

Overall reaction: CaCO₃ + SO₂ + ½ O₂ + 2 H₂O → CaSO₄·2H₂O + CO₂.
Chloride side reaction: CaCO₃ + 2 HCl → CaCl₂ + H₂O + CO₂.

## Screening balance

**Basis: 1,000 kg of SO₂ removed, or 15.611 kmol.** Assumptions:

- **Limestone use** is 1.03 mol of calcium per mol of sulfur removed [1, p. 367]. A small amount is added for chloride.
- **Limestone quality** is 96% CaCO₃ dry, 4% inert, with 1% moisture (**ASSUMED**). The library's `limestone` mapping note
  describes similar stone.
- **Oxidation** to sulfate is complete. All inert matter and unused CaCO₃ leaves in the cake (**ASSUMED**).
- **Cake moisture** is 10% [1, Exh. 4-64, stream 21].
- **Chloride** leaves as 0.310 kmol of CaCl₂ (*calculated* from [1, stream 22]). Sodium chloride is left out.
- **Fly ash, magnesium, SO₃ and dissolved sulfate in the purge** are left out. At the design sulfate level [1, Exh. 4-9],
  the purge would carry about 0.6% of the sulfur removed (*calculated*).

| Stream | kg per 1,000 kg SO₂ removed | kg per 1,000 Nm³ wet gas |
| --- | ---: | ---: |
| **In** | | |
| SO₂ absorbed | 1,000.0 | 5.45 |
| HCl absorbed | 22.6 | 0.12 |
| Oxygen reacted | 249.8 | 1.36 |
| Limestone, delivered | 1,726.0 | 9.41 |
| Water | 13,374.8 | 72.9 |
| **Total in** | **16,373.1** | **89.2** |
| **Out** | | |
| Gypsum cake, wet | 3,114.3 | 17.0 |
| Process CO₂ | 700.7 | 3.82 |
| Water evaporated into the gas | 11,365.9 | 61.9 |
| Purge water | 1,157.8 | 6.31 |
| Calcium chloride in the purge | 34.4 | 0.19 |
| **Total out** | **16,373.1** | **89.2** |

The cake holds 2,687.6 kg of gypsum, 46.9 kg of unused CaCO₃, 68.3 kg of inert matter and 311.4 kg of water.

**The total mass closes by construction**, because water is the balancing input. The element checks are:

| Element, kg | In | Out | Residual |
| --- | ---: | ---: | ---: |
| Sulfur | 510.88 in the inlet gas | 500.48 in gypsum + 10.39 in stack gas | 0.00 |
| Calcium | 656.86 in limestone | 625.65 in gypsum + 18.77 in unused CaCO₃ + 12.43 in the purge | 0.00 |

Residuals are computed before rounding, so printed terms may differ by 0.01.

### Checks against the design study

NETL's streams were not used to set the limestone, CO₂ or water results, apart from the evaporation and purge flows.

| Item, per 1,000 kg SO₂ removed | This brief | NETL case [1] | Comment |
| --- | ---: | ---: | --- |
| Process CO₂, kg | 701 | 705 | From the carbon balance, Exh. 4-68 |
| Total water, m³ | 13.4 | 13.4 | Make-up plus slurry water, Exh. 4-64. Partly the same data |
| Dry limestone, kg | 1,709 | 2,055 | NETL's stone is less pure |
| Wet cake, kg | 3,114 | 3,470 | Same reason |

**Limestone quality decides whether the gypsum can be sold.** NETL's own flows imply stone with only about 80% CaCO₃
and cake solids with 86% gypsum (*calculated*). Yet the same study lists a wallboard limit of more than 95%
gypsum and less than 10% moisture [1, Exh. 4-6]. Our 96% stone gives 95.9%, which only just passes, and our moisture sits on
the limit. The purity effect in our balance:

| CaCO₃ in dry stone | Delivered stone, kg | Wet cake, kg | Gypsum in dry cake |
| ---: | ---: | ---: | ---: |
| 96% (base) | 1,726 | 3,114 | 95.9% |
| 80.4% (**ASSUMED**, near NETL's) | 2,061 | 3,483 | 85.7% |

## Electricity

| Item | kW for the unit | kWh per 1,000 kg SO₂ | Basis |
| --- | ---: | ---: | --- |
| FGD unit | 3,320 | 329 | [1, Exh. 4-66] |
| Reagent handling and preparation | 1,000 | 99 | [1, Exh. 4-66]. May include some hydrated lime for another step |
| ID fan share | 3,654 | 362 | *Calculated* below |
| **Total** | **7,974** | **789** | 4.3 kWh per 1,000 Nm³ wet gas |

**Fan share.** The gas enters the FGD at 15.3 psia and leaves at 14.8. The ID fan raises it from 13.9 to 15.3 [1, Exh. 4-64].
So the FGD takes 0.5 of 1.4 psi, about 3.4 kPa, and we give it that share of the fan's 10,230 kW. Pressures are printed to
0.1 psi only. A drop of 0.4 or 0.6 psi would give a total of 717 or 862 kWh.

**Second method.** A cost method prepared for the US Environmental Protection Agency (EPA) estimates power from unit size,
heat rate and sulfur content [4, Table 1]. For this case it gives 1.71% of gross output, or 1,159 kWh (*calculated*).
**Use 790 kWh as the base and 1,160 as the high case.** A metered value is **OPEN**.

## Water and purge

- **Fresh water may be lower than the total.** NETL supplies 8.6 m³ as raw make-up. The rest is slurry water recycled from
  elsewhere in the plant [1, Exh. 4-64 and 4-70].
- **The EPA method gives 16.9 m³** of make-up (*calculated* from [4, Table 1]).
- **Purge size is the least certain flow.** This case has about 1.2 m³. The EPA method's 0.4 gallons per minute per MW
  [4, p. 2] gives 6.2 m³ (*calculated*). Coal chlorine and the allowed chloride level explain part of such gaps. The split is **OPEN**.
- **The purge needs special treatment.** It is salty and carries metals such as selenium and mercury [1, Exh. 4-9]. NETL
  evaporates it in hot flue gas. The EPA method assumes chemical and biological treatment [4, p. 1].

## Deployment evidence

- **Ghent Generating Station, Kentucky.** The operating permit revised on 4 June 2025 lists a wet limestone forced-oxidation
  scrubber on each of four coal units, each rated at 5,500 million Btu/h [5, Section B]. It also lists gypsum processing
  and transport [5, Section C]. The permit gives emission limits, not measured removal.
- **Endicott Station, Michigan.** A 55 MW unit with limestone and in-situ forced oxidation. It typically removed 92% of the
  SO₂ and sold about 28,000 short tons of gypsum a year, to concrete and farm users [3, p. 24]. The data are from around 2001.
  Whether the plant still runs is **OPEN**.
- **Market.** Synthetic gypsum, which includes FGD gypsum, was about 39% of US gypsum supply in 2025 [6, p. 2].

**The route is confirmed at commercial scale.** The exact case, with 98% removal and 96% stone, is not confirmed at a named plant.

## Library interfaces

Checked against `processes/`, `lci/mappings.yaml` and `lci/open/`.

| Flow | Library item | Fit |
| --- | --- | --- |
| Limestone | Open activity and mapping `limestone` | Crushed stone only. Milling is inside this boundary |
| Electricity | Mapping `electricity` | Grid supply. If the host plant supplies the power, use that plant's own mix |
| Water | Mapping `water-tap` | Usable for make-up. The mapping `water` is demineralised and too pure |
| Purge | `utility-wwtp`, mapping `wastewater` | **Poor fit.** It models municipal-type sewage, not a salty purge with metals. No suitable entry found |
| Gypsum, sold | [Gypsum and plasterboard, #1125](1125-gypsum-plasterboard.md) | Its FGD option assumes 97.7% purity and 10% moisture. Our cake is less pure |
| Gypsum, sold | Open activity `gypsum-natural` | The product replaced if a credit is studied. Its value is itself **ASSUMED** |
| Gypsum, landfilled | Mapping `gypsum` | It models cake sent to inert landfill, written for `lactic-acid-1` |
| [Calcium sulfate, #1293](1293-calcium-sulfate.md) | Not a direct user | It needs lump rock |
| Host plant | `power-generation-1` | **No match.** It burns natural gas. No coal power process was found |
| CO₂ capture downstream | `carbon-capture-1` | Possible later link. NETL adds a polishing scrubber first [1, p. 363] |

By gypsum content, 1,000 kg of removed SO₂ could supply about 2.9 t of board in #1125 (*calculated*, purity ignored).

## Recommendation

**Keep priority P3.** The chemistry is simple and the balance is sound enough for a concept entry. But the
service needs a host, and the library has no coal plant or other matched source of high-sulfur flue gas.

**Before a process folder is opened, source these:**

1. **Metered electricity** for pumps, blower, mill and the fan share, on one plant.
2. **A limestone analysis and a gypsum analysis** from the same plant.
3. **Purge flow, chloride level and treatment**, with energy and chemicals.
4. **Slurry circulation rate and absorber pressure drop**, to size pumps and fan.
5. **A sales contract or landfill record** that settles the status of the gypsum.
6. **A host process** in the library, or a decision to publish a stand-alone service.
7. **A case at 75 mg/Nm³ or lower**, if the site is a new EU plant.

## Source register

Facts are restated in our own words. No table, figure or passage is reproduced.

| No. | Source | Read | Reuse and limits |
| --- | --- | --- | --- |
| 1 | NETL (2022), [Cost and Performance Baseline for Fossil Energy Plants, Volume 1, Revision 4a](https://netl.doe.gov/projects/files/CostAndPerformanceBaselineForFossilEnergyPlantsVolume1BituminousCoalAndNaturalGasToElectricity_101422.pdf), DOE/NETL-2023/4320 | Section 4.1.7 (pp. 363–370), Case B12A results (pp. 463–471), Exhibits 4-6, 4-9 and 4-64 to 4-71 | US Government report. Some figures belong to a vendor, so none are used. A model, not plant data |
| 2 | European Commission (2021), [Implementing Decision (EU) 2021/2326](https://eur-lex.europa.eu/eli/dec_impl/2021/2326/oj), BAT conclusions for large combustion plants | BAT 16, 20, 21 and 22, Table 4 with footnotes | EU legal text. Single facts only |
| 3 | McDonald et al. (2003), [Full-Scale Testing of Enhanced Mercury Control Technologies for Wet FGD Systems](https://www.osti.gov/servlets/purl/821289) | Pages 11, 23, 24, 39 and 40 | Contractor report on a US Department of Energy site. Reuse terms not checked, single facts only |
| 4 | Sargent & Lundy for EPA (March 2024), [Wet FGD Cost Development Methodology](https://www.epa.gov/system/files/documents/2024-05/13527-002-wet-fgd-cost-methodology_final_march-2024.pdf) | Pages 1–5 and Table 1 | Contractor document. Facts and our own calculations only. Generic cost tool, not plant data |
| 5 | Kentucky Division for Air Quality (2025), [Title V permit V-23-016 R2](https://www.epa.gov/system/files/documents/2025-06/permit-v-23-016-r2-final-6-4-2025.pdf), Ghent Generating Station | Cover, unit descriptions in Section B, list in Section C | Public permit. Facts only |
| 6 | US Geological Survey (2026), [Mineral Commodity Summaries, Gypsum](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-gypsum.pdf) | Both pages | US Government work. The 2025 value is an estimate |

**Not used or not reached:**

- *Emission Control, Industrial*, Kirk-Othmer Encyclopedia ([collection DOI](https://doi.org/10.1002/0471238961)). Only the
  title was used. Edition, chapter DOI and sections are **OPEN**.
- [Dust Separation, Ullmann's Encyclopedia](https://doi.org/10.1002/14356007.b02_13.pub3). Not read. It is a pointer for a
  later particulate brief.
- A Tennessee Valley Authority page on the Cumberland plant, and a South Carolina permit document for the Cross station.
  Both servers refused access (403).
- An EPA fact sheet on regenerative thermal oxidation. The page returned 404.
