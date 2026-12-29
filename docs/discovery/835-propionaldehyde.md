# Propionaldehyde by low-pressure hydroformylation of ethylene

[Issue #835](https://github.com/ChemE-as-Code/process-library/issues/835) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Recommendation: use propionaldehyde from ethylene and synthesis gas, over a homogeneous rhodium–triphenylphosphine catalyst, as the reference case for this class.** "Aldehydes" is a family, not a product, and the library already covers several of its members. Propionaldehyde is sold, has no producer in the library and is already used by one library process.

The product has its own issue, [#1222](https://github.com/ChemE-as-Code/process-library/issues/1222). Any process should be built there, with this brief as its input, so that #835 does not create a duplicate.

No process ID is selected or reserved. Calculation maturity and review are both **not assessed**. This is an unreviewed discovery brief, not a design.

Numbers in parentheses such as (1) point to the [sources](#sources). **ASSUMED** marks a choice or estimate without a source, **OPEN** a gap, and *calculated* a value derived here.

**Rule for numbers.** Process and property values come only from US patents without a copyright notice, US government publications, CC BY 4.0 or MIT sources, and this library. Company pages, news articles and foreign patents support qualitative statements only. Where they are the only place a number was found, the number is left out and the item is **OPEN**.

## Which aldehyde

| Aldehyde | Library status | Decision |
| --- | --- | --- |
| Formaldehyde, paraformaldehyde | `formaldehyde-1`, `formaldehyde-silver-1`, `paraformaldehyde-1` | Covered |
| Acetaldehyde | `acetaldehyde-1` | Covered |
| n-Butyraldehyde, isobutyraldehyde | `n-butyraldehyde-1`, with isobutyraldehyde as co-product | Covered |
| Acrolein, glutaraldehyde | `acrolein-1`, `glutaraldehyde-1` | Covered |
| Benzaldehyde | [Brief for #740](740-benzaldehyde.md) | Has its own brief |
| Crotonaldehyde, glyoxal | Issues #934 and #1021 | Left to those issues |
| **Propionaldehyde** | No producer. `ldpe-1` uses 2.7 g per kg of polymer and models it as a generic organic chemical | **Selected** |
| n-Valeraldehyde | No producer. A patent describes a plant fed with mixed butenes (2) | Variant for later. Commercial scale **OPEN** |
| 2-Ethylhexenal | Intermediate inside `2-ethylhexanol-1` | Not selected. No evidence of merchant sale was looked for |

## Product and grade

Propionaldehyde (propanal, C3H6O, CAS 123-38-6) is a merchant product: Perstorp (3) and Eastman (4) both publish sales specifications covering assay, water and acidity. Those documents are copyrighted and state no open licence, so their limits are not repeated here.

Perstorp names propionic acid first among its uses (3). Others are n-propanol and trimethylolethane (5). A propionaldehyde expansion in Texas was built to support a methyl methacrylate plant (6).

**The reference product is liquid propionaldehyde at 99.0 wt%** (**ASSUMED**). This is a modelling choice, not a limit taken from a producer. No eligible source for a sales grade was found, so acceptance limits for assay, water and acidity stay **OPEN**.

The other 1.0 wt% is modelled as 2-methyl-2-pentenal (0.84 wt%) and water (0.16 wt%), the two products of propionaldehyde condensing with itself (**ASSUMED**). A real product may hold other impurities. The balance below is per kg of this product, impurities included.

## Routes and demonstrated scale

| Route | Demonstrated scale | Process evidence | Decision |
| --- | --- | --- | --- |
| **Ethylene, homogeneous Rh–triphenylphosphine, low pressure** | Commercial: one of the first two plants of this process made propionaldehyde at Texas City (2, col. 1, ll. 30–43). Its capacity is **OPEN** | Reactor inlet and outlet gas (1); over 95% conversion after two stages (11, Example 2) | **Selected** |
| Ethylene, solid Rh catalyst on a porous polymer, fixed bed | Commercial plant for propanal/n-propanol at Ningbo reported in a press release (9). Capacity and running time **OPEN** here: no openly licensed source found | No conversion, selectivity or product split in the source read | Variant. No open balance found |
| Ethylene, water-soluble Rh catalyst, two liquid phases | Laboratory only in the source read: 2 L reactor (10, col. 31, ll. 50–52), catalyst used for over 9,000 h (10, col. 32, ll. 18–22) | Over 99.0% conversion of the reaction gases and over 99.5% aldehyde selectivity at 45–90 °C and 1.0–2.5 MPa (10, col. 32, ll. 9–10 and 22–26) | Variant. Same principle as `n-butyraldehyde-1` |
| Ethylene, water-soluble cobalt catalyst | Laboratory only in the source read. Conventional cobalt route: scale **OPEN** | 120–140 °C and 3.0–5.0 MPa (10, col. 33, ll. 3–5) | Rejected. Harsher conditions than the rhodium case in the same patent |
| Dilute ethylene from a cracker, Rh–triphenylphosphine | 500 ml autoclave (12, col. 11, ll. 4–8) | 65% conversion at 90 °C (12, Example 2 and Table 2, col. 11, ll. 31–43) | Variant for feed only |
| n-Propanol oxidation | Listed as industrial (5); scale **OPEN** | None collected | Rejected. n-Propanol is itself made from propionaldehyde |
| Acrolein hydrogenation | Listed as industrial (5); scale **OPEN** | None collected | Rejected for lack of data |
| Propylene oxide isomerisation; by-product of propylene oxidation to acetone | Listed as industrial (7); scale **OPEN** | None collected | Rejected for lack of data |

**Other plants, none of which settles the selected route:**

- Oxea, later OQ Chemicals, announced propionaldehyde and propanol units at Bay City, Texas (13), and later reported mechanical completion of a propionaldehyde expansion there (6). Neither article names the feed or catalyst.
- BASF licenses an ethylene route (15). That is a licensor's page, not a named plant.

These sources are copyrighted news and company pages, so the capacities they state are not used. **Capacity of every plant named above: OPEN.**

**Why the homogeneous route:** it is the only route found with an open gas balance around the reactor, and a commercial plant is documented in (2). If the owner of #1222 puts proven size first, the fixed-bed route should be revisited.

## Proposed basis

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 kg of product at 99.0 wt% propionaldehyde (990 g contained), at the plant gate | Choice made here; purity **ASSUMED** |
| Capacity | **OPEN**. 100 kt/a is used below only to show supply quantities. It is the size a conceptual design took as a midscale n-propanol plant (14), not a reported propionaldehyde capacity | **ASSUMED** |
| Ethylene | Taken as pure, from `ethylene-1` | **ASSUMED** |
| Synthesis gas | H2 and CO at 1:1, free of inerts | Ratio as in (10, col. 31, ll. 41–42). (11) uses H2 to CO of about 1.03–1.04 (col. 26, ll. 15 and 38). Purity **ASSUMED** |

**Inside:** final feed purification, reactor with cooling, gas recycle and compressor, condensation, stripping of dissolved ethylene with fresh synthesis gas, product distillation, catalyst handling on site.

**Outside:** ethylene and synthesis gas production, rhodium refining, use of the off-gas as fuel, and conversion to propanol, propionic acid or methacrylate.

### Process steps

1. **Reaction.** C2H4 + CO + H2 → C2H5CHO. The Celanese example runs at 115 °C and 35 atm (1, col. 11, l. 60 to col. 12, l. 4). An earlier process claims a wider range, about 50–130 °C at less than about 400 psia, or 2.8 MPa (8, col. 3, ll. 54–57). (11) gives 60–140 °C (col. 26, l. 43).
2. **Product removal.** In (1) and (8) the recycle gas carries the product out as vapour and the catalyst stays in the reactor. In (11, col. 26, ll. 44–46) a crude liquid leaves and the aldehyde is distilled from the catalyst.
3. **Condensation.** The gas is cooled to 50 °C. The condensate is crude aldehyde and the gas returns (1, col. 12, ll. 33–39).
4. **Stripping.** Dissolved gas is taken out of the crude and returned to the reactor. (2, col. 1, ll. 49–53) describes a stripping column for this in the butyraldehyde plant; (7) strips with fresh synthesis gas. Conditions **OPEN**.
5. **Distillation.** The product goes overhead and heavies leave at the bottom (7). Temperatures, pressure and reflux **OPEN**.

The first choice to settle is gas recycle or liquid recycle. The balance below holds for either, because it covers only what crosses the plant boundary.

## Mass balance

### Check of the published reactor data

Example 2 of (1) gives the gas entering (col. 12, ll. 2–13) and leaving (ll. 38–43) the reactor. The outlet flow is not printed, but 20.5 mol of propionaldehyde at 14.1 mol% gives 145.4 mol. All values are mol per hour and litre of catalyst solution (*calculated*):

| Component | In | Out | Change |
| --- | ---: | ---: | ---: |
| Ethylene | 18.95 | 1.89 | −17.06 |
| Carbon monoxide | 35.24 | 18.46 | −16.78 |
| Hydrogen | 107.15 | 92.18 | −14.97 |
| Propionaldehyde | 3.54 | 20.50 | +16.96 |
| Ethane | 1.06 | 1.16 | +0.10 |

- **Carbon from ethylene closes.** 17.06 mol is consumed and 16.96 + 0.10 = 17.06 mol appears as product and ethane. The product also matches the 16.9 mol stated in the patent (ll. 44–47).
- **Selectivity is 16.96 / 17.06 = 99.4%, conversion per pass 90%.** The ethane figure is weak: it is the difference of two rounded numbers, and rounding alone allows anything from zero to about 0.27 mol. Selectivity is therefore about 98.4–100%.
- **Hydrogen does not close.** 17.06 mol should be consumed and only 14.97 mol is, a gap of 2.1 mol or 12%. Rounding does not explain it. The printed hydrogen figures should not be used to set hydrogen demand.
- **Heavies are small.** The outlet gas has about 0.0002 mol% each of methylpentanal and an ester, and the patent says heavies do not build up appreciably (1, col. 12, ll. 38–52).

### Assumptions

- **Ethylene conversion over the whole plant: 95%.** This is the lower limit stated for two reactor stages with rhodium and triphenylphosphine (11, col. 26, ll. 53–54). Using it as the overall figure, with no credit for recycling the off-gas, is **ASSUMED**. The example describes a process without run data. Other statements are above 90% for the same type of catalyst (11, col. 26, ll. 22–23), above 98% for several stages with a phosphite ligand (11, col. 27, ll. 8–10 and 22), and above 99.0% of the reaction gases, not ethylene alone, for the water-soluble catalyst (10, col. 32, ll. 22–25).
- **Selectivity: 99.4%** from the check above, with the rest going to ethane. It counts the propionaldehyde formed in the reactor, before any of it condenses.
- **Synthesis gas: 1.05 mol each of H2 and CO per mol of ethylene**. **ASSUMED**, inside the range 1.00–1.11 that follows from C2H4:CO:H2 = (0.9–1):1:1 in (10, col. 31, ll. 41–42). That process uses the water-soluble catalyst.
- **Impurities: 10.0 g per kg of product**, formed by 2 C3H6O → C6H10O + H2O and all left in the product. **ASSUMED**. Distillation would remove most 2-methyl-2-pentenal formed before it, so this stands for condensation in the product afterwards.
- Heavies leaving as a separate stream, propanol, dissolved gas in the product and distillation losses are set to zero. **ASSUMED**. (11) mentions some propanol without an amount.

### Result

Atomic masses are 12.011 (C), 1.008 (H) and 15.999 (O), which agree with (17) to within 0.01%. Per kg of product at 99.0 wt%:

- Propionaldehyde in the product: 990.0 / 58.080 = 17.045 mol
- Propionaldehyde condensed to impurities: 10.0 / 58.080 = 0.172 mol, giving 0.086 mol each of 2-methyl-2-pentenal and water
- Propionaldehyde formed in the reactor: 17.045 + 0.172 = 17.218 mol (unrounded amounts)
- Ethylene fed: 17.218 / (0.95 × 0.994) = 18.233 mol
- Ethylene left over: 0.05 × 18.233 = 0.912 mol
- Ethane formed: 18.233 × 0.95 × 0.006 = 0.104 mol
- CO fed: 1.05 × 18.233 = 19.145 mol; left over: 19.145 − 17.218 = 1.927 mol
- H2 fed: 19.145 mol; left over: 19.145 − 17.218 − 0.104 = 1.823 mol

| Per kg of product at 99.0 wt% | g | C, g | H, g | O, g |
| --- | ---: | ---: | ---: | ---: |
| Ethylene | 511.5 | 438.0 | 73.5 | 0.0 |
| Carbon monoxide | 536.2 | 229.9 | 0.0 | 306.3 |
| Hydrogen | 38.6 | 0.0 | 38.6 | 0.0 |
| **In** | **1,086.4** | **667.9** | **112.1** | **306.3** |
| Product: propionaldehyde | 990.0 | 614.2 | 103.1 | 272.7 |
| Product: 2-methyl-2-pentenal | 8.4 | 6.2 | 0.9 | 1.4 |
| Product: water | 1.6 | 0.0 | 0.2 | 1.4 |
| *Product, total* | *1,000.0* | *620.4* | *104.1* | *275.5* |
| Off-gas: ethylene | 25.6 | 21.9 | 3.7 | 0.0 |
| Off-gas: ethane | 3.1 | 2.5 | 0.6 | 0.0 |
| Off-gas: carbon monoxide | 54.0 | 23.1 | 0.0 | 30.8 |
| Off-gas: hydrogen | 3.7 | 0.0 | 3.7 | 0.0 |
| **Out** | **1,086.4** | **667.9** | **112.1** | **306.3** |

**Residual: 0.0 g in total and for each element** before rounding; printed rows can differ from the totals by 0.1 g. This shows that the arithmetic is consistent, not that a plant would perform this way.

**Effect of the impurity assumption.** The condensation pair contains the same elements as the propionaldehyde it came from, so feeds and off-gas do not depend on how much condenses. If the 10.0 g were instead water carried in with a feed, only 990.0 g of propionaldehyde would be formed. Ethylene, synthesis gas and off-gas would then all be 1.0% lower (ethylene 506.4 g) and 10.0 g of water would be added to the inputs. Between these two cases the feeds differ by 1%.

**Stoichiometric cross-check.** At full conversion and selectivity, 1 kg of product needs 483.0 g of ethylene, 482.3 g of CO and 34.7 g of H2, which add up to 1,000.0 g. The base case uses 5.9% more ethylene and 11.2% more of each synthesis gas component.

**The balance does not describe the loop in (1).** That gas holds 63.4% hydrogen and only 1.3% ethylene. Purging it until 5% of the ethylene fed is lost would also discard about 0.912 × 63.4 / 1.3 = 44 mol of hydrogen per kg of product, more than twice what the reaction uses. The purge must be sized from the inerts in the real feeds.

### Sensitivity

All cases are per kg of product at 99.0 wt%, with the same impurities.

| Case | Ethylene, g | CO, g | H2, g | Off-gas, g | Off-gas, MJ |
| --- | ---: | ---: | ---: | ---: | ---: |
| Base | 511 | 536 | 38.6 | 86 | 2.3 |
| Conversion 90% (11, Example 1) | 540 | 566 | 40.7 | 147 | 4.2 |
| Conversion 98% (11, Example 3, phosphite ligand) | 496 | 520 | 37.4 | 53 | 1.3 |
| Conversion 99% (10, Example 6, water-soluble catalyst) | 491 | 515 | 37.0 | 42 | 1.0 |
| Selectivity 98.4%, the lower rounding limit above | 517 | 542 | 39.0 | 97 | 2.7 |
| Synthesis gas at 1.00 mol per mol (10) | 511 | 511 | 36.8 | 59 | 1.9 |
| Synthesis gas at 1.11 mol per mol (10) | 511 | 567 | 40.8 | 120 | 2.9 |

The conversion cases use the limits the patents state ("above" a value) as if they were exact. **ASSUMED.**

### Off-gas energy and reaction heat

All formation enthalpies are for ideal gases at 298.15 K from the property table of NASA/TP-2002-211556 (16), at the printed pages given:

| Species | Formation enthalpy, kJ/mol | Page in (16) |
| --- | ---: | ---: |
| Carbon monoxide | −110.535 | 14 |
| Carbon dioxide | −393.510 | 15 |
| Ethylene | 52.500 | 15 |
| Ethane | −83.852 | 16 |
| Propionaldehyde | −186.000 | 16 |
| Hydrogen | 0.000 | 21 |
| Water vapour | −241.826 | 21 |

The lower heating value (LHV) of each off-gas component is the heat of complete combustion to CO2 and water vapour (*calculated*):

| Component | LHV from the enthalpies above, kJ/mol | Off-gas, mol per kg of product | Energy, kJ per kg of product |
| --- | --- | ---: | ---: |
| Ethylene | 2 × 393.510 + 2 × 241.826 + 52.500 = 1,323.2 | 0.912 | 1,206 |
| Ethane | 2 × 393.510 + 3 × 241.826 − 83.852 = 1,428.6 | 0.104 | 148 |
| Carbon monoxide | 393.510 − 110.535 = 283.0 | 1.927 | 545 |
| Hydrogen | 241.826 | 1.823 | 441 |
| **Total** | | | **2,341** |

**The off-gas in the base case carries 2.3 MJ (LHV) per kg of product.** The last column uses unrounded amounts. Inerts and heavies are not included.

**Heat of reaction.** −186.000 − (52.500 − 110.535 + 0) = −128.0 kJ/mol, so the main reaction releases 17.218 × 128.0 = 2.2 MJ per kg of product with all species as gases at 25 °C (*calculated*). Ethane formation adds less than 0.02 MJ. The heat of condensing 0.172 mol to impurities is left out. Steam and power demand are **OPEN**.

### Catalyst

| Item | Value | Status |
| --- | --- | --- |
| Rhodium in the catalyst solution | 0.001 mol/L (1, col. 12, table after l. 17). For the water-soluble catalyst, 30–50 ppm in the aqueous phase (10, col. 31, ll. 34–36) | Sourced |
| Triphenylphosphine in the solution | 0.6 wt%, 0.022 mol/L (1, same table) | Sourced |
| Inventory at the rate in (1) | About 0.10 g of rhodium and 5.9 g of triphenylphosphine per kg/h of product | *Calculated* |
| Rhodium lost with the product | **OPEN** | No eligible source found |
| Triphenylphosphine use | **OPEN** | No source found |
| Catalyst life | **OPEN**. (1, col. 12, ll. 51–52) says only that activity is stable for extended periods. The over 9,000 h in (10, col. 32, ll. 18–22) is for the water-soluble catalyst | No figure for this route |

An inventory is not a consumption. Neither figure should be entered as an annual use without a catalyst life and a recovery rate.

## Supply chain

| Need | At 100 kt/a of 99.0 wt% product (**ASSUMED**, illustration) | Library source |
| --- | --- | --- |
| Ethylene | 51.1 kt/a | `ethylene-1`, 1,000 kt/a: about 5% |
| Synthesis gas | 57.5 kt/a | No 1:1 gas in the library, see below |
| Rhodium, triphenylphosphine | **OPEN** | Not checked |

`syngas-residue-pox-1` makes gas with 50.0 mol% CO, 46.4% H2, 2.9% CO2 and about 4 ppm H2S. Using it would need about 1.4 mol (2.8 g) of extra hydrogen per kg of product, a check on CO2 build-up in the loop, and sulphur removal. For comparison, (12, claim 15, col. 12, ll. 23–25) limits sulphur, chlorine and nitrogen compounds together to 1 ppm by weight in its hydrocarbon feed.

A producer would close the propionaldehyde gap in `ldpe-1`, which needs about 0.8 kt/a at 300 kt/a of polymer (*calculated*). It would also supply the route in the [trimethylolethane brief](1421-trimethylolethane.md).

## Hazards to address in a design

- **Fire.** Flash point 15 °F (about −9 °C), boiling point 120 °F (about 49 °C), flammable range 2.9–17 vol%. (18) credits all four values to the US National Toxicology Program (NTP), 1992.
- **Peroxides and polymerisation.** It may form explosive peroxides and can polymerise with acids or caustics (18, credited to NTP, 1992). Perstorp's product is handled under strictly controlled conditions (3).
- **Synthesis gas.** Carbon monoxide is toxic and hydrogen is flammable, both under pressure in a recycle loop.

This list is a starting point, not a hazard review.

## Open questions

1. Capacity and current status of plants on the selected route, including Texas City, and of the fixed-bed plant, from sources that may be reused.
2. Gas recycle or liquid recycle for the reference flowsheet.
3. Ethane and heavies formation from a source with more precise analyses.
4. The hydrogen gap in Example 2 of (1).
5. Rhodium and triphenylphosphine consumption, and catalyst life.
6. Inerts in the ethylene and synthesis gas, which set the purge.
7. Steam, power and cooling demand.
8. Product grade: a buyer's requirement or an openly licensed specification to confirm or replace the assumed 99.0 wt%, with the real impurities and the limits for water and acidity.
9. Patent status, which was not analysed. (5), (7), (10) and (11) are recent enough to need a check.

**Next step:** the owner of #1222 confirms the route and capacity, then draws a block flow diagram with the gas recycle, stripper and purge. `n-butyraldehyde-1` is the nearest template, but it uses a water-soluble catalyst and must split two isomers.

## Sources

Only facts are used, restated in our own form; no text, table or figure is reproduced. Patent columns and lines were read from the page scans and can be off by a line where the printed line numbers fall between lines of text.

**Reuse of US patents.** The [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) say that the text and drawings of a patent are typically not subject to copyright restrictions, apart from material under a copyright notice as allowed by 37 CFR 1.71(d)–(e) and 1.84(s). No such notice was found in the patents listed here. This concerns reuse of the text, not the right to practise the invention.

### Sources of numbers

| No. | Source | Read | Reuse |
| --- | --- | --- | --- |
| 1 | Celanese, [US 4,329,511 A, Hydroformylation process improved by choice of reaction solvent and control of product stripping parameters](https://patents.google.com/patent/US4329511A/en), 1982 | Example 2, col. 11, l. 59 to col. 12, l. 63 | US patent, see above |
| 2 | Davy McKee, [US 4,287,369 A, Hydroformylation of alkenes to aldehydes](https://patents.google.com/patent/US4287369A/en), 1981 | Cols. 1–2 and the n-valeraldehyde flowsheet | US patent, see above |
| 8 | Union Carbide, [US 4,247,486 A, Cyclic hydroformylation process](https://patents.google.com/patent/US4247486A/en), 1981 | Col. 3, ll. 38–68 | US patent, see above |
| 10 | Swedish Biofuels, [US 12,559,691 B2, Method for producing motor fuel from ethanol](https://patents.google.com/patent/US12559691B2/en), 24 February 2026 | Example 6, rhodium: col. 31, l. 28 to col. 32, l. 26. Metal content col. 31, ll. 34–36; temperature and pressure ll. 39–41; feed ratio ll. 41–42; reactor ll. 50–52; service life col. 32, ll. 18–22; conversion and selectivity ll. 22–26. Example 8, cobalt: conditions col. 33, ll. 3–5 | US patent, see above |
| 11 | DP&PL, [US 10,155,710 B1, Processes for making C3 products from ethylene and syngas using hydroformylation strategies](https://patents.google.com/patent/US10155710B1/en), 18 December 2018 | Examples 1–3: col. 26, l. 8 to col. 27, l. 23. Process descriptions without run data | US patent, see above |
| 12 | [US 6,049,011 A, Hydroformylation process](https://patents.google.com/patent/US6049011A/en), 2000 | Examples 1–2 (col. 11), claim 15 (col. 12) | US patent, see above |
| 14 | Nabera and others, [Biogas Could Enable Cost-Effective Defossilization of n-Propanol and Its Derivatives](https://doi.org/10.1021/acssuschemeng.5c13160), ACS Sustainable Chemistry & Engineering 14 (2026) | Methods, "Process Simulation": plant size only | CC BY 4.0 |
| 16 | McBride, Zehe and Gordon, [NASA Glenn Coefficients for Calculating Thermodynamic Properties of Individual Species](https://ntrs.nasa.gov/citations/20020085330), NASA/TP-2002-211556, 2002 | Table of properties at 298.15 K, printed pp. 14–16 and 21. The report compiles earlier work, which was not read | US government report; its NASA record says public use permitted, no third-party material |
| 17 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2 | `chemicals.elements.periodic_table`, atomic masses | MIT licence |
| 18 | NOAA, [CAMEO Chemicals, Propionaldehyde](https://cameochemicals.noaa.gov/chemical/1385) | Only values credited there to NTP, 1992 | US government data. The [CAMEO terms](https://cameochemicals.noaa.gov/help/reference/terms_and_conditions.htm) reserve data of named third parties (such as NFPA ratings), none of which is used |
| 20 | This library: `coverage.yaml`, `chemicals.yaml` and the process folders named above | December 2026 | CC BY 4.0 |

### Sources of qualitative statements only

No open licence was established for these. No process, product or capacity value is taken from them.

| No. | Source | Used for |
| --- | --- | --- |
| 3 | Perstorp, [Propionaldehyde product data sheet](https://www.perstorp.com/-/media/files/perstorp/ods_import/pds/propionaldehyde/pds_propionaldehyde_eng-2131.pdf), 28 May 2025 | Product is sold; main use; handling |
| 4 | Eastman, [Propionaldehyde sales specification 00436-7](https://www.eastman.com/supplemental/salespecs/71000129.pdf), 20 July 2021 | Product is sold |
| 5 | PetroChina Jilin Chemical Engineering, [CN 113214058 A, Propionaldehyde by ethylene hydroformylation, liquid-phase circulation](https://patents.google.com/patent/CN113214058A/en), filed 2021 | Background section, machine translation: uses and other routes |
| 6 | CHEManager, [OQ Chemicals completes US propionaldehyde expansion](https://chemanager-online.com/en/news/oq-chemicals-completes-us-propionaldehyde-expansion), 16 April 2024 | Bay City expansion and its purpose |
| 7 | [CN 102115433 A, Synthesis of propionaldehyde by low-pressure carbonylation of ethylene](https://patents.google.com/patent/CN102115433A/en), 2011 | Machine translation: other routes, stripping and distillation steps |
| 9 | EurekAlert, [Heterogeneous ethylene hydroformylation, industrial production of propanal/n-propanol](https://www.eurekalert.org/news-releases/952838), 2022 | Existence and place of the fixed-bed plant. A press release; the paper behind it was not read |
| 13 | CHEManager, [Oxea builds new propanol unit in Texas](https://www.chemanager-online.com/en/news/oxea-builds-new-propanol-unit-in-texas), 21 March 2017 | Announced units at Bay City |
| 15 | BASF, [SYNCRA Oxo-C3 licensing page](https://chemicals.basf.com/global/en/Petrochemicals/Technology-Licensing/Oxo-C3), read December 2026 | Ethylene route is offered for licence |
| 19 | [Aldehydes, Aliphatic, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a01_321.pub3) | Scope notes in #835 only; not accessed |
