# Methyl isobutyl ketone: one step from acetone and hydrogen

[Issue #1350](https://github.com/ChemE-as-Code/process-library/issues/1350) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) · priority P3

**Unreviewed discovery brief.** No process ID is reserved. Calculation maturity and review are not assessed.

**Recommendation: model the one-step route over a palladium-loaded acidic resin, and raise the priority to P2.** Acetone
and hydrogen react in a trickle bed, and four columns purify the methyl isobutyl ketone (MIBK). The route runs at
commercial scale. A pilot run on this catalyst type gives a full product analysis.

**One tonne of MIBK takes about 1,216 kg of acetone feed and 21 kg of hydrogen** (*calculated* from the pilot run). It
also gives about 31 kg of heavier ketones, mostly diisobutyl ketone (DIBK).

**The main gap is energy.** We found no metered steam or power figure for any MIBK plant.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated*
marks our arithmetic, and **OPEN** marks what we could not source.

## Product and feeds

**Functional unit: 1 t of solvent-grade MIBK (4-methyl-2-pentanone, CAS 108-10-1) in the product tank at the plant gate.**

| Item | Reference case | Basis |
| --- | --- | --- |
| MIBK purity | At least 99.5 wt%, dry basis | Monument Chemical sales specification [1] |
| Water | At most 0.05 wt% | [1] |
| Acidity as acetic acid | At most 0.005 wt% | [1] |
| Boiling range | 114 to 117 °C | [1] |
| Acetone feed | 99.7 wt% acetone, 0.3 wt% water | Product of `acetone-1`, **ASSUMED** there |
| Hydrogen feed | At least 99.9 mol% | Product of `hydrogen-1`, **ASSUMED** there |

The seller states that this grade meets ASTM D1153-12 [1]. We did not read the standard. The limits that the resin
catalyst sets on acetone and hydrogen impurities are **OPEN**.

## Routes

All acetone routes share the same net reaction: **2 C₃H₆O + H₂ → C₆H₁₂O + H₂O**. Acetone first forms diacetone alcohol,
which loses water to give mesityl oxide. Hydrogen then saturates its C=C bond.

| Route | Demonstrated scale | Decision |
| --- | --- | --- |
| **One step, palladium on acidic resin** | Used by most commercial one-step plants, including the Sasol process licensed by Uhde [2, col. 1]. Named one-step plant: Henan Ruibai, 48,000 t/a, started up around 1 December 2024 [3]. Its catalyst is **OPEN** | **Selected** |
| Three steps through diacetone alcohol and mesityl oxide | Described in 1987 as widely used commercially [4, p. 2]. Plant names and capacities **OPEN** | Rejected. Equilibrium holds acetone conversion to about 15% in the first step [4, p. 2]. It needs more equipment, and the liquid acid can contaminate the product [2, col. 1] |
| Two steps, with mesityl oxide made directly | Simulated examples only in [2, cols. 9–10]. Commercial scale **OPEN** | Rejected. Runs the condensation at 1 to 3 atm, but lacks plant data |
| One step in a catalytic distillation column | Batch column charged with 1 L of acetone [5, examples 2 and 6] | Rejected. 92.8% conversion after 48 h, but only 67.6% selectivity to MIBK |
| One step in the gas phase at 1 atm and 300 °C | Simulated plant of 30,000 t/a built on laboratory data [6, pp. 3–4] | Rejected. 69.4% selectivity to MIBK and large by-product streams |

**Other plant evidence.** Sasol announced a second plant of 30,000 t/a at Sasolburg in 2005, to reach almost 60,000 t/a
[7]. Whether it started up as planned is **OPEN**. The trade report on Ruibai also says that the LCY plant in Zhenjiang
closed for good in December 2022 over environmental problems [3]. Those problems should be understood before a waste
design is drawn up.

## Process and boundary

The sequence follows the Veba-Chemie pilot plant [8, cols. 4–5].

1. **React.** Acetone and hydrogen flow down together through 40 L of resin with 0.05% palladium, at 60 atm gauge. The
   bed is at 80 °C at the top and 135 °C at the outlet. Circulating hydrogen carries the heat away.
2. **Separate the gas.** Cool to 50–60 °C and return the hydrogen.
3. **Remove light hydrocarbons.** Methylpentane leaves as an azeotrope with acetone.
4. **Recover acetone.** The second column returns it to the reactor. The bottoms split into an organic and a water layer.
5. **Dry.** The third column removes dissolved water and 2-propanol.
6. **Finish.** The fourth column takes MIBK overhead. DIBK and other heavy products leave at the bottom.

| Flow | Treatment in this brief |
| --- | --- |
| Purchased | Acetone, hydrogen, catalyst, steam, electricity, cooling water, nitrogen |
| Recycled inside | Unreacted acetone, excess hydrogen |
| Product | Solvent-grade MIBK |
| Co-product, reported separately | Heavy ketone cut: DIBK, 4,6-dimethyl-2-heptanone and higher boilers |
| By-products to fuel or treatment | Methylpentane and acetone heads, 2-propanol |
| Waste | Reaction water with dissolved MIBK, hydrogen purge, spent resin with palladium |
| Excluded | Making acetone and hydrogen, refining the heavy cut to saleable DIBK, waste treatment, packaging, solvent use |

**Heavy ketones get their own output line and no credit here.** Ruibai plans to sell its DIBK, so a later process folder
needs an allocation rule. Diacetone alcohol, mesityl oxide, 4-methyl-2-pentanol and isophorone are not products of this plant.

## Screening balance per tonne of MIBK

**Stoichiometric minimum** (*calculated*, with atomic masses C 12.011, H 1.008 and O 15.999):

- Acetone: 1,000 × 2 × 58.080 ÷ 100.161 = **1,159.7 kg**
- Hydrogen: 1,000 × 2.016 ÷ 100.161 = **20.1 kg**
- Water formed: 1,000 × 18.015 ÷ 100.161 = 179.9 kg

**Pilot case.** Example 1 of [8, col. 5] analyses the liquid leaving the reactor. We count the acetone units in every
product, taking the unnamed higher boilers as C₉H₁₈O (**ASSUMED**).

| Check | *Calculated* here | Stated in [8] |
| --- | ---: | ---: |
| Acetone conversion per pass | 34.1% | 34.4% |
| Selectivity to MIBK, on reacted acetone | 96.3% | 96.5% |
| Water in the liquid | 5.37 wt% | 5.6 wt% |

The analysis adds up to 100.8 wt%, so an error of about 1% is built in. We use the calculated water, because it closes the
elements.

**Gate case.** Three assumptions are added:

- Light hydrocarbons leave with acetone in the azeotrope of 44 wt% acetone [8, cols. 4–5].
- The water leaves with 2 wt% of dissolved MIBK. This is the solubility in [9], applied here as **ASSUMED**.
- All other acetone and hydrogen is recovered (**ASSUMED**). Real purges and leaks come on top and are **OPEN**.

| Stream | In, kg | Out, kg |
| --- | ---: | ---: |
| Acetone feed, with 3.6 kg of water | 1,216.1 | |
| Hydrogen | 21.4 | |
| **MIBK product**, taken as pure | | **1,000.0** |
| **Heavy ketone cut** | | **30.9** |
| Light heads: 4.4 methylpentanes, 3.4 acetone | | 7.8 |
| 2-Propanol | | 1.1 |
| Water: 190.2 formed, 3.6 from the feed | | 193.8 |
| MIBK dissolved in the water | | 3.9 |
| **Total** | **1,237.5** | **1,237.5** |

| Element | In, kg | Out, kg |
| --- | ---: | ---: |
| Carbon | 752.2 | 752.2 |
| Hydrogen | 148.1 | 148.1 |
| Oxygen | 337.2 | 337.2 |

The residual is zero because the reactions were balanced this way. It does not prove the plant data. The heavy cut holds
23.0 kg of DIBK, 5.7 of 4,6-dimethyl-2-heptanone, 1.8 of higher boilers and 0.5 of mesityl oxide and 4-methyl-2-pentanol.

**The recycle is large.** At 34.1% conversion about 2,330 kg of acetone returns to the reactor for each tonne of MIBK.

### Cross-check on the heavy ketones

| Source | DIBK, kg per t MIBK |
| --- | ---: |
| Pilot run on resin [8] | 23 |
| Henan Ruibai, notice of February 2024: 1,050 t with 48,000 t [10] | 22 |
| Henan Ruibai, notice of November 2023: 1,540 t with 48,000 t [11] | 32 |
| Palladium on niobic acid, 160 °C, after 500 h [4, Table 3] | 39 |
| Simulated gas-phase plant [6, Table 2] | 172 |

All five are *calculated* from the source's figures. The pilot run and the planned plant agree well, though the Ruibai
numbers are design capacities and not measured output.

### Sensitivity to selectivity

| Selectivity to MIBK | Acetone reacted, kg per t | Basis |
| --- | ---: | --- |
| 98.2% | 1,181 | Best resin at 130 °C with a plausible value [12, Table 1] |
| **96.3%** | **1,204** | **Pilot run [8]** |
| 90% | 1,289 | **ASSUMED** in the library's open estimate `methyl-isobutyl-ketone-acetone` |
| 82.9% | 1,399 | Comparison resin at 150 °C [12, Table 2] |

One result in [12] exceeds 100% selectivity, so its analyses carry an error of at least 2%. These runs used 25 mL of catalyst.

## Energy and utilities

**Steam, electricity and cooling water are OPEN.** The figures below only bound them.

| Item | Arithmetic | GJ per t MIBK |
| --- | --- | ---: |
| Heat released by the reaction | 118.8 kJ/mol, all organics and water liquid at 25 °C, from [13, 14] | 1.19 |
| Evaporating the acetone recycle once | 2,328 kg ÷ 58.080 × 29.1 kJ/mol [14] | 1.17 |
| Evaporating the MIBK product once | 1,000 kg ÷ 100.161 × 34.49 kJ/mol [13] | 0.34 |

- **Reaction heat:** formation enthalpies in kJ/mol are −249.4 for acetone and −331.8 for MIBK. The MIBK value is the gas
  value of −291.2 less 40.61 for vaporisation. For water we use −285.83 from the `chemicals` Python package.
- **Distillation needs at least about 1.5 GJ/t** without heat recovery between columns. Reflux, the two smaller columns and
  heat losses add to this. The library's open estimate **ASSUMES** 1.5 kWh/kg, or 5.4 GJ/t.
- **The reaction heat may not replace much steam.** It is released below about 135 °C. A second pilot reactor raised steam
  at 132 °C from it [8, example 3], so recovery is worth a design study.
- **Compression:** the pilot plant circulated 20 to 25 Nm³/h of hydrogen [8, col. 4], about ten times what it consumed
  (*calculated*, acetone at 0.79 kg/L **ASSUMED**). Power depends on the pressure drop, which is **OPEN**.
- The gas-phase study [6] reports savings from heat integration but no duties in its text. It compresses gas from 1 atm, so
  its power demand would not apply here.

## Catalyst, waste and hazards

- **Catalyst life:** no loss of performance after 105 days. The patent expects 1.5 to 2 years from smaller tests [8, col. 5].
  Commercial life, palladium loss and spent resin quantity are **OPEN**.
- **Reaction water** is the largest waste, at about 0.2 t per tonne. The pilot plant discarded it [8, col. 5]. Its real
  organic load is **OPEN**. Stripping it would recover the dissolved MIBK.
- **Fire:** MIBK has a flash point of 64 °F (18 °C) and a lower explosive limit of 1.2% [9]. Hydrogen at 60 atm adds a
  high-pressure gas hazard.
- **Peroxides:** heated MIBK can form explosive peroxides in air [15, section 2]. Keep columns and tanks under nitrogen.
- **Exposure:** the US limits are 100 ppm (OSHA) and 50 ppm (NIOSH), as working-day averages [9].

## Overlap with the library

| Entry | Relation |
| --- | --- |
| `acetone-1` | Supplies the reference acetone |
| `acetone-ipa-1` | Alternative acetone at 99.6 wt%, with hydrogen as co-product. A joint site could be a later variant |
| `hydrogen-1` | Supplies the reference hydrogen |
| `isophorone-1` | Same acetone chemistry with a base catalyst and three acetone units. It recycles its mesityl oxide. No shared product |
| `phosphoric-acid-purified-1` | **User.** Its make-up of 71.8 kg/h of MIBK has no linked supply |
| [Ketones, #1058](1058-ketones.md) | Covers 3-pentanone and leaves MIBK to this issue |
| [Phenol extraction, #2038](2038-phenol-water-extraction.md) | User of MIBK as extractant |
| [Rubber chemicals, #1527](1527-rubber-chemicals.md) | User. MIBK is a reactant for an antidegradant |
| [Hafnium, #792](792-hafnium.md), [tantalum, #795](795-tantalum-concentrate-refining.md) | Users of MIBK as extractant |
| `methyl-isobutyl-ketone-acetone` in `lci/open/` | Open estimate with **ASSUMED** yield and energy. A process folder would replace it |

The open estimate takes about 7% more acetone than the pilot run. It burns the difference as fuel, whereas the pilot data
show mostly DIBK. This brief does not change it.

## Before opening a folder

**We recommend P2.** The route is proven, the feeds exist in the library, and several entries use the product. The pilot
analysis is good enough for a concept balance. Energy would have to be calculated and not taken from a plant.

| Needed | Why |
| --- | --- |
| Steam, power and cooling water of one operating plant | Checks the calculated duties |
| Phase equilibrium for acetone, water, MIBK, 2-propanol, methylpentane and DIBK | Sizes the four columns and the decanter |
| Conversion, selectivity and catalyst life at full scale | The pilot data come from a 1976 patent with a 1967 priority date |
| Hydrogen purge rate and gas composition | Closes the hydrogen balance |
| Organic load of the reaction water | Needed for waste treatment. The approved Ruibai impact report would be the best lead |
| Quality and price of the heavy ketone cut | Decides between co-product, fuel and waste |

## Source register

All were read in part, at the places cited. Numbers are restated in our own form.

1. Monument Chemical, [MIBK sales specification](https://monumentchemical.com/uploads/files/Sales%20Spec/mibk-sales-spec.pdf),
   revision 3, 1 November 2015.
2. [US 9,120,734 B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9120734), two-step production of MIBK.
   Column 1 reviews the older routes.
3. Chemwin, [report on the start-up at Henan Ruibai](https://en.888chem.com/news/2/22935.html). Trade news in machine
   translation, a secondary source.
4. Sumitomo Chemical, [EP 0 227 868 A1](https://data.epo.org/publication-server/rest/v1.2/patents/EP0227868NWA1/document.pdf),
   8 July 1987.
5. Catalytic Distillation Technologies,
   [EP 1 087 922 B1](https://data.epo.org/publication-server/rest/v1.2/patents/EP1087922NWB1/document.pdf), 14 May 2003.
6. Al-Rabiah, Alkathiri and Bagabas, *Processes* 10 (2022) 1992, [DOI](https://doi.org/10.3390/pr10101992), CC BY 4.0.
   Read as the [LAPSE copy](https://psecommunity.org/wp-content/plugins/wpor/includes/file/2302/LAPSE-2023.4694-1v1.pdf).
7. Sasol, [press release on a second MIBK plant](https://www.sasol.com/sasol-plans-second-methyl-isobutylketone-mibk-plant-meet-growing-global-demand),
   13 November 2005.
8. Veba-Chemie, [US 3,953,517](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/3953517), process and
   catalyst for MIBK, 27 April 1976. Main source of the balance.
9. NIOSH Pocket Guide, [Hexone (MIBK)](https://www.cdc.gov/niosh/npg/npgd0326.html).
10. Henan Ruibai, [first public notice, 1 February 2024](https://en.ruibaigroup.com/news_detail/10.html).
11. Henan Ruibai, [first public notice, 20 November 2023](https://en.ruibaigroup.com/news_detail/1726501818049441792.html).
12. [US 6,977,314 B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6977314), metal-doped sulfonated
    resins, columns 8–10.
13. NIST Chemistry WebBook, SRD 69, [MIBK](https://webbook.nist.gov/cgi/cbook.cgi?ID=C108101&Units=SI&Mask=5).
14. NIST Chemistry WebBook, SRD 69, [acetone](https://webbook.nist.gov/cgi/cbook.cgi?ID=C67641&Units=SI&Mask=6).
15. WHO, [Environmental Health Criteria 117, MIBK](https://www.inchem.org/documents/ehc/ehc/ehc117.htm), 1990.

**Not reached, so OPEN:** Google Patents refused our requests, so patents were read at the patent offices. The China
Chemical Reporter site, which lists Chinese MIBK capacities, did not resolve. The impact report for the Ruibai plant and
the Uhde technology profile cited in [2] were not found or not read.

**Encyclopedia records:** [Kirk-Othmer](https://doi.org/10.1002/0471238961), Methyl Isobutyl Ketone, and Ullmann,
[Acetone](https://doi.org/10.1002/14356007.a01_079.pub4) and [Ketones](https://doi.org/10.1002/14356007.a15_077.pub2).
Titles and the issue's scope notes only. No values were taken from them.
