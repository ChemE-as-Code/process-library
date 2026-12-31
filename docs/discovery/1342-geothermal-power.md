# Geothermal power from a double-flash condensing plant

[Issue #1342](https://github.com/ChemE-as-Code/process-library/issues/1342) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306) · **P3**.
No process ID reserved. Calculation maturity and review **not assessed**.

## Route screen

World geothermal capacity was about 16 GW at the end of 2025 [I1], and output was 98 TWh in 2024
[I2]. The survey [G] counts 16,318 MW in 673 units and gives the split by type used below.

| Route | Evidence of deployment | Decision |
| --- | --- | --- |
| Dry steam | 2,903 MW, capacity factor 61.4% [G] | Defer. It needs a reservoir that delivers steam without brine, which few fields do. |
| Single or double flash, condensing | 8,598 MW, 52.7% of capacity, capacity factor 71.2% [G]. That total includes a few triple-flash units. MW by number of flashes **OPEN**. | **Select double flash.** This is the largest class, and a named plant has public design flows. Single flash is the same flowsheet without the low-pressure (LP) stage. |
| Binary organic Rankine cycle (ORC) | 4,091 MW, capacity factor 64.8% [G] | Defer as a separate variant. The brine stays in a closed loop, so direct gas emission is near zero [S], but a working fluid and its losses enter the balance. |
| Enhanced geothermal system (EGS) | One 33 MW net unit at Cape Station, Utah, in commercial operation since 30 September 2026 [P]. World total **OPEN**. | Defer. EGS is a way of making the reservoir. The surface plant there is an ORC. A full year of operating data is not yet available. |

**Reference plant: Kawerau (KGL), New Zealand**, operated by Mercury and in service since
August 2008. It has one dual-pressure turbine fed by six production wells [F1, F2].
Deployment of the selected route is therefore confirmed at this site.

## Product specification

Sell **net electricity at the grid connection point**. The functional unit is **1 MWh net AC**,
after all plant and steamfield auxiliaries. The site connects to a 110 kV grid [F5].

- Design basis: 95 MW rated turbine output [F3] and a nominal 90 MW station [F1].
  Reading the 90 MW as net export is **ASSUMED**.
- Current rating: Mercury states 107 MW installed and 875 GWh average annual output [M].
  The derived capacity factor is 875,000 / (107 × 8,760) = **93%**. The industry list also gives
  100 MW plus a 7 MW rerate in 2017 [N], but the ministry report gives 117 MW [B].
  Whether 107 MW is gross or net is **OPEN**.

Heat, silica, lithium and carbon dioxide are not sold in this case. A plant that exports heat,
such as Nesjavellir, needs an allocation and is a different case.

## Boundary

| Gate | Inside | Outside or leaving |
| --- | --- | --- |
| Wells and gathering | Operation of production wells, two-phase pipelines and any well-site power | Reservoir fluid is a resource from nature. It has no supplier or market, so a gate at the station fence would hide the main input. |
| Separation | High-pressure (HP) separator, flash to LP, scrubbers, acid dosing of brine against silica scale | Brine to reinjection, solids and scale to waste |
| Power block | Turbine-generator, direct-contact condenser, gas extraction, transformers | Net power is the only product. |
| Cooling | Mechanical-draft tower fed by the plant's own condensate | Evaporation and drift to air. Condensate exceeds evaporation [F4], so no make-up water purchase is expected in steady operation. |
| Gas handling | Ejectors and vacuum pumps, release through the plant | CO₂, CH₄ and H₂S to air. The operator reports atmospheric release of the separated gas [M2]. No abatement credit. |
| Reinjection | Pumps, pipelines and operation of injection wells | Brine and condensate return to the reservoir. This is a return to nature, not a co-product or a treatment service. |

**Parasitic load** covers cooling fans, hotwell and circulating pumps, gas extraction and
reinjection pumps. It is met from gross output and never also bought from the grid. Purchased
inputs are sulfuric acid, sodium hydroxide, biocide, lubricants, start-up power and
emergency diesel. All their quantities are **OPEN**.

**Well drilling is capital goods and stays out of a first operating inventory**, together with
casing, cement, pipelines and the plant itself. The dataset must say so, as the
[system model](../system-model.md) requires (section 5). Make-up wells replace declining ones
during operation, so they belong with drilling and must not disappear between the two scopes.
The exclusion is not negligible: the New Zealand operators add 10 g CO₂e/kWh for materials and
construction [E1]. Include drilling once well count, depth, steel, cement and rig fuel are
sourced. [Drilling fluids #1327](1327-drilling-fluids.md) covers the mud.

## Screening balance per MWh net

The design flows are 45,000 t/d (1,875 t/h) of two-phase fluid at about 1,300 kJ/kg [F2], and
465 t/h of HP steam, including 2.3 wt% non-condensable gas (NCG), plus 180 t/h of LP steam [F4].
Rated fluid and turbine flows are taken as simultaneous (**ASSUMED**). Dividing by 90 MW net:

| Stream | t per MWh net | Basis |
| --- | ---: | --- |
| Geothermal fluid in | 20.833 | 1,875 / 90 |
| Steam to turbine | 7.167 | 5.167 HP + 2.000 LP |
| Brine to reinjection | 13.667 | fluid less steam |
| Condensate to reinjection | 2.167 | total reinjection less brine |
| NCG to air | 0.119 | 2.3% of HP steam, none in LP steam or reinjected (**ASSUMED**) |
| Evaporation, drift and other losses | 4.881 | by difference |

Total reinjection of 76% of the fluid (15.833 t) is **ASSUMED** from the plant's record: 77.2% in
2021, 76.2% in 2022 and 75.9% in 2023, from daily averages in [K1]. Mass closes by construction:
13.667 + 2.167 + 0.119 + 4.881 = 20.833 t (rounded). At 72% or 80% reinjection the loss term
becomes 5.71 or 4.05 t.

**Flash check.** With IAPWS-IF97 pure-water properties, flashing 1,300 kJ/kg fluid at 12 bar and its
brine at 1.8 bar (both pressures from [F2, F3]) gives 474 and 195 t/h of steam. The design values
are 2% and 8% lower. Dissolved salts, gas, scrubber drains and pressure losses are not modelled.

**Energy**, relative to liquid water at 0 °C, per MWh net:

- In with the fluid: 20.833 × 1,300 / 3,600 = 7.523 MWh. Net conversion is 13.3%. A review of
  94 plants reports about 12% on average [Z].
- Gross power: 95 / 90 = 1.056 MWh. The parasitic share is 5 / 95 = **5.3% of gross**, which
  follows from the net reading **ASSUMED** above. A Nesjavellir study uses 4% [L]. Metered
  auxiliary use at Kawerau is **OPEN**.
- Brine returned at 1.8 bar saturation (491 kJ/kg): 1.863 MWh.
- Condensate returned at 0.08 bar saturation (174 kJ/kg, **ASSUMED**): 0.105 MWh.
- Cooling tower, vents and other losses, by difference: 4.500 MWh.

**Consumption in service.** Production of 54,340 t/d in 2021 [K1] against the undated average of
875 GWh/a gives 22.7 t/MWh, 9% above the design figure. The two periods do not match, so this
is a plausibility check only.

## Geogenic gases

These are direct releases from the reservoir, physically separate from any fuel combustion.
Count the CO₂ in full, not as biogenic. Do not credit any fall in natural surface emissions.

| Case | CO₂ or CO₂e, kg/MWh |
| --- | ---: |
| World survey of plants operating in 2001, CO₂ only [S] | 4 to 740, mean 122 |
| New Zealand stations, 2018, CO₂e [E2] | 21 to 341, mean 76 |
| Kawerau, 2018, CO₂e [E2] | 123 |
| Kawerau, 2022, CO₂e [E1] | 126 (136 published, less the 10 added for construction) |

The design NCG flow is 465 × 0.023 / 90 = 119 kg/MWh. Taking CO₂ as 90% of it by mass
(**ASSUMED**, from the average share in [S], which does not state mass or volume) gives
**107 kg CO₂/MWh**. This leaves 12 kg/MWh for all other gases. The measured 123 to 126 kg CO₂e
also counts methane, at a factor of 25 [E1]. Use the measured figure for a site inventory and the
design figure to size gas extraction. Do not add them.

### H₂S screening range

**Use 1.4 to 11.3 kg H₂S per MWh net, unabated, with 6.7 as the first screening value
(all ASSUMED for this plant).** The numbers come from other fields. They are not a Kawerau
measurement, which is **OPEN**.

| Basis | Derivation | kg H₂S/MWh net |
| --- | --- | ---: |
| Low: cost-study basis for The Geysers type of steam [W] | 163 ppm by mass × 453,592 kg/h steam / 53 MW net | 1.4 |
| First value: Hellisheiði, 303 MW, 16,900 t in 2012 [H] | 6.4 per MWh gross × 95 / 90 | 6.7 |
| High: Nesjavellir, 120 MW, 11,300 t in 2012 [H] | 10.7 per MWh gross × 95 / 90 | 11.3 |

The Icelandic figures divide annual release by continuous full-load output, so the true values per
MWh are at least this high. They assign all H₂S to power although both plants also sell heat.
Treating the capacities as gross and applying this brief's 95 / 90 ratio are **ASSUMED**.
The low case is steam content before abatement, in a dry steam field.
The range covers three cases and does not bound every field.

- H₂S is part of the 119 kg/MWh NCG flow, so do not add it to the mass balance. The range fits
  within the 12 kg/MWh left for other gases, which is a ceiling under the 90% CO₂ assumption
  and not evidence for Kawerau.
- Do not scale H₂S from CO₂. The same method gives only 16 and 18 kg CO₂/MWh gross for the
  Icelandic plants, so the ratio of the two gases is field-specific.
- Replace the range with a Kawerau steam analysis or stack test before any inventory is published.

Mercury vapour, ammonia, boron and radon are **OPEN**.

## Library fit

- [`power-generation-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/power-generation-1)
  burns natural gas in a combined cycle and draws a purchased fuel. Here
  the heat source is a reservoir fluid, the steam is made by flashing, and CO₂ arrives with it.
- [Biomass energy #1283](1283-biomass-energy.md) raises steam in a boiler and sells heat as a
  second product. This case has no boiler, fuel or ash and one product.
- `electricity-geothermal` in `lci/open/electricity.yaml` is a life-cycle climate median of
  38 g CO₂e/kWh. It has no fluid, H₂S or water flows, and it already contains upstream burdens.
  Never add it to this inventory. Kawerau's direct emissions alone are about three times higher.

## Recommendation

Keep **P3**. The route, reference plant and main flows are sourced well enough to start a
Tier 1 inventory, but one is not yet publishable. It still needs:

- net export, gross output and fluid take for the same year, with the meaning of 90 and 107 MW;
- a gas analysis of the steam (CO₂, CH₄, H₂S, mercury, ammonia) and the split between tower,
  vent and reinjected condensate;
- acid, sodium hydroxide and biocide use, and solid waste from scale and tower sludge;
- metered auxiliary power by fans, pumps and gas extraction;
- a decision on drilling and make-up wells, with a well inventory if they are included;
- a rule for how a dataset represents field spread, since one plant cannot stand for a world average.

## Source register

Facts are restated and recalculated here. No table, figure or passage is reproduced.

- **[B]** [Future geothermal generation stack](https://www.mbie.govt.nz/assets/future-geothermal-generation-stack.pdf),
  report for the New Zealand ministry MBIE, printed p. 39.
- **[E]** New Zealand Geothermal Association. **[E1]**
  [Emissions working group update, July 2023](https://www.nzgeothermal.org.nz/downloads/NZGA-Updates-from-emissions-working-group-2023.pdf),
  slides on calculation (methane factor, construction allowance) and on CY2022 results.
  **[E2]** [McLean, station emissions for 2018](https://www.nzgeothermal.org.nz/downloads/Katie-McLean.pdf), slide 2,
  direct emissions per net output. The mean is weighted by MW.
- **[F]** [Horie, Fuji Electric Review 55(3), 2009](https://americas.fujielectric.com/files/FER-55-3-080-2009.pdf).
  **[F1]** p. 80, summary. **[F2]** p. 82, sections 4.1 and 4.2. **[F3]** p. 83, sections 4.2 and 4.3.
  **[F4]** p. 84, Table 2 and cooling tower text. **[F5]** p. 85, section 6.
- **[G]** [Gutiérrez-Negrín, Geothermal Energy 12:14, 2024](https://doi.org/10.1186/s40517-024-00290-w),
  Table 25 and text, pp. 53–54, data for 2021–2022. CC BY 4.0.
- **[H]** [Gunnarsson et al., gas emission from Hellisheiði and Nesjavellir](https://zenodo.org/records/12897),
  pp. 2–3 of the PDF, capacities and 2012 annual emissions.
- **[I]** [IRENA, Renewable energy highlights 2026](https://www.irena.org/-/media/Files/IRENA/Agency/Publication/2026/Jul/IRENA_DAT_Renewable_energy_highlights_2026.pdf).
  **[I1]** p. 6. **[I2]** p. 3.
- **[K1]** [Bay of Plenty Regional Council, Kawerau annual report on 2023](https://forms.justice.govt.nz/search/Documents/WT/wt_DOC_241913582/Wai%202358%2C%20I062%28g%29.pdf),
  Table 1, p. 5, KGL row. The 2023 values include a two-month shutdown.
- **[L]** [Mainar-Toledo et al., Sustainability 15, 13943, 2023](https://zaguan.unizar.es/record/130151/files/texto_completo.pdf),
  p. 7, auxiliary power term of Eq. 1.
- **[M]** [Mercury, Kawerau station page](https://www.mercury.co.nz/about-us/renewable-energy/geothermal/kawerau-geothermal-station).
  **[M2]** [Mercury, geothermal page](https://www.mercury.co.nz/about-us/renewable-energy/geothermal),
  statement on separated gases.
- **[N]** [NZGA generation activities report 2023](https://www.nzgeothermal.org.nz/downloads/NZGA-Geothermal-Electricity-Generation-activities-report-2023.pdf),
  station list, pp. 5–6.
- **[P]** [POWER magazine on Cape Station](https://www.powermag.com/fervos-cape-station-starts-commercial-operations-marking-major-enhanced-geothermal-milestone/), 2026.
- **[S]** [IPCC SRREN, chapter 4, 2011](https://www.ipcc.ch/site/assets/uploads/2018/03/Chapter-4-Geothermal-Energy-1.pdf),
  section 4.5.1, p. 418, citing Bertani and Thain (2002).
- **[W]** [Weres, Lawrence Berkeley Laboratory, 1985](https://www.osti.gov/servlets/purl/5500916),
  air pollution control for geothermal power plants, Table 2 (PDF p. 10), H₂S, steam supply and net power.
- **[Z]** [Zarrouk and Moon, Geothermics 51, 2014](https://doi.org/10.1016/j.geothermics.2013.11.001),
  abstract and highlights only, as indexed by search. The paper itself was not read.
- [Kirk-Othmer](https://doi.org/10.1002/0471238961), *Geothermal Energy*, title pointer from the
  issue only. Edition, chapter DOI and sections **OPEN**. No design data used.
- Not reached: ESMAP slides on geothermal gas, a UNU-GTP report on Olkaria H₂S and the Hellisheiði
  inventory articles refused automated access. The Reykjavík Energy annual report sites did not resolve and
  the regional council's own document server timed out. Nothing is cited from them.
