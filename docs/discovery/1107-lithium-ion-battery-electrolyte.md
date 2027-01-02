---
stage: design-brief/v1
issue: 1107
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
    document: 1107-lithium-ion-battery-electrolyte.md
    issue: 1107
    author: claude
  sha256: 6c1510600c9e6889662b95e76a3b0708987cf23f2eb417790b6f43eabda294fb
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: 'Design capacity proposed: 1,600 t/a of salt, the size of the published balance, equal
          to about 13,800 t/a of electrolyte; the functional unit is 1 t of electrolyte with a second
          gate at 1 t of salt.'
      feeds:
        state: present
        evidence: 'Salt balance per tonne: 1.524 kg/kg of PCl5, 2.754 of HF before recovery and 0.171
          of LiF. Electrolyte per tonne: 481.8 kg EC, 382.7 kg DMC, 20.0 kg VC and 115.5 kg salt.'
      product_grade_state:
        state: present
        evidence: 'Reference product: 1 mol/L LiPF6 in EC and DMC 1:1 by volume with 2 wt% VC, water at
          most 20 ppm, at the plant gate; gate A is solid salt of 99.9%. The 50 ppm HF limit is marked
          as unconfirmed.'
      route:
        state: present
        evidence: Route table selects PCl5 with HF to PF5, then LiF dissolved in HF, as run at Rudong;
          the continuous solvent route and sulfur dioxide or acetonitrile media are variants.
      boundary:
        state: present
        evidence: Boundary names feeds and outlets, with salt making (steps 1-6) and blending (steps 7-9)
          inside; feed and solvent production, battery-grade upgrading and cell filling are outside.
      assumptions:
        state: present
        evidence: 'ASSUMED: feeds are right and the HF recovery is overstated, recovered HF cut from 2,000
          to 1,861 kg, 2 wt% VC, all blending conditions, and 8,000 h/a for the motor-power estimate.'
      comparison:
        state: present
        evidence: Feeds table compares the producer's flow chart, 89.8% phosphorus yield, with its purchase
          table at 79.9% and a laboratory example at 69.4%; electricity is compared at 4, 15, 12.4 and
          3.4 kWh/kg.
      target:
        state: present
        evidence: 'Next bounded deliverable: a block balance of section A following PF5, HF and HCl through
          the off-gas train, closing phosphorus, fluorine and chlorine separately.'
    consistency:
      confirmed: true
      evidence: 'Recomputed stoichiometric feeds, phosphorus and lithium yields for all three columns,
        the 92.1 kg PF5 gap, the fluorine table (2,740.1 in, residual 0.07 kg; 62.5 kg excess before correction),
        chlorine and phosphorus balances, acid strength, the electrolyte composition, salt-related feeds,
        2.85 GJ/t heat release, the energy conversions, the lithium shortfall in the model and the demand
        of the cell plant in #864. All agree within rounding, and the eight items describe the same plant.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [2] composition, 20 ppm water and density 1.289; [5] 110,000 t/a solid equivalent
        in 2025 and both yield claims; [6] heats of reaction, 5 t/d of lithium chloride, daily power and
        cooling duty, the coefficient of 3 and the separate recycling cost model; [7] 5,000 t/a existing
        in January 2024. Not read: [1], which carries the whole salt balance, conditions, energy and capacity,
        and [8] (robots.txt excludes both); [3] (host or its robots.txt not reachable); [4] and the two
        set-aside patents (HTTP 429); [9] solvent densities (robots.txt excludes it); [10] and [11] (browser-check
        page only).'
    open:
    - 'The brief says a process folder should wait for its points 1 to 3. Needed: the fate of unreacted
      PF5 with a measured phosphorus yield, the quality and use of the recovered HF (1.9 t/t), and metered
      electricity with refrigeration, HF distillation and dry air shown separately.'
    - 'Sources still to be read: [1] carries the salt balance, operating conditions, energy figures and
      design size, and [8] a named capacity (robots.txt excludes both); [3] the 50 ppm HF limit (host
      or its robots.txt not reachable); [4] the laboratory yield (HTTP 429, host rate limit); [9] the
      solvent densities (robots.txt excludes the page); [10] and [11] hazard classes and flash point (a
      browser check blocked the pages). Needed: a reading of each cited passage, [1] first.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Heat of solution, solvent drying and dry-room duty for the blending step.
    - Allocation between salt, hydrochloric acid and recovered HF, and the market for acid with 2% HF.
    - Library producers for PCl5, LiF, EC and VC, and the HF and PF5 hazard study.
