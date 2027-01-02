---
stage: design-brief/v1
issue: 1047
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
    document: 1047-insect-control.md
    issue: 1047
    author: claude
  sha256: b89535b1c72028414e51195faf6c19affc896cd6017775f3ce72f2912282c597
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product section sets 1 t of technical cypermethrin at the plant gate, at the declared
          minimum 930 g/kg, as the functional unit; the modelled site figure is the 3,600 t/a proposed
          at Dahej-III, which the brief marks as an application figure, not output.
      feeds:
        state: present
        evidence: 'The plant case lists per tonne: DV acid chloride 590, 3-phenoxybenzaldehyde 504, sodium
          cyanide 140, phase-transfer catalyst 6, water 3,700, n-hexane 1,770, 50% hydrogen peroxide 42
          and sodium bicarbonate 20 kg, with the second plant''s independent bill beside it.'
      product_grade_state:
        state: present
        evidence: Technical material (TC), a yellow to brown viscous liquid drummed off the stripper,
          at not less than 930 g/kg with cis between 40 and 60% and capped water, hexane, permethrin and
          m-phenoxyphenylacetonitrile; the EU entry's 920 g/kg and 5 g/kg hexane are set beside it.
      route:
        state: present
        evidence: Choice and the variants table select the one-pot cyanide esterification of the aldehyde
          with DV acid chloride in n-hexane over a phase-transfer catalyst (variant A), against a THF/water
          one pot, the two-step cyanohydrin route and the permethrin and alpha-cypermethrin variants.
      boundary:
        state: present
        evidence: 'Proposed boundary table: inside is cyanohydrin formation and esterification in one
          pot, phase separation, cyanide detoxification, alkali and water washes, vacuum hexane stripping
          and recovery, and drumming; feed manufacture, isomer enrichment, formulation, effluent treatment
          and utilities are outside.'
      assumptions:
        state: present
        evidence: Stated ASSUMED items include reading the two specification impurities as the des-cyano
          ester and a cyanohydrin-derived nitrile, the allocation of the charge-minus-product gap to unreacted
          excess in both the plant and patent cases, the 10 wt% quench strength, and reading the Indian
          production row as technical grade.
      comparison:
        state: present
        evidence: 'Candidate table ranks reported Indian FY 2024-25 production: cypermethrin 10,800 t
          against permethrin 1,700, deltamethrin 800, alphamethrin 200 and imidacloprid nil; the recipe
          is also compared plant to plant at 1.020 against 1.019 eq acid chloride and 1.124 against 1.092
          eq cyanide per mol of aldehyde.'
      target:
        state: absent
        evidence: '''Before building the process'' is eight things to settle or source (hexane limit,
          assay, conditions, the 46 kg/t, effluent analysis, energy, the cyanide question) and ends by
          saying not to start a process folder on this brief alone. No diagram, stream table, run record
          or model is named as the next output.'
    consistency:
      confirmed: true
      evidence: 'Recomputed both cases from the filing''s own charges: extents 2.4021 and 2.2340 kmol,
        consumptions 476.2/117.7/546.5 and 442.8/109.5/508.3 kg, salt 140.4 and 130.5, the three excesses
        and their sums 93.6 and 173.5 kg/t; the aldehyde-basis ratios 1.020 and 1.124 at the first plant
        and 1.019 and 1.092 at the second; the peroxide arithmetic (21 kg = 0.6174 kmol, 15.5 kg needed
        in case P, 21.2 in case T, break-even at 932 g/kg); chlorine closing at 275.8 kg on both readings;
        the patent case (factor 1,714.9, 587.2 + 564.7 = 1,151.9 against 1,152.0, HCl 87.6 kg, predicted
        1,106.9 against the weighed 1,082.3, a 24.6 kg/t or 2.2% gap, and 127.3 kg of Na2CO3 against a
        64.3 kg quench); hexane 204 and 100 kg/t make-up at 88.5% and 96.7% recovery; effluent 4.0 t;
        and the deltamethrin figures that the brief calls impossible (6.9 eq of acid at 209.07 g/mol and
        16 times the 316 kg of bound bromine). The equation closes on every element. The one non-closure,
        the patent''s 2.2% residue gap, is stated as unexplained rather than hidden, and the brief does
        not build the reference balance on it.'
    sources:
      confirmed: false
      evidence: 'Confirmed: [1] (930 g/kg declared minimum, cis 40-60%, hexane and permethrin 6 g/kg,
        nitrile 13 g/kg, yellow to brown viscous liquid, five batches made in 2020-2021 by the named maker,
        process held confidential, and the transposed CAS on the identity page); [7] (1984 first registration
        by FMC, the four technical registrants, about 1.0 million lb a.i. a year applied); [8] (cyanide
        ceiling 5 mg/m3 as CN, IDLH 25 mg/m3, incompatibility with acids); [10] 950 g/kg and the named
        Indian producer; [11] 985 g/kg; [12] 970 g/kg with no relevant impurity. Nothing read contradicts
        the brief.'
    open:
    - 'The brief withholds the product choice from the gate itself: its closing item says not to start
      a process folder on this brief alone because a person has to accept the selection of technical cypermethrin
      out of the class first. That acceptance is needed before phase-2 scope can begin.'
    - 'Most sources with quantitative claims could not be read. The two plant filings [2] and [3], which
      carry both per-tonne balances, the reagent bills, the proposed 3,600 t/a and the only stated reaction
      conditions, and the third filing [9], were unreachable because the host could not be resolved. The
      patents [4], [5], [6], [13] and [15] (route envelope, the kilogram-scale example and its residue,
      the cyanide window) returned a host rate limit. The Indian production statistics [19], [20], [21]
      (the whole production and capacity series), the EU register download [22] (the nine registrations)
      and the amending act [14] were excluded by robots rules or refused. For [18] only the act''s title
      and metadata came back, not Annex I or II, so the 920 g/kg purity, the 5 g/kg hexane limit, the
      dates and the drift thresholds are unread. Needed: a person reads [2], [3], [5], [19] and [18] at
      the cited places and confirms those figures before this brief''s balances are relied on.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - A batch assay for the tonne each filing outputs, which moves the reaction extent by 7% and with
      it every reagent excess and the peroxide duty; until then a model carries the assay as an explicit
      parameter.
    - An effluent analysis for the 4.0 t/t of aqueous waste and a composition for the 46 kg/t residue,
      needed to size detoxification and the evaporator and to write any water-emission row (LCI work).
    - Steam, power and cooling for the stripping duty, and the reactor headspace cyanide question, which
      the brief correctly routes to a HAZOP with its own evidence.
---
# Insect control: technical cypermethrin from 3-phenoxybenzaldehyde, sodium cyanide and DV acid chloride

Discovery brief for [#1047](https://github.com/ChemE-as-Code/process-library/issues/1047), under coverage tracker
[#174](https://github.com/ChemE-as-Code/process-library/issues/174). Library priority **P3**.
**Proposed brief, unreviewed.** No process ID is reserved, no `coverage.yaml` entry is created, and design
maturity, calculation maturity and review status are **not assessed**.

Labels used throughout: **ASSUMED** is our own choice or estimate, *calculated* is arithmetic done here from
cited inputs, **OPEN** is a quantity no source read for this brief supplies. Numbers in brackets point to the
[source register](#source-register), which also records what was read and on what terms. Patent facts are cited
as **column:line** of the printed grant, read from the official patent facsimile; a condition without a printed
locator is marked **OPEN** rather than guessed. Sources were read on 2026-12-29 and 2026-12-30.

## Choice

"Insect control" is a class, not a product. This brief takes **technical cypermethrin** (CAS 52315-07-8, CIPAC
332) as the one saleable active ingredient of the class to carry forward, and the **one-pot cyanide
esterification of 3-phenoxybenzaldehyde with 3-(2,2-dichlorovinyl)-2,2-dimethylcyclopropanecarbonyl chloride
("DV acid chloride", CMAC) in n-hexane over a phase-transfer catalyst** as the reference route. The boundary
ends at **drummed technical cypermethrin**; formulation of the finished insecticide is outside, as in
[885-carbamates.md](885-carbamates.md).

**Main findings:**

- **Two independent plant material balances exist in open government filings, both per tonne of product.** An
  Indian environmental-clearance filing for Dhanuka Agritech at Dahej-III [2] gives a closed input/output table
  at **6,772 kg in = 6,772 kg out per MT** of technical cypermethrin, and a pre-feasibility report for Heranba
  Industries at Saykha [3] gives a second one at **6,580 kg in = 6,580 kg out per 1,000 kg**. Nothing comparable
  was found for any other insecticide active in this work.
- **The plant bill fits the reaction equation, but the assay of its tonne is OPEN and the fit depends on it.**
  Neither filing states the active content of the "1,000 kg" it outputs [2, PDF p. 36; 3, PDF p. 165], so the
  balance is worked twice: at a hypothetical 1,000 kg of contained active the excess reagents come to
  **93.6 kg/t**, and at the declared minimum of 930 g/kg that is the functional unit here, **173.5 kg/t**
  (*calculated*). The check that does **not** depend on the assay is the molar bill on the aldehyde:
  **1.020 eq of acid chloride and 1.124 eq of cyanide per mol of aldehyde** at [2], 1.019 and 1.092 at [3], the
  cyanide ratios sitting below the 1.2–1.6 window of [4, 3:1–4]
  ([material balance](#material-balance-per-tonne-of-technical-cypermethrin)).
- **The published specification fingerprints the route.** WHO specification 332/TC caps **hexane at 6 g/kg**,
  **permethrin at 6 g/kg** and **m-phenoxyphenylacetonitrile at 13 g/kg** in the technical material [1,
  pp. 7–8]. The first is the reaction solvent of both plant filings [2, 3]; reading the other two as the
  des-cyano ester and a cyanohydrin-derived nitrile is **ASSUMED** here from their structures, since no source
  read states their origin. Either way the specification can be used to check a balance, not merely to describe
  the product.
- **The patent record gives a kilogram-scale balance that does not close against the weighed residue.** US 5,028,731
  Example 2 charges 1.505 mol of acid chloride and 1.462 mol of cyanohydrin and isolates 631.1 g of residue
  assaying 92.4% cypermethrin [5, 4:11–37]; the patent's TABLE I repeats it at **3.5 mol,
  1,494.4 g of residue** [5, Table I, printed cols 5–6, run 11]. Two separate numbers must not be
  confused. The first is arithmetic only: once the 64.4 kg/t gap between charge and product is *assigned* to the
  unreacted excess of the two reactants — an **ASSUMED** allocation, since the example reports no by-product and
  no recovery of either reagent — the input and output columns agree to **0.1 kg/t**, which is rounding. The
  second is a real test against measurement: the non-volatile matter predicted by that allocation, 1,106.9 kg/t,
  exceeds the **weighed** isolated residue of 1,082.3 kg/t by **24.6 kg/t (2.2%)**, and that discrepancy is
  **unexplained** ([the patent case](#the-patent-case-us-5028731-example-2)).
- **The solvent make-up is 204 kg/t and the filing explains three quarters of it.** On the reference filing's
  own recycle basis — 1,770 kg of hexane charged against 1,566 kg recovered — the plant buys **204 kg/t of fresh
  hexane** (*calculated*), of which **158 kg/t** is named as "hexane distillation loss" and the remaining
  **46 kg/t** has no stated destination. It matches the filing's uncharacterised 46 kg/t "residue" line exactly,
  but [2] gives that line no composition, so where this hexane goes is **OPEN** and the residue is not read as
  solvent here ([the hexane note](#consumption-waste-and-energy-per-tonne)).
- **Energy is a complete blank.** No open source read here gives steam, power or cooling for any cypermethrin
  unit. The plant filings give only site-wide boilers shared across a dozen products [2, PDF p. 24]. The
  distillation of **1.77 to 3.0 t of hexane per tonne of product** [2, 3] is the duty that matters and it is
  **OPEN**.
- **The hazard that governs the design is cyanide, not the product.** The route dissolves sodium cyanide in
  water beside an acid chloride; the aqueous layer is detoxified with hydrogen peroxide [2, PDF p. 35] or with
  sodium hypochlorite down to below 0.2 ppm [3, PDF p. 165]. Sodium cyanide carries a NIOSH ceiling of 5 mg/m3 (as CN)
  and an IDLH of 25 mg/m3, and contact with acids releases hydrogen cyanide [8]. Those are facts with sources,
  not an assurance that any control is sufficient.
- **Industrial-scale manufacture of the product is demonstrated, not inferred.** India's Department of Chemicals and
  Petrochemicals lists cypermethrin by name in its product-wise production annexure, compiled from the
  **production returns manufacturers file** rather than from any application, and reports an unbroken series
  from **8,530 t in FY 2015-16 to 10,770 t in FY 2024-25**, peaking at **16,480 t in FY 2021-22**, against an
  installed capacity of 44,740 t [19, Table 3; 20, Annexure-I; 21, Annexure-I] — three sources that agree on
  every overlapping year. EPA's registration system carries **nine uncancelled technical registrations at
  94.0–98.5% active, held by five registrants**, the oldest approved in June 1984 [22]; and the WHO
  specification rests on five batches **manufactured in 2020 and 2021** at a named plant [1, p. 10]
  ([the evidence](#evidence-of-manufacture-at-industrial-scale)). **Site-level output remains OPEN**: the
  **3,600 t/a** at the Indian site modelled here is a capacity *proposed* in an application for environmental
  clearance [2, Annexure-1], no clearance or consent granting it was obtained, and what either Indian site makes
  is unknown here.
- **Industrial deployment of the selected route, as distinct from the product, is OPEN.** Every scale source
  above counts **cypermethrin**, not a route: the Indian production returns carry a product line with no process
  attached [19, 20, 21], EPA registers products and not processes [22], and the WHO batches are one
  manufacturer's material with no route stated [1]. **National product output does not establish
  route-specific manufacture.** The only documents that describe the one-pot cyanide esterification at a plant
  are the two applications [2, 3], which state a *proposed* capacity and nothing built, operating or produced.
  So the route is sourced as an industrially *intended* route with two filed plant balances — enough to model —
  and **not** as a route evidenced to have made any of the reported tonnes, and no share of national output may
  be attributed to it.
- **The product is a current product in both large markets.** EPA's reregistration eligibility decision records
  US use of about **1.0 million lb a.i. per year** and named four technical registrants in 2006 [7, PDF p. 10],
  five hold nine registrations today [22]; and the EU renewed the approval on
  **1 February 2022 to 31 January 2029**, as a candidate for substitution, at a purity of **920 g/kg** with
  **hexane capped at 5 g/kg** as an impurity of toxicological concern [18, Annex I and Annex II (2)].

## Overlap check

Checked against `processes/`, `coverage.yaml` and `chemicals/chemicals.yaml` on 2026-12-29: **no process folder,
no coverage entry and no registry chemical covers cypermethrin, any other pyrethroid, 3-phenoxybenzaldehyde or
the DV acid chloride.** `coverage.yaml` contains no insecticide, pesticide or agrochemical row at all. The
discovery briefs named in the issue plan were each read and none covers the selected product:

| Brief | What it selects | Why cypermethrin does not duplicate it |
| --- | --- | --- |
| [885-carbamates.md](885-carbamates.md) | **Carbaryl**, 1-naphthyl *N*-methylcarbamate, from 1-naphthol and methyl isocyanate; boundary ends at dried technical carbaryl | **The adjacent scope that must not be repeated.** Also an insecticidal active ending at technical grade, but a carbamate ester of a naphthol, not a cyclopropanecarboxylate; no shared feed, reagent or unit operation. Its exclusion of formulation is the boundary convention followed here. |
| [869-benzofurans.md](869-benzofurans.md) | Coumarone-indene **resin** from coke-oven oils | Not a pesticide. It names the carbofuran intermediate "furan phenol" as the best *synthetic* benzofuran candidate and proposes a separate issue for it; carbofuran is a carbamate, not a pyrethroid, and is not selected here either. |
| [957-dithiocarbamates.md](957-dithiocarbamates.md) | Aqueous **sodium dimethyldithiocarbamate** at ~40 wt%, a microbiocide | Different product class, sold as a solution with no isolation step. Shares only the fact of being a crop-protection chemical. |
| [1546-mancozeb.md](1546-mancozeb.md) | Technical **mancozeb**, an ethylenebis(dithiocarbamate) **fungicide** | Fungicide, not insecticide; manganese/zinc polymer precipitated in water. No overlap of feed or step. |
| [917-chlorophenoxyalkanoic-acids.md](917-chlorophenoxyalkanoic-acids.md) | **2,4-D** technical acid, a **herbicide** | Herbicide; alkaline condensation of a chlorophenol with chloroacetic acid. No overlap. |

None of those five briefs selects a pyrethroid, and none claims cypermethrin, permethrin, deltamethrin or
imidacloprid, so the product selected here is free.

## Evidence of manufacture at industrial scale

The product selected here is one a library of real processes may model only if it is in fact made at industrial
scale. **It is, and the evidence is reported output, not an application** — for the *product*. Whether the
*route* selected here makes any of that output is a separate question and stays **OPEN**, under "what this
settles and what it does not" below. India's Department of Chemicals and
Petrochemicals (DCPC) carries **CYPERMETHRIN as its own line** in the statutory product-wise production
annexure of its chemical statistics, under the group "Pesticides and Insecticides", compiled by the
department's Statistics and Monitoring Division from the **monthly production returns that manufacturers file**
— not from capacity applications. The note under the table states that basis and restricts it to large- and
medium-scale units [19, Table 3].

| Financial year | Reported production, t | Installed capacity, t | Source read |
| --- | ---: | ---: | --- |
| 2015-16 | 8,530 | — | [21] |
| 2016-17 | 7,880 | — | [21] |
| 2017-18 | 8,250 | 24,430 | [21] |
| 2018-19 | 10,950 | 25,100 | [21] |
| 2019-20 | 10,870 | 23,830 | [21] |
| 2020-21 | 12,290 | — | [20] |
| 2021-22 | 16,480 | — | [20] |
| 2022-23 | 10,880 | 26,800 | [20] |
| 2023-24 | 8,560 | 44,780 | [20] |
| **2024-25** | **10,770** | **44,740** | [20] |

All figures are printed in thousands of tonnes and are converted here. [19, Table 3] gives the same series for
2017-18 to 2024-25 to one decimal of a thousand tonnes and the same three later capacities; the two-decimal
figures of [20, Annexure-I, printed p. 46] and [21, Annexure-I, printed p. 73] are preferred above where both
exist. **The three documents were cross-checked against each other** and every overlapping year agrees to the
rounding of the coarser table (16.5 against 16.48, 8.6 against 8.56, 10.8 against 10.77, 8.2 against 8.25,
11.0 against 10.95 thousand tonnes), so the year-to-column reading is firm and the series is unbroken from
FY 2015-16 to FY 2024-25.

**What this settles and what it does not.**

- **Settled: cypermethrin is manufactured at the scale of roughly 7,900 to 16,500 t a year in India alone, and
  has been for a decade** [19, 20, 21]. The largest worked example in the open patent record isolates 1.5 kg
  [5]; these are thousands of tonnes a year, reported by the manufacturers themselves, so the **product** this
  brief models is made at a scale a library of real processes can legitimately model. That is a statement about
  the product and not about the route — see the OPEN item below. Capacity utilisation runs at
  about **24%** on the latest year (*calculated* from the table's own two columns; the table prints 24.1% under
  a heading that names the previous year).
- **Settled: the product's producers are named in current government registers.** EPA's Pesticide Product
  Information System, in its snapshot of 29 December 2026, carries **nine uncancelled registrations of
  technical cypermethrin at 94.0% to 98.5% active, held by five registrants** — Syngenta Crop Protection
  (EPA Reg. 100-989, 95.0%), FMC Corporation (279-3275 and 279-3292), Sumitomo Biorational / MGK (1021-2725,
  -2726, -2773, -2852), Control Solutions (53883-89, 96.7%) and UPL Delaware (91813-15, 96.7%) [22]. The
  register has moved on from the four technical registrants of 2006 [7] — two of those names persist, one
  appears under a successor company and one is gone, and MGK and Control Solutions are new to it. The oldest of
  the nine carries an approval date of **12 June 1984**, the year [7] reports for the first registration, but
  PPIS records only the current holder, so whose registration that was in 1984 is **OPEN** here. The 2021
  approval among them (1021-2852) shows the register is still being added to.
- **Settled: the WHO specification rests on batches that were actually manufactured.** The appraisal behind
  332/TC records a five-batch GLP analysis of cypermethrin **manufactured during 2020 and 2021** by Hemani
  Industries Ltd, replacing an earlier five-batch set from 2011 [1, p. 10]. An intergovernmental specification
  resting on dated production batches is evidence of real manufacture, albeit at one named manufacturer only —
  Hemani was the sole submitter.
- **Corroborating, and not a production figure: trade.** Indian exports of cypermethrin rose from 9,706 t in
  2017-18 to **19,698 t in 2024-25** against imports never above 110 t in any of those years [19, Tables 16 and
  17, from DGCIS Kolkata]. These are customs quantities by product weight and the report's own note on the
  trade series says it covers technical material and formulations together, so the export tonnage **exceeds**
  technical production in several years and may not be read as active-ingredient output. It corroborates a
  sustained commercial trade; it does not measure production.
- **Still OPEN: the grade basis of the production row.** [19] labels several neighbouring rows "TECHNICAL" or
  "TECH" and labels the cypermethrin row neither, and states no assay for the tonnes it reports. Reading the
  figure as technical-grade material is therefore **ASSUMED** here, as is any conversion of it to contained
  active. Nothing in this brief's balances is derived from it.
- **Still OPEN: deployment of the selected route.** Not one of the sources above records a **process**.
  The production returns report a product line [19, 20, 21]; PPIS registers products [22]; the WHO appraisal
  rests on batches whose route is not stated [1]. The open record itself carries at least three ways to the same
  molecule — the one pot selected here, the same one pot in a water-miscible aprotic solvent, and two steps
  through an isolated cyanohydrin (variants A, B and C of [the variants
  table](#the-reaction-and-its-variants)) — so **national output of the product says nothing about which of them
  made it**. No share of the
  10,770 t of FY 2024-25, or of any other year, may be attributed to the one-pot route. What is sourced for the
  route is narrower and must be stated as such: **two filed plant balances describing it at two named Indian
  sites [2, 3]** — both in applications for *proposed* capacity, so even there it is a route a company set out
  to build, not one shown to be running. The route is modelled here because it is documented at plant scale and
  self-consistent, not because any reported tonne has been traced to it.
- **Still OPEN: output at any named site.** None of these sources attributes a tonne to a plant. The Dhanuka
  and Heranba figures remain **proposed** capacities in applications [2, 3], no granted clearance or consent was
  read for either, and what either site makes is unknown here. **National production is sourced; site
  production is not.**

## Which active ingredient out of the class

Six candidates were compared on three things the issue asks for: scale, a named site, and whether the open
record supports a per-tonne balance. **The site tonnages below are proposed capacities, not measured output**:
each comes from an application to an Indian environmental authority, so it is what a site intends to make, not
what it was permitted to make and not what it made — no granted clearance or consent was obtained for any of
them. The US figure in the table is a **national use** figure for the registered product [7], which is not
production either: it says nothing about where the material was made, and US use can be met from imports.
**Output at every named site is therefore OPEN**, and the capacity column below ranks candidates by intention
only. What *is* sourced, for cypermethrin and for several of the alternatives, is **national reported
production** from the Indian production returns [19, 20, 21] — see [evidence of manufacture at industrial
scale](#evidence-of-manufacture-at-industrial-scale) — and that is the column that establishes scale.

Five of the six candidates appear by name in the same production annexure, which lets them be ranked on
reported output rather than on intention. Reported Indian production in **FY 2024-25**, converted from the
thousands of tonnes the table prints [19, Table 3]:

| Candidate | Reported production FY 2024-25, t | Installed capacity, t |
| --- | ---: | ---: |
| **Cypermethrin** | **10,800** | 44,700 |
| Permethrin (as "PERMETHRIN TECH") | 1,700 | 1,700 |
| Deltamethrin | 800 | 1,000 |
| Alpha-cypermethrin (as "ALPHAMETHRIN") | 200 | 700 |
| Imidacloprid (as "IMIDACALOPRID TECH") | **nil** (reported zero since 2019-20, CAGR −49.2%) | 200 |
| Carbaryl | not listed | not listed |

**Cypermethrin outproduces every alternative in the class by at least six to one on this evidence**, and the
runner-up of the open-data ranking, imidacloprid, reports no Indian output at all in the latest five years —
which is consistent with the lapse of its EU approval [14] and is a second reason not to select it. The same
caveats as above apply to the grade basis of these rows, and reading the table's "ALPHAMETHRIN" row as
alpha-cypermethrin is **ASSUMED** from the synonym: [19] gives no CAS number for any row.

| Candidate | Proposed capacity, and named site | Open-data availability | Decision |
| --- | --- | --- | --- |
| **Cypermethrin** (52315-07-8) | **3,600 t/a proposed** (an application figure, not a permit and not measured output) at M/s Dhanuka Agritech Ltd, Plot D-3/1/A, Dahej-III, Bharuch [2, Annexure-1]; also listed at M/s Heranba Industries Ltd (Unit VI), GIDC Saykha, Vagra, Bharuch [3, §1.3]. US **use** of ~1.0 million lb a.i./a, a national use figure that is neither a site capacity nor production; first registered 1984 by FMC; technical registrants FMC, Syngenta, United Phosphorus International, Valent BioSciences [7, PDF p. 10]. EU approval renewed to **31 January 2029** [18]. **Reported Indian production 10,770 t in FY 2024-25** [19, 20] | **Best.** Two closed plant balances [2, 3]; a reported national production series over ten years [19, 20, 21]; three patents with worked examples at 10 mmol to 3.5 mol [4, 5, 6]; a WHO specification whose impurity clauses name the solvent and the by-products [1]; an EU purity and impurity entry to check them against [18] | **Reference case.** |
| Alpha-cypermethrin (65731-84-2) | 600 t/a proposed at the same Dhanuka site [2, Annexure-1]; a raw-material bill and an epimerisation description at Heranba [3, §1.3, PDF p. 166] | Same chemistry with a cis-enriched acid chloride, plus a triethylamine epimerisation and a second crystallisation | **Variant**, not the reference: one more separation and an isomer loop. |
| Permethrin (52645-53-1) | 1,200 t/a proposed at the same Dhanuka site [2, Annexure-1], with its own closed balance at 6,485 kg/MT [2, PDF p. 38]. FAO 331/TC reference material is produced by Bilag Industries Pvt Ltd (India), specification proposed by Sumitomo Chemical Co. Ltd [10, p. 7 of 19] | Good: no cyanide at all, one bond formed, and the same acid chloride. Specification ≥ 950 g/kg with the cis:trans ratio in 30:70 to 50:50 [10, p. 5 of 19] | **Nearest variant.** Recorded in [routes](#the-reaction-and-its-variants) as the no-cyanide case. Not selected: smaller proposed tonnage at the one site with public numbers, and no impurity clause to check a balance against. |
| Deltamethrin (52918-63-5) | No tonnage given; listed as a product at Heranba Saykha [3, §1.3]; FAO/WHO publishes evaluation reports for TC from Bayer CropScience, Gharda, Heranba, ISAGRO, Rotam, Tagros, Jiangsu Yangnong and Sharda [11] | Worst of the four actives with plant data. The one plant bill carries entries that are not stoichiometrically possible as printed: 2.841 t of "cypermethric acid" per tonne of deltamethrin is **6.9 molar equivalents**, and 5.065 t of bromine is **16 times** the 316 kg of bromine bound in a tonne of product (both *calculated* from [3, §1.3] on a molar mass of 505.2 g/mol). There is no flowsheet to reconcile them against, and the solvent table reports only **75.9%** recovery of methylene dichloride [3, PDF p. 130]. Specification ≥ 985 g/kg [11] | **Not selected.** A balance built on it would not be defensible. |
| Imidacloprid (138261-41-3) | **1,000 t/a proposed** at M/s Coromandel International Ltd, Plot Z/103/G, SEZ-2, Dahej [9, PDF p. 7], with an annual raw-material bill for the product and for its nitro-imino-imidazolidine intermediate [9, PDF pp. 23–24]. FAO specification ≥ 970 g/kg, no relevant impurities [12] | Strong runner-up: the bill gives 831 kg CCMP, 822 kg NIM, 246 kg NaOH and 5,700 kg DMF per tonne [9], which matches the ratios of a granted process patent [13, 3:4–20] | **Not selected.** Its EU plant-protection approval **expired on 1 December 2020** after the applicants withdrew support for renewal [14, Annex (1), row 216], and the route needs a second reaction section for the imidazolidine from guanidine nitrate. Cypermethrin keeps an EU approval ([regulatory position](#regulatory-position)). |
| Carbaryl (63-25-2) | — | — | **Excluded by rule.** Already the subject of [885-carbamates.md](885-carbamates.md); a product covered there may not be selected here. |

**Why not a formulated insecticide.** Both plant filings read here stop at the technical material and drum it
[2, PDF p. 35]. Emulsifiable concentrates, suspension concentrates and dusts are blending operations with their
own adjuvant lists, and the specification clauses that make a balance checkable (hexane, permethrin,
m-phenoxyphenylacetonitrile) are written for the **TC** [1]. The technical grade is therefore the saleable
state this library should model.

## Product

| Item | Value | Source |
| --- | --- | --- |
| Product | Cypermethrin, technical material (TC), C22H19Cl2NO3, relative molecular mass 416.3, CAS 52315-07-8, CIPAC 332 | [1, pp. 6–7 and, for the CAS number, p. 14] |
| Description as sold | A yellow to brown viscous liquid, free of visible foreign matter and of added modifying agents; drummed as it comes off the stripper | [1, p. 7, clause 1]; [2, PDF p. 35] for drumming |
| Active content | Declared, **not less than 930 g/kg**; the average measured content may not fall below the declared minimum | [1, p. 7, clause 2.2] |
| Isomer ratio | The **cis**-isomer content is declared and must lie **between 40% and 60%** of the total cypermethrin | [1, p. 7, clause 2.3] |
| Relevant impurities | water **max 1 g/kg**; hexane **max 6 g/kg**; permethrin **max 6 g/kg**; m-phenoxyphenylacetonitrile **max 13 g/kg** | [1, p. 7, clauses 3.1–3.4] |
| Conditional impurity | Permethric acid anhydride can arise from some manufacturing processes; above **0.1 g/kg** in another manufacturer's product it may be designated relevant and would then need its own clause | [1, p. 8, Note 1] |
| Basis of the specification | Evaluation report 332/2024, on data from Hemani Industries Ltd; 5-batch mass balances 990.6–995.9 g/kg | [1, p. 7 header, appraisal] |
| Molar mass | 416.298 g/mol | *calculated* from the formula and the IUPAC 2021 abridged atomic weights |

**What the impurity clauses mean for a flowsheet.** Hexane is the reaction and extraction solvent of both plant
filings [2, 3], so the 6 g/kg clause is a **stripping specification**: the last 6 kg of hexane per tonne of
product has to come out of a viscous liquid. Permethrin is the ester of the same acid with 3-phenoxybenzyl
**alcohol** instead of the cyanohydrin, and m-phenoxyphenylacetonitrile is the cyanohydrin without its hydroxyl;
reading the clauses as limits on a cyanide-side side reaction is therefore plausible but **ASSUMED** — no source
read here states where either impurity comes from. What the WHO appraisal does state is that hexane was
considered relevant at **3 g/kg or above** and permethrin above 1 g/kg with 10 g/kg acceptable, the published
limits being set at 6 g/kg in both cases [1].

**Functional unit for a future model: 1 t of technical cypermethrin at the plant gate**, at the declared
minimum of 930 g/kg active with the cis fraction inside the 40–60% band [1], i.e. **930 kg of contained
cypermethrin per tonne of saleable material**. Both plant balances read here are already drawn per tonne of
product [2, 3], so their input and output masses can be used directly — but **neither filing states the assay
of that tonne**, nor that it is sold against this specification, so the reaction extent behind them is not
fixed by the sources. Wherever this brief needs the
extent it therefore reports both the functional unit (930 kg contained) and a hypothetical pure-active tonne
(1,000 kg contained), labels which is which, and leaves the plants' real assay **OPEN**. The patent case is on
a contained-active basis throughout and says so.

## Proposed boundary

| Inside | Purchased at the fence | Outside |
| --- | --- | --- |
| Cyanohydrin formation and esterification in one pot; phase separation; detoxification of the cyanide-bearing aqueous layer; alkali and water washes (sodium bicarbonate at [2], soda ash at [3]); hexane stripping under vacuum; hexane recovery and recycle; drumming | 3-phenoxybenzaldehyde (MPBAD); DV acid chloride (CMAC); sodium cyanide; n-hexane make-up; phase-transfer catalyst; hydrogen peroxide or sodium hypochlorite; sodium bicarbonate or soda ash; process water | Manufacture of the DV acid and its chloride; manufacture of 3-phenoxybenzaldehyde; manufacture of sodium cyanide, hexane and the oxidant; isomer enrichment to alpha-cypermethrin; **formulation and packing of the finished insecticide**; effluent treatment (ETP, stripper, MEE) and residue incineration; utility generation |

Both filings read here buy the two organic feeds rather than make them: the acid chloride and the aldehyde
appear in the raw-material tables, not in the product tables [2, Annexure-4; 3, §1.3]. The reference boundary is
drawn the same way, so the reaction section can be modelled on sourced numbers without inventing an acid
chloride plant.

```text
  3-phenoxybenzaldehyde     sodium cyanide (aq)      DV acid chloride (CMAC)
   (purchased)                 (purchased)              (purchased)
        |                           |                        |
        +---------> one-pot reactor, n-hexane + phase-transfer catalyst <---+
                    (20-25 C feed, 3-4 h on a cis-enriched charge [3];
                     reference-reactor conditions OPEN)
                                    |
                     +--------------+---------------+
                     |                              |
              organic layer                  aqueous layer
                     |                              |
         bicarbonate / water washes     cyanide detoxification
                     |                   (H2O2 [2] or NaOCl [3])
            vacuum hexane strip                     |
                     |                      aqueous waste
     +---------------+--------------+       952 kg/t high-TDS
     |               |              |       3,050 kg/t to ETP  [2]
 technical     recovered hexane   residue
 cypermethrin  1,566 kg/t          46 kg/t [2];
 1,000 kg      recycled [2]        composition OPEN
 drummed [2];  + 158 kg/t          (not assigned to
 assay of that   distillation       any component here)
 tonne OPEN;     loss [2]
 >= 930 g/kg
 to be
 saleable [1]
```

The three stripper outputs are drawn as the filing lists them. The **46 kg/t residue is shown as its own
output, not as hexane**: [2] gives it no composition, and assigning it to the solvent would be our inference,
not the filing's statement. The fresh hexane the loop needs is nevertheless **204 kg/t** — the filing's own
1,770 kg charge less its 1,566 kg recovery — of which only the 158 kg/t distillation loss drawn here has a
stated destination (see the [hexane note](#consumption-waste-and-energy-per-tonne)).

## The reaction and its variants

**Reference reaction (one pot, two bond-forming steps).** The aldehyde and cyanide form the cyanohydrin, whose
alkoxide is acylated in the same vessel; the chloride leaves as sodium chloride in the aqueous phase [2, PDF
p. 35; 3, PDF p. 165]:

```text
  C13H10O2 + NaCN + C8H9Cl3O  ->  C22H19Cl2NO3 + NaCl
  MPBAD      NaCN   CMAC          cypermethrin
  198.221   49.008  227.509        416.298     58.44   (g/mol, calculated)
```

Every element closes on this equation as written. **The route puts no hydrogen chloride
in the plant**: the chlorine that leaves the acid chloride leaves as sodium chloride dissolved in water, which
is why the Dhanuka balance shows no acid stream and no vent [2, PDF p. 36] while the permethrin unit on the
same site scrubs evolved HCl into 390 kg/t of dilute acid [2, PDF p. 38].

| Variant | What the open record shows | Decision |
| --- | --- | --- |
| **A. One pot, aldehyde + cyanide salt + acid chloride in a hydrocarbon with a surfactant or phase-transfer catalyst** | Both plants [2, 3]. Laboratory: 10 mmol aldehyde, 12 mmol NaCN, 20 mL n-heptane, water, optional catalyst; without catalyst the ester yield runs 49% at 3 h, 94% at 21 h and 99% at 44 h, and with 2 mol% of a non-ionic surfactant 62% at 1 h, 80% at 2 h and 99% at 18 h [6, 7:2–31] | **Reference case.** The only variant with plant balances. |
| B. One pot in a water-miscible aprotic solvent with aqueous cyanide | NaCN 2.40 g (0.049 mol) in 50 mL of 1:1 water/THF at 15 °C; the aldehyde (7.00 g, 0.035 mol) and acid chloride (10.00 g, 0.042 mol) added together over 30 min; 2 h at 15 °C; three 40 mL dichloromethane extracts, a 2 N NaOH wash and four water washes to pH about 6; **13.9 g, 95.5% yield** [4, 3:52–66]. Envelope: cyanide:aldehyde 1.2–1.6, solvent:water 0.25–6, acyl halide:aldehyde 0.9–1.3, −20 to 60 °C [4, 3:1–19]. Solvent/water composition moves the yield from 7% to 98% [4, Table 1, 4:42–54] | Kept as the **solvent variant**: it is the cleanest small-scale yield in the record, but THF and dichloromethane are not what either plant uses. |
| C. Two steps through the isolated cyanohydrin, no acid acceptor | Acid chloride solution refluxed in heptanes, cyanohydrin fed in, HCl expelled; 1.5 mol and 3.5 mol examples with weights and assays [5, 4:11–37; Table I, printed cols 5–6] | **The patent balance below.** Reaches kilogram scale, but needs a cyanohydrin plant and a vent for 87.6 kg/t of HCl (*calculated*). |
| D. Esterification of 3-phenoxybenzyl **alcohol** (permethrin) | Same acid chloride, no cyanide; closed plant balance at 6,485 kg/MT, with evolved HCl scrubbed to 390 kg/t of dilute acid [2, PDF p. 38] | **Adjacent product**, see the [candidate table](#which-active-ingredient-out-of-the-class). |
| E. Epimerisation to alpha-cypermethrin | High-cis cypermethrin plus triethylamine at 28 °C, filtration, acidification with dilute sulfuric acid in hexane, recrystallisation at 10 °C [3, PDF p. 166] | Variant, not modelled here. |
| F. The route to the DV acid and its chloride | Ring-closure chemistry with charges and yields is published [15, cols 5–8], and one plant lists thionyl chloride for an acid chloride step [3, §1.3] | **Outside the boundary**; recorded so a later brief can pick it up. |

## Reported operation

**Two plant conditions are sourced; the rest are OPEN.** Neither filing gives conditions in its
cypermethrin description [2, PDF p. 35; 3, PDF p. 165], but the second one does give them for the **same
condensation** — acid chloride, 3-phenoxybenzaldehyde and sodium cyanide solution in hexane with the catalyst,
charged cold — where it describes Step 1 of the alpha-cypermethrin line: **feeding at 20–25 °C** and the
**reaction carried out in 3 to 4 h** [3, PDF p. 166, Step 1]. That run is charged with the **cis-enriched**
acid chloride, so it is the condition of the isomer variant rather than of the reference reactor, and it is
read here as an indication of the window the reference route is operated in, not as a measurement of it.
**Pressure, hold profile, cooling duty and the reference reactor's own temperature and time remain OPEN.**
The rest of this table is laboratory operation with its printed locators.

| Quantity | Observation | Locator |
| --- | --- | --- |
| Charge ratios (envelope) | cyanide:aldehyde 1.2–1.6, preferably 1.5–1.6; acyl halide:aldehyde 0.9–1.3, preferably 1.1–1.2; aprotic solvent:water 0.25–6 by volume, preferably 0.5–5, most preferably about 2.0 | [4, 3:1–13] |
| Temperature (envelope) | −20 to 60 °C, preferably about 40–50 °C | [4, 3:15–17] |
| Reference small-scale run | 15 °C, 30 min addition, 2 h hold, 95.5% isolated | [4, 3:52–66] |
| Solvent effect | Water alone 7% (0 °C) and 12% (30 °C); 1:1 water/THF 98% at 0 °C and 92% at 30 °C; 5:1 THF/water 92%; near-dry THF 3–5% | [4, Table 1, 4:42–54] |
| Hydrocarbon one-pot run | 10 mmol aldehyde, 12 mmol NaCN, 20 mL n-heptane, with the water, the catalyst and the acid chloride stated only in the table; the cyanide dissolved completely [6, 7:7–17]. The table gives **1.0 mL of water and 10.0–10.2 mmol of acid chloride** for the two runs [6, Table I, 7:18–31] | [6, 7:7–17; Table I, 7:18–31] |
| Catalyst effect | No catalyst: 49% / 94% / 99% at 3 / 21 / 44 h. With 2 mol% non-ionic surfactant: 62% / 80% / 99% at 1 / 2 / 18 h | [6, Table I, 7:18–31] |
| Two-step reflux run (1.5 mol) | 733.2 g of a 46.7% acid chloride solution (1.505 mol) + 175 mL mixed heptanes under nitrogen, heated to reflux; 354.1 g (1.462 mol) of 93% cyanohydrin added over 104 min; 1 h further reflux; quench with 375 mL of 10% sodium carbonate, 30 min; 375 mL water wash; solvent stripped under reduced pressure | [5, 4:11–27] |
| Its result | Residue 631.1 g, 92.4% cypermethrin by LC, cis/trans 53.2/46.8, **yield 95.8%** on the cyanohydrin | [5, 4:27–37] |
| Largest open example | 3.534 mol acid chloride, 3.506 mol cyanohydrin, heptanes 820 mL, **1,494.4 g** residue at 92.8%, **95.0%** yield, cis/trans 52.1/47.9. Its **temperature (a 95–97 °C entry) and its addition and hold times are OPEN** here: see the note below | [5, Table I, printed cols 5–6, run 11] |
| Plant feeding temperature and reaction time (cis-enriched charge) | Acid chloride, aldehyde and hexane chilled and fed to a chilled cyanide/water/hexane/catalyst charge; **feeding temperature 20–25 °C**, **reaction carried out in 3 to 4 h**; layers separated, cyanide layer to hypochlorite detoxification, organic washed four times with water, hexane recovered | [3, PDF p. 166, Step 1 of the alpha-cypermethrin description] |
| Reaction end point | Completion is followed by the cessation of hydrogen chloride evolution; solvent chosen to reflux at about 75 to 115 °C | [5, 3:22–31] |
| Work-up at plant scale | Layers separated; organic washed with **sodium bicarbonate** solution and water to remove acidity; hexane distilled under vacuum; product drummed | [2, PDF p. 35] |
| Cyanide destruction | Aqueous layer treated with hydrogen peroxide to decompose cyanide traces [2, PDF p. 35]; the second plant uses 8–10% sodium hypochlorite and states a target below 0.2 ppm [3, PDF p. 165] | [2], [3] |

**Why run 11's conditions are marked OPEN.** The 3.5 mol run is reported only in the patent's **TABLE I**,
which is set across the printed columns 5 and 6 of the grant and — unlike the running text —
**carries no printed line numbers** (the phrase "Table of Experiments" appears in the grant only as the heading
of the footnote block under it), so no column:line locator exists for any entry in it. This brief's rule is
that a temperature or a time without a printed locator is **OPEN** rather than quoted, so the **95–97 °C** entry
and the **139 min / 44 min** addition and hold times of that run are **not used** anywhere in this brief, and no
design may be built on them. Masses, assays and yields from the same table are kept, cited to the table and its
printed columns, because they are checkable against the worked Example 2 and against each other. The
temperature statements this brief does rely on carry locators: reflux in a solvent boiling **about 75 to
115 °C**, with the reaction followed by cessation of HCl evolution [5, 3:22–31], and the explicit statement
that temperature is the only variable that appears at all critical [5, 3:18–24].

## Material balance per tonne of technical cypermethrin

### The plant case

From the filed material balance of [2] (PDF p. 36), headed "Input Kg/MT / Output kg/MT". The figures are the
filing's; the checks under the table are ours.

| Input | kg/t | Output | kg/t |
| --- | ---: | --- | ---: |
| DV acid chloride (CMAC) | 590 | Technical cypermethrin | 1,000 |
| 3-Phenoxybenzaldehyde (MPBAD) | 504 | Aqueous waste, high TDS | 952 |
| Sodium cyanide | 140 | Aqueous waste to ETP | 3,050 |
| Phase-transfer catalyst | 6 | Recovered hexane | 1,566 |
| Water | 3,700 | Hexane distillation loss | 158 |
| n-Hexane | 1,770 | Residue | 46 |
| Hydrogen peroxide, 50% | 42 | | |
| Sodium bicarbonate | 20 | | |
| **Total** | **6,772** | **Total** | **6,772** |

**The assay behind the filing's "1,000 kg" is OPEN, so every check below is run twice.** The output line of
[2] reads "Technical cypermethrin 1,000 kg/MT" and the filing states no assay for that tonne [2, PDF p. 36];
neither does [3]. Technical material sold to [1] contains **not less than 930 g/kg** of cypermethrin, and the
specification's own basis records 5-batch mass balances of 990.6–995.9 g/kg for *another* manufacturer's
material [1] — which bounds that manufacturer, not this plant. The two readings are therefore kept apart:

- **Case P (hypothetical, pure active).** The tonne is 1,000 kg of contained cypermethrin. This is an upper
  bound on the reaction extent, not a reading of either filing.
- **Case T (the functional unit of this brief).** The tonne is technical material at the declared minimum,
  **930 kg of contained cypermethrin** [1, clause 2.2]. This is a lower bound **only for material that meets
  that specification** — and neither [2] nor [3] states that its tonne is sold to, or tested against, WHO
  Specification 332/TC, so compliance is **not established here**. Material assaying below 930 g/kg would sit
  below this column.

**The plant's actual assay is OPEN**, and so is whether either tonne meets the WHO minimum. *Conditional on
the product meeting that specification*, the true extent lies between the two columns, and so does every figure
derived from it; without that condition the two columns are a chosen reading span rather than a bracket, and
the **reaction extent itself stays OPEN**. Nothing below should be quoted without its case.

| Per tonne of product (*calculated*) | Case P — 1,000 kg contained | Case T — 930 kg contained |
| --- | ---: | ---: |
| Reaction extent | 2.4021 kmol | **2.2340 kmol** |
| Aldehyde consumed | 476.2 kg | 442.8 kg |
| Sodium cyanide consumed | 117.7 kg | 109.5 kg |
| Acid chloride consumed | 546.5 kg | 508.3 kg |
| Sodium chloride formed | 140.4 kg | 130.5 kg |
| Excess acid chloride (590 kg charged) | 0.1912 kmol, 43.5 kg | 0.3593 kmol, 81.7 kg |
| Excess aldehyde (504 kg charged) | 0.1405 kmol, 27.9 kg | 0.3086 kmol, 61.2 kg |
| Excess sodium cyanide (140 kg charged) | 0.4546 kmol, 22.3 kg | **0.6227 kmol**, 30.5 kg |
| Charge less product and salt | **93.6 kg** | **173.5 kg** |

**Check 1 — what the residual arithmetic does and does not show.** Subtracting product and sodium chloride from
the 1,234 kg of reactants charged, and summing the three reagent excesses computed from the same charges, give
the same number in either case (to within 0.05 kg/t of rounding here). That agreement is **not** independent corroboration of the filing:
for a single reaction with one extent the two expressions are the same equation rearranged — charge minus
product minus salt *is identically* the sum of the excesses — so they agree for any extent whatever, and the
agreement only confirms our own arithmetic and the molar masses. The filing is not validated by it.

What *is* a check is the molar bill against the patent envelope, and the useful ratios are those **per mol of
aldehyde**, because they are set by the charges alone and so do not move with the product assay: **1.020 eq of
acid chloride and 1.124 eq of cyanide per mol of aldehyde** (*calculated*). On that basis the acyl halide ratio
sits inside the 0.9–1.3 window of [4, 3:10–13] but **the cyanide ratio, 1.12, is below that patent's 1.2–1.6
window** [4, 3:1–4]: the plant runs leaner on cyanide than the patent prescribes, which is consistent with it
destroying the excess afterwards rather than carrying it. Ratios per mol of *product*, by contrast, depend
entirely on which case is read — 1.080 / 1.058 / 1.189 eq of acid chloride, aldehyde and cyanide in Case P
against 1.161 / 1.138 / 1.279 in Case T (*calculated*) — and are not comparable with a patent envelope that is
written on the limiting reactant.

**Check 2 — the peroxide charge brackets the two cases rather than confirming either.** 42 kg of 50% hydrogen
peroxide is 21 kg of H2O2, or **0.6174 kmol**. Oxidation of cyanide to cyanate, CN⁻ + H2O2 → OCN⁻ + H2O,
consumes one mol per mol. In **Case P** the nominal excess cyanide is 0.4546 kmol, needing 15.5 kg, so the
charge would carry about **36% margin**; in **Case T** the excess is 0.6227 kmol, needing **21.2 kg**, i.e.
about **1% more H2O2 than is charged** — a nominal shortfall rather than a margin. The charge equals the
nominal excess exactly at an assay of **932 g/kg**, so on this arithmetic the nominal margin is **negative
below about 932 g/kg, zero there, and positive above it**, reaching about 36% at 1,000 g/kg (*calculated*).
The 930 g/kg functional unit sits 2 g/kg under that break-even, which is well inside the spread of a real
plant's assay, so what the figures support is a **sign that flips across the plausible assay range, not a
determination either way**: **the plant's assay and therefore its real peroxide margin are OPEN**, and no
margin — positive or negative — may be claimed from these figures. The break-even is in any case arithmetic
on a nominal excess and **not a determination of the assay**: [2] states no
target residual cyanide, no cyanide concentration in the liquor and no peroxide dosing basis, the same peroxide
may serve other oxidisable matter, and a plant more plausibly doses against a measured liquor than against a
nominal excess. The assay stays **OPEN**. The second plant uses 8–10% sodium hypochlorite instead and states a
target below 0.2 ppm [3, PDF p. 165].

**Check 3 — chlorine closes on either reading.** The acid chloride brings 275.8 kg of chlorine per tonne. In
Case P, 170.3 kg leaves in the product, 85.2 kg in the sodium chloride and 20.3 kg in the unreacted acid
chloride; in Case T, 158.4 kg, 79.2 kg and 38.2 kg. Both sum to 275.8 kg (*calculated*). This closes by
construction for any extent — the element balance of the written equation — and is a check on the molar masses
used here, not on the filing.

**What the balance does not resolve.** The excess reagents — **93.6 kg/t in Case P, 173.5 kg/t in Case T** —
are assigned to "unreacted" only because mass and stoichiometry permit it; **no source read here reports a
by-product analysis, a mother-liquor composition or an organic load for either aqueous stream**, so the split
between unreacted feed, hydrolysed acid (permethric acid), the des-cyano ester and tars is **OPEN**, as is how
much of the residual is diluent in the sold tonne rather than unreacted feed at all. The 46 kg/t "residue" is
the only organic waste line in the filing and its composition is not stated.

**Second plant, same product, independent numbers** [3, PDF pp. 165–166], per 1,000 kg of cypermethrin:
3-phenoxybenzaldehyde 500, acid chloride 585, sodium cyanide 135, n-hexane 3,000, catalyst 10, water for
reaction 500, 4% soda ash solution 500, 2% acetic acid solution 500, 10% sodium hypochlorite solution 850 —
against outputs of 1,000 product, 2,900 recovered hexane, 100 solvent loss and 2,580 detoxified aqueous layer to
ETP, totalling **6,580 kg in and out**. Its assay is unstated too, so the same two cases apply: the charge
exceeds product plus salt by **79.6 kg/t** in Case P and **159.4 kg/t** in Case T (*calculated*). On the
assay-independent aldehyde basis the recipe is **1.019 eq of acid chloride and 1.092 eq of cyanide per mol of
aldehyde** (*calculated*), within 0.1% and 3% of the first plant's 1.020 and 1.124 — and its cyanide ratio is
likewise below the 1.2–1.6 window of [4, 3:1–4]. Two filings, two sites, one recipe.

### The patent case: US 5,028,731 Example 2

Basis: 1 t of **contained** cypermethrin, scaled from the example's own masses (631.1 g of residue at 92.4%
= 583.14 g contained, factor 1,714.9) [5, 4:11–37]. The yield the patent states, 95.8% on the cyanohydrin,
reproduces exactly from those masses (*calculated*), so the example is internally consistent. **This basis is
not the functional unit**: a tonne here is 1,000 kg of contained active, whereas the functional unit is a tonne
of technical material carrying 930 kg of it, so to put these figures on the functional unit every row must be
multiplied by 0.930. Note also that the example's own residue assays **92.4%**, i.e. 924 g/kg, just **below the
930 g/kg declared minimum** of [1, clause 2.2]; what further work-up would close that gap is not stated in [5]
and is **OPEN**.

| Input | kg/t | Output | kg/t |
| --- | ---: | --- | ---: |
| DV acid chloride, contained (1.505 mol → 2.581 kmol/t) | 587.2 | Cypermethrin, contained | 1,000.0 |
| Cyanohydrin, contained (1.462 mol → 2.507 kmol/t) | 564.7 | Hydrogen chloride evolved | 87.6 |
| | | Unreacted acid chloride (0.179 kmol/t) | 40.7 |
| | | Unreacted cyanohydrin (0.105 kmol/t) | 23.7 |
| **Total** | **1,151.9** | **Total** | **1,152.0** |

**Residual: 0.1 kg/t**, which is rounding, not a measurement: as in the plant case, the gap between charge and
product has been *assigned* to the two reagent excesses because the example reports no by-product. What the
example does give independently is the **mass of the isolated residue, 1,082.3 kg/t**. Predicted non-volatile
matter is 1,000.0 kg of product plus 64.4 kg of unreacted organics plus the 42.5 kg/t of non-cyanohydrin matter
that enters with the 93%-pure charge, i.e. **1,106.9 kg/t** — **24.6 kg/t (2.2%) more than was weighed**
(*calculated*). That gap is the real residual of this balance and it is unexplained: it could be
cyanohydrin-charge impurity leaving with the solvent, loss in the two aqueous washes, or assay error.

Other per-tonne figures from the same example (*calculated*): acid chloride **solution** as charged 1,257.3 kg
(the balance of that stream, 670.2 kg/t, is the solvent it is supplied in); cyanohydrin as charged 607.2 kg;
mixed heptanes 300.1 L; 10% sodium carbonate quench 643.1 L, i.e. about 64.3 kg of Na2CO3 if the solution is
10 wt% (**ASSUMED**); water wash 643.1 L. **The quench cannot be the main sink for the acid**: neutralising
87.6 kg of HCl needs 127.3 kg of Na2CO3 (*calculated*), twice what the quench carries, which is consistent with
the patent's own statement that the reaction is followed by HCl evolution at reflux [5, 3:22–31]. A plant on
this variant therefore needs a scrubbed vent for the order of **87.6 kg of HCl per tonne**; the one-pot
reference route has none.

## Consumption, waste and energy per tonne

| Item | Reference plant [2] | Second plant [3] | Note |
| --- | ---: | ---: | --- |
| n-Hexane circulating | 1,770 kg | 3,000 kg | Solvent inventory, not consumption |
| n-Hexane recovered | 1,566 kg (88.5%) | 2,900 kg (96.7%) | Recovery fraction *calculated* from the balances; [3, PDF p. 130] states 96.7% directly |
| **n-Hexane make-up** = charge less recycle | **204 kg** (1,770 − 1,566) | **100 kg** (3,000 − 2,900) | *calculated* from each filing's own two hexane lines [2, PDF p. 36; 3, PDF p. 165]. **This is the consumption figure**: the fresh solvent a tonne needs on the recycle basis the filing itself states |
| — of which the filing names a destination | **158 kg** ("hexane distillation loss") | **100 kg** ("solvent loss"), i.e. all of it | Read off the output columns. The only hexane loss either filing names. At [3] the named loss equals the make-up exactly, so that balance closes on the solvent; at [2] it does not |
| — of which the destination is unexplained | **46 kg** | **none** | The gap between a 204 kg/t make-up and the 158 kg/t the filing names. It happens to equal the 46 kg/t "residue" line to the kilogram, but [2] gives that line no composition, so where this hexane goes is **OPEN** — see the note below |
| Phase-transfer catalyst | 6 kg | 10 kg (benzyltriethylammonium chloride, CAS 56-37-1) | No recovery is claimed in either |
| Sodium cyanide | 140 kg | 135 kg | **1.12 / 1.09 eq per mol of aldehyde** (*calculated*), the ratio that does not depend on the product assay. Per mol of *product* it is 1.19 / 1.15 only if the tonne is pure active, and 1.28 / 1.23 at the 930 g/kg functional unit |
| Oxidant for cyanide | 42 kg of 50% H2O2 | 850 kg of 10% NaOCl | Different oxidants, same duty |
| Alkali wash | 20 kg sodium bicarbonate | 500 kg of 4% soda ash | |
| Acid wash | — | 500 kg of 2% acetic acid | Only the second plant washes with acid |
| Process water | 3,700 kg | 500 kg + the wash solutions | |
| Aqueous effluent | **952 kg high-TDS + 3,050 kg to ETP** | **2,580 kg to ETP** | [2] routes high-TDS liquor through a stripper and a four-stage MEE with ATFD, the salt to a common TSDF, and the low-TDS stream through an on-site ETP to a GIDC drain [2, PDF pp. 19–21] — a site scheme, not a cypermethrin unit |
| Organic residue | 46 kg | — | **Composition OPEN**: [2] names the line and gives no analysis. Disposal route for site process residue is TSDF or common incineration [2, Annexure-6] |
| Vent / process gas | **none assigned** | not stated | The one-pot route evolves no HCl; the site's scrubbers are shared and plant-wise, not product-wise [2, PDF pp. 24–25] |
| Steam, power, cooling | **OPEN** | **OPEN** | No per-tonne energy figure for cypermethrin was found in any open source. [2, PDF p. 24] lists only site boilers of 5, 15, 20 and 30 TPH serving about a dozen products |

**The hexane make-up at the reference plant is 204 kg/t, of which the filing explains 158 kg/t.** The filing
charges **1,770 kg** of hexane per tonne and returns **1,566 kg** of it as recovered solvent [2, PDF p. 36], so
on its own stated recycle basis the plant has to buy **204 kg/t of fresh hexane** (*calculated*). That
difference is a statement of the filing's own two numbers, not an inference about where the solvent ends up, and
it is the figure a model must use for purchase, VOC inventory and cost. The two parts of it are evidenced very
differently and must be carried separately:

- **158 kg/t is documented.** The output column names it as **"hexane distillation loss"** [2, PDF p. 36] — the
  one hexane loss either filing names, and the stripping duty behind the 6 g/kg specification clause [1,
  clause 3.2].
- **46 kg/t is unexplained.** Nothing in the filing's output column accounts for it. It equals the filing's
  46 kg/t **"residue"** line to the kilogram, and that coincidence is the obvious reading — but [2] gives the
  residue **no composition**, so **reading the residue as solvent would be our inference, not the filing's
  statement**, and this brief does not make it. The residue is the only organic waste line in a balance that
  also has to carry 93.6–173.5 kg/t of excess reagents (see [the plant case](#the-plant-case)), hydrolysed acid,
  the des-cyano ester and tars, so solvent is one candidate among several for that line and the filing favours
  none. Only the overall table closes, at 6,772 kg in and out; **no component closes on its own**, so the
  arithmetic neither forces nor forbids the identification. Where these 46 kg/t of hexane leave is **OPEN**.

Accordingly this brief carries **make-up 204 kg/t at the reference plant [2] against 100 kg/t at the second
[3]**, split at [2] into 158 kg/t of named distillation loss and 46 kg/t whose route out is unknown; and it
carries the 46 kg/t residue as its own waste line of **organic matter of unknown composition, OPEN**, not
allocated to the solvent or to any other component. The second filing needs no such split: its 3,000 kg charge
and 2,900 kg recovery give a 100 kg/t make-up that its stated "solvent loss" matches exactly. The two plants
therefore differ by a factor of two on make-up (204 against 100 kg/t), on inventories of 1,770 and 3,000 kg, and
neither document explains the difference.

The two aqueous streams of [2] are specific to the product and sum to **4.0 t of effluent per tonne of
cypermethrin**, which is the single largest output of the process. Their composition — organic load, COD,
residual cyanate, chloride — is **OPEN** in every source read here.

## Safety-relevant facts

Facts with sources. Nothing here is a mitigation decision, and no statement that a control is sufficient is
made or implied; that belongs in a `DESIGN.md` with a HAZOP behind it.

| Fact | Value | Source |
| --- | --- | --- |
| Sodium cyanide, exposure limits | NIOSH REL ceiling **5 mg/m3 (4.7 ppm) [10-minute]**; OSHA PEL TWA 5 mg/m3; both as CN and both applying to other cyanides except hydrogen cyanide | [8] |
| Sodium cyanide, IDLH | **25 mg/m3 (as CN)** | [8] |
| Sodium cyanide, reactivity | Incompatible with strong oxidizers including acids, acid salts, chlorates and nitrates; absorbs moisture from air forming a syrup; a noncombustible solid, but the page adds that contact with acids releases highly flammable hydrogen cyanide | [8] |
| Hydrogen cyanide, limits | NIOSH REL ST **4.7 ppm (5 mg/m3) [skin]**; OSHA PEL TWA 10 ppm (11 mg/m3) [skin]; IDLH **50 ppm** | [8] |
| Hydrogen cyanide, flammability | Flash point 0 °F (96%); LEL 5.6%, UEL 40.0%; vapour pressure 630 mmHg; can polymerize at 122–140 °F | [8] |
| Hydrogen cyanide, incompatibilities | Amines, oxidizers, **acids**, sodium hydroxide, calcium hydroxide, sodium carbonate, caustics, ammonia | [8] |
| n-Hexane, limits | NIOSH REL TWA **50 ppm (180 mg/m3)**; OSHA PEL TWA 500 ppm (1,800 mg/m3); IDLH 1,100 ppm [10% LEL] | [8] |
| n-Hexane, flammability | Flash point **−7 °F**; LEL 1.1%, UEL 7.5%; boiling point 156 °F; vapour pressure 124 mmHg | [8] |

Three of these bear directly on the flowsheet as it is drawn. First, the reaction deliberately brings aqueous
cyanide and an **acid chloride** into the same vessel, and cyanide salts are listed as incompatible with acids,
with hydrogen cyanide as the release product [8]; what the actual headspace concentration is in this chemistry
is **OPEN** in every source read here, and neither plant filing reports a cyanide vent or a scrubber for the
reactor: the process-gas table of [2] (PDF pp. 24–25) lists alkali scrubbers by plant, not by product, and
assigns none to this one. Second, the solvent is a Class IB flammable with a
flash point well below ambient [8] and circulates at 1.8–3.0 t per tonne of product [2, 3] through a vacuum
still. Third, the specification itself caps residual hexane in the sold product at 6 g/kg [1, clause 3.2],
which is a product-quality limit and must not be read as an exposure or emission limit.

Classification of the product itself was not taken from any source: no harmonised classification entry was read
for this brief, so **hazard classification of technical cypermethrin is OPEN** here and must be sourced before
any design statement is made about it.

## Regulatory position

- **United States.** Cypermethrin was first registered in 1984 by FMC Corporation, which also registered
  zeta-cypermethrin in 1992; technical registrants at the time of the review were FMC, Syngenta, United
  Phosphorus International and Valent BioSciences. Total US use is about **1.0 million lb a.i./a**, of which
  roughly 140,000 lb is agricultural (mainly cotton, 110,000 lb on about 13% of planted acres) and the majority
  non-agricultural (about 110,000 lb indoor and nearly 750,000 lb outdoor structural, perimeter and turf)
  [7, PDF pp. 10 and 14]. The Reregistration Eligibility Decision is dated **14 June 2006**, List B, Case
  No. 2130 [7, PDF pp. 2–3]. **The technical registrations are current**: EPA's product register, in its
  snapshot of 29 December 2026, carries nine uncancelled registrations containing 94.0% to 98.5% cypermethrin,
  held by Syngenta Crop Protection, FMC, Sumitomo Biorational / MGK, Control Solutions and UPL Delaware, the
  oldest (EPA Reg. 100-989, 95.0%) approved on **12 June 1984** and the newest (1021-2852) on 2 November 2021
  [22]. PPIS names the current holder of a registration, not its original one, so it does not by itself say who
  held the 1984 approval.
- **European Union.** The approval was renewed by Commission Implementing Regulation (EU) 2021/2049 of
  24 November 2021 (OJ L 420, 25.11.2021, p. 6), **as a candidate for substitution**, applying from
  **1 February 2022** and expiring **31 January 2029** [18, Art. 3 and Annex I]. Annex II deletes the old Part A
  entry 103 and inserts **Part E entry 14**, whose columns give: CAS 52315-07-8, CIPAC 332; **purity 920 g/kg**;
  **cis:trans 40/60 to 60/40**; and, as the only impurity of toxicological concern that the entry says must not be
  exceeded in the technical material, **hexane at 5 g/kg**. Authorisations are limited to professional users, and
  outdoor spray uses require drift reduction to ≤ 5.8 mg a.s./ha off-crop (and, for spring applications,
  ≤ 0.0038 µg a.s./L in water bodies) and are allowed only outside crop flowering with no flowering weeds
  present [18, Annex I, specific provisions]. The candidate-for-substitution designation is justified by the
  substance being a mixture of eight isomers with a significant proportion of non-active isomers [18,
  recital 13]. **Two limits therefore apply to the same impurity**: 5 g/kg of hexane under EU law [18] against
  6 g/kg in the WHO specification [1, clause 3.2], and 920 against 930 g/kg of active. A design that targets
  the WHO clause does not automatically meet the EU one.
- **Not to be confused with zeta-cypermethrin.** That separate entry (row 281) had its approval expire on
  **1 December 2020** after the applicant withdrew support for renewal, as did imidacloprid's (row 216)
  [14, recital and Annex (1) and (4)]. Nothing about cypermethrin follows from either.
- **FAO/WHO.** The current specification for the technical material is WHO 332/TC of **December 2024**, based on
  evaluation report 332/2024 [1]. FAO and WHO hold the manufacturing process and the 5-batch impurity limits as
  confidential, so no route detail can be taken from the specification [1, appraisal table]. The permethrin [10]
  and imidacloprid [12] specifications say the same of their own manufacturers.

## Library links and overlap

Nothing in the library makes a pyrethroid or any crop-protection active, but several existing entries would
sit directly against this one:

| Library process | Relation |
| --- | --- |
| `sodium-cyanide-1` (Andrussow HCN to NaCN) | **Supplies the cyanide feed**: 135–140 kg per tonne of cypermethrin [2, 3]. The registry already carries `sodium-cyanide`. |
| `cyanide-detoxification-1` | Its design brief proposes peroxide oxidation of a segregated cyanide-bearing wastewater — exactly the duty the reference plant performs with 42 kg of 50% H2O2 per tonne [2, PDF p. 35]. The closest existing match to a stream of this process. |
| `hydrogen-peroxide-1` and `sodium-hypochlorite-1` | The two oxidants the two plants use for that duty [2, 3]. |
| `soda-ash-1` / `sodium-bicarbonate-1` | The alkali of the acid wash, 20 kg/t as bicarbonate [2] or 500 kg/t of 4% soda ash [3]. |
| `thionyl-chloride-1` | Would serve the **outside** step that makes the acid chloride from the DV acid; one filing lists thionyl chloride for that duty on a neighbouring product line [3, §1.3]. |
| `waste-incineration-1`, `wwtp-*` / `utility-wwtp` | The site routes process residue to incineration and the low-TDS stream to an effluent plant [2, Annexure-6 and PDF pp. 19–21]. Both are outside this boundary but are the natural receivers. |

Not in the library and needed as purchased feeds: **3-phenoxybenzaldehyde**, the **DV acid and its chloride**,
and **n-hexane** (the registry has `n-hexane` as a chemical; no process makes it, and `linear-paraffins-1`
covers C10–C13, not C6). Each is a candidate for a later issue; the DV acid route has published examples with
charges and yields [15] if one is wanted.

## Before building the process

1. **Design to the tighter hexane limit.** EU law caps hexane in the technical material at **5 g/kg** [18] and
   the WHO specification at 6 g/kg [1]; the active content floors are 920 and 930 g/kg respectively. A stripping
   duty has to be set against the stricter pair, and no source read here reports the residual solvent actually
   achieved.
2. **Pin down the assay of the plant tonne.** Both filings balance on "1,000 kg" of technical cypermethrin
   without stating its active content [2, 3], and the reaction extent moves by 7% between a pure-active tonne
   and the 930 g/kg functional unit — taking every reagent excess, the peroxide duty and the cyanate load with
   it. Until a batch assay is sourced, a model must carry the assay as an explicit parameter and report results
   as a range, not pick one end of it.
3. **Fix the reaction conditions.** The only plant conditions in the open record are the **20–25 °C feed and
   3–4 h reaction** that [3, PDF p. 166, Step 1] prints for the cis-enriched charge of its alpha-cypermethrin
   line; neither filing gives a temperature, time, pressure or hold for the cypermethrin reactor itself. A
   design that carries those two numbers across to the reference route is making an inference and must say so,
   and the laboratory envelope of [4, 3:15–17] (−20 to 60 °C, preferably 40–50) with the 2 h hold of
   [4, 3:52–66] is small-scale data used at plant scale. The
   temperatures and times printed in TABLE I of [5] are **OPEN** here for want of a printed
   locator and may not be used; the usable condition from that patent is the 75–115 °C reflux window with the
   HCl end point [5, 3:22–31], and it belongs to variant C, not to the reference route.
4. **Find out where the unexplained 46 kg/t of hexane goes.** Make-up on each filing's own recycle basis is
   **204 kg/t** at [2] (1,770 charged less 1,566 recovered) against **100 kg/t** at [3] (3,000 less 2,900), a
   factor of two that neither document explains and that a model must not average away. At [2] only **158 kg/t**
   of that make-up has a named destination, the distillation loss; the other **46 kg/t** has none, and it must
   **not** be quietly closed by reading the 46 kg/t "residue" line as solvent, because the filing gives the
   residue no composition ([the hexane note](#consumption-waste-and-energy-per-tonne)). Because make-up sets the
   purchase, the VOC loss, the still duty and part of the cost, a model carries **204 kg/t** with that 158/46
   split explicit — 158 kg/t as a vented or condensed solvent loss, 46 kg/t with its route out **OPEN** — rather
   than either 158 kg/t, which under-buys the solvent, or a single closed 204 kg/t that implies an evidenced
   destination for all of it.
5. **Get an effluent analysis.** 4.0 t of aqueous waste per tonne of product [2] with no composition is the
   biggest gap: without it neither the detoxification step nor the evaporator can be sized, and no LCI row for
   water emissions can be written honestly.
6. **Source the energy.** There is no steam, power or cooling figure for any cypermethrin unit in the open
   record. A Tier 1 inventory would have to mark every energy row **ASSUMED**.
7. **Keep the cyanide question open until it is answered with evidence.** Whether the acid-chloride feed can
   liberate hydrogen cyanide from the aqueous phase, and what the reactor headspace actually contains, is
   unsourced here. That is a HAZOP question with its own evidence, and nothing in this brief should be read as
   settling it.
8. **Do not start a process folder on the strength of this brief alone.** It reserves no ID and claims no
   maturity; a person has to accept the product choice first.

## Open questions

- **Has any act after Regulation (EU) 2021/2049 changed the EU entry?** Not established here: only the 2021 act
  itself was read [18], not the consolidated version of Regulation (EU) No 540/2011, so a later amendment to
  Part E entry 14 would not have been seen (**OPEN**). The 31 January 2029 expiry is also inside the plausible
  life of a design, and a renewal decision is a person's risk to weigh.
- **What are the plant reaction conditions for the reference route?** **Partly OPEN.** [3, PDF p. 166,
  Step 1] gives 20–25 °C feeding and a 3–4 h reaction for the same condensation on a **cis-enriched** charge,
  and nothing else: no filing states a temperature, a time, a pressure or a hold for the cypermethrin reactor
  itself [2, 3].
- **What is in the two aqueous streams and in the 46 kg/t residue?** **OPEN.** No analysis was found, so the
  excess reagents — 93.6 kg/t if the tonne is pure active, 173.5 kg/t at the 930 g/kg functional unit — cannot
  be split between unreacted feed, hydrolysed acid, the des-cyano ester and tars.
- **What is the active content of the tonne each filing outputs?** **OPEN.** Neither [2] nor [3] states an
  assay, and the 5-batch mass balances in the WHO specification basis are another manufacturer's material [1].
  Neither filing establishes that its tonne meets the 930 g/kg WHO minimum either, so the 930–1,000 g/kg span
  used here brackets the assay only **conditional on compliance with that specification**; absent an assay or
  evidence of compliance, the reaction extent, every reagent excess and the peroxide margin remain **OPEN**
  rather than a bracketed range ([material balance](#material-balance-per-tonne-of-technical-cypermethrin)).
- **Where do the unexplained 46 kg/t of hexane leave the reference plant?** **OPEN.** Make-up there is
  **204 kg/t** on the filing's own charge and recovery, and only 158 kg/t of it is named as distillation loss
  [2, PDF p. 36]; the balance equals the uncharacterised residue line exactly, which is suggestive and nothing
  more ([the hexane note](#consumption-waste-and-energy-per-tonne)).
- **Why do the two filings disagree on hexane inventory, recovery and make-up — 1,770 against 3,000 kg
  circulating and 204 against 100 kg/t of make-up — and on whether an acetic acid wash is needed?** **OPEN.**
- **Does the reference route meet the hexane clauses (5 g/kg in the EU [18], 6 g/kg at WHO [1]), and at what
  stripping duty?** **OPEN**: no source read here reports residual solvent in a stripped technical material.
- **What cis:trans ratio does the reference route deliver?** The patent runs give 51–53% cis from a cis/trans
  acid chloride [5, Table I, printed cols 5–6], inside the 40–60% band of [1], but neither plant filing states the ratio of its
  product or of its purchased acid chloride (**OPEN**).
- **Is the selected route the one industry actually runs, and for what share of output?** **OPEN.** The scale
  evidence counts the product, not the process [19, 20, 21, 22, 1], and route-specific manufacture cannot be
  read off a national product series; the only route documents are two applications for proposed capacity
  [2, 3]. Settling it needs something the open record did not yield here — a granted consent, a plant
  description of a running unit, or a producer's own process statement
  ([the evidence](#evidence-of-manufacture-at-industrial-scale)).
- **Is the Dhanuka or the Heranba figure a built plant, a permitted one or only a proposal?** Both documents are
  applications to an environmental authority stating **proposed** capacity; no granted clearance, consent or
  permit was obtained for either site, so neither figure may be called permitted, and neither is measured
  output. Actual production at either site is **OPEN**. That is a question about *sites*: national production is
  settled by the Indian production returns [19, 20, 21], which attribute no tonne to a plant
  ([the evidence](#evidence-of-manufacture-at-industrial-scale)). **No production figure for cypermethrin
  outside India** was obtained from any open source read here: no EU, US or Chinese official series broken out
  to this one substance was found, so the world total and the split between India and the rest stay **OPEN**.
- **Is the production series technical material or formulated product?** **OPEN.** [19] labels neighbouring
  rows "TECHNICAL" and this one not, and states no assay; reading it as technical grade is **ASSUMED**. The
  trade series of the same report is explicitly technical **and** formulations together and so is not usable as
  an output figure at all.
- **Where would the two organic feeds come from?** The DV acid chloride and the aldehyde are imported or bought
  in both filings. Whether a library model should stop at the fence or reach back to [15] is a scope decision for
  a person.

## Source register

| Key | Source | What was taken | Access and reuse |
| --- | --- | --- | --- |
| [1] | WHO, *Specifications for public health pesticides: Cypermethrin*, **WHO Specification 332/TC (December 2024)**, WHO Prequalification Unit — Vector Control Product Assessment Team, [PDF](https://extranet.who.int/prequal/sites/default/files/doc_parts/WHOVC-SP_Cypermethrin_2024.pdf) | Description, declared minimum content 930 g/kg, cis-isomer band 40–60%, the four relevant-impurity limits and Note 1 (doc pp. 7–8); the 5-batch mass balance range and the relevance thresholds discussed in the appraisal; the appraisal's record that the five batches were manufactured during 2020 and 2021 by the named manufacturer, replacing an earlier 2011 set, and the recommendation to withdraw the 1995 old-procedure specifications (doc p. 10); the statement that the manufacturing process and impurity limits are confidential. The CAS registry number is taken from the supporting-information identity table on doc p. 14, because the identity table on doc p. 6 prints it with a transposed digit as "523150-07-8" | Published WHO specification, read as the PDF WHO publishes. Values restated in our own form with clause locators; no table or figure reproduced. |
| [2] | M/s **Dhanuka Agritech Limited**, Plot No. D-3/1/A, Dahej-III, Tal. Vagra, Dist. Bharuch — *Additional Documents for Proposed Project for manufacturing of Technical grade pesticide*, filed on the MoEFCC/Parivesh environmental clearance portal, [PDF](https://environmentclearance.nic.in/writereaddata/online/EC/17092021v0xrw130ms329971759ADD.pdf) | Annexure-1 product capacities (cypermethrin 300.00 TPM / 3,600.00 TPA; permethrin 100/1,200; alpha-cypermethrin 50/600), Annexure-4 raw-material quantities in TPM, Annexure-8 process description and the closed material balance in kg/MT for cypermethrin (PDF pp. 35–36) and permethrin (PDF p. 38), the site water and effluent scheme (PDF pp. 19–21), hazardous-waste routes (Annexure-6), the site boiler and stack table (PDF p. 24) and the process-gas scrubber table (PDF pp. 24–25) | Public filing on an Indian government portal, downloaded and read as text (the host serves an incomplete TLS chain). Facts and numbers used in our own form with page locators; no table, figure or passage reproduced. Capacity figures are the **proposed** capacities of the application; no granted clearance was read, so they are neither permitted capacity nor measured output. |
| [3] | M/s **Heranba Industries Limited (Unit VI)**, Plot T-108/T-109, GIDC Saykha, Tal. Vagra, Dist. Bharuch — *Pre-Feasibility Report, Proposed Project for Pesticide*, filed on the same portal, [PDF](https://environmentclearance.nic.in/writereaddata/online/tor/03_jun_2022_12175179014921353pfr.pdf) | §1.3 raw-material consumption in MT per MT of product for cypermethrin, alpha-cypermethrin and deltamethrin (PDF pp. 25–26); Annexure-3 process description, stoichiometry and the closed mass balance per 1,000 kg of cypermethrin (PDF pp. 165–166); the alpha-cypermethrin description (PDF p. 166), whose Step 1 states the feeding temperature of 20–25 °C and the 3–4 h reaction time for the condensation on a cis-enriched acid chloride and whose Step 2 describes the epimerisation; the product-wise solvent consumption and recovery table (PDF p. 130) | As above. Note the document's own inconsistency: the solvent-recovery table is on a 1,000 MT/month basis while §1.3 computes on 500 MT/month, so only the ratios and the recovery percentages are used here. |
| [4] | [US 4,299,776 A](https://patents.google.com/patent/US4299776A/en), "Preparation of esters", **FMC Corporation**, inventor C. E. Hatch III, appl. 162,479 filed 1980-06-24, granted 1981-11-10 | Process envelope (3:1–19), Example 1A(2) charges, conditions, washes and 95.5% isolated yield (3:52–66), and the solvent/temperature yield table (Table 1, 4:42–54) | Public patent document, read from the official facsimile; column and line numbers taken from the printed marginal numbering. Facts and numbers only, in our own form. No patent clearance or freedom to operate is implied or assessed. |
| [5] | [US 5,028,731 A](https://patents.google.com/patent/US5028731A/en), "Preparation of mixtures of cypermethrin or cyfluthrin isomers enriched in more active species", **FMC Corporation**, inventor M. S. Glenn, appl. 438,657 filed 1989-11-17, granted 1991-07-02 | Reflux window and HCl end point (3:22–31); the statement that temperature is the only near-critical variable (3:18–24); Example 2 charges, times, quench, wash and result (4:11–37); masses, assays and yields from TABLE I, printed across cols 5–6, including run 11 — that table carries no printed line numbers, so its temperature and time entries are treated as **OPEN** and are not used | As above. |
| [6] | [US 4,110,361 A](https://patents.google.com/patent/US4110361A/en), "Preparation of esters", **Shell Oil Company**, inventors R. A. Sheldon and P. Been, appl. 765,185 filed 1977-02-03, granted 1978-08-29 | Example I: the aldehyde, cyanide and solvent charge and the note that the cyanide dissolved completely (7:7–17); the water and acid-chloride amounts and the catalysed and uncatalysed yield-versus-time results, all of which are printed in the table rather than in the text (Table I, 7:18–31) | As above. |
| [7] | US EPA, *Reregistration Eligibility Decision for Cypermethrin*, List B, Case No. 2130, 14 June 2006 (equivalent to EPA-HQ-OPP-2005-0293-0036), [PDF](https://archive.epa.gov/pesticides/reregistration/web/pdf/cypermethrin_red.pdf) | Date and case number (PDF pp. 2–3); first registration in 1984 by FMC, the four technical registrants, and the US use figures by sector (PDF pp. 10 and 14) | US federal government work, public domain. Read as the PDF EPA publishes. Use figures are pounds **applied**, not production. |
| [8] | NIOSH *Pocket Guide to Chemical Hazards*: [Sodium cyanide](https://www.cdc.gov/niosh/npg/npgd0562.html) (143-33-9), [n-Hexane](https://www.cdc.gov/niosh/npg/npgd0322.html) (110-54-3), [Hydrogen cyanide](https://www.cdc.gov/niosh/npg/npgd0333.html) (74-90-8), pages last reviewed 30 October 2019 | Exposure limits, IDLH values, flash points and flammable limits, vapour pressures and the listed incompatibilities in [safety-relevant facts](#safety-relevant-facts) | US federal government work, public domain. Values read from the pages, not from memory. |
| [9] | M/s **Coromandel International Limited**, Plot Z/103/G, SEZ-2, Dahej — *Pre-Feasibility Report* annexure to a terms-of-reference application, MoEFCC/Parivesh, July 2022, [PDF](https://environmentclearance.nic.in/writereaddata/Online/TOR/21_Jul_2022_17575082385177120Annexure-Pre-feasibilityReport(PFR)File.pdf) | Imidacloprid comparison row only: Group E capacities (PDF p. 7) and the per-annum raw-material bills for imidacloprid and for nitro-imino-imidazolidine (PDF pp. 23–24); the process-emission table entry recording none for imidacloprid (PDF p. 39); the site water and effluent paragraphs (PDF p. 29) | As [2]. Used only to rank the alternative candidate, not to build a balance here. |
| [10] | FAO, *Specifications and evaluations for agricultural pesticides: Permethrin (40:60 cis:trans isomer ratio)*, FAO specification 331/TC (March 2009), evaluation report 331/2008, [PDF](http://www.fao.org/fileadmin/templates/agphome/documents/Pests_Pesticides/Specs/Permetrhin08.pdf) | Permethrin comparison row only: minimum content 950 g/kg and the 30:70 to 50:50 isomer range (doc p. 5 of 19); the recommendation naming Sumitomo Chemical Co. Ltd as proposer and Bilag Industries Pvt Ltd (India) as the producer of the reference material (doc p. 7); Table 2 mass balances and the finding that no impurity is relevant (doc p. 13) | Published FAO specification. Facts in our own form with locators. |
| [11] | FAO/WHO, *Specifications and evaluations for deltamethrin*, FAO specification 333/TC (November 2017), [PDF](https://www.fao.org/fileadmin/templates/agphome/documents/Pests_Pesticides/Specs/Deltamethrin_2017_12_20.pdf) | Deltamethrin comparison row only: minimum content 985 g/kg (doc p. 5, clause 2.2) and the list of manufacturers with their evaluation reports (Part Two contents, doc p. 29) | As above. |
| [12] | FAO, *Specifications and evaluations for imidacloprid*, FAO specification 582/TC (April 2006), [PDF](https://www.fao.org/fileadmin/templates/agphome/documents/Pests_Pesticides/Specs/Imidacloprid08.pdf) | Imidacloprid comparison row only: identity and molar mass (doc p. 3), minimum content 970 g/kg (doc p. 4), and Table 2 — no relevant impurities, mass balances 99.6–99.7%, melting range 142–144 °C, manufacturing process held confidential (doc pp. 26–27) | As above. |
| [13] | [US 7,297,798 B2](https://patents.google.com/patent/US7297798B2/en), "Process for the preparation of the insecticide imidacloprid", **Excel Crop Care Limited**, appl. 11/349,461 filed 2006-02-07, granted 2007-11-20 | Imidacloprid comparison row only: Example 1 charges, 50 °C, 4 h addition plus 4 h hold, sodium chloride residue and isolated mass (3:4–20); the claimed window of 1:1 to 1:1.12 molar ratio, alkali metal hydroxide in an aprotic solvent at 45–60 °C (4:22–39) | As [4]. The yield percentages stated in its examples do not reconcile with the stated masses and moles, so only the masses would be usable. |
| [14] | Commission Implementing Regulation **(EU) 2020/1643** of 5 November 2020 amending Implementing Regulation (EU) No 540/2011 as regards the approval periods of the active substances calcium phosphide, denathonium benzoate, haloxyfop-P, imidacloprid, pencycuron and zeta-cypermethrin, OJ L 370, 6.11.2020, [text as adopted](https://www.legislation.gov.uk/eur/2020/1643/pdfs/eur_20201643_adopted_en.pdf) | The recital statement that the applicants confirmed they no longer support renewal, and Annex points (1) and (4) setting the expiry of approval of **imidacloprid** (row 216) and **zeta-cypermethrin** (row 281) to 1 December 2020 | EU legal text, read as the adopted-text PDF. Facts in our own form. It says nothing about cypermethrin itself. |
| [15] | [US 4,440,955 A](https://patents.google.com/patent/US4440955A/en), "Process for the preparation of 2,2-dimethyl-3-vinyl-cyclopropanecarboxylic acids and esters", **Bayer AG**, inventors M. Jautelat and D. Arlt, appl. 443,840 filed 1982-11-22, granted 1984-04-03 | Named only as the open route to the DV acid, with charges and yields in its preparation examples (cols 5–8; Example 1 begins at 5:54). No number from it is used in any balance in this brief | As [4]. Locators read from the printed facsimile; the examples were not re-derived here. |
| [16] | This library: `processes/sodium-cyanide-1`, `cyanide-detoxification-1`, `hydrogen-peroxide-1`, `sodium-hypochlorite-1`, `soda-ash-1`, `sodium-bicarbonate-1`, `thionyl-chloride-1`, `waste-incineration-1`, `linear-paraffins-1`; `chemicals/chemicals.yaml`; `coverage.yaml`; and the five discovery briefs named in the [overlap check](#overlap-check) | The overlap check and the library links | This library's own data and designs, CC BY 4.0. |
| [17] | The encyclopedia cross-reference on [#1047](https://github.com/ChemE-as-Code/process-library/issues/1047) and tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174) | **Nothing but the scope of the issue.** The referenced encyclopedia article was **not** read and no text, table, figure or value from it is used anywhere in this brief | Public issue text in this repository. |
| [18] | **Commission Implementing Regulation (EU) 2021/2049** of 24 November 2021 renewing the approval of the active substance cypermethrin as a candidate for substitution and amending the Annex to Implementing Regulation (EU) No 540/2011, OJ L 420, 25.11.2021, p. 6. Read as the authentic English Official Journal file served by the EU Publications Office at [publications.europa.eu/resource/celex/32021R2049](http://publications.europa.eu/resource/celex/32021R2049) (internal file `L_2021420EN.01000601.xml`), because EUR-Lex itself returned empty responses to every request from this environment | Title and candidate-for-substitution status; recital 13 (eight isomers, significant proportion of non-active isomers, fourth indent of point 4 of Annex II to Regulation (EC) No 1107/2009); Article 3 (application from 1 February 2022); Annex I and Annex II (2) Part E entry 14 — CAS and CIPAC numbers, IUPAC names, purity 920 g/kg, cis:trans 40/60 to 60/40, hexane 5 g/kg as the impurity of toxicological concern, approval and expiry dates, and the specific provisions (professional users only, drift-reduction thresholds of 5.8 mg a.s./ha and 0.0038 µg a.s./L, flowering restriction) | EU legal text. Facts, figures and dates restated in our own form with their Annex and recital locators; no passage reproduced. The renewal report that the purity footnote refers to was **not** read. |
| [19] | Government of India, Ministry of Chemicals and Fertilizers, **Department of Chemicals and Petrochemicals**, Statistics and Monitoring Division, *Chemical and Petrochemical Statistics at a Glance — 2025*, [PDF](https://chemicals.gov.in/sites/default/files/inline-files/Glance-2025_1.pdf) | **Table 3** (printed pp. 143–145), "Production, Capacity Utilization & Growth of Major Chemicals (Product-wise) during FY 2017-18 to FY 2024-25", group "4. Pesticides and Insecticides": the CYPERMETHRIN row of installed capacity and production in thousands of tonnes, its CAGR and its utilisation figure, and the same rows for PERMETHRIN TECH, DELTAMETHRIN, ALPHAMETHRIN and IMIDACALOPRID TECH; the note under that table recording that production and capacity come from the monthly production returns of large- and medium-scale units monitored by the department's S&M Division; **Table 16** (printed p. 167) and **Table 17**, the export and import quantities of CYPERMETHRIN, sourced in the report to DGCIS Kolkata; and the footnote to Table 1A that the trade series covers technical material and formulations together | Published statistics of an Indian government department, read as the PDF the department publishes. Figures restated in our own form with table and page locators; no table reproduced. The production rows are reported output, not permitted or proposed capacity; the row carries no grade label, so reading it as technical material is **ASSUMED** here. |
| [20] | **Department of Chemicals and Petrochemicals**, *Annual Report 2025-26*, [PDF](https://chemicals.gov.in/sites/default/files/Reports/annual_report_2025-26_Eng_1.pdf) | **Annexure-I**, "Product-wise Installed Capacity & Production of Major Chemicals" (printed p. 46): the CYPERMETHRIN production figures for FY 2020-21 to FY 2024-25 and the installed capacities for FY 2022-23 to FY 2024-25, to two decimals of a thousand tonnes | As [19]. Read to cross-check the Glance-2025 series; the overlapping years agree to the rounding. |
| [21] | **Department of Chemicals and Petrochemicals**, *Annual Report 2020-21*, [PDF](https://chemicals.gov.in/sites/default/files/Reports/Annual_Report_2020-21.pdf) | **Annexure-I** of the same title (printed p. 73): the CYPERMETHRIN production figures for FY 2015-16 to FY 2019-20 and the installed capacities for FY 2017-18 to FY 2019-20 | As [19]. Read to extend the series back and to cross-check the overlapping years, which agree. |
| [22] | US EPA, **Pesticide Product Information System (PPIS)** data files `product`, `formula`, `company` and `chemcas`, [download index](https://www3.epa.gov/pesticides/PPISdata/), snapshot last modified **29 December 2026** | The registrations containing the cypermethrin PC code 109702 (confirmed against CAS 52315-07-8 in `chemcas`) at 85% or more active with no cancellation date: EPA Reg. 100-989 (95.0%, approved 1984-06-12), 279-3275 (94.0%) and 279-3292 (98.5%), 1021-2725 (95.0%), 1021-2726 (94.0%), 1021-2773 (98.5%) and 1021-2852 (95.7%, approved 2021-11-02), 53883-89 (96.7%) and 91813-15 (96.7%), and the registrant names behind those company numbers. The 88.0% registration 279-3026 was excluded as cancelled on 2010-07-30 | US federal government work, public domain. The files were downloaded and the join on the PC code, the cancellation date and the company number was done here; the counts and the selection rule are ours and are stated above so they can be reproduced. PPIS records registrations, **not volumes**. |

**Reuse terms for the numbers.** The five patents were read as the official facsimiles published by the United
States Patent and Trademark Office and mirrored by Google Patents; only facts and numbers are taken, in our own
form, each with its printed column:line locator. No table, figure, drawing or passage is reproduced from any of
them, and no patent clearance or freedom to operate is assessed or implied. The EPA documents — the
reregistration decision [7] and the PPIS data files [22] — and the NIOSH pages are works of the US federal
government and are in the public domain; the selection and the counts drawn from the PPIS files are ours, and
the rule that produced them is stated with them so anyone can repeat it. The FAO and WHO specifications, the
Indian environmental-clearance filings and the Indian chemical-production statistics [19, 20, 21] are published
documents of international organisations and of Indian government bodies; their figures are restated here in
our own form with locators rather than
copied as tables, and none of them discloses a manufacturing process — FAO and WHO state explicitly that they
hold it confidential. The block diagram above was drawn for this brief from the operations described in [2] and
[3]. Nothing here comes from an encyclopedia, a market report or a licensed database.
