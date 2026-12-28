# Monosilane by chlorosilane disproportionation, with disilane as a variant

**First model proposed for [#1696](https://github.com/ChemE-as-Code/process-library/issues/1696)** (trackers #306 and #174): trichlorosilane is disproportionated in steps over a fixed bed of amine ion-exchange resin, silane is distilled off under pressure and refrigeration, and silicon tetrachloride goes back to the chlorosilane plant. The candidate name `monosilane-disilane` is not reserved. This is an unreviewed brief: maturity is unassessed, and grade, capacity and boundary await agreement. Numbers in parentheses such as (1) point to the source register, which states the reuse terms of each source. Anything marked **ASSUMED** is our choice, not a sourced value.

## Route choice

**Selected: disproportionation of trichlorosilane.** Three reasons:

- The tetrachloride by-product can be reacted with silicon and hydrogen to give trichlorosilane again. Over the closed loop only silicon and hydrogen are consumed (1, 2).
- The public record is the best of the routes compared: kinetics, equilibrium, materials and a process scheme from a pilot programme (1, 2, 3), and one reported run at 700 kg/h trichlorosilane (6).
- The alternatives below leave tonnes of salt per tonne of silane.

This is a choice of modelling basis. No open cost or energy comparison of the routes was found.

| Alternative | Net reaction | Salt per tonne SiH4 (own stoichiometry) | Assessment |
| --- | --- | --- | --- |
| Magnesium silicide with ammonium chloride in liquid ammonia | Mg2Si + 4 NH4Cl → SiH4 + 2 MgCl2 + 4 NH3 | 5.93 t MgCl2 | Yield about 80% on silicon (8). Needs an ammonia loop. Acid hydrolysis of silicides also gives disilane and higher silanes (8) |
| Silicon tetrafluoride with sodium aluminium hydride in an ether | SiF4 + NaAlH4 → SiH4 + NaAlF4 | 3.92 t, counted as NaAlF4 | 86% and 98% yield in two laboratory examples (9). Depends on a hydride supply and an outlet for the fluoride |
| Silicon tetrachloride with lithium aluminium hydride | SiCl4 + LiAlH4 → SiH4 + LiCl + AlCl3 | 5.47 t LiCl and AlCl3 | The hydride is described as relatively expensive, and with alkali aluminium hydrides the chlorides are hard to separate from the ether (9) |

## Disilane variants

Three routes stay open. None is in the balance below, and none is selected.

| Variant | Ideal reaction | Evidence | Status |
| --- | --- | --- | --- |
| Hydrogenation of hexachlorodisilane, as listed in #1696 | Si2Cl6 + 6 H2 → Si2H6 + 6 HCl | A later patent mentions catalytic hydrogenation to disilane as a known second step. It gives no catalyst, conditions or yield, and calls the two-stage route unsuitable for cheap high-purity disilane because the catalytic step contaminates the product (17) | **Unresolved**: retained, no design basis |
| Hydride reduction of hexachlorodisilane | Si2Cl6 + 6 LiH → Si2H6 + 6 LiCl | Lithium hydride alone gave no disilane. Mixed with lithium aluminium hydride in an ether it gave 89–90%, against 83% for lithium aluminium hydride alone (11). Laboratory batches. Another source calls reduction with such hydrides uncommercial because of reagent cost and by-product separation (12) | Demonstrated in the laboratory |
| Monosilane pyrolysis | 2 SiH4 → Si2H6 + H2 | 400–460 °C and 3–5 bar, with solids removal and silane recycle (12) | Best fit as an add-on, since its feed is the product of the selected route |

**What the evidence against hydrogenation covers.** One patent reports that hydrogen **breaks the Si–Si bond** of chlorinated disilanes at about 300 °C and above (10). Its hexachlorodisilane example was a sealed batch at 400 °C for 2 h, filled with hydrogen to 500 psi (about 34 bar) at room temperature. The liquid product held 64 wt% trichlorosilane and 5 wt% dichlorosilane, the rest being tetrachloride and unreacted feed; disilane is not mentioned. No catalyst was added, though the inventor does not exclude catalysis by traces of metal.

This argues against uncatalysed hydrogenation at about 300 °C and above as a disilane route. It does not test lower temperatures or a selective catalyst, so it does not reject hydrogenation in general. To settle the variant, find an open source with catalyst, temperature, pressure, disilane yield and catalyst residues in the product.

## Overlap with the library

`coverage.yaml` has no entry for silane, disilane, trichlorosilane, silicon tetrachloride or polysilicon.

| Entry or issue | Relation |
| --- | --- |
| [#1148](https://github.com/ChemE-as-Code/process-library/issues/1148) polysilicon | Owns trichlorosilane synthesis, tetrachloride hydrogenation, and silane made and consumed inside a polysilicon complex. It is the natural supplier of the feed and receiver of the tetrachloride |
| [#1695](https://github.com/ChemE-as-Code/process-library/issues/1695) silicon tetrachloride | Tetrachloride as a sold product. Here it is only a return stream; #1695 could supply loop make-up |
| `silicon-metal-1` | Silicon for the chlorosilane plant, 99.27 wt% Si. Upstream of the gate |
| `hydrogen-1` | Hydrogen at 99.9 mol% for the chlorosilane plant. Fitness of that purity is unchecked |
| `hydrogen-chloride-1` | Needed only if trichlorosilane is made from silicon and HCl. The tetrachloride loop has no net HCl demand. Its product is 33 wt% acid, not dry gas |
| `methylchlorosilanes-1` | Not a supplier: its products carry methyl groups. Its chlorosilane distillation is a useful comparison |
| [#1705](https://github.com/ChemE-as-Code/process-library/issues/1705) ethyl silicate, [#1706](https://github.com/ChemE-as-Code/process-library/issues/1706) siloxanes | No shared step. #1705 is another possible user of tetrachloride |
| [#963](https://github.com/ChemE-as-Code/process-library/issues/963), [#1152](https://github.com/ChemE-as-Code/process-library/issues/1152), [#1302](https://github.com/ChemE-as-Code/process-library/issues/1302) | Electronic chemicals, photovoltaics and vapour deposition: users, outside the gate |

**No child issue is proposed now.** Disilane could become one once a grade and a producer are documented. The chlorosilane plant should be modelled once, under #1148.

## Proposed basis and boundary

| Item | Basis | Evidence |
| --- | --- | --- |
| Functional unit | 1 t contained SiH4 (31.136 kmol) in silane gas at the gate below | **ASSUMED** |
| Product gate | Merchant silane **gas**, ≥ 99.999 mol% SiH4, 20 °C and 20 bar(a), at the outlet of the product vaporiser and before cylinder filling | **ASSUMED**, defined in the next section |
| Capacity | 1,000 t/a contained SiH4, 8,000 h/a, so 125 kg/h silane | **ASSUMED** |
| Geography | Europe, beside a chlorosilane plant | **ASSUMED** |
| Feed | Liquid trichlorosilane, calculated as pure. The reported run used 98.8% | (6); feed boron and phosphorus open |
| Included | Resin reactors, distillation, refrigeration, product vaporiser, bleeds, vent abatement | **ASSUMED** split |
| Loop stream | Silicon tetrachloride to the chlorosilane plant | Not a product and given no credit |
| Excluded | Chlorosilane synthesis, tetrachloride hydrogenation, cylinder filling, distribution, deposition | **ASSUMED** |

### Merchant silane gas gate

No openly licensed sales specification was found, so the grade is **our choice**, one gate for both electronic and solar users until a buyer specification separates them.

**Purity basis (ASSUMED).** Mole fraction of the whole gas as delivered. The assay is found by difference: 100 mol% minus the sum of all measured impurities. Hydrogen and nitrogen **count as impurities**, and so does moisture. Limits are in ppm or ppb by mole of the gas, with boron and phosphorus counted as atoms.

| Item | Gate limit, molar | Basis |
| --- | --- | --- |
| SiH4 | ≥ 99.999 mol% | **ASSUMED** |
| Total impurities | ≤ 10 ppm | Follows from the assay |
| Hydrogen | ≤ 5 ppm | **ASSUMED** |
| Nitrogen | ≤ 2 ppm | **ASSUMED** |
| Chlorosilanes, total | ≤ 1 ppm | **ASSUMED** |
| Disilane and higher silanes | ≤ 1 ppm | **ASSUMED** |
| All others together, including moisture, oxygen, carbon oxides and hydrocarbons | ≤ 1 ppm | **ASSUMED** |
| Boron | ≤ 0.3 ppb | Pilot figure (2); molar atom basis **ASSUMED** |
| Phosphorus | ≤ 1 ppb | Pilot figure (2); molar atom basis **ASSUMED** |
| Iron and heavy metals | Open | The pilot figure is 1 ppb (2); basis and sampling method unknown |

The five ppm limits add up to the 10 ppm total. Even as pure tetrachloride, 10 ppm would weigh less than 0.1 kg per tonne of silane, so the ideal balance below is unaffected.

**Pilot targets are not this gate.** The pilot programme set targets for silane fed directly to silicon deposition: hydrogen 1%, nitrogen 500 ppm, moisture at −80 °C dew point and, tentatively, chlorosilanes 20 ppm and carbon 5 ppb (2). The source does not say whether they are molar or mass. The hydrogen, nitrogen and chlorosilane figures are looser than a 99.999 mol% gas allows. Whether the sketched columns reach the tighter limits is unproven; a light-gas cut on the product may be needed.

**Gate state (ASSUMED).** Silane leaves the column reflux drum as a liquid at about 24 bar(a) (4) and is vaporised and warmed. At 20 °C it is above its critical temperature of −3.5 °C (6), so it stays a gas at any filling pressure.

## Ideal balance per tonne of silane

The three steps all run over the same type of resin (4, 5):

1. 2 SiHCl3 ⇌ SiH2Cl2 + SiCl4 (taken 3 times)
2. 2 SiH2Cl2 ⇌ SiH3Cl + SiHCl3 (taken twice)
3. 2 SiH3Cl ⇌ SiH4 + SiH2Cl2 (taken once)

The weighted sum is **4 SiHCl3 → SiH4 + 3 SiCl4**. Pure feed, full recovery and no bleed are **ASSUMED**. Molar masses (kg/kmol) come from the atomic masses in the `chemicals` package (15): SiH4 32.117, SiHCl3 135.452, SiCl4 169.898. One tonne of silane is 31.136 kmol.

| Stream, kg | Total | Si | H | Cl |
| --- | ---: | ---: | ---: | ---: |
| In: trichlorosilane | 16,869.7 | 3,497.9 | 125.5 | 13,246.3 |
| Out: silane | 1,000.0 | 874.5 | 125.5 | 0.0 |
| Out: silicon tetrachloride return | 15,869.7 | 2,623.4 | 0.0 | 13,246.3 |
| **Sum out** | **16,869.7** | **3,497.9** | **125.5** | **13,246.3** |
| In − out | 0.0 | 0.0 | 0.0 | 0.0 |

The balance closes on mass and on each element. **15.87 t of tetrachloride returns per tonne of silane**, and it carries all the chlorine and three quarters of the feed silicon. At the assumed capacity that is about 2.1 t/h of feed and 2.0 t/h of return.

In the chlorosilane plant, outside the gate, 3 SiCl4 + Si + 2 H2 → 4 SiHCl3 closes the loop with 874.5 kg silicon and 125.5 kg hydrogen per tonne of silane, before losses.

**Recycle, not feed, sets the equipment size.** Trichlorosilane converts only about 10–15 mol% at equilibrium (5). Each mole of silane needs six moles converted in step 1, so 40–60 moles must pass that reactor: about **170–250 t per tonne of silane** (own calculation, equilibrium reached in every pass).

**Benchmark.** One run fed 700 kg/h of 98.8% trichlorosilane and recovered 98.6% of the stoichiometrically possible silicon, giving silane of 99.5% purity (6). By our stoichiometry that is about 40 kg/h of silane. The source gives no basis for that purity. Read as mol%, it means 5,000 ppm of impurities against 10 ppm at our gate, so this run does not demonstrate the gate grade.

## Process sketch and operating window

Start with the pilot programme's arrangement: separate reactors and columns in sequence (4). Reactive distillation in one column is the main variant. It can take 60–97% of the condensation heat out with ordinary coolant by condensing part of the vapour midway up the column (7).

| Step | Published conditions | Source |
| --- | --- | --- |
| Light-gas stripper | Removes dissolved gases and very volatile impurities from the feed | (4) |
| Column 1, tetrachloride from the rest | 50 psig (about 4.5 bar(a)), bottom 124 °C | (4) |
| Column 2, dichlorosilane from trichlorosilane | 310 psia (about 21 bar(a)) | (4) |
| Trichlorosilane reactor | Liquid, 80 °C, 360 s, amine resin; pressure tentative | (2) |
| Dichlorosilane reactor | Vapour, 55 °C, 10 s; pressure tentative. As liquid, equilibrium took about 12 min at 56 °C | (2), (1) |
| Dichlorosilane equilibrium at 50–60 °C | 11.6 mol% silane as liquid, 16.7 mol% as vapour (the mol% basis is our reading; the table gives no unit) | (1) |
| Column 3, silane product | 350 psia (about 24 bar(a)) | (4) |

**Catalyst life is open.** Resin nitrogen fell from 6.25 to 4.8 wt% in 8 h and to 3.8 wt% at 300 h, which the report extrapolates to about 1,500 h. It also reports no substantial activity loss after 1,600 h in earlier tests (1).

**Materials.** Carbon steel looked adequate for the resin reactors on first inspection of pilot coupons (1).

### Boron and phosphorus

- Diborane and phosphine boil closest to silane, so the last column must reject them at its bottom (1, 4). Boron and phosphorus chlorides collect between columns 1 and 2 (4).
- Small bleeds from the bottoms of columns 2 and 3 stop them building up. They join the tetrachloride return, so the impurities leave with the metal chloride sludge of the chlorosilane plant. The inventors estimate 0.01–0.1% of each bottoms flow (4).
- The burden therefore moves to the neighbouring plant, and #1148 must accept it.
- An adsorber after the column was designed and then dropped: it was redundant, costly, and could itself contaminate very pure silane (1).
- Controlled hydrolysis and complexing adsorbents, named in #1696, remain options. No open performance data were found for them.

## Utilities and off-gas

| Interface | Requirement | Status |
| --- | --- | --- |
| Refrigeration | Silane boils at −112 °C at 1 atm, −78 °C at 5 bar and −28 °C at 25 bar (6) | High pressure avoids cryogenic duty, but `utility-brine-minus-30` leaves almost no temperature difference at 24 bar. A colder level is needed; duty open |
| Heat | Reboilers of three columns and the stripper; small duty for the product vaporiser, a possible cold recovery | Dominated by the recycle above; duties open |
| Compression and pumping | Liquid pumps lift the recycles between columns. A silane compressor appears only in some layouts (7). Hydrogen recycle compression belongs to the chlorosilane plant | Power open |
| Inert gas | Dry, oxygen-free nitrogen for purging | Demand open; see [#1646](1646-on-site-nitrogen-generation.md) |
| Small silane vents | Solid copper oxide beds remove silane and disilane from gas streams (13) | Bed capacity, heat release and spent solids open |
| Larger or chlorinated vents | Burning, then acid gas and dust removal. The silica formed is very fine and hard to capture (1) | Size separately |
| Liquid bleeds | With the tetrachloride return | Limits to agree with #1148 |

The abatement section (oxidation, silica capture, acid scrubbing, solid guard bed) could be a reusable operation for #1302 and #1148.

## Hazards

- **Silane** ignites on contact with air (14) and is a flammable gas in US transport rules (16). A leak that does not ignite at once can form an explosive cloud. Flammability limits and ignition delay are left open because no openly licensed source was found.
- **Dichlorosilane** was found to have a low and unpredictable ignition temperature, a wide flammable range and a strong tendency to detonate in confined air mixtures. One pilot project removed all storage of it for that reason (3). It is present throughout the recycle here, so inventory is a design criterion.
- **Trichlorosilane** is classed as dangerous when wet, flammable and corrosive, and **silicon tetrachloride** as corrosive (16). Water ingress releases hydrogen chloride and deposits silica.
- **Diborane, phosphine and arsine** are toxic and collect in the bottoms and bleeds.

## Open questions and next deliverable

1. Confirm or replace the **ASSUMED** gas gate against a buyer specification: electronic and solar grades, molar basis, treatment of hydrogen, limits, analytical method and delivery pressure.
2. Agree with #1148 who models the chlorosilane plant, and its limits on returned boron and phosphorus.
3. Find silane–diborane and silane–phosphine vapour–liquid data near 20 bar. The 1978 report had not yet measured them (1). The sources also disagree on the boiling point of diborane: −93 °C (1) or −86 °C (4).
4. Obtain a rate law for the liquid reactors and a measured resin life.
5. Quantify reboiler and refrigeration duties. No open consumption figure per tonne of silane was found.
6. Check who makes merchant silane by this route today. No current plant was verified.
7. Resolve the hexachlorodisilane hydrogenation variant: catalyst, conditions, yield and catalyst residues.

**Next deliverable: a block flow diagram with a converged recycle balance** for components SiH4, SiH3Cl, SiH2Cl2, SiHCl3, SiCl4, N2, H2, B2H6 and PH3. Use equilibrium reactors first. The pilot programme used the Wilson model for the liquid with a vapour fugacity correction (1); a cubic equation of state is a sensible cross-check near the critical point of silane (−3.5 °C (6)). No automatic progression to a PFD or 3D.

## Source register

All web sources were read on 2026-12-28. Only facts and numbers are used, in our own words and tables.

**NASA technical reports.** Contractor reports whose [NTRS](https://ntrs.nasa.gov/) records are marked "public use permitted". NASA notes that contractors may hold copyright, so nothing is reproduced.

- **(1)** Union Carbide, silane and silicon feasibility, 1978, DOE/JPL-954334-78/8, [NTRS 19790008205](https://ntrs.nasa.gov/citations/19790008205). Report pages 2–20 and 34–53.
- **(2)** Union Carbide, quarterly report October–December 1977, DOE/JPL-954334-78/5, [NTRS 19780016681](https://ntrs.nasa.gov/citations/19780016681). Report pages 38–49.
- **(3)** Lutwack, A review of the silicon material task, 1984, JPL Publication 84-24, [NTRS 19840020141](https://ntrs.nasa.gov/citations/19840020141). Sections on the dichlorosilane and silane processes.

**US patents.** The [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) state that patent text is typically not subject to copyright, unless it carries a notice under 37 CFR 1.71(d). No such notice was found. Operating ranges in patents are claims by the inventors, not plant data.

- **(4)** [US 4 340 574](https://patents.google.com/patent/US4340574A/en), Union Carbide: silane with recycle from the columns.
- **(5)** [US 4 113 845](https://patents.google.com/patent/US4113845A/en), disproportionation over amine resins; see also [US 3 968 199](https://patents.google.com/patent/US3968199A/en) for the three steps in one bed.
- **(6)** [US 8 105 564](https://patents.google.com/patent/US8105564B2/en), monosilane from trichlorosilane: Table 1 and the example.
- **(7)** [US 6 905 576](https://patents.google.com/patent/US6905576B1/en), reactive distillation with intermediate condensation.
- **(8)** [US 4 698 218](https://patents.google.com/patent/US4698218A/en), Air Liquide: silicon hydrides from silicon alloys; its background section covers magnesium silicide.
- **(9)** [US 4 632 816](https://patents.google.com/patent/US4632816A/en), silane from silicon tetrafluoride and alkali aluminium hydride.
- **(10)** [US 2 606 811](https://patents.google.com/patent/US2606811A/en), hydrogenation of compounds with an Si–Si bond, Example I and general description.
- **(11)** [US 4 639 361](https://patents.google.com/patent/US4639361A/en), Central Glass: disilane from hexachlorodisilane, Examples 1–2 and References 1–2.
- **(12)** [US 2015/0078980](https://patents.google.com/patent/US20150078980A1/en), application: disilane by pyrolysis of monosilane.
- **(13)** [US 5 182 088](https://patents.google.com/patent/US5182088A/en), removal of gaseous hydrides on copper oxide.
- **(14)** [US 4 499 945](https://patents.google.com/patent/US4499945A/en), silane igniter, made under a US Department of Energy contract.
- **(17)** [US 9 738 532](https://patents.google.com/patent/US9738532B2/en), Evonik: silanes from monosilane in a hydrogen plasma. Only its background section is used, where it comments on hexachlorodisilane hydrogenation; it reports no test of that route.

**Other**

- **(15)** [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, MIT licence: atomic masses only.
- **(16)** [49 CFR 172.101](https://www.govinfo.gov/content/pkg/CFR-2023-title49-vol2/xml/CFR-2023-title49-vol2-sec172-101.xml), 2023 edition, US federal regulation (public domain): UN 2203, 2189, 1295 and 1818.

**Not read here.** [Ullmann's Encyclopedia, Silicon Compounds, Inorganic](https://doi.org/10.1002/14356007.a24_001), Sections 2.1–2.5, pages 616–618, all rights reserved. Only the scope notes in #1696 were used, without numbers. Statements about the library come from its own files; related issues were read on GitHub.
