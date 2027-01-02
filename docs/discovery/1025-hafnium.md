---
stage: design-brief/v1
issue: 1025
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
    document: 1025-hafnium.md
    issue: 1025
    author: claude
  sha256: 1dddc9ef3dec80370454dc5a39141c93847cf0a2a4f2600435fe9e50762f3a0a
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: 'Functional unit is 1 kg of magnesium-reduced hafnium sponge at the plant gate, counting
          all its metal as hafnium, as #792 does; world output is put at about 71 t for 2016 with current
          production OPEN, and Jarrie''s permit limits (40 t/a electrolytic Hf, 2,200 t/a Zr) are given
          as upper bounds, not output.'
      feeds:
        state: present
        evidence: 'Screening inventory per kg of hafnium metal gives both columns: 155 kg zircon sand,
          232 kg chlorine, 38.7 kg carbon, 0.53 kg magnesium and the 1951 reagent figures on the MIBK
          route, against 59.9 kg zirconia, 68.3 kg chlorine and 9.6 kg carbon on the Jarrie stoichiometric
          floor; electricity, steam and gas are OPEN on both.'
      product_grade_state:
        state: present
        evidence: 'Reference sponge is medium grade: Hf+Zr at least 99.5 %, Zr below 1.5 %, hafnium alone
          about 98.0 % by difference, oxygen 1,000 ppm nominal, with guaranteed limits OPEN and the 4.5
          % reactor-use figure explicitly separated as historical.'
      route:
        state: present
        evidence: 'Choice is stated: MIBK-thiocyanate extraction with magnesium reduction, as in #792,
          because it has open column flows and an open reduction run; extractive distillation in KCl-AlCl3
          at Jarrie is named the alternative to develop if operating data appear.'
      boundary:
        state: present
        evidence: No In/Inside/Out section; the boundary is locatable from the functional unit (sponge
          at the plant gate), the inventory's out-lines (mixed tetrachlorides, SiCl4, CO/CO2, MgCl2, effluent)
          and the statements that the zirconia fed at Jarrie is made upstream and that the whole joint
          chlorination and separation sit inside before allocation.
      assumptions:
        state: present
        evidence: 'ASSUMED: 2.25 % Hf in Hf+Zr as the midpoint of the sourced 2-2.5 % band, which fixes
          43.4 kg of zirconium per kg of hafnium and the whole Jarrie floor; 100 % recovery and no excess
          on that floor are stated as a floor, not an estimate.'
      comparison:
        state: present
        evidence: The two inventory columns are put side by side per kg of hafnium with an explicit warning
          that they do not compare the routes, and the 35 t French output estimate is checked against
          the 40 t/a Jarrie permit (88 %); the patent's stated feed compositions are recomputed from the
          products and agree within 4 %.
      target:
        state: present
        evidence: 'A next output is named but handed to another issue and to a person: close #1025 in
          favour of #792 and draw one plant for zirconium and hafnium under #1270, with the open background
          record used meanwhile. Nothing is to be produced under #1025 itself.'
    consistency:
      confirmed: true
      evidence: 'Re-ran the published script''s arithmetic: at 2.25 % Hf, 0.9775/0.0225 = 43.4 kg Zr per
        kg Hf, and 3 MO2 + 5 C + 6 Cl2 -> 3 MCl4 + 4 CO + CO2 gives 59.9 kg oxides, 68.3 kg chlorine and
        9.6 kg carbon in against 112.8 kg tetrachlorides, 18.0 kg CO and 7.1 kg CO2 out, both totalling
        137.8 kg; the 2.0 and 2.5 % ends give 67.4/77.0 and 53.9/61.4 kg as printed. 4x96485/3600/178.49
        = 601 Ah/kg and 0.60 kWh/kg per volt, chlorine from electrolysis 0.79 kg/kg. Recomputing patent
        example 2 from the two product streams gives a 2.19 % hafnium feed and 99.9 % of the hafnium to
        the rich stream, matching the table. 35/40 = 88 %. The eight items agree: the recommendation not
        to open a process, the shared functional unit with #792 and the refusal to choose an allocation
        are consistent with each other.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [1] imports, prices and exporters; [3] about 71 t world, 35 t France, 3 %
        China, 61 % and 11 % uses, from a cited company presentation; [5] industrial methods and about
        90 stages; [6] the 50:1 ratio and MIBK–thiocyanate at Albany; [7], [8], [12] and [13] grades;
        [9] extraction as the only US method and distillation in France; [10] below 100 ppm Hf; [11] 320
        kg/a. [4] supports the 4.5 % limit and examples 4 and 5, but differs on one rate in example 2.
        Not read: [2] (host not reachable), behind the whole Jarrie column. For [14] only the catalogue
        page was read, not page 101. The MIBK column matches the #792 figures checked there.'
    open:
    - 'The brief recommends against a separate hafnium process and leaves the decision to a person (''close
      #1025 in favour of #792, and draw one plant for zirconium and hafnium under #1270''). Until that
      decision is taken, the phase-2 scope belongs to #792/#1270 and not to this brief; a person''s ruling
      on closure, or an explicit scope for #1025 itself, is needed.'
    - 'Allocation between zirconium, hafnium, SiCl4 and MgCl2 is deliberately not chosen here, and the
      brief requires whatever is chosen to be the same for #792 and #1270 or the joint burden is double-counted
      or lost; that common basis has to be agreed before either entry is built.'
    - '[2], the Jarrie notice, could not be read (host not reachable) and carries the site permits, the
      2–2.5 % Hf in the tetrachloride, the zirconia feed and the chlorination stoichiometry, so the Jarrie
      inventory column is unverified; page 101 of [14] (only the catalogue page obtained) carries the
      older sponge analysis. Needed: a person reads both.'
    - '[4], example 2: the brief''s script uses 6.6 kg/h of zirconium stream; the patent text gives 6.5
      kg/h. The feed recomputed from the products becomes 2.22 % instead of 2.19 %, still close to the
      stated 2.2 %. Needed: correct the input and the table value, or confirm the rate on the page scan.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Cell voltage and current efficiency for HfCl4 electrolysis, solvent make-up and column yield at
      Jarrie belong to a later modelling phase.
    - Radium, uranium and thorium in chlorinator residues, and the separation used today at Ogden, Glazov
      and in China, are later sourcing work.
