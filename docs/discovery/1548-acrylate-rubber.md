# Acrylate rubber (ACM)

Sourcing brief for [#1548](https://github.com/ChemE-as-Code/process-library/issues/1548), under [#306](https://github.com/ChemE-as-Code/process-library/issues/306) and [#174](https://github.com/ChemE-as-Code/process-library/issues/174). P3 candidate. Calculation maturity and review are **not assessed**. No process ID is reserved and no design is approved.

Letters in square brackets refer to the [source register](#source-register). **ASSUMED** marks a value chosen here, **OPEN** a value nobody has sourced yet, and *calculated* our own arithmetic.

## Decision

**Reference route: semi-batch radical emulsion copolymerisation of ethyl acrylate and n-butyl acrylate with 1.4 wt% mono-n-butyl fumarate as cure-site monomer, at 12–23 °C with a persulfate/ascorbate redox system. The latex is coagulated with sodium sulfate; the crumb is washed, squeezed and dried in a screw extruder, and baled.**

- One patent example gives almost the whole recipe, from the monomer emulsion to the washed crumb [B, Production Example 1]. A second one by the same company gives the extruder drying and baling step [A, Example 1].
- Both main monomers are already library products (`acrylate-esters-1`). Only the cure-site monomer, 1.4% of the charge, is a specialty.
- Suspension polymerisation is a named **variant**, not balanced here.

Three findings matter most:

1. **Washing sets the water demand.** The reference example washes six times and leaves about 28 t of salty effluent per tonne of rubber. Two hot washes, as in A, would leave about 8 t (*calculated*).
2. **Mechanical dewatering sets the drying demand.** Squeezing the crumb to 20 wt% water cuts the water to evaporate from about 1,010 to 250 kg/t (*calculated*).
3. **Unreacted monomer has no sourced destination.** At 95% conversion, about 53 kg/t of acrylates stay in the latex. None of the examples read describes stripping them.

## Product definition

| Property | Reference grade | Status |
| --- | --- | --- |
| Composition, wt% | Ethyl acrylate 49.3, n-butyl acrylate 49.3, mono-n-butyl fumarate 1.4 | B, para. 0136 |
| Mooney viscosity, ML 1+4 at 100 °C | 33 | B, para. 0136 |
| Water in the bale | 0.4 wt% | A, para. 0293. B's oven-dried crumb had 0 wt% |
| Form | 20 kg bale of laminated sheet | A, para. 0297 |
| Ash, residual coagulant, residual monomer | OPEN; A measured 0.11 wt% ash for its own recipe [A, Table 2] | No limit chosen |

**Grade variants**

| Variant | Example composition, parts per 100 of monomer | Source |
| --- | --- | --- |
| Carboxyl cure site, with alkoxy ester | Ethyl 50, n-butyl 34, 2-methoxyethyl acrylate 14, monobutyl fumarate 2 | C, col. 16, Production Example 1 |
| Chlorine cure site | Ethyl 42.2, n-butyl 35, 2-methoxyethyl acrylate 20, acrylonitrile 1.5, vinyl chloroacetate 1.3 | A, para. 0301 |
| Epoxy cure site | Ethyl 28, n-butyl 38, 2-methoxyethyl acrylate 27, acrylonitrile 5, allyl glycidyl ether 2 | A, para. 0288 |

The cure site decides which curing system the buyer can use, so these are different products. The upstream plant is the same. A grade with alkoxyethyl acrylate takes 7–47% of its monomer from a purchased specialty in the examples read [A, C, D].

## Routes compared

| Route | Open evidence | Decision |
| --- | --- | --- |
| **Emulsion, persulfate/ascorbate/iron**, monomer emulsion fed over 3 h | 95% conversion, 1 h after the feed ends, at 23 °C [B, para. 0132] | **Selected** |
| Emulsion, organic hydroperoxide with sulfoxylate, all monomer charged at the start | 95% at 20 °C [C, col. 16, Production Example 1]; about 97% in 16 h at 5 °C and pH 7 [D, col. 14, Reference Example 1] | Variant. The full charge at the start makes heat removal harder |
| **Suspension** in polyvinyl alcohol solution, *tert*-butyl hydroperoxide | 6 h at 55 °C, then sodium borate to solidify the polymer; conversion not stated [F, col. 6, Polymer C] | Variant. About 5.8 parts of polyvinyl alcohol per 100 of monomer (*calculated*), and boron in the effluent |

## Recipe skeleton

Basis: 100 parts of monomer by mass. All reference values come from B, Production Example 1, paras. 0131–0136, unless marked otherwise.

| Item | Reference | Other examples |
| --- | --- | --- |
| Monomers | Ethyl acrylate 49.3; n-butyl acrylate 49.3; mono-n-butyl fumarate 1.4 | Cure-site monomer 1.2–4 parts [A, C, D, E] |
| Water | 46.3 in the monomer emulsion, 170.9 in the reactor, 7.5 with the initiator: 224.6 in total (*calculated*) | 200 [C, E]; 100 [D] |
| Emulsifiers | Sodium lauryl sulfate 0.567; polyoxyethylene dodecyl ether 1.4 | 1.7–1.8 of a phosphate ester salt or phosphate [A, E]; 3 of sodium lauryl sulfate [C] |
| Initiator | Potassium persulfate 0.22, as a 2.85 wt% solution | 0.1 [E] |
| Reducing agents | Sodium ascorbate 0.264; ferrous sulfate 0.00033 | Ascorbate 0.1 [E] |
| Temperature | Cooled to 12 °C at the start; held at 23 °C after the feed | 5 °C [D]; 20 °C [C] |
| Time | 3 h feed plus 1 h hold | 16 h [D] |
| Conversion | 95%, then hydroquinone; its amount is not stated | about 100% [A]; 95% with 0.0075 parts of hydroquinone [E] |
| pH in the reactor | **OPEN**, not stated | Adjusted to 7 [D] |
| Solids in the latex | 29.8 wt%, of which 29.0 wt% is rubber (*calculated*) | 20–40 wt% as A's narrowest range [A, para. 0119] |
| Added to 100 parts of latex | Phenolic antioxidant 0.3; polyethylene oxide 0.011; lubricant 0.075 | – |
| Coagulation | 60 parts of water and 3.3 of sodium sulfate per 100 of latex mixture, 85 °C | Magnesium sulfate or calcium chloride, 1.1 parts each [B, paras. 0146, 0157] |
| Washing, per 100 of dry crumb | 4 × 388 water, 1 × 388 water with 0.13 sulfuric acid (pH 3), 1 × 388 pure water; 5 min each | 2 × 194 water at 70 °C, 15 min each [A, para. 0291] |
| Drying | Extruder, taken from A: feed 65 °C, squeezed to 20% water, 10% after the steam vent, 0.4% at the die, rubber at 140 °C [A, paras. 0293–0294] | Hot air, 110 °C, 1 h [B, para. 0136] |

The reference joins B's latex and washing to A's extruder. **ASSUMED:** B's crumb behaves like A's in that extruder. No example shows this combination.

The encyclopedia chapter named in the issue is a qualitative pointer only. It supplies no recipe and no number here.

## Boundary and basis

| Item | Reference value | Status |
| --- | --- | --- |
| Functional unit | 1 t of dry copolymer, in bales that also hold antioxidant and 0.4 wt% water | ASSUMED |
| Capacity | 5,000 t/y | ASSUMED; the announced size of one plant in Thailand [G]. Its owner put its whole group at 22,000 t/y in 2021 [H] |
| Operating hours | 8,000 h/y, or 625 kg/h | ASSUMED |
| Site | Generic, no country | ASSUMED |
| Finishing loss | 1% of the polymer, as crumb fines | ASSUMED |

- **In:** acrylate esters, cure-site monomer, demineralised and industrial water, emulsifiers, redox chemicals, hydroquinone, antioxidant and coagulation aids, coagulant, sulfuric acid, nitrogen, steam, power, chilled and cooling water.
- **Inside:** monomer emulsion make-up, polymerisation, latex blending, coagulation, screening, washing, extruder dewatering and drying, sheet cooling, baling, vent collection, effluent pretreatment.
- **Out:** ACM bales, wastewater, fines, vents, and unreacted monomer.
- **Excluded:** monomer production, final wastewater treatment, compounding and curing. **The entry stops at the bale**; compounding belongs to [#1231](https://github.com/ChemE-as-Code/process-library/issues/1231).

## Selected process

1. **Emulsify.** Mix the monomers, emulsifiers and part of the water.
2. **Polymerise.** Purge the reactor with nitrogen, cool it to 12 °C, and feed the monomer emulsion, persulfate and reducing agents over 3 h. Hold at 23 °C, then stop with hydroquinone.
3. **Remove monomer.** **OPEN.** The examples go straight to coagulation. A plant would probably need a vacuum or steam strip here, or vapour capture at the hot steps.
4. **Blend.** Add antioxidant, polyethylene oxide and lubricant to the latex.
5. **Coagulate.** Dilute, heat to 85 °C, and add sodium sulfate with stirring. Screen the crumb.
6. **Wash.** Four water washes, one acid wash, one pure-water wash.
7. **Dewater and dry.** Drain the crumb, squeeze it through slotted barrels, and dry it in heated barrels under vacuum in the same extruder.
8. **Bale.** Cool the sheet, cut, stack and wrap.

A's extruder is a useful size check: a 132 mm screw, 35 diameters long, delivered 700 kg/h [A, para. 0296]. One such machine covers the 625 kg/h needed (*calculated*).

## Screening balance per tonne of dry ACM

*Calculated* from the recipe above. **ASSUMED:** all monomers convert equally, so the polymer has the composition of the charge; all antioxidant stays in the rubber; all salts, emulsifier and other aids leave with the water; nothing hydrolyses.

1. Polymer made = 1,000 / 0.99 = 1,010.1 kg. Fines = 10.1 kg.
2. Monomer charged = 1,010.1 / 0.95 = 1,063.3 kg. Unreacted = 53.2 kg.
3. Latex water = 1,063.3 × (46.294 + 170.853 + 7.72 × 0.9715) / 100 = 2,388.6 kg.
4. Latex = 1,063.3 + 2,388.6 + 20.9 emulsifiers + 5.1 redox chemicals = 3,477.9 kg. With 13.4 kg of blended additives: 3,491.3 kg.
5. Coagulation water = 0.60 × 3,491.3 = 2,094.8 kg. Sodium sulfate = 0.033 × 3,491.3 = 115.2 kg.
6. Wash water = 6 × 3.88 × 1,010.1 = 23,515.2 kg. Sulfuric acid = 0.0013 × 1,010.1 = 1.3 kg.
7. Dry bale solids = 1,000 + 10.4 antioxidant = 1,010.4 kg. At 20 wt% water they hold 252.6 kg; at 0.4 wt%, 4.1 kg. Evaporated = 248.5 kg.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| Ethyl acrylate | 524.2 | ACM copolymer in bales | 1,000.0 |
| n-Butyl acrylate | 524.2 | Antioxidant in bales | 10.4 |
| Mono-n-butyl fumarate | 14.9 | Water in bales | 4.1 |
| Emulsifiers | 20.9 | Crumb fines | 10.1 |
| Persulfate, ascorbate, iron salt | 5.1 | Unreacted monomer | 53.2 |
| Antioxidant | 10.4 | Water vapour from the extruder | 248.5 |
| Polyethylene oxide and lubricant | 3.0 | Effluent: water | 27,745.9 |
| Sodium sulfate | 115.2 | Effluent: salt, acid, emulsifier, other aids | 145.6 |
| Sulfuric acid | 1.3 | | |
| Water: latex | 2,388.6 | | |
| Water: coagulation | 2,094.8 | | |
| Water: washing | 23,515.2 | | |
| **Total** | **29,217.8** | **Total** | **29,217.8** |

Hydroquinone, nitrogen and packaging are not counted. E's hydroquinone level would add 0.08 kg.

**Check.** B states the coagulant as 11 parts per 100 of polymer as well as 3.3 per 100 of latex mixture. The balance gives 11.4, which agrees to within B's rounding.

**Conversion.** At 97% and 99%, the monomer charge falls to 1,041 and 1,020 kg/t, and unreacted monomer to 31 and 10 kg/t. A reports about 100%, with no unreacted monomer. Longer reaction may therefore replace a stripper; its effect on this grade is **OPEN**.

### Salt and effluent

| Case | Wash water, t/t | Effluent water, t/t | Coagulant, kg/t |
| --- | ---: | ---: | ---: |
| **Reference: six washes, sodium sulfate** [B] | 23.5 | 27.7 | 115 |
| Same washes, magnesium sulfate or calcium chloride [B, paras. 0146, 0157] | 23.5 | 27.7 | 38 |
| Two hot washes at 194 parts [A], rest as reference | 3.9 | 8.1 | 115 |

- Salt averages about 4.2 g per kg of water across the mixed effluent, but about 26 g/kg in the first serum before washing. Keeping the serum apart leaves the wash water weak enough to consider for reuse.
- Using the last washes as feed to the first (counter-current) is the obvious saving. No source read reports it for ACM.
- The third row is a scenario. A reached 0.11 wt% ash with two hot washes [A, Table 2], but with a phosphate emulsifier, 2% magnesium sulfate solution and fast stirring. A gives no volume for that solution, so its salt use per tonne is **OPEN**.
- E washes in 3,500 parts of water per 100 of solids and stops on the conductivity of the water [E, cols. 11–12]. Conductivity is a better control target than a fixed number of washes.
- Emulsifier, unreacted acrylates and fines add organic load. The load is **OPEN**.

### Heat and drying

- **Reaction heat: about 700 MJ/t** (*calculated*: 8.94 kmol of reacted monomer at 78 kJ/mol). The 78 kJ/mol is **ASSUMED**, an order of magnitude for acrylates; no open measurement could be read. Without cooling it would warm the latex by about 58 °C (specific heats 2.0 and 4.19 kJ/kg·K, ASSUMED), so the 12–23 °C window needs chilled water.
- **Heating for coagulation: about 1.3 GJ/t** (*calculated*: latex from 23 to 85 °C and dilution water from 20 to 85 °C). This is larger than the drying heat of the extruder route.
- **Drying,** *calculated*:

| Route | Water evaporated, kg/t | Heat, GJ/t |
| --- | ---: | ---: |
| **Extruder, crumb squeezed to 20% water** | 249 | 0.75: 0.56 evaporation, 0.19 heating rubber and water |
| Hot air, crumb drained to 50% water | 1,006 | 3.5 |
| Hot air, crumb drained to 60% water | 1,512 | 5.3 |

The extruder figure is a minimum without losses, supplied by both the barrel heating and the screw. The split and the motor power are **OPEN**. The hot-air rows use 3.5 MJ per kg of water, the ASSUMED duty of the [rubber finishing brief](1524-rubber-finishing.md). Drained crumb usually holds 50–80% water [A, para. 0142].

**At 5,000 t/y:** 2,621 t each of ethyl and n-butyl acrylate, 74 t of cure-site monomer, 576 t of sodium sulfate and about 139,000 t of effluent a year. With an ASSUMED 8 h batch cycle, one reactor would make 5 t of rubber in about 17 t of latex per batch.

## Overlap and supply in this library

A text search of `coverage.yaml`, `chemicals/chemicals.yaml`, `processes/`, the open LCI files and the merged briefs found no ACM entry. Live issue status was not checked.

| Item | Boundary against it |
| --- | --- |
| `acrylate-esters-1` | **Supplies both main monomers.** Its `process.yaml` lists methyl, ethyl, n-butyl and 2-ethylhexyl acrylate, one per case. The gap named in the issue is therefore closed for ethyl and n-butyl acrylate. This plant would need about 328 kg/h of each: 4.2% of the ethyl case (7,740 kg/h) and 3.3% of the butyl case (9,918 kg/h). The cases are alternatives, so one plant does not make both at once. |
| `acrylic-acid-1` | **Upstream of the esters.** No direct feed to ACM. |
| 2-Alkoxyethyl acrylates | **Gap, purchased specialty.** `acrylate-esters-1` has no such case. Not needed for the reference grade. |
| Mono-n-butyl fumarate | **Gap, purchased specialty.** `fumaric-acid-1` and `oxo-butanols-1` make possible precursors; the esterification is not covered. |
| Vinyl chloroacetate, allyl glycidyl ether | **Gaps, purchased specialties** for the other cure-site grades. |
| `acrylonitrile-1` | **Supplies** the minor comonomer of two variants. |
| [Peroxodisulfates brief](1620-peroxodisulfates.md) | **Initiator supply candidate.** Potassium persulfate is a variant there. |
| `sulfuric-acid-1` | **Supplies** the acid wash. |
| Coagulants | **Open estimates only:** `sodium-sulfate-from-sulfuric-acid-and-caustic-soda` and `magnesium-sulfate-magnesia-sulfuric-acid`. |
| [Rubber finishing brief](1524-rubber-finishing.md) | **Reusable operation.** Its emulsion-rubber row asks for latex solids, coagulant, pH, wash ratio and salt purge; this brief gives all except pH. Its solvent loop does not apply. |
| [#1155](https://github.com/ChemE-as-Code/process-library/issues/1155) SBR, [#1134](https://github.com/ChemE-as-Code/process-library/issues/1134) NBR and chloroprene | **No product overlap.** Same latex, coagulation and washing sequence, but gaseous or chlorinated monomers. |
| [#1339](https://github.com/ChemE-as-Code/process-library/issues/1339), ethylene acrylic elastomers | **Out of scope.** Ethylene is a main monomer there, which means a pressure process. |
| [#1271](https://github.com/ChemE-as-Code/process-library/issues/1271), acrylic ester polymers; [#1345](https://github.com/ChemE-as-Code/process-library/issues/1345), industrial latex | **Out of scope.** They sell the dispersion; ACM is coagulated and sold dry. The open entry `acrylic-polymer-dispersion-ba-mma` is not a proxy for ACM. |

## Simulation basis

- **Reaction:** *n* CH2=CH–COOR → –[CH2–CH(COOR)]*n*–, addition with no by-product. Ethyl acrylate is C5H8O2, n-butyl acrylate C7H12O2 and mono-n-butyl fumarate C8H12O4. Use one conversion step at 95% until kinetics are sourced.
- **Polymer:** a non-volatile solid with the mass composition of the feed.
- **Properties:** the esters are only partly soluble in water. If stripping is modelled, the ester–water pairs need a method with two liquid phases, such as NRTL (a suggestion). Water and salt elsewhere need only a mass balance.
- **Catalyst:** none. The redox chemicals are used up.

## Hazards

- **Runaway.** The monomers can polymerise in storage or in the reactor. Limit the unreacted monomer in the reactor by feed control, and keep an emergency stopper ready.
- **Inhibitor and oxygen.** Phenolic inhibitors need dissolved oxygen in monomer storage, while the reactor must be free of it. Do not blanket monomer tanks with pure nitrogen.
- **Vapour.** Ethyl acrylate is flammable and has a strong odour at low concentration. Hot coagulation, washing and extruder vents need capture.
- **Oxidiser.** Keep persulfate away from ascorbate and organics before dosing.
- **Dryer.** Rubber leaves A's extruder at 140 °C. Blocked flow means overheating.
- **Corrosion.** Hot chloride serum, if calcium chloride is used, and the acid wash limit the choice of steel. Materials are **OPEN**.

These statements are our engineering judgement for a later hazard study.

## Open questions

1. Which cure-site monomer should the first model use, and who supplies it? The fumarate is chosen for its complete example, not for its market share.
2. How is residual monomer removed, and to what limit? Is it recovered, burnt or biologically treated?
3. Can the washes run counter-current, and what residual salt does the buyer accept?
4. Which coagulant do producers use? Magnesium sulfate cuts the salt mass by two thirds, but magnesium left in carboxyl grades may affect curing.
5. What are the extruder's motor power and barrel heat, and does it run on this grade?
6. What pH do the polymerisation and coagulation run at?
7. What is the measured heat of polymerisation, and which rate law applies?
8. What do plants actually consume? No plant energy, water or emission figure was found. The EU reference document on polymers was not read.

## Weakest numbers

1. **Wash water, 23.5 t/t.** A laboratory procedure, not a plant figure.
2. **Unreacted monomer, 53 kg/t.** Follows directly from one example's 95%.
3. **Heat of polymerisation and finishing loss.** Both ASSUMED.
4. **Extruder drying of this grade.** Joined from two patents.

## Next deliverable

One block flow diagram of the reference route from monomer tanks to bales. It uses the balance above as its stream table, and shows the serum, the wash water and the unreacted monomer as separate streams. First confirm the grade and the 5,000 t/y, and choose between a monomer stripper and higher conversion. No benchmark plant data were found. Acceptance of this brief and Project updates remain with the maintainers. No automatic progression to 3D.

## Source register

European applications are cited by paragraph, US patents by column. The US patents were read as page scans. Read on 2026-12-28.

| Key | Source | Read status and use |
| --- | --- | --- |
| A | [EP 4 001 315 A1](https://patentimages.storage.googleapis.com/91/cc/2a/17f9b5fff818f2/EP4001315A1.pdf), acrylic rubber bale (Zeon) | Coagulation to drying sections, Examples 1–4 and Table 2 read. Extruder, hot washing, cure-site grades. |
| B | [EP 3 533 807 A1](https://data.epo.org/publication-server/rest/v1.2/patents/EP3533807NWA1/document.html), Method for producing acrylic rubber (Zeon) | Production Examples 1, 5, 9 and 12 and Table 1 read. Reference recipe, coagulation and washing. |
| C | [US 7,459,495 B2](https://patents.google.com/patent/US7459495B2/en), Acrylic rubber composition and crosslinked object | Production Examples 1 and 2 read. Hydroperoxide initiation. |
| D | [US 6,657,014 B1](https://patents.google.com/patent/US6657014B1/en), Crosslinkable rubber composition and crosslinked object | Reference Example 1 read. Cold batch at pH 7. |
| E | [US 12,180,311 B2](https://patents.google.com/patent/US12180311B2/en), Method for producing acrylic rubber | Columns 11–12 read. Washing to a conductivity target. |
| F | [US 7,056,986 B2](https://patents.google.com/patent/US7056986B2/en), Ethylene-acrylic copolymer rubber composition | Column 6, Polymer C read. Suspension variant, an ethylene-free comparison polymer. |
| G | [European Rubber Journal](https://www.european-rubber-journal.com/article/2067090/zeon-to-build-acrylic-rubber-production-unit-in-thailand), Zeon to build acrylic rubber production unit in Thailand | Trade press, capacity statement read. |
| H | [Zeon press release, 3 September 2021](https://www.zeon.co.jp/en/news/assets/pdf/210903.pdf) | Read in full. Start-up and group capacity. |
| I | [Ullmann's, Rubber, 4. Emulsion Rubbers](https://doi.org/10.1002/14356007.o23_o01), section 5, pp. 640–642 | **Not accessed** for this brief; known only through the scope note in #1548. Qualitative; no value taken from it. |

Library facts come from the `process.yaml` files of the named processes and the open LCI files named above.

Facts are restated in our own words with their source, and all balances are our own calculations. No text, table, figure or licensed-database value is reproduced. The patents' legal status and freedom to operate were not checked.
