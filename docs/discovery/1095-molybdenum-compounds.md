---
stage: design-brief/v1
issue: 1095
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
    document: 1095-molybdenum-compounds.md
    issue: 1095
    author: claude
  sha256: ecff2fd795e94565637598092e568d080451bb472a54ad70862875a93fdb7488
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product decision sets 1 t of dry, packed ammonium dimolybdate at the plant gate. Plant
          ratings are evidence only and no annual capacity is proposed.
      feeds:
        state: present
        evidence: Boundary and operations assumes a dry concentrate with 91.3% MoS₂, 0.035% Cu and 0.205%
          K. Screening balance needs 1,050 kg of it, plus 100 kg of bound ammonia before make-up.
      product_grade_state:
        state: present
        evidence: Product decision defines dry (NH₄)₂Mo₂O₇ at 56.45% Mo with Cu at most 0.0015% and Na
          + K at most 0.0100%. No sulfur limit was found.
      route:
        state: present
        evidence: Boundary and operations sets multiple-hearth roasting with an acid plant, then second
          roast, water leach, ammonia dissolution, chelating resin and evaporative crystallisation.
      boundary:
        state: present
        evidence: Boundary runs from de-oiled concentrate to packed salt and sulfuric acid, with technical
          oxide as gate A. Mining, flotation, rhenium recovery and ferromolybdenum are outside.
      assumptions:
        state: present
        evidence: 'Labelled: pure product, feed assay, 99.2% and 99.0% recoveries for sections A and B,
          sulfur only as MoS₂, and the oxide and weak acid sulfur shares.'
      comparison:
        state: present
        evidence: Sulfur compares base and permit stress cases (3.5 against 9.9 kg SO₂ per tonne) and
          acid with lime scrubbing. What the laboratory data show tests Mo accounting in two patent examples.
      target:
        state: present
        evidence: Recommendation names a block flow diagram of sections A and B with gate A as a separate
          stream.
    consistency:
      confirmed: true
      evidence: Recomputed Mo through each step (1,050.2 kg concentrate), the 946.7 kg oxide, both sulfur
        cases, 1,155 kg acid, permit ratios, laboratory Mo accounts, ammonia, water, oxygen, lime and
        impurity removal. All agree apart from a last-digit rounding in the stress-case SO₂ (9.95 kg,
        printed 9.9). sulfuric-acid-1 does reject smelter gas.
    sources:
      confirmed: false
      evidence: 'Confirmed in the text: [A] the atomic weights; [D] 56.45% Mo, the copper and alkali limits
        and both production sites; [H] the 99.2% combined leach and roaster recovery, 0.79 and 0.015%
        copper, and the cyclone, precipitator and lime scrubber design; [M] 58 kt/a of acid at Rotterdam;
        [R] the rise from 5,452 to 9,072 t/a and the plant description; [T] 57% Mo minimum and 0.10% sulfur
        maximum. Not read: [P1], [P2] and [P3] (host rate limit), [F] (robots rule), [I] (HTTP 403). The
        feed assay, laboratory tests, chemical section and Iowa ratings are therefore unverified. No mismatch
        found.'
    open:
    - 'Sources that could not be read: [P1] the concentrate assay (91.3% MoS2), roasting range and both
      laboratory tests, [P2] the whole oxide-to-dimolybdate sequence and [P3] the evaporation range (all
      host rate limit); [I] the Iowa roaster, acid plant and SO2 ratings that set the tail gas cases (HTTP
      403); [F] the 2025 facility list (robots rule). Needed: readable copies, first of [P1] and [P2],
      which carry the feed and the route.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Measured recoveries, resin losses, purge and ammonia make-up refine the balance after the BFD.
    - Steam, power, roaster gas strength and acid plant emissions belong to the energy balance and sizing.
    - Burden sharing between acid, technical oxide and rhenium is an LCI choice under the system model.
---
# Molybdenum compounds — ammonium dimolybdate from molybdenite concentrate

