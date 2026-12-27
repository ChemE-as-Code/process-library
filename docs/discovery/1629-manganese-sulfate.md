# Manganese sulfate · defined brief for #1629

**Recommendation: model feed-grade manganese(II) sulfate monohydrate from manganese dioxide ore,
by reduction to MnO, sulfuric acid leaching and hot evaporative crystallisation.** Dioxide ore does
not dissolve in sulfuric acid without a reductant, so the kiln and its oxygen-free cooler define
the route. Carbonate ore skips the kiln but depends on a scarcer ore. By-product sulfate from
organic oxidations depends on another plant's output. This P3 proposal (parents #306 and #174)
reserves no process ID and claims no maturity, review or design approval.

Numbers marked [n] come from the source register at the end. ASSUMED marks our own choices.
Numbers without either mark are calculated on this page.

## Proposed basis

| Item | Proposal | Status |
|---|---|---|
| Functional unit | 1 t MnSO4·H2O contained in dry product at the plant gate | proposed |
| Grade | EU feed additive 3b503: powder with at least 95 % monohydrate and 31 % Mn [1] | sourced |
| Capacity | 10 kt/a over 8000 h/a, so 1.25 t/h | ASSUMED; no plant benchmark found |
| Geography | European Union, imported oxide ore | ASSUMED; site and ore origin open |
| Ore | 78 % MnO2, 22 % other solids, dry | ASSUMED; taken from `potassium-permanganate-1` |
| Reductant | solid carbon, counted as pure C | ASSUMED; coal, oil and gas are alternatives |
| Acid | 98.5 % H2SO4 | matches `sulfuric-acid-1` |

**The manganese limit is the stricter one.** Pure monohydrate holds 32.51 % Mn. Product at exactly
95 % purity, with no other manganese, holds 30.88 % and would fail. It needs 95.4 % to reach 31 %.

**Fertiliser use.** The EU rule for a solid micronutrient salt asks for 10 % water-soluble
micronutrient [2], which the monohydrate exceeds. It limits contaminants per kg of micronutrient:
arsenic 1000, cadmium 200, lead 600, mercury 100 and nickel 2000 mg/kg [2]. Whether one plant
design meets the feed and fertiliser limits depends on an ore assay that is still missing.

## Route comparison

| Route | For | Against | Decision |
|---|---|---|---|
| Oxide ore, reduction to MnO, acid leach | uses the common ore type; solid carbon, oil or gas can be the reductant | kiln, off-gas, protected cooling | **reference** |
| Oxide ore, SO2 in the acid leach [3] | no kiln; SO2 supplies the sulfate | needs an SO2 supply and tail-gas control | alternative to test later |
| Oxide ore, sulfur roasting [4] | reported as industrial in China; 95.2 % Mn extracted in the laboratory at 450 °C and 30 min | forms some MnS; SO2 to recover | alternative to test later |
| Carbonate ore, direct acid leach [3, 4] | Mn is already divalent; no reductant | limited ore supply [4]; releases CO2 | variant |
| By-product of aniline oxidation to quinone | uses manganese already spent as oxidant | tied to hydroquinone demand; iron contamination | coupled-product case, not a reference |

The by-product route deserves a check whenever a hydroquinone plant is modelled. Its ideal reaction,
`2 C6H5NH2 + 4 MnO2 + 5 H2SO4 -> 2 C6H4O2 + 4 MnSO4 + (NH4)2SO4 + 4 H2O`, gives 3.07 t of
monohydrate per tonne of hydroquinone at full yield. One patent says the route needs a market for
that sulfate to be commercial [5]. Another reports ferrous sulfate in it and limited uses [6]. We
found no current producer or volume.

**Other salts are variants after the leach, not separate front ends:**

- **Carbonate:** `MnSO4 + 2 NH4HCO3 -> MnCO3 + (NH4)2SO4 + CO2 + H2O`. This avoids alkali metals
  but creates an ammonium sulfate stream.
- **Chloride:** `MnO2 + 4 HCl -> MnCl2 + Cl2 + 2 H2O` releases one mole of chlorine per mole of
  product. `MnO + 2 HCl -> MnCl2 + H2O` avoids it, so the shared kiln favours the second.
