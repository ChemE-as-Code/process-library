# Azodicarbonamide from hydrazine hydrate, urea and chlorine: design brief

Brief for [#1526](https://github.com/ChemE-as-Code/process-library/issues/1526). It selects a route
and a boundary. There is no flowsheet, and nothing here is an operating instruction. Everything
marked **ASSUMED** is a proposal for review. ADC is azodicarbonamide (C2H4N4O2, CAS 123-77-3);
HDC is the intermediate hydrazodicarbonamide, also called biurea (C2H6N4O2, CAS 110-21-4).

## Scope and overlap

On 2026-12-27 no process folder, coverage entry or registry chemical existed for ADC or HDC.
Parent trackers are #306 and #174. Rubber compounding (#1231) is a possible consumer;
polyurethanes (#1147) use other foaming chemistry. No child issues are proposed.

Out of scope: activated and modified ADC grades, masterbatches and pastes, sulfonyl hydrazides,
dinitrosopentamethylenetetramine, and food use.

## Sources

All were opened on 2026-12-27 unless marked not read. The patents were read as Google Patents
page text, some of it machine-read or machine-translated, so the examples need a check against the
page images before design use. Facts are restated here; no text, table or figure is copied, and
no patent clearance is implied.

| Id | Source and place | Read | Used for |
|---|---|---|---|
| A | [US 3,528,962 A](https://patents.google.com/patent/US3528962A/en) (1970), description, Examples 1-5 | yes | chlorine oxidation: conditions, yield, grain size |
| B | [US 4,088,643 A](https://patents.google.com/patent/US4088643A/en) (1978), description, Examples 1, 15-17 | yes, description and these examples | condensation conditions and yield; peroxide with iodine |
| C | [US 3,225,026 A](https://patents.google.com/patent/US3225026A/en) (1965), description and worked example | yes | chlorine efficiency, acid strength, side reactions |
| D | [US 3,227,706 A](https://patents.google.com/patent/US3227706A/en) (1966), Examples I-II | yes | chlorate oxidation |
| E | [CS 244312 B1](https://patents.google.com/patent/CS244312B1/en), description, Examples 7-10 | those sections, Slovak with machine translation | peroxide with bromide; batch scale |
| F | [EP 1 900 725 A2](https://patents.google.com/patent/EP1900725A2/en), description of the prior art and synthesis | those sections | condensation window, milling energy, dust |
| G | [CN 103193685 A](https://patents.google.com/patent/CN103193685A/en) (2013), description | yes, machine translation | bromide practice, liquor recycle |
| H | [EP 0 516 853 A1](https://patents.google.com/patent/EP0516853A1/en), background, equations 1-6 | that section | urea-hypochlorite route |
| I | [US 7,566,403 B2](https://patents.google.com/patent/US7566403B2/en), description and first example | passages on hydrazine | hydrazine in waste water |
| J | [CICAD 16](https://inchem.org/documents/cicads/cicads/cicad16.htm), WHO/IPCS (1999), sections 1, 2, 4, 11 and the safety card | those sections | properties, manufacture, health |
| K | ICSC [0281](https://inchem.org/documents/icsc/icsc/eics0281.htm) hydrazine and [0126](https://inchem.org/documents/icsc/icsc/eics0126.htm) chlorine | yes | hazards |
| L | [Kim et al. (2002)](https://koreascience.kr/article/JAKO200236037097734.page), J. Korean Soc. Safety 17(2), 39-44 | abstract only | decomposition onset and heat |
| - | Ullmann, Rubber, 9. Chemicals and Additives, [pub3](https://doi.org/10.1002/14356007.a23_365.pub3), ch. 8, pp. 56-59 | **not read here** (licensed) | pointer from the issue; no number |
| - | Ullmann, Hydrazine, [a13_177](https://doi.org/10.1002/14356007.a13_177), pp. 83-84, 87-88, 93-94 | **not read here** (licensed) | pointer from the issue; no number |
| - | ECHA candidate-list documents for ADC | **not read** (download refused) | no statement rests on them |

## Reactions

| Step | Balanced reaction | Atoms on each side | kg/kmol on each side |
|---|---|---|---|
| Condensation | N2H4 + 2 CO(NH2)2 → C2H6N4O2 + 2 NH3 | C2 H12 N6 O2 | 152.158 |
| Chlorine | C2H6N4O2 + Cl2 → C2H4N4O2 + 2 HCl | C2 H6 N4 O2 Cl2 | 188.996 |
| Chlorate | 3 C2H6N4O2 + NaClO3 → 3 C2H4N4O2 + NaCl + 3 H2O | C6 H18 N12 O9 Na Cl | 460.725 |
| Peroxide | C2H6N4O2 + H2O2 → C2H4N4O2 + 2 H2O | C2 H8 N4 O4 | 152.110 |

Molar masses (kg/kmol, IUPAC abridged atomic weights): N2H4 32.046, urea 60.056, HDC 118.096,
ADC 116.080, NH3 17.031, Cl2 70.900, HCl 36.458, NaClO3 106.437, NaCl 58.440, H2O2 34.014,
H2O 18.015, NaOH 39.997.

Side reactions known in kind but not in extent: chlorine decomposes HDC to nitrogen, CO2, ammonium
chloride and HCl [C]; ammonium in acid chlorine water can form nitrogen trichloride [A, C]; in the
condensation liquor, impurities oxidise before HDC does [B].

## D-001 Oxidant: chlorine

**Decision.** Oxidise HDC in aqueous suspension with chlorine gas diluted with air or nitrogen,
without a halide catalyst [A].

Stoichiometric figures, kg per kg ADC at 100 % yield:

| | Chlorine | Sodium chlorate | Hydrogen peroxide |
|---|---|---|---|
| Oxidant | 70.900 / 116.080 = **0.611** | 106.437 / (3 x 116.080) = **0.306** | 34.014 / 116.080 = **0.293** (100 % H2O2) |
| Co-product | HCl: 2 x 36.458 / 116.080 = **0.628** | NaCl: 58.440 / (3 x 116.080) = **0.168** | water: 2 x 18.015 / 116.080 = **0.310** |
| Catalyst or halide | none needed if the gas is diluted [A]; NaBr is usual in present industrial practice [G] | vanadium compound, in dilute sulfuric acid [D] | bromide in strong acid [E], or a little iodine at pH 1-5 [B] |
| Window | 0-100 °C, preferably 0-50 °C [A] | 60-105 °C [D] | 25-90 °C with bromide [E]; about 80 °C at pH 3 with iodine [B] |
| Example yield on HDC | 96.1-99.7 % [A]; 83-89 % with undiluted chlorine [C] | 87 % [D, Example I] | 98.8 % with iodine [B, Example 1]; 90-97 % with bromide [E] |
| Liquid effluent | the most acid: all chlorine leaves as chloride | salt, sulfuric acid and vanadium | little co-product, but bromide needs 10-40 wt% H2SO4 or 5-15 wt% HCl in the liquor [E] |
| Library feed | [chlor-alkali-1](../chlor-alkali-1/process.yaml), dry gas at 400 kPa(a) | [sodium-chlorate-1](../sodium-chlorate-1/process.yaml), dried crystal | [hydrogen-peroxide-1](../hydrogen-peroxide-1/process.yaml), 50 wt% |

**Reason.** Chlorine is the oxidant that B and G describe as industrial practice. A gives five
worked examples with yield, residual HDC and grain size, and needs no metal or halide that
would reach the product or the effluent. The price is the largest acid load of the three, which
the boundary has to carry openly (D-005).

**Rejected.**

- *Hydrogen peroxide*: the best alternative, and the first to revisit if chloride discharge is not
  allowed or no chlorine is on site. B recycles the liquor and the iodine, which nearly removes
  the acid effluent, but this adds an iodine loop that the library cannot yet source or balance.
- *Sodium chlorate*: lower yield, a vanadium-bearing acid liquor, and a strong oxidiser stored as
  a solid. CICAD 16 describes manufacture by this route [J], so it is not only a laboratory option.
- *Dichromate, or nitrate in acetic acid*: A names chromium effluent and acetic acid cost as the
  drawbacks. Not taken further.

**Open.** Whether bromide should be added, as G reports for current plants. It would change the
effluent and the grain size, and is a sensitivity case for the next stage.

## D-002 Intermediate: purchased hydrazine hydrate and urea, without added acid

**Decision.** Condense urea with hydrazine hydrate in water under slight pressure and boil off the
ammonia as it forms. Buy the hydrazine.

- Window: 105-140 °C and 1.2-3.8 bar [B]. In Example 17a about 120 °C, 7 h and 1.2 bar after an
  initial rise to 2.0 bar gave **96.5 %** HDC on hydrazine. B does not say whether these
  pressures are absolute or gauge.
- Urea ratio: the masses in that example give (1634 / 60.056) / (649 / 50.061) = 27.21 / 12.96 =
  **2.10 mol/mol**, 5 % above the stoichiometric 2.
- F prefers pH 7 or below and 90-105 °C, with sulfuric or hydrochloric acid.

**Fate of the ammonia.** Two moles form per mole of HDC: 2 x 17.031 / 116.080 = **0.293 kg NH3 per
kg ADC** at 100 % yield. Without acid it distils off as aqueous ammonia. From Example 17a,
2 x 13 x 0.965 = 25.1 mol, or 427 g, in about 4.5 kg of water is about 9 wt% (hand estimate,
assuming all ammonia is recovered). That stream leaves the boundary as dilute aqueous ammonia.

With dihydrazine sulfate, the feed CICAD 16 names [J], half of the ammonia is bound instead:
(N2H5)2SO4 + 4 CO(NH2)2 → 2 C2H6N4O2 + (NH4)2SO4 + 2 NH3 (C4 H26 N12 O8 S on each side). This makes
132.134 / (2 x 116.080) = 0.569 kg ammonium sulfate per kg ADC, in a liquor that must be kept away
from chlorine. Hence no added acid.

**Rejected: urea-hypochlorite, integrated.** H gives the hydrazine step as urea + 4 NaOH + Cl2 →
N2H4·H2O + Na2CO3 + 2 NaCl + H2O. The salts alone are (105.988 + 2 x 58.440) / 116.080 = **1.92 kg
per kg ADC** at 100 % yield, before the oxidation. It would also make hydrazine a second product
of this folder, while hydrazine-1 already exists. Routes from biuret or chlorourea (H) are later variants.

## D-003 HDC is isolated and washed before the oxidation

**Decision.** Filter and wash the HDC, and re-slurry it in fresh water or recycled oxidation liquor.

**Reason.** B can oxidise the unfiltered suspension, but with hydrogen peroxide. With chlorine the
condensation liquor would bring urea, ammonium and hydrazine into an acid chlorine system: chlorine
is lost to them, and nitrogen trichloride becomes possible. The two liquors also need different
treatment (D-005). The ammonium limit of the washed cake is **unknown** and has to be set by a
safety review.

## D-004 Batch operation on one dedicated train

**Decision.** Batch condensation and oxidation on one dedicated train ([ADR
0035](../../docs/adr/0035-batch-processes-on-a-dedicated-train.md)), with buffer vessels ahead of
filtration, drying and milling. Batch size, cycle time and number of vessels are not set.

**Reason.** Every worked example read is a batch, up to a 3 m3 oxidiser charged with 200-220 kg HDC
[E, Example 9], and the chlorine supply follows the course of the reaction [C]. D suggests that a
fast oxidation could run continuously, but gives no design. Campaigns and changeovers are out of
scope, so the burden per kg is a lower bound for a multipurpose plant.

## Basis

| Item | Value | Status |
|---|---|---|
| Capacity | 5000 t/a ADC, 694 kg/h averaged over 7200 h/a | ASSUMED, for scaling only |
| Geography | generic site next to a chlorine producer | ASSUMED |
| Hydrazine | hydrate solution, **64 wt% N2H4**, ambient liquid | strength from [hydrazine-1](../hydrazine-1/process.yaml) |
| Urea | solid, about 98.9 wt% urea, 0.8 wt% biuret, 0.3 wt% water | ASSUMED in [urea-1](../urea-1/DESIGN.md) D-003 |
| Chlorine | dry gas, 400 kPa(a) | [chlor-alkali-1](../chlor-alkali-1/process.yaml) |
| Condensation yield | 96.5 % on hydrazine | one example [B, 17a] |
| Oxidation yield | 98.5 % on HDC, 30 °C, 23 wt% HDC in the charge (8000 / 35 000) | one example [A, 1] |
| Product | unmodified ADC powder, at least 98 wt% | ASSUMED; E reports better than 98 % |
| Residual HDC | below 0.05 wt% | A, Examples 1, 2, 4 and 5 |
| Particle size | 95 % below 10 µm after milling | J, as typical of the manufactured powder |
| Moisture, ash, pH, gas yield, median size | **unknown**; to be agreed with a user | - |

Isolated yield on hydrazine: 0.965 x 0.985 = **0.951**. This joins two different patents and leaves
out losses in drying, milling and dust collection, which are unknown.

### Feed check, per kg ADC before finishing losses

| Flow | Arithmetic | kg/kg | t/a at 5000 t/a |
|---|---|---|---|
| HDC to oxidation | 118.096 / 116.080 / 0.985 | 1.033 | 5160 |
| N2H4 | 32.046 / 116.080 / 0.9505 | 0.290 | 1450 |
| Hydrate solution, 64 wt% N2H4 | 0.2904 / 0.64 | 0.454 | 2270 |
| Urea at 2.10 mol/mol | 2.10 x 60.056 / 116.080 / 0.9505 | 1.143 | 5720 |
| Chlorine | 4930 / 7754 [A, 1] | 0.636 | 3180 |
| Ammonia formed | 2 x 17.031 / 116.080 / 0.985 | 0.298 | 1490 |
| HCl equivalent, all chlorine as chloride | 0.6358 x 2 x 36.458 / 70.900 | 0.654 | 3270 |

The hydrate is 14 % of the 16 kt/a of hydrazine-1. The chlorine is 3 % of the 100 kt/a of chlor-alkali-1.

Chlorine use is the least certain figure. A's examples used 1.02-1.17 mol Cl2 per mol HDC. C reports
65-80 % efficiency, which means 0.611 / 0.80 = 0.76 to 0.611 / 0.65 = 0.94 kg/kg.

## Process outline and boundary

1. **Condensation.** Urea, hydrate and water in; ammonia and water distilled off and condensed.
2. **HDC filtration and washing.** Nitrogen-bearing liquor and washings out.
3. **Oxidation.** Cooled, stirred suspension with diluted chlorine; vent gas to a caustic scrubber,
   as C uses. The heat of reaction is not quantified here.
4. **ADC filtration and washing** to neutral. Part of the acid liquor may return to step 3; G starts
   from 2-10 wt% HCl in the liquid. The recycle fraction is unknown.
5. **Drying** at low temperature; A dried at 50-60 °C.
6. **Milling, air classification and packing**, with dust collection. F gives 6000-12 000 kJ/kg
   (1.7-3.3 kWh/kg) to jet-mill ADC from about 25 µm to a mean of 2-4 µm. A reached a median below
   7 µm straight from the oxidation (Example 1), so grain control there may replace part of it.

Inside the gate: steps 1-6, vent scrubbing, neutralisation, segregated pretreatment and dust
collection. Outside: feed production, utilities, central biological treatment, waste disposal, storage
and transport of the product, and its use. Library operations to reuse: batch reactors, filters and
dryers as in [sodium-azide-1](../sodium-azide-1/process.yaml), which also handles hydrazine hydrate.

## D-005 Effluent boundary

**Decision.** Keep the nitrogen-bearing and the chlorine-bearing liquors apart up to their own
pretreatment. Take no credit for hydrochloric acid or ammonia.

| Stream | Content | Size per kg ADC | Destination |
|---|---|---|---|
| Ammonia condensate | aqueous ammonia, may carry some hydrazine | up to 0.298 kg NH3 | crosses the gate for recovery; use not claimed |
| HDC liquor and washings | excess urea, unreacted hydrazine, semicarbazide, dissolved ammonia | hydrazine **at most** 0.2904 x 0.035 = 0.010 kg if all condensation loss were unreacted; urea about (2.10 - 2 x 0.965) x 60.056 / 116.080 / 0.9505 = 0.093 kg | hydrazine destruction, ammonia stripping, then biological treatment |
| Oxidation liquor | hydrochloric acid, little ADC and HDC, by-products | 0.654 kg HCl equivalent in about 27 000 / 7754 = 3.5 kg water, so roughly 15 wt% before washing (upper bound: all chlorine as HCl) | partial recycle, the rest neutralised |
| ADC washings | dilute hydrochloric acid | volume unknown | neutralisation or re-use as slurry water |
| Neutralised brine | sodium chloride | stoichiometric: 2 x 39.997 / 116.080 = 0.689 kg NaOH in, 2 x 58.440 / 116.080 = 1.007 kg NaCl out | discharge permit needed |
| Vents | chlorine, inert gas, nitrogen, CO2 | unknown | caustic scrubber, then atmosphere |
| Solids | off-grade ADC, filter dust | unknown | rework or specialist disposal |

I treats hydrazine in saline waste water with hypochlorite, preferably at pH 6-9, to below 50 ppm
of hydrazine hydrate. Whether this suits an ammonium-rich liquor is open, because chloramines can form.

The acid is not a saleable co-product as it stands: it is weaker than the 33 wt% acid of
[hydrogen-chloride-1](../hydrogen-chloride-1/process.yaml) and carries organics, and
[chlorine-from-hcl-1](../chlorine-from-hcl-1/process.yaml) takes anhydrous HCl gas.

## Hazards

For screening only; a hazard review by qualified people comes before any design.

- **ADC decomposition.** Decomposes on heating, to nitrogen, CO, CO2 and ammonia; UN class 4.1 [J].
  DSC onset is about 201-206 °C with 144-150 cal/g released, which is 144 x 4.184 = 602 to
  150 x 4.184 = 628 kJ/kg; finer powder starts earlier and releases more [L]. A DSC onset is not a
  safe temperature limit. Activators such as metal salts lower the decomposition temperature [J],
  so metal contamination matters.
- **ADC dust.** Powders of this kind can explode or deflagrate [F]. ADC causes asthma, and no safe
  exposure level was established [J]. Milling, drying and packing need containment.
- **Hydrazine.** Fatal by skin contact or inhalation, corrosive, a suspected carcinogen; the pure
  liquid has a flash point of 40 °C and reacts violently with oxidants [K]. Hydrazine and chlorine
  must have no common line, vent or drain.
- **Chlorine.** Toxic, a strong oxidant, corrosive when wet [K].
- **Nitrogen trichloride.** Explosive; A links it to concentrated chlorine and requires at least one
  volume of inert gas per volume of chlorine. Ammonium control (D-003) is the other barrier.
- **Materials.** B used steel for the condensation. Lined or non-metallic equipment for wet chlorine
  and hydrochloric acid in the oxidation is ASSUMED, not sourced.

## Gaps

**Property model.** No library or core model was tested. Needed: NH3-CO2-water-urea-hydrazine
vapour-liquid equilibrium for step 1 (an electrolyte model), HCl-Cl2-water with chlorine hydrolysis
for step 3, HDC and ADC as solids with heat capacity, enthalpy of formation and solubility. CICAD 16
gives below 50 mg/L for ADC in water at 20 °C [J]; no HDC solubility was sourced.

**Kinetics and heat.** No rate law or heat of reaction was sourced for either step. Reaction times are
single examples (7 h condensation [B], about 2.5-5 h oxidation [C]).

**Benchmarks.** No open plant consumption of steam, power, water or chlorine per tonne ADC was found,
nor an open global production figure. CICAD 16 gives only UK supply, about 2500 t/a in the 1990s.
The milling energy in F is the only energy figure read.

**Other unknowns.** Wash-water volumes, hydrazine and semicarbazide in the liquors and product, dryer
type, losses in finishing, grain size against milling duty, the need for bromide, the plant scale.

## Next step

Recommended: a **block flow diagram with a balanced inventory** (Tier 1) on this basis, with the
chlorine excess, the acid recycle and the peroxide route as cases. Before it, source a heat of
reaction for both steps, a plant-scale consumption figure and an ammonium limit for the chlorination.

Left to a person: accept or change the route, capacity, grade and boundary, compare them with the
two Ullmann chapters, and update the project fields. No 3D work follows automatically.
