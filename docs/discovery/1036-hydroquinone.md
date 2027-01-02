---
stage: design-brief/v1
issue: 1036
author: claude
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
acceptance:
  brief:
    document: 1036-hydroquinone.md
    issue: 1036
    author: claude
  sha256: 9a1a7568d36d0f9c5577a6fee08989e0815e32aca27fbfdcfd44f72918949d91
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Capacity assumes 2,500 t/a, or 0.31 t/h over 8,000 h/a, near the output reported for
          Bayport.
      feeds:
        state: present
        evidence: Boundary lists p-DIPB, air or oxygen, hydrogen peroxide, acid, ammonia and caustic.
          The reference case needs 2,236.5 kg DIPB per tonne.
      product_grade_state:
        state: present
        evidence: Product is dry technical-grade crystals with 99.0% assay and a colour number of about
          35.
      route:
        state: present
        evidence: Routes selects DIPB oxidation and acid cleavage with acetone. The phenol route is kept
          as second case.
      boundary:
        state: present
        evidence: Boundary runs from oxidation to dried crystals and vent treatment. Alkylation of benzene
          to DIPB, tar incineration and packing are outside.
      assumptions:
        state: present
        evidence: Assumptions include a molar reading of the 70% oxidation yield, 99.0% assay, 8,000 h/a
          and theoretical acetone.
      comparison:
        state: present
        evidence: Comparison with the library proxy gives 1.077 against 0.709 kg benzene per kg product,
          a ratio of 1.52.
      target:
        state: present
        evidence: Next deliverable is a block flow diagram and steady-state balance for 2,500 t/a that
          reproduces the patent recovery table.
    consistency:
      confirmed: false
      evidence: Boundary and target disagree. The boundary buys p-DIPB and leaves alkylation outside,
        but the next balance starts from cumene, propylene and benzene. Library links also gives 0.00076
        kg per kg acrylic acid where acrylic-acid-1 states 0.91 g/kg. Recomputed balance (2,981.8 in,
        2,136.0 out, 845.8 residual), 65% yield, sensitivity rows and proxy ratios agree.
    sources:
      confirmed: false
      evidence: 'Confirmed by reading: 2 (closure plan, Bayport products), 3 (15–25 kt peroxide, 30–40%
        share), 4 (about 70% to dihydroperoxide, oxidation conditions, strip steam), 5 (cake analysis,
        conditions, every Table 1 stream used, 88.3 g as analysed, 99% and colour 35), 6 (Eastman route,
        incineration), 7 (500 kg aniline to 475 kg), 9 (75:25 isomers), 10, 11, 12, 13 (yields and ratios),
        14 (99%), 15 (98 mol%), 16 (120 parts per 100) and 17 (99.5% acetone). The 2 mg/m³ limit of 19
        matches an official copy of that table. The pages linked for 1 and 8 are entry pages without the
        data. Unreachable: 18, 19 and 20 as linked (robots rules).'
    open:
    - Decide whether alkylation from cumene, propylene and benzene is inside the boundary, then align
      feeds, balance and target.
    - The brief requires a modern para oxidation yield, heat and power data and the alkylation selectivity
      (open points 1, 2 and 5) before an ID is proposed. Supply them, or decide to start with stated assumptions.
    - 'Sources not reached: 1 (EPA reporting data, the linked page only offers the download; carries Bayport''s
      yearly output, the capacity basis and the US total), 8 (EPA release inventory, the linked page only
      describes the service; carries the site releases), 18 (49 CFR 173.225, robots rule; carries the
      82% transport limit) and 20 (40 CFR 355, robots rule; carries the reporting quantities). Needed:
      open the data rows for 1 and 8 and an accessible official copy of 18 and 20, with 1 first because
      it carries the scale.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Review the phenol route as reference if Bayport closes by the end of 2027.
    - Solvent make-up, acetone recovery and allocation for the inventory.
    - Peroxide hazard study and purchaser specification.
---
# Hydroquinone (technical grade) from *p*-diisopropylbenzene, with acetone

