# Microalgae to fuels

[Issue #822](https://github.com/ChemE-as-Code/process-library/issues/822) is an
unreviewed discovery brief under
[#174](https://github.com/ChemE-as-Code/process-library/issues/174).
No process ID is reserved. Maturity and review are not assessed.
Numbers in brackets refer to the source register.

## Result

- **Fuel from microalgae has been made at pilot and demonstration scale.** The
  best-documented plant, Sapphire Energy in New Mexico, reported 2,587 US gal
  (9.8 m³) of crude algal oil in total from 2012 to 2014 [1, p. 1].
- **No source read here documents commercial fuel production** from
  microalgae grown on light and CO₂.
- **The large numbers are modelled.** The US national-laboratory study
  describes 980 farm sites and 14.4 billion gasoline gallon equivalents (GGE)
  per year [9, pp. vi, 42]. None of these sites is an operating plant.
- **No reference case can be fixed yet.** Cultivation and harvesting have
  usable plant data. No plant read here publishes a closed balance from
  biomass to finished fuel.

**How to read the labels.** *Demonstrated* means that a plant or test report
states it as a result. *Modelled* means a design assumption or a model output.
**Calculated** marks arithmetic done here, **ASSUMED** an estimate, and
**OPEN** an unresolved point. "Not published" means not found in the sources
read, not that no record exists. Page numbers are those printed on the page;
"slide" means the PDF page of a presentation.

## Part 1. Demonstrated pilot and demonstration plants

### Plants and actual output

| Plant and operator | Location | Fuel product | Commissioning and status | Actual reported output |
| --- | --- | --- | --- | --- |
| **Integrated Algal Biorefinery** ("Green Crude Farm"), Sapphire Energy | Ponds near Columbus, New Mexico. Conversion about 95 miles away in Las Cruces [1, p. 1]. | "Green Crude", an intermediate that a refinery must still upgrade [2, slide 11] | First ponds in March 2012, first harvest on 18 June 2012, conversion unit on line in October 2012 [1, pp. 2–3]. Cultivation ended in November 2014 [1, cover]. The next phase was not built within the project: its capital need was above budget and more R&D was needed [2, slide 14]. | **524 t dry biomass and 2,587 US gal of Green Crude**, June 2012 to November 2014 [1, p. 1] |
| **Integrated Biorefinery**, Algenol | Fort Myers, Florida [4, slide 5]. The 2010 inventory still listed Freeport, Texas [6, slide 25]. | Ethanol released by modified cyanobacteria; crude oil from the spent biomass as a second product [4, slides 5, 10] | A 4,000-reactor block had run for more than 500 days by March 2015. A 2-acre module was close to completion [4, slide 10]. The later project [5] studied crude oil from whole biomass instead of ethanol, but only in laboratory liquefaction tests. Its largest module grew spirulina for a food colorant (see below the table). | **Total ethanol volume not published.** The slides give rates per area and capacities only [4, slides 5, 13]. |
| **Solazyme Integrated Biorefinery**, Solazyme | Peoria, Illinois. Moved from Riverside, Pennsylvania [7, p. 15]. | Algal oil, converted elsewhere to biodiesel and renewable diesel [7, pp. 6, 11] | First sucrose run completed in December 2012 [7, p. 15]. Nine campaigns on sucrose and one on cellulosic sugar [7, p. 6]. | **Volume not published.** Part of the sucrose-based oil was sold and made into biodiesel together with other oil [7, p. 6]. |
| **Kauai Algae Farm**, Global Algae Innovations | Kauai, Hawaii; 8 acres [10, slide 2] | Algal oil; jet fuel, diesel and gasoline in a verification test [11, pp. 27–28] | Operating as an R&D farm in 2023 [10, slide 2]. A larger pilot in California was at the design and funding stage in the 2026 report [11, pp. 2–3, 26]. | **Fuel volume not published.** The verification report describes samples. |
| **All-gas**, FCC Aqualia | Chiclana de la Frontera, Spain [13] | Biomethane from algae grown on wastewater. The original plan also had biodiesel [12]. | EU project from May 2011 to April 2016 [12]. The demonstration phase was inaugurated after that, and the gas was tested in cars [14]. Present status **OPEN**. | **Biomethane volume not published** on the project's CORDIS pages [12]. |
| **Yokohama demonstration plant**, euglena Co. | Tsurumi, Yokohama, Japan [15, p. 1] | Renewable jet fuel and diesel from *Euglena* oil **mixed with used cooking oil** [15, p. 2] | Completed on 31 October 2018, full operation planned for spring 2019 [15, p. 2]. A 2023 report said it would close by the end of January 2024 [16]. Closure **not confirmed**. | **Output and algal share not published.** Total fuel from this plant must not be counted as algal fuel. |

**Cultivation and co-product evidence only: Algenol's 24,000 L photobioreactor
module.** This module in Fort Myers, Florida is left out of the table because it
was not a fuel demonstration. It ran for over a year within the 2016–2020
project [5, pp. 2, 82]. It grew *Arthrospira platensis* (spirulina), not a fuel
strain, and the product was phycocyanin, a blue food colorant
[5, pp. 67–68, 71, 82, 105]. Biomass productivity averaged 18.0 g/m²/d over the
full campaigns, not annualised [5, p. 71]. The run shows that the reactor system
can be operated at that size. It gives no fuel volume and no fuel yield.

The liquefaction tests behind Algenol's crude oil figures used other biomass.
The 300 mL tests used *Cyanobacterium* AB1 that the partner Reliance Industries
(RIL) was producing at its own site in India [5, p. 92]. Spirulina residue left
after colorant extraction was also liquefied, at laboratory scale only
[5, pp. 93, 104]. The pages read do not say which reactor it came from.

The Solazyme process is a different kind of process. Its algae grow in the
dark on sugar in fermenters [7, p. 5]. It has no ponds and takes up no CO₂
from flue gas, so none of its data can fill gaps in a light-driven process.

### Planned capacity against actual output

The [2010 project inventory](https://www.energy.gov/sites/prod/files/piprod/documents/21-Jonathan_Male%281%29.pdf#page=25)
named in the issue lists awards at the design and permitting stage. It says
that its capacities are the performers' own estimates [6, slide 25].

| Plant | Planned or stated capacity | What was reported later |
| --- | --- | --- |
| Sapphire | 1 million gal per year of jet fuel and diesel [6, slide 25]. The 2013 fact sheet adds 100 bbl per day of crude oil from 300 acres [3]. | A 100-acre site was built [2, slide 6]. Total output was 2,587 gal of crude oil [1, p. 1]. |
| Algenol | More than 100,000 gal of ethanol per year [6, slide 25] | *Up to* 18,000 gal of ethanol and 3,000 gal of crude oil per year. These are stated scales, not output [4, slide 5]. |
| Solazyme | 300,000 gal of oil per year [6, slide 25] | Not published [7] |

**Calculated for Sapphire.** 2,587 gal over 30 months is about 1,030 gal per
year. The planned 100 bbl per day is 1.53 million gal per year. Actual output
was therefore about **0.07%** of the planned rate. The plan assumed 300 acres,
so this measures the gap to the plan, not the performance of the built site.

### Cultivation and harvest

| Quantity | Value | Basis and source |
| --- | ---: | --- |
| Pond productivity, Sapphire 2013 | 0.3–13.7 g/m²/d by month | Dry weight **with ash**, weeds included [1, p. 9, Table 1] |
| Pond productivity, Sapphire 2014 | 6.1–24.2 g/m²/d by month | Same basis. The source says the June and November values are inflated because ponds were emptied [1, p. 9, Table 1]. |
| Plain mean of the monthly values | 6.6 (2013) and 14.2 (2014) g/m²/d | **Calculated**, 12 and 11 months, not weighted by pond area. December 2014 had no cultivation. |
| Raceway productivity, Kauai | 23 g/m²/d | Average over 5 months at 0.2 acre and larger. It is not an annual mean [8, p. 7]. |
| Photobioreactor productivity, Algenol | 22.5 g/m²/d, or 25 when adjusted to a full year | About 6,000 L of *Cyanobacterium* AB1166, summer 2019 [5, p. 82] |
| *Cyanobacterium* AB1 in RIL's open ponds, India | No reliable result | Grazing protozoa took over the ponds repeatedly [5, p. 82] |
| *Cyanobacterium* AB1 in the small open ponds of Arizona State University (ASU/ATP3) | Growth data obtained; no value extracted here | Many of the runs suffered severe predation [5, p. 82] |
| Wastewater raceways, Mérida, Spain | 15–25 g/m²/d | 1 ha and 0.5 ha ponds, no added CO₂. The dry mass includes bacteria. **No fuel was made** [17, abstract and Results]. |
| Culture density in those raceways | 0.2–0.3 g/L algae and bacteria | [17, Results] |
| Solids after flotation, Sapphire | 4–7% | [1, p. 5] |
| Solids after the decanter, Sapphire | up to 20% | Depends on the strain [1, p. 5] |
| Solids after the membrane harvester, Global Algae | 15–21% | [8, p. 41] |
| Flotation capture, Sapphire | 29.3–98.1% | Lowest and highest harvests, 2013–2014 [1, p. 11] |
| Water returned to the ponds, Sapphire | more than 97% of the water sent to harvest | [1, p. 5] |
| CO₂ supplied, Sapphire | about 3.4 t per t dry biomass | **Calculated** from more than 1,760 t CO₂ and more than 520 t biomass [2, slide 7] |

Two operating facts matter for any design. Weed algae were present in 43% of
Sapphire's harvests in both years [1, p. 11]. The sources also differ on how
much 2014 improved on 2013: about 50% in the final report [1, p. 10] and about
double in the review slides [2, slide 8]. The averaging basis is **OPEN**.

### Conversion to fuel

There are two main routes, plus two that avoid an oil intermediate.

| Route | Demonstrated result | Scale |
| --- | --- | --- |
| **Lipid extraction and upgrading** | Hexane extraction gives a usable oil [8, p. 44]. The verification test refined algal oil to jet fuel, diesel and gasoline [11, p. 27]. Measured lipid yield per tonne: **OPEN**. | The extraction step of the test was done off site and not witnessed [11, p. 28]. Global Algae's newer low-energy process was shown at laboratory scale [8, p. 44]. |
| **Hydrothermal liquefaction (HTL) and upgrading** | 0.33 g crude oil per g ash-free biomass, from *Picochlorum celeri* at 350 °C and 20.3% solids [18, pp. 3–4] | Continuous **bench** unit |
| | 0.40–0.41 g/g for Algenol strain AB1, **measured** at 350 °C without catalyst [5, p. 92] | 300 mL **batch** tests at RIL |
| | 0.347 ± 0.007 g/g for AB1 and 0.351 ± 0.012 g/g for AB1166, **measured** at 300 °C [5, pp. 92–93] | 5–7 mL tests at a national laboratory (NREL). The authors were unsure that this scale is representative [5, p. 92]. |
| | 0.38 ± 0.02 g/g for AB1 and AB1166 together: the **authors' overall estimate** from the two rows above, not a direct measurement [5, pp. 93, 104] | None; a judgement across both scales and temperatures |
| | About 0.35 g/g for the spent biomass from ethanol production [4, slide 16] | Tests at a national laboratory; unit size not stated |
| **Heat and solvent treatment of wet algae** (Sapphire) | 36–50% oil on ash-free dry weight, by strain [19, slide 29] | Scale of these tests not stated. Do not apply them to the whole plant. |
| **Ethanol release** (Algenol) | Steam stripper raised ethanol from 0.38 to 4.9 vol% with 98% recovery [4, slide 15] | On-site unit |
| **Digestion to biomethane** (All-gas) | Methane yield **OPEN**: the figures found are in sources without open reuse terms | Demonstration |

**Upgrading.** In the *P. celeri* test, run in a 40 mL reactor, 22.7% of the hydrotreated oil boiled in the
jet range of 150–250 °C [18, p. 5]. Sapphire's crude oil was hydrotreated at pilot
scale at 370 °C and 1,800 psig, blended at 8.0% into middle distillate and 12.6%
into red diesel [20, p. 5]. The report states that the jet and diesel cuts met the
ASTM limits that refiners meet with petroleum feeds [20, p. 5]. These were
**blends**: most of the product came from petroleum.
Nitrogen is a known problem. The *P. celeri* crude oil held 7.1% nitrogen
[18, p. 5], and the model needs an extra nitrogen-removal step for jet fuel
[18, p. iv].

**Do not derive a plant yield from Sapphire's totals.** At a density of
0.99 kg/L (**ASSUMED**, equal to the *P. celeri* oil [18, p. 5]), 2,587 gal is
9.7 t. That is **1.9%** of the 524 t of biomass (**calculated**). Sapphire lists
limited conversion capacity as a problem [2, slide 8], so much of the biomass
was probably never converted. The converted tonnage is not published. The 1.9%
is therefore neither a process yield nor evidence against the test yields.

### Projections inside the plant reports

These figures appear next to measured results and are easily misread:

- **Algenol, 4,100 gal of crude oil per acre and year** [5, pp. 10–11]. This
  multiplies an annualised biomass rate for strain AB1166 by the authors' overall
  HTL estimate of 0.38 g/g [5, p. 137]. Check:
  26.8 g/m²/d [5, p. 52] with 0.38 g/g gives 15.0 t of oil per acre and year, which matches
  4,100 gal at 0.97 kg/L (**calculated**). That oil was not produced.
  AB1166 itself was only liquefied at the 5–7 mL scale, at about 35%
  [5, pp. 92–93]. With that measured yield the same calculation gives about
  3,800 gal (**calculated**).
- **Algenol, about 6,500 gal per acre and year** for the 4,000-reactor block,
  read from a bar chart of *maximum* production [4, slide 13]. It is a rate, not
  a volume, and the reading is approximate.
- **Global Algae, 3,300 and 4,200 GGE per acre and year** for the lipid and
  crude-oil routes [8, p. 5]. These are productivities in fuel units, not fuel
  delivered. Cost claims in the same report assume a 5,000-acre farm [8, p. 4].

## Part 2. Modelled biorefineries

**Everything in this part is a design assumption or a model output. None of it
is operating data.**

### Case A: fuel and protein, 2022 harmonization update

This is the [study named in the issue](https://www.energy.gov/cmei/fuels/articles/updated-algae-report-analyzes-national-scale-prospects-converting-microalgae-0),
published in February 2024 [9]. Its chain is: saline open ponds,
dewatering, seasonal wet storage, optional protein extraction, HTL,
hydrotreating, hydrocracking and distillation [9, pp. 5–8, 17–19].

| Design assumption or model output | Fuel only | Fuel and protein |
| --- | ---: | ---: |
| Farm size, acres of pond | 1,000–38,500, mean 3,940 [p. 7] | same |
| Biomass productivity, ash-free, mean of all sites | 26.2 g/m²/d [p. 42] | same |
| Pond density at harvest | 0.5 g/L [p. 7] | same |
| Solids sent to conversion | 20% [p. 7] | 10% [p. 7] |
| HTL crude oil, g per g ash-free feed | 0.39 [p. 22] | 0.41 of the *protein-extracted* solids [p. 22] |
| Hydrotreated oil, g per g dry crude oil | 0.83 [p. 22] | 0.88 [p. 22] |
| Fuel split: naphtha / jet / diesel, wt% | 23 / 60 / 17 [p. 22] | same |
| Fuel, all 980 sites, billion GGE per year | 14.4 [p. vi] | 7.7 [p. vi] |
| Protein concentrate, all sites, million US tons per year | none | 51 [p. vi] |
| Mean minimum fuel selling price, 2020 US$ per GGE | 8.69 [p. vi] | 3.72, with **no limit** on protein sales [p. vi] |

Page numbers in the table refer to [9]. The report is not consistent on
hydrotreated oil. Its appendix lists 0.79 for fuel only [9, p. 78] and 0.83 for
fuel and protein [9, p. 77], against 0.83 and 0.88 on p. 22. Which pair the
model used is **OPEN**.

**Calculated from these outputs.** The national totals and 152 million US tons
of biomass per year [9, p. vi] give about 95 GGE per ton for fuel only and 51 with
protein. The average fuel-only site would make about 14.7 million GGE per year.

Why the outputs are not evidence of operation:

- The 26.2 g/m²/d comes from a growth model. The report compares it with a
  *target* of 25 g/m²/d for 2030 [9, p. 5]. Sapphire's 2014 mean was about 14, on a
  basis that includes ash. The two are not like for like, and correcting for
  ash would widen the gap.
- The jet fraction of 60% rests partly on expert judgement for hydrocracking
  [9, p. 21]. The hydrotreating test gave about 22% [9, p. 21].
- Crude oil from protein-extracted algae had not been upgraded in any test. Its
  hydrogen use and oil yield are assumed [9, p. 21].
- Algal protein extract was not commercially available [9, p. 24]. The best-case
  price needs 51 million tons per year of sales. The projected whey protein
  concentrate market is 3.7 million, or about 7% of that [9, pp. vi, 53]. With
  that limit the mean price is $8.49 per GGE [9, p. vi].

### Case B: algae and wood, 2022 state of technology

This report combines a real bench test (Part 1) with a **modelled** plant [18].

| Design assumption or model output | Value | Source |
| --- | ---: | --- |
| Pond area | 5,000 acres | [18, p. 10] |
| Feed, ash-free, annual mean | 662 US tons per day | [18, p. 10] |
| Algae to wood ratio | 64 : 36 by mass | [18, p. 10] |
| Final fuel | 83 GGE per ton of *blended* feed, of which 25 is jet fuel | [18, p. iv] |
| Minimum fuel selling price | $5.42 per GGE | [18, p. iv] |

More than a third of the feed is forest residue, so the fuel yield is not an
algae yield. The liquefaction yield of 0.33 is measured for algae alone
[18, p. 4]. The model assumes the same yield for the blend, which had not been
tested [18, p. 13].

**Earlier case, not read.** The 2017 harmonization study assumed 5,000-acre
farms and longer-term performance [9, p. 2]. Its full text could not be
downloaded in this run, so no value from it is used.

## What does not count as commercial fuel production

**Modelled capacities, yields and economics are not evidence of commercial
fuel production.** A minimum selling price is the price a modelled plant would
need. It does not show that anyone built the plant, ran it or sold its fuel.

**Sale of an algal co-product does not establish commercial fuel production
either.** Algal food colour, protein or feed can be sold by a farm that makes
no fuel. Algenol's report makes the same distinction. It found the colorant
phycocyanin unsuitable as a fuel co-product because its market is far too small,
and concluded that algal fuel must pay for itself [5, p. 11].

Other claims that need care:

- **A purchase agreement is not output.** Sapphire had one with Tesoro
  [2, slide 10], but the plant's total remained 2,587 gal.
- **A sale is not commercial scale.** Solazyme sold part of its pilot oil for
  biodiesel [7, p. 6]. The volume is not published, the oil was mixed with
  other oil, and the feed was sugar.
- **A plan is not a sale.** Algenol's March 2015 slides expected ethanol sales
  in the second quarter of 2015 [4, slide 26]. No source read here confirms them.
- **A general statement is not a plant record.** One report says that
  conversion of algal *oil* to jet fuel "has been commercialized", citing test
  flights [18, p. 1]. It names no plant output. The same page calls conversion
  of whole algae very early in development.

To call a case commercial, a future entry should show a named plant, a fuel
that meets a specification, a volume over a stated period, and the share that
came from algae.

## Boundary for a future library entry

**No reference case can be fixed yet.** The demonstrated data do not support a
boundary from CO₂ to finished fuel.

| Section | Demonstrated evidence | Enough for a reference case? |
| --- | --- | --- |
| Open-pond cultivation | Three years of monthly results at Sapphire | Partly. Nutrients and power are missing. |
| Harvest and dewatering | Solids, capture range and polymer dose at Sapphire | Partly. Power and mean capture are missing. |
| Conversion to crude oil | Bench and batch yields; one plant total without its feed | **No** |
| Upgrading to fuel | Bench test on pure algal oil; pilot test on blends | **No** |
| Water, nutrient and carbon recycle | Water at Sapphire only | **No** |

**Evidence that would allow a reference case.** All of it should come from one
named plant over one stated period, ideally a full year:

1. Biomass fed to conversion and crude oil made, both with ash and water content.
2. Pond area in use, harvested biomass, and days of downtime.
3. CO₂, nitrogen, phosphorus, make-up water and polymer used.
4. Electricity and heat for mixing, harvest, dewatering and conversion.
5. Amount and composition of the aqueous phase, gas and solids from conversion.
6. Continuous upgrading of undiluted algal oil: hydrogen use, catalyst life,
   fuel yield and test results against the fuel specification.
7. Volume of fuel sold and its algal share.

**If a study is wanted before that,** it should be labelled as a modelled
concept. Case A in its fuel-only form is the clearer candidate, because it
does not depend on a protein market. Its status should stay "modelled, no
operating plant" in every summary. The person who opens that entry decides.

**Not assessed.** Safety, emissions, permits for modified organisms, life-cycle
results and cost were not assessed. The sources show high-pressure hydrogen,
hot pressurised water and extraction solvents in these routes. A hazard review
is **OPEN**.

## Open points

| Point | What would close it |
| --- | --- |
| Biomass actually converted by Sapphire | Conversion-unit records or the authors |
| Total ethanol made and sold by Algenol | A final report on award DE-EE0002867, not found here |
| Oil volume made by Solazyme at Peoria | Unredacted project data |
| Fuel volume in the Kauai verification test | The engineer's verification report |
| Biomethane output of All-gas after 2016 | The project's final report or plant data |
| Algal share and output at Yokohama, and its closure | A statement by euglena Co. |
| Present status of each site | A dated check with each operator |
| Values from the 2017 harmonization study | Full text, OSTI record 1468333 |

The plant list covers sources found in English and in open access. It is not a
complete world inventory.

## Source register

All sources were read on 28 December 2026. Facts are restated in our own
words. No table or figure is copied.

**Reuse terms by group.**

- **DOE:** DOE's [web policy](https://www.energy.gov/about-us/web-policies) puts
  government information on DOE sites in the public domain, but warns that
  items from companies and other organisations may be protected.
- **Contractor:** written by a company or laboratory under a DOE award and
  released to the public by DOE. No open licence is stated in the document.
  Used for facts only.
- **Restricted:** no open licence. Used for names, dates and status only, with no
  process or output values.

| No. | Source | Reuse terms |
| ---: | --- | --- |
| 1 | White, R., Tyler, M., *Sapphire Energy – Integrated Algal Biorefinery, Final Report*, Sapphire Energy, 2015. [doi:10.2172/1343302](https://doi.org/10.2172/1343302) | Contractor |
| 2 | *Sapphire Energy – Integrated Algal Biorefinery*, DOE project peer review slides, Sapphire Energy, 24 March 2015. [PDF](https://www.energy.gov/sites/prod/files/2015/04/f22/demonstration_market_transformation_moreno_3321.pdf) | Contractor. Slides carry the company's "confidential" footer, but DOE publishes them. |
| 3 | *Sapphire Energy, Inc. Demonstration-Scale Project*, fact sheet DOE/EE-0841, US DOE, January 2013. [PDF](https://www1.eere.energy.gov/bioenergy/pdfs/ibr_arra_sapphire.pdf) | DOE |
| 4 | Legere, E., *Algenol* integrated biorefinery, DOE project peer review slides, Algenol, 24 March 2015. [PDF](https://www.energy.gov/sites/prod/files/2015/05/f22/demonstration_market_transformation_legere_3323_0.pdf) | Contractor |
| 5 | Chance, R., Roessler, P., *Production of Biocrude in an Advanced Photobioreactor-Based Biorefinery, Final Report*, Algenol Biotech, 2020. [OSTI 1615765](https://www.osti.gov/biblio/1615765) | Contractor |
| 6 | Male, J. L., *Algae Biofuels Technology*, slides, US DOE Office of Biomass Program, 27 May 2010. [PDF](https://www.energy.gov/sites/prod/files/piprod/documents/21-Jonathan_Male%281%29.pdf#page=25) | DOE |
| 7 | Brinkmann, D., *Solazyme Integrated Biorefinery: Diesel Fuels from Heterotrophic Algae, Final Report*, Solazyme, 2014. [doi:10.2172/1166003](https://doi.org/10.2172/1166003) | Contractor |
| 8 | Hazlebeck, D. A., *Development of Algal Biomass Yield Improvements in an Integrated Process, Final Report*, Global Algae Innovations, 2021. [doi:10.2172/1756583](https://doi.org/10.2172/1756583) | Contractor |
| 9 | Davis, R., Hawkins, T. R., and others, *Economic, Greenhouse Gas, and Resource Assessment for Fuel and Protein Production from Microalgae: 2022 Algae Harmonization Update*, NREL/TP-5100-87099, ANL/ESIA-23/7, PNNL-35604, 2024. [doi:10.2172/2318964](https://doi.org/10.2172/2318964) | Contractor (national laboratories) |
| 10 | Hazlebeck, D., *Production of Algae Biofuel with CO₂ Direct Air Capture*, DOE peer review slides, Global Algae Innovations, 4 April 2023. [PDF](https://www.energy.gov/sites/default/files/2023-04/beto-08-project-peer-review-algae-b-apr-2023-hazlebeck.pdf) | Contractor |
| 11 | Hazlebeck, D., *Research and Development for Pilot-Scale Algal-Oil Production*, CEC-500-2026-031, California Energy Commission, November 2026. [PDF](https://www.energy.ca.gov/sites/default/files/2026-11/CEC-500-2026-031.pdf) | Restricted: the Commission's [conditions of use](https://www.energy.ca.gov/conditions-of-use) limit commercial use |
| 12 | *Industrial scale demonstration of sustainable algae cultures for biofuel production (ALL-GAS)*, project 268208, CORDIS, European Commission. [Page](https://cordis.europa.eu/project/id/268208) | CC BY 4.0 for EU-owned text, by the [CORDIS legal notice](https://cordis.europa.eu/about/legal) |
| 13 | *All-Gas*, research project page, University of Southampton. [Page](https://www.southampton.ac.uk/engineering/research/projects/all_gas.page) | Restricted |
| 14 | Freyberg, T., *Turning Up the Gas On Algae Biofuel*, WaterWorld. [Article](https://www.waterworld.com/home/article/16201299/turning-up-the-gas-on-algae-biofuel), read in the Internet Archive copy | Restricted |
| 15 | Press release on completion of the demonstration plant, euglena Co., 5 November 2018, hosted by Chiyoda Corporation. [PDF](https://www.chiyodacorp.com/en/media/assets/181102_e.pdf) | Restricted |
| 16 | *Euglena biofuel production plant moving towards commercialization*, window-to-japan.eu, 7 November 2023. [Page](https://window-to-japan.eu/2023/11/07/euglena-biofuel-production-plant-moving-towards-commercialization/) | Restricted; a secondary source |
| 17 | Masojídek, J., and others, *Photosynthesis Monitoring in Microalgae Cultures Grown on Municipal Wastewater as a Nutrient Source in Large-Scale Outdoor Bioreactors*, Biology 11(10):1380, MDPI, 2022. [doi:10.3390/biology11101380](https://doi.org/10.3390/biology11101380) | CC BY 4.0 |
| 18 | Zhu, Y., and others, *Microalgae Hydrothermal Liquefaction and Biocrude Upgrading: 2022 State of Technology*, PNNL-34032, Pacific Northwest National Laboratory, March 2023. [PDF](https://www.pnnl.gov/main/publications/external/technical_reports/PNNL-34032.pdf) | Contractor (national laboratory) |
| 19 | Moreno, J. E., *Sapphire Integrated Algal Biorefinery*, DOE project peer review slides, Sapphire Energy, 22 May 2013. [PDF](https://www.energy.gov/sites/prod/files/2016/05/f31/ibr_moreno_54101.pdf) | Contractor |
| 20 | Saydah, B., *Optimized Co-Processing of Algae Bio-Crude through a Petroleum Refinery, Final Technical Report*, Sapphire Energy, 2014. [doi:10.2172/1364623](https://doi.org/10.2172/1364623) | Contractor |

**Set aside, no values used.** The CO₂ and productivity claims in [11], the pond
area and vehicle figures in [14] and the capacity figure in [16] are left out
because their reuse terms are not open. A pilot-plant HTL paper from the
University of Sydney (Jazrawi and others, *Algal Research*, 2013) was found as a
repository copy without a confirmed open licence. A life-cycle paper on All-gas
([doi:10.1007/s13399-016-0208-8](https://doi.org/10.1007/s13399-016-0208-8))
could not be opened.

Unit conversions: 1 US gal = 3.785 L, 1 bbl = 42 US gal, 1 acre = 4,047 m²,
1 US ton = 0.907 t.
