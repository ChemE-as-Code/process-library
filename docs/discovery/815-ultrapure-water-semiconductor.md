# Ultrapure water for semiconductor manufacture

[Issue #815](https://github.com/ChemE-as-Code/process-library/issues/815) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · P2.
No process ID is reserved. Calculation maturity and review: **not assessed**.

**Recommendation: model a plant of 160 m³/h that turns city water into ultrapure water (UPW) by two-pass reverse osmosis (RO), electrodeionisation (EDI), a regenerable mixed bed and a polishing loop.** The basis is a metered snapshot of a working semiconductor UPW plant [1]. It covers everything up to the UPW storage tank. The polishing loop was not metered, so its values here are assumptions.

**Main result.** One m³ of UPW needs about **1.49 m³ of city water** and **3.6–3.9 kWh of electricity**. The largest reject is the first-pass RO concentrate, 0.43 m³.

**ASSUMED** marks our own choices, *Calculated* marks results of the script on this page, and **OPEN** marks what we could not source. Numbers in brackets point to the source register. Page numbers of [1] are printed ones.

## Routes

| Route | Evidence | Decision |
| --- | --- | --- |
| **Two-pass RO, EDI, mixed bed, polishing loop** | Metered flows, pressures and power [1, pp. B24–B27] | **First model** |
| Two-pass RO with caustic before the first pass, for boron | Patent example at pH 10.5, with 80% and 90% recovery in the two passes [2, col. 18, ll. 19–52] | Variant when boron controls the design |
| Single RO and regenerated mixed bed | `demineralised-water-1`, below 1 µS/cm | Existing entry. Boiler-feed quality, not UPW |
| Fab rinse water as part of the feed | Common in Singapore fabs [3, pp. 6 and 9–10] | Second model; see [reclaim](#fab-reclaim-loop) |

**Scale.** A producer describes a 160 m³/h UPW plant for a 200 mm fab in Singapore [4]. The metered plant sent 162.8 m³/h to its UPW tank. They are different plants. We use the Singapore case for scale only and take no quality or balance figure from it.

## Basis and boundary

- **Functional unit:** 1 m³ of UPW delivered to the fab distribution ring.
- **Capacity:** 160 m³/h for 8,760 h/a, or 1.40 million m³/a. Continuous running is **ASSUMED**.
- **Inside:** all stages in the table below, their pumps, dosing, filter backwash, mixed-bed regeneration and membrane cleaning (CIP).
- **Outside:** city water supply, fab piping, point-of-use filters, hot UPW, wastewater treatment and the fab reclaim loop.

| Stage | Duty | Data |
| --- | --- | --- |
| 1. Multimedia filters | Suspended solids | Metered [1] |
| 2. Two heat exchangers | 16 °C to 24 °C | Metered [1] |
| 3. Antiscalant and biocide, cartridge filters, sodium bisulfite | Scaling, fouling, chlorine | Metering-pump power only [1] |
| 4. First-pass RO, two stages | Bulk salts | Metered [1] |
| 5. RO tank, sodium hydroxide dosing | pH before the second pass | Conductivity only [1] |
| 6. Second-pass RO, two stages | Remaining salts, silica, organics | Metered [1] |
| 7. EDI | Ions, without regenerant | Metered [1] |
| 8. Primary mixed bed, 1 µm filters | To 17.8 MΩ·cm [1, p. 232] | Metered; regeneration **OPEN** |
| 9. UPW tank and loop pumps | Recirculation | **ASSUMED** |
| 10. UV oxidation at 185 nm | Organic carbon | Dose from a patent [5] |
| 11. Membrane degasser | Dissolved oxygen | **OPEN** |
| 12. Non-regenerated mixed-bed cartridges | Last ions | Resin life **OPEN** |
| 13. Ultrafiltration (UF), final filter of the plant | Particles | Reject **ASSUMED** |

The order of stages 1–9 follows the plant [1, Figures 1–3, pp. B5–B7]. The order of 10–13 follows a patent layout that also puts a peroxide-removal catalyst after the UV unit [5, col. 14, ll. 34–41]. UF is the last step before the ring. Filters at the tools stay outside.

## Raw water

Three things are kept apart here: the name of the metered plant's supply, the grade we set for the model, and one measured analysis.

| Item | Value | Status |
| --- | --- | --- |
| Supply of the metered plant | "Industrial city water" [1, pp. B1 and B8] | Sourced name. The thesis gives no supplier, water source or quality standard: **OPEN** |
| **Raw-water grade of the model** | **Municipal drinking water within Directive (EU) 2020/2184, Annex I** [13] | Grade and limits sourced; the choice is **ASSUMED** |
| Design composition | The analysis below | Measured, one sample. Not a grade and not a limit |

**Grade limits** that bear on this plant [13, Annex I, Parts B and C]: conductivity 2,500 µS/cm at 20 °C, pH 6.5–9.5, chloride 250, sulfate 250, sodium 200, nitrate 50, copper 2.0, fluoride 1.5 and boron 1.5 mg/L (2.4 mg/L in some regions).

- **The grade is wide.** Water at these limits would be far saltier than the design composition. The balance on this page holds for the analysis, not for every water within the grade.
- **The grade leaves gaps.** It sets no limit for hardness, silica or silt density index, and no number for organic carbon or turbidity. Inlet limits for these, and for free chlorine, are **OPEN**.
- **Does the plant's supply meet the grade? OPEN.** The major ions, copper, fluoride and boron in the analysis are within the limits. The detection limit of 0.1 mg/L is too coarse to test lead, cadmium, antimony, nickel, chromium and manganese. Microbiology is not reported.

### Measured inlet analysis

The first model uses the analysis of the water that feeds the metered plant [1, Table 6-1, p. 147].

| Property | Value | | Property | Value |
| --- | ---: | --- | --- | ---: |
| Conductivity, 25 °C | 580 µS/cm | | Chloride | 20 mg/L |
| pH | 7.8 | | Sulfate | 46 mg/L |
| Calcium | 93 mg/L | | Nitrate | 13 mg/L |
| Magnesium | 6.9 mg/L | | Fluoride | 1 mg/L |
| Sodium | 10 mg/L | | Alkalinity as CaCO₃ | 210 mg/L |
| Potassium | 1.8 mg/L | | Silicon as Si | 3.2 mg/L |
| Boron | below 0.5 mg/L | | Copper, total | 1.7 mg/L |
| Organic carbon | **OPEN** | | Free chlorine, solids | **OPEN** |

- **Charge check** (*Calculated*). Without copper, cations sum to 5.69 meq/L and anions to 5.98 meq/L, a difference of −2.5% of their total.
- **Two samples, not one.** On the day of the flow snapshot, the derived feed conductivity was 411 µS/cm [1, p. B24]. Do not combine that salt load with the analysis above.
- **Hard water.** At the snapshot's concentration factor of 3.39, the concentrate would hold about 315 mg/L calcium, 868 mg/L bicarbonate and 23 mg/L silica as SiO₂ (*Calculated*, with complete salt rejection ASSUMED). A scaling calculation is **OPEN**.

## Outlet specification

**Proposed grade: ASTM D5127-13, Type E-1.3**, for line widths of 0.065–0.032 µm at the point of distribution. The 2015 semiconductor roadmap (ITRS 2.0) is the cross-check. We chose the grade ourselves; it is not the specification of the metered plant.

| Parameter | ASTM Type E-1.3 [6, Table 1] | ITRS 2.0, year 2015 [7, Table YE3, printed p. 8] |
| --- | ---: | ---: |
| Resistivity, 25 °C | 18.2 MΩ·cm | Left out as not limiting [7, PDF p. 43] |
| Total organic carbon | 1 µg/L | below 1 µg/L, immersion lithography |
| Dissolved oxygen | 10 µg/L | below 10 µg/L |
| Total silica | 0.5 µg/L | below 0.3 µg/L |
| Boron | 0.050 µg/L (50 ppt) | below 50 ppt |
| Particles | 500 per litre above 0.05 µm, on-line | Another point and size; see [particles](#particles) |

- **The points of measurement differ.** ASTM applies at the point of distribution. The roadmap sets silica at the point of connection, carbon, oxygen and particles at the tool entry, and boron at the point of process.
- **ASTM calls its numbers guidelines**, and boron an operating signal for the ion-exchange beds. The current edition is the 2013 text reapproved in 2018. SEMI F63 is the sister guide; we did not read it.
- **What is shown to be reached.** The metered plant reaches 17.8 MΩ·cm after its primary loop, and 18.2 MΩ·cm is given as typical for its supply [1, p. 232]. Carbon, boron, silica, oxygen and particles in the UPW are not reported. That the proposed train meets this grade is **OPEN**.
- **Boron and silica are the test.** From the analytical limit of 0.5 mg/L, boron would have to fall by a factor of up to 10,000. Silica must fall by about 23,000 to reach the roadmap value (*Calculated*).

### Particles

**The delivery boundary is the outlet of the final UF, where UPW enters the distribution ring.** We take this as ASTM's point of distribution (**ASSUMED**). The ring, the tool connection and the point-of-use filters lie downstream.

| Point | Requirement | Status |
| --- | --- | --- |
| Raw-water inlet | Particles, solids and silt density index | **OPEN**: neither limit nor measurement found |
| **UPW delivery boundary** | **At most 500 particles per litre above 0.05 µm, measured on-line** | **Specification of this brief**: ASTM Type E-1.3 [6, Table 1] |
| UPW delivery boundary, 0.05 µm and smaller | Count limit | **OPEN**: Type E-1.3 gives none |
| Tool entry, outside the boundary | 1,000 per litre above the critical size, 12 nm in 2015 | Roadmap target [7, Table YE3, printed p. 8]. **Not a specification of this plant** |

- **The two limits do not replace each other.** They differ in size and place. If counts rose with 1/d³, 500 per litre above 50 nm would mean about 36,000 above 12 nm (*Calculated*). The roadmap uses this rule for liquid chemicals and warns that a final filter can invalidate it [7, PDF p. 46]. So meeting Type E-1.3 does not show that the tool-entry target is met.
- **Small particles can hardly be counted.** In 2015 the best counters reached 20 nm and detected only 2–5% of particles there [7, PDF p. 46].
- **The roadmap is not fully consistent.** Its table sets the target at the tool entry; its note 26 also speaks of the point of process [7, PDF p. 27]. We follow the table.
- **Performance is OPEN.** We have no particle count from the metered plant and no sourced retention for the UF.

## Water balance

### Metered plant, up to the UPW tank

All flows are in m³/h and come from readings taken within about fifteen minutes [1, p. B2 and Table 1, pp. B24–B27]. Sums and recoveries are *Calculated*.

| Stage | In | Product | Reject | Recovery | Reject goes to |
| --- | ---: | ---: | ---: | ---: | --- |
| First-pass RO | 262.5 | 193.4 | 69.1 | 73.7% | Acid waste neutralisation, out |
| Second-pass RO | 242.9 | 210.5 | 32.4 | 86.7% | First-pass inlet |
| EDI | 212.9 | 195.1 | 17.8 | 91.6% | RO tank |
| Primary mixed bed | 194.5 | 194.5 | – | – | – |
| Split after 1 µm filters | 194.5 | 162.8 | 31.7 | – | RO tank, product-quality water |

**Overall:** 234.2 in − 162.8 to the UPW tank − 69.1 concentrate = **2.3 m³/h residual, or 1.0% of the feed**. Net recovery is **69.5%**.

- **Where the residual sits.** Three joints between separately metered stages do not match: +4.1 at the first-pass inlet, −2.4 between second pass and EDI, and +0.6 between EDI and mixed bed. They sum to 2.3. The author reports the first and last, and explains them by the sampling time [1, pp. B2–B3].
- **One flow is not metered.** The 31.7 m³/h was derived by closing the RO tank [1, p. B16]. The 162.8 m³/h depends on it. The tank balance therefore proves nothing.
- **Backwash, regeneration and cleaning are missing** from the snapshot.

### Per m³ of UPW delivered

We scale the snapshot by 162.8 m³/h and add what it lacks. All results are *Calculated*.

| In | m³ | Basis |
| --- | ---: | --- |
| **Fresh city water** | **1.4909** | Feed to the media filters, 1.5113, less the UF reject returned |
| **Total** | **1.4909** | |

| Out | m³ | Basis |
| --- | ---: | --- |
| **UPW delivered** | **1.0000** | Functional unit |
| First-pass RO concentrate | 0.4331 | 69.1 / 162.8 × 1.0204 |
| Media filter backwash | 0.0420 | 2.78% of the filter feed, ASSUMED as in `demineralised-water-1`, decision D-003 |
| Membrane cleaning effluent | 0.0010 | ASSUMED; 1,400 m³/a |
| Mixed-bed regeneration effluent | 0.0004 | ASSUMED; see [chemicals](#chemicals) |
| **Total** | **1.4765** | |
| **Residual, in − out** | **0.0144** | **1.0% of the input**, carried over from the metered plant |

**Steps.** The UF rejects an **ASSUMED** 2% of the make-up, so the tank needs 1 / 0.98 = 1.0204 m³. The RO plant then needs 234.2 / 162.8 × 1.0204 = 1.4679 m³ of filtered water. Regeneration and cleaning water, 0.0014 m³, are counted as filtered water. Dividing the sum by (1 − 0.0278) gives 1.5113 m³. The UF reject, 0.0204 m³, returns to the raw-water tank. Changes in stage recovery from this small return are neglected.

- **Overall recovery is 67.1%**, with 0.48 m³ of wastewater per m³ of UPW.
- **Internal recycles**, per m³ UPW: 0.203 second-pass concentrate, 0.112 EDI reject, 0.199 product water returned to the RO tank and 0.020 UF reject.
- **Loop return flow** passes from the ring back to the UPW tank. It crosses no boundary.
- **Water with samples and analysers** is **OPEN**.

| Sensitivity, one change at a time (all inputs ASSUMED) | City water, m³/m³ |
| --- | ---: |
| Base case | 1.491 |
| Backwash 1% or 5% of filter feed | 1.464 or 1.526 |
| UF reject 1% or 5%, returned | 1.486 or 1.506 |
| Cleaning effluent 0.005 m³ | 1.495 |

**Outside checks.** One inventory of a power-device fab uses 1.5 L of tap water per litre of UPW [8, p. 40]. A study at a research fab uses 1.6 L [9, p. 11]. Both are model inputs taken from earlier work, not meter readings. The patent plant, with 80% and 90% recovery and the second concentrate returned, would reach 78% over its two RO passes (*Calculated*). The first pass is the place to save water, and hardness limits it.

## Fab reclaim loop

**Out of the boundary.** The base case has no fab reclaim, so its reclaim fraction is zero. Rejects recycled inside the plant are not reclaim.

- **Why out.** Its yield depends on how the fab separates its rinse water. No source here gives matching flow and quality data.
- **How large it can be.** Wafer fabs in Singapore reported total water recycling rates of 23–65% in 2018, with an average of 45% [3, p. 6]. This is recycled water over recycled water plus consumption, for the whole site. It is not a recovery of the UPW plant.
- **How to add it.** Feed the reclaimed water to the raw-water tank as a second inlet, with its own treatment, power and organic load. City water then falls one for one.
- **RO concentrate.** Singapore's guide names cooling towers, scrubbers and cleaning as uses for it [3, p. 10]. Such use is a credit at site level, not UPW recovery.

## Electricity and heat

### Electricity

Power is metered at the drives and rectifiers [1, Table 1, pp. B24–B26]. The second column divides by 162.8 m³/h and multiplies by 1.0204.

| Use | kW | kWh/m³ UPW (*Calculated*) | Basis |
| --- | ---: | ---: | --- |
| First-pass pumps, to 10–13 bar | 161 | 1.01 | Metered |
| Second-pass pumps, to about 21 bar | 222 | 1.39 | Metered |
| EDI rectifiers and pumps | 87.8 | 0.55 | Metered; rectifiers from volts and amperes |
| Transfer from the RO tank | 35.7 | 0.22 | Metered |
| Dosing pumps | 1.8 | 0.01 | Metered |
| **Up to the UPW tank** | **508.3** | **3.19** | |
| Loop pumps | – | 0.31 | ASSUMED: 1.3 m³ circulated per m³ delivered, 6 bar rise, 70% efficiency |
| UV oxidation | – | 0.14–0.36 | 0.11–0.28 kWh/m³ treated [5, cols. 14–15], times 1.3 |
| Degasser vacuum, controls, backwash pumps | – | **OPEN** | |
| **Total found** | | **3.6–3.9** | |

- **UV dose.** The patent's first comparative example uses 0.28 kWh/m³ in each of two UV units and calls it excessive [5, col. 14, ll. 54–59]. Its Example 1 finds 0.11 kWh/m³ suitable [5, col. 15, ll. 24–28]. We count one unit.
- **The pumps have room to improve.** Pressure rise times flow gives 31% efficiency for the first pass and 51% for the second (*Calculated*). A new design should not copy the first figure.
- **The usual fab factor is much higher.** SEMI S23 is quoted at 9 kWh/m³ [8, p. 40; 9, p. 11] and 10.2 kWh/m³ [1, p. 10]. A Taiwanese benchmark is quoted at 9.55 kWh/m³ [1, p. 10]. We read none of the originals. Their boundaries are **OPEN**, so the gap to our 3.6–3.9 kWh/m³ is unexplained.
- **A lower case exists.** A design for 90 m³/h of demineralised water by UF, single RO and EDI gives 0.94 kWh/m³, of which EDI takes 0.33 [10, p. 11]. It has no second pass or polishing loop.

### Heat

The plant warms its feed from 16 °C to 24 °C [1, p. B24]. All values are *Calculated* from water at 4.18 kJ/(kg K) (ASSUMED constant).

- **Preheater, 16 °C to 21 °C:** 8.5 kWh/m³ UPW, taken from the condenser water of the fab. It is waste heat.
- **Hot-water exchanger, 21 °C to 24 °C:** 5.1 kWh/m³ from the feed side and 6.8 kWh/m³ from the heating side. The hot-water flow is itself a heat balance [1, p. B10], and temperatures are rounded to 1 K. Use the range.
- **This heat is as large as the electricity.** Its source and the yearly average are **OPEN**. In warm climates it can fall to zero.

## Chemicals

The plant names its chemicals but gives no doses. Biocide and antiscalant are fed at intervals, and bisulfite follows the measured chlorine [1, pp. B3 and B11].

| Chemical, as 100% | g/m³ UPW (*Calculated*) | Basis |
| --- | ---: | --- |
| Sodium hydroxide before the second pass | 5–14 | From the rise in conductivity; see below |
| Antiscalant | 8.8 | ASSUMED 6 mg/L of RO feed. One brackish-water RO plant used this dose [11, p. 3] |
| Sodium bisulfite | 3.2 | ASSUMED 0.5 mg/L chlorine and three times the stoichiometric dose, which removed all chlorine in tests [11, p. 6] |
| Hydrogen chloride, mixed bed | 1.1 | ASSUMED; see below |
| Sodium hydroxide, mixed bed | 1.9 | ASSUMED; see below |
| Biocide, cleaning acid and alkali | **OPEN** | |
| Acid for pH control before the first pass | None | The plant shows no such dosing [1, Figure 1, p. B5] |

- **Caustic.** Dosing raises conductivity from 8.2 to 29.9 µS/cm [1, p. B25]. If all of the rise is free NaOH (molar conductivity 248 S cm²/mol), the dose is 3.5 g/m³ of second-pass feed. If the NaOH turns dissolved CO₂ into bicarbonate (95 S cm²/mol), it is 9.2 g/m³. These are two simple readings, not strict limits. The ion conductivities are rounded textbook values at 25 °C, ASSUMED.
- **Mixed bed.** Resin volume is ASSUMED at 20 m³/h per m³ of bed, or 9.7 m³ in service. Each bed is ASSUMED to be regenerated every 90 days with 40 kg HCl, 66 kg NaOH and 15 m³ of water per m³ of bed. The doses and rinse water are those of `demineralised-water-1`, decision D-005; its dilution water, about 2.4 m³ per m³ of bed, is left out. A 30-day cycle triples the values. EDI product carries very little salt, so the real cycle may be set by silica, boron or a maintenance plan.
- **Bisulfite ratio.** NaHSO₃ + Cl₂ + H₂O → NaHSO₄ + 2 HCl, or 1.47 g per g of chlorine.

## Effluents and wastes

| Stream | Amount per m³ UPW | Known composition |
| --- | ---: | --- |
| First-pass concentrate | 0.433 m³ | 1,435–1,481 µS/cm in the snapshot [1, p. B25] |
| Filter backwash | 0.042 m³ | Solids **OPEN** |
| Regeneration and cleaning effluent | 0.0014 m³ | Acid, alkali and removed ions; analysis **OPEN** |
| Salts leaving, mostly in the concentrate | about 0.66 kg | *Calculated*: 447 mg/L of main ions × 1.468 m³, with all rejected |
| Spent resin, membranes, filters, UV lamps | **OPEN** | Lifetimes not found |

**A check on salt.** Using conductivity as a stand-in for salt, the first-pass concentrate carries 4.5% more than the city water brings in (*Calculated*). Conductivity is not a conserved quantity, and the feed value was itself derived. Treat this as a rough check, not as closure.

The concentrate goes to the fab's acid waste neutralisation [1, Figure 1, p. B5]. An EPA study also lists UPW reject among the wastewaters of several US fabs [12, Table 6, printed p. 14].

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
| Filters, first RO, mixed-bed regeneration | `demineralised-water-1` (#470) | Reuse its structure. Its product cannot stand in for UPW |
| Hydrochloric acid, sodium hydroxide | `hydrogen-chloride-1`, `chlor-alkali-1` | Direct fit; convert to 33% and 50% solution |
| Sodium bisulfite | `sodium-bisulfite` | Registry entry |
| Ion-exchange resin | #1051 | Consumable; amount **OPEN** |
| Product | `water` | Proposed new grade `ultrapure`. This brief adds none |
| Concentrate | `wastewater` | A salt load. Do not book it as biological treatment by default |

**Modelling.** RO, EDI and UF can start as specified splits with the recoveries above. Boron, silica and organic carbon need their own rejection data. They are specification checks and do not matter to the mass balance. The candidate `water-ultrapure-semiconductor` in `lci/open/coverage/candidates.yaml` now carries an ASSUMED 5 kg CO₂-eq/m³. A sourced entry would replace it.

**Allocation.** UPW is the only product. All burdens go to it while the concentrate is waste.

## Open points

| Missing | Why it matters |
| --- | --- |
| Metered polishing loop: UF reject, circulation, UV and pump power | The whole loop is ASSUMED here |
| Boron, silica, carbon and oxygen by stage | Needed to show that the grade is reached |
| Doses of caustic, antiscalant, bisulfite and biocide | Only bounds or assumptions exist |
| Mixed-bed cycle, cleaning frequency and volumes | Set the regenerant and part of the effluent |
| Boundary of the 9–10 kWh/m³ fab factor | More than twice our total |
| Annual averages | The balance rests on one fifteen-minute snapshot |
| Supplier and quality standard of the plant's "industrial city water" | The raw-water grade is our choice until this is known |
| Raw-water carbon, chlorine, solids and silt density index: limits and data | Set filter duty, fouling and bisulfite |
| Particle limit at 0.05 µm and below at the delivery boundary; UF retention | Type E-1.3 stops at 0.05 µm; the tool-entry target cannot stand in |
| Lifetimes of resin, membranes and lamps | Consumables and solid waste |

**Next deliverable:** a block flow diagram with a stream table for water, salt, silica and boron. A person should first confirm the ASTM type and the raw-water grade.

<details>
<summary>Script for the calculated values</summary>

```python
# A. Plant snapshot, m3/h [1, Table 1, pp. B24-B27]
city, f1 = 81.4 + 78.2 + 74.6, 130.9 + 131.6
p1, r1 = 95.8 + 97.6, 35.1 + 34.0
f2, p2, r2 = 81 + 79.4 + 82.5, 70.8 + 68.6 + 71.1, 10.2 + 10.8 + 11.4
fe, pe, re = 72.8 + 70.1 + 70, 65.1 + 65.2 + 64.8, 7.7 + 4.9 + 5.2
ix, back = 66.3 + 63.4 + 64.8, 31.7
upw = ix - back
res = city - upw - r1
print("A", city, f1, p1, r1, f2, p2, r2, fe, pe, re, ix, upw)
print("  gaps", city + r2 - f1, p2 - fe, pe - ix, "overall", res, 100*res/city)
print("  recovery", p1/f1, p2/f2, pe/fe, upw/city, "tank", p1 + re + back - f2)
# B. Per m3 of UPW delivered; bw, uf, regen, cip are ASSUMED
def bal(bw=0.0278, uf=0.02, regen=0.0004, cip=0.001):
    m = 1/(1 - uf)                                  # make-up to the UPW tank
    ro, conc, ret = city/upw*m, r1/upw*m, m - 1
    feed = (ro + regen + cip)/(1 - bw)              # to the media filters
    fresh, wash = feed - ret, feed*bw
    out = 1 + conc + wash + regen + cip
    return dict(fresh=fresh, conc=conc, wash=wash, ret=ret, makeup=m, ro=ro, out=out, residual=fresh - out, pct=100*(fresh - out)/fresh, recovery=1/fresh)
b = bal(); m = b["makeup"]; print("B", b)
for k in (dict(bw=0.01), dict(bw=0.05), dict(uf=0.01), dict(uf=0.05), dict(cip=0.005)):
    print("  ", k, bal(**k)["fresh"])
# C. Electricity, kW, and heat
kw = dict(first=86 + 75, second=72 + 77 + 73, edi=33.9 + 27.6 + 26.3, transfer=35.7, metering=3*0.6)
tot = sum(kw.values()); print("C", kw, tot, {k: v/upw*m for k, v in kw.items()}, tot/upw, tot/upw*m)
print("  pump efficiency", (130.9*(13.1 - 4.7) + 131.6*(10.0 - 4.7))/36/161, (81*16.6 + 79.4*17.6 + 82.5*16.5)/36/222)
loop, uv = 1.3*600/0.70/3600, [1.3*x for x in (0.11, 0.28)]
print("  loop pump", loop, "UV", uv, "total", [tot/upw*m + loop + x for x in uv])
cp = 4.18*0.9975/3.6                                # kWh/(m3 K)
print("  heat kWh/m3", "preheat", city*cp*5/upw*m, "hot, water side", city*cp*3/upw*m, "hot, heating side", 78*cp*12/upw*m)
# D. Chemicals, g per m3 UPW
for n, lam in dict(as_NaOH=50.1 + 198, as_NaHCO3=50.1 + 44.5).items():
    dose = (29.9 - 8.2)/lam*40.0                    # g NaOH per m3 of second-pass feed
    print("D", n, dose, dose*f2/upw*m)
ro = b["ro"]; sbs = 104.06/70.90
print("  antiscalant", 6*ro, "NaHSO3 per Cl2", sbs, "dose", 0.5*3*sbs*ro)
bed = ix/20; vol = upw/m*24*90                      # m3 resin in service; m3 UPW per 90 d
print("  bed", bed, "HCl", bed*40e3/vol, "NaOH", bed*66e3/vol, "effluent m3", bed*15/vol)
# E. Raw water: meq/L, silica, concentrate at the snapshot's concentration factor
cat = 93/20.039 + 6.9/12.1525 + 10/22.990 + 1.8/39.098
an = 210/50.04 + 46/48.03 + 20/35.45 + 13/62.004 + 1/18.998
hco3, sio2, cf = 210*61.017/50.04, 3.2*60.083/28.085, city/r1
print("E", cat, an, 100*(cat - an)/(cat + an), hco3, sio2, "CF", cf, "Ca", 93*cf, "HCO3", hco3*cf, "SiO2", sio2*cf)
salts = 93 + 6.9 + 10 + 1.8 + 20 + 46 + 13 + hco3; print("  salts", salts, salts*ro, "silica factor", sio2*1000/0.3)
print("F patent recovery", 0.8*0.9/(1 - 0.8*0.1), "hours", 160*8760)
print("G particles above 12 nm if N ~ 1/d^3", 500*(50/12)**3)
```

</details>

## Source register

Read on 2026-12-28, in the parts named. Facts are restated in our own words; no table, figure or text is copied.

| No. | Source | Used | Reuse |
| --- | --- | --- | --- |
| 1 | Fitzsimons (2011), [A detailed study of desalination exergy models and their application to a semiconductor ultra-pure water plant](https://doras.dcu.ie/16388/), PhD thesis, Dublin City University | Printed pp. 10, 147, 232, B1–B27. Data of one unnamed plant | CC BY-NC-ND 3.0; facts only |
| 2 | [US 11,655,162 B2](https://patents.google.com/patent/US11655162B2/en), boron removal | Column 18, Example 1 | US patent text; facts only |
| 3 | PUB Singapore, [Best Practice Guide in Water Efficiency, Wafer Fabrication and Semiconductor Sector](https://www.pub.gov.sg/Documents/Water_Efficiency_Wafer_Fabrication_Semiconductor_v2.pdf), read in the web.archive.org copy | Printed pp. 6, 9, 10 (Table 1) | Government guide, no open licence found; facts only |
| 4 | Veolia, [STMicroelectronics case study, Singapore](https://campaign.veoliawatertechnologies.co.uk/en-gb/stmicroelectronics-upw-case-study-singapore) | Capacity and wafer size, as reported in #815; page not re-read | Producer claim, no open licence; scale evidence only |
| 5 | [US 8,480,906 B2](https://patents.google.com/patent/US8480906B2/en), pure water manufacturing | Column 14, ll. 34–59; column 15, Example 1 | US patent text; facts only |
| 6 | ASTM, [D5127-13 catalogue page](https://store.astm.org/d5127-13.html) | Scope and Table 1 as shown there; the paid document was not read. [2018 reapproval](https://store.astm.org/d5127-13r18.html) | Copyright ASTM; a few limits as facts only |
| 7 | [ITRS 2.0 (2015), Yield Enhancement](https://www.semiconductors.org/wp-content/uploads/2018/06/5_2015-ITRS-2.0-Yield-Enhancement.pdf) | Table YE3, printed pp. 7–8; PDF pp. 27, 43 and 46 | Published openly, no open licence found; facts only |
| 8 | [Sustainability 18 (2026) 2663](https://doi.org/10.3390/su18052663), life cycle inventory of power semiconductors | Page 40 of 45 | CC BY 4.0 |
| 9 | [Sustainable Chemistry 7 (2026) 8](https://doi.org/10.3390/suschem7010008), wet cleaning at imec | Page 11 | CC BY 4.0 |
| 10 | [Water 16 (2024) 401](https://doi.org/10.3390/w16030401), EDI for petrochemical wastewater reuse | Page 11. A design estimate, not a running plant | CC BY 4.0 |
| 11 | [Membranes 12 (2022) 170](https://doi.org/10.3390/membranes12020170), sulfites in RO plants | Pages 3 and 6. A review quoting other work | CC BY 4.0 |
| 12 | US EPA (2022), [Electrical and Electronic Components, Detailed Study Report](https://www.epa.gov/system/files/documents/2023-01/11197_EEC%20Study%20Report_508.pdf) | Table 6, printed p. 14 | US government report; facts only |
| 13 | [Directive (EU) 2020/2184](https://eur-lex.europa.eu/eli/dir/2020/2184/oj/eng), water for human consumption | Annex I, Parts B and C | EU legal text; limits as facts only |

**Library values.** Backwash share, regenerant doses and rinse volume come from `processes/demineralised-water-1/DESIGN.md`, decisions D-003 and D-005. They are concept assumptions there too. Atomic masses in the script are rounded standard values.

**Not read.** The full ASTM D5127, SEMI F63 and SEMI S23 are paid documents. [Ullmann, Ion Exchangers](https://doi.org/10.1002/14356007.a14_393.pub2) is a licensed pointer only; no value comes from it. A 2009 dissertation on the life cycle of a UPW plant (Supandy, University of Southern Queensland) could not be downloaded.
