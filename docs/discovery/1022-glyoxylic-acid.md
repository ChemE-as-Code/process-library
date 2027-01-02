---
stage: design-brief/v1
issue: 1022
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
  target: absent
acceptance:
  brief:
    document: 1022-glyoxylic-acid.md
    issue: 1022
    author: claude
  sha256: 523a9e4838c3fffd0c04bdeaf1371a1a70fe6a6db75443d2204d46f763999e4a
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product sets 1,000 kg of acid on a 100% basis delivered as 2,000 kg of 50% solution,
          and Capacity adds an ASSUMED 25,000 t/a of solution, 12,500 t/a of acid at 1.56 t/h over 8,000
          h.
      feeds:
        state: present
        evidence: Boundary and the reference table fix purchased 40% glyoxal (2,645 kg), 60% nitric acid
          (567 kg), oxygen 180.3 kg for NO recovery and 24 kg of hydrochloric acid make-up per tonne of
          acid.
      product_grade_state:
        state: present
        evidence: Product gives 50 wt% solution, at least 95% pure on a dry basis, nitric acid below 0.1%
          of the solution, with reseller limits of 1% oxalic and 0.5% glyoxal noted and producer limits
          OPEN.
      route:
        state: present
        evidence: Routes and demonstrated scale selects nitric acid oxidation of purchased glyoxal with
          hydrochloric acid present, keeps oxygen as the main variant and the maleic anhydride/ozone route
          as a second reference, and rejects electrolysis.
      boundary:
        state: present
        evidence: 'Boundary and process chain lists inside (oxidation, concentration, two oxalic acid
          separations, finishing, off-gas absorption, HCl recovery), purchased streams and what stays
          outside, with glyoxal production left to #1021.'
      assumptions:
        state: present
        evidence: 'Marked: 97.5% conversion and 78% yield carried over from the oxygen patent, 92% of
          lost glyoxal to oxalic acid, 95% recovery after the reactor, the 100% basis for the 100 kg N2O
          factor, all other reduced nitrogen as NO, 90% NO recovery and the residual acids in the product.'
      comparison:
        state: present
        evidence: The electron count ties N2O to nitric acid and is tested against patent Example 2 (3.305
          against 3.30 kmol of electrons), against the plant's own nitric acid purchases (0.32-0.36 t/t
          at 60% strength against the 0.340 t/t the reference needs) and against oxalic-acid-1's 6.7 kg
          N2O/t.
      target:
        state: absent
        evidence: Read the whole file. 'Before building the process' is seven data requests (measured
          N2O, which version plants run, the off-gas patent, specifications, steam and power, solubility,
          whether to add the maleic route); no next output such as a BFD or stream table is named.
    consistency:
      confirmed: true
      evidence: 'Recomputed the whole balance: 1,052.6 kg acid made = 14.22 kmol, 18.23 kmol glyoxal =
        1,058 kg, 3.27 kmol to oxalic and 0.28 to CO2, 43.2 kmol of electrons, 2.27 kmol N2O taking 18.2,
        8.35 kmol NO, 812 kg nitric acid reacted, 473 recovered and 340 fresh; the reference table closing
        at 3,415.6 kg with carbon 437.9 and nitrogen 75.6 kg, including the 398.2 kg of oxalic dihydrate
        once the 10 kg left in the product is taken out; the 96.4% dry purity and the 74% overall yield;
        the oxygen variant (12.5 kg nitric acid, 4 kg N2O, 339.9 kg oxygen from the same electron count);
        all eight sensitivity rows, including the 70% selectivity row which only reproduces if read as
        selectivity at 97.5% conversion (1,209 kg glyoxal); the 20-30% and 61% N2O shares of the raw off-gas;
        the plant nitric acid table for all three years (0.496 t/t theoretical, 58-62% and 85-90% strength
        needed); the ozone route''s 704 kg maleic anhydride and 345 kg ozone; the 7.1 kWh/kg cell energy;
        the 95% electrodialysis recovery; and 27.3 against 1.1 t CO2e/t at GWP 273. All agree; the 95.2%
        dry purity at 94.7% conversion comes out at 94.9-95.2% depending on whether the residual mineral
        acids are counted, which does not change the conclusion.'
    sources:
      confirmed: false
      evidence: 'Confirmed in the prospectus: 40,000 t/a of 50% solution designed for 2020 and 2021 (37,708
        in 2019), output 41,630 t in 2019 and 27,194 t in 2021, the 37.26% share, global output rising
        to 111,700 t by 2019, the nitroimidazole outputs and the nitric acid purchases of 18,667, 14,465
        and 12,390 t. The Japanese inventory gives the measured 99 kg N2O per tonne produced, used to
        2011 only. The reseller limits (0.5% glyoxal, 1% oxalate) and the preparation hazard are confirmed.
        The step order is on a flow diagram that carries no readable text, so it is unchecked.'
    open:
    - 'Sources that could not be retrieved carry the reaction numbers and the product definition. The
      five US patents (5), (6), (8), (11) and (13), which carry the 97.5% conversion and 78% yield of
      the reference case, the hydrochloric acid effect and the under-0.1% residual nitric acid, the electrodialysis
      recovery, the electrochemical cell and the ozone yields, returned empty documents. The EU implementing
      regulations (4), carrying the product definition of at least 95% purity, the producers, their routes
      and the WeylChem capacity, returned no text, and the US reporting rule (3) with the 100 kg default
      factor is excluded by robots rules. Needed: a reading of (5) and (6) first, then (4).'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Whether the 99 and 100 kg/t N2O factors are per tonne of solution or of acid is unresolved and changes
      fresh nitric acid by about 1.7 times; it needs a measurement with the basis stated.
    - Which version large plants run, nitric acid or oxygen with a trace of nitric acid, needs evidence
      before an inventory is fixed.
    - Steam, power, refrigeration and the oxalic acid solubility that sets the crystallisation temperatures
      are later design data.
