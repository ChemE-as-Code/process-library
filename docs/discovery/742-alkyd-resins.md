# Long-oil soybean alkyd resin solution by alcoholysis and xylene reflux

**First model proposed for [#742](https://github.com/ChemE-as-Code/process-library/issues/742)** (tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174)): refined soybean oil is alcoholised with glycerol, the partial esters are condensed with phthalic anhydride while refluxing xylene carries the water out, and the resin is thinned with mineral spirits. The product is a long-oil alkyd (60% oil length) sold as a solution at **60 wt% nonvolatile content**. Candidate name `alkyd-resin-1`; no process ID is reserved. This is an unreviewed brief: maturity is unassessed, and grade, capacity and solvent await agreement. Numbers in parentheses such as (1) point to the source register, which also states the reuse terms. Every design value without a source is **ASSUMED** or left **OPEN**.

## Grade

Oil length is the triglyceride content as a percentage of the final resin weight (2, col. 1 l. 41–44; col. 6 l. 27–29). Resins with 55–70% oil and 20–30% phthalic anhydride are classed as long oil (3, p. 95). An open-access review names soybean among the usual oils for long-oil resins, with glycerol or pentaerythritol as polyol, and reports good solubility in aliphatic solvents (13, section 3.1.1). That fits the choice of oil, polyol and thinner here.

| Property | Reference case | Evidence |
| --- | --- | --- |
| Oil and oil length | Soybean oil, 60% | Test 4 of 1 (table, col. 3) |
| Polyol | Glycerol, 15% excess over the acid | Test 4 of 1. A 10–25% excess is called satisfactory in 2 (col. 6 l. 19–26, for isophthalic acid) |
| Dibasic acid | Phthalic anhydride only | Test 4 of 1 |
| Acid number | 5 mg KOH/g | Test 4 of 1. The basis is not stated; taken per gram of nonvolatile resin, **ASSUMED** |
| Nonvolatile content | 60 wt% | Test 4 of 1 |
| Thinner | Mineral spirits (white spirit) | Test 4 of 1. The boiling range and aromatics content are **OPEN** |
| Viscosity, colour | **OPEN** as a specification | 1 gives Gardner values for one sample |

This grade was chosen because one patent states its oil length, polyol excess, acid number, solids and solvent together. That patent uses the grade as the comparison for its own invention, and says phthalic alkyds are of relatively poor quality at long oil lengths (1, col. 1 l. 17–18). It is a simple reference recipe, not a claim about the best product.

**Named variants, not modelled:** short- and medium-oil resins (the 40% resin in 1 is cut to 50% solids in xylene), pentaerythritol or isophthalic acid resins, tall-oil fatty acid resins, water-borne, high-solids, styrenated and urethane-modified resins, and resin sold at 100% solids.

## Route choice

### Source of the fatty acid groups

| Route | What the sources show | Decision |
| --- | --- | --- |
| Alcoholysis (monoglyceride), two stages | The most used process in the US in 1985 (3, p. 112). Oil and polyol first form partial esters over a basic catalyst; the anhydride follows. Complete soybean oil recipes are available (1, 4), and recent open-access laboratory work uses the same two stages (14, 15, 16) | **Selected**: open recipes, and it uses the oil directly |
| Fatty acid, one stage | All reactants are charged together, with a wider choice of fatty acids (3, p. 114). That report found no typical recipe. The fatty acids must first be split from the oil, which adds cost; the cook is shorter but needs closer control against gelation (17, section 1) | Variant. It needs split fatty acids and about doubles the water (see the balance) |
| Mixed oil and fatty acid | Soybean oil and its fatty acids are cooked together with phthalic anhydride and polyols (5, col. 5–6) | Variant |
| Acidolysis | Works with isophthalic and terephthalic acid; phthalic anhydride needs a different procedure (2, col. 2 l. 6–18) | Out of scope |

### Water removal and solvent handling

| Option | What the sources show | Decision |
| --- | --- | --- |
| Solvent (azeotropic) process | Xylene, typically 3–10% of the batch, refluxes; a decanter removes the water and returns the xylene (3, p. 112). Reported gains: better colour, smaller anhydride and polyol losses, lower temperature, shorter cycles and easier cleaning (3, pp. 102–103). A later patent calls this the main mode for alkyds (9). Three open-access papers also remove the water with xylene (14, 15, 16) | **Selected** |
| Fusion process | No solvent; water leaves as vapour and may be vented (3, p. 112). Cheaper to build, with less strict safety needs (3, p. 103). One soybean recipe finishes at 288 °C (4, col. 2 l. 26–39) | Variant. No xylene loop, but a hotter cook and more fume to treat |

Two solvents with different duties therefore cross the boundary:

- **Xylene** is a process aid. It circulates between kettle, condenser and decanter and is distilled off before thinning, as in 1 (col. 3 l. 23–24). Whether it is reused in the next batch or partly left in the product is **OPEN**.
- **Mineral spirits** is part of the product. It is added in the thinning tank and leaves with the resin.

## Proposed basis and battery limits

| Item | Basis | Evidence |
| --- | --- | --- |
| Functional unit | 1 t of resin solution at 60 wt% nonvolatile, at the plant gate; also reported per t of nonvolatile resin | Solids from 1; unit **ASSUMED** |
| Operation | Batch | Sourced: both routes are batch, because continuous reactors foul with cross-linked material (3, p. 102) |
| Batch size | **OPEN** | For scale only: a US resin plant lists polyester-alkyd kettles of 4,000–15,000 US gal, about 15–57 m³ (6, Table 5). It mainly makes unsaturated polyesters |
| Capacity, operating time, site | **OPEN** | US plant capacities were treated as proprietary (3, p. 97). The producer named in #742 gives one figure for a portfolio of over 60 alkyd and polyester resins (10) |

| Step or stream | In or out | Status |
| --- | --- | --- |
| Charging of oil and glycerol, alcoholysis under inert gas | Inside | Sourced (1, 3) |
| Esterification with phthalic anhydride | Inside | Sourced (1, 3) |
| Reflux condenser, decanter, xylene return, water draw-off | Inside | Sourced (1, 3) |
| Xylene strip after the cook | Inside | Sourced (1) |
| Thinning in a separate tank, filtration, storage | Inside | Sourced (3, p. 112) |
| Filling into tankers or drums | Inside | **ASSUMED** |
| Off-gas treatment of kettle, condenser and thinning vents | Inside | Vents sourced (3, p. 118). Thermal oxidiser **ASSUMED**, as in 6 |
| Hot-oil heating and kettle cooling | Inside | **ASSUMED**; duties **OPEN** |
| Reaction water | Leaves at the gate to wastewater treatment | Sourced as a waste stream (3, p. 113); its load is **OPEN** |
| Manufacture of oil, glycerol, anhydride, solvents and catalyst | Outside | **ASSUMED** split |
| Driers, pigment grinding, paint making, application and film drying | Outside | **ASSUMED** split. The mineral spirits evaporate in use, so a cradle-to-grave study must add them |

**First flowsheet.** Oil and glycerol charge → alcoholysis in the kettle → anhydride and xylene charge → esterification with condenser and decanter → xylene strip → cooling → thinning tank with mineral spirits → filter → product tank. Vents from the kettle, condenser and thinning tank go to the oxidiser.

## Operating conditions reported

These are evidence, not design values. Sources 1 and 4 are small-scale recipes; the report in 3 summarises industry practice from encyclopedias and a handbook, so its values are second-hand.

| Step | Solvent cook (1, test 7, col. 3 l. 3–26) | Fusion cook (4, example 1, col. 2 l. 26–43) | Industry summary (3, pp. 105 and 112) |
| --- | --- | --- | --- |
| Alcoholysis | 250 °C, about 45 min, calcium hydroxide | 232 °C, 30 min, 0.04% lime on oil (calculated) | 230–250 °C with a catalyst, 280 °C or more without |
| Endpoint of alcoholysis | Clear in six volumes of methanol | Time | Not stated |
| Esterification | 230 °C, 6 h | 232 °C for 10 min, then 288 °C for 2 h | 210–260 °C; 5–16 h reaction time |
| Entrainer | Xylene, 6.2% of the reactants (calculated) | None | Xylene, 3–10% of the batch |
| Final acid number | 9 | 5–7 | Set by the product |
| Thinning | Mineral spirits to 60% solids | Mineral spirits to 66% solids | Solvent in a mixing tank |

Test 7 of 1 also contains trimellitic acid. Test 4, the reference case, is described as the same procedure with phthalic anhydride alone (col. 3 l. 57–61). Temperatures from 4 are converted from °F.

### Open-access laboratory evidence

Three papers under CC BY 4.0 describe the selected sequence: alcoholysis, then phthalic anhydride with xylene as entrainer. They support the route and its temperature window. All are flask experiments and none makes the reference grade, so no value in the balance is taken from them.

| Item | Soybean oil (14, section 2; tables 2 and 3) | Rubber seed and linseed oil (15, sections 2.2 and 3.2) | Sunflower oil, phthalic reference resin (16, section 2) |
| --- | --- | --- | --- |
| Polyol | Pentaerythritol | Glycerol | Glycerol |
| Alcoholysis | 235 °C, 2 h, lead oxide, nitrogen | 230–250 °C, lead oxide | 220 °C, 1.5 h, sodium carbonate |
| Endpoint of alcoholysis | Clear in two volumes of methanol | Clear in methanol, 1:3 | Clear in five parts of 95% ethanol |
| Esterification | 245 °C | 230–250 °C, nitrogen | 240 ± 5 °C |
| Xylene | 5% of the oil weight | Used; amount not given | 5 mL on a charge of about 20 g, or some 22 wt% (calculated) |
| Final acid number, mg KOH/g | 7.2 | 8.6–10.1 | Below 20 (stopping criterion) |
| Difference from the reference case | Polyol; the charge masses are not given | Oil; 50% oil; glycerol far above the anhydride's acid groups | Oil; a little maleic anhydride besides the phthalic; about 73% oil length and 4% glycerol excess (calculated); cut to about 60% solids in o-xylene |

In 14 the acid number falls from 95 at 30 min to 20 at 90 min and 7.2 at 150 min (table 3): the last few units take a large part of the cook. The authors stop at 7.2 because they consider the resin close to its gel point (section 3.2). The reference case asks for 5 with another polyol, so this is a warning to test, not a limit that carries over.

## Balance per tonne of solution

**Reactions.** Alcoholysis only moves fatty acid groups between glycerol units and releases no water. The anhydride opens onto one hydroxyl without water; its second acid group then releases one water:

C8H4O3 + 2 R–OH → C6H4(COOR)2 + H2O

Atomic masses (g/mol) are those of the MIT-licensed `chemicals` library (7): C 12.0107, H 1.00794, O 15.9994, K 39.0983. They give glycerol 92.0938, phthalic anhydride 148.1156, water 18.0153 and KOH 56.1056 kg/kmol.

1. Nonvolatile resin: 0.60 × 1000 = 600 kg. Soybean oil at 60% oil length: 0.60 × 600 = 360 kg. Mineral spirits: 400 kg.
2. Free acid at an acid number of 5: 600 × 5 / 56.1056 / 1000 = 0.05347 kmol. All of it is **ASSUMED** to be unreacted second acid groups of the anhydride.
3. With *P* kmol of anhydride, glycerol at 15% hydroxyl excess is 1.15 × 2*P* / 3 = 0.76667 *P*, and water is *P* − 0.05347.
4. The resin mass fixes *P*: 360 + 148.1156 *P* + 92.0938 × 0.76667 *P* − 18.0153 (*P* − 0.05347) = 600, so *P* = 1.19098 kmol.
5. Degree of esterification, counted on both acid groups: 1 − 0.05347 / (2 × 1.19098) = 97.8%.

| Component | kmol | kg per t of solution | kg per t of nonvolatile resin |
| --- | ---: | ---: | ---: |
| *In* | | | |
| Soybean oil | – | 360.000 | 600.000 |
| Glycerol, 100% | 0.9131 | 84.090 | 140.149 |
| Phthalic anhydride | 1.1910 | 176.403 | 294.005 |
| Mineral spirits | – | 400.000 | 666.667 |
| **Total in** | | **1020.493** | **1700.821** |
| *Out* | | | |
| Nonvolatile resin | – | 600.000 | 1000.000 |
| Mineral spirits in product | – | 400.000 | 666.667 |
| Water of reaction | 1.1375 | 20.493 | 34.154 |
| **Total out** | | **1020.493** | **1700.821** |

Closure residual: **0.000 kg** at the displayed precision, from unrounded values. The resin mass is itself set by this balance, so the closure checks the arithmetic, not the process. **ASSUMED**: no material loss, no xylene left in the product, dry feeds, no free fatty acid in the oil, and no catalyst mass.

**Checks against the patents**

- Test 7 of 1 gives its charge. With glycerol at 95% (**ASSUMED**, the text says only "commercial"), the same equations return 14.7% excess and 58.8% oil length, against about 15% and 60% stated. With pure glycerol the excess would be 20.8%.
- Example 1 of 4 works out at 50% oil length and 18% glycerol excess, a medium-oil resin.
- The anhydride charge is 29.4% of the resin, inside the 20–30% long-oil class (3).

### Range of the assumptions

One value is changed at a time; kg per t of solution.

| Case | Glycerol | Anhydride | Water | Esterification |
| --- | ---: | ---: | ---: | ---: |
| Base: acid number 5, 15% excess, 60% oil, no loss | 84.1 | 176.4 | 20.5 | 97.8% |
| Acid number 2 | 84.3 | 176.8 | 21.1 | 99.1% |
| Acid number 15 | 83.4 | 175.0 | 18.4 | 93.2% |
| Glycerol excess 10% | 81.7 | 179.1 | 20.8 | 97.8% |
| Glycerol excess 25% | 88.7 | 171.2 | 19.9 | 97.7% |
| Oil length 55% (330 kg oil) | 94.6 | 198.5 | 23.2 | 98.0% |
| Oil length 65% (390 kg oil) | 73.5 | 154.3 | 17.8 | 97.4% |
| Reactant loss 3% (371 kg oil) | 86.7 | 181.9 | 20.5 | 97.8% |
| Reactant loss 10% (400 kg oil) | 93.4 | 196.0 | 20.5 | 97.8% |

The loss cases use the 3–10% overall system loss reported in 3 (p. 114), applied equally to the three reactants (**ASSUMED**). Loss and oil length matter far more to the feed demand than the acid number does. The solids content scales the rest: at 50% or 70% nonvolatile, the thinner is 500 or 300 kg/t and the water 17.1 or 23.9 kg/t.

### Xylene loop

- **Inventory.** At the 6.2% of test 7, a charge of 620 kg holds 38 kg of xylene per tonne of solution; at 3–10% it is 19–62 kg.
- **Circulation.** **OPEN**. No source read gives a reflux rate, and this brief does not derive one.
- **Illustrative equilibrium estimate, not a design value.** Suppose pure liquid water and pure liquid xylene, fully immiscible, boil together at 101.325 kPa with no inert gas and no resin (**ASSUMED**). The vapour pressure correlations in 7 then give about 93–94 °C and 1.6 kg (o-xylene) to 1.8 kg (m-xylene) of xylene per kg of water in the vapour. Scaled to 20.5 kg of water, that is 32–38 kg of xylene per tonne of solution. It shows the order of magnitude only.
- **Why it does not bound the kettle.** The kettle holds a resin melt at about 230 °C, with xylene dissolved in it, not two boiling liquid layers. The overhead ratio there follows from the rate of water release, the activity of xylene in the resin, the heat input, the inert gas flow and the xylene return. The real circulation may therefore lie above or below the estimate. A design value needs vapour–liquid data for xylene in the resin or a measured reflux rate.
- **Make-up.** **OPEN**. Each percent of the 38 kg inventory lost per batch is 0.38 kg/t. The loss routes are the vents, the decanter water and the resin.

**Fatty acid variant.** Making the same resin from fatty acids adds one water per acid group. With trilinolein (879.38 kg/kmol) as an **ASSUMED** stand-in for the oil, that is 22 kg more, or about 43 kg of water per tonne.

## Overlap with the library

`coverage.yaml` has no entry for alkyd resin and no process makes it. `lci/open/coverage/candidates.yaml` ranks it 584, with ASSUMED volume and intensity and the status `open-activity`. That activity is `alkyd-resin-soybean-oil-phthalic-glycerol` in `lci/open/chemicals-organics-b3.yaml`, a Tier-0 estimate per kg of resin **solids** at 55% oil length.

It counts oil, anhydride, glycerol, 1.2 MJ/kg of gas heat and 0.1 kWh/kg of electricity, and one water per anhydride. The recipe and both energy figures are ASSUMED there and are not evidence here. It counts no thinner, xylene or losses. Its glycerol is 46% above the anhydride's acid groups (calculated), against 15% here and 10–25% in 2; whoever revises that entry should check this.

| Existing entry or issue | Relation to this brief |
| --- | --- |
| `soybean-oil-refined` in `lci/open/soybean-oil.yaml` | **Feed.** Open screening activity, without land-use change |
| `phthalic-anhydride-1` ([#480](https://github.com/ChemE-as-Code/process-library/issues/480)) | **Feed.** 99.99 wt% melt; molten charging avoids opening the hot kettle |
| `glycerol-1` | **Feed.** 99.7 wt% |
| `btx-1` | **Feed.** Its mixed xylenes suit the xylene make-up better than the pure isomers of `p-xylene-1` |
| `pentaerythritol-1`, `isophthalic-acid-1` | Feeds of the variants only |
| `tall-oil-crude-soap-acidulation` in `lci/open/chemicals-organics-b3.yaml` | Upstream of a tall-oil variant. It is crude oil, not the fatty acid fraction |
| `polyester-polyols-1` | **Comparison.** Another polyester made by esterification; no material exchange |
| [#1165](https://github.com/ChemE-as-Code/process-library/issues/1165) unsaturated polyester resins | **Comparison.** Similar kettles, but thinned in styrene |
| [#1135](https://github.com/ChemE-as-Code/process-library/issues/1135) paints and coatings | Downstream user of the solution |
| [Rosin derivatives brief](1676-rosin-derivatives.md) (#1676) | Shares the polyol melt esterification |

**Gaps that stay:** mineral spirits, 40% of the product mass, has no entry. `aromatic-solvent-naphtha-c9-distillation` is an aromatic solvent and no substitute. Also missing are split soybean or tall-oil fatty acids ([#978](https://github.com/ChemE-as-Code/process-library/issues/978), [#810](https://github.com/ChemE-as-Code/process-library/issues/810)) and the alcoholysis catalyst.

## Open points

**Vapour losses.** The published factors disagree widely, and none is for this product. AP-42 gives 80 kg of uncontrolled organic vapour per t of product for alkyd varnish, rated C (8, Table 6.4-1). The permit in 6 uses 4.8 lb per short ton of resin for the kettles, or 2.4 kg/t, citing a US EPA factor that was not read. The first is 33 times the second. The loss must come from condenser temperature, inert gas flow and vapour–liquid data. Vents can carry polyol and anhydride as well as solvent (3, p. 118).

**Thinning.** Hot resin meets a flammable solvent, so the drop temperature, solvent flash point, order of addition and inerting decide both the loss and the hazard. In 3 the resin is run into a kettle that already holds the solvent (p. 114).

**Heat and thermal hazard. Not assessed.** Reference 2 describes the esterification with water evolution as endothermic (col. 3 l. 3–4). Ring opening of the anhydride was not found quantified; it is expected to release heat (**ASSUMED**), so the anhydride charge needs its own heat balance. Other points to resolve: foaming and sudden water release, since glycerol charged too hot makes water flash explosively (2, col. 2 l. 58–60); fumes of steam, acrolein and anhydride when a hot kettle is opened (2, col. 1 l. 57–61); air entry; and relief sizing.

**Endpoint and gelation.** Acid number and viscosity are followed together (3, p. 112). One soybean oil cook was stopped at an acid number of 7.2 for fear of gelation (14, section 3.2), though with pentaerythritol. A kinetic model with open terms was not found. As a first check, the Carothers average functionality of the recipe is 1.93 with trilinolein as the oil. Below 2, that simple criterion predicts no gel even at full conversion. It ignores unequal reactivity and coupling of the double bonds, so it does not prove a safe margin.

**Energy.** No measured heat, power or cooling demand was found; 3 reports the same gap (p. 114).

**Reaction water.** Dissolved xylene, glycerol, anhydride and light acids in the 20 kg of water per tonne are not quantified. Cleaning caustic and filter cake are also missing from the balance.

**Catalyst.** 3 describes litharge as commercial practice (p. 112). A lead-free catalyst is proposed (**ASSUMED**: calcium hydroxide, as in 1). Its dose in 1 is not stated, and lime can leave the resin cloudy (4, col. 1 l. 24–35). Sodium carbonate has also been used in the laboratory (16, section 2).

**Plant data.** No capacity, batch time or yield for a single alkyd grade with open reuse terms was found. The industrial evidence in 3 dates from 1985. EU reference documents (BREFs) were not read, so European emission levels remain to be checked.

## Next deliverable

A block flow diagram and batch recipe for one kettle, with a component balance that closes on water, xylene and mineral spirits. Check the charge against test 7 of 1. First agree on the grade (soybean oil, 60% oil length, 60% nonvolatile in mineral spirits), the capacity, the batch size and the fate of the xylene. No 3D work is proposed.

## Source register

Entries 1–8 are numerical sources. Entries 9–11 are qualitative: no design values are taken from them. Entry 12 is a scope pointer, **not used for values**. Entries 13–17 are open-access papers under CC BY 4.0: they support the route and give laboratory conditions for comparison, and no balance value comes from them.

1. Bolton and Van Strien (Standard Oil Company, Indiana), [US 2,960,485, Alkyd resin from phthalic acid a tribasic acid](https://patents.google.com/patent/US2960485A/en), 1960. Whole description, tests 4 and 7 and the table read in the scan. Reuse: see the patent note.
2. Carlston (California Research Corporation), [US 2,991,259, Preparation of alkyd resins involving the acidolysis of triglyceride oils, isophthalic and terephthalic acids](https://patents.google.com/patent/US2991259A/en), 1961. Columns 1–6 read in the scan. Reuse: see the patent note.
3. Radian Corporation for the US Environmental Protection Agency, [Industrial Process Profiles for Environmental Use, Chapter 10: The Plastics and Resins Production Industry](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=91023TNT.TXT), EPA/600/2-85/085, July 1985, section 4, printed pages 95–119. A US government report, written by a contractor; no copyright notice was seen in the parts read. It cites encyclopedias and a handbook for its process data. Only single facts are used, in our own words. Its typical alcoholysis recipe is not used: it lists more catalyst than anhydride, probably an error.
4. Marling (Monsanto Chemical Company), [US 2,479,951, Oil-modified alkyd resin manufacture](https://patents.google.com/patent/US2479951A/en), 1949. Columns 1–2, examples 1 and 2 read in the scan. Reuse: see the patent note.
5. [US 6,534,624 B2, Process for producing alkyd resins](https://patents.google.com/patent/US6534624B2/en), 2003. Columns 5–6 read in the scan. Used for the mixed oil and fatty acid route. Reuse: see the patent note.
6. Oklahoma Department of Environmental Quality, [draft permit memorandum 98-215-C (M-7)](https://applications.deq.ok.gov/permitspublic/storedpermits/8172.pdf), Interplastic Corporation, Pryor Resin Manufacturing Plant, 22 March 2022, section II and the kettle tables. Public record of a state agency without a stated licence; single facts only.
7. C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2: `chemicals.elements.periodic_table`, and the vapour pressure coefficients of water, o-xylene and m-xylene in `chemicals.vapor_pressure.Psat_data_Perrys2_8`. [MIT licence](https://github.com/CalebBell/chemicals/blob/master/LICENSE.txt). Only calculated results are shown.
8. US Environmental Protection Agency, [AP-42, section 6.4, Paint and Varnish](https://gaftp.epa.gov/ap42/ch06/s04/final/c06s04_1995.pdf), 5/83, reformatted 1/95, Table 6.4-1. US government work.
9. [US 9,321,883 B2, Biobased alkyd resin and process for manufacturing such an alkyd resin](https://patents.google.com/patent/US9321883B2/en), 2016. The passage on azeotropic and melt modes was read in the web text, not the scan. Reuse: see the patent note.
10. Serkim Resin, [corporate page](https://www.serkimresin.com/en/corporate), named in #742. Company website, all rights reserved; it shows only that alkyds are made industrially as part of a portfolio.
11. Library records at the time of writing: `coverage.yaml`, `lci/open/coverage/candidates.yaml`, `lci/open/chemicals-organics-b3.yaml`, `lci/open/soybean-oil.yaml` and the process folders named above. Data under CC BY 4.0. Feed strengths and the existing estimate are quoted from these.
12. [Alkyd Resins, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a01_409), listed in #742. All rights reserved; not accessed for this brief.
13. C. Dizman and E. Cerrahoğlu Kaçakgil, *Alkyd resins produced from bio-based resources for more sustainable and environmentally friendly coating applications*, Turkish Journal of Chemistry 47(1):1–23, 2023, [doi:10.55730/1300-0527.3511](https://doi.org/10.55730/1300-0527.3511). Section 3.1.1 used. Reuse: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
14. S. Abbas and Z. Ahmad, *Synthesis and Study of Thermo Physical Properties of Phthalic anhydride glycerol Resin (PAGR) from Soybean Oil*, Journal of Materials Science Research 9(1):42, 2020 (online December 2019), [doi:10.5539/jmsr.v9n1p42](https://doi.org/10.5539/jmsr.v9n1p42). Section 2, sections 3.1–3.3 and tables 1–3 used. The title says glycerol, but the method uses pentaerythritol. Reuse: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
15. Otabor, Ifijen, Mohammed, Aigbodion and Ikhuoria, *Alkyd resin from rubber seed oil/linseed oil blend: A comparative study of the physiochemical properties*, Heliyon 5(5):e01621, 2019, [doi:10.1016/j.heliyon.2019.e01621](https://doi.org/10.1016/j.heliyon.2019.e01621). Section 2.2 with table 1, and the acid values of the resins in section 3.2 with table 3, used. Reuse: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
16. V. Klushin and others, *Biorenewable FDCA-Based Alkyd Resins for More Sustainable Wood Coatings*, Polymers 17(22):3022, 2025, [doi:10.3390/polym17223022](https://doi.org/10.3390/polym17223022). Section 2 (synthesis) and table 1 used, for the phthalic anhydride reference resin only. Reuse: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
17. A. Hadzich and others, *NMR and GPC Analysis of Alkyd Resins: Influence of Synthesis Method, Vegetable Oil and Polyol Content*, Polymers 15(9):1993, 2023, [doi:10.3390/polym15091993](https://doi.org/10.3390/polym15091993). Section 1 used, for the comparison of the monoglyceride and fatty acid processes. Reuse: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Single facts from entries 13–17 are restated in our own words with attribution; no text, table or figure is reproduced. Values marked calculated are ours.

Patent note: the [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) state that the text of a US patent is typically not subject to copyright restrictions, except where it carries a notice under 37 CFR 1.71(d). No such notice was seen in the parts read. Whether any patent listed here is still in force was not checked.
