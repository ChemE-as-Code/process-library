# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes.
Propylene glycol (1,2-propanediol, MPG) by non-catalytic hydration of propylene oxide, a new
continuous Tier 2 entry of the library at coverage rank 151, issue
ChemE-as-Code/process-library#678. Concept stage: design basis,
balanced BFD/PFD solved by core, duties, equipment list and a preliminary gate-to-gate LCI.
Out of scope here: P&IDs, layout, HAZOP, TEA, datasheets.

Starting point (2026-12-03): library `main` at 13392768 with the core pin v1.13.0. Templates:
`ethylene-glycol-1` (the analogous EO hydration: excess water, multi-effect evaporation, vacuum
glycol columns, mass allocation), `propylene-oxide-1` (structure, design specifications,
balance-output script) and `ethanolamines-1` (three co-products, mass allocation recorded with
its deviation). Requires cheme-as-code 1.13 (plant.yaml).

## Source register

Facts are restated in our own words; nothing is copied. "Read" means the passage named was read
in this work (2026-12-03).

| id | source | locator | access / terms | used for |
|---|---|---|---|---|
| SRC-1 | EP 2 108 639 A1, Shell Internationale Research Maatschappij (2009): Process for the preparation of monopropylene glycol, https://patents.google.com/patent/EP2108639A1/en | [0023] water to propylene oxide 10:1 to 1:1, preferably 6:1 to 3:1 by weight; [0024] 130 to 350, preferably 170 to 250 degC; [0025] 1000 to 7000 kPa; [0027], [0028] water removed by multi-effect distillation, 10 to 1500 kPa, 10 to 250 degC, pressure and temperature falling towards the last column, a bleed of the recycle water against low-boiling by-products; [0029] MPG distilled at 5 to 10 kPa and 70 to 170 degC; [0030], [0031] an adiabatic plug-flow reactor, 5:1 by weight, 210 degC, 5000 kPa; water column 250 degC and 1300 kPa, MPG column 170 degC and 10 kPa; [0033] Comparative Example 1: 350 mL water, 70 g propylene oxide, 250 degC, 50 bar, 6 min; Table 2: MPG/DPG 10.7 by weight, 470 ppmw of the propylene oxide to propionaldehyde, methylethyldioxolane and allyl alcohol | read (description and PDF text); patent, facts only | D-003 to D-006, D-010 |
| SRC-2 | US 2,623,909 A, Celanese Corp. (1952): Hydrolysis of 1,2-propylene oxide to 1,2-propylene glycol, https://patents.google.com/patent/US2623909A/en | description: fewer than 3 parts water per part oxide by weight give an excessive amount of dipropylene glycol; more than 5 parts give fewer glycol ethers but a lower conversion in the same time; 125 to 160 degC, autogenous pressure; pH held with methyl formate or CO2. Examples I to III: 300, 400 and 500 parts water per 100 parts oxide (9.7, 12.9 and 16.1 mol/mol), 60 min (II at 150, III at 125 degC; I's temperature is lost in the text); 92, 89 and about 82 % hydrolysed; of the hydrolysed oxide 88.5/11.5, 87.3/12.7 and 91.8/8.2 % to MPG/DPG (III states the basis: the hydrolysed oxide) | read (Google Patents OCR text); patent, facts only | D-004, benchmark |
| SRC-3 | US 5,488,184 A (1996): Process for the preparation of alkylene glycols, https://patents.google.com/patent/US5488184A/en | Example 4.3 (for comparison): propylene oxide and water 1:5 mol without catalyst at 160 degC, 3 h: more than 99 % converted, selectivity 81.5 % MPG and 17.8 % DPG | read; patent, facts only | D-004 |
| SRC-4 | Dunn, J.B. et al. (2015) Supply chain energy and greenhouse gas analysis of bio-based chemicals in GREET, Argonne National Laboratory ANL/ESD-14/9 Rev., https://publications.anl.gov/anlpubs/2016/04/121327.pdf | section 5.1 (printed p. 60): the hydration "is uncatalyzed and occurs at 200°C and 15 atm", water to propylene oxide "about 15" mol/mol, 0.1 t DPG and 0.01 t TPG per t MPG (relayed from Chinn and Kumamoto 2011, a licensed handbook); its Aspen model (Tables 43 to 46) at 155 or 177 degC and 22 bar, three flashes and three vacuum columns at 0.1 bar; Table 45: 11 MMBtu natural gas, 0.01 MMBtu electricity and 1.1 t propylene oxide per ton (Table 46: 10 MMBtu), "ton" not defined | read; US government report, facts only; its own tables disagree (155 against 177 degC; 10 against 11 MMBtu) | D-003, D-004, D-012 (cross-checks only) |
| SRC-5 | Akyalcin, S. (2017) Chem. Ind. Chem. Eng. Q. 23(4), 573-582, doi 10.2298/CICEQ170203011A (open access) | the series scheme water + PO -> PG (k1), PG + PO -> DPG (k2), DPG + PO -> TPG (k3); uncatalysed rate constants at 358, 373 and 388 K with 7.5 mol water per mol (Table 2): k2/k1 = 1.75, 2.23 and 2.53 (our arithmetic); it relays 12 to 20 mol water per mol for the non-catalytic process from Kirk-Othmer (licensed, not used) | read | D-004 |
| SRC-6 | Giner Santonja, G. et al. (2019) BAT Reference Document for the Food, Drink and Milk Industries, EUR 29978 EN (JRC118627), https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2020-01/JRC118627_FDM_Bref_2019_published.pdf | section 2.3.2.2.4, Multistage evaporation: one unit of steam in the first evaporator "might remove three to six units of water"; up to seven stages, "three to five is more common"; the last stage's vapour condensed on cooling water; "Steam requirements for single-stage evaporators are 1.2–1.4 t/t of evaporated water" | read; EU Commission reuse policy (Decision 2011/833/EU), facts only | D-005, D-008, D-012 |
| SRC-7 | Falcke, H. et al. (2017) LVOC BREF, EUR 28882 EN, doi 10.2760/77304 | 2.1.2.1.7 (propylene glycols: MPG and DPG side streams of the column, an exothermic process with energy recovery); 7.2.2.5 (ethylene glycol: excess water removed by multiple-effect evaporation and vacuum distillation; no catalyst, all the oxide converted, excess water to limit the adiabatic temperature rise); 7.3.4 (a multi-effect evaporator in the glycols dewatering cuts energy; no meaningful range of energy figures) | read (the PDF's text) | D-001, D-005, D-012 |
| SRC-8 | Wikipedia, Propylene glycol (raw text, accessed 2026-12-03) | Production: mainly from propylene oxide, 2.16 Mt a year (a 2018 source); "non-catalytic high-temperature process at 200 °C to 220 °C" or catalytic at 150 to 180 degC with ion exchange resin or a little sulfuric acid or alkali; "Final products contain 20% propylene glycol, 1.5% of dipropylene glycol, and small amounts of other polypropylene glycols"; industrial or pharmacopoeia grades "typically 99.5% or greater" | read; CC BY-SA text, facts only | D-001, D-002, D-004, coverage volume |
| SRC-9 | The `chemicals` 1.5.2 and `thermo` 0.6.1 packages (core's environment, C. Bell, MIT) | ideal-gas data of process/materials.yaml (`cheme chemistry thermo`); liquid formation enthalpies (CRC, WebBook, ATcT); liquid heat capacities (HeatCapacityLiquid: HEOS_FIT, ZABRANSKY_SPLINE_C for propylene glycol, DADGOSTAR_SHAW, an estimate, for DPG and TPG); heats of vaporization (EnthalpyVaporization: HEOS_FIT, DIPPR_PERRY_8E for propylene glycol, MORGAN_KOBAYASHI estimates for DPG and TPG); vapour pressures; liquid volumes; modified UNIFAC (Dortmund) groups and DOUFIP2016 parameters; identifiers (InChIKey, PubChem CID) of the new registry entries | open-source packages queried 2026-12-03; single values with their source (library ADR 0037); the underlying works not read here | materials, reactions, scripts/balance.py, chemicals registry |
| SRC-10 | ILO/WHO International Chemical Safety Card ICSC 0321, 1,2-Propanediol (2014), https://chemicalsafety.ilo.org/dyn/icsc/showcard.display?p_card_id=0321&p_version=2&p_lang=en | flash point 101 degC (closed cup), auto-ignition temperature 420 degC, explosive limits 2.6-12.6 vol% in air, combustible | read | D-009 |
| SRC-11 | processes/propylene-oxide-1, ethylene-glycol-1, ethanolamines-1 (this library) | propylene-oxide-1 makes 99.99 wt% propylene oxide (HPPO) and sends 0.9 wt% propylene glycol with its effluent to treatment; ethylene-glycol-1's evaporator and allocation; ethanolamines-1's allocation record | library, internal | D-001, D-003, D-011 |
| SRC-12 | Ullmann's Encyclopedia (Propanediols), Kirk-Othmer (Glycols), Chauvel and Lefebvre, Petrochemical Processes; S&P Global PEP reports on propylene glycol | - | not read (licensed or not open); named as leads for plant consumptions, kinetics at 200 degC and product specifications | leads only |

## D-001 Route and boundary (2026-12-03)

Decided: propylene oxide hydrated with a large excess of water **without catalyst** in an
adiabatic tubular reactor; the water removed in a four-effect evaporator and a vacuum drying
column and recycled with a bleed; MPG, DPG and TPG separated in three vacuum columns. The
boundary is the plant gate: propylene oxide from its producer, demineralised water from the
site, the products to storage, the bleed to the site's biological treatment and the heavy
residue to incineration. This is the analogue of ethylene-glycol-1's glycol section (SRC-11,
SRC-7 7.2.2.5), and it is the route that Wikipedia (SRC-8) and the Argonne report (SRC-4) name
as the industrial one for the non-catalytic variant.

**An existing entry makes propylene glycol already.** propylene-oxide-1 forms 0.9 mol% of its
propylene oxide as propylene glycol in its reactor and sends it, 0.9 wt% of its effluent, to
biological treatment; it does not recover it (its D-006). That is a by-product in a waste
stream, not a supply; no library entry offers propylene glycol as a product, so this dedicated
route is the library's first producer and every future consumer can link it.

Rejected:
- **Catalytic hydration** (ion exchange resin, a little sulfuric acid or alkali, 150 to 180 degC,
  SRC-8; the catalysed patents of SRC-3): higher MPG selectivity at less water, but the catalysts'
  life, acid removal and salts need data this concept does not have; the non-catalytic process
  is the one with open plant conditions (SRC-1, SRC-4). A later case.
- **Glycerol hydrogenolysis to propylene glycol** (bio-based): a different feedstock and catalyst
  system; a later entry (propylene-glycol-2) if wanted.
- **Recovering the propylene glycol in propylene-oxide-1's effluent**: 0.15 t/h at 0.9 wt% in
  17 t/h of water with glycol ethers; not a production route.
- **Propylene oxide made in the same plant**: the library has propylene-oxide-1 (HPPO, merged
  2026-12-03); this entry links it.

## D-002 Capacity, products and operating hours (2026-12-03)

80 kt/a of MPG in 8000 h (10 t/h), ASSUMED: the order of a single-train glycol unit beside a
propylene oxide plant; it takes 8.54 t/h of propylene oxide, 68 % of propylene-oxide-1's
12.5 t/h. No open source read here sizes a plant. World output is about 2.16 Mt a year
(SRC-8, a 2018 figure).
Products (C-301 to C-303 splits, D-006): MPG 99.85 wt% (0.06 wt% water, 0.09 wt% DPG), inside the
"typically 99.5% or greater" of industrial and pharmacopoeia grades (SRC-8; no specification
sheet read); DPG about 99.5 wt% (0.5 wt% MPG); TPG about 98 wt% with the heavier glycols
lumped (2 wt% DPG). All cooled to 313 K.

## D-003 Feeds and the water ratio (2026-12-03)

- **Propylene oxide** from propylene-oxide-1, 99.99 wt%, taken as pure (its 50 ppm(wt) methanol
  and 100 ppm(wt) water left out). HPPO propylene oxide carries no organic acid to neutralise,
  so SRC-1's base addition (crude propylene oxide with acetic acid) is not needed; its
  comparative example without base is the reference point used here. 0.854 kg per kg of MPG.
- **Water ratio: 15 mol water per mol propylene oxide at the reactor inlet** (a design
  specification that varies the make-up water; 4.65 kg/kg), ASSUMED from SRC-4 ("about 15") and
  inside the open data: SRC-2's examples at 9.7 to 16.1 mol/mol, SRC-1's comparative example at
  16.1, and SRC-1's preferred 3:1 to 6:1 by weight (9.7 to 19.4 mol/mol). The choice trades MPG
  selectivity against evaporation (D-004 table).
- **Make-up water**: demineralised, 0.270 kg per kg of MPG: the water the hydration takes up
  (0.22 kg), the bleed and the water in the MPG.

## D-004 Reaction and the glycol split against the water ratio (2026-12-03)

The glycols form in series: PO + H2O -> PG (HYD1), PO + PG -> DPG (HYD2), PO + DPG -> TPG (HYD3),
and further (SRC-5). R101 is a conversion step with core's `selectivity:` on the key PO:
complete conversion, PG 0.892579, DPG 0.050706 and TPG 0.002003 kmol per kmol of PO (TPG
lumping the heavier glycols, counted at 4/3 TPG per tetrapropylene glycol so the PO balance
holds); core derives the three extents.

**Complete conversion, ASSUMED.** SRC-3's uncatalysed comparison converts more than 99 % in 3 h
at 160 degC with 5 mol/mol; at the reactor's 423 to 491 K and with SRC-1's 6 min at 250 degC
for its comparative example, a tubular reactor of tens of minutes' residence time converts the
oxide fully (the BREF says the same of the EO hydration, SRC-7). The residence time is not
sized: no open rate constants at these temperatures (SRC-5 stops at 388 K).

**The split: a consecutive-reaction model with one relative rate.** Each ring opening is first
order in PO and in the attacking hydroxyl compound; one ratio r = k(glycol)/k(water) per mole
holds for PG, DPG and TPG. Integrated to complete conversion (scripts/balance.py), the split
depends on the water ratio and r only. **r = 1.76 reproduces SRC-1 Comparative Example 1**
(MPG/DPG 10.7 by weight at 16.1 mol/mol, 250 degC). Cross-checks against the other open data:

| source | water, mol/mol | reported | model at r = 1.76 | r that fits |
|---|---|---|---|---|
| SRC-1 Comp. Ex. 1, 250 degC | 16.1 | MPG/DPG 10.7 by weight | 10.7 | 1.76 |
| SRC-4 (relayed), about 200 degC | about 15 | 0.1 t DPG per t MPG (MPG/DPG 10) | 10.0 | 1.76 |
| SRC-8 (product), conditions not given | about 16 (implied by the composition: 20 wt% MPG, 1.5 wt% DPG, the rest water, back-calculated to 16.2) | MPG/DPG 13.3 by weight | 10.8 | about 1.4 |
| SRC-2 Example III, 125 degC, 82 % hydrolysed | 16.1 | 91.8/8.2 % of the oxide to MPG/DPG | 89.9/9.5 % (oxide basis, full conversion) | 1.4 |
| SRC-2 Example II, 150 degC, 89 % hydrolysed | 12.9 | 87.3/12.7 % | 87.7/11.5 % | 1.8 |
| SRC-2 Example I, 92 % hydrolysed | 9.7 | 88.5/11.5 % | 84.1/14.5 % | 1.2 |
| SRC-3 Example 4.3, 160 degC | 5 | 81.5 % MPG, 17.8 % DPG of the oxide | 72.4 % MPG | about 1.0 |
| SRC-5 laboratory, 358 to 388 K | 7.5 | k2/k1 1.75 to 2.53 | - | 1.75 to 2.53 |

The values agree within the data's spread (pH, temperature and incomplete conversion differ
between them; SRC-2 controls the pH and its examples fit r = 1.2 to 1.8, SRC-3 reports
selectivity at only 5 mol/mol and fits r = 1.0). Wikipedia's product composition (SRC-8)
itself fixes the water ratio at about 16 mol/mol; there r = 1.76 gives MPG/DPG 10.8, not its
13.3, which fits r of about 1.4, like SRC-2's Example III (corrected after the review of PR
#679: the first version compared it at an assumed 20 mol/mol). r = 1.76 lies
at the low end of SRC-5's laboratory ratios and matches the two sources nearest the design
point (SRC-1, SRC-4). TPG: the model gives 0.0054 t TPG per t MPG against SRC-4's relayed 0.01;
the TPG figure is the least certain.

