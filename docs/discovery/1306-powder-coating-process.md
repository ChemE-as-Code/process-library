# Powder coating of steel appliance panels

**P3 · unreviewed · discovery only · no process ID reserved.**
[Candidate #1306](https://github.com/ChemE-as-Code/process-library/issues/1306) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

[Kirk-Othmer](https://doi.org/10.1002/0471238961), *Coating Processes, Powder*, is an unread title lead. Chapter DOI, edition and sections are OPEN. All engineering evidence below comes from open sources or explicit screening assumptions.

## Service and route

**ASSUMED contract basis.** Return a customer's flat mild-steel appliance panel with a thermosetting epoxy–polyester hybrid finish on the exposed face. The functional unit is **1 m² of accepted surface at 60 µm nominal cured thickness**. Require no film detachment in a cross-cut tape adhesion test on a witness panel. Test protocol and thickness tolerance are OPEN.

The [Powder Coating Institute, application paragraphs](https://www.powdercoating.org/page/whatispc) describes both routes. Select automatic electrostatic spray because the guns can target the exposed face of grounded sheet and control build by adjusting delivery and line speed. Fluidised-bed dipping melts powder on a preheated part. Immersion exposes the reverse face too and makes deposition depend on heat retained by the sheet.

[Nordson's case study, appliance parts and booth recovery discussion](https://www.nordson.com/en/divisions/industrial-coating-solutions/support/case-studies/hdlv-powder-coating-highest-quality-finish) documents commercial spraying with powder return. Deployment of this exact substrate, chemistry and film specification remains **OPEN**.

## Gate to gate

- Receive fabricated panels. Include alkaline cleaning, iron phosphate conversion, rinsing and drying. Purchase cleaner, conversion chemicals and water. Send spent baths, sludge and rinse water to external treatment. Drying releases water vapour.
- Ground and mask the panels, spray purchased finished powder with compressed air, and sieve cyclone recovery for internal reuse. Discard fines, sieve rejects and contaminated powder. Electricity runs pumps, drying equipment, conveyors, guns and extraction.
- Supply natural gas and combustion air to an indirectly fired cure oven. Heat the film to flow and cross-link, then cool, inspect and return the coated panel. Cure volatiles leave with ventilation air and flue gas leaves the burner stack. No saleable co-product is assumed.

Exclude panel fabrication and powder manufacture ([#1398](https://github.com/ChemE-as-Code/process-library/issues/1398)). Separate scopes cover [anodising](1089-metal-surface-finishing.md), [wall paint](1135-paints-coatings.md), [galvanising and coil coating](1246-steel-surface-coating.md) and [liquid or thermal spraying (#1307)](https://github.com/ChemE-as-Code/process-library/issues/1307).

## Screening balance per functional unit

Use 60% first-pass transfer from [Powder Coated Tough, flat parts and automatic equipment lists](https://www.powdercoatedtough.com/News/ID/209/How-to-Know-when-Reclaiming-Powder-is-Right-for-You), without profiling or manual adjustment. [Ditmer, recovery efficiency paragraph](https://www.ditmer.nl/EN/Powdercoating/technology/index.htm) gives 80–95% for cyclone recovery in multicolour operation. **ASSUMED** usable return is the low endpoint, 80% of overspray, with all captured material usable during a steady colour run. Assume unchanged transfer on recycle, negligible cure mass loss, no changeover purge or rejects of finished parts, and cured density 1,500 kg/m³.

Calculated powder flows at steady state follow.

- Film = 1 m² × 60 × 10⁻⁶ m × 1,500 kg/m³ = **90 g**.
- Gun throughput = 90 / 0.60 = 150 g. Overspray = 150 − 90 = 60 g.
- Internal return = 0.80 × 60 = 48 g. Fresh purchase = 150 − 48 = **102 g**.
- Waste = 102 − 90 = **12 g**, equal to 60 − 48 g unrecovered. Powder closure = 102 − 90 − 12 = 0 g. Actual volatile mass remains OPEN.

## Heating the steel

**ASSUMED** panel mass per functional unit is 8 kg, mean heat capacity 0.50 kJ/(kg·K), oven entry metal temperature 20 °C and target metal temperature 180 °C. Calculated sensible heat = 8 × 0.50 × (180 − 20) = **640 kJ**. Fuel demand is OPEN. Film and rack heating, cure reaction, holding time, burner efficiency and wall and exhaust losses need separate data. Pretreatment and drying energy are outside this calculation.

## Before opening a process folder

- Verify an operating line and obtain a grade sheet, cured density, metal temperature history, dwell time and customer acceptance procedure.
- Measure gun feed, usable reclaim after sieving, colour-change losses, reject rate and cure emissions per accepted area.
- Close pretreatment water, chemicals and waste balances. Meter compressed air, electricity and fuel at known loading and separate oven losses from useful heat.

**Recommendation.** Keep P3 until a commercial specification and measured line balances support qualification.
