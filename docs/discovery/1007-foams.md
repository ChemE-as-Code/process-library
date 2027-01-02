---
stage: design-brief/v1
issue: 1007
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
    document: 1007-foams.md
    issue: 1007
    author: claude
  sha256: eeb5b1fcaea537c5149bf70f196039df200d54f913611efe3029fc112a5bd864
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Production options proposes 8,000 t/a of accepted foam (assumed). Product and outlet
          gives a functional unit of 1,000 kg, about 44 m³.
      feeds:
        state: present
        evidence: Recipe lists polyether triol of 3,500 g/mol at 716 kg, TDI 80/20 at 381 kg, water at
          30 kg and additives at 10 kg per tonne of accepted foam.
      product_grade_state:
        state: present
        evidence: Product and outlet specifies cured conventional TDI polyether blocks with skins removed,
          22.5 kg/m³, without flame retardant. Hardness of 2.5-4 kPa is a class range, not measured for
          this recipe.
      route:
        state: present
        evidence: Production options selects continuous horizontal slabstock, water blown, at 110 kg/min.
          Vertical, box and moulding options are set aside.
      boundary:
        state: present
        evidence: Boundary and process chain runs from polyol and TDI storage to trimmed blocks and baled
          scrap. Feed production, cutting to shape, lamination and rebonding are outside.
      assumptions:
        state: present
        evidence: 'Labelled: 6% trim, 20 °C raw materials, all water converted to CO₂, excess isocyanate
          reacting without gas, and the capacity.'
      comparison:
        state: present
        evidence: Checks against independent data compares gas loss (7.9 against 8%, 7.5 against 8.5%),
          TDI use (53 against about 50 pphp) and water (30 against 26 kg/t) with patent and European figures.
      target:
        state: present
        evidence: Open points ends with a block flow diagram as the next output, after a person accepts
          the foam, recipe and capacity.
    consistency:
      confirmed: true
      evidence: Recomputed the index of 110.8, CO₂ of 10.26 pphp, the 1,137.3 kg balance, the trim, index
        and moist-air cases, 1,380 h/a, the 163.2 °C peak, the 1.5 mg/m³ stack value and the 3% share
        of tdi-1 (100 kt/a). All agree. The dichloromethane case closes, but its recipe is not printed.
    sources:
      confirmed: false
      evidence: 'Confirmed: [1] recipe, 110 kg/min, block size, 22.5 kg/m3, cooling times and 165 °C ceiling;
        [2] hardness class, 50 parts TDI, 0.10 and 0.02 MJ/kg, water 26 g/kg, nine plants; [4] line rates,
        model plants, 24-48 h curing; [5] both vertical runs and 4% trim; [6] ABA ban; [7] exotherm formula,
        bands, 55 pphp cap; [8] 66.4 pphp; [9], [10] and [11] fire and TDI figures; [13] 0.8 mg/m3 at
        708 m3/min; [14] limits, from the adopted text. [3] supports 172 plants, 1.35 Mt/a, and 109 plants
        with about 900,000 t/a. Unread: [15] (empty response; second copy excluded by robots.txt). The
        horizontal-machine trim losses in [5] are only in its drawings, so unchecked. Mismatch: the dichloromethane
        run is 73 kg/min total; 43 is polyol only.'
    open:
    - A person must accept the foam type, recipe and 8,000 t/a capacity, which the brief makes a condition
      of the block flow diagram.
    - 'A maintainer must decide whether #1007 or #1149 owns the polyurethane foam process entry.'
    - 'Sources not read: [5] Figs. 6A-6D (drawings, not in the text) carry the 6, 8, 10 and 13% trim losses
      behind the assumed 6% trim; [15] Regulation (EU) 2020/1149 (empty response, second copy excluded
      by robots.txt) carries the 0.1 wt% training threshold. Needed: a person''s reading of the patent
      drawings and [15].'
    - 'Source [1] contradicts a rate: the brief says the dichloromethane run was at 43 kg/min, the patent
      gives 43 kg/min of polyol and 73 kg/min of total chemicals. Needed: correct the rate or name it
      as polyol. The reference case is not affected.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - A polyether polyol entry or dataset is needed for the linked inventory, not for the flowsheet.
    - Heat of reaction, block cooling curve, extraction air and abatement belong to design and HAZOP.
    - Start-up, grade-change and reject losses, and measured hardness, can refine the balance later.
---
# Foams: flexible polyurethane slabstock