- **Nitrate:** `MnO + 2 HNO3 -> Mn(NO3)2 + H2O`. Its thermal stability needs its own hazard review.

## Boundary

**Inside:** ore drying and grinding; reduction; cooling without air; leaching; iron and heavy-metal
removal; filtration and washing; evaporation and crystallisation; centrifuging; drying; mother-liquor
recycle and bleed; kiln off-gas and dust treatment; residue and sludge handling to the gate.
**Outside:** mining and ore transport, acid production, landfill operation, packing and use.

**Hand-over to battery-grade manganese dioxide (#1628): purified sulfate solution, not dry crystals.**
Electrolytic dioxide plants make a sulfate solution from reduced ore and return spent acid
electrolyte to the leach [7]. Drying the salt and dissolving it again would waste the
evaporation heat below. The hand-over point is therefore after solution purification. The spent acid
return, its extra purity limits and the electrolysis belong to #1628. High-purity sulfate for
cathode materials needs calcium and magnesium removal and repeated crystallisation [3]; it is
outside this grade.

## Overlap with the library

- **Coverage.** [coverage.yaml](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml)
  has no manganese sulfate, chloride, carbonate or monoxide entry. The chemicals registry holds
  manganese dioxide and permanganate, so MnO and the salts would need new entries later.
- **[potassium-permanganate-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/potassium-permanganate-1)
  (#146)** starts from the same ore. Its roaster oxidises Mn with air and KOH; ours reduces it. Share
  the ore definition and grinding, not the kiln.
- **[sulfuric-acid-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/sulfuric-acid-1)**
  can supply the acid: 18 t/d at our capacity, about 2 % of its 1000 t/d.
- **[ammonium-sulfate-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ammonium-sulfate-1)**
  is a possible pattern for evaporation, centrifuging and drying, with different solubility data.

| Related issue (scope as given in #1629) | Proposed split |
|---|---|
| #783, ore | supplies the ore; owns mining and concentration |
| #1077, alloys | separate metallurgical route |
| #1112, battery cathode materials | consumer of high-purity sulfate |
| #1546, dithiocarbamate fungicides | consumer; its sulfate specification is open |
| #1628, battery-grade manganese dioxide | takes purified solution; may reuse the kiln and leach |

The related issues were not opened for this brief; a maintainer should confirm these splits.

## Reactions and balance

```text
Reduction   2 MnO2 + C  -> 2 MnO + CO2
Leach       MnO + H2SO4 -> MnSO4 + H2O
Crystals    MnSO4 + H2O -> MnSO4·H2O
Carbonate   MnCO3 + H2SO4 -> MnSO4 + H2O + CO2     (variant)
```

Side reactions to include: reduction of iron oxides, dissolution of iron, reoxidation of MnO in
air, and oxidation of ferrous iron by leftover dioxide:
`MnO2 + 2 FeSO4 + 2 H2SO4 -> MnSO4 + Fe2(SO4)3 + 2 H2O`.

Molar masses in g/mol, from the abridged standard atomic weights H 1.008, C 12.011, O 15.999,
S 32.06 and Mn 54.938 [14]: MnO2 86.936, MnO 70.937, C 12.011, H2SO4 98.072, CO2 44.009, MnCO3 114.946,
MnSO4 150.994, MnSO4·H2O 169.009, Mn 54.938. One tonne of monohydrate is 5.917 kmol.

| kg per t MnSO4·H2O | Ideal | With losses |
|---|---|---|
| Mn in ore | 325.1 | 348.9 |
| MnO2 in ore | 514.4 | 552.2 |
| Dry ore at 78 % MnO2 | 659.5 | 707.9 |
| Carbon, by stoichiometry | 35.5 | 37.0 |
| Carbon, at 1.2 to 1.5 times stoichiometry [8] | – | 44.4 to 55.5 |
| H2SO4, 100 % | 580.3 | 592.1 |
| Acid at 98.5 % | 589.1 | 601.1 |
| CO2 from MnO2 reduction | 130.2 | 135.6 |

The loss case takes 97 % reduction, 98 % leach extraction and 98 % recovery after the leach, all
ASSUMED, for 93.2 % overall. The first value has some support: a patent example with 51 % Mn ore left
about 3 % MnO2 in the reduced ore [9], which we convert to roughly 97 % reduction. Acid used by iron,
calcium and other gangue is not included, so real demand is higher. Neither is carbon burned for
heat or used on iron oxides.

| Manganese balance | kg Mn per t |
|---|---|
| In, ore | 348.93 |
| Out, product | 325.06 |
| Out, unreduced MnO2 in residue | 10.47 |
| Out, undissolved MnO in residue | 6.77 |
| Out, purification sludge and bleed | 6.63 |
| **Difference** | **0.00** |

Dry leach residue is at least 181 kg/t: 156 kg of gangue, 17 kg MnO2 and 9 kg MnO, if no gangue
dissolves. The carbonate variant needs 680 kg MnCO3 and releases 260 kg CO2 per tonne in the ideal
case, twice the 130 kg of the ideal reduction route before any kiln fuel.

## Process conditions

1. **Prepare.** Dry and grind the ore. Kilns with solid fuel need ground ore because the time for
   reduction is short [10].
2. **Reduce.** Patents give 400–1200 °C as the wide range [7, 8] and about 843–954 °C as normal
   practice for MnO [11]. One oil-fired pilot kiln ran at 800 °C for 40 min [8]. Start at 850 °C
   (ASSUMED).
3. **Cool.** Hot MnO burns back to higher oxides. The conventional way is an indirectly cooled kiln
   under inert or reducing gas, to below about 120 °C before contact with air [11]. The rate of
   reoxidation roughly doubles for every 36 °C [11]. A fast air quench from 120 °C is a
   patented way to raise kiln throughput [11].
4. **Leach.** One example used 12 % acid at 60 °C [8]. Two-stage leaching runs near neutral at
   35–55 °C, then at pH 1–3 and 45–95 °C to recover the rest [7].
5. **Purify.** Oxidise ferrous iron, raise the pH to precipitate iron and aluminium, then precipitate
   heavy metals as sulfides if the assay requires it [3]. Fresh reduced ore can do the neutralising,
   up to pH 4–6 [9], which avoids adding lime. Potassium can leave as jarosite [7].
6. **Crystallise hot.** See the next section.
7. **Separate and dry.** Centrifuge hot, wash sparingly, dry. Dryer temperature and the start of
   crystal-water loss are open.

## Why the crystalliser runs hot

Measured solubility of MnSO4 in water [12], read as mass per cent of the saturated solution:

| Temperature, °C | 20 | 50 | 80 | 100 |
|---|---|---|---|---|
| MnSO4, % | 38.52 | 36.13 | 31.28 | 26.13 |

Solubility falls with heating above about 20–30 °C. Three design consequences follow:

- Heating alone crystallises product. Taking a solution saturated at 20 °C to 100 °C without
  evaporation would deposit 45 % of its manganese as monohydrate.
- The monohydrate is the stable form between 60 and 110 °C [3]. Cooling the slurry risks
  redissolving crystals or forming higher hydrates, so the centrifuge should also be hot.
- Heat-transfer surfaces are the hottest place and will scale. Forced circulation with flashing away
  from the tubes is the first option to test (ASSUMED).

Source [12] contradicts itself: its text puts the maximum at 50 °C, its own table at 20 °C. It also does
not name the solid phase. Check the curve against a second data set before design.

**Evaporation depends on the leach strength.** With full mother-liquor recycle and no wash water:

| Feed to the evaporator | Water evaporated, t/t | Heat at 2.256 GJ/t [15], single effect |
|---|---|---|
| Saturated at 20 °C, 38.52 % MnSO4 | 1.32 | 3.0 GJ/t |
| 6 % Mn, as in one patent example [8] | 4.42 | 10.0 GJ/t |

The heat covers only the latent heat of pure water at 100 °C, 2.256 GJ/t: the saturated vapour
enthalpy minus the saturated liquid enthalpy at 373.15 K [15]. These are screening values without
feed preheating, boiling-point rise, bleed or losses. Multiple
effects or vapour recompression would cut the heat. Leach concentration is likely the main
energy lever of the plant.

**The kiln reaction gives heat.** Reduction with carbon to CO2 releases 15.6 kcal/mol MnO at 827 °C
[10], or 0.39 GJ/t of product. Kilns still need fuel, because indirect firing loses heat [10]. No fuel
or electricity use per tonne was found in the sources read.

<details>
<summary>Script for the numbers above</summary>

```python
Mn, O, H, S, C = 54.938, 15.999, 1.008, 32.06, 12.011  # atomic weights [14]
mno2, mno, acid, co2 = Mn + 2*O, Mn + O, 2*H + S + 4*O, C + 2*O
salt = Mn + S + 4*O
msm = salt + 2*H + O
n = 1000 / msm                      # kmol per t monohydrate
for red, leach, rec in ((1, 1, 1), (0.97, 0.98, 0.98)):
    ore = n / (red * leach * rec)
    a = ore * red
    b = a * leach
    print("MnO2", ore*mno2, "ore", ore*mno2/0.78, "C", a*C/2, "CO2", a*co2/2,
          "acid", b*acid, "98.5 %", b*acid/0.985)
    print("Mn in", ore*Mn, "out", n*Mn, (ore-a)*Mn, (a-b)*Mn, (b-n)*Mn)
    print("residue", ore*mno2/0.78*0.22, (ore-a)*mno2, (a-b)*mno)
print("% Mn", 100*Mn/msm, "purity for 31 % Mn", 31*msm/Mn)
for w in (0.3852, 0.06*salt/Mn):    # MnSO4 mass fraction of evaporator feed
    evap = n*salt/w - 1000
    print("evaporated", evap, "GJ", evap*2.256e-3)  # latent heat [15]
crystals = (0.3852 - 0.2613) / (salt/msm - 0.2613)
print("Mn crystallised by heating", crystals*salt/msm/0.3852)
print("kiln GJ/t", 15.6*4.184*n/1000)
print("t MSM per t hydroquinone", 2*msm/110.112)
```

</details>

## Wastes, hazards and materials

- **Off-gas:** kiln CO, CO2, dust and fuel sulfur. Reducing gas means a carbon monoxide poisoning and
  explosion risk at start-up, shutdown and the kiln seals. Burn CO before the stack.
- **Reactive solid:** hot reduced ore heats itself in air, and the finest dust most of all [11].
- **Dust:** the EU indicative limits for manganese are 0.2 mg/m³ inhalable and 0.05 mg/m³
  respirable, as Mn [13]. The feed rule warns of inhalation risk and of nickel content [1].
- **Residue:** silica, iron and aluminium hydroxides, undissolved Mn and possibly jarosite and metal
  sulfides. Classification needs a leaching test. Take no by-product credit.
- **Liquids:** the bleed carries magnesium, potassium and sodium. Its size sets manganese loss.
  Return wash water to the leach. No emission benchmark was established.
- **Materials:** hot acidic sulfate slurry, abrasive ore and a hot reducing kiln need separate
  selection. None is made here.

## Simulation basis and gaps

**Components:** MnO2, Mn2O3, Mn3O4, MnO, Fe2O3, FeO, SiO2, C, CO, CO2, N2, O2, H2O, H2SO4,
MnSO4 in solution, MnSO4·H2O, FeSO4, Fe(OH)3, CaSO4, MgSO4, K2SO4.
**Methods:** kiln and leach by specified conversion; crystalliser by the measured solubility curve;
ideal gas for the off-gas. An electrolyte model for Mn–Mg–Ca–SO4–H2O is the later upgrade.

| Missing | Why it matters |
|---|---|
| Ore assay with Fe, K, Ca, Mg, Ni, Pb, As, Cd | acid demand, purification steps, grade |
| Matched reduction and leach yields from one plant | replaces three ASSUMED recoveries |
| Kiln fuel, electricity and steam per tonne | no energy benchmark yet |
| Second solubility set, with solid phases and in the presence of MgSO4 | crystalliser yield and bleed |
| Leach concentration used in practice | evaporation varies more than threefold between our two cases |
| Residue and bleed analysis | waste route and manganese loss |
| Typical plant size | capacity is ASSUMED |

## Next deliverable

A block flow diagram with stream table at 1.25 t/h that closes Mn, S, Fe and water, with
leach concentration and mother-liquor bleed as the two sensitivities. A balanced PFD should wait for
one matched ore, yield and utility data set.

Acceptance of this brief by a person is still open. That person should confirm the feed grade, the
capacity, the EU basis and the solution hand-over to #1628. Project fields and child issues stay
with the maintainers. No 3D work is proposed.

## Source register

Read on 2026-12-27. Facts are restated in our own words. "Part" means the named sections only. Patents
show what was described or claimed, not current plant performance; no reuse licence was found for
their text, so nothing is copied.

| No. | Source | Read | Reuse |
|---|---|---|---|
| 1 | [Commission Implementing Regulation (EU) 2017/1490](https://eur-lex.europa.eu/eli/reg_impl/2017/1490/oj/eng), Annex, entry 3b503, and recitals on user safety | part | official text; facts only |
| 2 | [Regulation (EU) 2019/1009](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32019R1009), Annex I, PFC 1(C)(II) and 1(C)(II)(a). Original version; later amendments not checked | part | official text; facts only |
| 3 | [US 12,679,742 B2](https://patents.google.com/patent/US12679742B2/en), high-purity sulfate, Description: background and first stages | part | facts only |
| 4 | Liu et al. (2022), *Metals* 12, 384, [doi:10.3390/met12030384](https://doi.org/10.3390/met12030384), abstract and pp. 1–6 | part | CC BY 4.0 |
| 5 | [US 3,953,526](https://patents.google.com/patent/US3953526A/en), hydroquinone synthesis, Background | part | facts only |
| 6 | [US 3,432,273](https://patents.google.com/patent/US3432273A/en), hydroquinone apparatus, opening of the description | part | facts only |
| 7 | [US 4,489,043](https://patents.google.com/patent/US4489043A/en), sulfate solutions for electrolytic dioxide, Description, examples and claims | full | facts only |
| 8 | [US 3,667,906](https://patents.google.com/patent/US3667906A/en), low-potassium dioxide, Description and Example 1; machine-read text with errors | part | facts only |
| 9 | [US 4,285,913](https://patents.google.com/patent/US4285913A/en), potassium removal, Steps 1–5 and Examples 1–2 | part | facts only |
| 10 | [US 4,010,236](https://patents.google.com/patent/US4010236A/en), ore reduction with solid fuel, Background and Detailed Description | part | facts only |
| 11 | [US 3,932,945](https://patents.google.com/patent/US3932945A/en), cooling of reduced ore, Description | part | facts only |
| 12 | Zhang et al. (2021), *IOP Conf. Ser.: Earth Environ. Sci.* 651, 042055, [doi:10.1088/1755-1315/651/4/042055](https://doi.org/10.1088/1755-1315/651/4/042055), pp. 1–4, Table 1 | full | CC BY 3.0 |
| 13 | [Commission Directive (EU) 2017/164](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32017L0164), Annex, manganese entry. National limits not checked | part | official text; facts only |
| 14 | IUPAC Commission on Isotopic Abundances and Atomic Weights, [Abridged standard atomic weights](https://ciaaw.org/abridged-atomic-weights.htm), 2024 edition, table entries 1 (H), 6 (C), 8 (O), 16 (S) and 25 (Mn) | part | facts only |
| 15 | NIST Chemistry WebBook, SRD 69, [Thermophysical properties of water](https://webbook.nist.gov/cgi/fluid.cgi?Action=Load&ID=C7732185&Type=SatP&Digits=6&TLow=373.15&THigh=374.15&TInc=1&RefState=DEF&TUnit=K&PUnit=MPa&DUnit=kg%2Fm3&HUnit=kJ%2Fkg&WUnit=m%2Fs&VisUnit=uPa*s&STUnit=N%2Fm), saturation table, liquid and vapour enthalpy at 373.15 K | part | NIST Standard Reference Data, copyright terms apply; one derived value used |
| – | *Manganese Compounds*, Ullmann's Encyclopedia of Industrial Chemistry, original edition, [doi:10.1002/14356007.a16_123](https://doi.org/10.1002/14356007.a16_123): Section 2.2, pp. 230–231 (manganese monoxide); Section 3, pp. 231–233 (divalent salts); Section 6, pp. 241–242 (safety and environment). Edition, sections and pages as given in #1629 | not read | pointer only; no value used |

**Tried without success:** the US EPA report on manganese emission sources and the 2016 EFSA opinion on
manganese feed additives. Neither link returned the document.
