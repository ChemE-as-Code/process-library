# Cellulose ethers: purified carboxymethylcellulose as the reference case

**Unreviewed discovery brief for [#900](https://github.com/ChemE-as-Code/process-library/issues/900) under [#174](https://github.com/ChemE-as-Code/process-library/issues/174).** Priority P3. No process ID is reserved and maturity is **not assessed**.

"Cellulose ethers" is a product family, not one product. Each member already has its own brief. This page compares their routes and demonstrated scale, picks the one to model first, and sets its boundary and balance as sold.

Numbers in parentheses such as (1) point to the [source register](#source-register). *Calculated* marks our arithmetic, **ASSUMED** our choices, and **OPEN** what no open source settled.

## Answer

- **Grade:** purified sodium carboxymethylcellulose (CMC, cellulose gum) with a degree of substitution (DS) of 0.80, at least 99.5% pure on dry basis, as a milled powder with 8% moisture. DS and moisture are **ASSUMED**, as in the [CMC brief](719-carboxymethylcellulose.md), which also cites the food-additive limits behind the purity.
- **Route:** alkalisation and etherification with chloroacetic acid in an alcohol slurry, neutralisation, counter-current wash with aqueous ethanol, alcohol recovery, drying and milling.
- **Why this one:** it has the largest single plant found, about **70,000 t/a** of CMC (1, 2), that plant uses solvents as the reaction medium (1), and open recipes exist for both the reaction and the wash (6, 7).
- **Main result:** 1 t as sold needs about **792 kg of pulp, 416 kg of chloroacetic acid and 370 kg of caustic soda**, and sends **387 kg of salts** to the effluent (*calculated* at an **ASSUMED** 75% acid efficiency).
- **Not proven:** which alcohol the 70,000 t/a plant reacts in, its actual output, and any plant figure for yield, alcohol loss, steam or power.

## Members of the family and their demonstrated scale

The figures below are company statements of capacity unless noted. None is a measured output.

| Ether and brief | Etherifying agent (5) | Scale found in open sources | Decision |
| --- | --- | --- | --- |
| **Carboxymethyl (CMC)**, [#719](719-carboxymethylcellulose.md) | Chloroacetic acid | One plant, Äänekoski, Finland: about 70,000 t/a, all grades (1, 2). It makes every type, with a focus on purified CMC (3, para. 57) | **Selected**, purified grade |
| Methyl and hydroxypropyl methyl, [#720](720-methylcellulose-ethers.md) | Methyl chloride; with propylene oxide for the mixed ether | Dow, Bomlitz and Bitterfeld, Germany: 19,000 t/a of *added* capacity, announced in 2018 for 2019 and 2020 (8). Total site capacity **OPEN** | Second candidate: commercial at scale, but no total plant capacity or slurry reagent yield was found |
| Hydroxyethyl (HEC), [#721](721-hydroxyethylcellulose.md) | Ethylene oxide | SE Tylose, Germany: 16,000 t/a in 2012, with 9,000 t/a planned in Louisiana for 2014 (9). Whether the second was built was not checked | Later. Needs pressure and ethylene oxide safety work first; one US plant's ethylene oxide drives the cancer risk of the whole US source category (5) |
| Hydroxypropyl (HPC), [#722](722-hydroxypropylcellulose.md) | Propylene oxide | Inside the EPA's cellulose ether source category (5). Capacity **OPEN** | Later |
| Ethyl (EC), [#723](723-ethylcellulose.md) | Ethyl chloride ([#723](723-ethylcellulose.md)) | Dow named as a producer in 2007 (4, para. 14). Capacity **OPEN** | Later |
| Ethyl hydroxyethyl (EHEC), [#724](724-ethyl-hydroxyethylcellulose.md) | Ethyl chloride and ethylene oxide ([#724](724-ethyl-hydroxyethylcellulose.md)) | Nouryon states it is the only producer in the world (10). Capacity **OPEN** | Later: one producer, and its current recipe is not public |

For US context, the EPA counted three major-source facilities making cellulose ethers in 2019 (5). It describes one backbone for all of them: make alkali cellulose, react it, wash and purify, dry. The reagent, the wash and the by-products differ, so a shared model template is possible but one balance is not.

## Grades and routes within CMC

| Grade | Purity | Decision |
| --- | --- | --- |
| Technical | From about 50% (3, para. 12) | Variant: the same reactor without the wash |
| Intermediate purity | 95 to 99.5% (3, para. 12). About one third of the EEA market (3, para. 87) | Variant: a shorter wash. It can also be made by blending the outer two grades (3, para. 57) |
| **High purity** | Above 99.5% (3, para. 12). Needed for food, pharmaceutical and oral care use (3, para. 13) | **Selected** |

US trade law draws its line lower: "purified" there starts at 90% (11). Always state the purity with the grade name.

| CMC route | Demonstrated scale | Decision |
| --- | --- | --- |
| Alcohol slurry or solvent-borne | About 70,000 t/a at Äänekoski, where solvents and nitrogen serve as the process medium (1). The solvent is not named | **Selected** |
| Dry process without alcohol | Batch and continuous drum examples in a 1950 patent, cited in the [CMC brief](719-carboxymethylcellulose.md). Named plant and capacity **OPEN** | Variant for technical grade |

**Reaction medium.** Isopropanol is reported as the usual one for slurries, at 10 to 17% dry pulp; ethanol works at 20 to 40% (7). The base case uses aqueous isopropanol (**ASSUMED**), as in #719.

**Wash.** Nouryon, which agreed to buy the Äänekoski plant in 2020 (3, para. 6) and ran it in 2021 (2), states that it washes purified CMC with an ethanol–water mixture (10). The statement does not name a plant. It is the best evidence found for the wash solvent that #719 left open, and is adopted here at the price of two alcohols in the recovery section. A patent application by Metsä Specialty Chemicals reacts in an ethanol–isopropanol mixture and washes with 75% ethanol (7). That variant would let a mixed alcohol stream be recycled without a sharp split.

## Boundary

**Functional unit: 1 t of packed powder as sold** (8% moisture, 995 g CMC per kg of dry matter), at the plant gate. The #719 brief counts 1 t of *dry, pure* CMC instead; multiply its figures by 0.9154, then allow for the losses and excess caustic added here, to compare.

```text
pulp -> mill -> alkalisation -> etherification -> neutralisation -> filter -> wash -> strip, dry -> mill, screen -> pack
                    ^                 ^                 ^             |        |  ^        |                         |
                 caustic      chloroacetic acid        HCl            v        v  |        v                         v
                                                                   alcohol recovery <-- vapours                   product
                                                                          |
                                                                          v
                                                                    salty effluent
```

| | Inside | Outside |
| --- | --- | --- |
| Feeds | Pulp milling, day storage of liquids, nitrogen blanket | Making pulp, caustic, chloroacetic acid, HCl, alcohols and nitrogen |
| Process | All steps drawn above, including distillation of both alcohols, vent recovery and dust filters | Utilities plant |
| Outlets | Packed powder; treated vents; fines; salty effluent at the gate | Effluent treatment, distribution, use |

**Feed pulp.** The grade of the [dissolving pulp brief](898-dissolving-wood-pulp.md): at least 94% alpha-cellulose, 10% moisture. Its fitness for a 99.5% product is **OPEN**. The Äänekoski plant receives raw materials directly from the pulp mill next door (2), but the source does not name the pulp grade.

## Screening balance per tonne as sold

Reactions, for one anhydroglucose unit at DS *x*:

- C6H10O5 + *x* ClCH2COOH + 2*x* NaOH → C6H(10−x)O5(CH2COONa)x + *x* NaCl + 2*x* H2O
- ClCH2COOH + 2 NaOH → HOCH2COONa + NaCl + H2O (side reaction to sodium glycolate)
- NaOH + HCl → NaCl + H2O (neutralisation)

Inputs to the calculation:

| Quantity | Value | Basis |
| --- | --- | --- |
| Acid efficiency (share bound to cellulose) | 75% | **ASSUMED**, as in #719. The two recipes in (7) give 78% at DS 0.75 and 69% at DS 1.0 (*calculated*, taking the stated DS as achieved) |
| NaOH per mol of acid | 2.10 mol | **ASSUMED**. The same recipes use 2.09 and 2.05 (*calculated*) |
| Product lost as fines and dissolved polymer | 2% of the CMC made | **ASSUMED**; no source found |
| Caustic soda, chloroacetic acid | 50 wt%, 75 wt% | `chlor-alkali-1`, `chloroacetic-acid-1` |
| Hydrochloric acid | 32 wt% | **ASSUMED**. It adds no new anion; the recipes in (7) also use it, at 15% |
| Pulp solids that are not cellulose | 6% of dry pulp, inert, all leaving with the effluent | **ASSUMED**. In reality part reacts and stays in the product |
| Salt left in the product | 0.5% of dry matter, split like the crude salts | **ASSUMED** |

| Component | In, kg | Out, kg |
| --- | ---: | ---: |
| Cellulose | 669.7 | |
| Other pulp solids | 42.7 | 42.7 |
| Chloroacetic acid (100%) | 416.3 | |
| Sodium hydroxide (100%) | 370.1 | |
| Hydrogen chloride (100%) | 16.1 | |
| Water with pulp, caustic and acids | 622.1 | |
| CMC in the product | | 915.4 |
| CMC lost | | 18.7 |
| Sodium chloride, in product / to effluent | | 3.3 / 279.9 |
| Sodium glycolate, in product / to effluent | | 1.3 / 106.7 |
| Water, in product / to effluent and vents | | 80.0 / 688.9 |
| **Total** | **2137.0** | **2137.0** |

**Closure residual: 0.0 kg**, from unrounded values; displayed entries may differ from the totals in the last digit. All entries are *calculated*. The outlet water includes 146.8 kg formed by the reactions. Alcohols and wash water are left out: the table assumes that both are fully recycled, which no real plant achieves. This checks conservation, not performance.

As delivered, the feeds are 792 kg of pulp, 740 kg of 50% caustic, 555 kg of 75% chloroacetic acid and 50 kg of 32% hydrochloric acid.

**Sensitivity to the acid efficiency** (*calculated*):

| Efficiency | Chloroacetic acid, kg | NaOH, kg | Salts to effluent, kg |
| ---: | ---: | ---: | ---: |
| 70% | 446 | 396 | 438 |
| **75%** | **416** | **370** | **387** |
| 87% | 359 | 319 | 288 |

At 100% efficiency, with no excess caustic and no loss, the floor is 306 kg of acid, 259 kg of NaOH and 185 kg of salt.

### Wash and effluent

- **Removal needed.** The wash must take out 98.8% of the salts (*calculated*).
- **Wash ratio.** #719 found no counter-current data. Source (6) has some, from a small band filter fed with 1,000 L/h of a 10 wt% CMC suspension. Three zones with 850 L/h of 68 wt% ethanol left 0.29% NaCl. That is about **8.6 kg of wash per kg of CMC** (*calculated* with **ASSUMED** densities of 0.86 kg/L for the suspension and 0.87 kg/L for the wash). The batch recipes in (7) use about 20 to 22 kg/kg (*calculated*).
- **That wash may not be enough.** The 0.29% seems to refer to the moist cake. At an **ASSUMED** 61% moisture, close to the methanol runs, it is 0.74% on dry basis, which misses 99.5% purity before glycolate is counted. If it refers to dry matter, it passes. The source does not say. It also reports no glycolate, and does not say whether the 10 wt% CMC includes salt. **OPEN**, and the first thing to test.
- **Distillation.** Boiling the ethanol of that wash overhead at 90 wt% takes about 6.5 MJ per kg of CMC (*calculated*, **ASSUMED** latent heats of 0.84 MJ/kg for ethanol and 2.4 MJ/kg for water). This leaves out reflux, isopropanol and drying, so it is a partial figure.
- **Alcohol loss.** The wash circulates about 5.8 kg of ethanol per kg of CMC. Each percent lost per pass is about 58 kg/t (*calculated*). Actual loss **OPEN**.
- **Water is needed only to carry salt.** The feeds and reactions leave 689 kg of water, but 280 kg of NaCl needs at least 777 kg to dissolve (*calculated* with an **ASSUMED** solubility of 0.36 kg/kg). At 10 wt% salts the effluent holds about 3.5 t of water per tonne of product. The real volume is **OPEN**.
- **Oxygen demand.** The glycolate alone takes about 52 kg of oxygen per tonne (*calculated*). Alcohol residues and lost polymer add to it.

## Overlap with the library

`coverage.yaml` and `chemicals/chemicals.yaml` have no cellulose ether entry, and no process makes one. `lci/open/chemicals-organics-b3.yaml` holds two Tier-0 estimates: `carboxymethylcellulose-sodium-monochloroacetic` (technical grade, no hydrolysis) and `methyl-cellulose-chloromethane`. The first counts 0.334 kg of acid per kg, a stoichiometric floor for dry CMC, and would be replaced by a model of this case.

| Entry or brief | Relation | LCI dataset |
| --- | --- | --- |
| [Dissolving pulp brief](898-dissolving-wood-pulp.md) (#898) | **Pulp feed**; no process yet | `pulp-dissolving` in `lci/open/pulp-paper.yaml`, an ASSUMED multiple of `kraft-pulp-1` |
| `kraft-pulp-1` | Paper-grade pulp; comparison and proxy only | Yes |
| `chloroacetic-acid-1` | **Feed**, 75 wt% solution | Yes |
| `chlor-alkali-1` | **Feed**, 50 wt% caustic soda | Yes |
| `hydrogen-chloride-1` | Feed for neutralisation; grade match **OPEN** | Yes |
| `isopropanol-1`; `ethanol-1` or `bioethanol-1` | Alcohol make-up | Yes, all three |
| `viscose-staple-1` | Also buys dissolving pulp and makes alkali cellulose; no exchange | No, design brief only |
| `ethylene-oxide-1`, `propylene-oxide-1`, `chloromethane-1` | Feeds of the rejected family members only | Yes |
| `ethyl-chloride-1` | Feed of the rejected ethyl ethers only | No, design brief only |
| [Toothpaste brief](1638-toothpaste.md) (#1638) | Uses CMC as binder; a customer | No |
| `pvc-1` | Its suspending agents include a small amount of a cellulose ether, lumped with polyvinyl alcohol in `lci/mappings.yaml`; type not matched to this grade | Yes |

## Open points

1. **Plant route.** Reaction solvent, wash train and grade split at Äänekoski. The [environmental permit of 2015](https://docplayer.fi/18507055-Paatos-nro-4-2015-1-lansi-ja-sisa-suomi-dnro-lssavi-4652-2014-annettu-julkipanon-jalkeen-28-1-2015.html) and a [thesis on the plant's heat use](https://lutpub.lut.fi/handle/10024/160810) are the best leads. Neither could be opened in this run, so nothing here rests on them.
2. **Wash.** Basis of the residual salt figures, glycolate removal, and stage efficiency at 99.5% purity.
3. **Two alcohols.** Whether an ethanol wash can share one column with isopropanol slurry liquor, or whether the mixed medium of (7) is the better base case.
4. **Water in the reactor loop.** #719 shows that recycled alcohol may return too wet. The ethanol wash does not remove that problem.
5. **Utilities.** No open plant figure for steam, power, cooling or nitrogen.
6. **Pulp.** Alpha-cellulose and viscosity limits of a buyer, and what the other pulp solids do to purity.
7. **Capacity.** The 70,000 t/a covers all grades of one site. A design capacity for a purified line is **OPEN**.
8. **Hazards. Not assessed.** The Äänekoski safety notice names fire from flammable chemicals and dust, and ammonia from its refrigeration units (1). Chloroacetic acid contact and heat release during alkalisation also need study.

## Recommendation

**Keep P3 for the family and model purified CMC first, through [#719](https://github.com/ChemE-as-Code/process-library/issues/719).** Do not open a separate process for #900: it would duplicate #719. Next, close the alcohol, water and salt loops in a block flow diagram, using (6) for the wash and (7) for the reactor. Take up methylcellulose second, once a plant capacity and a slurry reagent yield are sourced.

Raising the priority would need a plant record of yield, alcohol loss and energy use. The scale is documented; the engineering data are not.

## Source register

All rights are reserved for (2) and (8) to (10): only facts are used. Patents: facts only, no licence to practise implied. All web sources were read on 2026-12-29.

1. Äänekoski mill site, [public safety notice 2019](https://www.jyvaskyla.fi/sites/default/files/atoms/files/kspela_aanekosken_tehdasintegraatin_turvallisuustiedote_2019.pdf) (in Finnish), PDF p. 4, section on CP Kelco. Capacity, raw materials, solvent and nitrogen medium, hazards. Reuse terms not stated; facts only.
2. Metsä Fibre, [Äänekoski is a unique manufacturing environment for CMC](https://www.metsagroup.com/metsafibre/news-and-publications/news-and-releases/stories/2021/aanekoski-is-a-unique-manufacturing-environment-for-cmc/), 24 August 2021. "Up to" 70,000 t/a.
3. European Commission, [Case M.9756, Nouryon / CP Kelco](https://ec.europa.eu/competition/mergers/cases1/202040/m9756_340_3.pdf), 2020, public version. Grades, plants and market structure. Plant capacities are blacked out.
4. European Commission, [Case M.4550, Dow / Wolff Walsrode](https://ec.europa.eu/competition/mergers/cases/decisions/m4550_20070620_20310_en.pdf), 20 June 2007. Family members and producers.
5. US Environmental Protection Agency, [84 FR 47346](https://www.govinfo.gov/content/pkg/FR-2019-09-09/html/2019-18330.htm), 9 September 2019. Process steps and reagents (pp. 47349–47350), risk driver (p. 47362), number of facilities (p. 47365). Public domain.
6. [US 4,404,370, Purification of cellulose and starch ethers with counter current washing](https://patents.google.com/patent/US4404370A/en), 1983. Examples 1, 3 and 6 and Table 1.
7. Metsä Specialty Chemicals, [EP 0879827 A2, Method for preparing alkali carboxymethyl cellulose](https://patents.google.com/patent/EP0879827A2/en). Description, examples 1 and 2.
8. Dow announcement in [chemeurope.com](https://www.chemeurope.com/en/news/1158673/dow-expands-production-capacity-of-methyl-cellulose.html), 5 December 2018.
9. Shin-Etsu Chemical, [news release on a US HEC plant](https://www.shinetsu.co.jp/en/news/news-release/shin-etsu-will-construct-a-hydroxyethyl-cellulose-hec-plant-in-the-u-s/), 1 May 2012.
10. Nouryon, [Cellulose ethers](https://www.nouryon.com/products/cellulose-ethers/), the page named in #900. Ethanol–water wash; sole-producer statement.
11. US Department of Commerce, [antidumping orders on purified carboxymethylcellulose](https://govinfo.gov/content/pkg/FR-2005-07-11/pdf/05-13500.pdf), 11 July 2005, scope section. Public domain.

Atomic masses: C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) (MIT licence), as in #719. Library records: the files and process folders named above (CC BY 4.0).

**Scope pointers, not used for values:** [Ullmann's, Cellulose Ethers](https://doi.org/10.1002/14356007.a05_461.pub2) and the [Kirk-Othmer chapter](https://doi.org/10.1002/0471238961.0305121213011005.a01). Not accessed for this brief.
