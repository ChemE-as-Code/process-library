---
stage: design-brief/v1
issue: 1100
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
    document: 1100-naphthoquinones.md
    issue: 1100
    author: claude
  sha256: 2d2324c7c818a531e90278e104e8c2e9f0ab293c1c5647f36ef6a7bcb857f077
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: 'Product and boundary: 1 t of distilled solid at the plant gate before packing. Capacity,
          hours and site are left open, which the functional unit makes acceptable.'
      feeds:
        state: present
        evidence: 'Material balance and Circulating streams: 2,629.9 kg of naphthalene, 85 t of air and
          30 kg of sodium hydroxide per tonne, with 3.6 t of xylene circulating.'
      product_grade_state:
        state: present
        evidence: 'Product and boundary: 1,4-naphthoquinone as distilled solid of 99.8% by iodometry.
          A dried extract of 96.7% is a second grade, and phthalic acid is the co-product.'
      route:
        state: present
        evidence: 'Routes and demonstrated scale: fixed-bed air oxidation of naphthalene over vanadium
          catalyst at high conversion, then water wash, xylene extraction and distillation.'
      boundary:
        state: present
        evidence: 'Product and boundary: naphthalene evaporation to distillation, phthalic acid crystallisation
          and vent treatment. Feed supply, acid dehydration, packing, final wastewater treatment and anthraquinone
          are outside.'
      assumptions:
        state: present
        evidence: Labels as assumed the still recovery carried over to 96.7% crude, unexplained naphthalene
          burning to CO2, dry air, and blower rise and efficiency.
      comparison:
        state: present
        evidence: 'Checks: NQ to phthalic anhydride of 0.556, 0.551 and 0.450 mol/mol in three patents.
          Sensitivity compares naphthalene demand of 2,445 to 2,854 kg/t across operating points.'
      target:
        state: present
        evidence: 'Next deliverable: a block flow diagram and steady-state mass balance reproducing the
          reactor test and the washing-run gas, then a heat balance of reactor and wash.'
    consistency:
      confirmed: true
      evidence: 'The eight items agree. Recomputed: 96.08% still recovery, 1,038.7 and 1,074.1 kg of NQ,
        2,630 kg of naphthalene, 1,808 kg of phthalic anhydride, the 136.8 kg residual and its maleic
        share, the reactor table, air and oxygen use, water in the washed gas, the three gas ratios and
        all sensitivity rows. The disagreement of the third gas is disclosed. The 40 kt/a and crude dehydration
        step of phthalic-anhydride-1 match.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [12] (industrial production from 1973 with the producer''s own high-selectivity
        catalyst, CAS 130-15-4, and a sold grade of at least 95.0%, which is indeed below the 96.7% crude);
        [13] (naphthalene oxidation named as the source of its naphthoquinone, April 2021); [16] (water
        vapour pressure of 16.53 kPa at 56 °C reproduced with that package version); the USPTO page supports
        the copyright statement. Nothing read contradicts the brief.'
    open:
    - 'The brief asks that the unexplained naphthalene, the gas composition, the reactor and wash heat
      balance and the naphthalene source be settled before a process ID is proposed. Needed: those results,
      or a person''s decision to open the process with them as stated assumptions.'
    - 'Almost every quantitative source could not be read. The twelve patents [1] to [11] and [14] all
      returned a host rate limit, and they carry essentially the whole brief: the reactor test (97.8%
      conversion, 33.1 and 59.5 mol%, 40 g/Nm3, 2,500/h, 400 C) from [1], the gas composition and washing
      run from [2], the wash and extraction recovery of 96.7% and the liquor recycle from [3], the distillation
      recovery and grades from [4], and the variant, cerium and dichromate routes from [5] to [11]. The
      EPA reporting link [15] returned only its landing page, not the data, so the 40.0, 16.0, 49.0 and
      24.0 t figures are unread, and the two regulations [17] and [18] (waste codes and workplace limits)
      are excluded by robots rules. Needed: a person reads [1], [2], [3] and [4] at the cited columns
      and confirms the yields and recoveries the balance is built on, then [15].'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Plant capacity and present operating data of the Japanese producer.
    - Explosive limits of the 0.70 vol% naphthalene feed gas and the nitric acid step, for the hazard
      study.
    - Sulfate and maleate purge, xylene loss and allocation between the quinone and the larger co-product.