**The split against the water ratio** (scripts/balance.py, r = 1.76, complete conversion, our
model):

| water, mol/mol | MPG, mol per mol PO | MPG / DPG / TPG+, wt% | kg PO per kg MPG | kg water to evaporate per kg MPG |
|---|---|---|---|---|
| 5 | 0.724 | 75.0 / 21.3 / 3.7 | 1.054 | 1.36 |
| 10 | 0.845 | 86.2 / 12.8 / 1.1 | 0.903 | 2.54 |
| 12 | 0.869 | 88.3 / 11.0 / 0.8 | 0.879 | 3.02 |
| **15 (design)** | **0.893** | **90.4 / 9.1 / 0.5** | **0.855** | **3.73** |
| 20 | 0.918 | 92.7 / 7.0 / 0.3 | 0.832 | 4.91 |
| 25 | 0.933 | 94.1 / 5.7 / 0.2 | 0.818 | 6.10 |

Going from 15 to 20 mol/mol gains 2.3 points of MPG but adds a third more water to evaporate;
the market for DPG decides in practice. 15 is SRC-4's value.

**Heats of reaction.** HYD1 -91.9 kJ/mol from the liquid formation enthalpies (SRC-9: PO
-123.27, water -285.825, PG -501.0 kJ/mol). HYD2 and HYD3 take the same value, ASSUMED (no liquid
formation enthalpy of DPG or TPG in SRC-9; its ideal-gas estimates give -89 kJ/mol (Joback) to
-103 kJ/mol (Yaws) for HYD2 in the gas). They carry 5 % of the extents.

