# Ultrapure water for semiconductor manufacture

[Issue #815](https://github.com/ChemE-as-Code/process-library/issues/815) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · P2.
No process ID is reserved. Calculation maturity and review: **not assessed**.

**Recommendation: model a plant of 160 m³/h that turns city water into ultrapure water (UPW) by two-pass reverse osmosis (RO), electrodeionisation (EDI), a regenerable mixed bed and a polishing loop.** The recoveries come from a measured two-pass RO pilot [1], patents on semiconductor water plants [2, 4] and an EDI study [3].

**Main result.** One m³ of UPW needs about **1.47 m³ of city water** and an estimated **2.0–2.7 kWh of electricity**. The largest reject is the first-pass RO concentrate, 0.42 m³. This is a calculated design case. We found no openly licensed set of meter readings for a complete fab UPW plant, so a **plant-measured balance is OPEN**.

**ASSUMED** marks our own choices, *Calculated* marks results of the script on this page, and **OPEN** marks what we could not source openly. Numbers in brackets point to the source register. **Every sourced number comes from a CC BY paper, a US patent or EU law.** The one exception is the plant capacity, taken as scale evidence from a producer [S1]. Other sources without an open licence are listed apart and give no values.

## Routes

| Route | Evidence | Decision |
| --- | --- | --- |
| **Two-pass RO, EDI, mixed bed, polishing loop** | Two-pass RO before EDI, UV and final filters, mixed bed optional [2, col. 23, ll. 20–31]; second pass at pH 10–10.5 in a pilot [1, p. 8] | **First model** |
| Two-pass RO with caustic before the first pass, for boron | Example at pH 10.5, with 80% and 90% recovery [4, col. 18, ll. 19–52] | Variant when boron controls the design |
| Softening, degassing, then RO at high pH | 90% recovery and more, without antiscalant [2, cols. 27 and 29] | Variant for water rich in silica |
| Single RO and regenerated mixed bed | `demineralised-water-1`, below 1 µS/cm | Existing entry. Boiler-feed quality, not UPW |
| Fab rinse water as part of the feed | See [reclaim](#fab-reclaim-loop) | Second model |

**Scale.** A producer describes a 160 m³/h UPW plant for a 200 mm fab in Singapore [S1]. We use it for scale only and take no quality or balance figure from it.

## Basis and boundary

- **Functional unit:** 1 m³ of UPW delivered, meaning taken by the fab from the distribution ring. Water that returns from the ring does not count.
- **Capacity:** 160 m³/h for 8,760 h/a, or 1.40 million m³/a. Both are **ASSUMED**; the size matches [S1].
- **Inside:** all stages in the table below, their pumps, dosing, filter backwash, mixed-bed regeneration and membrane cleaning (CIP).
- **Outside:** city water supply, fab piping, point-of-use filters, hot UPW, wastewater treatment and the fab reclaim loop.

| Stage | Duty | Data for the model |
| --- | --- | --- |
| 1. Multimedia filters | Suspended solids | Backwash 3% of the filter feed, **ASSUMED** |
| 2. Heat exchanger | Steady RO temperature | Duty **OPEN** |
| 3. Sodium bisulfite, cartridge filters | Free chlorine | Dose *Calculated* |
| 4. Mixing point: filtered water, second-pass concentrate, EDI concentrate; then antiscalant | Scaling | Dose per m³ of the **mixed** RO feed |
| 5. First-pass RO, two stages | Bulk salts | Recovery 75% [2, 3] |
| 6. Sodium hydroxide dosing | Ionises boron and silica | pH 10–10.5 [1] |
| 7. Second-pass RO | Remaining salts, silica, boron | Recovery 90% [4] |
| 8. EDI | Ions, without regenerant | Recovery 90% [3] |
| 9. Primary mixed bed | Last bulk ions | Effluent **ASSUMED**; regenerant **OPEN** |
| 10. UPW tank and loop pumps | Recirculation | 1.3 m³ to the ring per m³ delivered, **ASSUMED** |
| 11. UV oxidation at 185 nm | Organic carbon | Dose from a patent [5] |
| 12. Membrane degasser, non-regenerated mixed-bed cartridges | Oxygen, last ions | Resin life **OPEN** |
| 13. Ultrafiltration (UF), final filter of the plant | Particles | Single-pass reject 2% of the UF feed, **ASSUMED** |

The order of stages 4–9 follows [2] and [4]. That the EDI concentrate also returns to the mixing point is **ASSUMED**. UF comes last in [2] and [5]. The order within the loop varies between patents, and one adds a catalyst that removes peroxide after the UV unit [5, col. 14, ll. 34–41].

## Raw water

| Item | Value | Status |
| --- | --- | --- |
| **Raw-water grade of the model** | **Municipal drinking water within Directive (EU) 2020/2184, Annex I** [6] | Grade and limits sourced; the choice is **ASSUMED** |
| Design composition | City tap water in Ulsan, Korea, the feed of a laboratory UPW unit [7, Table 3, pp. 5–6] | Measured, mean of three samples. Not a grade and not a limit |
| Hard case | A city water, place not named, tested for a future semiconductor plant [2, Table 1, col. 16, ll. 50–63] | Measured in a pilot test |

**Grade limits** that bear on this plant [6, Annex I, Parts B and C]: conductivity 2,500 µS/cm at 20 °C, pH 6.5–9.5, chloride 250, sulfate 250, sodium 200, nitrate 50, copper 2.0, fluoride 1.5 and boron 1.5 mg/L (2.4 mg/L in some regions).

- **The grade is wide.** Water at these limits would be far saltier than both analyses.
- **The grade leaves gaps.** It sets no limit for hardness, silica or silt density index, and no number for organic carbon or turbidity. Inlet limits for these, and for free chlorine, are **OPEN**.

### Measured inlet analyses

| Property | Design composition [7] | Hard case [2] |
| --- | ---: | ---: |
| pH | 7.3 | 8.0 |
| Conductivity | 68.5 µS/cm | **OPEN** |
| Sodium | 6.47 mg/L | 29.9 mg/L |
| Potassium | 2.19 mg/L | 6.4 mg/L |
| Calcium | 14.48 mg/L | 34 mg/L |
| Magnesium | 3.26 mg/L | 5.3 mg/L |
| Chloride | 17.23 mg/L | 12.1 mg/L |
| Nitrate | 1.71 mg/L | 0.74 mg/L |
| Sulfate | 11.23 mg/L | 46.1 mg/L |
| Silica as SiO₂ | **OPEN** | 67 mg/L |
| Boron | **OPEN** | 0.083 mg/L |
| Organic carbon | 1.65 mg/L, dissolved | 0.64 mg/L |
| Bicarbonate, by difference (*Calculated*) | 35 mg/L | 139 mg/L |
| Free chlorine, solids, silt density index | **OPEN** | **OPEN** |

- **Bicarbonate is not measured.** It is the anion charge missing in each analysis: 0.58 meq/L (1.33 cations less 0.75 anions) and 2.28 meq/L (3.60 less 1.31). A charge balance is therefore no check here.
- **One doubt.** The conductivity of the Korean water looks low for its listed ions. We do not use it in any calculation.
- **Silica limits the recovery.** The patent keeps silica in a conventional RO concentrate below about 150 mg/L [2, col. 10, ll. 43–50]. The base case concentrates the filtered water 3.43 times (*Calculated*, complete rejection ASSUMED). So **the 75% first pass suits water with up to about 44 mg/L silica**. The hard case would reach 230 mg/L and needs a lower recovery or the high-pH variant.
- A full scaling calculation, with hardness and bicarbonate, is **OPEN**.

## Outlet specification

**Proposed named grade: ASTM D5127, Type E-1.3.** Its limits are in a paid copyright document, so its **numbers are OPEN here** and must be read in the standard [S2]. Until then the model uses the working targets below. They come from patents and a CC BY paper. They are **not** the limits of the ASTM grade.

| Parameter | Working target | Source |
| --- | ---: | --- |
| Resistivity | above 18.0 MΩ·cm | [8, Table 1, col. 27] |
| Total organic carbon | below 1 µg/L | [8, Table 1, col. 27] |
| Total silica | below 0.75 µg/L | [8, Table 1, col. 28] |
| Boron | below 0.05 µg/L (50 ppt) | [9, col. 1, ll. 60–63]; [1, p. 12] gives 0.05–1 µg/L |
| Particles above 0.05 µm | below 100 per litre | [8, Table 1, col. 27, and col. 13, ll. 14–18] |
| Dissolved oxygen | **OPEN** | The product value printed in [8] exceeds its inlet value, so we do not use it |
| Metals, bacteria | **OPEN** | |

- **What is shown to be reached.** After conventional RO and ion exchange, a pilot on the hard-case water had 0.43 µg/L silica and 5.9 µg/L organic carbon; boron was not detectable [2, Table 3, col. 17]. A polishing train with UV, degasser and UF reached 1.4 µg/L organic carbon and 1.5 µg/L oxygen [5, Table 1, col. 15].
- **So organic carbon is not yet shown to meet the target.** That the proposed train meets all targets together is **OPEN**.
- **Boron is hard to stop.** The pilot of [1] removed 80% or more at pH 10.5 over both passes [1, p. 12]. From 0.083 mg/L, boron must fall by a factor of about 1,700 (*Calculated*). EDI and the mixed beds must do most of this.

### Particles

**The delivery boundary is the outlet of the final UF, where UPW enters the distribution ring.** The ring, the tool connection and the point-of-use filters lie downstream.

| Point | Requirement | Status |
| --- | --- | --- |
| Raw-water inlet | Particles, solids and silt density index | **OPEN**: neither limit nor measurement found |
| **UPW delivery boundary** | **Below 100 particles per litre at 0.05 µm** | **Working target of this brief**, from the product water of a patent example for a fab [8] |
| UPW delivery boundary, ASTM Type E-1.3 limit | See the standard | **OPEN** here [S2] |
| UPW delivery boundary, below 0.05 µm | Count limit | **OPEN** |
| Tool entry, outside the boundary | Roadmap target for smaller particles [S3] | **Not a specification of this plant**; value not used |

- **The delivery and tool-entry limits do not replace each other.** They differ in particle size and place.
- **Performance is OPEN.** We have no open particle count from a running plant and no sourced retention for the UF.

## Water balance

### Sourced recoveries

| Stage | Base case | Evidence |
| --- | ---: | --- |
| First-pass RO | 75% | Normal recovery in a cost example for a UPW system of 1.5 million US gallons per day [2, col. 29, ll. 38–42]. The design of [3, p. 5] also uses 75%. Measured: 69.4% on treated wastewater [1, p. 8]. Patent example: 80% [4] |
| Second-pass RO | 90% | Patent example [4, col. 18]. Measured: 92.1% [1, p. 8] |
| EDI | 90% | Plant design [3, p. 5]. Measured in the pilot: 95.2% [3, p. 4] |
| Final UF, single pass | 98% of the UF feed | **ASSUMED**. The feed includes the circulating water |

**The pilot figures agree with each other.** Recoveries of 69.4% and 92.1% give 63.9%. The metered monthly volumes give the same: 3,961 m³ of permeate from 6,194 m³ of RO feed [1, p. 8]. So these figures leave no room for a returned second concentrate, although the paper mentions concentrate recycling [1, p. 4]. The feed was the effluent of a sewage works, not city water. The 3,961 m³ are 132 m³ a day, although the paper names 206 m³/d as capacity.

### Per m³ of UPW delivered

All results are *Calculated*; steps are shown with rounded values, so the last digit can differ. **The polishing loop comes first**, because the UF treats all circulating water, not only the make-up:

| Loop flow | m³ | Step |
| --- | ---: | --- |
| UF product sent to the ring | 1.3000 | ASSUMED circulation |
| – of this, taken by the fab | 1.0000 | Functional unit |
| – of this, returned to the UPW tank | 0.3000 | 1.3000 − 1.0000 |
| **UF feed = flow through loop pumps and UV** | **1.3265** | 1.3000 / 0.98 |
| UF reject, to the raw-water tank | 0.0265 | 1.3265 − 1.3000, or 2% of the UF feed |
| **EDI product, net make-up to the UPW tank** | **1.0265** | 1.3265 − 0.3000 |

**Two different percentages.** The single-pass UF recovery is 98%. The reject equals **2.6% of the net make-up**, since part of the water passes the UF more than once. More circulation raises this loss. The water used up by the mixed-bed cartridges and the degasser is taken as zero (ASSUMED).

The other internal flows follow from the recoveries:

| Internal flow | m³ | Step |
| --- | ---: | --- |
| EDI product, from the loop table | 1.0265 | |
| Second-pass permeate = EDI feed | 1.1406 | 1.0265 / 0.90 |
| First-pass permeate = second-pass feed | 1.2673 | 1.1406 / 0.90 |
| **First-pass RO feed, after mixing** | **1.6898** | 1.2673 / 0.75 |
| – of this, second-pass concentrate returned | 0.1267 | 1.2673 − 1.1406 |
| – of this, EDI concentrate returned | 0.1141 | 1.1406 − 1.0265 |
| – of this, filtered water | 1.4490 | 1.6898 − 0.1267 − 0.1141 |
| Feed to the media filters | 1.4952 | (1.4490 + 0.0014) / 0.97 |

| Across the boundary | In, m³ | Out, m³ | Basis |
| --- | ---: | ---: | --- |
| **Fresh city water** | **1.4687** | | 1.4952 − 0.0265, the returned UF reject |
| **UPW delivered** | | **1.0000** | Functional unit |
| First-pass RO concentrate | | 0.4224 | 1.6898 − 1.2673 |
| Media filter backwash | | 0.0449 | 3% of 1.4952, ASSUMED |
| Membrane cleaning effluent | | 0.0010 | ASSUMED; 1,400 m³/a |
| Mixed-bed regeneration effluent | | 0.0004 | ASSUMED; see [chemicals](#chemicals) |
| **Total** | **1.4687** | **1.4687** | |
| **Residual, in − out** | | **0.0000 (0.0%)** | |

- **The zero residual proves nothing about a plant.** The balance closes because the splits define it. The residual of a metered plant is **OPEN**.
- **Overall recovery is 68.1%**, with 0.47 m³ of wastewater per m³ of UPW.
- **At 160 m³/h** the plant takes 235 m³/h of city water, and the first pass sees 270 m³/h.
- **Water for regeneration and cleaning** is counted as filtered water. Losses with samples and analysers are **OPEN**.
- **Ring return** goes back to the UPW tank. It is no input and no product, but it does pass the UF again and adds to its reject.

| Sensitivity, one change at a time | City water, m³/m³ |
| --- | ---: |
| Base case | 1.469 |
| Measured pilot recoveries: 69.4%, 92.1% and EDI 95.2% [1, 3] | 1.565 |
| First pass 80% [4] | 1.360 |
| Backwash 1% or 10% of the filter feed (ASSUMED) | 1.438 or 1.585 |
| Single-pass UF reject 1% or 5% of the UF feed, returned (ASSUMED) | 1.463 or 1.488 |
| Circulation 1.1 or 2.0 m³ to the ring per m³ delivered (ASSUMED) | 1.467 or 1.475 |
| Cleaning effluent 0.005 m³ (ASSUMED) | 1.473 |

**Outside checks.** One inventory of a power-device fab uses 1.5 L of tap water per litre of UPW [10, Table A2, p. 40]. A study at a research fab uses 1.6 L [11, p. 11]. Both are model inputs taken from earlier work, not meter readings. The base case is close to them.

## Fab reclaim loop

**Out of the boundary.** The base case has no fab reclaim, so its reclaim fraction is zero. Concentrates recycled inside the plant are not reclaim; they are 14% of the first-pass feed.

- **Why out.** Its yield depends on how the fab separates its rinse water. No open source here gives matching flow and quality data, so the yield is **OPEN**.
- **How to add it.** Feed the reclaimed water to the raw-water tank as a second inlet, with its own treatment, power and organic load. City water then falls one for one.
- **RO concentrate** may serve other uses on the site [S4]. Such use is a credit at site level, not UPW recovery.

## Electricity and heat

### Electricity

These are *Calculated* duties, not meter readings. Pump work is flow × pressure rise / efficiency, with an **ASSUMED** efficiency of 70%.

| Use | kWh/m³ UPW | Basis |
| --- | ---: | --- |
| Raw-water and filter pumps | 0.18 | 1.495 m³ at 3 bar, ASSUMED |
| First-pass pumps | 0.60–0.86 | 1.690 m³ at 9.0–12.8 bar, the pressures of an RO pilot on softened city water [2, col. 16, ll. 9–13] |
| Second-pass pumps | 0.45–0.64 | 1.267 m³ at the same pressures, ASSUMED |
| EDI, stack and pump | 0.34 | 0.328 kWh/m³ from an EDI pilot [3, pp. 5–6 and 11] × 1.027 m³ |
| Loop pumps | 0.32 | 1.327 m³, the UF feed, at 6 bar rise, ASSUMED |
| UV oxidation | 0.15–0.37 | 0.11–0.28 kWh/m³ treated [5, cols. 14–15] × 1.327 m³ |
| Degasser vacuum, controls, dosing, backwash pumps | **OPEN** | |
| **Total found** | **2.0–2.7** | Lower bound of a real plant, since items are missing |

- **UV dose.** The patent's first comparative example uses 0.28 kWh/m³ in each of two UV units and calls it excessive [5, col. 14, ll. 54–59]. Its Example 1 finds 0.11 kWh/m³ suitable [5, col. 15, ll. 24–28]. We count one unit.
- **A measured pilot uses more.** UF and two-pass RO alone took 2.85 kWh/m³ [1, p. 10]. Its feed was treated wastewater, and its authors expect pilots to need two to ten times the energy of a large plant [1, p. 12].
- **The usual fab factor is much higher.** Two CC BY papers use 9 kWh/m³, after the guide SEMI S23 [10, p. 40; 11, p. 11]. We did not read the guide. Its boundary is **OPEN**, so the gap to our 2.0–2.7 kWh/m³ is unexplained.
- **A lower case exists.** A design for 90 m³/h of demineralised water by UF, single RO and EDI gives 0.94 kWh/m³ [3, p. 11]. It has no second pass or polishing loop.

### Heat

RO plants often warm their feed. The inlet and RO temperatures, the heat source and the yearly average are **OPEN**. Each kelvin takes **1.7 kWh per m³ of UPW** (*Calculated*: 1.495 m³, 997 kg/m³ and 4.18 kJ/(kg K), constants ASSUMED). Warming by a few kelvin therefore needs more energy than all the pumps. Waste heat from the fab could supply it.

## Chemicals

**Dosing bases.** Each dose refers to one named stream, because the RO feed holds recycled water.

| Stream | m³ per m³ UPW | Doses that refer to it |
| --- | ---: | --- |
| Filtered water, before mixing | 1.4490 | Sodium bisulfite |
| **First-pass RO feed, after mixing** | **1.6898** | **Antiscalant** |
| Second-pass RO feed | 1.2673 | Sodium hydroxide |

| Chemical, as 100% | g/m³ UPW (*Calculated*) | Basis |
| --- | ---: | --- |
| **Antiscalant**, as product | **10.1** | 6 mg/L × 1.6898 m³; see below |
| Sodium hydroxide before the second pass | 10–35 | From the use in the pilot [1, p. 8]; see below |
| Sodium bisulfite | 3.2 | 2.2 mg/L × 1.4490 m³; see below |
| Hydrogen chloride and sodium hydroxide, mixed bed | **OPEN** | See below |
| Biocide, cleaning acid and alkali | **OPEN** | |
| Acid for pH control before the first pass | **OPEN** | None in the base case, ASSUMED |

- **Antiscalant.** One brackish-water RO plant used 6 mg/L [12, p. 3]. The review does not name the water it refers to. We **ASSUME** 6 mg per litre of first-pass feed, dosed after the mixing point.
    - The 1.6898 m³ include 0.2408 m³ of recycled concentrate, or 14%. The dose equals 7.0 mg per litre of filtered water.
    - A dose on filtered water alone would give 6 × 1.4490 = 8.7 g/m³ UPW and only 5.1 mg/L in the RO feed. We do not use this basis.
    - No credit is taken for antiscalant returned with the second-pass concentrate, since the first pass is taken to reject it (ASSUMED).
- **Caustic.** The pilot normally used 3.96 kg a day to bring the second-pass feed to pH 10.5, dosed as 45% liquid [1, p. 8]. The paper does not say whether the mass is liquid or pure NaOH, and it gives both 206 and 132 m³ of permeate a day. The four combinations give 8–28 g per m³ of second-pass feed. Free hydroxide alone at pH 10.5 is 12.6 g/m³ (*Calculated*, ideal solution at 25 °C), so the lowest reading is too small for that pH. The need for dissolved CO₂ is **OPEN**.
- **Bisulfite.** Free chlorine is ASSUMED at 0.5 mg/L in the filtered water. The recycled streams are ASSUMED to hold none. Three times the stoichiometric dose removed all chlorine in tests [12, p. 6]. NaHSO₃ + Cl₂ + H₂O → NaHSO₄ + 2 HCl needs 1.47 g per g of chlorine, so the dose is 3 × 0.5 × 1.47 = 2.2 mg/L.
- **Mixed bed.** Regenerant doses and the cycle are **OPEN**. `demineralised-water-1` has concept doses, but they rest on a website without an open licence, so we do not use them. Its feed is also saltier than EDI product. Only the effluent has an allowance: 8.2 m³ of resin (20 m³/h per m³ of bed), 15 m³ of water per m³ of bed and one regeneration in 90 days, all ASSUMED. That gives 0.0004 m³ per m³ of UPW. Silica or boron usually ends the run [2, col. 17, ll. 28–30].

## Effluents and wastes

| Stream | Amount per m³ UPW | Known composition |
| --- | ---: | --- |
| First-pass concentrate | 0.422 m³ | About 3.4 times the filtered water (*Calculated*); analysis **OPEN** |
| Filter backwash | 0.045 m³ | Solids **OPEN** |
| Regeneration and cleaning effluent | 0.0014 m³ | Acid, alkali and removed ions; analysis **OPEN** |
| Salts from the city water, mostly in the concentrate | about 0.13 kg; hard case 0.40 kg | *Calculated*: 92 and 274 mg/L of listed ions with bicarbonate × 1.469 m³. Dosed chemicals come on top |
| Spent resin, membranes, filters, UV lamps | **OPEN** | The study [3, p. 5] plans five years for membranes |

An EPA study also lists UPW reject among the wastewaters of several US fabs [S5].

## Hazards and compliance

**Not assessed.** This page gives no assurance that a design is safe or meets any permit or product standard. Topics for a study include:

- storage and mixing of hydrochloric acid, sodium hydroxide, bisulfite and biocide;
- mercury in low-pressure UV lamps, ultraviolet light and hydrogen peroxide formed in the UV unit;
- hydrogen from the EDI electrodes;
- high-pressure pumps, and nitrogen if the degasser uses it;
- discharge limits for salt, antiscalant and biocide.

## Library interfaces

| Flow or unit | Entry | Note |
| --- | --- | --- |
| Filters, first RO, mixed-bed regeneration | `demineralised-water-1` (#470) | Reuse its structure, not its doses. Its product cannot stand in for UPW |
| Hydrochloric acid, sodium hydroxide | `hydrogen-chloride-1`, `chlor-alkali-1` | Direct fit; convert to 33% and 50% solution |
| Sodium bisulfite | `sodium-bisulfite` | Registry entry |
| Ion-exchange resin | #1051 | Consumable; amount **OPEN** |
| Product | `water` | Proposed new grade `ultrapure`. This brief adds none |
| Concentrate | `wastewater` | A salt load. Do not book it as biological treatment by default |

**Modelling.** RO, EDI and UF can start as specified splits with the recoveries above. The UF split applies to its feed, ring return included. Boron, silica and organic carbon need their own rejection data. They are specification checks and do not matter to the mass balance. The candidate `water-ultrapure-semiconductor` in `lci/open/coverage/candidates.yaml` now carries an ASSUMED 5 kg CO₂-eq/m³. A sourced entry would replace it.

**Allocation.** UPW is the only product. All burdens go to it while the concentrate is waste.

## Open points

| Missing | Why it matters |
| --- | --- |
| **Openly licensed meter readings of a complete fab UPW plant** | Flows, closure and power here are calculated, not measured |
| Polishing loop: UF reject, circulation, UV and pump power | The loop is mostly ASSUMED |
| Limits of ASTM D5127 Type E-1.3 | The working targets are not the grade |
| Boron, silica, carbon and oxygen by stage | Needed to show that the targets are reached |
| Doses of caustic, antiscalant, bisulfite and biocide in a UPW plant | Only a pilot, another plant type or assumptions |
| Mixed-bed regenerant doses and cycle, cleaning frequency and volumes | Set the acid and alkali use and part of the effluent |
| Boundary of the 9 kWh/m³ fab factor | More than three times our total |
| Feed temperature and heating duty | Could exceed the electricity |
| Silica, boron, chlorine, solids and silt density index of the design water | Set recovery, filter duty, fouling and bisulfite |
| Particle limit below 0.05 µm at the delivery boundary; UF retention | The tool-entry target cannot stand in |
| Lifetimes of resin and lamps | Consumables and solid waste |

**Next deliverable:** a block flow diagram with a stream table for water, salt, silica and boron. A person should first confirm the ASTM type and the raw-water grade.

<details>
<summary>Script for the calculated values</summary>

```python
# A. Water, m3 per m3 of UPW. r1, r2, re from sources; circ, bw, uf, regen, cip ASSUMED
# circ: UF product sent to the ring per m3 delivered; uf: reject per m3 of UF feed, single pass
def bal(r1=0.75, r2=0.90, re=0.90, bw=0.03, uf=0.02, circ=1.3, regen=0.0004, cip=0.001):
    uffeed = circ/(1 - uf)                  # flow through loop pumps, UV and UF
    cu, back = uffeed - circ, circ - 1      # UF reject; ring return to the UPW tank
    make = uffeed - back                    # EDI product to the UPW tank = 1 + cu
    edi = make/re                           # second-pass permeate
    f2 = edi/r2                             # first-pass permeate
    f1 = f2/r1                              # first-pass feed, recycles included
    c1, c2, ce = f1 - f2, f2 - edi, edi - make
    filt = f1 - c2 - ce                     # filtered water to the first pass
    media = (filt + regen + cip)/(1 - bw)   # feed to the media filters
    fresh, wash = media - cu, media*bw
    out = 1 + c1 + wash + regen + cip
    return dict(fresh=fresh, media=media, wash=wash, filt=filt, f1=f1, c1=c1, f2=f2, c2=c2, edi=edi, ce=ce, make=make, uffeed=uffeed, back=back, cu=cu, out=out, residual=fresh - out, waste=out - 1, recovery=1/fresh)
b = bal(); print("A", {k: round(v, 4) for k, v in b.items()})
cases = {"pilot [1], EDI [3]": dict(r1=0.694, r2=0.921, re=0.952), "patent [2]": dict(r1=0.80),
         "bw 1%": dict(bw=0.01), "bw 10%": dict(bw=0.10), "uf 1%": dict(uf=0.01), "uf 5%": dict(uf=0.05), "circ 1.1": dict(circ=1.1), "circ 2": dict(circ=2), "cip 0.005": dict(cip=0.005)}
for k, v in cases.items():
    c = bal(**v); print("  ", k, round(c["fresh"], 3), "RO feed", round(c["f1"], 3))
print("  loop check", b["make"] + b["back"] - b["uffeed"], "loss on make-up", b["cu"]/b["make"])
print("  pilot check", 0.694*0.921, 3961/6194, 3961/7192, "m3/d", 3961/30)
# B. Concentration factor and silica
cf = b["filt"]/b["c1"]; print("B", "CF", cf, "silica 67 ->", 67*cf, "ceiling", 150/cf)
# C. Raw-water charge balance, meq/L; masses from the package chemicals
def meq(na, k, ca, mg, cl, no3, so4):
    c = na/22.990 + k/39.098 + 2*ca/40.078 + 2*mg/24.305
    a = cl/35.453 + no3/62.005 + 2*so4/96.063
    return c, a, c - a, (c - a)*61.017
tap = (6.47, 2.19, 14.48, 3.26, 17.23, 1.71, 11.23); hard = (29.9, 6.4, 34, 5.3, 12.1, 0.74, 46.1)
for n, w in (("tap", tap), ("hard case", hard)):
    m = meq(*w); print("C", n, m, "ions", sum(w) + m[3], "g/m3 UPW", (sum(w) + m[3])*b["fresh"])
# D. Electricity, kWh per m3 of UPW: flow x bar / 36 / efficiency
eta = 0.70; bars = [130*0.0689476, 185*0.0689476]
p = dict(raw=[b["media"]*3/36/eta]*2, first=[b["f1"]*x/36/eta for x in bars], second=[b["f2"]*x/36/eta for x in bars],
         edi=[0.328*b["make"]]*2, loop=[b["uffeed"]*6/36/eta]*2, uv=[b["uffeed"]*0.11, b["uffeed"]*0.28])
print("D bars", bars); [print("  ", k, v) for k, v in p.items()]; print("   total", [sum(v[i] for v in p.values()) for i in (0, 1)])
print("   heat per K", b["media"]*997*4.18/3600)
# E. Chemicals, g per m3 of UPW
print("E antiscalant: on RO feed", 6*b["f1"], "on filtered water", 6*b["filt"], "share recycled", (b["c2"] + b["ce"])/b["f1"], "equivalent per m3 filtered", 6*b["f1"]/b["filt"])
s = 104.061/70.906; print("  bisulfite ratio", s, "dose", 3*0.5*s, "per m3 UPW", 3*0.5*s*b["filt"])
for n, frac in (("as 45% liquid", 0.45), ("as pure NaOH", 1.0)):
    for q in (206, 3961/30):
        d = 3960*frac/(q/0.921); print("  NaOH", n, round(q), "g/m3 second-pass feed", d, "g/m3 UPW", d*b["f2"])
print("  free NaOH pH 10, 10.5", [10**(x - 14)*39.997*1000 for x in (10, 10.5)])
bed = 160*b["make"]/20; vol = 160*24*90
print("  bed", bed, "effluent", bed*15/vol)
print("F hours", 160*8760, "city water m3/h", 160*b["fresh"], "RO feed m3/h", 160*b["f1"])
```

</details>

## Source register

Read on 2026-12-28 and 2026-12-29, in the parts named. Facts are restated in our own words; no table, figure or text is copied.

### Sources of numbers

| No. | Source | Used | Reuse |
| --- | --- | --- | --- |
| 1 | Chan and Wu (2022), [Municipal-to-Industrial Water Reuse via Multi-Stage and Multi-Pass Reverse Osmosis Systems](https://doi.org/10.3390/w14030362), Water 14, 362, MDPI | Pages 3, 8, 10 and 12. Pilot plant in Tainan | CC BY 4.0 |
| 2 | Mukhopadhyay (1999), [US 5,925,255](https://patents.google.com/patent/US5925255A/en), high efficiency reverse osmosis | Columns 10, 16, 17, 23, 27, 29 | US patent, see note |
| 3 | dos Santos et al. (2024), [Electrodeionization for Wastewater Reuse in Petrochemical Plants](https://doi.org/10.3390/w16030401), Water 16, 401, MDPI | Pages 4–6 and 11. EDI pilot, and a plant design | CC BY 4.0 |
| 4 | Nakamura et al., Organo (2023), [US 11,655,162 B2](https://patents.google.com/patent/US11655162B2/en), boron removal | Column 18, Example 1 | US patent, see note |
| 5 | Kobayashi et al., Kurita (2013), [US 8,480,906 B2](https://patents.google.com/patent/US8480906B2/en), pure water manufacturing | Column 14, ll. 34–59; column 15, Table 1 and Example 1 | US patent, see note |
| 6 | [Directive (EU) 2020/2184](https://eur-lex.europa.eu/eli/dir/2020/2184/oj/eng), water for human consumption | Annex I, Parts B and C | EU law, reuse under Decision 2011/833/EU |
| 7 | Rho, Chon and Cho (2019), [An Autopsy Study of a Fouled Reverse Osmosis Membrane Used for Ultrapure Water Production](https://doi.org/10.3390/w11061116), Water 11, 1116, MDPI | Table 3, pp. 5–6 | CC BY 4.0 |
| 8 | Coulter et al., Evoqua (2014), [US 8,741,155 B2](https://patents.google.com/patent/US8741155B2/en), providing ultrapure water | Column 13; Table 1, columns 27–28 | US patent, see note |
| 9 | Godec et al. (2007), [US 7,264,737 B2](https://patents.google.com/patent/US7264737B2/en), control with boron detection | Column 1 | US patent, see note |
| 10 | Guillemet, Pichon and Degrenne (2026), [An Open-Source Life Cycle Inventory (LCI) Model to Assess the Environmental Impacts of IGBT Power Semiconductor Manufacturing](https://doi.org/10.3390/su18052663), Sustainability 18, 2663, MDPI | Table A2, p. 40 | CC BY 4.0 |
| 11 | Gocyla et al. (2026), [Reducing the Environmental Impact of Wet Chemical Processes for Advanced Semiconductor Manufacturing](https://doi.org/10.3390/suschem7010008), Sustainable Chemistry 7, 8, MDPI | Page 11 | CC BY 4.0 |
| 12 | Maeda (2022), [Roles of Sulfites in Reverse Osmosis (RO) Plants and Adverse Effects in RO Operation](https://doi.org/10.3390/membranes12020170), Membranes 12, 170, MDPI | Pages 3 and 6. A review quoting other work | CC BY 4.0 |

**US patents:** the [US Patent and Trademark Office](https://www.uspto.gov/terms-use-uspto-websites) states that the text and drawings of a patent are typically not subject to copyright, apart from marked parts under 37 CFR 1.71(d) and (e) and 1.84(s). Only single facts are restated.

**Molar masses** in the script are rounded from the open-source package `chemicals` 1.5.2 (MIT licence), function `MW` and its table of elements.

### Named sources that give no model data

| No. | Source | Role | Reuse |
| --- | --- | --- | --- |
| S1 | Veolia, [STMicroelectronics case study, Singapore](https://campaign.veoliawatertechnologies.co.uk/en-gb/stmicroelectronics-upw-case-study-singapore) | Scale evidence only: capacity and wafer size, as reported in #815; page not re-read | Producer claim, no open licence |
| S2 | ASTM, [D5127](https://store.astm.org/d5127-13r18.html), guide for ultra-pure water in electronics | Name of the grade; the paid document was not read | Copyright ASTM |
| S3 | [ITRS 2.0 (2015), Yield Enhancement](https://www.semiconductors.org/wp-content/uploads/2018/06/5_2015-ITRS-2.0-Yield-Enhancement.pdf) | Shows that a separate tool-entry target exists | No open licence found |
| S4 | PUB Singapore, [Best Practice Guide in Water Efficiency, Wafer Fabrication and Semiconductor Sector](https://www.pub.gov.sg/Documents/Water_Efficiency_Wafer_Fabrication_Semiconductor_v2.pdf) | Reuse of RO concentrate, in words | No open licence found |
| S5 | US EPA (2022), [Electrical and Electronic Components, Detailed Study Report](https://www.epa.gov/system/files/documents/2023-01/11197_EEC%20Study%20Report_508.pdf) | UPW reject as a fab wastewater, in words | US government report |

**Set aside, no values used.** Fitzsimons (2011), [PhD thesis, Dublin City University](https://doras.dcu.ie/16388/), holds metered flows and power of a real semiconductor UPW plant. Its licence is CC BY-NC-ND 3.0, which is not open. An earlier version of this brief was built on it. A permission from the author, or an open copy of the data, would allow a measured balance.

**Not read.** SEMI F63 and SEMI S23 are paid documents. [Ullmann, Ion Exchangers](https://doi.org/10.1002/14356007.a14_393.pub2) is a licensed pointer only; no value comes from it.
