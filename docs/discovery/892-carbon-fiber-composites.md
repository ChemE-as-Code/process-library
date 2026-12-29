# Carbon fibre composites: pultruded carbon/epoxy spar-cap plank

**Unreviewed discovery brief for [#892](https://github.com/ChemE-as-Code/process-library/issues/892) under [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Library priority **P3**. No process ID is reserved. Calculation maturity and review are **not assessed**.

## Answer

- **Product:** a flat, unidirectional carbon-fibre/epoxy plank, **4 mm × 150 mm**, 68 vol% fibre, for the spar caps of wind turbine blades. It is sold by length on a spool.
- **Reference route:** pultrusion. Dry fibre tows run through a resin bath and a heated die, which shapes and cures the plank in one continuous step.
- **Main result:** 1 kg of good plank takes **0.786 kg of carbon fibre** and **0.248 kg of mixed resin**, and leaves 0.034 kg of waste (balance below).
- **Process energy:** **0.43 kWh/kg** from a machine rating, **0.86 kWh/kg** from an older literature value. No metered plant value was found. This excludes the energy to make the fibre.
- **Main obstacle:** carbon fibre is by far the largest feed, and the library has no dataset for it. [#990](https://github.com/ChemE-as-Code/process-library/issues/990) should come first.

**Why this product.** "Carbon fibre composites" is a class, not a product. This plank has one published set of geometry, fibre content, line speed, yield and machine power (1, Table 1). Prepreg, the other suggested product, is an intermediate that still needs a cure step, and no equally complete set was found for it.

## Boundary

| Decision | Reference case |
| --- | --- |
| Product | Cured plank, 4 mm × 150 mm, composite density 1,620 kg/m³ (1, Table 1), so **0.972 kg/m** (calculated; the source rounds to 0.974) |
| Fibre | Commercial 50K tow, 1,810 kg/m³ and 267 m/kg in the supplier data reproduced in (2, Fig. 2-2) |
| Matrix | Epoxy with an anhydride hardener, accelerator and internal mould release (7, Table 1). Bisphenol A type resin is **ASSUMED**; the source gives trade names only. |
| Purchased feeds | Carbon fibre, epoxy resin, hardener, accelerator, mould release, peel ply, cleaning solvent |
| Inside | Creel, resin mixing and bath, heated die, pullers, spooling, end cutting, quality rejects |
| Outside | Fibre manufacture (#990), resin and hardener manufacture, blade assembly, recycling |
| Outlets | Plank, unprocessed fibre and resin, cured scrap, cure and bath vapours, used solvent, removed peel ply |
| Capacity and site | **OPEN**. The source models one machine with two parallel planks at about 738 t/a (1, Table 1). This is a cost model, not a plant record. |

```text
 carbon fibre tows          resin, hardener, accelerator, mould release
        |                                   |
     [creel]                             [mix] ----> unused resin
        |                                   |
        +-----------> [resin bath] <--------+ ----> vapour (OPEN)
                           |
   peel ply -------> [heated die, cure] ----------> vapour (OPEN)
                           |
                       [pullers]
                           |
                  [inspect, cut, spool] ----------> cured scrap, dust
                           |
                         PLANK
```

## Routes and demonstrated scale

| Route | Evidence of scale | Use here |
| --- | --- | --- |
| **Pultrusion** | Commercial. The Sandia and Oak Ridge authors state that modern blades with carbon spar caps use pultruded planks only (1, p. 2). Output of a named plank line is **OPEN**. | **Reference** |
| **Prepreg and autoclave** | Described as the typical process of the aircraft industry (3). Plant output in tonnes is **OPEN**: a trade report on an aircraft plant refused access. | Variant for aerospace |
| **Resin transfer moulding** | Series car production. BMW reports carbon parts moulded in about one minute at Landshut, and the i3 with a carbon-fibre body shell from 2013 (4). Tonnes per year are **OPEN**. | Variant for shaped parts |
| **Filament winding** | Commercial gas tanks. Wet winding is called by far the most common winding technique (5, p. 25). Vendor averages give about 1,000 tanks per year of 70.8 kg each, with the volumes estimated by the authors (5, Table 3). The mass is the whole tank, not the composite. | Variant for pressure vessels |

The routes make different products, so this table does not rank them as alternatives for one part.

## Reported operation

| Item | Value | Source |
| --- | --- | --- |
| Line speed, carbon plank | **0.90 m/min** | (1, Table 1), stated as a typical value |
| Line speed, carbon panels made at Oak Ridge | 0.61 and 0.71 m/min | (6, Table 2) |
| Material yield / process yield | **99.7% / 97%** | (1, Table 1), model inputs |
| Planks in parallel | 2, given as the maximum for carbon | (1, p. 4) |
| Die temperature, 4 mm × 120 mm profile | 160 to 180 °C in four zones, die 1,000 mm long | (7, Table 2 and p. 4), **glass fibre** |
| Fibre and void content, measured | 53.1 vol% and 0.04% on the panel with the same fibre type | (6, Table 3), one cross-section |
| Fibre content, commercial plate | 62 vol% | (2, Table 2-3) |

**The 68 vol% is a design value.** The authors chose it to represent industry practice (1, p. 4). The two measured carbon products above have less. Real fibre content per grade is the first thing to confirm with a supplier.

## Balance per kilogram of good plank

### Volume to mass

- Fibre mass fraction = 0.68 × 1,810 / 1,620 = **0.760**, matrix **0.240**. The source gives 0.758.
- With no voids, the three densities imply a cured matrix of (1,620 − 0.68 × 1,810) / 0.32 = **1,216 kg/m³**. This is calculated, not measured.
- **Void content: ASSUMED zero** in the base case. The measured 0.04% (6) would not change the figures shown. At 1% voids (**ASSUMED**), with the fibre held at 68 vol%, the density falls to 1,608 kg/m³ and the fibre fraction rises to 0.766.

### Inputs and outlets

The process yield counts start-up, shut-down and rejected plank. The material yield counts fibre and resin that never enter a plank (1, p. 7). They apply in series (1, Eq. 1):

- plank pulled: 1 / 0.97 = 1.0309 kg
- material bought: 1.0309 / 0.997 = 1.0340 kg

The resin mix follows system EP 1 in (7, Table 1): 100 parts resin, 80 hardener, 2.5 accelerator and 6 mould release. That recipe ran on a glass profile of nearly the same section. **ASSUMED** to hold for carbon.

| Stream | kg per kg plank | kg per metre |
| --- | ---: | ---: |
| **In** | | |
| Carbon fibre | 0.7856 | 0.7636 |
| Epoxy resin | 0.1318 | 0.1281 |
| Anhydride hardener | 0.1054 | 0.1025 |
| Accelerator | 0.0033 | 0.0032 |
| Internal mould release | 0.0079 | 0.0077 |
| **Total in** | **1.0340** | **1.0051** |
| **Out** | | |
| Good plank | 1.0000 | 0.9720 |
| Cured scrap (0.0235 fibre, 0.0074 matrix) | 0.0309 | 0.0301 |
| Unprocessed material (0.0024 fibre, 0.0007 resin mix) | 0.0031 | 0.0030 |
| **Total out** | **1.0340** | **1.0051** |

**What the closure means.** The total closes by construction, because the waste is calculated from the yields. It is not an independent check. An independent check on the fibre: at 267 m/kg per tow, the plank holds about **197 tows**, a number a supplier can confirm.

**Left out of the balance:**

- **Vapours: OPEN.** Epoxy and anhydride join by addition, so no by-product is **ASSUMED**. Evaporation from the bath and die was not found.
- **Peel ply: OPEN.** The source gives a cost per metre but no mass. It is common on spar-cap planks, and is removed before bonding.
- **Cleaning solvent: OPEN**, both type and amount.
- **Fibre sizing** is counted as fibre.

**Sensitivity.** Yield matters less than fibre content.

| Case (inputs ASSUMED) | Carbon fibre, kg per kg plank |
| --- | ---: |
| Process yield 95% | 0.802 |
| **Base, 97%** | **0.786** |
| Process yield 99% | 0.770 |
| 60 vol% fibre, 97% yield | 0.714 |

## Process energy

All values cover the forming step only.

| Basis | kWh per kg | Note |
| --- | ---: | --- |
| Machine rating, 0.90 m/min | **0.43** | 44 kW per machine (1, Table 1) over 105 kg/h pulled, then divided by 0.97 |
| Same, at 0.71 m/min | 0.55 | Speed from (6), on a thinner panel; power **ASSUMED** unchanged |
| Same, if the machine also draws 44 kW during the 20% downtime | 0.54 | **ASSUMED** worst case |
| Literature value | 0.86 | 1,330 Btu/lb on site (8, Table 3-3), which cites Suzuki and Takahashi (2005) |

- **What 44 kW covers:** one machine, from commercial input. It equals 220 V × 200 A, so it looks like a connection rating rather than a metered load (our reading). The split between die heating and pulling is **OPEN**, as are resin mixing, ventilation and building loads.
- **Use 0.43 to 0.86 kWh/kg as a screening range.** The two values are not proven to share a boundary.

Other routes, from the same table in (8), on site and per kg of composite:

| Step | Btu/lb | kWh/kg |
| --- | ---: | ---: |
| Filament winding | 1,160 | 0.75 |
| Resin transfer moulding | 5,500 | 3.6 |
| Autoclave forming | 9,570 | 6.2 |
| Prepreg production, before the autoclave | 17,200 | 11.1 |

A second source uses 2.86 kWh/kg for resin transfer moulding and 4.97 for the autoclave with thermosets (9, Table 1). It also takes these from literature.

**Fibre energy is a separate matter.** That source lists 155 kWh/kg for fibre production (9, Table 1). At this figure the fibre in 1 kg of plank carries about 122 kWh, more than 100 times the pultrusion energy. This is a scale comparison only; the value belongs in #990.

## Links to the library

| Feed | What exists | Status |
| --- | --- | --- |
| Carbon fibre | Listed as uncovered in `lci/open/coverage/candidates.yaml`; backlog issue #990 | **LCI gap**, dominant |
| Liquid epoxy resin | Mapping key `epoxy-resin-liquid`, activity `epoxy-resin-liquid-bpa-epichlorohydrin` in `lci/open/chemicals-organics-b3.yaml`, built on [`bisphenol-a-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/bisphenol-a-1/DESIGN.md) and [`epichlorohydrin-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/epichlorohydrin-1) | Covered by a screening estimate |
| Anhydride hardener | No entry found | **LCI gap** |
| Accelerator, mould release, peel ply | No entry found | **LCI gap**, small masses |
| Amine hardeners | [`isophorone-diamine-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/isophorone-diamine-1) and [`ethyleneamines-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ethyleneamines-1) | Available, but not used by this recipe |

- **Do not use `epoxy-resin-cured` here** without a note. It assumes 12% amine hardener. This recipe has 42% anhydride in the mix.
- **Do not use `carbon-electrode` for the fibre.** It is baked carbon, not drawn and carbonised fibre.
- **Recycling:** [#1145](https://github.com/ChemE-as-Code/process-library/issues/1145) covers polyethylene, polypropylene and PET, not composites. The scrap route is **OPEN**.

## Safety facts

This is not a hazard assessment.

- **Cure exotherm.** Curing epoxy releases heat. A pultrusion model written for NASA uses 474 kJ per kg of resin (10, PDF p. 54), a value taken from other work and for a different epoxy. With an **ASSUMED** heat capacity of 2 kJ/(kg K), neat resin could heat itself by roughly 240 K. Bulk resin in the bath or a waste drum is therefore the case to study. The value for this recipe is **OPEN**.
- **Resin sensitisation.** The EU classifies bisphenol A diglycidyl ether as a skin sensitiser (H317), and as irritating to skin and eyes (11).
- **Hardener sensitisation.** Two methyltetrahydrophthalic anhydrides are classified as respiratory sensitisers (H334) and skin sensitisers (H317) (12). That the hardener here belongs to this family is **ASSUMED**; check the supplier's data sheet. In a cohort exposed to other acid anhydrides, 8.8% of workers reported new work-related respiratory symptoms (13).
- **Conductive fibre dust.** Loose carbon fibres can cause resistive loading, short circuits and arcing. NASA reported that nearly all plants handling free fibre had electrical malfunctions, some with fires. It lists enclosed conductors, coatings and fan filters as protection (14, pp. 4–5 of the PDF). The report dates from 1978.
- **OPEN:** dust exposure during cutting, fire behaviour of scrap, vapour limits at the bath, and solvent hazards.

## Open points

**These block a first inventory:**

1. A carbon fibre dataset (#990).
2. An anhydride hardener dataset, and confirmation of the hardener used with carbon planks.
3. Metered electricity of a pultrusion line, with its boundary.

**These block a simulated design:**

4. Cure kinetics, heat of reaction and heat capacity of one resin system, with matching die temperatures for carbon.
5. Real yield, void content and fibre content for one commercial grade.
6. Emissions from bath and die, solvent use, peel-ply mass and scrap disposal.
7. Capacity and location of an operating plank line.

**Next deliverable:** one supplier data sheet and one environmental permit for a carbon pultrusion plant. Together they could settle points 2, 5, 6 and 7.

## Source register

**Licences.** Only (3), (6), (7) and (9) are published under CC BY. For the others, no open licence was confirmed, and single facts are restated in our own words. **The central balance rests on (1), which has no open licence.** Resolve this before any of its values enter a dataset.

1. Ennis, Das and Norris (2023), "Economic competitiveness of pultruded fiber composites for wind turbine applications", *Composites Part B* 265, 110960, [doi:10.1016/j.compositesb.2023.110960](https://doi.org/10.1016/j.compositesb.2023.110960). Accepted manuscript read at [OSTI 2000244](https://www.osti.gov/servlets/purl/2000244); page numbers are those of the PDF. Elsevier user licence.
2. Ennis et al. (2019), *Optimized Carbon Fiber Composites in Wind Turbine Blade Design*, Sandia report [SAND2019-14173](https://www.osti.gov/servlets/purl/1592956). Read: sections 2.1 to 2.3. The supplier data are reproduced there from Zoltek. Its trial recipe also pairs an epoxy with an anhydride-type product, Lindride LS81K, plus mould release (section 2.2.1.3), without amounts.
3. "Emerging Materials for Durable and Sustainable Design of Aeronautic Structures" (2025), *Materials* 18, 4922, [doi:10.3390/ma18214922](https://doi.org/10.3390/ma18214922). CC BY. Only the passage on autoclave prepreg was read.
4. [BMW Group press article T0452906EN_US](https://www.press.bmwgroup.com/usa/article/detail/T0452906EN_US). The company's own account.
5. James et al. (2016), *Final Report: Hydrogen Storage System Cost Analysis*, Strategic Analysis Inc., [OSTI 1343975](https://www.osti.gov/servlets/purl/1343975). Read: pp. 12–15 and 24–27.
6. Arwood et al. (2025), "Quality Investigation of Pultruded Carbon Fiber Panels Subjected to Four-Point Flexure via Fiber Optic Sensing", *Materials* 18, 166, [doi:10.3390/ma18010166](https://doi.org/10.3390/ma18010166). CC BY 4.0. Tables 2 and 3. Its tow count and stated panel size give about 62 vol% fibre by our arithmetic, not the measured 53%; the reason is unknown.
7. Strauß, Senz and Ellinger (2019), "Comparison of the Processing of Epoxy Resins in Pultrusion with Open Bath Impregnation and Closed-Injection Pultrusion", *J. Compos. Sci.* 3, 87, [doi:10.3390/jcs3030087](https://doi.org/10.3390/jcs3030087). CC BY 4.0. Glass fibre at 70 vol%, 0.3 and 0.5 m/min.
8. Energetics Inc. (2016), [*Bandwidth Study: Carbon Fiber Reinforced Polymer Composites*](https://www.energy.gov/sites/prod/files/2016/04/f30/Carbon%20Fiber%20Report.pdf), for the US Department of Energy. **Marked as a draft.** Table 3-3 (PDF p. 24). 1 Btu/lb = 2.326 kJ/kg.
9. Katsiropoulos, Loukopoulos and Pantelakis (2019), "Comparative Environmental and Cost Analysis of Alternative Production Scenarios Associated with a Helicopter's Canopy", *Aerospace* 6, 3, [doi:10.3390/aerospace6010003](https://doi.org/10.3390/aerospace6010003). CC BY 4.0. Table 1.
10. Vaughan and Hackett (1991), *Pultrusion Process Characterization*, University of Mississippi for NASA, NASA-CR-184275, [NTRS 19920009925](https://ntrs.nasa.gov/citations/19920009925). Heat of reaction on PDF p. 54, cited there to Lee et al. (1982).
11. Regulation (EC) No 1272/2008, entry for bis[4-(2,3-epoxypropoxy)phenyl]propane, read through [PubChem CID 2286](https://pubchem.ncbi.nlm.nih.gov/compound/2286).
12. The same regulation, entries for 1,2,3,6-tetrahydromethylphthalic and 2,3,5,6-tetrahydro-2-methylphthalic anhydride, read through [PubChem CID 198243](https://pubchem.ncbi.nlm.nih.gov/compound/198243).
13. Barker et al. (1998), *Occup. Environ. Med.* 55, 684–691, [doi:10.1136/oem.55.10.684](https://doi.org/10.1136/oem.55.10.684). Abstract only. Phthalic, maleic and trimellitic anhydride.
14. NASA (1978), *A Report of Observed Effects on Electrical Systems of Airborne Carbon/Graphite Fibers*, [TM-78652](https://ntrs.nasa.gov/citations/19780007239).
15. [Ullmann's Encyclopedia](https://doi.org/10.1002/14356007), "Carbon Fiber Reinforced Composites". Licensed discovery pointer only. Not consulted, and no value taken from it.

**Could not be read:** three CompositesWorld articles (spar-cap planks, an Airbus prepreg plant, BMW i3 production) refused access. The full scan of US 9,162,398 B2, a carbon pultrusion patent with a batch recipe, did not download completely. No values from them are used. The USLCI records named in the issue were not opened.
