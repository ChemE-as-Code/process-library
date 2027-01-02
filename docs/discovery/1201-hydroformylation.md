---
stage: design-brief/v1
issue: 1201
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
# n-Valeraldehyde by low-pressure hydroformylation of 1-butene

[Issue #1201](https://github.com/ChemE-as-Code/process-library/issues/1201) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306)

**Recommendation: use n-valeraldehyde (pentanal) from a 1-butene-rich C4 cut and synthesis gas, over rhodium with triphenylphosphine (TPP), as the reference case.** The library covers hydroformylation of propylene and has briefs for ethylene and for detergent-range olefins. It has nothing for C5 aldehydes.

Per tonne of n-valeraldehyde, from the stream table of one patent example (1):

- **Linear to branched ratio: 25.6 to 1** in the product. The branched co-product is **39 kg of 2-methylbutanal**.
- **Feeds: 1,150 kg of C4 cut**, of which 802 kg is 1-butene, and **387 kg of synthesis gas**.
- **404 kg of C4 leaves again** as a 2-butene-rich purge. It needs a customer.
- **Yield: 85.0%** of the 1-butene fed becomes C5 aldehyde, and 84.4% is recovered in the product stream.
- **The table closes to 0.15 kg** once its heavies stream is counted as aldehyde trimer (**ASSUMED**).
- **Steam, power, rhodium loss and TPP use are OPEN.**

This is an unreviewed discovery brief, not a design. No process ID is reserved. Calculation maturity is *not assessed*, and deployment of the selected configuration is **unverified**.

Numbers in parentheses such as (1) point to the [source register](#source-register). **ASSUMED** marks our own choice, **OPEN** a gap, and *calculated* our own arithmetic. t is a metric tonne.

## Which aldehyde

| Oxo product | Library status | Decision |
| --- | --- | --- |
| Propionaldehyde (C3) | [Brief for #835](835-propionaldehyde.md); a process belongs in #1222 | Covered |
| n-Butyraldehyde, isobutyraldehyde (C4) | `n-butyraldehyde-1`, water-soluble rhodium catalyst | Covered |
| n-Butanol, isobutanol | `oxo-butanols-1`, rhodium with TPP | Covered |
| 2-Ethylhexanol | `2-ethylhexanol-1` | Covered |
| C13/C15 aldehydes and alcohols | [Brief for #834](834-detergent-oxo-alcohol.md), cobalt catalyst | Covered |
| 2-Methyl-1,3-propanediol | [Brief for #1425](1425-methyl-propane-1-3-diol.md), from allyl alcohol | Covered |
| Methyl propionate | [Brief for #1180](1180-carbonylation-product.md) | Carbonylation, not hydroformylation |
| **n-Valeraldehyde (C5)** | None. [#835](835-propionaldehyde.md) and [#895](895-propionic-acid.md) list it, or valeric acid, as a later variant | **Selected** |
| Isononanal (C9) | None. `lci/open/polymers.yaml` uses 2-ethylhexanol as a stand-in for isononanol | Not selected: no closed plant balance was collected, and it needs a butene dimerisation step first |

**Why n-valeraldehyde:**

1. It fills the gap between the C4 and the detergent-range entries.
2. It adds a feature the other entries lack. The feed is a mixture, and most of what does not react must leave as a separate C4 stream.
3. Two US patents give stream tables for the whole plant (1, 2).

**Overlap check, 30 December 2026, on `main` at `0e27e11c9`.** A search of `processes/`, `coverage.yaml` and `docs/discovery/` for valeraldehyde, pentanal and methylbutanal found no producer. A search of the public issue list found no issue for the aldehyde. #1205 (pentanols) and #1210 (plasticisers) would be users of it.

## Product and co-products

| | n-Valeraldehyde | 2-Methylbutanal | 3-Methylbutanal | Pivaldehyde |
| --- | --- | --- | --- | --- |
| CAS number | 110-62-3 | 96-17-3 | 590-86-3 | 630-19-3 |
| Structure | **Linear, the product** | **Branched co-product** | Branched | Branched |
| Formed from | 1-Butene | 1-Butene; also 2-butene | Isobutene | Isobutene |
| In the reference balance | 1,000 kg | 39 kg in the product, 1 kg in the purges | Not listed in (1) | Not listed in (1) |

**A naming trap:** (1) and (2) write "iso-valeraldehyde" for the branched product. (2) defines it as 2-methylbutyraldehyde (col. 3, ll. 41–45). In normal use the name means 3-methylbutanal, a different substance.

Isobutene hardly reacts. With isobutene at 1.5 times the partial pressure of 1-butene, (2) found 0.008 mol of 3-methylbutanal per litre and hour, against 0.85 mol of n-valeraldehyde (Table 3, Example 3, cols. 15–16).

**Uses.** Pentanals are raw materials for pentanols, pentanoic acids and pentylamines. By aldol condensation and hydrogenation they give decanols for plasticisers, detergents and lubricants (3, col. 1, ll. 22–32).

### Linear to branched ratio

Both aldehydes have the same molar mass, so the molar ratio is also the mass ratio.

| Case | n to iso | Branched, kg per t of n-valeraldehyde | Source |
| --- | ---: | ---: | --- |
| **Reference, product stream** | **25.6** | **39** | (1, col. 9, l. 46) |
| Reference, all outlet streams | 25.0 | 40 | *Calculated* from (1, Table 1) |
| Laboratory, 1-butene only | 22 | 45 | (2, Table 3, Example 1) |
| Laboratory, with 2-butene at 1.5 times the pressure of 1-butene | 18 | 56 | (2, Table 3, Example 2) |
| Rhodium with bisphosphite, feed 35 wt% 2-butene and about 1% 1-butene in n-butane | 96:4, or 24 | 42 | (4, col. 12, ll. 62–64; col. 13, ll. 24–25) |
| Cobalt, mixed C4 feed | 3 to 4 | 250 to 333 | (2, col. 2, ll. 46–52) |

The branched masses are *calculated* as 1,000 divided by the ratio. The laboratory runs used a 2 L autoclave at 110 °C (2, col. 14, ll. 7–8 and 50–51). **The 25.6 of the reference is better than any laboratory value in (2)** and should be treated as optimistic. At 18 the co-product rises from 39 to 56 kg/t.

## Route decision

| Route | Evidence | Decision |
| --- | --- | --- |
| **Rhodium with TPP, low pressure, gas recycle** | Full stream table (1). About 11 kg/cm² and 110 °C | **Reference** |
| Rhodium with TPP, liquid recycle | Full stream table (2), same feed and nearly the same result | Main variant |
| Rhodium with bisphosphite | Also converts 2-butene. Pilot plant with a 20 L reactor (4, Example 1): 1.7 MPa, 130 °C, aldehyde yield around 75–90% (col. 13, ll. 15–17) | Variant for ordinary raffinate-2. No stream table found |
| Unmodified cobalt, high pressure | Run commercially on mixed C4 in the USA when (2) was filed (col. 2, ll. 46–49). Isobutene had to be removed first, because it forms resins (ll. 54–62) | Rejected: low ratio, high pressure |
| Aqueous two-phase rhodium | Used for propylene in `n-butyraldehyde-1`. No C4 data collected here | Not assessed |

**The main trade-off is the feed.** TPP converts 1-butene and leaves 2-butene almost untouched. It therefore needs a 1-butene-rich cut, which competes with polyethylene comonomer. A bisphosphite accepts cheaper 2-butene-rich feed, but no open balance was found for it.

### Deployment evidence

- **The substance is in commercial use.** The US EPA reports 25–40 million lb of pentanal for 2023, or 11–18 kt (5). The band for 2022 was 55–70 million lb, or 25–32 kt. These figures add imports to domestic manufacture. One site, Union Carbide in Texas City, reports manufacturing both pentanal and 2-methylbutanal. The data do not state the route.
- **The route family is in commercial use.** A licensor's leaflet says that rhodium low-pressure plants turn C4 olefins into mixed C5 aldehydes for 2-propylheptanol, and that part of the licensed capacity is running (6). It does not name the ligand.
- **The selected configuration is not proven.** No source shows a plant running TPP with gas recycle on butenes. When (2) was filed in 1980, commercial rhodium plants were limited to ethylene and propylene (col. 2, ll. 63–67). The tables in (1) and (2) are therefore read here as **design calculations, not plant records**. That reading is an inference.

## Proposed basis and boundary

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | **1 t of n-valeraldehyde, contained in the aldehyde product stream** | Choice |
| Product stream | 1,070 kg per functional unit: 93.4% n-valeraldehyde, 3.6% 2-methylbutanal, 2.9% C4 and C5 hydrocarbons by mass | *Calculated* from (1, Table 1, line 46) |
| Sales specification | **OPEN**. The patent says this stream can go to aldol condensation without further purification (1, col. 9, ll. 46–50) | Not a merchant grade |
| Capacity | 14.7 t/h, or 118 kt/a at 8,000 h/a | Rate from (1); hours **ASSUMED** |
| C4 feed, mol% | 69.88 1-butene, 15.10 trans-2-butene, 10.06 cis-2-butene, 1.00 isobutene, 3.96 paraffins | (1, Table 1, line 1) |
| Synthesis gas, mol% | 49.96 H₂, 47.97 CO, 2.07 N₂, so **H₂/CO = 1.04** | (1, Table 1, line 12) |

| Inside the boundary | Outside the boundary |
| --- | --- |
| Removal of sulphur and chlorine compounds from the C4 feed and the synthesis gas | Production of the C4 cut and the synthesis gas |
| Hydroformylation reactor and its cooling | Butadiene removal and any 1-butene enrichment column |
| Condenser, product separator, recycle gas compressor | Use of the 2-butene-rich purge |
| Butene column, with liquid butene recycle | Burning of the purge gas |
| Heavies removal from a catalyst bleed | Rhodium refining; aldol condensation, hydrogenation, oxidation |

A column that separates 2-methylbutanal is **not** in the balance. The two aldehydes boil at 365.65 and 376.15 K (7), about 10 K apart, so a merchant grade of pure n-valeraldehyde would need one. Its recovery, reflux and steam are **OPEN**.

```text
C4 cut ──> purification ──┐                        ┌──> purge gas (line 25)
                          v                        │
synthesis gas ──> purification ──> reactor ──> condenser and separator ──> butene column ──> C5 aldehydes (46)
                                   ^  │  ^         │                          │   │
                                   │  │  └── gas ──┘                          │   └──> vent (36)
                                   │  └──> catalyst bleed ──> heavies (53)    │
                                   └────────── liquid butenes <───────────────┴──> 2-butene-rich C4 (44)
```

## Reported conditions

All from (1), flow sheet and Example.

| Item | Value | Place in (1) |
| --- | --- | --- |
| Reactor temperature | 110 °C | col. 6, l. 48 |
| Pressure of the purge gas | 10.69 kg/cm² (1.05 MPa) | Table 1, line 25 |
| TPP to rhodium | About 375 mol per mol | col. 6, ll. 45–47 |
| Rhodium in the liquid, typical | 50–150 ppm | col. 3, ll. 36–39 |
| Condenser outlet | 66 °C | col. 6, l. 68 |
| Butene column | 20 trays, working temperature 193 °C | col. 7, ll. 14–16 |
| Recycle gas | 2,042 kmol/h | Table 2, line 26 |
| Liquid butene recycle | 227 kmol/h | Table 2, line 41 |

**Conversion of 1-butene per pass is about 44.5%** (*calculated*): 189.3 of the 425.2 kmol/h that enter the reactor are used.

| 1-Butene into the reactor | Line flow, kmol/h | 1-Butene, mol% | 1-Butene, kmol/h |
| --- | ---: | ---: | ---: |
| Fresh C4 feed (line 1) | 300.89 | 69.88 | 210.3 |
| Liquid butene recycle (line 41) | 226.69 | 17.53, from line 44 | 39.7 |
| Recycle gas (line 26) | 2,042.03 | 8.58, from line 25 | 175.2 |
| **Total** | | | **425.2** |

Flows are from (1, Tables 1 and 2). The tables give no composition for the two recycles, but each has the composition of a purge split from the same line:

- **Gas:** line 24 divides into the purge (line 25) and the recycle (line 26) (1, col. 7, ll. 4–7). The flows agree: 20.78 + 2,042.03 = 2,062.81 kmol/h, the value printed for line 24.
- **Liquid:** line 40 divides into the recycle (line 41) and the purge (line 44).

The 189.3 kmol/h used is the feed minus all outlets, from the [check of the published table](#check-of-the-published-table). It includes isomerisation and hydrogenation. The 85.0% yield is higher because it counts the whole plant, with both recycles.

**Poisons.** Dienes such as butadiene inhibit the catalyst, and sulphur and chlorine compounds poison it (1, col. 3, ll. 4–8). The purification train uses alumina, zinc oxide and copper on carbon (col. 6, ll. 4–12). Limits in ppm are **OPEN**.

## Material balance

### Check of the published table

Flows are *calculated* as line flow times mole fraction from (1, Table 1), in kmol/h.

| Component | In (lines 1, 12) | Out (lines 25, 36, 44, 46) | In − out |
| --- | ---: | ---: | ---: |
| 1-Butene | 210.26 | 21.00 | 189.26 |
| Carbon monoxide | 182.10 | 2.32 | 179.78 |
| Hydrogen | 189.66 | 6.06 | 183.60 |
| n-Valeraldehyde | 0 | 171.76 | −171.76 |
| 2-Methylbutanal | 0 | 6.86 | −6.86 |
| 2-Butenes | 75.70 | 81.40 | −5.69 |
| n-Butane | 6.71 | 10.50 | −3.79 |
| Isobutene, isobutane, propane, pentane | 8.21 | 8.20 | 0.01 |
| Nitrogen | 7.86 | 7.86 | 0.00 |

**The use of 1-butene is fully explained:**

| Fate of the 1-butene fed | kmol/h | Share |
| --- | ---: | ---: |
| C5 aldehydes, all streams | 178.63 | 85.0% |
| Isomerised to 2-butene | 5.69 | 2.7% |
| Hydrogenated to n-butane | 3.79 | 1.8% |
| Not listed: gap in the table | 1.16 | 0.6% |
| Unconverted, in purges and product | 21.00 | 10.0% |

- **The gap fits the heavies.** After the aldehydes and butane are counted, 1.16 kmol/h of 1-butene, 1.16 of CO and 1.18 of H₂ are left over. That is the same amount of each, as an aldehyde would need. Table 2 lists 0.38 kmol/h of heavies (line 53). As aldehyde trimers, that is 1.14 kmol/h of aldehyde.
- **The printed yield is confirmed.** (1) states 84.4% overall conversion to aldehydes (col. 9, ll. 44–45). Counting only the product stream gives 177.55/210.26 = 84.4%.
- **Isomerisation may be too low.** (2) reports about 5% at 110 °C in experiments (col. 5, ll. 1–2), against 2.7% here.

**The liquid-recycle table (2, Table 2) agrees on the olefin side:** 84.9% yield and a ratio of 25.0 over all streams. It is weaker on the gas side. About 5.5 kmol/h of CO and 5.6 of H₂ are left over, against 1.2 kmol/h of 1-butene, so roughly 4.4 kmol/h of each is unexplained.

### Result per tonne of n-valeraldehyde

The basis is the 14,719 kg/h of n-valeraldehyde in line 46.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| 1-Butene | 801.5 | **Product: n-valeraldehyde** | **1,000.0** |
| 2-Butenes | 288.6 | Product: 2-methylbutanal | 39.0 |
| Isobutene | 11.5 | Product: C4 and C5 hydrocarbons | 31.1 |
| Butanes, propane, pentane | 48.2 | C4 purge (line 44): 2-butenes | 269.4 |
| *C4 cut, total* | *1,149.8* | C4 purge: 1-butene | 70.3 |
| Carbon monoxide | 346.5 | C4 purge: other hydrocarbons | 60.0 |
| Hydrogen | 26.0 | C4 purge: C5 aldehydes | 4.7 |
| Nitrogen | 15.0 | *C4 purge, total* | *404.4* |
| *Synthesis gas, total* | *387.5* | Purge gas and vent (lines 25, 36) | 55.9 |
| | | Heavies, as trimer C₁₅H₃₀O₃ (**ASSUMED**) | 6.7 |
| **Total** | **1,537.3** | **Total** | **1,537.1** |

**Residual: +0.15 kg, or 0.01%.** Without the heavies it is 6.8 kg. By element, the residuals are 0.13 of 1,387 kmol/h of carbon, 0.34 of 2,813 of hydrogen, and 0.01 each of oxygen and nitrogen. Entries may differ from the totals by 0.1 kg through rounding.

This closure tests the published table, because each stream is taken from it. It does not show that a plant would run this way.

**Left out of the table:** rhodium, TPP and its oxide, phosphoric acid and neutralising agent if the bleed is extracted (1, col. 7, l. 66 to col. 8, l. 11), and spent purification beds. All are **OPEN**.

### Heat

Gas-phase heats of formation from (7), in kJ/mol: 1-butene −0.03, CO −110.53, n-valeraldehyde −228.4, n-butane −125.85.

- **Main reaction:** −228.4 − (−0.03 − 110.53) = **−117.8 kJ/mol**. For 178.63 kmol/h of aldehyde this releases **1.43 GJ per functional unit**. The value for n-valeraldehyde is also used for the branched isomer (**ASSUMED**).
- **Hydrogenation to butane:** −125.8 kJ/mol, or 0.03 GJ.
- **Purge gas and vent:** 1.7 GJ (lower heating value) in total, from the heats of formation in (7) and combustion to CO₂ (−393.51 kJ/mol) and water vapour (−241.83 kJ/mol). Nearly all is in line 25. Whether it is burned for steam is **OPEN**.

The reaction heat is heat to remove, not a steam credit. Steam for the butene column, power for the recycle compressor and cooling water are **OPEN**.

## Supply chain

| Need | At 118 kt/a | Library source |
| --- | --- | --- |
| 1-Butene, contained | 94 kt/a | `1-butene-1` makes 37.2 kt/a of nearly pure 1-butene. That would support about **46 kt/a** of n-valeraldehyde at the same yield (**ASSUMED**) |
| C4 cut with 70% 1-butene | 135 kt/a | **No supplier** |
| Synthesis gas, H₂/CO 1.04 | 46 kt/a | `syngas-residue-pox-1`: 50.0% CO, 46.4% H₂, 2.9% CO₂, about 4 ppm H₂S |
| Rhodium with TPP | **OPEN** | [Brief for #1181](1181-homogeneous-catalyst.md) describes such a solution for `oxo-butanols-1` |

- **Raffinate from `butadiene-1` is too lean.** Its raffinate-1 holds 16.1 mol% 1-butene and 48.5% isobutene. Removing all the isobutene, as `mtbe-1` nearly does, leaves about 31% 1-butene (*calculated*). That is within the 20–80% the patent calls typical (1, col. 3, ll. 1–3), but the reference balance does not apply to it. The stream also holds only about 25 kt/a of 1-butene.
- **An enrichment column is the patent's answer to a lean feed.** It has 108 trays and sends 2-butene out at the bottom (1, col. 8, ll. 38–52). Its duty is **OPEN**.
- **The library synthesis gas is short of hydrogen.** Supplying the CO from it leaves a gap of 20.7 kmol/h of H₂, or **2.8 kg per functional unit**, which `hydrogen-1` could fill. Its H₂S must be removed. Its CO₂ and methane, 12.0 kmol/h, would replace 7.9 kmol/h of nitrogen as inerts, so the purge must be sized again.
- **The C4 purge has a possible user.** (1) suggests methyl ethyl ketone (col. 9, ll. 51–53). `butanone-1` makes this from n-butenes, but its feed is specified at 87 wt% n-butenes and holds no aldehyde. This purge has 84 wt% (*calculated*) and 1.2 wt% C5 aldehydes. Whether it is acceptable is **OPEN**.

**Allocation.** The 404 kg of C4 purge matters as much as the 39 kg of branched aldehyde. A dataset must state whether the unreacted C4 is returned to the supplier, sold or burned. No choice is made here.

## Hazards

**Not assessed.** A design must cover at least: carbon monoxide, which is toxic, and hydrogen in a pressurised recycle loop; a large inventory of liquefied butenes; flammable aldehydes that react with air to form acids; heat removal from the reactor; and rhodium and TPP in the heavies.

## Open points

1. **Ligand:** TPP as proposed, or bisphosphite as a separate variant for 2-butene-rich feed. The second needs an open balance.
2. **Feed:** pure 1-butene from the library, or an enriched raffinate with its column.
3. **Ratio in long operation.** 25.6 comes from a calculated table; the laboratory gave 18 to 22.
4. **Reactor size and rhodium inventory.** (1) gives neither a volume nor a rate per volume.
5. **Rhodium loss, TPP use and catalyst life.**
6. **Steam, power and cooling.** The column needs a simulation; the compressor needs its pressure rise, which (1) does not give.
7. **Isomer separation and a sales specification** for n-valeraldehyde and 2-methylbutanal.
8. **Limits for butadiene, sulphur and chlorine** in both feeds.
9. **A named plant** that runs the selected configuration.

**Next step:** open a product issue for n-valeraldehyde and settle points 1 and 2 there. `oxo-butanols-1` is the nearest template, because it uses the same catalyst and gas recycle. The butene column and liquid recycle would be new.

## Source register

All sources were read on 30 December 2026. Only facts are used, restated in our own form. Patent columns and lines were read from the page scans and can be off by a line.

**Reuse of US patents.** The [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) say that patent text and drawings are typically not subject to copyright, apart from material under a notice allowed by 37 CFR 1.71(d)–(e) and 1.84(s). No such notice was seen in the pages read. This concerns the text, not the right to practise an invention. Patent status was not checked.

| No. | Source | Used for | Reuse |
| ---: | --- | --- | --- |
| 1 | [US 4,287,369 A](https://patents.google.com/patent/US4287369A/en), *Hydroformylation of alkenes to aldehydes*, 1 September 1981 | **Reference case.** Example with Tables 1 and 2, col. 9; flow sheet, cols. 6–8; conditions, cols. 3–4 | US patent |
| 2 | [US 4,287,370 A](https://patents.google.com/patent/US4287370A/en), *Hydroformylation process for the production of n-valeraldehyde*, 1 September 1981 | Isomer naming, cobalt practice, isomerisation, cols. 2–5; liquid-recycle Table 2, cols. 13–14; laboratory Table 3, cols. 15–16 | US patent |
| 3 | [US 9,272,973 B2](https://patents.google.com/patent/US9272973B2/en), *Stable long-term method for producing C5-aldehydes* | Uses of pentanals, col. 1 | US patent |
| 4 | [US 10,227,278 B2](https://patents.google.com/patent/US10227278B2/en), *Economical production of 2-propylheptanol* | Bisphosphite variant, Example 1, ending in col. 13 | US patent |
| 5 | US EPA, [2024 Chemical Data Reporting public data](https://www.epa.gov/chemical-data-reporting/access-cdr-data), [CSV archive](https://www.epa.gov/system/files/other-files/2026-04/2024-cdr-public-csv-data.zip) | Files "Nationally Aggregated Production Volumes" and "Manufacture-Import Information", CAS 110-62-3 and 96-17-3. 1 lb = 0.45359237 kg | US government data |
| 6 | Johnson Matthey and Dow, [2-Propyl Heptanol](https://matthey.com/documents/161599/165193/2-Propyl-Heptanol.pdf/4c580ebc-ef88-a009-8b0d-d0c8d1d43541?t=1650968210732), leaflet, 2019, p. 1 | Route family in operation; qualitative only. Its capacity figures are not repeated | Company copyright, no open licence |
| 7 | C. Bell and contributors, [`chemicals` 1.5.2](https://pypi.org/project/chemicals/1.5.2/) | `Hfg(CAS)` and `Tb(CAS)` with default methods; atomic masses C 12.0107, H 1.00794, O 15.9994, N 14.0067 from `elements.periodic_table` | MIT |
| 8 | This library: the process folders and briefs named above | Supply data and overlap check | CC BY 4.0 |

**Not used.** The Ullmann chapters named in the issue were not read. The issue comments' scope notes served as leads only.
