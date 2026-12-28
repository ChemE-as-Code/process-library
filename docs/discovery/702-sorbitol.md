# Sorbitol from glucose

**Unreviewed discovery brief for [#702](https://github.com/ChemE-as-Code/process-library/issues/702)**
under #174 and #306. No process ID is reserved. Calculation maturity and review
are *not assessed*. Numbers in brackets refer to the source register.

## Decision

| Item | Proposal |
| --- | --- |
| Route | Catalytic hydrogenation of aqueous glucose over Raney nickel in a continuous fixed bed |
| Feed boundary | Purified glucose solution, 50 wt% solids, at the battery limit. Starch hydrolysis stays outside (#729) |
| Reference product | Aqueous sorbitol solution, 70 wt% dry solids (**ASSUMED** to be the commercial liquid grade) |
| Variant | Crystalline sorbitol powder from the same purified solution |
| Accounting basis | 1 t of sorbitol contained in the product. Water in the product is its own line in both grades |
| Capacity, site, hours, utilities | **OPEN** |

The solution comes first because the crystalline grade needs the same reactor and
purification, then adds steps. Reporting per tonne of contained sorbitol stops the
30 wt% water in the solution from looking like product.

## Route choice

| Route | Evidence | Position |
| --- | --- | --- |
| Raney nickel, fixed bed | A 30-day glucose run with product analysis over time [1]. No catalyst filter in the main stream | **Reference** |
| Raney nickel, suspended | In 1980 a patent described the batch autoclave as the main industrial method, and two stirred tanks in series as in use at some companies [2, col. 1] | Fallback, and the comparison case for catalyst loss and filtration |
| Supported nickel, fixed or ebullated beds in series | Describes the full train from feed to evaporator [3] | Source for purification and pH control |
| Alloyed nickel tablets at 100–400 bar and 20–70 °C | Claims long catalyst life and little metal in the product [4, col. 4 l. 24–27, col. 6 l. 19–22] | Alternative; higher pressure for lower temperature |
| Supported ruthenium, stirred reactor | Modelled at 100–140 °C and 40–60 bar, chosen over Raney nickel because nickel leaches and deactivates [5, catalytic pathway section] | Alternative; metal cost and recovery are **OPEN** |
| Fermentation of fructose | Same model: 2.76 kg evaporator steam per kg sorbitol against 1.09 for the catalytic case, both with dilute-acid pretreatment [5, Table 7] | Not selected |
| Sucrose or invert sugar feed | 50 % sucrose gave about 75 % sorbitol and 24 % mannitol [1, Table 8] | Outside; belongs with mannitol (#703) |

None of these sources reports data from an operating plant. The fixed bed is
chosen because its evidence can be checked, not because it is shown to be today's
dominant technology. A product-specific industrial source is still needed.

## Reaction and test case

C₆H₁₂O₆ + H₂ → C₆H₁₄O₆, with 180.156 + 2.016 = 182.172 g/mol.
One tonne of sorbitol needs **988.9 kg glucose and 11.07 kg hydrogen** at full yield.
The reaction makes no water. Mannitol has the same formula as sorbitol, so glucose
that ends as mannitol uses the same hydrogen.

Bench result to reproduce, US 6,414,201 B1, Example 1 [1]:

| Quantity | Value | Locator |
| --- | --- | --- |
| Reactor | Four 0.5 L jacketed vessels in series, upflow, 2–4 mm catalyst | col. 4 (alloy), col. 5 l. 14–26 |
| Feed | 50 % solution of crystalline glucose, purity 99.7 % | col. 5 l. 39–41 |
| Conditions | 130 °C, 150 kg/cm² (14.7 MPa), 1 volume of feed per hour per volume of catalyst | col. 5 l. 38–42 |
| Day 1 | Residual sugar 0.07 %, sorbitol purity 99.3 % | col. 5, Table 1 |
| Day 10 | Residual sugar 0.14 %, sorbitol purity 99.2 % | col. 5, Table 1 |
| Day 20 | Residual sugar 0.23 %, sorbitol purity 99.1 % | col. 5, Table 1 |
| Day 30 | Residual sugar 0.32 %, sorbitol purity 99.0 % | col. 5, Table 1 |

Two readings of this table are **ASSUMED**. The patent labels the first column
"nonreducing substance"; it rises as the catalyst ages, so it is read here as
unconverted *reducing* sugar. Both columns are read as percent of dry solids.
The pressure is not stated as gauge or absolute.

**Residual sugar sets the catalyst cycle.** A second patent gives 0.21 wt% as the
USP limit for reducing sugars in sorbitol solution [3, col. 2 l. 22–24]. On that
limit the run is in specification on day 10 and out of it on day 20, although
the sorbitol purity barely moves. The current pharmacopoeia limit and its basis
have not been checked and are **OPEN**. The design point is therefore day 10,
which is 240 volumes of feed per volume of catalyst.

## Screening mass balance

Calculated for this brief from the day-10 analysis: 99.2 % sorbitol, 0.14 % glucose
and 0.66 % other solids. **ASSUMED**: the 0.3 % of non-glucose feed solids passes
through unchanged; the remaining other solids are mannitol and similar hexitols;
no losses in purification; no rinse water added; all solids stay in the product.

| kg per t contained sorbitol | 70 wt% solution | Crystalline |
| --- | ---: | ---: |
| Feed solids | 997.0 | 997.0 |
| – of which glucose | 994.0 | 994.0 |
| Feed water | 997.0 | 997.0 |
| Hydrogen consumed | 11.1 | 11.1 |
| **Sorbitol in product** | **1,000.0** | **1,000.0** |
| Other solids in product (glucose, hexitols, feed impurities) | 8.1 | 8.1 |
| **Water in product** | **432.0** | **3.0** |
| Total product | 1,440.1 | 1,011.1 |
| Water evaporated | 564.9 | 993.9 |

Both columns close: 2,005.0 kg in and out, within rounding. Glucose conversion
is 99.86 % and the molar yield on glucose 99.5 %. The day-30 analysis changes
glucose demand by about 0.2 %, so conversion matters for the product
specification far more than for the feed bill.

The powder is **ASSUMED** to hold 0.3 wt% water, the middle of the 0.2–0.4 % that
[6, col. 4 l. 66–68] reports for the sorbitol it melts.

**Evaporation, latent heat only (ASSUMED single effect).** At 2.36 MJ/kg, the latent
heat of water at 60 °C from the MIT-licensed `thermo` package 0.6.1, the solution needs
1.33 GJ and the crystalline grade 2.34 GJ per tonne of sorbitol. The drier grade
thus evaporates about 1.8 times as much water. Not included: sensible heat,
boiling-point rise, credit for extra effects, rinse water, and the melting and
cooling of the solid. These figures do not size a steam system. The steam ratios in [5]
start from a different, biomass-derived stream and cannot validate them.

## Boundary and steps

1. **Feed.** Receive glucose solution, adjust pH, pump and preheat. Nickel systems
   are run neutral to alkaline: [2] uses pH 7–13 and [3] keeps the reactor liquid
   above about 4.5, because acids formed there dissolve nickel [3, col. 4].
   Example 1 in [1] states no pH. Alkali dose is **OPEN**.
2. **Hydrogenation.** Fixed beds in series with excess hydrogen, gas separation,
   recompression and a purge. Import make-up hydrogen (`hydrogen-1` is one possible
   source). Gas circulation, purge and compressor work are **OPEN**.
3. **Purification.** Activated carbon, then cation and anion exchange, which also
   takes up leached nickel [3, col. 6 l. 52–68]. Another patent adds a mixed bed and
   keeps the strong-acid resin below 50 °C, since reducing sugars rise with
   temperature there [7, col. 4 l. 29–32 and claim 1]. That syrup is a non-crystallising
   grade; whether the limit carries over is **OPEN**.
4. **Concentration.** Vacuum evaporation to 70 wt% solids. [3, col. 7 l. 3–11] gives
   50–150 mmHg. This is the end of the reference case.
5. **Crystalline variant.** Evaporate on to a nearly dry melt, crystallise, cool, mill
   and sieve. In [6, col. 3 l. 48–57] melt at 96–97 °C is kneaded and cooled in a
   twin-shaft mixer without seed, giving the gamma form that melts at 100–101 °C.
   A vacuum crystalliser after concentration to about 70 % is the alternative
   [4, Example 5, col. 10]. Yield, dust recovery and milling power are **OPEN**.

Outside: starch hydrolysis, hydrogen production, wastewater treatment, packing,
and downstream sorbitan esters, isosorbide and vitamin C.

## Overlap in the library

| Item | Finding |
| --- | --- |
| `coverage.yaml` | No sorbitol or sugar-alcohol entry. This brief adds none |
| `chemicals/chemicals.yaml` | No `sorbitol` slug. `glucose` and `hydrogen` exist. A process would add `sorbitol` (CAS 50-70-4), and mannitol if it is reported separately |
| Processes | None makes sorbitol. `cellulosic-ethanol-1` lists a small sorbitol nutrient flow. `lactic-acid-1` and `l-lysine-1` buy glucose syrup, so the feed definition should match theirs |
| #1452 hydrogenation section | Shares the hydrogen loop. Its slurry and liquid fixed-bed variants fit; its vapour-phase reference case does not |
| #703 mannitol, #704 isomalt, #705 maltitol, #706 lactitol, #707 xylitol, #708 erythritol | Sibling candidates, out of scope. Several could reuse the purification and evaporation steps |

**Existing Tier-0 activity.** `lci/mappings.yaml` maps `sorbitol` to
`sorbitol-glucose-hydrogenation` in `lci/open/chemicals-organics-b3.yaml`, which the
library's vitamin C activity consumes. This brief changes neither. A sourced process would
replace these inputs, all per kg of dry sorbitol:

| Input today | What a sourced entry would change |
| --- | --- |
| Glucose 0.98893 kg, hydrogen 0.01107 kg | Stoichiometric at selectivity 1. Replace with a measured yield plus purge and dissolved hydrogen |
| Steam heat 1.4 kWh, **ASSUMED** | **Check the water figure.** Its note counts about 2 kg of water per kg sorbitol for 40 % feed to 70 % solution. A balance at those concentrations gives 1.48 − 0.43 = 1.05 kg, or 0.66 kWh at the note's own 0.627 kWh/kg. At 50 % feed it is 0.56 kg. Preheating and rinse water could take up part of the gap |
| Electricity 0.25 kWh, **ASSUMED** | Replace with compressor, pump and purification loads |
| Not counted: nickel catalyst | Add catalyst, activated carbon, resin, regeneration acid and alkali, and wastewater |

The product must also be split by grade, since one figure per kg of dry sorbitol
hides the difference in evaporation shown above.

## Open points

- **Industrial evidence.** Find plant data for reactor type, pressure, yield and
  utilities: an environmental permit, a producer declaration or an openly licensed
  plant study.
- **Reactor window.** [1] gives 110–150 °C and about 40–200 kg/cm² for its catalyst
  (col. 3 l. 51–54); [2] gives 130–180 °C and 500–2,000 psig hydrogen partial pressure
  (col. 3 l. 28–31). Rate data and the heat of reaction are missing; no sourced pair of
  formation enthalpies was found. Heat removal decides whether a fixed bed is
  practical, since [1] warns that concentrated feed makes it harder (col. 3 l. 32–35).
- **Catalyst loading and fate.** Total life, number of cycles, nickel loss per tonne
  and reclamation are unknown. For the slurry case, [7, col. 6 l. 38–40] uses 5 % Raney
  nickel on dry solids and [1, col. 5 l. 66 to col. 6 l. 3] 5 g per 275 g of 50 % solution,
  or 3.6 % on glucose. Neither gives a consumption after reuse.
- **By-products.** [1] does not identify the 0.5–0.7 % of other solids for glucose
  feed. Get a mannitol, iditol and oligomer analysis on commercial syrup, which
  is less pure than the 99.7 % glucose tested.
- **Purification.** Nickel at the reactor outlet, resin capacity, regeneration chemicals,
  rinse dilution and sorbitol loss.
- **Grades.** A nearly pure 70 % solution may crystallise in storage; non-crystallising
  syrups contain other polyols and need a different feed. Fix the specification,
  storage temperature and impurity limits with a current standard. In the United States
  sorbitol is listed for food use under 21 CFR 184.1835 [8].
- **Hazards: not assessed.** The inventory includes high-pressure hydrogen, activated
  nickel that can oxidise in air [2, col. 3 l. 54–58], nickel-bearing solids, hot caustic
  for catalyst activation and combustible sorbitol dust. Exposure, relief, thermal
  runaway and dust explosion need review.

## Next deliverable

After review, draw a block flow diagram of the 70 wt% case with the crystalline steps as
a switchable tail. Reproduce the day-10 analysis, close glucose, hydrogen, water and
nickel balances, then add the purification consumables. Do not enter utility
estimates in the library until an industrial source supports them.

## Source register

Read for this brief; numbers were taken from these only.

1. [US 6,414,201 B1](https://patents.google.com/patent/US6414201B1/en), Shimazu et al. (2002),
   Raney catalyst and sugar alcohols. Description, Examples 1, 2, 7 and 8. Public patent text.
2. [US 4,322,569](https://patents.google.com/patent/US4322569A/en), Chao and Huibers (1982),
   glucose to sorbitol over supported nickel. Full text. Public patent text.
3. [US 4,433,184](https://patents.google.com/patent/US4433184A/en), Huibers, Chao and Shah (1984),
   multi-stage hydrogenation. Description and Examples 1–5. Public patent text.
4. [US 6,124,443](https://patents.google.com/patent/US6124443A/en), Darsow (2000),
   hydrogenation of sugars on nickel alloy bodies. Cols. 2–10. Public patent text.
5. Galán, Martín and Grossmann (2021), *Ind. Eng. Chem. Res.* 60, 5558–5573,
   [doi:10.1021/acs.iecr.1c00397](https://doi.org/10.1021/acs.iecr.1c00397), CC BY 4.0.
   Catalytic pathway and evaporator sections, Tables 6 and 7. An optimisation model of
   a switchgrass plant, not plant data.
6. [US 4,252,794](https://patents.google.com/patent/US4252794A/en), DuRoss (1981),
   gamma-sorbitol. Cols. 1–7. Public patent text.
7. [US 6,417,346 B1](https://patents.google.com/patent/US6417346B1/en), Salome et al. (2002),
   non-crystallising polyol syrup. Description, Examples 1 and 2. Public patent text.
8. [21 CFR 184.1835](https://www.ecfr.gov/current/title-21/section-184.1835), Sorbitol,
   paragraphs (a) to (d). United States federal regulation.

Pointers only, not consulted, no numbers used:
[Ullmann's, Sugar Alcohols](https://doi.org/10.1002/14356007.a25_413.pub3), pub3,
sections 3.2 and 3.3, known here through the scope note on #702, and
[Kirk-Othmer, Sugar Alcohols](https://doi.org/10.1002/0471238961.1921070112012319.a01.pub2).

Molar masses for the mass balance are the library's own (IUPAC 2021). No table,
figure or passage from a source is reproduced.
