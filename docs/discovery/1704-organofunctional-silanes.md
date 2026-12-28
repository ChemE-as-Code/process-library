# Organofunctional silanes: 3-aminopropyltriethoxysilane from trichlorosilane and allyl chloride

Sourcing brief for [#1704](https://github.com/ChemE-as-Code/process-library/issues/1704), under #306 and #174. Priority P3. The candidate name `organofunctional-silanes` is not reserved, no folder or dataset is created, and calculation maturity and review are **not assessed**. Sources read on 2026-12-28; numbers in brackets refer to the [source register](#source-register).

**Proposed decision:** model one product, 3-aminopropyltriethoxysilane (APTES, CAS 919-30-2), in three steps: trichlorosilane adds to allyl chloride, ethanol replaces the chlorine on silicon, and ammonia replaces the remaining chlorine. The gate is distilled liquid APTES.

Three findings matter most:

- **The first step loses the most material.** About a quarter of the allyl chloride ends as propylene and silicon tetrachloride instead of product [1, 2]. In the screening case that is 273 kg of silicon tetrachloride per tonne of APTES.
- **Chlorine leaves in two very different forms.** The ethanol step gives 560 kg of hydrogen chloride gas, which a chlorosilane plant can reuse. The ammonia step gives 268 kg of ammonium chloride, a solid salt.
- **The ammonia loop sets the size of the last section.** At 45 mol of ammonia per mol of silane [6], about 3.8 t of ammonia circulates per tonne of APTES, and only 4 % of it reacts.

## Choice of product and route

APTES is chosen because #1704 records the aminopropyl silane as the most widespread of the family, and because each step has open patent data. Its intermediate, 3-chloropropyltriethoxysilane (CPTES), is also the feed of the sulfur-bearing silanes. One model therefore covers the front end of both groups.

### Routes to APTES

| Route | Reported result | Strengths | Limits |
|---|---|---|---|
| **Chloropropyl route (reference)**: allyl chloride, ethanol, ammonia | 70 to 79 % for the addition [1, 2]; 88 to 92 % distilled for the amination [6] | Shared intermediate; open data for every step; three of the four feeds are in the library | Silicon tetrachloride and ammonium chloride by-products; large ammonia loop |
| **Nitrile route (main alternative)**: acrylonitrile, ethanol, hydrogen | 72.6 % for the addition [9]; hydrogenation over cobalt with no secondary amine detected, at up to 89 % conversion [10] | No ammonium chloride; no large ammonia loop | Acrylonitrile is toxic; the addition forms tar with older catalysts [9]; hydrogen at about 35 to 70 bar [10] |
| Allylamine and triethoxysilane | Above 70 % with rhodium, isomer ratio 25:1 or better; platinum gives about 4:1 to 6:1 [11] | One step, no chlorine in it | Needs triethoxysilane and allylamine, neither in the library; rhodium at 100 ppm |

**The choice is not clear-cut.** With the assumptions below, both main routes need about the same trichlorosilane: 938 kg against 905 kg per tonne. The nitrile route avoids the salt. A search summary of a US industry submission also described nitrile hydrogenation as the typical route to APTES, but the document could not be opened. No open source read here gives route shares, so the reviewer should confirm the choice.

### Other products of the family

Yields are the patentees' own claims, mostly from laboratory tests.

| Product group | Route and evidence | Decision |
|---|---|---|
| Polysulfide silane for rubber (TESPT) | CPTES with sodium polysulfide in water and a phase-transfer catalyst, about 80 °C: 94.1 % [12, Ex. 1] | **First variant**, shares the first two steps |
| Mercaptopropyl silanes | Chloropropyltrimethoxysilane with sodium hydrosulfide under hydrogen sulfide: 87.8 % [13]. With thiourea and ammonia: 75 to 80 %, leaving guanidine hydrochloride [14]. | Variant |
| Aminoethyl-aminopropyl silanes | Nitrile hydrogenation in ethylenediamine over nickel gave 29 % of this product beside 70 % APTES [15]. Chloropropylsilane with ethylenediamine: OPEN. | Variant, needs its own source |
| Glycidoxypropyl silanes | Allyl glycidyl ether and trimethoxysilane over platinum on carbon: 90 % conversion, 91.9 % selectivity [16] | Separate entry if needed: no chlorine step |
| Methacryloxypropyl silanes | Allyl methacrylate and trimethoxysilane with platinum and a polymerisation inhibitor: 88 % [17] | Separate entry if needed |
| Vinyl silanes | Acetylene and trichlorosilane with platinum in a solvent: 87 %, with bis(trichlorosilyl)ethane as residue [18]. A thermal route uses vinyl chloride at 400 to 750 °C [19]. | Separate entry if needed |
| Epoxycyclohexylethyl, phosphonate and quaternary-ammonium silanes; epoxidation of alkenylsilanes | No open source read | OPEN |

## Overlap and value to the library

**No library process makes an organofunctional silane, or trichlorosilane.** Searched by name in `coverage.yaml`, `chemicals/chemicals.yaml`, `processes/` and `lci/`.

| Library entry or issue | Relation | State today |
|---|---|---|
| [#1148](https://github.com/ChemE-as-Code/process-library/issues/1148) polysilicon and trichlorosilane | Supplies trichlorosilane; can take back hydrogen chloride and silicon tetrachloride | Issue only: **the main missing feed** |
| `allyl-chloride-1` (#1428) | Supplies allyl chloride | Has an LCA folder, 99.8 wt% product |
| `ethanol-1` | Supplies anhydrous ethanol | Has an LCA folder |
| `ammonia-1` | Supplies liquid ammonia | Has an LCA folder |
| `methanol-1` | Alcohol for the methoxy grades | Variant only |
| `acrylonitrile-1` | Feed of the nitrile route | Has an LCA folder; alternative only |
| `acetylene-1` | Feed of vinyl silanes | Variant only |
| `hydrogen-chloride-1` | Makes 33 wt% acid by burning hydrogen in chlorine | Not a feed. The hydrogen chloride here is a dry gas and a by-product. |
| `methylchlorosilanes-1` (#522) | Direct process for methylchlorosilanes | Different silanes; it does not supply trichlorosilane |
| [Silicon tetrachloride brief](1695-silicon-tetrachloride.md) | Possible outlet for the tetrachloride | Brief only; it assigns recycle to trichlorosilane to #1148 |
| [Sodium hydrosulfide and polysulfides brief](1707-sodium-hydrosulfide-polysulfides.md) | Feeds of the sulfur silanes | Brief only |
| `ammonium-chloride-from-ammonia-hydrogen-chloride` in `lci/open/` | Ammonium chloride made on purpose | Possible comparison if the salt is sold |

**Issues to keep apart:** #1237 covers silicone polymers, #1360 sealants and #1439 acrylonitrile-derived diamines. They are neighbours or users, not producers.

## Boundary

- **In:** trichlorosilane, allyl chloride, anhydrous ethanol, liquid ammonia, platinum catalyst, sodium ethoxide solution, a hydrocarbon wash liquid, nitrogen, utilities.
- **Out:** APTES; dry hydrogen chloride; silicon tetrachloride; propylene off-gas; propyltrichlorosilane; ammonium chloride; the disilyl by-product bis(triethoxysilylpropyl)amine; residues, vents and wastewater.
- **Included:** the three reactions, all distillation, ammonia recovery, salt filtration and washing, vent scrubbing.
- **Excluded:** manufacture of the feeds, conversion of hydrogen chloride and silicon tetrachloride back to trichlorosilane, final waste treatment, and all use of the silane, such as grafting, compounding and fibre sizing.

## Basis and product

| Item | Value | Status |
|---|---|---|
| Functional unit | 1 t of APTES at the plant gate, calculated as pure | Choice |
| Capacity | OPEN | No design basis sourced |
| Operating hours | OPEN | No hourly rates are given |
| Geography | Europe, beside a chlorosilane plant | **ASSUMED** |
| Product purity | 98.5 to 99.0 % by gas chromatography | Reached in [6, Ex. 1]; a sales specification is OPEN |
| Organically bound chlorine (mostly leftover CPTES) | At most 30 ppm by weight | Upper limit in [7], which prefers 20 ppm. Using it as the gate limit is **ASSUMED**: it is a patent target, not a sales specification. |
| Hydrolysable chloride (such as amine hydrochloride) | Limit OPEN | Fresh distillates in [7] held below 1 to 3 ppm |
| Total chlorine (the sum of both) | Limit OPEN | [7] sets no limit for it, but measured below 30 ppm in its good distillates |
| Product state | Liquid, dry, under nitrogen | **ASSUMED**; alkoxysilanes react with moisture |
| Boiling point of APTES | 221 °C at 741 mmHg | [8, Ex. 6]; PubChem lists 217 °C at 760 mmHg [20] |
| Trichlorosilane | Liquid, calculated as pure | Purity and boron or phosphorus limits OPEN |
| Allyl chloride | Liquid, 99.8 wt% | Product of `allyl-chloride-1`, calculated as pure |
| Ethanol | Anhydrous | Water limit OPEN |
| Ammonia | Anhydrous liquid | Water limit OPEN |

**Chlorine figures are not interchangeable.** Patent [7] counts chlorine still bound to carbon, as in CPTES, apart from chloride that water can release. A total below 30 ppm therefore also meets the 30 ppm limit on bound chlorine, but the reverse does not hold. Two other patents give different figures:

- [6, Ex. 1] reports a "chloride content" of 20 to 50 ppm without saying which kind, so it cannot be compared with the limit.
- [24] states usual contents below 50 ppm hydrolysable and below 100 ppm non-hydrolysable chloride, which is less strict than [7].

## Reference sequence

| Step | Operation | Evidence |
|---|---|---|
| 1. Addition | Trichlorosilane and allyl chloride boil over a platinum catalyst | Batch tests with 5 % excess trichlorosilane; the liquid warms from about 40 to 110 °C as product forms [2]. A fixed bed is claimed for continuous use, preferably at 0.8 to 2 bar [2]. |
| 2. Chlorosilane distillation | Take off propylene, trichlorosilane, silicon tetrachloride and propyltrichlorosilane; recycle the trichlorosilane | The tetrachloride separates easily, propyltrichlorosilane only with much energy [3] |
| 3. Esterification | Feed 3-chloropropyltrichlorosilane and ethanol to the top of a column; hydrogen chloride leaves at the top, CPTES at the bottom | [4], see below |
| 4. Amination | Heat CPTES with a large excess of liquid ammonia | 48 to 50 bar, about 100 °C, 6 h, 45 mol/mol [6, Ex. 1] |
| 5. Ammonia recovery | Flash at 18 to 20 bar, then about 15 bar, while the salt stays dissolved; return the ammonia | About 70 % of the excess comes off here [6, Ex. 1] |
| 6. Crystallisation and filtration | Let down to 3 to 5 bar, then about 1 bar at 20 °C; filter and wash the ammonium chloride | [6, Ex. 1] |
| 7. Product distillation | Vacuum distillation, with sodium ethoxide to destroy leftover CPTES | [6, 7] |

Steps 1 to 3 are taken as continuous and step 4 as batch or continuous. This split is **ASSUMED**; the choice for step 4 is OPEN.

**Addition: how to limit by-products.** Three reactions compete (R1 to R3 below).

- Selectivity depends on the catalyst. Soluble platinum with sulfur ligands reached 77 to 79 % on allyl chloride, against 73 % for plain hexachloroplatinic acid [1]. Supported platinum with a second metal or sulfur reached 75 to 76 % [2].
- An older industrial column with platinum on carbon made up to 230 kg of propyltrichlorosilane per tonne of chloropropyltrichlorosilane [3].
- Keeping allyl chloride in excess cuts this to about 12 kg or less. The isolated yield was still only about 68 % (calculated from [3, Ex. 6]), so this does not stop the tetrachloride reaction.

**Platinum.** The soluble catalyst in [1, Ex. 1] is 0.10 mmol per mol of allyl chloride. Used once, that would be about 131 g of platinum per tonne of APTES (calculated). This is why a fixed bed is the reference. Its platinum loss and life are **OPEN**.

**Esterification with acid gas recovery.** The column removes hydrogen chloride as it forms, so the gas can be reused instead of neutralised.

- Feeds must match the stoichiometry within about 1 % [4]. A test column ran with a top condenser at −48 °C and the product boiling at the bottom [4, Ex. 1].
- Yields after distillation were 96.7 to 99 % for three ethoxysilanes [4, Ex. 2, 4 and 5]. The patent names 3-chloropropyltrichlorosilane as a feed but gives **no example** for it.
- A second design feeds alcohol vapour to the bottom of the column. It made 3-chloropropyl*trimethoxy*silane at about 3.0 kg/h with less than 10 ppm hydrogen chloride [5, Ex. 3]. Against its feed that is nearly complete conversion (calculated).
- Slow removal of the acid lets it attack ethanol, giving a chloroalkane and water; the water then attacks the silanes [4].

**Amination: the ammonia ratio decides the by-product.**

| Ammonia per CPTES, mol/mol | Result |
|---:|---|
| 11 | 48.7 % primary, 46.5 % secondary and 4.8 % tertiary amine, by weight [21] |
| 45 | 88 to 92 % distilled yield [6, Ex. 1] |
| 100 | Up to 95 % primary amine in the crude silanes [21] |

- **Reaction time matters for quality.** At 70 °C and 50 mol/mol, cutting the time from 13 h to 5 h raised total chlorine in the distillate from below 30 to 620 ppm. Hydrolysable chloride was below 2 ppm in both, so nearly all of the 620 ppm was organically bound. On storage for three months, part of it turned into hydrolysable chloride (210 ppm). Sodium ethoxide treatment brought total chlorine back below 30 ppm [7].
- **A continuous option exists.** A tubular reactor at 40 to 60 bar, liquid-liquid separation with heptane, and direct return of the ammonia phase avoid evaporating most of the ammonia [21].

## Mass balance

All values here are *calculated*. Molar masses come from the `chemicals` package 1.5.2 [22].

| No. | Reaction |
|---|---|
| R1 Addition | HSiCl3 + C3H5Cl → Cl(CH2)3SiCl3 |
| R2 Side reaction | HSiCl3 + C3H5Cl → C3H6 + SiCl4 |
| R3 Side reaction | HSiCl3 + C3H6 → C3H7SiCl3 |
| R4 Esterification | Cl(CH2)3SiCl3 + 3 C2H5OH → Cl(CH2)3Si(OC2H5)3 + 3 HCl |
| R5 Amination | Cl(CH2)3Si(OC2H5)3 + 2 NH3 → H2N(CH2)3Si(OC2H5)3 + NH4Cl |
| R6 Disilyl by-product | 2 Cl(CH2)3Si(OC2H5)3 + 3 NH3 → HN[(CH2)3Si(OC2H5)3]2 + 2 NH4Cl |

**Theoretical minimum, per 1000 kg of APTES (4.5173 kmol):**

| In | kg/kmol | kg | Out | kg/kmol | kg |
|---|---:|---:|---|---:|---:|
| Trichlorosilane | 135.452 | 611.88 | APTES | 221.369 | 1000.00 |
| Allyl chloride | 76.525 | 345.69 | Hydrogen chloride | 36.461 | 494.12 |
| Ethanol | 46.068 | 624.32 | Ammonium chloride | 53.491 | 241.64 |
| Ammonia | 17.031 | 153.87 | | | |
| **Total** | | **1735.76** | **Total** | | **1735.76** |

### Screening case with losses

| Assumption | Value | Status |
|---|---|---|
| Addition, products | Ratios of [2, Ex. 13]: 76.1 % of the allyl chloride to product, 12 % of the propylene on to propyltrichlorosilane | Sourced, laboratory batch |
| Excess trichlorosilane | Fully recycled | **ASSUMED** |
| Esterification yield | 98 %; the loss is counted as CPTES | **ASSUMED** from the 96.7 to 99 % of [4] |
| Amination yield | 90 % distilled | Middle of 88 to 92 % [6] |
| Rest of the CPTES in amination | All to the disilyl amine by R6 | **ASSUMED**, an upper bound for that by-product |

| In | kg | Out | kg |
|---|---:|---|---:|
| Trichlorosilane | 938.2 | APTES | 1000.0 |
| Allyl chloride | 515.0 | Hydrogen chloride | 560.2 |
| Ethanol | 707.9 | Silicon tetrachloride | 273.2 |
| Ammonia | 166.7 | Ammonium chloride | 268.5 |
| | | Bis(triethoxysilylpropyl)amine | 106.8 |
| | | Propylene | 59.4 |
| | | Propyltrichlorosilane | 35.0 |
| | | CPTES lost in esterification, as residue | 24.7 |
| **Total** | **2327.8** | **Total** | **2327.8** |

The balance closes because every output follows from a reaction. That proves the arithmetic, not the yields. The wash liquid, sodium ethoxide, vents and siloxane residues are not included. The intermediates are 1086 kg of 3-chloropropyltrichlorosilane and 1233 kg of CPTES.

- **Acid gas return.** If trichlorosilane is made from silicon and hydrogen chloride (Si + 3 HCl → HSiCl3 + H2), the recovered gas covers 74 % of the hydrogen chloride needed for this plant's trichlorosilane. It must be free of ethanol and ethyl chloride; the limits are OPEN.
- **Ammonia loop.** 3.8 t per tonne of APTES at 45 mol/mol, and 8.5 t at 100 mol/mol.
- **Disilyl amine.** It is also a silane in its own right (CAS 13497-18-2). Whether it is sold or burned changes the allocation and is OPEN.

**Sensitivity, kg per tonne of APTES:**

| Addition yield on allyl chloride | Amination yield | Trichlorosilane | Allyl chloride | Silicon tetrachloride |
|---:|---:|---:|---:|---:|
| 70 % | 88 % | 1051 | 573 | 381 |
| 76.1 % | 90 % | 938 | 515 | 273 |
| 79 % | 92 % | 881 | 485 | 227 |

### Comparison balances

- **Nitrile route.** HSiCl3 + C3H3N + 3 C2H5OH + 2 H2 → APTES + 3 HCl. The minimum per tonne is 612 kg of trichlorosilane, 240 kg of acrylonitrile, 624 kg of ethanol and 18 kg of hydrogen, giving 494 kg of hydrogen chloride and no salt. With 72.6 % for the addition [9], 98 % for the ester and 95 % for the hydrogenation (both **ASSUMED**), it needs 905 kg of trichlorosilane and 355 kg of acrylonitrile. The addition yield is on trichlorosilane; equal use of acrylonitrile is **ASSUMED**.
- **TESPT variant.** 2 CPTES + NaHS + NaOH + 3 S → TESPT + 2 NaCl + H2O. The minimum per tonne is 894 kg of CPTES, 104 kg of sodium hydrosulfide, 74 kg of caustic soda and 178 kg of sulfur, giving 217 kg of sodium chloride and 33 kg of water. The commercial product is a mixture of chain lengths: tests averaged 3.8 to 4.1 sulfur atoms [12].

## Energy

**No measured steam, power, cooling or fuel use was found, so all utilities are OPEN.** The duties to calculate are:

- evaporation and condensation of the ammonia loop, probably the largest duty;
- the split of propyltrichlorosilane from 3-chloropropyltrichlorosilane;
- the refrigerated condenser on the esterification column;
- heat removal in the addition, which is exothermic (heat of reaction OPEN);
- vacuum distillation of APTES, and recovery of the wash liquid.

## Emissions, waste and hazards

- **Trichlorosilane** is classed as extremely flammable, as catching fire in air and as causing severe burns [20]. It boils near 32 °C [20]. Water releases hydrogen chloride from it and from every other chlorosilane here.
- **Runaway in the addition.** Unreacted trichlorosilane and allyl chloride can build up over a poorly active catalyst. Feed control, start-up temperature and pressure relief need their own study (engineering judgement).
- **Ammonia at about 50 bar** is the largest toxic inventory. The loop size above links it directly to the chosen ratio.
- **Solids in the ammonia let-down.** Ammonium chloride can cake when the pressure falls, which is why [6] keeps it dissolved until the crystalliser.
- **APTES** is classed as causing severe burns, as harmful if swallowed and, in some notifications, as a skin sensitiser [20].
- **Nitrile route only:** acrylonitrile and nitrile silanes bring a toxic feed and possible cyanide in wastes, and the hydrogenation needs high-pressure hydrogen. These need separate review.
- **Propyltrichlorosilane** has few uses, so [3] expects costly disposal. Burning it gives silica and hydrogen chloride.
- **Vents and wastewater** are OPEN: ethyl chloride, ethanol, ammonia and wash-liquid vapour, and scrubber liquor with chloride and ammonium.

## Starting points for a model

| Topic | Proposal |
|---|---|
| Components | All substances in the balance, plus ethyl chloride, the wash liquid and a siloxane pseudo-component |
| Addition reactor | Fixed yields first. No rate equation was read. |
| Esterification | Reactive column with fast reaction; hydrogen chloride solubility in CPTES and ethanol is the key property |
| Amination | Fixed yield, with the primary to secondary split fitted to the three ammonia ratios above. They differ in temperature, so the fit is only a guide. |
| Property methods | An activity model for the silanes; an equation of state for the ammonia loop (both **ASSUMED**) |
| Missing data | Vapour pressures and binary data for CPTES, APTES and the disilyl amine; ammonium chloride solubility in ammonia with silane; heats of reaction |
| Materials | OPEN. Dry chlorosilanes, moist hydrogen chloride and ammonia with chloride need separate corrosion reviews. |

**Reusable from the library:** the hydrogen chloride handling of `allyl-chloride-1`, the chlorosilane distillation of `methylchlorosilanes-1`, and refrigeration and nitrogen utilities.

## Weakest numbers

1. **Amination yield and split.** One batch source; the disilyl amine figure is an upper bound.
2. **Esterification yield.** Taken from related silanes, not from CPTES with ethanol.
3. **Addition yield.** Laboratory batches diluted with product. A continuous bed may differ, and platinum loss is unknown.
4. **Trichlorosilane recycle.** Any loss with the tetrachloride adds directly to the feed.

## Open questions for the reviewer

- Should the reference be the chloropropyl route, or the nitrile route if that is the more common one? Can a producer confirm the shares?
- Should CPTES be a separate library product, so that APTES and TESPT both link to it?
- Is the plant beside a trichlorosilane plant (#1148)? This decides whether hydrogen chloride and silicon tetrachloride are recycled or sold.
- Which capacity, operating hours and product specification should be used, and from what source?
- Is the disilyl amine a co-product or a waste?

## Next deliverable

After review of the route and gate: **a block flow diagram with a stream register** for the reference case, per tonne of APTES until capacity is settled. The nitrile route is carried as a comparison and TESPT as the first variant. A trichlorosilane supply from #1148 is needed before a useful inventory. There is no automatic step to a balanced PFD or 3D.

## Source register

Facts are restated in our own words. No table, figure or passage is reproduced.

| No. | Source | Read | Reuse limits |
|---|---|---|---|
| 1 | Degussa-Hüls, [US 6,191,297 B1](https://patents.google.com/patent/US6191297B1/en), 2001 | Description, Examples 1 to 7 | Patent note |
| 2 | [US 6,153,782 A](https://patents.google.com/patent/US6153782A/en), 2000 | Description, Examples 1 to 16 | Patent note |
| 3 | Hüls, [US 5,177,236 A](https://patents.google.com/patent/US5177236A/en), 1993 | Description, all examples | Patent note |
| 4 | Dynamit Nobel, [US 4,039,567 A](https://patents.google.com/patent/US4039567A/en) | Parts of the description, Examples 1 to 8 | Patent note |
| 5 | [US 4,506,087 A](https://patents.google.com/patent/US4506087A/en) | Description, Examples 1 to 4 | Patent note |
| 6 | [US 6,423,858 B1](https://patents.google.com/patent/US6423858B1/en) | Description, Examples 1 to 3 | Patent note |
| 7 | [US 5,698,726 A](https://patents.google.com/patent/US5698726A/en) | Description, Comparative Examples A to D, Example 1 | Patent note |
| 8 | [US 2,930,809 A](https://patents.google.com/patent/US2930809A/en) | Examples 1 and 6, in part. The machine text is poor. | Patent note. Example 6 makes APTES over Raney nickel with ammonia; no yield could be read for it. |
| 9 | Rhône-Poulenc, [US 3,448,135 A](https://patents.google.com/patent/US3448135A/en) | Description, Example 1 | Patent note. The yield is on trichlorosilane. |
| 10 | [US 5,117,024 A](https://patents.google.com/patent/US5117024A/en) | Description in part, Table 1 | Patent note. Conversion in Table 1 ranges from 5 to 89 %. |
| 11 | Union Carbide, [US 4,556,722 A](https://patents.google.com/patent/US4556722A/en) | Examples and Comparative Examples, in part | Patent note |
| 12 | [US 6,384,256 B1](https://patents.google.com/patent/US6384256B1/en) | Description, Examples 1 to 6, in part | Patent note |
| 13 | [US 5,840,952 A](https://patents.google.com/patent/US5840952A/en) | Yield passages of the examples | Patent note |
| 14 | [US 5,107,009 A](https://patents.google.com/patent/US5107009A/en) | Background section, in part | Patent note. Describes older processes in order to replace them. |
| 15 | [US 4,526,996 A](https://patents.google.com/patent/US4526996A/en) | One example | Patent note |
| 16 | [US 6,100,408 A](https://patents.google.com/patent/US6100408A/en) | Yield passages and one example | Patent note |
| 17 | [EP 0 472 438 A1](https://patents.google.com/patent/EP0472438A1/en) | Example 1 and yield passages | Patent note |
| 18 | [US 3,404,169 A](https://patents.google.com/patent/US3404169A/en) | Example 1 | Patent note |
| 19 | [US 5,075,480 A](https://patents.google.com/patent/US5075480A/en) | Description, in part | Patent note |
| 20 | PubChem, records for [APTES](https://pubchem.ncbi.nlm.nih.gov/compound/13521) and [trichlorosilane](https://pubchem.ncbi.nlm.nih.gov/compound/24811) | Hazard classes and boiling points | Collected from depositors with their own terms: single facts only |
| 21 | Degussa, [US 5,808,123 A](https://patents.google.com/patent/US5808123A/en), 1998 | Whole description, Examples 1 to 3 | Patent note |
| 22 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2 | Used for molar masses | MIT licence |
| 23 | *Silicon Compounds, Organic*, Ullmann's Encyclopedia of Industrial Chemistry, original edition, 38 pp., [DOI 10.1002/14356007.a24_021](https://doi.org/10.1002/14356007.a24_021) | **Not read here.** #1704 records it as read: Section 3.3 (pp. 647–648), Sections 4.1 to 4.6 (pp. 652–660) and Sections 6.3 to 6.7 (pp. 663–668). | Read record only, no value used |
| 24 | [EP 1 295 889 A2](https://patents.google.com/patent/EP1295889A2/en) | Passage on chloride content only, in German with machine translation | Patent note |

**Patent note.** Single facts and numbers are used, with the citation. Texts were read as machine text on Google Patents, not checked against the scans. Yields are the patentees' own claims, not plant data. Patent validity and freedom to operate were not checked.

**Found but not read:** a US HPV Challenge submission on aminosilanes, whose host was unreachable, and the OECD SIDS assessment of APTES. Both should help with route, hydrolysis and exposure.