[Issue #1095](https://github.com/ChemE-as-Code/process-library/issues/1095) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
**Proposed, unreviewed · P2**

Discovery brief only. No process ID is reserved. Letters in square brackets point to the
[source register](#source-register). *Calculated* values are our arithmetic from the printed
inputs, **ASSUMED** values are our choices and **OPEN** means no usable source was found.

## Product decision

**Functional unit: 1 t of dry, packed ammonium dimolybdate (ADM), (NH₄)₂Mo₂O₇, at the plant
gate.** The producer's data sheet [D] gives 56.45% Mo, calculated from the formula, and impurity
limits that include Cu ≤ 0.0015% and Na + K ≤ 0.0100%. The balance treats the product as the pure
compound (**ASSUMED**). The data sheet sets no sulfur limit, so that limit is **OPEN**.

| Candidate | Decision |
| --- | --- |
| **Ammonium dimolybdate** | **Selected.** A defined salt with a published specification, a named plant and laboratory data that allow a molybdenum balance |
| Technical molybdic oxide | Intermediate gate inside the boundary, and the feed of [ferromolybdenum-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/ferromolybdenum-1/DESIGN.md). A mixture graded by Mo content (57% minimum in [T]), not a defined compound |
| Pure molybdenum trioxide | Optional next step: calcine ADM at 500–600 °C and return the ammonia [P2, col. 6]. Feed of the [metal powder brief](1494-molybdenum-metal-powder.md) |
| Sodium molybdate dihydrate | Later variant. Needs caustic instead of ammonia and has its own crystallisation |

Not repeated here: the smelting of [ferromolybdenum-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/ferromolybdenum-1/DESIGN.md),
flotation in the [molybdenum concentrate brief](784-molybdenum-concentrate.md) and hydrogen
reduction in the [metal powder brief](1494-molybdenum-metal-powder.md).

## Evidence of scale

| Plant | Figure | What it does not show |
| --- | --- | --- |
| Climax Molybdenum, Rotterdam-Botlek, Netherlands | The draft permit covers a roaster, an acid plant fed with its gas and a chemical plant that purifies part of the oxide. Chemical plant capacity rises from 5,452 to **9,072 t/a** [R]. Acid capacity 58 kt/a [M, p. 25] | A permitted capacity from 2013, not output. The notice does not say whether the tonnes are ADM, pure oxide or both |
| Climax Molybdenum, Fort Madison, Iowa, United States | Permit of 23 July 2026: two 12-hearth roasters, each rated 5,000 lb/h of MoS₂, a sulfuric acid plant and ADM dryers, one rated 1.32 short tons/h (1.20 t/h) [I, pp. 4–5, 47, 52, 72] | Ratings, not output. Annual ADM production is **OPEN** |

The data sheet names both sites as ADM producers [D]. The owner's report for 2025 lists roasters
at both and ammonium molybdates among its products [F, p. 28]. The route is therefore commercial
at named plants, while actual ADM tonnage remains **OPEN**.

*Calculated*, the two Iowa roasters could treat 10,000 lb/h × 0.45359 kg/lb × 8,760 h =
39,700 t/a MoS₂, or 23,800 t/a Mo. This is an upper bound without downtime.

## Boundary and operations

**In:** dry, de-oiled molybdenite concentrate, air, oxygen, start-up fuel, ammonia, water, caustic and acid
for the resins, power. **Out:** packed ADM, sulfuric acid, tail gas, gas-cleaning bleed, leach
residue, waste liquor. **Outside:** mining, flotation, de-oiling, rhenium recovery
([#818](818-rhenium-recovery.md) takes the bleed), ferromolybdenum and metal powder.

**A · Concentrate to technical oxide**

1. Roast in a multiple-hearth furnace with excess air at about 550–700 °C [P1, col. 3]. Stay below
   the range where the trioxide sublimes. Dust from cyclones and electrostatic precipitators returns
   to the roaster, as in the Mount Hope design [H, p. 118].
2. Wash the gas and send it to an acid plant. Fort Madison controls its roasters this way [I, p. 47].

**Gate A:** technical oxide. Material sold here leaves with its share of the roasting burden.

**B · Technical oxide to ADM** (first embodiment of [P2], cols. 3–6)

3. Grind below about 100 mesh. Roast again at 550–650 °C in oxygen-rich gas to finish the oxidation
   and make the impurities water-soluble.
4. Leach with water near 80 °C for about 1 h, then filter. Recover dissolved molybdate on an anion
   resin, elute it with ammonia and return it to step 5. The metal cations pass to waste treatment.
5. Dissolve the cake in ammonia solution at 20–30 °C for 2–4 h. Filter off the siliceous residue.
6. Remove Cu, Ca and Mg on a chelating resin. Evaporate at about 90–98 °C [P3, col. 5] to crystallise
   ADM. Return the mother liquor and the condensed ammonia.
7. Separate the crystals, dry and pack. Drying conditions are **OPEN**.

Reactions:

```text
2 MoS₂ + 7 O₂ → 2 MoO₃ + 4 SO₂
SO₂ + ½ O₂ + H₂O → H₂SO₄
2 MoO₃ + 2 NH₃ + H₂O → (NH₄)₂Mo₂O₇
```

**Feed (ASSUMED):** the Climax, Colorado concentrate of [P1, col. 3] with 91.3% MoS₂, 0.035% Cu and
0.205% K. It is low in copper and is the material behind the leach tests below. A by-product concentrate
holds far more copper: Mount Hope expects 0.79% before a ferric chloride leach
and 0.015% after it [H, Table 13-9, p. 75]. Such a feed needs that extra step.

## What the laboratory data show

Mo leaving in two tests of [P1, cols. 6–7], each on 75 g of roasted concentrate. The assay of
59.05% Mo [P1, col. 3] gives 75 × 0.5905 = 44.29 g Mo charged. All values below are *calculated*.

| Mo, g | Example I, water leach | Example II, 1% nitric acid leach |
| --- | ---: | ---: |
| In crystals | 77.9 × 0.5543 = 43.18 | 75.5 × 0.5659 = 42.73 |
| In aqueous leach filtrate | 0.330 × 5.65 = 1.86 | 0.380 × 6.04 = 2.30 |
| In final residue | 8.3 × 0.018 = 0.15 | 7.9 × 0.00048 = 0.004 |
| **Accounted** | **45.19** | **45.02** |
| Residual against 44.29 g charged | **+0.91 (+2.0%)** | **+0.74 (+1.7%)** |

- **The tests account for more Mo than was charged.** Full conversion of a 91.3% MoS₂ feed
  would give an oxide with 60.27% Mo, and Example I accounts for 45.19 / 75 = 60.26%. The 59.05%
  assay may be low, but the patent does not say. Do not read the tests as a recovery above 100%.
- **The water leach dissolves about 4% of the Mo** (1.86 / 45.19). It must be recovered.
- **The residue keeps about 0.33%** (0.149 / 45.19) in Example I.
- **Simple crystallisation is not enough.** Example I crystals hold 48 ppm Cu against today's limit
  of 15 ppm [D]. The later process [P2] adds the chelating resin and claims below about 5 ppm of
  contaminating metals.

## Screening balance per tonne of ADM

Atomic weights [A], rounded: Mo 95.95, S 32.06, O 15.999, N 14.007, H 1.008. Molar masses:
MoS₂ 160.07, MoO₃ 143.95, ADM 339.97, H₂SO₄ 98.07.

### Molybdenum

| Step | Calculation | kg |
| --- | --- | ---: |
| Mo in product | 1,000 × 191.90 / 339.97 | 564.46 |
| Mo in technical oxide | 564.46 / 0.990. Step B recovery **ASSUMED** 99.0% | 570.16 |
| Mo in concentrate | 570.16 / 0.992. Step A recovery **ASSUMED** 99.2% | 574.76 |
| MoS₂ in concentrate | 574.76 × 160.07 / 95.95 | 958.85 |
| **Dry concentrate** | 958.85 / 0.913 | **1,050.22** |
| Technical oxide, all Mo as MoO₃ | 570.16 × 143.95 / 95.95 + 1,050.22 × 0.087 gangue | 946.74 |

The 99.2% is the combined leach and roaster recovery of the Mount Hope design [H, p. 3], applied here to
roasting alone. It is a forecast, not plant data. The 99.0% allows more loss than Example I because
resin losses and the liquor purge were not measured.

| Where the molybdenum goes | Basis | kg Mo |
| --- | --- | ---: |
| ADM | Functional unit | 564.46 |
| Gas-cleaning bleed, after dust return | 574.76 × 0.8%, all loss **ASSUMED** here | 4.60 |
| Leach residue | 570.16 × 0.33%, from Example I | 1.89 |
| Resin effluent and mother liquor purge | 5.70 − 1.89, remainder of the 1.0% | 3.81 |
| **Sum** | against 574.76 in | **574.76** |

Residual 0.00 kg. The balance closes because the last line is a remainder, so closure does **not**
confirm the split.

### Sulfur

Sulfur enters as MoS₂ only (**ASSUMED**): 958.85 × 64.12 / 160.07 = **384.09 kg**. If the 0.3% Fe in
the feed [P1, col. 3] were pyrite, it would add 3.6 kg.

| Where the sulfur goes | Basis | Base case, kg S | Permit stress case, kg S |
| --- | --- | ---: | ---: |
| Technical oxide, then waste liquor | 0.10% of 946.74, **ASSUMED** at the grade limit in [T] | 0.95 | 0.95 |
| Wet gas cleaning, as weak acid | 1% of the remaining 383.14, **ASSUMED** | 3.83 | 3.83 |
| Tail gas, as SO₂ | 0.468% or 1.312% of 379.31, see below | 1.78 | 4.98 |
| Product acid | Remainder | 377.54 | 374.34 |
| **Sum** | against 384.09 in | **384.10** | **384.10** |
| Residual | Rounding only | −0.01 | −0.01 |

- **Acid made:** 377.54 × 98.07 / 32.06 = **1,155 kg H₂SO₄** (100% basis) per tonne of ADM. The plant
  makes more acid than ADM.
- **SO₂ emitted:** 1.78 × 64.06 / 32.06 = 3.5 kg in the base case, 9.9 kg in the stress case.
- **Where the tail gas shares come from.** Fort Madison may emit at most 105 lb/h SO₂, which is 52.55 lb/h S
  [I, p. 47]. Its acid plant may make 17.08 short tons/h, which contains 11,167 lb/h S. The base case is
  52.55 / (11,167 + 52.55) = 0.468%. The stress case divides the same limit by the sulfur in
  10,000 lb/h MoS₂: 52.55 / 4,006 = 1.312%. Both come from a limit, not from measured emissions.
- **Acid capacity is a poor proxy for roasting.** The rated roasters supply only 4,006 of the
  11,167 lb/h S that the acid plant can handle. The permit also lists a sulfur furnace burner [I, p. 5], so
  the plant probably burns extra sulfur (our reading). The 58 kt/a at Rotterdam therefore cannot be converted into
  concentrate treated.
- **Lime scrubbing instead of acid.** Capturing all 383.14 kg S would take about 670 kg CaO and give about
  2,058 kg gypsum. Mount Hope chose lime and sends the slurry to tailings [H, p. 118]. Acid is
  the base case because both named ADM plants make it.

### Other ideal flows

| Flow | Calculation | kg |
| --- | --- | ---: |
| Oxygen for roasting | 574.76 / 95.95 × 3.5 × 31.998 | 670.86 |
| Ammonia bound in ADM | 2 × 17.031 / 339.97 × 1,000 | 100.19 |
| Water bound in ADM | 18.015 / 339.97 × 1,000 | 52.99 |
| MoO₃ equivalent in ADM | 2 × 143.95 / 339.97 × 1,000 | 846.82 |

The three constituents of ADM add up to 1,000.00 kg. Ammonia make-up must also replace losses from the
crystalliser, dryer and purge, all **OPEN**. Roasting with only the ideal amount of dry air would give 13.2 vol% SO₂.
Real gas is weaker because of excess air, and its strength is **OPEN**.

### Purity check

*Calculated* from the feed assay. Copper entering is 1,050.22 × 0.035% = 0.37 kg against 0.015 kg allowed in the
product, so 96% must be removed. Potassium entering is 2.15 kg against 0.10 kg allowed for Na + K,
so at least 95% must be removed. The water leach and the two resins have to deliver this.

## Library fit

- **Acid:** [sulfuric-acid-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/sulfuric-acid-1/DESIGN.md)
  burns sulfur and rejects smelter gas for its case. Its converter model can be reused, but not its gas composition or gas cleaning.
- **Ammonia:** [ammonia-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/ammonia-1/DESIGN.md).
  **Lime, for the alternative:** [lime-1](https://github.com/ChemE-as-Code/process-library/blob/main/processes/lime-1/DESIGN.md).
- **Allocation:** acid, technical oxide sold at gate A and rhenium share the roasting burden. Model
  A and B as separate units and follow the [system model](../system-model.md#2-multi-functionality).
  The choice is **OPEN**.

## Recommendation and missing evidence

**Keep P2.** The product, the route and two plants are documented, and the Mo and S balances can be
calculated. No source read here gives a plant balance, and energy use is unknown. Start with a block flow
diagram of A and B with gate A as a separate stream.

Still **OPEN**, most important first:

1. Measured Mo recovery of roaster and chemical plant, with dust load, resin losses and purge.
2. Fuel, power and steam. The Iowa roaster burners are rated 19.124 MMBtu/h each [I, p. 47], at most
   8.9 GJ per tonne of MoS₂ at rated feed. Roasting releases heat, so normal use should be
   lower. Evaporation in step 6 may be the largest heat demand.
3. SO₂ strength and flow of the roaster gas, sulfur trioxide formed, and measured acid plant emissions.
4. Ammonia make-up, and caustic and acid for the resins. Their sodium and sulfate are not in the balance.
5. Residue analysis, waste liquor treatment, and the fate of Re, Se and As.
6. Actual ADM output, and what the 9,072 t/a at Rotterdam counts.
7. Whether current plants still use the sequence in [P2]. The patents date from 1974 to 1978.

## Source register

All links were opened on 2026-12-30 unless stated otherwise. Only facts are used, in our own words.

| Key | Source and place used | Reuse terms |
| --- | --- | --- |
| [A] | [CIAAW, abridged atomic weights](https://ciaaw.org/abridged-atomic-weights.htm), rows H, N, O, S, Ca, Mo. | No open licence assumed. Facts only |
| [D] | [Climax Molybdenum, ADM product data sheet](https://www.climaxmolybdenum.com/sites/climaxmoly/files/documents/pdfs/technical-library/chemical-product-datasheets/PDS_ADM_US.pdf), REV24-01, description, specifications, production sites | Copyright of the producer. Facts only |
| [F] | [Freeport-McMoRan, Form 10-K for 2025](https://s22.q4cdn.com/529358580/files/doc_financials/10-K/10_k2025.pdf), p. 28, molybdenum conversion facilities | Public filing, no open licence assumed. Facts only |
| [H] | [Mount Hope Project, Form 43-101F1 report, 2014](https://minedocs.com/12/MountHope_Feasibility_2013.pdf), pp. 3, 75 (Table 13-9), 117–118 | Public technical report, no open licence assumed. Facts only. Design study |
| [I] | [Iowa DNR, Title V permit 03-TV-001R3](https://www.iowadnr.gov/media/2668/download?inline=), 23 July 2026, pp. 4–5, 47, 52, 72 | Public state record, no open licence assumed. Facts only |
| [M] | [PBL and TNO, Botlek/Pernis decarbonisation report, 2022](https://www.pbl.nl/sites/default/files/downloads/pbl-2022-decarbonisation-of-the-industry-cluster-botlek-pernis-rotterdam-4946.pdf), section 2.2.12, p. 25 | Public report, no open licence assumed. Facts only |
| [P1] | [US 3,848,049](https://patents.google.com/patent/US3848049A/en), 1974, col. 3 (feed, roasting, roasted assay), cols. 6–7 (Examples I and II) | Patent text, no reuse licence assumed. Facts only |
| [P2] | [US 3,957,946](https://patents.google.com/patent/US3957946A/en), 1976, cols. 3–6 (first embodiment) | As [P1] |
| [P3] | [US 4,079,116](https://patents.google.com/patent/US4079116A/en), 1978, col. 5 (evaporative crystalliser) | As [P1] |
| [R] | [Staatscourant 2013, 31206](https://zoek.officielebekendmakingen.nl/stcrt-2013-31206.html), draft permit notice, section "Onderwerp" | Official notice of the Dutch government. Facts only |
| [T] | [Climax Molybdenum, roasted concentrate data sheet](https://www.climaxmolybdenum.com/sites/climaxmoly/files/documents/pdfs/molybdenum-oxide/PDS_RMC_OX_EU_REV03.pdf), REV03, p. 1 specifications | As [D] |

Pointers only, not read and not used for any value:
[Ullmann's, Molybdenum and Molybdenum Compounds](https://doi.org/10.1002/14356007.a16_655.pub2),
Kirk-Othmer, Molybdenum Compounds, and the [RIVM report 2023-0450](https://www.rivm.nl/bibliotheek/rapporten/2023-0450.pdf)
on reproductive toxicity.
