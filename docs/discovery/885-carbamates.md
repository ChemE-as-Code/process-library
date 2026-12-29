# Carbamate esters: carbaryl from 1-naphthol

Discovery brief for [#885](https://github.com/ChemE-as-Code/process-library/issues/885), under tracker
[#174](https://github.com/ChemE-as-Code/process-library/issues/174). Priority P3, unreviewed. No process ID
is reserved. Calculation maturity and review: **not assessed**.

**Choice:** "Carbamates and carbamoyl chlorides" is a class, not a product. Take **carbaryl**
(1-naphthyl *N*-methylcarbamate, CAS 63-25-2), the carbamate ester of 1-naphthol, as the one saleable product
of the class to carry forward, and the **continuous carbamoylation of 1-naphthol with methyl isocyanate over
an anion exchange resin in toluene** as the reference route. The feed is the product of the library's own
`1-naphthol-1` design brief; the boundary ends at dried technical carbaryl.

**Main findings:**

- **The product is commercially documented and has a published specification.** A US EPA review of carbaryl
  [7] records a sole US producer at one plant, about 15 years of commercial production as of its 1975 edition
  (with worker health monitoring from 1960), a technical-grade assay specification of 99.5 +/- 0.5 wt% carbaryl
  and named impurity limits (Table I.A). That settles the "saleable grade" half of the issue.
- **The commercially demonstrated route is not the one with usable numbers.** [7] describes the commercial
  route as 1-naphthol and phosgene in toluene to 1-naphthyl chloroformate, then methylamine, with the product
  crystallised and centrifuged — but gives no temperature, ratio, conversion or yield. The reference case below
  is therefore the methyl isocyanate route of [1], and the evidence types are kept apart on purpose.
- **One route gives a closed set of paired numbers.** [1] reports, for the same four continuous runs, the feed
  composition, the reagent molar ratio, the bed temperatures, the feed rate, the isolated yield (85.3-91.2%),
  the product purity (99.8%) and a resin productivity (2.4-5.4 lb product per lb resin per hour). Nothing else
  found for this class pairs conditions with a yield.
- **It is a bench-scale continuous bed, not a plant.** The reactor of [1] is a jacketed glass column of one
  inch internal diameter and 23 inches length. Commercial operation of this specific catalytic bed is
  **unverified**; so is any plant capacity for carbaryl by any route (**OPEN**, see
  [route screen](#route-screen)).
- **No chlorine crosses the reaction.** The carbamoylation is an addition: 1-naphthol plus methyl isocyanate
  gives carbaryl with no co-product at all. The only chloride inside the reference boundary is the ammonium
  chloride regenerant of [1], which leaves in the aqueous effluent, not in the product. Reaction chlorine
  enters only in the variants, which make the isocyanate or the chloroformate from phosgene upstream.
- **The balance closes on the reaction and not on the losses.** Per tonne of contained carbaryl the reaction
  consumes **716.48 kg of 1-naphthol and 283.52 kg of methyl isocyanate** (*calculated*), and carbon and
  nitrogen close exactly. The 15% gap between charge and isolated product in [1] cannot be split between
  dissolved product, the named allophanate by-product and unreacted isocyanate: the patent gives no
  mother-liquor or vent analysis. The commercial chloroformate route is balanced separately, on stoichiometry only, to show
  where its **352.34 kg of chlorine per tonne** goes. See
  [material balance](#material-balance-per-tonne-of-contained-carbaryl).
- **A phosgene-free variant exists with its own numbers.** [3] makes the methyl isocyanate in situ from
  diphenyl carbonate and methylamine and feeds it straight to the carbamoylation, with charges and flows given
  in kg and kg/h. It is the carbamate-side counterpart of the phosgene-free isocyanate work noted for `mdi-1`.
- **Both the reagent and the product are hazardous.** Methyl isocyanate is volatile and flammable (boiling
  point 39-40 degC, flash point about -7 degC) and acutely toxic, with a NIOSH REL and OSHA PEL of 0.02 ppm
  and an IDLH of 0.12 ppm [5]. Carbaryl itself is an insecticidal active ingredient with an occupational
  limit of 5 mg/m3 TWA and an IDLH of 100 mg/m3 set on acute toxicity [6], and [7] prescribes caustic
  destruction of its waste. Neither may be treated as a benign stream. Hazard facts are recorded in
  [safety-relevant facts](#safety-relevant-facts) as facts with sources, not as a design.

Labels: *calculated* is our own arithmetic, **ASSUMED** is an estimate for review, **OPEN** has no source yet.
Bracketed numbers refer to the [source register](#source-register). Patents are cited by example, table or
claim; no column:line is given, because the patents were read as machine text and no page scan was checked.

## Overlap check

Checked against `processes/` and `coverage.yaml` on 2026-12-29. No process folder, no `coverage.yaml` entry and
no chemicals-registry entry covers carbaryl, methyl isocyanate or 1-naphthyl chloroformate. The registry
already carries `1-naphthol`, whose note names carbaryl as its downstream use.

| Library entry | What it covers | Why this brief does not duplicate it |
| --- | --- | --- |
| `phosgene-1` | CO and chlorine over activated carbon; liquid phosgene delivered to an adjacent isocyanate plant | Would be the feed of the two phosgene variants, never of the reference case. Makes no carbamate and no carbamoyl chloride. |
| `mdi-1` | Aniline/formalin to MDA, then phosgenation in monochlorobenzene | An aromatic di-isocyanate, not a carbamate ester. Its phosgene-free variants are the same chemistry as [3]; see [variant B](#variant-b-phosgene-free-in-situ-isocyanate). |
| `tdi-1` | Toluene nitration, hydrogenation to TDA, phosgenation in o-dichlorobenzene | Same: an isocyanate product, different feed chain, no carbamate ester. |
| `hexamethylene-diisocyanate-1` | Molten HMDA with liquid phosgene, chlorobenzene quench, HCl recovery | Aliphatic di-isocyanate. Nearest phosgenation pattern in the library, and the reason not to repeat a phosgenation here. |
| `urea-1` | Ammonia and CO2 by CO2 stripping, prilling | Ammonium carbamate appears there as the non-isolated intermediate of urea synthesis. It is never isolated or sold, so it is not a candidate product for this issue. |
| `formamide-1` | CO and methanol to methyl formate, aminolysis with ammonia | The amide, not the carbamate. Shares only the aminolysis-of-an-ester pattern. |
| `alkali-cyanates-1` | Urea onto soda ash, technical sodium cyanate | Cyanate salt, not a carbamic acid ester. No shared unit operation. |
| `1-naphthol-1` | Tetralin route to 1-naphthol, at least 99 wt%, crystalline | **The feed.** Its own brief names #885 and carbaryl as the downstream use and excludes it from its boundary. |
| `methylamines-1` | Methanol and ammonia over silica-alumina, five-column train, 8 t/h anhydrous amines | Supplies the monomethylamine that both isocyanate variants need. Not a carbamate itself. |

## Product

| Item | Value | Status |
| --- | --- | --- |
| Product | Carbaryl, 1-naphthyl *N*-methylcarbamate, C12H11NO2, CAS 63-25-2 | [1], [6], [7] |
| Service | Technical-grade active ingredient, transferred to formulation. [7] lists the formulated grades it feeds: manufacturing concentrates at 50-97.5%, dusts at 1.75-20%, wettable powders (50% from 1958, a sprayable at 80%), granulars at 5-20%, molasses and oil liquids at 40 and 49% w/w, plus baits and emulsifiable concentrates. | [7], Sec. I.B |
| Molar mass | 201.225 g/mol | *calculated* from the formula and the IUPAC 2021 abridged atomic weights |
| Assay specification | 99.5 +/- 0.5 wt% carbaryl, against a typical analysis of 99.4 wt% | [7], Table I.A |
| Purity at the reference boundary | 99.8% in the isolated crystals of [1], Table I, Examples I-III, which meets the assay band above | [1], [7] |
| Melting point | 142 degC; [7] adds that it decomposes slowly at its melting point | [2], [7] |
| Identity check | Found C 71.2%, H 5.6% against theory 71.6% and 5.5% | [2], Example I |
| Physical form | White or grey odourless solid | [6] |

**Impurity limits** (wt%, maxima with the typical analysis beside them, from [7], Table I.A; the table is
OCR-garbled in the open text, so the row alignment wants checking against a scan before it is used as a spec):
1-naphthol 0.4 max against 0.15 typical; methylamine plus methylamine hydrochloride 0.1 max against 0.07;
water and other volatiles 0.5 max against 0.21; 2-carbaryl 0.05 max against 0.01; 2-naphthol, bis-1-naphthyl
carbonate and 1-naphthyl 4-dimethylaminobenzoate about 0.01 typical each, limits garbled. [7] also cites an
FAO provisional specification capping 2-naphthol plus 2-naphthyl methylcarbamate at 0.05% combined.

Two things follow. The specification was written for the chloroformate route: a methylamine hydrochloride limit
only makes sense where methylamine takes up HCl, and it does not exist in the isocyanate route at all. And the
by-product the reference route actually generates, 1-naphthyl 2,4-dimethylallophanate — the reason the catalyst
work of [1] exists — appears nowhere in that specification, so whether the commercial assay band can be met
from the isocyanate route is **OPEN**. The 2-isomer limits are an upstream constraint: [7] notes that
1-naphthol made by naphthalene sulfonation carries significant beta isomer, whereas the commercial US plant
used the tetralin oxidation route, which is also the route of the library's `1-naphthol-1` brief.

## Route screen

| Route | Demonstrated scale in the open sources | Decision |
| --- | --- | --- |
| **A. 1-Naphthol + methyl isocyanate, continuous over a weak/strong-base anion exchange resin in toluene** | [1], Examples I-IV: jacketed glass column, one inch internal diameter by 23 inches, 100 g dry resin, feed 25-40 cm3/min. Bench continuous. Plant operation of this bed: **OPEN** (unverified). | **Reference case.** The only route found that pairs conditions with yield, purity and a catalyst productivity. |
| B. Diphenyl carbonate + methylamine to phenyl *N*-methylurethane, pyrolysed to methyl isocyanate, carbamoylation of 1-naphthol with a tertiary-amine catalyst | [3], Example 2: 25.1 kg 1-naphthol, 75 kg toluene, 0.18 kg triethylamine charged, 32.5 kg product in one cycle; the continuous front end runs at 1.3 kg/h methylamine and 9.0 kg/h diphenyl carbonate (Example 1). The patent does not label the scale as bench, pilot or plant. | Keep as the **phosgene-free variant**. Three reaction steps and a phenol loop; too much new plant for a first model. |
| C. 1-Naphthol + phosgene in toluene to 1-naphthyl chloroformate, then methylamine | **The only commercially demonstrated route found.** [7] describes it as the route of the sole US producer at one plant (Sec. I.A.1), with about 15 years of commercial production as of its 1975 edition and health monitoring from 1960, naming naphthalene, phosgene and methylamine as the major raw materials and centrifugation as the product separation. Laboratory detail in [2], Example I: batch, two-phase toluene/water, sodium naphthoxide, 25 degC, 1 h, quantities in undefined "parts". Neither source gives a yield, a ratio or a conversion. Plant capacity **OPEN** ([8] withholds it). | **Not the reference case**, for lack of any operating number: no yield, no ratio, no mass basis, so no balance can be built from reported operation. It carries the deployment evidence for the *product* and is balanced on stoichiometry alone below. |
| D. Carbamoylation of 1-naphthol with methyl isocyanate, batch, base-catalysed, no resin | [3], 3rd step, Examples 1-3 (batch-charged parallel reactors R-3a/R-3b, 0-50 degC, 0.5-8 h residence); conditions for the carbaryl example are given only by reference to the carbofuran example. | Fallback if the resin bed cannot be sourced. Same stoichiometry, so the balance below applies unchanged. |
| E. Gas-phase or dealkylating phosgenation of amines to carbamoyl chlorides | Named in the issue's own encyclopedia cross-reference [10] as minor industrial practice. No open source with conditions or scale was found in this work. **OPEN**. | Not pursued. A carbamoyl chloride is an intermediate, and no saleable grade or receiving service was identified. |
| F. Urea + a lower alcohol over a metal catalyst (methyl and ethyl carbamate) | No open source with conditions, yield or scale was found in this work. **OPEN**. [10] records that the class article treats ethyl carbamate as a carcinogen, so a saleable tonnage grade would need justifying. | Not pursued as a reference case. Would link to `urea-1` if revisited. |

**Why carbaryl and not a carbamoyl chloride.** The issue's own encyclopedia cross-reference [10] names the
class's chlorides — the dimethyl, diethyl, diphenyl and morpholino compounds — and records that the
encyclopedia's toxicology section treats them as carcinogens; the underlying article was not read for this
brief and no value is taken from it. What matters here is that no open source found in this work gives a
demonstrated production scale, a feed rate, a saleable grade or a receiving service for any of them, and that
their phosgenation would repeat the pattern of `hexamethylene-diisocyanate-1`. Carbaryl, by contrast, has a
documented feed inside the library and a documented commercial history: a government review [7]
records one US plant, a published assay specification and a formulation chain.

**Deployment evidence for the selected route remains unverified**, as the issue states, and the distinction is
the point of this brief. The *product* is commercially demonstrated: [7] names a sole US producer at one plant
with about 15 years of commercial production as of 1975, and gives its technical specification. The *route
selected here* is not: the plant of [7] ran the chloroformate route, while [1] demonstrates the resin-bed
isocyanate route only in a one-inch glass column. No plant capacity or production rate for carbaryl by any
route was obtained: [8], a US EPA compliance evaluation of that site, states that production rates and process
capacities are withheld as confidential, and [9], the National Academies report on methyl isocyanate storage at
the site, could not be read at all, because the publisher refuses automated access and the mirrored PDF carries
no text layer. Secondary summaries of [9] circulate with route dates, switch-over years and yield figures;
none is cited here, because none was read at the source.

## Reported operation of the reference case

All from [1] unless noted. The patent gives no residence time, no reaction pressure in the examples and no
conversion, only an isolated yield.

| Quantity | Observation | Locator |
| --- | --- | --- |
| Feed composition | 18.0 wt% 1-naphthol, 7.2 wt% methyl isocyanate, 74.8 wt% toluene (Example I); the other runs span 17.9-18.1% and 6.3-7.5% | Table I |
| Reagent ratio | 1.01 mol methyl isocyanate per mol 1-naphthol (Example I); 0.87, 1.01 and 1.05 in the others; 1.23 in Examples VI-XVI and 1.1 in XVII-XVIII | Table I, Examples VI-XVIII |
| Catalyst | Anion exchange resin, more than half weak-base free-amine groups with a minor fraction of strong-base quaternary ammonium groups; two commercial resin grades are named, one used in Examples I-XVI and another in XVII-XVIII | Claim 1, Examples |
| Bed charge | 100 g dry resin (Examples I-IV); 80 ml of slurried resin (VI-XVI); 100 cm3 (XVII-XVIII) | Examples |
| Reactor | Jacketed glass column, one inch internal diameter by 23 inches | Examples I-IV |
| Jacket temperature | 83-85 degC | Table I |
| Bed temperature | bottom 74-84 degC, middle 91-94 degC, top 87-88 degC | Table I |
| Feed rate | 40, 25, 25 and 32 cm3/min for Examples I-IV; 600 ml/h over the 80 ml bed of VI-XVI | Table I, Examples |
| Pressure | Not given per example. The general text states that atmospheric pressure is satisfactory and that the bed pressure drop stays below 2 psi per foot of bed depth | Description |
| General windows | 20-100 degC; 1-50 volumes of solution per volume of resin per hour; "essentially 1 to 1" stoichiometry normally desired | Description |
| Isolated yield | 85.3%, 86.5%, 91.2% (including a second crop) and 88.2% | Table I footnote |
| Purity | 99.8% for Examples I-III; not reported for IV | Table I |
| Productivity | 5.4, 2.4, 3.2 and 4.2 lb product per lb resin per hour | Table I |
| By-product | 1-naphthyl 2,4-dimethylallophanate in the product solution at the 120 min sample: 0.1% on a fresh bed, 4.3-9.5% after regeneration with hydroxide, bicarbonate, carbonate, acetate or chloride salts, and 0.04-0.2% after the preferred ammonium chloride / ammonium hydroxide regeneration | Table II, Table III |
| Regeneration | Preferred 6-10 wt% ammonium chloride with 3-5 wt% ammonium hydroxide; resin rinsed with water and dried at 60 degC under vacuum | Claim 7, Examples VI-XVI |
| Work-up | Reactor overflows into a jacketed water-cooled crystalliser; slurry drained periodically and the crystals recovered; at the end of a run toluene is pumped through the bed to rinse it. The general text names crystallisation or distillation for separating product from solvent and unreacted material. | Examples I-IV, Description |

**The yield basis is not stated.** At a 1.01 ratio 1-naphthol is the limiting reagent, so the balance below
takes the yield on 1-naphthol (**ASSUMED**). If it were taken on the isocyanate the naphthol charge would
change by about 1%.

**Product drying, filtration equipment and solvent recovery are absent from [1].** They are assumed below only
as boundary elements, with no duty or recovery figure attached.

## Proposed boundary

**In:** 1-naphthol of at least 99 wt%, crystalline, as the `1-naphthol-1` brief defines it; methyl isocyanate,
purchased or from an adjacent unit (the boundary decision, see below); toluene make-up; anion exchange resin
make-up and the ammonium chloride / ammonium hydroxide regenerant [1]; nitrogen for inerting; cooling water,
chilled water, steam and electricity.

**Out:** dried technical carbaryl; a toluene-rich mother-liquor purge carrying dissolved carbaryl, residual
1-naphthol and the allophanate; a vent to scrubbing, whose flow and composition are unreported in [1]
(**OPEN**); spent resin; the aqueous regenerant effluent; drier vapours.

**Excluded:** manufacture of 1-naphthol, of methyl isocyanate and of toluene; manufacture of the resin;
formulation and packing of the insecticide; utility generation; effluent treatment; scrubber liquor disposal.

**The isocyanate boundary is the one decision a person has to make.** Purchasing methyl isocyanate puts a
volatile, water-reactive liquid in storage [5]; making it on site pulls in `phosgene-1` and `methylamines-1`,
or the phenol loop of [3]. The reference case here is drawn with the isocyanate as a feed at the fence, so
that the carbamoylation can be modelled on sourced numbers without inventing an isocyanate plant.

```text
  1-naphthol            methyl isocyanate          toluene make-up
  (1-naphthol-1)        (feed at the fence)              |
        |                       |                        |
        +-----------> feed mix tank <--------------------+
                 18.0 / 7.2 / 74.8 wt% [1]
                              |
                   jacketed fixed bed, anion exchange resin
                   jacket 83-85 degC, bed 74-94 degC [1]
                              |
            +-----------------+------------> vent -> scrubber
            |                                 (flow and composition OPEN)
     cooled crystalliser
            |
     filter or centrifuge
        |           |
   carbaryl cake   mother liquor ---> toluene and 1-naphthol recovery
        |                                      |
      drier                             purge: allophanate, heavies
        |
  technical carbaryl, 99.8% in [1]

  periodic: resin regeneration (NH4Cl / NH4OH [1]) ---> aqueous effluent
```

## Material balance per tonne of contained carbaryl

**Reaction.** C10H8O + CH3NCO -> C12H11NO2. An addition with no co-product.

Using the IUPAC 2021 abridged atomic weights (C 12.011, H 1.008, N 14.007, O 15.999), the molar masses are
1-naphthol 144.173, methyl isocyanate 57.052 and carbaryl 201.225 g/mol. For 1,000 kg of contained carbaryl
the extent is 1,000 / 201.225 = 4.96956 kmol.

| Reactive consumption | kg per t carbaryl | Basis |
| --- | ---: | --- |
| 1-Naphthol | 716.48 | 4.96956 kmol x 144.173 |
| Methyl isocyanate | 283.52 | 4.96956 kmol x 57.052 |
| **Total** | **1,000.00** | closes exactly: the reaction has no co-product |

Carbon closes at 716.27 kg (596.89 from the naphthol and 119.38 from the isocyanate, *calculated*), nitrogen at
69.61 kg from the isocyanate alone, and **chlorine is zero on both sides of the reaction**; the only chloride
inside the reference boundary is the ammonium chloride regenerant, which never touches the product stream.

**Charge.** At the 85.3% isolated yield and 1.01 molar ratio of [1], Example I, taken on 1-naphthol
(**ASSUMED**, see above):

| Input | kg | Output | kg |
| --- | ---: | --- | ---: |
| 1-Naphthol charged | 839.95 | Carbaryl isolated (contained) | 1,000.00 |
| Methyl isocyanate charged | 335.71 | Unrecovered organics, lumped | 175.66 |
| Total | 1,175.66 | Total | 1,175.66 |

Inputs less outputs give **0.00 kg**, and that is not a check: the residual is the lump, formed by difference.
What the balance does fix is the lump's composition in elements, since only two species enter. Expressed as the
reagents it came from, the lump is **123.47 kg of 1-naphthol equivalent (0.85642 kmol) and 52.18 kg of methyl
isocyanate equivalent (0.91468 kmol)** (*calculated*), so it carries **0.0583 kmol more isocyanate than
naphthol**.

**That excess cannot be assigned.** Routed entirely to the allophanate, which takes two isocyanate per
naphthol, it would be 15.05 kg of 1-naphthyl 2,4-dimethylallophanate per tonne (*calculated*) — but [1]
reports neither a vent analysis nor a mother-liquor composition for Examples I-IV, so no part of the excess can
be attributed to the allophanate, to unreacted isocyanate leaving the system or to any other sink. Part of the
lump is carbaryl still dissolved in the toluene, which is what
the second crop of Example III (91.2% against 85.3%) demonstrates and what a plant would recycle. **The split
between dissolved product, allophanate and unreacted isocyanate is OPEN.** No yield on a recycled mother liquor
is reported, so the 85.3% figure must not be read as a plant yield.

**Toluene circulation**, from the same feed composition: 74.8 / 18.0 = 4.156 kg toluene per kg naphthol
charged, so **3,490 kg of toluene circulate per tonne of carbaryl** (*calculated*). It is a circulating
inventory, not a consumption: the make-up rate depends on the purge and the vent, neither of which [1]
quantifies (**OPEN**).

**Not in this balance:** inerting nitrogen, resin and regenerant consumption, wash water, heat duties and
scrubber reagent. The balance cannot predict vent flow, effluent load or product specification compliance.

### The commercial route, on stoichiometry only

Route C has no reported yield or ratio in any source read here, so no charge balance is possible. Its
stoichiometry is still worth writing down, because it is what puts chlorine in the plant:

C10H8O + COCl2 -> C11H7ClO2 + HCl, then C11H7ClO2 + 2 CH3NH2 -> C12H11NO2 + CH3NH2.HCl.

The second equation takes the acid on a second mole of methylamine, as [2] does in its amine step. Where the
sodium naphthoxide of [2] is used instead, the first step's HCl appears as sodium chloride and consumes
caustic. At 100% conversion and selectivity (*calculated*, **ASSUMED** to be lossless; the real route will not
be):

| Input | kg per t carbaryl | Output | kg per t carbaryl |
| --- | ---: | --- | ---: |
| 1-Naphthol | 716.48 | Carbaryl | 1,000.00 |
| Phosgene | 491.54 | Hydrogen chloride | 181.18 |
| Methylamine (2 eq) | 308.69 | Methylamine hydrochloride | 335.52 |
| Total | 1,516.71 | Total | 1,516.71 |

Residual **0.00 kg**. Carbon closes at 775.96 kg in and out, nitrogen at 139.22 kg, and **chlorine at 352.34 kg
in as phosgene, leaving half as hydrogen chloride and half locked in the amine salt** (*calculated*). The
chlorine is the whole argument between the routes: the reference case brings none, at the price of an
isocyanate inventory; route C brings 352 kg per tonne, of which the salt half consumes a mole of the amine
product-for-product and has to be recovered or discarded. The intermediate 1-naphthyl chloroformate
(206.625 g/mol) boils at 96-100 degC at 2 mmHg [2], which is the one separation figure the route offers.

## Variant B: phosgene-free, in-situ isocyanate

[3] is worth recording in full because it removes both phosgene and the isocyanate inventory. Diphenyl
carbonate and methylamine (0.8-1.0 mol per mol, 20-80 degC, 15-60 min) give phenyl *N*-methylurethane and
phenol; the urethane is pyrolysed at about 210 degC, 200 mmHg to atmospheric, to methyl isocyanate and more
phenol; the isocyanate is condensed and fed straight into the carbamoylation of 1-naphthol in toluene with a
tertiary-amine catalyst at 0-50 degC. Reported for the continuous front end of Example 1: diphenyl carbonate
conversion above about 98% with urethane selectivity above 99%; urethane conversion 65-85% per pass with
isocyanate selectivity above 98 mol%; phenol recovered overhead at 7.8 kg/h against a 9.0 kg/h carbonate feed.
For the carbaryl example: 25.1 kg 1-naphthol, 75 kg toluene and 0.18 kg triethylamine charged, 32.5 kg of
product in one cycle, 96 mol% on diphenyl carbonate; the carbonate charge for that batch, the conversion, the
selectivity and the purity are **not stated**. By arithmetic on the two masses the product is about 93% of the
naphthol charged (*calculated*, not a figure of [3]). The mother liquor, holding 1-2 wt% dissolved product and
the catalyst, is described as reusable for the next charge after a small purge.

This is the carbamate counterpart of the phosgene-free isocyanate chemistry already flagged as a variant for
`mdi-1`. Modelling it means adding a phenol recovery loop and a urethane pyrolysis column, which is why it is
not the reference case.

## Safety-relevant facts

Facts with sources, not a design. Nothing here is a mitigation decision; those belong in a `DESIGN.md` with a
HAZOP behind them.

| Fact | Value | Source |
| --- | --- | --- |
| Methyl isocyanate, boiling point | 102-104 degF (39-40 degC) | [5] |
| Methyl isocyanate, flash point | 19 degF (about -7 degC), Class IB flammable liquid | [5] |
| Methyl isocyanate, vapour pressure | 348 mmHg | [5] |
| Methyl isocyanate, flammable limits | LEL 5.3%, UEL 26% | [5] |
| Methyl isocyanate, exposure limits | NIOSH REL and OSHA PEL both TWA 0.02 ppm (0.05 mg/m3), skin notation; IDLH 0.12 ppm | [5] |
| Methyl isocyanate, incompatibilities | Water, oxidisers, acids, alkalis, amines, iron, tin, copper; usually supplied with a polymerisation inhibitor | [5] |
| Phosgene, exposure limits | NIOSH REL TWA 0.1 ppm (0.4 mg/m3) with a 15-minute ceiling of 0.2 ppm (0.8 mg/m3); OSHA PEL TWA 0.1 ppm; IDLH 2 ppm | [6] |
| Phosgene, incompatibilities | Moisture, alkalis, ammonia, alcohols, copper; reacts slowly with water to hydrochloric acid and carbon dioxide | [6] |
| Carbaryl, exposure limits | NIOSH REL, OSHA PEL and the 1993-94 ACGIH TLV all 5 mg/m3 TWA; IDLH revised to 100 mg/m3 on animal acute toxicity | [6] |
| Carbaryl, alkaline decomposition | Decomposes quickly under alkaline conditions; [7] gives caustic treatment of waste at 2 lb flake caustic per 5 lb carbaryl held 24 h, solid waste landfilled with hydrated lime at 1:5, and reports dilute suspensions up to about 100 mg/L oxidised in laboratory activated-sludge units | [7], Sec. I.D |

The last row is about disposing of product and washings, which is how [7] frames it; it is not a plant effluent
limit and must not be read as one. Two of the other rows bear directly on the flowsheet. The reference bed runs
at 74-94 degC [1], above the pure-component boiling point of methyl isocyanate [5]; what phase the reagent is
actually in is set by the toluene solution it is fed in (7.2 wt% [1]) and by the pressure of the bed, and [1]
reports no vapour-liquid data, no vent stream and no operating pressure per example. The reagent's volatility
and toxicity make the handling of any vapour space a question for a HAZOP, but nothing here supports a
statement about how much isocyanate vaporises or is vented (**OPEN**). And the isocyanate is listed as
incompatible with water and with amines, and is usually supplied with a polymerisation inhibitor [5], while
the catalyst of [1] is an amine-functional resin and the regenerant of [1] is aqueous: contact with both is
deliberate and routine here. What [1] does report is that the allophanate by-product in the product solution
depends strongly on which regeneration treatment the bed last saw (0.04-0.2% after the preferred ammonium
chloride / ammonium hydroxide, 4.3-9.5% after the others; Tables II and III). It reports no polymerisation and
no runaway, and no source read here establishes one for a wetted or flooded bed, so whether the incompatibility
has any consequence on this resin is a question for a HAZOP with its own evidence (**OPEN**).

## Open questions

- **Can the reference route meet the published grade?** The specification of [7] bounds 1-naphthol, the
  2-isomers, water and methylamine salts, but says nothing about the allophanate the isocyanate route makes, and
  nothing about residual toluene. Whether a 99.5 +/- 0.5 wt% assay survives an allophanate at the 0.04-0.2%
  level of the best regeneration in [1], let alone the 4-9% after the wrong one, is **OPEN**. The table in [7]
  is also OCR-garbled and should be re-read from a scan before it is used as a specification.
- **What leaves in the vent and in the mother liquor?** [1] gives no vent or liquor analysis for Examples I-IV.
  Without them the 175.66 kg lump cannot be split, the toluene make-up cannot be set and the scrubber cannot be
  sized. This is the single biggest gap.
- **Does the bed hold up?** [1] reports productivity and regeneration recipes but no run length, no cumulative
  throughput per resin charge and no resin consumption per tonne. Allophanate rises sharply after the wrong
  regeneration (up to 9.5%, Table II), so cycle life governs both quality and waste.
- **Is the reaction section ever operated at scale as a resin bed?** Plant operation is **OPEN**. If no
  evidence appears, route D (batch, base-catalysed) is the honest reference and the bed becomes an intensified
  variant.
- **Where does the isocyanate come from?** Purchased, from phosgene and monomethylamine (`phosgene-1`,
  `methylamines-1`), or in situ from diphenyl carbonate [3]. Each choice changes the boundary, the chlorine
  balance and the hazard inventory, and the decision is a person's.
- **What capacity should a reference case carry?** No production figure for any carbaryl plant was obtained
  from a readable open source ([8] withholds them as confidential; [9] could not be read). Any tonnage in a
  future design will be **ASSUMED** until that is fixed.
- **Is carbaryl still a product to model?** [7] is a 1975 document, revised 1977, and its producer and
  formulation picture is of that date. Current registration status, producers and volumes in the EU and
  elsewhere were not established in this work (**OPEN**) and bear on whether the reference case is worth
  building at all.

## Source register

| Key | Source | What was taken | Access and reuse |
| --- | --- | --- | --- |
| [1] | [US 4,278,807 A](https://patents.google.com/patent/US4278807A/en), "Process for production of 1-naphthyl methylcarbamate", Union Carbide (later assigned to Rhone-Poulenc Nederland BV), inventors E. J. Boros and D. W. Peck, filed 1979-09-28, published 1981-07-14, expired | Reference case: feed composition, ratios, bed and jacket temperatures, feed rates, reactor dimensions, yields, purity, productivity, allophanate levels, regeneration, work-up | Public patent document, read as machine text on Google Patents. Facts and numbers used in our own form; no text, table or figure reproduced. No patent clearance implied. |
| [2] | [US 2,903,478 A](https://patents.google.com/patent/US2903478A/en), "alpha-Naphthol bicyclic aryl esters of N-substituted carbamic acids", Union Carbide, inventor J. A. Lambrech, filed 1958-08-07, granted 1959-09-08, continuation-in-part of a 1955 application | Chloroformate route steps and Example I conditions (two-phase toluene/water, sodium naphthoxide from 1-naphthol and caustic, phosgene in toluene, 25 degC, 1 h, aqueous methylamine), melting point 142 degC and the elemental analysis | As above. The example's quantities are in undefined "parts" and were not converted. |
| [3] | [US 4,659,845 A](https://patents.google.com/patent/US4659845A/en), "Process for the production of N-methylcarbamates", Enichem Sintesi S.p.A., inventors F. Rivetti, F. Mizia, G. Garone and U. Romano, Italian priority 1985-02-08, published 1987-04-21, expired; family includes EP 0190466 B1 | Variant B: the three steps and their windows, Example 1 continuous flows and conversions/selectivities, Example 2 carbaryl charges and product mass, mother-liquor reuse | As above. |
| [4] | Library design records: `processes/1-naphthol-1/DESIGN.md` and `process.yaml`, `processes/phosgene-1`, `mdi-1`, `tdi-1`, `hexamethylene-diisocyanate-1`, `urea-1`, `formamide-1`, `alkali-cyanates-1`, `methylamines-1`, and `chemicals/chemicals.yaml` (`1-naphthol`) | Overlap check, the 1-naphthol feed grade, and the statement that `1-naphthol-1` excludes carbaryl from its boundary | This library's own data and designs, CC BY 4.0. |
| [5] | [NIOSH Pocket Guide to Chemical Hazards: Methyl isocyanate](https://www.cdc.gov/niosh/npg/npgd0423.html) (CAS 624-83-9) | Boiling and flash point, vapour pressure, flammable limits, REL/PEL/IDLH, incompatibilities | US federal government work, public domain. Values read from the page, not from memory. |
| [6] | [NIOSH Pocket Guide: Phosgene](https://www.cdc.gov/niosh/npg/npgd0504.html) (CAS 75-44-5) and [NIOSH IDLH documentation: Carbaryl](https://www.cdc.gov/niosh/idlh/63252.html) (CAS 63-25-2, May 1994) | Phosgene limits and incompatibilities; carbaryl limits, revised IDLH and physical description | As above. |
| [7] | US EPA, Office of Pesticide Programs, Criteria and Evaluation Division, *Aspects of Pesticidal Uses of Carbaryl on Man and the Environment*, February 1975, revised June 1977; Chapter I by W. V. Hartwell. [NEPIS Dockey 9100CBSV](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=9100CBSV.TXT) | Commercial route description and raw materials (Sec. I.A.1), the sole-US-producer and production-history statements (Summary), the technical specification and impurity limits (Table I.A), melting point and decomposition, the 1-naphthol route comparison, the formulated grades (Sec. I.B) and the waste-disposal facts (Sec. I.D) | US federal government work, public domain. Read as the OCR text EPA publishes; parts of Table I.A are garbled and are flagged as such above. No table reproduced: the limits are restated in our own form with the typical analyses beside them. |
| [8] | US EPA, "Compliance Evaluation and Wastewater Characterization, Union Carbide Company, Institute, West Virginia", [NEPIS Dockey 91004GEK](https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=91004GEK.TXT) | Only the fact that production rates and process capacities are withheld as confidential, which is why no capacity is given above | US federal government work, public domain. Cited for the absence of a figure, not for a figure. |
| [9] | National Research Council, *The Use and Storage of Methyl Isocyanate (MIC) at Bayer CropScience* (2012), [doi:10.17226/13385](https://doi.org/10.17226/13385) | **Nothing.** Recorded as a lead only: the publisher's site refuses automated access and the mirrored PDF has no text layer, so it was not read. Route dates, yields and inventory figures attributed to it in secondary summaries are deliberately not repeated here. | Not read. No content used. |
| [10] | The encyclopedia cross-reference comments on [#885](https://github.com/ChemE-as-Code/process-library/issues/885) | Route names and class members only: which carbamoyl chlorides exist, that the class article treats them as carcinogens, and which preparation routes the class has. Used as leads for what to look for in open sources. | Public issue comments in this repository. The underlying encyclopedia articles were **not** read and no text, table, figure or value from them is used here. |

**Reuse terms for the numbers.** The three patents were read as machine-readable text published by the United
States Patent and Trademark Office through Google Patents; none of the three carries a copyright notice in the
text read. Only facts and numbers are used, in our own form, with their locators. No table, figure, drawing or
passage is reproduced from any of them, and nothing here is taken from an encyclopedia article or a licensed
database. The NIOSH pages are works of the US federal government and are in the public domain. The ASCII block
diagram above was drawn for this brief from the operations described in [1]. The two EPA documents and the
NIOSH pages are works of the US federal government and carry no reuse restriction; even so, their numbers are
restated here in our own form with locators rather than copied as tables.
