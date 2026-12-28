# Chlorinated and chlorosulfonated polyethylene

Sourcing brief for [#1551](https://github.com/ChemE-as-Code/process-library/issues/1551), under [#306](https://github.com/ChemE-as-Code/process-library/issues/306) and [#174](https://github.com/ChemE-as-Code/process-library/issues/174). P3 candidate. Calculation maturity and review are **not assessed**. No process ID is reserved and no design is approved.

## Decision

**Reference product: chlorinated polyethylene (CM) with 35 wt% chlorine, made by chlorinating HDPE powder in aqueous suspension in two temperature stages.** Chlorosulfonated polyethylene (CSM) is a named variant.

- CM needs no organic solvent. Open patents give a charge, temperatures, times and a product analysis for it.
- One CSM route starts from finished CM powder [F1], so a CM model would serve that route too.
- The classic CSM route dissolves polyethylene in carbon tetrachloride, an ozone-depleting substance. Its present status must be settled first (see [CSM variants](#csm-variants)).

The reference reactor is charged with **water**. Charging it with **recirculated hydrochloric acid** is the first alternative. It changes where the hydrogen chloride goes, so the choice should be confirmed before a block flow diagram is drawn.

## Product definition

| Property | CM, reference | CSM, variant |
| --- | --- | --- |
| Total chlorine | 35 wt%, **ASSUMED** target; patent examples give 34.5–36 wt% [A, D, H1] | 35 wt%, **ASSUMED**; 25–45 wt% preferred [T] |
| Sulfur | none | 1.1 wt%, **ASSUMED**; 0.8–1.5 wt% preferred [T] |
| Sulfonyl chloride group, SO2Cl | none | 3.4 wt%, *calculated* from the sulfur |
| Crystallinity | below about 2% for a soft grade [S] | not set |
| Residual acid, volatiles, Mooney viscosity | open | open |

At 35 wt% chlorine, about 21 of every 100 chain carbon atoms carry a chlorine atom (*calculated*). The same total chlorine can still give different products: chlorine placed in blocks makes a harder, more brittle polymer than chlorine spread evenly along the chain [S]. A specification therefore needs a crystallinity limit as well.

## Routes compared

| Route | Evidence | Decision |
| --- | --- | --- |
| CM, water charge | 550 kg HDPE in 5,000 L water [L]; described as the common Chinese practice [G] | **Selected** |
| CM, 18–25% hydrochloric acid charge | 20 kg HDPE example with HCl drawn off as gas [A]; 2 kg example in 20% acid [H1] | First alternative |
| CM, dry chlorination | Laboratory example; overheating, lumps and discoloration are the stated risks [S] | Variant |
| CSM in solution, chlorine and SO2, **UV-initiated** | Polyethylene dissolved in an inert chlorinated solvent; summary of U in #1551 only, no open source read | Named variant (the classic route), solvent status open |
| CSM in solution, chlorine and SO2, chemical initiator | Peroxide, persalt or azo initiator in a chlorinated solvent [P1] | Variant, solvent status open |
| CSM in solution, sulfuryl chloride | Radical initiator and an amine in a halogenated solvent [T] | Variant, solvent status open |
| CSM from CM powder, fluidised bed, UV | 30 g and 450 g apparatus [F1] | Variant, laboratory evidence only |
| CSM from polyethylene powder, gas phase | Chlorine and SO2 with a titanium compound as bed additive [F2] | Variant |

Du Pont states that chlorosulfonated polymers cannot be made in aqueous suspension [P2]. The reference plant therefore cannot switch to CSM by adding SO2 to its reactor.

## Boundary and basis

**ASSUMED:** 8,500 t/y of dry CM powder, a generic site and batch chlorination. The capacity is not a market figure. It is set by the hydrogen chloride outlet: the acid made with the drained liquor must fit in the existing 80,000 t/y of finished acid of `hydrogen-chloride-1` (see [below](#where-the-hydrogen-chloride-goes)).

- **In:** HDPE powder, chlorine gas, demineralised water, initiator, dispersant, emulsifier, caustic soda, anti-caking agent, steam, power, cooling water.
- **Out:** dried CM powder; first acid liquor; neutral salty wash water; reactor vent through a caustic scrubber; dryer exhaust.
- **Excluded:** polyethylene and chlorine manufacture, compounding, curing, blending with PVC. SO2 enters only for CSM.

## Selected process

1. **Charge.** Suspend HDPE powder in water with sodium polymethacrylate as dispersant, a polyether emulsifier and benzoyl peroxide as initiator [L].
2. **Stage 1, below the crystallite melting point.** This stage puts enough chlorine on the particles to stop them sticking later [S, col. 5, l. 29–34]. Temperature and hold time: **OPEN**.
3. **Stage 2, near or above the melting point.** Chlorine may flow while the temperature rises, or stop during heating [H2, col. 4, l. 48–58]. Temperature and hold time: **OPEN**.
4. **Degas.** Cool, release pressure and strip dissolved chlorine to the scrubber.
5. **Remove acid.** Drain the first liquor, then wash. Acid also sits inside the particles and is hard to wash out [R].
6. **Neutralise and wash again.** L neutralises with NaOH or Na2CO3 and then washes with running water. Times: **OPEN**.
7. **Dewater and dry.** Centrifuge, then dry in a fluidised bed [G]. Drying temperature and time: **OPEN**.
8. **Finish.** Screen, add an anti-caking agent and pack. H2 reports caking in storage, especially above 15 °C [H2, col. 5, l. 43–48].

### Temperature and time evidence

No temperature or time is selected as a design value. The table gives what the sources report, with the place in the printed patent. It bounds the open inputs and does not close them.

| Quantity | Reported value | Place |
| --- | --- | --- |
| Stage 1, start | 20–100 °C, more preferably 70–90 °C | H2, col. 4, l. 48–50 |
| Stage 1, dry chlorination | 25–105 °C, preferably 75–100 °C | S, col. 6, l. 54–58 |
| Stage 2, rising temperature | ends at 110–140 °C | H2, col. 4, l. 50–52 |
| Stage 2, chlorine stopped during heating | 120–140 °C | H2, col. 4, l. 52–57 |
| Stage 2, dry chlorination | 110–150 °C, preferably 135–150 °C | S, col. 6, l. 58–62 |
| Stage 2, below the melting point | 121–129 °C for a polyethylene melting at 133 °C | Q, col. 4, l. 42–46 |
| Acid charge, one batch | chlorine starts at 75 °C, then 125–137 °C; feed melts at 136 °C | A, description p. 3/4, paras. 0020–0022 |
| Water charge, one batch | final temperature 132 °C, chlorination for 3 h | L, col. 31, l. 16–18 |
| Neutralisation, then washing | 4 h, then 4 h | L, col. 31, l. 18–20 |
| Drying | 120 °C, no time given | L, col. 31, l. 20–21 |
| Melting point of HDPE | 107–120 °C | S, col. 2, l. 63–64 |

**Stage times are OPEN.** L gives one chlorination time and does not divide it between stages. S states that the length of the first stage, or the chlorine content reached in it, cannot be given in general and must be found by experiment [S, col. 5, l. 15–28].

**The second-stage temperature is contested.** S finishes above the melting point, and H2 prefers to be at least partly above it [H2, col. 4, l. 43–47]. Dow's sequential process stays at least about 2 °C below it [Q, col. 3, l. 27–30] to avoid lumps. The melting point also depends on the feed, as the table shows. The model should state both stages relative to the measured melting point of its own feed. The chlorine split between the stages is **OPEN**; Q puts 2–23 wt% chlorine on the polymer in the first stage [Q, col. 3, l. 23–27].

## Balance per tonne of CM

*Calculated.* Each chlorine atom placed on the chain releases one molecule of HCl:

- –CH2– + Cl2 → –CHCl– + HCl

Half of the reacted chlorine therefore leaves as HCl, whatever the chlorine content.

**ASSUMED:** 90% of the chlorine fed reacts; feed is pure (CH2)n; no chlorine is lost to water reactions; additives, wash water and polymer losses are left out. The water ratio is that of L, 9.09 kg per kg HDPE at 1 kg/L. Atomic weights: C 12.011, H 1.008, Cl 35.45.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| HDPE | 659.95 | CM, 35 wt% Cl | 1000.00 |
| Chlorine | 777.78 | Hydrogen chloride | 359.95 |
| Charge water | 5999.55 | Unreacted chlorine | 77.78 |
| | | Water in acid liquor | 5999.55 |
| **Total** | **7437.28** | **Total** | **7437.28** |

This table is the reactor outlet, before draining. The hydrogen chloride and water are not yet split between drained liquor and wet polymer.

**Split at the drain (reference case).** 20 kg of HCl per tonne of CM stays with the polymer after draining (**ASSUMED**). The liquid held by the polymer is taken to have the same strength as the drained liquor, 5.66 wt% HCl (**ASSUMED**), so 333.35 kg of water stays with it.

| Per tonne of CM | HCl, kg | Water, kg | Total liquor, kg |
| --- | ---: | ---: | ---: |
| Reactor outlet | 359.95 | 5999.55 | 6359.50 |
| Drained first liquor, to the HCl sink | 339.95 | 5666.20 | 6006.15 |
| Held by the wet polymer, to neutralisation | 20.00 | 333.35 | 353.35 |

The drained liquor carries 94.4% of the HCl. The held liquid is 26 wt% of the wet polymer. This moisture follows from the two assumptions and is not a measured value. If a wash comes before neutralisation, the held acid leaves in that wash water and needs the same caustic there.

**Checks against sources**

- The liquor holds 5.7 wt% HCl. A states about 7 t of roughly 5% acid per tonne, which is 350 kg of HCl. Here 360 kg is made and 340 kg is drained.
- N reports about 8% acid. That would need about 6.3 kg of water per kg of HDPE, a thicker slurry than in L.
- Reacted chlorine is 106 parts per 100 parts of HDPE. L prefers a feed of 100–150 parts.
- A fed 24 kg of chlorine to 20 kg of HDPE and reached 35.4 wt% chlorine. That needs 21.6 kg, so about 90% reacted. This one example is the basis of the assumption above.

A also claims chlorine use above 98%, but it counts the recovered HCl gas as used chlorine. That figure must not be used as reactor conversion.

**Effect of chlorine content**

| Chlorine in CM | HDPE, kg | Chlorine reacted, kg | HCl, kg |
| --- | ---: | ---: | ---: |
| 25 wt% | 757.1 | 500.0 | 257.1 |
| 35 wt% | 660.0 | 700.0 | 360.0 |
| 42 wt% | 591.9 | 840.0 | 431.9 |

**Effect of chlorine utilisation, at 35 wt%**

| Utilisation | Chlorine fed, kg | Unreacted, kg | NaOH to scrub it, kg |
| --- | ---: | ---: | ---: |
| 98% | 714.3 | 14.3 | 16.1 |
| 90% | 777.8 | 77.8 | 87.8 |

Utilisation does not change the HCl made, because the chlorine content fixes that. It changes the scrubber load: Cl2 + 2 NaOH → NaOCl + NaCl + H2O. Returning unreacted chlorine to the next batch would avoid most of it, but no source read shows this.

**Acid left in the polymer.** Neutralising the 20 kg of HCl held in the reference case takes 21.9 kg of NaOH and makes 32.1 kg of NaCl. At 50 kg, the upper bound in a claim of R for its feed suspension, this becomes 54.9 kg and 80.1 kg. This acid is lost to the HCl sink. Good draining before neutralisation therefore saves caustic and salt.

**Water.** Sources disagree on the total: N implies about 20 t of wastewater per tonne of CM, A gives 30 t for conventional plants, and G at least 30 t of water for acid removal. All three are background statements in patents that promote something else. The design value is **OPEN**.

## Where the hydrogen chloride goes

**Reference sink: `hydrogen-chloride-1`, as part of its absorption water.** Its 33 wt% product needs about 2.03 kg of water per kg of HCl. The first liquor brings water and some HCl, so it can replace demineralised water without being evaporated.

`hydrogen-chloride-1` is designed for 10 t/h of finished 33 wt% acid over 8,000 h/y. That is 80,000 t/y of acid, holding 26,400 t/y of HCl. **The recovered HCl counts towards this total**, so the burner must make less when liquor is used. No extra absorber capacity is assumed.

All drained water ends up in the finished acid, which is 67 wt% water. The water therefore sets the limit (*calculated*):

- Finished acid per tonne of CM = water drained / 0.67
- HCl from the burner = 0.33 × finished acid − HCl drained
- Largest CM output = 80,000 t/y / finished acid per tonne of CM

| Case, per tonne of CM | HCl drained, kg | Water drained, kg | HCl from the burner, kg | Finished 33 wt% acid, kg | Largest CM output, t/y |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Reference:** 20 kg HCl held, with 333 kg water | 339.95 | 5666.20 | 2,451 | 8,457 | 9,460 |
| 20 kg HCl held, with no water | 339.95 | 5999.55 | 2,615 | 8,955 | 8,930 |
| 50 kg HCl held, with 833 kg water | 309.95 | 5166.16 | 2,235 | 7,711 | 10,380 |
| 50 kg HCl held, with no water | 309.95 | 5999.55 | 2,645 | 8,955 | 8,930 |
| *Idealised sizing case:* full drainage, nothing held | 359.95 | 5999.55 | 2,595 | 8,955 | 8,930 |

- **The basis is 8,500 t/y.** It is 10% below the reference limit and 5% below the lowest limit in the table, which applies whenever all the charge water is drained.
- **Water from the burner gas** is left out of the table. `hydrogen-chloride-1` brings in about 600 t/y this way at full rate, so it takes 53,000 t/y of demineralised water and not 53,600. Counting it lowers the limits by about 1%, to 9,370 t/y for the reference and 8,850 t/y for the lowest case. The basis still fits.
- **More water in the charge lowers the limit in proportion.** The water ratio comes from one batch, so it and the water held by the polymer should be measured before the capacity is fixed.

**Acid plant at 8,500 t/y of CM, reference case**

| Finished acid made with | Acid, t/y | HCl from CM, t/y | HCl from the burner, t/y | Water, t/y |
| --- | ---: | ---: | ---: | ---: |
| Drained CM liquor | 71,885 | 2,890 | 20,832 | 48,163 |
| Demineralised water | 8,115 | – | 2,678 | 5,437 |
| **Total** | **80,000** | **2,890** | **23,510** | **53,600** |

The burner runs at 89% of its design HCl output, because recovered HCl replaces the other 11%. Its steam export falls by about the same share. Balance and caustic use follow this reference case. Full drainage is a separate limit and is not used for any other number.

**A 10,000 t/y CM plant would need a larger absorber.** The finished acid would be 84,570 t/y in the reference case, 4,570 t/y (0.57 t/h, 5.7%) above design. With all the charge water drained it would be 89,550 t/y, 9,550 t/y (1.19 t/h, 12%) above design. The absorber, scrubber and product pump would have to be rated for this. That expansion is not part of this basis.

- The liquor carries dispersant, emulsifier, fine polymer and dissolved chlorine. Whether the acid stays saleable is **OPEN**. The absorber was not designed for this feed, and its tail gas scrubber now uses clean water.
- Only the first liquor qualifies. Wash and neutralisation water goes to treatment as salty wastewater. Biological treatment does not remove chloride, so a discharge limit is needed.

**Above the limit of the existing absorber, use the acid charge.** With 18–25% acid in the reactor, HCl leaves as gas through a graphite condenser at 0.4–0.6 MPa [A]. `chlorine-from-hcl-1` could then return it as chlorine. As an idealised limit, with no acid held by the polymer and full conversion, this is 350 kg per tonne of CM, half of the reacted chlorine. With 20 kg of HCl held it is about 331 kg. Polymer drained from 18–25% acid may hold more. That process takes anhydrous gas at 150 kPa(a) with 14 ppm of o-dichlorobenzene, so drying and removal of chlorine and organics would be needed first. G warns that the acid charge costs more in equipment and needs about 1,000 kWh/t for grinding.

Neutralising all 359.95 kg of HCl, drained and held, is the fallback, not the reference. It would take about 395 kg of NaOH and make 577 kg of NaCl per tonne.

## CSM variants

**Balance.** *Calculated* for a product with exactly 35.00 wt% total chlorine and 1.10 wt% sulfur:

- –CH2– + Cl2 + SO2 → –CH(SO2Cl)– + HCl

**ASSUMED:** all sulfur is in sulfonyl chloride groups, and in the CM route every chlorine molecule that reacts makes one such group. No extra chlorine goes onto the chain. Unreacted gas is left out. The atomic weights are those above, with S 32.06 and O 15.999.

The sulfonyl chloride groups bring chlorine of their own, 12.16 kg per tonne. The CM feed must therefore hold slightly less than 35 wt%:

- Chlorine needed in the CM feed: 350.00 − 12.16 = 337.84 kg
- CM feed: 966.20 kg, so its chlorine content is **34.97 wt%**

| Per tonne of CSM | From polyethylene | From CM powder, 34.97 wt% Cl |
| --- | ---: | ---: |
| Polymer feed, kg | 637.97 | 966.20 |
| Chlorine reacted, kg | 700.00 | 24.33 |
| SO2 reacted, kg | 21.98 | 21.98 |
| **Total in, kg** | **1359.95** | **1012.51** |
| CSM, kg | 1000.00 | 1000.00 |
| HCl released, kg | 359.95 | 12.51 |
| **Total out, kg** | **1359.95** | **1012.51** |

Element balance for the CM route, kg per tonne of CSM:

| Element | CM feed | Cl2 | SO2 | Total in | CSM | HCl | Total out |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| C | 546.28 | – | – | 546.28 | 546.28 | – | 546.28 |
| H | 82.09 | – | – | 82.09 | 81.74 | 0.35 | 82.09 |
| Cl | 337.84 | 24.33 | – | 362.16 | 350.00 | 12.16 | 362.16 |
| S | – | – | 11.00 | 11.00 | 11.00 | – | 11.00 |
| O | – | – | 10.98 | 10.98 | 10.98 | – | 10.98 |

Entries are rounded separately, so a sum can differ by 0.01 kg. The CSM column gives 35.00 wt% chlorine and 1.10 wt% sulfur, as specified. Feeding the reference CM at exactly 35.00 wt% would give CSM with 35.03 wt% chlorine at the same sulfur content. That is well inside the preferred range of T.

The polymer binds little SO2, but the feed gas needs an excess. F1 prefers an SO2 to chlorine ratio of 1:1 to 4:1; it is read here as molar, because the passage does not state the basis. At 4:1 about 88 kg of SO2 is fed per tonne even if all the chlorine reacts, so about 66 kg must be recovered or scrubbed.

**UV-initiated solution route (named variant).** LDPE or HDPE is dissolved in an inert chlorinated solvent and treated with a mixture of chlorine and SO2 under UV light. Chlorine atoms and sulfonyl chloride groups are added in one step, and the product is isolated on heated drum dryers. This description comes from the summary in [#1551](https://github.com/ChemE-as-Code/process-library/issues/1551) of U, Section 2.2, pp. 718–719; U itself was not accessed. The polyethylene column of the balance above applies, because the initiator does not change the overall stoichiometry. No open source for the UV step was read, so the wavelength, lamp power, UV energy per tonne, temperature, time and polymer concentration are all **OPEN**.

**Chemically initiated solution route.** P1 uses the same gases but starts the reaction with a peroxide, persalt or azo compound, not with UV. Its data must not be used as evidence for the UV route. P1 feeds a 2–12 wt% polymer solution, which means at least 7 kg of solvent per kg of polyethylene. The product can be recovered on heated drums, a method P3 describes from an earlier patent. Spray drying and hot-water precipitation are named in #1551; no source was read for them.

**Solvent: current-practice check.**

- Under the Montreal Protocol, carbon tetrachloride for CSM is a listed process-agent use. China is the only party permitted to continue it [M1].
- The 2022 assessment says the United States had eliminated this use, that chlorobenzene was tried in China without success, and that no information was available on how the US change was made [M2, p. 111].
- The 2026 progress report found nothing new to report on process agents [M3, p. 57]. It does not mention CSM.
- **Still open:** what non-Chinese producers use today, and whether Chinese plants still use carbon tetrachloride. Two sources would settle it: the CSM entry in the 2026 MCTOC quadrennial assessment, and an environmental permit or producer statement for an operating CSM plant.

No solvent is selected here. Carbon tetrachloride should not be a default for a new design.

**Fluidised-bed route.** F1 fluidises 36% chlorine CM with SO2 and chlorine at 30 °C under a sunlamp for 2 h, after a nitrogen purge [F1, col. 7, l. 43–68]. It prefers 25–35 °C and 15–35 min [F1, col. 4, l. 33–34; col. 5, l. 1–5]. These are laboratory values; design temperature and time are **OPEN**. The route avoids the solvent, but the evidence stops at 450 g. UV energy, lamp fouling and scale-up are **OPEN**.

## Overlap and supply in this library

A text search found no CM or CSM entry in `coverage.yaml`, `chemicals/chemicals.yaml`, `processes/` or the merged briefs. Neither `lci/open/polymers.yaml` nor `lci/mappings.yaml` carries a proxy for them. Live issue status was not checked. #1110, #1134 and #1231 cover other elastomers and compounding, judging by #1551.

Demand is for the ASSUMED 8,500 t/y.

| Link | Library entry | Fit |
| --- | --- | --- |
| HDPE, 5,610 t/y | `polyethylene-1` | **Partial.** It sells pellets, and the route needs powder (60–400 µm in [A]). Powder drawn before its extruder is the option to test. Melt index and particle size are not set there. Demand is 1.9% of its 300 kt/a. |
| Chlorine, 6,610 t/y | `chlor-alkali-1` | **Fits.** Dry gas at 400 kPa(a), 6.6% of its 100 kt/a. That is no higher than the 0.4–0.6 MPa of [A], so a compressor or vaporised liquid chlorine may be needed. |
| NaOH | `chlor-alkali-1` | **Fits** for scrubbing and neutralisation. |
| SO2, CSM only | `sulfuric-acid-1` | **Gap.** It converts its SO2 internally and exports acid. The LCI proxy `sulfur-dioxide-liquid-from-sulfur-burning` exists, but no process supplies liquid SO2. |
| HCl | `hydrogen-chloride-1` | **Reference sink**, limited by its 80,000 t/y of finished acid, as above. |
| HCl gas | `chlorine-from-hcl-1` | **Alternative**, with the acid charge only. |
| CM as PVC impact modifier | `pvc-1` | **Downstream.** It makes resin; blending happens after its boundary. |

## Hazards

- **Chlorine.** It is dangerous to life at 10 ppm, as `chlorine-from-hcl-1` records. The reactor holds a toxic gas above hot acid. A dead initiator or lost stirring lets chlorine build up and react later at once. Interlock the feed with temperature, pressure and agitation.
- **Heat.** The reaction is exothermic, and dry chlorination can melt or burn the polymer [S]. No reaction enthalpy was found, so cooling and relief cannot be sized.
- **Ignition.** Chlorine supports combustion of polymer dust and organic vapour. Purge with nitrogen before chlorine enters and before drying.
- **Peroxide initiator.** It needs temperature-controlled storage away from the chlorine system.
- **CSM.** Chlorine, SO2 and UV lamps come together in one vessel. Sulfonyl chloride groups release HCl when they hydrolyse, so moisture must be controlled.
- **Corrosion.** Hot dilute acid with chlorine attacks common steels. A uses a glass-lined vessel and a graphite cooler.

Statements without a source key are our engineering judgement for a later hazard study.

## Weakest numbers

1. **Chlorine utilisation, 90%.** Derived from one 20 kg example in acid, not in water.
2. **Residual acid, 20 kg/t, and the water held with it.** Placeholders that set caustic use, salt load and the split between the HCl sink and wastewater.
3. **Water ratio.** Taken from one 550 kg batch. It fixes the acid strength and so the size of the HCl sink.
4. **Wash water.** Three patents give 20–30 t/t as background only.
5. **Capacity.** Set by the finished-acid capacity of one library plant, itself ASSUMED, not by CM plant data.

## Open inputs for the simulation

- Temperature, hold time, chlorine split and heating rate for the two stages; neutralisation and washing times; drying temperature and time. The [evidence table](#temperature-and-time-evidence) gives reported values only.
- Rate data for chlorination in water, chlorine solubility in hot acid, and the reaction enthalpy.
- Reactor pressure for the water charge. Only the acid charge has a range [A].
- Feed powder: melting point, particle size, porosity and melt index.
- Cake moisture after the centrifuge, drying duty, air rate, steam, power and cooling demand.
- Additive use and its fate in liquor and product.
- A property method. An electrolyte NRTL model for HCl and water with Henry's law for chlorine is a suggestion; the polymer can be an inert solid with a stated composition.
- Acid and water held by the polymer after draining.
- CSM: solvent, solvent loss, UV wavelength and energy for the solution and fluidised-bed routes, and SO2 recycle.

## Next deliverable

One block flow diagram of the water-charged CM route: chlorination in two stages, degassing, draining, neutralisation, washing, centrifugation, drying and vent scrubbing, with the balance and the reference drain split above as its stream table. First confirm the 35% grade, the capacity and the HCl sink. No benchmark plant data were found. Acceptance of this brief and Project updates remain with the maintainers. No automatic progression to 3D.

## Source register

Temperatures and times are cited by column and line of the printed US patents, or by page and paragraph of the CN patent, and were checked against the page scans. Line numbers follow the printed margin count and are approximate to a line or two. Other statements were read in the Google Patents text and are cited by section or example.

| Key | Source | Read status and use |
| --- | --- | --- |
| L | [US 12,006,378 B2](https://patents.google.com/patent/US12006378B2/en), LG Chem | Chlorination section and Experimental Example 3 read. Charge, additives, temperatures and times (col. 31). |
| A | [CN 102260361 A](https://patents.google.com/patent/CN102260361A/en), Hangzhou Xinyuan | Machine translation; description and Embodiment 1 read. Acid charge, HCl gas, chlorine fed, acid and water per tonne. |
| D | [CA 1251600 A](https://patents.google.com/patent/CA1251600A/en), Dow | Description and Experiments 1–2 read (scanned text with errors; no page scan available). 36% chlorine only. Its temperatures and time are not used, because they could not be checked on the page. |
| H1 | [US 4,440,925](https://patents.google.com/patent/US4440925A/en), Hoechst | Description and Examples 1–3 read. 20% acid charge, 34.5% chlorine. |
| H2 | [US 4,263,200](https://patents.google.com/patent/US4263200A/en), Hoechst | Description read in part. Stage temperatures, caking. |
| S | [US 4,197,386](https://patents.google.com/patent/US4197386A/en), Stamicarbon | Background and description read in part. Two-stage principle, crystallinity, dry chlorination. |
| Q | [US 3,454,544](https://patents.google.com/patent/US3454544A/en), Dow | Description read in part (scanned text). Second stage below the melting point. |
| R | [CA 2040949 A1](https://patents.google.com/patent/CA2040949A1/en), Dow | Background and claims read in part. Residual acid in the particles. |
| N | [CN 104327202 A](https://patents.google.com/patent/CN104327202A/en), Anhui Chemical Engineering Institute | Machine translation; background read. 8% acid; wastewater per tonne is our division of its national totals. |
| G | [CN 105837712 A](https://patents.google.com/patent/CN105837712A/en), Guangxi Jinhua | Chinese text and translation; background read. Practice in China, water use, grinding energy, equipment. |
| F1 | [US 4,584,351](https://patents.google.com/patent/US4584351A/en), Dow | Description, Example 1 and Table V read. CSM from CM powder. |
| F2 | [US 4,452,953](https://patents.google.com/patent/US4452953A/en), BF Goodrich | Abstract and description read in part. Gas-phase CSM. |
| T | [US 4,663,396](https://patents.google.com/patent/US4663396A/en), Toyo Soda | Description read in part. CSM composition, sulfuryl chloride route. |
| P1 | [US 3,296,222](https://patents.google.com/patent/US3296222A/en), Du Pont | Description read in part (scanned text). Continuous solution route with a chemical initiator, not UV. |
| P2 | [US 5,242,987](https://patents.google.com/patent/US5242987A/en), Du Pont | Background read. Limits of solution and aqueous processes. |
| P3 | [US 3,110,550](https://patents.google.com/patent/US3110550A/en), Du Pont | Background passage on drum drying read. |
| M1 | [Decision XXXI/6, Tables A and B](https://ozone.unep.org/node/3858), Montreal Protocol, 2019 | CSM row read. Later amendment not checked. |
| M2 | [2022 MCTOC Assessment Report](https://ozone.unep.org/system/files/documents/MCTOC-Assessment-Report-2022.pdf) | Tables on pp. 103 and 111 read for the CSM rows. Not reproduced. |
| M3 | [TEAP Progress Report, May 2026, Volume 1](https://ozone.unep.org/system/files/documents/TEAP-May2026-Progress-Report-vol1.pdf) | Section 5.4, p. 57 read; rest text-searched for CSM. |
| U | [Ullmann's, Rubber, 8. Synthesis by Polymer Modification](https://doi.org/10.1002/14356007.o23_o05), original edition, Sections 2.1–2.3, pp. 717–719 | Not accessed for this brief. Known only through the summary in #1551, which is the sole basis here for the UV-initiated solution route (Section 2.2, pp. 718–719) and records that Table 4 (producers and capacities, p. 719) was read there. Nothing from it is reproduced. |

Library facts come from the `process.yaml` files of the named processes and the `DESIGN.md` files of `hydrogen-chloride-1` and `chlorine-from-hcl-1`.

Facts are restated in our own words with their source, and all balances are our own calculations. No text, table, figure or licensed-database value is reproduced. The patents' legal status and freedom to operate were not checked.
