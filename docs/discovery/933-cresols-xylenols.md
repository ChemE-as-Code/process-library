# 2,6-Xylenol from phenol and methanol (cresols and xylenols)

[Issue #933](https://github.com/ChemE-as-Code/process-library/issues/933) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Recommendation: use polymer-grade 2,6-xylenol as the reference case, made by vapour-phase methylation of phenol with methanol in a fluidised bed, with o-cresol recycled until it is used up.** It is made on a large scale, both feeds already have a library process, and it fills the monomer gap of the [polyphenylene ether brief](807-polyphenylene-ether.md).

**The benzene–methanol process linked in the issue is not a demonstrated route.** Its report states that no experimental data were available and that the design basis was assumed (1, PDF pp. 3 and 6).

No process ID is selected or reserved. Calculation maturity and review are both **not assessed**. This is an unreviewed discovery brief, not a design.

Numbers in parentheses such as (1) point to the [sources](#sources). Patent locations are column:line. **ASSUMED** marks a choice or estimate without a source, **OPEN** a gap, and *calculated* a value derived here. t is a metric tonne.

## Which product

"Cresols and xylenols" covers three cresols, six xylenols and their mixtures. No single process makes them all, so one product must be chosen.

| Candidate | For | Against | Decision |
| --- | --- | --- | --- |
| **2,6-Xylenol** | Large scale shown; phenol and methanol are library products; needed by #807 | Needs an o-cresol recycle and a tight cresol limit | **Selected** |
| o-Cresol | Same plant, less methanol | Needs a different reactor setting. US volume is smaller: 10–25 million lb in 2023, against 100–250 million lb of 2,6-xylenol (2) | Co-product variant, see [sensitivity](#sensitivity) |
| m/p-Cresol mixture | World capacity about 128 kt/a around 2001 (3, PDF p. 9, Table 3) | Needs toluene-based chemistry with large salt or acetone flows | Separate case |
| Pure p- or m-cresol | About 59.5 and 28.5 kt/a in 2000 (3, PDF p. 9, Table 3) | As above. m- and p-cresol cannot be split by ordinary distillation (3, PDF p. 8) | Separate case |

### Selected grade

| Property | Basis | Status |
| --- | --- | --- |
| Identity | 2,6-Dimethylphenol, CAS 576-26-1, C8H10O | Sourced (2) |
| Purity | 99.9 wt% | Reached by distillation in a patent example (4, 2:51–53). As a sales limit: **ASSUMED** |
| o-Cresol | Below 0.05 wt% | Preferred by a polymer producer for PPE (5, 2:15–18) |
| p-Cresol | Below 0.01 wt% | As above |
| Remaining 0.1 wt% | Counted as 2,4,6-trimethylphenol | **ASSUMED** |

A supplier's sales specification was not found. **OPEN.**

## Match with `coverage.yaml`

**This is a new case.** `coverage.yaml` has no entry for cresols or xylenols. The two routes named in the plan for this issue use cresol as a **feed**; they do not make it:

| Route in `coverage.yaml` | Entry | What it does |
| --- | --- | --- |
| `cresol-oxidation` | `4-hydroxybenzoic-acid` | Consumes p-cresol |
| `cresol-methylation` | `trimethylphenol` | Consumes m-cresol |
| `xylenol-methylation` | `trimethylphenol` | Consumes **2,6-xylenol**, the product selected here |

A later pull request could add an unranked entry for 2,6-xylenol. This brief does not edit the file.

## Routes and demonstrated scale

| Route | Product | Demonstrated scale | Decision |
| --- | --- | --- | --- |
| **Phenol + methanol, vapour phase** | 2,6-Xylenol, o-cresol | The route runs commercially: a patent took its feed sample from an operating plant (6, 3:31–36), and another calls the reaction industrially practised (7, paragraph 0003). **Neither gives a size.** Product scale is shown [below](#scale-of-the-selected-product) | **Selected** |
| Toluene sulfonation, then caustic fusion | Mixed cresols, p-cresol | 1,500 t/month existing at Atul, Ankleshwar, India, or 18 kt/a (*calculated*); 2,900 t/month planned (8, PDF p. 14) | Best alternative for p-cresol |
| Cymene hydroperoxide cleavage | m/p-Cresol, acetone | 20 kt/a at Sumitomo Chemical, Oita, Japan, from the end of 1969 (9, abstract). Current status **OPEN** | Alternative for m/p-cresol |
| Chlorotoluene hydrolysis | m-Rich cresols | In industrial use (3, PDF p. 8). Size **OPEN**: LANXESS added about 20% of cresol capacity at Leverkusen in 2013, but the notice names neither tonnage nor route (10) | Not selected: chlorine and salt |
| Coal tar and spent refinery caustic | All cresols, xylenols | About 40% of world cresol supply around 2003, falling (3, PDF p. 8). One Chinese project refines 3,000 t/a of m/p-cresol, 1,500 t/a of o-cresol and 1,500 t/a of 3,5-xylenol, next to a 20 kt/a crude phenol unit (11, PDF pp. 1, 22 and 38). It is a planning document; operation is **OPEN** | Not selected: feed depends on coke |
| Benzene + methanol, photo-thermal | Cresols, xylenols | **None.** Paper study for 7.06 million kg/a of feed (1, PDF pp. 3 and 6) | Rejected |

**Why phenol methylation.** It has the best open data for conversion, selectivity and catalyst life. Its by-products are water and a fuel gas, with no salt.

**Why not the sulfonation route.** Atul's own balance gives, per t of cresols, 1.86 t of sodium sulfite and 1.00 t of sodium sulfate (8, PDF p. 20). A model would need markets for both.

### Scale of the selected product

| Evidence | Amount | Limit of the evidence |
| --- | --- | --- |
| US site with withheld name, 2023 (2) | 105.0 million lb made, all used on site: 47.6 kt (*calculated*) | Route and use not reported |
| Same US site, 2021, its highest year since 2020 (2) | 171.2 million lb: 77.6 kt (*calculated*) | As above |
| SI Group, Freeport, Texas (2) | Reports the chemical at 90% strength or more | Volume withheld, and also whether it makes or imports it |
| Nantong Xingchen, China (12, PDF p. 27) | Project for 30.9 kt/a of 2,6-xylenol with 30 kt/a of PPE, under construction in September 2019 | Start-up reported only for the PPE part, on 12 August 2020 (13) |

**Scale is proven for the product, and industrial use for the route. No source found joins the two for a named plant. OPEN.**

## Reactor data

| Source | Reactor and catalyst | Feed, mol phenol : methanol : water | Result |
| --- | --- | --- | --- |
| Asahi patent, Example 19 (14, col. 17 and Table 5) | 1.5 inch fluidised bed; vanadium, iron, chromium, lithium and potassium oxides on silica; 327 °C; atmospheric pressure | 1 : 5 : 3 | After **600 h**: 91.5% phenol conversion; 99.1% selectivity to 2,6-xylenol plus o-cresol on phenol; **78.3% on methanol** |
| Same patent, comparative Example 15 (14, Table 5) | Fixed bed, same composition; hot spot at 335 °C | 1 : 5 : 3 | After 600 h: 90.9%, 97.5% and **59.7%** |
| Same patent, o-cresol as the only phenol (14, 14:57–68) | Fluidised bed, 320 °C | 1 o-cresol : 3 : 3 | 99.5% o-cresol conversion; 98.5% selectivity to 2,6-xylenol, so recycled o-cresol can be converted |
| Union Rheinische Braunkohlen Kraftstoff patent, Example 1 (4, 2:30–53) | Fixed bed, iron-vanadium oxides, about 360 °C, 3 s | 1 (phenol + o-cresol) : 4.2 : 2.6 | With phenol and o-cresol returned: **99% overall yield**, 99.9% purity |
| Żukowski et al. (15) | Laboratory fluidised bed, iron-chromium oxide, 360 °C | 1 : 8 : 1, plus 0.5 o-cresol | **As much o-cresol leaves as enters**; 82% 2,6-xylenol on phenol; 92% phenol conversion |

**Why a fluidised bed.** Methanol breaks down much faster as the temperature rises (7, paragraph 0005), so hot spots cost methanol. In the same patent, the fixed bed lost methanol selectivity over 600 h, while the fluidised bed kept it (14, Table 5).

**The patent's methanol selectivity needs care.** Its printed formula divides moles of product by moles of methanol consumed (14, 9:24–50). Read literally, that cannot be right:

- Example 1 reports 44.1% 2,6-xylenol, 53.3% o-cresol (14, Table 1) and 80.0% on methanol (14, Table 4).
- These products alone hold 2 × 44.1 + 53.3 = 141.5 mol of methyl groups per 100 mol of phenol.
- The literal value could be at most 97.4 / 141.5 = 68.8%, below the reported 80.0% (*calculated*).

This brief therefore reads it as **methyl groups in the products per mole of methanol consumed**. That reading is **ASSUMED**.

## Proposed basis and battery limits

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 t of 2,6-xylenol at 99.9 wt%, molten, at the plant gate | Selected |
| Capacity | 30 kt/a, 8,000 h/a, 3.75 t/h | **ASSUMED**, close to the 30.9 kt/a project (12, PDF p. 27) |
| Phenol | Taken as pure in the balance | Purity limit **OPEN** |
| Methanol | Grade AA as in `methanol-1`, taken as pure | Selected |
| Water | Fed with the reactants from an internal recycle | Ratio from (4); recycle **ASSUMED** |

**Inside:** feed vaporising, reactor with steam raising, condensation, methanol recovery, water removal, vacuum distillation, recycles, vent and effluent up to the gate.

**Outside:** phenol and methanol production, catalyst manufacture, final treatment of waste water, use of the fuel gas, polymer production.

```text
phenol ─────┐   ┌──── recycles: A methanol, B water, C phenol + o-cresol
methanol ───┤   │
            ▼   ▼
        [1 Vaporise]
              │
              ▼
        [2 Fluidised bed] ◄── boiler water ──► steam
              │
              ▼
        [3 Condense] ──► fuel gas: CO, H2 and others
              │
              ▼
        [4 Methanol column] ──► recycle A
              │
              ▼
        [5 Phase split and drying] ──► recycle B, waste water
              │ organics
              ▼
        [6 Light column, vacuum] ──► recycle C, vent
              │
              ▼
        [7 Product column, vacuum] ──► 2,6-XYLENOL, vent
              │
              ▼
        heavy residue: trimethylphenol, lost 2,6-xylenol
```

This outline is our own arrangement. The order methanol, water, light phenols, product follows (4, 2:42–53).

1. **Reaction.** Vapour phase near atmospheric pressure at about 325–360 °C, the range of the runs above.
2. **Gas.** Hydrogen, carbon oxides and methane from broken-down methanol leave at the condenser. (15, "Synthesis of 2,6-dimethylphenol from a mixture of phenol:methanol:water in molar ratio 1:5:1") detects carbon monoxide, carbon dioxide and methane.
3. **Close boilers.** 2,6-Xylenol boils only 1 °C apart from m- and p-cresol (14, 4:65–67). The catalyst must avoid them, because the columns cannot remove them.
4. **Outlets.** Fuel gas, vacuum and tank vents, waste water with phenols, heavy residue and spent catalyst. Phenol content of the water, vent flows and catalyst use are **OPEN**.

## Mass balance per tonne

### Reactions

```text
C6H6O + 2 CH3OH → C8H10O + 2 H2O      phenol to 2,6-xylenol, by way of o-cresol
C6H6O + 3 CH3OH → C9H12O + 3 H2O      phenol to 2,4,6-trimethylphenol
CH3OH → CO + 2 H2                     methanol breakdown
```

| Species | Formula | kg/kmol |
| --- | --- | ---: |
| Phenol | C6H6O | 94.113 |
| Methanol | CH3OH | 32.042 |
| 2,6-Xylenol | C8H10O | 122.167 |
| o-Cresol | C7H8O | 108.140 |
| 2,4,6-Trimethylphenol | C9H12O | 136.194 |
| Water | H2O | 18.015 |

Atomic masses: C 12.011, H 1.008, O 15.999 (16).

### Inputs

| Input | Value | Status |
| --- | ---: | --- |
| Phenol rings kept as 2,6-xylenol, with full o-cresol recycle | 99.1% | Single-pass value for both products (14, Table 5). Using it for the whole loop is **ASSUMED**; (4) reports 99% with recycle |
| Other rings | 0.9% | All counted as 2,4,6-trimethylphenol, **ASSUMED** |
| Methanol selectivity, methyl basis | 78.3% | (14, Table 5); basis and use for the loop **ASSUMED** |
| Methanol breakdown to CO and hydrogen only | 100% | **ASSUMED**. The split between gases is **OPEN** |
| 2,6-Xylenol recovered by distillation | 99% | **ASSUMED** |
| Unreacted methanol lost per pass | 0.5% | **ASSUMED** |

### Arithmetic

1. 2,6-Xylenol in the product: 999.0 / 122.167 = 8.1773 kmol. Formed: 8.1773 / 0.99 = **8.2599 kmol**. Lost to the residue: 0.0826 kmol.
2. Phenol: 8.2599 / 0.991 = **8.3349 kmol**. Trimethylphenol: 0.0750 kmol.
3. Methanol consumed: 2 × 8.2599 / 0.783 = **21.0982 kmol**. Of this, 16.5199 goes to 2,6-xylenol, 0.2250 to trimethylphenol and **4.3533 breaks down**.
4. Water formed: 16.5199 + 0.2250 = 16.7449 kmol.
5. Methanol lost: 0.005 × 36.29 kmol unreacted (see [recycle loop](#recycle-loop)) = 0.1814 kmol. Fresh methanol: 21.0982 + 0.1814 = **21.2796 kmol**.

### Result

| Per t of product | kmol | kg | C, kg | H, kg | O, kg |
| --- | ---: | ---: | ---: | ---: | ---: |
| Phenol | 8.3349 | 784.4 | 600.7 | 50.4 | 133.4 |
| Methanol | 21.2796 | 681.8 | 255.6 | 85.8 | 340.5 |
| **In** | | **1,466.3** | **856.3** | **136.2** | **473.8** |
| **2,6-Xylenol product**, with 1.0 kg of trimethylphenol | 8.1847 | 1,000.0 | 786.5 | 82.5 | 130.9 |
| 2,6-Xylenol in the residue | 0.0826 | 10.1 | 7.9 | 0.8 | 1.3 |
| 2,4,6-Trimethylphenol in the residue | 0.0677 | 9.2 | 7.3 | 0.8 | 1.1 |
| Water formed | 16.7449 | 301.7 | 0.0 | 33.8 | 267.9 |
| Methanol lost to water and vents | 0.1814 | 5.8 | 2.2 | 0.7 | 2.9 |
| Carbon monoxide to fuel gas | 4.3533 | 121.9 | 52.3 | 0.0 | 69.6 |
| Hydrogen to fuel gas | 8.7065 | 17.6 | 0.0 | 17.6 | 0.0 |
| **Out** | | **1,466.3** | **856.3** | **136.2** | **473.8** |

**Residual: 0.0 kg/t in total and for C, H and O**, before rounding. Adding the rounded lines gives at most 0.2 kg/t. The balance closes by construction, so this checks the arithmetic, not the process.

**Independent check:** 8.1773 / 8.3349 = 98.1% of the phenol ends in the product. This is a little below the 99% overall yield in (4, 2:51–52).

### Sensitivity

One input changes per row unless stated. All kg per t of product, *calculated*.

| Case | Phenol | Methanol | o-Cresol sold | Gas | Water | Trimethylphenol formed |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **Base** | **784.4** | **681.8** | **0** | **139.5** | **301.7** | **10.2** |
| Methanol selectivity 59.7%, fixed bed after 600 h (14, Table 5) | 784.4 | 891.4 | 0 | 350.1 | 301.7 | 10.2 |
| Methanol selectivity 90%, **ASSUMED** | 784.4 | 594.4 | 0 | 51.6 | 301.7 | 10.2 |
| Ring selectivity 97.5% (14, Table 5, fixed bed) | 797.3 | 682.0 | 0 | 126.3 | 309.1 | 28.8 |
| Distillation recovery 97%, **ASSUMED** | 800.6 | 695.9 | 0 | 142.4 | 307.9 | 10.4 |
| Methanol loss 2% per pass, **ASSUMED** | 784.4 | 699.3 | 0 | 139.5 | 301.7 | 10.2 |
| Methanol breaks down with steam to CO2 and hydrogen, **ASSUMED** | 784.4 | 681.8 | 0 | 217.9 | 223.2 net | 10.2 |
| **o-Cresol sold, not recycled**: product split of (15, Table 4, 350 °C) | 1,185.4 | 848.8 | 430.8 | 148.3 | 388.4 | 47.9 |

- **Methanol breakdown dominates.** Going from the fluidised to the fixed bed adds 210 kg of methanol per t.
- **Selling o-cresol changes the product system.** It then needs an allocation rule. The last row uses 65.58% 2,6-xylenol, 31.63% o-cresol and 2.79% others, with the others counted as trimethylphenol.

### Recycle loop

Reactor feed per t of product, *calculated*. It joins data from three catalysts, so it is a size estimate only (**ASSUMED**).

| Reactor feed | Basis | kmol | kg |
| --- | --- | ---: | ---: |
| Phenol | 8.3349 / 0.915 conversion (14, Table 5) | 9.109 | 857 |
| o-Cresol | 0.5 mol per mol of phenol (15, "Synthesis of 2,6-DMP from a mixture of phenol:o-cresol:methanol:water") | 4.555 | 493 |
| Methanol | 4.2 mol per mol of phenol + o-cresol (4, 2:31–34) | 57.39 | 1,839 |
| Water | 2.6 mol per mol of phenol + o-cresol (4, 2:31–34) | 35.53 | 640 |

About 36.3 kmol, or **1,163 kg, of methanol must be recovered per t of product**: 1.7 times the fresh feed.

## Energy

Only the reactor heat can be estimated. The energy of distillation, vaporising and vacuum is **OPEN** and may well dominate.

| Item | Basis | GJ per t of product |
| --- | --- | ---: |
| 2,6-Xylenol formation | −134.8 kJ/mol (15, "Background") × 8.2599 kmol | −1.11 |
| Methanol breakdown to CO and hydrogen | +90.2 kJ/mol (16) × 4.3533 kmol | +0.39 |
| **Net, before sensible heat** | *Calculated*; trimethylphenol ignored | **−0.72** |
| Lower heating value of the gas | CO 283.0 and H2 241.8 kJ/mol (16) | 3.3 |

- **Cooling at 3.75 t/h:** 0.72 × 3.75 / 3.6 = 0.75 MW. If no methanol breaks down it rises to 1.16 MW.
- **Cross-check:** gas-phase formation enthalpies (16) give −147.9 kJ/mol, 10% more heat than (15). The cause was not studied.

## Library links

Checked against `processes/`, `coverage.yaml` and `lci/open/`. No process, coverage entry or dataset for 2,6-xylenol or o-cresol was found. Amounts are *calculated* for 30 kt/a.

| Entry | Relation |
| --- | --- |
| `acetone-1` (coverage `cumene-phenol`) | **Phenol source.** Needs 23.5 kt/a, about 12% of its 200 kt/a of phenol |
| `methanol-1` | **Methanol source.** Needs 20.5 kt/a, about 2.5% of 2,500 t/d over 8,000 h |
| [Polyphenylene ether brief](807-polyphenylene-ether.md) (#807) | **Main user.** It needs 1,048.2 kg of 2,6-xylenol per t of resin: 822 kg of phenol and 715 kg of methanol. 30 kt/a would feed about 28.6 kt/a of resin |
| `trimethylphenol-1` | Design brief that starts from **m-cresol**, which this case does not make. Its coverage entry also lists a 2,6-xylenol route |
| `4-hydroxybenzoic-acid-1` | Its selected route uses phenol. The `cresol-oxidation` route would need p-cresol, which this case does not make |
| `btx-1`, `toluene-disproportionation-1` | Toluene side only. Not used here. The sulfonation route takes 0.93 t of toluene per t of cresols (8, PDF p. 20) |
| `chlor-alkali-1` | Not used here. Sulfonation takes 1.80 t of 48% caustic, or 0.86 t NaOH, per t of cresols (8, PDF p. 20). The chlorotoluene route needs at least 0.66 t of chlorine and 0.74 t of NaOH per t (*calculated*: 1 Cl2 and 2 NaOH per cresol) |
| `sulfuric-acid-1` | Not used here. Sulfonation takes 0.60 t of acid and 0.90 t of sulfur trioxide per t of cresols (8, PDF p. 20) |
| `coke-oven-1` | Makes crude tar, the start of the tar route. Its model carries tar as naphthalene, so it shows no cresols |
| `chemicals/chemicals.yaml` | Has m-cresol. **2,6-Xylenol and o-cresol are missing** and must be added with a process |

## Hazards to address in a design

**Not assessed.** The points below are a starting list.

- **Toxic and corrosive product.** The EU classification lists 2,6-xylenol as toxic if swallowed or in contact with skin, and as causing severe burns and as toxic to aquatic life with long-lasting effects (17).
- **Workplace limits.** US limits (8 h average) are 5 ppm for phenol and for cresol, both with a skin warning, 200 ppm for methanol and 50 ppm for carbon monoxide (18).
- **Exotherm.** The laboratory study gives an adiabatic rise of 425 °C at stoichiometric feed (15, "Background"). Loss of cooling or of fluidisation needs its own study.
- **Flammable gas.** The fuel gas is mostly hydrogen and carbon monoxide in the base case. Air leaking into the vacuum columns and catalyst regeneration with air are further cases.
- **Freezing.** The product must stay molten; blocked lines and vents need heat tracing. The melting point was not taken from an open source here. **OPEN.**
- **Phenolic water.** Its strength and treatment are **OPEN**.

## What is still missing

**For Tier 1** (sourced route, basis and mass balance):

1. A named plant that joins capacity and this route. The Nantong environmental report would be the first place to look; its public page no longer opened on 29 December 2026.
2. Plant consumption of phenol and methanol, to replace the loop use of single-pass data.
3. Confirmation of the methanol selectivity basis in (14).
4. A sales specification for 2,6-xylenol, with cresol and water limits.
5. The split of methanol breakdown into CO, CO2, methane and hydrogen.
6. By-products other than 2,4,6-trimethylphenol: 2,4-xylenol, m- and p-cresol, anisole, tar.
7. Catalyst life and make-up, and whether it is regenerated.
8. Steam, power and cooling demand.
9. A decision on whether o-cresol is a co-product, and the allocation if so.

**For Tier 2** (flowsheet and simulation):

1. Kinetics for the two methylation steps, trimethylphenol formation and methanol breakdown on one catalyst.
2. Reactor data at one steady state with o-cresol recycle, in a bed larger than the laboratory tube.
3. Phase equilibrium for water, methanol, phenol, o-cresol, 2,6-xylenol and trimethylphenol, including the water–phenols phase split.
4. A converged column train under vacuum that meets the o-cresol limit.
5. Fluidised-bed design: gas velocity, cooling surface, catalyst losses.
6. Materials for hot phenol and cresol vapour, vent and effluent design, and a hazard study.

## Sources

Only facts are used, restated in our own form; no text, table or figure is reproduced. All sources were read on 29 December 2026. All are free to read. Unless a licence is named, no open licence is assumed. Citing a patent says nothing about freedom to operate.

| No. | Source | Read |
| --- | --- | --- |
| 1 | H. W. Prengle, F. A. Bricout and S. Alam, University of Houston for NREL, [Synthesis of Cresols and Xylenols from Benzene and Methanol](https://digital.library.unt.edu/ark:/67531/metadc1072484/m2/1/high_res_d/5247896.pdf), NREL/TP-253-4278, April 1992 | Executive summary, PDF p. 3; introduction and design basis, PDF pp. 5–8 |
| 2 | US EPA, [2024 Chemical Data Reporting public files](https://www.epa.gov/system/files/other-files/2026-04/2024-cdr-public-csv-data.zip), listed on the [CDR data page](https://www.epa.gov/chemical-data-reporting/access-cdr-data). US federal data | Manufacture-Import and Nationally Aggregated files, rows for CAS 576-26-1 and 95-48-7. Volumes in pounds, 1 lb = 0.45359237 kg |
| 3 | OECD, [SIDS initial assessment report, m-/p-cresol](https://hpvchemicals.oecd.org/ui/handler.axd?id=e3cf1d97-51fe-416b-b577-37e200a0fcab), UNEP Publications | Sections on exposure and general information, PDF pp. 6, 8 and 9 |
| 4 | Union Rheinische Braunkohlen Kraftstoff, [US 4,400,557](https://patentimages.storage.googleapis.com/pdfs/US4400557.pdf), Process for the o-substitution of phenols, 1983 | Cols. 1–4, Examples 1–9 |
| 5 | BASF, [US 4,696,996](https://patentimages.storage.googleapis.com/pdfs/US4696996.pdf), polyphenylene ether preparation | 2:12–20 |
| 6 | Conoco, [US 4,283,574](https://patentimages.storage.googleapis.com/pdfs/US4283574.pdf), Process for the synthesis of 2,6-xylenol and 2,3,6-trimethylphenol, filed 1980 | Whole text, Examples 1–4 |
| 7 | [JP H05-286880 A](https://patents.google.com/patent/JPH05286880A/en), Method for producing ortho-methylated phenol compound, 1993 | Machine translation, paragraphs 0001–0031 |
| 8 | Atul Limited, [Form I, proposed expansion at Ankleshwar](https://environmentclearance.nic.in/writereaddata/formB/MODIEC/011020197J940Q6KF1.pdf), filed with the Indian environment ministry | Capacity table, PDF p. 14; cresol process, PDF pp. 18–20 |
| 9 | H. Kaminaka and I. Dohgane, [Make Cresols from Propylene](https://doi.org/10.5059/yukigoseikyokaishi.57.429), Journal of Synthetic Organic Chemistry, Japan 57 (1999) 429 | Abstract only |
| 10 | CHEManager, [LANXESS cresol expansion at Leverkusen](https://chemanager-online.com/de/news/lanxess-kresol-produktion-in-leverkusen-erfolgreich-ausgebaut), 15 November 2013 (German) | Whole notice |
| 11 | Zaozhuang Zhenxing New Materials, [environmental impact form for a cresol and xylenol refining project](https://www.sdcoke.com/uploadfile/2023/0711/20230711043839396.pdf), published July 2023 (Chinese) | Project description, PDF pp. 22–23; process and balances, PDF pp. 37–47 |
| 12 | Lianhe Ratings, [rating report for China National Chemical Corporation's sixth medium-term note of 2020](https://www.chinamoney.com.cn/dqs/cm-s-notice-query/fileDownLoad.do?mode=open&contentId=1586760&priority=0) (Chinese) | Table 9, projects under construction, PDF p. 27 |
| 13 | ChemChina, [Nantong Xingchen's new PPE plant](https://www.chemchina.com/zghgen/news/ases/2024/10/I1294347092247969792.html), 12 August 2020 | Whole notice |
| 14 | Asahi Kasei, [US 4,517,389](https://patentimages.storage.googleapis.com/pdfs/US4517389.pdf), Process for methylating the ortho position of a phenol, 1985 | 4:55–68; formulae 9:24–50; Examples 1–19 with Tables 1, 4 and 5 |
| 15 | W. Żukowski et al., [Selective phenol methylation to 2,6-dimethylphenol in a fluidized bed of iron-chromium mixed oxide catalyst with o-cresol circulation](https://doi.org/10.1186/s13065-014-0051-6), Chemistry Central Journal 8 (2014) 51, CC BY 4.0 | Whole text; figures read only through the text |
| 16 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, MIT licence | Atomic masses. `Hfg` in kJ/mol at 298 K. Method `CRC`: phenol −96.4, 2,6-xylenol −162.1. Method `ATCT_G`: methanol −200.7, water −241.8, CO −110.5, CO2 −393.5. The underlying tables were not read |
| 17 | [Regulation (EC) No 1272/2008](https://eur-lex.europa.eu/eli/reg/2008/1272/oj), Annex VI, as listed by [PubChem, CID 11335](https://pubchem.ncbi.nlm.nih.gov/compound/11335#section=GHS-Classification) | Hazard statements H301, H311, H314 and H411, read through PubChem |
| 18 | 29 CFR 1910.1000, [2023 edition](https://www.govinfo.gov/content/pkg/CFR-2023-title29-vol6/xml/CFR-2023-title29-vol6-sec1910-1000.xml) | Table Z-1, four entries |
| 19 | This library: the process folders and `coverage.yaml` entries named above | December 2026 |

**Not read for this brief:** Ullmann, Cresols and Xylenols and Tar and Pitch (leads from the issue; no value from them is used). An SI Group expansion notice and the US toxicological profile for cresols refused access, so nothing is taken from them.
