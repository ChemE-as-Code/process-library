# Copper by heap leaching, solvent extraction and electrowinning: design brief

Issue [#1570](https://github.com/ChemE-as-Code/process-library/issues/1570). This is a design brief only:
no flowsheet, dataset, market or benchmark. A person has not yet accepted it.

How to read the numbers: `[S1]` points to the source table at the end. **Calculated** means arithmetic of
this brief from the cited inputs. **ASSUMED** means an estimate of this brief for a person to confirm.
S1 and S2 are pre-feasibility studies, so their figures are design values and not plant measurements.
Tonnes are metric; `st` is the US short ton that S1 uses. Acid is counted as 100 % H2SO4.

## 1. Decisions

| Id | Decision | Why |
|---|---|---|
| D-001 | Reference case: heap leaching of a crushed copper **oxide** ore with dilute sulfuric acid, then solvent extraction (SX) and electrowinning (EW). Chrysocolla stands for the copper minerals. | Oxide minerals dissolve in acid without an oxidant [S3], so the first balance needs no aeration or bacterial model. Chrysocolla, brochantite and malachite are the most common oxide minerals of the S1 deposit. |
| D-002 | Secondary sulfide ore (chalcocite) is the first variant, not the base case. | It needs ferric iron and oxygen [S3] and dissolves in two stages through covellite, the second one slower [S11]. |
| D-003 | Boundary: from crushed ore stacked on the lined pad to stripped, bundled cathode at the plant gate. | See section 3. Mining and crushing depend on the deposit and are shared with the concentrator route. |
| D-004 | Sulfuric acid is a purchased make-up. No smelter, no acid plant, no anode slimes. | Scope of the issue. EW returns acid, but the gangue consumes more (section 5). |
| D-005 | Basis: 1 t of cathode copper, with 20 000 t/a for equipment scale. **ASSUMED**. | Between the 9 000 t/a of S2 and the first stage of S1 (70 000 st/a, 63 500 t/a). |
| D-006 | `families: [electrolysis]`, as a technology family. | No copper or non-ferrous metals family exists, and adding one changes a schema. This is a stand-in, see section 9. |

## 2. Route comparison

SX-EW made 4.32 Mt of copper in 2022, 20 % of world mine production, and 45 % of United States mine
production [S15].

| Route | Feed and lixiviant | Place in this brief |
|---|---|---|
| Heap leach, SX-EW | Crushed ore on a lined pad, dilute sulfuric acid | **Reference case** |
| Dump leach, SX-EW | Uncrushed low-grade rock, usually without a prepared pad; slower and larger than heaps [S3] | Note: same SX-EW plant, other recovery and seepage |
| In-situ leach, SX-EW | Ore left in the ground | Note: no stacking, but the balance rests on the hydrology of the site |
| Vat or agitated leach | Finer or higher-grade oxide ore; faster, higher recovery, higher operating cost [S3] | Note |
| Chloride-assisted heap leach | Salt and acid added at agglomeration, as in S2 | Note: used here for scale and utilities only, because its solution chemistry differs |
| Concentrate leach (pressure, ammonia, chloride) | Flotation concentrate | Note: another feed and another boundary |
| Smelting and electrorefining | Flotation concentrate | Out of scope: [#777](https://github.com/ChemE-as-Code/process-library/issues/777) |

Primary zinc ([#1169](https://github.com/ChemE-as-Code/process-library/issues/1169)) shares the sulfate
electrowinning step and could share its model. No process folder and no `coverage.yaml` entry covers
copper metal today; `copper-i-chloride-1` consumes it.

## 3. System boundary

| Step | Inside? | Note |
|---|---|---|
| Mining, haulage, waste rock | No | To be linked as an upstream activity |
| Crushing, agglomeration, stacking | No | Reported separately: S2 plans about 1 000 kWh/t Cu for crushing, agglomeration, stacking and heap (**calculated** from its power table; its 0.54 % Cu ore) |
| Pad, liner, irrigation, solution ponds | Yes | Operation inside, construction left out of the first balance |
| SX: extraction, stripping, organic recovery | Yes | Includes crud treatment |
| EW: cells, rectifiers, electrolyte filters and heat exchange, stripping of cathodes | Yes | |
| Residual solution drained from the heap in operation | Yes | Returned to the ponds |
| Heap closure: rinsing, capping, long-term drainage | No, but it must be stated in any result | S1 plans rinsing and capping of the pads and treatment of residual fluids; no quantity for the balance was found |
| Sulfuric acid manufacture, power generation | No | Linked supplies |

A later footprint that omits mining, crushing and closure must not be compared with a cradle-to-gate
copper figure.

## 4. Three coupled circuits

**Leach solution (aqueous, dilute).** Raffinate with make-up acid and water irrigates the heap. The
pregnant leach solution (PLS) drains by gravity to a lined pond and is pumped to extraction, where copper
is exchanged for acid. The raffinate returns to the heap.
Losses: evaporation, solution held in the spent ore, seepage. Bleed: iron, aluminium, magnesium and
sulfate dissolved from the gangue build up until they precipitate in the heap or leave with held
solution or a bleed. The need for and size of a separate bleed are open.

**Organic (closed loop).** A hydroxyoxime extractant in a kerosene-type diluent loads copper from the PLS
and gives it up to the strong acid of the spent electrolyte [S3, S10]. Two extraction stages and one
stripping stage are usual with modern reagents and recover at least 90 % of the copper from the PLS [S3].
Losses: entrainment in raffinate and electrolyte, evaporation, and crud, a stabilised emulsion with
solids at the interface [S4, S10]. Make-up: extractant and diluent. Clay treatment removes degradation
products (**ASSUMED** purpose; the clay consumption is in S1 and S2).

**Electrolyte (aqueous, strong acid).** Spent electrolyte strips the organic, passes filters and heat
exchangers and returns to the cells as rich electrolyte. Copper plates on stainless steel blanks, and
oxygen evolves at lead alloy anodes. Make-up: water, cobalt sulfate against anode corrosion, guar as
smoothing agent [S1]. Bleed: iron and other impurities carried over from the PLS. Iron matters most,
because its cycling between the electrodes lowers the current efficiency [S8]. The bleed goes to the
leach circuit, where its acid and copper are recovered, a reuse the EU conclusions name as BAT [S13].

## 5. Reactions and acid balance

RH is one oxime molecule; `(org)` is the organic phase. Each equation balances in atoms and charge.

| Step | Reaction | H2SO4 per mol Cu |
|---|---|---|
| Leaching, chrysocolla as CuSiO3·2H2O | CuSiO3·2H2O + H2SO4 → CuSO4 + SiO2 + 3 H2O | −1 |
| Extraction | CuSO4 + 2 RH(org) → R2Cu(org) + H2SO4 | +1, to the raffinate |
| Stripping | R2Cu(org) + H2SO4 → CuSO4 + 2 RH(org) | −1, from the electrolyte |
| Cathode | Cu2+ + 2 e− → Cu | |
| Anode | H2O → ½ O2 + 2 H+ + 2 e− | |
| Electrowinning, sum | CuSO4 + H2O → Cu + ½ O2 + H2SO4 | +1, to the electrolyte |
| **Sum of the route** | CuSiO3·2H2O → Cu + ½ O2 + SiO2 + 2 H2O | **0** |

The chrysocolla formula is an idealisation; the mineral has a variable composition. Malachite and tenorite
also need one mol of acid per mol of copper:

- Cu2CO3(OH)2 + 2 H2SO4 → 2 CuSO4 + CO2 + 3 H2O
- CuO + H2SO4 → CuSO4 + H2O

Chalcocite (variant D-002) dissolves in stages, Cu2S + ½ O2 + 2 H+ → CuS + Cu2+ + H2O first [S11]. The
overall limits differ in acid:

- Cu2S + O2 + 2 H2SO4 → 2 CuSO4 + S + 2 H2O, with sulfur left as the element
- Cu2S + 2½ O2 + H2SO4 → 2 CuSO4 + H2O, with sulfur oxidised to sulfate

The second limit makes the route a net acid producer by ½ mol per mol of copper before gangue. The real
split is unknown.

### Why the make-up is set by the gangue

EW forms 98.07 / 63.546 = **1.543 kg H2SO4 per kg Cu** (**calculated**; S1 uses 1.54). The organic
carries this acid equivalent back to the raffinate, where it dissolves the next copper. For an oxide ore the
copper cycle therefore closes at zero net acid. What remains is the acid that gangue consumes (calcite
above all [S3]; clays and iron oxides **ASSUMED**), plus acid lost with held solution and bleeds. The
formula leaves those losses out unless the gross figure of the ore test contains them:

`make-up = gross acid use of the ore − 1.543 × recovered copper`

| Per tonne of copper | Value | Origin |
|---|---|---|
| Copper grade | 0.52 % | S1 life-of-mine average 0.517 %, mixed ore. **ASSUMED** for the oxide case |
| Recovery | 78 % | S1 oxide ore, 77.7 % including its 95 % heap efficiency factor |
| Ore | 246.5 t | **Calculated** |
| Gross acid use | 10.25 kg/t ore, 2.53 t | S1, 20.5 lb/st for leached cap and oxide ore |
| Acid returned by EW | 1.54 t | **Calculated** |
| **Make-up acid** | **0.98 t** (4.0 kg/t ore) | **Calculated** |

Check against S1's mixed ore: 18.5 lb/st gross (9.25 kg/t) and 0.517 % Cu at 75 % recovery give
3.3 kg/t ore net. S1 states 7 lb/st (3.5 kg/t) and 0.9 kg per kg of copper. The method reproduces it
within its rounding.

The formula holds only when the gross acid use covers the leaching reaction itself. For the oxide minerals
that is one mol of acid per mol of copper, so **gross acid use ≥ 1.543 × recovered copper**, and the
make-up cannot be negative. At this limit the gangue consumes nothing and the make-up is zero.

The make-up is a small difference of large numbers, so it is very sensitive to the ore. The table gives it
in t/t Cu:

| Gross acid, kg/t ore | 70 % recovery | 78 % recovery | 85 % recovery |
|---|---|---|---|
| Stoichiometric minimum | 0 (at 5.62 kg/t) | 0 (at 6.26 kg/t) | 0 (at 6.82 kg/t) |
| 5 (**ASSUMED**) | infeasible | infeasible | infeasible |
| 7.5 (**ASSUMED**) | 0.52 | 0.31 | 0.15 |
| 10.25 (S1) | 1.27 | 0.98 | 0.78 |
| 15 (**ASSUMED**) | 2.58 | 2.15 | 1.85 |

(Results and minimum **calculated** at 0.52 % Cu, **ASSUMED** as above. The recoveries of 70 % and 85 % are
**ASSUMED** sensitivity points; 78 % is the S1 oxide figure.)

"Infeasible" means that the ore cannot reach that recovery with that much acid: 5 kg/t dissolves at most
62 % of the copper (**calculated**), even with an inert gangue. It does not mean surplus acid. The oxide
reactions above form no acid, so a gross use below the minimum needs another, acid-generating reaction,
which must then be written into the balance. The oxidation of sulfide sulfur to sulfate is one: it halves the
acid demand of chalcocite in the second limit above. The oxide base case contains no such reaction.
A model must therefore reject inputs below the minimum.

At 78 % recovery, each extra kg of acid per tonne of ore costs 0.25 t/t Cu. S2 forecasts 10 to 19 kg/t
by ore type and year, for its chloride-assisted leach. A calcite-rich ore is unsuitable for acid leaching
[S3].

Electrowinning also consumes 0.28 t of water and releases 0.25 t of oxygen per tonne of copper
(**calculated** from the sum reaction).

## 6. Electrowinning energy

By Faraday's law with two electrons per atom, copper needs 2 F / (3600 × 63.546 g/mol) = 843.5 kAh/t. The
specific energy is 843.5 × cell voltage / current efficiency, in kWh/t.

| Case | Cell voltage | Current efficiency | kWh/t Cu |
|---|---|---|---|
| Thermodynamic floor | 0.89 V, standard potentials (1.23 V for oxygen [S9], 0.34 V for copper [S16]) | 100 % | 751 |
| **Design case** | 2.0 V, typical conventional cell [S9] | 92 % [S1] | **1 834** |
| Low end | 1.9 V [S8] | 92 % | 1 742 |
| High end | 2.3 V [S8] | 92 % | 2 109 |

The copper potential is 0.339 V at 25 °C in S16, rounded here; S9 prints 0.345 V, which would lower the floor
by less than 1 %. S8 gives 1.9 to 2.3 V, with SX-EW plants at the lower
end, and up to 93 to 95 % efficiency after SX. More than half of the design energy covers electrode
overpotentials, the resistance of electrolyte and contacts, and lost current.

Comparison with other figures (all rows are electricity):

| Figure | kWh/t Cu | What it covers |
|---|---|---|
| Calculated design case | 1 834 | Direct current to the cells only |
| S2, EW plant | 1 798 | Whole EW plant, design forecast (16 178 MWh/a over 9 000 t/a) |
| S5, minimum | 2 000 | Electrowinning, general estimate |
| S5, efficient plant | about 2 500 | Electrowinning, general estimate |
| S5, Chile 2004-2008 | 2 880 | Leaching, SX and EW, average |
| **S6, Chile 2024** | **3 847** | Leaching, SX and EW, **reported by operators** (13 848 MJ/t; 10 634 MJ/t in 2010) |

The calculated value is plausible for the cells: it lies below every whole-circuit figure and near the
general minimum. S2 leaves no room for rectifier losses and auxiliaries unless its cells run below 1.96 V at
92 %, so it is optimistic or uses another efficiency. The gap of about 2 000 kWh/t to the Chilean
average is solution pumping, SX, rectifier losses and auxiliaries. It grows as ore grade falls, so a model
must calculate pumping per tonne of ore. No measured cell voltage of a named plant was found in an open
source; the tankhouse surveys are not open.

S1's 1.87 kWh/lb (4 100 kWh/t) is connected power and includes crushing. It is not used as a consumption.

## 7. Proposed basis and open points

| Item | Proposed | Status |
|---|---|---|
| Capacity | 20 000 t/a cathode | **ASSUMED**, open |
| Hours | Leaching 8 760 h/a; SX-EW 96 % of the year, 8 410 h/a [S1] | Proposed |
| Ore | 0.52 % Cu, crushed to 80 % below 19 mm [S1] | Grade **ASSUMED** for the oxide case |
| Recovery | 78 % of total copper | S1 oxide figure; S1 plans 75 % for its mixed ore over three cycles of 180 days |
| Leach cycle | 180 days per lift, one cycle | **ASSUMED** that the recovery is reached in one cycle. S3 gives 60 to 180 days, S2 plans 90 days with chloride |
| Heap | Lift 9.1 m, irrigation 6.1 L/(h·m²), bulk density 1.83 t/m³ [S1] | Proposed |
| PLS | 2.9 g/L Cu | **Calculated** below. S4 gives 1.0 to 2.5 g/L in general, S2 plans 6.0 g/L from two-stage chloride leaching |
| Acid in raffinate from SX | 5 g/L [S1] | Proposed, before make-up acid (**ASSUMED** reading of S1) |
| Acid in irrigation solution | At least 6.5 g/L, or part of the acid added to the ore before leaching | **Calculated** below; dosing scheme **open** |
| SX | Two extraction stages, one stripping stage, 90 % extraction [S3] | Proposed; isotherm open |
| Electrolyte | Rich 45 g/L Cu, spent 35 g/L Cu and 180 g/L H2SO4 [S1] | Proposed |
| Cells | 312 A/m² (29 A/ft²), 92 % current efficiency [S1], 45 to 55 °C [S8] | Proposed |
| Cathode | LME Grade A: at most 65 ppm of the listed impurities, 5 ppm Pb, 15 ppm S [S14] | Target, not a prediction |
| Geography | Generic, arid, with grid power; Arizona or northern Chile are the natural candidates | **Open** |
| Water source | Groundwater, seawater or mine water | **Open**; S2 uses trucked groundwater, and chloride in the source limits its use in EW (below 30 ppm in the cellhouse [S8]) |
| Make-up acid strength | S1 plans 94.5 %; `sulfuric-acid-1` makes 98.5 % | To fix with the supply link |

**Consistency check (calculated).** 20 000 t/a needs 4.93 Mt/a of ore. With 180 days under solution,
2.43 Mt are irrigated at a time, on 14.6 ha. At 6.1 L/(h·m²) this is 890 m³/h, 7.8 Mm³/a or 1.6 m³/t ore.
The solution must then take up 2.57 g/L of copper, which is 2.9 g/L in the PLS at 90 % extraction. This is
compatible with S1, whose design flow of 4 950 m³/h corresponds to 1.5 to 3.1 g/L for its two plant
stages (**calculated**). The gross acid use of 2.53 t per tonne of copper is 6.5 g per litre of this
solution: 4.0 g/L come back through extraction and 2.5 g/L are make-up. Raffinate at 5 g/L alone would
not carry it, so the make-up must raise the irrigation strength or go onto the ore first, as S2 does in
its agglomeration drum. The strip circuit
carries 100 m³ of electrolyte per tonne of copper, and its acid falls from 180 to about 165 g/L. The cells
need about 7 000 m² of cathode area and 4.4 MW of direct current.

**Water.** S1's monthly make-up forecast adds up to 3.9 Mm³/a, about 31 m³/t Cu if it belongs to the full
127 000 t/a (**calculated**; S1 ties it to average full production). S7 reports a consumption of 1.53 m³/s
for hydrometallurgy in Chile in 2024. It also prints 0.119 m³ per tonne of fine copper, which cannot be
right with that flow: it would imply 400 Mt/a of copper. It is probably per tonne of ore. S1's figure is
0.155 m³/t ore on the same basis. The value needs a query to Cochilco before use.

**Reagents.**

| Reagent, per t Cu | S1 | S2 |
|---|---|---|
| Extractant | 1.4 L | 2.4 kg |
| Diluent | 4.2 L | 7.4 kg |
| Clay | 1.6 kg | 1 kg |
| Guar | 0.29 kg | 0.25 kg |
| Cobalt sulfate | 0.42 L of 8 % solution | 3.1 kg |

S1 is converted from US units. The two cobalt figures differ by far more than their form explains, so
cobalt stays open.

**Property model.** The leach, raffinate and electrolyte are concentrated sulfate solutions with
Cu2+, Fe2+, Fe3+, H+, HSO4− and SO4 2−. They need an activity model with sulfate speciation (core#451) for free acid and
conductivity. Extraction needs an isotherm of the chosen oxime, with iron co-extraction. Heap kinetics
need column data: S1 measures and scales columns, but a general rate law was not selected.

## 8. Emissions, wastes and hazards

| Topic | What happens | Control and open data |
|---|---|---|
| Acid mist | Oxygen bubbles burst at the cell surface and carry electrolyte into the air [S1, S9] | Vented covers [S1]; floating balls or foaming agents [S2, S8]; the EU conclusions name surfactants, covers or hoods, and a wet scrubber or demister on the exhaust [S13]. Foaming agents can disturb SX [S8]. No emission factor found. |
| Extractant and diluent loss | Entrained in raffinate and electrolyte, evaporated from settlers, held in crud | Coalescers and electrolyte filters; crud centrifuged and the organic recovered [S4, S13]. The make-up above is the total loss; the split to air, heap and waste is open. |
| Fire | Large settler inventory of combustible diluent | Foam system in S1. Flash point and inventory open. |
| Spent ore | About 246 t per tonne of copper (**calculated**) stays on the pad with acidic solution | Becomes the largest solid waste at closure |
| Drainage | Runoff and leachate continue after closure and may be acidic and carry metals [S4] | Liner, leak detection, collection; rinsing and capping [S1]. Duration and load open. |
| Seepage of PLS and raffinate | Liners can puncture, ponds can overflow in storms [S4] | Liners, leak detection and groundwater monitoring [S4]; an event pond for storms [S1] |
| Lead anode sludge | Lead anodes corrode to lead oxide and sulfate, which collects in the cells. One patent reports 36 to 45 kg (80 to 100 lb) per cell cleaning, without a copper basis [S12]. | S2 classes it as hazardous and sends it to licensed disposal. Rate per tonne of copper open. |
| Lead in the cathode | Anode corrosion contaminates the cathode; limit 5 ppm [S14] | Cobalt sulfate, cell cleaning, steady current [S1; steady current **ASSUMED**] |
| Hydrogen sulfide, arsenic | Not expected from a clean oxide ore, **ASSUMED** | To be checked with an assay; arsenic, cadmium, chromium and selenium can dissolve from copper ores [S3] |

The process has no saleable co-product. The oxygen is vented with the mist.

## 9. Library links, gaps and proposed additions

| Flow | Library entry | State |
|---|---|---|
| Make-up sulfuric acid | `sulfuric-acid-1` | Exists |
| Electricity | Grid electricity of the LCI background | Exists |
| Process water | `water` in the registry | Site supply open |
| Electrolyte cooling | `utility-cooling-tower` | Exists; duty open |
| Lime for neutralisation at closure or bleed | `hydrated-lime-1` | Exists; demand open |
| Copper oxide ore | None | **Gap** |
| Oxime extractant | None | **Gap** |
| SX diluent | `kerosene` is only a stand-in | **Gap** for the grade |
| Cobalt sulfate, guar, bentonite clay | Not linked | **Gap** |
| Lead-calcium-tin anodes, stainless steel blanks | Not linked | **Gap** |
| Lead sludge treatment, spent ore storage | None | **Gap** |

**Overlap in `lci/open/`.** The activity `copper` (`consumables-w7.yaml`) is a global mix of primary and
secondary copper from one published climate figure for 2008. It is not split by route, so a dataset of
this process must not be added to it or used to correct it. The activity `copper-concentrate`
(`metals-alloys.yaml`) covers mining **and** milling to concentrate for the smelter, with ASSUMED
energies. It is not a feed of this route, because leach ore is not milled or floated. This brief changes
neither activity, and existing consumers of copper keep their link.

**Proposed for later, each in its own change:**

1. `chemicals/chemicals.yaml`: copper oxide ore (mixture, copper grade by deposit), a hydroxyoxime
   extractant, an SX diluent grade and a cathode grade under `copper`.
2. `coverage.yaml`: an entry for copper metal with the routes smelting and refining (#777) and SX-EW.
3. `taxonomy/families.yaml` and the schema: a family for non-ferrous metals (ISIC 2420), with a decision
   record. It would also serve zinc (#1169).
4. `lci/`: an open activity for mined and crushed leach ore, separate from `copper-concentrate`.

**Benchmark gaps.** No `benchmarks/` file covers copper. S5 and S6 can bound electricity per tonne, S1 the
net acid. Open and still missing: measured acid use per plant, cell voltage, mist and organic emissions,
and a climate footprint of SX-EW copper alone.

**Model gaps.** A heap step with recovery over time, an SX step with isotherm and entrainment, an EW step
with voltage and current efficiency, sulfate speciation, and iron build-up with its bleed.

## 10. Next deliverable

After a person accepts this brief: a **balanced block flow diagram with a stream table for 1 t of
cathode**. It covers the three circuits with copper, sulfuric acid, water, iron and organic, for the oxide
base case, with gross acid use and recovery as inputs. It needs three answers first:

- [ ] Is the oxide base case accepted, or should the first case be mixed oxide and chalcocite ore?
- [ ] Are the boundary (stacked ore to cathode, closure stated but outside) and 20 000 t/a accepted?
- [ ] Which site sets water, power and acid supply?

No detailed P&ID, dataset or 3D work follows from this brief.

## 11. Sources

All read on 2026-12-27. Facts and numbers are restated in our own form; no text, table or figure is copied.
"Facts only" means that the source is under copyright or its licence was not checked.

| Id | Source | Year, locator | Access and read status | Reuse |
|---|---|---|---|---|
| S1 | M3 Engineering, [Cactus Mine Project, NI 43-101 Pre-Feasibility Study](https://minedocs.com/31/Cactus_PFS_10202025.pdf) | 2025; sections 1.12, 13.5, 13.8, 17.1, 17.2, 20.4; Tables 1-1, 13-18, 13-19, 17-2 to 17-6 | Open; those sections read | Facts only |
| S2 | Ausenco, [Puquios Project, NI 43-101 Pre-feasibility Study](https://caminocorp.com/wp-content/uploads/2025/04/Camino_Puquios_Project_PFS.pdf) | 2025; section 17, Tables 17-1 to 17-3, 20-5, 21-30 | Open; those parts read | Facts only |
| S3 | US EPA, [Technical Resource Document, Vol. 4: Copper, EPA 530-R-94-031, first part](https://archive.epa.gov/epawaste/nonhaz/industrial/special/web/pdf/copper1a.pdf) | 1994; pp. 1-46, 1-61 to 1-65, 1-74 to 1-76 | Open; those pages read | US government report; facts only |
| S4 | US EPA, [same report, second part](https://archive.epa.gov/epawaste/nonhaz/industrial/special/web/pdf/copper1b.pdf) | 1994; pp. 1-54, 1-55, 1-63, 1-64 | Open; those pages read | As S3 |
| S5 | Bleiwas, [USGS Open-File Report 2011-1253](https://pubs.usgs.gov/of/2011/1253/report/OF11-1253.pdf) | 2011; Tables 13 and 14 with notes | Open; those tables read | US government report; facts only |
| S6 | Cochilco, [Consumo energético de la minería del cobre al año 2024](https://www.cochilco.cl/web/download/991/2025/15151/consumo-de-energia-en-la-mineria-del-cobre-actualizacion-ano-2024.pdf) | 2025; section 6.3, pp. 30-33 | Open, Spanish; method and unit consumption read. Survey of 49 operations, 98 % of Chilean output | Reproduction allowed with citation |
| S7 | Cochilco, [Consumo de agua en la minería del cobre, 2024](https://www.cochilco.cl/web/download/991/2025/15091/consumo-de-agua-en-la-mineria-del-cobre-actualizacion-al-ano-2024.pdf) | 2025; PDF pp. 16 and 20 | Open, Spanish; those pages read | Reproduction allowed with citation |
| S8 | Beukes and Badenhorst, [Copper electrowinning: theoretical and practical design](https://www.saimm.co.za/Conferences/Hydro2009/213-240_Beukes.pdf) | 2009; SAIMM Hydrometallurgy Conference, pp. 213-240; cell potential pp. 226-227, practice pp. 232-236 | Open; those sections read | Facts only |
| S9 | [US 7 368 049 B2](https://patents.google.com/patent/US7368049B2/en) | Background section | Open; background read | Patent; facts only, no clearance implied |
| S10 | Greenshields and Tetlow, [US 5 024 821 A](https://patents.google.com/patent/US5024821A/en) | 1991; description | Open; read in part | As S9 |
| S11 | Fisher and Roman, [New Mexico Bureau of Mines Circular 112](https://geoinfo.nmt.edu/publications/monographs/circulars/downloads/112/Circular-112.pdf) | 1971; abstract and introduction | Open; those parts read | Facts only |
| S12 | [US 6 139 705 A](https://patents.google.com/patent/US6139705A/en) | Example on conventional cells | Open; read in part | As S9 |
| S13 | [Commission Implementing Decision (EU) 2016/1032](https://eur-lex.europa.eu/eli/dec_impl/2016/1032/oj) | 2016; BAT 34, 50 and 53 | Open; read in the copy at [INERIS](https://aida.ineris.fr/sites/aida/files/documents-bref/NFM_BATC_CELEX_32016D1032_EN_TXT_Corr.pdf) | EU legal text; facts only |
| S14 | London Metal Exchange, [Copper Grade A composition](https://www.lme.com/-/media/Files/Physical-services/Brands/Chemical-composition/Chemical-composition-Copper.pdf) | Table for BS EN 1978:2022, Cu-CATH-1 | Open; read. The standard itself was not consulted | Facts only |
| S15 | USGS, [2022 Minerals Yearbook, Copper](https://pubs.usgs.gov/myb/vol1/2022/myb1-2022-copper.pdf) | Advance release, May 2026; production text | Open; those passages read | US government report; facts only |
| S16 | Bratsch, [Standard Electrode Potentials and Temperature Coefficients in Water at 298.15 K](https://srd.nist.gov/JPCRD/jpcrd355.pdf), J. Phys. Chem. Ref. Data 18(1), 1-21, [doi:10.1063/1.555839](https://doi.org/10.1063/1.555839) | 1989; Table 1, p. 11, Cu2+/Cu (c) | Open copy at NIST; that entry read | Facts only |

**Not read.** The EU reference document for non-ferrous metals (JRC107041, 2017) could not be downloaded on
that date, so only its legal conclusions (S13) are used. The Ullmann chapters
[Copper](https://doi.org/10.1002/14356007.a07_471) and
[Liquid-Solid Extraction](https://doi.org/10.1002/14356007.b03_07.pub2) are pointers from the issue. They
are licensed, were not consulted, and none of their values is used.
