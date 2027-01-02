---
stage: design-brief/v1
issue: 1032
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
    document: 1032-hydrides.md
    issue: 1032
    author: claude
  sha256: 161764e2dedf83f1c54a3b05a43af8c5b95e054da2f8b674aa241fb12b1c0a03
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product sets 1,000 kg of contained NaBH4 in 8,333 kg of solution. Plant size is deliberately
          not set.
      feeds:
        state: present
        evidence: Boundary and the reference case give 2,531 kg sodium, 111 kg hydrogen, 1,702 kg boric
          acid and quench water, with methanol and oil make-up.
      product_grade_state:
        state: present
        evidence: Product is an aqueous solution with 12% NaBH4, 39.2% NaOH and 0.6% borate as NaBO2,
          within the UN3320 limits.
      route:
        state: present
        evidence: Routes selects sodium hydride with trimethyl borate in mineral oil over four alternatives.
      boundary:
        state: present
        evidence: Boundary includes hydride, ester, borohydride, quench, oil and methanol recovery. Sodium
          electrolysis, powder drying and dithionite are outside.
      assumptions:
        state: present
        evidence: Basis assumes stoichiometric hydride, 1% handling losses and 10 kg oil loss, and applies
          a 97% yield measured on solid product.
      comparison:
        state: present
        evidence: Checks compares the 97% yield with 95.6% in another patent and 92% from the same patent's
          example. Energy adds a producer chart.
      target:
        state: present
        evidence: Next deliverable is a block flow diagram with a stream register for the solution case,
          then column simulation.
    consistency:
      confirmed: true
      evidence: Recomputed ester (27.25 kmol), sodium, hydrogen, boric acid, NaOH (3,270 kg), water (3,980
        kg), totals near 9,892 kg, 39.2% NaOH, reaction heat (-9.8 GJ/t) and 25 MWh for sodium. All agree.
        At the 92% yield case the solution would exceed the 40% NaOH limit, which the brief reports.
    sources:
      confirmed: false
      evidence: 'Confirmed by reading: 2 (UN3320 at 12% and 40%, all transport classes), 3 (dithionite
        reaction, 1–2% borate), 4 (commercial outline), 5 (95.6% yield, quench hazard), 7, 8, 9 (commercial
        since 1955, Dow on two continents), 12, 13 (over 97%, 896 parts ester to 300 parts product, oil
        charge), 14 (1:1 azeotrope), 15 (NaOH ratio), 17 (chart readings, NaOH as waste), 18, 19 (all
        six formation enthalpies), 20 (10 kWh/kg, 6–7 V, 80%) and 21 to 24. The linked pages for 16 carry
        no property values, so the methanol heat is unchecked. Unreachable: 1 (robots rule), 6 (empty
        page), 11 (browser check). The page for 10 shows only the citation, not the abstract.'
    open:
    - 'Sources not reached: 1 (USGS yearbook, excluded by a robots rule; carries the 12% in 40% product
      strength and the Elma and Delfzijl sites), 6 (ICIS, empty page; carries the 1998 sodium hydride
      expansion), 10 (only the citation is shown; carries the cost claim for sodium aluminium hydride)
      and 11 (PubChem, browser check; carries the US volume ranges for 2020 to 2023). Needed: read each
      from an accessible copy, 1 first because it defines the sold solution. The 12% and 40% limits themselves
      are confirmed in source 2.'
    - The author and this findings run are both Claude. Obtain independent review from another agent kind
      before acceptance.
    deferred:
    - Model sodium metal (#1241) first, as the brief recommends, so that the largest input does not rest
      on an estimate.
    - Yield and sodium excess in a current plant. A 92% yield would push the solution past the UN3320
      limit, so carry it as a case. The boric acid dataset and the rule for the 3.3 t of NaOH are needed
      before an inventory.
    - Ester and methanol separation duty, plant capacity and the quench hazard review.
---
# Hydrides: sodium borohydride in caustic soda solution

[Issue #1032](https://github.com/ChemE-as-Code/process-library/issues/1032) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · priority P3

**Proposed brief, unreviewed.** Discovery only: no process ID is reserved and calculation maturity is not assessed.

**Recommendation: model sodium borohydride (NaBH₄) sold as a 12% solution in caustic soda, made from sodium metal,
hydrogen and boric acid.** Sodium hydride is made and used up inside the same plant.

- **Sodium decides the footprint.** One tonne of NaBH₄ needs about **2.5 t of sodium metal**, and only a quarter of it ends
  up in the borohydride. Making that sodium takes about 25 MWh of electricity (*calculated*).
- **The rest of the sodium becomes caustic soda,** about 3.3 t per tonne of NaBH₄. This is close to the amount the
  commercial solution contains, so the co-product leaves with the product.
- **Methanol goes round in a loop.** Boric acid is the only boron feed.
- **Main gaps:** the energy use of the borohydride plant itself, plant capacities, and a sodium metal process in the library.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated* our
own arithmetic, and **OPEN** what we could not source. Tonnes are metric. US patents are cited as column:line.

## Product

| Item | Reference case | Basis |
| --- | --- | --- |
| Product | NaBH₄ dissolved in water with caustic soda (NaOH) | "Borol" was 12% NaBH₄ in 40% caustic soda [1, PDF p. 5] |
| NaBH₄ | 12% by mass | Upper limit of the transport entry UN3320 [2] |
| NaOH | 39.2% by mass, *calculated* below | UN3320 allows at most 40% [2] |
| Sodium borate | 0.6% by mass as NaBO₂, *calculated* below | A 1976 patent reports 1–2% sodium borate in commercial solutions [3, 1:18–19] |
| Important use | Making sodium dithionite at pulp mills, to brighten groundwood pulp | [3, 1:20–28] |
| **Functional unit** | **1,000 kg of contained NaBH₄, in 8,333 kg of solution at the plant gate** | The NaOH is reported beside it, not counted as product |

**Always state the basis.** A tonne of solution holds only 120 kg of NaBH₄. A current producer specification is **OPEN**.

**Variant: dry powder.** It needs solvent extraction, evaporation, crystallisation and drying after the solution
[4, 2:10–14], and the caustic soda then stays behind as a separate stream.

### Why this product

- **It has the clearest sources.** Route, yield, work-up and solution strength are all public.
- **It covers sodium hydride too.** The plant makes the hydride on site in mineral oil [4, 1:53–56].
- **It has a large outlet** in the open dithionite candidate [#1248](https://github.com/ChemE-as-Code/process-library/issues/1248).

## Other commercial hydrides

| Hydride | Route | Demonstrated scale | Own issue? |
| --- | --- | --- | --- |
| **Sodium hydride, dispersion in oil** | Hydrogen and sodium dispersed in mineral oil at 200–350 °C [5, 1:64 to 2:3] | Morton doubled a merchant plant at Delfzijl, Netherlands, in 1998 without giving its capacity [6]. Tonnage **OPEN** | No. Sell it as a variant of the first block here |
| **Lithium aluminium hydride** | Lithium hydride and aluminium chloride in diethyl ether, lithium chloride filtered off [7, 5:30–60] | Patent batch with 100 g of aluminium chloride [7, 5:42–45]. Industrial tonnage **OPEN** | **Yes.** Different feeds, an ether solvent and a lithium chloride by-product |
| **Calcium hydride** | Calcium chloride, sodium and hydrogen at 420–600 °C [8, 1:63–78]. | Patent batch with 448 g of calcium chloride [8, 2:35–39]. Industrial tonnage **OPEN** | Not until a plant scale is sourced |
| Sodium aluminium hydride | Sodium, aluminium and hydrogen [9, PDF p. 16] | Large-scale production was called cost-competitive in 2007 [10]. Tonnage **OPEN** | Only with its use in silane, see the [silane brief](1696-monosilane-disilane.md) |
| Potassium borohydride | Sodium borohydride solution and potassium hydroxide; the product precipitates [5, 4:31–52] | Patent batch of 66 g [5, 4:48]. Industrial tonnage **OPEN** | No. A small step after this process |
| Titanium hydride | Not reviewed | **OPEN** | Decide with powder metallurgy, [#1220](https://github.com/ChemE-as-Code/process-library/issues/1220) |

No issue was opened. Diisobutylaluminium hydride belongs with the aluminium alkyls in
[#1432](https://github.com/ChemE-as-Code/process-library/issues/1432).

## Routes to sodium borohydride

| Route | Demonstrated scale | Decision |
| --- | --- | --- |
| **Sodium hydride and trimethyl borate in mineral oil** (Schlesinger) | Commercial since 1955 and still the main process in 2010. Dow, then the largest producer, ran it in the United States and Europe [9, PDF p. 16] | **Reference** |
| Borax, silica, sodium and hydrogen (Bayer) | Listed among routes commercialised "to varying degrees of success" [9, PDF p. 16]. Tonnage **OPEN** | Not selected. It also needs 4 mol of sodium per mole, and leaves sodium silicate [4, 2:19–32] |
| Sodium aluminium hydride and a borate ester | Same list [9, PDF p. 16]. Tonnage **OPEN** | Not selected. Needs another hydride plant first |
| Diborane and a sodium base | Sodium hydride with boranes is on the same list [9, PDF p. 16] | Not selected. Adds diborane, a hazardous intermediate |
| Electrolysis or other metals | Research for hydrogen storage [9, PDF pp. 22–23] | Not selected. No plant found |

**Why the reference route:** it is the only one with evidence of long commercial use at several sites, a published yield and
a documented work-up.

### Scale

- **United States:** 8.5 to 25 million lb a year in each of 2020–2022, and 1 to 8.5 million lb in 2023, reported to EPA [11].
  That is 3,900–11,300 t and 450–3,900 t (*calculated*). Whether solution is counted as pure NaBH₄ is **OPEN**.
- **Elma, Washington:** made both the solution and the dry product in 1995 [1, PDF p. 3].
- **Delfzijl, Netherlands:** a 40% increase in solution capacity was planned in 1995 [1, PDF p. 5].
- **Äetsä, Finland:** Kemira decided to more than double its drying capacity [12]. The source does not name the route.
- **Capacity of any single plant is OPEN,** so this brief sets no plant size.

## Boundary and process chain

| | Content |
| --- | --- |
| **In** | Sodium metal, hydrogen, boric acid, water, make-up methanol and mineral oil, nitrogen, heat, electricity |
| **Inside** | Sodium melting, hydride reactor, borate ester plant, borohydride reactor, quench, oil separation, methanol recovery, solution storage |
| **Out** | Product solution, reaction water, hydrogen vent, sodium residues, oil and methanol losses |
| **Outside** | Sodium electrolysis, boric acid and hydrogen production, drying to powder, dithionite production |

The ester plant is inside because it closes the methanol loop.

| Step | What happens | Known conditions |
| --- | --- | --- |
| 1. Hydride | 2 Na + H₂ → 2 NaH, sodium dispersed in white mineral oil | 300 °C, 25–150 psig, 1 h [13, 6:37–43] |
| 2. Borate ester | H₃BO₃ + 3 CH₃OH → B(OCH₃)₃ + 3 H₂O | The ester distils with methanol, about 1:1 by moles [14, 1:13–17]. How a borohydride plant splits this mixture is **OPEN** |
| 3. Borohydride | 4 NaH + B(OCH₃)₃ → NaBH₄ + 3 NaOCH₃ | Ester vapour fed for ½ h, then held 4 h under the conditions of step 1 [13, 6:43–46]. Another patent prefers 250–260 °C [5, 2:29–33] |
| 4. Quench | Water dissolves the solids and turns sodium methoxide into NaOH and methanol. Leftover hydride gives hydrogen | [15, 1:29–37] |
| 5. Oil separation | The water phase separates from the oil | [15, 1:29–32]. Oil return to step 1 is **ASSUMED**; a related patent recycles its oil [13, 6:48–49] |
| 6. Methanol recovery | Distillation leaves the product solution | [4, 2:4–9]. Return to step 2 is **ASSUMED** |

**Whole plant:** 4 Na + 2 H₂ + H₃BO₃ → NaBH₄ + 3 NaOH. The methanol cancels, and so does the water: step 4 uses as much
as step 2 makes.

## Balance per tonne of sodium borohydride

### Basis

Molar masses in g/mol are NaBH₄ 37.833, Na 22.990, H₂ 2.016, H₃BO₃ 61.833, B(OCH₃)₃ 103.913, CH₃OH 32.042, H₂O 18.015,
NaOH 39.997 and NaB(OH)₄ 101.830 [16].

| Input | Value | Source |
| --- | ---: | --- |
| Yield of NaBH₄ on borate ester | 97% | "Greater than 97%" on boron for many runs [13, 6:69–73]. That process recovers solid by ether extraction; using the figure for the solution is **ASSUMED** |
| Sodium hydride per mole of ester | 4.00 | Stoichiometric feed is reported to work [5, 3:37–41]; using it is **ASSUMED** |
| Unreacted ester and hydride | All react with water in the quench, to NaB(OH)₄, NaOH, methanol and hydrogen | **ASSUMED** |
| Handling loss of sodium, hydrogen, boric acid and methanol | 1% each. For methanol, 1% of the loop | **ASSUMED** |
| Mineral oil loss | 10 kg | **ASSUMED** |

### Arithmetic

- **NaBH₄:** 1,000 / 37.833 = 26.43 kmol.
- **Borate ester:** 26.43 / 0.97 = 27.25 kmol = 2,832 kg, made and used inside the plant.
- **Sodium reacted:** 4 × 27.25 = 109.0 kmol = 2,505.9 kg. With 1% loss, 2,505.9 / 0.99 = **2,531 kg**.
- **Hydrogen reacted:** 109.0 / 2 = 54.5 kmol = 109.9 kg. With loss, **111 kg**.
- **Boric acid:** 27.25 kmol = 1,684.9 kg. With loss, **1,702 kg**.
- **Methanol loop:** 3 × 27.25 = 81.75 kmol = 2,619 kg, of which 26 kg is lost.
- **Unreacted ester:** 27.25 − 26.43 = 0.817 kmol, which leaves four times as much hydride, 3.27 kmol.
- **NaOH:** 3 × 26.43 + 3.27 − 0.82 = 81.75 kmol = **3,270 kg**.
- **Water used in the quench reactions:** 3 × 26.43 + 3.27 + 3 × 0.817 = 85.0 kmol = 1,532 kg.
- **Water left in the solution:** 8,333.3 − 1,000 − 3,269.7 − 83.2 = 3,980 kg.

### Reference case

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Sodium | 2,531.2 | **NaBH₄ in solution** | **1,000.0** |
| Hydrogen | 111.0 | NaOH in solution | 3,269.7 |
| Boric acid | 1,702.0 | NaB(OH)₄ in solution | 83.2 |
| Quench water | 5,512.0 | Water in solution | 3,980.4 |
| Methanol make-up | 26.2 | Water from the ester plant | 1,472.7 |
| Mineral oil make-up | 10.0 | Hydrogen from the quench | 6.6 |
| | | Lost sodium | 25.3 |
| | | Lost hydrogen | 1.1 |
| | | Lost boric acid | 17.0 |
| | | Lost methanol | 26.2 |
| | | Lost oil | 10.0 |
| **Total** | **9,892.4** | **Total** | **9,892.2** |

- **Residual: 0.0 kg before rounding.** The shown rows differ by 0.2 kg because each is rounded. Water in the solution is
  found by difference, so this checks the arithmetic, not a plant.
- **Circulating oil:** about 16 t per tonne of NaBH₄ (*calculated* from 4,810 parts of oil and 300 parts of product
  [13, 6:38 and 6:51]). An oil loss of 1% of that flow would be 160 kg, so the assumed 10 kg needs plant data.
- **Water could be reused.** The ester plant's 1,473 kg could supply part of the quench. Its purity is **OPEN**.

### Checks

- **The NaOH closes on its own.** The solution comes out at 39.2% NaOH with no caustic soda added, just inside the 40% limit
  [2]. A Metal Hydrides patent says the same: after the quench, the ratio of NaOH to NaBH₄ is about that of a solution
  saturated with both [15, 2:36–43].
- **Yield.** A laboratory run in oil gave 95.6% on the ester [5, 4:26–29].
- **The 97% source is not consistent.** Its own example charges 896 parts of ester and reports 300 parts of NaBH₄
  [13, 6:43–51], which is 92% (*calculated*). It also charges 4.29 mol of sodium per mole of ester, not 4.00.

| Case, *calculated* | Sodium, kg | Boric acid, kg | NaOH in 8,333 kg of solution |
| --- | ---: | ---: | ---: |
| 100% yield, no losses | 2,431 | 1,634 | 38.1% |
| **Reference: 97%, 1% losses** | **2,531** | **1,702** | **39.2%** |
| 95.6%, 1% losses | 2,568 | 1,727 | 39.8% |
| 92%, 1% losses | 2,669 | 1,794 | 41.4%, above the UN3320 limit |

## Is the caustic soda a product or a waste?

This choice matters more than the yield, because three quarters of the sodium goes there.

- **At a pulp mill it is useful.** NaBH₄ + 8 NaOH + 8 SO₂ → 4 Na₂S₂O₄ + NaBO₂ + 6 H₂O [3, 1:25–26]. The solution brings
  3.09 mol of NaOH per mole of NaBH₄, which is 39% of the need (*calculated*).
- **In the dry-powder case it is a separate stream.** The flow diagram of Rohm and Haas labels it as waste [17, p. 404, Fig. 2].
- **It could leave as sodium methoxide instead.** A patent application that converts the slurry to other borohydrides recovers the
  methoxide in methanol [18, claim 1]. At full yield this is 4.3 t of sodium methoxide per tonne of NaBH₄ (*calculated*), and it
  would compete with `sodium-methoxide-1`.

**Proposed:** report the NaOH with the solution and give no credit in the base case. Show a credit against `chlor-alkali-1`
as a sensitivity. The rule needs a decision before any inventory is published.

## Energy

### Reaction heat

Standard formation enthalpies at 25 °C in kJ/mol [19]: NaH −56.275 (p. 2-299), NaOH solid −425.609 (p. 2-299),
B(OCH₃)₃ liquid −933.9 (p. 2-125), H₃BO₃ solid −1,094.33 (p. 2-123), NaOCH₃ solid −367.8 (p. 2-315), NaBH₄ solid −188.61
(p. 2-319). Sodium and hydrogen are zero.

| Step, per mole of NaBH₄ (*calculated*) | kJ/mol | GJ per tonne of NaBH₄ |
| --- | ---: | ---: |
| 4 Na + 2 H₂ → 4 NaH: 4 × (−56.275) | −225.1 | −5.9 |
| 4 NaH + B(OCH₃)₃ → NaBH₄ + 3 NaOCH₃: −188.61 − 1,103.4 + 225.1 + 933.9 | −133.0 | −3.5 |
| **Whole plant, solid products:** −188.61 − 1,276.83 + 1,094.33 | **−371.1** | **−9.8** |

All steps with sodium or hydride release heat. Dissolving the NaOH releases about 80 to 90 kJ more per mole of NaBH₄
(*calculated* from the entries for NaOH in 2.5 and 3 mol of water [19, p. 2-299]). These are 25 °C values, not reactor duties. The first
two steps run near 300 °C, so their heat could raise steam. Whether plants do this is **OPEN**.

### Electricity and heat

| Item, per tonne of NaBH₄ | Value | Basis |
| --- | ---: | --- |
| Electricity for sodium, outside the boundary | **25 MWh** | 10 kWh/kg of sodium for molten salt cells [20, PDF p. 22] × 2,531 kg |
| Evaporating the methanol loop once | 2.9 GJ | *Calculated*: 2,619 kg × 1.10 MJ/kg [16]. A lower bound without reflux |
| Splitting the ester from methanol | **OPEN** | Probably larger, because of the azeotrope |
| Agitation, pumping, filtration, nitrogen, cooling | **OPEN** | No plant figure found |

The cell figure is plausible: 6–7 V at 80% current efficiency [20, PDF p. 22] gives 8.7–10.2 kWh/kg (*calculated*).

**Producer inventory.** Rohm and Haas published a life-cycle energy chart for its process [17, p. 404, Fig. 3]. We read about
1,860 MJ per kg of hydrogen in total, of which about 710 is sodium and 930 is process energy. With 4 mol of H₂ per mole of NaBH₄
(**ASSUMED** basis, 0.213 kg/kg) this gives about 396, 151 and 198 GJ per tonne of NaBH₄ (*calculated* from readings good to about 5%).

- **Process energy may be as large as sodium.** It is far above the methanol figure in our table.
- **We do not use the chart as an input.** It does not say whether the product is solution or powder, how steam and electricity
  are counted, or how the cell's chlorine is treated.

## Library links

| Stream | Library process | Status |
| --- | --- | --- |
| Hydrogen, 111 kg | `hydrogen-1` | Exists |
| Methanol, 26 kg | `methanol-1` | Exists |
| Credit for NaOH, if chosen | `chlor-alkali-1` | Exists |
| **Sodium metal, 2,531 kg** | [#1241](https://github.com/ChemE-as-Code/process-library/issues/1241) | **Gap.** No process. The only stand-in is salt and electricity inside the triphenylphosphine estimate in `lci/open/chemicals-feeds-b.yaml`, whose 10 kWh/kg is marked unchecked. Source [20] now supports it |
| **Boric acid, 1,702 kg** | [#772](https://github.com/ChemE-as-Code/process-library/issues/772), [brief](772-boric-acid.md) | **Gap.** The `boric-acid` mapping counts the boron only |
| White mineral oil | None found | Small if the loss is small |

**Overlap:** `sodium-methoxide-1` makes methoxide from caustic soda and methanol. Here it is only an intermediate.

**Consumers found by a repository search:**

- `linear-alpha-olefins-1` uses a borohydride activator, which decision D-009 does not count.
- The `sodium-dithionite` proxy in `lci/mappings.yaml` names borohydride as one possible reductant and does not count it.
- `lci/open/coverage/candidates.yaml` lists sodium borohydride as uncovered. Its volume and footprint are both assumed.

No process takes sodium borohydride or sodium hydride as a modelled feed.

## Hazards

This is a screening list. It does not show that any design is safe.

| Material | US transport class [2] | Main hazard |
| --- | --- | --- |
| Sodium | 4.3, UN1428, packing group I | Reacts violently with water and gives hydrogen [4, 1:64 to 2:3]. Can burn |
| Sodium hydride | 4.3, UN1427, packing group I | As sodium |
| Sodium borohydride, solid | 4.3, UN1426, packing group I | Gives hydrogen with water |
| **Product solution** | **8, UN3320, packing group II** | Corrosive. NaBH₄ can release hydrogen with water [4, 1:24–28]; the caustic soda content slows this (**ASSUMED**) |
| Trimethyl borate | 3, UN2416, packing group II | Flammable liquid |

- **The quench is the critical step.** Dissolving the reaction mass is called hazardous at industrial scale: excess hydride can heat the
  mixture enough to ignite the hydrogen [5, 1:43–50]. The oil takes up heat and slows this down [5, 1:50–56 and 3:42–48].
- **Hydrogen potential of the product:** 213 kg per tonne of NaBH₄, or 26 kg per tonne of solution (*calculated*). Contact
  with acid and tank venting need review (our judgement). The decomposition rate in storage is **OPEN**.
- **US process safety rules** apply from 10,000 lb (4,536 kg) of flammable gas, or of flammable liquid with a flash point below
  100 °F, at one location, with exceptions [21]. Check the hydrogen, methanol and trimethyl borate inventories. The EPA
  accident rule also lists hydrogen at 10,000 lb [22].
- **US exposure limits, 8 h:** methanol 200 ppm, sodium hydroxide 2 mg/m³ [23].
- **Waste:** residues that react violently with water are hazardous waste under US rules [24].
- **To review first:** water entering sodium or hydride equipment, loss of agitation or cooling in steps 1 and 3, the quench
  feed rate, hydrogen venting, sodium fire fighting, and hot oil leaks.

## Open points

1. **Plant energy:** steam and electricity for the ester plant, methanol recovery and reactors. Can the producer chart be broken down?
2. **Sodium metal:** a sourced process or dataset (#1241), with a rule for its chlorine.
3. **NaOH allocation:** co-product, part of the product, or waste?
4. **Yield and sodium excess** in a current plant. 92% and 97% come from the same patent.
5. **Trimethyl borate:** how the methanol mixture is split, and how much boron is lost.
6. **Oil:** loss, degradation, and carry-over into the product.
7. **Capacity:** one plant with a published tonnage, stated as solution or as pure NaBH₄.
8. **Specification:** a producer data sheet with impurity limits, and the storage stability.
9. **Tonnages** of sodium hydride, lithium aluminium hydride and calcium hydride.

## Next deliverable

A **block flow diagram with a stream register** for the solution case, on 1,000 kg of contained NaBH₄, with separate balances for
sodium, boron, methanol and oil. After that, a simulation of the ester and methanol columns, which would close the largest energy gap.

## Priority recommendation

**Keep P3.** Model sodium metal (#1241) first: without it, the largest input would rest on an estimate. Then model this
process before or together with dithionite (#1248), the outlet documented here. Open a separate issue for lithium aluminium hydride.

## Source register

Facts and single values are restated in our own words. No table, figure or passage was copied.

| No. | Source | Used for | Reuse terms |
| ---: | --- | --- | --- |
| 1 | Lyday, P. A., [Boron, Minerals Yearbook 1995](https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/mineral-pubs/boron/120495.pdf), US Geological Survey | Solution strength, sites | US government work |
| 2 | [49 CFR 172.101](https://www.govinfo.gov/content/pkg/CFR-2023-title49-vol2/xml/CFR-2023-title49-vol2-sec172-101.xml), Hazardous Materials Table, 2023 edition, entry for each substance | Transport classes, limits of UN3320 | US government work |
| 3 | Wade, R. C., [US 3,933,676](https://patents.google.com/patent/US3933676A/en), Ventron, 20 January 1976 | Commercial solutions, dithionite reaction | Public patent. No open licence stated. Facts only |
| 4 | [US 6,586,563 B1](https://patents.google.com/patent/US6586563B1/en), Millennium Cell. Background section | Commercial process outline, dry product | As [3] |
| 5 | Banus, M. D. and Bragdon, R. W., [US 2,720,444](https://patents.google.com/patent/US2720444A/en), Metal Hydrides, 11 October 1955 | Hydride and borohydride in oil, laboratory yield, quench hazard | As [3] |
| 6 | ICIS, [Morton doubles sodium hydride capacity](https://www.icis.com/explore/resources/news/1998/01/30/52498/morton-doubles-sodium-hydride-capacity/), 30 January 1998. **Read only as a search engine extract; the page did not load** | Sodium hydride plant | Copyright ICIS. Single fact |
| 7 | Schlesinger, H. I. and Finholt, A. E., [US 2,567,972](https://patents.google.com/patent/US2567972A/en) | Lithium aluminium hydride | As [3] |
| 8 | Wade, R. C. and Alexander, P. P., [US 2,702,740](https://patents.google.com/patent/US2702740A/en), Metal Hydrides, 22 February 1955 | Calcium hydride | As [3] |
| 9 | [Low-Cost Precursors to Novel Hydrogen Storage Materials, final report](https://www.osti.gov/servlets/purl/1022594), Dow Chemical, contract DE-FC36-05GO15053 | Routes, producers, history | Report under a US government contract, public on OSTI. No open licence stated. Facts only |
| 10 | Eigen, N. et al., [Industrial production of light metal hydrides for hydrogen storage](https://publications.hereon.de/id/25970/index.php), Scripta Materialia 56 (2007) 847–851. **Abstract only** | Sodium aluminium hydride | Copyright Elsevier. Single fact |
| 11 | EPA Chemical Data Reporting, as shown by [PubChem](https://pubchem.ncbi.nlm.nih.gov/compound/4311764), section "U.S. Production" | US volume ranges | EPA data, free for non-commercial use according to PubChem. Single facts |
| 12 | Kemira, [press release on Äetsä](https://www.chemicalonline.com/doc/kemira-sodium-borohydride-powder-capacity-aetsa-manufacturing-site-finland-0001), 2025 | Finnish site | Copyright Kemira. Single fact |
| 13 | [US 3,002,806](https://patents.google.com/patent/US3002806A/en), Preparation of alkali metal borohydrides. Example III and the text after it | Conditions, yield, oil flow | As [3] |
| 14 | Uchida, H. S. and Williams, T. B., [US 3,060,219](https://patents.google.com/patent/US3060219A/en), Callery Chemical, 23 October 1962 | Azeotrope of methyl borate and methanol | As [3] |
| 15 | Bragdon, R. W., [US 2,926,991](https://patents.google.com/patent/US2926991A/en), Metal Hydrides, 1 March 1960 | Quench, oil separation, NaOH ratio | As [3] |
| 16 | Bell, C. and contributors, [`chemicals` 1.5.2](https://github.com/CalebBell/chemicals) and [`thermo`](https://github.com/CalebBell/thermo) | Molar masses; heat of vaporisation of methanol at 337.6 K | MIT |
| 17 | Linehan, S. W. et al., [Novel Approaches to Hydrogen Storage: Conversion of Borates to Boron Hydrides](https://www.hydrogen.energy.gov/docs/hydrogenprogramlibraries/pdfs/progress-06/iv_b_4c_linehan.pdf?sfvrsn=66ff8356_1), Rohm and Haas, DOE Hydrogen Program FY 2006 Annual Progress Report, pp. 402–405 | Producer's energy chart, caustic soda shown as waste | As [9]. Values read from the chart |
| 18 | [EP 1 857 410 A1](https://patents.google.com/patent/EP1857410A1/en), Preparation of borohydride salts | Methoxide as a co-product | As [3] |
| 19 | Wagman, D. D. et al., [The NBS Tables of Chemical Thermodynamic Properties](https://srd.nist.gov/JPCRD/jpcrdS2Vol11.pdf), J. Phys. Chem. Ref. Data 11, Suppl. 2 (1982) | Formation enthalpies | Public on the NIST site. Copyright terms apply. Single values |
| 20 | Wu, Y., [Process for the Regeneration of Sodium Borate to Sodium Borohydride](https://www.hydrogen.energy.gov/docs/hydrogenprogramlibraries/pdfs/review06/stp_22_wu.pdf), Millennium Cell, DOE Hydrogen Program review 2006 | Electricity, voltage and efficiency of sodium cells | As [9] |
| 21 | [29 CFR 1910.119](https://www.govinfo.gov/content/pkg/CFR-2023-title29-vol5/xml/CFR-2023-title29-vol5-sec1910-119.xml), paragraph (a)(1)(ii), 2023 edition | Process safety threshold | US government work |
| 22 | [40 CFR 68.130](https://www.govinfo.gov/content/pkg/CFR-2023-title40-vol17/xml/CFR-2023-title40-vol17-sec68-130.xml), 2023 edition | Hydrogen threshold | US government work |
| 23 | [29 CFR 1910.1000](https://www.govinfo.gov/content/pkg/CFR-2023-title29-vol6/xml/CFR-2023-title29-vol6-sec1910-1000.xml), Table Z-1, 2023 edition | Exposure limits | US government work |
| 24 | [40 CFR 261.23](https://www.govinfo.gov/content/pkg/CFR-2023-title40-vol28/xml/CFR-2023-title40-vol28-sec261-23.xml), paragraph (a)(2), 2023 edition | Reactive waste | US government work |

The Ullmann and Kirk-Othmer chapters named in the issue were not read, and no value was taken from them. The issue thread's
summaries of the Ullmann chapters were used only as pointers to topics.
