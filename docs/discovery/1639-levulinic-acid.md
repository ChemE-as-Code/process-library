# Levulinic acid · defined brief for #1639

[Issue #1639](https://github.com/ChemE-as-Code/process-library/issues/1639) · P3 · parents
[#306](https://github.com/ChemE-as-Code/process-library/issues/306) and
[#174](https://github.com/ChemE-as-Code/process-library/issues/174) · `levulinic-acid-1` is a candidate name, not a
reserved process ID. No maturity is claimed. **Acceptance of this brief by a person is still open.**

**Proposal.** Make levulinic acid (LA) from a cellulose-rich waste fibre with dilute sulfuric acid in two continuous
reactors: a short, hot plug-flow reactor and a cooler stirred reactor. Filter off the char, recycle part of the acid
liquor, extract the LA with 2-methyltetrahydrofuran (MTHF) and distil it under vacuum. About 50 kg of LA forms per
100 kg of cellulose, and about 42 kg reaches the product.

**First decision of the issue:** enzymatic isomerisation is not in the boundary. With a cellulose feed, all steps from
cellulose to LA take place in the two acid reactors. The enzyme step belongs to the sugar variant, upstream of the acid
reactor.

Numbers in brackets refer to the source register at the end. "p." with [1] means the page of the PDF file.
"Calculated" values are our own arithmetic.

## Basis and boundary

| Item | Proposal | Status |
|---|---|---|
| Functional unit | 1 t of LA (100 % basis) in a product of 97 wt% LA at the plant gate | purity from the design in [1, p. 125]; no commercial specification found |
| Capacity | 10 kt/a, the capacity announced for the Caserta plant in Italy [2] | sourced size, choice open |
| Operating time | 8000 h/a, so 1.25 t/h | ASSUMED; [1, p. 129] uses 334 days, or 8016 h |
| Geography | generic site next to a paper mill, dataset location GLO | ASSUMED |
| Feed | paper sludge with 50 wt% water. Dry matter: 70 % cellulose, 4 % hemicellulose, 19 % ash, 7 % lignin | design values, rounded, from [1, p. 124] |
| Feed state | ambient, ground, stones and metal removed | need for removal sourced [1, p. 110] |
| Product state | melts at 30 to 33 °C [3], so tanks and lines are kept warm | sourced |
| Formic acid | co-product. Grade and share recovered are open | open |

The design feed is rich. The sludge that ran most reliably had 58 % cellulose in the dry matter, and most other samples
had 19 to 49 % [1, pp. 103 to 105]. At 58 % the dry feed rises from 3.39 to 4.09 t per t LA (calculated).

**Inside the boundary:** feed preparation, both reactors, flash, char filtration, acid recycle, LA recovery and
purification, formic acid recovery, neutralisation of the acid purge, and the boiler that burns the char.

**Outside, but linked:** sludge supply, sulfuric acid, lime, MTHF make-up, power, ash and gypsum disposal, final
water treatment. LA esters and other derivatives are out of scope, as are the other oxo acids in the issue.

## Route comparison

| Route | What the open sources show | Decision |
|---|---|---|
| **A. Cellulose, dilute sulfuric acid, two continuous reactors (Biofine type)** | Demonstration plant for 1 short ton/day, run 1997 to 1999. LA yield of 0.42 to 0.53 kg/kg cellulose on kraft fibre [1, p. 103] | **Reference** |
| B. Cellulose, dilute acid, batch | Measured yield of 60 mol% at full cellulose conversion, at 150 °C with 1 M acid and only 1.7 wt% cellulose; higher temperature lowers the yield [4] | Variant and source of kinetics. Too dilute and slow for the reference |
| C. Fructose or glucose, mineral acid, batch | Best measured yields with sulfuric acid: 74 mol% from fructose and 60 mol% from glucose, both from 0.1 M sugar [15]. With hydrochloric acid: 64 mol% from glucose in an autoclave [16] | Main variant, for a clean sugar feed. Not the reference, see [below](#route-c-batch-mineral-acid-conversion-of-fructose-or-glucose) |
| D. Concentrated acid at low temperature | Patent claims 20 to 80 wt% acid at 60 to 160 °C and char that filters more easily [6] | Not selected: large acid recycle, no plant data read |
| E. Furfuryl alcohol ring opening | Yield of 85.1 mol% in a laboratory example with a ketone added; 40 to 65 % is given for the older method [7] | Not selected: pentose-based, outside the issue's feeds. Belongs with [#1014](https://github.com/ChemE-as-Code/process-library/issues/1014) and the furfuryl alcohol brief |
| F. Ozonolysis | One laboratory example from 3-methyl-2-cyclopentenone [8], yield 68 mol% (calculated) | Not selected. The issue's chapter names an ozonolysis route; we found no open source that shows its feed or industrial use |

**Why A.** It accepts wet waste fibre, and it is the only route for which we found both plant data and a stream table.

**How proven is it?** Less than the word "industrial" suggests:

- The demonstration plant did not reach commercial-grade LA [1, p. 10]. The developer changed the recovery afterwards.
- [2] reports commercial production at Caserta in 2015. We found no later proof of its output or present status.
- [9] says that the first plant at Caserta used this technology and that its small first reactor clogged completely
  with salts and humins when fed with tobacco waste.
- [10] models a plant with 0.64 kg LA per kg glucose. That is a yield of 99 mol%, so it is not evidence for a
  real yield.

## Reactions

```text
Cellulose unit   C6H10O5 → C5H8O3 + CH2O2              (LA + formic acid, net water zero)
Free hexose      C6H12O6 → C5H8O3 + CH2O2 + H2O
Path             cellulose → glucose → hydroxymethylfurfural → LA + formic acid
Side reaction    glucose, hydroxymethylfurfural → humins + water
Pentosan         C5H8O4 → C5H4O2 (furfural) + 2 H2O
```

**Three terms are kept apart in this brief**, all in mol per mol of hexose units:

- **Conversion** X: the share of the feed hexose that has reacted, to any product.
- **Yield** Y: LA formed per hexose unit fed. A percentage "of theoretical" in a source is this yield.
- **Selectivity** S = Y / X: LA formed per hexose unit reacted. It equals the yield only at full conversion.

Molar masses in kg/kmol: cellulose unit 162.141, hexose 180.156, LA 116.116, formic acid 46.025, water 18.015. The
limit is therefore 0.716 kg LA per kg cellulose and 0.645 kg per kg hexose.

**Selected yield: 0.50 kg LA formed per kg cellulose fed, or 69.8 mol%.** This is the plant's target and the basis of the
commercial design [1, pp. 102 and 124]. Measured instantaneous yields were 0.39 to 0.53 on kraft fibre, 0.43 to 0.50 on
the best sludge and 0.34 on municipal waste [1, p. 103]. The report also lists overall yields of 0.58 and 0.60 for that
sludge. These exceed the instantaneous values from the same runs, so they are not used.

**Conversion and selectivity of route A are not measured in the parts of [1] that we read.** Its yields come from LA in the
product and cellulose in the feed. No analysis of unreacted cellulose in the char, or of leftover glucose, was found. The
stream table shows no cellulose after the first reactor and no glucose after the second, which is a design assumption.

**Formic acid.** [4] always found LA and formic acid in a 1:1 molar ratio, and both were stable in the reactor. The
design in [1] uses 0.20 kg per kg cellulose, which matches 1:1 within 1 %.

## Route C: batch mineral-acid conversion of fructose or glucose

A sugar solution and dilute sulfuric or hydrochloric acid are heated in a closed vessel, held for minutes to hours, and
cooled. Fructose loses three water molecules to give hydroxymethylfurfural, which takes up water and splits into LA and formic
acid. Glucose goes the same way, partly through fructose, but much more slowly.

| Feed and conditions | Yield Y, mol% | Conversion X | Selectivity S |
|---|---:|---|---|
| Fructose 0.1 M, H₂SO₄ 1 M, 140 °C, batch [15] | 74 | gap: not given in [15] | gap: at least 74 % |
| Glucose 0.1 M, H₂SO₄ 1 M, 140 °C, batch [15] | 60 | gap: not given in [15] | gap: at least 60 % |
| Sucrose 0.05 M, H₂SO₄ 0.2 M, 160 °C, batch [15] | 61 | sucrose complete; its glucose and fructose not given | gap: at least 61 % |
| Glucose 1 part, 6 % HCl 10 parts, 160 °C, 15 min hold, autoclave [16] | 64 | called complete in the text, no measurement shown | 64 % if complete |
| Fructose, HCl 0.25 M, 130 °C, quoted in [17] | 83 | gap: original not read | gap |
| Glucose, HCl 0.25 M, 130 °C, quoted in [17] | 51 | gap: original not read | gap |
| For comparison, cellulose 1.7 wt%, H₂SO₄ 1 M, 150 °C, batch [4] | 60 | full, as stated | 60 % |

- The yields are measured LA yields. The first two were measured in earlier studies by the same group and are quoted in [15].
- [16] reports 41.4 kg LA per 100 kg glucose. Divided by the limit of 0.645 kg/kg this is 64 mol% (calculated).
- "At least" follows from S = Y / X with X at most 100 %. It is a lower bound, not a measurement.
- **Conversion alone says little about LA.** At 220 °C, 10 min and only 0.005 M sulfuric acid, 96 % of the fructose but 25 % of the
  glucose had reacted [18]. That tubular-reactor study aims at hydroxymethylfurfural, so its conversions must not be read as LA yields.
- [15] finds fructose about 100 times more reactive than glucose on average. It blames low LA yields at low temperature on
  incomplete conversion, mainly of glucose. So a low yield there is not only a selectivity loss.
- An acid resin in boiling water gave 36 mol% from fructose after 27 h (calculated from [5]). It is not a mineral-acid case and is
  listed only as an alternative catalyst.

**Material use (calculated).** The balance is per kg LA formed, for one pass without recycle.

| Case | Sugar, kg | Water, kg | Acid, kg |
|---|---:|---:|---:|
| Fructose, H₂SO₄, 74 mol% | 2.10 | about 116 | 11.4 |
| Glucose, HCl, 64 mol% | 2.42 | 22.7 | 1.45 |

```text
Fructose   0.1 mol/L × 0.74 × 116.116 = 8.59 g LA per litre;  sugar 1 / (0.74 × 0.6445) = 2.10
           water about 1000 / 8.59 = 116;  acid 98.08 / 8.59 = 11.4
Glucose    10 parts sugar × 0.414 = 4.14 parts LA;  sugar 10 / 4.14 = 2.42;  water 94 / 4.14 = 22.7;  HCl 6 / 4.14 = 1.45
```

With the recovery of route A (84.3 %, ASSUMED to apply here), 1 t of LA in the product takes about 2.5 t of fructose or 2.9 t
of glucose, against 2.4 t of cellulose.

**Why C is a variant and not the reference:**

- **For C.** Fructose gives the highest batch yields with mineral acid in this brief. There is no ash, lignin or fibre to
  pump, and glucose needs only minutes at 160 °C in [16].
- **Feed.** C needs a purified sugar, which competes with food use. Route A takes a waste fibre at a similar mass per tonne.
  [16] itself calls glucose ideal to operate but economically unattractive.
- **Dilution.** The best yields come from 0.1 M sugar. LA then leaves at below 1 wt%, and nearly all the acid must be recycled.
  [16] raised LA to about 10 % by recycling the liquor, but showed this on pulp mill rejects, not on sugar.
- **Evidence.** We found laboratory and autoclave data only. No open plant data, stream table, acid recovery or product purity was
  found for a sugar feed. Route A has plant data and a stream table.
- **Hydrochloric acid** is volatile and corrosive, so it needs its own recovery and materials. [16] used a tantalum-lined autoclave.

C becomes the better choice if the product must be free of paper-sludge impurities, or if a cheap sugar stream is available. Enzymatic
isomerisation of glucose to fructose is then an upstream step, outside the boundary. It is optional, because glucose also reacts directly.

**Gaps of route C:** conversion and unreacted sugar at the best yields, humin mass with a closed carbon balance, yield above
10 wt% sugar, batch cycle time with heating and cooling, and acid recovery. The kinetic model in [15] covers 80 to 180 °C,
0.005 to 0.5 M sulfuric acid and 0.05 to 0.5 M sucrose, and can support a batch reactor model.

## Mass balance per tonne

Recovery of LA from the reactor to the product is 6146 / 7292 = 84.3 %, from the stream table in [1, pp. 124 and 125].

```text
Cellulose fed       1000 / (0.50 × 0.8428)            = 2372.9 kg
LA formed           2372.9 × 0.50                     = 1186.5 kg
Formic acid formed  1186.5 × 46.025 / 116.116         =  470.3 kg
Cellulose left over 2372.9 − 1186.5 − 470.3           =  716.2 kg   (30.2 % of the cellulose)
  as humins         716.2 × 0.4445 / 0.631            =  504.5 kg
  as water          716.2 − 504.5                     =  211.7 kg
Dry feed            2372.9 / 0.70                     = 3389.9 kg   (6779.8 kg wet)
```

**ASSUMED: complete conversion of the cellulose (X = 100 %).** The humin figure rests on this. Under this assumption, selectivity to
LA equals the yield, 69.8 %, and the other 30.2 % has reacted to by-products. No measurement supports it for route A. The batch
study [4] did report full conversion, but with 60 mol% yield and under other conditions.

**ASSUMED: all of that 30.2 % becomes humins and water.** All its carbon goes to humins with 63.1 wt% C, the typical
composition quoted in [4]. As a check, the hydrogen and oxygen of this split then close within 1 %. This checks the
arithmetic, not the conversion. Soluble tar and other acids are not separated from the humins. [4] found less than 0.1 %
of the cellulose as gas.

If some cellulose does not react, the same LA yield means a higher selectivity and less humin:

| Conversion X (ASSUMED) | Selectivity to LA | Unreacted cellulose, kg/t LA | Humins, kg/t LA | Water from humins, kg/t LA |
|---:|---:|---:|---:|---:|
| **100 % (used here)** | **69.8 %** | **0** | **504.5** | **211.7** |
| 95 % | 73.5 % | 118.6 | 420.9 | 176.6 |
| 90 % | 77.6 % | 237.3 | 337.4 | 141.5 |

The total stays at 716.2 kg in each row, so a closed mass balance cannot show which row is right. Only an analysis of the
char can.

**ASSUMED:** half of the hemicellulose, taken as xylan, becomes furfural. The other half stays as solids. The 50 %
follows the design assumption in [1, p. 124].

| In, kg per t LA | | Out, kg per t LA | |
|---|---:|---|---:|
| Cellulose | 2372.9 | LA in product | 1000.0 |
| Hemicellulose | 135.6 | LA lost | 186.5 |
| Ash | 644.1 | Formic acid formed | 470.3 |
| Lignin | 237.3 | Humins, at ASSUMED full conversion | 504.5 |
| Sulfuric acid make-up, 100 % | 190.7 | Water formed | 230.2 |
| | | Furfural | 49.3 |
| | | Hemicellulose residue | 67.8 |
| | | Ash | 644.1 |
| | | Lignin | 237.3 |
| | | Sulfuric acid purged | 190.7 |
| **Total** | **3580.6** | **Total** | **3580.7** |

The closure error is below 0.01 % and comes from rounding. Feed moisture (3389.9 kg), steam, wash water, the water in
the product, solvent and acid used by alkaline ash are left out. The table closes because gaps are assigned as stated
above. It is not a check against plant data.

**Where the LA is lost** (losses scaled from [1]): 117 kg in the acid purge after extraction, 53 kg in the evaporator
residue and 17 kg in the filter cake.

**At 1.25 t/h:** 4.24 t/h dry feed, about 102 t per day. The design in [1] has 500 short tons per day of wet sludge and
gives about 22 kt/a of LA.

## Process blocks

Reactor and extraction conditions are those of the demonstration plant [1, p. 107]. Stripping, finishing and formic acid
recovery follow the commercial design [1, pp. 121 to 125].

1. **Feed mixing.** Ground sludge is wetted with recycled acid. Acid strength in the reactors is about 3 wt%.
2. **First reactor.** Plug flow, 220 °C, 12 s, 27 bar(g), heated by direct steam. The patent range is 210 to 230 °C, 13 to
   25 s and 1 to 5 % acid [11]. Cellulose breaks down to sugars and hydroxymethylfurfural.
3. **Second reactor.** Stirred tank, 200 °C, 25 min, 14 bar(g). LA and formic acid form. Furfural and part of the
   formic acid leave with the flash vapour.
4. **Flash, cooling and filtration.** The char is washed and burned. The demonstration plant used a centrifuge, the
   commercial design a vacuum drum filter.
5. **Acid recycle.** Part of the filtered liquor returns directly to the feed. This raised the LA concentration and made
   the plant more stable [1, p. 106].
6. **Extraction.** MTHF takes up LA in a multi-stage centrifugal extractor, at 2.5 kg solvent per kg liquor. The commercial
   design uses only about 0.64 kg/kg (calculated from its stream table) and counts on 90 % extraction, so this step needs a
   check with equilibrium data.
7. **Solvent recovery.** MTHF is stripped at 150 mmHg from the extract, and at atmospheric pressure from the acid liquor.
   It returns through a decanter because it forms an azeotrope with water.
8. **Finishing.** Hot air removes water, then a wiped-film evaporator distils LA at 25 mmHg and 154 °C (310 °F). The vapour
   pressure equation in [12] gives 159 °C at this pressure for pure LA, which fits.
9. **Formic acid.** Flash condensates go to two columns at different pressures. Only 23 % of the formic acid is
   recovered in the design. The rest mostly leaves with the acid purge.

**Recovery is the weakest block.** In the plant, tar was too viscous to pump out of the evaporator, water overloaded its
vacuum system, and formic acid corroded the vacuum pump [1, p. 116]. Two later options should be compared with MTHF before
a PFD is drawn:

- two-stage evaporation without solvent, which the developer adopted after the project [1, p. 115];
- extraction into an alcohol such as hexanol, then back-extraction into water, from a 2025 patent [13].

Only the MTHF case has an open stream table, so it is the reference for now.

## Acid use and neutralisation

| Item | kg per t LA | Basis |
|---|---:|---|
| Sulfuric acid make-up for the purge | 191 | 1172 / 6146 from [1, p. 125] |
| Extra acid used by alkaline ash | 102 | 3 kg per 100 kg dry sludge [1, p. 130]; samples ranged from 2.6 to 8.5 [1, p. 104] |
| Ca(OH)₂ to neutralise the purged sulfuric acid | 144 | calculated |
| Gypsum (CaSO₄·2H₂O) formed | 335 | calculated |

- The stream table has no acid use by the ash, although the cost sheet of the same report assumes 3 %. The realistic
  make-up is thus nearer 293 kg/t.
- The cost sheet has only 18 kg of lime per t LA. This cannot neutralise the purge. It also counts no loss of LA in
  recovery and has 0.18 t formic acid per t LA, against 0.11 t in the stream table. Its costs are not used here.
- The purge also carries about 355 kg formic acid and 117 kg LA per t. If lime neutralises the formic acid too, it
  takes about 286 kg more Ca(OH)₂. Recovering these acids first is the better design target.

## Energy

| Case | Steam, kg/kg LA | Power, kWh/kg LA |
|---|---:|---:|
| Demonstration plant, measured [1, p. 108] | 66 (31 high and 35 low pressure) | 44 |
| Commercial target of the developer [1, p. 108] | 19 (9 and 10) | 3.3 |
| Cost sheet [1, p. 129] | 5.8 | 0.65 |
| Stream table [1, p. 125] | 3.4 | not given |

These differ by a factor of about 20, so **no energy value is proposed as a benchmark**. Two reasons are visible:

- **Water.** The first feed pump limited the plant to 6 % solids, or about 3 % cellulose [1, p. 111]. The stream table implies about
  45 % dry feed in the slurry before steam (calculated), which was never shown. Steam use depends directly on this value.
- **Yield at high solids.** In [11], a 10 % sludge slurry gave 48 % of the theoretical yield, against 76 % at 4 %. Feed and
  acid strength also differed, but the yield of 69.8 % at high solids is a risk.

**Char as fuel.** Humins, lignin and hemicellulose residue add up to about 810 kg per t LA. At 10 000 Btu/lb dry, the
value in [1, p. 109], they hold about 19 GJ/t. The humin part again assumes full
conversion. Raising the 5.8 t of steam in the cost sheet takes about 15 GJ/t at an
ASSUMED 2.6 GJ per t steam, before boiler losses and drying of the wet cake. Self-supply is possible in that case, but not at
the developer's target of 19 t.

## Formic acid and allocation

Formation is fixed by the chemistry at 0.396 kg per kg LA formed, or 470 kg per t LA recovered. The design recovers about
110 kg of it. **How to share burdens between LA and formic acid is an open question**, and this brief sets no rule. The
result depends on three choices: how much formic acid is recovered and at what grade, whether furfural and char count as
products, and whether mass, energy or price is used. `formic-acid-1` makes 85 wt% acid from methanol and carbon monoxide. It is
a possible comparison for a substitution approach.

## Hazards to carry into the design

- **Hot acid under pressure.** Dilute sulfuric acid at 220 °C with abrasive solids. Teflon linings tore, and control
  valves wore out in about three weeks. Zirconium served well for the reactors [1, pp. 112 to 118].
- **Plugging.** One sludge caused repeated blockages in the reactor [1, p. 105], and Caserta reported full clogging [9].
  Relief and isolation must work with solids present.
- **Solvent.** MTHF is highly flammable and can form peroxides [14]. The plant's hazard study asked for a peroxide
  sampling procedure [1, p. 88]. Peroxides must not concentrate in the stripper or evaporator.
- **LA.** Most suppliers classify it as harmful if swallowed and irritating to skin and eyes. A minority report serious eye
  damage and skin sensitisation [3].
- **Formic acid vapour.** It damaged centrifuge bearings and the vacuum pump [1, pp. 113 and 116].
- **Char and dry fibre.** Both are combustible. No dust explosion data were found.

## Overlap with the library

- [`coverage.yaml`](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml) and the open LCI data have
  no levulinic acid entry, and no process folder makes it. This brief changes neither.
- [`cellulosic-ethanol-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/cellulosic-ethanol-1)
  also treats biomass with dilute sulfuric acid, but at 158 °C, to keep the sugars. Its feed handling, solids filtration
  and residue boiler can be reused as methods. Its reactor cannot.
- [`formic-acid-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/formic-acid-1) concentrates formic
  acid by pressure-swing distillation, the same principle as block 9.
- [#1014](https://github.com/ChemE-as-Code/process-library/issues/1014) (furfural) shares the feed. This sludge
  gives only about 49 kg furfural per t LA. With wood or straw, furfural becomes a real co-product.
- [#1477](https://github.com/ChemE-as-Code/process-library/issues/1477),
  [#1489](https://github.com/ChemE-as-Code/process-library/issues/1489),
  [#1022](https://github.com/ChemE-as-Code/process-library/issues/1022) and
  [#923](https://github.com/ChemE-as-Code/process-library/issues/923) cover other products. No duplicate and no child
  issue is proposed.

## Next deliverable and gaps

**Next: one block flow diagram of route A with a stream table** for 1.25 t/h, including water, steam and the acid recycle,
at two solids contents: 6 % as demonstrated and about 20 % as targeted. A simulated PFD should wait for the first three
gaps.

| Gap | Needed for |
|---|---|
| Yield at 10 to 25 % solids in continuous operation | reactor, feed use |
| Liquid-liquid data for LA, formic acid, water, sulfuric acid and MTHF | extraction, property model |
| Choice of recovery route, and a purity that it has reached | product specification |
| Full sludge analysis, with calcium carbonate and alkalinity | acid use, CO₂, gypsum |
| Measured cellulose conversion in route A, from unreacted cellulose in the char | selectivity, humin balance |
| Split of the 30 % gap into solid humins, soluble tar and unreacted cellulose | filtration, fuel value |
| Conversion, humin mass and yield at high sugar content for route C | comparison with route A |
| Formation enthalpy of LA. The WebBook page [12] lists none | reaction heat |
| Measured steam and power at scale | energy benchmark |
| Organic load of the acid purge and its treatment | wastewater, emissions |

For a model, the kinetics in [4] cover 150 to 200 °C and 0.05 to 1 M acid, so the first reactor at 220 °C lies outside
them. An activity-coefficient model (NRTL or UNIQUAC) with association of the acids in the vapour is a suggested start,
not a tested choice.

**Questions for the reviewer:** paper sludge or a purer cellulose as the reference feed; MTHF extraction or solvent-free
evaporation; 10 kt/a and location; the treatment of formic acid as a co-product.

## Source register

All sources below were read online on 2026-12-27 in the parts named. Only facts are used, in our own words, with no text,
table or figure copied. Patents are used as technical literature; freedom to operate was not assessed.

1. BioMetics, Inc., [Commercialization of the Biofine Technology for Levulinic Acid Production from Paper
   Sludge](https://www.osti.gov/servlets/purl/771246), final technical report, US DOE agreement DE-FC02-95CE41178, 2002
   (OSTI 771246). Read: introduction, technology, design basis and process description (PDF pp. 9 to 14, 42 to 49), results
   and performance (pp. 102 to 118), commercial stream table and cost sheet (pp. 121 to 130), parts of the HAZOP. Public
   government-sponsored report, no open licence seen, facts only. It was written by the developer.
2. M. Bailey, [GFBiochemicals starts up world's first commercial-scale
   plant](https://www.chemengonline.com/gfbiochemicals-starts-worlds-first-commercial-scale-plant-bio-based-levulinic-acid/),
   *Chemical Engineering*, 20 July 2015. Read: whole article. Publisher copyright, facts only. Based on a company statement.
3. PubChem, [levulinic acid, CID 11579](https://pubchem.ncbi.nlm.nih.gov/compound/11579). Read: melting point and GHS
   classification, which summarises supplier notifications to ECHA.
4. B. Girisuta, L. P. B. M. Janssen, H. J. Heeres, [Kinetic study on the acid-catalyzed hydrolysis of cellulose to
   levulinic acid](https://doi.org/10.1021/ie061186z), *Ind. Eng. Chem. Res.* 46, 1696 (2007),
   [repository copy](https://pure.rug.nl/ws/files/6703780/2007IndEngChemResGirisuta.pdf). Read: abstract, introduction,
   by-products, yield and
   reactor optimisation sections. Publisher copyright, free to read, facts only.
5. B. C. Redmon, [US 2,738,367 A](https://patents.google.com/patent/US2738367A/en) (1956). Read: description and the
   fructose example, from machine-read text. Laboratory scale.
6. B. D. Mullen et al., [US 9,598,341 B2](https://patents.google.com/patent/US9598341B2/en) (2017). Read: parts of the
   description on acid strength, temperature and char.
7. M. Otsuka et al., [US 3,752,849 A](https://patents.google.com/patent/US3752849A/en) (1973). Read: description and the
   first example, from machine-read text. Laboratory scale.
8. W. B. Edwards, [US 4,612,391 A](https://patents.google.com/patent/US4612391A/en) (1986). Read: description and the
   example for 4-oxopentanoic acid (levulinic acid). Laboratory scale.
9. A. M. R. Galletti et al.,
   [Levulinic acid from waste](https://bioresources.cnr.ncsu.edu/wp-content/uploads/2016/06/BioRes_07_2_1824_Galletti_ADLN_Levulinic_Acid_Prodn_Biomass_2313.pdf),
   *BioResources* 7 (2), 1824 (2012). Read: introduction and parts of the results. Free to read, licence not checked, facts
   only.
10. [Technical Evaluation of a Levulinic Acid Plant Based on Biomass Transformation under Techno-Economic and Exergy
    Analyses](https://pmc.ncbi.nlm.nih.gov/articles/PMC7931420), *ACS Omega*, 2021. Read:
    results section. CC BY-NC-ND 4.0, facts only. Simulation, no plant data.
11. S. W. Fitzpatrick, Biofine, [US 5,608,105 A](https://patents.google.com/patent/US5608105A/en) (1997). Read: description
    and all examples. Pilot scale, up to about 1 L/min of slurry.
12. NIST Chemistry WebBook, SRD 69, [4-oxopentanoic
    acid](https://webbook.nist.gov/cgi/cbook.cgi?ID=C123762&Units=SI&Mask=FFFF). Read: phase change data. Antoine equation
    from Stull 1947. Copyrighted compilation, single values cited.
13. S. W. Fitzpatrick, Biofine Technology, [US 12,227,474 B2](https://patents.google.com/patent/US12227474B2/en) (2025).
    Read: parts of the description on extraction.
14. NOAA CAMEO Chemicals, [methyltetrahydrofuran](https://cameochemicals.noaa.gov/chemical/3972). Read: general description
    and reactivity alerts. It gives no flash point.

15. J. N. M. Tan-Soetedjo et al., [Experimental and kinetic modeling studies on the conversion of sucrose to levulinic acid and
    5-hydroxymethylfurfural using sulfuric acid in water](https://pmc.ncbi.nlm.nih.gov/articles/PMC5695899), *Ind. Eng. Chem.
    Res.* 56, 13228 (2017). Read: whole text, without the supporting information. CC BY-NC-ND, facts only. Laboratory ampoules. Its fructose
    and glucose yields are quoted from the two studies named under the pointers.
16. L. J. Carlson, [US 3,065,263 A](https://patents.google.com/patent/US3065263A/en) (1962). Read: description, Examples I to
    III and the certificate of correction, with the tables checked on the scanned pages.
17. S.-H. Pyo et al., [Clean production of levulinic acid from fructose and glucose in salt
    water](https://pmc.ncbi.nlm.nih.gov/articles/PMC7315427), *ACS Omega* 5, 14275 (2020). Read: introduction and results. CC BY. Used only
    for the hydrochloric acid yields that it quotes from another study, so these are second-hand.
18. D. Steinbach, A. Kruse, J. Sauer, P. Vetter, [Sucrose is a promising feedstock for the synthesis of the platform chemical
    hydroxymethylfurfural](https://publikationen.bibliothek.kit.edu/1000081460/7450941), *Energies* 11, 645 (2018). Read:
    methods, carbon balance and conclusions. CC BY. Laboratory tubular reactor.

**Pointers, not read here:** the original studies behind the sulfuric acid yields in [15], Fachri et al. on
[fructose](https://doi.org/10.1021/acssuschemeng.5b00023) (2015) and Girisuta et al. on glucose (*Chem. Eng. Res. Des.* 84, 339,
2006). We could not open a free copy of either. They are the next place to look for conversion data. The Ullmann's Encyclopedia chapter
[Oxocarboxylic Acids](https://doi.org/10.1002/14356007.a18_313) is known only through the notes in the issue. It supplies
no number here.
