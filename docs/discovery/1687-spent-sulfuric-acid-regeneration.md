# Regenerated sulfuric acid from spent acid · defined brief for #1687

**Recommendation: start with one case, spent alkylation acid burnt to sulfur dioxide in a gas-fired
furnace and turned back into 98.5 wt% acid in a contact plant.** Reconcentration by evaporation is a
different process for cleaner acid, and should be a separate later case.

This is a discovery brief for [issue #1687](https://github.com/ChemE-as-Code/process-library/issues/1687)
(P3, parents [#306](https://github.com/ChemE-as-Code/process-library/issues/306) and
[#174](https://github.com/ChemE-as-Code/process-library/issues/174)). It reserves no process ID.
Maturity and review are not assessed, and nothing here is an approved design. Numbers marked [n] come
from the source register at the end. ASSUMED marks our own choices; "calculated" marks our own arithmetic.
All tonnes are metric, and "t acid" means a tonne counted as 100 % H2SO4.

## Route choice

| | Reconcentration | Thermal decomposition and contact plant |
|---|---|---|
| What happens | Water is boiled off; the acid stays acid | The acid is split to SO2 at about 1000 °C [2], cleaned, oxidised to SO3 and absorbed again |
| Removes | Water and volatile organics. Salts and heavy organics stay | Everything that burns; ammonium leaves as nitrogen; ash is washed out |
| Main energy | Steam: about 0.92 GJ per t acid from 76 to 92 wt% (calculated from [3]) | Fuel: about 2.5 GJ per t acid, plus the heat of the organics (calculated below) |
| Product | Limited by the acid's boiling behaviour; [3] stops at 88–94 wt%, or 94–97 wt% with a further stage | Fresh-acid quality at 98.5 wt% |
| Needs | Acid-resistant evaporator (tantalum tubes in [3]), vacuum, vapour condensation | Furnace, boiler, wet gas cleaning, converter, absorbers |

**The impurity decides, not the strength.** Clean but diluted acid should be evaporated. Acid that carries
tar or ammonium salt has to be decomposed.

| Spent acid | Typical trouble | Suitable route |
|---|---|---|
| Alkylation | Dissolved hydrocarbon polymer and water | Decomposition |
| Methyl methacrylate | Mostly ammonium hydrogen sulfate | Decomposition |
| Drying of gases with methyl chloride or dimethyl ether | Dissolved organics | Decomposition; stripping first is worth testing |
| Nitration of aromatics | Water, nitrogen oxides, some nitroaromatics | Reconcentration, usually inside the nitration plant |
| Chlorine drying | Water, little else | Reconcentration |
| Titanium dioxide, sulfate route | Dilute acid with iron(II) sulfate | Reconcentration with salt removal; the salt itself can be decomposed. Separate brief |

The troubles listed come from the issue, the library files below and [1, 3]. The route column is our judgement.

**Why alkylation acid first**

- It is the plain case: acid, water and hydrocarbon, and we ASSUME no nitrogen and almost no salt.
- The library has no other way to close this acid loop. Nitration plants already close theirs.
- A patent gives a full feed composition [1], and US rules name alkylation acid as a feed of contact plants [6].
- The same front end can later take the other acids that need decomposition.

**Variants, not balanced here**

- *Oxygen enrichment:* smaller gas flow and less fuel. A sensitivity is given below.
- *Wet-gas plant:* the furnace gas goes to the converter without washing or drying [5].
- *Oxidising the organics without splitting the acid:* in the gas [1], or in the liquid over a vanadium
  catalyst [8]. Lower fuel demand on paper; no operating plant was found in the sources read.
- *Coke-bed kiln and fluidised bed:* for residues and metal sulfates; known here only from the issue.

## Reference case

| Item | Value | Status |
|---|---|---|
| Spent acid | 89 wt% H2SO4, 4 wt% water, 7 wt% hydrocarbon written as C26H48 | illustrative composition in [1, Table 1]; an older patent gives about 80–90 % acid [7] |
| Salts and ash | none in the balance | ASSUMED; iron from corrosion is expected, amount open |
| Feed state | Liquid, 25 °C, atmospheric pressure | ASSUMED |
| Capacity | 300 t/d, 12.5 t/h, 100 kt/a of acid | ASSUMED. It matches about 30,000 barrels of alkylate per day, at about 10 kg acid per barrel [4, p. 33] |
| Operating hours | 8,000 h/a | ASSUMED, as in `sulfuric-acid-1` |
| Product | 98.5 wt% H2SO4, liquid, 40 °C | ASSUMED, same as `sulfuric-acid-1`; limits on iron, colour and carbon are open |
| Geography | US regional plant serving several refineries | ASSUMED; [4, p. 33] says hydrogen fluoride is the preferred alkylation catalyst in Europe |
| Emission limits | 2 kg SO2 and 0.075 kg acid mist per t acid | US new-source limits [6] |

### Boundary

| | Proposed limit |
|---|---|
| Start | Spent acid in the plant's feed tank |
| Inside | Atomising and furnace, air preheater, waste-heat boiler, wet gas cleaning, drying tower, blower, double-absorption converter, absorbers, acid coolers |
| End | 98.5 wt% acid to storage; cleaned tail gas at the stack |
| Other feeds | Natural gas, air, process water, electricity, boiler feed water, cooling water |
| Leaving | Weak acid from gas cleaning, exported steam |
| Outside | The alkylation unit, transport of both acids, storage and loading, weak-acid treatment |

## Overlap with the library

Files read on 2026-12-28.

| Entry | What it has | What it means here |
|---|---|---|
| [sulfuric-acid-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/sulfuric-acid-1) | Contact plant fed by burning sulfur; its DESIGN.md rejects spent acid as a feed of that case | Reuse the converter and absorber model from the drying tower on. Do not reuse the furnace or steam figures: burning sulfur gives heat, splitting acid takes it |
| [methyl-methacrylate-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/methyl-methacrylate-1) (#477) | Its own furnace, gas cleaning and contact plant; 26.1 t/h of spent acid in, 18.7 t/h of acid out, 2.85 t/h of methane | A standalone plant could replace blocks F-501 to V-502, but only with that feed composition and nitrogen chemistry added |
| [nitrobenzene-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/nitrobenzene-1) | Vacuum flash from 68.6 to 70.8 wt%, driven mainly by the heat of nitration | Leave it there. A separate plant would lose that free heat. Same for the loops in `tdi-1` and `chloronitrobenzenes-1` |
| `chloromethane-1`, `bromomethane-1` | About 80 and 90 wt% acid with dissolved organics, sent out | Future feeds of this case. Halogen must be checked first |
| `chlor-alkali-1`, `chlorine-from-hcl-1` | About 75 and 78 wt% acid from chlorine drying, sent out | Feeds for a reconcentration case, not this one |
| `spent-sulfuric-acid` in `lci/mappings.yaml` | Spent acid leaves burden-free (cut-off); whoever regenerates it carries the treatment | Fits this boundary |
| [Pickling acid brief (#1599)](1599-pickling-acid-regeneration.md) | Hydrochloric acid case; sulfuric liquor left for later | Iron(II) sulfate crystallisation stays there. This issue starts where a spent acid or a metal sulfate goes to evaporation or decomposition |

`coverage.yaml` has no entry for regenerated acid. Neighbouring issues are alkylation
([#1275](https://github.com/ChemE-as-Code/process-library/issues/1275)), titanium dioxide
([#463](https://github.com/ChemE-as-Code/process-library/issues/463)) and sulfur dioxide supply
([#1249](https://github.com/ChemE-as-Code/process-library/issues/1249)).

**Avoiding double counting**

1. Regenerate the acid in one place only: inside the user's plant, or in the standalone plant.
2. Spent acid arrives burden-free. Fuel, all carbon dioxide from its organics, and the weak acid count here, once.
3. The user takes regenerated acid at this plant's burden. Only the sulfur lost is bought as fresh acid.
4. The substitution build credits spent acid as avoided fresh acid. Do not use that credit together with this process.

## Balance per tonne of acid

### Assumptions

| Quantity | Value | Status |
|---|---|---|
| Furnace outlet | 1000 °C, 2 mol% O2 in the wet gas | the conventional case in [2, Table I] |
| Air preheat | 400 °C, against the gas leaving the furnace | ASSUMED; [2] uses 677 °C |
| Heat loss | 5 % of the lower heating value of fuel and organics | ASSUMED |
| Sulfur leaving the furnace as SO3 | 2 %, all washed out as weak acid | ASSUMED; [2] gives 0.2 SO3 to 11.1 SO2, or 1.8 % |
| SO2 conversion | 99.7 % overall | as `sulfuric-acid-1`; [5, PDF p. 5] calls it achievable with double absorption |
| Acid mist in the tail gas | 0.075 kg | ASSUMED equal to the limit in [6] |
| Converter inlet | 1 mol O2 per mol SO2 | ASSUMED, as `methyl-methacrylate-1` |
| Gas to the drying tower | 40 °C, 95 kPa, saturated, water at 7.385 kPa | ASSUMED, as `methyl-methacrylate-1` |
| Air | Dry, 20.95 mol% O2, rest counted as N2 | simplification, see below |
| Fuel | Pure methane | simplification |
| SO2 dissolved in the weak acid | none: stripped back into the gas | ASSUMED |

Atomic masses: H 1.008, C 12.011, N 14.007, O 15.999, S 32.06.

### Reactions

```text
H2SO4           -> SO2 + H2O + 1/2 O2        98 % of the acid
H2SO4           -> SO3 + H2O                  2 % of the acid
C26H48 + 38 O2  -> 26 CO2 + 24 H2O
CH4 + 2 O2      -> CO2 + 2 H2O
SO2 + 1/2 O2    -> SO3                       converter
SO3 + H2O       -> H2SO4                     absorbers
```

### Sulfur first, worked back from the product

```text
Acid produced        1000 / 98.072                        = 10.1966 kmol
Acid mist            0.075 / 98.072                       =  0.0008 kmol
SO2 to the converter (10.1966 + 0.0008) / 0.997           = 10.2280 kmol
Acid fed             10.2280 / 0.98                       = 10.4368 kmol = 1023.56 kg
Spent acid           1023.56 / 0.89                       = 1150.06 kg
  with water 46.00 kg (2.5536 kmol) and C26H48 80.50 kg (0.22321 kmol)
```

| Sulfur (kg) | In | Out |
|---|---:|---:|
| Spent acid | 334.603 | |
| Product acid | | 326.903 |
| Weak acid from gas cleaning | | 6.692 |
| SO2 to stack | | 0.984 |
| Acid mist | | 0.025 |
| **Total** | **334.603** | **334.603** |

**97.7 % of the sulfur comes back as product.** Nearly all of the loss is weak acid. Returning that acid to
the furnace would recover it, but the furnace must then boil its water.

### Oxygen and furnace gas

| Oxygen (kg) | |
|---|---:|
| To burn the hydrocarbon, 38 × 0.22321 kmol | 271.4 |
| To burn the methane, 2 × 3.0906 kmol | 197.8 |
| Released by the acid, ½ × 10.2280 kmol | −163.6 |
| **Net demand** | **305.6** |
| Supplied in 54.012 kmol of furnace air | 362.1 |
| Left in the furnace gas | 56.5 |

| Furnace gas | kmol | kg |
|---|---:|---:|
| SO2 | 10.2280 | 655.19 |
| SO3 | 0.2087 | 16.71 |
| CO2 | 8.8940 | 391.42 |
| H2O | 24.5286 | 441.88 |
| O2 | 1.7665 | 56.52 |
| N2 | 42.6968 | 1196.11 |
| **Total** | **88.3227** | **2757.83** |

The furnace takes in 1150.06 + 49.58 + 1558.19 = 2757.83 kg, so it closes. Dry gas holds 16.0 % SO2. Converter
air dilutes it to 9.8 %.

### Whole plant

| In | kg | Out | kg |
|---|---:|---|---:|
| Spent acid | 1150.06 | Product: 1000 kg acid and 15.23 kg water | 1015.23 |
| Methane | 49.58 | Weak acid, counted as H2SO4 | 20.47 |
| Furnace air | 1558.19 | Water with the weak acid | 341.57 |
| Converter air | 1165.18 | Tail gas: N2 2090.54, CO2 391.42, O2 164.13, SO2 1.97 | 2648.05 |
| Process water to absorbers | 102.38 | Acid mist | 0.08 |
| **Total** | **4025.39** | **Total** | **4025.39** |

| Check | In (kg) | Out (kg) | Gap |
|---|---|---|---:|
| Water | free 46.00 + from acid 188.02 + from C26H48 96.51 + from CH4 111.36 + process 102.38 = **544.26** | bound in product and mist 183.71 + free in product 15.23 + bound in weak acid 3.76 + weak-acid water 341.57 = **544.26** | < 0.01 % |
| Carbon | hydrocarbon 69.70 + methane 37.12 = **106.83** | in CO2 **106.83** | < 0.01 % |

Sums use unrounded values, so a last digit can differ by 0.01. Closure shows that the arithmetic is
consistent. It does not test the assumptions.

**Water in the drying tower.** Gas at 40 °C brings 96.6 kg of water, and the absorbers can use 198.9 kg. The
balance therefore holds until the washed gas reaches about 52 °C.

**Air moisture is left out.** At 25 °C and 60 % humidity it would add about 19 kg of water to the weak acid and
14 kg to the drying acid. Process water would fall by the same 14 kg.

## Heat and fuel

The furnace is treated as one adiabatic box with a heat loss. Reference state is 25 °C.

| Heat needed (GJ per t acid) | | Heat supplied (GJ per t acid) | |
|---|---:|---|---:|
| Splitting liquid acid to SO2, O2 and steam | 2.82 | Hydrocarbon in the spent acid | 3.42 |
| Splitting 2 % of the acid to SO3 only | 0.04 | Preheated air | 0.61 |
| Evaporating the free water | 0.11 | **Methane** | **2.48** |
| Heating the gas to 1000 °C | 3.24 | | |
| Heat loss | 0.29 | | |
| **Total** | **6.50** | **Total** | **6.50** |

**Fuel: 49.6 kg of methane per t acid, 2.48 GJ (lower heating value), or 8.6 MW at 12.5 t/h.** The
hydrocarbon in the feed gives more heat than the fuel does.

To repeat it, use these values. Heats of formation at 25 °C are in MJ/kmol: H2SO4 liquid −814.0, H2O liquid −285.8
[10]; H2O gas −241.8, SO2 −296.8, SO3 −395.8, CO2 −393.5, CH4 −74.6 [11].

| Heat content above 25 °C (MJ/kmol) [11] | SO2 | SO3 | CO2 | H2O | O2 | N2 |
|---|---:|---:|---:|---:|---:|---:|
| At 1000 °C | 49.53 | 68.13 | 48.57 | 37.78 | 32.36 | 30.57 |
| At 400 °C | | | | | 11.62 | 11.12 |

The hydrocarbon releases 45.36 MJ/kg (19,500 Btu/lb assumed in [1]). We take this as the higher heating value,
which gives 15,303 MJ/kmol with the water as vapour. Methane and air are then the two unknowns of two equations: the
heat balance, and 2 mol% O2 in the outlet gas.

**The heat of mixing acid and water is left out.** From [9, p. 2-58] it lies between 0.07 and 0.29 GJ per t acid for
this feed. It would raise the fuel by that much or slightly more.

### What moves the fuel

| Change from the base case | Methane (kg/t acid) | SO2 in dry furnace gas (%) |
|---|---:|---:|
| **Base case** | **49.6** | **16.0** |
| Air not preheated | 75.6 | 12.9 |
| Air at 677 °C | 36.5 | 18.3 |
| Air with 30 % O2, at 400 °C | 39.8 | 24.0 |
| Heat loss 0 % | 40.7 | 17.5 |
| Heat loss 10 % | 60.0 | 14.6 |
| Outlet at 1050 °C | 55.9 | 15.1 |
| Feed 89 / 7 / 4 (acid / water / hydrocarbon) | 84.8 | 15.3 |
| Feed 80 / 13 / 7 | 60.0 | 13.6 |
| Feed 70 / 29 / 1 | 164.1 | 10.2 |

- **Organics are fuel.** Three points less hydrocarbon raises the methane by about 70 %.
- **Water is expensive.** Acid near 70 wt% should be concentrated before the furnace, ideally with waste heat.
- **Cross-check:** `methyl-methacrylate-1` calculates 152 kg of methane per t acid (7.6 GJ) for a wetter, salt-rich
  feed and cold air. That is the same order as our 70 wt% case. It is also a calculation, not plant data.

**Steam.** Cooling the furnace gas to 350 °C gives 2.26 GJ. The air preheater takes 0.61 GJ, so about 1.65 GJ is left
for a boiler. Oxidising SO2 adds about 1.0 GJ in the contact plant, part of which reheats gas. No steam credit is
claimed yet.

**Reconcentration for comparison.** One worked example takes 3.4 t/h of 76 wt% acid to 2.777 t/h of 92 wt% acid at
45 mbar with 1.2 t/h of steam at 195 °C [3, Example 1].

- Steam is 1.2 / (2.777 × 0.92) = 0.47 t per t acid. At an ASSUMED 1.96 GJ/t of condensing heat this is 0.92 GJ.
- The acid out is 1.1 % less than the acid in, so the example does not close exactly.
- For weaker acid, a simulation from 20 to 68 wt% needed 14 MW with three effects in counter-current, against
  24 MW with one [12]. Staging matters most for weak acid.

## Emissions

| Emission per t acid | Case value | Comment |
|---|---:|---|
| SO2 | 1.97 kg, about 350 ppm in dry tail gas | Just under the 2 kg limit [6]; no margin. Plan a tail-gas scrubber or a better last bed |
| Acid mist | 0.075 kg | Set at the limit. EPA lists 0.28–0.40 lb per short ton (0.14–0.20 kg/t) for controlled spent-acid plants, quality rating E [5, Table 8.10-3], so better mist filters are needed |
| CO2 | 391 kg | 255 kg from the spent acid's organics, 136 kg from methane; all treated as fossil |
| NOx | open | No absolute figure found. In one simulation, 36 % O2 in the air with 1 % O2 at the outlet cut NOx to 0.38 of the base [2, Table I] |
| Weak acid | 362 kg at about 5.7 wt% | Also carries iron and ash. Treatment is outside the boundary |

The kg column of the EPA mist table prints 0.014 where the lb column gives 0.14. We use the lb column.

## Hazards and materials

- **Hot SO2 and SO3.** Toxic gas at the furnace, boiler and blower. Run the furnace and cleaning section under
  slight suction, with gas detection.
- **Acid dew point.** Any surface below it corrodes quickly. Boiler tubes, ducts and the air preheater are the weak
  spots, so wall temperature must be controlled.
- **Wet gas cleaning.** Hot, dilute acid attacks steel. Expect lined, plastic or graphite equipment.
- **Spent acid.** It is corrosive and can release light hydrocarbons and SO2 in storage. Tanks need vapour control.
  Mixing with water or caustic is violent.
- **Furnace trips.** Loss of flame leaves unburnt hydrocarbon and acid mist. Interlock acid feed with flame and temperature.
- **Too little oxygen** leaves carbon monoxide, soot and possibly elemental sulfur, which foul the cleaning section.
- **Oxygen enrichment** needs its own burner and materials review.

These points are engineering judgement for the later hazard study, not sourced findings.

## Weakest numbers

1. **Feed composition.** It is an illustration from one patent, not a plant analysis, and it sets the fuel.
2. **Heat loss and air preheat.** Both ASSUMED. No loss with air at 677 °C needs 30 kg/t of
   methane; 10 % loss with cold air needs 93 kg/t.
3. **SO3 leaving the furnace.** At 5 % instead of 2 %, spent acid rises from 1,150 to 1,186 kg/t and the loss more than doubles.
4. **SO2 slip.** 99.7 % leaves no room under the limit.
5. **Product quality.** Nothing sourced on carbon, iron or colour after regeneration.
6. **No plant data.** No measured fuel, power or steam figure for a regeneration plant was found in an open source.

## Open questions

- What do real spent alkylation acids contain: water, hydrocarbon, iron, sodium?
- Is the heat of combustion in [1] a higher or a lower value?
- Is weak acid returned to the furnace, neutralised, or sold?
- Is lost sulfur made up with fresh acid, or by burning refinery hydrogen sulfide or sulfur in the same furnace?
- How much power do the blower, pumps and mist precipitators use?
- Can the furnace accept halogen-bearing acid from `chloromethane-1` or `bromomethane-1`?
- Does an inventory of regenerated acid belong in the sulfuric acid market mix, and with what share?

## Simulation basis to collect

| Topic | Needed | Starting point here |
|---|---|---|
| Feed and product | Measured spent-acid analyses; limits for returned acid | 89 / 4 / 7 wt%; 98.5 wt% |
| Reactions | SO2/SO3 split with temperature, O2 and time; soot and NOx formation | the six reactions above |
| Furnace | Droplet size, residence time, burner arrangement, pressure | 1000 °C, 2 mol% O2 wet, near atmospheric; no catalyst |
| Converter | Bed temperatures, catalyst volume and life for about 9.8 % SO2 with CO2 present | the four-bed model of `sulfuric-acid-1` |
| Separation order | Boiler, quench and scrubber, gas cooler, mist precipitator, drying tower, converter, two absorbers | weak-acid recycle open |
| Properties | H2SO4–H2O with SO3 (electrolyte model), vapour pressure and heat of mixing; SO2 solubility in weak acid; gases as ideal | enthalpies above; heats of formation of H2SO4 with water in [9] |
| Utilities | Metered fuel, power, cooling, boiler feed water, steam export | fuel only, calculated |
| Wastes | Weak-acid analysis and treatment; spent vanadium catalyst | 362 kg/t of 5.7 wt% acid |

## Next deliverable

**One block flow diagram of the alkylation-acid case, from feed tank to 98.5 wt% acid and stack,** with every stream
of the balance above numbered and the weak-acid return shown as an option. Do it after a reviewer accepts this brief.
A reconcentration brief, an inventory and a balanced flowsheet are separate later decisions.

## Issue checklist

| Item in #1687 | Where, or still open |
|---|---|
| Check existing entries and choose a boundary | Overlap; Reference case |
| Review references with edition, access and reuse limits | Source register; the encyclopedia chapters were not opened |
| Compare routes and reusable operations | Route choice; Overlap |
| Define basis, feed, product, geography, boundary | Reference case |
| Select the next deliverable, name gaps | Next deliverable; Weakest numbers; Open questions |
| Review and accept; update project fields | **Open**, for the maintainers |
| Simulation basis | Partly filled; the table above names what is missing |

## Source register

All sources were read on 2026-12-28. Only facts are used; no text, table or figure is copied. Public access to a patent
does not mean a licence to operate.

Source 8 is used for description only; the others supply numbers.

1. [US 4,376,107 A](https://patents.google.com/patent/US4376107A/en) (1983), Table 1 and the operating description. Read in
   part. US patent publication. The composition serves a different process there: oxidation at 750 °C without splitting the acid.
2. [US 4,490,347 A](https://patents.google.com/patent/US4490347A/en) (1984), description and Table I, checked on the page
   scan. Computer simulation of methyl methacrylate spent acid, not measurement. US patent publication.
3. [US 4,663,490 A](https://patents.google.com/patent/US4663490A/en) (1987), description and Example 1. Nitration spent acid.
   Example 1 is that patent's comparison example; it later clogged with dinitrotoluene. Read in part. US patent publication.
4. US Geological Survey, [The Materials Flow of Sulfur](https://pubs.usgs.gov/of/2002/of02-298/of02-298.pdf), Open-File Report
   02-298 (2002), PDF pp. 33 and 50. US government work. Its figures are about 20 years old or more.
5. US EPA, [AP-42 section 8.10, Sulfuric Acid](https://www.epa.gov/sites/production/files/2020-09/documents/8.10_sulfuric_acid.pdf)
   (1993, reformatted 1995). Full section read. US government work. Emission factors rated E, the lowest grade.
6. US Code of Federal Regulations, [40 CFR part 60 subpart H](https://www.ecfr.gov/current/title-40/chapter-I/subchapter-C/part-60/subpart-H),
   §§ 60.81–60.83, read in the Cornell Legal Information Institute copy. US government work. State rules may be stricter.
7. [US 2,417,386 A](https://patents.google.com/patent/US2417386A/en) (1947), description. Machine-read text with scanning errors.
   US patent publication.
8. [US 7,344,692 B2](https://patents.google.com/patent/US7344692B2/en) (2008), description. Read in part. US patent publication.
9. Wagman et al., [NBS tables of chemical thermodynamic properties](https://srd.nist.gov/JPCRD/jpcrdS2Vol11.pdf), J. Phys. Chem.
   Ref. Data 11, Suppl. 2 (1982), p. 2-58, heats of formation of H2SO4 with water. Used only to bound the heat of mixing.
   Reuse terms not checked; single facts only.
10. [`chemicals`](https://github.com/CalebBell/chemicals) Python package, MIT licence: heats of formation of liquid H2SO4 and water.
11. [Cantera](https://cantera.org), file `nasa_gas.yaml`, BSD 3-clause licence: gas enthalpies from NASA polynomials.
12. Várnai et al. (2021), Period. Polytech. Chem. Eng. 65(2), 243–250,
    [article page](https://pp.bme.hu/ch/article/view/15679). CC BY; simulation study. Read in part.

**Leads from the issue, not opened, no values used**

- Ullmann's Encyclopedia, [Sulfuric Acid and Sulfur Trioxide](https://doi.org/10.1002/14356007.a25_635.pub2), section 4.3, and
  [Sulfur Dioxide](https://doi.org/10.1002/14356007.a25_569), section 5.6. Licensed.
