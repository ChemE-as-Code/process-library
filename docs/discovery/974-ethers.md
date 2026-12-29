# Ethers: ethylene glycol monobutyl ether (2-butoxyethanol)

[Issue #974](https://github.com/ChemE-as-Code/process-library/issues/974) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** Calculation maturity is not assessed and no process ID is reserved.

**Recommendation: model 2-butoxyethanol (EB, "butyl glycol") from ethylene oxide (EO) and n-butanol, with a
dissolved alkali catalyst.** Both feeds are already library products. The product cannot be made alone: in the
reference run, each tonne of EB comes with 402 kg of the diethylene ether (DB) and 213 kg of heavier ethers. **The
butanol excess sets this split, and it also sets the heat needed to recover the butanol.** Two US sites report making
all three ethers today. Plant energy use, the catalyst outlet and the sales limits are the main gaps.

Numbers in brackets refer to the [source register](#source-register). Patents are cited by column and line, so
[2, 7:32–37] means column 7, lines 32 to 37. **ASSUMED** marks our own choices, *calculated* marks our arithmetic,
and **OPEN** marks what we could not source. Tonnes are metric.

## Which ether

| Member of the class | In the library | US supply in 2023 [1] | Decision |
| --- | --- | --- | --- |
| **EB**, CAS 111-76-2 | Screening estimate only | 181–249 kt | **Selected.** Largest supply of the uncovered members, both feeds in the library |
| DB, CAS 112-34-5 | None found | 45–113 kt | Co-product of EB |
| Triethylene glycol butyl ether (TB), CAS 143-22-6 | None found | 18–25 kt | Co-product of EB |
| Diisopropyl ether | By-product in `isopropanol-1` | 18–25 kt | Leave with isopropanol (#1129) |
| Diethyl ether | By-product in `ethanol-1` | 1.8–2.5 kt | Small. Better as an add-on to `ethanol-1` |
| Dimethyl ether | `dimethyl-ether-1` | – | Covered |
| Propylene glycol methyl ether | `propylene-glycol-methyl-ether-1` | – | Covered. Closest template for this process |
| Methyl, ethyl and amyl tertiary ethers | `mtbe-1`; [ETBE brief](1647-etbe-and-tert-amyl-ethers.md) | – | Covered by a process and a brief |
| Vinyl ethers and their polymers | [Vinyl ethers](1711-vinyl-ethers.md); [polymers](1678-poly-vinyl-ethers.md) | – | Covered by briefs |

Supply means domestic manufacture plus imports [1, dictionary p. 2], so it is not US production. EPA publishes ranges
in pounds; the tonnes are *calculated*.

## Product and use

| Item | Reference case | Basis |
| --- | --- | --- |
| Product | EB, distilled liquid | – |
| Purity | Above 99 wt% | BASF's safety data sheet for its commercial grade [6, section 3] |
| Water, acidity, colour and peroxide limits | **OPEN** | No sales specification was read |
| Use | Solvent, mostly in paints and coatings | The most common industrial function and sector reported to EPA [1, industrial use file] |
| **Functional unit** | **1 t of EB contained in the product** | With its co-products listed separately |

## Routes and demonstrated scale

| Route | Evidence | Decision |
| --- | --- | --- |
| **EO and n-butanol, dissolved alkali catalyst** | Commercial, see below. An alkali hydroxide or amine is named as the usual catalyst [4, 1:15–18] | **Reference** |
| Same, on a strongly basic resin | 100 cm³ bed, stable for one month at 80 °C [4, 7:1–12]. Larger scale **OPEN** | Variant. More EB, no dissolved alkali |
| Same, on a magnesium-loaded acidic resin | Laboratory tube of 116 ml [2, 6:29–34 and 7:6–18]. Larger scale **OPEN** | Variant. Highest EB share here |
| Same, with dissolved metal sulfonates | 5 L pipe reactor [5, Examples 1–4]. Larger scale **OPEN** | Not selected |
| Two stages, with EB returned to react with more EO | Patent example with methanol [3, 5:20 to 6:29]. Scale with butanol **OPEN** | Variant if more DB is wanted |
| Ethylene chlorohydrin or glycol, caustic soda and dibutyl sulfate | Named as the lesser route [7, p. 10]. Scale **OPEN** | Rejected |

**Scale of the reference reaction**

- **Seadrift, Texas (Union Carbide, a Dow company):** reports manufacture of EB, DB and TB in 2023 [1]. Dow announced
  a 15 % expansion there in 2012 [8]. Tonnage **OPEN**.
- **Bayport, Texas:** the Equistar site also reports manufacture of all three [1]. INEOS agreed to buy it in December
  2023 and gave its glycol ether plant as 165 kt/a [9]. The split between products is **OPEN**.
- **Europe:** four plants supplied data for an industry profile with reference year 2018, one of them importing from
  the US. BASF, Eastman, INEOS Oxide and Sasol took part [7, pp. 6, 12, 15].

The profile calls the reaction of EO with butanol by far the dominant method [7, pp. 10–11]. Deployment of the
**reaction** can therefore be recorded as **verified, commercial**. No source read here says which catalyst or
reactor any of these sites uses. That part remains **OPEN**.

**Proposed size:** 100 kt/a of EB in 8,000 h (ASSUMED). With co-products this is about 165 kt/a (*calculated*), the
same as the Bayport figure.

## How the product split depends on conditions

Shares are by weight of the three ether groups, *calculated* from the printed analyses. The last column shows how much
of the EO fed is found again in the printed products, a test of each data set.

| Catalyst | Butanol : EO, mol | Conditions | EB | DB | Heavier | EO found |
| --- | ---: | --- | ---: | ---: | ---: | ---: |
| **0.05 % KOH, the reference** [2, Table I, run 20] | 3.1 | 180 °C, 2 h, 7 ml tube | 62 % | 25 % | 13 % | 99.6 % |
| 0.02 % KOH [2, 7:32–37] | 3.4 | 190 °C, 3 h | 67 % | 25 % | 7 % | 88 % |
| 100 ppm NaOH [4, 8:47–58 and Table 2-2] | 2.6 | 100 °C | 61 % | 26 % | 13 % | 98 % |
| Basic resin [4, 7:1–9 and Table 2-2] | 2.6 | 80 °C, 30 min | 72 % | 23 % | 5 % | 98 % |
| Magnesium resin [2, 7:8–18] | 3.4 | 100 °C, 60 min | 91 % | 8 % | 1 % | 83 % |

- **Run 20 is the reference** because it is an alkali run whose balance nearly closes. It is a small sealed batch, not
  plant data. The NaOH run, from another company, gives almost the same split.
- **Magnesium resin looks best, but 17 % of its EO is missing.** The patent says its analysis cannot see the heaviest
  products and suggests an EO balance to estimate them [2, 8:20–25]. Unreacted EO is the other possible cause.
- **Check against the market:** the US supply ranges give 0.18–0.63 t of DB and 0.07–0.14 t of TB per tonne of EB
  (*calculated* from [1]). The reference gives 0.40 of DB, inside the range, and 0.21 of heavier ethers, above it. The
  heavier group also holds tetra- and pentaethylene ethers, and trade shifts these ranges, so this is a weak check.

## Plant boundary

| Section | Reference case | Sources and range |
| --- | --- | --- |
| Feed gate | EO from `ethylene-oxide-1`, n-butanol from `oxo-butanols-1`, KOH. EO stays under nitrogen | Library products |
| Feed drying | Keep water out of the butanol. Method and limit **OPEN** | Water turns EO into glycol, see the balance |
| Reactor | Liquid-filled tube with cooling, 3.1 mol butanol per mol EO, 180 °C, 2 h | Run 20. Patent range for a first stage: 3–20 mol/mol, 70–220 °C, 10–50 kg/cm², 10–240 min [3, 3:47–53] |
| Pressure | 30 kg/cm², ASSUMED from the methanol example [3, 5:30–31] | High enough to keep EO dissolved; to be checked by vapour–liquid equilibrium |
| Butanol recovery | Two evaporators in series, then a column. Butanol returns to the reactor | [3, 4:50–63] |
| EB column | Vacuum, EB overhead | 25 plates, 200 mmHg and reflux 0.5 for the methyl ether [3, 6:9–12]. For EB **OPEN** |
| DB column | Vacuum, DB overhead | A further column is named, without conditions [3, 6:27–29] |
| Bottoms | Heavier ethers with the spent catalyst | Outlet **OPEN**. A dissolved alkali is generally hard to remove [4, 1:39–41] |

**Outside:** making EO, butanol and KOH; esterifying EB to its acetate; blending; transport and solvent use.

**Outlets:** EB, DB, heavier ethers with catalyst, a small glycol stream, vents and any butanol purge. Glycol was
measured, but where it leaves the columns is **OPEN**.

## Balance per tonne of EB

**Method.** The four product masses come from run 20: 21.2 % EB, 8.53 % DB, 4.52 % heavier ethers and 0.69 % glycols
[2, Table I], each multiplied by 1,000 / 21.2. The feeds follow from the reaction equations:

- C₄H₁₀O + *n* C₂H₄O → C₄H₉(OC₂H₄)ₙOH, with *n* = 1 for EB, 2 for DB and 3 for TB
- C₂H₄O + H₂O → C₂H₆O₂ (glycol)

Heavier ethers are counted as TB and glycols as monoethylene glycol (both ASSUMED). Molar masses are from [10].

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| EO | 751.0 | **EB** | 1,000.0 |
| n-Butanol, fresh | 887.7 | DB | 402.4 |
| Water, with the feeds | 9.4 | Heavier ethers | 213.2 |
| KOH | 2.4 | Glycols | 32.5 |
| | | KOH, as potassium in the bottoms | 2.4 |
| **Total** | **1,650.5** | **Total** | **1,650.5** |

**Closure residual: 0.0 kg**, by construction, because the feeds are derived from the products. The measured feeds
give a real test:

| Item, per tonne of EB | From products, kg | Measured in run 20, kg | Difference |
| --- | ---: | ---: | ---: |
| EO reacted | 751.0 | 754.2 | 0.4 % |
| Butanol reacted | 887.7 | 900.9 | 1.5 % |

- **Recycle:** 3,061 kg of unreacted butanol per tonne of EB, more than three times the fresh feed.
- **Only half of the EO ends up in EB** (49.6 %, *calculated*).
- **Water matters.** The glycol implies about 0.2 % water in the reactor feed. This is inferred, since the patent
  reports none. Dry butanol would save up to 23 kg of EO per tonne.
- **Not included:** EO and butanol losses in vents, purge and off-spec product, and any acid for the catalyst. All **OPEN**.

## Heat

| Item, per tonne of EB | GJ | Basis |
| --- | ---: | --- |
| Heat released by the reaction | −1.57 | *Calculated*: 17.05 kmol of EO at 92 kJ/mol |
| Evaporating the recycled butanol once | 1.79 | *Calculated*: 3,061 kg at 43.29 kJ/mol, at its normal boiling point [11] |
| Evaporating the EB once | 0.48 | *Calculated*: 56.59 kJ/mol, a value for 25 °C [11] |
| Reflux, preheating, DB column, heat losses, pumps | – | **OPEN** |

The value of 92 kJ/mol is the one chosen in `fatty-alcohol-ethoxylates-1` (its `DESIGN.md`, heat of reaction row).
The same row lists 113 kJ/mol for a short-chain alcohol, which would give 1.96 GJ.

- **The reaction heat is close to the butanol duty.** It is 88 % as large (*calculated*). How much can be used is
  **OPEN**, and depends on running the evaporators cooler than the reactor.
- **The reactor needs cooling, or EO added in steps.** Without cooling, the reference feed would warm by about 111 K,
  or 95–134 K for a heat capacity of 3.5–2.5 kJ/(kg K) (*calculated*, 3.0 ASSUMED).
- **Check:** at 6 mol butanol per mol EO the same method gives 63 K. An uncooled 5 L pipe reactor went from 140 to
  210 °C, or 70 K [5, Example 1].

**The trade-off to model:** more butanol gives more EB and a safer temperature rise, but costs more steam.

## Library links

Checked on 29 December 2026.

| Entry | Relation |
| --- | --- |
| `ethylene-oxide-1` | Feed. 75 kt/a needed at the proposed size, 47 % of its 160 kt/a. `coverage.yaml` already foresees glycol ethers as a user |
| `oxo-butanols-1` | Feed. 89 kt/a needed, 89 % of its 100 kt/a, so the proposed size is large for the library |
| `potassium-hydroxide-1` | Catalyst |
| `propylene-glycol-methyl-ether-1` | Same type of plant: alkali catalyst, alcohol recycle, vacuum columns. Reuse its structure |
| `fatty-alcohol-ethoxylates-1` | A design brief. Same EO chemistry and hazards, but a batch process |
| `ethylene-glycol-monobutyl-ether` in `lci/open/chemicals-organics-b3.yaml` | The current dataset. A process from this brief could replace it |
| `glycol-ethers-mixed-p-and-e-series` in the same file | Half of this mix is EB, by the same assumptions |
| `chemicals/chemicals.yaml` | No entry for EB, DB or TB was found. A process would need them |

**The current dataset is likely to need revision.** It takes 0.373 kg of EO per kg, the amount in pure EB, and assumes
about 10 % of heavier ethers. The reference run has 38 %. Its 0.8 kWh of steam heat per kg is ASSUMED. Evaporating
butanol and EB once takes 0.63 kWh per kg of EB (*calculated*), before reflux and without heat recovery.

**Allocation is a decision for a maintainer.** Sharing all feeds by mass over the three ethers would charge 0.465 kg
of EO to each kg of EB, 25 % more than the pure amount (*calculated*). The European profile avoids the question by
reporting 1 kg of mixed ethers [7, p. 9].

## Hazards

**Not assessed.** Points a later design must study:

- **EO.** OSHA limits workplace air to 1 ppm over 8 hours [12]. Holding 5,000 lb (2.27 t) or more in a process brings it
  under the US process safety rule [13]. At the proposed size, the plant uses about 9.4 t/h (*calculated*).
- **Runaway reaction.** Unreacted EO can build up after a cold start or loss of catalyst, and then react at once.
  See the safety notes in `fatty-alcohol-ethoxylates-1`.
- **EB.** OSHA limits workplace air to 50 ppm and marks it as absorbed through the skin [14, Table Z-1]. It can form
  peroxides in air, so it is stored without oxygen and at 35 °C or below [6, section 7].

## Open points

1. Catalyst, temperature and butanol ratio at a running plant, with its product split.
2. The heavier ethers: saleable quality, and where the potassium goes.
3. Vapour–liquid data for butanol, EB and DB, then column pressures and steam use.
4. Water limit for the butanol, and the drying step.
5. Sales limits for EB and DB.
6. A real energy figure per tonne.

**Priority: keep P3.** The route is commercial, both feeds exist in the library and the balance is well supported.
Points 1 to 3 come first.

## Source register

Read on 29 December 2026. Only facts were taken, restated in our own words. No text, table or figure is copied.

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | US EPA, [2024 Chemical Data Reporting, public files](https://www.epa.gov/chemical-data-reporting/access-cdr-data) and the data dictionary in the same download | Supply, sites, uses | US government data |
| 2 | [US 4,360,698](https://patents.google.com/patent/US4360698A/en), *Process for making glycol ethers utilizing a heterogeneous catalyst*, 1982 | Reference run, resin run | US patent, facts only |
| 3 | [US 3,935,279](https://patents.google.com/patent/US3935279A/en), *Process for the production of glycol ethers*, 1976. Its worked example uses methanol, not butanol | Plant layout, condition ranges | US patent, facts only |
| 4 | [US 5,945,568](https://patents.google.com/patent/US5945568A/en), *Method for producing a glycol ether*, 1999 | NaOH and basic resin runs | US patent, facts only |
| 5 | [CN 101337864 A](https://patents.google.com/patent/CN101337864A/en), continuous pipe reaction for EB. Read in Chinese with the machine translation; cited by example | Temperature rise check | No open licence found, facts only |
| 6 | BASF, [safety data sheet Butylglycol](https://download.basf.com/p1/000000000030034845_SDS_GEN_TH/en_TH/BUTYLGLYCOL_000000000030034845_SDS_GEN_TH_en_10-0.pdf), version 13.0, 29 May 2025 | Purity, storage | No open licence found, facts only |
| 7 | Sphera for the Oxygenated Solvents Producers Association, [Eco-profile of n-butanol, butyl glycol ethers and acetone](https://www.esig.org/wp-content/uploads/2021/12/Eco-profile_OSPA_after-review_22.11.2021.pdf), November 2021. PDF page numbers | European plants, routes, functional unit | No open licence found, facts only. No impact results used |
| 8 | Paint & Coatings Industry, [Dow Oxygenated Solvents Plans Expansion at Texas Facility](https://www.pcimag.com/articles/96201-dow-oxygenated-solvents-plans-expansion-at-texas-facility), 14 March 2012 | Seadrift | Facts only |
| 9 | INEOS, [Bayport acquisition announcement](https://www.ineos.com/news/shared-news/ineos-announces-the-acquisition-of-the-lyondellbasell-ethylene-oxide-and-derivatives-business-and-production-facility-at-bayport-texas-for-usd700-million/), 8 December 2023 | Bayport capacity | Facts only |
| 10 | [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, `search_chemical` | Molar masses | MIT |
| 11 | NIST Chemistry WebBook, [n-butanol](https://webbook.nist.gov/cgi/cbook.cgi?ID=C71363&Units=SI&Mask=4) and [2-butoxyethanol](https://webbook.nist.gov/cgi/cbook.cgi?ID=C111762&Units=SI&Mask=4), both citing Majer and Svoboda, 1985 (not read) | Heats of vaporisation | Two single values, facts only |
| 12 | [29 CFR 1910.1047](https://www.ecfr.gov/current/title-29/section-1910.1047), paragraph (c)(1) | EO exposure limit | US regulation |
| 13 | [29 CFR 1910.119](https://www.ecfr.gov/current/title-29/section-1910.119), Appendix A | EO threshold quantity | US regulation |
| 14 | [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000), Table Z-1 | EB exposure limit | US regulation |

**Not used:** the C&EN article linked in the issue, on a Dutch glycol ethers plant, refused access, so nothing here rests
on it. The Ullmann and Kirk-Othmer chapters and the EU reference document on large volume organic chemicals were not
read.
