# Chloromethanes: chloroform from methanol and chlorine

**First model proposed for [#915](https://github.com/ChemE-as-Code/process-library/issues/915)** (parent tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174), priority P3): **chloroform for HCFC-22, made by chlorinating methyl chloride, with the by-product HCl returned to make that methyl chloride from methanol.** Dichloromethane and carbon tetrachloride leave the same plant as co-products.

This is an unreviewed brief. Maturity and review are **not assessed**, and no process ID is reserved. Numbers in brackets such as [1] point to the [source register](#source-register). **ASSUMED** marks a choice or estimate without a source. *Calculated* marks a value derived here. **OPEN** marks a value still to be found.

What the evidence supports:

- **Feeds and products: usable.** A sale listing for a real 26,000 t/a plant gives its chlorine, methanol, product, carbon tetrachloride and acid rates [1]. The split below closes on them, and two rates not used in the calculation agree within about 10%.
- **Product split: sensitive.** The listing gives chloroform and dichloromethane only as a sum. A 2% change in chlorine moves the dichloromethane share a lot (see [below](#how-the-split-was-derived)).
- **Chlorination energy: OPEN.** No open figure was found for the reactor, refrigeration or product columns.

## Product choice

`chloromethane-1` already makes methyl chloride. The new entry should therefore make one of the higher chloromethanes.

| Product | Evidence of volume and use | Library consumer today | Decision |
| --- | --- | --- | --- |
| **Chloroform** | 990,395 t of HCFC-22 went to feedstock use in 2024 [2, table 5.1, p. 55]. That needs about **1,367 kt of chloroform** (*calculated*). In the US, HCFC-22 took 85% of chloroform in 1981 [3, p. 9] | The brief `tetrafluoroethylene-1` needs 23.9 kt/a at its 10 kt/a scale | **Reference case** |
| Dichloromethane | 104.7–119.7 kt/a made in or imported to the US, 2012–2015 (*calculated* from pounds) [4, table 1-2, p. 45]. World volume: **OPEN** | `polycarbonate-1` buys 0.16 kg/h, about 1.3 t/a | **Variant A.** The US restricted its uses in 2024 [5] |
| Methyl chloride | One producer announced in 2019 a planned capacity expansion of over 30% for silicones, surfactants and other uses; completion not verified [6] | `methylchlorosilanes-1` and others | Already covered; **Variant B** draws some as product |
| Carbon tetrachloride | 343,035 t of feedstock use in 2024 [2, table 5.1, p. 55] | None found | Co-product only, never a target |

The chloroform figure is a stoichiometric minimum: 119.369 / 86.465 kg per kg HCFC-22, for feedstock use only and without losses. All chloromethanes together were 2,785 kt in 2014, from 35 plants with 3,785 kt/a capacity [7, table 1].

**Carbon tetrachloride is controlled.** Montreal Protocol Article 2D sets its production and consumption to zero from 1996, apart from limited exceptions [8]. A model must send every kilogram to a feedstock use, back into the process or to destruction, and must show its losses to air as a separate flow.

### Reference grade

| Item | Value | Status |
| --- | --- | --- |
| Name, formula, CAS | Chloroform (trichloromethane), CHCl3, 67-66-3 | Identity |
| Grade | Bulk feedstock for HCFC-22 | Choice |
| Purity, water, acidity, other chloromethanes | **OPEN** | Take from a producer's specification |
| Stabiliser | Inhibitor is added in the day tanks [3, p. 13]. Type, dose and whether an HCFC-22 plant accepts it: **OPEN** | |

## Route choice

| Route | Demonstrated scale | Chlorine and HCl | Decision |
| --- | --- | --- | --- |
| **Methanol to methyl chloride, then chlorination** | **Industrial.** The listed plant: 80 t/d of chloroform and dichloromethane, built 1990 [1]. In the early 1980s this was the more widely used US route [3, p. 8] | HCl is reused, but chloroform still leaves a surplus [9, col. 1, ll. 50–59], unless enough methyl chloride is sold | **Reference** |
| Methane chlorination | **Industrial.** One US plant in the early 1980s, for a third of its output [3, pp. 11 and 19]. EPA's model plant is 200 kt/a [3, p. A-1] | At most half the chlorine ends in the product [9, col. 1, ll. 29–39] | Named alternative |
| Methane oxychlorination or a perchloroethylene loop | **None shown.** The patent describes the loop without a worked example [9, cols. 3–4] | Would consume HCl | Not selected |

*Calculated* comparison with EPA's two model plants [3, p. A-1], per tonne of all chloromethanes sold and with full conversion:

| | Methanol route | Methane route |
| --- | ---: | ---: |
| Product mix: methyl chloride / dichloromethane / chloroform / carbon tetrachloride, % | 25 / 48 / 25 / 2 | 20 / 45 / 25 / 10 |
| Chlorine, t | 0.73 | 1.66 |
| Net HCl, t | −0.09 (must be bought) | +0.85 (must be sold) |

The methanol route needs less than half the chlorine and makes less carbon tetrachloride. That is why it is the reference.

**A real site may run both.** A 2018 trade report says the Frankfurt plant had a methane route and a methanol route. Only a search excerpt of that report could be read [10].

### Which chlorination reactor

| Option | Conditions | Demonstrated scale |
| --- | --- | --- |
| Liquid phase with a radical initiator | Temperature, pressure and initiator: **OPEN** | **26,000 t/a plant** [1] |
| Gas phase, thermal | About 425 °C maximum, 110 psig, 12 s; 0.31 mol Cl2 per mol of organics fed (*calculated*) [11, col. 5, l. 49 to col. 6, l. 7] | Described as the commercial practice [11, col. 1, ll. 27–43]. The example is about 23.5 kt/a (*calculated*), and is not said to be a plant |
| High-pressure pipe reactor with dichloromethane recycle | 100 atm, start at 250 °C, up to 450–500 °C, about 1 min [12, col. 5, ll. 3–12] | Scale not stated |
| Liquid phase without initiator | 40–175 °C, 0.8–5.6 MPa | 1 L vessel; aims at dichloromethane [13, pp. 2–3] |

**The balance below comes from the liquid-phase plant.** It is a black box around the reactor, so it does not depend on the reactor type. Heat, recycle size and by-products do. Which reactor to model is **open question 1**.

## Boundary and basis

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 t of chloroform, liquid, in storage at the plant gate | Choice |
| Capacity | 23.9 kt/a over 8,000 h/a, or 3.0 t/h | **ASSUMED**, to match `tetrafluoroethylene-1`. The listed plant made about 23.7 kt/a (*calculated*, 325 d/a) |
| Feeds in | Methanol, dry chlorine, 96% sulfuric acid, caustic for scrubbing, utilities | Choice |
| Products out | Chloroform; dichloromethane; carbon tetrachloride; HCl surplus | Every route makes several at once. The HCl surplus holds for the reference, which sells no methyl chloride |
| Wastes out | Dilute acid, spent sulfuric acid, inert purge, heavy ends, scrubber brine | Heavy ends and brine: **OPEN** |
| Internal | Methyl chloride, recycled HCl, recycled lower chloromethanes | |

**Outside:** making chlorine and methanol, HCFC-22, destruction of residues, and transport.

```text
 methanol ---> [1 hydrochlorination] ---> [2 quench, acid drying] ---> methyl chloride
                    ^                          |                            |
                    | HCl recycle              +--> dilute acid,            v
                    |                               spent acid      [3 chlorination] <--- chlorine
                    |                                                       |
 HCl surplus <--- [4 HCl separation] <--------------------------------------+
                    |                                                       ^
                    v                                                       |
              [5 recovery column] --- methyl chloride recycle --------------+
                    |                                                       |
                    v                                                       |
              [6 column] --- dichloromethane ---+--- part recycled ---------+
                    |                           +--> dichloromethane product
                    v
              [7 column] ---> CHLOROFORM
                    |
                    +--> carbon tetrachloride and heavy ends
```

Steps 1 and 2 are `chloromethane-1`. The sequence follows the public descriptions in [3, pp. 11–13] and [11, cols. 3–5]. Recycling dichloromethane raises the chloroform yield [11, col. 4, ll. 31–33].

## Reactions

```text
 R1  CH3OH  + HCl -> CH3Cl  + H2O      R3  CH2Cl2 + Cl2 -> CHCl3 + HCl
 R2  CH3Cl  + Cl2 -> CH2Cl2 + HCl      R4  CHCl3  + Cl2 -> CCl4  + HCl
```

R1 uses one HCl per carbon. Making dichloromethane returns one, so it is balanced. Chloroform returns two and carbon tetrachloride three, a net gain of one and two. **Methyl chloride that is sold returns none, a net loss of one.** With full conversion, in moles of product sold:

```text
 net HCl = chloroform + 2 x carbon tetrachloride - methyl chloride
```

**The plant therefore has HCl to sell only if it exports less methyl chloride than chloroform plus twice the carbon tetrachloride.** The reference exports none, so it has a surplus. The EPA methanol-route plant sells as much methyl chloride as chloroform by mass, or 2.4 times as much in moles, so it must [buy HCl](#route-choice) (*calculated*).

## Screening balance

**Basis: 1,000 kg of chloroform.** Three product slates show how far the result depends on the slate. All values are *calculated*. Chlorine and methyl chloride are **ASSUMED** to convert fully with recycle, without heavy ends or losses.

| Chlorination block, kg | **Reference: listed plant [1]** | EPA model plant [3] | Dichloromethane fully recycled [12, example 2] |
| --- | ---: | ---: | ---: |
| In: methyl chloride | 520.6 | 1,590.5 | 439.8 |
| In: chlorine | 1,438.8 | 2,901.4 | 1,259.2 |
| **Total in** | **1,959.4** | **4,492.0** | **1,699.0** |
| Out: chloroform | 1,000.0 | 1,000.0 | 1,000.0 |
| Out: dichloromethane | 96.2 | 1,920.0 | 0 |
| Out: carbon tetrachloride | 123.3 | 80.0 | 51.5 |
| Out: HCl | 739.8 | 1,492.0 | 647.5 |
| **Total out** | **1,959.4** | **4,492.0** | **1,699.0** |
| **Product split by mass**, chloroform / dichloromethane / carbon tetrachloride, % | 82.0 / 7.9 / 10.1 | 33.3 / 64.0 / 2.7 | 95.1 / 0 / 4.9 |

EPA's methyl chloride product is left out of its column, because `chloromethane-1` covers it. The HCl surplus shown for that slate below therefore holds only without methyl chloride sales; with them, the plant must buy HCl. In the reference, selling about 379 kg of methyl chloride per t of chloroform would use up the surplus (*calculated*: 311.6 / 0.8226), which limits **Variant B**.

**Whole plant**, with steps 1 and 2 at the coefficients of `chloromethane-1` (per kg methyl chloride: 0.6461 methanol, 0.8226 HCl, 0.0522 sulfuric acid in; 0.4470 dilute acid, 0.0689 spent acid, 0.0050 purge out):

| Whole plant, kg | **Reference** | EPA slate | Full recycle |
| --- | ---: | ---: | ---: |
| In: methanol | 336.4 | 1,027.7 | 284.2 |
| In: chlorine | 1,438.8 | 2,901.4 | 1,259.2 |
| In: 96% sulfuric acid | 27.1 | 82.9 | 22.9 |
| **Total in** | **1,802.3** | **4,012.1** | **1,566.3** |
| Out: three chloromethanes | 1,219.5 | 3,000.0 | 1,051.5 |
| Out: HCl surplus, dry, without methyl chloride sales | 311.6 | 183.6 | 285.7 |
| Out: dilute acid, about 21% | 232.7 | 711.0 | 196.6 |
| Out: spent sulfuric acid | 35.9 | 109.6 | 30.3 |
| Out: inert purge | 2.6 | 7.9 | 2.2 |
| **Total out** | **1,802.3** | **4,012.1** | **1,566.3** |

`chloromethane-1` was designed for bought HCl with 0.1% inerts. HCl from step 4 carries methyl chloride instead: 13.56 mol per 90.39 mol HCl in one example [11, col. 6, ll. 8–11]. That difference is not in the table.

### How the split was derived

The listing states, in t/d: 80 chloroform and dichloromethane together, 105 chlorine, 25 methanol, 8–10 carbon tetrachloride and 80 of 30% hydrochloric acid [1]. With 9 t/d carbon tetrachloride, two equations give the split:

- Mass: 84.927 *d* + 119.369 *f* = 80
- Chlorine: *d* + 2 *f* + 3 × (9 / 153.811) = 105 / 70.900

The result is *f* = 0.6114 and *d* = 0.0827 (t/d divided by kg/kmol), or **73.0 t/d chloroform and 7.0 t/d dichloromethane**.

| Check with a rate not used above | Listing | *Calculated* |
| --- | ---: | ---: |
| Methanol, t/d | 25 | 24.1 at full yield, so 96% yield |
| HCl leaving, t/d | 24.0 in the acid | 26.6 surplus |

**Uncertainty.** With 8–10 t/d carbon tetrachloride at 105 t/d chlorine, dichloromethane is 3.1–10.9 t/d and chloroform 69.1–76.9 t/d. At 103 t/d chlorine, dichloromethane rises to 8.8–16.6 t/d. If some chlorine is lost, the true dichloromethane share is therefore higher. These are rounded design rates from a seller, not plant measurements.

**Carbon tetrachloride compared.** The reference makes 10% of the slate as carbon tetrachloride. Another source gives 6–8% for older and about 4% for newer technology, counted on all chloromethanes [7, §3]. Raising EPA's slate to 4% changes its chlorine use by only 2% (*calculated*).

## Allocation

A later entry must share its burden among chloroform, dichloromethane, carbon tetrachloride and HCl. The rules are in [the system model, section 2](../system-model.md#2-multi-functionality). No decision is made here. The likely order is:

1. **Subdivide first.** Steps 1 and 2 already exist as `chloromethane-1`, so only the chlorination block needs sharing.
2. **Then compare prices.** The rule takes mass allocation when the highest price per kg is at most five times the lowest, and economic allocation otherwise. Prices are **OPEN**, and cheap HCl may decide the result.
3. **Settle carbon tetrachloride.** It is a co-product only if it is sold as a feedstock. If it is destroyed, it is a waste to treat.

By mass, chloroform would carry 82% if only the three chloromethanes share, or 65% if the dry HCl surplus shares too (*calculated*: 1,000 / 1,219.5 and 1,000 / 1,531.1).

## Energy

| Item | Per t chloroform | Status |
| --- | ---: | --- |
| Heat released by R2 to R4, gases at 25 °C | 2.06 GJ (EPA slate 4.22; full recycle 1.81) | *Calculated* from heats of formation [14] |
| Electricity, steps 1 and 2 | 23 kWh | *Calculated* from `chloromethane-1` |
| Steam, steps 1 and 2 | 137 kWh | *Calculated* from `chloromethane-1` |
| Electricity, refrigeration and steam, steps 3 to 7 | **OPEN** | No open source found |

Heats of formation used, kJ/mol: CH3Cl −83.68, CH2Cl2 −95.52, CHCl3 −103.18, CCl4 −95.98, HCl −92.31. In the gas-phase example, the last condenser runs at about −12 °C [11, col. 6, ll. 3–5], so refrigeration must be counted there.

## Emissions, waste and hazards

| Item | Value | Source |
| --- | --- | --- |
| Chloroform from column, tanks and loading, no controls | 1.95 kg/t | *Sum* of EPA factors for a model plant [3, table 2, p. 17] |
| Chloroform from leaks, no controls | 1.4 kg/h, or 0.55 kg/t at 22.5 kt/a and 8,760 h/a (*calculated*) | [3, table 2, p. 17] |
| Carbon tetrachloride from chloromethane plants and supply chain, world | 13.1 kt in 2014, about 0.5% of all chloromethanes made | [7, table 2] |

- **These are screening values.** The EPA factors date from 1984. The world figure is an expert estimate that includes the supply chain.
- **Do not reuse one EPA value unchecked.** For the day tanks, table 2 prints 0.275 kg/t after 95% control of 0.55 kg/t. The arithmetic gives 0.0275.
- **Hazards to assess:** chlorine release, chlorine mixed with organic vapour, runaway chlorination, HCl, wet-acid corrosion, and the toxicity of chloroform and carbon tetrachloride. Explosion limits and exposure limits are **OPEN** here.
- **Heavy ends:** amount and composition are **OPEN**. One source names hexachlorobenzene and hexachlorobutadiene in them [7, §3].

## Overlap with the library

Checked on 2026-12-29 in `processes/`, `lci/`, `coverage.yaml`, `chemicals/` and `docs/discovery/`. No process makes dichloromethane, chloroform or carbon tetrachloride.

| Item | Relation to this boundary |
| --- | --- |
| `chloromethane-1` | **Steps 1 and 2.** This plant needs 12.4 kt/a of its 100 kt/a. Reuse it; do not model it twice |
| `polycarbonate-1` | **Consumer of dichloromethane**, 0.16 kg/h make-up. Reported as a gap in its inventory. Too small to size this plant |
| `tetrafluoroethylene-1` (brief) | **Consumer of chloroform**, through HCFC-22, which has no process yet |
| `dichloromethane-chloromethane-chlorination` in `lci/open` | Stoichiometric estimate, used through the `dichloromethane` entry of `lci/mappings.yaml`. Ignores the chloroform co-product. A dataset from this plant could replace it |
| `chloroform-chloromethane-chlorination` in `lci/open` | Stoichiometric estimate with 1.188 kg chlorine per kg. The reference needs 1.439 kg for all products, or 1.180 when shared by mass over the three chloromethanes (*calculated*) |
| `difluoromethane-from-dichloromethane-hf` in `lci/open` | **Consumer of dichloromethane**, 1.63 kg per kg HFC-32 |
| `methylchlorosilanes-1` | Consumer of methyl chloride. Competes for the feed |
| `chlor-alkali-1`, `methanol-1` | **Feeds:** 34.4 kt/a chlorine (a third of that plant) and 8.0 kt/a methanol |
| `chlorine-from-hcl-1`, `hydrogen-chloride-1` | The first is a **possible outlet** for the 7.4 kt/a of dry HCl, if traces of chloromethanes are acceptable (**OPEN**). The second makes a competing product |
| `tetrachloroethylene-1` (brief) | **Possible outlet for carbon tetrachloride**, 2.9 kt/a. Its route B example takes it as a feed |
| `chlorinated-residue-incineration-1` | **Possible outlet for heavy ends.** Its feed mix differs, so the fit is **OPEN** |
| [#1616 film and paper](1616-photographic-film-paper.md), [#1535 sweeteners](1535-intense-sweeteners.md) | Briefs that use dichloromethane as a solvent |
| [#720 methylcellulose](720-methylcellulose-ethers.md) | Brief that uses methyl chloride |
| [#1545 methyl chloroform](1545-methyl-chloroform.md) | A two-carbon compound with a similar name. No shared step |

**One library figure looks low.** `lci/open/coverage/candidates.yaml` ranks chloroform with an ASSUMED 0.5 Mt/a. HCFC-22 feedstock alone implies 1.37 Mt/a. This brief does not change that file.

## Modelling notes

- **Slate as an input.** Set the share of dichloromethane that is recycled, and check the resulting split against the three slates above.
- **Reactor.** Start with fixed yields. Move to series kinetics for R2 to R4 only when rate constants with a source are found.
- **Components:** the four chloromethanes, methanol, HCl, chlorine, water, dimethyl ether, sulfuric acid, inerts and one heavy component.
- **Property gaps:** vapour–liquid data for HCl with each chloromethane, and water limits in the dry section.

## Open questions

These block a balanced entry (Tier 1):

1. Which chlorination reactor to model, and its conversion per pass and recycle.
2. The measured split of chloroform and dichloromethane in one plant.
3. The outlet for carbon tetrachloride.
4. The amount and composition of heavy ends.
5. The chloroform specification that an HCFC-22 plant accepts.

These also block an inventory (Tier 2):

6. Steam, electricity and refrigeration for steps 3 to 7.
7. Current losses of chloroform and carbon tetrachloride to air and water.
8. Prices for the allocation rule.

## Next step

After review, ask a producer or licensor for one design balance that answers questions 1, 2, 4 and 6. Until then, limit further work to a block flow diagram with the recycled dichloromethane share as a parameter.

## Source register

Read on 2026-12-29. Facts are restated in our own words; no table, figure or text is copied, and the diagram is our own. Patents were read on the patent offices' page images or text, and no patent clearance is implied.

1. Phoenix Equipment, used chloromethane plant for sale: [web listing](https://www.phxequip.com/plant/116/chloromethane-ch3cl-plant-25-000-tpy) (daily rates, plant 116) and [data sheet](https://www.phxequip.com/Multimedia/documents/plants/chloromethane-ch3cl-plant-25-000-tpy-116.pdf) (26,000 t/a, year built, liquid-phase chlorination). The sheet prints plant number 295; it is **ASSUMED** to be the same plant, since it is linked under number 116 and its annual figures match the daily rates at 325 d/a. The unit "TPY" is read as metric tonnes (**ASSUMED**). No open licence; facts only.
2. UNEP TEAP, [2026 Progress Report, Volume 1](https://ozone.unep.org/system/files/documents/TEAP-May2026-Progress-Report-vol1.pdf), section on feedstock use, table 5.1.
3. US EPA, [Locating and Estimating Air Emissions from Sources of Chloroform](https://19january2021snapshot.epa.gov/sites/static/files/2020-11/documents/chloroform.pdf), EPA-450/4-84-007c, March 1984. Printed page numbers. US government work. Old, but the only full product mix found for both routes.
4. US EPA, [Risk Evaluation for Methylene Chloride](https://19january2021snapshot.epa.gov/sites/static/files/2020-06/documents/1_mecl_risk_evaluation_final.pdf), June 2020, section 1.2. US government work.
5. US EPA, [Methylene Chloride; Regulation Under TSCA](https://www.govinfo.gov/content/pkg/FR-2024-05-08/html/2024-09606.htm), 89 FR 39254, 8 May 2024. Only the summary was read. Later amendments not checked.
6. Nouryon, [press release on Frankfurt](https://nouryon.com/news-and-events/news-overview/2019/nouryon-starts-work-on-chloromethanes-expansion-in-germany), 5 April 2019. A company statement of a plan; completion not checked.
7. D. Sherry et al., "Current sources of carbon tetrachloride (CCl4) in our atmosphere", *Environmental Research Letters* 13 (2018) 024004, [doi:10.1088/1748-9326/aa9c87](https://doi.org/10.1088/1748-9326/aa9c87). CC BY 3.0.
8. Montreal Protocol, [Article 2D](https://ozone.unep.org/treaties/montreal-protocol/articles/article-2d-carbon-tetrachloride). Read as a machine summary of the page.
9. J. E. Stauffer, *Process for the Chlorination of Methane*, [US 5,099,084](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5099084), 24 March 1992.
10. ICIS, [report on the Frankfurt expansion](https://www.icis.com/resources/news/2018/07/05/10238265/akzonobel-chloromethanes-expansion-aims-to-tap-into-robust-end-demand-exec/), 5 July 2018. **Only a search excerpt was read**; no number used.
11. R. P. Obrecht and M. J. Bennett, *Chlorination of Hydrocarbons*, [US 3,968,178](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/3968178), Stauffer Chemical Company, 6 July 1976.
12. K. H. Lee, *Manufacture of Chloroform*, [US 4,927,981](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4927981), Du Pont, 22 May 1990.
13. M. T. Holbrook and T. E. Morris, *Liquid Phase Chlorination of Chlorinated Methanes*, [EP 0 209 768 A1](https://data.epo.org/publication-server/rest/v1.2/patents/EP0209768NWA1/document.pdf), Dow, 28 January 1987.
14. [NIST Chemistry WebBook](https://webbook.nist.gov/chemistry/), gas-phase heats of formation from Chase (1998). Facts only.

Molar masses use the IUPAC 2021 abridged atomic weights, as in the chemicals registry.

**Pointers only, no values used:** the issue author read [Chloromethanes](https://doi.org/10.1002/14356007.a06_233.pub4) in Ullmann's Encyclopedia. It was not read for this brief and carries no open licence. The [Nobian product page](https://www.nobian.com/our-activities/essential-chemicals/chloromethanes) named in the issue did not load.