**Not modelled:** isomerisation of propylene oxide to propionaldehyde and the methylethyl-
dioxolane and allyl alcohol that SRC-1 finds (470 ppmw of the oxide in its comparative
example); they leave with the bleed (D-005) and the evaporator's vent, and are recorded as an
emission exclusion (D-010).

## D-005 Water removal: evaporator, drying column, recycle and bleed (2026-12-03)

- **EV-201, four-effect evaporator**, forward feed, 700, 330, 150 and 40 kPa(a) (ASSUMED; SRC-6:
  three to five stages are common; SRC-1 [0028]: 10 to 1500 kPa, pressure and temperature
  falling). It evaporates 94.77 % of the water (35.3 t/h, 3.53 kg per kg of MPG) and leaves a
  concentrate of about 15 wt% water (ASSUMED, as ethylene-glycol-1); 0.2 % of the propylene
  glycol is carried into the condensate (ASSUMED). The effects boil at 438.8, 410.9, 385.9 and
  355.7 K (modified UNIFAC bubble points of the liquid after each effect, equal evaporation per
  effect ASSUMED); each is heated by the vapour of the one before, condensing at 438.1, 410.0 and
  384.5 K, so the temperature differences are 33, 27, 24 and 29 K. The last effect's vapour
  condenses on cooling water at 349 K (SRC-6).
- **Steam economy 3.2 kg of water per kg of steam (ASSUMED)**. In SRC-6 a single stage takes 1.2 to
  1.4 t of steam per t of water (1/1.25 = 0.8 per effect), four effects 4 x 0.8 = 3.2, at the low
  end of SRC-6's "three to six units of water" per unit of steam. The economy is a mass ratio,
  so the steam is 35.3 / 3.2 = 11.0 t/h, its heat the MP steam's condensing heat at 1500 kPa(a)
  (1946 kJ/kg, SRC-9): 5.96 MW. The reactor effluent comes in at 491 K, above the first effect's
  439 K: its 2.90 MW of sensible heat flashes there and works like steam in the first effect, so
  it is credited 1:1 against the steam heat (ASSUMED, the usual treatment of a hot feed). Steam
  3.06 MW. (Corrected after the review of PR #679: the first version took water's latent heat at
  the effects' mean temperature, 2189 kJ/kg, for the steam's, 3.80 MW.)
- **C-201, drying column** at 20 kPa(a) top (water condensing at 333 K on cooling water), reflux
  0.5 (ASSUMED), 99.7 % of the remaining water overhead with 0.3 % of the propylene glycol
  (ASSUMED); the bottoms (419 K) are dry glycols with 0.05 wt% water.
- **Recycle water.** The condensates (collected at their mean condensing temperature, 395 K,
  ASSUMED) and C-201's distillate join (392 K) and return to the reactor feed (S3, the tear).
- **Bleed: 0.5 % of the recycle water** (0.019 kg per kg of MPG, with 0.13 wt% MPG) to biological
  treatment, ASSUMED as in ethylene-glycol-1, to purge the light by-products that would build up
  (SRC-1 [0028] names such a bleed).

