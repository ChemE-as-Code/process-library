# Desiccants — narrow-pore granular silica gel

**Unreviewed P3 discovery brief.** Maturity is unassessed. No process ID is reserved.
[Candidate #1323](https://github.com/ChemE-as-Code/process-library/issues/1323) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306)

## Product and route choice

Select bulk white, irregular, non-indicating silica gel granules for water vapour adsorption.
Antistat's commercial grade [A] specifies at most **2 wt% moisture** by the 145 °C test
and **more than 27 wt% equilibrium water uptake at 25 °C and 50% relative humidity**.
Use the moisture limit as the ASSUMED shipped condition. The uptake test describes
service performance and adds no water to the factory balance.

The library's `activated-alumina-1` starts with Bayer hydroxide and flash dehydration.
[Zeolites #759](759-synthetic-zeolites.md) targets crystalline detergent zeolite A.
[Calcium chloride #741](741-calcium-chloride.md) concentrates brine to make a soluble salt.
Silica gel adds a distinct porous adsorbent route while sharing the
[water glass feed #1158](1158-sodium-silicate.md) with
[precipitated silica #1236](1236-synthetic-amorphous-silica.md). There the solid separates
as particles in a slurry for filtration. Here the sol sets throughout its volume.
The resulting wet network must retain accessible pores through drying.

## Factory gate

Deliver **1,000 kg net** of screened granules before packing (ASSUMED functional unit).
Buy aqueous sodium silicate, aqueous sulfuric acid and wash water at the gate.
Mix the solutions to form a hydrosol and let it set in trays [B].
For screening, ASSUME aging, breaking the gel, washing with water, draining,
thermal drying and activation, cooling and screening with dust collection.
[B] uses excess acid and ammonia washing for an intermediate-density gel.
Only its initial solution strengths and sol-setting concept transfer here.
The neutral dose below is a stoichiometric reference. Actual pH control and
washing chemistry for the target pores remain **OPEN**.

Send sulfate liquor to external treatment and collected dust and rejected fines
to waste. No saleable co-product or salt credit is assumed. Count evaporated
water in dryer exhaust. Residual particulate emissions and utility generation
emissions are **OPEN**. Exclude unchanged carrier air, upstream manufacture,
waste treatment, packaging materials and filling, distribution, use and regeneration.

## Screening balance

All masses below are calculated in kg per functional unit unless marked ASSUMED.
Use oxide bookkeeping with silica conserved and
Na₂O + H₂SO₄ → Na₂SO₄ + H₂O. ASSUME rounded molar masses in reaction order
of 62, 98, 142 and 18 kg/kmol and 23 kg/kmol for Na.

ASSUME pure silica dry solids, 2% of dry solids rejected at product moisture,
complete salt removal, no dissolved silica loss and drained gel at 20 wt% solids.
These choices isolate the sensitivity to retained water. Wash demand is an
independent placeholder pending a sulfate wash curve.

| Stream | In (kg) | Out (kg) |
| --- | ---: | ---: |
| Silicate solution, 22.8% SiO₂ and 7.0% Na₂O by mass [B] | 4,385.96 | |
| Acid solution, 25.4% H₂SO₄ by mass [B] | 1,910.57 | |
| Wash water (ASSUMED) | 10,000.00 | |
| Saleable granules | | 1,000.00 |
| Fines including collected dust | | 20.41 |
| Wash and drain liquor | | 11,296.54 |
| Exhaust water vapour | | 3,979.59 |
| Total before rounding | 16,296.54 | 16,296.54 |

- **Silica**. Feed solids = 980 / 0.98 = 1,000 = 980 shipped + 20 rejected.
  Divide by 0.228 for solution mass S.
- **Sodium**. Reaction extent n = 0.070 S / 62 = 4.95190 kmol.
  Acid solution mass A = 98 n / 0.254. All 46 n = 227.79 kg Na
  leaves in 142 n = 703.17 kg dissolved sodium sulfate.
- **Water**. Drained gel holds 4,000 kg water. Subtract 20 kg shipped
  and 20 × 0.02 / 0.98 kg in fines for evaporation. Liquor water =
  0.702 S + 0.746 A + 10,000 + 18 n − 4,000 = 10,593.37 kg.

## Drying and qualification

For single-pass evaporation without heat recovery, ASSUME a latent heat of
2.257 MJ/kg for free water at 100 °C. The calculated latent-only lower bound
is **3,979.59 × 2.257 = 8.98 GJ** per functional unit. This excludes sensible
heat, extra desorption duty, activation and losses. No grade-specific plant
consumption was verified. The published total energy range discussed in [C]
groups several silica products and cannot specify this dryer or grade.

[A] establishes a marketed grade and [B] demonstrates gel chemistry.
**Deployment of this route for this grade remains unverified.** Before a process
entry, obtain a named plant and throughput, feed assays and acid excess,
setting and aging conditions, wash demand and discharge analysis, drained
solids, activation profile, size cuts and yield, measured dust and utility
balances, and matched batch tests for shipped moisture and uptake.

## Source register

- **[A]** [Antistat granular silica gel](https://www.antistat.co.uk/wp-content/uploads/2020/03/307-0077-Non-Indicating-Silica-Gel.pdf).
  Read the product description and typical properties on p. 1, moisture and equilibrium capacity rows.
- **[B]** [US3526603A](https://patents.google.com/patent/US3526603A/en).
  Read the description, Example I and claims for feed strengths, gel formation and pore modification.
- **[C]** Read the comparison and energy discussion in [#1236](1236-synthetic-amorphous-silica.md),
  which cites the European Commission LVIC-S BREF, Table 5.11, p. 275. Secondary reference only.
- **OPEN**. [Kirk-Othmer](https://doi.org/10.1002/0471238961), *Desiccants*, title lead only.
  Chapter edition, DOI and sections remain unchecked. [US3363979A](https://patents.google.com/patent/US3363979A/en)
  was inaccessible via the research tool and supplied no design data.
