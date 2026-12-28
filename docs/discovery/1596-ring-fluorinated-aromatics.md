# Fluorobenzene from aniline by diazotisation in hydrogen fluoride

Discovery brief for [#1596](https://github.com/ChemE-as-Code/process-library/issues/1596) (ring-fluorinated aromatic intermediates), under #306 and #174. P3 candidate, awaiting review. No process ID, tier or maturity is claimed.

**Proposed reference:** fluorobenzene (C6H5F) from aniline, sodium nitrite and anhydrous hydrogen fluoride (HF), in a **continuous** plant that keeps salt formation, diazotisation and decomposition in separate vessels, with HF recovery inside the boundary.

Numbers in brackets refer to the source register. **ASSUMED** marks an estimate, *calculated* marks our own arithmetic, and **OPEN** marks a value without a usable source.

## Route decision

The reference was chosen for three reasons:

- The library already makes all three feeds.
- Fluorobenzene is the simplest member of the family: one amine group and no isomers.
- Open patents describe both the decomposition reactors (1) and the HF recovery from the same plant's acid (2), so the two can be checked against each other.

| Route | Use here | Main drawback |
| --- | --- | --- |
| HF diazotisation, continuous, separate steps (1) | **Reference** | About 16 mol of free HF per mol of aniline has to be recovered (*calculated* below) |
| HF diazotisation, batch in one vessel (3, 5) | Variant | The whole batch of diazonium salt is present when heating starts |
| HF diazotisation, one step with the product flashed off (4) | Variant | Most examples use nitrogen oxides instead of sodium nitrite; the one semi-batch nitrite example gives 81.7% yield |
| Balz-Schiemann, through the solid tetrafluoroborate (10, 11) | Variant | A solid that can decompose violently is isolated, and only one of its four fluorine atoms reaches the product |
| Halex, 4-chloronitrobenzene with potassium fluoride (12) | Variant, best second model | Needs an activated ring, so it cannot make fluorobenzene from chlorobenzene; leaves a potassium chloride residue |

**Other family members.** Fluorotoluenes use the same equipment, but the library has no toluidine producer. Difluorobenzenes from phenylenediamines are not a simple extension: (3) reaches only 46.2% yield for 1,3-difluorobenzene, and that is from 3-fluoroaniline. 4,4'-Difluorodiphenylmethane, the precursor of difluorobenzophenone for PEEK (#1139), starts from methylenedianiline; (13) lists that amine as a suitable feed. Fluoronitrobenzenes and difluorobenzonitrile belong to the Halex variant.

## Overlap with the library

`coverage.yaml`, `chemicals/chemicals.yaml` and `processes/` contain no ring-fluorinated aromatic, so there is no duplicate.

| Existing item | Relation |
| --- | --- |
| `aniline-1`, `sodium-nitrite-1`, `hydrogen-fluoride-1` | Suppliers of the reference case |
| `oleum-1` | Possible supplier for HF recovery. Its grade must be compared with the 65% oleum in (2) |
| `chloronitrobenzenes-1` (#1525) | Supplies the Halex variant. `potassium-hydroxide-1` is a brief only, and potassium fluoride is not in the registry |
| `nitrobenzene-1` | Upstream of `aniline-1`, no direct link |
| `m-phenylenediamine-1` (#1505) | Possible feed for a 1,3-difluorobenzene variant |
| #1192 (diazo compounds) | Covers diazotisation in general. The HF medium and its recovery stay here |
| #1003 | Umbrella for fluorine compounds |

**Boundary against [#1595](1595-benzotrifluorides.md).** That brief replaces chlorine on a **side chain** (CCl3 to CF3) and forms hydrogen chloride. This one puts fluorine on the **ring** in place of an amine group and forms nitrogen, water and sodium fluoride. The two share only the HF supply, HF handling and vent scrubbing. A ring-fluorinated benzotrifluoride would be a later variant of this brief.

**Inventory data.** `lci/open/` and `lci/mappings.yaml` hold no activity or proxy for a fluoroaromatic. The fluorinated entries there, such as `difluoromethane-from-dichloromethane-hf`, are refrigerants made by chlorine exchange and are not suitable proxies. Aniline, sodium nitrite and HF can be linked. Fluorobenzene and sodium fluoride would need new registry entries when a model is built.

## Proposed basis and boundary

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 t fluorobenzene, liquid, counted as pure | **ASSUMED**. Sales specification **OPEN** |
| Capacity | About 245 kg/h as a candidate scale, *calculated* below from (1) | **OPEN**, for the reviewer to accept |
| Operating hours, geography | None proposed | **OPEN** |
| Aniline, sodium nitrite | Liquid and dry solid, 100% | **ASSUMED**. Impurity limits **OPEN** |
| HF | Anhydrous liquid. (5) prefers no more than 0.1 wt% water | Purity in the balance **ASSUMED** 100% |

**Inside**

1. Dissolving aniline in cold HF, then diazotisation with sodium nitrite under refrigeration.
2. Destruction of excess nitrite before heating. In (5) an untreated sample gave 44.8% yield and a treated one 91.6%.
3. Two stirred decomposers in series, with condensers that return HF and product.
4. Decanting of crude fluorobenzene from the acid, then caustic wash, distillation and drying.
5. **HF recovery** from the acid with oleum, distillation and condensation, and return of HF to step 1.
6. Scrubbing of the nitrogen vent.

**Outside:** manufacture of the feeds and oleum, treatment of the sulfate residue, tar and spent caustic, packaging, and use.

HF recovery is inside because the circulating HF weighs more than three times the product. Without recovery, the inventory would describe a different process. Solvent recovery does not arise, since HF is both reagent and solvent. In the Halex variant, recovery of the organic solvent would also be inside.

**Outlets:** fluorobenzene; nitrogen with traces of HF, product and nitrogen oxides; sulfate residue holding the sodium, water and some organics; tar and phenolic by-products; spent caustic with fluoride.

## Ideal balance per tonne (*calculated*)

C6H5NH2 + NaNO2 + 2 HF → C6H5F + N2 + NaF + 2 H2O

Molar masses in kg/kmol from (6): aniline 93.126, sodium nitrite 68.995, HF 20.006, fluorobenzene 96.102, sodium fluoride 41.988, nitrogen 28.013, water 18.015.

Assumptions: all aniline is diazotised with an equimolar amount of nitrite, and there are no mechanical losses. All lost product is counted as phenol (C6H5N2F + H2O → C6H5OH + N2 + HF). This **ASSUMED** stand-in closes the elements; real losses are a mixture.

| kg per t fluorobenzene | 100% yield | **90% yield** | 75% yield |
| --- | ---: | ---: | ---: |
| Aniline in | 969.0 | 1,076.7 | 1,292.0 |
| Sodium nitrite in | 717.9 | 797.7 | 957.2 |
| HF consumed | 416.4 | 439.5 | 485.7 |
| **Total in** | **2,103.3** | **2,313.9** | **2,735.0** |
| Fluorobenzene out | 1,000.0 | 1,000.0 | 1,000.0 |
| Nitrogen out | 291.5 | 323.9 | 388.7 |
| Sodium fluoride out | 436.9 | 485.5 | 582.5 |
| Water out | 374.9 | 395.7 | 437.4 |
| Phenol out (stand-in for losses) | 0.0 | 108.8 | 326.4 |
| **Total out** | **2,103.3** | **2,313.9** | **2,735.0** |
| HF consumed, mol per mol product | 2.00 | 2.11 | 2.33 |
| Fluorine utilisation | 50% | 47% | 43% |

The 90% case is **ASSUMED** for the reference, guided by the result in (1), Example 1. The 75% case is the average that (3) reports in Example 2 for batch work in HF alone. Going from 90% to 75% adds 215 kg of aniline and 160 kg of nitrite per tonne, and triples the organic losses counted as phenol (109 to 326 kg). The other by-products grow far less: nitrogen and sodium fluoride by 20%, in step with the aniline, and water by 11%.

If the sulfuric acid in the recovery step turns all sodium fluoride back into HF and nothing is lost, the HF purchase falls to the fluorine in the product: 208 kg/t. That is a lower limit.

## Checks on the open data (*calculated*)

**The acid is consistent with the stoichiometry.** (2) analysed acid from the process of (1): 79.5 wt% HF, 9.1% water, 10.6% sodium fluoride and 0.8% organics. This gives 2.00 mol water per mol sodium fluoride, the ratio in the main equation. It also gives 15.7 mol of free HF per mol of sodium fluoride. The feed therefore held about 17.7 mol HF per mol aniline, within the preferred range of roughly 16 to 20 in (5).

**The recovery step dominates the material flows.** The table below is a **separate estimate based on the acid analysis in (2)**, not an output of the 90% yield balance above. It takes only the aniline demand at 90% yield from that balance, assumes that all sodium stays in the acid, and scales the analysed acid to that amount of sodium.

| Flow, estimated from the analysis in (2) | kg/t fluorobenzene |
| --- | ---: |
| Acid leaving the decanter | 4,580 |
| Free HF in that acid | 3,640 |
| Water in that acid | 417 |
| 65% oleum, at 0.83 mol SO3 per mol water (2) | 2,370 |
| Sulfate residue, without organics and with all HF recovered | 3,040 |

The two calculations differ in water. The analysed acid holds 2.00 mol water per mol sodium fluoride, or 417 kg/t. The 90% yield balance gives 1.90 mol, or 396 kg/t, because its phenol stand-in consumes 0.1 mol of water per mol aniline. With that lower water, the same oleum ratio gives 2,250 kg/t of oleum and 2,900 kg/t of residue, about 5% less. The analysis cannot show which is right: the yield behind that acid is not stated, and the real losses are not all phenol. A model should use one water balance throughout.

On either basis the plant would make about **three tonnes of acidic sulfate residue per tonne of product**. Each 1% of the free HF lost adds 36 kg/t to the HF purchase. The oleum figure rests on one example, and (2) gives no recovery percentage. Less oleum, a use for the residue, or partial distillation before adding oleum should be compared first.

**The decomposers fit first-order kinetics.** In (1), Example 1, two 1.6 US gal vessels at 40 °C received 25 mL/min of a 2.40 mol/L diazonium solution. About 90% was converted in the first vessel and 99% overall. The residence time is 242 min per vessel, so the first vessel gives k = 0.037 min⁻¹. The same constant predicts 99.0% after the second vessel, which agrees. Two cautions apply:

- The run lasted 6 h, only about 1.5 residence times. The vessels started with a synthetic acid whose water-to-sodium-fluoride ratio was 1.2 instead of 2, so the liquid composition was not yet at steady state.
- The product table assigns all 21.6 mol of the feed to products although about 1% was unconverted. Treat 90% yield as a rounded value.

**Scale.** (1) also mentions two 1,200 US gal reactors fed at about 5 US gal/min with 2.5 mol/L solution. That is a 240 min residence time per vessel, matching the small run. At 90% yield it gives 245 kg/h of fluorobenzene and 64 m³/h of nitrogen at 0 °C and 1 atm. The patent does not say that such a plant ran.

**Heat of reaction.** Standard enthalpies of formation from (6) give −367 kJ per mol for the overall equation, with liquid HF, aniline, water and fluorobenzene and solid salts. At 90% yield, counting the lost 10% at the same value (**ASSUMED**), this is about 4.2 GJ/t. Heats of solution in HF are left out and may be large. The split between the three steps is **OPEN**, and it decides how much duty needs refrigeration.

## Data for a later model

| Topic | Available | OPEN |
| --- | --- | --- |
| Diazotisation | −10 to 10 °C; complete within minutes of the last nitrite addition (5) | Rate, heat, residence time, allowable nitrite excess |
| Decomposition | 35 to 45 °C preferred, slightly above atmospheric pressure (1); one rate constant at 40 °C, above | Activation energy; effect of water and salt |
| By-products | Per mol diazonium salt (1): phenol 2%, hydroxybiphenyls 1%, fluorobiphenyls 1.4%, other organics 5.6% | Identity of the 5.6%; split between product and acid |
| Phase split | Organic layer above the acid (1, 3). Tar can form an emulsion (5) | Mutual solubilities of HF, water, sodium fluoride and fluorobenzene |
| Product recovery | Caustic wash, then steam distillation to 99.9% by gas chromatography (3) | Column design, water content, losses in the caustic |
| HF recovery | Flash and stripping tower over a reactor at 125 to 155 °C, 100 to 135 min (2) | HF recovery, sulfur in the returned HF, purge for organics |
| Utilities | None found | Refrigeration, steam, power |
| Materials | Type 304 stainless steel for the reactors (3, 5); a corrosion-resistant steel alloy for the hot recovery reactor (2) | Corrosion rates; water limit |

**Property model.** HF associates in the vapour and forms an azeotrope with water, so an ideal gas phase is not acceptable. A model with HF association plus an electrolyte liquid is a starting point (**ASSUMED**). Neither fitted parameters nor open equilibrium data for the full mixture were found.

## Hazard items for a later brief

These are topics to study. **This brief gives no operating instructions and no safe limits.**

- **HF inventory.** Anhydrous HF is on the US process safety list and the US accidental release list, each with a threshold of 1,000 lb (7, 8). The toxic endpoint for release modelling is 0.016 mg/L (9). The candidate scale would circulate nearly 900 kg of free HF per hour (*calculated*), so inventory, detection, isolation and release mitigation shape the layout.
- **Diazonium salt build-up.** (1) warns that accumulated diazonium fluoride can release much energy, and keeps it below 2.0 mol/L in the decomposers, preferably below 0.5. The colder feed solution is more concentrated and may be stored. Calorimetry, loss of cooling, loss of mixing and relief sizing are needed.
- **Too little HF.** (3) and (5) both link a low HF-to-amine ratio to loss of control.
- **Gas release.** Nitrogen carries HF and flammable product to the vent. Nitrite in acid adds nitrogen oxides.
- **Toxic by-products.** (4) reports traces of 4-aminobiphenyl, a potent carcinogen, when free amine is present during decomposition. Check the tar and the residue.
- **Oleum and wet acid.** Mixing heat, sulfur trioxide release and corrosion in the hot recovery reactor.

## Next deliverable

A block flow diagram with the HF loop, followed by a component balance at 90% yield. Before that starts, a reviewer should:

1. accept fluorobenzene as the product and set the capacity, hours and site;
2. choose how to handle the sulfate residue;
3. confirm that a model may use the rate constant at 40 °C only.

The decomposer run in (1) and the acid analysis in (2) are the available benchmarks. No utility benchmark exists. No 3D work is proposed.

## Source register

**Read, numbers used.** US patents were read as Google Patents text in December 2026, not checked against the page images. They are used for facts only, in our own words. No patent licence is inferred.

1. [US 4,822,927 A](https://patents.google.com/patent/US4822927A/en), Continuous decomposition of diazonium fluorides, 1989. Description and Example 1.
2. [US 5,032,371 A](https://patents.google.com/patent/US5032371A/en), Process for the continuous recovery of hydrogen fluoride gas, 1991. Description and Example.
3. [US 4,075,252 A](https://patents.google.com/patent/US4075252A/en), Diazotization-fluorination in hydrogen fluoride containing ammonium ions, 1978. Description and Examples 1, 2 and 7. Examples 1 and 7 contain ammonium salts.
4. [US 4,912,268 A](https://patents.google.com/patent/US4912268A/en), Process for manufacture of fluoroaromatics, 1990. Description, Example 3 and Control 2.
5. [US 4,886,920 A](https://patents.google.com/patent/US4886920A/en), Process for preparing aromatic fluorides, 1989. Description and Example 1.
6. [chemicals 1.5.2](https://pypi.org/project/chemicals/1.5.2/), Caleb Bell and contributors, MIT licence. Atomic masses and default enthalpies of formation.
7. [29 CFR 1910.119, Appendix A](https://www.ecfr.gov/current/title-29/section-1910.119). US federal regulation, public domain.
8. [40 CFR 68.130](https://www.ecfr.gov/current/title-40/section-68.130), entry for HF at 50% or greater. Public domain.
9. [40 CFR Part 68, Appendix A](https://www.ecfr.gov/current/title-40/part-68/appendix-Appendix%20A%20to%20Part%2068). Public domain.

**Read, qualitative use only.**

10. [US 3,950,444 A](https://patents.google.com/patent/US3950444A/en), Process for preparing ortho substituted aryl fluorides, 1976. Background section, on the hazard of decomposing fluoroborates.
11. [US 11,420,917 B2](https://patents.google.com/patent/US11420917B2/en), Process for the manufacture of fluoroaryl compounds, 2022. Background section, on fluorine lost in the Balz-Schiemann route and on the limits of Halex. An applicant's view of competing routes.
12. [US 4,418,229 A](https://patents.google.com/patent/US4418229A/en), Method for producing fluoronitrobenzene compounds, 1983. Description and Examples I and XI. Starting point for the Halex variant.
13. [EP 0 205 019 B1](https://patents.google.com/patent/EP0205019B1/en), continuous preparation of ring-fluorinated aromatic hydrocarbons. German text and machine translation. An alternative with loop reactors and a falling-film decomposer; no value used, as no open licence was established.

**Not read.**

14. [Fluorine Compounds, Organic, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a11_349.pub3), pub3, Sections 11.1.2 (pp. 41–43, Figs. 4–6), 11.1.3 (pp. 43–44), 11.2–11.4 (pp. 44–47) and Chapter 12 (p. 47). Wiley copyright. Read by the author of #1596 but not for this brief; it supplied the scope only. No number, text or figure is taken from it.
