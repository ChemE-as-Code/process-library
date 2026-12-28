# Ethanol dehydration by extractive distillation with ethylene glycol

Sourcing brief for [#2035](https://github.com/ChemE-as-Code/process-library/issues/2035), under #306 and #174. Priority P3. The candidate name `ethanol-extractive-distillation` is not reserved, no folder or dataset is created, and calculation maturity and review are **not assessed**. Sources read on 2026-12-28; numbers in brackets refer to the [source register](#source-register).

**Proposed decision:** keep molecular sieves as the library's reference route for drying ethanol. Take extractive distillation with ethylene glycol forward as the documented alternative: a two-column operation from near-azeotropic ethanol to anhydrous ethanol, with the glycol recycled. Leave preconcentration outside.

Three findings matter most:

- **The published heat demand differs by a factor of 2.6.** It runs from 1.1 to 2.9 MJ per kg of anhydrous ethanol for the two columns [1, 2, 3]. The bases differ, so no average is given.
- **Preconcentration would hide the operation.** From a 10 wt% feed it takes 69 % of the total reboiler heat [1].
- **Glycol temperature drives the design.** One source keeps glycol below 150 °C and runs the recovery column under vacuum [2]. Another runs both column bottoms well above that, at 184 and 204 °C [1].

## Route decision

Heat is reboiler or steam heat for dehydration only, from near-azeotropic feed, per kg of anhydrous ethanol, unless stated.

| Route | Heat, MJ/kg | Strengths | Limits |
|---|---|---|---|
| **Molecular sieves (reference)** | 1.43, a literature value quoted in [2, Table 3], original not read | No entrainer to buy, lose or find in the product; already used in four library entries | Each bed works in cycles, so bed size and cycle time need adsorption data or a model; regenerate returns to the rectifier |
| **Extractive distillation, ethylene glycol (this brief)** | 1.1 to 2.9 [1, 2, 3], see [below](#heat-demand) | No cycling beds; uses ordinary columns, whose split can be calculated from phase equilibrium | Hot, toxic solvent; traces in ethanol and water; vacuum recovery column |
| Heteroazeotropic distillation, cyclohexane | 8.0 and 13.7, quoted in [5, Table 1] for one and two columns, original not read | Mature; needs no high-temperature heat | Flammable entrainer; three-phase behaviour; highest quoted heat demand here, but not on a common feed |
| Heteroazeotropic distillation, n-propyl acetate | OPEN | Not established | No open source with a design or a heat demand for ethanol was found |

**Why sieves stay the reference.** Their quoted heat demand lies within the extractive range, so the evidence shows no energy advantage for glycol. Sieves also avoid a toxic trace component in the product.

**Why extractive distillation is still worth describing.** It is one of three dehydration methods that [3, section 5.2] names for the Brazilian sugar and alcohol sector, beside cyclohexane distillation and sieves. Its separation can also be predicted: a column model calculates the split, reflux and heat from phase equilibrium.

**Steady state does not separate the two routes.** The library's four sieve steps are already part of steady-state balances, with the regenerate return converged as a recycle. Each sieve is a specified split, a cycle average whose water and ethanol shares are inputs (`bioethanol-1` D-007, `bioethanol-sugarcane-1` D-010, `cellulosic-ethanol-1` D-013, `ethanol-1` D-005). What those splits do not give is a prediction of the separation, the bed size or the cycle. An extractive column entered as a specified split would have the same limit.

**Why heteroazeotropic distillation is not taken forward.** It adds a flammable entrainer and a second liquid phase, and the cyclohexane heat demands quoted in [5, Table 1] lie well above the extractive range. The bases differ, so this is an indication and not a ranking. Miranda et al. [4] compare glycol and cyclohexane on one feed, but only the abstract could be read and no open licence was found. Their **reboiler duties and stage counts are therefore OPEN**, and no number from that paper is used here.

The ranking is not unanimous on cost. The abstract of a simulation study [6] puts sieves lowest in energy, then extractive, then azeotropic distillation, but gives sieves the highest capital cost. Its values are not used, because no table was read and its licence was not checked.

## Preconcentration: outside the boundary

The operation starts at the rectifier overhead, at about 91 wt% ethanol. Fermentation-strength feed is not accepted. Reasons:

1. **It would dominate the result.** In [1, Table 6] the preconcentration reboiler takes 1721 of 2508 kW, or 6.3 of 9.1 MJ/kg. A separate cost study with glycerol puts that column at roughly 60 % of total annual cost, and up to 80 % for the most dilute feeds [7, Fig. 7].
2. **The library already has it.** Each ethanol entry has its own rectifier, so a second one would double count.
3. **It is common to all routes.** Leaving it out lets sieves and glycol be compared on the same feed.

The cut has one cost: feed strength is a trade-off between the two sections. A related study, cited in [7], puts the economic optimum near 91 wt%. Any use of this operation must therefore report the upstream rectifier's heat beside it. If the recovery column's overhead goes back to the rectifier, that extra load must be reported too.

## Overlap with library entries and issues

No entry in `coverage.yaml`, `processes/` or `docs/discovery/` covers this operation. `coverage.yaml` lists `bioethanol` by feedstock, with no dehydration variant.

| Entry | How it handles dehydration | Boundary against this brief |
|---|---|---|
| `bioethanol-1` | Rectifier to 91.2 wt%, then sieves to 99.55 wt% | Source of the proposed feed and capacity. Its steady-state balance includes the sieve as a specified split; D-017 leaves it out of the DWSIM column model only. |
| `bioethanol-sugarcane-1` | Rectifier to 93.2 wt%, then sieves | Rejected glycol. It borrows the steam use of glycol dehydration from [3] for its sieves, so **its sieve steam is not independent evidence**. |
| `cellulosic-ethanol-1` | Rectifier to 92.5 wt%, then sieves to 99.5 wt% | Same position in the plant |
| `ethanol-1` | Synthetic ethanol, 93 wt% overhead, then sieves to 0.2 wt% water | Same position; rejected cyclohexane |
| `bio-ethylene-1` | Consumes anhydrous ethanol from `bioethanol-1` | Reaction, not water removal: it dehydrates the ethanol molecule. Its design source starts from 93 wt% ethanol, so this operation is not required for that route. |
| `ethylene-glycol-1` | Makes the glycol | Supplies the make-up |

Issues #1477 and #1478 are the source issues of the cellulosic and sugarcane entries. No change to any entry is proposed.

### Sibling operation candidates

The scopes below restate the issue texts, read on 2026-12-28; none is changed here. All three are proposals without a process folder. Their feeds and products are different, and no stream passes between them and this operation.

| Candidate | Its scope | Boundary against this brief |
|---|---|---|
| [#2034](https://github.com/ChemE-as-Code/process-library/issues/2034) `propanol-benzene-psd` | Splits a binary n-propanol/benzene stream in two columns at different pressures, without an entrainer | **No shared component; no water is removed.** Two columns appear in both, but there the pressure difference breaks the azeotrope, while here glycol does and the vacuum only limits the glycol temperature. #2034 compares its route with extractive distillation: that comparison, for n-propanol/benzene, stays there. |
| [#2036](https://github.com/ChemE-as-Code/process-library/issues/2036) `propanol-water-heteroazeotropic` | Dries aqueous n-propanol with n-propyl acetate, an overhead decanter and recycle of both liquid phases | **Closest neighbour: both remove water from an alcohol.** The alcohol and the mechanism differ: a light entrainer and a decanter there, a heavy, fully miscible one and a recovery column here. Drying n-propanol belongs to #2036 with any entrainer. This brief looks at n-propyl acetate only as an alternative for ethanol, and designs no decanter. |
| [#2037](https://github.com/ChemE-as-Code/process-library/issues/2037) `dioxane-water-separation` | Splits aqueous 1,4-dioxane into dry dioxane and water; heteroazeotropic and pressure-swing distillation to be assessed, entrainer open | **Only water is shared.** Any dioxane/water separation belongs to #2037, whichever entrainer it chooses. Results for glycol with ethanol are not evidence for dioxane. Dioxane manufacture is in #1583, outside both. |

This brief therefore owns one case: water removal from near-azeotropic ethanol with ethylene glycol, including glycol recovery. A shared column or decanter model would be a method, not an overlap in scope.

## Proposed basis

| Item | Proposal | Basis |
|---|---|---|
| Capacity | 9.00 t/h anhydrous ethanol, 7920 h/a | ASSUMED: matches `bioethanol-1`, for a like-for-like comparison with its sieves |
| Feed | 91.2 wt% ethanol (0.80 mole fraction), saturated liquid, about 1 atm | Composition from `bioethanol-1`; liquid state as in [1, 2] |
| Feed variant | Same composition as saturated vapour | Used in Brazilian practice [3]; saves the rectifier's condensation and re-evaporation |
| Feed impurities | None in the base case | ASSUMED; fusel oils, acids and aldehydes are OPEN |
| Product | At most 0.3 wt% water | Limit of EN 15376 as reported in [5]; the standard itself was not read |
| Glycol in product | OPEN | Simulated values run from 9 to 560 ppm by weight (calculated from [1, 2]) |
| Ethanol recovery | 99.9 % | ASSUMED; [2] reaches 97.2 % in the product and returns the rest upstream |
| Water stream | At most 0.1 wt% ethanol | Design target in [1] |
| Extractive column | About 1 atm at the top | [1]: 1.3 bar; [2]: 1 atm |
| Recovery column | About 0.2 atm | [2], to hold the bottom at 150 °C |
| Glycol make-up | OPEN, between 0.01 and 9 kg per t ethanol | Calculated from [1, Table 5] and [2, Table 2] |

**Note on the product limit:** `bioethanol-1` makes 99.55 wt% ethanol, which leaves 0.45 wt% water. A comparison must bring both routes to the same water content.

### Inside and outside the gate

- **Inside:** extractive column, recovery column with its vacuum system, condensers and reboilers, exchange of heat between lean glycol and feed, lean glycol cooler, glycol tank, make-up and purge.
- **Outside:** fermentation, beer column, rectifier, denaturing, product storage, steam and cooling water supply, treatment of the water stream and of the glycol purge.
- **Crossing it:** aqueous ethanol, glycol make-up, steam, power and cooling water in; anhydrous ethanol, water stream, glycol purge and vacuum vent out.

### Screening balance (calculated)

Per 1000 kg of product with 997 kg ethanol and 3 kg water, using the feed and recovery above and neglecting glycol losses:

| Stream | Ethanol, kg | Water, kg | Total, kg |
|---|---:|---:|---:|
| Feed | 998.0 | 96.3 | 1094.3 |
| Product | 997.0 | 3.0 | 1000.0 |
| Water stream | 1.0 | 93.3 | 94.3 |

The water stream then holds 1.1 wt% ethanol, **ten times the 0.1 wt% target**. Meeting the target needs a recovery of about 99.99 %, or a return of this stream to the rectifier. The recovery and water targets must therefore be fixed together.

At the solvent ratio of [1], about 1.8 t of glycol circulates per tonne of ethanol. Small relative losses therefore matter.

## Design data from open sources

Both sets are simulations. They bracket the design and are not a specification.

| Quantity | Neagu and Pricop-Nicolae [1] | Gil et al. [2] |
|---|---|---|
| Solvent | Ethylene glycol | Ethylene glycol with calcium chloride, 0.075 g/mL |
| Feed ethanol, mole fraction | 0.79 (calculated from Table 3) | 0.89 |
| Solvent-to-feed ratio, molar | 1.09 (calculated from Tables 3 and 5) | 0.3 |
| Solvent-to-feed ratio, mass | 1.68 (calculated) | 0.43, glycol only (calculated) |
| Extractive column stages | 22 trays | 18 theoretical |
| Solvent and feed stage | 5 and 18 | 3 and 12 |
| Extractive reflux, molar | 2.0 as stated; see the first check below | 0.35 |
| Recovery column stages | 16 trays | 11 theoretical |
| Recovery reflux, molar | 5.0 as stated; see the first check below | 0.25 |
| Extractive column bottom | 184 °C | 121 °C |
| Recovery column bottom | 204 °C at 1.22 bar | 150 °C at 0.2 atm |
| Ethanol product | 99.94 wt% | 99.63 mol% |

Locators: [1] Tables 2, 3 and 5; [2] Tables 1 and 2. The salt lowers the solvent need, so **the 0.3 ratio must not be used for pure glycol**.

### Heat demand

| Source | Extractive column | Recovery column | Sum, MJ/kg | Basis |
|---|---:|---:|---:|---|
| Marques et al. [3, Table 6] | 0.82 | 0.28 | **1.10** | Steam use reported for a Brazilian distillery; vapour feed |
| Gil et al. [2, Table 1] | 1.20 | 0.22 | **1.43** | Simulation with calcium chloride; liquid feed preheated by lean glycol |
| Neagu and Pricop-Nicolae [1, Table 6] | 2.21 | 0.65 | **2.86** | Simulation; liquid feed; more water in the feed |

Conversions are ours. [3] uses 69.66 MJ and 80.4 L of ethanol per tonne of cane, with a density of 0.789 kg/L (ASSUMED). [1] uses 609.6 and 177.7 kW for 991 kg/h of ethanol.

**[1] is 2.0 times [2] and 2.6 times [3].** Likely causes are more water in the feed, a higher reflux and more solvent in [1], the salt in [2], and the vapour feed in [3], whose heat of evaporation is booked upstream. At 9.00 t/h the range is 2.8 to 7.2 MW. Use it as a range until the operation is simulated here.

### Checks on the sources

- **The reflux ratios in [1] do not match its duties.** Using latent heats of 0.85 MJ/kg for ethanol and 2.26 MJ/kg for water (ASSUMED), the condenser duties imply a reflux near 1 in both columns, not 2 and 5. The supplement lists the same extractive duties at reflux 1.0 (Table S11) and 2.0 (Table S12). If the stated values were right, the heat demand would be about 1.8 MJ/kg higher.
- **The azeotropic balance in [1] does not close.** The dehydrated product carries 665 kg/h of ethanol from a feed of 991 kg/h (Tables 3 and 4). Its cyclopentane heat demand is therefore not used here.
- **The cost gap in [1] is stated relative to the azeotropic case.** Its Table 7 gives capital 58 % and total annual cost 34 % above the extractive route, where the text says 36.5 % and 25.6 %.
- **The 150 °C limit and 0.2 atm agree.** The `thermo` 0.6.1 package gives a glycol vapour pressure of 0.20 bar at 150 °C and 1.24 bar at 204 °C.

## Properties and hazards for the next stage

- **Phase equilibrium:** use NRTL with an ideal vapour at first, as [1] and [7] do. The ChemSep NRTL set in `thermo` 0.6.1 has ethanol–water and ethanol–glycol, but **no water–glycol pair**. That pair needs an openly licensed source. Do not copy parameters from a simulator databank.
- **Azeotrope:** `bioethanol-1` D-014 found that its NRTL sets place the azeotrope about 0.02 mole fraction too low. Check this before any design near it.
- **Glycol degradation:** [2] cites 150 °C as the limit. Rates, acid formation, oxygen ingress under vacuum and the purge rate are OPEN.
- **Hazards:** flammable ethanol vapour at the column top; toxic glycol in product, water and purge; air leaking into the vacuum column; chloride corrosion if the salt variant is studied.

## Open questions

1. Which glycol limit applies to fuel and to solvent-grade ethanol?
2. What are the measured glycol losses and purge rates of an operating plant? The two simulations differ by a factor of about 1000.
3. Can the extractive column bottom stay below 150 °C with pure glycol? The bottom of [1] is 184 °C at 1.52 bar, so a vacuum there or a wetter bottom may be needed.
4. Is there an open, primary source for sieve heat demand, including the regenerate's load on the rectifier? The 1.43 MJ/kg is second-hand.
5. Is n-propyl acetate used for ethanol at scale, and with what heat demand?
6. What are the reboiler duties and stage counts of glycol and cyclohexane dehydration on one common feed, from an openly licensed table? Those of [4] are OPEN.

**Next deliverable after review:** a block flow diagram with a stream list, then a steady-state simulation of both columns at the proposed basis, with solvent ratio and reflux varied. No equipment sizing before the water–glycol data are settled.

## Source register

Facts are restated in our own words. No table, figure or text is copied.

| No. | Source | Read | Access and reuse |
|---|---|---|---|
| 1 | Neagu, Pricop-Nicolae (2025), Processes 13, 3634, [doi:10.3390/pr13113634](https://doi.org/10.3390/pr13113634) | Full text; supplement Tables S9 to S12 | Open, CC BY |
| 2 | Gil, Uyazán, Aguilar, Rodríguez, Caicedo (2008), Braz. J. Chem. Eng. 25, 207–215, [SciELO](https://www.scielo.br/j/bjce/a/pxKmwzXz7p8xD48y3s3gZWm/?lang=en) | Full text | Open, CC BY-NC 4.0: single facts only |
| 3 | Marques, Gasi, Lourenço (2024), Sustainability 16, 2674, [doi:10.3390/su16072674](https://doi.org/10.3390/su16072674) | Section 5.2, Table 6 | Open, CC BY |
| 4 | Miranda, Maciel Filho, Wolf Maciel (2020), Chem. Eng. Trans. 80, [doi:10.3303/CET2080008](https://doi.org/10.3303/CET2080008) | **Abstract only** | Copyright AIDIC on the [journal page](https://www.cetjournal.it/index.php/cet/article/view/CET2080008), no open licence found; full text not retrieved. **No numbers used.** |
| 5 | Plesu Popescu, Pellin, Bonet, Llorens (2021), J. Clean. Prod. 320, 128810, [doi:10.1016/j.jclepro.2021.128810](https://doi.org/10.1016/j.jclepro.2021.128810) | Introduction, Table 1, section 3 in part | Open, CC BY 4.0. Its cyclohexane values quote Sun et al. (2011), not read. |
| 6 | Quintero, Montoya, Sánchez, Cardona (2007), Biotecnología en el Sector Agropecuario y Agroindustrial 5(2), [Dialnet](https://dialnet.unirioja.es/servlet/articulo?codigo=6117961) | **Abstract only** | Open to read; licence not checked. **No numbers used**, only the order of the routes. |
| 7 | Hernández-Escoto et al. (2026), Processes 14, 975, [doi:10.3390/pr14060975](https://doi.org/10.3390/pr14060975) | Full text; the entrainer is glycerol | Open, CC BY |

**Leads named in the issue, not used for numbers:**

- Benyahia et al. (2014), [doi:10.1002/ceat.201300872](https://doi.org/10.1002/ceat.201300872): bibliographic record only; publisher licence.
- Black and Ditsler (1974), [doi:10.1021/ba-1972-0115.ch001](https://doi.org/10.1021/ba-1972-0115.ch001): bibliographic record only; no open licence found.
- Distillation Design and Control Using Aspen Simulation, chapter 17 (2013), [doi:10.1002/9781118510193.ch17](https://doi.org/10.1002/9781118510193.ch17): licensed book, not opened.
