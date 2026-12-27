# Furfuryl alcohol by hydrogenation of furfural (#1603)

P3 discovery brief for review under #306 and #174. No process ID is chosen: this page is no process folder,
flowsheet or inventory. Calculation maturity and review are not assessed.

**Proposed decision (provisional).** Study vapour-phase hydrogenation over a copper catalyst first, with
furfuryl alcohol as the only main product. Keep the continuous liquid-phase slurry process as the case to
compare it with: it is the only route for which plant-type consumption figures were found (S1).
Tetrahydrofurfuryl alcohol and dihydropyran are separate, later variants.

FA = furfuryl alcohol, THFA = tetrahydrofurfuryl alcohol, DHP = 3,4-dihydro-2H-pyran, 2-MF = 2-methylfuran.
Nm³ is at 0 °C and 101.325 kPa. S-numbers refer to [Sources](#sources).

## Coverage and overlap

Checked on 2026-12-27 in `coverage.yaml`, `chemicals/chemicals.yaml`, the process folders and the public pages
of the issues named here (all open).

| Item | What it covers | Consequence |
|---|---|---|
| `coverage.yaml`, chemicals registry | No entry for furfural, FA, THFA, 2-MF or DHP | A new product and a new feed; entries wait for an accepted brief |
| #1014 Furfural | The feed; grade and plant boundary not yet chosen | Upstream, outside. Its product specification must be agreed with this brief |
| #1013 Furan manufacture | Furan itself | A different product; no overlap in the hydrogenation step |
| [`hydrogen-1`](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrogen-1) | 99.9 mol% H2, rest N2, at 2850 kPa(a) (all ASSUMED there) | Candidate supply. Let down for the vapour phase, compressed further for the slurry process |
| #1010 Foundry Technology, #1182 Cements, #1143 Phenolic resins | Users of FA or neighbouring resins | Downstream, outside |
| `thf-1`, `methylmagnesium-bromide-1` | Tetrahydrofuran from butanediol; a user of 2-methyltetrahydrofuran | Not the same products. The second is a possible outlet for hydrogenated 2-MF |
| `aniline-1` | Vapour-phase hydrogenation with a large hydrogen recycle | Reusable pattern for loop, recycle compressor and purge; no data carried over |

Searching the issues for furfuryl alcohol, THFA, DHP and methylfuran found no second issue for these products.

## Route comparison

| | Vapour phase, copper | Liquid phase, copper chromite or copper |
|---|---|---|
| Reactor | Fixed bed in cooled tubes | Continuous slurry in two reactors in series (S1); batch autoclave (S5); fixed bed with liquid feed (S6) |
| Temperature | 120-155 °C preferred (S2); 170 °C (S3) | 180-220 °C (S1); 180 °C (S5); 50-140 °C, raised as the catalyst ages (S6) |
| Pressure | Near atmospheric (S2); 3 bar (S3) | 6.5-8.0 MPa (S1); under 30 atm (S5); 60-65 atm (S6) |
| Hydrogen fed per mol furfural | "Large excess" (S2); 5 (S3) | Not given as a clear molar ratio |
| Conversion and selectivity | See below | > 99.9 % and 99.6 % (S5, Example 4); 98.3 % and 98.8 % (S5, Example 7) |
| Catalyst handling | Regenerated in place | 5.5 kg catalyst consumed per t FA (S1); settled out, then distillation |
| Main weakness | Large gas circulation, heat removal, ageing | High pressure, runaway risk (S1), spent chromium catalyst |

**Which route is used where.** The issue describes the vapour phase as the route of all large plants and the
liquid phase as that of small producers. Open sources do not fully support this. IARC (S7, p. 84) calls the
vapour phase the most widely used route *except in China*, and puts 80-85 % of world capacity in China. A
Chinese patent filed in 2007 (S1) says most production used the continuous medium-pressure slurry process, without naming a region.
By tonnage the slurry process may therefore be the larger one. The vapour phase is still proposed first because
the issue asks for it and it is the main route outside China. **The reviewer should confirm this choice**; a
plant meant to represent world production would start from the slurry process.

### Vapour-phase data

All at 170 °C, 3 bar, 5 mol H2 per mol furfural and 0.5 h⁻¹ liquid hourly space velocity, in a 40 ml bed (S3, Table 5):

| Catalyst | Conversion | Selectivity to FA | Yield |
|---|---|---|---|
| 50 wt% Cu on pyrogenic silica (E7) | 99.6 % | 96.9 % | 96.5 % |
| Commercial copper chromite (K2) | 99.3 % | 93.8 % | 93.2 % |
| Commercial copper chromite (K1) | 98.6 % | 79.2 % | 78.1 % |

- **2-MF.** Unpromoted copper gave more than 6 % 2-MF in the product at about 173 °C; copper with 20 % sodium
  silicate gave none at 177 °C (S2). Over a copper chromite catalyst at 175 °C with 2 mol H2 per mol furfural the
  product was about 50 % 2-MF and 36 % FA (S8, Example 4). Catalyst choice matters as much as temperature.
- **Hydrogen excess.** It keeps furfural in the vapour; liquid furfural on the catalyst polymerises and colours
  the product (S2). The dew point of the feed therefore sets the minimum circulation at a given temperature.
- **Ageing.** Until furfural in the product passed 0.5 %, a supported catalyst made 21 kg FA per kg catalyst and
  the older unsupported one 6 kg (S4, Table I, small tube). S3 ran 50 h without loss. Neither is a plant cycle.
- **Regeneration.** Strip with nitrogen and steam, burn off with about 1.5 vol% oxygen in nitrogen, then reduce the
  copper again (S4). Time, gas use and number of cycles are unknown.

S9 quotes 42 mol H2 per mol furfural, but gives the same figure for both phases without a source. It is not used
as a design value.

## Proposed boundary

**In:** liquid furfural at the plant gate; make-up hydrogen; catalyst; nitrogen, steam and air for regeneration;
heating, cooling and power.

**Inside:** furfural vaporisation into circulating hydrogen, superheating, cooled tubular reactor, condensation,
gas-liquid separation, recycle compressor and purge, vacuum distillation, catalyst regeneration.

**Out:** FA; a light fraction with 2-MF and water; hydrogen purge; heavy oligomers; regeneration off-gas; spent
catalyst; losses to air and water.

**Outside:** furfural and hydrogen production, resin manufacture, packing and transport.

| Basis | Proposal | Status |
|---|---|---|
| Reporting unit | 1 t FA product at the plant gate, with its assay stated | ASSUMED |
| Capacity | 40 000 t/a, the size IARC reports for the single Belgian plant (S7) | ASSUMED; that plant's route was not confirmed |
| Operation and place | Continuous; European Union | ASSUMED; hours per year unknown |
| Furfural | Liquid; ≥ 98.5 wt%, water ≤ 0.1 wt%, acidity ≤ 0.01 mol/l | Feed of S1 (slurry process), ASSUMED for the vapour phase; sulfur limit unknown |
| Hydrogen | `hydrogen-1` quality | ASSUMED; limits for CO and sulfur unknown |
| Standard FA | ≥ 98.0 % FA, ≤ 0.7 % furfural, ≤ 0.3 wt% water, cloud point ≤ 10 °C | One supplier's specification (S10) |
| High-purity FA | None proposed | No open sales specification found; distilled cuts of 99.4-99.6 % are reported (S6) |

Acid and sulfur in poor furfural poison copper catalysts early (S3), so the feed specification is a design input.

**By-products.**

- **2-MF** leaves as a crude light fraction with no credit until its amount and purity are known. Refining it, or
  hydrogenating it over nickel to 2-methyltetrahydrofuran (S8), is outside.
- **Heavy oligomers** leave as a residue to a treatment or fuel interface still to be chosen. Heating value and
  composition are unknown.
- **Hydrogen purge** goes to fuel or flare as an ASSUMED outlet. Its flow is a result, not an input (see below).

## Reactions and hydrogen

| Step | Equation | Theoretical H2 |
|---|---|---|
| Aldehyde hydrogenation | C5H4O2 + H2 → C5H6O2 (FA) | 20.6 kg or 228 Nm³ per t FA |
| Ring hydrogenation | C5H6O2 + 2 H2 → C5H10O2 (THFA) | 39.5 kg or 439 Nm³ per t THFA |
| Both steps, from furfural | C5H4O2 + 3 H2 → C5H10O2 | 59.2 kg or 658 Nm³ per t THFA |
| Side reaction to 2-MF | C5H6O2 + H2 → C5H6O + H2O | 24.6 kg per t 2-MF, beyond the first step |

Own calculation from atomic weights, for pure products and full yield. Pure furfural demand is 979 kg per t FA;
FA demand is 961 kg per t THFA. Water formed is 219 kg per t 2-MF.

**Heat of reaction.** NIST formation enthalpies at 25 °C (S11) give about -61 kJ/mol for the first step in the gas
phase and -76 kJ/mol with liquid furfural and FA, or about 0.62 and 0.78 GJ per t FA. S1 states 55 kJ/mol
(13.16 kcal/mol) without the state. Ring hydrogenation comes to about -157 kJ/mol FA in the gas phase, from one
old value for THFA with an uncertainty of 6 kJ/mol, so it needs far more cooling per mole.

**Why the tubes are cooled.** With 5 mol H2 per mol furfural and ASSUMED heat capacities of 29 J/(mol K) for
hydrogen and 150 J/(mol K) for furfural, full conversion without cooling would heat the gas by about 200 K.

### Fresh hydrogen is not recycle hydrogen

- **Circulation.** At S3's 5 mol/mol and 96.5 % yield, about 1 180 Nm³ H2 enter the reactor per t FA. At least
  228 Nm³ of this reacts; most of the rest should return.
- **Fresh hydrogen.** This is reaction (including by-products), dissolved gas, leaks and purge. No open figure
  was found for the vapour phase.
- **Purge.** Purge flow = make-up flow × inert fraction in make-up ÷ inert fraction allowed in the loop. With
  10 mol% inerts allowed in the loop (ASSUMED) and no inerts leaving in the liquid, 99.9 mol% hydrogen loses about
  1 % of the make-up hydrogen in the purge; 99 mol% hydrogen loses about 9 %.

### The only consumption figures found

Continuous slurry process, S1, Table 2, per t FA. The product basis is 98.2-98.3 wt% FA (Table 1).

| Item | Existing process | With the patent's internal feed tube |
|---|---|---|
| Furfural | 1.026 t | 1.021 t |
| Hydrogen (≥ 99 vol%) | 276 Nm³ | 273 Nm³ |
| Catalyst and co-catalyst | 5.5 and 0.5 kg | 4.1 and 0.5 kg |
| Electricity | 165 kWh | 150 kWh |
| Steam (pressure not stated) | 1 200 kg | 880 kg |

Own check: at 98.5 wt% furfural (the minimum allowed) the furfural figures mean a molar yield of 95-96 %; purer feed
would mean a lower yield. The hydrogen used, counted as pure, is about 22-23 % above the 224 Nm³ needed for the FA in the product; the source
does not split the excess between side reactions, dissolved gas, purge and leaks. These are a patent applicant's
figures for reactors of 132 mm bore and 4.5 m length, not audited plant data, and **must not be used for the
vapour phase**: compression, vaporisation and circulation differ.

## Separation and properties

1. Cool the reactor gas and separate liquid from hydrogen. 2-MF is volatile, so its loss with the purge must be
   checked.
2. Distil under vacuum: light ends first, then FA, with oligomers left at the bottom. For a liquid-phase product at
   20 mmHg, S6 (Example 1) reports 0.6 % light cut (30-75 °C), 98 % FA cut (76-78 °C, 99.4 % pure), 1.3 % bottoms and
   0.1 % loss. That is about 97 % of the furfural fed, if the furfural is taken as pure.
3. S6 adds an amine before distillation to bind furfural and acids. Whether a vapour-phase product needs this is open.

Whether furfural (boils at 162 °C) and FA (171 °C, both S3) can be split economically decides how far the reactor must
convert. The 0.7 % furfural limit may be met by conversion alone, as in S2 and S4.

**Property model.** Start with NRTL for the liquid and an ideal or cubic vapour, with hydrogen as a Henry
component. FA and water form an azeotrope at 80 wt% water and 98.5 °C at atmospheric pressure (S7, p. 83).
Measured binary data for FA with water, furfural and 2-MF, hydrogen solubility and reaction kinetics are still to
be collected. Oligomers need a lumped component.

**Hazards.** FA is possibly carcinogenic to humans (IARC Group 2B, S7), has a flash point of 65 °C, and is classed
for transport as toxic, 6.1 (S10). It can polymerise violently with strong acids (S12), so hold-up at temperature and
acid carry-over need review. Also to cover: hydrogen, reactor runaway, burn-off control and chromium(VI) in spent
chromite. Materials of construction are unknown.

## Variants kept separate

| Variant | Evidence | Boundary consequence |
|---|---|---|
| THFA from FA, nickel | Vapour phase, slightly above atmospheric: condensate purity about 99 % THFA at 81-84 °C; THFA yield about 95 % at 90-101 °C and a higher hydrogen flow. No FA left in either product; more cleavage products above 105 °C (S13, Example 1) | Second reactor, nickel catalyst and hydrogen loop. Feed is purified FA. Own functional unit: 1 t THFA |
| THFA from furfural in one step | Vapour phase: about 95 % THFA content in the liquid product, yield not stated (S13, Example 3); 69.5 % yield in the liquid phase (S14) | S15 calls direct use of nickel poor, because furfural poisons it, and reports two steps as commercial practice in 1946 |
| DHP from THFA, alumina | C5H10O2 → C5H8O + H2O. About 90 % at 315 °C (S16); 77 % at 250 °C in a fluidised bed (S17); 82 % crude and 74 % after distillation at about 330 °C with steam as carrier (S18) | Consumes no hydrogen; own reactor, decanter and column. At least 1.21 t THFA per t DHP, and 0.21 t water formed |

The S13 flows mean roughly 100 mol H2 per mol FA in circulation, against 2 mol consumed (own calculation, gas
volume state not given). It is a laboratory figure, but it shows why recycle must never be booked as consumption.
One supplier sells THFA at ≥ 99.0 %, with ≤ 0.08 % FA and ≤ 0.10 wt% water (S19).

If THFA is added later, make it a second process fed with FA rather than a co-product of this one: the two products
share no reactor and FA is sold on its own.

## Open points and next step

| Unknown | Needed for |
|---|---|
| Vapour-phase fresh hydrogen, furfural, steam and power per t FA | Benchmark of a balanced PFD |
| Plant hydrogen ratio, tube size, cycle length, catalyst life | Reactor, recycle compressor, campaign average |
| By-product split over a cycle, purge composition, residue analysis | Carbon balance, credits, wastes |
| Kinetics and vapour-liquid data | Reactor and column design |
| Furfural grade from #1014, high-purity FA specification | Feed and product states |

**Next bounded deliverable:** a block flow diagram with separate make-up, recycle and purge streams for the vapour
phase, after the reviewer has settled the route, capacity and furfural grade. A balanced PFD should wait for kinetics and
at least one vapour-phase consumption benchmark. No inventory or 3D work follows from this brief.

## Sources

Read on 2026-12-27. Facts and single values are used in our own words and tables. A patent's text can be read
freely, but that gives no right to use what it claims. Patent examples are applicants' own results.

| No. | Source | Read | Location used |
|---|---|---|---|
| S1 | [CN 101353335 A](https://patents.google.com/patent/CN101353335A/en), medium-pressure continuous liquid-phase hydrogenation (filed 2007) | Description in machine translation; Tables 1 and 2 from the Chinese images | Background; comparative example; Example 1; Tables 1-2 |
| S2 | [US 2,754,304](https://patents.google.com/patent/US2754304A/en), Quaker Oats, 1956 | Full text; some table cells lost in the scan | Example II; Tables I and IV; discussion of Fig. 1 |
| S3 | [US 5,591,873](https://patents.google.com/patent/US5591873A/en), copper on pyrogenic silica | Background, tests and tables | Background; test conditions; Tables 5 and 7 |
| S4 | [US 4,185,022](https://patents.google.com/patent/US4185022A/en), Quaker Oats | Full description | Examples 2-3; Table I |
| S5 | [US 4,302,397](https://patents.google.com/patent/US4302397A/en), low-pressure copper chromite | Description and Examples 1-7 | Examples 4 and 7 |
| S6 | [US 4,261,905](https://patents.google.com/patent/US4261905A/en), layered fixed bed | Full description | Detailed description; Examples 1-2 |
| S7 | [IARC Monographs, volume 119](https://www.inchem.org/documents/iarc/iarcmono/v119iarc.pdf) (2019), Furfuryl alcohol | Sections 1.1, 1.2 and 6.3; all rights with IARC, facts only | pp. 83-84; Section 6.3 |
| S8 | [US 6,852,868 B2](https://patents.google.com/patent/US6852868B2/en), 2-MF and 2-methyltetrahydrofuran | Examples 1-7 | Examples 1 and 4 |
| S9 | [CN 106083775 A](https://patents.google.com/patent/CN106083775A/en), platinum catalyst | Background only, machine translation | Background |
| S10 | [International Furan Chemicals, FA data sheet](https://furan.com/assets/uploads/2025/03/DSH-010-Furfuryl-Alcohol-v-005.pdf), version 005, 2025 | Full; copyright of the supplier, values only | Delivery specifications; physical data; other information |
| S11 | NIST Chemistry WebBook: [furfural](https://webbook.nist.gov/cgi/cbook.cgi?ID=C98011), [FA](https://webbook.nist.gov/cgi/cbook.cgi?ID=C98000), [THFA](https://webbook.nist.gov/cgi/cbook.cgi?ID=C97994) | Enthalpy tables; several differing values exist for furfural | Gas: -151.04, -212.0 and -369 kJ/mol; liquid: -200.2 (furfural) and -276.4 (FA) |
| S12 | [NOAA CAMEO Chemicals, furfuryl alcohol](https://cameochemicals.noaa.gov/chemical/3523) | Reactivity section | Reactivity profile |
| S13 | [US 2,838,523](https://patents.google.com/patent/US2838523A/en), Quaker Oats, THFA | Description and examples | Examples 1 and 3 |
| S14 | [US 1,794,453](https://patents.google.com/patent/US1794453A/en), DuPont, 1931 | Full text | Example |
| S15 | [US 2,487,054](https://patents.google.com/patent/US2487054A/en), DuPont, filed 1946 | Introduction | Prior-art discussion |
| S16 | [US 3,518,281](https://patents.google.com/patent/US3518281A/en), eta-alumina | Description and examples | Example 1 |
| S17 | [EP 0691337 A1](https://patents.google.com/patent/EP0691337A1/en), fluidised bed | Full description | Example 1 |
| S18 | [US 2011/0087035 A1](https://patents.google.com/patent/US20110087035A1/en), steam carrier | Description of the process and example | Example; process description |
| S19 | [International Furan Chemicals, THFA data sheet](https://furan.com/assets/uploads/2025/03/DSH-008-Tetrahydrofurfuryl-Alcohol-v-007.pdf), version 007, 2025 | Full; copyright of the supplier, values only | Delivery specifications |

**Not read:** the encyclopedia chapter named in #1603
([Furfural and Derivatives](https://doi.org/10.1002/14356007.a12_119.pub2)); it is a pointer only and no value
here comes from it. Two further leads could not be opened: a process design and control study of FA
([S1876107015000036](https://www.sciencedirect.com/science/article/abs/pii/S1876107015000036)) and a thesis on
furfural derivatives at the Sezela mill
([Stellenbosch University](https://scholar.sun.ac.za/items/942a4bd3-ed57-4e2e-9d9b-7e7c0295feb8)). Both may hold
the missing vapour-phase balance.