**Decision (2027-01-01, #3081).** Keep four effects. The temperature differences above
allow vapour reuse, and [US 11,325,877 B2](https://patents.google.com/patent/US11325877B2/en)
shows four effects in ethylene glycol service (Fig. 1, claim 4 allows two to six).
The search found no open glycol steam economy on the same basis. The patent and SRC-1
[0027–0028] describe the train without matching water removal to live steam input.
SRC-7 §7.3.4 gives no usable consumption range, and SRC-4 uses flashes. The analogous
`ethylene-glycol-1` D-008 also assumes 3.2. The glycol-specific economy remains OPEN.

For the sensitivity only, hold the first effect temperature, feed and downstream duties
fixed. With N effects, divide 35,295 kg/h by 0.8 N, multiply by 1,946.4 kJ/kg and divide
by 3,600 to get gross kW. Subtract 2,904.6 kW of flash heat once, add 9,350.5 kW for
E-101 and the four reboilers (D-008), then multiply by 0.0036 and divide by 10 t/h MPG.

| Effects | Economy (kg water/kg steam) | Plant steam (GJ/t MPG) |
|---|---:|---:|
| 4 (design) | 3.2 | 4.47 |
| 3 | 2.4 | 5.18 |
| 2 | 1.6 | 6.61 |

## D-006 Glycol purification (2026-12-03)

Three vacuum columns, component splits (`recovery:`) with ASSUMED shares and refluxes; duties
from scripts/balance.py (D-008, L-1).
- **C-301, MPG column**, top 10 kPa(a) (SRC-1 [0031]: 10 kPa; [0029]: 5 to 10 kPa, 70 to
  170 degC) at 395 K, bottom 14 kPa(a) at 442 K, reflux 1.0: 99.95 % of the MPG and 0.9 % of the
  DPG overhead, every water; MPG 99.85 wt%.
- **C-302, DPG column**, top 3 kPa(a) (403 K), bottom 5 kPa(a) (440 K), reflux 1.0: 99.9 % of
  the DPG, every MPG and 1 % of the TPG overhead; DPG about 99.5 wt%.
- **C-303, TPG column**, top 1 kPa(a) (402 K), bottom 3 kPa(a) (432 K), reflux 1.0: 95 % of the
  TPG lump overhead, 5 % with the heavier glycols to the residue (2.8 kg/h, 0.28 g per kg of
  MPG) to incineration.
- Every reboiler runs on MP steam at 1500 kPa(a) (471 K), 29 K or more above the hottest bottoms.
- SRC-4's model has three flashes and three columns at 0.1 bar; SRC-7 2.1.2.1.7 describes MPG
  and DPG as side streams of a column, a heat-integrated option not modelled.

## D-007 Temperatures and pressures (2026-12-03)

The feed mixes to 377 K (S1 at 298 K, S2 at 298 K, the recycle water at 392 K), is pumped to
3.3 MPa(a) and heated to 423.15 K in E-101 with MP steam. The reactor is adiabatic
(process/simulation.yaml `mode: adiabatic`); its outlet, 490.6 K, is the energy balance of the
hydration heat (3.76 MW) on thermo's temperature-dependent liquid heat capacities
(scripts/balance.py; 493.0 K on materials.yaml's constant ones, core's basis; core's
reactor-hazards screen gives an adiabatic rise of 69.5 K). It sits at the top of Wikipedia's
200 to 220 degC (SRC-8) and below SRC-1's 210 to 250 degC examples. The pressure, 3.0 MPa(a) at
the outlet, is above the outlet's bubble pressure (water alone 2.2 MPa at 491 K) and inside
SRC-1's 1000 to 7000 kPa.

## D-008 Heat and power (2026-12-03)

Every duty comes from `scripts/balance.py` (balance-output contract, library ADR 0027) on the
enthalpy basis of each component as a liquid at 298.15 K: thermo's liquid heat capacities and
heats of vaporization, modified UNIFAC bubble points (SRC-9), no heats of mixing (L-2). The
script closes the plant's energy balance (steam and reaction heat against cooling water and the
products' enthalpies) to 0.000 %.

| stream | duty, kW | basis |
|---|---|---|
| Q1 | 2461.5 | E-101: the feed from 377 to 423.15 K, MP steam |
| Q2 | 3058.8 | EV-201's steam: 35.3 t/h of water / economy 3.2 = 11.0 t/h of steam x 1946 kJ/kg (MP steam at 1500 kPa(a)), less the effluent's 2.90 MW flash credit (D-005) |
| Q3 | 8744.0 | EV-201's cooling water, from its energy balance (the last effect's condenser and the condensates' cooling) |
| Q4, Q5 | 2432.8, 1918.1 | C-201's reboiler and condenser, reflux 0.5 |
| Q6, Q7 | 4207.4, 4394.6 | C-301's reboiler and condenser, reflux 1.0 |
| Q8 | 642.1 | E-301: MPG from 395 to 313 K |
| Q9, Q10 | 237.1, 261.5 | C-302, reflux 1.0 |
| Q11 | 53.2 | E-302: DPG to 313 K |
| Q12, Q13 | 11.8, 13.1 | C-303, reflux 1.0 |
| Q14 | 2.9 | E-303: TPG to 313 K |
| P1 | 76.0 | pumps (V dP / 0.65): the reactor feed to 3.3 MPa(a), the condensate, refluxes, products, residue and bleed |
| P2 | 125.0 | vacuum systems: 25 kW each for EV-201's last effect, C-201, C-301, C-302 and C-303, ASSUMED (no source read) |

**Drive review (#3081).** Retain 201 kW. The equipment list gives the combined P1
load at P-101. From `scripts/balance.py`, P-101 itself takes 68.70 kW (48.34 t/h,
3,000 kPa rise, efficiency 0.65). The other P1 terms, in kW, are condensate S8
4.808, bleed S13 0.017, MPG S16 1.255, DPG S19 0.126, TPG S22 0.007, residue S21
0.0004 and refluxes for C-201, C-301, C-302 and C-303 respectively 0.086, 0.897,
0.090 and 0.005. Reflux is the returned fraction only. The unrounded sum is
75.992 kW. VAC301 collects all five P2 allowances once. There is no separate
C-301 drive to add. The vacuum loads remain ASSUMED pending air leakage and
noncondensable gas rates for sizing. At 10 t/h MPG the pumps account for 7.6 kWh/t
and vacuum for 12.5 kWh/t.

Per kg of MPG: **1.241 kWh of MP steam (4.47 GJ/t)**: feed heater 0.246, evaporator 0.306,
drying column 0.243, MPG column 0.421, DPG and TPG columns 0.025 kWh. **Water removal and feed
heating together are 64 % of the steam (0.795 kWh/kg)**; the MPG column is the single
largest user. 1.603 kWh/kg to cooling water, 0.0201 kWh/kg electricity.

The steam's sensitivity to the economy (SRC-6's range): at 3.0 the plant takes 4.61 GJ/t, at
6.0 (seven effects or vapour recompression) 3.47 GJ/t. The feed heater's steam is in effect
recovered in the first effect through the flash; heating the feed with the effluent instead
would move, not save, that heat in this model. Not modelled: heat losses, tracing, start-up,
the vacuum systems' motive steam if ejectors are used, the evaporator's boiling-point rise
beyond the bubble points, MVR or TVR. See D-012 for the benchmark.

## D-009 Hazards and operability (2026-12-03)

- **Propylene oxide.** Extremely flammable (boiling point 35 degC, flash point -37 degC,
  explosive limits 2.3 to 36 vol%), toxic and IARC group 2B (propylene-oxide-1 D-009): stored
  under nitrogen, closed handling. **Unreacted propylene oxide** is the plant's main process
  hazard downstream of the reactor: any oxide that leaves R-101 (too short a residence time,
  too low an inlet temperature) flashes in the first effect and goes with the vapour to the
  condensers and the recycle water, and from there to the vents. The design relies on complete
  conversion (D-004); the next stage needs an online propylene oxide analyser on R-101's outlet
  with a trip of the oxide feed, and the evaporator's and the vacuum systems' vents to a vent
  treatment, never to atmosphere.
- **Catalysed polymerisation of propylene oxide.** In the oxide's storage and feed system the
  oxide can polymerise exothermically when catalysed by alkalis, acids or metal halides such as
  iron or aluminium chlorides (rust and corrosion products included); in a closed tank or line the
  heat can run away to a pressure burst. Clean, dry, dedicated oxide equipment free of rust and of
  caustic or acid traces, no back-flow of the base-containing or hot recycle water into the
  oxide's line (a check valve and the mixing point at M101 only), and temperature monitoring of
  the oxide tank are the next stage's safeguards.
- **Loss of water: runaway and boiling in the reactor.** The water is the reactor's heat sink.
  With 15 mol/mol the adiabatic rise is 67 K (to 491 K, core's screen: MTSR 492.6 K); at
  10 mol/mol it is 95 K (to 518 K, where water alone boils at 3.6 MPa, above the reactor's
  3.0 MPa), at 5 mol/mol 157 K (to 580 K, 9.4 MPa) (scripts' heat capacities, our arithmetic).
  The water-to-oxide ratio is therefore a safety parameter: ratio control with a low-ratio and
  low-water-flow trip of the oxide feed, and relief of R-101 for a reduced-water case, at the
  next stage. The oxide reacts with water in the feed line already at 377 K; the feed heater and
  the reactor are one pressure system.
- **Hot water under pressure.** R-101 and its feed hold about 48 t/h of water at up to 491 K
  and 3.3 MPa(a): a leak flashes about a fifth of it to steam (sensible heat above 373 K over
  the latent heat, our estimate); scalding and steam release are the cases for the layout and the
  relief study. The first effect runs at 700 kPa(a) and 439 K.
- **Vacuum columns.** Air ingress into hot glycols at up to 442 K: propylene glycol's
  auto-ignition temperature is 420 degC (693 K) and its flash point 101 degC (SRC-10), so a
  hot leak above 374 K can burn but not self-ignite at these temperatures; the vacuum systems
  vent to treatment.
- **Glycols.** Propylene glycol is combustible (SRC-10), of low toxicity.
- `cheme process reactor-hazards` gives the adiabatic rise and the MTSR only; the MTT and TD24
  are open (no heats of vaporization at 3.2 MPa given, no calorimetry): L-4.

## D-010 Preliminary gate-to-gate LCI (2026-12-03)

`lca/lca.yaml` takes every exchange of the design case per kg of MPG (`cheme assess lca
--write`, `lca/dataset.yaml`).
- **Linked** (`lca/mappings.yaml`): feed:POF to propylene-oxide-1 (`product:POP`, kg for kg,
  the same 99.99 wt% product), feed:MPS as heat from steam (kWh), feed:DMW as deionised water.
  Electricity, cooling water and the bleed go through the shared lci/mappings.yaml.
- **Gap:** product:RES, the heavy-glycol residue to incineration (0.28 g per kg of MPG): no
  shared treatment entry for an organic residue (as ethanolamines-1's residue).
- **Emission exclusions:** fugitive, storage-breathing and vacuum-vent emissions; the light
  by-products of D-004.
- **No cut-off by mass**: no catalyst, no chemicals dosed (HPPO oxide needs no base, D-003).
- **The steam is a concept estimate**: its range and what it leaves out are in
  `dataset.system_boundary.excluded` and on the flow feed:MPS (D-012).

## D-011 Allocation between MPG, DPG and TPG (2026-12-03)

The three glycols come from one reactor, whose split is set by one variable (the water ratio,
D-004) for all three at once, and one separation train: no feed or utility can be assigned to
one product, so subdivision (hierarchy step 1, docs/system-model.md section 2) is not possible,
and no physical relationship of step 2 applies (they are not fuels and leave in like states).
Step 3, the WBCSD rule, chooses economic allocation only when the highest-to-lowest price ratio
per kg of the major co-products exceeds 5; MPG and DPG (TPG is below 1 % of the output mass and
does not enter) are glycols sold at prices of the same order, so the rule is expected to give
**mass allocation: MPG 90.49 %, DPG 9.02 %, TPG 0.49 %** of the burdens. No open, dated prices
were sourced, so the ratio is not shown: `lca/lca.yaml` `allocation.deviation` records that, as
ethylene-glycol-1 and ethanolamines-1 do. The DPG and TPG are co-products of this allocation;
none of the outputs is linked to a supply (ADR 0042), the residue and the bleed are wastes to
treatment. Open input: open prices of MPG, DPG and TPG.

## D-012 Benchmarks (2026-12-03)

`benchmarks/oxygenates.yaml`:
- `pg-specific-propylene-oxide`: 0.854 t per t of MPG, **inside** 0.831 to 0.874 t/t, our reading
  of SRC-2's Examples I to III (the MPG share of the hydrolysed oxide, 9.7 to 16.1 mol/mol, the
  unconverted oxide counted as recycled): 58.08/76.09 divided by the share. A laboratory batch,
  not a plant's consumption.
- `pg-specific-steam`: 1241 kWh/t (4.47 GJ/t), `no_open_reference`. No open plant figure was
  found. SRC-4's Aspen simulation gives 10 to 11 MMBtu of **natural gas** per ton (its two tables
  disagree, the ton is not defined, the fuel is not steam): 10.6 to 11.6 GJ per metric ton, or
  11.6 to 12.8 GJ/t if GREET's usual short ton, **2.4 to 2.9 times** this dataset's steam heat
  (2.2 to 2.7 times before the evaporator's latent-heat correction of D-005). The difference is visible in the dataset (system_boundary
  .excluded and the flow's note): our model credits the reaction heat in the first effect,
  counts no losses, and uses a four-effect economy of 3.2; SRC-4's model has three flashes and no
  stated economy.
- `pg-specific-electricity`: 20.1 kWh/t, `no_open_reference` (SRC-4's 0.01 MMBtu/ton is a
  simulation's, about 3 kWh/t, and not a measured value).

## D-013 DWSIM as primary simulator for the drying and glycol columns (2026-12-16)

DWSIM is the primary simulator (core ADR 0110, 0113): the part of
the flowsheet that DWSIM can represent now runs in it (`cheme process simulate`,
process/simulation.yaml, run record process/simulation-run.json, DWSIM 9.0.5). The earlier
statement of D-008 and L-2, that no benchmarked package covers the water-glycol liquids, still
holds in this sense: **NRTL is not benchmarked here** (core's NRTL benchmark is ethanol and water
only), so the run is a concept cross-check of the hand balance, not a validated model.

- **Package: NRTL** with DWSIM's own interaction parameters and an ideal vapour, recorded with
  `method_selection` facts (polar, no electrolyte, no pseudocomponents, parameters not checked,
  no second liquid, no association, 33 bar(a) at the reactor feed). The selection recommends the
  UNIFAC family, which the DWSIM route does not run; NRTL is the recorded substitution (as
  oxo-butanols-1 and n-butyraldehyde-1). The ideal vapour is acceptable at the 3 to 40 kPa(a) of
  the columns; the 3 MPa reactor is liquid only. PR was rejected: a cubic equation of state with
  kij = 0 does not describe water with glycols.
- **Simulated:** drying column C-201, MPG column C-301, DPG column C-302 (Fenske-Underwood-
  Gilliland shortcut columns with the key splits and refluxes of D-005 and D-006, converged) and
  the product coolers E-301, E-302. Feeds are the flowsheet's S9 (concentrate) values.
- **Excluded (kept on `cheme process propagate` and scripts/balance.py):** the hydration section
  M-101, P-101, E-101 and R-101 (DWSIM takes a conversion per reaction, not the flowsheet's
  `selectivity:`, and the NRTL enthalpy reference is not verified for reactors, ADR 0113: the
  adiabatic outlet of 490.6 K stays D-007's), the four-effect evaporator EV-201 (no multi-effect
  model; a component separator would leave the 3 MPa, 490 K effluent unflashed), the water
  collection M-201 and the bleed X-201 (so no tear: the recycle water S3 is not a loop inside the
  simulated part), and C-303 with E-303 (TPG lumps tripropylene glycol and the heavier glycols, so
  its cut is inside the lump and no property package represents it).
- **Surrogate for TPG (kept, with a limit on its use).** DWSIM has no tripropylene glycol (CAS
  24800-44-0). The lump TPG (tripropylene glycol and heavier glycols, D-004) stands in with
  tetraethylene glycol (194.2 against 192.3 kg/kmol, normal boiling point 601 K against 535 K).
  Dropping TPG from the simulated components was rejected: every glycol stream carries it
  (0.2 mol% in S11, 3.8 mol% in S15, 97.5 mol% in S18) and the flowsheet's compositions and
  properties are not changed to suit a model. Triethylene glycol (150.2 kg/kmol) was tried first
  and rejected: DWSIM's shortcut column sent about 90 % of it overhead with the MPG. **The
  surrogate's properties are not the lump's, so the simulated temperature of S18 (489 K against
  the assumed 444 K) and every value that depends on TPG's volatility (S18's bubble point,
  C-302's bottoms temperature) is an artefact of the surrogate and is not a result; do not read
  it.** The duties it touches stay usable: heating S18's 57 kg/h by 45 K is about 2 kW of
  C-302's 287 kW reboiler (calculated, 2.2 kJ/(kg K) assumed). Streams S14 to S17 (TPG at most
  0.04 mol%) are not affected by the surrogate in a way that changes a number reported here.
- **Differences against the hand balance (ADR 0113).** Specs are identical, so flows and
  compositions agree (`--fill` wrote no stream value: all were already given, assumed or
  calculated). The duties and temperatures differ. Unit "critical" means sized or costed from the
  value; the duties of the three columns' reboilers and condensers and of E-301 are judged
  critical (the exchangers and steam levels are sized from them), none is sized yet (no
  datasheet beyond the README, no duty in the equipment list). Isolation by run and by identity:
  the distillate flow and reflux ratio are the same in both models, so a condenser duty is
  (R+1) x D x latent heat and a gap there is a latent-heat gap alone.

  | unit | DWSIM | hand (script) | difference | class | basis |
  |---|---|---|---|---|---|
  | C-301 condenser Q7 | 4976 kW | 4395 kW | +13.2 % | property data | latent heat of the MPG distillate 68.1 against thermo's 60.1 kJ/mol at 396 K (identity, 131.6 kmol/h x 2) |
  | C-301 reboiler Q6 | 4767 kW | 4207 kW | +13.3 % | property data | same gap; the reboiler less the condenser is 209 against 187 kW (feed and bottoms enthalpy, heats of mixing in NRTL, none in the script), 22 kW |
  | C-201 reboiler Q4 / condenser Q5 | 2674 / 2047 kW | 2433 / 1918 kW | +9.9 / +6.7 % | property data | water-rich distillate: latent heat 45.4 against 42.5 kJ/mol; the rest is the sensible heat and mixing enthalpy of the feed |
  | C-302 reboiler Q9 / condenser Q10 | 287 / 311 kW | 237 / 262 kW | +21 / +19 % | property data | DPG latent heat 75.1 against 63.2 kJ/mol (thermo's value for DPG rests on estimates) |
  | E-301 Q8, E-302 Q11 | 792, 73 kW | 642, 53 kW | +23, +38 % | property data | liquid heat capacity and the condensing enthalpy of the distillate (same latent-heat gap) |

  Run isolating C-301: with UNIQUAC in place of NRTL (same DWSIM pure-component data) the duties
  are 4971 kW (condenser) and 4767 kW (reboiler), unchanged to 0.1 %, so the activity model and
  its excess enthalpy are not the cause; the gap is DWSIM's pure-component latent heat against
  thermo's. No **model-choice** difference exists in the duties: shortcut column against hand
  split carries no duty difference here (D and R are specified in both); the shortcut's own
  results (minimum reflux 0.59 for C-301 against the assumed 1.0, minimum stages 12.2, about 23
  stages; C-201 minimum reflux 0.049 against 0.5; C-302 0.022) have no hand counterpart and are
  new information, not differences. No **convention** difference. Which latent heat is right is
  **open**: thermo's 60.1 kJ/mol is consistent with its own vapour-pressure correlation (a mean
  slope of about 56 kJ/mol between 10 and 101 kPa), DWSIM's 68.1 is not checked against measured
  data here, and no second simulator or measurement is available. Per ADR 0113 the reboilers and
  condensers are to be sized against the more demanding result (DWSIM's, 13 to 21 % higher); the
  design basis names the difference and both values. The script's duties stay in the flowsheet
  (propagate and the LCA read them); at DWSIM's reboilers the steam is about 4.8 GJ/t against
  4.47 (+0.85 MW), so the LCA's steam figure is the lower bound until the latent heats are
  settled with measured data.
- **Temperatures: the assumed values were off.** The flowsheet's distillate and bottoms
  temperatures are ASSUMED values taken from the script's modified-UNIFAC bubble points; the
  simulation predicts others: S14 396.3 K against 394.8, S17 411.5 against 405.9, S11 420.5
  against 418.6 (1.5 to 6 K). The assumptions are therefore not confirmed by the simulation and
  are left in place only because `simulate` never overwrites an assumed value. For S14 (99.7 mol%
  MPG at 10 kPa) thermo's pure-MPG vapour pressure gives 397.6 K, so the script's value is 2.8 K
  low (its water term, 0.25 mol% with a large activity coefficient) and DWSIM's 1.3 K low; which
  of the two is nearer is not settled (property data, open, not critical: no equipment is sized
  from a column temperature except the condenser and reboiler utility levels, which have 29 K of
  margin, D-006).
- **Known weak spots:** NRTL parameters of water with DPG and TPG (not checked against measured
  VLE); the shortcut columns' mole fractions sum to 1 within 1e-3 only (warnings
  `process-composition-sum`); the product pressures (S16, S19: 10 and 3 kPa(a) simulated, 300
  assumed) because the product pumps are not drawn, their power is in P1; no ideal-gas
  formation data of DPG and TPG, so no equilibrium or reaction-heat check against DWSIM
  (`sim-formation-data`) is made.
- **Flowsheet change:** the vacuum-system power P2 ended at C-301's `pw` port, a second energy
  stream into a column reboiler that the translation refuses. It now ends at the block port
  PUR.pw (info `process-refine-pending`); the value (125 kW) is unchanged.
- Not a validated model: `validation.status` stays unreviewed. The next step is a rigorous
  evaporator model (three-effect flash train) and a user-defined or UNIFAC-based water-glycol
  check once core supports it.

## D-014 C-201, C-301 and C-302 rigorous in DWSIM (2026-12-19)

ADR 0118: `cheme process rigorous-spec` seeded the three columns from the shortcut run (D-005, D-006, D-013); each was tried with the others kept as shortcut columns, then all together. The ends are the reflux ratio and the shortcut run's bottoms flow; the key fractions of D-005 and D-006 are results, checked against the flowsheet's values. TPG is tetraethylene glycol in DWSIM (D-013). The flowsheet's hand-balance values are unchanged (`simulate` fills no calculated value); the simulation-deviation warnings list the differences (flows up to 1 %).

**C-201 (drying column, 20 / 25 kPa(a)):** seed 8 stages, feed stage 5, reflux 0.5, bottoms 139.357 kmol/h; converges and is kept. Water in the bottoms (S11) 1.6e-4 (limit 0.0023), MPG in the distillate (S10) 5.4e-4 (limit 0.0037). Condenser 2 039.4 kW, reboiler 2 670.8 kW (shortcut 2 047.3 / 2 673.7 kW, -0.4 % / -0.1 %).

**C-301 (MPG column, 10 / 14 kPa(a)):** seed 27 stages, feed stage 15, reflux 1.0, bottoms 7.75733 kmol/h: fails "mass balance for DiPropylene Glycol" (0.11 %); bottoms 7.7 and 7.82 reach the maximum iterations. Reflux raises it into convergence: 1.1 (29 stages), 1.2 (27, 31 and 35 stages), 1.5 (27 and 35 stages) all converge with both keys met by orders of magnitude. Final: **27 stages (the seed), feed stage 15, reflux ratio 1.2 (1.2 x the shortcut's, 2.0 x its minimum 0.59), bottoms 7.75733 kmol/h**. MPG in the bottoms (S15) 1.1e-5 (limit 0.0085), DPG in the distillate (S14) 4.8e-6 (limit 0.0005). Condenser 5 442.9 kW, reboiler 5 233.7 kW (shortcut 4 975.8 / 4 766.7 kW, +9.4 % / +9.8 %).

**C-302 (DPG column, 3 / 5 kPa(a)):** seed 7 stages, feed stage 6, reflux 1.0, bottoms 0.302299 kmol/h converges but misses D-006's DPG in the bottoms (S18): 0.02492 against 0.0247. The bottoms flow is the lever: **0.2995 kmol/h** gives 0.0158; 0.298 reaches the maximum iterations, and 8 stages, or 12 and 20 stages at reflux 1.5 and 2, do not converge. Final: **7 stages, feed stage 6, reflux ratio 1.0 (the shortcut's, 45 x its minimum 0.022), bottoms 0.2995 kmol/h** (seed 0.302299). TPG in the distillate (S17) 7.8e-7 (limit 0.0004). Condenser 308.6 kW, reboiler 297.3 kW (shortcut 311.0 / 287.2 kW, -0.8 % / +3.5 %); the bottoms leave at 492.8 K, above the 471 K of the MP steam (cheme.process-sim-utility-level, as with the shortcut's 489.4 K: the tetraethylene glycol surrogate boils 66 K above the lump it stands for, D-013).

The rigorous duties differ from the shortcut's by model choice (stage-by-stage balance against the Underwood minimum and Gilliland correlation) and by the 20 % higher reflux of C-301; sizing takes the more demanding value (ADR 0113): C-201 the shortcut's reboiler 2 673.7 kW and the rigorous condenser 2 039.4 kW (within 0.4 %), C-301 the rigorous 5 433 / 5 234 kW, C-302 the rigorous reboiler 297.3 kW and the shortcut's condenser 311.0 kW. The flowsheet's duties Q4 to Q10 (hand balance, D-008) stay as they are: they are 7 to 23 % below DWSIM's, as they were below the shortcut run's before this change. **VAC301 is added to `exclude`:** since the vacuum power moved onto its own step (D-008), `simulate` refused the flowsheet (VAC301 has no material stream, core#581); the step keeps the hand balance's 125 kW. **The Aspen Plus model now exists (D-015)**: with VAC301 in `exclude`, `aspen-input` writes the draft, and the three columns are RADFRAC there (C-201 and C-301 at this design, C-302 with 14 stages and reflux 1.5, because the lump TPG is tripropylene glycol in Aspen and DWSIM's tetraethylene glycol surrogate is far less volatile).

## D-015 Aspen Plus model of the drying and glycol columns, C-201, C-301 and C-302 as RADFRAC (2026-12-19)

**The Aspen Plus model (new).** `process/aspen/propylene-glycol-1.inp` and `.bkp` (user name removed), the mapping `process/simulation.aspen-plus.yaml`, the record `process/simulation-run.aspen-plus.json` and `.md` (ADR 0110). The model is the simulated part of D-013: C-201, C-301, C-302 and the product coolers E-301 and E-302, fed with S9 (DWSIM's `exclude` list is kept: the hydration section, EV-201, M-201, X-201, C-303 and E-303, and VAC301, whose 125 kW stay the hand balance's, D-014). `cheme process aspen-input` wrote the draft once VAC301 was in `exclude` (without it, the draft stops on the unit that has no material stream, core#581); the draft already holds the three columns as RADFRAC at D-014's stages, feed stages, refluxes and bottoms flows, and was edited by hand in three places: the compound aliases, the binary parameters and the design of C-302 (below). Property method NRTL as in DWSIM (D-013). Sources:
- **Compounds**, each checked with a one-component flash at 101.325 kPa against materials.yaml: PG `C3H8O2-2` 460.8 K (460.4 K; the plain formula `C3H8O2` finds 397.6 K, a different compound, and `C3H8O2-3` is 1,3-propanediol, 487.5 K), DPG `C6H14O3-D2` 505.5 K (506.1 K; the formula `C6H14O3` is not in the databank), TPG `C9H20O4` 541.0 K (535.1 K), PO `C3H6O-4` 307.6 K (307.3 K; unused in the simulated part), water 373.2 K. **TPG is tripropylene glycol in Aspen**, the lump's own compound, where DWSIM has tetraethylene glycol as a surrogate (D-013): the surrogate boils 66 K higher than the lump, so DWSIM's TPG is far less volatile than the lump it stands for.
- **Binary parameters.** The databank `VLE-IG` holds NRTL parameters for water / PG only (activity coefficients 1.00 to 1.05: almost ideal); DPG and TPG have none, so all other pairs are ideal in Aspen (gamma 1), while DWSIM's own NRTL set estimates them (D-013). The water / PG pair is **written into the input as the batch engine retrieves it** (`PROP-DATA NRTL-1`, read with `PROPERTY-REP PARAMS` on 2026-12-20: a = 0 in both directions, b(H2O,PG) = -300.624 K, b(PG,H2O) = 467.9 K, c = 0.3, valid 288.15 to 373.15 K; the first version of this model had the same pair refitted to Aspen's activity coefficients, a = 0.0023 and -0.0027, b = -299.27 and 466.26 K, c = 0.3027, and replacing the fit by the retrieved values changed nothing: the batch engine results are identical to the printed precision, the cross-check differs in no listed value), because the COM run does not retrieve the databank's parameters (it ran with zero parameters there: the same finding as for dimethyl-ether-1 and ethylene-glycol-1). This is an engineering choice (ASSUMED); no measured VLE data of DPG or TPG with water or PG were fitted.

**Columns (ADR 0118, 0119).** Total condensers, D-005 and D-006's pressures. The columns are in series with no recycle (the loop is open in the model, D-013); C-201 and C-301 keep D-014's pinned bottoms flow, C-302's is varied (SPEC/VARY) until S18 holds D-006's 0.0247 DPG. All keys are met, none relaxed. Everything converges with no error and no warning, in the batch engine and in the COM run.
- **C-201 (drying column): 8 stages, feed stage 5, reflux ratio 0.5, 20 / 25 kPa(a), bottoms 0.03871 kmol/s (139.357 kmol/h): DWSIM's design, kept.** Water in the glycols S11 9.5e-5 (limit 0.0023; DWSIM 1.6e-4), MPG in the water S10 8.3e-4 (limit 0.0037; DWSIM 5.4e-4). Top 333.2 K, bottom 420.5 K. **Condenser 1 920 kW, reboiler 2 445 kW** (DWSIM 2 039 and 2 671 kW, -5.8 % and -8.5 %; hand balance 1 918 and 2 433 kW, +0.1 % and +0.5 %).
- **C-301 (MPG column): 27 stages, feed stage 15, reflux ratio 1.2, 10 / 14 kPa(a), bottoms 0.002155 kmol/s (7.757 kmol/h): DWSIM's design, kept.** MPG in the bottoms S15 5.7e-4 (limit 0.0085; DWSIM 1.1e-5), DPG in the MPG S14 3.1e-8 (limit 0.0005; DWSIM 4.8e-6). Top 397.0 K, bottom 442.4 K. **Condenser 4 701 kW, reboiler 4 522 kW** (DWSIM 5 443 and 5 234 kW, -13.6 % and -13.6 %; hand balance 4 395 and 4 207 kW, +7.0 % and +7.5 %).
- **C-302 (DPG column): 14 stages, feed stage 10, reflux ratio 1.5, 3 / 5 kPa(a), bottoms varied (settles at 8.38e-5 kmol/s, 0.3016 kmol/h; DWSIM 0.2995).** DWSIM's design (7 stages, feed stage 6, reflux ratio 1.0) does not hold in Aspen: with the bottoms pinned at 0.2995 kmol/h S18 holds 0.307 DPG instead of 0.0247, and the DPG product S17 holds 1.2 mol% TPG (limit 0.0004), because tripropylene glycol boils 35 K above DPG where DWSIM's surrogate boils 96 K above. Trials (stages / feed stage / reflux ratio, bottoms varied to 0.0247 DPG in S18; TPG in the DPG S17, limit 4e-4): 10 / 8 / 1.5 does not reach the DPG key (0.047; TPG 7.3e-3), 12 / 9 / 1.5 gives 8.7e-4, 12 / 9 / 2.0 gives 3.5e-4 (inside, little margin), **14 / 10 / 1.5 gives 6.4e-5 and is taken**, 16 / 11 / 1.5 gives 7.6e-6, 20 / 14 / 2.0 gives 6e-8. Top 404.4 K, bottom 445.1 K (the flowsheet assumes 444 K for S18; DWSIM's 492.8 K is the surrogate's, D-014; the MP steam of 471 K is enough). **Condenser 326 kW, reboiler 300 kW** (DWSIM 309 and 297 kW, +5.5 % and +0.8 %; hand balance 262 and 237 kW, +24 % and +26 %).
- **E-301 638 kW, E-302 56 kW** (DWSIM 792 and 73 kW, -19 % and -23 %; hand balance 642 and 53 kW).

**Cross-check against the plant (`crosscheck aspen-plus`, converged, 48 values).** Flows of S10 to S19 within 0.9 % of the flowsheet's (S10 -0.9 %, S18 +0.8 %, the rest within 0.4 %). Fractions: the largest absolute differences are 0.0085 (DPG in S17, S19) and 0.0079 (DPG in S15); the seven values beyond the listing threshold are the key impurities of D-005 and D-006, which the flowsheet sets at their limits (a component split) and the rigorous columns beat (water in S14, S16 and MPG in S15, S17, S19, -93 to -96 % of the flowsheet's limit; DPG in S15 and S17 follows from the rigorous cut). Duties and temperatures are authored in the case (hand balance), so they are not compared; the table above lists them from the run. No value of the plant was changed.

**DWSIM against Aspen (differences classified, ADR 0113).**
- C-201 and C-301 duties (-6 to -9 % and -14 %): **property data**. The distillate flows and reflux ratios are the same, so a condenser duty is a latent-heat gap alone: C-301's MPG latent heat is 58.5 kJ/mol in Aspen (condenser 4 701 kW over 0.0804 kmol/s) against DWSIM's 68.1 and thermo's 60.1 (D-013); Aspen sits 7 % above the hand balance, DWSIM 13 %.
- C-302: **model choice** (14 stages at reflux 1.5 against 7 at 1.0: a different design, see above) and **property data** (tripropylene glycol in Aspen, tetraethylene glycol surrogate in DWSIM, D-013): the duties are within 6 % only because the higher reflux offsets the surrogate's larger relative volatility; the bottoms temperature differs by 48 K for the same reason.
- The key fractions differ by orders of magnitude between the simulators (C-301 MPG 1.1e-5 against 5.7e-4; C-302 TPG 7.8e-7 against 6.4e-5): **property data** (DWSIM's estimated DPG and TPG parameters against ideal pairs in Aspen) and, for C-302, the design above. All of them are inside the limits.

Sizing takes the more demanding value (ADR 0113): C-201 DWSIM's reboiler 2 671 kW and condenser 2 039 kW, C-301 DWSIM's 5 234 and 5 443 kW, C-302 Aspen's reboiler 300 kW and condenser 326 kW (14 stages instead of 7), E-301 DWSIM's 792 kW and E-302 DWSIM's 73 kW. The flowsheet's duties Q4 to Q11 (hand balance, D-008) stay as they are.

## Method and dependency table

| value | from | changes when |
|---|---|---|
| S1, S2 and every flow and composition but the feeds' | propagate: two specs, R101's selectivity, the separators, the splitter, tear S3 | reactions.yaml, R101's selectivity, the splits, the targets |
| R101's selectivities | scripts/balance.py's model (printed as a cross-check) at the water ratio and r = 1.76 | the water ratio (update them together, D-004) |
| Q1 to Q14, P1, P2, the temperatures of S3 to S5, S7 to S15, S17, S18, S20, S21 | scripts/balance.py | any stream (rerun the script after propagate, write its values, then propagate again) |
| simulation-run.json | cheme process simulate --fill (C-201, C-301, C-302, E-301, E-302 on NRTL) | process/simulation.yaml, the flowsheet's S9 values |
| LCA outputs | cheme assess lca --write | the flowsheet or lca.yaml |

## Core features used (core 1.13.0)

- `specs:` with two design specifications: a feed for an annual product and a feed for a molar
  component ratio in a stream (ADR 0070)
- `selectivity:` on a conversion step with three series reactions (complete conversion)
- `recovery:` component separators on five steps, a `SplittingMaterial` bleed
- `tears:` on the water recycle (ADR 0060)
- `cheme process reactor-hazards` for the adiabatic rise and the MTSR

## Core limits hit (each a candidate core issue)

- **L-1** No continuous column or evaporator model: EV-201, C-201 and C-301 to C-303 are
  component splits, their duties from the script; core#400 asks for the condenser and reboiler
  duties of such splits and of evaporators (commented with this case: a multi-effect evaporator
  on a steam economy).
- **L-2** No benchmarked property package covers water and the glycols: the bubble points, latent and
  sensible heats stay in the script on modified UNIFAC; D-013 runs the columns in DWSIM on an
  unbenchmarked NRTL as a cross-check only.
- **L-3** The adiabatic outlet temperature of the conversion step R101 and of the mixers M101
  and M201 are not derived by propagate (core#399, open; commented with this case).
- **L-4** reactor-hazards gives no MTT without heats of vaporization at the reactor's pressure
  and no TD24 without calorimetry; an open input more than a core limit.
- **L-5** A design specification cannot vary a separator's share, so the evaporator's 15 wt%
  water in the concentrate is set by a fixed share (94.77 % of the water) rather than as a
  target (core#401, open; commented).

## Open inputs

- Rate constants of the uncatalysed hydration at 420 to 500 K, to size the residence time and
  check the relative rate (D-004); the fate and amount of the light by-products.
- Open prices of MPG, DPG and TPG for the allocation test (D-011).
- An open plant figure for steam and electricity per t of propylene glycol (D-012); the
  evaporator's effects, pressures and economy against a plant's (D-005).
- The water ratio as an optimisation between MPG selectivity and evaporation (D-004).
- Product specifications of MPG (industrial and pharmacopoeia), DPG and TPG (D-002).
- The safeguards of D-009: the oxide analyser and trip, the water-ratio trip, the reactor's
  relief for a reduced-water case.
