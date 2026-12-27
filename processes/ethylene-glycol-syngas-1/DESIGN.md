# Ethylene glycol from synthesis gas by the dimethyl oxalate route

Design brief for #1564 (parents #306 and #174), written 2026-12-27. It proposes a route, a
boundary and a basis. There is no flowsheet, dataset or approved design. Letters in brackets, as
in [A], refer to the source table at the end. Acceptance of this brief by a person is open.

## Decision for review

1. **Route.** Reference route: gas-phase coupling of carbon monoxide with methyl nitrite (MN) over
   palladium to dimethyl oxalate (DMO), MN regeneration from nitric oxide, oxygen and methanol,
   and vapour-phase hydrogenation of DMO over a chromium-free copper catalyst.
   - Each stage has an open worked example that was read ([A], [B], [C]).
   - It is the industrial syngas route: [D] says the industrial processes hydrogenate oxalic esters,
     usually DMO, over copper in the gas phase, and [F] counts 22 coal-based plants by 2018.
2. **Variant, not selected.** Formaldehyde hydroformylation to glycolaldehyde over homogeneous
   rhodium, then hydrogenation. It has no nitrogen-oxide loop, but [H] names loss of
   formaldehyde to methanol, ligand instability and poor results with aqueous formaldehyde as
   obstacles. No operating plant or balance was found in the open sources read.
3. **Hydrogenation alternative, not selected.** [D] hydrogenates DMO in the liquid phase at 150 to
   390 bar with 4 to 30 mol H2 per mol. This avoids vaporising DMO and shrinks the hydrogen
   recycle, but needs a high-pressure section. Keep it as a sensitivity.
