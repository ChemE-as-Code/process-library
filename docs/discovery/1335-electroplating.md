# Electroplating — rack zinc on steel parts

Discovery brief for [#1335](https://github.com/ChemE-as-Code/process-library/issues/1335), priority P3.
**Unreviewed. Maturity is not assessed. No process ID is reserved.**

## Service and route choice

The customer pays for **1 m² of accepted plated surface** on formed mild steel brackets,
counting all coated faces and edges. The reference finish is 8 µm of zinc followed by
clear trivalent chromium passivation. Professional Plating lists this thickness grade and
finish option [A]. The bracket, their pairing and a uniform thickness equal to the grade
are **ASSUMED**. A local minimum specification alone cannot establish average metal use.

| Rack route | Evidence and selection |
| --- | --- |
| Acid zinc chloride, selected | Professional Plating advertises commercial rack service with this bath and a clear trivalent finish [A]. Accepted area per shift and actual production of the reference bracket are **OPEN**. |
| Alkaline cyanide-free zinc | MAR offers rack chemistry with an option to dissolve zinc in a separate tank [B]. This changes the replenishment boundary. Named installation and demonstrated throughput **OPEN**. |

The acid route has the closer documented service match. [#1089](1089-metal-surface-finishing.md)
covers anodised aluminium profiles and [#1246](1246-steel-surface-coating.md) covers
hot-dip and organic coil coatings. Continuous strip is excluded here.
[#1334](https://github.com/ChemE-as-Code/process-library/issues/1334) covers electroless
deposition. Here the steel carries cathodic current.

## Shop boundary

The following configuration is **ASSUMED** using the operation families in [E].
Receive customer-owned uncoated parts, rack, alkaline clean and electroclean, rinse,
pickle in hydrochloric acid, rinse and plate under direct current in filtered aqueous
zinc chloride with potassium chloride and soluble zinc anodes. Drain over the tank,
return recovered liquor, rinse countercurrently, passivate, rinse, dry, inspect and
return accepted parts. Part fabrication and use lie outside the service.

- Buy zinc anodes, zinc chloride makeup, potassium chloride, bath additives, cleaner,
  caustic soda, hydrochloric acid, passivant, filter media, water, electricity and heat.
  Steel enters in custody with no purchase charged to the shop.
- Send spent pickle and exhausted concentrates to separate waste treatment. Collect
  filter solids and tank sludge for disposal. Send unrecovered drag-out in rinse water
  to external metals pretreatment. Any sludge produced there belongs downstream.
- Include extraction and mist capture. Track captured liquid to treatment and residual
  acid mist, bath aerosol, hydrogen and water vapour to air. Rates are **OPEN**.
  No saleable co-product or recovery credit is assumed.

## Calculated screening balance per service unit

Assume a steady bath inventory and no rejects. Bulk zinc density is 7.134 g/cm³ [C].
The calculated film volume is 1 m² × 8 µm = 8 cm³, giving **57.072 g Zn** before
passivation. Zinc loss during conversion and airborne zinc are **ASSUMED** negligible.

For Zn²⁺ + 2 e⁻ → Zn, use 65.38 g/mol [C] and Faraday constant 96,485 C/mol
(rounded [D]). Cathode efficiency **95%** and cell voltage **4 V** are **ASSUMED**
scenario inputs. Calculated charge is
`2 × 96,485 × 57.072 / (65.38 × 0.95) / 3,600 = 49.254 Ah`.
**Calculated DC energy is 0.197 kWh**, from charge times voltage, not metered.
Rectifier losses, cleaning, heating, drying, pumps and ventilation remain **OPEN**.

| Stream | g elemental Zn | Basis |
| --- | ---: | --- |
| Anode dissolved in bath | 60.076 | Rounded calculation, 57.072 / 0.95 at **ASSUMED** 100% anodic efficiency |
| Zinc chloride makeup | 0.496 | Calculated by difference to hold inventory constant |
| Accepted deposit | 57.072 | Calculated above |
| Net drag-out to rinse treatment | 3.000 | **ASSUMED** after returns |
| Tank sludge and filter solids | 0.500 | **ASSUMED** zinc content |

Calculated residual = 60.076 + 0.496 − 57.072 − 3.000 − 0.500 = **0.000 g Zn**.
Closure fixes the salt demand by construction. If measured losses fall below the
anode surplus, investigate bath accumulation or reduce dissolution before specifying makeup.

## Library interfaces

Checked against `processes/`, `lci/mappings.yaml` and `lci/open/`.
The acid and caustic mappings point directly to process datasets.

| Interface | Process and mapping | Open coverage and remaining gap |
| --- | --- | --- |
| Zinc | No primary zinc process found. Keys `zinc`, `zinc-chloride` | Open `zinc` and `zinc-chloride-from-zinc-and-hydrogen-chloride`. Anode fabrication missing. |
| Pickle | `hydrogen-chloride-1`, `hydrochloric-acid` | Dataset counts HCl via solution content. Pickle dilution and renewal **OPEN**. |
| Caustic | `chlor-alkali-1`, `sodium-hydroxide` | Dataset supplies NaOH on an active basis. Cleaner formulation **OPEN**. |
| Rinses | `utility-wwtp`, keys `wastewater` and `wastewater-treatment` | Generic open `wastewater-treatment` cannot establish metal removal or sludge fate. |
| Steel | `iron-steel-1`, `steel-cold-rolled-coil` | Open coil activity excludes bracket fabrication. Keep substrate outside service accounting. |

Before entry, obtain a line record linking accepted area, rack loading, thickness
distribution and rework to ampere-hours, voltage and AC meters. Reconcile anode
weighings and salt purchases with bath assays, inventory changes, retained liquid
per rack, rinse flows, effluent analyses and sludge assays. Confirm passivant
consumption, heat duties, exhaust measurements and waste destinations.

## Source register

Use only factual observations and independently calculated quantities. No permission
to redistribute supplier material, reference tables or chapter content is assumed.

- **A** — [Professional Plating, Rack Zinc](https://www.proplating.com/services/coating-plating/rack-zinc/),
  indexed excerpts of Rack Zinc Plating Processes and Rack Line Standards. Full page
  retrieval **OPEN**. Supplier claims only, no production audit.
- **B** — [MAR, alkaline zinc](https://www.martechholdings.com/zinc-alk100.html),
  indexed rack operating data and zinc concentration discussion. Chemistry option only.
- **C** — [Royal Society of Chemistry, Zinc](https://periodic-table.rsc.org/element/30/zinc),
  Fact box, density and relative atomic mass. Bulk properties only.
- **D** — [NIST CODATA, Faraday constant](https://physics.nist.gov/cgi-bin/cuu/Value?f=),
  numerical value in coulombs per mole.
- **E** — [Issue #1335](https://github.com/ChemE-as-Code/process-library/issues/1335),
  scope notes pointing to Ullmann’s [Electrochemical and Chemical Deposition](https://doi.org/10.1002/14356007.a09_125)
  §§5–6 and 8 and [Thin Films](https://doi.org/10.1002/14356007.a26_681.pub2)
  §1.7.2. Chapter access **OPEN**. Kirk-Othmer’s *Electroplating* is a title lead only,
  edition and chapter DOI **OPEN**. No encyclopedia design values used.
