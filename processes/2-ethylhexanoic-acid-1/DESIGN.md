# 2-Ethylhexanoic acid: design brief

Brief for [#1580](https://github.com/ChemE-as-Code/process-library/issues/1580), written 2026-12-27.
It selects a route, a boundary and a basis. It holds no flowsheet, simulation or dataset, and a
person has not accepted it yet. Values marked ASSUMED are estimates. Calculated values come from
`scripts/stoichiometry.py` unless another origin is given.

**Result.** The reference route condenses purchased n-butanal to 2-ethylhexenal, hydrogenates only
the C=C bond over palladium and oxidises the 2-ethylhexanal with oxygen in the presence of a
potassium salt. The theoretical minimum is 1.000 kg of n-butanal, 0.014 kg of hydrogen and 0.111 kg
of oxygen per kg of acid. Two points decide the design: how much 2-ethylhexenal slips through the
hydrogenation, and how the oxidiser is kept outside the flammable range while its heat is removed
at 30 to 60 °C.

## Sources

Facts are restated in our own words. All were read on 2026-12-27. Citing a patent implies no
freedom to operate.

| id | source | read | used for |
|---|---|---|---|
| S1 | [US 5,504,229 A](https://patents.google.com/patent/US5504229A/en), 1996 | in full | oxidation with a recycled potassium salt |
| S2 | [US 5,756,856 A](https://patents.google.com/patent/US5756856A/en), 1998 | in full | selective hydrogenation over Pd/alumina |
| S3 | [EP 4 200 273 B1](https://patents.google.com/patent/EP4200273B1/en), BASF, priority 2020 | background, step descriptions, Examples 1 to 3 | plant-scale oxidation, oxygen stripping, distillation, purity |
| S4 | [CN 109438216 A](https://patents.google.com/patent/CN109438216A/en), Wanhua, 2019 | description and Comparative Example 1, machine translation | effect of residual 2-ethylhexenal |
| S5 | Wang et al. (2022), Front. Chem. 10, 855843, [doi 10.3389/fchem.2022.855843](https://doi.org/10.3389/fchem.2022.855843), CC BY | sections 1 to 3.4, Tables 1 to 4 | oxidation without additive, by-products, mechanism |
| S6 | [CS 239237 B1](https://patents.google.com/patent/CS239237B1/en), filed 1984 | in full, machine translation from Czech | the same two steps with air; alternative routes |
| S7 | [US 4,018,831 A](https://patents.google.com/patent/US4018831A/en), 1977 | in full | nickel hydrogenation |
| S8 | [US 3,957,838 A](https://patents.google.com/patent/US3957838A/en), 1976 | description, Examples 1 and 4 | alkali fusion of 2-ethylhexanol |
| S9 | [Regulation (EU) 2022/692](https://eur-lex.europa.eu/eli/reg_del/2022/692/oj) and the [consolidated CLP Regulation of 2025-09-01](https://eur-lex.europa.eu/eli/reg/2008/1272/2025-09-01), both read from the EU Publications Office server | entry 607-230-00-6, notes X and 12 | classification |
| S10 | [PubChem CID 31241](https://pubchem.ncbi.nlm.nih.gov/compound/31241) (2-ethylhexanal), quoting the ILO-WHO safety card and HSDB | fire data | flammability |
| S11 | [2-ethylhexanol-1](../2-ethylhexanol-1/DESIGN.md) and [n-butyraldehyde-1](../n-butyraldehyde-1/DESIGN.md) of this library | route, aldol and product decisions | overlap, feed, aldol step |
| S12 | chemicals 1.5.2, thermo 0.6.1 | single values queried | formation enthalpies, vapour pressures |
| - | [Carboxylic Acids, Aliphatic](https://doi.org/10.1002/14356007.a05_235.pub2), Ullmann's, pub2 | **not read here**; #1580 records a reading of the sections it lists | route identification only; nothing taken |

## D-001 Overlap and entry

- `coverage.yaml` and the process manifests hold no entry for 2-ethylhexanoic acid. The only trace
  is the catalyst tin(II) 2-ethylhexanoate in [polyester-polyols-1](../polyester-polyols-1/).
- **A separate entry, `2-ethylhexanoic-acid-1`.** The product, the last two reaction steps and the
  distillation differ from those of 2-ethylhexanol-1.
- #895, #876, #1201 and #1153 are named as related in #1580. They were not opened (no GitHub access
  in this run). Check them before a child issue is created.

| section | status |
|---|---|
| Hydroformylation, n/iso-butanal split | upstream, in n-butyraldehyde-1; not repeated |
| Aldol condensation and caustic decanter | reused from 2-ethylhexanol-1, D-005 |
| Hydrogenation | **new**: 2-ethylhexanol-1 hydrogenates over Cu and Ni through to the alcohol (its D-006) |
| Oxidation, oxygen stripping | **new**; [acetic-acid-oxidation-1](../acetic-acid-oxidation-1/) is the nearest pattern (aldehyde, sparged and externally cooled reactor) |
| Vacuum distillation of the acid | **new** |

## D-002 Route

| | (a) aldol, selective hydrogenation, oxidation (**selected**) | (b) alkali fusion of 2-ethylhexanol, acidification |
|---|---|---|
| Theoretical feed per kg acid | 1.000 kg n-butanal, 0.014 kg H2, 0.111 kg O2 | 0.903 kg 2-ethylhexanol, 0.277 kg NaOH, 0.340 kg H2SO4 |
| Theoretical by-product per kg acid | 0.125 kg water | 0.492 kg sodium sulfate, 0.028 kg hydrogen |
| Evidence | 96 % acid isolated in the oxidation (S1); a plant of about 3.75 t/h (S3) | batch, zinc catalyst, from 182 °C reflux to 220 °C: 100 g acid and 10 g ester from 195 g alcohol and 42 g NaOH, or 46 % on alcohol charged and 66 % on NaOH (S8, Example 4, second work-up; yields calculated) |
| Assessment | Continuous, water as the only stoichiometric by-product, feed available in the library | Salt waste that no yield can avoid, corrosive melt (S6), hydrogen evolved from a hot caustic mass. Useful only where no aldehyde is at hand |

The alcohol charge in S8 also served as the refluxing medium, so 46 % is not a loss figure. The
stoichiometry of (b), with sulfuric acid as in S8:

    C8H18O + NaOH + 1/2 H2SO4 -> C8H16O2 + 1/2 Na2SO4 + 2 H2

Direct oxidation of 2-ethylhexanol is a third route named by S5 and S6. S6 finds its ozone-initiated
version unsuitable for industry. It was not studied further.

## D-003 Boundary

**Start: purchased n-butanal. End: rectified acid in the day tank.**

n-Butanal is a product the library already sells (n-butyraldehyde-1). 2-Ethylhexenal is an internal
stream of 2-ethylhexanol-1, not one of its products. Starting there would need a **new, ASSUMED
outlet** and an allocation of that plant, so it stays a variant for a shared site.

| in | out | outside |
|---|---|---|
| n-butanal, 98.7 wt% | 2-ethylhexanoic acid | n-butanal, hydrogen and oxygen production |
| hydrogen | light ends (aldehyde, ester, ketone) to fuel or incineration | incinerator and thermal oxidiser |
| oxygen | heavy purge with potassium salt | wastewater treatment |
| caustic soda (aldol), potassium hydroxide (oxidation) | aqueous effluent: aldol caustic purge with reaction water, water from the light ends | steam and power generation |
| nitrogen (inerting, stripping) | off-gas: hydrogen purge, oxidiser and stripper vents, vacuum system | tank farm, esters and metal salts |
| LP/MP steam, cooling water, electricity | spent palladium catalyst | |

## D-004 Basis

| item | value | basis |
|---|---|---|
| Reference unit | 1 t of rectified acid at the plant gate | ASSUMED |
| Capacity | 30 kt/a, 3.75 t/h | rate of the plant in S3, Example 1; as a design capacity ASSUMED |
| Operating hours | 8000 h/a | ASSUMED, as in the upstream entries |
| Geography | generic EU site, ambient conditions not chosen | ASSUMED |
| n-Butanal | liquid, 98.7 wt%, 0.2 wt% isobutanal, 1.1 wt% heavies; ambient temperature, under nitrogen | composition of n-butyraldehyde-1; state ASSUMED |
| Hydrogen | 99.9 mol% | grade of the 2-ethylhexanol-1 feed; the pressure must exceed 15 bar |
| Oxygen | gas, 99.5 mol% or better | ASSUMED; S3 says only pure oxygen |
| Potassium hydroxide | aqueous solution, strength open | S3 feeds an aqueous solution |
| Product | liquid at ambient temperature, at least 99.5 wt% acid, colour at most 10 APHA | level S3 claims for its product (there after a heat test); as a sales specification ASSUMED |

Open: water, acid value, 2-ethylhexenoic acid limit, storage conditions, the market's grades. No
open producer specification was read.

## D-005 Process outline

1. **Aldol condensation.** n-Butanal and recycled aqueous caustic, 1.5 wt% NaOH, 413 K and
   500 kPa(a), about 3 min; decanting at 333 K; caustic purge (2-ethylhexanol-1, D-005).
2. **Selective hydrogenation.** Two liquid-phase palladium loops in series, hydrogen purge (D-006).
3. **Oxidation.** Three cooled gas-liquid reactors in series with divided oxygen feed (D-006).
4. **Oxygen stripping.** Nitrogen removes dissolved oxygen from the crude to at most 10 ppm by
   weight, at 40 to 60 °C (S3). S3 links the remaining oxygen to later darkening of the acid.
5. **Low-boiler column**, vacuum: water, 2-ethylhexanal, ester and ketone overhead.
6. **Acid column**, vacuum: acid as distillate or side stream. S3 advises at most 170 °C, better
   130 °C, since anhydride forms above; its batch column ran at 1 kPa(a) and 102.5 °C at the top.
7. **Bottoms recycle.** The potassium salt returns to the oxidation (S1), less a heavy purge. The
   purge rate is open.

| operation | reuse | utility |
|---|---|---|
| Aldol mixer-reactor, cooler, decanter | 2-ethylhexanol-1 | cooling water, power; heat recovery possible at 413 K |
| Loop hydrogenation with purge | pattern for other selective C=C hydrogenations | steam or cooling water above 100 °C, compressor or header hydrogen |
| Oxidiser with external cooler | acetic-acid-oxidation-1 | cooling water only: 30 to 60 °C is too cold to raise steam |
| Nitrogen stripper | generic | nitrogen |
| Two vacuum columns | generic | MP steam, cooling water, vacuum system |

## D-006 Reaction conditions

The rows are separate experiments or plants. They are **not one operating point**.

**Hydrogenation of 2-ethylhexenal to 2-ethylhexanal**

| source | catalyst, phase | conditions | conversion | selectivity |
|---|---|---|---|---|
| **S2, Example 1 (reference)** | 0.5 % Pd on alumina, liquid, two loops of 1.9 l | 124 and 116 °C, 15 bar H2, 6.2 kg/h of 96 % feed, circulation 130 and 65 kg/h | 99.9 % | 99.4 % |
| S2, general | palladium | preferably 80 to 130 °C, 5 to 20 bar(a) | above 99.9 % | above 99 % |
| S7, Example 2 | Ni-alumina, upflow, 14 % feed in 2-ethylhexanol | about 95 °C, about 35 kg/cm², 2.7 mol H2/mol | 74 % | 97.5 % |
| S7, Example 3 | as above | 120 °C, 2.9 mol H2/mol | 88 % | 94 % |
| S6, Example 1 | 0.4 % Pd on alumina, gas | 90 °C, 5 MPa, 100 mol H2/mol | not given; 93.5 wt% aldehyde in the product | not given |

Palladium in two loops is selected because it is the only one of these that leaves little enal.
S2's plant vented hydrogen equal to 31 % of the stoichiometric need (calculated). That is a small,
unoptimised unit and no design value.

**Oxidation of 2-ethylhexanal**

| source | oxidant, additive | conditions | result |
|---|---|---|---|
| **S1, example (reference for yield)** | oxygen, 0.56 mol/mol; 1.9 wt% potassium 2-ethylhexanoate, recycled | 40 °C, 3 bar | 96 % acid isolated; 86 % when the bottoms were acidified instead of recycled |
| **S3, Example 1 (reference for the reactor)** | pure oxygen; 0.4 wt% potassium | 30 to 60 °C, 0.25 MPa(a), three reactors in series, about 3.75 t/h | crude with 92.4 wt% acid and 281 ppm active oxygen |
| S3, general | oxygen, aqueous KOH | 30 to 60 °C, oxygen partial pressure 0.11 to 1 MPa(a), jet loop reactor | 0.1 to 2 mol% aldehyde left |
| S6, Example 1 | air, aqueous NaOH, 26.6 % in toluene | 40 °C, 1 atm, 4 h | 97 % conversion, 25.2 wt% acid |
| S5, Table 2, entry 19 | air, no additive, no solvent | 35 °C, 1 atm, 12 h | 95.0 % conversion, 77.7 % to acid, 21.9 % to a heptyl formate |

Decisions:

- **Potassium salt, no transition metal.** S5 against S1 shows what the salt is worth. S3 states
  that the salt suppresses formate from alpha-branched aldehydes, and that catalyst metals speed the
  reaction but cost selectivity.
- **Oxygen, not air** (ASSUMED). S1 and S3 both use it. The vent stays small and the aldehyde loss
  with it. Air is the variant to compare on safety and vent treatment.
- S1 does not say whether its 96 % is molar, or whether 3 bar is gauge. The yield is read as molar.
- Residence time per reactor and conversion per stage were not found. S1 gives 2 to 10 h overall.

## D-007 Stoichiometric bound

    aldol           2 C4H8O -> C8H14O + H2O
    hydrogenation   C8H14O + H2 -> C8H16O
    oxidation       C8H16O + 1/2 O2 -> C8H16O2
    overall         2 C4H8O + H2 + 1/2 O2 -> C8H16O2 + H2O

| per mol of acid | g | per kg of acid | C, g | H, g | O, g |
|---|---|---|---|---|---|
| n-butanal in | 2 × 72.107 = 144.214 | 1.0000 | 96.088 | 16.128 | 31.998 |
| hydrogen in | 2.016 | 0.0140 | | 2.016 | |
| oxygen in | 1/2 × 31.998 = 15.999 | 0.1109 | | | 15.999 |
| **total in** | **162.229** | **1.1249** | **96.088** | **18.144** | **47.997** |
| acid out | 144.214 | 1.0000 | 96.088 | 16.128 | 31.998 |
| water out | 18.015 | 0.1249 | | 2.016 | 15.999 |
| **total out** | **162.229** | **1.1249** | **96.088** | **18.144** | **47.997** |

This is a **theoretical minimum, not a plant consumption**. If the boundary starts at 2-ethylhexenal
instead, the equation is C8H14O + H2 + 1/2 O2 -> C8H16O2: 0.875 kg of 2-ethylhexenal, with the same
hydrogen and oxygen and no water.

**Illustration only.** Multiplying three unrelated figures (97.9 % aldol, ASSUMED in 2-ethylhexanol-1;
S2, Example 1; S1, 96 %) gives 93.3 % on n-butanal, or 1.072 kg per kg of acid (1.086 kg of the
98.7 wt% grade), and 0.129 kg of oxygen at S1's feed ratio. No source reports this combination, and
S1's figure may already contain distillation losses.

**By-products.** S5 explains the acid by a peracid that adds to a second aldehyde; the adduct
rearranges to two acids, or to one acid and a formate ester. The ester is an isomer of the acid, so
it takes the same oxygen. S6 names 3-heptanone and 3-heptanol. S1 names aldol products of the
aldehyde as heavies.

**Why the enal slip matters.** S4 states that residual 2-ethylhexenal oxidises to 2-ethylhexenoic
acid, which distillation hardly separates from the product. With 2 wt% enal in the hydrogenated
liquid its comparative example reached only 98.8 % purity. S2's 0.09 wt% would give at most about
0.10 wt% in the acid (calculated, all of it oxidised and retained), inside the 0.5 wt% allowed.
Hydrogenation conversion is therefore a product specification, not only a yield.

**Reaction heat**, liquid organics at 298 K (S12), theoretical yield, 3.75 t/h:

| step | kJ/mol acid | MJ/kg acid | MW |
|---|---|---|---|
| Aldol condensation | -68.7 | 0.48 | 0.50 |
| Hydrogenation | -87.2 | 0.60 | 0.63 |
| Oxidation | -286.6 | 1.99 | 2.07 |

The value for 2-ethylhexenal has a single source, so the first two rows are less certain than their
sum. The formate route has a different heat.

## D-008 Hazards

- **Oxygen with aldehyde vapour.** 2-Ethylhexanal has a flash point of 46 °C (closed cup), an
  autoignition temperature of only 180 °C, and limits in air of 0.85 vol% (at 93 °C) and 7.2 vol%
  (at 135 °C) (S10). Its saturated vapour at 0.25 MPa(a) is about 0.3 vol% at 40 °C and 0.9 vol% at
  60 °C (S12, estimated vapour pressure, ideal gas). **The upper end of the temperature window thus
  reaches the lower limit.** In oxygen the flammable range is much wider upwards. Limits at reactor
  conditions are needed. Design intent: temperature low in the window, no gas pocket without
  nitrogen, oxygen analyser with trip, oxygen cut on loss of circulation or cooling, no ignition
  sources, oxygen-clean piping.
- **Peracid.** The oxidation runs through a peracid, and S3 still measured 281 ppm of active oxygen
  in the crude. Accumulation at low temperature followed by heating in the column is the case to
  exclude: check peroxide before distillation. S3 reports a warning that metal catalysts used to
  destroy peroxides may cause fouling and explosions in the column.
- **Heat removal.** The oxidation releases 2 MW near 40 °C, with a small temperature difference to
  cooling water. Loss of cooling must stop the oxygen. No calorimetry was found.
- **Hydrogen** at 15 bar, exothermic over palladium: loss of liquid circulation, hot spots, leaks and
  purge need review. Hydrogen and oxygen sections and their vents stay separate; the aldehyde
  between them is degassed.
- **Aldehydes** oxidise in air by themselves (S5): nitrogen blanketing, and care with soaked
  insulation and rags.
- **Classification of the acid.** 2-Ethylhexanoic acid and its salts: **Repr. 1B, H360D**, danger
  (index 607-230-00-6, notes A, X and 12; S9, consolidated text of 2025-09-01, read 2026-12-27).
  Regulation (EU) 2022/692 set it, applying from 23 November 2023 in the text read. A corrigendum
  moving that to 1 December 2023 is reported but was not opened. Closed handling, sampling and loading
  follow. Later amendments and the REACH dossier were not checked, as ECHA's site refused
  automated access. Further self-classification (skin, eyes) is open.
- **Corrosion.** The acid is hot in the columns and carries a potassium salt in the bottoms.
  Stainless steel is ASSUMED; the grade is open.

## D-009 Benchmarks and model gaps

**Benchmarks found.** Oxidation yield 96 % (S1), crude composition 92.4 wt% acid at plant scale
(S3), hydrogenation 99.9 % and 99.4 % (S2), distilled purity 99.99 wt% after stripping (S3,
Example 3, batch, laboratory care). No open plant consumption of n-butanal, steam or power was
found. Benchmark KPIs are due only with a dataset.

| gap | consequence |
|---|---|
| Oxidation kinetics with potassium salt, gas-liquid mass transfer | reactor volume, stage conversion and peracid level cannot be calculated; conversions stay specifications |
| Selectivity by species under S1 or S3 conditions | light ends, off-gas (CO, CO2) and heavies not split |
| Vapour-liquid data at 1 to 20 kPa for the acid with ester, ketone, water and 2-ethylhexenoic acid | column stages and reflux open. NRTL or UNIFAC with acid dimerisation in the vapour is a starting point (ASSUMED) |
| Vapour pressure of the acid | thermo gives 0.67 kPa at 102.5 °C, where S3's column top ran at 1 kPa(a). Settle before column design |
| Liquid-liquid data of the aldol products with aqueous caustic | splits of 2-ethylhexanol-1 are ASSUMED |
| Potassium salt recycle, heavy purge, water balance | make-up KOH and organic loss open |
| Hydrogen excess, catalyst life | hydrogen and palladium consumption open |

## D-010 Next deliverable

**Recommended: a BFD with an inventory-grade mass balance on route (a), then a balanced PFD.** A
direct step to the PFD would hide the open selectivity behind assumed splits. It needs:

1. acceptance of the route, the boundary at n-butanal and the 30 kt/a basis by a person;
2. a by-product split for the oxidation from one source or a stated ASSUMED case with a range;
3. heavy purge and potassium balance;
4. hydrogen excess and vent route;
5. a product specification from an open producer document.

| open item | owner |
|---|---|
| Accept this brief with its limitations | a person, **still open** |
| Check #895, #876, #1201, #1153 for overlap | reviewer |
| Flammable limits in oxygen at 0.25 MPa(a), calorimetry of the oxidation | safety review |
| World production volume from an open source | coverage entry |