---
# Glyoxylic acid (50% aqueous solution) by nitric acid oxidation of glyoxal

[Issue #1022](https://github.com/ChemE-as-Code/process-library/issues/1022) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** Discovery only: no process ID is reserved and no maturity is claimed.

**Recommendation: model the oxidation of purchased 40% glyoxal solution with nitric acid, sold as 50% glyoxylic acid
solution.** Glyoxal production stays outside, in [issue #1021](https://github.com/ChemE-as-Code/process-library/issues/1021).

**Main findings**

- **The route runs at 40,000 t/a of solution** at Hubei Hongyuan in China, which made 41,630 t in 2019 [1, pp. 177–179].
- **Nitrous oxide (N₂O) dominates the climate impact of the reaction step.** The reporting factors are 99 and 100 kg per
  tonne of product [2, 3]. That is about 27 t of CO₂-equivalent per tonne of acid before any treatment (*calculated*).
- **Two routes are commercial, not one.** Xinjiang Guolin starts from maleic anhydride [4, recital 276].
- **Oxygen could replace most of the nitric acid.** A patent from the French production site shows it at 20 L scale [5].
  Whether any plant uses it is **OPEN**.
- **Steam, power and the fate of N₂O in a real plant are OPEN.**

**ASSUMED** marks a value chosen here, *calculated* our own arithmetic, and **OPEN** a value not found. Patents are
cited as column:line. For source 1, "p." is the page of the PDF. Numbers in brackets refer to the
[source register](#source-register). "Acid" means glyoxylic acid counted as 100% C₂H₂O₃.

## Product

| Item | Reference | Basis |
| --- | --- | --- |
| Product | Glyoxylic acid in water, CAS 298-12-4 | [4, recital 17] |
| Strength | 50% by weight | One of two traded forms; the other is monohydrate crystals [4, recital 194] |
| Purity, dry basis | At least 95% | Product definition in the EU trade case [4, recital 17] |
| Nitric acid | Below 0.1% of the solution | Usual commercial demand, according to [6, 1:33–37] |
| Oxalic acid, glyoxal | Producer limits **OPEN** | One reseller lists at most 1% and 0.5% of the solution [7] |
| Uses | Antibiotics, vanillin, chelated fertilisers, allantoin | [4, recital 18] |

**Functional unit: 1,000 kg of acid (100% basis), delivered as 2,000 kg of 50% solution at the plant gate.**

**Always state the basis.** Trade tonnages are mostly tonnes of 50% solution. Hongyuan's 41,630 t and its 37.26% market
share in 2019 [1, pp. 158, 179] give a world output of 111,700 t. This matches the 111,700 t the prospectus quotes
[1, p. 150], so that figure is solution too, or about 56,000 t of acid (*calculated*).

## Routes and demonstrated scale

| Route | Demonstrated scale | Decision |
| --- | --- | --- |
| **Glyoxal and nitric acid** | **40,000 t/a of 50% solution** at Hongyuan, 2020 and 2021; output 41,630 t in 2019 and 27,194 t in 2021 [1, pp. 177–179]. The company owns a patent on the off-gas of this oxidation and says its technology is in use [1, p. 215] | **Reference** |
| Glyoxal and oxygen, a little nitric acid | 20 L reactor, 78% yield [5, 3:65 to 4:38]; 100 kg batch with 95% yield on converted glyoxal [8, 4:41 to 5:11]. Plant use **OPEN** | Main variant, for low N₂O |
| Maleic anhydride or its ester, with ozone | Commercial. Guolin uses maleic anhydride [4, recital 276] and announced 25,000 t/a of crystals by ozone oxidation [9]; capacity built **OPEN**. A plant in Linz, Austria, used dimethyl maleate, methanol and ozone; its capacity is **OPEN** [10, p. 1] | Second reference, if modelled later |
| Oxalic acid, electrolysis | Laboratory cell with 12.5 cm² of cathode [11, 3:50 to 4:15]. Pilot-size cells reported in 1980 [12]. Commercial plant **OPEN** | Not selected |

**WeylChem Lamotte, France,** is the only known EU producer. It has 25,000–28,000 t/a of capacity, and oxalic acid is its
by-product [4, recitals 186 and 212–214]. The regulation does not name its feed, so its route is **OPEN**, though oxalic
acid fits glyoxal oxidation. The EU range for its 2021 output, 23,000–26,000 t, is more than twice the 10,200 t that
follows from the market shares in source 1 (*calculated*). We trust the EU figure, which came from the producer.

### Why nitric acid

- **Proven scale and output** are public, and the EU calls this kind of process the mainstream one [4, recital 95].
- **The feeds connect** to #1021 and to `nitric-acid-1`.
- **The chemistry closes.** One patent example accounts for carbon, nitrogen and oxidation at once (see
  [Checks](#checks)).

### Why not the others

- **Ozone.** Yields are high: 94% from maleic anhydride to the methyl ester form [13, 6:28–34], then nearly complete
  hydrolysis [13, 7:23–28]. About 700 kg of maleic anhydride and 345 kg of ozone per tonne of acid would be needed at
  that yield (*calculated*). But ozone power is **OPEN**, and the Linz unit exploded twice (see [Hazards](#hazards)).
- **Electrolysis.** The laboratory cell ran at 8 V and 81.6% current efficiency [11, 3:67 to 4:14], or 7.1 kWh per kg of
  acid for the cell alone (*calculated*). It needs about 1.4 t of oxalic acid per tonne, at 86.7% yield.

## Boundary and process chain

- **Inside:** oxidation, concentration, oxalic acid crystallisation, finishing, off-gas absorption, hydrochloric acid
  recovery.
- **Purchased:** 40% glyoxal, 60% nitric acid, oxygen or air, hydrochloric acid, steam, power, cooling.
- **Out:** 50% solution, oxalic acid dihydrate, treated off-gas, wastewater.
- **Outside:** glyoxal, nitric acid and oxygen production, crystalline acid, wastewater treatment plant.

The order of steps 1 to 6 follows Hongyuan's flow diagram [1, p. 108]. The conditions come from patents.

| Step | What happens | Known conditions |
| --- | --- | --- |
| 1. Oxidation | Nitric acid is fed slowly into glyoxal solution that contains hydrochloric acid | 40 °C, 4 h feed and 1 h hold [6, 6:65 to 7:10] |
| 2. First concentration | Water and hydrochloric acid evaporate | Evaporation named in [6, 6:1–7]; pressure **OPEN** |
| 3. Cooling and centrifuge | Oxalic acid crystallises | Temperature **OPEN** |
| 4. Freezing and centrifuge | More oxalic acid is removed | Temperature **OPEN** |
| 5. Second concentration | Back to product strength | **OPEN** |
| 6. Blending and packing | 40% and 50% grades | [1, p. 108] |
| 7. Off-gas | Nitric oxide is oxidised with air and absorbed in water as nitric acid | [6, 4:48–54] |

**Hydrochloric acid** at 6% or more keeps nitric acid from building up and leaves less than 0.1% in the solution
[6, 3:9–16 and 5:56–64]. Without it, 2–3% remains and must be removed by ion exchange or electrodialysis [6, 1:25–48].
The EU lists hydrochloric acid among the consumables of the Chinese producers [4, Table 1], but not what it is used for.

**The electrodialysis alternative** loses acid: 100 kg of solution at 24.5% became 120 kg at 19.4%, a recovery of 95%
(*calculated* from [8, 6:7–25]).

## Reactions

| Reaction | Role | Electrons per mol of glyoxal |
| --- | --- | ---: |
| C₂H₂O₂ + H₂O → C₂H₂O₃ + 2 H⁺ + 2 e⁻ | Glyoxylic acid | 2 |
| C₂H₂O₂ + 2 H₂O → C₂H₂O₄ + 4 H⁺ + 4 e⁻ | Oxalic acid | 4 |
| C₂H₂O₂ + 2 H₂O → 2 CO₂ + 6 H⁺ + 6 e⁻ | Full oxidation | 6 |

Nitric acid takes up 3 electrons per nitrogen when it forms nitric oxide (NO) and 4 when it forms N₂O. Oxygen takes up
4 per molecule. This count links the yields to the nitric acid use, so N₂O cannot be chosen on its own.

## Material balance

### Basis

| Input | Value | Source |
| --- | ---: | --- |
| Glyoxal conversion | 97.5% | [5, 4:32–34] |
| Yield of acid on glyoxal fed, in the reactor | 78% | [5, 4:32–34] |
| Lost glyoxal going to oxalic acid | 92%, rest to CO₂ | **ASSUMED**, from the 14.2 to 1.2 ratio in [Checks](#checks) |
| Acid and glyoxal recovered after the reactor | 95% | **ASSUMED** |
| N₂O | 100 kg per tonne of acid | [3, Table 1]; the 100% basis is **ASSUMED** |
| Other reduced nitrogen | All NO | **ASSUMED**, supported by [6, 6:15–20] |
| NO recovered as nitric acid | 90% | **ASSUMED** |
| Oxalic, nitric and hydrochloric acid left in the product | 10, 1 and 1 kg | **ASSUMED** |
| Hydrochloric acid lost from its loop | 23 kg | **ASSUMED**, about 5% of a 435 kg charge [5, 4:16–18] |

The yields come from the oxygen patent and are carried over to nitric acid (**ASSUMED**). They were chosen because the
product must be 95% pure, as explained [below](#purity-sets-the-conversion).

### Arithmetic

- **Acid made:** 1,000 / 0.95 = 1,052.6 kg = 14.22 kmol.
- **Glyoxal fed:** 14.22 / 0.78 = 18.23 kmol = 1,058 kg.
- **Lost glyoxal:** 18.23 × (0.975 − 0.78) = 3.55 kmol, of which 3.27 to oxalic acid and 0.28 to CO₂.
- **Electrons:** 2 × 14.22 + 4 × 3.27 + 6 × 0.28 = 43.2 kmol.
- **N₂O:** 100 / 44.013 = 2.27 kmol, taking 18.2 kmol of electrons.
- **NO:** (43.2 − 18.2) / 3 = 8.35 kmol = 250 kg.
- **Nitric acid reacted:** 8.35 + 2 × 2.27 = 12.89 kmol = 812 kg.
- **Nitric acid recovered:** 0.9 × 8.35 = 7.51 kmol = 473 kg, by 4 NO + 3 O₂ + 2 H₂O → 4 HNO₃.
- **Fresh nitric acid:** 812 − 473 + 1 = 340 kg.

### Reference case, per 1,000 kg of acid

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Glyoxal | 1,057.9 | **Glyoxylic acid in product** | **1,000.0** |
| Water with the glyoxal (40% solution) | 1,586.8 | Glyoxal in product | 25.1 |
| Fresh nitric acid, 100% | 339.9 | Oxalic, nitric and hydrochloric acid in product | 12.0 |
| Water with the nitric acid (60%) | 226.6 | Water in product | 962.9 |
| Oxygen for NO recovery | 180.3 | Oxalic acid dihydrate | 398.2 |
| Hydrochloric acid make-up | 24.0 | N₂O | 100.0 |
| | | NO not recovered | 25.1 |
| | | CO₂ | 25.0 |
| | | Acid and glyoxal lost to effluent | 53.9 |
| | | Hydrochloric acid lost | 23.0 |
| | | Water removed | 790.3 |
| **Total** | **3,415.6** | **Total** | **3,415.6** |

- **Residual: 0.0 kg in total.** Carbon (437.9 kg) and nitrogen (75.6 kg) also close, as does oxygen.
- **What this shows:** the arithmetic is consistent. Water removed is found by difference, so the closure does not prove
  that a plant behaves this way.
- **Purchased streams:** 2,645 kg of 40% glyoxal and 567 kg of 60% nitric acid.
- **Overall yield:** 74% of the glyoxal fed ends up as acid in the product.
- **Air:** its nitrogen is left out of the table on both sides.

### Purity sets the conversion

Unreacted glyoxal is hard to separate, so it stays with the acid (**ASSUMED**). At the 94.7% conversion of
[6, 7:8–10], glyoxal alone brings the dry purity down to 95.2%, and any oxalic acid pushes it below the 95% limit. At
97.5% conversion the reference product reaches **96.4%** (*calculated*).

It still holds 1.3% glyoxal. The reseller limit of 0.5% [7] would need about 99% conversion or a separation step.

### Oxygen variant

Same yields, with oxygen as the oxidant. The patent reports that less than 0.01 mol of nitric acid is consumed per mol of
glyoxal [5, 4:35–37]. We use 0.01 and count it all as N₂O (**ASSUMED**, the least favourable reading).

| Per 1,000 kg of acid | Nitric acid reference | Oxygen variant |
| --- | ---: | ---: |
| Glyoxal, kg | 1,057.9 | 1,057.9 |
| Fresh nitric acid, kg | 339.9 | 12.5 |
| Oxygen, kg | 180.3 | 339.9 |
| N₂O, kg | 100 | 4 |
| Oxalic acid dihydrate, kg | 398.2 | 398.2 |
| Residual, kg | 0.0 | 0.0 |

**Not included:** the patent charges 0.03 mol of nitric acid per mol of glyoxal (*calculated* from [5, 4:16–22]). The
part not consumed stays in the liquor and must be recovered or removed.

### Sensitivity

Each case is balanced again in full. All values are kg per 1,000 kg of acid.

| Case | Glyoxal | Fresh nitric acid | Oxalic dihydrate | N₂O | NO not recovered | Residual |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **Reference** | **1,058** | **340** | **398** | **100** | **25** | **0.0** |
| No N₂O | 1,058 | 92 | 398 | 0 | 43 | 0.0 |
| N₂O 132 kg | 1,058 | 419 | 398 | 132 | 19 | 0.0 |
| N₂O 200 kg (factor read per tonne of solution) | 1,058 | 588 | 398 | 200 | 7 | 0.0 |
| NO recovery 69% | 1,058 | 450 | 398 | 100 | 78 | 0.0 |
| Selectivity 70% instead of 80% | 1,209 | 362 | 693 | 100 | 36 | 0.0 |
| Half of the lost glyoxal to CO₂ | 1,058 | 346 | 210 | 100 | 28 | 0.0 |
| Recovery 90% instead of 95% | 1,117 | 345 | 421 | 100 | 27 | 0.0 |

The 69% is a laboratory value: 0.49 mol recovered of 0.707 mol charged [6, 6:45–63]. That example prints a product mass
larger than its feed, so we use nothing else from it.

### Checks

**Patent example.** Example 2 of [6, 6:65 to 7:10] fed 435 g of 19.96% glyoxal and 154 g of 45% nitric acid. Its solution
mass, not printed, is 548 g if worked back from the 0.84% glyoxal left. Then, of the glyoxal converted:

- 84.6% became glyoxylic acid (the patent says 84.7%), 14.2% oxalic acid, and 1.2% is left over, counted here as CO₂.
- These products need 3.31 mol of electrons. The nitric acid supplies 3.30 mol if it all forms NO.
- So this run leaves almost no room for N₂O. The patent says the same in words [6, 6:15–20].

**Plant nitric acid.** Whether the plant data fit the reference is **OPEN**, because the prospectus does not give the
strength of the nitric acid as bought. Hongyuan also nitrates 2-methylimidazole to 2-methyl-5-nitroimidazole with a mixed
acid [1, p. 109]. We take its nitric acid to come from the same purchases (**ASSUMED**). The comparison is made in pure
HNO₃, for a mass fraction *w* in the purchased solution:

- HNO₃ left per tonne of acid = (*w* × purchase − 0.496 × nitroimidazole output) / acid output.
- 0.496 t/t is the theoretical need, one mol of HNO₃ per mol of nitroimidazole (63.012 / 127.103).
- Acid output is half the output of 50% solution.

| Year | Nitric acid bought, t as solution | Nitroimidazole output, t | HNO₃ for nitration, t | Acid output, t | HNO₃ left at *w* = 60%, t/t of acid | *w* needed, reference (0.340 t/t) | *w* needed, 200 kg N₂O (0.588 t/t) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2019 | 18,667 | 7,562 | 3,749 | 20,815 | 0.36 | 58% | 86% |
| 2020 | 14,465 | 6,644 | 3,294 | 15,233 | 0.35 | 59% | 85% |
| 2021 | 12,390 | 6,247 | 3,097 | 13,597 | 0.32 | 62% | 90% |

The first two data columns and the solution output are from [1, pp. 179, 194]; the rest is *calculated*. The 60% is only
an example, the strength **ASSUMED** for the reference feed.

- **Reference:** the purchases cover it only if the acid bought was at least 58–62% HNO₃, depending on the year.
- **200 kg N₂O case:** this needs at least 85–90% HNO₃.
- **The real limits are probably higher.** Nitration uses more than the theoretical amount unless its excess is recovered,
  and any other use of nitric acid on the site adds to the need. The metronidazole line also prepares a mixed acid, whose
  composition is not given [1, p. 109]. Stock changes are ignored and could act either way.

**Plant glyoxal.** Glyoxal made but not sold, less the theoretical need of the same imidazole, is 1.16–1.23 t per tonne
of acid (*calculated* from [1, pp. 179, 304] and output in [14, p. 109], as 40% solution, **ASSUMED**). The reference
needs 1.06 t. That is somewhat better than the plant data suggest, so the 70% selectivity case, at 1.21 t, deserves equal
attention.

## Nitrogen oxides and N₂O

| Evidence | Value | What it covers |
| --- | --- | --- |
| Japan, national inventory [2, p. 1] | 99 kg per tonne of product | **Measured** off-gas flow and N₂O content at one producer, up to 2011 |
| US reporting rule [3, Table 1] | 100 kg per tonne of product | Default before treatment, not a measurement |
| Older nitric acid processes [6, 5:52–55] | 20–30% N₂O in the off-gas | Statement in a patent |
| With hydrochloric acid [6, 6:15–20] | "Very small" amount | Statement in a patent, no number |
| With oxygen [5, 4:35–37] | Nitric acid use under 0.01 mol/mol | Gas analysis at 20 L scale |

**These sources disagree by process version.** Neither inventory says whether hydrochloric acid was present. The
reference combines a plant N₂O factor with patent yields, which is cautious but not a measurement of one plant.

**Tonne of acid or of solution?** Neither inventory says. In our balance, 20–30% N₂O in the raw off-gas (N₂O, NO and CO₂)
corresponds to 99–132 kg per tonne of 100% acid (*calculated*). At 200 kg the share would be 61%. This supports the 100%
basis but does not settle it.

**Recovery.** NO can be oxidised and absorbed as nitric acid. N₂O cannot, and is lost [6, 6:8–15]. Each kilogram of N₂O
therefore costs 2.86 kg of nitric acid. The NO left after absorption needs further treatment before release.

**Abatement.** Hongyuan holds a patent on treating this off-gas [1, pp. 203, 215]. We could not read it. Whether any
plant destroys its N₂O, and how well, is **OPEN**. The reference takes no credit.

**Climate effect.** At a factor of 273 [15], 100 kg of N₂O equals 27.3 t of CO₂ per tonne of acid. The oxygen variant
gives 1.1 t.

### Comparison with `oxalic-acid-1`

[Decision D-005 of `oxalic-acid-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/oxalic-acid-1/DESIGN.md)
uses 6.7 kg of N₂O per tonne of anhydrous oxalic acid.

- **That figure must not be used here.** It is an assumption for ethylene glycol in sulfuric acid under oxygen, set from
  5% slack in a laboratory nitric acid balance.
- **The reverse also holds.** That entry keeps the 99 and 100 kg/t factors as sensitivity cases only, because they belong
  to glyoxal oxidation. For this product they are the direct evidence.
- **One method is shared:** the nitric acid balance limits the N₂O. Here the electron count does the same job.

## Energy

| Item | Per 1,000 kg of acid | Status |
| --- | ---: | --- |
| Water removed | 790 kg | *Calculated*, by difference |
| Heat to evaporate it once | 1.8 GJ | *Calculated* at 2.3 MJ/kg (**ASSUMED**). Leaves out reflux, acid recycle and heat losses, so a plant may need more; reusing vapour would need less |
| Reaction heat, oxygen variant | About 6 GJ to cooling | *Calculated* from jacket duty and oxygen rate in Examples 2 and 3 [5, 5:41–45 and 6:6–11], 564 and 590 kJ per mol O₂. Example 4 does not fit this and is left out |
| Reaction heat, nitric acid reference | **OPEN** | Part of the heat moves to the NO absorber |
| Steam, power, refrigeration | **OPEN** | No plant value found |

The EU lists electricity, natural gas and 13 bar steam as inputs, but publishes prices, not amounts [4, Table 1].

## Co-products and effluent

| Stream | Per 1,000 kg of acid | Route |
| --- | ---: | --- |
| Oxalic acid dihydrate | 398 kg | Saleable. Hongyuan reports it as a by-product with its own sales [1, pp. 303–304]. Purity **OPEN** |
| Unreacted glyoxal | 26 kg | 25 kg leaves in the product, 1 kg in the effluent |
| Lost acid | 53 kg | Wastewater, treated outside the boundary |
| Water removed | 790 kg | Carries hydrochloric acid. Reuse is reported in general terms [1, p. 215]; share **OPEN** |
| Hydrochloric acid | 23 kg | Scrubber or neutralisation. Real loss **OPEN** |
| Off-gas | 100 kg N₂O, 25 kg NO, 25 kg CO₂ | See above |

**Allocation matters.** The process makes 0.28 kg of oxalic acid (anhydrous) per kg of acid, and N₂O is said to form when
glyoxylic acid is over-oxidised to oxalic acid [2, p. 1]. A later model should show results with and without a credit.

## Hazards

| Hazard | Evidence | Consequence |
| --- | --- | --- |
| Runaway oxidation | Making this acid from nitric acid and glyoxal has led to explosions [16]. Nitric acid can build up and then react at once with a burst of nitrogen oxides [6, 6:26–35] | Slow dosing, spare cooling, a stop on nitric acid feed, emergency venting |
| Toxic gas | Nitrogen oxides in the off-gas | Closed system, absorber on standby power |
| Corrosion | Hydrochloric and nitric acid together, similar to aqua regia [6, 2:21–28] | Enamelled or lined equipment; the patent reactor was enamelled steel [5, 3:65] |
| Ozone route | Two explosions at Linz. In August 2003, 20 people were hurt; the likely start was a leak of methanol and peroxide into the insulation. In August 2004 it happened again at restart, cause not found [10, pp. 1–5] | One reason this route is not the reference |

Limits for exposure and the EU hazard classes were not checked here: **OPEN**.

## Capacity

**25,000 t/a of 50% solution** (12,500 t/a of acid, 1.56 t/h over 8,000 h/a), **ASSUMED**. This is the low end of the
WeylChem range and below the Hongyuan plant. It takes about 33,000 t/a of 40% glyoxal.

## Library links and overlap

| Entry | Relation |
| --- | --- |
| [#1021](https://github.com/ChemE-as-Code/process-library/issues/1021) glyoxal, in progress | Upstream, outside the boundary. Take over 2,645 kg of 40% solution per tonne of acid. Its own N₂O, if it is made from acetaldehyde, belongs there |
| [`nitric-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/nitric-acid-1) | Supplies 60% acid |
| [`oxalic-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/oxalic-acid-1) | Dedicated route to the co-product. Possible credit |
| [`asu-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/asu-1) | Oxygen for the variant |
| [`hydrogen-chloride-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrogen-chloride-1) | 33% hydrochloric acid for make-up. Its water is left out of the balance |
| [`maleic-anhydride-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/maleic-anhydride-1) | Feed of the ozone route only |
| [Vanillin, #812](812-vanillin.md) | Downstream user of this product |

## Before building the process

1. Get measured N₂O, before and after treatment, with the process version and the tonnage basis.
2. Confirm which version large plants run: nitric acid as oxidant, or oxygen with a little nitric acid.
3. Read Hongyuan's off-gas patent (application 201110185138, in Chinese).
4. Obtain a producer's specification for oxalic acid, glyoxal and chloride.
5. Obtain steam, power and nitric acid use per tonne, with the nitric acid strength.
6. Find the solubility of oxalic acid in strong glyoxylic acid, to set the crystallisation and freezing temperatures.
7. Decide whether to add the maleic anhydride route as a second entry.

## Source register

Read on 29 December 2026, in the parts cited. Facts are restated in our own words; no text, table or figure is copied.
"Facts only" means no open licence was found. US patents are used for facts; freedom to operate was not assessed.

| No. | Source | Used for | Reuse terms |
| --- | --- | --- | --- |
| 1 | Hubei Hongyuan Pharmaceutical Technology, [draft prospectus](https://reportdocs.static.szse.cn/UpFiles/rasinfodisc1/202205/RAS_202205_000180DB7A10543FDB821D5759F6763F.pdf), May 2022, in Chinese. Market data in it are from Menet, not read | Capacity, output, step order, purchases | Facts only |
| 2 | Ministry of the Environment, Japan, [inventory method 2.B.4.c, glyoxylic acid](https://www.env.go.jp/content/000429700.pdf), in Japanese | Measured N₂O factor | Government document, licence not stated in it; facts only |
| 3 | [40 CFR 98 subpart YY](https://www.ecfr.gov/current/title-40/chapter-I/subchapter-C/part-98/subpart-YY), Table 1, version of 1 June 2025 | Default N₂O factor | US regulation, public domain |
| 4 | [Commission Implementing Regulation (EU) 2025/591](https://eur-lex.europa.eu/eli/reg_impl/2025/591/oj), provisional duty. Scope and the output findings confirmed in [(EU) 2025/1901](https://eur-lex.europa.eu/eli/reg_impl/2025/1901/oj), Article 1 and recital 81 | Product, producers, routes, inputs | EU law, reuse under Decision 2011/833/EU |
| 5 | Bleger and others, Clariant Specialty Fine Chemicals (France), Trosly-Breuil, [US 8,754,255 B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8754255), 17 June 2014 | Yields, oxygen variant | US patent |
| 6 | Mitani and others, [US 4,698,441](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4698441), 1987 | Nitric acid route with hydrochloric acid | US patent |
| 7 | Molekula, [glyoxylic acid 50% solution](https://molekula.com/product/glyoxylic-acid-50-aqueous-solution), product page | Reseller impurity limits | Facts only |
| 8 | Ogahara and others, [US 4,146,731](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4146731), 1979 | Oxygen supply, electrodialysis | US patent |
| 9 | uSMART, [notice on Guolin Technology](https://www.usmart.hk/en/news-detail/6669172400275456366), 22 May (year not shown), in Chinese | Planned capacity, ozone route | Facts only |
| 10 | IMPEL and BARPI, [accident report 25337 / 35822, Linz](https://www.aria.developpement-durable.gouv.fr/wp-content/files_mf/A25337_ips25337_002.pdf), June 2009 | Ozone unit and explosions | French state publication, licence not stated in it; facts only |
| 11 | Gimenez and others, Société Française Hoechst, [US 4,692,226](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4692226), electrochemical reduction of oxalic acid, 8 September 1987 | Voltage, yield, scale | US patent |
| 12 | Goodridge and others, J. Appl. Electrochem. 10 (1980) 55–60, [doi:10.1007/BF00937338](https://doi.org/10.1007/BF00937338). **Abstract seen only as a search excerpt** | Pilot-size cells | Publisher copyright, facts only |
| 13 | [US 5,015,760](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5015760), glyoxylic acid and derivatives by ozonolysis | Ozone route yields | US patent |
| 14 | Hongyuan and Minsheng Securities, [reply to the listing inquiry](http://reportdocs.static.szse.cn/UpFiles/rasinfodisc1/202211/RAS_202211_000183644EF28A3FE63750E64753413F.pdf), November 2022, in Chinese | Glyoxal output | Facts only |
| 15 | IPCC AR6 WG1, Table 7.15, as recorded in `lci/methods/ipcc-ar6-gwp.yaml` | Climate factor of N₂O | Cited fact |
| 16 | NOAA, [CAMEO Chemicals, glyoxylic acid](https://cameochemicals.noaa.gov/chemical/24048) | Preparation hazard | US government site, facts only |
| 17 | CIAAW, [abridged standard atomic weights 2024](https://ciaaw.org/abridged-atomic-weights.htm), entries H, C, N and O | Molar masses | Cited facts; no open licence found |

**Molar masses** are our own sums of the CIAAW abridged standard atomic weights [17]: H 1.008, C 12.011, N 14.007 and
O 15.999. Example: nitric acid = 1.008 + 14.007 + 3 × 15.999 = 63.012 g/mol.

| Compound | Formula | g/mol |
| --- | --- | ---: |
| Glyoxal | C₂H₂O₂ | 58.036 |
| Glyoxylic acid | C₂H₂O₃ | 74.035 |
| Oxalic acid | C₂H₂O₄ | 90.034 |
| Oxalic acid dihydrate | C₂H₆O₆ | 126.064 |
| Nitric acid | HNO₃ | 63.012 |
| Nitric oxide | NO | 30.006 |
| Nitrous oxide | N₂O | 44.013 |
| Carbon dioxide | CO₂ | 44.009 |
| Water | H₂O | 18.015 |
| 2-Methyl-5-nitroimidazole | C₄H₅N₃O₂ | 127.103 |

The Ullmann chapter on [glyoxylic acid](https://doi.org/10.1002/14356007.a12_495.pub2) is a pointer from the issue. No
value from it is used.
