# Polymer flocculants: polyDADMAC solution

[Issue #999](https://github.com/ChemE-as-Code/process-library/issues/999) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** Calculation maturity is not assessed and no process ID is reserved.

**Recommendation: model a 40% solution of polyDADMAC, a cationic flocculant, made from allyl chloride, dimethylamine and
caustic soda.** PolyDADMAC is short for poly(diallyldimethylammonium chloride). The library already makes all three main
feeds. A plant in Mississippi holds a permit for up to 203,000 t/a of the monomer and lists reactors for the polymer
too [1].

**One tonne of solution takes about 395 kg of allyl chloride, 114 kg of dimethylamine and 202 kg of 50% caustic soda.** It
also leaves about 154 kg of wet salt. These figures combine three patents, not measurements from one plant.

**The main gaps are electricity, reaction heat, and what happens to the salt and the organic waste.**

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated*
marks our arithmetic, and **OPEN** marks what we could not source. Tonnes are metric. Patents are cited as column:line,
and permit pages are the printed ones.

## How this differs from the brief for #925

The [brief for #925](925-coagulants-flocculants.md) covers an **anionic polyacrylamide powder**: a long-chain polymer made
as a gel, then dried and milled. This brief covers a **cationic polymer of a different monomer**, sold as a solution. It
needs no acrylamide, no gel handling and no dryer. We do not repeat the acrylamide supply, the gel route, the drying
energy or the acrylamide limits. That brief also asks who owns the overlap between #925, #999 and #1146
(polyacrylamide). With this choice, #999 no longer overlaps with the other two.

**Flocculant or coagulant?** Both names are used. US food-contact rules list one polyDADMAC grade "only as a flocculant"
for paper mill water [2]. Australian drinking water guidance calls it a primary coagulant or a coagulation aid [3].

## Product

| Item | Reference case | Basis |
| --- | --- | --- |
| Polymer | Homopolymer of DADMAC, CAS 26062-79-3 | [2] |
| Strength | **40% polymer in water** | Selected. Solutions are sold at 10–60%, but above 40% they are hard to pump [3] |
| Viscosity | At least 10 cP in a 15% solution at 25 °C | Flocculant entry in [2]. A second entry, for paper pigments, asks for at least 1,000 cP at 40% |
| Molar mass | 10⁵ to 10⁶ | [3]. Patent examples give weight averages of 344,000–589,000 [4, Table 1, col. 13] |
| Charge | One positive charge per monomer unit, or 6.2 mol/kg of polymer | *Calculated*, 1,000 / 161.67 |
| Nitrogen, dry | 8.66 ± 0.4% | [2]. Theory gives 8.66% (*calculated*) |
| Residual monomer | At most 1% of the polymer | [2] |
| Sodium chloride | 0.6% of the solution | *Calculated* in the [balance](#material-balance) |
| Uses | Water and sewage treatment, paper mill intake water | [5, 1:13–16; 2] |
| **Functional unit** | **1,000 kg of solution at the plant gate, with 400 kg of polymer** | Residual monomer is counted within the 400 kg. Packaging excluded |

## Routes and demonstrated scale

| Route | Demonstrated scale | Decision |
| --- | --- | --- |
| **PolyDADMAC, salt removed before polymerisation** | Polychemie, Pearlington, Mississippi. Permit of 2026: monomer limit 447 million lb/a, or **202,756 t/a** [1, p. 13]. Site running since 1998 [6, ¶39]. Actual output **OPEN** | **Reference** |
| PolyDADMAC, salt left in the product | 50 US gal reactor, 39 kg of monomer per batch (*calculated*) [5, 6:37–7:29]. Commercial use **OPEN** | Variant. No salt cake, but the product holds up to 12% salt [5, 8:9–10] |
| Cationic polyacrylamide, water-in-oil emulsion | 100 US gal reactor, 369 kg batch (*calculated*) [7, Example 16, col. 28]. SNF ran several emulsion lines at Riceboro, Georgia, in 2018 [8, p. 3]. Capacity **OPEN** | Not selected. The library makes neither monomer |
| Polyamine from dimethylamine and epichlorohydrin | Limit of 300 million lb/a, or 136,078 t/a, at Pearlington [1, p. 13]. Route inferred from the tank list [1, p. 8] | Not selected. Library feeds exist, so it could follow later |

**A permit limit is not output.** The permit also does not say whether the limit counts pure monomer or its solution.

### Other evidence of commercial scale

US companies report chemicals they make or import to EPA [9]. The polymer itself is not in the data, but the monomer is.

| | 2020 | 2021 | 2022 | 2023 |
| --- | ---: | ---: | ---: | ---: |
| DADMAC, US total made and imported, t | 45,000–227,000 | 45,000–227,000 | 45,000–227,000 | 45,000–227,000 |
| DADMAC made by Nalco at Garyville, Louisiana, t | 4,979 | 4,097 | 2,815 | 1,953 |

Values are converted from pounds. Polychemie also reports that it makes DADMAC but keeps its volume confidential. The data
do not state the route. World capacity by route is **OPEN**.

### The emulsion alternative in numbers

This is the main alternative, so we record its recipe [7, Example 16, col. 28]. Per 400 kg of polymer it
needs (*calculated*):

- 107 kg of acrylamide and 293 kg of the cationic monomer, as pure substances
- 347 kg of paraffinic oil
- 61 kg of surfactants
- 0.5 kg of azo initiators

The polymer is 29.5% of the batch. The oil leaves with the product, so it matters for any footprint.

## Boundary and process chain

**In:** allyl chloride, dimethylamine, 50% caustic soda, water, polymerisation aids, nitrogen, steam, electricity and
cooling.
**Out:** polyDADMAC solution, wet salt, two wastewaters, organic waste and treated vent gas.
**Outside:** production of the feeds, treatment of salt and wastewater, dilution and dosing at the user.

The equipment list of the Pearlington permit [1, p. 7] supports this chain. The permit does not give the order or the
conditions. The order is ours, and the conditions come from patents.

| Step | What happens | Reference value |
| --- | --- | --- |
| Wash | Water removes allyl alcohol and iron from the allyl chloride | 0.30 kg of water per kg [5, 6:40–42] |
| First reaction | Dimethylamine reacts with allyl chloride | 49–54 °C [5, 6:61–68] |
| Caustic addition | Caustic frees the amine, so a second allyl group can add. Salt precipitates | 54–60 °C [5, 7:1–10] |
| Stripping | Excess allyl chloride boils off and is kept for reuse | Up to 66 °C [5, 7:11–19] |
| Impurity stripping | Water is added and boiled off under vacuum. It takes allyl alcohol and allyldimethylamine with it | 60–66 °C, 120 mm Hg [5, 7:19–22] |
| Salt removal | Centrifuges take out solid salt | Units listed in [1, p. 7]. Liquor holds 63% monomer and 1% salt [10, 4:61–63] |
| Polymerisation | Persulfate is fed slowly under nitrogen | 80 °C at the start, then 90–100 °C, 346 min [4, 12:12–17] |
| Finishing | The batch is diluted, then metabisulfite is added | 90 °C, over 99% conversion [4, 12:17–23] |
| Blending | Water sets the strength | 40% polymer |

The overall reaction makes one mole of salt per mole of monomer:

2 C₃H₅Cl + (CH₃)₂NH + NaOH → C₈H₁₆NCl + NaCl + H₂O

**Purity matters more than yield.** Allyl alcohol stops growing chains. In one patent, polymer from unwashed allyl
chloride had an intrinsic viscosity of 0.05. Washing raised it to 0.28–0.31 [5, Table I, col. 8].

## What the patents show

### Pilot batch: allyl chloride use

A 50 US gal batch [5, 6:40–42, 6:61–7:15] gives these molar ratios (*calculated*):

| Stream | Charge, lb | Mol per mol of dimethylamine |
| --- | ---: | ---: |
| Dimethylamine | 24.1 | 1.000 |
| Sodium hydroxide, 51% solution | 42.1 | 1.004 |
| Allyl chloride charged | 104 | 2.542 |
| Allyl chloride recovered | about 20.5 | 0.501 |
| **Allyl chloride used** | 83.5 | **2.041** |

Theory needs 2.000 mol. The extra 2% covers washing losses, side reactions and vapour together. The patent does not report
a monomer yield.

### Laboratory batch: salt and monomer loss

A 25 mol batch gave 1,528 g of filtered salt and a filtrate with 63% DADMAC and 1% salt [10, 4:26–63]. The filtrate mass
is not given. **If the reaction was complete (ASSUMED):**

1. DADMAC made: 25 × 161.67 = 4,042 g. Liquor at 63%: 6,416 g.
2. Salt made: 25 × 58.44 = 1,461 g. Dissolved in the liquor at 1%: 64 g. Solid salt: 1,397 g.
3. Liquor held in the cake: 1,528 − 1,397 = 131 g, or **2.04% of the liquor**. The same share of monomer is lost.

**A check on water.** The patent equates 1,875 g of dimethylamine with 25 mol. Pure amine would weigh 1,127 g, so the feed
fits a 60% solution. The feeds and the reaction then supply 2,198 g of water, and the liquor would need 2,310 g. The gap
is 5%, before any water lost in stripping. So the figures fit only roughly.

## Material balance

All values are *calculated* per 1,000 kg of 40% solution.

**Basis**

- All dimethylamine becomes DADMAC (**ASSUMED**). The sensitivity table shows 95%.
- Dimethylamine is fed without water, as in the pilot batch.
- Allyl chloride use is 2.041 mol per mol, from the pilot batch.
- The salt cake keeps 2.04% of the liquor, from the laboratory batch.
- The pilot batch stripped 50 lb of water for 86.4 lb of DADMAC made (*calculated* at full yield), or 0.579 kg/kg.
- Polymerisation aids follow Example 1 of [4, Table 1, col. 12, and 12:14–20]. We leave out its diallylamine and acid,
  which serve a later cross-linking step.

**Main steps**

| Step | Calculation | Result |
| --- | --- | ---: |
| DADMAC made | 400 / (1 − 0.0204) | 408.3 kg |
| The same in moles | 408.3 / 161.67 | 2.526 kmol |
| Allyl chloride | 2.526 × 2.041 × 76.525 | 394.5 kg |
| Dimethylamine | 2.526 × 45.084 | 113.9 kg |
| Sodium hydroxide | 2.526 × 39.997 | 101.0 kg |
| Salt formed | 2.526 × 58.443 | 147.6 kg |
| Water formed | 2.526 × 18.015 | 45.5 kg |
| Liquor to polymerisation | 400 / 0.63 | 634.9 kg |

| Stream | In, kg | Out, kg |
| --- | ---: | ---: |
| Allyl chloride, net | 394.5 | |
| Dimethylamine | 113.9 | |
| Caustic soda, 50% | 202.0 | |
| Wash water | 119.5 | 119.5 |
| Water to the monomer section | 323.1 | |
| Water to dilute the polymer | 358.0 | |
| Ammonium persulfate | 4.6 | |
| Sodium metabisulfite | 2.0 | |
| EDTA, disodium salt | 0.5 | |
| **PolyDADMAC solution, 40%** | | **1,000.0** |
| Wet salt cake | | 154.4 |
| Water stripped with impurities | | 236.2 |
| Excess organics, as allyl chloride | | 8.0 |
| **Total** | **1,518.1** | **1,518.1** |

**The residual is zero by construction.** The water feeds and the organics are found by difference, so this checks the
arithmetic, not a plant.

- **The solution holds** 400.0 kg of polymer, 586.5 kg of water, 6.3 kg of salt and 7.1 kg of aids.
- **The cake holds** 141.3 kg of salt, 8.3 kg of DADMAC and 4.8 kg of water.
- **Allyl chloride also circulates.** The reactor is charged with 491.4 kg, and 96.9 kg is stripped and reused. The
  Pearlington permit lists waste tanks with unreacted allyl chloride [1, p. 9], so real reuse may be lower.
- **Fresh water** is 800.5 kg. Of this, 355.7 kg leaves as wastewater from washing and stripping.
- **Not included:** nitrogen, water for vent scrubbers and cleaning. All **OPEN**.

### Sensitivity

| Case | Allyl chloride, kg | Dimethylamine, kg | Caustic 50%, kg | Wet salt, kg | Stripped water, kg |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Reference** | **394.5** | **113.9** | **202.0** | **154.4** | **236.2** |
| 95% of dimethylamine becomes DADMAC | 415.3 | 119.9 | 212.7 | 162.1 | 236.2 |
| Cake washed, no monomer lost | 386.5 | 111.5 | 197.9 | 138.2 | 231.4 |
| Cake keeps 5% of the liquor | 406.8 | 117.4 | 208.3 | 178.9 | 243.6 |
| Exactly 2 mol of allyl chloride | 386.6 | 113.9 | 202.0 | 154.4 | 236.2 |
| Half the water stripped | 394.5 | 113.9 | 202.0 | 154.4 | 118.1 |

All changed inputs are **ASSUMED**. In the 95% case the salt is still counted as if all caustic had reacted.

**If the salt stays in,** 400 kg of polymer needs the feeds of the "no monomer lost" row and leaves no cake. At 30% polymer
the product weighs 1,333 kg and holds 10.8% salt (*calculated*). That is within the patent's 4–12% [5, 8:9–10].

## Energy

**No measured energy use was found for this product.** Total steam and electricity are **OPEN**.

| Item | GJ per tonne of solution | Basis |
| --- | ---: | --- |
| Evaporating the stripped water | 0.55 | 236.2 kg × 2,345 kJ/kg at 65 °C [11] |
| Evaporating excess allyl chloride | 0.03 | 96.9 kg × 346 kJ/kg, estimated with the Riedel method [11] |
| **Sum, heat delivered** | **0.59** | Before boiler and heat losses |
| Heating the batches | **OPEN** | Reaction heat may cover part of it |
| Electricity | **OPEN** | Stirring, centrifuges, vacuum, chilling and pumps |

The first two values add up to 0.59 before rounding.

**A rough comparison with the site.** The three gas boilers at Pearlington are rated at 63.6 million Btu/h together
[1, p. 7]. Running flat out all year, they would burn 588 TJ. Divided by the monomer limit, that is 2.9 GJ per tonne of
monomer, or 1.2 GJ per tonne of our solution. **This is not a measured value or an upper limit.** The boilers also serve
other products, and output below the limit would raise the figure.

**Both reactions release heat.** The pilot plant boiled water under vacuum to hold the temperature [5, 7:44–55]. In
another patent, a batch with 67% monomer, 20% salt and extra initiator ran away [12, Table 1, col. 6]. Heats of reaction
are **OPEN**, so cooling duty cannot be stated.

## Library interfaces

This brief changes none of these files.

| Interface | Use |
| --- | --- |
| `allyl-chloride-1` | **Main feed.** Its 18.3 kt/a would supply about 46 kt/a of solution (*calculated*). The product is 99.8% pure. Its allyl alcohol and iron contents are not modelled |
| `methylamines-1` | **Main feed.** It makes 35.2 kt/a of anhydrous dimethylamine (4.4 t/h for 8,000 h). The 46 kt/a plant would take 15% |
| `chlor-alkali-1` | **Main feed** of 50% caustic soda. It is also a possible user of the salt after purification, **OPEN** |
| `epichlorohydrin-1` | Feed for the polyamine route only |
| `utility-wwtp`, `wwtp-a2o`, `wwtp-mle` | Possible users. Doses for sludge or sewage are **OPEN** |
| [Brief for #925](925-coagulants-flocculants.md) | Anionic polyacrylamide powder, a different product |
| [#1146](https://github.com/ChemE-as-Code/process-library/issues/1146) | Polyacrylamide. The cationic emulsion belongs there |

**Suggested first capacity: 46 kt/a of solution** (**ASSUMED**), to match one `allyl-chloride-1` plant. That is 19 kt/a of
monomer, about 9% of the Pearlington limit.

## Limits and hazards

**Not assessed.** This is a starting list, not a hazard review.

**Residual monomer**

- **There is no acrylamide in this product**, because none is fed. The limits to meet are for DADMAC.
- **US, paper mill water:** at most 1% monomer in the polymer and a dose of at most 10 mg/L [2].
- **Australia, drinking water:** up to 10 mg/L of polymer, at most 2% monomer in the polymer, and at most 0.2 mg/L of
  monomer in the clarified water [3]. At 1% monomer and 10 mg/L, the monomer added is 0.1 mg/L (*calculated*).
- **US, drinking water:** the federal rule on polymer residues names acrylamide and epichlorohydrin, not DADMAC [13].
- **Europe:** the standard EN 1408 covers this product. We did not read it, so its limits are **OPEN**.

**Vents and waste**

- **Vents.** At Pearlington, the monomer reactors, the organics vessel and one water vessel vent to thermal oxidisers
  followed by scrubbers. One oxidiser must stay at 816 °C (1,500 °F) or hotter [1, pp. 15–16]. Emissions per tonne are
  **OPEN**.
- **Organic waste.** EPA classed the allyl chloride waste from this monomer process as ignitable hazardous waste
  [6, ¶45–46].
- **Salt.** The cake holds quaternary ammonium monomer, so it is not clean salt. Its treatment is **OPEN**.
- **Wastewater.** It carries allyl alcohol and allyldimethylamine [5, 4:16–21]. Loads and limits are **OPEN**.

**People and plant**

| Substance | US workplace limit, 8 h [14] | US process safety threshold [15] |
| --- | ---: | ---: |
| Allyl chloride | 1 ppm | 1,000 lb (454 kg) |
| Dimethylamine | 10 ppm | 2,500 lb (1,134 kg), anhydrous |
| Allyl alcohol, a by-product | 2 ppm | Not listed |

- **Pressure and fire.** Both main feeds are stored in pressurised tanks at Pearlington [1, p. 8].
- **Runaway polymerisation.** A model needs reaction heat, initiator feed rate and cooling failure cases.

## Open points

1. Yield of DADMAC on dimethylamine, and the by-products, from plant data.
2. Electricity, steam and cooling per tonne.
3. Heats of quaternisation and polymerisation.
4. What happens to the wet salt: washing, purification, sale or disposal.
5. How much stripped allyl chloride can be reused before impurities build up.
6. Whether water stripping at 0.58 kg/kg is typical. It sets most of the known heat demand.
7. Actual output at Pearlington, and whether its limit counts pure monomer or solution.
8. Viscosity and residual monomer of a 40% product made with this recipe. The patent measured a 20% solution with a little
   diallylamine in the polymer.
9. The limits in EN 1408, and doses for sewage and sludge.

**Priority: keep P3, but it is ready for a concept model.** The library already makes the three main feeds, the chemistry
is simple and the plant type is documented. Points 1 to 4 decide how far the results can be trusted.

## Source register

Read on 29 December 2026. Only facts were taken, restated in our own words. No text, table or figure is copied.

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | Mississippi Department of Environmental Quality, [Air permit 1000-00042, Polychemie Inc., Pearlington](https://opcgis.deq.state.ms.us/ensearchonline/get_doc.aspx?dt=finalp&id=1872852), issued 20 May 2024, modified 22 September 2026 | Equipment, limits, boilers, vents | State public record, no open licence stated. Facts only |
| 2 | [21 CFR 176.170](https://www.ecfr.gov/current/title-21/section-176.170), table in paragraph (a)(5), two entries for CAS 26062-79-3 | Product specification, dose | US regulation |
| 3 | National Health and Medical Research Council, [Australian Drinking Water Guidelines, polyDADMAC fact sheet](https://guidelines.nhmrc.gov.au/australian-drinking-water-guidelines/part-5/treatment-chemicals/polydiallyldimethylammonium-chloride), version 3.9 | Strength, molar mass, limits | Australian Government copyright. Licence not confirmed, facts only |
| 4 | [US 6,323,306 B1](https://patents.google.com/patent/US6323306B1/en), Preparation of water-soluble cross-linked cationic polymers, 2001 | Polymerisation recipe and conditions | US patent text, generally free of copyright under USPTO terms. Facts only |
| 5 | W. E. Hunter and T. P. Sieder, Nalco Chemical Company, [US 4,151,202](https://patents.google.com/patent/US4151202A/en), Preparation of diallyl dimethyl ammonium chloride and polydiallyl dimethyl ammonium chloride, 1979 | Pilot batch, washing, stripping, salt-containing variant | As source 4 |
| 6 | US EPA Region 4, [Consent agreement RCRA-04-2010-4008(b), Polychemie, Inc.](https://yosemite.epa.gov/oa/rhc/epaadmin.nsf/Filings/5673FB725F0D46D48525773C001B89FB/$File/CAFO.pdf), 2010 | Start year, waste class | US government document |
| 7 | [US 6,605,674 B1](https://patents.google.com/patent/US6605674B1/en), Structurally-modified polymer flocculants, 2003 | Emulsion recipe | As source 4 |
| 8 | Georgia Environmental Protection Division, [Application review TV-220387, SNF Riceboro](https://epd.georgia.gov/document/document/17900011narpdf/download), 2018 | Emulsion lines | State public record, facts only |
| 9 | US EPA, [2024 Chemical Data Reporting public data](https://www.epa.gov/chemical-data-reporting/access-cdr-data), CAS 7398-69-8 | US volumes, sites | US government data |
| 10 | [US 3,461,163](https://patents.google.com/patent/US3461163A/en), Synthesis of dimethyl diallyl ammonium chloride, 1969 | Salt cake, liquor composition | As source 4 |
| 11 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2: IAPWS-95 saturation functions, `Riedel`, molar masses | Heats of evaporation, molar masses | MIT |
| 12 | [US 5,248,744](https://patents.google.com/patent/US5248744A/en), Process of polymerizing diallyldialkyl ammonium compounds with azo catalyst, 1993 | Runaway batch | As source 4 |
| 13 | [40 CFR 141.111](https://www.ecfr.gov/current/title-40/section-141.111) | Drinking water polymer rule | US regulation |
| 14 | [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000), Table Z-1 | Workplace limits | US regulation |
| 15 | [29 CFR 1910.119](https://www.ecfr.gov/current/title-29/section-1910.119), Appendix A | Process safety thresholds | US regulation |

**Not used for any value:**

- Ullmann, [Flocculants](https://doi.org/10.1002/14356007), and Kirk-Othmer,
  [Flocculating Agents](https://doi.org/10.1002/0471238961): discovery pointers from the issue.
- *Handbook of Industrial Water Soluble Polymers*, the PDF linked in the issue. We found no open licence and did not open
  it.
- Trade pages that state Chinese capacities. We saw them only as search results and could not check them.
