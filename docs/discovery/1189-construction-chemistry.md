---
stage: design-brief/v1
issue: 1189
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: polymers
family_note: ''
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: absent
---
# Construction chemistry: redispersible vinyl acetate–ethylene powder for dry mortars

[Issue #1189](https://github.com/ChemE-as-Code/process-library/issues/1189) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent #306](https://github.com/ChemE-as-Code/process-library/issues/306) · priority P3

**Proposed brief, unreviewed.** Calculation maturity is not assessed and no process ID is reserved.

**Recommendation: model a redispersible polymer powder.** It is the polymer that dry-mortar plants add so that tile
adhesives and renders stick and do not crack. Vinyl acetate and ethylene are polymerised as droplets in water, with
poly(vinyl alcohol) (PVOH) as stabiliser. The resulting dispersion is spray dried with a little fine silica.

**One tonne of powder takes about 723 kg of vinyl acetate, 132 kg of ethylene, 98 kg of PVOH and 57 kg of silica.**
The figures scale up one 30-litre patent batch with a matched drying test [1]. They are not plant data.

**Deployment of this route at industrial scale is unverified.** An EU regulation shows that a mortar producer buys
redispersible powder [3], but no eligible source names a plant that makes it this way.

**Drying is the largest energy use we could quantify.** About 1.4 t of water is evaporated per tonne. Heating the drying air takes
about 8 GJ, with the air temperatures as the main uncertainty.

**The main gaps** are plant electricity, ethylene and vinyl acetate losses, cleaning losses, and a library source of
the right PVOH grade.

Numbers in brackets refer to the [source register](#source-register). **ASSUMED** marks our own choices, *calculated*
marks our arithmetic, and **OPEN** marks what we could not source. Tonnes are metric. Patents are cited as column:line.

## Why this product

"Construction chemistry" is a class, not a product. The obvious first choice, a polycarboxylate ether superplasticiser,
already has a brief, so this one picks a product that is still missing.

| Candidate | Status in the library | Decision |
| --- | --- | --- |
| **Redispersible vinyl acetate–ethylene powder** | None. The [dry mortar brief](961-dry-mortars.md) lists its production route as an open point | **Selected.** Both monomers are library products |
| Polycarboxylate ether solution | Selected product of the [dispersants brief](955-dispersants.md) (#955) | Covered |
| Naphthalenesulfonate condensate | [Brief #1499](1499-naphthalenesulfonate-formaldehyde-condensates.md) | Covered |
| Dry mortar, tile adhesive | [Brief #961](961-dry-mortars.md) | Covered. It is the customer of this product |
| Concrete | [Brief #928](928-concrete.md) | Covered |
| Acid-resistant cement | [Brief #1182](1182-acid-resistant-cement.md) | Covered |
| Gypsum plasterboard | [Brief #1125](1125-gypsum-plasterboard.md) | Covered |
| Cement, clinker, quicklime, hydrated lime | `cement-1`, `cement-clinker-1`, `lime-1`, `hydrated-lime-1` | Covered |
| Cellulose ether thickener | [Brief #720](720-methylcellulose-ethers.md) | Covered |

Set accelerators for sprayed concrete and silane water repellents were not studied. They stay separate candidates.

## Product

| Property | Value | Basis |
| --- | --- | --- |
| Form | Free-flowing white powder that turns back into a dispersion when stirred into water | [1, 3:29–34]; white is **ASSUMED** |
| Sold for | Binder in mortars and renders that dry without cracks and resist water | [1, 3:39–49]; [2, 7:22–32] |
| Ethylene in the copolymer | About 15 wt% | [1, 4:27–28] |
| Lowest film-forming temperature | About 0 °C | [1, 5:16–17] |
| Moisture | 1.0 wt% | **ASSUMED** |
| Bulk density, commercial grade code, CAS number | **OPEN** | The pilot powder's value [1, 5:12] is not used for sizing |

**Composition of the reference powder**, *calculated* from the [balance](#balance-per-tonne-of-powder):

| Component | wt% as sold |
| --- | ---: |
| Vinyl acetate–ethylene copolymer | 83.1 |
| PVOH | 9.7 |
| Silica | 5.6 |
| Salts and surfactant | 0.6 |
| Water | 1.0 |

The library's `ethylene-vinyl-acetate` activity is **not** the same product. It is a high-pressure plastic with 18 %
vinyl acetate, while this copolymer has about 85 %.

## Route and deployment

1. **Prepare the water phase.** Dissolve PVOH, surfactant and buffer. Set pH 5.0 [1, 3:55–65].
2. **Remove oxygen, start and heat.** Add a tenth of the vinyl acetate, then persulfate. Heat from 40 to 60 °C under ethylene [1, 3:65–4:5].
3. **Polymerise.** Feed the rest of the vinyl acetate and persulfate over 8 h at 60 °C and 20 atm of ethylene [1, 4:6–10].
4. **Finish.** Add persulfate and hold at 80 °C for 1.5 h [1, 4:10–14].
5. **Cool and release the ethylene.** Send it to a burner or recover it.
6. **Add the rest of the PVOH**, about a fifth of the total, as a solution [1, 4:16–23]. Dilute to 40 % solids [1, 4:39–41].
7. **Spray dry.** Blow the silica into the tower through a separate nozzle so that the soft particles do not stick [1, 4:54–57].
8. **Separate, sieve and bag.** The powder leaves by the tower cone and a cyclone [1, 4:60–63]. Final filter, sieve and bagging are **ASSUMED**.

| Evidence | What it shows | What it does not show |
| --- | --- | --- |
| Regulation (EU) 2020/1336, recital 643 [3] | Saint-Gobain buys PVOH-based redispersible powder for its gypsum and mortar production, so the product type is traded | Which polymer it is, who makes it, where, how, or how much |
| US 8,039,563 [2] | Batches with 284 kg of vinyl acetate, dried and tested in tile adhesive [2, 7:37–59; 9:17–26] | PVOH solution strength, so the batch cannot be balanced |
| US 3,883,489 [1] | Full charges, solids check and drying gas temperatures | Production scale. Drying ran for over a week in a 1.6 m tower [1, 4:41–45; 4:63–65] |

**Deployment: unverified.** Commercial use of redispersible powder in mortar is shown [3]. Industrial production by
vinyl acetate–ethylene emulsion polymerisation and spray drying is not: the evidence for the route is two patents, and no
plant, capacity or operating status is claimed here.

The newer patent differs. In [2] the reaction runs up to 120 °C and 55 bar, which shortens it, and the copolymer has 8 %
ethylene [2, 7:46–59]. The powder gets 8 % extra PVOH before drying and 10 % calcium magnesium carbonate after it
[2, 8:26–35]. The older patent is the reference only because its batch can be balanced.

## Boundary

**Functional unit: 1 t of powder as sold, 1 wt% moisture, at the factory gate.**

- **Purchased:** vinyl acetate, ethylene, PVOH with about 88 % of its acetate groups removed, fumed silica, sodium lauryl
  sulfate, sodium acetate, sodium disulfite, ammonium persulfate, demineralised water, steam, power, nitrogen, bags.
- **Inside:** water-phase preparation, polymerisation, cooling, degassing, dilution, spray drying, powder handling, bagging.
- **Outside:** making the purchased inputs, vent burner, wastewater plant, delivery, mortar mixing.
- **Co-products:** none.
- **Wastes:** off-spec powder, ethylene vent, dryer exhaust with vinyl acetate traces, reactor and tank rinses.

Selling the 50 % dispersion without drying is a separate product. It would remove the dryer and the silica.

## Does the patent batch add up?

Charges in Example I [1, 3:55–4:23], grouped by us, in grams:

| Charge | Before and during reaction | After cooling | Total |
| --- | ---: | ---: | ---: |
| Vinyl acetate (760 + 6,880) | 7,640 | – | 7,640 |
| PVOH, two viscosity grades (500 + 319; 135 + 86) | 819 | 221 | 1,040 |
| Sodium lauryl sulfate | 7 | – | 7 |
| Sodium acetate, anhydrous | 15.3 | – | 15.3 |
| Sodium disulfite | 12.5 | – | 12.5 |
| Ammonium persulfate (6 + 14 + 4) | 24 | – | 24 |
| Water (7,700 + 250 + 600 + 150; 1,250) | 8,700 | 1,250 | 9,950 |

Ethylene was held at constant pressure and its mass is not given. We get it from the 15 % in the copolymer. Residual monomer
is reported as below 0.5 wt% [1, 4:29]. We take it as vinyl acetate, on the mass of dispersion (both **ASSUMED**).

| *Calculated*, g | No residual monomer | 0.5 % residual, **reference** |
| --- | ---: | ---: |
| Unreacted vinyl acetate | 0 | 100.1 |
| Ethylene in polymer = reacted vinyl acetate × 15/85 | 1,348.2 | 1,330.6 |
| Copolymer | 8,988.2 | 8,870.5 |
| Solids (copolymer, PVOH and 58.8 g of salts and surfactant) | 10,087.0 | 9,969.3 |
| Dispersion | 20,037.0 | 20,019.4 |
| **Solids content** | **50.3 %** | **49.8 %** |

**The patent states 50 % [1, 4:24], so the recipe agrees with it within about 0.3 percentage points.** This is a real check, because the
solids content was not used to find the ethylene. It is a weak test of the ethylene content itself: 10 % or 20 % ethylene would
give 48.5 % or 51.1 % at the same residual. PVOH is 11.7 % of the copolymer, inside the preferred 10–15 % [1, 2:36–39].

## Balance per tonne of powder

Assumptions beyond the batch:

| Quantity | Value | Basis |
| --- | --- | --- |
| Silica | 6 % of the dispersion solids | [1, 5:4–8]. Counted as dry |
| Powder lost to waste | 1 % of dry powder | **ASSUMED** |
| Moisture of powder | 1 % | **ASSUMED** |
| Unreacted vinyl acetate | All leaves with the dryer exhaust | **ASSUMED**, upper case |
| Ethylene released after reaction | Gas space of 15 % of the reactor at 20 atm absolute and 80 °C, none recovered | **ASSUMED**. Ethylene dissolved in the dispersion is **OPEN** |
| Rinsing water and polymer in it | Not counted | **OPEN** |

Scaling: 990 kg of dry product holds 990 / 1.06 = 933.96 kg of dispersion solids. With 1 % loss, 943.40 kg must be made, which
is 0.09463 kg for each gram of solids in the batch table.

| In | kg per t |
| --- | ---: |
| Vinyl acetate | 722.98 |
| Ethylene (125.91 polymerised + 6.07 released) | 131.98 |
| PVOH | 98.42 |
| Fumed silica | 56.60 |
| Sodium lauryl sulfate | 0.66 |
| Sodium acetate | 1.45 |
| Sodium disulfite | 1.18 |
| Ammonium persulfate | 2.27 |
| Water in the recipe | 941.57 |
| Water to dilute to 40 % solids | 464.05 |
| **Total** | **2,421.17** |

| Out | Wet, kg per t | Dry matter, kg per t |
| --- | ---: | ---: |
| **Powder as sold** | **1,000.00** | **990.00** |
| Powder lost to waste | 10.10 | 10.00 |
| Water evaporated | 1,395.52 | 0 |
| Vinyl acetate in dryer exhaust | 9.47 | 9.47 |
| Ethylene released | 6.07 | 6.07 |
| **Total** | **2,421.17** | **1,015.54** |

Dry matter in is 2,421.17 − 1,405.62 kg of water = 1,015.54 kg. **Both residuals are 0.00 kg by construction** (printed lines may
differ by 0.01). That checks the arithmetic, not a plant. No chain-transfer agent is used in this recipe.
Initiator mass is counted as staying in the powder.

**Dispersion before dilution:** 1,894.4 kg at 49.8 % solids. **Dryer feed:** 2,358.5 kg at 40 % solids.

### Dry copolymer only

This balance counts only monomer that became polymer. Unreacted vinyl acetate and released ethylene are taken off first.
PVOH, silica, salts, surfactant, initiator and water are left out.

| Monomer, kg per t of powder | Purchased | Not polymerised | Polymerised |
| --- | ---: | ---: | ---: |
| Vinyl acetate | 722.98 | 9.47 (dryer exhaust) | 713.50 |
| Ethylene | 131.98 | 6.07 (released) | 125.91 |
| **Total** | **854.96** | **15.54** | **839.42** |

| Dry copolymer | kg per t of powder |
| --- | ---: |
| **In:** monomer polymerised | **839.42** |
| Out: in powder sold | 831.02 |
| Out: in powder lost to waste (1 %) | 8.39 |
| **Out, total** | **839.42** |
| **Residual, in − out** | **0.00** |

Lines may differ by 0.01 from rounding. This residual is zero **by construction**, because the copolymer is defined as the monomer that reacted.

**Check against the patent's solids content.** Copolymer can also be found from the stated 50 % solids [1, 4:24], without
the monomer charge: 50 % of 20,019.4 g of dispersion, less 1,040 g of PVOH and 58.8 g of salts and surfactant.

| Dry copolymer in the batch | g | kg per t of powder |
| --- | ---: | ---: |
| In: monomer polymerised | 8,870.5 | 839.42 |
| Out: from 50 % solids | 8,910.9 | 843.24 |
| **Residual, in − out** | **−40.4** | **−3.82 (−0.5 %)** |

If "50 %" is a rounded value between 49.5 and 50.5 % (**ASSUMED**), the residual lies between +59.7 and −140.5 g, or +0.7 to −1.6 %.
Zero is inside that range, so the recipe and the solids content agree. The dispersion mass includes the calculated ethylene, so the
check is not fully independent. It does not measure losses in a plant.

### What the losses could change

- **Vinyl acetate.** 9.5 kg is an upper case, because the source only says "below" 0.5 %. At 0.05 % (**ASSUMED**) it would be about
  0.9 kg. Finishing with initiator, distillation or gas stripping lowers it [2, 6:14–16]. A related Wacker test pulled vacuum for 60 minutes [4, 10:42–43].
- **Ethylene.** Reactor volume is 1,755 kg / 1,060 kg/m³ / 0.85 = 1.95 m³ per tonne of powder. Its gas space of 0.292 m³ holds 20.8 kg/m³ [5].
  In the 30-litre autoclave the same method leaves about 12.5 L of gas space with 260 g, or **20 % of the ethylene
  polymerised**. Fill level and recovery therefore matter. The 1,060 kg/m³ is **ASSUMED**.
- **Anti-caking agent.** 14 % aluminium silicate also worked [1, 6:1–8]. It would lower the copolymer share of the powder.

## Reaction heat

Heats of polymerisation come from one US government review [6, Table 1]. We used 4.184 kJ/kcal.

| Monomer | Heat | Reacted, kmol | MJ per t of powder |
| --- | --- | ---: | ---: |
| Vinyl acetate, liquid to solid, 76.8 °C | 21.3 kcal/mol = 89.1 kJ/mol [6, p. 223] | 713.50 / 86.089 = 8.288 | 738.6 |
| Ethylene, gas to liquid polymer, calculated there | 24.7 kcal/mol = 103.3 kJ/mol [6, p. 222] | 125.91 / 28.053 = 4.488 | 463.9 |
| **Total** | | | **1,202** |

- **Cooling:** about 1.2 GJ/t. Spread over the 8 h feed this is 42 kW per tonne of powder in the batch. Heating the batch,
  dissolving PVOH and heat of dissolving ethylene are left out.
- **If cooling failed** with all monomer unreacted, the mix could heat by about 200 K (1,202 MJ / 1,755 kg / 3.4 kJ/(kg·K), heat capacity
  **ASSUMED**). Feeding the monomer slowly, as the patent does, keeps the unreacted amount far lower.
- These are homopolymer values. The heat for the copolymer is **OPEN**.

## Drying heat

The patent dried with nitrogen, 90–91 °C in and 58–62 °C out [1, 4:48–52]. A plant is modelled here with
**air at 125 °C** [2, 8:31–33] leaving at **75 °C**, the middle of the preferred 60–90 °C [2, 6:35–38]. Air is used once and
heated from 15 °C at 60 % humidity (**ASSUMED**).

| Step | *Calculated*, MJ per t of powder |
| --- | ---: |
| Water: 1,395.5 kg × (2,634.6 − 83.9) kJ/kg, from 20 °C liquid to 75 °C vapour [5] | 3,559 |
| Solids and silica: 1,000 kg × 1.8 kJ/(kg·K) × 55 K | 99 |
| Water left in the powder | 2 |
| **Heat taken from the air** | **3,661** |
| Air needed: 3,661 MJ / 50.9 kJ/kg | 71.9 t dry air |
| **Heat to the air, 15 to 125 °C: 112.0 kJ/kg** | **8,054** |
| Fuel at 87 % boiler efficiency on net heating value [7] | 9,257 |
| CO₂ from natural gas at 56.1 kg/GJ [8] | 519 kg |

Air enthalpy uses 1.006 kJ/(kg·K) for dry air and 1.88 for vapour. These two, the 1.8 for solids and no wall loss are **ASSUMED**. The
exhaust is at about 10 % relative humidity, so it could take up more water in principle. Product stickiness and moisture set the real limit.

| Case | Dry air, t | Heat to air, GJ | CO₂, kg |
| --- | ---: | ---: | ---: |
| **Reference, 125 → 75 °C, 40 % solids** | **71.9** | **8.05** | **519** |
| Patent gas temperatures, 90 → 60 °C, with air | 117.8 | 8.99 | 580 |
| 125 → 60 °C | 54.4 | 6.09 | 393 |
| 125 → 90 °C | 104.5 | 11.70 | 755 |
| 150 → 75 °C, the hottest inlet in [9, 4:44–46] | 48.0 | 6.59 | 425 |
| 125 → 75 °C, 30 % solids | 111.8 | 12.52 | 807 |
| 125 → 75 °C, 45 % solids | 59.3 | 6.64 | 428 |

**Outlet temperature and feed solids matter most.** Heat recovery from the exhaust is not included. It would lower every case.

If all 9.47 kg of vinyl acetate left with the reference air, the exhaust would hold about 170 mg/m³ (dry air at 0 °C and 1 atm, 1.293 kg/m³).
Whether that needs treatment depends on the permit and is **OPEN**.

| Other utilities | Per t of powder | Status |
| --- | ---: | --- |
| Dryer fan | 125 kWh | *Calculated* for 71.9 t of air, 1.225 kg/m³, 5 kPa and 65 % efficiency, all **ASSUMED** |
| Atomising air or feed pump, stirring, silica feed, powder transport | – | **OPEN**. The pilot nozzle's 20 kg/h of air [1, 4:52–53] should not be scaled |
| Steam to heat the batch and dissolve PVOH | – | **OPEN** |
| Rinsing water | – | **OPEN** |

## Library links

| Entry | Would supply | Would not supply |
| --- | --- | --- |
| `vinyl-acetate-1` | The main monomer. Each 10,000 t of powder needs about 7,230 t, or 3.6 % of its 200,000 t/a (*calculated*) | Inhibitor content and storage limits |
| `ethylene-1` | Ethylene | Compression to reactor pressure |
| `polyvinyl-alcohol-1` | A stand-in for the upstream burden | **The right grade.** It makes 98.5 % hydrolysed PVOH. This recipe needs about 88 % |
| [Fumed silica brief](1097-nanostructured-materials.md) | Route for the anti-caking agent | A dataset. The brief's 150 m²/g product also differs from the 230 m²/g used here [1, 5:4–6] |
| [Peroxodisulfate brief](1620-peroxodisulfates.md) | Route for ammonium persulfate | A dataset |
| `demineralised-water-1`, `utility-steam-ng-boiler`, `utility-cooling-tower` | Water, steam, cooling | Refrigeration, if the dispersion must be cooled below cooling-water temperature |
| `polyvinyl-acetate-emulsion-vam` in `lci/open` | Rough comparison for the dispersion step | Ethylene, drying and silica. Do not count it together with this process |
| [Dry mortar brief](961-dry-mortars.md) | The customer, 20.1 kg of powder per tonne of its tile adhesive | – |

## Safety

**Not assessed.** A design must cover at least loss of cooling, ethylene under pressure, flammable vinyl acetate, vapour in the
dryer exhaust, dust explosion of the organic powder in warm air, and breathing of fine silica.
The patent's use of nitrogen as drying gas [1, 4:48–49] is not evidence that air is safe or unsafe.

## Open points

1. A current producer recipe that can be balanced, with PVOH, anti-caking agent and ethylene content.
2. Metered dryer fuel, power, feed solids and air temperatures.
3. Ethylene: amount released, dissolved share, and whether plants recover it.
4. Residual vinyl acetate before drying, and what happens to it in the dryer.
5. Rinse water, reactor deposits, off-spec powder. The 1 % loss has no source.
6. A library source of 88 % hydrolysed PVOH. Partial hydrolysis would be a variant of `polyvinyl-alcohol-1`.
7. World production. No open figure was found, so the coverage entry gives none.
8. Deployment: an eligible source that names an operating plant, its route and its capacity.

## Priority recommendation

**Keep P3.** Deployment of the route is unverified, but the product type is traded and it links two library monomers to a construction product. One patent supports the material
balance well enough for a concept model. Raise the priority if a producer shares dryer data, because drying is the largest energy use found here.

## Source register

Read on 2026-12-30. A text search of the four patents found no copyright notice.

| No. | Source | Used for | Reuse |
| --- | --- | --- | --- |
| 1 | Matschke, K., Rauterkus, K. J., Seip, D. and Zimmermann, W., [US 3,883,489](https://patents.google.com/patent/US3883489A/en), Process for the preparation of a dispersible vinyl acetate/ethylene polymer powder, Hoechst, 13 May 1975, Example I | Recipe, solids check, drying | US patent; facts restated |
| 2 | Weitzel, H.-P., [US 8,039,563 B2](https://patents.google.com/patent/US8039563B2/en), Process for preparing lattices stabilized by polyvinyl alcohol, Wacker Chemie, 18 October 2011, Dispersion D1 and powders P1–P7 | Newer practice, drying air | US patent; facts restated |
| 3 | European Commission, [Implementing Regulation (EU) 2020/1336](https://eur-lex.europa.eu/eli/reg_impl/2020/1336/oj) of 25 September 2020 imposing definitive anti-dumping duties on imports of certain polyvinyl alcohols originating in the People's Republic of China, OJ L 315, recital 643 | Commercial use of redispersible powder only | EU law, reuse with acknowledgement under Decision 2011/833/EU |
| 4 | Schulze, J. et al., [US 4,859,751](https://patents.google.com/patent/US4859751A/en), Process for emulsion polymerization, Wacker-Chemie, 22 August 1989, Comparative Example G (its monomer feed also holds vinyl chloride) | Degassing step | US patent; facts restated |
| 5 | Bell, I. H. et al., [CoolProp 8.2.0](https://github.com/CoolProp/CoolProp), `PropsSI`: water by its IAPWS-95 equation, ethylene by its reference equation of state (underlying works not read here) | Water enthalpies, ethylene density | MIT |
| 6 | Roberts, D. E., [Heats of polymerization. A summary of published values and their relation to structure](https://nvlpubs.nist.gov/nistpubs/jres/44/jresv44n3p221_A1b.pdf), J. Res. Natl. Bur. Stand. 44 (1950) 221–232, Table 1, pp. 222–223 | Reaction heat | US government work |
| 7 | This repository, `processes/utility-steam-ng-boiler`, `DESIGN.md` D-003 | Boiler efficiency | CC BY 4.0 |
| 8 | IPCC 2006 Guidelines, Vol. 2, Ch. 2, Table 2.3, p. 2.18: 56,100 kg CO₂/TJ. Value as located in earlier briefs, not opened again here | CO₂ factor | Single cited fact |
| 9 | Weitzel, H.-P., Ball, P. and Figge, R., [US 6,127,483](https://patents.google.com/patent/US6127483A/en), Redispersible, dispersion-powder composition, Wacker-Chemie, 3 October 2000 | Range of inlet temperatures | US patent; facts restated |

**Not accessed:** the [Ullmann chapter "Construction Chemistry"](https://doi.org/10.1002/14356007) named in the issue. Only its title was used.
**Set aside:** producers' datasheets, for which no reuse terms were found, and commercial news reports about plants, which are not eligible sources here. No values from either are used.
