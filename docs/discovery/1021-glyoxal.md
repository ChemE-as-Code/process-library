---
stage: design-brief/v1
issue: 1021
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
    document: 1021-glyoxal.md
    issue: 1021
    author: claude
  sha256: c9e22c03e1f64287fe8f9af87d43911ba57d523cc89441621a9cd2a3099ccbe0
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product sets 1,000 kg of 40% solution at the gate (400 kg contained glyoxal) and an
          ASSUMED reference capacity of 60,000 t/a of solution, 7.5 t/h over 8,000 h, half the Hongyuan
          plant.
      feeds:
        state: present
        evidence: Feed specifies 99.9% ethylene glycol from ethylene-glycol-1, filtered air, triethyl
          phosphite at 5-10 ppm phosphorus on glycol and demineralised water; the balance fixes 580 kg
          glycol, 396.5 kg oxygen and 286 kg make-up water per tonne.
      product_grade_state:
        state: present
        evidence: 'Product gives the sales specification: 39.5-40.5 wt% glyoxal, formaldehyde at most
          0.01%, glycol at most 1.5%, acid number at most 1.50 mg KOH/g, pH 2.00-3.50, colour at most
          20 APHA.'
      route:
        state: present
        evidence: Routes and demonstrated scale selects gas-phase oxidation over promoted silver, with
          copper kept as the main variant and the acetaldehyde/nitric acid route rejected for nitrous
          oxide.
      boundary:
        state: present
        evidence: Boundary and process chain lists in and out streams and the eight steps from vaporisation
          to gas recycle, with the off-gas burner inside and glycol production, silver refining, wastewater
          treatment and packing outside.
      assumptions:
        state: present
        evidence: 'Marked: the 60,000 t/a capacity, exact 40% strength and pure glycol in the yield, the
          by-product split borrowed from a copper-silver run, the 5 kg of glycol left in the product,
          a single adiabatic pass, purge burning, dry air and no hydrogen in the reference case.'
      comparison:
        state: present
        evidence: The plant yield of 73.8% from the producer's own accounts is set against the 85.5% its
          patent claims and against five other cases (60%, 64.25%, 77.22%, 80.1%), and the measured gas
          analysis is closed to 99.2% of carbon.
      target:
        state: present
        evidence: The closing section names a concept-level process folder with vaporiser, silver bed,
          quench, absorber, stripper, acid removal, recycle and burner, with glycol fixed at 580 kg/t
          and steam and heat recovery to be calculated, power to be compared with 260 kWh/t.
    consistency:
      confirmed: true
      evidence: 'Recomputed: the stoichiometric minimum 427.8 kg glycol/t and the 73.8% yield, with 72.8-74.7%
        over the strength range, and the 1.069 t/t that rules out a contained-glyoxal reading of 0.58
        t/t; the whole carbon table (18.689 kmol C fed, 13.785 in glyoxal, 3.978 by difference, 73.8/21.3/1.7/1.6/0.9/0.8%);
        the scaled by-products 8.9 kg formaldehyde, 9.3 kg glycolaldehyde and 6.0 kg acid from the acid
        number; the overall table at 2,571.6 kg both ways, including 1,305.9 kg nitrogen from 396.5 kg
        oxygen and the product split 400 + 585.7 + 9.3 + 5.0; the three water tables (362.7 kg formed,
        64.5 kg saturated purge water at 7.38/110 kPa over 49.8 kmol of dry gas, 5.3 kg from burning the
        formaldehyde, 69.8 kg in the stack); the 188.1 kg CO2, which only closes once the burnt formaldehyde
        is counted; all six sensitivity rows of glycol and CO2; the 4.3 GJ heat release and the 0.63 GJ
        evaporation; and the fan table, whose Nm3 figures reproduce at 22.414 L/mol (the 5,360 Nm3 row
        corresponds to 25.6 rather than the printed 26 mol/mol). Everything agrees.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [1] 0.58 t/t, the 2016 values, 120,000 t/a and the 2019-2021 outputs; [2]
        silver route and Ag-P-Se catalyst; [3] specification, 60,000 t/a; [4] 24.23% of 288,900 t; [5]
        600 °C, 25 mm bed, 85.5% yield, over 180 days; [6] gas analysis, 60% yield, quench; [7] 502 °C,
        80.1%; [8] 66 and 61% yields, 105 °C; [9] recycle yields, CO effect; [10] by-products, 77.3%;
        [11] feeds and 35-45 °C; [13], [14] in full; [17] amine route only. [15] gives 10-25 million lb
        for 2023. Unread: [12] (site closed for holidays), [16] (robots.txt), [19] (captcha). [5]''s electricity
        tables are images, so 1,200, 650 and 260 kWh/t are unchecked. [18]''s page names the package only;
        its property values are unchecked.'
    open:
    - 'Sources not read: [12] the French inspection report (site closed for the holidays) carries the
      acetaldehyde unit in use in 2024; [16] 40 CFR 98 subpart YY (excluded by robots.txt) the 520 kg/t
      nitrous oxide default and the exclusion of the glycol route; [19] PubChem (captcha) the hazard classes;
      [5] Tables 1 and 2 (images) the 260 kWh/t the model is to be compared with; [18] the package''s
      property values. Needed: a person''s reading of these, first the two tables in [5].'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Steam use, heat recovery and support fuel per tonne are OPEN and are the main question for the energy
      model.
    - Measured by-products, hydrogen and purge composition of a silver plant with promoter and recycle
      need plant data.
    - Vapour-liquid data for hydrating, oligomerising glyoxal are needed before the absorber and stripper
      can be modelled.
