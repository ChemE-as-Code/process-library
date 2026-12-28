# Beer brewing

[Issue #739](https://github.com/ChemE-as-Code/process-library/issues/739) is an
unreviewed discovery brief under [#306](https://github.com/ChemE-as-Code/process-library/issues/306)
and [#174](https://github.com/ChemE-as-Code/process-library/issues/174).
No process ID is reserved. Maturity is unassessed.

## Product and industrial basis

Start with purchased barley malt, brewing water, hops, yeast, air and finishing
aids. End with filtered, stabilised bulk pale lager at the bright beer tank,
ready for transfer to a filler. Malting is upstream because the brewhouse
receives germinated and kilned grain. Packaging is an optional extension
with its own filling losses, container washing and heat demand.

The EU brewery survey [1, §§4.2.1–4.2.3] places this tank between beer
processing and filling. Select all-malt infusion at working gravity to avoid
a separate dilution balance. Table 4.3 documents industrial infusion in
Germany at roughly 0.8 million hL on the reporting basis (675,500 kWh
divided by 0.84 kWh/hL). This establishes scale for wort production.
The exact lager recipe and tank schedule remain **ASSUMED**. No second
route is sized here.

## Dedicated train

Operating modes are **ASSUMED** for the sequence in [1, §§4.2.1–4.2.2].

| Operation | Mode and stream accounting |
| --- | --- |
| Milling | Run the mill continuously while charging each batch of grist. |
| Mashing | Heat a batch of grist and water by infusion to form soluble extract. |
| Lautering | Drain and sparge each batch, weighing wet spent grain after discharge. |
| Wort boiling | Boil each batch with hops and meter vapour leaving the kettle. |
| Whirlpool | Settle each batch and separate hot trub. |
| Cooling | Pass wort continuously through the exchanger during transfer and recover hot water for the next mash or cleaning. |
| Fermentation | Aerate and pitch each batch with bottom-fermenting yeast. Split cropped slurry between repitch and surplus. |
| Maturation | Hold each batch cold and account for settled solids and dissolved CO₂. |
| Filtration and stabilisation | Run continuously during tank transfer and collect spent media and retained beer separately. |

Proposed [ADR 0035](../adr/0035-batch-processes-on-a-dedicated-train.md)
would apply to a dedicated lager train. Include parallel cellar tanks,
turnaround and cleaning between batches in annual throughput. Exclude
shared campaigns across brands.

## Screening mass balance

The **ASSUMED** functional unit is **1 hL of finished bulk pale lager**
at 4% alcohol by mass from wort of original gravity 12 °P (12% extract
by mass). Both specifications are design targets pending a brewery assay.
Use **ASSUMED** beer density of 1 kg/L to obtain 100 kg per hL. All amounts below are kg per functional unit.

Use the midpoints of the generation ranges in [2, §3] as **ASSUMED** wet
discharges, with grain moisture **ASSUMED** at 75% within [3, §1.2].
For this **ASSUMED** screening model, treat fermentable extract as glucose. The ideal reaction
C₆H₁₂O₆ → 2 C₂H₅OH + 2 CO₂ gives 4 × 44/46 = 3.83 kg
CO₂ for 4 kg ethanol using rounded formula masses. Count all gas as
leaving and neglect alcohol entrainment. Repitched yeast circulates internally.

1. Cold wort required = 100 beer + 3.83 gas + 2.25 surplus yeast slurry
   = **106.08**. Its **12.73** extract includes 7.83 converted to ethanol
   and gas, leaving 4.90 for residual extract, growth and other products.
2. Wet grain of 17.00 carries 4.25 dry solids and 12.75 water. Approximate
   dry malt as extract plus grain solids, **16.98**, ignoring hydrolysis
   mass gain. Carry the entire 0.30 wet trub as a water-equivalent loss
   pending an assay.
3. Net brewing water after evaporation = 106.08 − 12.73 + 12.75 + 0.30
   = **106.40**. Gross mash and sparge water must also replace kettle
   evaporation, **OPEN**. Add the same evaporation to both sides.

The reduced balance residual (inputs minus outputs) is
**16.98 + 106.40 − (100 + 17.00 + 0.30 + 2.25 + 3.83) = 0.00 kg/hL**.
This zero residual follows from solving for water and dry malt.
For example, increasing grain moisture by one percentage point shifts
0.17 kg/hL from calculated dry malt to water without changing closure. Independent verification needs
weighed malt and moisture, hops, trub solids, air uptake, fresh pitch,
dissolved gas, filter aids, cake and liquid losses. These and cleaning
streams are omitted from the calculation. Extract is internal to the wort.

## Utilities and decisions

Wort preparation alone used **36.6 MJ heat and 0.84 kWh electricity per
hL** in the infusion example [1, §4.4.1.1, Table 4.3]. Meter mash and
kettle heat separately from recovered wort heat. Cold-side electricity
for fermentation cooling, maturation, pumping and filtration and total
bulk heat and electricity per hL remain **OPEN**. Subtracting wort demand
from site consumption would assign packaging and shared services to the cellar.
For comparison, meter refrigeration electricity during fermentation and
maturation against bright tank volume over the same production cycle.
Track cleaning and cooling make-up separately from ingredient water
before comparing site intake with [1, §4.3.2, Figure 4.13].

- **CO₂ decision** — compare venting with capture for carbonation after
  measuring batch gas availability, purification losses and compressor duty.
  Deduct retained gas before estimating recoverable flow.
- **Spent grain route OPEN** — confirm a wet feed outlet or assess digestion
  against `biogas-1` with brewery-specific solids and yield data.
- **Effluent route OPEN** — segregate strong beer losses from cleaning
  rinses. Measure flow and organic load across cleaning peaks [1, §4.3.4]
  before checking `anaerobic-wastewater-pretreatment-1` for brewery
  effluent and `utility-wwtp` for subsequent treatment.
- No `coverage.yaml` entry covers brewing. `bioethanol-1` offers a yeast
  fermentation comparison but distils its product. `demineralised-water-1`
  is a possible utility supply pending a brewing liquor mineral specification.

## Source register

1. Giner Santonja et al., European Commission, [Food, Drink and Milk
   Industries BREF](https://aida.ineris.fr/sites/default/files/documents-bref/JRC118627_FDM_Bref_2019_published.pdf#page=335),
   EUR 29978 EN, © European Union 2019, doi:10.2760/243911. Chapter 4,
   sections and table cited above. The PDF legal notice permits free reuse
   under [Decision 2011/833/EU](https://eur-lex.europa.eu/eli/dec/2011/833/oj)
   with attribution and preservation of meaning, excluding third-party rights.
   Table 4.3 credits the Commission (2006). Scale inferred here.
2. [Sustainability in the Brewing Industry](https://doi.org/10.3390/su182211486),
   Sustainability 18 (2026), 11486, §3 opening paragraphs. CC BY 4.0.
   Midpoints calculated here.
3. [A Review of Chemical and Physical Analysis, Processing, and Repurposing
   of Brewers’ Spent Grain](https://www.mdpi.com/2673-8783/5/3/42),
   §1.2, moisture range. CC BY 4.0.
4. [Ullmann, Beer](https://doi.org/10.1002/14356007.a03_421.pub2),
   §§3.2–3.3 and 3.6. Discovery pointer only. No encyclopedia or licensed
   inventory values used.