---
# Naphthoquinones: 1,4-naphthoquinone from naphthalene

**Unreviewed discovery brief for [#1100](https://github.com/ChemE-as-Code/process-library/issues/1100)**
under tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174), priority P3. No
process ID is reserved and `coverage.yaml` is unchanged. Calculation maturity and review: **not assessed**.

**Choice:** the isomer is **1,4-naphthoquinone** (NQ), made by oxidising naphthalene with air over a
vanadium catalyst and isolated as a purified solid. Dye and anthraquinone chemistry lie outside.

**Main findings**

- **The route is in commercial use.** One Japanese producer states industrial production since 1973
  [12] and today describes naphthalene oxidation as the source of its naphthoquinone [13].
- **That producer's own patents cover every step**: reactor [1], gas washing [2], extraction [3] and
  distillation [4]. The gas compositions in [1] and [2] agree;
  a third gas, in [3], holds more phthalic anhydride per NQ and does not, see [Checks](#checks).
- **Phthalic anhydride is the larger product.** 1 t of purified NQ comes with 1.81 t of phthalic
  anhydride and needs 2.63 t of naphthalene (*calculated*).
- **The library has no naphthalene producer** (#1098). That is the main missing link.
- **Still OPEN:** plant capacity, heat and steam data, solvent loss and the salt purge.

Labels: *calculated* is our arithmetic, **ASSUMED** is our estimate, **OPEN** has no source yet.
Numbers in brackets refer to the [source register](#source-register). Patents are cited as column:line.

## Product and boundary

| Item | Proposal |
| --- | --- |
| Product | 1,4-Naphthoquinone (1,4-naphthalenedione), CAS 130-15-4, C10H6O2, 158.156 g/mol *calculated* |
| Reference grade | Distilled solid, 99.8% by iodometry [4, 8:53–55] |
| Second gate | Dried extract, 96.7% [3, 7:5–8]. The producer's published minimum purity [12] is below this, so the undistilled grade is also **ASSUMED** saleable |
| Functional unit | 1 t of the distilled solid at the plant gate, before packing |
| Co-product | Phthalic acid crystals, counted as phthalic anhydride |
| Capacity, hours, site | **OPEN** |

**Why the 1,4-isomer.** The scope note on #1100 says it is the only isomer made industrially, and
every industrial source read here [1–4, 12, 13] concerns it. The 1,2- and 2,6-isomers have no route here.

**Isolated product or dye step?** NQ is an intermediate for dyes and agricultural chemicals
[5, 1:51–53]. It can also stay in the solvent and go straight to anthraquinone [3, 5:64–67]. The two cases need separate boundaries:

| Inside | Outside |
| --- | --- |
| Naphthalene evaporation, air blower, reactor with heat removal, gas cooling, water wash, acid neutralisation, extraction, solvent recovery, distillation, phthalic acid crystallisation, vent treatment | Naphthalene supply, phthalic acid dehydration to anhydride, final wastewater treatment, packing |
| | Reaction with butadiene and oxidation to anthraquinone; dyes ([brief 871](871-disperse-blue-20.md)); chlorinated, nitrated and methylated naphthoquinones |

**Alternative boundary.** Bayer reacts NQ with butadiene without isolating it, in the presence of naphthalene, then
separates naphthalene and phthalic anhydride [8, abstract]. This removes the wash, the extraction
and the product still. It belongs to the uncovered naphthalene variant of anthraquinone, not here.

## Routes and demonstrated scale

| Route | Reported result | Demonstrated scale | Decision |
| --- | --- | --- | --- |
| **Naphthalene + air, V₂O₅ with potassium sulfate and pyrosulfate on silica, fixed bed** | 97.8% conversion; 33.1 mol% NQ, 59.5 mol% phthalic anhydride [1, 5:55–60] | **Commercial** since 1973 [12]. Data: 1 L tube [1, 5:50–57]; continuous washing for 2,200 h [2, 5:43–44] | **Reference** |
| Same reaction, lower conversion, naphthalene recovered from the gas | 25–50% to NQ, 20–40% to phthalic anhydride, 15–55% unchanged [6, 2:62–66]; 46 g NQ and 32 g anhydride per 100 g naphthalene fed [7, 6:11–13] | Laboratory reactor with 1.65 kg of catalyst [7, 6:2–6]. Bayer mentions large-scale production by a Ciba-type process without giving a size [9, 1:32–35] | *Variant*: more NQ per tonne of feed, but a naphthalene recovery loop |
| Naphthalene + cerium(IV) in methanesulfonic acid, oxidant renewed in an electrolysis cell | 91% yield at 98% conversion [10, 7:12–16] | Pilot; the same patent says no one had made this type of process a commercial success [10, 1:38–44] | Not selected: chlorinated solvent, no commercial plant shown |
| Naphthalene + sodium dichromate and sulfuric acid | Upward of 40% yield [11, 1:29–31] | No plant size found | *Rejected*: chromium waste, see the minimum below |
| Naphthalene + hydrogen peroxide with boric acid, liquid phase | No yield taken | Named as a known method only [4, 1:11–16] | Not selected: no data |
| 2-Methylnaphthalene + chromic oxide or dichromate | Gives **2-methyl**-1,4-naphthoquinone (menadione), not NQ | Called a known industrial process [14, 1:19–24] | Outside: another product |

**Dichromate minimum.** Naphthalene releases six electrons on oxidation to NQ, and one dichromate ion accepts six on
reduction to chromium(III). The stoichiometric minimum is therefore one mole per mole: 261.97 ÷ 158.156 = 1.66 kg of
anhydrous sodium dichromate per kg of NQ, leaving 2 × 51.996 ÷ 158.156 = 0.66 kg of chromium as chromium(III)
(*calculated*). The real consumption is higher by whatever side oxidation takes. It is **OPEN**: [11] gives a yield on
naphthalene, but neither the dichromate used at that yield nor the fate of the other naphthalene, so the yield cannot be
turned into a dichromate demand.

**Why the high-conversion fixed bed.** It has the commercial evidence, and data for all steps from
one company. Only 2.2% of the naphthalene is left, so no recovery loop is drawn. The price is
more phthalic anhydride, because NQ itself oxidises further to it [1, 1:28–32].

**Market size.** US companies reported 40.0 t in 2023, 16.0 t in 2022, 49.0 t in 2021 and 24.0 t in 2020
to EPA. The one reporting site was an importer [15] (converted from pounds). This is not production and says
nothing about the route. A capacity for the Japanese plant was not found: **OPEN**.

## Reference process

1. **React.** Naphthalene in air at 40 g/Nm³, space velocity 2,500 h⁻¹, tube surroundings at 400 °C
   [1, 5:52–57]. The feed is 0.70 vol% naphthalene (*calculated*, 40 ÷ 128.174 × 22.414 ÷ 1,000).
2. **Cool.** The gas passes a heat-exchanging boiler and a cooler to 180–300 °C [2, 3:6–9].
3. **Wash.** Circulating mother liquor at 50–60 °C catches NQ and phthalic anhydride, which turns into
   phthalic acid. Fine phthalic acid crystals are added to stop scale [2, 5:18–32]. Without them the
   run became impractical, with 50–200 mm of scale [2, 6:10–27].
4. **Neutralise.** Sodium hydroxide brings the liquor to pH 1.9, for sulfuric and maleic acid only
   [3, 6:60–63]. Strong acid makes NQ polymerise when hot.
5. **Extract.** At 85 °C the phthalic acid dissolves and xylene takes up the NQ in counter-current.
   The extract is washed with hot water and dried at 70 °C and 60 Torr [3, 7:1–8].
6. **Crystallise phthalic acid.** The water phase is cooled to 40 °C and filtered, and the liquor returns
   to the wash [3, 7:9–14].
7. **Purify.** The NQ solution in *o*-xylene is stirred with a little nitric acid at 60 °C, the solvent
   is removed, and NQ is distilled at 130–132 °C and 2–4 mmHg [4, 8:36–52].

## Material balance

**Basis:** 1,000 kg of distilled product at 99.8% = 998.0 kg NQ.

| Step | Calculation | Result |
| --- | --- | ---: |
| Distillation recovery of NQ | 905 g × 0.998 ÷ (1,000 g × 0.94) [4, 8:45–55]; the patent prints 96.2%. **ASSUMED** to hold for the 96.7% crude, see [Crude purity](#crude-purity) | 96.08% |
| NQ in the crude | 998.0 ÷ 0.9608 | 1,038.7 kg |
| Wash and extraction recovery, combined | 2.4 parts at 96.7% purity from 2.4 parts in the gas before the wash: 2.4 × 0.967 ÷ 2.4 [3, 6:64–66; 7:7–8] | 96.7% |
| Crude to the still | 1,038.7 ÷ 0.967 purity [3, 7:7–8] | 1,074.1 kg |
| NQ in the reactor gas | 1,038.7 ÷ 0.967 recovery | 1,074.1 kg |
| Naphthalene feed | 1,074.1 ÷ 158.156 ÷ 0.331 × 128.174 | 2,629.9 kg |

Selectivity to NQ is 33.1 ÷ 97.8 = 33.8 mol%, and to phthalic anhydride 59.5 ÷ 97.8 = 60.8 mol%.

**What the patent accounts for.** Yields [1, 5:57–60] applied to the 2,629.9 kg of naphthalene:

| Fate of naphthalene | mol% | kg naphthalene |
| --- | ---: | ---: |
| To NQ | 33.1 | 870.5 |
| To phthalic anhydride | 59.5 | 1,564.8 |
| Unreacted | 2.2 | 57.9 |
| **Residual, not reported** | **5.2** | **136.8** |

The gas analysis in [2, 5:12–17] has 0.02 part of maleic anhydride per part of NQ. That explains 28.1 kg
of the residual. The other 108.7 kg (4.1 mol%) is **OPEN**; for the oxygen and water lines below it is
**ASSUMED** to burn to CO₂. Carbon monoxide, benzoic acid and tar would be part of it.

```
C10H8 + 1.5 O2  →  C10H6O2 + H2O                    1,4-naphthoquinone
C10H8 + 4.5 O2  →  C8H4O3 + 2 CO2 + 2 H2O           phthalic anhydride
C10H8 + 9 O2    →  C4H2O3 + 6 CO2 + 3 H2O           maleic anhydride
C10H8 + 12 O2   →  10 CO2 + 4 H2O                   combustion
```

| Reactor, kg per t of product | In | Out |
| --- | ---: | ---: |
| Naphthalene | 2,629.9 | 57.9 |
| Oxygen consumed | 2,472.5 | — |
| 1,4-Naphthoquinone | — | 1,074.1 |
| Phthalic anhydride | — | 1,808.3 |
| Maleic anhydride | — | 21.5 |
| Carbon dioxide | — | 1,505.5 |
| Water | — | 635.2 |
| **Total** | **5,102.4** | **5,102.5** |

This table closes **by construction**, because the residual was assigned to CO₂. The 0.1 kg is rounding.
The real test is the 136.8 kg above.

| Separation, kg per t of product | Amount | Fate |
| --- | ---: | --- |
| Phthalic acid formed in the wash | 2,028.2 | 1,808.3 kg anhydride plus 219.9 kg water |
| NQ lost in wash and extraction | 35.4 | Washed gas, resin and water loop; split **OPEN** |
| Crude from extraction to the still, 96.7% NQ | 1,074.1 | 1,038.7 kg NQ and 35.4 kg other matter |
| Distilled product | 1,000.0 | 998.0 kg NQ and 2.0 kg impurity |
| Still residue and losses | 74.1 | 40.7 kg NQ equivalent, 33.4 kg other matter |

The 96.7% covers the wash and the extraction together, because [3, Example 2] starts from the gas. No separate
wash loss is added. The patent gives NQ to two figures, so this recovery is uncertain by about 2 points for each
rounded 2.4 (half a unit in the last digit). Phthalic acid recovery is **OPEN**. Its upper limit
is the amount formed in the wash: 2,028.2 kg of phthalic acid per tonne of product, equivalent to 1,808.3 kg of phthalic
anhydride.

The crude weighs as much as the NQ in the gas because [3] reports 2.4 parts for both. The two 35.4 kg entries are
equal for the same reason: one is NQ lost, the other is foreign matter in the crude. How much of that matter is
degraded NQ, and how much is phthalic acid, benzoic acid or water, is **OPEN**.

### Crude purity

The extraction and distillation data come from different patents, with different crudes. The balance needs one crude, and uses
the 96.7% one because that is what the extraction step delivers.

| For the same 1,038.7 kg of NQ | Balance: crude of [3, Example 2] | Still charge of [4, Example 5] | Difference |
| --- | ---: | ---: | ---: |
| NQ content | 96.7% | 94% | |
| Crude, kg | 1,074.1 | 1,105.0 | **30.9** |
| Matter other than NQ, kg | 35.4 | 66.3 | **30.9** |
| Still residue and losses, kg | 74.1 | 105.0 | **30.9** |

- **The 30.9 kg is all foreign matter, not NQ.** Nothing in this balance adds it between extraction and still, so it is not a stream of this
  process and is left out.
- **Naphthalene and phthalic anhydride do not change**, because the still recovery is counted on NQ and not on crude mass.
- **What it may be.** The 94% crude of [4, Example 1] holds 3% water; without it the purity is 94 ÷ 97 = 96.9%, close to [3].
  For the crude of Example 5, [4] names no water, only small amounts of acids and polycondensed impurities. The cause is **OPEN**.
- **What is assumed.** The 96.08% was measured on 94% crude and carried over. [4, Example 8] gets
  758 × 0.998 ÷ (800 × 0.96) = 98.5% from a 96.0% crude, but after an extra bicarbonate wash whose NQ loss is not given.
  The reference may therefore be cautious; see [Sensitivity](#sensitivity).

### Circulating and utility streams

| Stream, per t of product | Calculation | Value |
| --- | --- | ---: |
| Air | 2,629.9 ÷ 0.040 = 65,700 Nm³, at 1.292 kg/Nm³ | 85 t |
| Oxygen used | 2,472.5 ÷ (65,747 × 0.2095 ÷ 22.414 × 31.998) | 12.6% of supply |
| Mother liquor and crystal slurry | (38 + 4) parts per part of NQ [2, 5:23–30] × 1.074 | 45 t |
| Xylene circulated | 8.0 ÷ 2.4 parts [3, 7:3–8] × 1,074.1 | 3.6 t |
| Sodium hydroxide | For SO₃ (2 eq) and maleic acid (1 eq), 0.02 part each per part of NQ [2, 5:12–17] | 30 kg |
| Blower power, illustration | 50 kPa rise and 70% efficiency, both **ASSUMED** | 1.2 MWh |
| Water vapour in the washed gas, illustration | See below; gas saturated at 56 °C, 101.3 kPa (**ASSUMED**) | 10 t |

- **Air** is taken as dry with 20.95% oxygen and 28.96 g/mol (**ASSUMED**).
- **Blower:** 1.005 kJ/kg/K × 298.15 K ÷ 0.7 × (1.4935^(2/7) − 1) = 52.0 kJ/kg, times 85.0 t. The catalyst alone
  takes 255 mmHg, or 34 kPa [1, 5:62–64]. The rest of the 50 kPa is for coolers and the wash.
- **Washed gas:** water has a vapour pressure of 16.53 kPa at 56 °C [16], so 0.163 of the gas is water. With 77.2 parts of dry gas per
  part of NQ this is 77.2 ÷ 28.96 × 0.163 ÷ 0.837 × 18.015 = 9.4 parts. Only 0.6 t of it is water of reaction.
  The wash may therefore need make-up water; the heat balance that decides this is **OPEN**.
- **Salts.** The neutralised sulfate and maleate build up in the closed liquor loop. The purge is **OPEN**.
- **OPEN utilities:** reactor heat and steam raised, steam for the extraction heating and solvent
  evaporation, cooling, vacuum, vent incineration, xylene make-up, nitric acid and catalyst life.

### Checks

**Gas composition.** Three patents of the same company give the gas before the wash. Two agree, the third does not:

| Quantity | Reactor test [1, 5:52–60] | Washing run [2, 5:11–18] | Extraction example [3, 6:64–66] |
| --- | ---: | ---: | ---: |
| NQ per phthalic anhydride, mol/mol | 33.1 ÷ 59.5 = 0.556 | (1.0 ÷ 158.156) ÷ (1.7 ÷ 148.117) = 0.551 | (2.4 ÷ 158.156) ÷ (5.0 ÷ 148.117) = **0.450** |
| Gas per part of NQ | 2.448 naphthalene + 79.1 air = 81.6 | 80 | Not given |

The second row takes 2.448 = 128.174 ÷ 158.156 ÷ 0.331 and the air at 40 g/Nm³. Rounding of the 1.0 and 1.7 allows about 5% and 3%.
The unreacted naphthalene differs: 0.054 part predicted against 0.02 reported.

The third gas is outside the rounding of its own figures, about 2% and 1%. [3] does not name its catalyst or conversion, so
the cause is **OPEN**. The reactor yields of [1] are therefore one operating point, not a fixed property of the route.

**Slurry composition.** Two washed slurries hold still less NQ per phthalic acid: (10.5 ÷ 158.156) ÷ (27.5 ÷ 166.132) = 0.401 mol/mol
in [5, 7:46–48] and (1.4 ÷ 158.156) ÷ (3.9 ÷ 166.132) = 0.377 in [3, Reference 1, 6:42–43]. Neither patent gives the gas that
made its slurry. These ratios therefore neither confirm nor contradict the 96.7% recovery.

**Catalyst output.** 2,500 × 0.040 × 0.331 × 158.156 ÷ 128.174 = 40.8 g of NQ per litre of catalyst and hour. Bayer claims about 40 g/L/h
for its own fixed bed [9, 5:4–8].

### Sensitivity

One input is changed at a time, per t of distilled product:

| Case | Naphthalene, kg | Phthalic anhydride, kg |
| --- | ---: | ---: |
| **Reference** | **2,630** | **1,808** |
| Best reactor test, 35.6% NQ and 54.1% anhydride [1, 4:39–43] | 2,445 | 1,529 |
| Pellets without a hole, 30.5% and 61.2% [1, 6:3–10] | 2,854 | 2,018 |
| A further 6% of the NQ leaves with the washed gas, on top of the 96.7% recovery (13 g of 215 g in a different washer [6, 6:5–8, 43–48]) | 2,798 | 1,924 |
| Distillation without nitric acid, 852 g at 99.5% [4, 7:10–13] | 2,802 | 1,927 |
| Distillation recovery of 98.5% [4, Example 8], loss in its bicarbonate wash not counted | 2,565 | 1,764 |
| **Undistilled grade**, 1 t at 96.7% | 2,448 | 1,683 |

**Co-product ratio.** The third gas [3, 6:64–66] has 5.0 ÷ 2.4 = 2.08 kg of phthalic anhydride per kg of NQ, against 1,808.3 ÷ 1,074.1 = 1.68
in the reference case. With that gas and the same recoveries, 1 t of product would come with 1,074.1 × 5.0 ÷ 2.4 = 2,238 kg of
anhydride, 24% more. Its naphthalene demand is **OPEN**, because [3] gives no conversion or yield.

## By-products

- **Phthalic acid** is the main one. In the library, `phthalic-anhydride-1` already heats its crude to dehydrate
  phthalic acid, then distils it, so it is the natural destination. A plant making 1,000 t/a of NQ (**ASSUMED**)
  would send 1.8 kt/a of anhydride, 4.5% of that entry's 40 kt/a. Whether its columns tolerate
  traces of NQ and naphthalene is **OPEN**.
- **US waste codes.** Distillation light ends and bottoms from making phthalic anhydride *from
  naphthalene* are listed as K023 and K024; the *o*-xylene route has K093 and K094 [17]. Mixing
  the streams needs a check of the codes.
- **Allocation.** The co-product outweighs the product 1.8 to 1. A later inventory must state how
  it divides the burden and should show substitution by *o*-xylene-based anhydride as a second case.
- **Vent gas** carries the unreacted naphthalene, traces of NQ, carbon oxides and water. It needs treatment inside the boundary.
- **Resin and still residue** go to incineration (**ASSUMED**).

## Library links

Searched on 2026-12-30 in `coverage.yaml`, `chemicals/`, `lci/`, `processes/` and `docs/discovery/`.

| Item | Finding |
| --- | --- |
| Naphthoquinone | No process, registry slug or inventory |
| **Naphthalene** | Registry slug, no producer. It would come from coal tar or petroleum aromatics, #1098. `btx-1` has no naphthalene stream. `coke-oven-1` sells crude tar only *carried as* naphthalene, which is a modelling stand-in and not a supply. `1-naphthol-1` and `2-naphthol-1` wait for the same feed |
| Naphthalene grade | Crude feed brings sulfur, usually below 1% [3, 5:14–16], which ends as sulfuric acid in the wash. #1098 should state sulfur for each grade |
| `anthraquinone-1` | Uses phthalic anhydride and benzene. The naphthalene route is an uncovered variant in `coverage.yaml`; it needs at least 158.156 ÷ 208.216 = 0.76 kg of NQ per kg. This brief could supply it but does not close it |
| `phthalic-anhydride-1` | Takes the co-product, see above. Its naphthalene variant is a different, full oxidation and stays uncovered |
| [Benzoquinone, brief 745](745-benzoquinone.md) | Also a *p*-quinone, but a batch liquid-phase oxidation of hydroquinone. No shared step |
| [1-Aminoanthraquinone, brief 850](850-1-aminoanthraquinone.md) | Rejects a route by a nitrated NQ. No link |
| [Naphthoquinone dyes, brief 871](871-disperse-blue-20.md) | That dye does not start from NQ. No link |

## Hazards

**Not assessed.** Points to carry into a study:

- **Flammable feed gas.** The feed is 0.70 vol% naphthalene in air. Its distance to the lower explosive limit
  at inlet temperature is **OPEN** and is the first safety question.
- **Unstable product.** Hot NQ polymerises, faster with acids and hydroquinone-type impurities. The still is
  kept below 160 °C, better below 150 °C [4, 4:32–39].
- **Irritation.** NQ irritates the skin, and clearing scale by hand is called quite difficult [2, 3:44–47]. The
  washed gas also carries strong irritants [6, 5:22–24].
- **Nitric acid with xylene and quinone.** A small amount is used at 60 °C. Nitration and heating of leftover acid in the still are **OPEN**.
- **US rules.** Discarded NQ is hazardous waste U166 [17]. Workplace limits are 10 ppm for naphthalene, 2 ppm for
  phthalic anhydride and 0.25 ppm for maleic anhydride [18]. That table has no entry for NQ.
- Dust explosion, molten-salt cooling and aquatic toxicity are **OPEN**.

## Open points

1. Plant capacity and present operating data of the commercial producer.
2. Fate of the 4.1 mol% of naphthalene not explained, with the CO share.
3. The gas composition of the plant: why [3] has more phthalic anhydride per NQ than [1] and [2]. Also how the combined
   wash and extraction loss splits between washed gas, resin and water loop.
4. Reactor heat, steam export and the wash tower's heat and water balance.
5. Purge of sulfate and maleate, xylene loss, vent treatment.
6. Phthalic acid recovery and purity. Also the make-up of the crude, and the still recovery measured on the 96.7% crude.
7. Explosive limits of the feed gas.
8. Naphthalene source and grade, with #1098.

## Next deliverable

After review: a block flow diagram and a steady-state mass balance that reproduce the reactor test
[1, 5:50–60] and the gas of [2, 5:11–18], then a heat balance of reactor and wash. Settle points 2 to 4 and the
naphthalene source before proposing a process ID.

## Source register

Read on 2026-12-30. Facts only, in our own words; no text, table or figure is copied. For US patents the
[USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) say that text and drawings are
typically free of copyright unless the document says otherwise. Free access to a patent gives no freedom to
operate. Line numbers come from the page scans and may be off by one.

| # | Source | Used for | Reuse |
| ---: | --- | --- | --- |
| 1 | Kawasaki Kasei Chemicals, [US 4,840,932, Catalyst for producing 1,4-naphthoquinone](https://patents.google.com/patent/US4840932A/en), 1989 | Reactor data, Examples 1 and 3 and their references | US patent |
| 2 | Kawasaki Kasei Chemicals, [US 4,277,257, Process for preventing scale deposition](https://patents.google.com/patent/US4277257A/en), 1981 | Gas composition, washing run | US patent |
| 3 | Kawasaki Kasei Chemicals, [US 4,202,828, Process for separation of naphthoquinone and phthalic acid](https://patents.google.com/patent/US4202828A/en), 1980 | Gas composition, wash and extraction recovery, liquor recycle (Example 2); slurry composition (Reference 1) | US patent |
| 4 | Kawasaki Kasei Chemicals, [US 4,257,851, Purification of naphthoquinone](https://patents.google.com/patent/US4257851A/en), 1981 | Distillation, Examples 1, 5 and 8 | US patent |
| 5 | Kawasaki Kasei Chemicals, [US 5,153,339, Process for separation of naphthoquinone and phthalic acid](https://patents.google.com/patent/US5153339A/en), 1992 | Uses; slurry composition | US patent |
| 6 | Ciba and Schweizerische Teerindustrie, [US 3,379,741, Process for obtaining naphthoquinone](https://patents.google.com/patent/US3379741A/en), 1968 | Low-conversion variant, gas losses | US patent |
| 7 | Ciba, [US 3,402,187, Process for the preparation of naphthoquinone by catalytic gas-phase oxidation](https://patents.google.com/patent/US3402187A/en), 1968 | Example 9 | US patent |
| 8 | Bayer, [US 3,870,730, Production of anthraquinone from naphthalene](https://patents.google.com/patent/US3870730A/en), 1975 | Alternative boundary | US patent; no number used |
| 9 | Bayer, [US 3,897,464, Oxidation of naphthalene to 1,4-naphthoquinone and phthalic anhydride](https://patents.google.com/patent/US3897464A/en), 1975 | Large-scale remark, catalyst output | US patent |
| 10 | Hydro-Québec, [US 5,296,107, Indirect cerium medicated electrosynthesis](https://patents.google.com/patent/US5296107A/en), 1994 | Cerium route | US patent |
| 11 | Velsicol, [US 2,402,226, Method for the production of alpha-naphthoquinones](https://patents.google.com/patent/US2402226A/en), 1946 | Dichromate route, yield only | US patent |
| 12 | Air Water Performance Chemical, [Naphthoquinone product page](https://www.awpc.co.jp/service/products/functionalmaterial/naphthoquinone/) (Japanese), undated | Start of industrial production, sold grade | All rights reserved; the date is restated as a fact, the specification is not reproduced |
| 13 | Air Water, [Start of a quinone plant at Kawasaki Kasei Chemicals](https://www.awi.co.jp/ja/business/news/news-959375541663186484.html) (Japanese), April 2021 | Route in present use | No open licence; qualitative only |
| 14 | Kuraray, [US 5,637,741, Process for producing 2-methyl-1,4-naphthoquinone](https://patents.google.com/patent/US5637741A/en), 1997 | Menadione, excluded | US patent; no number used |
| 15 | US EPA, [2024 Chemical Data Reporting public data](https://www.epa.gov/chemical-data-reporting/access-cdr-data), national and site files, CAS 130-15-4 | US volumes; 1 lb = 0.45359237 kg | US Government work |
| 16 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, `iapws95_Psat` (IAPWS-95, Wagner and Pruß 2002, not read here) | Vapour pressure of water | MIT |
| 17 | [40 CFR 261.33](https://www.ecfr.gov/current/title-40/section-261.33), U166, and [40 CFR 302.4](https://www.ecfr.gov/current/title-40/section-302.4), K023, K024, K093, K094 | Waste codes | US Government work |
| 18 | [29 CFR 1910.1000, Table Z-1](https://www.ecfr.gov/current/title-29/section-1910.1000) | Workplace limits | US Government work |

Molar masses use the IUPAC 2021 abridged atomic weights, as the library registry does.

Pointer only, not accessed: [Naphthoquinones, Ullmann's Encyclopedia of Industrial
Chemistry](https://doi.org/10.1002/14356007.a17_067), known here through the scope note on #1100.