---
# Hafnium and hafnium compounds: product, route and scale

[Issue #1025](https://github.com/ChemE-as-Code/process-library/issues/1025) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · P3

**Unreviewed discovery brief.** No process ID is reserved. Calculation maturity is not assessed.

**Recommendation: do not open a separate hafnium process.** Hafnium is only made where zirconium is purified for nuclear use. Model it as the minor product of one zirconium plant, shared by [#792](792-hafnium.md) and [#1270](https://github.com/ChemE-as-Code/process-library/issues/1270). World output was estimated at about 70 t in 2016; current production is **OPEN**. No library process uses hafnium, and no open source gives the plant's energy use.

The [#792 brief](792-hafnium.md) already holds a mass balance for the solvent extraction route. This page adds what #1025 asks for: which product, which plants use which separation, and at what scale. It does not repeat that balance.

**ASSUMED** marks our own choices, *Calculated* marks results of the script on this page, and **OPEN** marks what we could not source. Numbers in brackets point to the source register.

## Product

**Reference product: magnesium-reduced hafnium sponge, medium grade.** The functional unit is **1 kg of sponge** at the plant gate, counting all its metal as hafnium, as [#792](792-hafnium.md) does.

| Property of the reference sponge | Value | Basis |
| --- | --- | --- |
| Hafnium plus zirconium | 99.5% or better | ATI data sheet, 2012 [12] |
| Zirconium | Below 1.5% | Same sheet, medium grade [12] |
| Hafnium alone | About 98.0% or better | *Calculated*: 99.5% less 1.5% Zr. The sheet gives hafnium only as the balance |
| Oxygen | 1,000 ppm | Same sheet, nominal [12] |
| Guaranteed limits for hafnium, zirconium and oxygen | **OPEN** | The sheet says its data are typical and not specification limits |
| Whether this grade is sold today | **OPEN** | ATI's current product page lists only Zr below 4.5% [13] |

An older analysis agrees: a US handbook of about 1960 reports 1.5% Zr and 1,000–1,200 ppm oxygen for one producer's typical sponge [14, p. 101]. It gives no hafnium assay, and it is an analysis, not a specification.

**The reactor-use threshold is a different number.** It does not define the reference sponge.

| Zr limit | What it is |
| --- | --- |
| Below 1.5% | Grade limit of the **reference sponge** [12] |
| Below 4.5% | **Historical reactor-use threshold**: what a 1977 patent asks of hafnium used as a neutron absorber [4, col. 1]. ATI's 2012 sheet uses the same figure for its separate "reactor grade" sponge [12] |
| **OPEN** | Limit in current nuclear purchasing standards. ASTM B776 covers nuclear and commercial strip, but we did not read it |

Sponge below 1.5% Zr is also below the historical threshold. That does not qualify it for a reactor today.

| Variant | Grade found | Gate | Status here |
| --- | --- | --- | --- |
| **Sponge, medium grade** | Hf + Zr 99.5% or better, Zr below 1.5% [12] | After magnesium reduction and vacuum distillation | **Reference** |
| Sponge, low-zirconium grade | Zr below 0.5% [12] | Same | Variant |
| Sponge, reactor grade | Zr below 4.5% [12] | Same | Variant |
| Electrolytic crystals | Purity **OPEN** | After electrolysis of HfCl₄ [2, p. 14] | Variant, French route |
| Crystal bar (Van Arkel) | Low Zr, wanted for superalloys [3, p. 255]; limit **OPEN** | After iodide refining | Variant, further refining |
| Hafnium oxide, fine | 99.9% as (Hf + Zr)O₂, Zr below 0.5% [7] | After calcining | Variant, earlier gate |
| Hafnium oxide, technical | 98–99% as (Hf + Zr)O₂, Zr below 4% [8] | After calcining | Variant, earlier gate |
| Hafnium tetrachloride | Sales grade **OPEN** | After separation, or after chlorinating the oxide | Intermediate |

"99.9%" hafnium oxide counts zirconium as product, so a purity figure means little without its Zr content. The oxide figures are typical values, not guaranteed limits.

**Uses.** An EU factsheet puts 61% of hafnium into superalloys and 11% into nuclear control rods [3, p. 260].

## Route

Hafnium follows zirconium through three steps:

1. **Chlorinate.** Zircon sand, or zirconia made from it, reacts with carbon and chlorine to mixed ZrCl₄ and HfCl₄.
2. **Separate.** Nuclear zirconium must be nearly free of hafnium, typically below 100–200 ppm [4, col. 1; 5, col. 1]. This step exists for zirconium. Hafnium is what it removes.
3. **Reduce to metal.** Magnesium reduction or electrolysis.

**So zirconium demand sets the scale.** Ore carries about 1 kg of hafnium per 50 kg of zirconium [6, p. 2]. A plant cannot make more hafnium without making far more nuclear-grade zirconium, or raising its hafnium yield.

### Which plants use which separation

| Separation | Plant | Evidence | Scale |
| --- | --- | --- | --- |
| **MIBK–thiocyanate extraction** (reference) | Albany, Oregon (ATI, formerly Teledyne Wah Chang) | A US EPA report describes it and cites the plant's staff [6, p. 3] | Hafnium output **OPEN** |
| Same | Ogden, Utah (Western Zirconium) | In 1989 a Westinghouse patent called solvent extraction the only commercial method in the USA [9, col. 5]. A document naming the solvent at this plant is **OPEN** | **OPEN** |
| **Extractive distillation** in molten KCl–AlCl₃ | Jarrie, France (Framatome) | The site notice names extractive distillation [2, p. 14]. The 1989 patent says the KCl–AlCl₃ process is used in France [9, col. 4]. Today's solvent is **OPEN** | Permit: 40 t/a electrolytic Hf, 18 t/a Van Arkel Hf, 60 t/a Hf oxides, 2,200 t/a Zr [2, p. 36] |
| Method not named in the sources read | Glazov, Russia (Chepetsky) | ZrCl₄ below 100 ppm Hf from a new unit, 2021 [10] | **OPEN** |
| Method not named in the source read | Hyderabad, India (C-MET) | Makes sponge by oxide chlorination and Kroll reduction [11] | 0.32 t/a, extended pilot plant [11] |
| Tributyl phosphate extraction; fluoride crystallisation | No plant identified | Both listed as used in industry [5, col. 1] | **OPEN** |

The three Jarrie hafnium permits must not be added up. Van Arkel refining may start from the electrolytic metal, and the source does not say. Permits are upper limits, not output.

**Choice: MIBK–thiocyanate extraction with magnesium reduction**, as in #792. It has open column flows and an open reduction run. Jarrie has the better scale evidence, so it is the alternative to develop if its operating data become available.

### World scale

| Quantity | Value | Year | Source |
| --- | ---: | --- | --- |
| World hafnium output, estimate | About 71 t | 2016 | [3, p. 264] |
| France, estimate | 35 t | 2016 | [3, p. 262] |
| US output | Comparable to France; tonnage **OPEN** | 2012–2016 | [3, p. 256] |
| China, share of output | About 3% | 2012–2016 | [3, p. 256] |
| US imports of unwrought hafnium | 72 t | 2025, estimate | [1, p. 1] |
| World output, official | Not available | 2025 | [1, p. 2] |

**The world figure is an estimate for 2016, not current production.** The EU factsheet takes it from a company presentation for one year and reuses it as a five-year average. US imports of unwrought hafnium in 2025 alone match it. China and Germany now lead exports of unwrought hafnium [1, p. 2], so the 3% share for China is probably out of date. Current Chinese capacity is **OPEN**.

As a check, 35 t is 88% of the 40 t/a permit for electrolytic hafnium at Jarrie (*Calculated*). The two sources fit together.

## Screening inventory

The two columns below **do not compare the routes**. The left one is scaled from the #792 balance and includes its losses. The right one is a stoichiometric floor for Jarrie: 100% recovery, no excess.

**kg per kg of hafnium metal**

| Flow | MIBK route, from #792 | Jarrie route, floor (*Calculated*) |
| --- | ---: | ---: |
| Zircon sand | 155 | None: feed is zirconia [2, pp. 14–16] |
| Zirconia with hafnia | None | 59.9 |
| Chlorine, joint chlorination | 232 | 68.3 |
| Chlorine, hafnium oxide chlorination | 0.95 | None |
| Carbon, joint chlorination | 38.7 | 9.6 |
| Carbon, hafnium oxide chlorination | 0.07 | None |
| Magnesium for hafnium | 0.53 | None |
| MIBK make-up | 35, plant of 1951 | None |
| NH₄SCN loss | 6, plant of 1951 | None |
| HCl / H₂SO₄ / NH₃ | 29 / 101 / 35, plant of 1951 | None |
| KCl–AlCl₃ make-up | None | **OPEN** |
| Electricity, steam, gas | **OPEN** | **OPEN** |
| *Out:* mixed tetrachlorides to separation | 183 | 112.8 |
| *Out:* SiCl₄ | 139 | None |
| *Out:* CO / CO₂, joint chlorination | 55 / 28.7 | 18.0 / 7.1 |
| *Out:* CO₂, hafnium oxide chlorination | 0.27 | None |
| *Out:* MgCl₂ from hafnium | 1.2 | None |
| *Out:* chlorine from electrolysis | None | 0.79 |
| *Out:* unburnt coke, unreacted zircon, other minerals | 11.3 | **OPEN** |
| *Out:* chloride and thiocyanate effluent | **OPEN** | **OPEN** |

Do not use the 1951 reagent figures as modern consumption. #792 explains why. Sodium is not used on either route.

**Most of these flows belong to zirconium.** They are the whole joint section before any allocation. On the Jarrie floor, 43.4 kg of zirconium comes with each kilogram of hafnium.

### Arithmetic for the Jarrie floor

- **Metal ratio.** The purified tetrachloride holds 2–2.5% Hf in Hf + Zr [2, p. 17]. We use 2.25% (**ASSUMED** midpoint), so 1 kg Hf comes with 0.9775 / 0.0225 = 43.4 kg Zr.
- **Chlorination.** The notice gives 3 (Zr,Hf)O₂ + 5 C + 6 Cl₂ → 3 (Zr,Hf)Cl₄ + 4 CO + CO₂ [2, p. 16]. With 0.482 kmol of metal, inputs and outputs both total 137.8 kg.
- **Range.** At 2.0% Hf the zirconia feed is 67.4 kg and chlorine 77.0 kg. At 2.5% they are 53.9 kg and 61.4 kg.
- **Electrolysis.** HfCl₄ → Hf + 2 Cl₂ needs 601 Ah per kg Hf. That is 0.60 kWh per kg for every volt across the cell, at 100% current efficiency. Cell voltage and real efficiency are **OPEN**, so this is no power figure.

### Does the distillation really recover the hafnium?

At pilot scale, yes. The French patent gives product rates of 6–10 kg/h [4, col. 3]. We checked its examples by converting the chloride rates to metal (*Calculated*):

| Example [4, cols. 3–4] | Hf in feed, stated | Hf in feed, from the products | Hf reaching the rich stream | Hf in the rich stream | Hf left in Zr |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2, KCl–AlCl₃ | 2.2% | 2.19% | 99.9% | 19.2% | 25 ppm |
| 5, KCl–FeCl₃ | 2.2% | 2.13% | 99.3% | 35.2% | 150 ppm |
| 4, second pass | 27.5% | 27.1% | 92.6% | 98.1% | 2.7%, recycled |

The stated feeds and the products agree within 4%. Two passes are needed to reach 1.9% Zr in hafnium. These are patent examples with rounded rates, not plant data. A separation of this quality needs a tall column: a later patent cites about 90 stages [5, col. 2].

### No closed balance can be sourced

The joint chlorination closes on paper on both routes. The rest does not:

- **Extraction:** 24% of the hafnium and 4% of the zirconium leave to an unknown place in the #792 balance. Water, acid and ammonia are not balanced.
- **Distillation:** solvent make-up, aluminium chloride carry-over and yields at plant scale are missing.
- **Energy:** nothing metered for any stage.

**Cost to a later entry:** it could state feed and chlorine demand within a stated range, but no carbon footprint, no effluent inventory and no equipment sizing. It would remain a concept with ASSUMED duties.

## Allocation

A zirconium–hafnium plant has several products, so it needs an allocation. **This brief does not choose one.** Steps that serve one metal only should first be assigned to that metal. For the joint steps the candidates are:

| Basis | What it does |
| --- | --- |
| Mass of metal | Gives hafnium about 2%, its share of the metal |
| Amount of substance | Follows chlorine demand per atom; gives hafnium about 1% |
| Economic value | Gives hafnium a large and unstable share: its price was 781 $/kg in 2021, 6,130 in 2023 and 3,800 in 2025 [1, p. 1] |
| All joint burden to zirconium | Reflects that the separation is run for zirconium, but makes hafnium nearly free |

SiCl₄ and MgCl₂ are further co-products. #792 calculates the mass and economic cases and proposes economic allocation. That is a proposal, not a decision. Whatever is chosen must be the same for #792 and #1270, or the joint burden is counted twice or lost.

## Library links

| Entry | Link |
| --- | --- |
| `quartz-sand-1` | Same kind of plant (washing, drying, screening), but it makes silica sand and **cannot supply zircon** |
| `chlor-alkali-1` | Chlorine, the largest purchased reagent |
| `titanium-dioxide-1` | Nearest template for chlorination: fluidised bed at 1,273 K with carbon and chlorine. TiCl₄ is condensed as a liquid. ZrCl₄ is collected as a powder and purified by sublimation [2, pp. 16–17], so the condensation section cannot be copied |
| `hydrogen-chloride-1` | Acid for the extraction route |
| `lci/open/metals-minerals.yaml` | Holds **no** zircon, zirconium or hafnium record |
| `lci/open/metals-alloys.yaml` | Holds all three as screening carbon footprints: `zircon-sand`, `zirconium`, `hafnium`. Do not use the finished-metal records as inputs to a plant that makes those metals |
| [Primary magnesium, #787](787-primary-magnesium.md) | Reductant |
| [Silicon tetrachloride, #1695](1695-silicon-tetrachloride.md) | Possible outlet for SiCl₄ when the feed is zircon sand |

**Does any library process consume hafnium today? No.** A text search of `processes/`, `chemicals/` and `coverage.yaml` on 2026-12-30 found no mention of hafnium. In `lci/` it occurs only as the background record and in the candidate list.

## Should the library pursue this?

**Not as its own entry. As a co-product of nuclear-grade zirconium, yes, at low priority.**

| Reason | Finding |
| --- | --- |
| Volume | About 70 t worldwide in 2016, an estimate [3, p. 264]; current production is **OPEN**. Zirconium minerals: about 1 million t in 2025 [1, p. 2] |
| Consumers in the library | None |
| Data | Feed and chlorine can be estimated. Energy, solvent losses and effluents cannot |
| Overlap | #792 covers the same product, and the joint section belongs to #1270 |

Proposed next step, for a person to decide: close #1025 in favour of #792, and draw one plant for zirconium and hafnium under #1270. Until then the open background record `hafnium` is enough for any process that needs a small amount.

## Open points

| Missing | Why it matters |
| --- | --- |
| Electricity, steam and gas for either route | No carbon result without them |
| Current hafnium output of the USA, China and Russia | The world figure dates from 2016 |
| Separation used today at Ogden, Glazov and in China | Decides which route represents the market |
| Solvent make-up and column yield at Jarrie | Needed to compare the two routes |
| Cell voltage and current efficiency for HfCl₄ electrolysis | Needed for the power demand of the French route |
| How the zirconia fed at Jarrie is made | Silica is removed before the gate, so its burden is upstream |
| Guaranteed Hf, Zr and oxygen limits for sponge, and whether the medium grade is still sold | The reference grade rests on typical values from 2012 |
| Zr limits in current nuclear and superalloy specifications | The 4.5% reactor-use figure is historical |
| Radium, uranium and thorium in residues | #792 found activity in chlorinator residue; amounts per kg are missing |

<details>
<summary>Script for the calculated values</summary>

```python
Zr, Hf, O, Cl, C = 91.224, 178.49, 15.999, 35.45, 12.011
ZrCl4, HfCl4 = Zr + 4*Cl, Hf + 4*Cl

# Jarrie floor, per kg Hf: 3 MO2 + 5 C + 6 Cl2 -> 3 MCl4 + 4 CO + CO2
for w in (0.020, 0.0225, 0.025):                # Hf/(Hf+Zr); 2.25% is the ASSUMED midpoint
    zr = (1 - w)/w
    nz, nh = zr/Zr, 1/Hf
    n = nz + nh
    feed = {"oxides": nz*(Zr + 2*O) + nh*(Hf + 2*O), "Cl2": n*4*Cl, "C": n*5/3*C}
    out = {"MCl4": nz*ZrCl4 + nh*HfCl4, "CO": n*4/3*(C + O), "CO2": n/3*(C + 2*O)}
    print(w, "Zr", round(zr, 1), "kmol", round(n, 3), {k: round(v, 1) for k, v in (feed | out).items()},
          "in", round(sum(feed.values()), 1), "out", round(sum(out.values()), 1), "Hf mol share", round(nh/n, 4))
print("Cl2 from electrolysis", round(4*Cl/Hf, 2), "Ah/kg", round(4*96485.33/3.6/Hf), "kWh/kg per V", round(4*96485.33/3600/Hf, 2))

# Patent examples: (kg/h chloride, Hf/(Hf+Zr)) of the Zr stream and of the Hf-rich stream
def metal(kg, w):
    t = kg/(w*HfCl4/Hf + (1 - w)*ZrCl4/Zr)      # kg metal in kg chloride
    return t*w, t*(1 - w)
for name, a, b in (("2", (6.6, 25e-6), (0.8, 0.192)), ("5", (7.0, 150e-6), (0.4, 0.352)), ("4", (6.1, 0.027), (1.5, 0.981))):
    (h1, z1), (h2, z2) = metal(*a), metal(*b)
    print("Example", name, "Hf in feed", round((h1 + h2)/(h1 + h2 + z1 + z2), 4), "Hf to rich stream", round(h2/(h1 + h2), 3))
print("France / Jarrie permit", 35/40)
```

</details>

## Source register

Read on 2026-12-30. Facts are restated in our own words; no table, figure or text is copied. Page numbers are the printed ones unless noted.

| No. | Source | Used | Reuse |
| --- | --- | --- | --- |
| 1 | USGS, [Mineral Commodity Summaries 2026, Zirconium and Hafnium](https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-zirconium-hafnium.pdf) | PDF pages 1–2. USGS takes the hafnium prices from Argus | US public domain, except credited third-party data |
| 2 | Framatome Jarrie (2025), [notice on a back-up chlorine supply](https://www.isere.gouv.fr/index.php/contenu/telechargement/77744/605790/file/PAC%20projet%20Back%20up%20d'alimentation%20Cl2_revB%20VP.pdf), published by the Préfecture de l'Isère, in French | Pages 14–17 and 36 | Company document. Facts only; site terms as recorded in #792 |
| 3 | European Commission, [Hafnium factsheet, critical raw materials 2020](https://scrreen.eu/wp-content/uploads/2023/01/HAFNIUM_CRM_2020_Factsheets_critical_Final.pdf), copy at SCRREEN | Pages 254–266. Its output figures cite a company presentation (Alkane, 2017), which we did not read | Reuse terms not found in the copy. Facts only |
| 4 | [US 4,021,531](https://patents.google.com/patent/US4021531A/en) (1977), Ugine Aciers, extractive distillation | Columns 1–4 | US patent text; facts only |
| 5 | [US 6,929,786](https://patents.google.com/patent/US6929786B2/en) (2005), improved molten solvent | Columns 1–2, background | US patent text; facts only |
| 6 | US EPA, [Zirconium and Hafnium](https://archive.epa.gov/epawaste/nonhaz/industrial/special/web/pdf/id4-zirc.pdf), mineral processing sector report, undated | PDF pages 2–3 | US government work |
| 7 | ATI (2017), [Hafnium Oxide S Grade](https://www.atimaterials.com/Products/Documents/datasheets/niobium-hafnium-tantalum-vanadium/hafnium/HfO2.pdf) | Purity and Zr content | All rights reserved. Two facts only |
| 8 | ATI (2012), [Hafnium Oxide Technical Grade](https://www.atimaterials.com/Products/Documents/datasheets/niobium-hafnium-tantalum-vanadium/hafnium/ati_hafnium_oxide_technical_grade_tds_en_v1.pdf) | Purity and Zr content | All rights reserved. Two facts only |
| 9 | [US 4,874,475](https://patents.google.com/patent/US4874475A/en) (1989), Westinghouse, lithium chloride solvent | Columns 4–5, background | US patent text; facts only |
| 10 | World Nuclear News (2021), [zirconium sponge line at Glazov](https://world-nuclear-news.org/articles/russia-opens-new-zirconium-sponge-line-for-nuclear) | Hafnium content of the ZrCl₄ | Copyright World Nuclear Association. Facts only |
| 11 | C-MET Hyderabad, [hafnium sponge plant](https://cmet.gov.in/hdsp022-0), undated | Capacity and steps | Reuse terms not checked. Facts only |
| 12 | ATI (2012), [Hafnium Sponge](https://www.atimaterials.com/Products/Documents/datasheets/niobium-hafnium-tantalum-vanadium/hafnium/ati_hafnium_sponge_tds_en_v1.pdf) | Grades by Zr content, Hf + Zr purity, oxygen | All rights reserved. Facts only |
| 13 | ATI, [Hafnium Sponge product page](https://www.atimaterials.com/Products/hafnium-sponge), undated | Zr limit | All rights reserved. One fact only |
| 14 | Thomas and Hayes (eds.), *The Metallurgy of Hafnium*, US Atomic Energy Commission, about 1960; [scan](https://archive.org/details/the-metallurgy-of-hafnium) | Page 101 | US government publication; chapter authors worked for companies. Facts only |

The MIBK column of the inventory comes from the [#792 brief](792-hafnium.md) and its sources. We did not read those sources again, except [1], [2], [6] and page 101 of [14], which both briefs use.

**Encyclopedia articles.** [Ullmann, Hafnium and Hafnium Compounds](https://doi.org/10.1002/14356007.a12_559.pub2) and [Kirk-Othmer, Hafnium and Hafnium Compounds](https://doi.org/10.1002/0471238961.0801061414090512.a01.pub3) were **not read** for this brief. The scope note on Ullmann in the issue was read. No text, table, figure or value comes from either. No licensed database was used.
