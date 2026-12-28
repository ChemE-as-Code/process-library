# Nitro and nitroso dyes: C.I. Disperse Yellow 42

Discovery brief for [#1662](https://github.com/ChemE-as-Code/process-library/issues/1662), under trackers [#306](https://github.com/ChemE-as-Code/process-library/issues/306) and [#174](https://github.com/ChemE-as-Code/process-library/issues/174). Priority P3, defined brief for review. No process ID is reserved. Calculation maturity and review: not assessed.

**Choice:** model one dye, **C.I. Disperse Yellow 42** (4-anilino-3-nitro-*N*-phenylbenzenesulfonamide, CAS 5124-25-4, C18H15N3O4S), made in water from purchased 4-chloro-3-nitrobenzenesulfonyl chloride and aniline. Stop at the washed press cake.

Labels: *calculated* is our own arithmetic, **ASSUMED** is an estimate for review, **OPEN** has no source yet. Numbers in brackets refer to the source list; patents are cited as column:line.

## Why this product

- It is an arylamino-nitro disperse dye for polyester, the first commercial line named in the issue.
- Both reaction steps run in one kettle, in water, with one amine and no isolated intermediate [1, 4:19–27]. No organic solvent has to be recovered.
- One patent gives charges, temperatures, times, cake mass and yield for this exact dye [1, 5:62–6:23]. A mass balance can be built from it.
- Aniline and soda ash are already made in the library.

A hair-dye nitroaniline would need isomer-clean intermediates and a separate formulation step (scope note in #1662), so it is a weaker first model.

The rest of the class stays as named variants, not modelled here:

| Variant | What would change |
| --- | --- |
| Other sulfonamide disperse dyes | A different amine in either step. The same patent covers mixed amines [1, 4:15–18] |
| Bis(nitrodiphenylamine) sulfones | Starts from a bis(chloronitrophenyl) sulfone instead of the sulfonyl chloride [2, Example 1] |
| Anionic and cationic dyes, azo-nitro dyes | Extra ionic groups or a diazo coupling step. Check against #863 first |
| Hair colourants | Small nitroanilines, nitrophenylenediamines and aminonitrophenols. See #847 |
| Nitroso-metal complexes | Nitrosation and metal complexing, a different process. See #1084 |

## Route comparison

| Route | Evidence | Decision |
| --- | --- | --- |
| **A. One kettle, sodium carbonate, high-purity sulfonyl chloride** | 94–95.2% yield in the soda examples, more than 99% purity, stable α crystal form obtained directly [1, 1:47–62; 6:18–31] | **Reference** |
| B. Calcium or magnesium carbonate | Earlier USSR patent, 6% excess aniline, 20–100 °C. It avoids soda because soda partly hydrolyses the sulfonyl chloride [reported in 1, 1:12–28] | Alternative if the feed is impure. Leaves calcium chloride instead of sodium chloride |
| C. Alkali carbonate, then reprecipitation | Earlier Czechoslovak patent. The dye is dissolved as its sodium salt and precipitated with an ammonium salt at 70–100 °C to reach the α form. Adds salt, energy use and ammonia off-gas [reported in 1, 1:29–46] | Rejected |
| D. Through the diphenylaminesulfonic acid | The acid is isolated, converted to its sulfonyl chloride, then reacted with the second amine [1, 4:27–34] | Rejected, more stages |

The older patents behind B and C were not read; only their description in [1] was. The choice of A depends on feed purity: [1] uses sulfonyl chloride with at least 99.5% pure material after drying [1, 5:41–45].

## Boundary and basis

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 t of pure dye, contained in washed press cake at 70 wt% solids | Choice; solids from [1, 6:18–21] |
| Product quality | Solids 99.5% pure, melting at 154–155 °C, α form | [1, 6:20–23; 1:55–58]. Commercial colour strength, particle size and salt limits **OPEN** |
| Capacity | 1,000 t/y of pure dye over 8,000 h/y, or 125 kg/h | **ASSUMED**, for sizing only |
| Location | Generic European site | **ASSUMED** |
| Feeds | Sulfonyl chloride as a moist paste with about 10% water, liquid aniline, solid soda ash, naphthalenesulfonate-formaldehyde surfactant, water | [1, 5:41–45; 5:65–6:2]. Commercial grades **OPEN** |

**Inside:** charging, both condensation stages, steam stripping and recovery of excess aniline, cooling and crystallisation, filtration, washing, vent treatment, and effluent collection up to the treatment plant.

**Outside:** making the sulfonyl chloride, final effluent treatment, drying, milling, standardising, packing and dyeing.

Reasons for the finishing split:

- **Crystal form is inside.** Route A gives the stable form while the aniline is stripped and the batch cools, so no separate step is needed [1, 1:55–62; 4:55–58].
- **Milling and standardising are outside.** We found no recipe for this dye. For a related sulfone dye, 15 g of dye was ball-milled with 10 parts of naphthalenesulfonate condensate and 75 g of water [2, 5:42–46]. If "parts" means grams, that is 0.67 t of dispersant and 5 t of water per tonne of dye (*calculated*). The dispersant would then rival the synthesis feeds in mass, so it needs its own data.

## Process sequence

1. **Charge.** Suspend aniline and surfactant in aqueous sodium carbonate.
2. **First stage, sulfonamide.** Add the sulfonyl chloride paste over 30 min at 20–25 °C with cooling, then hold 4 h at 40 °C [1, 6:1–4].
3. **Second stage, ring chlorine.** Heat to 100 °C and stir for 9–10 h. Stop when the chlorinated intermediate is below 0.3–0.5% by HPLC area [1, 6:5–13].
4. **Strip.** Dilute with water and blow out the excess aniline with steam [1, 6:13–16]. The recovered aniline can go into later batches [1, 4:58–61].
5. **Crystallise and filter.** Cool to about 25 °C, filter, and wash with water [1, 6:16–18].

The general procedure keeps the batch at pH 7.5–12.5, preferably 8.5–9.5 [1, 4:47–50]. pH matters twice: alkali hydrolyses the sulfonyl chloride (route B note), and it can dissolve the dye as its sodium salt (route C note).

The listed steps add up to about 14 h before stripping, cooling and filtration (*calculated*). With an **ASSUMED** 24 h cycle and 1 t of dye per batch, 1,000 t/y needs three kettles. Each holds about 3.3 t before dilution (*calculated* from the balance below).

## Reactions

Our notation, with Ar = C6H3(NO2):

1. Cl–Ar–SO2Cl + C6H5NH2 → Cl–Ar–SO2NHC6H5 + HCl
2. Cl–Ar–SO2NHC6H5 + C6H5NH2 → C6H5NH–Ar–SO2NHC6H5 + HCl
3. 2 HCl + Na2CO3 → 2 NaCl + CO2 + H2O

Overall (*calculated*): C6H3Cl2NO4S + 2 C6H7N + Na2CO3 → C18H15N3O4S + 2 NaCl + CO2 + H2O

| Ideal feeds | kg/t dye | Ideal products | kg/t dye |
| --- | ---: | --- | ---: |
| Sulfonyl chloride | 693.2 | Dye | 1000.0 |
| Aniline | 504.2 | Sodium chloride | 316.4 |
| Sodium carbonate | 286.9 | Carbon dioxide | 119.1 |
| | | Water | 48.8 |
| **Total** | **1484.3** | **Total** | **1484.3** |

The main side reaction is hydrolysis of the sulfonyl chloride to the sulfonic acid, which stays in the filtrate as its sodium salt [1, 1:22–28]. Its extent in route A is **OPEN**.

## Screening batch balance

*Calculated* from Example 4 of [1], scaled to 1 t of pure dye. The charges were 97.6 g aniline, 5.0 g surfactant, 58.3 g sodium carbonate, 270 g water and 138 g sulfonyl chloride paste. Then came 65 g dilution water and 1000 g wash water. The product was 250 g of cake at 70% solids [1, 5:65–6:23].

| In | kg/t dye | Out | kg/t dye |
| --- | ---: | --- | ---: |
| Sulfonyl chloride, pure | 709.7 | Dye in cake | 1000.0 |
| Impurity in the paste | 3.6 | Impurity in cake | 5.0 |
| Water in the paste | 79.3 | Water in cake | 430.7 |
| Aniline | 560.5 | Excess aniline, to recovery | 44.3 |
| Sodium carbonate | 334.8 | Carbon dioxide | 122.0 |
| Surfactant | 28.7 | Sodium chloride, to filtrate | 324.0 |
| Process water | 1550.6 | Unused sodium carbonate, to filtrate | 41.0 |
| Dilution water | 373.3 | Lost dye, to filtrate | 23.9 |
| Wash water | 5743.0 | Surfactant and other solids, to filtrate | 27.3 |
| | | Water, to filtrate | 7365.4 |
| **Total** | **9383.5** | **Total** | **9383.5** |

**ASSUMED** to close the balance:

- The paste holds exactly 10% water and its solids are 99.5% pure. The patent says "approx." and "at least".
- All sulfonyl chloride becomes dye, and the dye not found in the cake leaves in the filtrate. This stands in for hydrolysis, unreacted intermediate and handling loss, whose split is **OPEN**.
- All HCl is neutralised to CO2, and all salt leaves in the filtrate. In practice some CO2 may stay as bicarbonate and some salt stays in the cake.
- Stripping steam is left out because the patent gives no amount. Its condensate adds to both the distillate and the filtrate.

**The patent's yield basis needs care.** The reported yields only fit a basis of 0.5 mol, the 2-chloronitrobenzene charged in Example 1. They do not fit the sulfonyl chloride charged in the dye step. Data read from [1]:

| Step | Data | Reported yield | Location in [1] |
| --- | --- | ---: | --- |
| Example 1, sulfonyl chloride | 78.8 g 2-chloronitrobenzene in; 138 g paste out, about 10% water, solids at least 99.5% pure | 97% | charge 5:27; product and yield 5:41–45 |
| Example 4, dye | 138 g of the Example 1 paste and 97.6 g aniline in; 250 g cake out, 70% solids, 99.5% pure | 94% | charges 5:65–6:2; product and yield 6:18–22 |
| Example 5, dye | 102.3 g aniline in; 270.5 g cake out, 65% solids | 95.2% | 6:26–31 |
| Example 6, dye | 92.4 g sodium bicarbonate as base; 251.5 g cake out, 69.4% solids | 94.5% | 6:34–39 |
| Example 7, dye | 76.0 g potassium carbonate as base; 237 g cake out, 69% solids | 89% | base and charge 6:42–47; product and yield 6:53–55 |

Reconciliation, all *calculated*:

- 78.8 g of 2-chloronitrobenzene (157.55 g/mol) is 0.500 mol. The paste made from it holds 0.483 mol of pure sulfonyl chloride.
- Example 4 gives 0.471 mol of pure dye. That is 94.3% of 0.500 mol, which matches the reported 94%, but 97.7% of 0.483 mol.
- Cake solids in Examples 5, 6 and 7 give 95.2%, 94.5% and 88.5% of 0.500 mol, matching the reported values after rounding.
- The condensation yield is therefore about 97.7%. Multiplying 94% by the 97% of Example 1 would count the first loss twice.
- **ASSUMED** moisture sensitivity: the patent gives only "approx." 10% water in the paste [1, 5:43]. We assumed a range of 9–11%, which moves the condensation yield between 96.6% and 98.8%. The range is ours, not the patent's.

The aniline excess has the same issue. It is 8.6% over the sulfonyl chloride actually charged but 4.8% on 0.500 mol (*calculated*). Only the second figure fits the patent's stated 1–5% range [1, 4:51–53].

## Effluent

- **Salt.** The filtrate and washings carry about 324 kg of sodium chloride per tonne of dye, roughly 4 wt% before condensate is added (*calculated*). Route B would leave about 300 kg of calcium chloride instead at ideal stoichiometry (*calculated*).
- **Water.** The laboratory wash is 5.7 t per tonne of dye, most of the 7.4 t of filtrate water (*calculated*). Countercurrent washing is the first thing to test.
- **Aniline.** Its solubility is 3.4 g per 100 ml of water at 20 °C [3]. The whole 44 kg excess could therefore dissolve in the filtrate (*calculated*), so stripping, not phase separation, protects the effluent. Residual aniline after stripping is **OPEN**. The steam distillate also carries aniline. **ASSUMED** it is reused or treated. How much stays dissolved depends on the stripping steam, which is **OPEN**: at that solubility, about 1.3 t of condensate per tonne of dye would dissolve the whole excess at 20 °C (*calculated*). With less, a separate aniline layer forms and the water layer is saturated. With more, the water is below saturation and no layer separates.
- **Colour and organics.** Lost dye, hydrolysed feed and surfactant leave in the filtrate. The patent calls the effluent biodegradable [1, 5:6–9] but gives no test data. Treat that as a claim.
- **Solvent.** None is used in the reference route.
- **US rules, for orientation.** The organic chemicals effluent rule covers SIC 2865, which includes dyes [4]. The K181 hazardous-waste listing defines dye production as azo, triarylmethane, perylene or anthraquinone classes [5]. Nitro dyes are not named there. A regulatory specialist must confirm this, and the European rules are **OPEN**.

## Safety

- **Aniline** is toxic by mouth, skin and inhalation, is absorbed through the skin and can cause methaemoglobinaemia. Its flash point is 76 °C, so the 100 °C stage and the stripper need a closed system. It also attacks copper alloys [3].
- **4-Chloro-3-nitrobenzenesulfonyl chloride** is classified as causing severe skin burns and eye damage [6]. Benzenesulfonyl chloride, a close analogue, releases hydrochloric acid in hot water and is incompatible with bases and amines [7]. **ASSUMED** the nitro compound behaves alike: keep the paste cool and dose it slowly.
- **Gas release.** Full neutralisation frees about 122 kg of CO2 per tonne of dye (*calculated*). Dosing rate, foaming and vent size are linked, and the vent will carry aniline vapour.
- **Nitroaromatic heat hazard.** The closest documented case is the 1998 runaway at Morton International in Paterson, New Jersey, which injured nine people [10, abstract]. That plant made another nitro dye, Yellow 96, by the same type of reaction: 2-chloronitrobenzene with an amine, 2-ethylhexylamine [10, p. 1]. Tests showed the wanted reaction starting at 38 °C and the dye decomposing from 195 °C [10, p. 29]. The desired reaction heated the batch towards the second, which released gas and overpressured the vessel [10, p. 32]. The plant's process safety information did not mention the decomposition [10, p. 3].
    - **What carries over:** find the decomposition onset of the dye and the reaction mass first, then show that loss of cooling cannot reach it.
    - **What does not:** those temperatures belong to a different dye and amine. Our batch is also aqueous at about 100 °C, and boiling water is **ASSUMED** to limit its temperature while water and an open vent remain.
    - **OPEN:** no calorimetry was found for our feed, intermediate or dye. Decomposition onset, heat of reaction and the effect of drying out are unknown. Get them before any kettle design. **ASSUMED** dry solids on hot surfaces are the worse case, one more reason to stop at wet cake.
- **The dye** is notified as a possible skin sensitiser and as hazardous to aquatic life with long-lasting effects [8].
- **Upstream.** Making the sulfonyl chloride uses chlorosulfonic acid at 100–110 °C and thionyl chloride [1, 2:27–33]. The older process with a large acid excess is described as raising safety problems [1, 2:19–27]. That is outside this boundary but matters if the feed is made on site.

## Overlap and feed interfaces

`coverage.yaml`, `processes/` and `docs/discovery/` were searched in this repository. None covers a nitro, nitroso or disperse dye. Live issue status was not checked.

| Existing entry | Interface |
| --- | --- |
| `aniline-1` | Direct feed, 560 kg/t charged or 516 kg/t if all excess is reused (*calculated*) |
| `soda-ash-1`, `soda-ash-trona-1` | Direct feed, 335 kg/t |
| `chloronitrobenzenes-1` | Its 2-chloronitrobenzene co-product is the raw material for the sulfonyl chloride, about 453 kg/t dye (*calculated* from [1], Examples 1 and 4). At 125 kg/h of dye that is 57 kg/h, against 1,523 kg/h made there |
| `thionyl-chloride-1` | Reagent for the sulfonyl chloride, outside this boundary |
| `nitrobenzene-1` | Upstream of `aniline-1` only |
| `m-phenylenediamine-1` | No interface for this dye. Its isomers may matter for the hair-colourant variant |
| `sulfanilic-acid-1` | No interface, despite the similar name. This dye is a sulfonanilide and does not use sulfanilic acid |
| [Naphthalenesulfonate condensates](1499-naphthalenesulfonate-formaldehyde-condensates.md) | Same chemical family as the surfactant, but that brief covers a concrete grade |

**Gap:** no library process makes 4-chloro-3-nitrobenzenesulfonyl chloride. It is a purchased feed here, and it carries most of the upstream burden.

Related issues named in #1662: #953 (disperse dyes), #863 (azo dyes), #1084 (metal-complex dyes), #1332 (reactive dyes), #1193 and #1330 (dye overviews), #847 (aminophenols). #953 is the closest overlap. Agree there who owns this dye before opening a child issue.

## Simulation basis

- **Components:** the feeds and products above, plus the chlorinated intermediate, sodium 4-chloro-3-nitrobenzenesulfonate, sodium bicarbonate and air.
- **Reactor:** a batch slurry kettle with two holds and fixed conversion. Kinetics, solids solubility and mass-transfer limits are **OPEN**.
- **Properties:** **ASSUMED** an activity-coefficient model for aniline and water with an electrolyte correction for salt. Aniline–water phase data must be sourced. Treat the dye as a solid.
- **Utilities:** steam, cooling, power and vent treatment are **OPEN**. Stripping steam is likely to be the main unknown.
- **Materials:** chloride brine at 100 °C calls for a corrosion review. No copper alloys on aniline service [3].

## Next deliverable

Draft a **batch block flow diagram and inventory** for route A, with aniline recycle and countercurrent washing as separate cases. Before that, reviewers should confirm the product, the press-cake gate and the split with #953. Open inputs, in order of importance:

1. calorimetry for the feed paste, the reaction mass and the dye;
2. stripping steam use, and aniline left in the filtrate and cake;
3. a plant-scale yield and the fate of the lost 2–3%;
4. wash water and salt limits for commercial cake;
5. a milling and standardising recipe for this dye;
6. an inventory for the sulfonyl chloride;
7. capacity, site and discharge limits.

## Sources

1. W. Brodt, T. Papenfuhs (Hoechst AG), [US 4,851,575](https://patents.google.com/patent/US4851575A/en), 25 July 1989. Description and Examples 1–7 read in the page images of the granted patent.
2. H. A. Stingl (Toms River Chemical Corp.), [US 3,549,311](https://patents.google.com/patent/US3549311A/en), 22 December 1970. Examples 1 and 2 read. Related dye, used for the variant and the milling comparison only.
3. ILO/WHO, [International Chemical Safety Card 0011, Aniline](https://www.inchem.org/documents/icsc/icsc/eics0011.htm), April 2014. Read.
4. [40 CFR 414.11](https://www.law.cornell.edu/cfr/text/40/414.11), paragraph (a)(4). Read.
5. [40 CFR 261.32](https://www.law.cornell.edu/cfr/text/40/261.32), K181 entry and paragraph (b)(1). Read.
6. PubChem, [CID 7323](https://pubchem.ncbi.nlm.nih.gov/compound/7323), GHS classification from notifications. Read.
7. NOAA CAMEO Chemicals, [Benzenesulfonyl chloride](https://cameochemicals.noaa.gov/chemical/2582). Read. Analogue only.
8. PubChem, [CID 21201](https://pubchem.ncbi.nlm.nih.gov/compound/21201), GHS classification from notifications. Read.
9. [Ullmann's Encyclopedia, Nitro and Nitroso Dyes](https://doi.org/10.1002/14356007.a17_383), original edition, 18 pp. Reported read in #1662 (Sec. 5.2.1, pp. 276–277, for this dye type). Not opened for this brief. Pointer only: no text, table or value taken from it.
10. U.S. Chemical Safety and Hazard Investigation Board, [Investigation Report 1998-06-I-NJ, Morton International, Inc.](https://www.csb.gov/assets/1/20/morton_report.pdf), approved August 2000. Printed page numbers; cited passages read. Analogue only, a different dye.

Facts are restated in our own words. Public access to a patent grants no right to copy its text and says nothing about freedom to operate.
