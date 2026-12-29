# Organic vapor recovery by membranes from polypropylene purge gas

[Candidate #1081](https://github.com/ChemE-as-Code/process-library/issues/1081) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) · P2 ·
**Unreviewed. Calculation maturity is not assessed.**

Select polypropylene (PP) resin degassing because the nitrogen sweep carries a
recoverable propylene load and both components have a destination on site.
Jacobs et al. [A, p. 8] report three operating PP recovery units at publication.
A named site, its throughput and independent deployment verification remain **OPEN**.
Use their performance example as a design basis only.

## Service and battery limits

Count **1 t of recovered liquid C3** delivered to the propylene/propane splitter.
The screening grade is *calculated* at 97.8 wt% propylene on a hydrocarbon basis
from the equal component recoveries below. Dissolved gases and splitter acceptance
are OPEN. No polymer-grade credit is taken.

Use 6,000 lb/h of wet bin gas [A, p. 9, Table IV] at **ASSUMED** 298 K and
1.1 bar absolute. The balance below gives the inlet assay. Follow [A, pp. 8–9,
Fig. 7] with nitrogen return as in [B, p. 12].

1. Mix fresh vent and first permeate at compressor suction. Compress to about
   200 psia, dry over molecular sieve and refrigerate to about −25 °C.
2. Separate liquid, recover cold from both phases and pump liquid to the splitter.
   Feed rewarmed overhead to the first membrane. Its C3-rich permeate recirculates
   for another pass through the condenser.
3. Polish the nitrogen-rich residue in a second membrane. Return final high-pressure
   residue to the bin after pressure control. Use second permeate for dryer
   regeneration and route wet exhaust to flare.

Include refrigeration, aftercooling and liquid pumping. No vacuum pump is assumed.
Import electricity, cooling water, modules and sieve replacements. Exclude the
bin, polymerization, splitter and flare combustion.

**Alternatives.** Condensation alone leaves volatile C3 in the nitrogen at the
separator conditions [A, p. 8]. Lowering temperature further increases refrigeration
lift. The membrane recycles enriched vapor so the condenser sees a higher organic
partial pressure. Alternatively, pressure swing adsorption after condensation
can return desorbed hydrocarbons to compression and deliver nitrogen from the beds
[C, description of PSA system 57]. For this wet feed, compare cyclic working
capacity after drying and recompression of blowdown against membrane recycle
power. No matched energy ranking is available.

## Membrane evidence

At ambient temperature with 28% propylene in nitrogen, a PU–PVDF composite
gave 34.4 GPU propylene permeance and propylene/nitrogen selectivity 29.2
[D, p. 371, abstract]. These are mixed-gas measurements. Test pressures are
OPEN in the abstract. Neither module identity nor performance at the leaner
separator outlet is established. Baker's illustrative 10% hydrocarbon in nitrogen
case [B, p. 9] uses 10 bar feed and 1 bar permeate (*calculated* ratio 10).
For this screen **ASSUME** both stages operate at 14 bar absolute (rounded
compressor discharge, negligible losses) against 1.1 bar absolute, giving
*calculated* ratio 12.7. No stage cut or area is inferred from overall recovery.

## External component balance

Inlet volume percentages and overall 91% hydrocarbon and 50% nitrogen
recoveries come from [A, Table IV]. **ASSUME** ideal gas, rounded molar masses
in the table, 0.453592 kg/lb, equal C3 recoveries, gas-free liquid, pure nitrogen
return and all remaining material in the wet flare header over a dryer cycle.
The pure return approximates the reported 99 vol% nitrogen. All flows are
*calculated* in kmol/h. For each species multiply its mole fraction by
6,000 × 0.453592 divided by the mole-fraction weighted mean molar mass.
Subtract liquid and return from inlet before rounding.

| Species | Feed vol% | kg/kmol | Inlet | Liquid | Return | Wet flare |
|---|---:|---:|---:|---:|---:|---:|
| Propylene | 14.0 | 42 | 12.821 | 11.667 | 0 | 1.154 |
| Propane | 0.3 | 44 | 0.275 | 0.250 | 0 | 0.025 |
| Nitrogen | 84.4 | 28 | 77.293 | 0 | 38.646 | 38.646 |
| Hydrogen | 1.0 | 2 | 0.916 | 0 | 0 | 0.916 |
| Water | 0.3 | 18 | 0.275 | 0 | 0 | 0.275 |

*Calculated* by summing component mass flows, liquid is 501 kg/h and returned
nitrogen is 1,082 kg/h. Table IV also gives 1,000 and 2,000 lb/h respectively
(*calculated* 454 and 907 kg/h). Keep the percentage basis pending reconciliation.
Residual C3 is *calculated* as 501 × 0.09/0.91 = 49.5 kg/h or about 2.9 mol%
of wet exhaust. At the reported purity, *calculated* return impurities could
total 38.646 × (1/0.99 − 1) = 0.390 kmol/h. Their identity, actual vent split
and any water knockout are OPEN. This is upstream of destruction. Applicable
air limit and compliance are OPEN pending jurisdiction, permit, flare performance
and measured releases.

## Electrical screen

All inputs here beyond the preceding basis are **ASSUMED**. Use ideal isothermal
compression with equivalent electrical efficiency 0.70, gas constant 8.314
kJ/(kmol K) and suction recycle equal to 25% of fresh molar flow for a load
scenario. This recycle is independent of the external balance.

- Compressor power *calculated* as
  1.25 × 91.58 × 8.314 × 298 × ln(14/1.1)/(3600 × 0.70) = **286 kW**.
- For aftercooled gas at 25 °C, neglect dryer mass removal and cold recovery.
  Use mean heat capacity 32 kJ/(kmol K), latent heat 400 kJ/kg and refrigeration
  COP 2. Electrical demand *calculated* as
  (1.25 × 91.58 × 32 × 50 + 501 × 400)/(3600 × 2) = **53 kW**.

Together these give *calculated* (286 + 53)/0.501 ≈ **677 kWh/t** before
auxiliaries. The vendor reports 630 kW including refrigeration [A, Table IV].
Actual recycle, compression path, dryer regeneration and refrigeration performance
need reconciliation before sizing.

## Integration and hazards

In committed `processes/polypropylene-1/DESIGN.md`, D-007 sends a liquid
propane purge to a splitter. D-008 sends the combined steamer and dryer vent
to oxidation with 35 kg water vapor, 20 kg nitrogen and 2.8 kg C3 per tonne
PP. This is a potential source only after bulk water removal and recharacterization.
At those rounded loads the dry C3 fraction is *calculated* as
(2.8/42)/(2.8/42 + 20/28) = 8.5 mol% assuming all propylene. Retain the
existing oxidizer disposition until a replacement balance is available.

- **#858 gasoline blending** would supply a different, air-bearing terminal vapor.
  Keep recovered C3 out of the gasoline pool without blend qualification.
- **#1034 hydrogen PSA** has no assumed connection. Dilute hydrogen follows
  the purge here and earns no hydrogen product credit.
- **#1646 on-site nitrogen** supplies bin makeup after confirming return purity,
  oxygen and pressure. Credit only displaced makeup.

NOAA [E, Physical Properties] lists propylene's flammable range in air as
2–11.1 vol%. Neither the inert feed nor the mixed flare gas can be classified
from that binary range alone. Air entering suction during shutdown or loss
of blanketing can create a flammable mixture. Maintain positive inert pressure,
monitor oxygen and verify purge completion before admitting hydrocarbons
[F, inerting guidance]. Mixture-specific oxygen trips and relief routing need
site hazard review.

## Source register

Accessed 2026-12-29 in relevant parts. A, B and D are copyrighted publications
with no open republication licence assumed. C is a public patent disclosure.
Use isolated technical facts only from A–D under the repository facts policy.
Balance inputs are published engineering facts from A and explicit assumptions.
E is a federal reference with attributed third-party data, used for facts only.
F is UK Crown guidance under Open Government Licence v3.0 except where indicated.

- A. Jacobs, Gottschlich and Buehner, [DeWitt polyolefin recovery paper](https://www.mtrinc.com/wp-content/uploads/2018/08/dewitt.pdf), pp. 8–9.
- B. Baker, [Vapor/gas separation](https://www.mtrinc.com/wp-content/uploads/2018/09/MT01-Fane-Memb-for-VaporGas_Sep-2006-Book-Ch.pdf), pp. 9 and 12.
- C. [US 6576043 B2](https://patents.google.com/patent/US6576043B2/en), description of streams 59 and 3.
- D. [PU–PVDF thin film composites](https://www.sciencedirect.com/science/article/abs/pii/S037673880800584X), Journal of Membrane Science 323, [indexed abstract](https://hero.epa.gov/reference/4433965/) only.
- E. [NOAA CAMEO propylene](https://cameochemicals.noaa.gov/chemical/4355), explosive limits.
- F. [HSE inerting](https://www.hse.gov.uk/comah/sragtech/techmeasinerting.htm), air ingress and monitoring.

Not read for evidence here: Ullmann's *Membranes: Separation of Organic Vapors
from Gas Streams*, the full PU–PVDF paper, Baker and Jacobs' earlier degassing
article, EU Decision 2022/2427 and operator records.

## Open points and recommended next step

Obtain a simultaneous plant survey covering bin inlet and outlet, separator
phases, both membrane sides, dryer exhaust and metered drives across a regeneration
cycle. Close C3 and nitrogen against the competing vendor totals first. Then test
mixed-gas permeance, fouling and module life on the measured overhead before
choosing membrane area or comparing bids with PSA.
