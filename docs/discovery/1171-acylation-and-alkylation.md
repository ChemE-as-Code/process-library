---
stage: design-brief/v1
issue: 1171
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: oxygenates
family_note: ''
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
---
# 4-tert-Butylphenol by alkylation of phenol with isobutene

**P3 · Unreviewed discovery brief** for [#1171](https://github.com/ChemE-as-Code/process-library/issues/1171)
(acylation and alkylation) under trackers #174 and #306. No process ID is reserved. Calculation maturity
and review: **not assessed**.

The encyclopedia chapter [1] covers a class of reactions, not one plant. The library already has the large
alkylations, so this brief picks one product that is missing.

- **Product:** 4-tert-butylphenol (PTBP, CAS 98-54-4).
- **Route:** phenol and isobutene over a fixed bed of acidic ion-exchange resin, a second resin bed that turns the
  by-products into PTBP, then vacuum distillation.
- **Deployment of the selected two-bed route: unverified.** Every EU producer used phenol, isobutene and a fixed resin bed
  in 2001, and together they made 25,251 t/a [2, pp. 19–20]. That shows commercial fixed-bed alkylation. It does not show
  a second conversion bed, at a named plant or elsewhere.
- **Balance:** 626 kg of phenol and 374 kg of isobutene per tonne at the stoichiometric limit. The one steady run
  with a full analysis [3] supports the reactor composition, but not the losses.
- **Largest gaps:** tar make, resin life, steam and electricity.

Numbers in brackets point to the [sources](#sources); "15:14" means column 15, line 14 of a patent. *Calculated*
values follow from the inputs shown, **ASSUMED** marks our own choices and **OPEN** marks a gap. t is a metric tonne.

## What the library already covers

| Reaction | Library record |
|---|---|
| Benzene and propylene | `cumene-1` |
| Benzene and ethylene | `ethylbenzene-1` |
| Benzene and C10–C13 olefins | `linear-alkylbenzene-1` |
| Toluene and propylene, on the side chain | `isobutylbenzene-1` |
| Methanol and isobutene, to an ether | `mtbe-1` |
| Ammonia and methanol | `methylamines-1` |
| m-Cresol and methanol | `trimethylphenol-1` (design brief) |
| Friedel-Crafts acylation inside a longer route | `ibuprofen-1` (in HF), `anthraquinone-1` |
| Acylation of cellulose | [#899](899-cellulose-acetate-butyrate.md) (brief). The issue plan names `cellulose-acetate-1`; no such folder exists |

Neighbouring scopes stay where they are: phenol in [#1142](1142-phenol.md), cresols and xylenols in
[#933](933-cresols-xylenols.md). [#1276](https://github.com/ChemE-as-Code/process-library/issues/1276) owns the alkylphenols
as a group. **Whoever takes #1276 should treat PTBP as covered here and choose another member, or merge the two issues.**

## Why this product

US volumes are manufacture plus imports, so they show a market, not US output [4, dictionary].

| Candidate | US volume in 2023 [4] | Decision |
|---|---|---|
| **4-tert-Butylphenol** | 10 to under 50 million lb (4.5–22.7 kt) | **Selected.** EU evidence for fixed-bed alkylation [2], a steady run with analysed reactor outlets [3], and a library user without a supplier |
| 4-tert-Octylphenol (CAS 140-66-9) | 10 to under 25 million lb (4.5–11.3 kt) | Deferred to #1276 |
| Benzophenone (CAS 119-61-9), an aryl ketone | 1 to under 2.5 million lb (0.45–1.1 kt) | Not selected: smaller market. Its routes were not researched |
| 4'-Methoxyacetophenone (CAS 100-06-1), an aryl ketone | 50,000 to under 250,000 lb (23–113 t) | Not selected, for the same reason |

`polycarbonate-1` needs PTBP as its chain terminator, but uses phenol instead because no library process makes PTBP
[5, D-001]. It takes 204.3 kg/h of phenol over 8,000 h/a [6]. At equal moles, that is 2.6 kt/a of PTBP (*calculated*:
204.345 × 8,000 × 150.218 / 94.111).

## Product and functional unit

**Functional unit: 1,000 kg of PTBP, counted as 100%, in molten product at the plant gate.** Impurities come on top.

| Property | Target | Basis |
|---|---|---|
| Purity | Above 99.5 wt% | One EU producer's product after 1987–1988 [2, p. 90]. The same report also records a grade of at least 96% [2, p. 15] |
| Form | Melt at 130 °C under nitrogen; flakes as an option | [2, p. 19] |
| Melting point | About 100 °C | [2, p. 17] |
| Limits on single isomers, colour and phenol | **OPEN** | No buyer's specification was found |

Main uses are polycarbonates, phenolic resins and epoxy resins, and hydrogenation to the cyclic alcohol [2, p. 20].

**Reference capacity: 10 kt/a over 8,000 h/a, 1.25 t/h (ASSUMED).** The three producers of 2001 averaged 8.4 kt/a
(*calculated*: 25,251 / 3). Their individual figures are confidential.

## Routes

| Route | Evidence | Decision |
|---|---|---|
| **Pure isobutene, two fixed resin beds** | Two beds: pilot run only [3, Example 1]. Fixed resin bed in general: EU practice, two continuous producers and one batch producer [2, p. 19] | **Reference** |
| Isobutene in a mixed C4 stream, resin | At 55–60 °C, at most 95% of the isobutene reacts and 5% or less of the other C4 [3, 12:20–25] | Variant. Needs a C4 outlet and gives more unknown by-products [3, Table III] |
| Mixed C4 stream, moist acid clay | Weighed batch, 94.2% yield on converted phenol [7, 4:27–57] | Variant and yield check. Clay must be filtered and discarded |
| Isobutene oligomers, silica-alumina, 200 °C | 80.5% PTBP and 10.1% 2,4-di-tert-butylphenol in the products [8, Table 1, Example 2] | Variant. One hot bed, but more by-product to recycle |
| Sulfuric acid or aluminium chloride | Needs neutralisation and washing, with a risk of phenolic waste water [9, 1:44–65] | Rejected. Catalyst dose, salt and acid liquor are **OPEN**; they would need balance lines of their own |

## Process outline and boundary

1. **Alkylation.** Phenol and liquid isobutene, 1.4 mol/mol, enter at 90 °C and 100 psig (6.9 bar gauge) and leave at 100 °C
   [3, 14:59–72]. A pumped loop carries the heat to a cooler. A loop flow of about 23 times the feed keeps the rise near 10 °C [3, 9:27–34].
2. **Conversion.** The outflow is heated to 120 °C and passes a larger resin bed [3, 15:1–10]. There, by-products and phenol
   turn into PTBP.
3. **Distillation in three vacuum columns** [3, 13:46 to 14:32]. The first takes phenol overhead for recycle, the second a mix of the ortho
   isomer and PTBP, the third PTBP. A small evaporator recovers PTBP and dibutylphenol from the last bottoms and leaves tar.
4. **Finishing.** The melt goes to nitrogen-blanketed storage or to a flaker.

| Column [3] | Overhead | Bottoms | Pressure |
|---|---|---|---|
| Phenol | 120 °C (13:52–55) | 150–160 °C (13:50–51) | 100 mm Hg, 13.3 kPa |
| Ortho isomer | 125 °C (13:73 to 14:2) | About 145 °C (13:71–72) | 40 mm Hg, 5.3 kPa |
| Product | 145 °C (14:20–25) | 160–170 °C (14:18–19) | 40 mm Hg, 5.3 kPa |

| Item | Inside | Outside |
|---|---|---|
| Feeds | Melting, pumping and preheating | Making phenol and isobutene |
| Reaction | Both beds, loop, cooler, heater | Making the resin |
| Catalyst | Loading, water removal, **spent-resin discharge (OPEN)** | Regeneration or disposal |
| Recovery | Columns, evaporator, vacuum system, phenol and by-product recycles | |
| Product | Molten storage under nitrogen | Flaking, bags, transport (**ASSUMED** basis: melt) |
| Waste | Tar, vents, any waste water | Incineration and water treatment |

**There is no neutralisation step and no salt.** The resin stays in the bed [3, 4:29–31]. New resin must be dried below 5% water [3, 5:35–37].
That water or solvent leaves as a small waste, **OPEN**.

## Chemistry

- Alkylation: C₆H₅OH + C₄H₈ → C₁₀H₁₄O.
- Side reactions: the ortho isomer, then 2,4-di- and 2,4,6-tri-tert-butylphenol.
- Conversion: dibutylphenol + phenol → 2 monobutylphenol, and ortho isomer → PTBP.

What each bed makes and uses, *calculated* from the feed and the two outlet analyses of Example 1 [3, 14:59–60; 15:14–22]. The basis is
**1,000 kg of PTBP leaving the second bed**. A minus sign means net consumption.

| Net change, kg per tonne of PTBP | First bed | Second bed | Both beds |
|---|---:|---:|---:|
| Phenol | −531.8 | −106.4 | −638.2 |
| Isobutene | −389.1 | −1.6 | −390.7 |
| **PTBP** | **+450.5** | **+549.5** | **+1,000.0** |
| Ortho isomer | +135.3 | −113.8 | +21.5 |
| Di- and tributylphenols together | +320.3 | −309.2 | +11.2 |

| Result at the outlet of | First bed | Second bed |
|---|---:|---:|
| Phenol converted since the fresh feed | 56.1% | 68.7% |
| Selectivity to PTBP on converted phenol | 55.1% | 97.1% |
| Mass that the analysis leaves unassigned, kg per tonne of PTBP | 18.7 | 0.1 |

**Method.** The run makes 1,328 kg of outflow per tonne of PTBP, and the same mass is taken at all three points (**ASSUMED**). A bed's net change is the
component mass leaving it minus the mass entering it. The columns do not sum to zero because of the unassigned mass and the 4.0 kg of
impurity in the isobutene. Tributylphenol is not reported after the second bed and is counted there as zero (**ASSUMED**). Totals may differ by 0.1 from rounding.

Conversion and selectivity use moles of aromatic rings in each outlet, not the feed. They ignore anything the analysis missed,
such as tar. **The second bed therefore makes most of the selectivity.** The patent puts the equilibrium at about 95% PTBP and 5% other butylphenols
[3, 3:23–26].

**A temperature conflict to settle.** The resin patent prefers 120–140 °C in the second bed [3, 9:64–66]. The clay patent warns that well above 120 °C the
meta isomer forms and is hard to separate from PTBP [7, 3:20–26]. Example 1 ran at 120 °C and reports no meta isomer, but does not say
that it was looked for. Start at 120 °C.

## Balance per tonne of PTBP

Molar masses are 94.111 (phenol), 56.106 (isobutene), 150.218 (butylphenol) and 206.324 g/mol (dibutylphenol), from [10].
1,000 kg of PTBP is 6.657 kmol.

| Case (*calculated*) | Phenol, kg | Isobutene, kg | Leaves besides PTBP, kg |
|---|---:|---:|---|
| **A. All by-products recycled and converted** | **626.5** | **373.5** | 0. A limit, not a forecast |
| B. By-products of Example 1 sold or burned, no recycle | 645.1 | 388.5 | 21.5 ortho isomer, 11.2 dibutylphenol, 0.9 isobutene |
| C. 95% efficiency on both feeds | 659.5 | 393.2 | 52.6 tar and losses, split **OPEN** |

- **Case A** follows the patent's flowsheet, which returns the ortho isomer and dibutylphenol to the second bed [3, 13:73 to 14:43].
- **Case B** divides each mass in the second outlet by the PTBP in it. PTBP is 75.30% of that outlet by weight [3, 15:14–22].
- **Case C** uses the patent's claim of 95% and above [3, 8:5–6]. It does not define the term, so applying 95% to
  both feeds is **ASSUMED**.
- **None of the cases is a measured plant loss.** All assume perfect recovery in the columns. Isobutene is counted as pure; at the patent's 99%, case A
  buys 377.3 kg.

### Internal streams

One pass gives 1,328 kg of crude per tonne of PTBP in it (*calculated*: 1,000 / 0.7530).

| Stream | kg/t | Destination |
|---|---:|---|
| Phenol | 294.3 | First bed |
| Ortho isomer | 21.5 | Second bed, for conversion |
| 2,4-Di-tert-butylphenol | 11.2 | Second bed, for conversion |
| PTBP carried with the ortho isomer | About 21 | Second bed. The overhead holds about equal parts of both [3, 13:73–75] |

These masses come from a single pass. The steady recycle rates are **OPEN** until a flowsheet solves the loop.

### Does the run close?

The feed was 3.3 lb/h of phenol and 1.4 lb/h of isobutene at 99% purity [3, 14:59–60]. **ASSUMED:** the outflow has the same mass as the feed.

| Per tonne of PTBP in the outflow, kg | Fed | Found in second outlet | Fed − found |
|---|---:|---:|---:|
| Phenol, free and bound | 932.4 | 939.4 | **−6.9** |
| Isobutene, free and bound | 391.6 | 388.5 | **+3.1** |
| Impurity in the isobutene | 4.0 | Not analysed | **+4.0** |

The errors on phenol and isobutene are below 1%. At the first outlet the same sum leaves +19.2 kg of phenol, −4.5 kg of isobutene and +4.0 kg of impurity,
which add up to the 18.7 kg unassigned there. The phenol gap is 2.1% of the phenol fed, so the first-bed changes are less certain than their digits suggest.

The feeds are given to two figures, an uncertainty of about 1.5% for phenol and 3.6% for isobutene, so
**this run cannot show a tar make of a few kg/t.** The three differences add up to the 0.01% missing from the analysis, because equal mass was assumed.

**Independent check.** The clay batch started with 1,200 g of phenol and recovered 554 g of it, at least 800 g of PTBP and a 113.5 g middle cut
with 20.5% ortho isomer and 24.9% PTBP [7, 4:27–57]. If the other 54.6% of the cut is phenol (**ASSUMED**), 584 g of phenol was used or lost. The PTBP counted
accounts for 5.51 mol, or 89% of that. The patent states 94.2% on converted phenol without showing its sum. A small part of the gap is phenol in the
32 g of water distillate; the rest is **OPEN**.

### Resin

| Bed | Hold-up per t/h of PTBP, from the stated factor | From the printed resin and feed weights |
|---|---:|---:|
| First | 199 kg (0.15 h) | 283 kg (1 lb for 4.7 lb/h) |
| Second | 1,328 kg (1.0 h) | 2,260 kg (8 lb for 4.7 lb/h) |

The factors are dry resin divided by feed rate [3, 9:1–5; 14:67–68; 15:8–10] and do not match the printed weights. A recycle flow left out of the example
could explain it, which is a guess. **Size with the larger figure.** The patent calls the resin reusable without limit [3, 4:31–32]
and gives no life, so resin make-up is **OPEN**.

## Heat and utilities

The patent says the reaction can heat its own mixture by 235 °C [3, 2:5–9]. It gives neither the feed ratio nor the heat capacity.

| Feed ratio, phenol to isobutene | Isobutene, mol/kg | Heat of reaction, kJ/mol | Per tonne of PTBP |
|---|---:|---:|---:|
| 1.4 (the preferred ratio) | 5.32 | −97 | **0.65 GJ** |
| 1.0 | 6.66 | −78 | 0.52 GJ |

*Calculated* as heat capacity × 235 / (mol of isobutene per kg of feed), with 2.2 kJ/(kg K) **ASSUMED**; a change of 0.2 moves the
result by 9%. **Use 0.5–0.7 GJ/t for the first cooler sizing**, about 170–240 kW at 1.25 t/h (*calculated*).

The loop gives a similar figure: 1,328 kg/t × 23 × 2.2 × 10 °C = 0.67 GJ/t. This is not independent, since both numbers come from the same patent.
Published enthalpies of formation were not used: the two combustion values for solid PTBP listed by NIST differ by 40 kJ/mol [11].

The cooler works at 90–100 °C. That could preheat feed or make hot water, but not useful steam.

| Demand | Value |
|---|---|
| Steam or hot oil for the columns, about 150–170 °C at the bottoms | **OPEN**. Needs reflux ratios and vapour pressures |
| Heating between the beds, 100 to 120 °C | 0.06 GJ/t (*calculated*: 1,328 × 2.2 × 20) |
| Electricity for loop pump and vacuum | **OPEN** |
| Nitrogen for blanketing | **OPEN** |
| Cooling water | **OPEN** beyond the alkylation cooler |

## Waste and co-products

| Stream | Evidence | Amount |
|---|---|---|
| Tar | Leaves the evaporator bottoms [3, 14:44–50] | **OPEN**. 52.6 kg/t in case C, with all other losses |
| By-products of the last distillation | EU sites used them for other products or burned them on site [2, p. 20] | **OPEN**. No co-product credit (**ASSUMED**) |
| Waste water | Arose at only one EU site [2, p. 20] | **OPEN** |
| Spent resin | Implied by the fixed bed | **OPEN** |
| Vents | None measured. Isobutene at 99% purity brings in about 4 kg/t of impurities (*calculated*, case A: 377.3 − 373.5). What they are and where they leave is not reported | **OPEN**. About 4 kg/t if all of them are inert and leave by the vent (**ASSUMED**), before any unreacted isobutene |

## Demonstrated scale

| Evidence | What it shows | What it does not show |
|---|---|---|
| EU report, 2001: 25,251 t/a at sites in Germany, France and Switzerland [2, pp. 19–20] | Fixed-bed resin alkylation at commercial scale. The Swiss output is counted as EU | **The two-bed layout**, company names or single capacities. Two producers remained from 2004; the present state is **OPEN** |
| US reporting, 2020 to 2023: 10 to under 50 million lb/a [4] | A US market of 4.5–22.7 kt/a, including imports | Any route |
| US sites reporting manufacture in 2019: SI Group in Orangeburg, Freeport and Rotterdam Junction; Dynachem in Georgetown, Illinois [12] | PTBP is made there. Dynachem reported 46,572 lb (21 t) for 2023 [4] | Any route. SI Group's volumes are withheld |
| US 3,422,157, Example 1 [3] | The two-bed layout in a tube of 1.5 inches, at 4.7 lb/h | Plant operation |

**Deployment of the selected two-bed route stays unverified, and the issue's deployment flag should not change.** The EU report
shows commercial fixed-bed alkylation, but does not mention a second bed. The only evidence for two beds is the pilot run [3].

## Safety and regulation

**Not assessed.** Points a later design must cover:

- **PTBP is a substance of very high concern in the EU**, because of endocrine-disrupting effects in the environment [13, Article 1]. The EU report also lists serious
  eye damage and a possible risk to fertility [2, p. 18].
- **Loss of loop flow.** Without cooling, the possible rise of 235 °C would pass the resin's limit of about 150 °C [3, 2:7–13]. The design needs an isobutene cut-off on low flow.
- Isobutene is a liquefied flammable gas. Phenol is toxic and corrosive. Quantities held and legal thresholds are **OPEN**.
- PTBP melts near 100 °C, so lines need heating.

## Library crosswalk

| Link | Process | Note |
|---|---|---|
| Phenol | `acetone-1` | Makes phenol as co-product. 6.3 kt/a needed at 10 kt/a of PTBP (case A) |
| Isobutene | `isobutene-1` (50 kt/a) or `isobutene-tba-1` (100 kt/a) | 3.7 kt/a needed. Both make a purer grade than the patent's 99% |
| Mixed C4, for the variant | The C4 feed of `mtbe-1` is similar | Butadiene content to be checked |
| User | `polycarbonate-1` | 2.6 kt/a at equal moles |
| User | [#1143](1143-phenolic-resins.md) | Phenolic resins; that brief selects unsubstituted phenol |

## Recommendation

**Keep PTBP as a candidate for a concept process; do not model the whole reaction class.** Before a flowsheet:

1. Find a plant record or permit with tar make, resin life and steam use. The SI Group sites are the first place to look.
2. Agree the split with #1276.
3. Solve the recycle loop with case A as the limit, and report the loss as a sensitivity up to case C.
4. Get a product specification, including the meta isomer. The resin patent claims only 95% and higher for its product [3, 14:12–14 and 14:20–23], below the 99.5% target,
   so the column duty for the target is not demonstrated. The clay patent reports 99.3% [7, 4:15–16].
5. Find a measured heat of reaction and vapour pressures of the butylphenols.

## Sources

Read on 2026-12-30. Facts are restated in our own words; no table, figure or text is copied. US patent text is usually free of copyright
unless it carries a notice; none was seen. Patent expiry and freedom to operate were not checked.

| No. | Source | Used for | Reuse terms |
|---:|---|---|---|
| 1 | *Ullmann's Encyclopedia of Industrial Chemistry*, [Acylation and Alkylation](https://doi.org/10.1002/14356007.a01_185) | Scope only, from the summary in the issue. Not opened | Licensed; no values used |
| 2 | Norway for the European Union, *European Union Risk Assessment Report, p-tert-Butylphenol*, final report 2008. [ECHA](https://echa.europa.eu/documents/10162/605c05d5-0ef9-46cf-b5a2-bb8a51ac26e5), read as an [Internet Archive copy](https://web.archive.org/web/2020/https://echa.europa.eu/documents/10162/605c05d5-0ef9-46cf-b5a2-bb8a51ac26e5). Printed page = PDF page | Route, scale, product, waste, hazards | "Reproduction is authorised provided the source is acknowledged" (p. 2) |
| 3 | Union Carbide, [US 3,422,157](https://patents.google.com/patent/US3422157A/en), *Process for continuous alkylation of arylhydroxides using ion exchange resins*, 1969. Example 1 and Table I checked on the page images | Process, balance, heat | US patent text |
| 4 | US EPA, [*2024 Chemical Data Reporting, public database*](https://www.epa.gov/system/files/other-files/2026-04/2024-cdr-public-csv-data.zip): national volume and manufacture-import files; dictionary, p. 2. 1 lb = 0.45359237 kg | US volumes | US Government work, public domain |
| 5 | [`polycarbonate-1/DESIGN.md`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/polycarbonate-1/DESIGN.md), decision D-001, alternatives not chosen | Library demand | This library, CC BY 4.0 |
| 6 | [`polycarbonate-1/lca/dataset.yaml`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/polycarbonate-1/lca/dataset.yaml), `feed:PHOH` | Library demand | This library, CC BY 4.0 |
| 7 | Progil, [US 3,872,173](https://patents.google.com/patent/US3872173A/en), *Process of manufacturing para-tert-butyl-phenol*, 1975. Columns 3 and 4 checked on the page image | Clay variant, yield check, meta isomer | US patent text |
| 8 | Hitachi Chemical and others, [US 4,166,191](https://patents.google.com/patent/US4166191A/en), *Process for producing highly pure p-tertiary-butyl phenol*, 1979. Table 1 in column 4 | Oligomer variant | US patent text |
| 9 | Hitachi Chemical, [US 3,876,710](https://patents.google.com/patent/US3876710A/en), *Process for producing p-tert-butylphenol*, 1975 | Drawbacks of acid catalysts, as a competitor describes them | US patent text |
| 10 | Python package [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, C. Bell and contributors, `elements.periodic_table` | Atomic masses | MIT |
| 11 | NIST Chemistry WebBook, [Phenol, p-tert-butyl-](https://webbook.nist.gov/cgi/cbook.cgi?ID=C98544&Units=SI&Mask=2), solid enthalpy of formation, works of 1971 and 1977 | Reason for not using the data | Compilation copyright claimed; no value enters a calculation |
| 12 | US EPA, *2020 Chemical Data Reporting, public database*, manufacture-import file, from the [CDR data page](https://www.epa.gov/chemical-data-reporting/access-cdr-data) | US sites | US Government work, public domain |
| 13 | [Commission Implementing Decision (EU) 2019/1194](https://eur-lex.europa.eu/eli/dec_impl/2019/1194/oj) of 5 July 2019 | Regulatory status | EUR-Lex; reuse with source, Decision 2011/833/EU |
