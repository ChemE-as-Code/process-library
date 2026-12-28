# Ethyl silicate

Sourcing brief for [#1705](https://github.com/ChemE-as-Code/process-library/issues/1705), under [#306](https://github.com/ChemE-as-Code/process-library/issues/306) and [#174](https://github.com/ChemE-as-Code/process-library/issues/174). P3 candidate. No process ID is reserved. Calculation maturity and review are **not assessed**, and no design is approved.

**Recommendation.** Model the condensed binder grade with 40 wt% silica ("ethyl silicate 40"), made **in one step** from silicon tetrachloride, ethanol and a metered amount of water. A stirred reactor releases the hydrogen chloride, and a column fed with ethanol vapour strips the rest from the product. Tetraethoxysilane is the same plant run without water, so it is a second design case and not a second process.

The plant makes almost as much hydrogen chloride as product: 0.97 t per tonne. Its outlet matters as much as the reaction.

## Product and scope

The reference product is a mixture of ethoxysiloxanes, not a single compound. It is defined by its **calculated silica content**: the mass of SiO2 that all its silicon would form, per mass of liquid. The average unit is SiOₓ(OC2H5)₄₋₂ₓ, where x is the water reacted per silicon atom.

| Grade | x | Silica, wt% | Role here |
| --- | ---: | ---: | --- |
| Tetraethoxysilane | 0 | 28.8 | Second design case |
| Ethyl silicate 40 | 0.784 | 40.0 | **Reference** |
| High-silica grades | above about 1.2 | above 50 | Excluded |

The silica contents are calculated from the formula. S1 calls the 40 % grade the most sold form (column 1, lines 14–17) and aims for 40–41 % (column 3, lines 13–15). S1 puts the limit at about 53 % silica, where solid silica separates (column 2, lines 59–62). Later patents do reach 50–60 %, with dilute water (S4, columns 1–2) or a second catalyst (S5, column 2), so these grades need their own recipe. The toxic methyl analogue is outside the scope.

## Route comparison

| Route | Reaction | What the open source shows | Decision |
| --- | --- | --- | --- |
| **A. One step to the binder** | SiCl4 + (4−2x) C2H5OH + x H2O → SiOₓ(OC2H5)₄₋₂ₓ + 4 HCl | S2, Example 2: continuous, about 50 °C, 7.4 kg/h of 40 % product. This is 99 % of theory (calculated). S1, Example 3: continuous for 14 h at 32 °C, 40.4 % silica. | **Reference** |
| **B. Tetraethoxysilane first, then partial hydrolysis** | SiCl4 + 4 C2H5OH → Si(OC2H5)4 + 4 HCl, then + x H2O → binder + 2x C2H5OH | S3, Example 5: 98.8 % yield on SiCl4, 41 200 kg made in about 7200 h. Hydrolysis: S5 describes 40 % of the theoretical water, then ethanol removal (column 1, line 62 to column 2, line 2). S6 gives a batch recipe with sulfuric acid, 36.1 % silica (column 11, lines 10–32). | Variant. Same net reaction, but 481 kg of ethanol per tonne of binder must be recovered and returned (calculated). |
| **C. Silicon with ethanol** | Si + 4 C2H5OH → Si(OC2H5)4 + 2 H2, then hydrolysis as in B | S7: alkaline catalyst, 190–200 °C, 98 % selectivity on silicon (column 5, lines 39–59). S8, Example 2-2: 175–180 °C, 1.6 kg/h from 0.22 kg/h of silicon, 98 % of theory (calculated). | **First alternative**. No chlorine and no HCl, but fine silicon, hydrogen and a catalyst loop. |
| **D. Natural silicates with ethanol** | Not established here | Named in the issue. No open design source was collected. | Not assessed |

**One step or two?** The issue left this open. The answer from S1 and S2 is that one step works, and S1 describes metering water with the ethanol as commercial practice at the time (column 3, line 64 to column 4, line 5). S5 describes the two-step way for a product sold under a trade name. Both exist; which one is more common today was not found.

**Why A and not C.** The issue reports that direct synthesis was rejected because product separation costs too much. The newer patents do not support that as a general statement: S7 says that both direct reaction and esterification are used in industry (column 1, lines 13–18), and S7 and S8 report high silicon selectivity. Route A is chosen here for other reasons:

- it reaches the binder grade in one reactor, with published feed and product rates;
- its tetrachloride form has the longest reported run (S3);
- it can use tetrachloride that polysilicon plants return.

This is a choice of modelling basis. No open cost or energy comparison was found. S6 calls removing and disposing of the hydrogen chloride expensive (column 1, lines 23–33), so route C may win where HCl has no user.

## Boundary and basis

| Item | Value | Status |
| --- | --- | --- |
| Functional unit | 1 t of binder at 40.0 wt% calculated silica | **ASSUMED**, inside S1's grade |
| Capacity | 5 kt/a in 8000 h/a, 625 kg/h | **ASSUMED**; the largest example found makes 7.4 kg/h |
| Geography | Generic EU site beside silicon tetrachloride and HCl users | **ASSUMED** |
| Silicon tetrachloride | Dry liquid, technical grade | Gate product of the [#1695 brief](1695-silicon-tetrachloride.md); balanced as pure |
| Ethanol | Anhydrous; water is metered separately | Product of `ethanol-1`; balanced as pure |
| Product state | Clear neutral liquid, stored under dry nitrogen at ambient conditions | **ASSUMED** |
| Product acidity | Below 10 ppm HCl | Result of S2, Examples 1–2; not a sales specification |
| HCl outlet | 33 wt% hydrochloric acid | **ASSUMED** default; S1 sends its gas to an acid absorber (column 3, lines 36–39) |

**Inside:** feed storage and metering, reactor, stripping column with ethanol evaporator and condenser, HCl gas cooling and absorption, product filtration, storage and vent scrubbing.

**Outside:** production of the feeds, use or conversion of the acid, prehydrolysis and use as a binder, coating or stone consolidant, high-purity tetraethoxysilane for vapour deposition ([#1302](https://github.com/ChemE-as-Code/process-library/issues/1302)), and transport.

## Process concept

The arrangement follows S2 (columns 2–4), scaled only in the balance:

1. Feed liquid silicon tetrachloride and water below the liquid level of a stirred reactor at about 50 °C and atmospheric pressure.
2. Feed the fresh ethanol as **vapour to the bottom of a stripping column**. It rises against the raw product, leaves at the top, is condensed and enters the reactor. All ethanol therefore strips product before it reacts.
3. Cool the hydrogen chloride leaving the reactor with brine, return the condensate (**ASSUMED**), and absorb the gas in water.
4. Send the raw product to the top of the column. The column runs at about 160 °C in S2's Example 2. Neutral product leaves at the bottom.
5. Filter, cool and store the product under dry nitrogen (**ASSUMED**; S2 shows no filter).

Reported conditions, as evidence and not as design values:

| Source | Product | Reactor | Ethanol | Acid removal |
| --- | --- | --- | --- | --- |
| S2, Example 2 (column 4, lines 10–28) | 40 % silica | About 50 °C | Stoichiometric: 120 mol/h for 50 mol/h SiCl4 and 40 mol/h water | Ethanol vapour, column at about 160 °C |
| S1, Example 3 (column 5, lines 4–21) | 40.4 % silica | 32 °C, about 12.4 min | 11.2 wt% water in the ethanol, about 12 % excess | Distillation above 105 °C, ammonia, nitrogen, filtration (column 3, lines 47–58) |
| S3, Example 5 (column 7, lines 4–28) | Tetraethoxysilane | Reactive column, 18–39 °C at the top, 168.9 °C at the bottom | Stoichiometric | Boiling in the same column |

**Water sets the grade.** With no losses, an error of +5 % in the water feed raises silica from 40.0 to 40.8 % (calculated). S1 controls the reactor temperature through the ethanol–water flow (column 4, lines 17–31). In S1's Examples 1–3 the measured silica differs by 1.0–3.1 percentage points from the value calculated from the feeds, in both directions. An online or laboratory silica check is needed as well.

**Side reactions.** Hydrogen chloride and ethanol give ethyl chloride and water. Silicon tetrachloride also catalyses the formation of diethyl ether and water (S1, column 1, lines 48–59). The water then raises the silica content. S2 limits the reactor to about 20–80 °C, as a balance between HCl solubility and alkyl chloride formation (column 3, lines 12–19).

## Balance per tonne of binder

This is the **stoichiometric bound**: pure feeds, full conversion, no side reactions and no losses (all **ASSUMED**). S2's Example 2 made about 7.4 kg/h against 7.45 kg/h in theory, so the bound is close to the reported result. Its product rate is rounded, so 99 % is not a measured design yield.

SiCl4 + 2.4319 C2H5OH + 0.7841 H2O → SiO₀.₇₈₄₁(OC2H5)₂.₄₃₁₉ + 4 HCl

The unit mass is 150.211 kg/kmol, so one tonne holds 6.6573 kmol of silicon.

| kg per t binder | In | Out | Si | C | H | O | Cl |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Silicon tetrachloride | 1131.06 | | 186.97 | | | | 944.09 |
| Ethanol | 745.83 | | | 388.90 | 97.91 | 259.02 | |
| Water | 94.04 | | | | 10.52 | 83.51 | |
| **Sum in** | **1970.93** | | **186.97** | **388.90** | **108.43** | **342.54** | **944.09** |
| Ethyl silicate 40 | | 1000.00 | 186.97 | 388.90 | 81.59 | 342.54 | |
| Hydrogen chloride | | 970.93 | | | 26.84 | | 944.09 |
| **Sum out** | | **1970.93** | **186.97** | **388.90** | **108.43** | **342.54** | **944.09** |
| In − out | | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

Single entries are rounded to 0.01 kg. As a check, 186.97 kg of silicon corresponds to 400.0 kg of SiO2, which is the grade.

The water is 11.2 wt% of the ethanol–water feed, the same strength that S1 used in Examples 2 and 3.

At 625 kg/h of product the plant takes 707 kg/h of silicon tetrachloride, 466 kg/h of ethanol and 59 kg/h of water, and releases 607 kg/h of hydrogen chloride.

**Hydrogen chloride outlet.** As 33 wt% acid it is 2942 kg per tonne of binder, and the absorber takes 1971 kg of water. This water is outside the table above.

**Sensitivities (calculated, not predictions)**

- *Silicon loss.* At 98.8 % yield, S3's figure for tetraethoxysilane, silicon tetrachloride rises to 1145 kg.
- *Ethyl chloride.* If 1 % of the hydrogen chloride reacts, it uses 12.3 kg more ethanol and forms 17.2 kg of ethyl chloride and 4.8 kg of water. Uncorrected, that water raises silica to 40.8 %.
- *Tetraethoxysilane case.* One tonne needs 815.5 kg of silicon tetrachloride and 884.5 kg of ethanol, and gives 700.1 kg of hydrogen chloride.
- *Route C to the same binder.* One tonne needs 187.0 kg of silicon, 745.8 kg of ethanol and 94.0 kg of water, and gives 26.8 kg of hydrogen.

## Library links

Checked on this branch: `coverage.yaml` and the process manifests list no ethyl silicate or tetraethoxysilane producer. None of the links is implemented, and all fits are **unconfirmed**.

| Process or issue | Possible role | Size against this case | Gap |
| --- | --- | --- | --- |
| [#1695](https://github.com/ChemE-as-Code/process-library/issues/1695) silicon tetrachloride | Feed supplier | 5.7 kt/a, 57 % of its assumed 10 kt/a | **No process exists**, only a brief |
| [#1148](https://github.com/ChemE-as-Code/process-library/issues/1148) polysilicon | Alternative source of tetrachloride | Not compared | Not modelled; allocation open |
| `silicon-metal-1`, `chlor-alkali-1` | Upstream of #1695; silicon is also the feed of route C | Not compared | Grinding for route C is missing |
| `ethanol-1` | Anhydrous ethanol | 3.7 kt/a, 4 % of its 100 kt/a | `bioethanol-1` delivers 99.5 wt%; its water must be counted in the water feed |
| `hydrogen-chloride-1` | Its absorber makes the same 33 wt% acid and is a model for this outlet | 4.9 kt/a of HCl against its 26.4 kt/a | A competing acid source, not a user |
| `chloromethane-1` | User of anhydrous HCl, 0.823 kg/kg | About 6 % of its need | Limits for ethanol and ethyl chloride in the gas |
| `chlorine-from-hcl-1` | Turns HCl back into chlorine for #1695 | About 6 % of its feed | Organic impurities; its guard bed is sized for another feed |
| `ethyl-chloride-1` | Shows ethyl chloride as a product | Not compared | Brief only; the by-product rate here is unknown |

**Closing the chlorine loop.** The hydrogen chloride holds 944 kg of chlorine per tonne of binder. The #1695 balance needs 947 kg of chlorine for the silicon tetrachloride used. A loop through `chlorine-from-hcl-1` could in principle return nearly all of it, less conversion and purge losses. This needs dry, clean gas, so it competes with the acid outlet. S3 condenses its hydrogen chloride and calls it pure enough for reuse (column 3, lines 41–42; column 4, lines 55–59), but gives no analysis.

The candidates for synthetic amorphous silica [#1236](https://github.com/ChemE-as-Code/process-library/issues/1236) and fused silica [#1363](https://github.com/ChemE-as-Code/process-library/issues/1363) also draw on silicon tetrachloride. Methylchlorosilanes, [#522](https://github.com/ChemE-as-Code/process-library/issues/522), share no step with this plant.

Reusable operations: HCl absorption, reactive stripping with a reactant vapour, and a dry nitrogen vent system. The last two would also suit other alkoxysilanes.

## Utilities

No open consumption figure per tonne was found, and the heat of reaction is **open**: the property package used here has no formation enthalpy for tetraethoxysilane. What the sources do show:

- S7 says that esterification runs at normal pressure in simple reactors without energy input (column 1, lines 19–21). Heat is still needed to evaporate the ethanol and heat the column.
- The column runs at about 160 °C in S2's Example 2. Low-pressure steam at 450 kPa(a) cannot heat it, because it condenses at 147.9 °C (calculated with the IAPWS-95 equation in S12). The 450 kPa(a) level is **ASSUMED** here. It matches the low-pressure steam level of `ethanol-1`, which is also ASSUMED (its `DESIGN.md`, D-008), and is not a value from the ethyl silicate sources. Higher-pressure steam or hot oil is needed.
- Brine is needed for the hydrogen chloride condenser. Condensing the hydrogen chloride itself, as in S3, needs −10 to −80 °C.

## Hazards

| Substance | US limit, 8 h unless marked (S9) | US transport entry (S10) |
| --- | --- | --- |
| Tetraethoxysilane | 100 ppm, 850 mg/m³ | UN 1292, class 3, packing group III |
| Hydrogen chloride | 5 ppm, 7 mg/m³, **ceiling** | UN 1050, class 2.3 with 8 (anhydrous) |
| Ethanol | 1000 ppm, 1900 mg/m³ | UN 1170, class 3 |
| Ethyl chloride | 1000 ppm, 2600 mg/m³ | UN 1037, class 2.1 |
| Silicon tetrachloride | None in S9 under this name | UN 1818, class 8 |

The EU indicative limit for tetraethoxysilane is far lower than the US one: **5 ppm, 44 mg/m³** over 8 h (S11). Use it for the EU site.

- **Water ingress.** Silicon tetrachloride reacts with water, releases hydrogen chloride and leaves silica. The water feed is part of the recipe here, so it needs a flow limit and a trip on loss of ethanol or stirring.
- **Gelling.** Excess water or acid can turn the product into a solid gel. This can block the column, filters and storage.
- **Fire.** Ethanol vapour, tetraethoxysilane and ethyl chloride are flammable. Ethanol vapour is present at the column temperature, so air must be excluded.
- **Corrosion.** Wet hydrogen chloride attacks common steels. Materials for the reactor, condenser and column top are open.
- **Route C** adds hydrogen and fine silicon powder.

## Weakest numbers and open questions

1. **Yield.** The 99 % for the binder comes from one rounded rate at 7.4 kg/h. The run length is not given.
2. **Composition of the hydrogen chloride gas.** Ethanol, ethyl chloride, ether and tetrachloride contents are unknown. They decide between acid, chloromethane and chlorine as outlets.
3. **Heat balance.** Reaction heat, ethanol evaporation and column duty are open.
4. **Excess ethanol in S1's Example 3.** Its feeds give 17 % by our calculation, against about 12 % reported. The cause is unknown, so neither value should be used as a design excess.
5. **Product specification.** No openly licensed sales specification was used. Viscosity, density, free ethanol and residual tetraethoxysilane are open. The real product is a distribution of oligomers.
6. **Capacity, site and HCl outlet** are ASSUMED.
7. **Property data.** Needed: vapour–liquid equilibrium of ethanol with tetraethoxysilane, HCl solubility in ethanol and silicate, and pseudo-components for the oligomers. An activity-coefficient model with HCl as a dissolved gas is a first suggestion. The kinetics of the four substitution steps and of condensation are open.
8. **Current practice.** No current plant was checked for its route.

**Next deliverable:** a block flow diagram of route A with a converged ethanol loop and a heat balance, for the two cases ethyl silicate 40 and tetraethoxysilane. It should be linked to a #1695 model once one exists. No child issue is proposed now. Accepting this brief and updating the Project fields remain with the maintainer. No automatic progression to 3D.

## Source register

Read on 2026-12-28. Column and line numbers refer to the patent scans.

| ID | Source | Read status and use |
| --- | --- | --- |
| S1 | [US 4 393 230 A](https://patents.google.com/patent/US4393230A/en), Crocker and Hug, Teledyne, 1983 | Full text read; columns 1–6 checked on the scan. Reactions, purification, Examples 1–3. |
| S2 | [US 4 506 087 A](https://patents.google.com/patent/US4506087A/en), Fischer et al., Dynamit Nobel, 1985 | Description and Examples 1–2 read; columns 1–4 checked on the scan. **Reference arrangement.** |
| S3 | [US 4 039 567 A](https://patents.google.com/patent/US4039567A/en), Kötzsch and Vahlensieck, Dynamit Nobel, 1977 | Description and Example 5 read; columns 3–4 and 7 checked on the scan. |
| S4 | [US 2 799 693 A](https://patents.google.com/patent/US2799693A/en), Dodgson, Monsanto Chemicals, 1957 | Columns 1–2 read on the scan. High-silica grades. |
| S5 | [US 7 884 170 B2](https://patents.google.com/patent/US7884170B2/en), Silbond, 2011 | Columns 1–2 checked on the scan. Partial hydrolysis of tetraethoxysilane. |
| S6 | [US 4 211 717 A](https://patents.google.com/patent/US4211717A/en), Zirconal Processes, 1980 | Columns 1–2, 7–8 and 11–12 checked on the scan. Criticism of the HCl route, hydrolysis recipe. |
| S7 | [US 6 191 296 B1](https://patents.google.com/patent/US6191296B1/en), Dittrich et al., Hüls, 2001 | Description and example read; columns 1–6 checked on the scan. Direct synthesis. |
| S8 | [US 10 968 237 B2](https://patents.google.com/patent/US10968237B2/en), Yoo and Kim, Korea Institute of Science and Technology, 2021 | Example 2-2 checked on the scan (columns 13–14). Direct synthesis. |
| S9 | [29 CFR 1910.1000, Table Z-1](https://www.govinfo.gov/content/pkg/CFR-2023-title29-vol6/xml/CFR-2023-title29-vol6-sec1910-1000.xml), 2023 edition | US exposure limits. |
| S10 | [49 CFR 172.101](https://www.govinfo.gov/content/pkg/CFR-2023-title49-vol2/xml/CFR-2023-title49-vol2-sec172-101.xml), 2023 edition | US transport classes. |
| S11 | [Directive (EU) 2017/164](https://eur-lex.europa.eu/eli/dir/2017/164/oj), Annex | EU indicative limit for tetraethyl orthosilicate. |
| S12 | [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2 (MIT) | Atomic weights, and the saturation temperature of steam: its function `iapws95_Tsat` solves the [IAPWS-95](https://iapws.org/technical-guidance/release/IAPWS-95) equation for water and steam. |
| S13 | [Silicon Compounds, Organic, Ullmann's Encyclopedia](https://doi.org/10.1002/14356007.a24_021), Section 3.3, pp. 647–650 | **Not accessed** for this brief. Scope pointers come from the issue text; no values used. |

**Reuse.** S1–S8 are United States patents, cited for facts restated in our own words; no text, tables or drawings are copied. The [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) state that patent text is typically not subject to copyright. Values in patents are the inventors' reports, not plant data. S9 and S10 are US federal regulations in the public domain. S11 is EU legislation, reusable with acknowledgement of the source. S13 is not openly licensed and supplies no number. Library data come from the manifests and design notes of the processes named.
