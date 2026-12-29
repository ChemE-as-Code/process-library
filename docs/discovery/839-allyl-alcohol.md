# Allyl alcohol from propylene, oxygen and recycled acetic acid

[Issue #839](https://github.com/ChemE-as-Code/process-library/issues/839) · P3 ·
[Tracker #306](https://github.com/ChemE-as-Code/process-library/issues/306) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174)

**Recommendation: create one entry, allyl alcohol by acetoxylation of propylene to allyl acetate and hydrolysis of the acetate.** Allyl chloride, the other large allyl intermediate, is already covered by `allyl-chloride-1`. The esters, ethers and amines are better kept as downstream uses of these two.

No process ID is selected or reserved. Calculation maturity and review are both **not assessed**. This is an unreviewed discovery brief, not a design.

Numbers in parentheses such as (1) point to the [sources](#sources). **ASSUMED** marks a choice or estimate without a source. *Calculated* marks a value derived here.

## Reference product

Allyl alcohol (2-propen-1-ol, C3H6O, CAS 107-18-6) is sold as such and also used captively:

- Crasus Chemical, the former Showa Denko and Resonac petrochemical business, sells a high-purity grade and started a second plant for it in August 2024. It names silane coupling agents, urethane foam stabilisers, fragrances and eyeglass-lens monomers as uses (4, p. 20).
- Dairen lists allyl alcohol beside the 1,4-butanediol and 2-methyl-1,3-propanediol it makes (3).

The reference grade is **dry allyl alcohol, at least 99 wt%** (**ASSUMED**). One Dairen patent example reaches 99.1 wt% (5, Table 2, Example 2). No producer's sales specification could be read.

## Routes and demonstrated scale

| Route | Demonstrated scale | Process evidence | Decision |
| --- | --- | --- | --- |
| **Propylene acetoxylation, then hydrolysis** | Dairen states 740,000 t/a of allyl alcohol capacity across the company (3). A trade article says it first ran the direct propylene route to butanediol commercially in 1998, at 30,000 t/a, and added 100,000 t/a in 2002; it does not say whether the tonnes are butanediol (6). Crasus operates in Oita and has licensed a Saudi plant (4, pp. 13 and 21), without tonnages | A stream table for a proposed 50,000 t/a plant (1); a 500 h closed-loop bench test (2) | **Reference.** Largest stated capacity, and the only route found with an open stream table |
| Propylene oxide isomerisation over lithium phosphate | ARCO opened a plant in Channelview, Texas in 1990, as part of a complex rated at 75 million lb/a of butanediol and derivatives (7, p. 8). LyondellBasell uses the route for butanediol (6). No allyl alcohol tonnage found | Slurry process is the commercial one, with catalyst loss and high oil consumption (8, col. 1, ll. 34–45). Selectivity 91.5–92.6% at 30–59% conversion with the better catalyst (9, Table 1, catalyst 1A) | Main alternative. It is the feed step of the [2-methyl-1,3-propanediol brief](1425-methyl-propane-1-3-diol.md) |
| Alkaline hydrolysis of allyl chloride | First US commercial process, on stream in 1947 (7, p. 8). No plant size and no current operator found | One batch at about 110 °C with 10% caustic, about 95% yield reported (10, p. 2, right col., ll. 36–67) | Not selected. It consumes chlorine and caustic and leaves salt |
| Acrolein with a secondary alcohol | Commercial in the US, but the allyl alcohol was not isolated: its solution went directly to glycerol (7, p. 8) | None collected | Not selected. No saleable allyl alcohol leaves the plant |

**Caveat on scale.** Dairen's page does not name the route behind its 740,000 t/a. The link rests on the trade article (6) and on Dairen's own patents for both reaction steps (5, 11).

**Why not the chloride route.** At full yield, 1 t of allyl alcohol needs 1,317 kg of allyl chloride and 689 kg of sodium hydroxide and leaves 1,006 kg of sodium chloride (*calculated*). The chosen route has no chlorine or caustic in its main reactions.

## What it adds to the library

`coverage.yaml` and `chemicals.yaml` have no allyl alcohol entry. The process folders show the gap:

| Existing entry | What it covers | Overlap with this boundary |
| --- | --- | --- |
| `allyl-chloride-1` | Hot chlorination of propylene | Same feed, different product. Its `DESIGN.md` says allyl alcohol comes from allyl chloride or from routes not in the library |
| `epichlorohydrin-1` | Hypochlorination of allyl chloride, ring closure with lime | None. Its `DESIGN.md` rejects the allyl alcohol variant, noting that allyl alcohol is not a library process |
| `propylene-oxide-1` | Propylene and hydrogen peroxide to propylene oxide | Stops at the oxide; no isomerisation. It would feed the alternative route |
| `1-4-butanediol-1` | Acetylene and formaldehyde (Reppe) | None. Its `DESIGN.md` names a route through allyl alcohol and rejects it |

The nearest precedent is **`vinyl-acetate-1`**, which runs the same type of reaction on ethylene: palladium catalyst, acetic acid vaporiser, gas recycle, carbonate CO2 removal and purge. Those sections can be adapted. The new parts are the hydrolysis, the closed acetic acid loop and the separation of allyl alcohol, allyl acetate and water.

The entry would also give a feed to two routes the library lacks: epichlorohydrin and butanediol from allyl alcohol. **The category is therefore not already covered.**

## Proposed basis

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 t of contained allyl alcohol, at the plant gate | Choice made here |
| Capacity | 50,000 t/a contained, 6.25 t/h | Size of the proposed plant in (1, col. 5, ll. 15–17) |
| Operating time | 8,000 h/a | **ASSUMED**. The 6,011 kg/h in (1, Table 1) implies about 8,320 h/a (*calculated*) |
| Site | Europe, beside propylene and oxygen supply | **ASSUMED** |
| Product | Dry, at least 99 wt% | **ASSUMED**, see above |
| Propylene | 99.6 mol%, rest taken as propane | Product of `propylene-pdh-1`; its remaining 0.01 mol% is ignored |
| Oxygen | 99.5 mol%, rest taken as argon | Lower limit of the `asu-1` product; argon **ASSUMED** |
| Acetic acid | Make-up only, taken as pure | `acetic-acid-1`; purity **ASSUMED** |
| Included | Vaporiser, acetoxylation, gas recycle and CO2 removal, lights and heavies removal, hydrolysis, product separation and drying | Choice made here |
| Excluded | Feed production, catalyst manufacture, off-site treatment of wastes, downstream products | Choice made here |

### Process steps

1. **Vaporiser.** Recycled and fresh propylene pick up acetic acid and water at 114 °C and 90 psig. Heavies leave at the bottom (1, col. 5, l. 23 to col. 6, l. 1, and ll. 33–35).
2. **Acetoxylation.** C3H6 + CH3COOH + ½ O2 → C3H5OOCCH3 + H2O, in a fixed bed at 145 °C and 80 psig (1, col. 6, ll. 1–6). From Table 1 of (1), the reactor feed holds 58 mol% propylene, 14.5% acetic acid, 10% water and 3.0% oxygen. Conversion per pass is 5.5% of the propylene, 22% of the acid and 56% of the oxygen (*calculated*).
3. **Gas recycle.** A column at 200 psig returns the unreacted gas. 80% of its CO2 is removed (1, col. 5, ll. 22–26; col. 6, ll. 7–9), for example with potash (1, col. 4, ll. 23–26).
4. **Lights removal.** A second column takes acrolein overhead, and allyl acetate, acid and water as a side draw (1, col. 6, ll. 19–28). Showa Denko found that acrolein and allylidene diacetate damage the hydrolysis resin (12, problem statement and Comparative Example 1).
5. **Hydrolysis.** C3H5OOCCH3 + H2O → C3H5OH + CH3COOH over an acidic resin, for example at 100–105 °C and 3 atm (2, col. 9, ll. 8–15 and 51–64). The reaction stops at equilibrium. Unconverted acetate returns as the overhead of the next column (2, col. 6, ll. 43–55).
6. **Separation.** Acetic acid and water return to the vaporiser. Allyl alcohol and water form an azeotrope with 27 wt% water at 88.9 °C (5, Table 1), so a dry product needs another step. Showa Denko uses allyl acetate to carry the water overhead and draws the alcohol from the bottom (12, Example 1).

## Mass balance

### Check of the published data

**The stream table of (1) is usable, with two corrections.** Its component flows give the printed stream totals within 3 kg/h, except stream 1 (1,822 against 1,790 kg/h), but only if "Mole/h" is read as kmol/h. The table also lists propylene as stream 2 and acetic acid as stream 3, while the text has them the other way round.

**That table omits a purge.** Fresh feeds are 7,901 kg/h and the listed outlets 6,540 kg/h. The missing 1,361 kg/h matches the gas lost between streams 4 and 5, mostly 24.95 kmol/h of propylene and 6.54 kmol/h of propane. This is 19% of the fresh propylene, and it carries exactly the propane that enters with the 95% pure feed (*calculated*).

**The oxygen figure in (2) looks wrong by a factor of two.** Example 1 reports 46.2 kg of propylene and 15.2 kg of oxygen reacted for 58 kg of allyl alcohol (2, col. 9, ll. 35–38). That alcohol alone needs 16.0 kg of oxygen. Burning the rest of the propylene to CO2 needs another 14.3 kg, 30.3 kg in total. The 52.6% oxygen yield printed in the same example gives 30.4 kg. The propylene yield of 90% is consistent with the masses.

### Assumptions

- **CO2 formation:** 95.1% of the propylene going to allyl acetate and CO2 forms the acetate. This is a measured value from a Dairen catalyst run with water in the feed (11, Example 4 in the results table). The 99.5% implied by (1) belongs to a proposed plant, so it is not used.
- **Acrolein and allyl diacetate:** 0.63 and 0.52 mol per 103.5 mol of acetate, from (1, Table 1, stream 4). The diacetate leaves with 8.9 mol of acetic acid per mol, from stream 14.
- **Purge:** sized to hold propane plus argon at 0.264 mol per mol of propylene in the recycle gas, as in stream 5 of (1). **ASSUMED** to apply here.
- All acetate is hydrolysed in the end, and no product is lost in purification. **ASSUMED**; both make the feed figures lower bounds.

### Result

Extents per tonne, in kmol: allyl alcohol 17.218, acrolein 0.105, diacetate 0.087, propylene burned 0.887, propylene purged 0.529.

- Propylene: 17.218 + 0.105 + 0.087 + 0.887 + 0.529 = 18.826 kmol, or 792.2 kg
- Oxygen: ½ × 17.218 + 0.105 + 0.087 + 4.5 × 0.887 + 0.013 (purge) = 12.805 kmol, or 409.7 kg
- Acetic acid: 2 × 0.087 + 0.772 (with the heavies) = 0.945 kmol, or 56.7 kg
- Net water: 0.105 + 2 × 0.087 + 3 × 0.887 = 2.939 kmol, or 52.9 kg

| Per tonne of allyl alcohol | kg | C, kg | H, kg | O, kg |
| --- | ---: | ---: | ---: | ---: |
| Propylene | 792.2 | 678.3 | 113.9 | 0.0 |
| Propane in propylene | 3.3 | 2.7 | 0.6 | 0.0 |
| Oxygen | 409.7 | 0.0 | 0.0 | 409.7 |
| Argon in oxygen | 2.6 | 0.0 | 0.0 | 0.0 |
| Acetic acid make-up | 56.7 | 22.7 | 3.8 | 30.2 |
| **In** | **1,264.6** | **703.8** | **118.3** | **440.0** |
| Allyl alcohol | 1,000.0 | 620.4 | 104.1 | 275.5 |
| Water formed, net | 52.9 | 0.0 | 5.9 | 47.0 |
| Acrolein | 5.9 | 3.8 | 0.4 | 1.7 |
| CO2 from the reaction | 117.1 | 32.0 | 0.0 | 85.2 |
| Heavies: 13.7 diacetate, 46.4 acetic acid | 60.0 | 25.8 | 4.0 | 30.2 |
| Purge: 22.3 propylene, 3.3 propane, 0.4 oxygen, 2.6 argon | 28.6 | 21.8 | 3.8 | 0.4 |
| **Out** | **1,264.6** | **703.8** | **118.3** | **440.0** |

**Residual: 0.0 kg in total and for each element** before rounding; printed columns can differ by 0.1 kg. This shows that the arithmetic is consistent, not that the plant would perform this way.

**Oxygen use:** of the 409.7 kg fed, 275.5 kg goes to allyl alcohol, 127.7 kg to CO2 and its water, 6.1 kg to acrolein and diacetate, and 0.4 kg to the purge.

**Water:** the reactor forms slightly more water than the hydrolysis uses. A dry product therefore needs a small water outlet, here 52.9 kg/t. Selling the azeotrope instead would take about 370 kg of water per tonne of alcohol, so the plant would need fresh water.

### Sensitivity

| Case | Propylene, kg | Oxygen, kg | CO2, kg |
| --- | ---: | ---: | ---: |
| Base, 95.1% | 792 | 410 | 117 |
| Selectivity 98.5% | 763 | 320 | 35 |
| Selectivity 90%, close to the overall yield in (2) | 840 | 557 | 253 |
| Base selectivity, 95 mol% propylene and 99.9 mol% oxygen | 964 | 413 | 117 |

CO2 formation controls oxygen use and direct emissions. Propylene purity controls the purge: with 95% propylene, 194 kg/t would leave as propylene in the purge, so it would need recovery.

**Heat.** The reactions release about 4.2 GJ per tonne, or 7.3 MW at 6.25 t/h, and burning 5% of the propylene accounts for about 40% of it (*calculated* for the gas phase at 25 °C with formation enthalpies from (13)). Steam demand is not estimated. It could be large: in (1), 34.7 t/h of acetic acid and water return to the vaporiser for 6.0 t/h of product.

## Supply chain

| Need at 50,000 t/a | Library source | Share of its capacity |
| --- | --- | --- |
| Propylene, 39.6 kt/a | `propylene-pdh-1`, 480 kt/a | 8% |
| Oxygen, 20.5 kt/a or 61 t/d | `asu-1`, 500 t/d | 12% |
| Acetic acid, 2.8 kt/a | `acetic-acid-1`, 504 kt/a | Below 1% |
| Palladium catalyst, potassium acetate, ion-exchange resin | Not checked | Open |

## Hazards

- **Toxicity.** Allyl alcohol is acutely toxic. The one-hour level for life-threatening effects derived in (14, p. 182) is about 13 ppm (*calculated* as 400 ppm divided by 30). NIOSH lists 20 ppm as immediately dangerous (15). Acrolein is a second toxic stream.
- **Fire.** The flash point is about 22 °C and the flammable range 2.5–18 vol% (15).
- **Oxygen in the gas loop.** The oxygen limit depends on temperature, pressure and composition (1, col. 3, ll. 43–46). The 3.0 mol% in the example is not a proven safe limit.
- **Reactivity.** It can react violently with sulfuric acid and strong bases (15), which favours a solid resin in the hydrolysis.

## Open questions

1. Producer sales specification, including limits for water, acrolein and allyl acetate.
2. Which route Dairen's 740,000 t/a uses, and capacities for Oita and the propylene oxide plants.
3. Selectivity and catalyst life at plant conditions. The 95.1% comes from a run of at most 120 h.
4. Hydrolysis equilibrium and resin life.
5. Measured vapour–liquid and liquid–liquid data for allyl alcohol, allyl acetate, water and acetic acid. NRTL with acid dimerisation is an **ASSUMED** starting point.
6. Whether to recover acetic acid from the heavies. It accounts for most of the make-up. Showa Denko hydrolyses the diacetate and reports 99.7% acid recovery (12, Example 1).
7. Fate of the purge, acrolein, wastewater and spent catalyst.
8. Patent status, which was not analysed.

## What an entry would still need

- **Tier 1:** agreed product, capacity and purge concept; the balance above rebuilt with the recycles; an estimate of steam, power and cooling; treatment of each waste stream; new `chemicals.yaml` entries for allyl alcohol, allyl acetate and allyl diacetate.
- **Tier 2:** a solved flowsheet with the gas, acid and acetate recycles, checked against Table 1 of (1); a property model tested on the azeotropes in (5, Table 1); column and reactor duties; an inventory linked to the three suppliers.

**Next step:** agree the product grade and this boundary, then draw a block flow diagram with the three recycles.

## Sources

Only facts are used, restated in our own form; no text, table or figure is reproduced. Patents were read on Google Patents. Column and line references were checked against the page scans for (1), (2), (5), (8), (9) and (10), and can be off by a line or two.

| No. | Source | Read | Reuse |
| --- | --- | --- | --- |
| 1 | Lyondell, [US 8,193,396 B2, Process for producing allyl alcohol](https://patents.google.com/patent/US8193396B2/en), 2012 | Description, Example 1, Table 1 (cols. 5–6). A proposed process, not plant data | Public patent; facts only |
| 2 | Bayer, [US 3,970,713 A, Process for the production of allyl alcohol](https://patents.google.com/patent/US3970713A/en), 1976 | Description, Examples 1–4 (cols. 8–11) | Public patent; facts only |
| 3 | Dairen Chemical, [company profile](https://www.dcc.com.tw/en/CP/2569/) | Annual capacity list, read December 2026 | Copyright; facts only |
| 4 | Crasus Chemical, [business briefing, 13 June 2025](https://www.resonac.com/sites/default/files/2025-06/shiryo20250613csc_e.pdf) | PDF pp. 13, 20 and 21 | Copyright; facts only |
| 5 | Dairen Chemical, [US 9,150,473 B2, Method for producing allyl alcohol](https://patents.google.com/patent/US9150473B2/en), 2015 | Table 1 (col. 1), Examples 1–3, Table 2 (cols. 5–8) | Public patent; facts only |
| 6 | CHEManager, [BDO: The Pacemaker Stumbles](https://chemanager-online.com/en/topics/bdo-the-pacemaker-stumbles) | Passages on propylene-based routes. Secondary source | Copyright; facts only |
| 7 | US National Toxicology Program, [Allyl acetate and allyl alcohol, nomination summary](https://ntp.niehs.nih.gov/ntp/htdocs/chem_background/exsumpdf/allyl_ace_alc_508.pdf) | PDF p. 8, production. Written in the early 1990s from older literature | US government report; facts only |
| 8 | ARCO Chemical, [US 5,600,033 A, Epoxide isomerization catalysts](https://patents.google.com/patent/US5600033A/en), 1997 | Col. 1, background | Public patent; facts only |
| 9 | [US 7,847,135 B1, Propylene oxide isomerization process](https://patents.google.com/patent/US7847135B1/en), 2010 | Example 2, Table 1 (col. 5) | Public patent; facts only |
| 10 | [US 2,072,016 A, Process for the production of allyl alcohol](https://patents.google.com/patent/US2072016A/en), 1937 | The single example (p. 2) | Public patent; facts only |
| 11 | Dairen Chemical, [EP 1 112 775 A1, Catalyst for oxacylation](https://patents.google.com/patent/EP1112775A1/en), 2001 | Examples 1–4 and results table, from the Google text; scan not checked | Public patent; facts only |
| 12 | Showa Denko, [JP S61-238745 A, Production of allyl alcohol](https://patents.google.com/patent/JPS61238745A/en), 1986 | Machine translation of the description and examples | Public patent; facts only |
| 13 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2 | Gas-phase formation enthalpies: propylene 20.4, allyl alcohol −124.5, CO2 −393.5, water −241.8 kJ/mol | MIT licence |
| 14 | National Research Council, [Acute Exposure Guideline Levels, vol. 16, allyl alcohol](https://www.epa.gov/sites/default/files/2014-10/documents/allyl_alcohol_final_volume_16_2014.pdf), 2014 | Printed pp. 182–183 | Copyright; facts only |
| 15 | NOAA, [CAMEO Chemicals, Allyl alcohol](https://cameochemicals.noaa.gov/chemical/2357) | Fire, exposure and reactivity data | US government data; facts only |
| 16 | [Allyl Compounds, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a01_425) | Scope pointer from #839 only; not accessed, no values used | Licensed; not used |
| 17 | This library: `coverage.yaml`, `chemicals.yaml` and the process folders named above | December 2026 | CC BY 4.0 |
