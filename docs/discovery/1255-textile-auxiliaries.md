---
stage: design-brief/v1
issue: 1255
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: out-of-taxonomy
family_note: industrial formulation
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: absent
  target: present
---
# Textile auxiliaries from delivered ingredients

**Unreviewed discovery brief** for [#1255](https://github.com/ChemE-as-Code/process-library/issues/1255) under [#174](https://github.com/ChemE-as-Code/process-library/issues/174) and [#306](https://github.com/ChemE-as-Code/process-library/issues/306). Library priority P3. Discovery priority pending qualification. Calculation maturity not assessed. No process ID reserved.

## Which operation buys the preparation?

Classify a multipurpose blend by its intended job at dispatch. These are **ASSUMED** screening examples except for the dyeing evidence below. Ingredient leads require grade checks.

| Use | Function | Typical actives | Supply form | Library lead or gap |
| --- | --- | --- | --- | --- |
| Spinning | Reduce filament friction and static | Mineral oil, phosphate ester | Emulsifiable oil | `lube-base-oils-1` is a refinery base stock. Textile purity and wash-off performance OPEN |
| Pretreatment | Wet cloth and lift oils before bleaching | Fatty alcohol ethoxylate, EDTA | Liquid concentrate | `fatty-alcohol-ethoxylates-1` design brief and [EDTA brief](976-edta.md). Check cloud point and salt form |
| Dyeing | Keep particles suspended and limit deposits | Sodium polyacrylate or modified polyacrylate | Aqueous solution | `polyacrylic-acid-1` concentration mismatch below |
| Printing | Reduce colour locally in discharge printing | Sodium hydroxymethanesulfinate with thickener | Paste | [Reducing agents brief](1689-hydroxymethanesulfinates.md). Thickener grade OPEN |
| Finishing | Soften fabric by lubricating fibre surfaces | Amino-functional silicone, emulsifier | Aqueous emulsion | [Silicone fluid brief](1237-silicone-polymers.md) lacks the required functionalisation |

Keep the reducing salts and thiourea dioxide in [#1689](1689-hydroxymethanesulfinates.md), chemical bleaching agents in [#1287](https://github.com/ChemE-as-Code/process-library/issues/1287) and surfactant manufacture including ether sulfates in [#1252](https://github.com/ChemE-as-Code/process-library/issues/1252). This issue keeps preparations sold for textile operations, including blends using those ingredients.

## Reference product and gate

Witton offers Acriflow 041-S for textile processing with drum, container and tanker sales (W). Gamma Color documents dyeing use for a **modified** sodium polyacrylate (G). This supports the application class only. Dyeing performance of the unmodified grade and commercial deployment of the following dilution route are **OPEN**.

Take **one tonne net as sold** (issue basis), a clear liquid loaded into a bulk tanker (W). Use the typical 41 wt% solids (W) as the active target. **ASSUMED** binary solution with all solids counted as sodium polyacrylate and the balance water, consistent with the aqueous feed description (S). Thus 410 kg nominal active and 590 kg water (59 wt%) are *calculated*. Nonpolymer solids and actual active assay remain OPEN.

**ASSUMED batch sequence.** Receive pre-neutralised concentrate at nominal 45 wt% (S) and demineralised water. Check incoming solids and adjust the weighed charge for actual assay. Dose water then concentrate into a stirred vessel, blend at ambient temperature and pass through a reusable guard screen. No melting or emulsification is needed for miscible liquids. Sample before filling. Check clarity, solids, pH and viscosity against W, verify net loading and release after lot review. Drain and rinse the vessel, screen and transfer line to wastewater collection. Ingredient synthesis, tanker transport, effluent treatment and mill dosing, dyeing and washing are outside.

Use `demineralised-water-1` for both water streams (ASSUMED quality). Concentrate is a gap. S gives a molecular mass of 4500 g/mol within W's 3000–6000 Da range, but averaging method and pH compatibility need confirmation. The library's `polyacrylic-acid-1` reports 37.20 wt% polymer repeats and even its broader solids estimate of 39.61 wt% falls below dispatch strength (L). Dilution cannot bridge that gap.

## Batch accounting

**ASSUMED** one tonne released per batch, one ambient rinse per batch using 50 kg water and 8 kg homogeneous product left across all wetted surfaces. Neglect evaporation, sample mass and separate screen waste. All other entries in kg are *calculated*. Gross blend is 1000 + 8 = 1008 kg. Concentrate charge is 1008 × 0.41 / 0.45 = 918.4 kg.

| Stream | Total | Polymer | Water |
| --- | ---: | ---: | ---: |
| In, concentrate | 918.4 | 413.28 | 505.12 |
| In, dilution | 89.6 | 0 | 89.6 |
| In, rinse | 50 | 0 | 50 |
| Out, released | 1000 | 410 | 590 |
| Out, washings | 58 | 3.28 | 54.72 |
| In minus out | 0 | 0 | 0 |

*Calculated* closure error = (1058 − 1058) / 1058 = 0%. Segregate the first wash for treatability testing. The polymer load above is dry mass. COD, residual monomer, sodium load, biodegradability and removal efficiency are OPEN.

**ASSUMED** feeds, rinse and target at 20 °C, negligible heat of dilution and no thermal conditioning. *Calculated* temperature rise = 20 − 20 = 0 K. For each stream sensible heat is mass × specific heat × temperature rise, hence total external heating = 0 MJ per tonne. Mixing electricity is separate. **ASSUMED** mean electrical demand 2 kW for 0.5 h gives *calculated* 1 kWh per tonne. Pumping, agitator heat rise and cold-weather heating are OPEN.

## Exposure and purchasing checks

S reports possible skin, eye and respiratory irritation and irritating fumes on overheating. Screen splash exposure during connection and cleaning, mist during rinsing and slippery spills (ASSUMED). W reports no hazard classification for supply or transport. Obtain current site-specific safety sheets before handling. **OPEN** against the buyer's manufacturing restricted substances list are residual acrylic acid, any formaldehyde-releasing preservative and alkylphenol ethoxylates in processing aids. Request declarations and analytical limits. No presence or compliance is inferred from solids content.

## Evidence register

Accessed 2026-12-30. External documents are public supplier literature with no open redistribution licence assumed. Only factual observations and original calculations are used. Library design data are CC BY 4.0.

- **W** — [Witton Chemical, Acriflow 041-S](https://www.rainers.rs/images/pdf/Acriflow041S-TDS.pdf), p. 1, application list, property table, packaging, minimum order and hazard paragraphs. Commercial specification and dispatch.
- **S** — [Gelest, CXSO017 safety sheet](https://www.gelest.com/wp-content/uploads/CXSO017_SODIUM-polyACRYLATE-45-in-water_GHS-US_English-US.pdf), title and sections 3–5 and 9. Nominal aqueous composition, exposure symptoms, fire and physical properties. This is a feed analogue only.
- **G** — [Gamma Color, Gapon SN](https://www.gammacolorsrl.com/wp-content/uploads/2025/09/eng-ts-Gapon-SN.pdf), p. 1, chemical identity and product properties paragraphs. Dyeing application.
- **L** — [ChemE-as-Code, polyacrylic acid design](https://github.com/ChemE-as-Code/process-library/blob/main/processes/polyacrylic-acid-1/DESIGN.md), D-001 and D-002, grade and solids accounting.

## Tier 1 gaps and next step

OPEN are a producer-confirmed formulation and route, delivery assays, dye compatibility, release methods and limits, annual throughput, batch times, measured energy, retained mass, cleaning schedule and wash analysis.

**Next step** — Obtain one anonymised batch record from a textile dispersant supplier showing incoming solids, water addition, released mass and first-rinse mass. Use it to decide whether dilution is a distinct production step or already part of polymer manufacture.
