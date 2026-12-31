# Corrosion control by tall oil imidazoline

[Issue #931](https://github.com/ChemE-as-Code/process-library/issues/931) · [Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · Library priority **P3** · Discovery priority pending qualification · no process ID reserved · Calculation maturity **not assessed** · Review **not assessed**

Corrosion is damage in service. The [Ullmann electrochemical chapter](https://doi.org/10.1002/14356007.b01_08.pub3) provides context for materials selection. For a manufacturing boundary, screen products that a corrosion-control formulator can buy.

## Route screen

| Candidate | Demonstrated scale and commercial evidence | Decision |
| --- | --- | --- |
| Cyclise tall oil fatty acids (TOFA) with diethylenetriamine (DETA) | [CA2289408A1, Example 1](https://patentimages.storage.googleapis.com/38/1a/a4/c63d83038ef7f8/CA2289408A1.pdf#page=22) uses a 500 mL flask. [Ascent Chemicals](https://ascentchem.com/wp-content/uploads/2026/04/SierraCor-TOFA-DETA-61790-69-0-TOFA-DETA-technical-data-sheet.pdf) offers the corresponding product class. Commercial batch size and deployment of this recipe **OPEN**. | Select the unsalted concentrate. The preparation measures reaction water and the supplier specifies ring closure. |
| Derivatise the imidazoline with propionaldehyde and quaternise | [CA2289408A1, Example 1](https://patentimages.storage.googleapis.com/38/1a/a4/c63d83038ef7f8/CA2289408A1.pdf#page=22) takes 69.8 g of intermediate into the next reaction. Commercial scale **OPEN**. | Reject for this boundary. Further synthesis changes the active and requires a separate sale specification. |
| Aqueous HEDP from phosphorus trichloride and acetic acid | [Phosphonate scale inhibitors, #1657](1657-phosphonate-scale-inhibitors.md) documents a patent batch and a marketed solution. Route-specific annual capacity **OPEN**. | Reject as duplicate coverage. |

Application services stay with [marine coatings](1309-marine-coatings.md), [spray coating](1307-spray-coating.md), [powder coating](1306-powder-coating-process.md) and [steel surface coating](1246-steel-surface-coating.md).

## Sale target and battery limits

Use [Ascent’s SierraCor TOFA:DETA+ specification](https://ascentchem.com/wp-content/uploads/2026/04/SierraCor-TOFA-DETA-61790-69-0-TOFA-DETA-technical-data-sheet.pdf) as the target for a bulk oilfield corrosion-inhibitor ingredient. The nominal 1:1 grade is a transparent liquid with an amber colour, an amine value of 180–250 and a ring-closure reading of 2.2–2.6. Amine-value units and both test methods are **OPEN**. The ring reading cannot be inferred from water recovery.

Start with purchased TOFA, DETA and nitrogen. In [CA2289408A1, Example 1, p. 20](https://patentimages.storage.googleapis.com/38/1a/a4/c63d83038ef7f8/CA2289408A1.pdf#page=22), the authors add DETA to TOFA at 60 °C under nitrogen, collect water from amidation at 175 °C and hold at 225 °C for 2 h for ring formation. Infrared analysis still detects amide. Treat the product as a mixture.

**ASSUMED** finishing steps are to strip excess amine, condense overheads, cool the concentrate and release tested material at the bulk tank outlet. Feed manufacture, acid salting, solvent blending, transport and field dosing are outside the gate.

## Screening balance per tonne of bulk concentrate

The patent charges 175 g TOFA (0.62 mol) and 82 g DETA (0.80 mol). It reports 11 g water from amidation and 84% of theoretical water at cyclisation. The following **calculated** balance assumes the percentage applies to the second dehydration alone, with the same rounded theoretical water mass as the first.

- Water collected = 11 × (1 + 0.84) = 20.24 g.
- **ASSUMED** complete recovery of the nominal molar excess gives 82 × (0.80 − 0.62) / 0.80 = 18.45 g DETA overhead. No recycle credit is taken.
- **ASSUMED** no other mass loss gives 175 + 82 − 20.24 − 18.45 = 218.31 g concentrate. Multiply each gram quantity by 1,000 / 218.31 to obtain kg per tonne.

| Calculated stream | In (kg) | Out (kg) |
| --- | ---: | ---: |
| TOFA | 801.6 | |
| DETA | 375.6 | |
| Bulk concentrate | | 1,000.0 |
| Reaction water to condensate treatment | | 92.7 |
| Separated amine to recovery | | 84.5 |
| Total | 1,177.2 | 1,177.2 |

This is a conditional mass closure. The patent does not establish saleable yield after stripping. Nitrogen supply and vent flow, amine carryover into water, other light ends, cleaning wastewater, tank heels and off-spec waste are **OPEN** and excluded from the arithmetic.

## Recommendation

Keep **P3** and defer a process folder. Obtain a commercial batch record linking feed acid value and DETA purity to measured free amine, ring closure and released mass using the supplier’s methods. Confirm the water basis and measure the overhead split before assigning recovery or waste treatment. Source plant throughput, cycle time, stripping pressure, heat and cooling duties, nitrogen consumption and waste analyses before sizing equipment or publishing an inventory.
