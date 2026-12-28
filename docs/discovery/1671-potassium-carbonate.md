# Potassium carbonate and potassium hydrogencarbonate (#1671)

**Proposed reference: anhydrous (calcined) potassium carbonate from 50 wt% potassium hydroxide and
concentrated carbon dioxide.** Carbonation, evaporation and crystallisation of the sesquihydrate share one
vacuum vessel. The crystals are centrifuged and calcined. Potassium hydrogencarbonate is a separate later
product, not a step of this route.

This is a discovery brief for [#1671](https://github.com/ChemE-as-Code/process-library/issues/1671). No process
ID is reserved. Calculation maturity and review are **not assessed**, and acceptance is left to a reviewer.
ASSUMED marks a choice or estimate without a source; "calculated" marks our own arithmetic. Numbers in brackets
refer to the source list at the end.

## Routes

| Route | For | Against | Decision |
| --- | --- | --- | --- |
| KOH + CO2, vacuum crystallisation of K2CO3·1.5H2O, calcination | A plant example with flows that close [1]. The reaction heat evaporates part of the water. Mother liquor gives a place to purge impurities | Slurry handling, a centrifuge and a separate calciner | **Reference** |
| KOH sprayed into a fluidised bed with CO2 | One step to a dry, dense, anhydrous product. Used by Armand Products in Muscle Shoals, in four reactors [2] | No mother liquor, so non-volatile feed impurities stay in the product. No open balance or energy figure found | First variant |
| KCl + CO2 + amine to KHCO3, then calcination | Avoids electrolysis | Laboratory data only: 54–96 % conversion, and 0.3 % chloride in the best run [3]. Needs an alcohol, and the amine must be recovered. With lime this makes calcium chloride liquor | Not selected |

Two related processes fall between the first two rows. In [4], hydroxide and carbonate liquor is sprayed into hot
combustion gas and the crystals are centrifuged. In [5], a finished carbonate solution is granulated in a
fluidised bed. That patent claims 20–30 % less energy than the conventional process, without giving absolute
figures.

The older sequence of separate absorption, evaporation and cooling crystallisation needs more heat and equipment
according to [1], whose owner has an interest in saying so. Ion exchange with ammonium carbonate [6] was not
examined further.

## Product and scope decisions

- **Reference product: anhydrous carbonate.** The Tier 0 activity in `lci/open` and the chemical entry
  `potassium-carbonate` both count K2CO3. A producer's glass grade is anhydrous too [7]. The sesquihydrate holds
  83.6 wt% K2CO3 (calculated) and is an optional draw before the calciner.
- **Target grade**, taken from one producer's glass specification [7]: total alkalinity at least 99.5 wt% as
  K2CO3, water at most 0.5 wt%, KCl at most 0.01 wt%, Na at most 0.38 wt%, K2SO4 at most 75 ppm, Fe at most 2 ppm.
  The JECFA food specification asks for at least 99.0 % after drying [8].
- **Potassium hydrogencarbonate: a separate product.** It needs a second carbonation, its own crystalliser and
  gentle drying. One patent dries the crystals at 50–60 °C under vacuum [9], while the carbonate is calcined above
  240 °C [1]. Armand also makes it by carbonating the carbonate further [2]. It is an intermediate only in the
  amine route. A dry gas-phase carbonation at 70–110 °C and 40–75 % relative humidity is an alternative [10].

## Boundary and basis

**Inside:** receipt of KOH solution and CO2 gas, carbonator-crystalliser, vacuum system and condenser, centrifuge,
mother liquor heater and return, purge, calciner with dust collection, cooling and sizing.
**Outside:** KOH manufacture and its evaporation to 50 wt%, CO2 capture, steam and power generation, purge
treatment, packing and transport, hydrogencarbonate.

| Item | Proposed basis | Status |
| --- | --- | --- |
| KOH feed | 50 wt% in water, as delivered by `potassium-hydroxide-1` | Library design brief, D-002; same strength as example 1 of [1] |
| Feed impurities | At most 50 mg/kg KCl and 1500 mg/kg Na in the solution | Product limits proposed in `potassium-hydroxide-1`, section 4. Sulfate limit **open** |
| CO2 feed | Concentrated by-product gas, about 98 vol% CO2 | Example 1 of [1]. The vent of `ammonia-1` holds 97.9 wt% CO2 |
| CO2 uptake | 88.5 % of the CO2 fed | Calculated from example 1 of [1] |
| Carbonator | About 100 °C, about 300 torr (40 kPa) absolute | Example 1 of [1]; claimed window 80–135 °C, 130 torr to atmospheric |
| Mother liquor | 60 wt% K2CO3 | ASSUMED within the 58–67 wt% of [1] |
| Calcination | 250 °C product temperature | ASSUMED; [1] asks for more than 240 °C, [4] for 250–350 °C |
| Capacity | 25 kt/a, 3.125 t/h | ASSUMED, near a real unit: Altair Chemical states 80 t/d [11] |
| Operating hours | 8000 h/a | ASSUMED |
| Geography | Generic European site next to KOH and CO2 sources | ASSUMED |

At 25 kt/a the plant takes 20.5 kt/a of KOH, 41 % of the 50 kt/a proposed for `potassium-hydroxide-1`, and 9.1 kt/a
of CO2 (calculated from the balance below). That is 1.14 t/h, or 1.6 % of the 72.7 t/h of CO2 in the `ammonia-1` vent.

**CO2 alternatives.** Kiln gas (40–45 vol% CO2) and flue gas (8–14 vol%) also work according to [1]. Altair recovers
CO2 and hot air from a gas-turbine cogeneration unit [11]. Dilute gas brings more vent gas and possibly sulfur
dioxide.

## Reactions

- Carbonation: 2 KOH + CO2 → K2CO3 + H2O
- Crystallisation: K2CO3 + 1.5 H2O → K2CO3·1.5H2O
- Calcination: K2CO3·1.5H2O → K2CO3 + 1.5 H2O
- Hydrogencarbonate step: K2CO3 + CO2 + H2O → 2 KHCO3
- Reverse, on heating: 2 KHCO3 → K2CO3 + CO2 + H2O
- Amine route: KCl + R2NH + CO2 + H2O → KHCO3 + R2NH2Cl, with
  2 R2NH2Cl + Ca(OH)2 → 2 R2NH + CaCl2 + 2 H2O if lime recovers the amine

## Mass balance per 1 t of anhydrous K2CO3

Molar masses in g/mol: K2CO3 138.204, KOH 56.105, CO2 44.009, H2O 18.015. The product is counted as pure K2CO3 and
the CO2 as dry and pure (both ASSUMED), so inert gas and gas moisture are left out. **The purge takes 1 % of the
potassium fed (ASSUMED)**, as 60 wt% liquor. Dust losses are not counted. Sums use
unrounded values, so the last digit can differ by 0.01.

1. K2CO3 in the product: 1000 / 138.204 = 7.2357 kmol. K2CO3 formed: 7.2357 / 0.99 = 7.3088 kmol.
2. KOH: 2 × 7.3088 × 56.105 = 820.12 kg, with the same mass of water.
3. CO2 reacted: 7.3088 × 44.009 = 321.65 kg. CO2 fed: 321.65 / 0.885 = 363.45 kg. Vented: 41.80 kg.
4. Reaction water: 7.3088 × 18.015 = 131.67 kg.
5. Purge: 0.0731 × 138.204 = 10.10 kg K2CO3, with 10.10 × 40 / 60 = 6.73 kg water.
6. Water evaporated: 820.12 + 131.67 − 6.73 = 945.05 kg.

| Stream, kg | In | Out |
| --- | ---: | ---: |
| KOH | 820.12 | |
| Water in the KOH solution | 820.12 | |
| CO2 | 363.45 | 41.80 |
| Anhydrous K2CO3 product | | 1000.00 |
| Purge, K2CO3 and water | | 16.84 |
| Water evaporated | | 945.05 |
| **Total** | **2003.68** | **2003.68** |

| Check, kg | In | Out | Difference |
| --- | --- | --- | --- |
| Total | 2003.68 | 2003.68 | < 0.01 % |
| K | 571.52 | 565.80 product + 5.72 purge = 571.52 | < 0.01 % |
| C | 99.19 | 86.91 product + 0.88 purge + 11.41 vent = 99.19 | < 0.01 % |
| Water | 820.12 fed + 131.67 formed = 951.79 | 945.05 evaporated + 6.73 purge = 951.79 | < 0.01 % |

**Where the water leaves.** Example 1 of [1] gives 792 kg/h of moist cake for 592 kg/h of hydrate and 615 kg/h of
final K2CO3. We read the 200 kg/h difference as adhering liquor, or 325 kg per t of product. At 60 wt% it carries
195 kg of K2CO3 and 130 kg of water. The crystals carry the other 805 kg of K2CO3 and 157 kg of hydrate water. The
calciner therefore removes 287 kg of water and the carbonator 658 kg.

**Check against example 1.** 500 kg/h of KOH gives 615.8 kg/h of K2CO3 by stoichiometry, against 615 kg/h stated.
Water in is 580 kg/h; water out is 405 kg/h evaporated plus 177 kg/h in the cake, together 582 kg/h. The CO2 fed is
115 × 0.98 / 22.414 = 5.03 kmol/h against 4.45 kmol/h in the product, which gives the 88.5 % uptake. The flue-gas
example 2 does not close in the same way: its product needs all the CO2 fed, yet the waste gas still contains some.
It is not used.

**Hydrogencarbonate variant, theoretical.** 1 t of KHCO3 takes 690.2 kg of K2CO3, 219.8 kg of CO2 and 90.0 kg of water.

**Other KOH strengths.** At equal potassium, 45 wt% solution brings 182 kg more water per t of product and 32 wt%
brings 923 kg more. With 32 wt% cell liquor the evaporation moves into this plant.

## Impurities and purge

With the feed at its limits, 1640 kg of KOH solution brings 2.46 kg of Na and 82 g of KCl per t of product.

| | In feed | Out in product | Out in purge | Product limit [7] |
| --- | --- | --- | --- | --- |
| Na, kg/t | 2.46 | 2.34 | 0.12 | 3.8 |
| KCl, g/t | 82 | 78 | 4 | 100 |

This assumes that crystals reject both and that they leave only with liquor: 325 kg/t on the cake and 16.8 kg/t in the
purge, a split of 95 to 5 (ASSUMED ideal). Three points follow:

- **The adhering liquor is the real outlet, not the purge.** A 1 % purge removes only about 5 % of the impurities.
  Washing the cake would make a purer product, but then needs a larger purge.
- **Both limits hold even without a purge**, but chloride has little margin: 82 against 100 g/t.
- **Sulfate depends on the gas.** The 75 ppm K2SO4 limit equals 0.43 mol of sulfur per t of product. If all the SO2
  were absorbed and left with the product, that allows about 52 mol SO2 per million mol of CO2 fed, or about
  5 ppmv in a gas with 9.3 vol% CO2. Flue gas needs a sulfur check first.

In the liquor, Na would settle near 0.7 wt%. Whether a sodium-potassium double salt crystallises at that level is
**open**. The purge could go to brine treatment of the KOH plant, which already plans to use potassium carbonate, but
its sodium would return with it. No credit is taken.

## Heat

Formation enthalpies at 25 °C in kJ/mol from the NBS tables [12]: KOH in 3 H2O −469.462 and in 3.5 H2O −471.302,
interpolated to −469.883 at the 3.114 H2O of a 50 wt% solution; K2CO3 −1151.02; K2CO3·1.5H2O −1609.2; KHCO3 −963.2;
CO2 −393.509; H2O liquid −285.830 and gas −241.818. No purge, all streams at 25 °C.

| Step, per mol K2CO3 | kJ/mol | GJ/t |
| --- | ---: | ---: |
| 50 wt% KOH + CO2 gas → sesquihydrate crystals + 5.73 mol steam | +119.1 | 0.86 |
| Sesquihydrate → K2CO3 + 1.5 mol steam | +95.5 | 0.69 |
| **Minimum heat** | **+214.6** | **1.55** |
| Heating K2CO3 from 25 to 250 °C, 114.43 J/(mol·K) [12], held constant (ASSUMED), not recovered | +25.7 | 0.19 |
| **With hot product** | **+240.3** | **1.74** |

Evaporating all 7.23 mol of water from liquid would take 318 kJ/mol. Carbonation and crystallisation supply about
104 kJ/mol, a third. The dehydration step is 63.6 kJ per mol of water, close to the 65.8 kJ/mol quoted in [13].

At an overall thermal efficiency of 80 % (ASSUMED) the demand is 2.17 GJ/t, or **0.60 kWh/kg**. The Tier 0 activity
assumes 0.8 kWh/kg. Our figure leaves out ejector steam and the heating of excess gas, so it does not replace that
value. No measured consumption was found, and **electricity is open**. The hydrogencarbonate step releases 96.0 kJ
per mol of K2CO3 with liquid water, so it needs cooling.

## Overlap with the library

No process folder and no `coverage.yaml` entry makes potassium carbonate or hydrogencarbonate. Tracker issues #306
and #174 were not checked, because this work had no GitHub access.

| Entry | Relation |
| --- | --- |
| [potassium-hydroxide-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/potassium-hydroxide-1) (#1575) | Supplier, 50 wt% membrane grade. A design brief without a dataset. Its D-003 leaves the carbonate to an entry of its own |
| [sodium-bicarbonate-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/sodium-bicarbonate-1) (#1531) | Pattern for a later hydrogencarbonate entry: cooled carbonation crystalliser, centrifuge, low-temperature dryer, chloride purge. Its solubilities and yields do not transfer to potassium |
| `potassium-carbonate-potassium-hydroxide-carbon-dioxide` in `lci/open/inorganics-gases-fertilisers.yaml` | Tier 0 estimate: 0.81192 kg KOH, 0.31844 kg CO2, 0.8 kWh steam heat and 0.05 kWh electricity per kg, the last two ASSUMED. Unchanged. This brief adds a purge and CO2 loss: 0.820 and 0.363 kg |

**Library processes that buy potassium carbonate.** None has it as a `feed:` exchange. It appears as follows:

| Process | File and key | Amount |
| --- | --- | --- |
| isobutylbenzene-1 | `lca/lca.yaml`, consumable `alkylation-catalyst`; mapped in `lca/mappings.yaml` to `sodium-potassium-carbonate-catalyst` | 680 t/a of catalyst, about 646 t/a K2CO3 at the proxy's 95 % (calculated). The proxy draws on KOH and CO2 directly, not on the Tier 0 carbonate |
| styrene-1 | `lca/lca.yaml`, consumable `catalyst`; mapped to `iron-oxide-dehydrogenation-catalyst` | Promoter in the catalyst, share not stated. The proxy counts it as KOH |
| vinyl-acetate-1 | `lca/lca.yaml`, cut-off `carbonate-make-up` | 27 t/a, cut off |
| ethylene-oxide-1 | `lca/lca.yaml`, cut-off `carbonate-make-up` | 16 t/a, ASSUMED there, cut off |
| ethylene-glycol-1 | `lca/lca.yaml`, cut-off `k2co3-makeup` | No amount given, cut off |

Together this is roughly 0.7 kt/a, far below 25 kt/a: the plant would serve the outside market. Not buyers:
`dl-methionine-1` makes up its potassium with KOH (`feed:KOHF`), and in `direct-air-capture-1` and
`co2-electrolysis-bpm-1` the carbonate forms inside the process. `alkali-cyanates-1` names it for a potassium variant
only. No buyer of potassium hydrogencarbonate was found.

## Hazards

- **KOH solution** causes severe burns, and carbonation releases heat. Loss of vacuum or cooling needs a check for
  boil-up. Aluminium and zinc must not be in contact with it; see the hazard table of `potassium-hydroxide-1`.
- **CO2** is heavier than air and can displace oxygen in low places. The exposure limit is 5000 ppm as an 8 h average
  [14]. This matters at the vent, the centrifuge and any pit.
- **Potassium carbonate dust** irritates eyes, skin and airways. It is hygroscopic and reacts violently with acids
  [15], so acid cleaning must be kept apart from product: it also releases CO2.
- **Hot saturated liquor** deposits crystals on cooling and can block pipes and valves [4]. Lines, valves and the centrifuge need heating and flushing.
- **Materials:** [4] names stainless steel, nickel and nickel alloys for the carbonation loop. Not checked for chloride
  or stress corrosion.

## Weakest numbers

1. **Purge of 1 %** and the ideal impurity split. No plant value was found.
2. **Thermal efficiency of 80 %.** No measured heat or power use was found.
3. **CO2 uptake of 88.5 %**, from one patent example (filed 1971). Recycling the vent gas would raise it.
4. **Adhering liquor of 325 kg/t**, our reading of the same example. It sets both product purity and calciner duty.
5. **Capacity of 25 kt/a.** Altair's 80 t/d would be 26.7 kt/a at 8000 h. The roughly 8000 t/a of CO2 it states [11]
   fits: 26.7 kt/a of K2CO3 needs 8.5 kt/a.

## Open questions

- Does the reviewer accept the crystallisation route and the anhydrous product?
- What sulfate, chlorate and iron levels does the delivered KOH have?
- Is cake washing needed for glass and food grades, and where does the larger purge go?
- Which CO2 source and which real site apply?
- Is there open plant data for steam, power or purge, for either KOH route?
- Is there enough demand to justify a hydrogencarbonate entry of its own?

## Simulation basis to collect

| Topic | Known | Still needed |
| --- | --- | --- |
| Components | K2CO3, KHCO3, KOH, CO2, H2O, N2, O2; Na, Cl and SO4 as impurities; solid K2CO3·1.5H2O, K2CO3, KHCO3 | Sodium-potassium double salts |
| Property method | Electrolyte NRTL or Pitzer (proposal, not tested) | Parameters valid near 60 wt% K2CO3 at 80–125 °C, with free KOH |
| Solubility | 112 g K2CO3 per 100 g water at 20 °C and 156 g at 100 °C ([2], p. 34), or 53 and 61 wt% | K2CO3–KOH–H2O and K2CO3–KHCO3–H2O from 20 to 125 °C, and the effect of Na and Cl |
| Vapour side | Pressure window of [1] | Boiling-point rise of the liquor, which decides whether 40 kPa and 100 °C agree |
| Kinetics | Example flows without vessel volumes [1] | CO2 absorption in concentrated liquor, crystal growth, residence time |
| Solids | Hydrate dehydration is slow near equilibrium [13] | Calciner residence time, dust load, particle size |

## Next deliverable

**One block flow diagram with a balanced component table** (K2CO3, KOH, CO2, H2O, Na, Cl, SO4) for the reference route
at 25 kt/a, showing mother liquor recycle, cake liquor and purge. It should compare no wash with one cake wash. It
starts only after a reviewer accepts this brief.

## Sources

All read on 2026-12-28. Facts are used in our own form; no text, table or drawing is reproduced. Patents were read as
machine-read text on Google Patents, which has reading errors; no patent clearance is implied.

1. [US 3,773,902 A](https://patents.google.com/patent/US3773902A/en), Neumann et al., 1973. Open, full text read.
   Examples 1 and 2, description, claim 1. The mother liquor temperature of example 1 is unreadable in this text.
2. Armand Products, [Potassium Carbonate Handbook](https://www.armandproducts.com/wp-content/uploads/2023/04/Potassium_Carbonate_Handbook_8-6-2021.pdf).
   Open, read in part: introduction, pp. 4, 6 and 34. Copyrighted vendor document, facts only.
3. [US 4,010,243 A](https://patents.google.com/patent/US4010243A/en), 1977. Open, description and examples 1–23 read.
   Examples 8 and 19 give the lowest and highest conversion.
4. [US 3,975,503 A](https://patents.google.com/patent/US3975503A/en), Kali-Chemie, 1976. Open, description and
   example II read.
5. [DD 209612 A1](https://patents.google.com/patent/DD209612A1/en). Open, German text with machine translation,
   description and example read.
6. [US 5,449,506 A](https://patents.google.com/patent/US5449506A/en), 1995. Open, abstract and summary read only.
7. Armand Products, [sales specification, Potassium Carbonate Glass, Anhydrous](https://www.armandproducts.com/products/media/pc-glass-anhydrous),
   rev. 05/22. Open, one page, read in full. Copyrighted vendor document, facts only.
8. FAO/WHO JECFA, [potassium carbonate monograph](https://www.fao.org/fileadmin/user_upload/jecfa_additives/docs/Monograph1/additive-333-m1.pdf).
   Open, read in full. Copyright FAO, facts only.
9. [US 5,445,805 A](https://patents.google.com/patent/US5445805A/en), 1995. Open, read in part: background, summary
   and the worked example. It recrystallises purchased hydrogencarbonate.
10. [US 4,919,910 A](https://patents.google.com/patent/US4919910A/en), 1990. Open, description and examples 1–4 read.
11. Altair Chemical, [Environmental protection](https://www.altairchemical.com/en/environmental-protection/), Saline di
    Volterra plant. Open, potassium carbonate section read. Company statement, facts only.
12. Wagman et al., [NBS tables](https://srd.nist.gov/JPCRD/jpcrdS2Vol11.pdf), J. Phys. Chem. Ref. Data 11, Suppl. 2,
    1982. Open scan; pp. 2-38 (water), 2-328, 2-340 and 2-341 read. The CO2 value is taken from `alkali-cyanates-1`, which
    cites the same tables. Single values only.
13. Mazur et al., [Thermodynamic analysis of dehydration of K2CO3·1.5H2O](https://publications.tno.nl/publication/34639766/HPBSEl/mazur-2022-thermodynamic.pdf),
    preprint, 2022. Open, read in part. The enthalpy is quoted there from another paper and taken as per mole of water.
    Reuse licence not checked, facts only.
14. ILO/WHO [ICSC 0021](https://chemicalsafety.ilo.org/dyn/icsc/showcard.display?p_lang=en&p_card_id=0021&p_version=2),
    carbon dioxide. Open, hazard and limit fields read. Copyright ILO and WHO, facts only.
15. ILO/WHO [ICSC 1588](https://chemicalsafety.ilo.org/dyn/icsc/showcard.display?p_lang=en&p_card_id=1588&p_version=2),
    potassium carbonate, anhydrous. Open, read. Copyright ILO and WHO, facts only.

**Route pointer only:** Ullmann's Encyclopedia, Potassium Compounds,
[doi:10.1002/14356007.a22_039](https://doi.org/10.1002/14356007.a22_039). Licensed, **not read here**. The route list
in #1671 comes from it. No value is taken from it.

## Status against #1671

| Item | Status |
| --- | --- |
| Check entries and issues, choose the boundary | Repository checked and boundary proposed. Tracker issues not checked |
| Review references | Done for the sources above |
| Compare routes and reusable operations | Done |
| Capacity, feed, product, geography, boundary | Proposed, with ASSUMED and open items marked |
| Next deliverable | Block flow diagram with component balance |
| Review and accept the brief, update Project fields | **Open, needs a person** |
