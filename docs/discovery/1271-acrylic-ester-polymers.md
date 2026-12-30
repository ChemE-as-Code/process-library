# Acrylic ester polymers: waterborne acrylic binder dispersion

[Issue #1271](https://github.com/ChemE-as-Code/process-library/issues/1271) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) · **P3**.
Unreviewed. No process ID is reserved. Calculation maturity is **not assessed**.

Letters in square brackets refer to the [source register](#source-register). **ASSUMED** marks a value chosen here, **OPEN** a value nobody has sourced yet, and *calculated* our own arithmetic.

## Recommendation

**Model a paint binder dispersion of n-butyl acrylate, methyl methacrylate and methacrylic acid, 50.1 wt% solids, made by semi-batch emulsion polymerisation and finished with a redox chase.** The recipe is Comparative Example A of [A], the conventional persulfate case of that patent.

- **Mass is ready for a Tier 1 start.** One source gives the monomers, water, surfactant, buffer, initiator and chase chemicals, and also the measured solids.
- **Heat can be calculated.** Polymerisation releases about 291 MJ per tonne of dispersion. Cold feed absorbs almost half of it.
- **Energy use is not ready.** No open meter reading for steam or electricity was found. The steam figure in the library's Tier-0 activity looks high for this route: it is 13 times the heat needed to warm the reactor charge.
- **Three amounts are missing from the recipe:** the ammonia, the water in the last additions, and the cleaning water.

## Product

| Property | Reference grade | Status |
| --- | --- | --- |
| Monomers, g per batch | Butyl acrylate 480; methyl methacrylate 485; methacrylic acid 20; ureido methacrylate 15 (as 30 g of a 50% solution) | [A, Table CE-1 and col. 10] |
| Monomer split, wt% | 48.0 / 48.5 / 2.0 / 1.5 | *calculated* |
| Solids | 50.1 wt%, by drying at 150 °C | [A, Table CE-2] |
| Particle size, pH, viscosity | 127 nm; 9.7; 1,284 cP | [A, Table CE-2] |
| End use | Binder for waterborne paints and coatings | [A, col. 9] |
| Residual monomer, coagulum, minimum film temperature | No limit chosen | **OPEN** |

The ureido monomer is a specialty comonomer. The patent does not name its solvent; water is **ASSUMED**.

**Functional unit.** 1 t of dispersion at the storage tank outlet. It holds 490.7 kg of dry polymer (*calculated* below), so:

- 1 t of dispersion = 0.4907 t of dry polymer
- 1 t of dry polymer = 1 / 0.4907 = 2.038 t of dispersion

"Dry polymer" means converted monomer only. The 501 kg of solids also include surfactant and salts.

**Out of scope**

- Dry acrylate rubber: [brief 1548](1548-acrylate-rubber.md).
- PMMA moulding compound: `pmma-1`.
- Superabsorbents: [brief 814](814-superabsorbent-polymers.md).
- Formulated paint: [brief 1135](1135-paints-coatings.md), which buys an acrylic emulsion at 50% solids.
- Formulated pressure-sensitive adhesive: [brief 968](968-pressure-sensitive-adhesive.md).
- Industrial latex in general: [#1345](https://github.com/ChemE-as-Code/process-library/issues/1345).

## Routes compared

| Route | Product form | Decision |
| --- | --- | --- |
| **Semi-batch emulsion**, monomer emulsion fed to a hot kettle | Aqueous dispersion, ready to use | **Selected.** The feed rate limits the heat released, and water carries it away |
| Batch emulsion, all monomer charged at once | Aqueous dispersion; EPA describes one at 35% solids, with a spontaneous rise from 20 to 70 °C [D, p. 30] | Rejected. The whole heat release is available at the start |
| Solution, in organic solvent | Polymer solution for solvent-borne coatings and additives | Other product. Adds solvent, its recovery and a flammable inventory [E] |
| Suspension | Beads or granules [D, p. 30] | Other product. Needs washing and dewatering [D, p. 33] |
| Bulk | Cast sheet [D, p. 27] | Other product |

**Commercial use.** Emulsion polymerisation of acrylics is established:

- EPA reported wide use of acrylic emulsions in interior and exterior paints in 1975, and draws the emulsion process with a kettle, vent scrubber and product filter [D, pp. 27, 31].
- The EU reference document lists polyacrylates for paints as a typical emulsion product [F, p. 28].
- An Indian producer filed for a new multi-product site that includes a fed-monomer acrylic emulsion line [H]. The filing shows a proposal, not an operating plant.

Operation of this exact recipe at plant scale is **unverified**. [A] is a 3 L flask.

## Boundary

| | Items |
| --- | --- |
| **Purchased** | Inhibited monomers, sodium lauryl sulfate solution, sodium carbonate, ammonium persulfate, *tert*-butyl hydroperoxide, isoascorbic acid, ferrous sulfate, aqueous ammonia, nitrogen, filter media |
| **Utilities** | Demineralised water, steam, electricity, cooling water |
| **Inside** | Monomer receipt and storage, pre-emulsion tank, reactor, redox chase, neutralisation, cooling, filtration, bulk storage, vent treatment, reactor and line cleaning |
| **Out** | Dispersion in bulk; coagulum and spent filters; wash water; treated vent gas |
| **Excluded** | Monomer production, final wastewater treatment, biocide and other customer additives, drums, paint making |

There is no co-product, so no allocation is needed.

## Process and recipe

All amounts are for one batch and come from [A, col. 10], unless marked otherwise.

1. **Pre-emulsify.** Mix butyl acrylate, methyl methacrylate and methacrylic acid with 455 g of water, 6.9 g of sodium carbonate and 30.5 g of surfactant solution (28% active).
2. **Heat the kettle.** Warm 400 g of water and 5.2 g of surfactant solution to 85 °C under nitrogen.
3. **Start.** Add 35 g of the pre-emulsion, then 3.5 g of ammonium persulfate in 10 g of water.
4. **Feed.** Add the ureido monomer to the remaining pre-emulsion. Feed it over 90–100 min at 83 °C. Rinse the line with 20 g of water.
5. **Chase.** Cool to 60 °C. Add 10 ppm of ferrous sulfate, 1 g of *tert*-butyl hydroperoxide and 0.5 g of isoascorbic acid, as solutions.
6. **Neutralise** with ammonia to pH 9–10.
7. **Filter and store.** [A] does not describe this step. A 240 µm filter follows [C, col. 18].

Steam stripping is a **variant** for low-odour grades. [A, col. 8] names it as a way to lower volatiles but gives no conditions.

### Solids check

| Case | Solids, g | Total, g | Solids, wt% |
| --- | ---: | ---: | ---: |
| Listed ingredients only | 1,020.9 | 1,947.6 | 52.4 |
| With estimated ammonia solution | 1,020.9 | 1,961.7 | 52.0 |
| **Reported** [A] | | | **50.1** |

*Calculated.* Solids are 1,000.0 monomer + 10.0 surfactant + 6.9 carbonate + 3.5 persulfate + 0.5 isoascorbic acid. Total is 1,000 monomer + 15 monomer solvent + 885 water + 35.7 surfactant solution + 6.9 + 3.5 + 1.0 + 0.5.

The recipe is 2.3 percentage points richer than the measurement. The likely reason is the unlisted water that carried the iron, peroxide, reducing agent and ammonia. Closing on 50.1% needs **68.9 g of extra water**, or 3.4% of the batch. That is a fitted value, not a sourced one. If the ureido solvent were methyl methacrylate, listed solids would be 53.2% and the gap larger.

**Assumptions used to close**

- Ammonia: 1 mol per mol of methacrylic acid, as a 28 wt% solution. That is 20 / 86.09 × 17.03 = 4.0 g of NH₃ in 4.0 / 0.28 = 14.1 g of solution, with 86.09 g/mol from [G3] and 17.03 g/mol for ammonia **ASSUMED**. The ratio and strength are **ASSUMED**; the dose is **OPEN**.
- Residual monomer: 392 ppm butyl acrylate, 36 ppm methyl methacrylate and 1,323 ppm methacrylic acid, taken from another patent [B, Comparative Example A]. That latex uses the same three main monomers and a persulfate, peroxide and isoascorbic acid chase, but has 44% solids. Applying the values here, on dispersion mass, is **ASSUMED**.
- Residual monomer, ammonia and peroxide leave during the drying test. **ASSUMED**.

The batch is then 1,020.9 / (0.501 + 0.001751) = 2,030.6 g, with 996.4 g of polymer. Conversion is 99.64% (*calculated*).

## Mass balance

*Calculated* from the batch above. **ASSUMED:** 5 kg/t of dispersion is lost to rinse water, and the filter removes 0.1 kg/t. The filter figure uses the 0.01% coagulum of a similar laboratory recipe [C, Table 4], counted as wet dispersion. The plant therefore makes 1,005.1 kg per tonne sold, a factor of 1,005.1 / 2,030.6 = 0.49497 kg per gram of batch.

| In | kg/t dispersion | kg/t dry polymer |
| --- | ---: | ---: |
| n-Butyl acrylate | 237.59 | 484.17 |
| Methyl methacrylate | 240.06 | 489.21 |
| Methacrylic acid | 9.90 | 20.17 |
| Ureido methacrylate, 100% basis | 7.42 | 15.13 |
| Sodium lauryl sulfate, 100% basis | 4.95 | 10.08 |
| Sodium carbonate | 3.42 | 6.96 |
| Ammonium persulfate | 1.73 | 3.53 |
| Peroxide and isoascorbic acid | 0.74 | 1.51 |
| Ammonia, 100% basis (ASSUMED) | 1.96 | 3.99 |
| Water, stated in the recipe | 458.20 | 933.75 |
| Water in the ammonia solution (ASSUMED) | 5.04 | 10.26 |
| Water, by difference | 34.10 | 69.49 |
| **Total** | **1,005.11** | **2,048.25** |

| Out | kg/t dispersion | kg/t dry polymer |
| --- | ---: | ---: |
| Polymer in product | 490.71 | 1,000.00 |
| Surfactant, salts and isoascorbic acid in product | 10.29 | 20.97 |
| Residual monomer in product | 1.75 | 3.57 |
| Ammonia in product | 1.95 | 3.97 |
| Peroxide and its products, in product | 0.49 | 1.00 |
| Water in product | 494.81 | 1,008.35 |
| Dispersion lost to rinse water | 5.00 | 10.19 |
| Coagulum, wet | 0.10 | 0.20 |
| **Total** | **1,005.10** | **2,048.25** |

**Closure.** The 0.01 kg difference is rounding. This closure proves only the arithmetic, because one water row is set by difference. The independent test is the solids check: 34 kg/t of water has no source.

"Water, stated" includes the water in the surfactant solution and the ureido solvent. Not counted: ferrous sulfate, nitrogen, inhibitor, carbon dioxide from the carbonate, vent losses and wash water.

## Heat and utilities

### Heat of polymerisation

| Monomer | Heat, kJ/kg | Source | MJ/t dispersion |
| --- | ---: | --- | ---: |
| n-Butyl acrylate | 603 | [G1, item 9.16] | 143.26 |
| Methyl methacrylate | 578 | [G2, item 9.16] | 138.76 |
| Methacrylic acid | 672 | ASSUMED: same heat per mole as methyl methacrylate | 6.65 |
| Ureido methacrylate | 292 | ASSUMED: same, at an ASSUMED 198.22 g/mol (see below) | 2.17 |
| **Total** | | *calculated*, full conversion | **290.84** |

**Molar masses.** Methyl methacrylate is 100.12 g/mol [G2, item 9.2] and methacrylic acid 86.09 g/mol [G3, item 9.2]. [A] does not identify the ureido monomer further. It is **ASSUMED** to be 2-(2-oxoimidazolidin-1-yl)ethyl methacrylate, C₉H₁₄N₂O₃, with **ASSUMED** rounded atomic masses: 9 × 12.011 + 14 × 1.008 + 2 × 14.007 + 3 × 15.999 = 198.22 g/mol (*calculated*). The heats per kilogram are then 578 × 100.12 / 86.09 = 672 and 578 × 100.12 / 198.22 = 292 kJ/kg.

The total is 593 MJ per tonne of dry polymer. [G1] prints the butyl acrylate heat in three units, and the Btu/lb figure is ten times too small. The kJ/kg and cal/g figures agree with each other and are used here. [G3] gives no value for methacrylic acid.

### Cooling and heating

*Calculated* with 4.18 kJ/(kg K) for water and aqueous parts (**ASSUMED**, a rounded constant value for liquid water) and 1.88 kJ/(kg K) for monomer and polymer. The second figure is 0.45 Btu/(lb °F), read from the monomer tables in [G1, G2]; using it for polymer is **ASSUMED**, as are feeds at 20 °C, a 30 °C tank and no heat loss.

| Step | MJ/t dispersion | MJ/t dry polymer |
| --- | ---: | ---: |
| Warm the kettle charge, 20 to 85 °C: 200.6 kg × 4.18 × 65 | 54.5 heating | 111 |
| Heat of polymerisation | 290.8 released | 593 |
| Warm the feeds, 20 to 83 °C | 129.3 absorbed | 263 |
| **Reactor cooling during the feed** | **161.6 cooling** | **329** |
| Cool the batch, 83 to 30 °C | 162.4 cooling | 331 |
| **Total cooling** | **324.0 cooling** | **660** |

Over a 95 min feed, the reactor cooling averages 28 kW per tonne of dispersion, and heat release averages 51 kW. Jacket area per tonne shrinks as the reactor grows, so a plant may need a longer feed, a condenser or an external cooler. The plant feed time is **OPEN**.

| Utility | Value | Status |
| --- | --- | --- |
| Steam heat, polymerisation | 54.5 MJ/t (15 kWh/t) | *Calculated* minimum for the kettle charge |
| Steam for stripping, cleaning and tank heating | – | **OPEN** |
| Electricity, reactor agitator | About 6 kWh/t | ASSUMED 1 kW/m³ for 6 h at about 1 t/m³ |
| Electricity, whole plant | – | **OPEN** |
| Cooling water | 324 MJ/t of duty | *Calculated*; flow and temperature rise **OPEN** |
| Nitrogen | – | **OPEN** |

## Emissions, waste and hazards

- **Residual monomer.** The chase in [B, Comparative Example A] cut butyl acrylate from 3,428 to 392 ppm and methyl methacrylate from 3,093 to 36 ppm. Methacrylic acid fell only from 2,064 to 1,323 ppm. Other reducing agents in [B] brought both esters below 20 ppm. The peroxide itself leaves *tert*-butanol and acetone [B, col. 5].
- **Wastewater.** EPA reports 14.2–46.7 m³ per tonne of product for acrylic resins, with 2–30 kg/t BOD₅, 3–55 kg/t COD and 5–10 kg/t suspended solids [D, Tables V-1 and V-2]. These are 1975 figures for all acrylic routes, including washed suspension beads. **Do not use them for a modern dispersion plant.** A dispersion keeps its process water, so its effluent comes from cleaning, filter washing and the scrubber. The 5 kg/t loss assumed here would carry about 2.5 kg/t of polymer solids. The volume is **OPEN**.
- **Coagulum.** 0.01% in the laboratory [C, Table 4]. Wall fouling is a known drawback of emulsion polymerisation [F, p. 28], so a plant value must include reactor scale. It is **OPEN**.
- **Vents.** Sources are monomer tank breathing, the pre-emulsion tank, the nitrogen purge and the chase. EPA shows a water scrubber on the kettle vent [D, p. 31]. Loads and removal are **OPEN**.
- **Runaway reaction.** Suppose the feed runs on while the reaction has stalled, and the whole monomer charge then reacts without cooling. The batch would heat by about 95 K, to about 178 °C from 83 °C (*calculated*: 290.8 MJ over 3.06 MJ/K). That is far above the boiling point of water, so the vessel would build pressure.
- **A real precedent.** In 2006, a solution acrylic batch at Synthron in North Carolina ran away; one worker died and 14 were injured. The batch was about 12% larger than normal, and extra monomer in the first charge more than doubled the rate of heat release [E, pp. 1–2]. That process used flammable solvent; this one does not, but the lesson about monomer accumulation applies.
- **Safeguards to design.** Feed interlocks on temperature, agitation and cooling; a check that the reaction has started before the main feed; emergency cooling; a short-stop; a relief sized for the runaway case. The US Chemical Safety Board names automatic cooling, feed shut-off, short-stop and venting among the missing barriers [E, p. 10].

## Links to the library

| Entry | Use here |
| --- | --- |
| `acrylate-esters-1` | Supplies n-butyl acrylate |
| `methyl-methacrylate-1` | Supplies methyl methacrylate |
| `acrylic-acid-1` | Not a direct feed. This recipe uses methacrylic acid; a grade with acrylic acid would link here |
| `methacrylic-acid-acetone-cyanohydrin` in `lci/open/chemicals-organics-b3.yaml` | Open estimate for methacrylic acid; see also [brief 1090](1090-methacrylic-acid.md) |
| `demineralised-water-1`, `soda-ash-1`, `ammonium-hydroxide-1` | Water, sodium carbonate and ammonia solution |
| `ammonium-persulfate-electrolysis-of-ammonium-sulfate` in `lci/open/inorganics-gases-fertilisers.yaml` | Initiator |
| Sodium lauryl sulfate, ureido methacrylate, *tert*-butyl hydroperoxide, isoascorbic acid | No matching entry found. The ether sulfate `sodium-lauryl-ether-sulfate-3eo` is a different surfactant |
| [Paints brief 1135](1135-paints-coatings.md) | Main consumer; connect on wet mass at about 50% solids |

### Comparison with the open activity

`acrylic-polymer-dispersion-ba-mma` in `lci/open/chemicals-organics-b3.yaml` is a Tier-0 estimate. It stays unchanged.

| Per kg of dispersion | Open activity | This brief | Why they differ |
| --- | ---: | ---: | --- |
| Solids | 0.500 | 0.501 | Same basis. The activity counts polymer only; here 0.491 is polymer and 0.010 surfactant and salts |
| Butyl acrylate, kg | 0.24747 | 0.23759 | Less polymer per kg, a ureido monomer in the mix, and a smaller loss |
| Methyl methacrylate, kg | 0.24747 | 0.24006 | As above |
| Acid monomer, kg | 0.0101 acrylic | 0.0099 methacrylic | Different acid, similar mass |
| Ureido methacrylate, kg | – | 0.0074 | Specialty monomer of this grade |
| Total monomer, kg | 0.50504 | 0.49497 | Sum of the rows |
| Total monomer, kg per kg polymer | 1.010 | 1.009 | The activity assumes 99% yield; here 99.64% conversion and 0.5% handling loss |
| Water, kg | 0.500 | 0.497 | Includes all solution water here |
| Surfactant, initiator, buffer, ammonia, kg | not counted | 0.013 | Listed as a gap in the activity |
| Steam heat, kWh | 0.2, ASSUMED | 0.015, *calculated* | The activity allows for heating reactor and monomer feed. Here the reaction heats the feed. Cleaning and stripping are left out |
| Electricity, kWh | 0.1, ASSUMED | OPEN | Agitation alone is about 0.006 |

Monomer use agrees to about 2%. The energy rows do not. Neither figure is measured, so this brief does not justify changing the activity.

## What a Tier 1 entry still needs

1. A plant batch record: ammonia dose, all solution water, feed time, cycle time and final solids.
2. Metered steam and electricity per tonne, with cleaning included.
3. Cleaning water volume and strength, reactor scale, filter waste and off-grade rate.
4. Residual monomer for this recipe, and a product limit.
5. Vent flow and composition, and the abatement chosen.
6. A sourced heat for methacrylic acid, and reaction calorimetry for the feed profile and relief case.
7. An inventory for the surfactant and the ureido monomer, or a grade without the latter.

**Next step.** Accept this grade as the reference for a semi-batch Tier 1 model, on both wet and dry bases. Ask a dispersion producer for items 1–3 before replacing any energy figure. Keep [C] as the cross-check: it has nearly the same monomers without the ureido and states all its water except that in the ammonia solution. It reports no solids; the listed charge gives 46.1 wt% (*calculated*):

| Charge in [C, cols. 17–18], g | Solids | Water |
| --- | ---: | ---: |
| Methyl methacrylate 314.8, n-butyl acrylate 307.4, methacrylic acid 8.2 | 630.40 | |
| Sodium dodecyl sulfate 1.9, nonionic surfactant mixture 12 | 13.90 | |
| Sodium persulfate, 1.01 fed and 0.44 in the kettle | 1.45 | |
| Water: 210 in the premix, 84 with the initiator, 461.3 in the kettle | | 755.30 |
| **Total** | **645.75** | **755.30** |

Solids = 645.75 / (645.75 + 755.30) = 46.1 wt%. This takes the reported 100% conversion [C, Table 4]. It is **ASSUMED** that both surfactants are 100% active. The ammonia solution is left out because its amount is not stated.

## Source register

Accessed 2026-12-30. Every number in the balance and heat calculation comes from A, B, C, G1 or G2, or is marked ASSUMED.

| | Source | Used for | Reuse terms |
| --- | --- | --- | --- |
| A | [US 6,887,933 B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6887933), Rohm and Haas, *Aqueous acrylic emulsion polymer composition*, 2005. Cols. 8–11, Comparative Example A, Tables CE-1 and CE-2 | Whole recipe, solids, properties | Patent text, see below |
| B | [US 6,696,519 B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6696519), *Redox process for preparing emulsion polymer having low residual monomer content*, 2004. Cols. 5–6 and table | Residual monomer | Patent text |
| C | [US 9,109,054 B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9109054), *Process for emulsion polymerization*, 2015. Cols. 17–18, acrylic/methacrylic example, Table 4 | Coagulum, filter, cross-check | Patent text |
| D | US EPA, [Development Document for Effluent Limitations Guidelines, Synthetic Polymers](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=30005LOW.TXT), January 1975. Pp. 27, 30–31, 33, 162–163 | Routes, commercial use, historic wastewater | US government work |
| E | US Chemical Safety Board, [Synthron case study](https://www.csb.gov/assets/1/20/Synthron_Final_Report1.pdf?13870), 31 July 2007. Pp. 1–2, 9–10 | Runaway hazard | US government work |
| F | European Commission, [Reference Document on Best Available Techniques in the Production of Polymers](https://aida.ineris.fr/sites/aida/files/documents-bref/pol_bref_1006.pdf), October 2006. P. 28, section 2.4.3 | Commercial use, fouling | Commission document; no reuse notice found in the PDF. No value used |
| G1 | US Coast Guard CHRIS, [n-butyl acrylate](https://cameochemicals.noaa.gov/chris/BTC.pdf), June 1999. Item 9.16 and heat capacity table | Heat of polymerisation, heat capacity | US government work |
| G2 | US Coast Guard CHRIS, [methyl methacrylate](https://cameochemicals.noaa.gov/chris/MMM.pdf), June 1999. Items 9.2 and 9.16 and heat capacity table | As G1 | US government work |
| G3 | US Coast Guard CHRIS, [methacrylic acid](https://cameochemicals.noaa.gov/chris/MAD.pdf), June 1999. Items 9.2 and 9.16 | Molar mass; no heat of polymerisation given | US government work |

**Patents.** The [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) say that patent text and drawings are typically not subject to copyright restrictions, with limited exceptions. The patents were read as page images. Only facts are used here.

**Set aside, no values used**

- **H.** Jesons Industries, [prefeasibility report](https://environmentclearance.nic.in/writereaddata/Online/TOR/0_0_15_Dec_2014_2053115501PREFEASIBILITYREPORT.pdf), filed with the Indian environment ministry, 2014. It has a batch recipe and site utilities, but the [portal's copyright policy](https://environmentclearance.nic.in/CopyrightPolicy.aspx) does not allow reproduction without permission. It is the best lead for plant data: ask the owner.
- **Arkema butyl acrylate data sheets** ([one](https://www.arkema.com/files/live/sites/shared_arkema/files/downloads/products-documentations/acrylicmonomers/data-sheet-ba-v7.pdf), [two](https://www.arkema.com/files/live/sites/shared_arkema/files/downloads/products-documentations/acrylicmonomers/tds-butyl-acrylate-09-07-2016.pdf)). They give different heats of polymerisation. Only the second supports [G1]. No open licence was found.
- **US 11,059,980 B2**, an acrylic paint binder recipe. The amounts of surfactant and pre-emulsion water are not stated.
- **Encyclopedia chapters** named in the issue. Scope only; they were not opened for this brief.

**Not reached.** Google Patents returned HTTP 503, so the patents were read at the USPTO. One article page at PubMed Central (PMC7183055) returned a captcha and was not retried.
