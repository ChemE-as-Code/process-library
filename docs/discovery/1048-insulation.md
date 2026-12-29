# Insulation — unfaced stone-wool board

[Issue #1048](https://github.com/ChemE-as-Code/process-library/issues/1048) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
**Proposed, unreviewed · P3**

## Product and evidence of scale

Use **1 t of packaged, cured board at the factory gate**, measured net of
packaging. The commercial benchmark is ROCKWOOL RW3 at 100 mm thickness,
nominal density 60 kg/m³ and declared thermal conductivity 0.034 W/(m·K) [S].
At nominal dimensions each square metre weighs 60 × 0.100 = 6 kg, so
1,000 / 6 = **166.7 m²** before installation losses.

Select coke-fired cupola melting and rotary fibre formation. ROCKWOOL reports
potential capacity above 200,000 t/year at Bridgend, Wales, following expansion,
and describes the operating equipment on Line 3 [B]. This establishes industrial
scale for the route. Actual output, the share allocated to slabs and manufacture
of this particular grade on that line remain **OPEN**.

Limit the case to thermal insulation. Electrical insulators require separate
material and service specifications. Reject EPS/XPS and PU because polymer
foaming uses different feeds and equipment (see [foamed plastics](1006-foamed-plastics.md)
and [foams](1007-foams.md)), and aerogel because gel formation and drying
would require a separate process.

## Factory boundary

Receive mineral rock (basalt as the screening feed [E]), coke, combustion air,
natural gas, aqueous resin binder, oil, water, electricity and wrapping material.
Melt the charge in the cupola, fiberise the melt on spinners, spray binder and
oil, collect and compress the web, then set the binder in a gas-heated curing
oven [B, E]. Cool, cut to size and wrap for dispatch. Include off-cut recovery,
cupola gas treatment and oven exhaust oxidation. Track stack gases, water
discharges, captured dust and unrecovered solids at the gate.

Exclude quarrying, upstream supply of fuels, binder and packaging, distribution,
installation, use and end-of-life treatment.

## Screening balance per tonne

Use a dry board-material balance. **ASSUMED** trial splits below test recycle
accounting only. The commercial recipe, measured yields and recycle equipment
are **OPEN**. Fuel, air, carrier water and wrapping are outside this subtotal.

- Set retained binder solids to 3% and oil to 0.5% for the calculation.
  With full retention, fresh binder solids = 0.03 × 1,000 = 30 kg and oil =
  5 kg. Mineral in saleable board = 1,000 − 30 − 5 = 965 kg.
- Allow 20 kg of unfiberised mineral (shot) per tonne, returning 15 kg
  to the melt and purging 5 kg. With other mineral losses set to zero,
  gross charge = 965 + 20 = 985 kg and fresh rock = 985 − 15 = 970 kg.
- Return 40 kg of shredded cured trim directly to web formation.
  Gross cut feed = 965 + 30 + 5 + 40 = 1,040 kg. Cutting yields
  1,000 kg of board and 40 kg of trim, including 1.2 kg of already cured
  binder. Its contribution to bonding remains **OPEN**.
- External residual = (970 + 30 + 5) − (1,000 + 5) = **0 kg** by construction.
  Check rock loss on ignition, coke ash transfer, dust, binder volatilisation
  and moisture before using this as a plant balance.

**Melt fuel.** EPA reports about 5–6 mass units of mineral per unit of coke [E].
Applying that range to gross charge gives 985 / 6 to 985 / 5 =
**164–197 kg coke/t board**. This excludes oven and afterburner gas.
Site fuel analyses and metered gas per tonne are **OPEN**.

For an emissions screen, EPA gives 0.8 kg NOₓ per tonne of total feed charged
for an uncontrolled cupola (rating E) [E]. Including coke in the charge gives
0.8 × (0.985 + 0.164 to 0.197) ≈ **0.92–0.95 kg NOₓ/t board** before
controls. Bridgend stack performance requires site measurements.

## Source register

- [S] [ROCKWOOL UK, RW Slabs technical datasheet](https://p-cdn.rockwool.com/siteassets/rw-uk/downloads/datasheets/rw-slabs.pdf),
  p. 3, acoustic and thermal performance, and p. 5, dimensions.
  Manufacturer copyright, specification facts only.
- [B] [IHA-2A-ROC, final feasibility report, February 2023](https://assets.publishing.service.gov.uk/media/6480879d103ca60013039b1e/iha-2a-roc-final-report.pdf),
  pp. 8 and 23 for capacity, §3.3.2.1, pp. 34–35 for existing equipment.
  Public project report, facts only, no rights assumed over third-party material.
- [E] [US EPA, AP-42 §11.18, Mineral Wool Manufacturing](https://www.epa.gov/sites/default/files/2020-10/documents/c11s18.pdf),
  pp. 11.18-1 and 11.18-3 for feeds, fuel ratio and operations,
  p. 11.18-8, Table 11.18-5, uncontrolled cupola for NOₓ.
  US federal work, public domain in the US. Individual facts used only.
