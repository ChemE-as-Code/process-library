# Ferromolybdenum by silicoaluminothermic reduction: design brief

Issue [#1493](https://github.com/ChemE-as-Code/process-library/issues/1493). This is a design brief only:
no flowsheet, dataset, market or benchmark. A person has not yet accepted it.

How to read the numbers: `[S1]` points to the source table at the end. **Calculated** means arithmetic of
this brief from the cited inputs. **ASSUMED** means an estimate of this brief for a person to confirm.
**Open** means that no value was found. Tonnes are metric, percentages are by mass, "Mo charged" is the
molybdenum in the oxide feed.

## 1. Decisions

| Id | Decision | Why |
|---|---|---|
| D-001 | Reference case: batch reduction of technical molybdenum trioxide with ferrosilicon and a little aluminium in a refractory-lined crucible, without electric heating. | The metallothermic route is much more widespread than the carbothermic one [S1]. |
| D-002 | Product: alloy with 60 % Mo, at most 1 % Si, 0.1 % C and 0.5 % Cu. | The published charges, slags and alloy analyses found are for about 60 % Mo [S3, S5]. The limits follow the grades quoted in S3 and S8; the standards themselves were not read. |
| D-003 | Boundary: from delivered technical oxide to sized alloy at the plant gate. **Roasting of molybdenite is outside.** | Roasting is a separate continuous plant with sulfuric acid as co-product [S1]. The oxide is a traded product and belongs to [#1095](https://github.com/ChemE-as-Code/process-library/issues/1095). |
| D-004 | Reductant ratio Si:Al = 5:1 by mass. **ASSUMED**. | US 4 047 942 describes 4:1 to 10:1 and a typical charge at 4.9:1 [S4]. |
| D-005 | Molybdenum recovery to alloy 95 %. **ASSUMED** from the range in section 5. | Published figures run from 87 to 98 %. |
| D-006 | No fluorspar in the base case; lime is the only added flux. | Fluorspar thins the slag but causes fluoride emissions of 150 to 260 mg/Nm3, and the BREF advises to minimise it [S1]. Whether lime alone gives a clean separation is open. |
| D-007 | Dedicated train: the crucibles make only this alloy, batch after batch, all year. | ADR 0035, see section 11. Real plants may also make ferrovanadium on the same site [S1]. |
| D-008 | `families: [iron-steel]`. | An existing family whose industry class covers ferroalloys. A new one would change a schema. |

## 2. Overlap check

| Place | What it holds | Consequence |
|---|---|---|
| `lci/open/metals-alloys.yaml`, `ferromolybdenum` | Tier-0 screening activity at 65 % Mo, silicon only | Same product. Compared in section 8, not changed here |
| `lci/open/metals-minerals.yaml`, `molybdenum-trioxide` | Oxide from a published figure for the metal | Possible feed link later |
| `lci/open/ferroalloys.yaml`, `ferrosilicon` | 75 % Si, submerged-arc furnace | Possible feed link later |
| `silicon-metal-1` | Silicon metal of at least 98 % Si | Not the feed: this route takes ferrosilicon. Its furnace is a model for a ferrosilicon plant |
| `aluminium-1`, `lime-1` | Primary aluminium, quicklime | Feed suppliers |
| `iron-steel-1` | Crude steel; takes `ferroalloys` as one lumped feed | A consumer. Its lump is mostly other alloys and must not be linked to ferromolybdenum |
| `coverage.yaml` | No entry for ferromolybdenum or any other ferroalloy | Proposal in section 10 |
| Issues | #840 aluminothermic processes, #775 ferrochromium, #785 ferroniobium, #982 ferroalloys | Sister alloys. The crucible step could be shared with #840 and #785; no duplicate folder exists |

## 3. Route comparison

| | Metallothermic (selected) | Carbothermic |
|---|---|---|
| Reductant | Ferrosilicon with some aluminium | Coke or another carbon source |
| Heat | From the reaction | Electric arc furnace |
| Equipment | Lined crucible under a hood or in a chamber [S1] | Arc furnace with electrodes, roof and tapping |
| Electricity | 160 to 405 kWh per t of **molybdenum**, for the plant [S1] | About 2.2 kWh per kg of oxide for smelting in a 3 000 kVA test furnace (**calculated** from 1 kWh/lb [S8]) |
| Mo recovery | 87 to 98 %, section 5 | About 96 % claimed, with stripping of the slag [S8] |
| Carbon in the alloy | 0.04 to 0.10 % [S5] | Older carbon processes gave 6 to 8 % at 35 to 50 % Mo; S8 claims at most 0.1 % |
| Direct CO2 | None from the reductants [S1] | From the reductant |
| Operation | Batch, 20 to 40 min of reaction [S4, S5] | Batch or continuous feed [S8] |

The metallothermic route moves its energy use upstream, into ferrosilicon and aluminium. The routes must
therefore be compared from cradle to gate and not by plant electricity.

Two variants are kept for later: all-aluminium reduction (S3, example 2: 97.4 % recovery, but about
26 % lime in the charge), and direct reduction of molybdenite, which was not studied.

## 4. Process and boundary

| Step | Inside? | Note |
|---|---|---|
| Mining, concentration, roasting of molybdenite, sulfuric acid | No | D-003 |
| Making of ferrosilicon, aluminium, lime, iron ore; scrap collection | No | Linked supplies |
| Drying, grinding, screening, weighing, mixing | Yes | The charge must be dry and evenly sized [S1] |
| Ignition and reduction in the crucible, settling of metal through the slag | Yes | Fed or top-fired; 20 to 40 min, then settling |
| Slag separation, cooling or water quench of the block | Yes | |
| Crushing, screening, packing | Yes | Fines are sold as such or remelted (**open**) |
| Hood, settling chamber or cyclone, bag filter | Yes | Dust returns to the charge [S1, S4] |
| Slag use or disposal | Boundary stream | Route **open**, section 9 |
| Crucible relining | Yes | Consumption **open** |

Internal recycles: filter dust with sublimed oxide, floor sweepings, and slag from the metal interface
that holds alloy droplets [S1, S4]. These are not net feeds.

## 5. Published charges and recoveries

The figures are converted to 1 kg of molybdenum charged (**calculated**) so that they compare.

| Per kg Mo charged | Si | Al | Iron oxide | Scrap | Lime | What it is |
|---|---|---|---|---|---|---|
| S3, example 1 | 0.42 | 0.18 | 0.78 (scale) | 0.14 | 0.19 | Four test heats of 2 365 kg charge; also quartzite and fluorspar |
| S4, typical charge | 0.43 | 0.09 | 0.48 (ore) | none given | 0.12 (limestone) | Described as usual practice in 1977; also fluorspar |
| S5, plant | 0.40 | 0.03 | 0.48 (pellets) | 0.13 | 0.13 | Workshop in Zaporizhzhia, about 5 t of alloy per heat |
| S6, case A | 0.47 | 0.14 | 0.73 (ore) | 0.19 | 0.19 | Process model, **per kg Mo in the alloy** |
| **This brief** | **0.39** | **0.08** | **0.27 (ore)** | **0.40** | **0.09** | Section 6 |

S5 needs two cautions:

- It labels the concentrate as 60 to 65 % **MoO3**. With 4.94 t per heat that would supply 2.1 t of Mo
  at 62.5 %, but the 5 t block holds 3.0 t. Read as 60 to 65 % **Mo** the charge holds 3.1 t and
  the recovery is about 98 %, as S5 states. This brief uses that reading (**ASSUMED** misprint).
- Its listed components add up to 9.61 t, not to the printed total of 10.44 t. The listed silicon and
  aluminium cover only about 92 % of the least oxygen that must be removed (**calculated**). A component
  is probably missing, so the charge is a comparison and not a basis.

| Molybdenum recovery | Source |
|---|---|
| 86.9 % | S3, example 1, measured over four heats; slag with 1.8 % Mo |
| 90 % | S7, laboratory, molybdic oxide |
| 94.97 % | S3, quoting a 1975 textbook on ferroalloys (not read) |
| 98 % | S5, plant statement, with filter dust returned to the charge |

The alloy and slag analyses of S5 are the same ranges that S3 quotes from the 1975 textbook. They count
here as one source, not as two confirmations.

## 6. Reactions and element balance

| Reaction | Heat at 298 K, solids |
|---|---|
| 2 MoO3 + 3 Si → 2 Mo + 3 SiO2 | −1 242 kJ |
| MoO3 + 2 Al → Mo + Al2O3 | −931 kJ |
| MoO2 + Si → Mo + SiO2 | −323 kJ |
| 2 Fe2O3 + 3 Si → 4 Fe + 3 SiO2 | −1 082 kJ |
| 2 Fe2O3 + Si → 4 FeO + SiO2 (partial reduction) | −348 kJ |

**Calculated** from the formation enthalpies in section 7. S6 prints −1 242.2, −928.4 and −348 kJ for the
first, second and fifth. (Its aluminium equation shows 2 Al2O3, which does not balance.) S7 prints
−1 271 and −920 kJ for the first two, a difference of about 2 % and 1 %.

Side reactions: MoO3 sublimes (it boils at 1 155 °C [S5]) before it is reduced; silicon and aluminium
burn in air; both can dissolve in the alloy.

### Inputs of the balance

| Input | Value | Origin |
|---|---|---|
| Alloy | 60.0 % Mo, 0.5 % Si, 0.5 % Cu, 39.0 % Fe | Within the ranges of S5. Iron by difference; aluminium taken as zero (**ASSUMED**; S7 found 0.4 %) |
| Technical oxide | 62.5 % Mo; 90 % of the Mo as MoO3, 10 % as MoO2 | Grade of S3, example 1; split of S6 |
| Rest of the oxide | Copper of the alloy, remainder counted as SiO2 | **ASSUMED** |
| Ferrosilicon | 75 % Si, 25 % Fe | Grade of S3 and S6; other elements neglected (**ASSUMED**) |
| Iron ore | 65 % Fe as Fe2O3, rest SiO2 | S5 gives at least 65 % Fe; gangue **ASSUMED** |
| Ore iron reduced to metal | 48 %, the rest to FeO in the slag | S3, example 1. S3 also cites 42 %; S6 assumes 70 % |
| Slag | 9 % FeO, 7 % CaO | Middle of 7 to 11 % and 6 to 8 % [S5] |
| Losses of Si and Al to air | None | **ASSUMED**, so the reductant is a lower bound |
| Lost Mo | 5 % of the charge, leaves as oxide | **ASSUMED**, D-005 |

### Arithmetic, per kg of alloy

Atomic weights: Mo 95.95, Fe 55.845, Si 28.085, Al 26.982, O 15.999.

1. Mo charged = 0.600 / 0.95 = 0.6316 kg. Technical oxide = 0.6316 / 0.625 = **1.011 kg**, with
   0.853 kg MoO3, 0.084 kg MoO2, 0.005 kg Cu and 0.069 kg gangue.
2. Oxygen removed from the reduced Mo = (0.600 / 95.95) × (0.9 × 3 + 0.1 × 2) = 18.13 mol.
3. Slag is 0.827 kg (solved together with steps 4 to 7). Its FeO = 0.09 × 0.827 = 0.0745 kg = 1.036 mol, that is
   0.0579 kg Fe. Ore iron = 0.0579 / (1 − 0.48) = 0.1113 kg, ore = 0.1113 / 0.65 = **0.171 kg**. Reduced
   to metal: 0.0534 kg = 0.957 mol.
4. Oxygen removed from the ore = 0.957 × 1.5 + 1.036 × 0.5 = 1.95 mol. Total 20.09 mol.
5. With x mol Si and y mol Al oxidised, 2 x + 1.5 y = 20.09 and (28.085 x + 5) / (26.982 y) = 5, the
   5 g being the silicon that stays in the alloy. So x = 8.664 mol and y = 1.841 mol.
6. Si = 0.2433 + 0.005 = 0.2483 kg, as ferrosilicon 0.2483 / 0.75 = **0.331 kg**, which carries 0.0828 kg
   Fe. Al = **0.0497 kg**.
7. Lime = 0.07 × 0.827 = **0.058 kg**, counted as CaO. Slag = SiO2 (0.5205 formed + 0.0685 + 0.0121
   gangue) + Al2O3 0.0938 + FeO 0.0745 + CaO 0.0579 = 0.827 kg.
8. Scrap = 0.390 − 0.0828 − 0.0534 = **0.254 kg**.

| Element, kg per kg alloy | In | Out |
|---|---|---|
| Mo | 0.6316 oxide | 0.6000 alloy, 0.0316 lost with dust, fume and slag |
| Fe | 0.1113 ore, 0.0828 ferrosilicon, 0.2538 scrap = 0.4479 | 0.3900 alloy, 0.0579 slag |
| Si, without gangue | 0.2483 ferrosilicon | 0.0050 alloy, 0.2433 slag |
| Al | 0.0497 | 0.0497 slag |

**Total mass:** 1.874 kg in; 1.000 kg alloy, 0.827 kg slag and 0.047 kg lost molybdenum oxide out.

### What the balance shows

- **Slag analysis.** The result is 73 % SiO2, 11 % Al2O3, 9 % FeO and 7 % CaO. Published: 62 to 68 %, 9 to
  13 %, 7 to 11 % and 6 to 8 %, with 1 to 3 % MgO [S5]. FeO and CaO are inputs, so only the first two are a
  test. Silica is high because MgO, lining wear and losses are left out.
- **Slag mass.** S1 gives 1.5 to 3 t per t of alloy. The calculated 0.83 t is a minimum without added
  silica, lining wear or fluorspar. The heats of S3, example 1 give about 1.3 t (**calculated**, without
  gangue), because they used quartzite, more aluminium and more scale. The gap to S1 is **open**.
- **Where the lost Mo goes.** Slag with 0.06 to 0.15 % Mo [S5] carries at most 0.0012 kg, only 4 % of the
  assumed loss. In S3, example 1, with 1.8 % Mo, it carries about a quarter of the loss. Most of the
  loss is thus dust, fume, splashes or handling, and depends on how well they are recovered. Where they
  go must be measured or sourced before an inventory is made.
- **Check of the method.** For S3, example 1, the listed silicon and aluminium can bind 24.8 kmol of
  oxygen. The recovered Mo and the iron at 48 % reduction need about 23.7 kmol (**calculated**, scale
  **ASSUMED** at 70 to 72 % Fe). The method fits within 5 %.

### Sensitivity (calculated, per kg alloy)

| Case | Oxide, kg | FeSi, kg | Al, kg | Ore, kg | Scrap, kg | Slag, kg | Heat, kJ/kg charge |
|---|---|---|---|---|---|---|---|
| **Base** | **1.011** | **0.331** | **0.050** | **0.171** | **0.254** | **0.83** | **2 311** |
| Recovery 87 % | 1.105 | 0.331 | 0.050 | 0.173 | 0.253 | 0.84 | 2 200 |
| Recovery 98 % | 0.980 | 0.331 | 0.050 | 0.171 | 0.254 | 0.82 | 2 350 |
| Silicon only | 1.011 | 0.382 | 0 | 0.168 | 0.242 | 0.81 | 2 172 |
| Si:Al 2.4:1, as in S3 | 1.011 | 0.289 | 0.090 | 0.174 | 0.263 | 0.84 | 2 423 |
| 70 % of ore iron to metal | 1.011 | 0.376 | 0.056 | 0.338 | 0.142 | 0.94 | 2 448 |
| All Mo as MoO3 | 1.011 | 0.342 | 0.051 | 0.174 | 0.250 | 0.84 | 2 403 |

Recovery hardly changes the reductant here only because the lost Mo is assumed to leave unreduced. If it
is lost as metal droplets, the reductant rises with it.

## 7. First heat check

Formation enthalpies at 298 K in kJ/mol, all from S9: MoO3 −745.17, MoO2 −587.85, Fe2O3 −825.50,
FeO −272.04, SiO2 (quartz) −910.86, Al2O3 −1 675.69.

| Per kg of alloy | kJ |
|---|---|
| SiO2 formed, 8.664 mol | +7 891 |
| Al2O3 formed, 0.920 mol | +1 542 |
| FeO formed, 1.036 mol | +282 |
| MoO3 split, 5.628 mol | −4 194 |
| MoO2 split, 0.625 mol | −368 |
| Fe2O3 split, 0.997 mol | −823 |
| **Heat released** | **4 331** |
| Heating alloy and slag from 25 to 2 000 °C | 3 040 |
| Molybdenum taken as liquid instead of solid | 260 |
| **Left for losses and everything not counted** | **1 031 (24 %)** |

The heating term uses the equations of S9, with iron, FeO and Al2O3 as liquids. The 2 000 °C is the
product temperature that S6 assumes. The melting of molybdenum is taken as the 41.57 kJ/mol between
liquid and solid at 298 K [S9].

**Comparison.** The heat is 2 311 kJ per kg of total charge. S7 aims at about 2 400 kJ/kg and warns
against more than 4 000. S3 quotes 450 kcal/kg (1 883 kJ/kg) for the older textbook charge and
690 kcal/kg (2 887 kJ/kg) for its example 1; the formula here gives about 2 490 kJ/kg for that example, so
the bases differ. The brief's charge lies inside this range, a little below the target of S7.

**Result.** The charge can plausibly sustain itself, but with a modest margin. The small amount of
aluminium matters: silicon alone gives 6 % less heat per kg of charge, and S7 finds that this leaves the slag too viscous.

**Limits.** This is not proof of a stable or safe reaction:

- Left out, and lowering the margin: melting of silica, breaking the Fe-Si bond of ferrosilicon,
  evaporation of MoO3, moisture, the lining, radiation and air drawn in by the hood.
- Left out, and raising it: heat of forming slag silicates and the Fe-Mo alloy, burning of reductant in
  air, preheated charge.
- The silica equation is used above its stated limit of 1 723 °C (1 996 K).
- It says nothing about reaction rate. S3 reports that a hotter charge ejects material and loses more
  dust, and that a colder one lowers the alloy grade.

## 8. Comparison with the Tier-0 activity

The activity `ferromolybdenum` makes 1 kg of alloy with **65 %** Mo. The third column repeats section 6 at
65 % Mo so that the grades match (**calculated**, same assumptions).

| Input, per kg | Tier-0 | Brief, 65 % Mo | Brief, 60 % Mo | Why they differ |
|---|---|---|---|---|
| Molybdenum oxide, as MoO3 | 0.975 | 1.026 | 0.948 | Tier-0 has no Mo loss; the brief has 95 % recovery. As technical oxide the brief needs 1.095 and 1.011 kg |
| Ferrosilicon, 75 % Si | 0.380 | 0.358 | 0.331 | Tier-0 reduces all Mo from MoO3 by silicon. The brief uses aluminium too and has 10 % of the Mo as MoO2, but also reduces ore and leaves 0.5 % Si in the alloy |
| Aluminium | none | 0.054 | 0.050 | Left out in Tier-0; its own note says that real plants use some |
| Iron ore | none | 0.186 | 0.171 | Tier-0 takes all remaining iron as scrap and forms no FeO |
| Steel scrap | 0.255 | 0.193 | 0.254 | Tier-0 counts no iron from ore, and takes 35 % Fe where the brief has 34 % at this grade |
| Lime | none | 0.063 | 0.058 | Left out in Tier-0 |
| Electricity, kWh | 0.40 | 0.10 to 0.26 | 0.10 to 0.24 | Tier-0 assumes a furnace. S1 reports 160 to 405 kWh per t of **Mo**, multiplied here by the grade. The reaction needs no electric heat |
| Natural gas, MJ | none | about 0.10 | about 0.09 | S1: 148 to 155 MJ per t of Mo |
| Slag, out | none | 0.90 | 0.83 | Not counted in Tier-0 |

**Proposed corrections, each for its own change and not made here:**

1. Add a molybdenum recovery (95 %, ASSUMED) to the oxide input.
2. Split the reductant between silicon and aluminium, and add ore and lime.
3. Replace the assumed 0.4 kWh by a value from the BREF range, and reword "furnace".
4. Add slag as a waste or by-product flow, once its amount is settled.
5. Check what the source figure behind `molybdenum-trioxide` includes. It is a total for molybdenum
   **metal**, so later reduction steps may already be inside and be counted twice.

S6 lists 3 630 MJ (about 1 010 kWh) of electricity per t of alloy. It models smelting in an electric arc furnace
at 58 % efficiency, which is another process than the self-heating crucible. It is not used here.

## 9. Emissions, wastes and hazards

| Topic | What is known | Open |
|---|---|---|
| Dust and sublimed oxide | The heat drives a strong updraught that carries dust [S1]. S5 returns 0.41 t of filter dust per heat, about 83 kg per t of alloy (**calculated**) | Raw dust load and its Mo content |
| Filter outlet | Bag filter is BAT for the crucible, 2 to 5 mg/Nm3 dust [S2, BAT 158]. S1 reports 0.2 to 4.8 mg/Nm3 for crucibles, and one crucible off-gas flow of 19 411 Nm3/h | Off-gas volume per t of alloy, so no emission per t can be given |
| Fluoride | 150 to 260 mg/Nm3 when fluorspar is used [S1]; a bag filter does not hold gases | Avoided by D-006 if the slag allows it |
| Slag | Use in construction is named for this slag [S1, S2, BAT 161] | Leaching of Mo, actual use, amount (section 6) |
| Filter dust that cannot be recycled | Special waste or recovery of Mo [S1] | Rate; build-up of copper, lead and other volatile metals |
| Water | Quench water for the blocks. S1 reports concentrations for one site that also roasts | Rate and treatment for the alloy plant alone |
| Lining | Used refractory is a residue [S1] | Consumption per heat |
| Hazards | Fast reaction that cannot be stopped once lit; ejection of hot charge; water or moisture on melt; metal powder dust; MoO3 dust | Hazard review, maximum batch, spacing. No exposure limits were collected |

No US EPA emission factor for this process was found; the AP-42 file for ferroalloys could not be
downloaded and was not read.

## 10. Proposed basis, library links and gaps

| Item | Proposed | Status |
|---|---|---|
| Functional unit | 1 t of sized alloy, 60 % Mo; results also per t of Mo | Proposed |
| Capacity | 3 000 t/a, 1 800 t/a Mo | **ASSUMED**. About 0.7 % of world mine output of 260 000 t Mo in 2024 [S10] |
| Batch | 4 t of alloy from 7.5 t of charge | Top of the 2.5 to 4 t block range of S1; charge **calculated** |
| Operating mode | Batch, 750 heats/a, 2 to 3 per day over 330 days | **ASSUMED** |
| Time per heat | Reaction 20 to 40 min [S4, S5]; settling 0.5 to 2 h [S4] | Cooling and relining time, number of crucibles: **open** |
| Feed state | Dry powders at ambient temperature; S5 grinds to below 1 mm and dries to 0.5 % moisture | Proposed |
| Technical oxide | 62.5 % Mo, 90 % as MoO3 | Section 6; impurity limits **open** |
| Product state | Solid, 0 to 50 mm, in big bags [S5] | Size range open to the user's need |
| Product limits | D-002; S and P at most 0.1 and 0.05 % | **ASSUMED** from S3 and S8; the standard was not read |
| Geography | Generic, European grid and emission limits | **Open** |
| Electricity | 96 to 243 kWh per t of alloy | **Calculated** from S1 at 60 % Mo |

| Flow | Library entry | State |
|---|---|---|
| Technical molybdenum trioxide | `molybdenum-trioxide`, new in the registry; Tier-0 activity | No process: #1095 |
| Ferrosilicon | `ferrosilicon`, new in the registry; Tier-0 activity | No process |
| Aluminium, lime | `aluminium-1`, `lime-1` | Exist |
| Iron ore, scrap | `iron-ore`, `steel-scrap` in the registry | No process |
| Ferromolybdenum | `ferromolybdenum`, new in the registry | `ferroalloys` stays the lumped mixture that `iron-steel-1` names; the new entry is one alloy of that group with its own Mo content |
| Ferromolybdenum slag | None | **Gap** |
| Refractory lining, ignition mixture | None | **Gap** |

**Model and property gaps.** A batch crucible step with element balance and heat balance; activities of
FeO, MoO2 and SiO2 in the slag; the Fe-Mo-Si liquid; vapour pressure and loss of MoO3; settling of
droplets in a viscous slag. Swinbourne and Arnout,
[doi:10.1080/03719553.2017.1421421](https://doi.org/10.1080/03719553.2017.1421421), model this smelting
thermodynamically; only the abstract was seen. A CALPHAD-type slag and alloy model is the suggested
method, and pure-component enthalpies are enough for the next step.

**Possible benchmark.** The industry association IMOA reports 7.41 kg CO2-eq per kg of ferromolybdenum with about
67 % Mo for 2024, and 8.04 for 2018, from cradle to gate [S11]. It can test a later dataset with the
upstream oxide included. It is a result to compare with, not an input.

**Proposed `coverage.yaml` entry**, without a rank (ADR 0073) and not added in this change:

```yaml
- id: ferromolybdenum
  title: Ferromolybdenum (60 % Mo)
  chemical: ferromolybdenum
  family: iron-steel
  volume: {band: "n/a"}
  relevance: {ghg: n/a}
  variants:
    - {id: silicoaluminothermic, title: "Crucible reduction of technical oxide with ferrosilicon and aluminium"}
    - {id: carbothermic, title: "Electric furnace reduction of technical oxide with carbon"}
  feeds: []
  open_sources: [bref-nfm]
  tier: 2
  covered_by: []
  note: >-
    Not ranked yet (ADR 0073). Issue #1493. processes/ferromolybdenum-1 is a design brief only, so it
    reaches no tier. No open world figure for the alloy was read, so the band stays n/a.
```

## 11. Next deliverable

After a person accepts this brief: **one block flow diagram with a stream table for one 4 t heat**, with
Mo, Fe, Si, Al, Ca and O balances, the dust recycle, and yearly averages. No detailed P&ID, dataset or 3D
work follows from this brief.

**ADR 0035 applies.** The process is a batch on a dedicated train (D-007). The stream table states the
batch size, and a Tier 0 or 1 dataset may use yearly averages without a recipe. A Tier 2 flowsheet needs
`process/recipe.yaml`. Lining repair and cleaning between heats of this alloy count; changeovers to other
alloys do not.

It needs these answers first:

- [ ] Is 60 % Mo accepted, or should the case follow the Tier-0 grade of 65 %?
- [ ] Are D-003 (roasting outside), D-005 (95 % recovery) and D-006 (no fluorspar) accepted?
- [ ] Are 3 000 t/a and 4 t per heat accepted?
- [ ] Can a plant or another open source settle the slag mass and the dust load?

## 12. Sources

All read on 2026-12-27. Facts and numbers are restated in our own form; no text, table or figure is
copied. "Facts only" means that the source is under copyright or its licence was not checked.

| Id | Source | Year, locator | Access and read status | Use | Reuse |
|---|---|---|---|---|---|
| S1 | European Commission JRC, [BREF Non-Ferrous Metals Industries, EUR 28648 EN](https://publications.jrc.ec.europa.eu/repository/bitstream/JRC107041/kjna28648enn.pdf), [doi:10.2760/8224](https://doi.org/10.2760/8224) | 2017; sections 8.1.6 (pp. 801-806), 8.3.3.1.6 (pp. 867-868); Tables 8.10, 8.17, 8.24 to 8.26, 8.44; p. 830 | Open; those parts read in the [Internet Archive copy](https://web.archive.org/web/20210525024410/https://publications.jrc.ec.europa.eu/repository/bitstream/JRC107041/kjna28648enn.pdf) | Route, energy, emissions, slag | Reproduction allowed with acknowledgement. Parts rest on Ullmann, so only facts are used |
| S2 | [Commission Implementing Decision (EU) 2016/1032](https://eur-lex.europa.eu/eli/dec_impl/2016/1032/oj) | 2016; BAT 154 to 162, Table 46 | Open; read in the copy at [INERIS](https://aida.ineris.fr/sites/aida/files/documents-bref/NFM_BATC_CELEX_32016D1032_EN_TXT_Corr.pdf) | Dust limits, slag and dust use | EU legal text; facts only |
| S3 | [RU 2506338 C1](https://patents.google.com/patent/RU2506338C1/en) | 2014; description, examples 1 and 2, table | Open; read in machine translation, table checked against the Russian text | Charge mix, recovery, iron reduction | Patent; facts only, no clearance implied |
| S4 | [US 4 047 942 A](https://patents.google.com/patent/US4047942A/en) | 1977; background and description | Open; read | Typical charge, Si:Al ratio, batch times | As S3 |
| S5 | Kornievskiy et al., [Ferromolybdenum Production according to Silicoaluminthermal Method](https://www.pyrometallurgy.co.za/InfaconXIV/139-Kornievskiy.pdf) | 2015; INFACON XIV, pp. 139-144, charge and analyses p. 143 | Open; read in full | Plant charge, slag, recovery | Facts only |
| S6 | Wei et al., [Energy Consumption and Greenhouse Gas Emissions During Ferromolybdenum Production](https://doi.org/10.1007/s40831-019-00260-8), J. Sustain. Metall. 6, 103-112 | 2020; Tables 1 and 4, pp. 105-108 | Open; article read, supplement not read | Comparison, oxide split | CC BY 4.0 |
| S7 | Suri and Gupta, [Production of Ferromolybdenum from Indian Resources](https://eprints.nmlindia.org/2747/1/71-82.pdf) | 1997; NML Jamshedpur, pp. 78-81, Tables 2 and 3 | Open scan; those pages read. The charge columns of Table 3 were not legible enough to use | Heat of charge, laboratory recovery | Facts only |
| S8 | [US 4 160 661 A](https://patents.google.com/patent/US4160661A/en) | 1979; background, 3 000 kVA example | Open; read in part | Carbothermic comparison | As S3 |
| S9 | [NIST Chemistry WebBook, SRD 69](https://webbook.nist.gov/chemistry/), condensed-phase pages of [MoO3](https://webbook.nist.gov/cgi/cbook.cgi?ID=C1313275&Mask=2), [MoO2](https://webbook.nist.gov/cgi/cbook.cgi?ID=C18868434&Mask=2), [Fe2O3](https://webbook.nist.gov/cgi/cbook.cgi?ID=C1317608&Mask=2), [FeO](https://webbook.nist.gov/cgi/cbook.cgi?ID=C1345251&Mask=2), [SiO2](https://webbook.nist.gov/cgi/cbook.cgi?ID=C14808607&Mask=2), [Al2O3](https://webbook.nist.gov/cgi/cbook.cgi?ID=C1344281&Mask=2), [CaO](https://webbook.nist.gov/cgi/cbook.cgi?ID=C1305788&Mask=2), [Mo](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7439987&Mask=2), [Fe](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7439896&Mask=2) | Values of Chase, 1998 | Open; read | Heat check | Single values as facts |
| S10 | USGS, [Mineral Commodity Summaries 2025, Molybdenum](https://pubs.usgs.gov/periodicals/mcs2025/mcs2025-molybdenum.pdf) | 2025; world mine production, 2024 estimate | Open; read | Scale | US government report; facts only |
| S11 | IMOA, [news item on the 2024 life cycle inventory](https://www.imoa.info/news-events-blog/latest-news-details.php?objectID=786&lang=en) | Table 1 | Open; news item read, the 2024 report was not | Possible benchmark | Facts only |

**Not read.** The Ullmann chapter
[Molybdenum and Molybdenum Compounds](https://doi.org/10.1002/14356007.a16_655.pub2) is the pointer from
the issue. It was not consulted and none of its reaction mixes, heat balances or consumables is used. The
product standards (ISO, ASTM, GOST) are paid documents and were not consulted.