4. **Identity.** `ethylene-glycol-syngas-1` is a separate entry from
   [ethylene-glycol-1](../ethylene-glycol-1/DESIGN.md) (#172). The product is the same substance;
   the feeds, reactions and hazards differ. That entry oxidises ethylene over silver and hydrates
   the ethylene oxide, with diethylene and triethylene glycol as co-products. Here the carbon
   comes from carbon monoxide and the difficult impurities are 1,2-butanediol and other C3/C4
   compounds. ethylene-glycol-1 stays the library's glycol supplier for all consumers.

### Overlap checked

| Entry or issue | Relation |
|---|---|
| [coverage.yaml](../../coverage.yaml), `ethylene-oxide` | Its variants all start from ethylene. Proposed later: a variant `dimethyl-oxalate`, "Synthesis gas route to MEG via dimethyl oxalate". Not added here |
| [oxalic-acid-1](../oxalic-acid-1/DESIGN.md) | Makes the acid from glycol. The issue's comment proposes sharing the nitrite loop with a future CO-based oxalic acid route |
| #894, dimethyl carbonate | Uses the same nitrite loop with another catalyst. Dimethyl carbonate (DMC) is a by-product here |
| #1305 and #893 | Gasification and the carbon monoxide source, both upstream of this boundary |

The coupling and regeneration loop should be modelled once and reused for these products.

## Reactions

| Step | Balanced equation |
|---|---|
| Coupling | 2 CO + 2 CH3ONO → (COOCH3)2 + 2 NO |
| MN regeneration | 2 NO + ½ O2 + 2 CH3OH → 2 CH3ONO + H2O |
| Hydrogenation, first | (COOCH3)2 + 2 H2 → HOCH2COOCH3 + CH3OH |
| Hydrogenation, second | HOCH2COOCH3 + 2 H2 → HOCH2CH2OH + CH3OH |
| **Net** | **2 CO + 4 H2 + ½ O2 → HOCH2CH2OH + H2O** |

Per mole of glycol, 2 NO leave the coupling and 2 enter the regeneration, and 2 methanol enter the
regeneration and 2 leave the hydrogenation. Both cancel, as do MN, DMO and methyl glycolate.
Methanol and nitrogen oxides are therefore make-ups against losses, not stoichiometric feeds.

Side reactions to carry in a model:

- DMC: CO + 2 CH3ONO → (CH3O)2CO + 2 NO.
- Over-hydrogenation: HOCH2CH2OH + H2 → C2H5OH + H2O. C3 and C4 diols also form [B], [D].
- Nitric acid: N2O4 + CH3OH → CH3ONO + HNO3, and N2O4 + H2O → HNO2 + HNO3 [C].

### Stoichiometric quantities

Own calculation from atomic weights, with glycol at 62.068 g/mol, for complete conversion,
selectivity and recovery. These are lower bounds, not plant consumptions.

| Species | mol per mol glycol | t per t glycol |
|---|---|---|
| CO, consumed | 2 | 0.903 |
| H2, consumed | 4 | 0.130 |
| O2, consumed | 0.5 | 0.258 |
| Water, formed | 1 | 0.290 |
| Methanol, circulating | 2 | 1.032 |
| NO, circulating | 2 | 0.967 |
| MN, circulating | 2 | 1.967 |
| DMO, intermediate | 1 | 1.903 |

Mass check: 0.903 + 0.130 + 0.258 = 1.290 in, 1 + 0.290 = 1.290 out.

## Process outline and evidence

### Coupling and nitrogen-oxide loop

A cooled multitubular palladium reactor feeds a methanol-washed condenser. The condensate goes to a
column that separates DMO from methanol and DMC. The remaining gas passes to a regeneration column
with oxygen and methanol, then returns to the reactor with fresh CO. Reaction water leaves as
aqueous methanol, which is distilled so that the methanol can be reused [A].

[A] gives 80 to 150 °C and atmospheric pressure to 5 kg/cm² gauge as its preferred windows, and 5 to
30 vol% as the usual nitrite content. **Its Example 1 is a pilot-scale patent example, not plant performance:**

- 3 litres of 0.5 wt% Pd on alumina at 104 to 117 °C and 0.2 kg/cm² gauge.
- Reactor gas 12.0 Nm³/h with 22.0 vol% CO and 9.1 vol% MN. Condenser off-gas 13.6 Nm³/h with 15.4 vol%
  CO and 3.9 vol% MN.
- Space-time yield 432 g DMO per litre and hour, with no loss reported after 480 h.

Own evaluation of that example (22.414 L/mol; gas volumes as printed):

| Quantity | Result |
|---|---|
| CO conversion per pass | about 21 % |
| MN conversion per pass | about 51 % |
| DMO share of the CO converted to DMO and DMC | about 94 mol% |
| MN balance | 25.1 mol/h consumed, 25.1 mol/h needed by the DMO and DMC formed |

Most CO therefore has to be recycled. In [A] the regenerated gas keeps 2 to 7 vol% NO, because
excess NO slows coupling while too little lets oxygen and NO2 through, which degrade the palladium.
The loop thus runs with less oxygen than full NO conversion would need.

### CO recycle, purge and losses

| Loop | Make-up | Where it is lost |
|---|---|---|
| CO | Fresh CO at the reactor inlet | Purge, DMC, dissolved gas |
| Nitrogen oxides | NO, another nitrogen oxide, MN or nitric acid [A] | Purge, nitric acid in the reaction water, MN and NO dissolved in the liquids |
| Methanol | Fresh methanol to the condenser or regenerator | Purge vapour, DMC, waste water, glycol light ends |
| Hydrogen | Fresh hydrogen to the hydrogenation recycle | Purge of CO, CO2 and inerts [D], dissolved gas, over-hydrogenation |

The nitrogen in the CO, the argon in the oxygen and by-product CO2 build up, so a purge is required.
Indicative size, ASSUMED: only the nitrogen of a CO feed with 0.94 mol% N2 (simulated product in
[F]) has to leave, at the gas composition of the condenser off-gas in [A] Example 1. The purge is
then 0.74 kmol per t glycol and carries 0.11 kmol CO, about 0.35 % of the stoichiometric CO, and
0.08 kmol of NO plus MN, equal to 2.4 kg as NO. Argon, CO2 and other losses add to this.

Evidence on nitrogen losses, which do not agree and are not a design value:

- [A] Example 1 adds NO equal to about 1.6 % of the MN converted (own calculation, ASSUMED normal litres).
- [C] Example 1 finds about 1.0 % of its NO feed as nitric acid in the water (own calculation).
- [F] simulates 2.23 t/h HNO3 for 37.5 t/h glycol, about 2.9 % of the stoichiometric NO circulation.

DMC is hydrolysed to methanol and CO2 in [A] and recovered for sale in [E]. **Open:** which to use.

### Hydrogenation and purification

DMO is vaporised into recycled hydrogen and converted over copper on silica in a cooled fixed bed.
Methanol is recovered for MN regeneration, then water, light alcohols and diols are removed and the
glycol is distilled. **Laboratory patent examples [B], not plant performance:** 25 ml of crushed
catalyst, 20 kg/cm² gauge.

| [B] Example | Temperature | DMO feed, g/(ml h) | DMO conversion | Glycol selectivity | 1,2-Butanediol yield |
|---|---|---|---|---|---|
| 3 | 220 °C | 0.83 | 100 % | 95.4 % | 0.4 % |
| 7 | 210 °C | 0.92 | 100 % | 91.4 % | 0.2 % |

[B] also reports more than 2600 h with hardly any change, but for diethyl oxalate at 6 kg/cm² gauge.
That is not a DMO catalyst life. Published gas-phase yields up to 99 % are cited in [D] for 50 to 200 mol
H2 per mol DMO; the simulation [F] uses 42. The issue names copper sintering as the deactivation route.
**Open:** hydrogen ratio, catalyst life, regeneration and bed temperature control.

### Simulated consumptions, for comparison only

| Per t glycol | Stoichiometric | [E], 220 kt/a simulation | [F], 37.5 t/h simulation |
|---|---|---|---|
| CO, t | 0.903 | 1.010 | 1.142 |
| H2, t | 0.130 | 0.139 | 0.153 |
| O2, t | 0.258 | 0.296 | not stated for this section |
| Methanol, t | 0 net | not usable | 0.090 |

The ratios are own calculations from the papers' totals. Neither is a plant balance.

- [E] lists 192 kt/a methanol and 62 kt/a NO as consumptions. Its unit tables show most of that NO leaving
  the regeneration unit, and 30.8 t/h methanol leaving the hydrogenation, so they are gross feeds.
- The utility table of [E] implies about 29 t of low-pressure steam per t glycol (own calculation at 8000 h/a). No
  energy figure is taken from it. **No sourced steam, power or cooling demand is available.**

## Boundary

| In | Out |
|---|---|
| Purified carbon monoxide | Fiber-grade ethylene glycol |
| Hydrogen | DMC or its CO2, ethanol, and a C3/C4 diol cut |
| Oxygen | Loop purge gas, after recovery and NOx abatement |
| Methanol make-up | Hydrogenation purge gas |
| Nitrogen make-up (form open) | Reaction water with nitric acid and methanol traces |
| Steam, power, cooling water, refrigeration | Spent palladium and copper catalysts |

Included: coupling, MN regeneration, DMO recovery, hydrogenation, glycol purification, methanol
recovery, loop compression, purge recovery and NOx abatement. Excluded: gasification, shift, acid-gas
removal and the CO/H2 separation (#1305), and product use. A gate-to-gate result will therefore look
clean; the coal or gas burden sits in the CO and hydrogen. Compare it with ethylene-glycol-1 only on
a cradle-to-gate basis with the same functional unit. [F] explains that the shift needed to raise
hydrogen makes the coal route CO2-intensive.

## Basis

| Item | Proposal | Status |
|---|---|---|
| Functional basis | 1 t of contained ethylene glycol at the plant gate | ASSUMED |
| Capacity | Open. 220 kt/a in [E] and 37.5 t/h in [F] are simulation sizes | open |
| Operating hours | Open | open |
| Geography | Generic. China is the obvious case for coal feeds [F] | open |
| Product | Liquid, at least 99.9 wt%, against one vendor's polyester-grade sheet [G] | ASSUMED target |
| CO feed | At least 99 mol%, gaseous; [F] simulates 99.06 mol% with 0.94 mol% N2 | ASSUMED; delivery state open |
| Hydrogen feed | 99.9 mol% as in hydrogen-1 | ASSUMED; CO, CO2 and sulfur limits open |
| Oxygen feed | asu-1 gaseous oxygen, at least 99.5 mol% | ASSUMED |
| Methanol make-up | methanol-1 Grade AA | ASSUMED |

**Product.** [G] also limits diethylene glycol and water to 0.05 wt% each, acidity to 20 ppm as
acetic acid, iron to 0.1 ppm and chlorides to 0.2 ppm. It asks for ultraviolet transmittance of at
least 70, 90 and 98 % at 220, 275 and 350 nm. ethylene-glycol-1 aims at 99.90 wt% with 0.06 wt%
diethylene glycol (its D-002), so purity matches but its diethylene glycol is just above this sheet.
A limit for 1,2-butanediol is not in the sheet and stays open. [B] says it boils close to glycol and
harms polyester fibre, so purity alone does not show that syngas glycol is equivalent.

**Catalyst poisons in the feeds.**

- Hydrogen in CO reduces the coupling activity until the reaction stops [J]. That patent cleans CO
  with 0.3 to 5 vol% hydrogen to 8 ppm or less in its examples. This is its result, not a proven limit.
- 0.002 % ammonia in the feed gas significantly deactivates the palladium catalyst [K, abstract].
- Water, oxygen and NO2 must be kept out of the regenerated gas [A], [C].
- Sulfur: [F] removes acid gases to protect both catalysts but gives no limit. **Open.**

## Hazards to settle before a flowsheet is fixed

- **Methyl nitrite.** [L] describes it as moderately toxic by inhalation, highly flammable, an oxidiser
  and a heat-sensitive explosive, and more heat-sensitive with metal oxides present. It is made and
  consumed in the loop, so avoid storage and keep the inventory low (design intent). Dilute with inert
  gas; [C] notes that higher pressure moves the lower explosion limit to lower nitrite contents. Loop
  pressure is therefore a safety choice too. Concentration limits, hot-spot and compressor temperatures,
  loss of cooling and liquid nitrite pockets need measured data and a specialist review.
- **Oxygen.** It is added to a gas that holds CO, methanol and MN. Ratio control, analysers, mixing
  and an oxygen trip are needed. Slip also damages the palladium catalyst [A].
- **Carbon monoxide and hydrogen.** CO is toxic and flammable and circulates in quantity, and hydrogen
  circulates at pressure. Leak detection, enclosure ventilation and isolation are required.
- **Nitrogen oxides.** NO and NO2 are toxic. Normal purge, start-up, trips and relief all release them, so
  the abatement must cover upset flows. For purge gas, [I] recovers MN and NO by adding oxidised
  ammonia gas and washing with methanol (for the DMC process). [M] scrubs oxalate tail gas with
  alkali and then reduces the rest with CO, to less than 200 ppm by its own claim. The local limit is open.
- **DMO solidification.** It can freeze and plug the condenser [A]; lines need heating.
- **Acidic water.** Nitric acid sets materials and effluent treatment. Materials are not selected.

These points are prompts for a hazard study, not safeguards that have been assessed.

## Library links and gaps

| Need | Library entry | State |
|---|---|---|
| Methanol | [methanol-1](../methanol-1/) | Usable for the make-up; check trace nitrogen compounds and water |
| Hydrogen | [hydrogen-1](../hydrogen-1/) | Usable; its balance is modelled as nitrogen only, so check poisons |
| Oxygen | [asu-1](../asu-1/) | Usable; argon adds to the purge |
| Carbon monoxide | **Gap** (#893) | [co2-electrolysis-bpm-1](../co2-electrolysis-bpm-1/) is a pilot of 0.1 kg/h. [syngas-residue-pox-1](../syngas-residue-pox-1/) makes mixed gas with about 4 ppm H2S and would need sulfur removal and a CO/H2 split |
| Nitrogen make-up | [nitric-acid-1](../nitric-acid-1/) | Candidate; [A] allows nitric acid. No library supply of NO |

**Missing registry slugs, proposed and not added here:** `dimethyl-oxalate` (C4H6O4), `methyl-nitrite`
(CH3NO2), `methyl-glycolate` (C3H6O3), `dimethyl-carbonate` (C3H6O3) and `1-2-butanediol` (C4H10O2).

**Model gaps.** Kinetics of the three stages, heats of reaction and heat-release limits, MN and NO
solubility in methanol, DMO/methanol/DMC and glycol/1,2-butanediol equilibria, and DMO melting in
the condenser. [E] and [F] both use NRTL-RK, a starting point for the liquid sections only. Nitric
acid and nitrogen-oxide absorption need a reactive model.

**Benchmark gaps.** No open plant balance, utility record, emission figure or measured impurity
profile was found. [E] and [F] are simulations and cannot validate another simulation.

## Next bounded deliverable

A block flow diagram with a hand balance per t glycol of the coupling and regeneration loop only. It
should close C, H, O and N, use [A] Example 1 as the check case, and vary the purge and the CO
inerts. Before that, a person has to:

1. accept or change the route, the entry's identity and the boundary;
2. choose capacity, geography and the CO source (#893);
3. choose the form of the nitrogen make-up and the fate of DMC.

The hydrogenation balance, utilities, inventory and any layout come later and need their own approval.

## Sources

All read on 2026-12-27. Patents and papers are used for facts and own calculations only: no text,
table or figure is reproduced. Patent disclosure does not establish freedom to operate.

| Id | Source and year | Locator | Access and read status | Reuse limits |
|---|---|---|---|---|
| A | [US 4 467 109 A](https://patents.google.com/patent/US4467109A/en), continuous preparation of oxalic acid diesters, 1984 | Steps 1 to 5; Example 1 | Open; description read through Example 1, later examples not evaluated | Facts only |
| B | [US 4 614 728 A](https://patents.google.com/patent/US4614728A/en), copper catalyst and glycol from oxalates, 1986 | Background; Table 1; Examples 6 and 7 | Open; read through Example 7 | Facts only |
| C | [US 5 649 322 A](https://patents.google.com/patent/US5649322A/en), alkyl nitrites, 1997 | Equations 1 to 8; description; Example 1 | Open; read in part | Facts only |
| D | [US 10 077 223 B2](https://patents.google.com/patent/US10077223B2/en), monoethylene glycol by liquid-phase hydrogenation, 2018 | Background; process conditions | Open; read in part, examples not read | Facts only; literature values are second-hand |
| E | Li, Wu and Liu, [Aspen simulation of coal to ethylene glycol](https://doi.org/10.3303/CET24114030), Chem. Eng. Trans. 114, 2024 | pp. 175 to 180, Tables 1 to 9 | Free PDF; read in full | Licence not stated in the PDF; facts only |
| F | Ma et al., [CO2 capture for coal to ethylene glycol](https://doi.org/10.3390/pr9020207), Processes 9, 207, 2021 | Sections 1 and 2, Tables 2 to 4 | Open; read to section 3.1, supplement not read | CC BY 4.0; facts only |
| G | MEGlobal, [commercial polyester grade sales specification](https://www.meglobal.biz/wp-content/uploads/2024/09/MEGlobal_Spec_EGCP_FINAL-2024.pdf), 2024 | Whole sheet | Open; read in full | Vendor document; facts only |
| H | [US 7 511 178 B2](https://patents.google.com/patent/US7511178B2/en), glycol through glycolaldehyde, 2009 | Background; process conditions | Open; read in part | Facts only |
| I | [EP 0 655 433 A1](https://patents.google.com/patent/EP0655433A1/en), dimethyl carbonate with purge-gas recovery, 1995 | Description of the recovery step | Open; excerpts read | Facts only |
| J | [US 8 574 522 B2](https://patents.google.com/patent/US8574522B2/en), hydrogen removal from CO, 2013 | Background and example results | Open; excerpts read | Facts only |
| K | Liu et al., [ammonia poisoning in DMO synthesis](https://doi.org/10.9767/bcrec.16.1.9572.1-8), Bull. Chem. React. Eng. Catal. 16(1), 1-8, 2021 | Abstract | Open; abstract only, through DOAJ | CC BY-SA 4.0; facts only |
| L | NOAA, [CAMEO Chemicals, methyl nitrite](https://cameochemicals.noaa.gov/chemical/3953), year not stated | General description; reactivity | Open; read | Facts only |
| M | [CN 102463030 A](https://patents.google.com/patent/CN102463030A/en), NOx removal from oxalate tail gas, 2012 | Abstract; background | Open; excerpts read in machine translation | Facts only |
| - | [Ethylene Glycol, Ullmann's Encyclopedia](https://doi.org/10.1002/14356007.a10_101.pub2), pub2 | Sec. 4.2 to 4.2.2, pp. 6 to 8, as given in #1564 | Licensed; pointer only, not consulted here | Nothing reused |
| - | [Oxalic Acid, Ullmann's Encyclopedia](https://doi.org/10.1002/14356007.a18_247.pub3), pub3 | Sec. 4.4, pp. 7 to 8, as given in #1564 | Licensed; pointer only, not consulted here | Nothing reused |
