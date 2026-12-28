# Cocoa processing: dried beans to liquor, butter and powder

Discovery brief for [#751](https://github.com/ChemE-as-Code/process-library/issues/751), tracked under [#174](https://github.com/ChemE-as-Code/process-library/issues/174). Priority on the issue: P3. No process ID is reserved, and maturity and review are unassessed. This is a hand balance for scoping: no simulator calculation or engineering review took place. Numbers in square brackets refer to the source register.

## Decisions proposed

- **First model: bean to liquor.** It starts at dried, fermented beans delivered to the factory and ends at natural (not alkalised) cocoa liquor.
- **Second model: pressing as a branch.** Liquor is either sold or pressed into cocoa butter and press cake. Milling the cake to powder continues the branch.
- **Farm steps stay upstream.** Fermentation and drying at origin belong to the bean supply. They set the moisture of the delivered beans.
- **Reference press setting: cake with 11 wt% fat** (ASSUMED), which gives a fat-reduced powder. A high-fat cake is a variant.
- **Alkalisation is a variant**, because it adds water, a chemical and a drying duty.

## Route

**Bean to liquor**

1. **Cleaning.** Remove stones, dust, strings and clumped beans.
2. **Roasting.** Dry the beans, loosen the shell and develop flavour. The factories in [1] roasted at 98–120 °C for 90–95 min.
3. **Breaking and winnowing.** Crack the beans and separate the light shell from the nibs.
4. **Nib grinding.** Milling releases the fat, so the product is a liquid while warm.

The issue discussion names two other orders: roasting the nibs after a short shell-loosening heat treatment, and roasting the liquor. Both move the roasting duty behind the winnower, so they are variants of this model.

**Pressing branch**

5. **Pressing.** A hydraulic press squeezes fat out of hot liquor, at up to 550 bar according to [2]. The remaining fat in the cake is a setting.
6. **Butter finishing.** Filter the butter and, if required, deodorise it with steam.
7. **Cake milling.** Cool, break and mill the cake to powder, then temper it.

ICCO gives 200 °C for the liquor fed to the press [2]. That is far above the roasting range in [1], so do not use it as a design value without a second source.

**Alkalisation variant.** Potassium carbonate, calcium carbonate and sodium hydroxide are the usual alkalis [2]. The issue discussion places the step on nibs, liquor or cake. The factories in [1] treated the liquor with potassium carbonate and water. Dose, water and drying duty are OPEN.

## Balance per tonne of dried beans

**Basis.** 1,000 kg of delivered beans, natural liquor, all liquor sent to the press.

| Input | Value | Status |
| --- | --- | --- |
| Bean moisture | 7.0 wt% | Cited, the level manufacturers ask for [3] |
| Cleaning reject | 1.0% of beans | ASSUMED, between 0.9% [4] and 2.0% [1] (both calculated) |
| Shell | 11.5% of cleaned beans | Middle of 11–12% for main-crop West African beans [3] |
| Fat in dry nib | 56.5 wt% | Middle of 55–58% for the same beans [3] |
| Roasting loss | 4.5% of cleaned beans | Calculated from [1]: 317.52 of 7,056 kg |
| Nib lost with the shell | 1.0% of nib dry matter | ASSUMED |
| Shell left in the nibs | 2.0% of shell | ASSUMED |
| Milling loss | 0.5% of nibs | Calculated from [1]: 29.31 of 5,862 kg |
| Fat in press cake | 11 wt% | ASSUMED |

ASSUMED also:

- The reject has the same moisture as the beans and contains no fat.
- The roasting loss is all water. In practice it includes some volatiles.
- Shell and nib have equal moisture before and after roasting.
- The shell contains no fat, and the germ is counted with the nib.
- The butter is pure fat, and all water stays in the cake.
- Pressing, butter finishing and cake milling lose nothing.

**Components, kg per tonne of beans** (*Calculated*)

| Stream | Water | Fat | Fat-free solids | Total |
| --- | ---: | ---: | ---: | ---: |
| **In: dried beans** | **70.0** | **460.4** | **469.6** | **1,000.0** |
| Cleaning reject | 0.7 | 0.0 | 9.3 | 10.0 |
| Roasting loss | 44.6 | 0.0 | 0.0 | 44.6 |
| Shell stream | 3.0 | 4.6 | 107.3 | 114.9 |
| Milling loss | 0.1 | 2.3 | 1.8 | 4.2 |
| **Cocoa liquor** | **21.6** | **453.5** | **351.3** | **826.4** |
| **Total out** | **70.0** | **460.4** | **469.7** | **1,000.1** |

The 0.1 kg differences are rounding. The balance closes exactly before rounding, by construction, so closure does not validate the inputs.

**Press split.** With liquor mass *L*, liquor fat *F* and cake fat fraction *x*, the butter mass is

```text
B = (F - x * L) / (1 - x) = (453.5 - 0.11 * 826.4) / 0.89 = 407.4 kg
```

| Stream | Water | Fat | Fat-free solids | Total |
| --- | ---: | ---: | ---: | ---: |
| **In: liquor** | **21.6** | **453.5** | **351.3** | **826.4** |
| Cocoa butter | 0.0 | 407.4 | 0.0 | 407.4 |
| Press cake, equal to powder here | 21.6 | 46.1 | 351.3 | 419.0 |

One tonne of beans gives **826 kg of liquor**, or **407 kg of butter and 419 kg of powder**. Butter holds 88.5% of the fat in the beans.

### Checks against the sources

| Quantity | This balance | Nigerian factories [1] | Patent example [4] |
| --- | ---: | ---: | ---: |
| Nibs, share of beans | 83.1% | 81.4% | 81.7% |
| Winnowing loss, share of roasted beans | 12.2% | 13.0% | 11.8% |
| Butter, share of beans | 40.7% | 39.2% or 40.6% | 37.1% |
| Cake or powder, share of beans | 41.9% | 40.6% or 39.2% | 44.6% |

Source columns are calculated from masses in [1] and [4], apart from the yields that [4] states itself.

- **The nib yield is slightly optimistic**, partly because [1] rejects more in cleaning and [4] loses more mass on heating.
- **Source [1] contradicts itself.** Its results section gives 2,925 kg of powder and 2,825 kg of butter from 7,200 kg of beans. Its abstract and conclusions swap the two, so both readings are shown.
- **Source [4] is a different route.** It heats the beans by infrared and presses the nibs in screw presses. It checks the bean-to-nib steps better than the press split.
- **Composition limits.** The liquor has 54.9% fat, inside the Codex range of 47–60% [5]. Codex offers two alternative shell criteria [5]. Shell alone may be at most 1.75% on an alkali-free basis: the 2.1 kg of shell left in the nibs is about 0.26% of the natural liquor, which contains no added alkali, so it passes. Shell and germ together may be at most 5% of fat-free dry matter: shell alone is 0.6% on that basis, but the germ is not quantified here, so this criterion is not checked. The powder has 11.6% fat in dry matter and 5.2% moisture. That is the fat-reduced class (10% to below 20%) and under the 7% moisture limit [6].

### Sensitivity

One input changes at a time. Values are kg per tonne of beans.

| Case | Liquor | Butter | Cake |
| --- | ---: | ---: | ---: |
| **Reference** | **826.4** | **407.4** | **419.0** |
| Cake fat 10% | 826.4 | 412.1 | 414.3 |
| Cake fat 22% (ASSUMED high-fat setting) | 826.4 | 348.3 | 478.1 |
| Dry-nib fat 55% | 826.4 | 393.9 | 432.5 |
| Dry-nib fat 58% | 826.4 | 420.9 | 405.4 |
| Shell 11% | 830.9 | 409.7 | 421.2 |
| Shell 12% | 821.8 | 405.1 | 416.7 |
| Cleaning reject 2% | 818.0 | 403.3 | 414.7 |
| Nib lost with the shell 3% | 809.7 | 399.2 | 410.6 |

**Press setting and bean fat decide the split.** Liquor yield depends on shell, cleaning and winnowing losses instead. The two models can therefore be checked separately.

## Energy: OPEN

Two open sources report factory energy. They disagree, and neither is a design basis.

| Per tonne of beans (*Calculated*) | Electricity | Fuel |
| --- | ---: | --- |
| Nigerian factories, beans to powder [1] | 2,232 MJ (620 kWh) | None reported for roasting |
| Ghanaian factory, beans to liquor, butter, cake and powder [7] | 608 MJ (169 kWh) | 120 kg LPG, plus shell burned in the boiler |

- **Source [1] estimates electricity from motor rating, efficiency and running time**, not from metering. It assigns 58% to pressing and 26% to milling.
- **Its pressing figure looks too high.** 9,329 MJ per 7.2 t is 1,296 MJ per tonne of beans. Pressure times liquor volume at 550 bar is only about 41 MJ (liquor density of 1,100 kg/m³ ASSUMED). Losses and auxiliaries would have to explain a factor of about 30.
- **Its roasting figure omits the heat.** It records 428 MJ per batch. Evaporating the 317.52 kg lost would alone take about 718 MJ, if the loss is water (2.26 MJ/kg ASSUMED).
- **Source [7] has an unclear basis.** The table can be read as 1 kg of chocolate or as the sum of four products. Dividing by its own 2.44 kg of beans avoids that question only if all rows share the basis. Its four listed products also add up to 2.88 kg, more than the beans.
- **Lower bound for roasting here.** Evaporating 44.6 kg of water takes about 101 MJ per tonne of beans. Heating the beans, air losses and burner efficiency come on top and are OPEN.

Steam for deodorising, cooling for cake and powder, and heat for keeping liquor and butter liquid are OPEN too.

## Co-products and allocation

Pressing is a **multi-output step**, so a later entry needs an allocation decision under the hierarchy in [`docs/system-model.md`](../system-model.md). It is left open here.

- **Subdivide first.** Bean supply, cleaning, roasting, winnowing, grinding and pressing are shared. Filtration and deodorising serve only the butter. Cake cooling and milling serve only the powder.
- **Liquor sold as such leaves before the press** and carries none of the pressing burden.
- **The rule depends on prices.** On mass, butter takes 49% of the shared burden (407 of 826 kg, calculated). If the price ratio per kg exceeds 5, the hierarchy requires economic allocation instead. Prices from one source and year are OPEN.
- **Shell needs a stated destination.** The factory in [7] burns it. It can also be sold, which would make it a co-product of winnowing. Assign no credit until this is settled.

## Library interfaces

| Item | Interface |
| --- | --- |
| Chocolate manufacture (#752) | Downstream. This brief is its upstream source of liquor and butter. No brief for #752 is in the library yet. |
| `cocoa-beans` in `lci/open/coverage/candidates.yaml` | The feed. Listed as uncovered, so the bean supply has no library dataset. This brief does not change that status. |
| [Potassium carbonate brief](1671-potassium-carbonate.md) (#1671) | Supplies the alkali for the alkalisation variant. |

## Scale

ICCO put world grindings at 4,628 thousand tonnes in 2024/25, down from 4,810 thousand tonnes in 2023/24 [8]. ICCO revises these estimates each quarter. Plant capacity for a reference design is OPEN.

## Open points

- **Roaster heat and metered electricity** by unit operation, from one plant with a clear boundary.
- **Roasting conditions**, the split of the loss into water and volatiles, and exhaust treatment.
- **Winnowing performance:** nib in shell, shell in nib, and the fate of the germ.
- **Press data:** cycle time, temperature, pressure profile and cake fat from an industrial source.
- **Losses** in pressing, butter filtration, deodorising and powder milling, all set to zero here.
- **Alkalisation:** dose, water, drying duty and the added salt in the product.
- **Contaminants.** The shell is often the most contaminated part of the bean, for example with microbes, moulds and polycyclic aromatic hydrocarbons [3]. Shell use and winnowing need this check.
- **Safety.** Treat cocoa powder dust as potentially explosive until tested. Review fire risk where shell and hot beans meet.
- **Bean supply:** origin, land-use change and the farm-side mass loss.

## Next deliverable

Recommend a Tier 2 concept process for beans to natural liquor, with the press as a separate section. First obtain metered energy and press data from one plant. Then draw the block flow diagram, and decide the allocation once prices are sourced.

## Source register

All links were accessed on 2026-12-28. Only facts are used, in our own form.

1. B. S. Ogunsina et al., *Direct energy utilization in the processing of cocoa beans into powder*, [AgricEngInt: CIGR Journal 19(3) (2017) 213–218](https://cigrjournal.org/index.php/Ejounral/article/view/3949). Sections 1 to 4, Table 3. Three factories in Nigeria. Marked open access, licence not stated in the file: facts only.
2. International Cocoa Organization, [*Processing Cocoa*](https://www.icco.org/processing-cocoa/). Paragraphs on alkalisation, pressing and cocoa grinding. No open licence found: facts only.
3. CAOBISCO/ECA/FCC, *Cocoa Beans: Chocolate and Cocoa Industry Quality Requirements*, M. J. End and R. Dand (eds.), [2015, file of April 2016](https://plantscience.psu.edu/research/labs/guiltinan/cacao-for-peace/research/research-symposium-agenda-and-other-information/general-cacao-related-information/cocoa-quality-eu/cocoa-beans-industry-quality-requirements-apr-2016_en). Part 1, Sections 3.2.2 to 3.2.4. **CC BY-NC-ND 4.0**, so nothing is reproduced: facts only. A later edition may exist.
4. [US 6,015,913 A](https://patents.google.com/patent/US6015913A/en), *Method for producing fat and/or solids from cocoa beans*, Example 1. A run on 39,000 kg of beans. Patent text, facts only. Legal status not checked.
5. Codex Alimentarius, [CODEX STAN 141-1983](https://www.fao.org/input/download/standards/69/CXS_141e.pdf), cocoa mass and cocoa cake, as amended in 2014. Section 3.1. FAO/WHO copyright: limits cited as facts. FAO lists a later modification, so check the current text.
6. Codex Alimentarius, [CODEX STAN 105-1981](https://www.fao.org/input/download/standards/68/CXS_105e.pdf), cocoa powders, as amended in 2013. Sections 3.1.1 and 3.1.2. Same status as [5].
7. K. A. Boakye-Yiadom et al., *Environmental Performance of Chocolate Produced in Ghana Using Life Cycle Assessment*, [Sustainability 13(11) (2021) 6155](https://doi.org/10.3390/su13116155), **CC BY 4.0**. Table 6, cocoa bean processing rows, and the text on shell use.
8. International Cocoa Organization, [*May 2026 Quarterly Bulletin of Cocoa Statistics*](https://www.icco.org/may-2026-quarterly-bulletin-of-cocoa-statistics/), public summary. No open licence found: facts only.

**Scope pointer, no values used.** Ullmann's Encyclopedia of Industrial Chemistry, [Cocoa and Chocolate](https://doi.org/10.1002/14356007.a07_023.pub3), as identified by the issue. Licensed and proprietary, not accessed for this brief. The route variants credited to the issue discussion come from its scope note there.

**Library records.** The files named above. Data under CC BY 4.0.