---
# Lithium-ion battery electrolyte: LiPF6 from PCl5, HF and LiF, blended with carbonate solvents

**Unreviewed discovery brief for [#1107](https://github.com/ChemE-as-Code/process-library/issues/1107) under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174), priority P3.** No process ID is reserved. Calculation maturity and review are **not assessed**.

Numbers in brackets point to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated* marks our own arithmetic, and **OPEN** marks missing data.

**Proposed entry: the lithium salt plus a blending step.** The plant makes solid lithium hexafluorophosphate (LiPF6) and dissolves it in bought-in carbonate solvents. The salt is also sold on its own, so it gets its own gate.

What the evidence supports:

- **Material balance: usable for screening after two corrections.** A Chinese producer published a balance per tonne of salt [1, p. 91]. It hides 92 kg of unreacted phosphorus pentafluoride (PF5) and creates 57 kg of mass in one tank. With both corrected, fluorine closes within 0.1 kg.
- **By-products dominate.** Each tonne of salt comes with about 1.3 t of hydrogen chloride (HCl) as contaminated acid and 1.9 t of hydrogen fluoride (HF) to recover.
- **Energy: not usable yet.** The same producer report gives 4,000 kWh/t in one place and 15,000 kWh/t in another.

## Reference product

**Functional unit: 1 t of finished electrolyte at the plant gate.** It is 1 mol/L LiPF6 in ethylene carbonate (EC) and dimethyl carbonate (DMC), 1:1 by volume, with 2 wt% vinylene carbonate (VC) added.

| Property | Value | Basis |
| --- | --- | --- |
| Base blend | 1 mol/L LiPF6 in EC/DMC 1:1 by volume, sold as LP30 | [2] |
| Water | 20 ppm maximum | [2] |
| HF | 50 ppm maximum, **to be confirmed** | Search-engine excerpt of a supplier listing [3]. The page itself did not load |
| Density | 1.289, taken as g/mL. No temperature is given | [2] |
| VC | 2 wt% of the finished blend | **ASSUMED**. The level is set by the cell maker |

**Gate A: 1 t of solid LiPF6, 99.9%.** The producer's balance gives a product with 0.15 kg HF and 0.02 kg water per tonne [1, p. 91]. At 11.5 wt% salt, this adds about 17 ppm HF and 2 ppm water to the electrolyte (*calculated*). The salt alone would use a third of a 50 ppm HF limit, before any reaction with water in the solvents.

## Route and evidence of operation

| Route | Evidence | Decision |
| --- | --- | --- |
| **PCl5 and HF give PF5, which reacts with LiF dissolved in HF** | Used by Jiangsu Jiujiujiu in a 400 t/a unit at Rudong, Jiangsu, China, in 2011 [1, pp. 1, 33] | **Selected.** It is the route in the issue and the only one here with a producer's balance |
| Same chemistry in one vessel | Laboratory example [4] | Independent check on yield |
| Continuous solvent-based route to liquid LiPF6 | Tinci Materials, China, 110,000 t/a at the end of 2025 as solid equivalent, all sites together. It claims a raw-material yield of about 98% on one page and above 99% on another [5, pp. 138–139, 152] | Main variant. Feeds, solvent and balance are not disclosed, so it stays **OPEN** |
| PF5 with LiF in liquid SO₂ or acetonitrile | Process models only [6] | Later variant |

**Scale of named plants**

| Operator and site | Capacity | Limits of the figure |
| --- | --- | --- |
| Jiangsu Jiujiujiu Technology, Rudong | 400 t/a existing and 1,600 t/a planned in 2011 [1, p. 1]. 5,000 t/a existing in January 2024 [7] | The later figure is from a trade publisher, which gives no site |
| Do-Fluoride New Materials, Henan, China | 65,000 t/a, used at 70–80% in 2025 [8, p. 17] | Company total. The split between sites is **OPEN** |

**Design capacity proposed: 1,600 t/a of salt**, the size of the published balance. That supplies about 13,800 t/a of electrolyte (*calculated*). It is small by present standards.

## Boundary and operations

**In:** phosphorus pentachloride (PCl5), anhydrous HF, lithium fluoride (LiF), EC, DMC, VC, lime, water, nitrogen, power, steam. **Out:** electrolyte, salt sold at gate A, hydrochloric acid, recovered HF, calcium fluoride sludge, vent gas. **Outside:** making the feeds and solvents, their upgrade to battery grade, cell filling.

**A · Salt** (conditions from [1, pp. 33–34, 91])

1. React PCl5 with HF at −20 to −10 °C. PF5 and HCl leave as gas with excess HF. Filter the gas.
2. Dissolve LiF in HF and returned mother liquor.
3. Pass the gas into this solution at −20 to 10 °C and near atmospheric pressure. LiPF6 forms and stays dissolved.
4. Cool the off-gas to condense HF. Absorb HCl in water to make acid. Scrub the rest with lime.
5. Filter the solution, crystallise and separate the crystals. Return the mother liquor to step 2.
6. Dry under conditions that remove HF without decomposing the salt. Sieve and pack. Drying temperature is **OPEN**.

**B · Electrolyte** (our outline, all conditions **ASSUMED** or **OPEN**)

7. Melt the EC and mix it with DMC. Dry the solvents, for example on molecular sieve.
8. Add the salt slowly to the cooled solvent under dry gas. Dissolving releases heat; how much is **OPEN**.
9. Add VC, filter, test for water and HF, and fill closed containers under inert gas.

```text
PCl5 + 5 HF → PF5 + 5 HCl
PF5 + LiF → LiPF6
```

The heats of reaction are −313 and −85 kJ/mol [6, manuscript pp. 9–10]. At the feed ratios below, about 2.85 GJ/t of salt must be removed at low temperature (*calculated*).

## Salt balance per tonne

Molar masses in g/mol: HF 20.006, LiF 25.938, PF5 125.964, PCl5 208.224, LiPF6 151.902, HCl 36.458, CaF₂ 78.074, CaO 56.077.

### Feeds against stoichiometry

| Feed, kg per kg of salt | Stoichiometric | Producer's flow chart [1, p. 91] | Producer's purchase table [1, p. 37] | Laboratory example [4] |
| --- | ---: | ---: | ---: | ---: |
| PCl5 | 1.371 | 1.524 | 1.715 | 1.975 |
| HF, before recovery | 0.659 | 2.754 | 2.9 | 4.040 |
| LiF | 0.171 | 0.171 | 0.18 | 0.197 |
| **Yield on phosphorus** | 100% | **89.8%** | 79.9% | 69.4% |
| **Yield on lithium** | 100% | 100.0% | 94.8% | 86.7% |

The stoichiometric column and all yields are *calculated*. The producer's yields use 999 kg of LiPF6 per tonne of product and count the feeds as pure.

- **The two producer columns disagree.** Purchases exceed the flow chart by 13% for PCl5 and by 5–6% for HF and LiF. PCl5 of 99% grade explains only 1 point. Use the flow chart for the balance and the purchase table as the upper case.
- **The flow chart loses no lithium at all.** Real losses in filters and dryer dust must exist, so 100% is an ideal.
- **The laboratory example** charged 160.0 g HF, 78.2 g PCl5 and 7.8 g LiF and obtained 39.6 g of salt. If all PCl5 reacted, 68.5 g of HCl left. The other 137.9 g, or 56% of the charge, is excess HF with dissolved salt and PF5. The patent did not weigh it.

### Where the producer's balance fails

Total mass closes at the synthesis vessel, yet the elements do not (*calculated* from [1, p. 91]):

1. **PF5 disappears.** 920.5 kg enters the synthesis vessel, but 999 kg of LiPF6 needs only 828.4 kg. The chart shows no PF5 leaving. Instead, HF rises by 82.0 kg and impurities by 10.0 kg, although the reaction neither makes nor uses HF. The missing **92.1 kg of PF5** holds 22.7 kg of phosphorus.
2. **The mother-liquor tank gains mass.** 9,423.5 kg enters and 9,480.5 kg leaves. The difference of **57.0 kg** matches the HF line.

So the chart overstates HF by 139 kg. We lower recovered HF from 2,000 to **1,861 kg** and report the PF5 as a separate loss. This assumes that the feeds are right and the recovery is wrong (**ASSUMED**).

### Corrected fluorine balance

| Stream | kg per t of salt | kg F |
| --- | ---: | ---: |
| HF in | 2,753.87 | 2,615.11 |
| LiF in | 170.59 | 124.95 |
| **Total in** | | **2,740.06** |
| LiPF6 in product | 999 | 749.65 |
| HF recovered, corrected | 1,861 | 1,767.23 |
| HF in hydrochloric acid | 101.63 | 96.51 |
| Unreacted PF5 | 92.11 | 69.46 |
| CaF₂ in sludge | 95 | 46.23 |
| HF in dryer vent | 10.24 | 9.72 |
| HF in other vents and in product | 1.24 | 1.18 |
| **Total out** | | **2,739.99** |
| **Residual** | | **0.07** |

The small residual supports the diagnosis: two independent corrections, each taken from a different vessel, close the element balance. Before correction, fluorine out exceeded fluorine in by 62.5 kg. The result still describes a design calculation, not a measured plant.

**Other elements.** Chlorine in PCl5 is 1,297.5 kg and chlorine in the acid and vent is 1,284.9 kg. The gap of 12.6 kg (1.0%) is mainly the HCl caught by lime. Phosphorus closes only if the 92.1 kg of PF5 is counted: 203.7 kg in the salt, 22.7 kg in PF5 and 0.4 kg unexplained, against 226.7 kg fed.

### By-products and waste

- **Hydrochloric acid.** 1,320 kg HCl with 102 kg HF in 4,768 kg of solution, or 27.7 wt% HCl and **2.1 wt% HF** (*calculated*). The producer calls it 30% acid and planned to sell it [1, p. 80]. With this much HF, it is not equal to normal acid. Unreacted PF5 would add phosphorus compounds if it leaves this way.
- **Recovered HF.** The producer planned to sell it, not reuse it [1, p. 80]. Net HF use is 893 kg/t with credit for all of it. Its purity, and whether it can return to step 1, are **OPEN**.
- **Lime sludge.** 125 kg wet, with 95 kg CaF₂ [1, p. 91]. The 55 kg of CaO shown can bind only 77 kg of CaF₂ (*calculated*). Neutralising the HF and HCl captured needs about 76 kg of CaO.
- **Vents after treatment.** 11.3 kg HF and 1.3 kg HCl per tonne [1, p. 73]. Of this, 10.24 kg is dryer gas. This is a high release for HF; a new design should scrub the dryer gas.

## Electrolyte balance per tonne

*Calculated.* One litre of the base blend weighs 1,289 g [2] and holds 151.9 g of salt, so 1,137.1 g is solvent. The densities of 1,338 kg/m³ for EC and 1,063 kg/m³ for DMC [9, Table 1] turn the 1:1 volume ratio into 55.7:44.3 by mass.

| Component | kg per t of electrolyte | Share |
| --- | ---: | ---: |
| LiPF6 | 115.5 | 11.5% |
| EC | 481.8 | 48.2% |
| DMC | 382.7 | 38.3% |
| VC | 20.0 | 2.0% |
| **Sum** | **1,000.0** | **100%** |

The sum closes by construction. Blending loss, filter waste and rinse solvent are left out and **OPEN**. VC is added on top of the base blend, so the final salt concentration is slightly below 1 mol/L.

**Feeds for the salt in 1 t of electrolyte** (115.6 kg of product salt):

| Stream | kg |
| --- | ---: |
| PCl5 | 176.2 |
| HF, before recovery | 318.4 |
| HF recovered, corrected | 215.1 |
| LiF | 19.7 |
| HCl in by-product acid | 152.6 |

## Energy

| Basis | Electricity, kWh per kg of salt | Steam |
| --- | ---: | --- |
| Producer, energy section [1, p. 40] | 4 | 1 t/t [1, p. 41] |
| Producer, cost table [1, p. 79] | 15 | 1 t/t |
| Installed motor power of 2,486 kW [1, p. 40] over an **ASSUMED** 8,000 h/a | 12.4 | |
| Process model with HF as solvent, 10,000 t/a [6, Table 4] | 3.4 | Small gas demand |

The last two rows are *calculated*. The model row adds 51.2 MWh/d of direct power to 123.9 MWh/d of cooling at a coefficient of performance of 3, over 365 days.

**Do not choose a value yet.** The model also has gaps:

- It feeds 5 t/d of lithium chloride [6, Table 1]. That can give at most 17.9 t/d of salt, against the 27.4 t/d needed for 10,000 t/a (*calculated*). Recycling LiF cannot supply missing lithium.
- It charges solvent recycling as a cost from a separate model [6, manuscript pp. 22–23], so the energy to clean the HF may be missing.

**Dry room and dry gas: OPEN.** No source read here gives the energy or air flow for salt packing and blending.

## Hazards

This section names topics for a hazard study. It is **not a safety assessment** and gives no assurance.

- **Anhydrous HF** is highly toxic and boils at 19.5 °C [6, manuscript p. 10]. It is held here in tonnes. The mother-liquor loop alone carries about 9.3 t per tonne of salt [1, p. 91]. **PF5** is a toxic gas, and PCl5 reacts with moisture.
- **LiPF6** reacts with water and releases HF. Its classification notices include skin burns, toxicity if swallowed and organ damage on repeated exposure [10]. Moisture is therefore both a quality and an exposure problem, up to the final container.
- **DMC** is flammable, with a closed-cup flash point of 14 °C [11], or about −1 °C (31 °F) in another source listed there. The blending area needs an ignition and vapour study.
- **Fire in a store of electrolyte** combines flammable solvent with a source of HF. Extinguishing and run-off water need their own study.

## Library fit

| Item | Relation |
| --- | --- |
| [LFP battery cells](864-lfp-battery-cells.md) | **Consumer.** It buys 0.994 kg of electrolyte per kWh, with 105.6 g in each cell. At our salt content that is 115 g LiPF6 per kWh and 12.2 g per cell. At the density of 1.213 g/cm³ used there, 1 mol/L means 124 g and 13.2 g. The 10 GWh/a plant needs about 9,900 t/a of electrolyte, or 1,150–1,240 t/a of salt, less than the 1,600 t/a proposed here (all *calculated*). That brief does not name the solvent blend |
| [hydrogen-fluoride-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/hydrogen-fluoride-1/DESIGN.md) | Supplies anhydrous HF. Drying to battery grade is extra |
| [phosphorus-oxychloride-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/phosphorus-oxychloride-1/DESIGN.md) | Makes phosphorus trichloride (PCl3) inside its boundary. An open estimate for PCl3 also exists in `lci/open/chemicals-feeds-b.yaml` |
| [oxalyl-chloride-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/oxalyl-chloride-1/DESIGN.md) | Makes PCl5 from PCl3 and chlorine, but uses it up on site. Possible model for a PCl5 step |
| [chlor-alkali-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/chlor-alkali-1/DESIGN.md) | Chlorine for PCl5. The feed here needs 1.01 t PCl3 and 0.52 t Cl₂ per tonne of salt at full yield (*calculated*) |
| [Dimethyl carbonate brief](894-dimethyl-carbonate.md) | Solvent grade only. Battery grade is outside it. There is no `dimethyl-carbonate-1` folder yet |
| [Lithium recovery](794-lithium-recovery.md), [lithium hydroxide](1069-lithium-compounds.md) | Upstream lithium. Neither makes LiF |
| [#1108 battery recycling](https://github.com/ChemE-as-Code/process-library/issues/1108) | Receives spent electrolyte |

**Feeds with no library process:** PCl5, LiF, EC and VC. EC has only a screening estimate in `lci/open/chemicals-organics-b3.yaml`. DMC has one there too.

**Allocation is OPEN.** Hydrochloric acid and recovered HF outweigh the salt. Treat HF returned to the process as a recycle, not as a product. Follow the [system model](../system-model.md#2-multi-functionality) for the rest.

## Recommendation and open points

**Keep P3.** The route, a producer's balance and named plants are documented. A process folder should wait for points 1 to 3.

1. **Fate of the unreacted PF5** and the measured yield on phosphorus. The chart implies 89.8%, the purchase table 79.9%.
2. **Quality and use of recovered HF.** At 1.9 t/t this decides the net feed and most of the burden.
3. **Metered electricity**, with refrigeration, HF distillation and dry air listed separately.
4. **Current practice.** The balance dates from 2011. How far plants have moved to liquid salt solution, which skips drying and dissolving, is not known here.
5. **Market for acid with 2% HF**, or the cost of cleaning it.
6. **HF limit and additive level** from a cell maker's or supplier's specification that can be opened.
7. **Solvent drying, heat of solution and dry-room duty** for step B.
8. **Lithium and salt losses** in filters, sieves and dryer.

**Next bounded deliverable:** a block balance of section A with PF5, HF and HCl followed through the off-gas train. It should show whether unreacted PF5 can be returned to synthesis, and close phosphorus, fluorine and chlorine separately.

## Source register

Sources were accessed on 2026-12-30. Facts are restated in our own form. No text, table or figure is reproduced.

| # | Source and place used | Licence and reuse |
| --- | --- | --- |
| 1 | Jiangsu Jiujiujiu Technology, [feasibility report for a 1,600 t/a LiPF6 expansion](http://static.cninfo.com.cn/finalpage/2011-07-19/59691838.PDF), July 2011, in Chinese. Printed pages: 1 (project), 33–34 (process), 37 (feeds), 40–41 (energy), 73 (vents), 79–80 (costs, by-products), 91 (balance). PDF page = printed page + 4 | Stock-exchange disclosure, no open licence assumed. Facts only. Design figures by the project owner |
| 2 | Solvionic, [1M LiPF6 in DMC:EC 1:1 (vol.), product E001](https://solvionic.com/en/electrolytes/5607-1m-lipf6-in-dmc-ec-1-1-vol.html), specification block | Copyright of the supplier. Facts only |
| 3 | Sigma-Aldrich, [product 746711](https://www.sigmaaldrich.com/US/en/product/aldrich/746711), 1.0 M LiPF6 in EC/DMC. **Page not opened**: it timed out, and only a search-engine excerpt was seen | Copyright of the supplier. Pointer, one unconfirmed value |
| 4 | [US 5,866,093](https://patents.google.com/patent/US5866093A/en), 1999, the single Example | Patent text, no reuse licence assumed. Facts only |
| 5 | Guangzhou Tinci Materials Technology, [application proof, Hong Kong Stock Exchange](https://www1.hkexnews.hk/app/sehk/2026/108340/documents/sehk26032701229.pdf), 2026, printed pp. 138–139 and 152 (PDF pp. 147–148 and 161) | Public filing in draft form, no open licence assumed. Facts only. Producer's own claims |
| 6 | N. Susarla and S. Ahmed, *Estimating cost and energy demand in producing lithium hexafluorophosphate for Li-ion battery electrolyte*, Ind. Eng. Chem. Res. (2019), [doi:10.1021/acs.iecr.8b03752](https://doi.org/10.1021/acs.iecr.8b03752), [accepted manuscript at OSTI](https://www.osti.gov/pages/servlets/purl/1501862), process 1, Tables 1 and 4 | Manuscript by a US national laboratory, no open licence assumed. Facts only. Model, not plant data |
| 7 | Shanghai Metals Market, [note on the Jiujiujiu expansion](https://news.metal.com/newscontent/102581491), 16 January 2024 | Copyright of the publisher. One fact only |
| 8 | Do-Fluoride New Materials, [annual report 2025](http://static.cninfo.com.cn/finalpage/2026-04-16/1225107815.pdf), April 2026, in Chinese, p. 17, capacity table | Stock-exchange disclosure, no open licence assumed. Facts only |
| 9 | *Density Modeling of Battery Electrolyte Mixtures*, Batteries 11(2), 44 (2025), [article page](https://www.mdpi.com/2313-0105/11/2/44), Table 1 | CC BY 4.0 |
| 10 | PubChem, [lithium hexafluorophosphate, CID 23688915](https://pubchem.ncbi.nlm.nih.gov/compound/23688915), GHS classification | US government database that collects third-party data. Facts only |
| 11 | PubChem, [dimethyl carbonate, CID 12021](https://pubchem.ncbi.nlm.nih.gov/compound/12021), flash point | As [10] |

**Set aside, no values used**

- [US 6,387,340](https://patents.google.com/patent/US6387340B1/en), Example 1, reports 32.7 g of salt from 6.53 g of lithium chloride. That much lithium can give only 23.4 g (*calculated*), so at least one printed figure is wrong.
- [CN 1850592 A](https://patents.google.com/patent/CN1850592A/en) describes the selected route at laboratory scale. Its second run starts from the mother liquor of the first and yields three times as much salt, so neither run gives a yield for one pass.
- The Ullmann chapter on carbonic esters named in #1107 is a pointer for the solvents only. It was not read.
- The HiQLCD listing named in #1107 was not opened.