---
# Glyoxal (40% aqueous solution) by silver-catalysed oxidation of ethylene glycol

[Issue #1021](https://github.com/ChemE-as-Code/process-library/issues/1021) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** Calculation maturity is not assessed and no process ID is reserved.

**Recommendation: model the gas-phase oxidation of ethylene glycol with air over a promoted silver catalyst.** One
tonne of 40% glyoxal solution takes about **580 kg of ethylene glycol**. That is a producer's own plant figure, and it
means a yield of **73.8%** of theory.

**This route runs at 120,000 t/a.** Hubei Hongyuan in China uses it, and made 117,566 t in 2019 [1, p. 109].

**Two gaps matter most.** Steam use is not published. And the by-products of the plant are unknown, so our split of
them comes from a laboratory run.

Numbers in brackets refer to the [source register](#source-register). Patents are cited as column:line. For the Chinese
company documents, "p." is the page of the PDF. **ASSUMED** marks our own choices, *calculated* marks our arithmetic,
and **OPEN** marks what we could not source. Tonnes are metric.

## Product

| Item | Reference case | Basis |
| --- | --- | --- |
| Product | Glyoxal, C₂H₂O₂, CAS 107-22-2, sold as a solution in water | [3, p. 3] |
| Strength | 39.5–40.5% by weight | BASF sales specification [3, p. 3] |
| Main limits | Formaldehyde at most 0.01%, ethylene glycol at most 1.5%, acid number at most 1.50 mg KOH/g, pH 2.00–3.50, colour at most 20 APHA | [3, p. 3] |
| Uses | Cross-linker for textiles and paper, raw material for glyoxylic acid and imidazoles | [3, p. 2] |
| **Functional unit** | **1,000 kg of 40% solution at the plant gate, holding 400 kg of glyoxal** | To convert to 1,000 kg of contained glyoxal, multiply by 2.5 |
| Capacity | 60,000 t/a of solution, or 24,000 t/a contained; 7.5 t/h over 8,000 h/a | **ASSUMED**: half the Hongyuan plant |

**Always state the basis.** Producers quote tonnes of solution, often without saying so. A figure read as pure glyoxal
is wrong by a factor of 2.5.

## Routes and demonstrated scale

| Route | Conditions and yield | Demonstrated scale | Decision |
| --- | --- | --- | --- |
| **Ethylene glycol and air, silver catalyst** | 502 °C and 80% selectivity with 5 ppm phosphorus [7, 7:9–18]; 597 °C and 60% yield without it [6, 12:61–13:28] | **120,000 t/a** at Hongyuan [1, p. 109], with a silver–phosphorus–selenium catalyst on ceramic grains [2, p. 215] | **Reference** |
| Ethylene glycol and air, copper catalyst | 360 °C salt bath, 82–83% selectivity [9, paras 96 and 106, Table 1]. 61% overall yield to finished product in an older unit [8, 11:23–60] | Small continuous plant [8, 11:23–60]. Named copper plant **OPEN** | Main variant |
| Ethylene glycol and air, layers of copper and silver | 600 °C, 77.3% yield with 3 ppm phosphorus [10, 7:36–8:9] | Laboratory in the patent | Source for the by-product split |
| Acetaldehyde and nitric acid | 35–45 °C, about 44% yield (*calculated*, below) [11, 3:36–60] | In use at WeylChem Lamotte, France, in 2024 [12, p. 9]. Tonnage **OPEN** | Not selected: nitrous oxide |

### What is known about commercial scale

- **Hongyuan, China.** Capacity was 120,000 t/a from 2019 to 2021. Output was 117,566 t in 2019, 110,927 t in 2020
  and 108,599 t in 2021 [1, p. 109]. The company describes its route as oxidation of ethylene glycol over composite
  silver [2, p. 161], and its flow diagram ends in 40% glyoxal [2, p. 108].
- **BASF, Ludwigshafen.** 60,000 t/a, integrated back to ethylene through ethylene glycol [3, p. 3]. The brochure gives
  neither the catalyst nor the basis of the tonnage. A market study put BASF at 24.23% of a world output of 288,900 t
  in 2019 [4, pp. 37–38], or about 70,000 t (*calculated*). That fits tonnes of solution, not of contained glyoxal.
- **WeylChem, France.** An inspection in September 2024 names a unit that makes glyoxal from acetaldehyde [12, p. 9]. A
  new plant, one third larger, was announced for early 2024 [13]. Its route is **OPEN**.
- **Japan.** The last producer stopped by 2010 [14, p. 1].
- **United States.** Production plus imports was 10–25 million lb in 2023 [15], or 4,500–11,300 t (*calculated*). The
  data do not give the route.

### Why silver

- **Largest proven plant.** It is the only route for which we found capacity, yearly output and feed use together.
- **Less gas to move.** The silver run used about 6 mol of inert gas per mol of glycol, against 26–100 for the copper
  runs (see [Energy](#energy-and-utilities)).
- **Simple reactor.** The bed is 25–30 mm deep [5, description p. 5; 6, 12:61], in one adiabatic pass (**ASSUMED**).
- **Known pattern.** [`formaldehyde-silver-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/formaldehyde-silver-1)
  already models a thin silver bed, a quench, an absorber and an off-gas burner.

**Copper remains a serious option.** A BASF patent granted in 2024 uses it in its preferred version [9, para. 92]. Revisit the choice if a
copper plant's glycol use becomes public.

**Why not acetaldehyde.** It emits nitrous oxide. Japan's last producer measured 311 kg per tonne of product [14, p. 1]
and the US reporting default is 520 kg/t [16, Table 1]. The US rule leaves out the ethylene glycol route
[16, § 98.510]. The 44% yield is 105 kg of glyoxal from 181 kg of acetaldehyde, taking 1,000 L of 10.5% solution at
1 kg/L (**ASSUMED**). It comes from a 1948 filing, so today's plants may do better.

## Feed

| Feed | Specification | Basis |
| --- | --- | --- |
| Ethylene glycol | 99.9%, from [`ethylene-glycol-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ethylene-glycol-1) | Purity **ASSUMED** in that process. Limits for chlorides, sulfur and iron are **OPEN** |
| Air | Filtered | Oxygen 21% by volume (**ASSUMED**) |
| Promoter | Triethyl phosphite, 5–10 ppm phosphorus on glycol | [7, 7:9–18 and 8:11–19] |
| Water | Demineralised | Feeds the vaporiser and the absorber |

**Clean glycol matters.** Hongyuan tried glycol of about 85% purity recovered from another product. It harmed glyoxal
quality, and the company gave it up [1, pp. 47–49].

## Boundary and process chain

**In:** ethylene glycol, air, water, promoter, catalyst, alkali, heat, power and cooling.
**Out:** 40% solution, burned off-gas, salty wastewater, spent silver catalyst and adsorbent.
**Outside:** ethylene glycol production, silver refining, wastewater treatment, packing and transport.

| Step | What happens | Reference value |
| --- | --- | --- |
| Vaporisation | Glycol and water evaporate into air and recycle gas | Hongyuan sprays with high-pressure steam [5, description p. 4]. Water-to-glycol ratio **OPEN** |
| Reaction | Thin silver bed | About 500 °C with phosphorus [7, 7:9–18]; 600 °C in Hongyuan's patent [5, description p. 4] |
| Quench | Circulating product solution cools the gas at once | 580 to 85 °C in 0.11 s [6, 13:11–17] |
| Absorption | Water washes out the glyoxal | Gives about 40% solution directly [6, 13:26–28] |
| Stripping | Steam or recycle gas removes formaldehyde | 105 °C [8, 11:42–46] |
| Acid removal | Resin or an amine solvent takes up the acids; alkali regenerates it | Resin [8, 11:47–50]; amine [17, 3:50–4:35 and 5:24–30] |
| Finishing | Adsorption, filtration and blending | [2, p. 108] |
| Gas recycle | Most of the gas returns; a purge leaves and is burned | Burning is **ASSUMED** |

**Keep by-products low in the reactor.** Glycolaldehyde is the hardest to remove later: BASF wrote in 1985 that no
economic method was available [10, 2:30–35].

**Carbon monoxide builds up in the recycle.** With copper, 0.9% by volume in the reactor feed cut selectivity from 83.2%
to 77.9% in one day, and 1.1% cut it to 71.1% after six more [9, paras 102–106, Table 1]. BASF's patent therefore
oxidises it in the recycle loop [9, para. 92]. Whether silver suffers in the same way is **OPEN**.

## Stoichiometry

| Reaction | Role | Heat, kJ/mol glycol |
| --- | --- | ---: |
| C₂H₆O₂ + O₂ → C₂H₂O₂ + 2 H₂O | Main reaction | −307 |
| C₂H₆O₂ + 2.5 O₂ → 2 CO₂ + 3 H₂O | Full combustion | −1,123 |
| C₂H₆O₂ + ½ O₂ → C₂H₄O₂ + H₂O | Glycolaldehyde, an intermediate | **OPEN** |
| C₂H₆O₂ + ½ O₂ → 2 CH₂O + H₂O | Formaldehyde | −71 |

Heats are for gases at 25 °C, *calculated* from formation enthalpies of −389.4 (glycol), −212.4 (glyoxal), −109.2
(formaldehyde), −393.5 (CO₂) and −241.8 kJ/mol (water) [18].

Molar masses in g/mol [18]: glycol 62.068, glyoxal 58.036, formaldehyde 30.026, glycolaldehyde 60.052, glycolic acid
76.051, CO₂ 44.010, water 18.015.

**Least glycol:** 400 × 62.068 / 58.036 = **427.8 kg per tonne of solution**.

## Material balance

### Glycol use in the plant

Hongyuan reports 0.58 t of glycol per tonne of glyoxal, stable over the reporting period, and the same long-term average
before that [1, p. 47].

- **The tonnes must be solution.** Pure glyoxal needs at least 1.069 t/t (*calculated*), so 0.58 t/t is impossible on
  that basis.
- **Yield:** 427.8 / 580 = **73.8%**, taking pure glycol and exactly 40% strength (**ASSUMED**). Over the 39.5–40.5%
  range it is 72.8–74.7%.
- **Do not use 0.48–0.49 t/t.** The same document gives these values for late 2016. They were too low because recovered
  and leftover glycol went in without being counted [1, pp. 47–48].

### By-product split

The plant's by-products are not published. We take them from the copper–silver run with phosphorus, which has a similar
yield of 77.3% [10, 7:36–8:9]. Its 45% solution held 0.05% glycol, 1.0% formaldehyde and 1.05% glycolaldehyde, with an
acid number of 5. We scale the last three to 400 kg of glyoxal and count the acid as glycolic acid (**ASSUMED**).
Glycol left in the product is set at 5 kg (**ASSUMED**, within the 1.5% limit). CO and CO₂ take the remaining carbon.

| Carbon in 580 kg of glycol | kmol C | Share |
| --- | ---: | ---: |
| Glyoxal, 400 kg | 13.785 | 73.8% |
| CO and CO₂, by difference | 3.978 | 21.3% |
| Glycolaldehyde, 9.3 kg | 0.311 | 1.7% |
| Formaldehyde, 8.9 kg | 0.296 | 1.6% |
| Glycol in the product, 5.0 kg | 0.161 | 0.9% |
| Acids as glycolic acid, 6.0 kg | 0.158 | 0.8% |
| **Total** | **18.689** | **100%** |

### Whole process

The boundary includes the off-gas burner, so the gas leaves as stack gas, after combustion.

| In | kg/t solution | Out | kg/t solution |
| --- | ---: | --- | ---: |
| Ethylene glycol | 580.0 | **40% solution** | **1,000.0** |
| Oxygen used | 396.5 | Carbon dioxide | 188.1 |
| Nitrogen with it | 1,305.9 | Nitrogen | 1,305.9 |
| Make-up water | 286.0 | Water vapour in the stack gas | 69.8 |
| Sodium hydroxide | 3.2 | Sodium glycolate in wastewater | 7.8 |
| **Total** | **2,571.6** | **Total** | **2,571.6** |

**The balance closes by construction**: CO₂, oxygen and make-up water come from the carbon, oxygen and hydrogen balances.
The product holds 400 kg of glyoxal, 585.7 kg of water, 9.3 kg of glycolaldehyde and 5.0 kg of glycol.

**Water before and after the burner** (*calculated*, kg/t solution; sums can differ by 0.1 from rounding):

| Water in the process, before the burner | In | Out |
| --- | ---: | ---: |
| Formed by the reactions | 362.7 | |
| Formed when alkali neutralises the acids | 1.4 | |
| Make-up water | 286.0 | |
| In the 40% solution | | 585.7 |
| **Vapour in the purge, saturated** | | **64.5** |
| **Total** | **650.2** | **650.2** |

| Water in the burner | kg/t solution |
| --- | ---: |
| Vapour arriving with the purge | 64.5 |
| Formed by burning 8.9 kg of formaldehyde, CH₂O + O₂ → CO₂ + H₂O | 5.3 |
| **Vapour in the stack gas** | **69.8** |

- **Saturation applies to the purge, not to the stack gas.** It is taken at 40 °C and 110 kPa (**ASSUMED**; vapour
  pressure 7.38 kPa [18]). The dry purge gas is 49.8 kmol: nitrogen, carbon oxides and formaldehyde.
- **Water formed in the burner is lost up the stack.** It cannot supply the absorber, so the same 5.3 kg appears in both
  the make-up and the stack gas. Over the whole process, 368 kg forms from the glycol: 362.7 + 5.3 kg.

**ASSUMED simplifications:**

- No glyoxal is lost after the reactor, and no excess oxygen leaves.
- All 8.9 kg of formaldehyde leaves with the purge and burns completely. The up to 0.1 kg allowed in the product is
  ignored.
- Carbon monoxide is already CO₂ when it reaches the purge. The burner gets its own dry air, just enough for the
  formaldehyde: 9.5 kg of oxygen and 31.2 kg of nitrogen, both counted in the table. If 47 kg of CO burned there too
  (see [Off-gas](#off-gas)), its air would also bypass the purge. Purge water, stack water and make-up would each fall
  by about 4 kg.
- **No hydrogen forms, so the reference case counts no water from it.** Any hydrogen that did form would burn to water in
  the burner. Each kilogram would take 8.9 kg of water out of the process and add it to the stack gas, and the make-up
  would rise to match. In the silver run below, hydrogen was 0.3% of the reactor gas by weight. At the same ratio to
  glycol, that is about 9 kg of hydrogen and 81 kg of water per tonne of solution, before a small drop in purge water.
  The amount in a plant with promoter is **OPEN**.
- Process air is dry.
- Rinse and regeneration water is not counted. Its amount is **OPEN**.

### Check against a measured gas analysis

One silver run reports the full gas leaving the bed [6, 12:61–13:10]. Feed per hour: 246 parts glycol, 246 water, 456
air and 340 nitrogen. Out: 1,288 parts.

| Carbon leaving the bed | Share of carbon fed (*calculated*) |
| --- | ---: |
| Glyoxal | 59.9% |
| Carbon dioxide | 12.6% |
| Glycolaldehyde | 10.8% |
| Carbon monoxide | 9.3% |
| Formaldehyde | 3.8% |
| Unreacted glycol | 2.1% |
| Acids and 2-hydroxymethyldioxolane | 0.8% |
| **Found** | **99.2%** |

**The published data hold together.** Oxygen closes to 99.4% and hydrogen to 96.7%. Shares in both carbon tables are
rounded. The run had no phosphorus, and its 8.2% glycolaldehyde in the solution [6, 13:30–33] is about nine times our
reference value. That is why the reference case uses a promoter.

### Sensitivity

Each row changes only the glycol use. By-products other than CO and CO₂ stay fixed.

| Case | Yield | Glycol, kg/t | CO₂, kg/t |
| --- | ---: | ---: | ---: |
| **Reference, plant figure** [1, p. 47] | 73.8% | **580** | **188** |
| Silver without phosphorus [6, 13:28–29] | 60% | 713 | 377 |
| Silver with recycle, lowest [9, para. 10] | 64.25% | 666 | 310 |
| Silver with recycle, highest [9, para. 10] | 77.22% | 554 | 151 |
| Silver with phosphorus, laboratory [7, 7:14–18] | 80.1% | 534 | 123 |
| Hongyuan's patent example [5, description p. 5] | 85.5% | 500 | 75 |

**The patent yield is not the plant yield.** Hongyuan's patent claims 85.5%, but its accounts show 73.8%. Use the
accounts. The recycle rows are results of a Russian patent as reported by BASF; we did not read the original.

## Off-gas

**Reference fate: the purge is burned (ASSUMED).** All 188 kg of CO₂ per tonne of solution is process CO₂ from the
glycol. It is fossil if the glycol is. Support fuel is **OPEN**.

If CO and CO₂ split as in the silver run (0.57 to 0.77 mol), the gas before burning holds about 47 kg of CO per tonne of
solution (*calculated*). This is an illustration, not a design value. The plant may burn CO in the recycle loop.

## Energy and utilities

**Electricity: a plant figure exists.** Hongyuan's patent compares versions of a 10,000 t/a unit
[5, description p. 5, Tables 1 and 2]:

| Version | kWh/t product |
| --- | ---: |
| Sieve-plate catalyst support | 1,200 |
| Grid-plate support | 650 |
| Grid plate, and steam spray instead of a hot-oil evaporator | **260** |

Use **260 kWh/t** as a starting point. Take "product" as 40% solution (**ASSUMED**). The last step swaps electric heat
for steam, so it moves energy use as well as saving it. The patent does not give the steam. The present 120,000 t/a
plant may differ.

**Steam: OPEN.** Two numbers set the scale (*calculated*):

- **Heat released** is about 4.3 GJ per tonne of solution: 2.1 GJ from the main reaction and 2.2 GJ from burning the
  carbon that ends as CO and CO₂, including the off-gas burner.
- **Evaporating the glycol** takes about 0.63 GJ/t, using 67.8 kJ/mol [18]. Water fed with it adds to this.

The process releases more heat than it needs for the glycol. But a direct quench gives up that heat below 100 °C, where
it is hard to reuse. A heat exchanger is not a simple fix: in one test its tubes were blocked after ten days
[6, 14:33–39]. How much heat a plant recovers is the main question for the energy model.

**Gas circulation differs widely between catalysts:**

| Run | Inert gas, mol per mol glycol | Gas, Nm³/t | Fan power, kWh/t |
| --- | ---: | ---: | ---: |
| Silver [6, 12:61–64] | 6.2 | 1,300 | 11 |
| Copper and silver [10, 5:60–64] | 20 | 4,190 | 35 |
| Copper [9, para. 106, Table 1] | 26 | 5,360 | 45 |
| Copper, 1970s unit [8, 11:26–29] | 100 | 20,900 | 176 |

*Calculated* for 580 kg of glycol. Fan power is an illustration with **ASSUMED** values: inlet at 40 °C, 20% pressure
rise and 70% efficiency.

## Library interfaces

This brief changes none of these files. On 29 December 2026 no process, `coverage.yaml` entry or `lci/open/` data set
for glyoxal existed.

| Interface | Relation |
| --- | --- |
| `ethylene-glycol-1` | Supplies the feed. The reference plant needs 34,800 t/a, about 9% of its 400,000 t/a |
| `formaldehyde-silver-1` | Closest model for reactor, absorber and burner |
| [`oxalic-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/oxalic-acid-1) | Also oxidises ethylene glycol, but with nitric acid in liquid. **No overlap** |
| [`glutaraldehyde-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/glutaraldehyde-1) | A different dialdehyde from acrolein. It names #1021 as separate. **No overlap** |
| [Propionaldehyde brief](835-propionaldehyde.md) | Leaves glyoxal to this issue |
| `acetaldehyde-1`, `nitric-acid-1` | Feeds of the route not selected |
| [#1022 Glyoxylic acid](https://github.com/ChemE-as-Code/process-library/issues/1022) | Main customer. It should take 40% solution on the basis used here |

## Hazards and emissions

- **Health.** The EU classes glyoxal solutions as suspected of causing genetic defects, harmful if inhaled, irritating
  to skin and eyes, and able to cause skin allergy [19].
- **Flammable gas.** Glycol vapour, oxygen, CO and hydrogen share the loop. The operating window and the loss of inert
  gas are **not assessed**.
- **Toxic gas.** CO and formaldehyde are in the recycle and the purge.
- **Deposits.** Slow cooling formed solids that blocked equipment [6, 13:63–65 and 14:36–39].
- **Emissions.** We found no measured plant emissions. Formaldehyde to air, aldehydes in wastewater and catalyst waste
  are **OPEN**.

## Open points

1. Steam use, heat recovery and support fuel per tonne.
2. Measured by-products and purge gas, including hydrogen, of a silver plant with promoter and recycle.
3. Water-to-glycol ratio and recycle rate in the plant.
4. Effect of CO on a silver catalyst.
5. How the formaldehyde limit of 0.01% is met. The older unit reached only "less than 0.1%" [8, 11:53–54].
6. Loss of glyoxal in finishing. The older unit went from 66% to 61% yield [8, 11:40–60]. The Hongyuan figure should
   include it, because it is based on product.
7. Silver loss. Catalyst life is 90 days in BASF's run [6, 13:28–29] and over 180 days in Hongyuan's patent
   [5, description p. 5].
8. Vapour–liquid data. Glyoxal reacts with water to form hydrates and oligomers, so ideal mixing will not do.

**Next deliverable: a concept-level process folder** with vaporiser, silver bed, quench, absorber, stripper, acid removal,
recycle and burner. Fix glycol use at 580 kg/t, and let the model calculate steam and heat recovery. Compare its power
with 260 kWh/t. Keep copper as a variant.

**Priority: keep P3.** The feed is in the library, and scale, glycol use and power have plant figures.

## Source register

Read on 29 December 2026. Only facts were taken, restated in our own words. No text, table or figure is copied. US patent
text is typically free of copyright, according to the US patent office (USPTO).

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | Hubei Hongyuan Pharmaceutical Technology and Minsheng Securities, [reply to the Shenzhen Stock Exchange's listing inquiry](http://reportdocs.static.szse.cn/UpFiles/rasinfodisc1/202211/RAS_202211_000183644EF28A3FE63750E64753413F.pdf), November 2022, in Chinese | Capacity, output, glycol use | No open licence found, facts only |
| 2 | Hubei Hongyuan Pharmaceutical Technology, [draft prospectus](https://reportdocs.static.szse.cn/UpFiles/rasinfodisc1/202205/RAS_202205_000180DB7A10543FDB821D5759F6763F.pdf), May 2022, in Chinese | Route, catalyst, step order | No open licence found, facts only |
| 3 | BASF, [Glyoxal brochure](https://chemicals.basf.com/dam/jcr:892b8d06-5758-41ab-9bf8-3a1087849174/basf/chemicals/global/intermediates/brochues-for-special-applications/Glyoxal.pdf), 2025 edition. PDF pages | Specification, uses, capacity | Company copyright, facts only |
| 4 | [Supplementary legal opinion (3)](https://pdf.dfcfw.com/pdf/H2_AN202203041550529875_1.pdf) on the Hongyuan listing, March 2022, in Chinese. It quotes a market study by Menet, not read | World output and shares | No open licence found, facts only |
| 5 | Hongyuan, [CN 101643394 A](https://patents.google.com/patent/CN101643394A/zh), glyoxal from ethylene glycol over composite silver, 2010, in Chinese. Pages of the description | Vaporisation, bed, electricity, claimed yield | No open licence found, facts only |
| 6 | Sauer and Hoffmann, BASF, [US 4,511,739](https://patents.google.com/patent/US4511739A/en), Continuous preparation of glyoxal, 16 April 1985 | Silver run with gas analysis, quench | US patent text |
| 7 | Toyoda and others, Mitsui Toatsu, [US 4,555,583](https://patents.google.com/patent/US4555583A/en), Preparation process for glyoxal, 26 November 1985 | Effect of phosphorus on silver | US patent text |
| 8 | Howe and others, Laporte Industries, [US 3,948,997](https://patents.google.com/patent/US3948997A/en), Vapour phase oxidation process, 6 April 1976 | Copper route to finished product, stripping, resin | US patent text |
| 9 | BASF, [EP 4 214 185 B1](https://patents.google.com/patent/EP4214185B1/en), Process for the production of glyoxal, 17 July 2024. Also reports results of RU 2,599,247 | Recycle, effect of CO, copper runs | No open licence, facts only |
| 10 | Sauer and others, BASF, [US 4,503,261](https://patents.google.com/patent/US4503261A/en), Preparation of glyoxal, 5 March 1985 | By-product split, glycolaldehyde problem | US patent text |
| 11 | Lehmann and Lintner, [US 2,599,335](https://patents.google.com/patent/US2599335A/en), Manufacture of glyoxal and polyglyoxal, 3 June 1952 | Acetaldehyde route | US patent text |
| 12 | DREAL Hauts-de-France, [inspection report, WeylChem Lamotte](https://www.georisques.gouv.fr/webappReport/ws/installations/inspection/zzH4bypIacfTxje4jsKL4oOaSaPtZQ9d), visit of 25 September 2024, in French | Acetaldehyde unit in use | French state document, licence not stated in it; facts only |
| 13 | CHEManager, [WeylChem Upgrades French Glyoxal Plant](https://www.chemanager-online.com/en/news/weylchem-upgrades-french-glyoxal-plant), 28 July 2022 | New plant | Publisher copyright, facts only |
| 14 | Ministry of the Environment, Japan, [inventory method 2.B.4.b, glyoxal](https://www.env.go.jp/content/000429697.pdf), in Japanese | Nitrous oxide factor, end of production | Government document, licence not stated in it; facts only |
| 15 | US EPA, [2024 Chemical Data Reporting, public data](https://www.epa.gov/system/files/other-files/2026-04/2024-cdr-public-csv-data.zip), CAS 107-22-2 | US volume | US government data |
| 16 | [40 CFR 98 subpart YY](https://www.ecfr.gov/current/title-40/chapter-I/subchapter-C/part-98/subpart-YY), Caprolactam, Glyoxal, and Glyoxylic Acid Production | Nitrous oxide default, exclusion of the glycol route | US regulation |
| 17 | BASF, [US 8,461,396 B2](https://patents.google.com/patent/US8461396B2/en), Process for purifying aqueous glyoxal solutions, 11 June 2013 | Acid removal with amine | US patent text |
| 18 | `chemicals` 1.5.2, [Python package](https://github.com/CalebBell/chemicals), Caleb Bell and contributors. `MW`; `Hfg` with method `ATCT_G` (Active Thermochemical Tables) for reactions; `Hfl` and `Hfg` with method `CRC` for evaporation of glycol; `iapws95_Psat`. Underlying works not read here | Molar masses, enthalpies, vapour pressure | Package under MIT |
| 19 | Regulation (EC) No 1272/2008, entry for glyoxal, read through [PubChem](https://pubchem.ncbi.nlm.nih.gov/compound/7860#section=GHS-Classification) | Hazard classes | EU law, reuse under Decision 2011/833/EU |

**Set aside, no values used:** Ullmann's *Glyoxal* ([doi:10.1002/14356007.a12_491.pub3](https://doi.org/10.1002/14356007.a12_491.pub3)),
named in the issue. Discovery pointer only, not read.
