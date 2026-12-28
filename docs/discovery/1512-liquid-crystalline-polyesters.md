# Liquid crystalline polyesters: HBA/HNA copolyester by acetylation and melt acidolysis

Discovery brief for [#1512](https://github.com/ChemE-as-Code/process-library/issues/1512), under #306 and #174. Priority P3. The candidate name `liquid-crystal-polyester-1` is not reserved, no folder or dataset is created, and calculation maturity and review are **not assessed**. Sources read on 2026-12-28; numbers in brackets refer to the [source register](#source-register).

**Proposed decision:** model the copolyester of 4-hydroxybenzoic acid (HBA) and 6-hydroxy-2-naphthoic acid (HNA) at a molar ratio of 73:27, the Vectra type. The monomers are acetylated with acetic anhydride and polymerised in the melt while acetic acid distils off. The product gate is unfilled pellets.

Three findings matter most:

- **Almost as much acetic acid leaves as polymer.** The reference batch forms about 0.95 t of acetic acid per tonne of pellets and takes 0.85 t of acetic anhydride (calculated from [1]). What happens to the acid will shape any footprint.
- **Good batch data are open.** A 1997 patent gives the charges, temperatures and yield of a batch of about 2.9 t of polymer [1].
- **HNA has no source in the library.** HBA has only a design brief. An inventory would have a gap for about 0.4 t of HNA per tonne of resin.

## Choice of grade

| Criterion | **HBA/HNA (Vectra type)** | HBA/biphenol/terephthalic acid (Xydar type) |
|---|---|---|
| Monomers | Two, both self-condensing, so the balance of acid and hydroxyl groups is built in | Three or more; diol and diacid must match |
| Finishing | Can finish in the melt under vacuum [1, 2] | Patent example finishes in the solid state [3, Ex. 1] |
| Final melt temperature | 325 °C [1] | 320 °C for the prepolymer, then up to 335 °C as a solid [3, Ex. 1] |
| Open data at scale | Batch of about 2.9 t [1] | Kilogram-scale example [3] |
| Feed gap | HNA | 4,4'-Biphenol |
| **Decision** | **Reference grade** | **Named variant** |

The melting point depends on the ratio. Laboratory polymers melted at about 302 °C with 75 mol% HBA, 275 °C with 70 mol% and 245 °C with 60 mol% [4, Ex. I to III]. The production batch at 73 to 74 mol% melted at 280 to 288 °C [1]. Loss of HBA during the batch therefore shifts the product, not only the yield.

**Variant with solid-state finishing.** One example charges 70 mol% HBA with 15 mol% each of biphenol and terephthalic acid, and 1.10 mol of anhydride per mole of hydroxyl [3, Ex. 1]. The prepolymer is taken to 320 °C, cooled and ground. Under nitrogen it is heated to 250 °C in 1 h and to 335 °C in 5 h, then held for 3 h. At perfect yield, one tonne needs 735 kg of HBA, 212 kg of biphenol, 189 kg of terephthalic acid and 854 kg of anhydride at that ratio, and gives 913 kg of acetic acid (calculated). The variant adds a grinder, a solid-state reactor and a nitrogen loop.

## Route alternatives

| Route | By-product | Evidence | Decision |
|---|---|---|---|
| **Acetylation, then melt acidolysis** | Acetic acid | Described as the industrial procedure in an open review [5]; 2.9 t batch [1] | **Reference** |
| Direct esterification of the hydroxy acids | Water, 135 kg/t (calculated) | Tin catalyst at 300 to 320 °C collected 94 % of the theoretical water in the laboratory. Without catalyst, much HBA was lost as phenol and carbon dioxide [6] | Not selected: no evidence of industrial use found |
| Phenyl esters, or diphenyl carbonate in place of the anhydride | Phenol; carbon dioxide with the carbonate | Laboratory examples for biphenol and hydroquinone grades [7, 8] | Not selected. For HBA/HNA, the carbonate route would need 1.60 t of carbonate and return 1.41 t of phenol per tonne (calculated) |
| Acid chlorides, interfacial or in solution | Hydrogen chloride or salt | Described below 50 °C with a chlorinated or aromatic solvent, for a different aromatic polyester [9] | Not selected: solvent and chloride burden, no evidence for this grade |
| Suspension in an inert liquid | Acetic acid | Slurry operation in paraffin or mineral oil is named in a patent [10] | Not selected: adds solvent recovery |

"Not industrial" for the last four rests on the issue text and on finding no plant evidence. It is not a sourced market statement.

## Overlap with the library

**No process or open activity covers a liquid crystalline polyester.** Searched by name in `coverage.yaml`, `chemicals/`, `processes/` and `lci/`. The only record is a row of the open-LCI candidate list, `liquid-crystal-polymer` in `lci/open/coverage/candidates.yaml`. It carries an ASSUMED volume of 0.01 Mt/a. One producer alone states about 0.02 Mt/a of capacity [11], so that row looks low and should be checked separately.

| Entry or issue | Relation | State today |
|---|---|---|
| `4-hydroxybenzoic-acid-1` | Supplies HBA; its coverage note names #1512 as the consumer | Design brief only, 10 kt/a ASSUMED |
| `salicylic-acid-1` | Ortho isomer of HBA by the sodium route. **Not a substitute feed** | Has an LCA dataset |
| `2-naphthol-1` | Raw material of HNA. Its brief looks at the 3-carboxylic isomer (BON acid), not the 6-isomer needed here | Design brief only |
| `acetic-anhydride-1` | Supplies the anhydride; could take the acid back. Uses 1.246 kg of acid per kg | Has an LCA dataset, with all backgrounds still missing |
| `acetic-acid-1` | Makes the product that recovered acid could displace | Has an LCA dataset |
| `acetic-acid-recovery-1` | Separates acid from **water**. The distillate here holds anhydride and monomer instead, so it does not fit as it stands | Design brief only |
| `terephthalic-acid-1`, `isophthalic-acid-1` | Comonomers of the variants only | Have LCA datasets |
| `biphenyl-1` | Hydrocarbon, not the diol 4,4'-biphenol | No biphenol entry exists |
| `pet-1` | Closest equipment pattern: melt finishing under vacuum, pelletising, solid-state step. Its by-product is glycol and water, not acid | Has an LCA dataset |
| #1137 (PBT), #1258 (thermoplastic elastomers) | Other polyesters and block copolymers; no shared chemistry step | From the issue text, state not checked |
| #1068 (display liquid crystals) | Small molecules, a different product | From the issue text, state not checked |
| #1139, #1151 (high-temperature polymers) | Siblings by use, not by route | From the issue text, state not checked |

**The monomer gap.** HNA is made by carboxylating potassium 2-naphtholate at about 255 to 285 °C. Reported yields are 40 to 60 % [12]; a version with recycle reaches 55 % on 2-naphthol [13]. At that yield, one tonne of resin needs about 0.56 t of 2-naphthol (calculated). HNA deserves its own candidate issue, separate from BON acid.

## Boundary and basis

| Item | Value | Status |
|---|---|---|
| Functional unit | 1 t of unfilled HBA/HNA pellets at the gate | Choice |
| Composition | 73 mol% HBA, 27 mol% HNA in the charge | Choice, from [1, 2] |
| Melting point | 282 °C | [1, Ex. 2 Part B] |
| Inherent viscosity | 7 to 8 dl/g | [1, Ex. 2]. Pellet moisture, colour and gas limits OPEN |
| Capacity | 5 kt/a | Choice. Matches the first phase of a Taiwanese plant [11]; not a design capacity of this patent process |
| Geography | Taiwan | ASSUMED, to match [11] |
| Operating hours, batch cycle, reactor count | OPEN | 5 kt/a means about 1740 batches a year of 2.87 t (calculated) |
| Feeds | HBA, HNA, acetic anhydride, potassium acetate | Purchased. Purities OPEN |
| Acetylation | 125 °C for 20 min, then to 190 °C | [1, Ex. 2] |
| Polycondensation | To 325 °C in about 180 min under nitrogen | [1, Ex. 2] |
| Final vacuum | 0.8 kPa (6 Torr) for 1 h | From a 10 kg laboratory-scale batch [2, Ex. 1]. The pressure of the large batch is not given |
| Acid outlet | Recovered acetic acid at the gate | Purity OPEN |

- **Included:** monomer charging, acetylation, polycondensation, vacuum system, distillate column and acid clean-up, pelletising, drying, vent treatment and heat-transfer oil.
- **Excluded:** manufacture of HBA, HNA and anhydride; glass or mineral filling; moulding, fibre and film; polymer recycling.

## Reference sequence

| Step | Operation | Evidence |
|---|---|---|
| 1. Charging | Load monomers and catalyst, purge with nitrogen, add anhydride | [1, 2] |
| 2. Acetylation | Hold at 125 °C under reflux, then distil acid up to 190 °C | [1]. A later patent gives 90 to 150 °C for the first stage [14] |
| 3. Polycondensation | Heat to 325 °C; keep the column top at 120 to 130 °C by returning cool acetic acid; stop reflux at 300 °C | [1, Ex. 2 Parts A and C]. Stopping at 300 °C is reported for the two-reactor runs |
| 4. Vacuum finishing | Lower the pressure until the stirrer torque shows the target viscosity | Average 43 min with reflux, 80 min without, in a 190 L reactor [1] |
| 5. Discharge | Press through a die, cool the strands in water, cut | [1] |
| 6. Drying | Dry the pellets | 130 °C, 24 h, 1 Torr before spinning in the laboratory [2]; plant conditions OPEN |
| 7. Acid clean-up | Separate acetic acid from anhydride, acetylated monomer and phenol | No source found. Distillation is ASSUMED |

**Reflux is the key control.** Without it, 55 kg of HBA went over with the acid, or 19 kg per tonne of polymer. With strong reflux the loss fell to 1 kg and the HBA charge could be cut by 3 % [1]. The column also keeps the distillate clean enough to recover.

**One or two reactors.** The same patent also runs acetylation and polycondensation in separate vessels. This raises throughput but adds a heated transfer line. The reference uses one vessel, because that is where the large-batch data are.

## Reaction and mass balance

All values in this section are *calculated*. Molar masses come from the `chemicals` package 1.5.2 [15]: HBA 138.121, HNA 188.179, acetic anhydride 102.089, acetic acid 60.052, water 18.015 kg/kmol.

| Step | Reaction, per mole of phenolic hydroxyl |
|---|---|
| R1 Acetylation | HO-Ar-COOH + (CH3CO)2O → CH3COO-Ar-COOH + CH3COOH |
| R2 Acidolysis | CH3COO-Ar-COOH → [-O-Ar-CO-] + CH3COOH |
| Overall | HO-Ar-COOH + (CH3CO)2O → [-O-Ar-CO-] + 2 CH3COOH |

Each step releases one mole of acid, so half of the acid comes from each.

**Stoichiometric minimum at 73:27, per 1000 kg of polymer (7.4838 kmol of units):**

| In | kg | Out | kg |
|---|---:|---|---:|
| HBA | 754.6 | Polymer | 1000.0 |
| HNA | 380.2 | Acetic acid from acetylation | 449.4 |
| Acetic anhydride | 764.0 | Acetic acid from acidolysis | 449.4 |
| **Total** | **1898.8** | **Total** | **1898.8** |

End groups are neglected.

**Reference case.** This scales the best batch in [1, Ex. 2 Part B]: 2283 kg of HBA, 1150 kg of HNA, 2440 kg of anhydride, and 95 % yield, or 2874 kg of polymer. The anhydride ratio works out at 1.056 mol per mole of hydroxyl. We take the HNA and anhydride charges as unchanged from Run 1, as the patent states that only HBA was reduced.

| In | kg/t | Out | kg/t |
|---|---:|---|---:|
| HBA | 794.4 | Pellets | 1000.0 |
| HNA | 400.2 | Acetic acid formed | 946.2 |
| Acetic anhydride | 849.0 | Excess anhydride | 44.8 |
| | | Polymer not recovered as product | 52.6 |
| **Total** | **2043.6** | **Total** | **2043.6** |

The balance assumes full conversion and no side reactions. The last output is found by difference, so closure proves the arithmetic only. Potassium acetate is about 80 g/t, taken from Run 1.

**Side reactions left out.** Acetyl end groups lose ketene, and HBA loses carbon dioxide to give phenol [5]. The real extents are OPEN. Two sensitivities show the scale, both on the stoichiometric table above:

- **Decarboxylation:** 1 % of the HBA charged (0.0546 of 5.463 kmol/t) would give 5.1 kg of phenol and 2.4 kg of carbon dioxide per tonne.
- **Ketene:** 1 % of all acetylated monomer units (0.0748 of 7.484 kmol/t, one acetyl group per repeat unit) would give 3.1 kg of ketene per tonne. This basis is **not** the acetyl end groups of the polymer. Those are far fewer once chains have grown, and they depend on chain length and on the share of ends still acetylated. Ketene from end groups therefore stays OPEN until end-group data are found.

**Anhydride use, kg per tonne of pellets:**

| Anhydride per hydroxyl | Yield 93 % | Yield 95 % | Yield 98 % |
|---|---:|---:|---:|
| 1.00 | 822 | 804 | 780 |
| 1.05 | 863 | 844 | 819 |
| 1.10 | 904 | 885 | 858 |

Patents recommend 1.0 to 1.1, and up to 1.2. Below 1.0, unreacted monomer can sublime and block pipes; above 1.2 the polymer discolours [10].

## The acetic acid co-product

**Recoverable share: 95 % of the acid formed, ASSUMED, or 899 kg/t.** The only check is a 10 kg laboratory-scale batch, which collected 7.53 kg of distillate against 7.92 kg of acid expected, also 95 % (calculated from [2, Ex. 1]). That distillate was not analysed in the example, so the match supports the size of the number, not its purity.

| Use | What it means | Open point |
|---|---|---|
| **Sold as acetic acid** | Displaces acid such as that of `acetic-acid-1` | Must meet a buyer's limits on anhydride and phenol |
| **Fed to `acetic-anhydride-1`** | 899 kg of acid would return about 722 kg of anhydride, 85 % of the need | Aromatics may foul the cracking furnace (engineering judgement). Needs a specification |

**The allocation question.** By mass, the recovered acid would carry 47 % of the plant's burden. That is hard to defend, because the acid is spent reagent and not the purpose of the plant. The alternatives are economic allocation, substitution of purchased acid, and a closed loop with the anhydride plant. Results will differ strongly between them. **This brief does not decide it.** A later `lca/README.md` has to state the choice (ADR 0070).

## Energy, emissions and hazards

**No measured steam, power, cooling or fuel use was found, so all utilities are OPEN.** No value is guessed. The duties to calculate are heating the melt to 325 °C with hot oil, evaporating the acid and its reflux, the vacuum system, stirring of a viscous melt, pellet drying, and the acid column.

- **Hot melt.** Discharge at about 325 °C is above the reach of normal steam, so a fired or electric oil heater is needed (engineering judgement). Long holding times degrade the polymer.
- **Acetic acid is corrosive** and calls for resistant equipment [6]. One patent used 316 stainless steel. It found 5 to 50 ppm of iron helpful, but higher levels harmed melt stability [2]. The material choice is OPEN.
- **Acetic anhydride and acetic acid** are flammable and corrosive, and the anhydride reacts with water with release of heat. Keep cooling water and the pellet bath apart from the anhydride system (engineering judgement).
- **Ketene** forms late in the batch [5]. It is highly toxic, so vacuum vents need a scrubber (engineering judgement).
- **Runaway.** The review links excess anhydride with reported runaway polymerisation, as a speculation on the mechanism [5]. A calorimetric study is needed.
- **Sublimate** can block the column and pipes [10]. Plan for cleaning and pressure relief that cannot plug.
- **Dust** from cutting, and from grinding in the variant, needs explosion data. None were read.

## Starting points for a model

| Topic | Proposal |
|---|---|
| Components | HBA, HNA, their acetates, anhydride, acetic acid, phenol, carbon dioxide, ketene, and a polymer repeat unit |
| Reactors | Fixed conversions first, as a batch averaged over the cycle |
| Kinetics | Second order up to 70 % conversion, then a slower regime once polymer separates [5]. The constants are in papers cited there and were not read |
| Vapour-liquid | Acetic acid with anhydride needs a method that handles acid dimers, such as NRTL with Hayden-O'Connell (ASSUMED) |
| Missing data | Vapour pressure of the acetates, melt viscosity, heat of reaction, phenol in the distillate |
| Reusable parts | Vacuum finishing, pelletising and solid-state section of `pet-1`, as patterns only |

## Open items

1. HNA supply: no entry, dataset or proxy.
2. Batch cycle, reactor count and operating hours.
3. Final vacuum and stirrer power at full scale.
4. Composition of the distillate, and proof that the acid can be reused.
5. Handling of the melt above 300 °C: materials, valve plugging and residence time.
6. Solid-state data at scale for the biphenol variant: particle size, gas flow and sticking temperature.
7. End-group data (chain length and acetyl share), needed to estimate ketene.
8. All utilities, and the fate of the 5 % of polymer not recovered.

**Questions for the reviewer**

- Is the HBA/HNA grade the right reference, given that HNA is the larger supply gap?
- Should recovered acid be sold or returned to `acetic-anhydride-1` in the base case, and under which allocation?
- Should an HNA candidate be opened before any LCP inventory?

## Next deliverable

After review of the grade and the acid outlet: **a block flow diagram with a stream register** per tonne of pellets. A Tier 1 inventory should wait for an HNA source and calculated utilities. There is no automatic step to a balanced PFD or 3D.

## Source register

Facts are restated in our own words. No table, figure or passage is reproduced.

| No. | Source | Read | Reuse limits |
|---|---|---|---|
| 1 | Hoechst Celanese, [US 5,616,680 A](https://patents.google.com/patent/US5616680A/en), 1997 | Description in part, Examples 1 and 2 | Patent note |
| 2 | Celanese, [US 4,429,105 A](https://patents.google.com/patent/US4429105A/en), 1984 | Description in part, Example 1, parts of the later examples | Patent note |
| 3 | Sumitomo Chemical, [US 6,512,079 B2](https://patents.google.com/patent/US6512079B2/en), 2003 | Example 1, other passages by search | Patent note |
| 4 | Celanese, [US 4,161,470 A](https://patents.google.com/patent/US4161470A/en), 1979 | Examples I to VIII | Patent note |
| 5 | Padias and Hall, *Mechanism Studies of LCP Synthesis*, Polymers 3 (2011) 833-845, [DOI 10.3390/polym3020833](https://doi.org/10.3390/polym3020833) | Main text; schemes not used | CC BY 3.0 |
| 6 | Celanese, [US 4,393,191 A](https://patents.google.com/patent/US4393191A/en), 1983 | Background and examples in part | Patent note. Promotes the direct route |
| 7 | [US 3,637,595 A](https://patents.google.com/patent/US3637595A/en), 1972 | Description and examples in part; the machine text is poor | Patent note |
| 8 | Sumitomo Chemical, [US 7,009,026 B2](https://patents.google.com/patent/US7009026B2/en), 2006 | Description and examples in part | Patent note |
| 9 | Mitsubishi Chemical Industries, [US 4,599,397 A](https://patents.google.com/patent/US4599397A/en), 1986 | Polymerisation passages and examples in part | Patent note |
| 10 | Sumitomo Chemical, [US 7,005,497 B2](https://patents.google.com/patent/US7005497B2/en), 2006 | Description in part | Patent note |
| 11 | Daicel, [press release on the Kaohsiung plant](https://kyodonewsprwire.jp/release/202612031516), December 2026 | Main text | Copyright of the company: capacities cited only. 5 kt/a since 2025, 5 kt/a more planned, 25 kt/a worldwide after that; the present 20 kt/a is our subtraction |
| 12 | American Cyanamid, [US 4,287,357 A](https://patents.google.com/patent/US4287357A/en), 1981 | Description and examples in part | Patent note |
| 13 | [US 4,329,494 A](https://patents.google.com/patent/US4329494A/en), 1982 | Yield and recycle passages | Patent note |
| 14 | Ticona, [US 6,114,492 A](https://patents.google.com/patent/US6114492A/en), 2000 | Process description and Example 1 in part | Patent note |
| 15 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2 | Used for molar masses | MIT licence |
| 16 | *Polyesters*, Ullmann's Encyclopedia, [DOI 10.1002/14356007.a21_227.pub2](https://doi.org/10.1002/14356007.a21_227.pub2) | **Not read here.** #1512 records Sec. 2.3.9 (pp. 10-11) and Sec. 6.1 (p. 25) as read | Read record only, no value used |
| 17 | *Polymers, High-Temperature*, Ullmann's Encyclopedia, [DOI 10.1002/14356007.a21_449.pub3](https://doi.org/10.1002/14356007.a21_449.pub3) | **Not read here.** A comment on #1512 records Sec. 6 (pp. 26-40) | Read record only, no value used |

**Patent note.** The [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) state that US patent text is typically not under copyright, unless it carries a notice under 37 CFR 1.71(d). Single facts and numbers are used. Yields are the patentees' own claims. Patent validity was not checked.
