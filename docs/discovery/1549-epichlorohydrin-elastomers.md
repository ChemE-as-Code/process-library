# Epichlorohydrin elastomers (CO, ECO, GECO)

Sourcing brief for [#1549](https://github.com/ChemE-as-Code/process-library/issues/1549), under [#306](https://github.com/ChemE-as-Code/process-library/issues/306) and [#174](https://github.com/ChemE-as-Code/process-library/issues/174). P3 candidate. Calculation maturity and review are **not assessed**. No process ID is reserved and no design is approved.

Letters in square brackets refer to the [source register](#source-register). **ASSUMED** marks a value chosen here, **OPEN** a value nobody has sourced yet, and *calculated* our own arithmetic. ECH is epichlorohydrin, EO ethylene oxide and AGE allyl glycidyl ether.

## Decision

**Reference: the 1:1 copolymer of epichlorohydrin and ethylene oxide (ECO), made by continuous ring-opening polymerisation in toluene in a stirred, back-mixed reactor, over triethylaluminium reacted with water and acetylacetone. The rubber is stabilised, steam-stripped to crumb, dewatered, dried and baled.**

- **Why ECO.** It is the grade for which the open sources describe the commercial composition and flow scheme [D, pp. 111–116]. Both monomers have a producer in this library. AGE, needed for GECO, has none.
- **Why this catalyst.** EPA describes the one US plant as typically using a trialkylaluminium, water and acetylacetone, with toluene as the usual solvent [E, p. 20]. One patent calls the chelating agent essential for the ECH–EO copolymer but optional for the homopolymer [B, col. 3, l. 9–13].
- **Market share did not decide it.** No open split between CO, ECO and GECO was found, so it stays **OPEN**.

**The main uncertainty is single-pass monomer conversion.** EO reacts several times faster than ECH, so the reactor must hold a large excess of ECH, which is then recovered with the toluene. No source gives the single-pass conversion of a commercial ECO reactor. At the 60% assumed here, 0.67 t of unreacted monomer and 6.6 t of toluene leave the reactor per tonne of rubber. With nearly ideal recovery (**ASSUMED**) almost all of it returns, and fresh monomer is only about 1.0 t.

## Grades

| Grade | Composition used here | Role |
| --- | --- | --- |
| **ECO** | 50 mol% ECH, 50 mol% EO, or 67.7 wt% ECH and 26.0 wt% chlorine (*calculated*). The 1:1 ratio is from D, p. 114. A commercial grade is reported at about 68 wt% ECH [B, col. 14, l. 59–61] | **Reference** |
| GECO | 40 mol% ECH, 56 mol% EO, 4 mol% AGE [C, col. 18, l. 13–19], or 55.9, 37.2 and 6.9 wt% (*calculated*) | First variant. AGE leaves a double bond in the side chain, so it can be cured with sulfur [A, col. 19–20, Ex. 61] |
| CO | ECH only, 38.3 wt% chlorine (*calculated*) | Variant. No comonomer balance |
| ECH–AGE copolymer | 6.7 wt% AGE in one laboratory case [A, Ex. 38] | Variant, not developed here |
| GPO (propylene oxide with AGE) | 92 wt% propylene oxide, 8 wt% AGE in one case [A, col. 19–20, Ex. 67] | Historical variant named in #1549. Contains no ECH, so outside this process |

Mooney viscosity, ash, moisture and residual monomer limits of the reference grade are **OPEN**. The GECO of C had a Mooney viscosity of 60 [C, col. 18, l. 19–20].

## Evidence from the open literature

No source covers the commercial ECO process from end to end. Each case below matches it only in part.

| Case | Feed and solvent | Conditions | Result | Differs from the reference in |
| --- | --- | --- | --- | --- |
| **A, Ex. 55** (col. 17–20, Tables VI, VII) | ECH:EO 9:1 by weight, 10 parts in 40 of toluene | 30 °C, 27 h. Per mol of Al: 0.5 water, 0.5 acetylacetone | 19% conversion, rubber with 60 wt% ECH | Batch, cold, low conversion |
| **A, Ex. 61** (same tables) | ECH:EO:AGE 8:1:1, same dilution | Same | 12% conversion, 59:34:7 by weight | Same, and a terpolymer |
| **B, Ex. 5 and 6** (col. 13, l. 1–62) | 15 or 20 wt% ECH in the monomers, toluene–heptane | Continuous, 75 US gal reactor, 110 °C, 20 psig, 2.5 h target residence time, 0.25 mol acetylacetone per mol Al | 85 and 88% conversion | EO-rich, semicrystalline polymer, made as a slurry |
| **B, Ex. 2D–2F** (col. 11, Table II) | ECH:EO 1:1 by weight, 45 g in 505 g of toluene | 110 °C, 3 h, 0.07 to 0.75 mol acetylacetone per mol Al | 23 to 68% conversion, 18 to 34 wt% ECH | Batch bottles, too little ECH |
| **C, Production Ex. 1–2** (col. 17, l. 42 – col. 18, l. 20) | 223.5 ECH, 27.5 AGE and 149 EO in 2,887 parts of toluene. Most of the EO is fed over 5 h | 50 °C. Triisobutylaluminium with **phosphoric acid**, in 11 doses | 400 parts of rubber from 400 of monomer | Semi-batch, GECO, another catalyst |

Case C is the most complete and its product composition matches its charge. Use it to check a GECO model. It cannot support the ECO conversion, because its catalyst and mode differ.

### How much faster does ethylene oxide react?

EPA's contractor gives about seven times [D, p. 115]. We checked this against the patents by integrating the ratio of the two rates over each batch:

- *k* = ln(EO charged / EO left) ÷ ln(ECH charged / ECH left), *calculated* from conversion and polymer composition.

| Data | Temperature | *k* |
| --- | ---: | ---: |
| A, Ex. 54, 55, 61 | 30 °C | 7.8, 10.5, 5.7 |
| B, Tables I and II, twelve bottles | 110 °C | 3.3–6.4 |
| B, Ex. 6, continuous, as a back-mixed reactor | 110 °C | 2.4 (2.0–2.9 for ±0.5 wt% in the polymer) |

- **Seven is reasonable at 30 °C and probably high at 110 °C.** The reference uses 7, the only value stated for the commercial product. The balance also shows 3.5.
- Bottles 1B and 2C are left out: their polymer would contain more EO than was charged. Example 5 gives 1.0–1.6, too sensitive to rounding to use.
- **AGE reacts at about the rate of ECH**: its value from A, Ex. 61 is 0.95. A GECO reactor therefore also carries unreacted AGE.
- D contradicts itself on the starting monomer mixture for the 1:1 product: 94% ECH on p. 114, 96% on p. 115, without stating the basis. With *k* = 7 the liquid must hold 87.5 mol% or **93.6 wt% ECH** (*calculated*), which agrees with 94 by weight.

That figure is the liquid **in the reactor**. In a back-mixed reactor the feed is leaner in ECH, because EO is used up faster.

## Boundary and basis

| Item | Reference value | Status |
| --- | --- | --- |
| Functional unit | 1 t of dry ECO in the bale, additive-free basis | ASSUMED |
| Capacity | 8,500 t/y, 8,000 h/y | ASSUMED; equals the 1991 capacity of the one US plant, Zeon in Mississippi [G, Table 2-7]. Current capacities are OPEN |
| Site | Generic, no country | ASSUMED |
| Catalyst | Triethylaluminium, 2.3 wt% of the monomer charged, or **5.4 g Al per kg** | A, Ex. 55, taken over as ASSUMED |
| Al : water : acetylacetone | 1 : 0.5 : 0.5 mol | A, Ex. 55. D gives 1 : 0.6 : 1 [p. 112] |
| Solvent | Toluene | D, p. 115; E, p. 20 |
| Polymer in the reactor outlet | 12 wt% | ASSUMED; C ends at 11.9 wt% (*calculated*) |
| Monomer in the total feed | 20.0 wt% | *Calculated*. A used 20 wt% before catalyst solution; B's pilot fed 24 wt% (*calculated*) |
| Temperature | 110 °C | B, Ex. 5, ASSUMED to transfer. C prefers 40–130 °C [col. 4, l. 30–32], A −30 to 100 °C [col. 5, l. 30–32] |
| Pressure | 20 psig, about 240 kPa(a) | B, Ex. 5, ASSUMED to transfer |
| Residence time | 2.5 h | B, Ex. 5, ASSUMED to transfer. An ECH-rich mixture probably needs longer |
| Single-pass monomer conversion | 60% by weight of the ECH and EO entering the reactor, recycle included | **ASSUMED** |
| Recovery of unreacted monomer and toluene | Everything except the reported air emissions | **ASSUMED**, ideal; see [recycle balance](#recycle-balance) |
| Short-stop | Water | C, col. 18, l. 5–6; B uses isopropanol |
| Stabiliser | Hindered phenol, 0.3 wt% of the rubber | B, col. 10, l. 35–38; C used 0.56 wt% of a thiobisphenol (*calculated*) |

At 0.87 t/m³ (ASSUMED) the outlet flow is 10.2 m³/h and the liquid volume about 25 m³ (*calculated*).

- **In:** ECH, EO, triethylaluminium solution, acetylacetone, toluene make-up, short-stop water, stabiliser, caustic if used, nitrogen, steam, power, cooling water.
- **Inside:** feed drying, catalyst preparation, polymerisation, short-stop, stabilising, coagulation and stripping, solvent and monomer recovery, crumb dewatering, drying, baling, vent and wastewater pretreatment.
- **Out:** baled rubber gum, solvent purge, wastewater, aluminium residue, vent gas.
- **The boundary ends at the dried, baled gum.** Compounding and curing, with their hydrogen chloride and acid acceptors, belong to [#1231](https://github.com/ChemE-as-Code/process-library/issues/1231).

## Selected process

1. **Dry the feeds.** Water sets the catalyst's activity, so uncontrolled moisture changes the recipe. In A, Ex. 9, conversion was 82–89% at 0.5–0.7 mol water per mol Al, but 37% at 0.1 and at 1.0 [A, col. 7–8, Table II].
2. **Prepare the catalyst.** React the triethylaluminium with acetylacetone and water under nitrogen, in solution with an ether present. The ethane formed must be vented.
3. **Polymerise.** Feed toluene, monomers and catalyst to the stirred reactor. B removed heat through a jacket and a reflux condenser [B, col. 13, l. 8–10].
4. **Stop and stabilise.** Add water and then the hindered phenol, before the solvent is removed.
5. **Coagulate and strip.** Steam drives off toluene and monomer and leaves crumb in water. E describes hot caustic in the coagulation tank and distillation of the condensed overheads for return to storage [E, p. 20].
6. **Recover.** Decant the overheads, dry the organic layer, purge lights and heavies, and return the rest.
7. **Finish.** Screen, press, dry and bale. E lists a press, shaker screen and tunnel dryer at the US plant. [Synthetic rubber finishing](1524-rubber-finishing.md) covers these steps.

**One statement in E is not followed.** It says that the rubber is cross-linked in the coagulation tank and releases hydrogen chloride there [E, p. 20]. D places the same reaction in the customer's curing step [D, pp. 114–115], and a cross-linked gum could not be compounded. The caustic is therefore treated as optional, and its amount is **OPEN**.

## Balance per tonne of ECO

*Calculated.* Molar masses, g/mol: ECH 92.524, EO 44.053, triethylaluminium 114.168, acetylacetone 100.116, water 18.015. **ASSUMED:** ring-opening is the only reaction and no polymer is lost.

### Reactor, single pass

These are **gross** flows: each reactor inlet is fresh feed plus recycle. They are not purchases.

- *n* C3H5ClO + *n* C2H4O → (C3H5ClO)*n*(C2H4O)*n*, no by-product

1. Rubber: 1,000 / (92.524 + 44.053) = 7.322 kmol of each unit, so 677.4 kg ECH and 322.6 kg EO.
2. Gross monomer to the reactor at 60% single-pass conversion: 1,000 / 0.60 = 1,666.7 kg, of which 666.7 kg leaves unreacted.
3. The unreacted part has the composition of the reactor liquid, 93.6 wt% ECH: 624.2 kg ECH and 42.5 kg EO.
4. Catalyst: 0.023 × 1,666.7 = 38.3 kg of triethylaluminium, or 0.336 kmol and 9.06 kg of aluminium. Acetylacetone and water at 0.5 mol each: 16.8 and 3.0 kg.
5. The library's triethylaluminium comes in paraffin, 225 kg in 395 kg of solution: 38.3 × 170 / 225 = 29.0 kg of paraffin.
6. Reactor outlet: 1,000 / 0.12 = 8,333.3 kg. Toluene is the remainder, 6,579.5 kg.

| Reactor in, fresh plus recycle | kg | Reactor out | kg |
| --- | ---: | --- | ---: |
| Epichlorohydrin | 1,301.7 | ECO rubber | 1,000.0 |
| Ethylene oxide | 365.0 | Unreacted epichlorohydrin | 624.2 |
| Triethylaluminium | 38.3 | Unreacted ethylene oxide | 42.5 |
| Paraffin carrier | 29.0 | Catalyst, chelate, water and ethane | 58.2 |
| Acetylacetone and water | 19.8 | Paraffin | 29.0 |
| Toluene | 6,579.5 | Toluene | 6,579.5 |
| **Total** | **8,333.3** | **Total** | **8,333.3** |

Totals may differ in the last digit through rounding. Ethane formed in catalyst preparation is counted in the outlet, though in practice it is vented first.

Per pass, ECH is converted by 52% and EO by 88%. The monomer entering the reactor is 78.1 wt% ECH; the fresh monomer is 67.7 wt%, like the rubber.

### Recycle balance

Terms, per tonne of rubber at steady state:

- **Gross circulation:** what enters the reactor, fresh plus recycled.
- **Recovered:** unreacted monomer and toluene returned to the reactor.
- **Loss:** what leaves the recycle loop other than as rubber.
- **Fresh make-up:** what must be bought. Fresh = consumed + loss, and also gross − recovered.

| kg/t rubber | Gross to reactor | Consumed | Leaves reactor | Loss | Recovered | Fresh make-up |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Epichlorohydrin | 1,301.7 | 677.4 | 624.2 | 0.1 | 624.1 | **677.6** |
| Ethylene oxide | 365.0 | 322.6 | 42.5 | 0.0 | 42.5 | **322.6** |
| *Monomers, sum* | *1,666.7* | *1,000.0* | *666.7* | *0.1* | *666.6* | *1,000.1* |
| Toluene | 6,579.5 | 0.0 | 6,579.5 | 11.2 | 6,568.3 | **11.2** |
| **Total** | **8,246.2** | **1,000.0** | **7,246.2** | **11.3** | **7,234.9** | **1,011.3** |

The table is rounded from unrounded values: the ECH line is 677.45 consumed + 0.11 lost = 677.56 fresh.

- **The losses are only the air emissions** of the US plant, from the [table below](#solvent-and-monomer-recovery). F reports ECH and EO together; all of it is put on ECH (**ASSUMED**).
- **All other recovery is ideal (ASSUMED).** Losses to the paraffin purge, wastewater, sludge, hydrolysis and the gum are set to zero because no source quantifies them. The fresh figures are therefore **lower bounds**. The toluene recovery implied, 99.83%, is a result of this assumption and not plant evidence.
- **Two different conversions.** 60% is per pass. Over the whole plant, recycle included, 1,000.0 of 1,000.1 kg of fresh monomer ends in the rubber, about 99.99%. That is the ideal limit, not a forecast.
- **Each 1% not recovered** adds 65.8 kg of toluene, 6.2 kg of ECH and 0.4 kg of EO to both the loss and the make-up. One percent of toluene is already six times the reported emission.
- **Catalyst and carrier are not recycled.** The 58.2 kg of catalyst ingredients and 29.0 kg of paraffin are fresh each pass and leave as residue, ethane and purge. The purge is taken as free of toluene (**ASSUMED**).

**Plant check:** fresh in = 1,011.32 + 58.16 + 28.96 = 1,098.44 kg. Out = 1,000.00 rubber + 11.32 loss + 58.16 catalyst products + 28.96 paraffin = 1,098.44 kg. Short-stop and hydrolysis water, stabiliser, caustic and steam are left out of both sides.

**At 8,500 t/y**, fresh ECH is 5,759 t, fresh EO 2,742 t and fresh toluene 95 t, while about 55,900 t of toluene passes through the reactor.

### Effect of the open numbers

| Single-pass conversion | *k* | Gross ECH | Recovered ECH | Gross EO | Recovered EO | Gross toluene | Recovered toluene | Al, fresh |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 40% | 7 | 2,081.9 | 1,404.4 | 418.1 | 95.5 | 5,702.6 | 5,691.4 | 13.6 |
| **60%** | **7** | **1,301.7** | **624.1** | **365.0** | **42.5** | **6,579.5** | **6,568.3** | **9.1** |
| 60% | 3.5 | 1,264.3 | 586.7 | 402.4 | 79.8 | 6,579.5 | 6,568.3 | 9.1 |
| 80% | 7 | 911.5 | 234.0 | 338.5 | 15.9 | 7,018.0 | 7,006.8 | 6.8 |

All in kg/t rubber, at 12 wt% polymer in the outlet and the same fixed losses. **Fresh make-up is the same in every row:** 677.6 ECH, 322.6 EO and 11.2 toluene. Conversion changes the size of the recycle, not the purchase, as long as recovery is ideal. With real losses, which grow with the recycle, low conversion would also cost feed. Catalyst does change, because it is dosed on gross monomer and used once.

At 15 wt% polymer the gross toluene falls to 4,913 kg; at 10 wt% it rises to 8,246 kg. **Single-pass conversion sets the monomer recycle, and solution viscosity sets the solvent recycle.**

**GECO.** C reached complete conversion in one batch, so there is no monomer recycle. One tonne then needs 559 kg ECH, 372 kg EO and 69 kg AGE.

### Catalyst residue

The catalyst is used once. After full hydrolysis, from 0.336 kmol of aluminium (*calculated*):

| Item | kg/t rubber |
| --- | ---: |
| Ethane, 3 mol per mol Al | 30.3 |
| Aluminium hydroxide, if washed out | 26.2 |
| Alumina equivalent, if left in the rubber | 17.1, or about 1.7 wt% |

- **Ethane is a process stream, not a trace.** Half of it leaves during catalyst preparation, if the water and acetylacetone react fully. It needs a flare or fuel-gas route.
- **Removal is OPEN.** A washed laboratory polymers with dilute hydrogen chloride [A, col. 6, l. 39–47]. C removed only water after stripping and names no ash. No source says whether plants wash out the aluminium or leave it in the gum.
- **The loading is uncertain by a factor of about five.** Published runs span 3.0 g Al per kg monomer (C) to 14.2 g (B, Ex. 1A), all *calculated*. A later design should aim for the low end.
- **The paraffin carrier builds up in the toluene.** The 29.0 kg/t must leave in a heavies purge, unless the alkyl is bought neat or in toluene. The toluene that leaves with it is **OPEN** and set to zero in the balance.

### Solvent and monomer recovery

- **ECH can return with the toluene.** They boil at about 118 and 111 °C, so separating them would be costly and is not needed. The recycle must be analysed and the fresh ECH adjusted. E confirms that recovered monomer and solvent return to storage, without a recovery figure [E, p. 20]. EO boils at about 11 °C and leaves with the lights, where it needs its own condenser or absorber.
- **Steam.** Toluene and water boil together at 84 °C at 101.3 kPa. The vapour carries 0.24 kg of steam per kg of toluene, and evaporating the toluene condenses another 0.17 kg. The stripper evaporates the gross outlet flow, not the make-up. For 7.2 t of toluene and ECH, treated as toluene, this is **about 3.0 t of steam per tonne of rubber**. It is a lower bound: heating, polymer effects and distillation are not included.
- **Dry the recycle.** Water at the decanter would otherwise reach the catalyst.

**Losses.** Only one US plant reported data. The rates divide by its 1991 capacity of 8,500 t/y, since its production is not published. If it ran below that, the true rates were higher.

| Evidence | Reported | Per tonne (*calculated*) |
| --- | ---: | ---: |
| Toluene emitted, 2008 rule proposal [F, p. 60437] | 105 short tons/y, 99% of all hazardous air pollutants | **11.2 kg** |
| ECH and EO together, same source | the other 1% | about 0.1 kg |
| All hazardous air pollutants, 1995 [E, baseline tables] | 161.2 Mg/y | 19.0 kg |
| — equipment leaks | 127.2 Mg/y | 15.0 kg |
| — process vents, nearly all from the finishing end | 17.2 Mg/y | 2.0 kg |
| — storage | 10.1 Mg/y | 1.2 kg |
| — wastewater | 6.7 Mg/y | 0.8 kg |

- **The recycle balance uses 11.2 kg/t of toluene and 0.1 kg/t of ECH from F.** They count air emissions only. Losses to purge, wastewater, sludge and product come on top and are **OPEN**.
- The two sources disagree on where the losses arise: mostly leaks in 1995, about 75% back-end vents in 2008.
- US rules cap the back-end emissions of this rubber at 51 Mg/y divided by the 2009 production [H]. At 8,500 t/y that would be 6.0 kg/t.
- ECH losses by hydrolysis are **OPEN**. They are not in these figures and are set to zero in the balance.

**Chlorinated effluent.** Wastewater from coagulation, recovery and dewatering contains unreacted monomer and toluene [E, p. 20]. ECH that hydrolyses adds chloride and chlorinated or polyol organics. Each kilogram that loses all its chlorine gives 0.38 kg of chloride (*calculated*). Strip the water before any caustic contact and before biological treatment.

## Overlap and supply in this library

A text search of `coverage.yaml`, `chemicals/chemicals.yaml`, `processes/` and the other briefs found no epichlorohydrin elastomer. AGE appears nowhere as a product.

| Item | Boundary against it |
| --- | --- |
| `epichlorohydrin-1` ([#1119](https://github.com/ChemE-as-Code/process-library/issues/1119)) | **Main feed: epichlorohydrin**, above 99.9 wt%. The fresh demand is about 12% of its 50 kt/y. Its water content must be checked against the catalyst recipe. |
| `ethylene-oxide-1` | **Second feed: high-purity ethylene oxide**, 99.998 wt%. The fresh demand is about 1.7% of its 160 kt/y. |
| `triethylaluminium-1` ([#1432](https://github.com/ChemE-as-Code/process-library/issues/1432)) | **Catalyst precursor: triethylaluminium**, about 57 wt% in paraffin. The demand, 326 t/y, is about 18% of its 1.8 kt/y. See the paraffin note above. |
| Allyl glycidyl ether | **Purchased speciality, no library producer.** Only GECO needs it, 69 kg/t. It is an allyl derivative; [#1428](https://github.com/ChemE-as-Code/process-library/issues/1428) covers the chloride. |
| Toluene | Fresh make-up only, at least 11.2 kg/t. `btx-1` makes it as a co-product at 99.88 wt%. |
| Acetylacetone, stabiliser | Listed or purchased, with no process here. |
| `polybutadiene-1`, [rubber finishing brief](1524-rubber-finishing.md) | **Reusable pattern** for stripping, dewatering, drying and baling. The solvent is hexane there, so its steam figure and splits do not transfer. |
| [#1134](https://github.com/ChemE-as-Code/process-library/issues/1134), [#1339](https://github.com/ChemE-as-Code/process-library/issues/1339), [HNBR brief](1552-hnbr.md) | Other oil-resistant rubbers. **No overlap** in chemistry. |

## Hazards

- **Ethylene oxide.** Flammable, reactive and toxic. The US limit is 1 ppm over 8 h [J]. Keep the unreacted inventory low and out of the vent header.
- **Epichlorohydrin.** Toxic through the skin, mutagenic in tests, with evidence of cancer in rats [D, executive summary]. The US limit is 5 ppm, with a skin notation [J]. In 1977 most workers at one plant were below 0.1 ppm, and three operators near the reactors averaged 0.2 ppm [D, p. 144].
- **Allyl glycidyl ether** (GECO only). The US ceiling is 10 ppm [J].
- **Triethylaluminium.** Ignites in air and reacts violently with water, yet the recipe adds water to it. Dose slowly, in solution, with cooling and an ethane vent.
- **Runaway.** Ring-opening is strongly exothermic, and the solution becomes viscous, which weakens heat transfer. The heat of polymerisation is **OPEN**.
- **Residual ECH in the gum.** D expects a significant amount but gives no figure [D, p. 116].
- **Materials.** Wet chloride at coagulation temperature threatens stainless steel. The choice is **OPEN**.

Statements without a source key are our engineering judgement for a later hazard study.

## Open questions

1. What single-pass conversion and residence time does a commercial ECO reactor run at? A continuous run with an ECH-rich feed is needed.
2. What is *k* at the chosen temperature and composition?
3. Is the aluminium washed out or left in the gum, and what ash do buyers accept?
4. How fast does the catalyst lose activity? No source gives a life or a rate law.
5. How much toluene, ECH and EO is really recovered, and how much is lost to purge, water, hydrolysis and product?
6. How is the crumb devolatilised and dried, and to what residual ECH, toluene and moisture?
7. What solids content is workable at reactor viscosity?
8. Steam, power and cooling per tonne: no plant figure was found.
9. Which property data? Treat the rubber as a non-volatile component. Toluene–water–ECH needs an activity model with two liquid phases, such as NRTL (a suggestion). `epichlorohydrin-1` records that Peng–Robinson does not reproduce the ECH–water azeotrope.
10. Who produces each grade today, and at what capacity? D reports 24 million lb/y (about 10,900 t/y) each for Hercules and Goodrich [D, p. 111], but also 11 million lb/y for Hercules [D, p. 29].

## Weakest numbers

1. **Single-pass conversion, 60%.** ASSUMED, between B's bottle and pilot runs, none of which made this rubber.
2. **Temperature and residence time.** From an EO-rich slurry process.
3. **Catalyst loading.** From a cold laboratory run with 19% conversion.
4. **Recovery and losses.** Recovery is ideal by assumption, so fresh make-up is a lower bound. The emissions and the capacity behind the losses are from different years.

## Next deliverable

One block flow diagram of the ECO route, from drying of the feeds to baled gum, with the reactor and recycle balances above as its stream table. It should show fresh feed, recycle and losses as separate streams, carry two single-pass conversion cases, 40% and 80%, and show the ethane vent, the paraffin purge and the aluminium residue as open streams. First confirm the grade, the 8,500 t/y and the end of the boundary at the gum. No benchmark plant data beyond the emission figures were found. Acceptance of this brief and Project updates remain with the maintainers. No automatic progression to 3D.

## Source register

Patents were read as page scans for every value cited. They are cited by column and line, which are accurate to a line or two.

| Key | Source | Read status and use |
| --- | --- | --- |
| A | [US 3,219,591](https://patents.google.com/patent/US3219591A/en), Organoaluminum oxide catalyst composition | Tables I, II, VI, VII and their text read. Catalyst recipe, copolymer cases |
| B | [US 4,931,506](https://patents.google.com/patent/US4931506A/en), ethylene oxide–epihalohydrin copolymer as antistatic additive | Background and Examples 1–7 read. Continuous pilot run, bottle runs |
| C | [US 9,771,454 B2](https://patents.google.com/patent/US9771454B2/en), Method of production of polyether rubber | Polymerisation text and Production Examples 1–2 read. GECO case, work-up |
| D | [Assessment of Epichlorohydrin Uses, Occupational Exposure and Releases](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=9101ILH1.TXT), Dynamac for US EPA, final draft, July 1984 | Elastomer sections read as text; the figure was not viewed. EPA had not formally released it. Its process facts come second-hand from an encyclopedia article by the inventor, and it calls its flow scheme only "likely" |
| E | [EPA-453/R-95-005a](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=2000WLNG.TXT), emissions from elastomer manufacturing, May 1995 | Process description (pp. 20–22) and baseline emission tables (Tables 1, 2, 3 and 5 of the baseline emissions memorandum) read as text |
| F | [73 FR 60432](https://www.govinfo.gov/content/pkg/FR-2008-10-10/html/E8-23373.htm), 10 October 2008 | Epichlorohydrin elastomer passages read |
| G | [Economic Impact Analysis, Polymers and Resins Group I](https://www.epa.gov/sites/default/files/2020-07/documents/polymers-resins-1_neshap_final_01-1995.pdf), US EPA | Table 2-7 read. 1991 capacity |
| H | [40 CFR 63.494(a)(4)(ii)](https://www.ecfr.gov/current/title-40/section-63.494) | Read. Back-end emission limit |
| J | [29 CFR 1910.1000, Table Z-1](https://www.ecfr.gov/current/title-29/section-1910.1000) and [1910.1047](https://www.ecfr.gov/current/title-29/section-1910.1047) | Exposure limits read |
| K | [Ullmann's, Rubber, 6. Synthesis by Radical and Other Mechanisms](https://doi.org/10.1002/14356007.o23_o03), section 2, pp. 5–7 | **Not accessed** for this brief; known only through the scope note in #1549. No value taken from it |

Normal boiling points, vapour pressures and the heat of vaporisation of toluene come from the open-source `thermo` Python package (MIT licence). Library facts come from the `process.yaml` files of the named processes.

D to H and J are published by the US government; A to C are US patents. Facts are restated in our own words with their source, and all balances are our own calculations. No text, table, figure or licensed-database value is reproduced. The patents' legal status and freedom to operate were not checked.