[Issue #1036](https://github.com/ChemE-as-Code/process-library/issues/1036) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** Discovery only: no process ID is reserved and no maturity is claimed.

**Recommendation: model hydroquinone by oxidation of *p*-diisopropylbenzene (DIPB) and acid cleavage, with acetone as
co-product. Keep the phenol and hydrogen peroxide route as the second case.**

**Main findings**

- **The reference route has a named plant with published output.** Goodyear's Bayport plant in Texas reported 2,493 t in
  2023 [1]. Trade press reports that the plant will close by the end of 2027 [2].
- **The phenol route is larger.** Rhodia alone bought 15–25 kt of hydrogen peroxide for it in 2010 [3, note 27]. Open
  data on its product separation were not found.
- **One company's patents cover the reference chain** from oxidation to crystals, including a table of all recovery
  streams [4, 5].
- **The balance needs about 2.24 t of DIPB per tonne**, a molar yield of 65%. That is about 1.5 times the benzene and
  propylene of the present library proxy.
- **Energy is OPEN.** The recovery example evaporates about 18 t of solvent and water per tonne of product.

**ASSUMED** marks a value chosen here, *calculated* our own arithmetic, and **OPEN** a value not found. Patents are cited
as column:line. Numbers in brackets refer to the [source register](#source-register).

| Short name | Compound | Formula | g/mol |
| --- | --- | --- | ---: |
| DIPB | *p*-Diisopropylbenzene | C₁₂H₁₈ | 162.276 |
| DHP | Its dihydroperoxide | C₁₂H₁₈O₄ | 226.272 |
| HHP | Its hydroxy-hydroperoxide, a by-product | C₁₂H₁₈O₃ | 210.273 |
| MIBK | Methyl isobutyl ketone, the solvent | C₆H₁₂O | not used |

Molar masses follow the library registry (IUPAC 2021 abridged atomic weights).

## Product

| Item | Reference | Basis |
| --- | --- | --- |
| Product | Hydroquinone, benzene-1,4-diol, CAS 123-31-9 | Registry slug `hydroquinone` |
| Grade | Technical, recrystallised from acetone | The recovery example calls its product high-quality technical grade [5, 11:55–58] |
| Assay | 99.0% by weight | Samples were generally above 99% [5, 11:55–56]. The lower end is used here (**ASSUMED**) |
| Colour number | About 35 | [5, 11:57]. Photographic grade is 20 or less [5, 11:48–51] |
| Form | Dry, large crystals | The form Goodyear reports for all its product [1] |
| Water, metals, quinone | **OPEN** | No purchaser specification with open terms was found |
| Uses | Inhibitor for monomers, antioxidants for rubber and food, photography, agrochemicals | [3, note 17] |

**Functional unit: 1,000 kg of dried product, holding 990 kg of hydroquinone, at the plant gate before packing.**

## Routes and demonstrated scale

| Route | Demonstrated scale | Decision |
| --- | --- | --- |
| **DIPB, air or oxygen, then acid** | **2,493 t in 2023 at Goodyear, Bayport** (table below) [1]. Eastman in Kingsport, Tennessee, used the same route in the 1990s [6, PDF p. 8] | **Reference** |
| Phenol and hydrogen peroxide, with catechol | Rhodia bought 15–25 kt of hydrogen peroxide for diphenols worldwide in 2010 and held 30–40% of the world hydroquinone market [3, notes 27 and 28]. Capacity per plant **OPEN** | Second case |
| Aniline and manganese dioxide through benzoquinone, then iron | Batch of 500 kg of aniline giving 475 kg [7, 3:29 to 4:1]. A patent of 1969 calls the route the one generally adopted [7, 1:36–43]. Plant capacity and present use **OPEN** | Not selected |

**Bayport output** of hydroquinone [1], converted at 0.45359237 kg per lb (*calculated*):

| Year | lb | t |
| --- | ---: | ---: |
| 2020 | 6,231,320 | 2,826 |
| 2021 | 5,585,555 | 2,534 |
| 2022 | 6,780,440 | 3,076 |
| 2023 | 5,496,100 | 2,493 |

The report counts manufacture plus imports. Goodyear states manufacture as its only activity, and for 2023 the domestic
amount equals the total [1].

**How the plant is tied to the route.** The volume report does not state a process. Three other facts do the linking:

- Goodyear's website, as quoted by the trade press, lists hydroquinone, *meta*- and *para*-DIPB and acetone as Bayport
  products [2].
- The plant reports releases of propylene, cumene, benzene and MIBK [8]. These are the feeds and solvents of
  Goodyear's own patents [4, 5, 9].
- The inventor of the oxidation patent is listed in Pasadena, Texas [4, title page], the city of the plant [1].

Which recovery variant the plant runs is **OPEN**.

**Size of the market.** The US total, manufacture plus imports, was 40–55 million lb in 2023, or 18–25 kt [1]. Bayport
was therefore about 10–14% of it (*calculated*). In the same report, Syensqo (formerly part of Solvay, which acquired
Rhodia) states that it manufactured both hydroquinone and catechol in Baton Rouge, Louisiana. Its volume is withheld and
its process is not stated [1].

**Size of the phenol route, illustration only.** 15–25 kt of hydrogen peroxide would give 29–49 kt of hydroquinone and
catechol together. This takes the 60.4% yield of [10, 6:39–40], which is another company's catalyst, and counts the
tonnage as 100% peroxide. Both are **ASSUMED**.

### Why DIPB

- **It has a complete open data set.** Oxidation yield, cake analysis, cleavage and a stream table for recovery come from
  linked patents of one company. The recovery example takes its cake from a process similar to [4] [5, 9:24–28].
- **Its scale is measured,** by plant and year.
- **It has one main product.** Acetone is the only large co-product, and the library already treats acetone.
- **It is the route of the present proxy,** so the result can be compared directly.

**The main weakness is its future.** If Bayport closes, a dataset for "current production" would need the phenol route.
Whether Eastman still runs the DIPB route is **OPEN**: its activity and volume for 2023 are withheld [1].

### Why not the others

**Phenol and hydrogen peroxide.** Hydroquinone and catechol come from the same plant and reaction [3, recitals 33 and
35]. The split depends on the catalyst:

| Catalyst | Yield on hydrogen peroxide | Catechol per kg hydroquinone | Scale | Source |
| --- | ---: | ---: | --- | --- |
| Sulfur with pyrophosphoric acid | 80% | 2.1 kg | 94 g of phenol | [11, 3:23–36] |
| Perchloric acid with benzaldehyde | 82% | 0.77 kg | 94 g of phenol | [12, 6:14–41] |
| Titanium silicalite | 60.4% | 0.80 kg | 170 kg of phenol | [10, 6:32–40] |
| A commercial process, not named | **OPEN** | About 3, by moles | Commercial | [13, 1:24–29] |

Per tonne of hydroquinone, the titanium silicalite run gives (*calculated* from 170 kg of phenol, 21.5 kg of 60%
hydrogen peroxide, 13.99 kg of hydroquinone, 11.22 kg of catechol and 5.387 kg of tar):

- 922 kg of hydrogen peroxide (100%)
- 802 kg of catechol
- 385 kg of tar
- 1,540 kg of phenol for the two products, plus an **OPEN** amount for the tar
- 12.2 t of phenol charged, so more than 10 t must be distilled and returned.

The source gives no closed separation balance at this scale. Two products of similar mass also make every result depend
on the allocation.

**Aniline.** The batch in [7, 3:29 to 4:1] works out per tonne of hydroquinone as (*calculated*):

- 1,053 kg of aniline
- 3,937 kg of 65% manganese dioxide
- 5,263 kg of 60 °Bé sulfuric acid
- 842 kg of iron
- 15.8 m³ of water.

The yield is 80%. If all the aniline follows the net reaction of the [benzoquinone brief](745-benzoquinone.md)
(**ASSUMED**), the batch also makes 3.4 t of manganese sulfate and 0.75 t of ammonium sulfate per tonne. Solids handling
and salt disposal would dominate the inventory.

## Boundary and process chain

- **Feed:** *p*-DIPB, air or oxygen, hydrogen peroxide, sulfuric acid, ammonia, sodium hydroxide, solvent make-up.
- **Inside:** oxidation, DHP crystallisation and washing, cleavage, neutralisation, solvent recovery, two
  crystallisations, drying, tar removal, vent treatment.
- **Out:** hydroquinone, acetone, tar, salt solutions, wastewater, off-gas.
- **Outside:** alkylation of benzene to DIPB, final wastewater treatment, tar incineration, packing.

**The alkylation is outside only for now.** Commercial plants alkylate cumene with propylene. About 25% of the DIPB is the
*meta* isomer, which is reacted with benzene to cumene and returned [9, 1:16–31]. The library has no DIPB product, so a
later process entry should include this step. Its selectivity losses are **OPEN**.

| Step | What happens | Known conditions |
| --- | --- | --- |
| 1. Oxidation | DIPB and recycled monohydroperoxide are oxidised with dilute sodium hydroxide present | About 230 °F (110 °C), 225–300 psig, about 1 h [4, 10:33–35]. The product holds about 12% DHP, 32% monohydroperoxide and 13% DIPB [4, 10:28–33] |
| 2. Water removal | Hydrocarbon is added and the aqueous phase is separated | Benzene, 0.12 per part of reaction product [4, 10:35–38] |
| 3. DHP crystallisation | Benzene is evaporated under vacuum, DHP is filtered and washed | About 85 °F (29 °C), 50 mmHg [4, 10:41–43]; 2 kg of benzene per kg of DHP for washing [4, 10:48–51] |
| 4. Filtrate recycle | Fresh DIPB is added and benzene is steam-stripped | Below about 230 °F, 0.65 lb of steam per lb of benzene [4, 10:52–58] |
| 5. Cleavage | DHP in MIBK and acetone meets sulfuric acid. Hydrogen peroxide converts HHP to hydroquinone as well | 60–70 °C [5, 9:39–54] |
| 6. Neutralisation | Ammonia to pH 3.5–4.2, salts filtered off | [5, 9:54–58] |
| 7. First distillation | Acetone and MIBK leave; 38% hydroquinone stays | [5, 9:59–63] |
| 8. Precipitation | Xylene is added and the mixture is cooled and centrifuged | 20 °C [5, 9:64–68] |
| 9. Recrystallisation | Dissolved in acetone at 50 °C, cooled to 20 °C, centrifuged, dried | [5, 9:68 to 10:4] |
| 10. Recovery loop | Filtrate is distilled with water and extracted; hydroquinone returns to step 7 | [5, 10:7–37] |

**Benzene can be avoided.** Toluene and xylene also meet the requirements of steps 2 to 4 [4, 4:56–59], but the
example uses benzene. Goodyear also patented a recovery that crystallises from water, without xylene
[14, 3:5–26]. Its seventh cycle gave 99% purity [14, 8:23–28].

## Reactions

| Reaction | Role |
| --- | --- |
| C₁₂H₁₈ + 2 O₂ → C₁₂H₁₈O₄ | Oxidation to DHP |
| C₁₂H₁₈ + 1½ O₂ → C₁₂H₁₈O₃ | Formation of HHP, net |
| C₁₂H₁₈O₃ + H₂O₂ → C₁₂H₁₈O₄ + H₂O | HHP converted in the cleavage step |
| C₁₂H₁₈O₄ → C₆H₆O₂ + 2 C₃H₆O | Cleavage to hydroquinone and acetone |

## Material balance

### Basis

| Input | Value | Source |
| --- | ---: | --- |
| DIPB recovered as DHP, with recycle | 70 mol% | "About 70 percent" [4, 10:59–63]; the molar basis is **ASSUMED** |
| Cake | 85.9% DHP, 12.9% HHP, 1.2% DIPB | [5, 9:28–31] |
| Hydroquinone from DHP and HHP | 82.7 mol% | *Calculated* below from [5, Table 1, stream 10] |
| Hydroquinone recovered to crystals | 97.0% | *Calculated*: 89.6 / 92.4 [5, Table 1, streams 110 and 10] |

**The rest of the DIPB.** The patent says the other 30% leaves as water-soluble salts and as impurities in the cake
[4, 10:63–67]. HHP is such an impurity, so it is counted inside the 30%.

**The cleavage yield.** 230 g of cake holds 0.8732 mol of DHP and 0.1411 mol of HHP. Together they could give 111.7 g of
hydroquinone. Table 1 shows 92.4 g, so the yield is 82.7%.

### Arithmetic

1. Hydroquinone in the product: 990 / 110.112 = 8.991 kmol.
2. Before recovery: 8.991 / 0.970 = 9.272 kmol.
3. DHP and HHP needed: 9.272 / 0.827 = 11.207 kmol. At 0.1616 mol HHP per mol DHP this is 9.648 kmol of DHP and
   1.559 kmol of HHP.
4. DIPB consumed: 9.648 / 0.70 = 13.782 kmol = 2,236.5 kg.
5. Oxygen for DHP and HHP: (2 × 9.648 + 1.5 × 1.559) × 31.998 = 692.2 kg.
6. Hydrogen peroxide for HHP: 1.559 × 34.014 = 53.0 kg.
7. Acetone from the hydroquinone formed: 2 × 9.272 × 58.080 = 1,077.0 kg.
8. Water from HHP: 1.559 × 18.015 = 28.1 kg.

Unrounded values are carried through. The overall molar yield is 8.991 / 13.782 = **65%**.

### Reference case, per 1,000 kg of product

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| *p*-DIPB consumed | 2,236.5 | **Hydroquinone** | **990.0** |
| Oxygen taken up for DHP and HHP | 692.2 | Impurities in the product | 10.0 |
| Hydrogen peroxide, 100% | 53.0 | Acetone, theoretical | 1,077.0 |
| | | Hydroquinone lost in recovery | 30.9 |
| | | Water from HHP | 28.1 |
| **Total** | **2,981.8** | **Total** | **2,136.0** |
| | | **Residual, in − out** | **845.8** |

**The residual is organic by-product and is not fitted away.** It consists of:

- **418.0 kg of DIPB** converted to neither DHP nor HHP: tar, salts of acids and phenols, and 30 kg of DIPB left in the
  cake. Oxygen bound in these products is not in the table (**OPEN**).
- **437.8 kg from the cleavage**, the 1.935 kmol of DHP that gave no hydroquinone.
- **Less 10.0 kg** of product impurities, already counted as an output.

**Not in the table**, because they circulate or lack plant data:

| Item | Per 1,000 kg of product | Status |
| --- | ---: | --- |
| Sulfuric acid | 33 kg | *Calculated* from 3.0 g per batch [5, 9:46–52]. It leaves as ammonium salts |
| Ammonia, sodium hydroxide | **OPEN** | Not measured in [4] or [5] |
| Fresh water for recovery | 1.8 t | *Calculated* from stream 77, 164.2 g [5, Table 1] |
| Water for oxidation and stripping | **OPEN** | |
| Benzene, MIBK and xylene make-up | **OPEN** | Circulating solvents |
| Excess air, nitrogen for inerting | **OPEN** | |

Amounts from Table 1 are scaled by 990 / 89.6 = 11.05 kg per g.

### Sensitivity

| Case | DIPB, kg | Oxygen, kg | Residual, kg | Overall yield |
| --- | ---: | ---: | ---: | ---: |
| **Reference** | **2,237** | **692** | **846** | **65%** |
| Hydroquinone in stream 10 as analysed, 88.3 g | 2,340 | 724 | 983 | 62% |
| Cleavage yield 98% | 1,888 | 584 | 386 | 77% |
| Cleavage 98% and oxidation 86%, no HHP | 1,784 | 605 | 282 | 82% |

- **98%** is reported by Mitsui for a feed with DHP and HHP, with hydrogen peroxide added [15, 6:27–36].
- **86%** is *calculated* from Sumitomo's 120 parts of dihydroperoxide per 100 parts of DIPB [16, 5:34–36]. That run
  used a mixture of about 6 parts *meta* to 4 parts *para* [16, 4:14–16], so its use for pure *para* is **ASSUMED**.
- These cases show how much the yields matter. They are not limits.

### Checks

**Recovery loop.** Total mass closes: 1,791.2 g in (streams 10, 29, 38, 60, 77 and 84) and 1,790.8 g out (streams 25, 48,
74, 75 and 110). Hydroquinone also closes, with 92.4 g in and 89.6 g (stream 110) + 2.0 g
(stream 71) + 0.8 g (stream 53) out. The authors adjusted the table to
close [5, 10:38–43], so this checks the arithmetic, not the experiment.

- **Tar is hidden in the feed.** The table lists no "others" in stream 10, but 16.3 g of them leave. MIBK comes out 13.0 g
  short. The likely reason is that tar was counted as MIBK.
- **The physical yield was lower.** The first pass gave 64 g of dry crystals [5, 10:2–4], against 89.6 g in the balanced
  table with full recycle.

**Acetone does not close.** The cake should release 117.8 g. Stream 10 holds 229.9 g and 173 g was charged
[5, 9:21–24 and 9:46–49], so only 56.9 g appears. Evaporation and side reactions are possible causes. The 1,077 kg in the
balance is therefore a theoretical figure, and the acetone recovered in a plant is **OPEN**.

**Hydrogen peroxide was short.** 5 mL of 50% solution [5, 9:39–43] holds about 0.09 mol, at a density of 1.2 g/mL
(**ASSUMED**). The cake held 0.141 mol of HHP. Unconverted HHP may explain part of the gap to 98%.

## Acetone and allocation

- **Reference:** acetone is a co-product, sold at the plant. Goodyear's patent describes purifying it to about 99.5%
  [17, 8:56–57].
- **Mass allocation** gives hydroquinone 1,000 / (1,000 + 1,077) = 48% of the shared burden (*calculated*).
- **The library rule may give another answer.** `docs/system-model.md`, section 2, uses economic allocation when the
  highest price per kg is more than five times the lowest. Neither price is in the registry, so the outcome is **OPEN**.
- **Tar and salts** are wastes and take no burden.
- **A later model should also show** the result with a credit for acetone from `acetone-1`. Because acetone recovery is
  uncertain, it needs its own sensitivity case.

For the phenol route, hydroquinone and catechol are both products. Mass allocation in the titanium silicalite run would
give hydroquinone 55% (*calculated*).

## Comparison with the library proxy

`lci/mappings.yaml` holds an estimate proxy, `hydroquinone`, for this same route at full yield. To compare, DIPB is
converted to benzene and propylene by C₆H₆ + 2 C₃H₆ → C₁₂H₁₈, without alkylation losses (**ASSUMED**).

| kg per kg of hydroquinone product | Proxy, pure feeds | This brief | Ratio |
| --- | ---: | ---: | ---: |
| Benzene | 0.709 | 1.077 | 1.52 |
| Propylene | 0.764 | 1.160 | 1.52 |
| Oxygen | 0.581 | 0.692 | 1.19 |
| Hydrogen peroxide | none | 0.053 | |
| Acetone, co-product | 1.055 | 1.077 | 1.02 |
| Share allocated to hydroquinone, by mass | 48.7% | 48.1% | |

- **What the proxy leaves out**, by its own note: selectivity losses, solvent, acid, heat, utilities, purification and
  transport.
- **What this brief adds:** the feed for the losses, hydrogen peroxide and an acid amount. Heat and power remain missing in
  both.
- **Oxygen source.** The proxy takes pure oxygen from `asu-1`. Goodyear claims molecular oxygen in general
  [4, 11:8–12], and Sumitomo used compressed air [16, 4:18–21]. Air would remove the air separation burden.
- **The proxy is unchanged by this brief.**

## Library links and overlap

| Entry | Relation |
| --- | --- |
| [`acrolein-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acrolein-1) | Consumer, 0.0015 kg per kg of acrolein, through the proxy |
| [`acrylic-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acrylic-acid-1) | Consumer, 0.00076 kg per kg of acrylic acid, through the proxy |
| `btx-1`, `propylene-pdh-1`, `cumene-1` | Possible feeds of the alkylation step. None of them uses hydroquinone, so no loop arises |
| `hydrogen-peroxide-1` | Small feed here, main feed of the phenol route |
| `acetone-1` | Makes the same co-product. Also makes phenol, the feed of the second case |
| [Benzoquinone brief](745-benzoquinone.md) | Makes benzoquinone from hydroquinone |
| [Manganese sulfate brief](1629-manganese-sulfate.md) | Treats the salt of the aniline route as a coupled product |
| [#1230](https://github.com/ChemE-as-Code/process-library/issues/1230) resorcinol | The *meta* isomer. Could share the alkylation step |
| Registry | Has `hydroquinone`, `methyl-isobutyl-ketone` and `cumene`; has no slug for DIPB, its hydroperoxides or catechol |

**Avoiding the loop.** The benzoquinone brief oxidises hydroquinone. If this entry used the aniline route, hydroquinone
would be made from benzoquinone and then turned back into it. The DIPB and phenol routes both avoid this.

## Energy

| Item | Per 1,000 kg of product | Status |
| --- | ---: | --- |
| Solvent and water distilled in recovery | 18.3 t | *Calculated* from streams 25, 48 and 75 [5, Table 1]: 1,101.4 + 511.4 + 47.0 g. A laboratory value without heat recovery |
| Reaction product leaving the oxidiser | About 18 t | *Calculated*: 2,183 kg of DHP / 0.12 [4, 10:28–30] |
| Steam to strip benzene | 0.65 kg per kg of benzene | [4, 10:56–58]. Benzene flow to the stripper **OPEN** |
| Heat of oxidation and cleavage | **OPEN** | Both release heat: the cleavage flask was cooled in ice water [5, 9:52–54] |
| Steam, power, cooling, refrigeration | **OPEN** | No plant value found |

The proxy counts no energy at all, so this is its largest known gap besides the yield losses. The distillations in steps 3, 7
and 10 are likely to set the steam demand.

## Emissions and effluents

**Reported by Bayport for 2023** [8]. The figures cover the whole site, including its DIPB and antioxidant units. The last
column divides them by 2,493 t of hydroquinone and is **not** an allocated process factor (*calculated*).

| Substance | To air, lb | Per tonne of hydroquinone made, kg |
| --- | ---: | ---: |
| Propylene | 13,663.7 | 2.49 |
| Hydroquinone | 4,504.1 | 0.82 |
| MIBK | 4,393.0 | 0.80 |
| Cumene | 2,258.5 | 0.41 |
| Benzene | 1,652.0 | 0.30 |

- **MIBK in wastewater:** 100,906 lb went off site to wastewater treatment, or 18 kg per tonne of hydroquinone.
- **Hydroquinone waste:** 6,370 lb went off site for other treatment, or 1.2 kg per tonne (6,370 × 0.45359237 / 2,493).
- **Acetone** is absent from these reports, so its loss is **OPEN**.

| Stream | Per 1,000 kg of product | Route |
| --- | ---: | --- |
| Organic by-products and tar | About 0.85 t | The residual, not a measured waste. At Eastman, water-insoluble impurities were incinerated [6, PDF p. 46] |
| Wastewater from recovery | 1.7 t | Water in stream 48, 150.7 g [5, Table 1]. Contact with MIBK and xylene; hydrocarbon content **OPEN** |
| Oxidation water with sodium salts | **OPEN** | Phenolic and carboxylic salts [4, 5:27–32] |
| Ammonium salts from sulfuric acid | **OPEN** | |
| Oxidation off-gas | **OPEN** | Spent air with DIPB and solvent vapour |
| Carbon dioxide from the process | **OPEN** | Depends on how the tar and vents are burnt |

## Hazards

**Not assessed.** No hazard study was made. These points must go into one:

| Hazard | Evidence | Consequence |
| --- | --- | --- |
| Organic peroxide in bulk | The hydroperoxides decompose to a great extent at about 300 °F (149 °C) [4, 8:6–8]. The process keeps them below about 230 °F [4, 5:13–17] | Limits on temperature and hold-up, emergency cooling and relief. Self-accelerating decomposition temperature **OPEN** |
| Cake above the transport limit | US rules list DHP only up to 82%, with at least 5% diluent A and 5% water, as UN 3106, and with at most 8% HHP [18, note 17]. The cake here holds 85.9% DHP and 12.9% HHP | Use it on site at once or keep it wet or dissolved |
| Peroxide left after cleavage | Too much can cause an abnormal reaction in the distillation [15, 3:43–49] | Measure residual peroxide before distilling |
| Oxygen and hydrocarbon | Oxidation under pressure above the flash point of DIPB (**ASSUMED**) | Control of oxygen in the vent; limits **OPEN** |
| Solvents | Benzene, MIBK, xylene and acetone circulate in tonnes per tonne of product. Their hazard classes were not checked (**OPEN**) | Closed equipment, inerting; replace benzene where possible |
| Hydroquinone dust | US workplace limit 2 mg/m³ [19]. US reportable quantity 100 lb; planning threshold 500 or 10,000 lb depending on the form [20] | Closed drying and packing. Dust explosion data **OPEN** |
| Phenol route | Hydrogen peroxide with hot phenol, and phenol burns | Low peroxide hold-up; data **OPEN** |

EU hazard classes were not checked: **OPEN**.

## Capacity

**2,500 t/a of product**, 0.31 t/h over 8,000 h/a, **ASSUMED**. This matches Bayport's output in 2021 and 2023 [1]. It takes
about 5,600 t/a of DIPB. Bayport's nameplate capacity and hours are **OPEN**.

## Open points

1. **Pure *para* oxidation.** The 70% is a rounded value from 1975. A modern yield with DHP and HHP reported separately
   would replace the most important assumption.
2. **Heat and power.** Reaction heats, solvent recovery with heat integration, and any plant utility record.
3. **Acetone actually recovered,** and its purity.
4. **Solvent make-up** for benzene or its replacement, MIBK and xylene.
5. **Alkylation step:** selectivity from cumene and propylene, and the *meta* isomer loop.
6. **Which recovery Bayport uses,** and whether Eastman still runs this route.
7. **Phenol route:** product split and separation balance of an operating plant. This decides whether it should replace the
   reference after Bayport closes.
8. **Purchaser specification** for technical grade.

## Next deliverable

After review, a block flow diagram and steady-state balance for 2,500 t/a, starting from cumene, propylene and benzene.

- **It must reproduce** the recovery streams of [5, Table 1] and the overall 65% yield, and carry the 846 kg residual as
  named by-products.
- **Before an ID is proposed,** settle open points 1, 2 and 5.
- **Registry entries** for DIPB and its hydroperoxides belong to that later change.
- **In parallel,** search for a separation balance of the phenol route.

**Priority: keep P3.** Both library consumers use less than 0.2% of their product mass, so a better model hardly changes
their results. The case gets stronger if 4-methoxyphenol, rubber antioxidants or PEEK
([#1139](https://github.com/ChemE-as-Code/process-library/issues/1139)) are modelled, because they use hydroquinone as a
main feed.

## Source register

Read on 2026-12-29. Facts only, in our own words; no text, table or figure is copied. For US patents, the
[USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) say that patent text and drawings are typically not
subject to copyright, with exceptions marked in the document.

| # | Source | Used for | Reuse |
| ---: | --- | --- | --- |
| 1 | US EPA, [2024 Chemical Data Reporting public database](https://www.epa.gov/chemical-data-reporting/access-cdr-data), CSV files, rows for CAS 123-31-9 and 120-80-9 | Output by site, form, US total | US Government work |
| 2 | European Rubber Journal, [Goodyear to close US chemicals plants](https://www.european-rubber-journal.com/article/2099793/goodyear-to-close-us-chemicals-plants), 5 October 2026 | Closure plan, Bayport products. Goodyear's SEC filing and website could not be opened here | No open licence; facts only |
| 3 | European Commission, [Case COMP/M.6230 Solvay/Rhodia](https://ec.europa.eu/competition/mergers/cases/decisions/m6230_20110805_20310_1985609_EN.pdf), 5 August 2011, recitals 33–37 and 93–97, notes 17, 27, 28 | Phenol route, market shares, peroxide purchases (published as ranges) | Commission reuse policy, Decision 2011/833/EU |
| 4 | [US 3,883,600](https://patents.google.com/patent/US3883600A/en), Miller (Goodyear), 1975 | Oxidation, DHP recovery, 70% yield | US patent |
| 5 | [US 4,112,244](https://patents.google.com/patent/US4112244A/en), Nowak and Hollingshead (Goodyear), 1978 | Cake, cleavage, recovery, Table 1 (10:47 to 11:12) and Table 2 | US patent |
| 6 | OECD SIDS, [Hydroquinone](https://hpvchemicals.oecd.org/UI/handler.axd?id=7ca97271-99ed-4918-90e0-5c89d1ce200c), UNEP Publications | Eastman's route and waste handling; no number used | No open licence; qualitative only |
| 7 | [US 3,432,273](https://patents.google.com/patent/US3432273A/en), Kono et al. (Fuji), 1969 | Aniline route batch | US patent |
| 8 | US EPA, Toxics Release Inventory, facility 77507GDYRB13441, reporting year 2023, tables `tri_release_qty` and `tri_transfer_qty` of [Envirofacts](https://www.epa.gov/enviro/envirofacts-data-service-api) | Site releases and transfers | US Government work |
| 9 | [US 7,102,043](https://patents.google.com/patent/US7102043B2/en) (Goodyear), 2006 | Commercial DIPB synthesis | US patent |
| 10 | [US 4,396,783](https://patents.google.com/patent/US4396783A/en), Esposito et al. (Anic), 1983 | Titanium silicalite, Example 20 | US patent |
| 11 | [US 3,943,179](https://patents.google.com/patent/US3943179A/en), Bost et al., 1976 | Phenol route, Example 1 | US patent |
| 12 | [US 4,208,536](https://patents.google.com/patent/US4208536A/en), Costantini et al. (Rhône-Poulenc), 1980 | Phenol route, Example 1 | US patent |
| 13 | [US 5,364,982](https://patents.google.com/patent/US5364982A/en), 1994 | Commercial catechol to hydroquinone ratio | US patent |
| 14 | [US 4,119,791](https://patents.google.com/patent/US4119791A/en), Hollingshead and Nowak (Goodyear), 1978 | Recovery with water | US patent |
| 15 | [US 4,434,305](https://patents.google.com/patent/US4434305A/en), Kurosaka et al. (Mitsui Petrochemical), 1984 | 98% cleavage yield, residual peroxide | US patent |
| 16 | [US 3,953,521](https://patents.google.com/patent/US3953521A/en), Suda et al. (Sumitomo Chemical), 1976 | Continuous oxidation of mixed DIPB | US patent |
| 17 | [US 3,968,171](https://patents.google.com/patent/US3968171A/en), Burkholder et al. (Goodyear), 1976 | Acetone purification | US patent |
| 18 | [49 CFR 173.225](https://www.ecfr.gov/current/title-49/section-173.225), organic peroxide table, diisopropylbenzene dihydroperoxide | Transport limit | US Government work |
| 19 | [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000), Table Z-1, hydroquinone | Workplace limit | US Government work |
| 20 | [40 CFR 355](https://www.ecfr.gov/current/title-40/part-355), Appendix A, hydroquinone | Reportable quantity, planning threshold | US Government work |

Pointers only, not used for values: the Ullmann articles named on #1036. The proxy itself cites US 4,801,758 (Neste, 1989),
which oxidises a cumene by-product stream instead of pure DIPB; it is not used in the balance.
