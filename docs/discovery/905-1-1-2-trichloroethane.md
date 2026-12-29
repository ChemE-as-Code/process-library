# 1,1,2-Trichloroethane by chlorination of ethylene dichloride

[Issue #905](https://github.com/ChemE-as-Code/process-library/issues/905) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
**Unreviewed discovery brief.** Maturity and review are **not assessed** and no process ID is reserved.

**Recommendation.** For the family "chloroethanes and chloroethylenes", take 1,1,2-trichloroethane as the remaining gap. Use the liquid-phase
chlorination of ethylene dichloride with a little ethylene as the reference case, because it is the only route with an open example that
ends in a purified product. **No stand-alone plant that makes this compound on purpose was found, so the present-day scale of the reference
route is OPEN.** In the US the compound is mainly an unintended by-product today [1, pp. 11 and 35]. A person should therefore first decide between a
purpose-made unit and a recovery unit on the heavy ends that the library now burns (see [decisions](#open-points-and-next-step)).

Abbreviations: **112-TCA** 1,1,2-trichloroethane (vinyl trichloride; *not* trichloroethylene), EDC ethylene dichloride (1,2-dichloroethane), 11-DCA
1,1-dichloroethane, VCM vinyl chloride, VDC vinylidene chloride. Numbers in brackets refer to the [sources](#sources); patents are cited as
column:line. **ASSUMED** marks a choice without a source, **OPEN** a gap, *calculated* our own arithmetic on cited values.

## Which member of the family

**Covered or taken**

| Product | Where | State |
|---|---|---|
| EDC | `ethylene-dichloride-1` | Process entry |
| VCM | `vcm-1` | Process entry |
| Ethyl chloride | `ethyl-chloride-1` | Design brief |
| VDC | `vinylidene-chloride-1` | Design brief. Makes and consumes 112-TCA inside its boundary |
| Tetrachloroethylene | `tetrachloroethylene-1` | Design brief |
| Trichloroethylene | [Brief 912](912-trichloroethylene.md) | Discovery brief |
| 1,1,1-Trichloroethane | [Brief 1545](1545-methyl-chloroform.md) | Discovery brief. Makes and consumes 11-DCA; 112-TCA is a by-product |

**Remaining gaps**

The volumes are the US bands for 2023 from EPA's Chemical Data Reporting [2], in kt, *calculated* from pounds. They are **manufacture plus
imports**, not production, and they include by-product material. The database does not record the route.

| Product | US band 2023 | Character | Decision |
|---|---:|---|---|
| **112-TCA** | **4.5 to 23** (2020: 45 to 227) | By-product and intermediate; two library entries can use it | **Selected** |
| 11-DCA | 34 to 68 | Intermediate, mainly for 1,1,1-trichloroethane [3, p. 47] | Not selected: larger, but its main use is already inside brief 1545 |
| 1,1,2,2-Tetrachloroethane | 1.1 to 1.8 | All three sites reporting it to [2] give a content of 1 to 30 % | Not selected: small, and a by-product of the process below |
| Pentachloroethane | 1.1 to 1.8 | As above | As above |
| *trans*-1,2-Dichloroethylene | 0.5 to 2.3 | Made and imported [2] | Not selected: small. A possible later candidate |
| Hexachloroethane | 0.03 to 0.2 | Made at two US sites [2] | Not selected: smallest |

**Why 112-TCA, although 11-DCA has the larger volume.**

- **All its feeds are library products**: EDC, chlorine and ethylene. 11-DCA starts from VCM and hydrogen chloride and would repeat step 1 of brief 1545.
- **It connects more entries.** It is a feed for VDC and a possible one for the trichloroethylene and tetrachloroethylene units, and it is the main compound in the heavy ends that
  `ethylene-dichloride-1` and `vcm-1` burn.
- **It closes a naming gap.** The registry has the chemical, but no entry sells it.

The case against it: the chlorination step is the same as step 1 of `vinylidene-chloride-1`. A new entry adds the **saleable product**, its purification and its
outlets, not new chemistry.

## Product, use and limits on use

- **Traded or captive?** Mostly captive or by-product now. A 1995 patent calls it an item of commerce with changing demand [4, 1:10-12]. EPA reports use as a feed for VDC,
  dichloroethylenes, tetrachloroethylene and others, and as a component of adhesives [1, p. 38]. A sold volume is OPEN.
- **What US sites report.** Four sites report the substance to [2]. Three give a maximum content of 1 to 30 %, so these are not purified products; the fourth
  (Olin, Freeport, Texas) discloses neither activity nor content. An industry consortium found no company that makes it on purpose [1, p. 66].
- **Grade.** **At least 99.75 % 112-TCA**, liquid, as in the example of the reference route, with about 0.04 % EDC and 0.2 % tetrachloroethanes [5, 5:19-25]. Limits for water, acidity, iron and
  stabiliser are OPEN.
- **EU.** It may not be sold or used, at 0.1 wt% or more, for supply to the general public or for diffusive uses such as surface cleaning. Packages must be marked for industrial
  installations only [6, entries 32 to 38]. The same entries cover both tetrachloroethanes and pentachloroethane. This is the 2009 text; check the consolidated version before use.
- **US.** EPA published a draft risk evaluation in July 2026, with a preliminary finding of unreasonable risk to human health, driven by worker exposure [1, pp. 11 and 217]. A final evaluation is pending [1, p. 11].

The first outlet to assume is therefore a **neighbouring chemical plant**, not a solvent market.

## Route screen

| Route | Demonstrated scale | Open data | Verdict |
|---|---|---|---|
| **A. EDC + chlorine, with a little ethylene** | Example with a reactor 1.68 m wide and 8.5 m high and about 1.09 t/h product, 8.7 kt/a at 8000 h/a (ASSUMED hours) [5, 4:48-75 and 5:18-22]. The source does not say whether this was an operating plant: **OPEN** | Feeds, liquid and gas composition, product purity | **Reference case** |
| A2. As A, no ethylene, hotter | Reactor 0.30 m wide, 6.1 m high, about 33 kg/h 112-TCA (*calculated*), 11.5 h continuous [7, 3:46-4:36] | Yield 90.3 % on chlorine reacted, but only 91 % of the chlorine reacts [7, 4:29-35] | Variant; tolerates oxygen |
| A3. As A, with lamps | "Semi-plant", about five weeks, 11.2 t in all [8, p. 1, left column line 55 to right column line 46] | 62 % yield there, up to 90 % in the laboratory [8, p. 1 right column line 47; p. 2 left column, top] | Not pursued: low yield at the larger scale |
| **B. VCM + chlorine** | The patent says the reaction is carried out industrially [9, 1:21-23] but names no plant: **OPEN**. Its own test used a 20 L column [9, 5:24-37] | 40 °C, 1 bar, 100 ppm ferric chloride. **No yield or selectivity given** | First alternative: ideally makes no hydrogen chloride |
| **R. Recovery from EDC heavy ends** | **Commercial plant**: 2.46 kt/a 112-TCA (*calculated*, 8000 h/a) in a cut of 76.5 mol% [10, 5:65-6:64]. EPA says heavy ends can feed units that make commercial 112-TCA [11, p. 13] | Full stream table for two units. **Purification above 76.5 mol% not shown** | Second alternative, see [below](#recovery-instead-of-reaction) |
| O. Ethylene + hydrogen chloride + oxygen | Named by EPA, 280 to 370 °C over copper and potassium chlorides, with other chloroethanes [12, p. 110]. Purpose-made scale **OPEN** | None used | Not pursued: mixed product |
| M. By-product of 1,1,1-trichloroethane | US by-product source [1, p. 38]; scale **OPEN** | 214 kg/t, *calculated* in [brief 1545](1545-methyl-chloroform.md) | Tied to another product |

EPA's 2020 scope document describes US production by chlorination of ethylene through EDC, citing a 1991 source [12, p. 110]. EPA's 2026 draft describes by-product manufacture instead
[1, p. 35]. Route A may thus have been used in the past; whether any plant runs it today is **OPEN**.

**Why A and not B.** B is simpler: one addition reaction, no hydrogen chloride in the ideal case and a feed from `vcm-1`. But without a yield its balance would rest on a guess, and it consumes a
finished monomer. Revisit B if an open selectivity is found.

## Process of the reference case

```text
             +------------ EDC + 112-TCA ---- [3b Separation drum] <--- EDC + 112-TCA ---+
             |                                                                           |
             v                                                                           |
 EDC ----> [1 Chlorinator ] ---- gas ----> [2 Condenser] ---- gas ----> [3a Absorber] ---+
 Cl2 ----> [  118 C       ] <--- EDC ---- [            ]                   ^      |
 C2H4 ---> [  343 kPa(a)  ]                                                |      +--> HCl gas
             ^          |                                                  |           to recovery
             |          | liquid, 18 wt% 112-TCA                           |
             |          v                                                  |
             +- EDC - [4 EDC column] ---- crude 112-TCA (bottoms) ---------+
                                                 |
                                                 v
                                        [5 Product column] --> 112-TCA --> [6 Storage]
                                                 |
                                                 v
                                  tetra- and pentachloroethane --> incineration
```

1. **Chlorinator.** About 118 °C (245 °F) and 343 kPa(a) (35 psig) in a nickel-clad vessel, with chlorine, EDC and ethylene fed near the bottom [5, 4:48-65]. The liquid stays rich in EDC, because
   112-TCA reacts on to heavier compounds. Ethylene uses up the last chlorine and keeps the rate up [5, 3:9-24 and 5:71-6:2].
2. **Condenser.** Cools the gas to 54 to 77 °C and returns most of the EDC [5, 5:26-30]. The gas left holds 89.1 mol% hydrogen chloride, 7.3 % EDC, 3.2 % ethylene and 0.4 % ethane [5, 5:36-41].
3. **Absorber loop.** Crude 112-TCA **from the bottom of the EDC column** takes up almost all of the remaining EDC [5, 4:7-13 and 4:37-40]. Hydrogen chloride and the other gases leave at the top
   [5, 4:40-42]. The liquid, EDC with the absorbent, gives off most of its dissolved hydrogen chloride in a separation drum and then returns **to the chlorinator**, not to the EDC column
   [5, 4:42-44 and drawing]. The source gives no flow for this loop: **OPEN**, as are its conditions. That the gas from the drum joins the hydrogen chloride stream is ASSUMED.
4. **EDC column.** Its bottoms feed both the product column and the absorber. Overhead it returns 5.25 kg EDC per kg of product (12 600 against 2400 lb/h) [5, 5:10-20]. Pressure, reflux and duty are OPEN.
5. **Product column.** 112-TCA overhead, tetra- and pentachloroethane at the bottom [5, 4:29-36].
6. **Storage.** ASSUMED: closed tank, vent to the thermal oxidiser.

**Drying.** The source asks for as little water as possible [5, 6:3-5] and shows no wash or dryer. The brief therefore keeps the process dry and has **no drying unit**; the water limit
of the EDC feed is OPEN. The lamp variant A3 neutralises with soda solution and then dries over calcium chloride [8, p. 1, right column lines 23-27].

**Oxygen and iron.** Both slow the reaction, though ethylene keeps it at a workable rate [5, 5:66-6:2]. Variant A2 found up to 2.6 mol% oxygen in the chlorine harmless if iron stays below
8 ppm [7, 5:13-21]. The chlorine of `chlor-alkali-1` holds 1.8 vol% oxygen (its DESIGN.md), below that figure; whether this carries over to route A is OPEN. The same holds for iron: `ethylene-dichloride-1` uses ferric chloride, and
the iron left in its distilled product is OPEN.

## Boundary

| | Streams and units |
|---|---|
| **Feeds** | EDC, dry chlorine gas, polymer-grade ethylene, utilities |
| **Reactor** | Step 1 at 118 °C and 343 kPa(a) |
| **Hydrogen chloride** | Steps 2 and 3 inside, with the 112-TCA loop from the EDC column through the absorber to the reactor. The gas leaves at the gate for recovery, after removal of organics (ASSUMED: carbon bed or similar) |
| **Drying and columns** | No drying (see above). EDC column and product column inside |
| **Product** | 112-TCA, at least 99.75 %, at the storage outlet |
| **Heavy ends** | Tetra- and pentachloroethane, to incineration with acid recovery |
| **Vents** | Column, tank and loading vents, to a thermal oxidiser with scrubber (ASSUMED). Amounts OPEN |
| **Outside, counted later** | Making EDC, chlorine, ethylene and utilities; hydrogen chloride conversion; incineration; wastewater treatment |
| **Excluded** | VDC and other downstream products, adhesive formulation, solvent use, distribution |

## Screening balance per tonne of 112-TCA

**Molar masses** (g/mol, *calculated* from C 12.011, H 1.008, Cl 35.45, the registry's convention): ethylene 28.054, hydrogen chloride 36.458, VCM 62.496, chlorine 70.900, EDC 98.954,
112-TCA 133.396, tetrachloroethane 167.838, pentachloroethane 202.280.

**Reactions**

```text
R1   C2H4Cl2 +   Cl2 -> C2H3Cl3 +   HCl      main, from EDC
R2   C2H4    + 2 Cl2 -> C2H3Cl3 +   HCl      ethylene feed, overall
R3   C2H3Cl3 +   Cl2 -> C2H2Cl4 +   HCl      side
R4   C2H2Cl4 +   Cl2 -> C2HCl5  +   HCl      side

ideal, R1 only:  EDC 741.8 + chlorine 531.5 = 112-TCA 1000.0 + HCl 273.3 kg
```

**Selectivity: an ASSUMED screening approximation.** The source states no selectivity. This brief **assumes** that the products form in the same proportion as they stand in the reactor liquid: 18.0 wt% 112-TCA, 1.06 %
tetra- and 0.02 % pentachloroethane [5, 5:1-6]. In moles that is **95.5 % 112-TCA**, 4.5 % tetra- and 0.07 % pentachloroethane (*calculated*).

- The composition is a "typical" one, and it is a stock in the reactor, not a measured production rate.
- The two ratios are equal at steady state only if the recycles return the products in that same proportion. The absorber loop, drawn from the bottoms, nearly does. The EDC recycle returns some 112-TCA and
  hardly any heavier compounds. At its upper value of about 126 lb/h (see below) the result would be 95.3 % (*calculated*).
- Every figure below that rests on the 95.5 %, including the hydrogen chloride and heavy ends, is therefore a **screening estimate**.

**Ethylene.** The example feeds 0.223 mol per mol chlorine. The off-gas carries 3.16 mol ethylene per 89.11 mol hydrogen chloride, so 0.195 mol per mol chlorine reacts (*calculated* from [5, 4:60-66 and 5:36-41]).

**Balance on the assumed selectivity of 95.5 %** (*calculated*)

| In | kg/t | Out | kg/t |
|---|---:|---|---:|
| EDC | 580.4 | **112-TCA** | **1000.0** |
| Chlorine | 723.4 | Hydrogen chloride, to recovery | 299.5 |
| Ethylene | 63.9 | Tetrachloroethanes, to incineration | 58.9 |
| | | Pentachloroethane, to incineration | 1.1 |
| | | Ethylene, unreacted, in the hydrogen chloride gas | 8.2 |
| **Total** | **1367.7** | **Total** | **1367.7** |
| | | **Residual, in − out** | **0.0** |

The table closes **by construction**, because the feeds follow from the assumed products by atom balance. It does not prove the selectivity or the yield. The absorber loop and the EDC recycle are internal and do not appear. It leaves out the 2 mol% ethane in the ethylene
and all losses from vents, columns and leaks, which are **OPEN, not zero**.

**Checks against the example's own flows** [5, 4:60-66 and 5:18-20]

| Quantity | This balance | Example | Difference |
|---|---:|---:|---:|
| EDC per chlorine, mol/mol | 0.575 | 0.580 | −0.8 % |
| Hydrogen chloride from the feeds and from the products, lbmol/h | 21.07 (products) | 20.94 (feeds) | +0.6 % |
| 112-TCA from the feeds at 95.5 %, lbmol/h | 19.23 | 17.99 recovered | **−6.4 %** |

- **The liquid and product flows do not contradict each other.** 15 377 lb/h of liquid with 18.0 % 112-TCA carry 2768 lb/h to the EDC column, against about 2400 lb/h of product [5, 4:72 and 5:1-20]. The difference,
  about 368 lb/h, goes to the two recycles and any losses. The EDC recycle holds usually less than about 1 %, so up to about 126 lb/h [5, 5:14-17]. The other 242 lb/h or more can be absorbent on its way back
  to the reactor. The source does not quantify that loop, so this is a **possible reading, not a measured flow**. The 2768 lb/h is a gross flow and must not be read as production.
- **The gap of 6.4 % is a separate matter and stays OPEN.** It compares the feeds with the product across the whole unit, and an internal loop cannot explain it. Possible causes are the assumed selectivity, 112-TCA lost
  with the heavy ends or vents, and the rounded flows ("about", "approximately"). More heavy ends alone fit poorly: at a selectivity of 89.3 %, which would close the gap with tetrachloroethane, the reactions would need about 5 % more chlorine
  than was fed (*calculated*).
- **Use a range.** Dividing the example's feeds by its recovered product gives 622 kg EDC, 768 kg chlorine and 68 kg ethylene per t. Take 580 to 622, 723 to 768 and 64 to 68 kg/t as two cases, the first on the assumed selectivity. The
  real use of a plant may lie outside them.

**Where the chlorine goes**, on the assumed selectivity (*calculated*, kg Cl per t)

| In | | Out | |
|---|---:|---|---:|
| EDC | 415.8 | 112-TCA | 797.3 (70.0 %) |
| Chlorine | 723.4 | Hydrogen chloride, named outlet `chlorine-from-hcl-1` | 291.2 (25.6 %) |
| | | Tetra- and pentachloroethane, named outlet incineration with acid recovery | 50.7 (4.5 %) |
| **Total** | **1139.2** | **Total** | **1139.2** |

Returned as chlorine without loss, the hydrogen chloride would cover 40 % of the chlorine feed. This is an upper limit.

**Route B for comparison**, ideal: 468.5 kg VCM + 531.5 kg chlorine = 1000.0 kg 112-TCA, no hydrogen chloride. Its heat of reaction, 224 kJ/mol [9, 2:49-52], is 1.68 GJ/t (*calculated*). At
40 °C it goes to cooling water.

**Energy.** No open figure for steam, power or cooling was found: **OPEN**. The EDC recycle makes the first column the likely largest steam user (judgement).

## Recovery instead of reaction

A commercial vinyl chloride plant treated its heavy ends in a thin-film evaporator (feed 100 °C, vapour 112 °C) and a column with 30 sieve plates near atmospheric pressure, 87 °C at the top and 117 °C at the reboiler
[10, 5:65-6:37].

| Stream, lbmol/h [10, column 6] | EDC | 112-TCA | Others | Total |
|---|---:|---:|---:|---:|
| Heavy ends fed | 4.14 | 5.31 | 3.02 | 12.47 |
| EDC overhead, back to the plant | 4.05 | 0.08 | 0.06 | 4.19 |
| 112-TCA cut | 0.08 | 5.08 | 1.48 | 6.64 |
| Tar | 0.01 | 0.15 | 1.48 | 1.64 |

- **95.7 % of the 112-TCA** reaches the cut (*calculated*), at 76.5 mol%. The other parts are mainly chlorinated C4 compounds and bis(2-chloroethyl) ether, whose separation is OPEN.
- **No chlorine is used and no hydrogen chloride is made.** But the acid that burning would have given is lost: 820 kg hydrogen chloride per t of 112-TCA (*calculated*).
- **Library potential.** The 6.96 kt/a heavy ends of `chlorinated-residue-incineration-1` hold 78.4 wt% 112-TCA, or 5.5 kt/a (its DESIGN.md, D-002). That is of the same order as the example of route A.
- **Limit.** Output is tied to EDC and VCM production and cannot follow demand.

## Hazards

**Not assessed.** Facts from regulatory sources only: EPA's draft evaluation and the EU restriction are described [above](#product-use-and-limits-on-use). Discarded 112-TCA is a listed hazardous
waste in the US, code U227 [1, p. 39]. OPEN: exposure limits, chlorine release, ethylene and chlorine in one vessel, decomposition in the reboilers, VCM handling in route B, and relief design.

## Library links

Capacity is not set. For scale, the last column uses the 8.7 kt/a of the example [5] and the case with the assumed selectivity, *calculated*.

| Entry | Link | At 8.7 kt/a |
|---|---|---:|
| [ethylene-dichloride-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ethylene-dichloride-1) | **Feed**, 0.58 t/t. Its own 112-TCA goes to the incinerator with the heavy ends | 5.1 kt/a of 400 |
| [chlor-alkali-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chlor-alkali-1) | **Feed**, 0.72 t/t. Compare its oxygen content as described above | 6.3 kt/a of 100 |
| [ethylene-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ethylene-1) | **Feed**, 0.064 t/t | 0.6 kt/a of 1000 |
| [vinylidene-chloride-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/vinylidene-chloride-1) | **Main outlet**, 1.38 t 112-TCA per t VDC. It makes its own 112-TCA by route A; bought or recovered 112-TCA is a variant (its D-002). Do not count the step twice | 6.3 kt/a VDC, ideal |
| [chlorine-from-hcl-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chlorine-from-hcl-1) | **Outlet for hydrogen chloride**, 0.30 t/t. It takes 11.0 t/h from `tdi-1` and is full: a new case is needed. Ethylene and EDC must be removed first | 2.6 kt/a |
| [chlorinated-residue-incineration-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chlorinated-residue-incineration-1) | **Outlet for heavy ends**, 0.060 t/t, a new feed mix. Loses its main heavy feed if route R is chosen | 0.5 kt/a |
| [vcm-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/vcm-1) | Feed of route B; source of heavy ends for route R. It is balanced, so it cannot take the hydrogen chloride as it stands | — |
| [tetrachloroethylene-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/tetrachloroethylene-1) and [brief 912](912-trichloroethylene.md) | Possible second outlets for 112-TCA and for the tetrachloroethanes | — |

The registry has `1-1-2-trichloroethane`. `lci/mappings.yaml` has no entry for it, and `coverage.yaml` names it only inside the variants of `vinylidene-chloride`. This brief changes none of these files.

## Open points and next step

**For a person to decide**

1. Is a separate entry worth building? The alternative is a merchant case inside `vinylidene-chloride-1`, which has the same first step.
2. If yes, a purpose-made unit (route A) or recovery from heavy ends (route R)? A has the purified product and a screening balance on an assumed selectivity. R has the commercial example, matches how the compound arises today and uses a
   stream the library burns.
3. How are 112-TCA and hydrogen chloride allocated?

**Data to find**

4. Any plant that makes 112-TCA on purpose, with route and capacity, above all outside the US.
5. A measured selectivity for route A, the flow of the absorber loop, the cause of the 6.4 % gap in the example, and plant losses.
6. A yield for route B.
7. Purification of the 76.5 mol% cut of route R.
8. Steam, power and cooling; vapour-liquid equilibria for EDC, 112-TCA and the tetrachloroethanes; kinetics of R1 to R4 with oxygen and iron.
9. Product specification of a buyer.

**Next deliverable, if point 1 is answered yes:** a block flow diagram of the chosen route with a closed C, H and Cl balance. Capacity, site and operating hours are not set here.

## Sources

Opened 2026-12-29. Facts are restated in our own form; no text, table or figure is reproduced, and the diagram is our own. Citing a patent implies no right to practise it. Page numbers of EPA documents are
the printed ones. EPA documents and the CDR data are US government works. The text of US patents is as a rule free of copyright; no copyright notice was seen in those used. EU law may be reused under Decision 2011/833/EU.

| No. | Source | Read |
|---|---|---|
| 1 | US EPA (July 2026), [Draft risk evaluation for 1,1,2-trichloroethane](https://www.epa.gov/system/files/documents/2026-07/01-1-1-2-trichloroethane-draft-risk-evaluation-public-release-june-2026.pdf), public release draft | In part: pp. 11, 16-19, 35-39, 66, 71-72 and 217. A draft: its findings may change |
| 2 | US EPA (2026), [2024 Chemical Data Reporting, public data files](https://www.epa.gov/system/files/other-files/2026-04/2024-cdr-public-csv-data.zip) | Rows of the compounds named; national bands, manufacturing and industrial-use files |
| 3 | US EPA (June 2025), [Risk evaluation for 1,1-dichloroethane](https://www.epa.gov/system/files/documents/2025-06/01.-1-1-dichloroethane-.-risk-evaluation-.-public-release-.-hero-.-june-2025.pdf) | In part: pp. 47 and 54 |
| 4 | [US 5,382,727](https://patentimages.storage.googleapis.com/pdfs/US5382727.pdf), Concurrent production of trichloroethane isomers, PPG, 1995 | Columns 1-2 |
| 5 | [US 3,344,197](https://patentimages.storage.googleapis.com/pdfs/US3344197.pdf), Production of 1,1,2-trichloroethane from 1,2-dichloroethane and chlorine, Pittsburgh Plate Glass, 1967 | In full; the tables, column 4 and the drawing on the page images |
| 6 | [Commission Regulation (EC) No 552/2009](https://www.legislation.gov.uk/eur/2009/552/annex), Annex XVII of REACH | Entries 32 to 38 |
| 7 | [US 3,919,337](https://patentimages.storage.googleapis.com/pdfs/US3919337.pdf), Preparation of 1,1,2-trichloroethane, Diamond Shamrock, 1975 | In full |
| 8 | [US 2,174,737](https://patentimages.storage.googleapis.com/pdfs/US2174737.pdf), Preparation of 1,1,2-trichloroethane, Dow, 1939 | Page 1 and top of page 2 |
| 9 | [US 11,345,647 B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11345647), Process for producing 1,1,2-trichloroethane, Hanwha Solutions, 2022 | In full, on the page images |
| 10 | [US 3,634,200](https://patentimages.storage.googleapis.com/pdfs/US3634200.pdf), Ethylene dichloride purification by plural stage distillation, Stauffer, 1972 | Columns 1-6; the tables of Example 2 on the page image |
| 11 | US EPA (April 2026), [Byproducts assessment for 1,2-dichloroethane](https://www.epa.gov/system/files/documents/2026-05/04-1-2-dichloroethane-byproducts-assess-public-release-april-2026v2.pdf), EPA-740-R-26-016 | In part: pp. 12-15 |
| 12 | US EPA (August 2020), [Final scope of the risk evaluation for 1,1,2-trichloroethane](https://www.epa.gov/sites/production/files/2020-09/documents/casrn_79-00-5_112-trichloroethane_finalscope.pdf), EPA-740-R-20-003 | In part: pp. 109-111 |

**Not read:** Ullmann, [Chloroethanes and Chloroethylenes](https://doi.org/10.1002/14356007.o06_o01.pub2), licensed; no value here comes from it. No value comes from a licensed inventory database.
Library facts come from the `process.yaml`, `README.md` and `DESIGN.md` files of the entries named and from the data files listed above.
