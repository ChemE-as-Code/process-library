# Propionaldehyde by low-pressure hydroformylation of ethylene

[Issue #835](https://github.com/ChemE-as-Code/process-library/issues/835) · P3 ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Recommendation: use propionaldehyde from ethylene and synthesis gas, over a homogeneous rhodium–triphenylphosphine catalyst, as the reference case for this class.** "Aldehydes" is a family, not a product, and the library already covers several of its members. Propionaldehyde is sold, has no producer in the library and is already used by one library process.

The product has its own issue, [#1222](https://github.com/ChemE-as-Code/process-library/issues/1222). Any process should be built there, with this brief as its input, so that #835 does not create a duplicate.

No process ID is selected or reserved. Calculation maturity and review are both **not assessed**. This is an unreviewed discovery brief, not a design.

Numbers in parentheses such as (1) point to the [sources](#sources). **ASSUMED** marks a choice or estimate without a source, **OPEN** a gap, and *calculated* a value derived here.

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

Propionaldehyde (propanal, C3H6O, CAS 123-38-6) is a merchant product:

| Property | Perstorp (3) | Eastman (4) |
| --- | --- | --- |
| Assay | At least 99.0%, water-free basis | At least 97.0 wt% |
| Water | 0.8–1.5 wt% | At most 2.5 wt% |
| Acidity as propionic acid | At most 0.20% | At most 0.30 wt% |

Perstorp names propionic acid first among its uses (3). Others are n-propanol and trimethylolethane (5). A propionaldehyde expansion in Texas was built to support a methyl methacrylate plant (6).

**Reference grade: at least 99.0% on a water-free basis**, as in (3). The water in that specification is not in the balance below. Whether it is added on purpose is **OPEN**.

## Routes and demonstrated scale

| Route | Demonstrated scale | Process evidence | Decision |
| --- | --- | --- | --- |
| **Ethylene, homogeneous Rh–triphenylphosphine, low pressure** | Commercial: one of the first two plants of this process made propionaldehyde at Texas City (2, col. 1, ll. 30–43). Its capacity is **OPEN** | Reactor inlet and outlet gas (1); three flowsheets with conversion and purity (5, 7, 8) | **Selected** |
| Ethylene, solid Rh catalyst on a porous polymer, fixed bed | 50 kt/a of propanal/n-propanol at Ningbo, started August 2020, 22 months of stable running reported (9) | No conversion, selectivity or product split in the source read | Variant. Best-documented size, but no open balance found |
| Ethylene, water-soluble Rh catalyst, two liquid phases | Laboratory only in the sources read: 2 L reactor, catalyst used for over 9,000 h (10) | 93.3% conversion at 80 °C and 3.0 MPa (11, Example 1) | Variant. Same principle as `n-butyraldehyde-1` |
| Ethylene, cobalt, high pressure | Described as the early industrial method; tonnage **OPEN** | 150–200 °C, 20–30 MPa, about 90% conversion (5, background) | Rejected. Harsher conditions and lower conversion |
| Dilute ethylene from a cracker, Rh–triphenylphosphine | 500 ml autoclave (12, col. 11) | 65% conversion at 90 °C (12, Example 2) | Variant for feed only |
| n-Propanol oxidation | Listed as industrial (5); scale **OPEN** | None collected | Rejected. n-Propanol is itself made from propionaldehyde |
| Acrolein hydrogenation | Listed as industrial (5); scale **OPEN** | None collected | Rejected for lack of data |
| Propylene oxide isomerisation; by-product of propylene oxidation to acetone | Listed as industrial (7); scale **OPEN** | None collected | Rejected for lack of data |

**Other capacity statements, none of which settles the selected route:**

- Oxea announced 40 kt/a of propionaldehyde and 100 kt/a of propanol at Bay City, Texas, in 2017 (13). The propanol unit started in 2018 (14). Neither article names the feed or catalyst.
- OQ Chemicals, the former Oxea, reported mechanical completion of a propionaldehyde expansion there in April 2024 (6). No tonnage is given.
- BASF licenses an ethylene route and says it scales beyond 150 kt/a (15). That is a licensor's claim, not a named plant.

**Why the homogeneous route although Ningbo has the clearer tonnage:** it is the only route found with an open gas balance around the reactor. If the owner of #1222 puts proven size first, the fixed-bed route should be revisited.

## Proposed basis

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 kg of contained propionaldehyde, in product of at least 99.0% (water-free), at the plant gate | Choice made here |
| Capacity | **OPEN**. 50 kt/a is a reasonable starting point, between the announced and reported sizes above | **ASSUMED** if used |
| Ethylene | Taken as pure, from `ethylene-1` | **ASSUMED** |
| Synthesis gas | H2 and CO at 1:1, free of inerts | Ratio as fed in (11, Example 1); purity **ASSUMED** |

**Inside:** final feed purification, reactor with cooling, gas recycle and compressor, condensation, stripping of dissolved ethylene with fresh synthesis gas, product distillation, catalyst handling on site.

**Outside:** ethylene and synthesis gas production, rhodium refining, use of the off-gas as fuel, and conversion to propanol, propionic acid or methacrylate.

### Process steps

1. **Reaction.** C2H4 + CO + H2 → C2H5CHO. The Celanese example runs at 115 °C and 35 atm (1, col. 11, l. 60 to col. 12, l. 4). Later Chinese designs are milder: 80 °C and 1.5 MPa (7), or 78 °C and 1.1 MPa (8).
2. **Product removal.** In (1) and (7) the recycle gas carries the product out as vapour and the catalyst stays in the reactor. In (5) and (8) the liquid leaves and the catalyst returns from an evaporator or column.
3. **Condensation.** The gas is cooled to 50 °C. The condensate is crude aldehyde and the gas returns (1, col. 12, ll. 33–39).
4. **Stripping.** Fresh synthesis gas takes dissolved ethylene and ethane out of the crude and back to the reactor (7, 8).
5. **Distillation.** The product goes overhead and heavies leave at the bottom, at 50 °C top and 95 °C bottom in (7).

The first choice to settle is gas recycle or liquid recycle. The balance below holds for either, because it covers only what crosses the plant boundary.

## Mass balance

### Check of the published reactor data

Example 2 of (1) gives the gas entering and leaving the reactor. The outlet flow is not printed, but 20.5 mol of propionaldehyde at 14.1 mol% gives 145.4 mol. All values are mol per hour and litre of catalyst solution (*calculated*):

| Component | In | Out | Change |
| --- | ---: | ---: | ---: |
| Ethylene | 18.95 | 1.89 | −17.06 |
| Carbon monoxide | 35.24 | 18.46 | −16.78 |
| Hydrogen | 107.15 | 92.18 | −14.97 |
| Propionaldehyde | 3.54 | 20.50 | +16.96 |
| Ethane | 1.06 | 1.16 | +0.10 |

- **Carbon from ethylene closes.** 17.06 mol is consumed and 16.96 + 0.10 = 17.06 mol appears as product and ethane. The product also matches the 16.9 mol stated in the patent.
- **Selectivity is 16.96 / 17.06 = 99.4%, conversion per pass 90%.** The ethane figure is weak: it is the difference of two rounded numbers, and rounding alone allows anything from zero to about 0.27 mol. Selectivity is therefore about 98.4–100%.
- **Hydrogen does not close.** 17.06 mol should be consumed and only 14.97 mol is, a gap of 2.1 mol or 12%. Rounding does not explain it. The printed hydrogen figures should not be used to set hydrogen demand.
- **Heavies are small.** The outlet gas has about 0.0002 mol% each of methylpentanal and an ester, and the patent says heavies do not build up appreciably (1, col. 12, ll. 39–52).

### Assumptions

- **Ethylene conversion over the whole plant: 98%**, from (5, Example 2). Other examples give 92% (7), 96% (8) and 95–98.5% (5).
- **Selectivity: 99.4%** from the check above, with the rest going to ethane.
- **Synthesis gas: 1.05 mol each of H2 and CO per mol of ethylene**, the feed ratio of the first example in (16), whose stated range is 1.0–1.1. That process feeds mixed ethylene and propylene to a water-soluble catalyst, so its use here is **ASSUMED**.
- Heavies, dissolved gas in the product and distillation losses are set to zero. **ASSUMED**; feed use is therefore a lower bound.

### Result

Per kg of propionaldehyde, or 1000 / 58.080 = 17.218 mol:

- Ethylene fed: 17.218 / (0.98 × 0.994) = 17.675 mol
- Ethylene left over: 0.02 × 17.675 = 0.354 mol
- Ethane formed: 17.675 × 0.98 × 0.006 = 0.104 mol
- CO fed: 1.05 × 17.675 = 18.559 mol; left over: 18.559 − 17.218 = 1.341 mol
- H2 fed: 18.559 mol; left over: 18.559 − 17.218 − 0.104 = 1.237 mol

| Per kg of propionaldehyde | g | C, g | H, g | O, g |
| --- | ---: | ---: | ---: | ---: |
| Ethylene | 495.9 | 424.6 | 71.3 | 0.0 |
| Carbon monoxide | 519.8 | 222.9 | 0.0 | 296.9 |
| Hydrogen | 37.4 | 0.0 | 37.4 | 0.0 |
| **In** | **1,053.1** | **647.5** | **108.7** | **296.9** |
| Propionaldehyde | 1,000.0 | 620.4 | 104.1 | 275.5 |
| Off-gas: ethylene | 9.9 | 8.5 | 1.4 | 0.0 |
| Off-gas: ethane | 3.1 | 2.5 | 0.6 | 0.0 |
| Off-gas: carbon monoxide | 37.6 | 16.1 | 0.0 | 21.5 |
| Off-gas: hydrogen | 2.5 | 0.0 | 2.5 | 0.0 |
| **Out** | **1,053.1** | **647.5** | **108.7** | **296.9** |

**Residual: 0.0 g in total and for each element** before rounding. This shows that the arithmetic is consistent, not that a plant would perform this way.

**Stoichiometric cross-check.** At full conversion and selectivity, 1 kg needs 483.0 g of ethylene, 482.3 g of CO and 34.7 g of H2, which add up to 1,000.0 g. The base case uses 2.7% more ethylene and 7.8% more of each synthesis gas component.

**The balance does not describe the loop in (1).** That gas holds 63.4% hydrogen and only 1.3% ethylene. Purging it until 2% of the ethylene is lost would also discard about 17 mol of hydrogen per kg of product, as much as the reaction uses. The purge must be sized from the inerts in the real feeds.

### Sensitivity

| Case | Ethylene, g | CO, g | H2, g | Off-gas, g |
| --- | ---: | ---: | ---: | ---: |
| Base | 496 | 520 | 37.4 | 53 |
| Conversion 92% (7) | 528 | 554 | 39.9 | 122 |
| Conversion 98.5% (5, Example 3) | 493 | 517 | 37.2 | 48 |
| Selectivity 98%, the lower limit claimed in (11) | 503 | 527 | 37.9 | 68 |
| Synthesis gas at 1.00 mol per mol | 496 | 495 | 35.6 | 27 |
| Synthesis gas at 1.10 mol per mol | 496 | 545 | 39.2 | 80 |

Overall ethylene conversion matters most. The off-gas in the base case carries about 1.3 MJ per kg of product (*calculated*, lower heating value).

**Heat.** The reaction releases about 128 kJ/mol, or 2.2 MJ per kg of product, with all species as gases at 25 °C (*calculated* from formation enthalpies in (17)). Steam and power demand are **OPEN**.

### Catalyst

| Item | Value | Status |
| --- | --- | --- |
| Rhodium in the catalyst solution | 100 ppm (7, example); 75 ppm (8, example); 0.001 mol/L (1, col. 12 table) | Sourced |
| Triphenylphosphine in the solution | 2.0 wt% (7); 3 wt% (8); 0.6 wt% (1) | Sourced |
| Inventory at the rate in (1) | About 0.10 g of rhodium and 5.9 g of triphenylphosphine per kg/h of product | *Calculated* |
| Rhodium lost with the product | **OPEN** for this route. For the water-soluble catalyst, 0.026 ppm in the crude (11, Example 2) | Indication only |
| Triphenylphosphine use | **OPEN** | No source found |
| Catalyst life | **OPEN**. (1) says only that activity is stable for extended periods | No figure |

An inventory is not a consumption. Neither figure should be entered as an annual use without a catalyst life and a recovery rate.

## Supply chain

| Need | At 50 kt/a (illustration) | Library source |
| --- | --- | --- |
| Ethylene | 24.8 kt/a | `ethylene-1`, 1,000 kt/a: about 2.5% |
| Synthesis gas | 27.9 kt/a | No 1:1 gas in the library, see below |
| Rhodium, triphenylphosphine | **OPEN** | Not checked |

`syngas-residue-pox-1` makes gas with 50.0 mol% CO, 46.4% H2, 2.9% CO2 and about 4 ppm H2S. Using it would need about 1.3 mol (2.7 g) of extra hydrogen per kg of product, a check on CO2 build-up in the loop, and sulphur removal. For comparison, (12, claim 15) limits sulphur, chlorine and nitrogen compounds together to 1 ppm by weight in its hydrocarbon feed.

A producer would close the propionaldehyde gap in `ldpe-1`, which needs about 0.8 kt/a at 300 kt/a of polymer (*calculated*). It would also supply the route in the [trimethylolethane brief](1421-trimethylolethane.md).

## Hazards to address in a design

- **Fire.** Flash point 15 °F (about −9 °C), boiling point 120 °F (about 49 °C), flammable range 2.9–17 vol% (18).
- **Peroxides and polymerisation.** It may form explosive peroxides and can polymerise with acids or caustics (18). Perstorp's product is handled under strictly controlled conditions (3).
- **Synthesis gas.** Carbon monoxide is toxic and hydrogen is flammable, both under pressure in a recycle loop.

This list is a starting point, not a hazard review.

## Open questions

1. Capacity and current status of plants on the selected route, including Texas City.
2. Gas recycle or liquid recycle for the reference flowsheet.
3. Ethane and heavies formation from a source with more precise analyses.
4. The hydrogen gap in Example 2 of (1).
5. Rhodium and triphenylphosphine consumption, and catalyst life.
6. Inerts in the ethylene and synthesis gas, which set the purge.
7. Steam, power and cooling demand.
8. Why the merchant grade in (3) contains water.
9. Patent status, which was not analysed. (5), (7) and (8) are recent enough to need a check.

**Next step:** the owner of #1222 confirms the route and capacity, then draws a block flow diagram with the gas recycle, stripper and purge. `n-butyraldehyde-1` is the nearest template, but it uses a water-soluble catalyst and must split two isomers.

## Sources

Only facts are used, restated in our own form; no text, table or figure is reproduced. Column and line references for (1), (2) and (12) were checked against the page scans. The Chinese patents were read as machine translations on Google Patents, so they are cited by example or section.

| No. | Source | Read | Reuse |
| --- | --- | --- | --- |
| 1 | Celanese, [US 4,329,511 A, Hydroformylation process improved by choice of reaction solvent and control of product stripping parameters](https://patents.google.com/patent/US4329511A/en), 1982 | Example 2, col. 11, l. 59 to col. 12, l. 63 | Public patent; facts only |
| 2 | Davy McKee, [US 4,287,369 A, Hydroformylation of alkenes to aldehydes](https://patents.google.com/patent/US4287369A/en), 1981 | Cols. 1–2 and the n-valeraldehyde flowsheet | Public patent; facts only |
| 3 | Perstorp, [Propionaldehyde product data sheet](https://www.perstorp.com/-/media/files/perstorp/ods_import/pds/propionaldehyde/pds_propionaldehyde_eng-2131.pdf), 28 May 2025 | Both pages | Copyright; facts only |
| 4 | Eastman, [Propionaldehyde sales specification 00436-7](https://www.eastman.com/supplemental/salespecs/71000129.pdf), 20 July 2021 | One page | Copyright; facts only |
| 5 | PetroChina Jilin Chemical Engineering, [CN 113214058 A, Propionaldehyde by ethylene hydroformylation, liquid-phase circulation](https://patents.google.com/patent/CN113214058A/en), filed 2021 | Background, Examples 1–4 | Public patent; facts only |
| 6 | CHEManager, [OQ Chemicals completes US propionaldehyde expansion](https://chemanager-online.com/en/news/oq-chemicals-completes-us-propionaldehyde-expansion), 16 April 2024 | Whole article | Copyright; facts only |
| 7 | [CN 102115433 A, Synthesis of propionaldehyde by low-pressure carbonylation of ethylene](https://patents.google.com/patent/CN102115433A/en), 2011 | Background, Embodiment 1 | Public patent; facts only |
| 8 | [CN 102030622 B, Synthesising propionaldehyde by ethylene hydroformylation](https://patents.google.com/patent/CN102030622B/en) | Description, Embodiment 1 | Public patent; facts only |
| 9 | EurekAlert, [Heterogeneous ethylene hydroformylation, industrial production of propanal/n-propanol](https://www.eurekalert.org/news-releases/952838), 2022 | Capacity, start and running time. A press release; the paper behind it was not read | Copyright; facts only |
| 10 | Swedish Biofuels, [US 12,559,691 B2, Method for producing motor fuel from ethanol](https://patents.google.com/patent/US12559691B2/en), 2026 | Ethylene hydroformylation experiments with the water-soluble Rh catalyst | Public patent; facts only |
| 11 | Sichuan University, [CN 1434015 A, Process for preparing propionaldehyde from ethylene](https://patents.google.com/patent/CN1434015A/en) | Stated advantages, Examples 1–3 | Public patent; facts only |
| 12 | [US 6,049,011 A, Hydroformylation process](https://patents.google.com/patent/US6049011A/en) | Examples 1–2 (col. 11), claim 15 (col. 12) | Public patent; facts only |
| 13 | CHEManager, [Oxea builds new propanol unit in Texas](https://www.chemanager-online.com/en/news/oxea-builds-new-propanol-unit-in-texas), 21 March 2017 | Whole article | Copyright; facts only |
| 14 | Chemical Engineering, [Oxea starts up propanol plant in Bay City, Texas](https://www.chemengonline.com/oxea-starts-up-propanol-plant-in-bay-city-texas/), 20 July 2018 | Capacity and start-up | Copyright; facts only |
| 15 | BASF, [SYNCRA Oxo-C3 licensing page](https://chemicals.basf.com/global/en/Petrochemicals/Technology-Licensing/Oxo-C3) | Feeds and scale statement, read December 2026 | Copyright; facts only |
| 16 | [CN 101768062 A, Propionaldehyde and butyraldehyde from concentrated catalytic dry gas](https://patents.google.com/patent/CN101768062A/en) | Feed ratio (range and first example) and catalyst type | Public patent; facts only |
| 17 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2 | Gas-phase formation enthalpies: ethylene 52.6, CO −110.5, propionaldehyde −185.6 kJ/mol | MIT licence |
| 18 | NOAA, [CAMEO Chemicals, Propionaldehyde](https://cameochemicals.noaa.gov/chemical/1385) | Fire and reactivity data | US government data; facts only |
| 19 | [Aldehydes, Aliphatic, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a01_321.pub3) | Scope notes in #835 only; not accessed, no values used | Licensed; not used |
| 20 | This library: `coverage.yaml`, `chemicals.yaml` and the process folders named above | December 2026 | CC BY 4.0 |
