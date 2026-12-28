# Rubber chemicals: CBS accelerator from aniline (6PPD as a variant)

Sourcing brief for [#1527](https://github.com/ChemE-as-Code/process-library/issues/1527), under #306 and #174. Priority P3. The candidate name `rubber-chemicals-1` is not reserved, no folder or dataset is created, and calculation maturity and review are **not assessed**. Sources read on 2026-12-28; numbers in brackets refer to the [source register](#source-register).

**Proposed decision:** model one chain, from aniline, carbon disulfide and sulfur to 2-mercaptobenzothiazole (MBT), and from MBT and cyclohexylamine to N-cyclohexyl-2-benzothiazolesulfenamide (CBS), with sodium hypochlorite as oxidant. The product gate is dried, dust-suppressed CBS granulate in bags.

Three findings matter most:

- **Salt is the main waste.** At perfect yield the route leaves at least 0.71 t of salt per tonne of CBS. Nearly a third of that comes in with the bleach, not from the reaction (calculated).
- **About 0.14 t of hydrogen sulfide leaves per tonne of CBS.** The plant needs a sulfur recovery unit next to it, which could return most of the sulfur feed.
- **The first step loses the most carbon.** MBT yields are 80 to 88 % without recycle of by-products [2, 7] and about 98 % with it [4]. This choice sets aniline use and tar.

## Choice of product chain

| Criterion | **CBS through MBT** | 6PPD from 4-aminodiphenylamine |
|---|---|---|
| Chemistry | Pressure synthesis, then oxidative coupling with an amine | Reductive alkylation with methyl isobutyl ketone and hydrogen |
| Organic feeds in the library | All three: `aniline-1`, `carbon-disulfide-1`, `cyclohexylamine-1` | 4-Aminodiphenylamine is missing; the ketone has only an open Tier 0 estimate |
| Open process data | An EU report describes the industrial sequence [1]; patents cover both steps | Patent batch tests of one catalyst family [11] |
| Reach | MBT is the parent of the whole benzothiazole family | One antidegradant, and its close relatives |
| Outlook | MBT is classed as probably carcinogenic to humans [12] | US EPA opened a rulemaking in 2024 because its reaction product with ozone, 6PPD-quinone, is toxic to fish [13] |
| **Decision** | **Reference case** | **Named variant, not balanced here** |

CBS is chosen over its neighbour TBBS because the library has cyclohexylamine but no tert-butylamine. In 1993 it was also the most used benzothiazole accelerator in Western Europe, at 15 500 t [1]. The EU report quotes industry that CBS cannot form a toxic nitrosamine, unlike other accelerators [1, §4.1.1.1]. The amine therefore stays a declared parameter of the boundary.

**Named variants outside the reference case**

| Variant | What changes |
|---|---|
| 6PPD | C12H12N2 + C6H12O + H2 → C18H24N2 + H2O. Per tonne: 686 kg of 4-aminodiphenylamine, 373 kg of ketone, 7.5 kg of hydrogen, 67 kg of water (calculated). Tests with a sulfur-treated palladium catalyst report 99 % conversion and selectivity, at 1 to 5 MPa and 90 to 240 °C over the claimed range [11]. The missing feed needs its own brief first. |
| TBBS | tert-Butylamine replaces cyclohexylamine: 702 kg of MBT and 307 kg of amine per tonne (calculated) |
| MBT or its disulfide as the product | Stops after the first step, or oxidises MBT without an amine |
| Thiurams and dithiocarbamates | A different chain, from amine, caustic soda and carbon disulfide. Belongs with #957. |
| TMQ | Oligomer from aniline and acetone. Not researched here. |

## Overlap and value to the library

**No process, proxy or open activity covers CBS, MBT, 6PPD or any other rubber accelerator or antidegradant.** Searched by name in `coverage.yaml`, `chemicals/chemicals.yaml`, `processes/`, `lci/open/*.yaml` and `lci/mappings.yaml`. The nearest records are:

| Record | Relation |
|---|---|
| `tyre-rubber-compound-synthetic-blend` in `lci/open/chemicals-organics-b3.yaml` | States that accelerators and antioxidants are **not counted**. This is the gap a CBS dataset would fill. |
| `specialty-organic-additive` in `lci/mappings.yaml` | Generic stand-in for minor organic additives, on the ASSUMED average `organic-chemical-unspecified-feeds-c1` (1.5 kg naphtha, 1 kWh electricity and 3 kWh steam heat per kg). It names antioxidants but fits no specific substance. |

**Feeds and neighbours**

| Library entry | Supplies or receives | State today |
|---|---|---|
| `aniline-1` | Aniline; its own feed is `nitrobenzene-1` | Has an LCA dataset |
| `carbon-disulfide-1` | Carbon disulfide | Has an LCA dataset. Also sends hydrogen sulfide to a Claus unit, so the two can share one. |
| `sulfur-recovery-1` | Supplies sulfur, receives hydrogen sulfide | Has an LCA dataset, for refinery acid gas |
| `cyclohexylamine-1` | Cyclohexylamine, itself made from aniline | **No LCA dataset yet**: a gap to close before a CBS inventory |
| `sodium-hypochlorite-1` | Bleach with 13.65 wt% NaOCl | Design brief only. The open activity `sodium-hypochlorite-chlorine-caustic-soda` covers the inventory. |
| `chlor-alkali-1`, `sulfuric-acid-1` | Caustic soda (and chlorine for the bleach), sulfuric acid | Have LCA datasets |
| `hydrogen-peroxide-1` | Oxidant of the low-salt alternative | Has an LCA dataset |

**Issues to keep apart:** #853 covers antioxidants for polymers. #1231 is the consumer, rubber compounding. #957 holds the dithiocarbamates, #1505 the phenylenediamines and #1276 the alkylphenols. A 6PPD entry would need agreement with #853.

## Boundary

- **In:** liquid aniline, carbon disulfide, sulfur, cyclohexylamine, bleach, 50 % caustic soda, sulfuric acid, toluene make-up, a dust-suppressing agent, water and utilities.
- **Out:** CBS granulate; hydrogen sulfide to sulfur recovery; tar to incineration; salt-bearing wastewater to treatment; vents and dust.
- **Included:** both reaction steps, MBT purification, amine recovery, drying, granulation, and the scrubbers of the plant.
- **Excluded:** manufacture of the feeds, the Claus unit, final wastewater treatment and incineration (linked, not modelled), rubber compounding and use, and tyre wear.

## Reference sequence

The first section runs continuously. The oxidation is semi-batch, with buffer tanks between the two. This split is **ASSUMED**: the EU report gives the steps but not the mode.

| Step | Operation | Evidence |
|---|---|---|
| 1. Feed preparation | Dissolve sulfur in carbon disulfide; pump and preheat it and the aniline | A pilot plant fed a 30.9 % sulfur solution [2, Ex. 2] |
| 2. MBT synthesis | Two reactors in series, hot then cooler | 260 °C and 220 °C, about 1 h each, 88 % yield [2, Ex. 3]. Continuous pressure 40 to 100 kg/cm² preferred, about 3.9 to 9.8 MPa [2]. The EU report gives 220 to 350 °C and up to about 13 MPa [1, §2.1.1]. |
| 3. Let-down and gas separation | Separate gas from molten MBT under pressure; condense carbon disulfide by expansion and recycle it; hydrogen sulfide to sulfur recovery | About 20 to 28 bar gauge (300 to 400 psi) in the separator; about 3 % or less of the recoverable carbon disulfide stays in the gas [3] |
| 4. Dissolution and extraction | Dissolve MBT in caustic soda; extract tar with toluene; recover the toluene | Solution of 10 to 40 % sodium salt, washed with toluene or xylene [1, §2.1.1] |
| 5. Oxidative coupling | Add cyclohexylamine, then dose bleach with cooling, holding pH with sulfuric acid; destroy excess bleach with sulfite | Reaction from the sodium salt near 20 °C, controlled by electrode potential [5, Ex. 3]. Another patent works at 47 to 50 °C and uses sulfite at the end [6]. |
| 6. Filtration and washing | Separate CBS crystals, wash with water | [1, §2.1.1] |
| 7. Amine recovery | Distil cyclohexylamine from the filtrate and recycle it | [1, §2.1.1] |
| 8. MBT recovery | Acidify the still residue, filter off the MBT and return it | [1, §2.1.1]. The return to step 4 is ASSUMED. |
| 9. Finishing | Add a little paraffin oil or surfactant, extrude, dry, bag | [1, §2.1.1 and §4.1.1.2.1] |

**Isolating MBT is left out on purpose.** The sodium salt solution can go straight to step 5 [1, 5]. Precipitating and redissolving MBT would add acid, caustic and a filter.

### Reaction choices

**MBT purification.** This is the largest open choice in the plant.

| Option | Reported result | Limits |
|---|---|---|
| **Caustic dissolution and extraction** (reference) | 80 % yield of pure MBT for the industrial process of about 1980 [7]; 82 to 88 % in tests [2] | Reprecipitating MBT leaves about 85 kg of sodium sulfate and 15 kg of tar per 100 kg of MBT [4] |
| Crystallisation from carbon disulfide, by-products recycled | About 98 % yield and 99 % purity [4] | Large amounts of a toxic, very flammable solvent; pressure crystalliser; a purge is still needed |
| Crystallisation from aniline, filtrate recycled | 98.2 % purity with 5 % of the filtrate purged [8, Ex. 2] | About 0.11 kg of purged filtrate per kg of product (calculated), as an organic waste |

**Oxidant.**

| Oxidant | Reported CBS yield | Limits |
|---|---|---|
| **Sodium hypochlorite** (reference) | 85.3 % from the sodium salt, 92.8 % with added sodium sulfate [5, Ex. 3]; 92 % from MBT in excess amine [6, Ex. 17] | Salt. Called the method most used in industry in a 1980 patent [9]. |
| Hydrogen peroxide | 94.8 % at 50 °C, 1.2 mol of amine and 1.1 mol of peroxide per mol of MBT, over 5 h [10, Ex. 1] | No salt from the oxidant. Tested on 95.5 % MBT, so it needs an isolated MBT. Slow dosing matters: 89.5 % when dosed in 1 h. |
| Oxygen with a copper catalyst | 86 % as precipitated product [9, Ex. 1] | Large amine excess; copper removal; oxygen above a flammable amine |

The added sulfate in [5] deserves a test. The plant makes sodium sulfate itself, so recycling mother liquor might raise the yield. That is our inference, not a reported result.

## Basis and product

| Item | Value | Status |
|---|---|---|
| Balance basis | 1000 kg of pure CBS | Chosen for the calculation; not a plant size |
| Design capacity | OPEN | No design basis sourced |
| Operating hours | OPEN | Not sourced, so no hourly rate is given |
| Historical benchmark | About 5400 t/a of CBS per site | Average of three EU sites, calculated from 16 101 t/a [1, §2.1.2 and §0]. Context only, not a design capacity. |
| Geography | European Union | ASSUMED, to match [1] |
| CBS content | At least 96 % | [1, §1.2] |
| Impurity limits | Disulfide 0.5 %, free amine 0.5 %, water 0.3 % | [1, §1.2] |
| Melting point | 97.5 to 105 °C | [1, Table 1.1] |
| Start of decomposition | 145 °C | [1, Table 1.1] |
| Solubility in water | 0.32 mg/L at 21 °C and pH 7 | [1, Table 1.1] |
| Granulate size, bulk density, oil content | OPEN | Not sourced |
| Feed grades | OPEN | Aniline and carbon disulfide as delivered by the library entries |

The balance below is for pure CBS. A real product at 96 % needs slightly less feed per tonne.

## Mass balance

All values here are *calculated*. Molar masses come from the `chemicals` package 1.5.2 (`simple_formula_parser` and `molecular_weight` in `chemicals.elements`) [14].

| Step | Reaction |
|---|---|
| R1 Synthesis | C6H7N + CS2 + S → C7H5NS2 + H2S |
| R2 Dissolution | C7H5NS2 + NaOH → C7H4NS2Na + H2O |
| R3 Coupling | C7H4NS2Na + C6H13N + NaOCl → C13H16N2S2 + NaCl + NaOH |
| R4 pH control | NaOH + ½ H2SO4 → ½ Na2SO4 + H2O |

**Theoretical minimum, per 1000 kg of CBS (3.7820 kmol):**

| In | kg/kmol | kg | Out | kg/kmol | kg |
|---|---:|---:|---|---:|---:|
| Aniline | 93.126 | 352.21 | CBS | 264.410 | 1000.00 |
| Carbon disulfide | 76.141 | 287.97 | Hydrogen sulfide | 34.081 | 128.89 |
| Sulfur | 32.065 | 121.27 | Sodium chloride | 58.443 | 221.03 |
| Cyclohexylamine | 99.174 | 375.08 | Sodium sulfate | 142.042 | 268.60 |
| Sodium hydroxide | 39.997 | 151.27 | Water | 18.015 | 136.27 |
| Sodium hypochlorite | 74.442 | 281.54 | | | |
| Sulfuric acid | 98.078 | 185.47 | | | |
| **Total** | | **1754.80** | **Total** | | **1754.80** |

The intermediate is 632.55 kg of MBT (167.251 kg/kmol).

**Salt from the bleach.** Making bleach from chlorine and caustic soda forms one more mole of sodium chloride per mole of hypochlorite, and `sodium-hypochlorite-1` leaves it in the solution. This adds 221 kg. The minimum is therefore 2 × 221.03 + 268.60 = **711 kg of salt per tonne of CBS**.

### Screening case with losses

MBT yield on aniline is set at 88 % [2, Ex. 3]. The coupling yield on MBT is **ASSUMED** at 90 %, between the 85.3 % and 92.8 % of [5]. Carbon disulfide and sulfur are **ASSUMED** to be consumed one to one with aniline, with any excess recycled.

| Synthesis, kg per 1000 kg of CBS | In | Out |
|---|---:|---:|
| Aniline | 444.70 | |
| Carbon disulfide | 363.59 | |
| Sulfur | 153.12 | |
| MBT to coupling | | 702.83 |
| Hydrogen sulfide | | 143.22 |
| Tar, unconverted aniline and losses, by difference | | 115.37 |
| **Total** | **961.41** | **961.42** |

The totals differ by rounding only. The last output is found by difference, so the closure proves the arithmetic and nothing else. It equals 164 kg per tonne of MBT, close to the tar of about 150 kg/t reported for the conventional process [4].

- **Sulfur return.** At the 98.5 % recovery of `sulfur-recovery-1`, the hydrogen sulfide gives back 133 kg of sulfur, or 87 % of the elemental sulfur fed.
- **Bleach.** One mole per mole of MBT needs 313 kg of NaOCl, or 2.29 t of solution at 13.65 wt%. The patents use about 1.5 mol [5, 6], which is 469 kg, or 3.44 t of solution.
- **Salt.** Sodium chloride, including the part from the bleach, is 491 kg at 1.0 mol and 737 kg at 1.5 mol. Sodium sulfate is 298 kg from the caustic used to dissolve the MBT. Excess caustic and sulfite add more.
- **Wastewater.** With 1.5 mol of bleach, the bleach alone brings about 2.6 t of water per tonne of CBS (its solution less NaOCl, sodium chloride and 0.5 wt% caustic). Wash water is OPEN.
- **Cyclohexylamine.** The net need is at least 375 kg. Loss in the recovery still is OPEN.
- **Unconverted MBT.** Up to 70 kg leaves the coupling step as MBT, disulfide or over-oxidised products. The split is OPEN, and so is the share that can be recovered.

**Cross-check on salt.** Dissolving MBT with one mole of caustic and reprecipitating it gives 425 kg of sodium sulfate per tonne of MBT. The 850 kg/t reported in [4] is exactly twice that (849 kg/t for two moles). Practice at that time therefore probably used about double the caustic and acid.

**Sensitivity of aniline use, kg per tonne of CBS:**

| MBT yield | Coupling 85 % | Coupling 90 % | Coupling 95 % |
|---|---:|---:|---:|
| 80 % | 518 | 489 | 463 |
| 88 % | 471 | 445 | 421 |
| 98 % | 423 | 399 | 378 |

Making the cyclohexylamine takes about another 365 kg of aniline, at the 0.972 kg/kg of `cyclohexylamine-1`.

## Energy

**No measured steam, power, cooling or fuel use was found, so all utilities are OPEN.** No value is guessed here. The duties to calculate are:

- feed preheating, and heat removal in the synthesis (heat of reaction OPEN);
- compression or pressure let-down of the hydrogen sulfide;
- toluene recovery;
- the cyclohexylamine still, probably a large steam user because the filtrate is dilute;
- cooling of the coupling reactor, whose oxidation is exothermic;
- drying of the granulate, well below its melting point.

## Emissions, waste and hazards

- **Hydrogen sulfide and carbon disulfide** govern the synthesis section: about 143 kg of hydrogen sulfide per tonne of CBS in the screening case (calculated). Keep the section closed, with gas detection and a caustic scrubber as back-up to the sulfur unit.
- **Acidifying the wrong stream** can release hydrogen sulfide from dissolved sulfide. Strip the melt fully before step 4 (engineering judgement).
- **Over-chlorination.** Excess bleach can chlorinate the amine further, and side chlorination is described in [15]. The dosing rate, temperature and electrode potential need independent limits (engineering judgement).
- **MBT** was classed by IARC as probably carcinogenic to humans (Group 2A), partly from bladder cancer in chemical plant workers [12].
- **CBS** can cause skin sensitisation and is very toxic to aquatic life [1, §1.4.1]. Its report proposes 2 mg/m³ as the reference for a workplace limit [1, §0]. Dust in production reached 7.6 mg/m³ in one campaign [1, Table 4.1].
- **Dust explosion.** No explosion data were read for CBS or MBT. They are organic powders, so test data are needed before the dryer and filters are designed.
- **Releases.** Three EU sites together reported below 555 kg/a of CBS to water and below 927 kg/a to air [1, §3.1.2.1]. Against 16 101 t/a that is below 0.035 and 0.058 kg per tonne (rounded up). A later passage of the same report gives less than 121 kg/a to water, so use these as upper bounds.
- **Degradation.** Dissolved CBS hydrolyses with a half-life of 12.5 h, mainly to benzothiazole [1, §3.1]. Wastewater analysis must therefore cover the breakdown products too.

## Starting points for a model

| Topic | Proposal |
|---|---|
| Components | The substances in the balance, plus toluene, benzothiazole, the disulfide of MBT, and a pseudo-component for tar |
| Synthesis reactor | Fixed yield first. For kinetics, [4, Table 2] gives MBT yield against time at 250 °C, with and without recycle: 74 and 93.2 % at 2 h. |
| Property methods | An equation of state for hydrogen sulfide and carbon disulfide at pressure; an electrolyte activity model for the aqueous section (both ASSUMED) |
| Missing property data | Gas solubility in molten MBT; heat of reaction; amine-water equilibrium with salt; MBT solubility against pH |
| Materials | OPEN. Hot sulfide under pressure, and chloride with hypochlorite, need separate corrosion reviews. |

## Weakest numbers

1. **Coupling yield, 90 %.** Laboratory results only, and the excess bleach they need is not optimised.
2. **MBT yield, 88 %.** From a pilot reactor, with purification by reprecipitation. The extraction losses of the reference route may differ.
3. **Salt and wastewater.** The stoichiometric part is firm. Excess caustic, sulfite and wash water are not sourced.
4. **Bleach ratio.** Between 1.0 and 1.5 mol it changes sodium chloride by 246 kg per tonne of CBS.

## Open questions for the reviewer

- Is CBS the right first product, or should the entry stop at MBT and serve several accelerators?
- Should the base case show the salt-heavy hypochlorite route, or the peroxide route as the more modern one? No source read here gives current market shares.
- Which design capacity and operating hours should the model use, and from what source? Both are OPEN.
- Can a producer release section-level steam, power and wastewater figures?
- Should `cyclohexylamine-1` get its LCA dataset first?

## Next deliverable

After review of the product and oxidant: **a block flow diagram with a stream register** for the reference case, per tonne of CBS until capacity and operating hours are settled, carrying the peroxide route as an alternative second section. A Tier 1 inventory could follow once utilities are calculated. There is no automatic step to a balanced PFD or 3D.

## Source register

Facts are restated in our own words. No table, figure or passage is reproduced.

| No. | Source | Read | Reuse limits |
|---|---|---|---|
| 1 | European Union Risk Assessment Report, [N-cyclohexylbenzothiazol-2-sulphenamide](https://echa.europa.eu/documents/10162/52baf757-f74c-4993-84c8-3bb72195cf55), rapporteur Germany, final approved version, May 2008 | §0, §1, §2.1 to 2.3, §3.1.2.1, §4.1.1, in an archived copy at web.archive.org; other passages by search | Reproduction authorised if the source is acknowledged. Data from the 1990s to 2005. |
| 2 | Sumitomo, [US 3,818,025 A](https://patents.google.com/patent/US3818025A/en), 1974 | Description and Examples 1 to 3; page 1 checked on the scan | Patent note |
| 3 | American Cyanamid, [US 2,567,146 A](https://patents.google.com/patent/US2567146A/en), 1951 | Description, in part. The machine text is poor. | Patent note |
| 4 | [US 5,367,082 A](https://patents.google.com/patent/US5367082A/en), 1994 | Description, Examples 1 to 6, Tables 1 to 3 | Patent note |
| 5 | United States Rubber, [US 2,419,283 A](https://patents.google.com/patent/US2419283A/en), 1947 | Description and Examples 1 to 7; Example 3 checked on the scan | Patent note |
| 6 | [US 4,258,197 A](https://patents.google.com/patent/US4258197A/en), 1981 | Description, Examples 1 and 13 to 18, Table II | Patent note. Example 17 refers back to other examples for its quantities. |
| 7 | [US 4,316,031 A](https://patents.google.com/patent/US4316031A/en), 1982 | Background section | Patent note. Describes the older process in order to replace it. |
| 8 | [US 2007/0093662 A1](https://patents.google.com/patent/US20070093662A1/en) | Description, Examples 1 to 6 | Patent note |
| 9 | [US 4,182,873 A](https://patents.google.com/patent/US4182873A/en), 1980 | Description, Examples 1 to 19 | Patent note |
| 10 | [US 5,436,346 A](https://patents.google.com/patent/US5436346A/en), 1995 | Description, Examples 1 to 11 | Patent note |
| 11 | [US 9,248,443 B2](https://patents.google.com/patent/US9248443B2/en), 2016 | 6PPD passages and Table 2 | Patent note |
| 12 | IARC, [Q&A on 2-mercaptobenzothiazole](https://www.iarc.who.int/wp-content/uploads/2018/07/QA-on-MBT.pdf), 9 March 2016 | Whole document, not the Volume 115 monograph | All rights reserved: classification cited only |
| 13 | US EPA, [Federal Register, 19 November 2024, 2024-26894](https://www.govinfo.gov/content/pkg/FR-2024-11-19/html/2024-26894.htm), advance notice on 6PPD | Passages by search. Later steps not checked. | US Government work |
| 14 | C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2 | Used for molar masses | MIT licence |
| 15 | American Cyanamid, [US 3,055,909 A](https://patents.google.com/patent/US3055909A/en), 1962 | Description, Examples 1 to 4 | Patent note |
| 16 | *Rubber, 9. Chemicals and Additives*, Ullmann's Encyclopedia, [DOI 10.1002/14356007.a23_365.pub3](https://doi.org/10.1002/14356007.a23_365.pub3) | **Not read here.** #1527 records it as read: §2.3.1 to 2.3.3 (pp. 7-13) and §3.2 (pp. 21-28). | Read record only, no value used |
| 17 | *Dithiocarbamic Acid and Derivatives*, Ullmann's Encyclopedia, [DOI 10.1002/14356007.a09_001.pub2](https://doi.org/10.1002/14356007.a09_001.pub2) | **Not read here.** A comment on #1527 records the sections read. | Read record only, no value used |

**Patent note.** The [USPTO terms of use](https://www.uspto.gov/terms-use-uspto-websites) state that US patent text is typically not under copyright, unless it carries a notice under 37 CFR 1.71(d). Single facts and numbers are used. Yields are the patentees' own claims from laboratory or pilot tests, not plant data. Patent validity was not checked.

**Found but not read:** Banks (1968), [CBS by oxidative condensation](https://doi.org/10.1002/jctb.5010180902), *Journal of Applied Chemistry*, seen as a search result only. It should help with the over-oxidation products.
