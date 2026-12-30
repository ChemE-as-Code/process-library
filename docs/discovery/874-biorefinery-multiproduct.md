# Multiproduct biorefinery from exhausted olive pomace

**Status** Unreviewed discovery brief. Maturity not assessed. No process ID reserved.

**#874 · Retain P3.** Select the exhausted olive pomace (EOP) plant of
[Pérez-Almada et al. (2025)](https://doi.org/10.1021/acssuschemeng.4c07901)
([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). It follows one
residue through phenolic extraction, two lignin separations and sugar conversion
to a specified ethanol outlet. That joint production makes it a useful addition
to the library. Vinasse gas upgrading starts downstream of digestion and would
answer a different question about fuel choice.

The evidence is laboratory work scaled up in Aspen Plus. The integrated plant
is a simulation, not a measured plant. **OPEN** Industrial demonstration,
continuous operating data and buyer acceptance remain unverified. The paper's
energy variants share the same conversion train.

## Gate and reference product

Start at receipt of EOP after oil recovery. End at the antioxidant extract,
dried organosolv and enzymatic-hydrolysis lignins, molecular-sieve ethanol,
fermentation vent and residual streams leaving for treatment. Exclude olive
growing, oil recovery, downstream treatment and fuel use.

**ASSUMED** Use 1 kg of approximately 99% bioethanol at the sieve outlet as
the main reference product for transport-fuel blending. This follows the
paper's ethanol denominator. **OPEN** Confirm fuel specification, extract
solids and lignin grades before assigning sales. The article reports about
10% hydroxytyrosol in the extract.

The article's Environmental Assessment defines a joint functional unit of
1 kg ethanol, 0.49 kg extract and 0.98 kg lignin. **OPEN** These proportions
do not reproduce the process yields below. Do not use them to close streams.
**OPEN** Apply the [system model](../system-model.md) in a future entry.
Subdivide first, then test for a physical relationship. For remaining shared
burdens apply the price test (economic above a fivefold qualifying price
spread, mass otherwise). Verify whether residues have a market first.

## Material audit

The article specifies 100,000 t/year at 6.5% moisture and 7,620 h/year,
or *calculated* 100,000 × 0.935 / 7,620 = 12.27 dry t/h.
**ASSUMED** Pair the same moisture with the supplement's S13 operating feed
for the hourly audit. The divisor is *calculated* D = 12.62626 × 0.935 =
11.80555 dry t/h. **OPEN** Reconcile these capacities.

Flows are in kg/h from SI Table S7 unless noted. All equations are
*calculated*. Dividing by D gives kg per tonne dry EOP. **ASSUMED** Treat
S13 reagent flows as gross charges.

S16 process water on the ethanol basis is 788.49 × 246.38 = 194,268.17 kg/h
(16,455.66 kg/t). This matches the gross step charges within rounding.
Extraction (117,234.85) + organosolv water by difference (16,833.28) +
precipitation (43,848.95) + hydrolysis (16,346.05) = 194,263.13 kg/h.
Use S16 as the gross water charge. **OPEN** Does the lower S13 figure of
77,028.27 kg/h (6,524.75 kg/t) represent makeup after recycle?

- **Extraction at 85 °C.** S7 implies added water of
  (129,861.11 − 12,626.26) / D = 9,930.48, included in total water.
  The filter splits 129,861.11 / D into (117,197.09 + 12,664.02) / D.
  The liquid gives (112,515.15 + 4,681.94) / D as treatment water and
  extract stream. The article's extract yield, used below,
  exceeds S7 EXTRVES by (5,795.49 − 4,681.94) / D = 94.32.
- **Organosolv at 130 °C** uses 50% ethanol and 1% sulfuric acid.
  The added liquor is (47,855.94 − 12,664.02) / D. Filtration gives
  (37,556.80 liquid + 10,299.14 solids) / D. Evaporation concentrates
  the liquor from 37,556.80 to 21,348.67 kg/h. Precipitation adds
  43,848.95 kg/h water (about 3,714 kg/t dry EOP) and 15.88 kg/h acid.
  Filtration sends 64,311.99 kg/h filtrate (BOTPRLGN) to distillation
  and 901.52 kg/h wet cake to drying. Drying alone removes
  (901.52 − 495.83) / D.
- **Hydrolysis at 50 °C.** (10,299.14 + 16,346.05 water + 943.20 enzyme)
  / D ≈ (25,162.88 hydrolysate + 2,425.51 cake) / D. Drying removes
  (2,425.51 − 1,334.03) / D. Use S7 EHL throughout (article 1,334.02 kg/h).
- **Fermentation at 30 °C.** (25,162.88 + 252.53 protein + 252.53
  diammonium phosphate) / D ≈ (541.32 carbon dioxide + 25,126.61 broth) / D.
- **Distillation and dewatering.** S7 column bottoms give
  (70,067.13 + 213.22) / D = 5,953.16 stillage. The article routes both
  the evaporated and bottom fractions of lignin recovery to distillation.
  The *calculated* column-one feed is 25,126.61 broth + 64,311.99 BOTPRLGN
  + (37,556.80 − 21,348.67) evaporated liquor = 105,646.73 kg/h, within
  0.01 kg/h of the reported 105,646.72 kg/h.
  Column two gives 477.67 / D ≈ (264.46 + 213.22) / D. Sieves split
  264.46 / D into (246.38 ethanol + 18.08 water) / D.

**Calculated gate totals** in kg per dry tonne, before allocation:

- Inlet = (12,626.26 wet EOP + 194,268.17 water + 17,902.95 ethanol
  solvent + 471.57 sulfuric acid + 943.20 enzyme + 2 × 252.53 nutrients)
  / D = 19,204.28.
- Products = (5,795.49 extract + 495.83 organosolv lignin + 1,334.03
  hydrolysis lignin + 246.38 ethanol) / D = 490.91 + 42.00 + 113.00
  + 20.87 respectively.
- **ASSUMED** Count treatment water, stillage, vent and sieve water once
  as exits. Including products, outputs = (7,871.73 + 112,515.15 +
  70,280.35 + 541.32 + 18.08) / D = 16,198.02.
- Residual = 19,204.28 − 16,198.02 = **+3,006.26 kg/t** (about +35,490.6 kg/h).
  In kg/h, the difference comprises +35,101.92 of column-one distillate
  absent from column-two feed (35,579.59 − 477.67), +1,497.17 removed by
  the two lignin dryers, −1,113.55 because the article's extract yield
  exceeds EXTRVES, and +5.04 from water rounding.
  **OPEN** The fate of the 35,101.92 kg/h distillate remains unresolved.
  Gross ethanol output cannot establish net ethanol production.

## Energy for S1-BAU only

Use grid electricity and natural-gas steam. **ASSUMED** Read S13 current
mix and natural-gas utility quantities as one operating hour, heating as
delivered steam duty and cooling as heat removed. All intensities below
are *calculated* per dry tonne, without allocation.

- Grid power consumption = 15,984.58 / D = 1,354 kWh/t.
- Steam duty = 171,440.67 × 0.0036 / D = 52.28 GJ/t.
- **Boiler heat input** = 52.28 / 0.80 = **65.35 GJ/t** on a lower
  heating value basis (**ASSUMED** 80% fuel-to-steam efficiency).
  Per tonne of ethanol this is 65.35 / 0.02087 ≈ 3,131 GJ for the whole
  plant. Do not add the steam duty again.
- Cooling = 165,862.51 × 0.0036 / D = 50.58 GJ/t removed.
  **OPEN** Confirm boiler efficiency, steam conditions and cooling supply.
  S9's integrated heating row gives 2.93 × 10⁷ × 4.184 × 3,600 /
  10⁹ / D = 37.38 GJ/t, a discrepancy requiring reconciliation with S13.

## Library overlap

- [cellulosic-ethanol-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/cellulosic-ethanol-1)
  shares lignocellulose hydrolysis. EOP adds extraction ahead of pretreatment.
- [bioethanol-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/bioethanol-1)
  shares fermentation and ethanol finishing. EOP replaces corn dry grinding
  with solvent fractionation.
- [1066-lignin-recovery](1066-lignin-recovery.md) also isolates saleable
  lignin. EOP separates two fractions with different origins from kraft lignin.
- [1109-bio-sng](1109-bio-sng.md) also considers biomass conversion to fuel.
  EOP retains phenolics and lignin alongside liquid fuel, outside the wood
  gasification and methanation route.

## Source register

1. Deborah Pérez-Almada, Ángel Galán-Martín, María del Mar Contreras,
   Juan Miguel Romero-García and Eulogio Castro,
   [Uncovering the Techno-Economic and Environmental Implications of a Multiproduct Biorefinery from Exhausted Olive Pomace](https://pmc.ncbi.nlm.nih.gov/articles/PMC11866927/),
   *ACS Sustainable Chemistry & Engineering* 13 (2025), 2732–2745.
   © 2025 The Authors, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
   Process Description and Simulation and Fig. 1 for design and yields,
   Scenario Definition for S1-BAU, Environmental Assessment for the bundle.
   Summarised and renormalised here with independent calculations.
2. Same authors, [Supporting Information](https://doi.org/10.1021/acssuschemeng.4c07901.s001).
   Figshare lists [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/).
   Citation of individual process facts only. S7 (S15–16) for stream rates,
   S9 (S19) for heat integration, S13 (S22–23) for charges and utilities,
   S16 (S25) for process water. No database inventories or protected content reused.