[Issue #1007](https://github.com/ChemE-as-Code/process-library/issues/1007) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** It reserves no process ID and claims no maturity.

**Recommendation: model water-blown flexible polyurethane foam at 22.5 kg/m³, made on a continuous horizontal
slabstock line and sold as cured, trimmed blocks.** One tonne of accepted foam takes about **1,137 kg of chemicals**:
716 kg of polyether polyol, 381 kg of TDI, 30 kg of water and 10 kg of additives. About 73 kg leaves as CO₂ and 64 kg as
trim.

- **The recipe comes from a full-width machine run**, not a laboratory cup [1].
- **It runs close to the fire limit.** The industry's rule of thumb puts the block at 163 °C, and 165 °C is the
  usual ceiling [1, 12:37–39; 7, p. 3]. Block temperature is a design constraint, not a footnote.
- **The main library gap is the polyol.** No entry makes a polyether polyol, which is 63% of the feed.

Numbers in brackets refer to the [source register](#source-register), with patents cited as column:line and PDFs by PDF
page. **ASSUMED** marks our own choices, *calculated* our arithmetic, and **OPEN** what we could not source. Tonnes are
metric. *pphp* means parts by weight per hundred parts of polyol.

## Choice of foam

"Foams" covers many products. Foamed plastics have their own issue, #1006, which is being worked on separately and
was not on `main` when this was written. Its scope is extruded polystyrene board, and `expandable-polystyrene-1` covers
bead foam. The page linked in the issue describes research on high-temperature thermoplastic foams and gives no recipe [12].

Flexible polyurethane slabstock is a different product with a large, documented market. Europe, including Russia and
Türkiye, has about 172 slabstock plants making around 1.35 Mt/a [3]. Other briefs assign polyurethane foams to
#1149, so **a maintainer should decide whether #1007 or #1149 carries any later process entry.**

## Product and outlet

| Item | Reference case | Basis |
| --- | --- | --- |
| Type | Conventional polyether foam, TDI-based, without flame retardant | [1, 9:20–38] |
| Density | 22.5 kg/m³ | Measured on a sample piece [1, 9:50–51] |
| Hardness | 2.5–4 kPa | Range of the European 18–25 kg/m³ class [2, p. 9]. **The patent reports no hardness for this run** |
| Uses | Insulation, packaging, building, footwear | Low-density TDI grades [2, p. 9]. Denser grades go into furniture and bedding |
| **Outlet** | **Cured blocks, skins removed, at the plant gate** | ASSUMED |
| **Functional unit** | **1,000 kg of accepted foam, about 44 m³** | Packaging excluded. Volume *calculated* |

## Production options

| Option | Demonstrated scale | Decision |
| --- | --- | --- |
| **Continuous horizontal slabstock** | 181–454 kg/min of chemicals on US lines [4, p. 19]. US model plants average 1,800–17,200 t/a [4, p. 63]. The run used here: 110 kg/min [1, 9:42] | **Reference.** Continuous machines are the European standard [2, p. 10] |
| Continuous vertical slabstock | 37–38 kg/min in patent examples [5, 10:46 and 11:49] | Variant for a small plant. Lowest trim, 4% [5, 11:12] |
| Box foaming, one block per batch | Commercial, but output per box and per year **OPEN**: no citable figure found | Not selected. All six faces need trimming [5, 1:14–19] |
| Moulding | 27 US high-output plants averaging 3,000 t/a [4, p. 59] | Separate product: shaped parts such as car seats, usually denser [4, p. 23] |

The US figures date from the 1990s and are converted from short tons and pounds. In Europe, 109 plants make about
900,000 t/a [3], a mean of about 8,300 t/a (*calculated*).

**Proposed capacity: 8,000 t/a of accepted foam (ASSUMED)**, close to that mean. At 110 kg/min the line would pour for
about 1,380 h/a (*calculated*). Slabstock lines pour in short runs. **Curing space, not line speed, limits the
plant** [4, p. 20].

## Boundary and process chain

**In:** polyol, TDI, water, silicone surfactant, amine and tin catalysts, paper or film, electricity, extraction air.
**Out:** accepted blocks, trim, CO₂, extraction air with TDI, used paper.
**Outside:** making the feeds, cutting to shape, lamination, rebonding of trim, and use.

| Step | What happens | Reference value |
| --- | --- | --- |
| Storage and conditioning | Polyol and TDI are held at a steady temperature | 20 °C, ASSUMED. The other machine patent also uses 20 °C [5, 10:66] |
| Metering | Each stream is pumped separately to the head | 70 kg/min polyol, 110 kg/min in total [1, 9:41–42] |
| Mixing head | Streams are mixed and laid into a trough | Trough volume 35 L [1, 9:15] |
| Rise | The foam expands between moving paper or film webs | Full rise 2.5 m from the trough at 1.8 m/min [1, 9:43–45], so about 1.4 min (*calculated*) |
| Cut-off | The continuous block is sawn into lengths | 6.7 min after pouring. Hot block 1.2 m high and 2.2 m wide [1, 9:46–48] |
| Curing | Blocks stand apart, are monitored and cool | 24–48 h untouched [4, p. 20]. Cooling alone takes 6–12 h [1, 12:42–44] |
| Trimming | Skins are cut off | 6% of the block, see below |
| Scrap handling | Clean trim is baled and sold | Mostly for bonded carpet underlay [4, p. 22] |
| Fume extraction | The tunnel is enclosed and ventilated | Air flow and abatement **OPEN** |

Drawing air through the hot block cools it in 10–15 min [1, 12:45–49]. This is an option for a later design, not part of
the reference.

## Recipe

All seven amounts are from one run [1, 9:20–27]. "Per tonne" is *calculated* and includes the trim.

| Component | pphp | kg per t accepted foam |
| --- | ---: | ---: |
| Polyether triol, 3,500 g/mol, propylene and ethylene oxide | 100.00 | 716.0 |
| TDI 80/20 | 53.24 | 381.2 |
| Water | 4.20 | 30.1 |
| Silicone surfactant | 1.00 | 7.2 |
| Amine catalysts, two solutions (0.05 + 0.15) | 0.20 | 1.4 |
| Tin(II) octoate | 0.20 | 1.4 |
| Physical blowing agent | 0 | 0 |
| **Total** | **158.84** | **1,137.3** |

### Isocyanate index

Molar masses: TDI 174.159, water 18.015, CO₂ 44.009 g/mol. Per 100 g of polyol (*calculated*):

1. Hydroxyl groups: 3 × 100 / 3,500 = **0.0857 mol**. This equals a hydroxyl number of 48. Three groups per molecule is
   the nominal value for a triol (ASSUMED).
2. NCO groups that water needs: 2 × 4.20 / 18.015 = **0.4663 mol**.
3. NCO groups supplied: 2 × 53.24 / 174.159 = **0.6114 mol**.
4. **Index = 0.6114 / (0.0857 + 0.4663) × 100 = 110.8.** The patent does not state an index.

The small hydroxyl content of the catalyst solutions is left out. About 84% of the NCO demand comes from the water, so
**water, not polyol, sets the TDI use.**

### Gas

Water reacts with isocyanate to urea and CO₂:

2 R–NCO + H₂O → R–NH–CO–NH–R + CO₂

All the water is taken to react this way (ASSUMED). It gives 4.20 / 18.015 × 44.009 = **10.26 pphp of CO₂**, 6.46% of the
chemicals. Urethane formation releases nothing.

The index leaves 0.0594 mol of NCO over. It is taken to react within the foam without gas (ASSUMED). The moist-air case
below tests the alternative.

## Material balance

Per tonne of accepted foam (*calculated*).

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Polyol | 716.0 | **Accepted foam** | **1,000.0** |
| TDI | 381.2 | Trim | 63.8 |
| Water | 30.1 | CO₂ | 73.5 |
| Additives | 10.0 | TDI to extraction air | 0.011 |
| **Total** | **1,137.3** | **Total** | **1,137.3** |

**Residual: zero**, because the block mass is found by difference. The checks below are therefore the real test.

**Trim** is 6% of the untrimmed block (ASSUMED). One trough-type horizontal machine shows 6%, and three
older inclined machines show 8, 10 and 13% [5, Figs. 6A–6D]. European plants sell 2–6% of their output as lower-priced
trimmings [2, p. 19]. Start-up, grade-change and rejected blocks come on top and are **OPEN**.

**Paper** is not in the balance. Covering all four faces with 100 g/m² kraft, the weight used in [5, 10:39], would take
about 12 kg/t (*calculated*, coverage ASSUMED).

### Checks against independent data

| Check | Calculated here | Reported | Result |
| --- | ---: | ---: | --- |
| Gas loss, vertical machine, 3.3 pphp water and 4.0 pphp CFC-11 | 7.9% | 8% [5, 10:47] | Agrees |
| Gas loss, same machine, 4.3 pphp water and 1.5 pphp CFC-11 | 7.5% | 8.5% [5, 11:50] | One point low. Cause unknown |
| Foam rate in the reference run | 102.9 kg/min | 106.9 kg/min, from hot block size, speed and density | 4% apart. The density is of a sample, the size is of the hot block |
| TDI per 100 parts of polyol | 53 | About 50, European average [2, p. 15] | Consistent |
| Water per tonne of foam | 30 kg | 26 kg, 18–25 kg/m³ class [2, p. 30] | Consistent. The source allocates part to trim |

The first two rows use the same method as the reference, with all the blowing agent lost.

### Sensitivity

Each case is solved again for 1,000 kg of accepted foam, and each closes.

| Case | Polyol | TDI | Other in | Total in | Trim | CO₂ | Blowing agent out |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Reference** | 716.0 | 381.2 | 40.1 | **1,137.3** | 63.8 | 73.5 | 0 |
| Trim 4% | 701.1 | 373.3 | 39.3 | **1,113.6** | 41.7 | 71.9 | 0 |
| Trim 13% | 773.6 | 411.9 | 43.3 | **1,228.8** | 149.4 | 79.4 | 0 |
| Index 105 | 729.6 | 368.2 | 40.9 | **1,138.7** | 63.8 | 74.9 | 0 |
| Index 100 | 741.8 | 356.6 | 41.5 | **1,140.0** | 63.8 | 76.1 | 0 |
| Excess NCO reacts with moist air | 719.8 | 383.2 | 44.2 | **1,147.1** | 63.8 | 83.3 | 0 |
| Dichloromethane grade, 18 kg/m³ | 699.0 | 398.0 | 80.4 | **1,177.3** | 63.8 | 78.5 | 34.9 |

All values are kg per tonne. Each total also equals accepted foam plus the three outputs, within rounding and 0.01 kg of
TDI. In the moist-air case, "other in" includes 3.9 kg of water from the air.

**Trim matters most.** Going from 4 to 13% adds about 10% to every feed. Index mainly trades TDI for polyol, and it also
changes hardness, so it is not a free choice.

**The dichloromethane case is for comparison only.** It uses 5.0 pphp in a run at 43 kg/min [1, 11:5–38]. The
agent takes no part in the reaction, so all of it is emitted [4, p. 18]. US rules now forbid hazardous air pollutants as
auxiliary blowing agents in slabstock [6].

## Heat, scorch and self-ignition

**This is the main safety issue.** The reactions heat the block, and the foam insulates itself. Too much water can
scorch the foam or set it alight without any outside source [4, p. 18].

ISOPA, the European isocyanate producers' association, gives an estimate for the peak temperature [7, p. 4]:

T (°C) = 69 + raw-material temperature + 1.394 × TDI − 1.17 × dichloromethane, both in pphp

For the reference: 69 + 20 + 1.394 × 53.24 = **163.2 °C** (*calculated*).

| ISOPA band [7, p. 3] | Meaning |
| --- | --- |
| Below 165 °C | Acceptable |
| 165–175 °C | Critical |
| Above 175 °C | High fire risk |

- **The margin is 1.8 °C.** Raw materials at 22 °C instead of 20 °C would use it up.
- ISOPA also caps TDI at 55 pphp without dichloromethane [7, p. 4]. The reference is at 53.2. An index of 115 would
  need 55.3 (*calculated*), so the index cannot be raised that far.
- **Not every published recipe is safe at block scale.** One patent's free-rise sample uses 66.4 pphp of TDI [8, Comparative Example 1].
  The same formula gives 182 °C.
- The peak can come 4–6 h after foaming [7, p. 3], long after the block has left the line.

**Design needs:** a meter trip on TDI and water ratio, temperature probes in blocks, spacing between blocks, a separate
curing hall, and a route to move a hot block outside. ISOPA says to separate start, grade-change and end blocks, because
they carry the highest risk, and to use only polyols stabilised for slabstock [7, p. 6–7].

**Stored foam is a large fire load.** Once lit it burns fast, with dense toxic smoke, and storage areas need detection,
alarms and sprinklers [9, p. 1–2]. Trim should not be allowed to build up [9, p. 2].

The heat of reaction in kJ/kg is **OPEN**. The ISOPA formula is a screening rule, not an energy balance.

## Isocyanate emissions and exposure

| Item | Value | Basis |
| --- | --- | --- |
| TDI lost to air | Below about 28 g per tonne of TDI | Industry estimate of under 25 g per ton, given as 0.0028% [10, p. 4]. The two agree if the ton is a US short ton |
| Per tonne of accepted foam | Up to 11 g | *Calculated*, at the upper bound |
| During pouring at 110 kg/min | Up to 1.0 g/min | *Calculated* |
| Stack concentration before carbon filters | 0.4 and 0.6 mg/m³ at two plants | *Calculated* from measured mass and fan rate [11, p. 8 and 14] |
| European stacks | 0.15–6 mg/m³ | [10, p. 4] |
| Permit example, one slabstock plant in Canada | 0.8 mg/m³ at up to 708 m³/min | [13, p. 2] |

At that Canadian air flow, our upper bound gives about 1.5 mg/m³, **above that permit limit**. A design should
therefore assume abatement, such as the carbon filters in [11], until measured data show otherwise.

**Workplace limits in the EU**, for all diisocyanates and measured as NCO [14, Annex I]:

| Period | 8 hours | Short-term |
| --- | ---: | ---: |
| Until 31 December 2028 | 10 µg/m³ | 20 µg/m³ |
| Afterwards | 6 µg/m³ | 12 µg/m³ |

6 µg/m³ of NCO equals about 12 µg/m³ of TDI (*calculated*). Stack air is some 30 to 50 times higher, so the tunnel must be
enclosed and under suction. TDI sensitises skin and airways. Users also need training under REACH unless the
product holds less than 0.1 wt% of diisocyanates [15, para. 1].

Amine catalyst emissions, dust from cutting, and volatile residues in the foam are **OPEN**.

## Energy

| Use | Per tonne of foam | Basis |
| --- | ---: | --- |
| Electricity | 28 kWh | 0.10 MJ/kg, 18–25 kg/m³ class [2, p. 24] |
| Heat | 6 kWh | 0.02 MJ/kg, same place |

These are averages from nine European plants in 2013 [2, p. 3–4], with some of the burden allocated to trim by price. The
source is rounded to 0.01 MJ/kg, so the heat figure is only good to about a quarter. **Plant energy is about 1% of
the cradle-to-gate demand** [2, p. 23–24]. The feeds decide the footprint.

The 73.5 kg/t of CO₂ is a direct process emission, and its carbon comes from the TDI. An inventory must count it as
fossil if the TDI is fossil.

## Library links

| Entry | Relation |
| --- | --- |
| [`tdi-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/tdi-1) | Supplies the TDI in the right 80:20 grade. 8,000 t/a of foam needs about 3,050 t/a, 3% of its 100 kt/a |
| **Polyether polyol, #1147** | **Gap: no entry supplies it.** `propylene-oxide-1`, `ethylene-oxide-1` and `glycerol-1` cover likely monomers and starter |
| [`polyester-polyols-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/polyester-polyols-1) | **Does not fit.** It makes an adipate diol of about 2,000 g/mol, and this recipe needs a polyether triol of 3,500 g/mol. Polyester foam is a separate, smaller grade, about 50,000 t/a in Europe [3] |
| [`mdi-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/mdi-1) | Not used here. Feed for viscoelastic grades |
| [`polyurethane-recycling-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/polyurethane-recycling-1) | Possible outlet for clean trim, but its case is MDI foam. TDI foam would release a different amine, toluenediamine |
| [Polyurethane prepolymers](1516-polyurethane-prepolymers.md) | Same chemistry, no foaming. This recipe mixes all feeds in one step and buys no prepolymer |
| Surfactant and catalysts | No producer checked. About 10 kg/t in total |

## Open points

1. A polyether polyol entry or an open dataset for it. **This blocks a linked inventory.**
2. Whether #1007 or #1149 carries a process entry.
3. Measured hardness for the reference recipe.
4. Losses at start-up, grade change and rejection.
5. Measured TDI emission with its air flow, and the abatement needed.
6. Heat of reaction and a cooling curve for a full-size block.
7. Output of box foaming, for a fair comparison of small plants.

**Next step:** a person accepts the foam, recipe and capacity. Then a block flow diagram can follow.

## Source register

All sources were read on 2026-12-29. Only facts and numbers are used, in our own words. No text, tables or figures are
copied. Patents are public documents, and citing them gives no right to practise them.

| Ref | Source | Parts read | Reuse terms |
| --- | --- | --- | --- |
| 1 | [US 7,179,410 B2](https://patents.google.com/patent/US7179410B2/en), *Foam plastics manufacturing method and machine* | Columns 9–12 of the page images | Public patent, facts only |
| 2 | EUROPUR, [Eco-profile of flexible polyurethane foam](https://europur.org/wp-content/uploads/2023/05/Ecoprofile-PU-Foam-2015.pdf), August 2015 | PDF pages 1–24 and 30. A [later revision](https://europur.org/flexible-pu-foam/ecoprofile-of-pu-flexible-foam/) exists and was not found as a file | No open licence seen, facts only |
| 3 | EUROPUR, [Industry data](https://europur.org/flexible-pu-foam/industry-data/) | Production section. Undated | Copyright EUROPUR, facts only |
| 4 | US EPA, [Economic impact analysis of the flexible polyurethane foam rule](https://www.epa.gov/sites/default/files/2020-07/documents/flexible-polyurethane_eia_neshap_proposal_09-1996.pdf), September 1996 | PDF pages 17–24, 59 and 63 | US government report. Contractor and third-party content not checked, facts only |
| 5 | [US 4,504,429](https://patents.google.com/patent/US4504429A/en), *Method and apparatus for the continuous upward production of foamed material*, 1985 | Columns 1–2 and 9–14, Figs. 6A–6D | Public patent, facts only |
| 6 | [40 CFR 63.1297](https://www.law.cornell.edu/cfr/text/40/63.1297) | Whole section, in the Cornell copy | US federal regulation, public domain |
| 7 | ISOPA, [Exotherm management in flexible slabstock foam](https://www.isopa.org/wp-content/uploads/2022/10/exotherm-slide-pack-2019.pdf), 2019 | All 13 pages | No open licence seen, facts only. ISOPA gives no warranty |
| 8 | [US 6,344,494 B1](https://patents.google.com/patent/US6344494B1/en), *Use of low unsaturated polyether polyols in slabstock foam applications* | Comparative Example 1, in the web text without column numbers | Public patent, facts only |
| 9 | Polyurethane Foam Association, [InTouch 14 (2)](https://pfa.org/wp-content/uploads/2019/02/InTouch_V14_2_hr.pdf), November 2011 | Pages 1–2 | No open licence seen, facts only |
| 10 | American Chemistry Council, [TDI in the environment](https://www.americanchemistry.com/content/download/11462/file/TDI-in-the-Environment.pdf) | Page 4. It quotes Chapman (1994), which was not read | No open licence seen, facts only |
| 11 | Covestro, [presentation on the TDI and MDI emission tool](https://19january2017snapshot.epa.gov/sites/production/files/2016-11/documents/tian_rcap_epa_tri.pdf), hosted by US EPA, 2016 | Pages 8 and 12–14 | No open licence seen, facts only |
| 12 | Fraunhofer ICT, [High-performance foams](https://www.ict.fraunhofer.de/content/dam/ict/en/documents/media/pe/st/250052_High-performance-foams.pdf) | Both pages. Link from the issue | No open licence seen, no values used |
| 13 | Metro Vancouver, [air quality permit GVA0237, A-Z Foam Ltd.](https://metrovancouver.org/services/environmental-regulation-enforcement/air-quality-regulatory-program/AirQualityPermits/0237%20-%20A-Z%20Foam%20Ltd.%20-%20Air%20Quality%20Permit%20Amendment%20-%20Issued%20November%2022,%202023.pdf), amended 22 November 2023 | Page 2 | Public permit, facts only |
| 14 | [Directive (EU) 2024/869](https://eur-lex.europa.eu/eli/dir/2024/869/oj) | Annex I, read in the [adopted text PE 81/2023](https://data.consilium.europa.eu/doc/document/PE-81-2023-INIT/en/pdf), PDF page 27. The Official Journal copy did not load | EU legal text, facts only |
| 15 | [Commission Regulation (EU) 2020/1149](https://eur-lex.europa.eu/eli/reg/2020/1149/oj) | Annex, in the [copy on legislation.gov.uk](https://www.legislation.gov.uk/eur/2020/1149/annex) | EU legal text, facts only |

**Not used:** the Ullmann and Kirk-Othmer entries on foams named in the issue were not read. A Maryland permit application
for a new slabstock plant refused automated access, so its emission factor is not cited.
