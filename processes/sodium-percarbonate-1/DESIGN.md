# Sodium percarbonate | design brief for #1619

Milestones 1 and 2 of `docs/process-development.md`: references and brief. Nothing here is a flowsheet, a simulated
balance or an inventory. ASSUMED marks a choice or estimate without a source. Figures marked * are our own calculations;
`tests/test_sodium_percarbonate_1.py` recomputes the balance of section 4. "Percarbonate" means 2 Na2CO3·3 H2O2, and
"per t" means per tonne of coated product unless stated.

## 1. Selected case and overlap (checked 2026-12-27)

### D-001 One entry for percarbonate; perborate and urea peroxohydrate stay outside

The reference product is **coated sodium percarbonate granules**. Perborate starts from borax and needs a different feed
plant; urea peroxohydrate is a small product. Both are described in section 3 as follow-ups. If they are built, they get
entries of their own.

### Overlap

| Library item | Relation |
|---|---|
| `coverage.yaml` | Had no percarbonate or perborate entry. This brief adds the unranked entry `sodium-percarbonate` |
| `hydrogen-peroxide-1` | Supplier of peroxide at 50 wt%. Making peroxide stays outside this boundary |
| `soda-ash-1`, `soda-ash-trona-1` | Two suppliers of soda ash. The choice is left to the LCI background |
| `sodium-percarbonate-soda-ash-hydrogen-peroxide` in `lci/open/` | Tier 0 estimate of the same product, compared below. Not edited here |
| `sodium-perborate-tetrahydrate-borax-hydrogen-peroxide` in `lci/open/` | Tier 0 estimate of the perborate variant. Not affected |
| [#1287](https://github.com/ChemE-as-Code/process-library/issues/1287) bleaching agents, [#924](https://github.com/ChemE-as-Code/process-library/issues/924) cleansing agents | Index and downstream user. Neither plans percarbonate production |
| [#772](https://github.com/ChemE-as-Code/process-library/issues/772) borates | Lists perborate among the borate salts, so a perborate brief must be agreed with it |

A search of the issues for "percarbonate" on 2026-12-27 found no other issue that plans its production.

### What a later entry would replace in the Tier 0 activity

| Exchange per kg | Tier 0 | This brief* | Comment |
|---|---:|---:|---|
| Soda ash, kg | 0.6465 | 0.647 | Agree. Tier 0 uses the middle of the S1 range |
| Peroxide solution at 50 wt%, kg | 0.795 | 0.634 | The brief has lower losses; see the sensitivity in section 4 |
| Sodium chloride, kg | 0.0895 | 0.069 | Depends on the purge |
| **Electricity, kWh (ASSUMED there)** | **0.15** | 0.11 | **To be replaced** by the loads of a flowsheet |
| **Steam heat, kWh (ASSUMED there)** | **0.5** | 0.36 | **To be replaced** by dryer and coater duties |

The two ASSUMED figures of the Tier 0 activity add up to 2.3 GJ/t*. Its note says that no open source was found for them.
S1 does give an open total, 2-12.6 GJ/t, but no split into heat and electricity. The Tier 0 activity also leaves out the
coating and the sodium salts to water.

## 2. Source register

All accessed 2026-12-27. Facts and numbers are used in our own form; no text, table or drawing is reproduced, and no
patent clearance is implied. Patents were read as Google Patents text, not checked on a scan.

| Id | Source | Read status | Used for |
|---|---|---|---|
| S1 | [LVIC-S BREF](https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/lvic-s_bref_0907.pdf), European Commission, 2007 | Internet Archive copy; Sec. 7.15 (pp. 544-557) in full, Sec. 7.14 (pp. 532-538) in part | Routes, consumption, energy, emissions, perborate |
| S2 | [US 4 118 466](https://patents.google.com/patent/US4118466A/en), Degussa, 1978 | Description, Examples 1-4 | Reference crystallisation, mother-liquor composition |
| S3 | [US 6 482 385 B2](https://patents.google.com/patent/US6482385B2/en), Solvay Interox, 2002 | Description and examples, in part | Route without salt, heat emission, coating amount |
| S4 | [US 6 231 828 B1](https://patents.google.com/patent/US6231828B1/en), Solvay Interox, 2001 | Description, in part | Liquor recycle, stabiliser doses |
| S5 | [US 4 118 465](https://patents.google.com/patent/US4118465A/en), L'Air Liquide, 1978 | Description, Examples 1-2 | Encrustation, brine cooling, yield |
| S6 | [US 6 113 805](https://patents.google.com/patent/US6113805A/en), Degussa-Hüls, 2000 | Description | Sodium sulfate coating |
| S7 | [US 5 560 896](https://patents.google.com/patent/US5560896A/en), Degussa, 1996 | Description, in part | Spray granulation, product moisture |
| S8 | [US 4 966 762](https://patents.google.com/patent/US4966762A/en), FMC, 1990 | Description, in part | Dry mixer route |
| S9 | [US 6 228 342 B1](https://patents.google.com/patent/US6228342B1/en), Solvay Interox, 2001 | Introduction | Active oxygen of industrial product |
| S10 | [US 6 595 008 B2](https://patents.google.com/patent/US6595008B2/en), Degussa, 2003 | Description | Silo storage |
| S11 | HERA, [risk assessment of sodium percarbonate](https://www.heraproject.com/files/6-F-04-HERA%20percarbonate%20full%20web%20wd.pdf), draft, 2002 | Sec. 1.1-1.3 | Identity, purity, bulk density |
| S12 | Solvay Chemicals, [safety and handling information](https://www.solvay.com/sites/g/files/srpend221/files/2019-10/PCS%20Sodium%20Percarbonate%20Safety%20and%20Handling%20Information.pdf), PCS-SH, 2019 | Internet Archive copy, in full | Decomposition, materials, transport class |
| S13 | Vikegard, TA Instruments, [calorimetry slides](https://tainstruments.com/wp-content/uploads/4-Peter_Vikegard.pdf), undated | Internet Archive copy, all 22 slides | Decomposition enthalpy (slides 3 and 22) |
| S14 | NIST WebBook, SRD 69 | Values taken from `processes/hydrogen-peroxide-1/DESIGN.md` | Formation enthalpies of H2O2 and H2O |
| - | Mohajeri et al., 2025, [doi:10.1021/acs.iecr.4c03408](https://doi.org/10.1021/acs.iecr.4c03408), CC BY 4.0 | **Not read here**; known from the summary in #1619 | Pointer to an electrochemical variant. No value used |
| - | Peroxo Compounds, Inorganic, Ullmann's Encyclopedia, [doi:10.1002/14356007.a19_177.pub2](https://doi.org/10.1002/14356007.a19_177.pub2) | Licensed, **not read here**; #1619 points to Sec. 3.1 and 7 | Pointer only. No value, text or figure taken |

## 3. Routes

### D-002 Reference route: crystallisation with salting out

| Route | How it works | For | Against |
|---|---|---|---|
| **Crystallisation with salt** (selected) | Soda solution and peroxide react in a cooled crystalliser; sodium chloride lowers the solubility; centrifuge, dryer, coater | Lowest energy, 2-4 GJ/t when sodium salts may go to water (S1 p. 551); open test data at 1 m³ (S2) | Up to 80 kg Na/t to water; chloride in the product |
| Crystallisation without salt | Same train at 10-25 °C with less peroxide than the product ratio, H2O2:Na2CO3 0.7-1.3 mol/mol (S4) | No chloride: active oxygen up to 14.9 wt% and low moisture pick-up (S3) | More peroxide stays in the recycled liquor and can decompose or form fines (S4) |
| Spray granulation in a fluidised bed | Both solutions are sprayed on seed particles at 40-95 °C and the water evaporates (S7) | Granules in one step, almost no wastewater, below 10 kg Na/t (S1 p. 552) | All feed water is evaporated: up to 12.6 GJ/t (S1 p. 551) |
| Dry mixer | Strong peroxide, nominally 70 wt%, is sprayed on solid soda ash at 35-80 °C while the vapour is removed (S8) | No mother liquor, simple equipment | S8 found products above 75 wt% percarbonate unstable, so at most about 11.4 wt% active oxygen |

S1 (pp. 545-546) describes crystallisation and spray granulation as the two main industrial processes. Crystallisation is
selected because #1619 suggests it, S2 gives liquor analyses for a balance, and its energy use can be the lowest. **This is
not a claim that it is the best route or the most used today**: no open source for the current split was found. Spray
granulation is the first alternative to compare, because it exchanges wastewater for energy.

### Variants, not designed

- **Sodium perborate.** Borax pentahydrate and caustic soda give a metaborate solution at 60-95 °C, which is cooled to
  30-60 °C and reacts with peroxide in a cooled crystalliser (S1 pp. 537-538). The tetrahydrate is dehydrated in a
  fluidised bed to the monohydrate. S1 gives up to 3.7 GJ/t for the tetrahydrate and up to 5 kg of boron per t to water
  (pp. 534-535). Theoretical active oxygen: 10.4 wt%* (NaBO3·4H2O) and 16.0 wt%* (NaBO3·H2O). The direct spray route to the
  monohydrate that #1619 mentions was not found in an open source here.
- **Urea peroxohydrate**, CO(NH2)2·H2O2. 36.2 wt%* H2O2 in theory. No open process source was read.

### Reusable operations

Dissolving in recycled liquor, cooled crystalliser, centrifuge with cake wash and fluidised-bed dryer also occur in
`sodium-bicarbonate-1` and `sodium-chlorate-1`. The coater is new. Utilities: steam, power, cooling water, chilled brine
and wastewater treatment.

## 4. Basis and balance

### D-003 Capacity, product and boundary

- **Capacity: 50 kt/a of coated product in 8000 h/a, 6.25 t/h, ASSUMED.** S1 (p. 545) gives close to 500 kt/a of capacity in
  the EU in 2003 and lists six countries with one site each in 2006, so a site of this size is plausible. It would take
  15.9 kt/a* of peroxide (as 100 %), a third of `hydrogen-peroxide-1`.
- **Geography**: generic European site.
- **Inside**: soda ash and salt dissolving, filtration, crystalliser, centrifuge with wash, dryer, coater, cooler, screens,
  dust recovery, liquor recycle.
- **Outside**: peroxide and soda ash production, effluent treatment, packaging, detergent blending.
- **In**: soda ash, 50 wt% hydrogen peroxide, sodium chloride, stabiliser, sodium sulfate, water.
- **Out**: coated granules, mother-liquor purge, dryer and coater air with water vapour and oxygen, filter residue.

| Product property | Basis | Source |
|---|---|---|
| Active oxygen | 13.8 wt%* | From the composition below. S9 calls 13.4-14.5 wt% achievable only in good cases; the 1 m³ tests of S2 gave 13.9-14.0 wt% uncoated |
| Coating | 5 wt% sodium sulfate of the final granule | ASSUMED, inside the 2-10 wt% that S6 prefers |
| Moisture | 0.5 wt% of the core | ASSUMED; S7 gives below 1 wt% for a commercial product |
| Bulk density | 900-1200 kg/m³ | S11 |
| Mean particle size | 650-850 µm | Preferred range of S3 |

S6 reports that sodium sulfate alone, on crystals, protects too little, and first adds a layer of percarbonate. The single
coating here is a simplification that a product specification must settle.

### D-004 Reaction and active oxygen

2 Na2CO3 + 3 H2O2 → 2 Na2CO3·3 H2O2

Side reaction: H2O2 → H2O + 1/2 O2.

With molar masses of 105.988 (Na2CO3), 34.014 (H2O2) and 314.018 g/mol (product), all from the registry's atomic weights:

- Pure product: 675.0 kg soda ash and 325.0 kg peroxide per t*.
- Active oxygen of the pure product: 3 × 15.999 / 314.018 = **15.28 wt%***.

There is no catalyst. Traces of iron, manganese and other transition metals catalyse the side reaction (S12), so they are
a feed specification, not a detail.

### D-005 Material balance per tonne of coated product

**Assumptions, all ASSUMED unless a source is given:**

1. Core (950 kg): 95 wt% percarbonate, 2.5 % soda, 1 % sodium chloride, 1 % stabiliser solids, 0.5 % water. S2's product of
   13.94 wt% active oxygen corresponds to 91 wt%* percarbonate, so 95 % supposes better washing.
2. Mother liquor: 200 g/L sodium chloride, 48.2 g/L soda* and 26.9 g/L peroxide* as at the end of S2's working test 2.2
   (0.91 mol/L sodium as carbonate and 0.79 mol/L active oxygen). S2 labels that sodium figure as total sodium, but it
   excludes the salt: it matches the 71.4 g/L of dissolved percarbonate in the same row. Density 1.18 kg/L.
3. 5 % of the peroxide fed decomposes.
4. The wet cake holds 10 wt% water; S1 (p. 548) gives 5-15 %. Wash water is 50 kg.
5. The coating is sprayed as a 20 wt% sodium sulfate solution (example of S6).
6. No water is evaporated from the mother liquor, so all surplus water leaves as purge.
7. Soda ash is pure, the stabiliser is counted dry, and dust losses (up to 0.62 kg/t, S1 p. 551) are left out.

| In, kg | | Out, kg | |
|---|---:|---|---:|
| Soda ash | 647.4 | Coated product | 1000.0 |
| Peroxide solution, 50 wt% (317.2 kg H2O2) | 634.3 | Mother-liquor purge | 352.8 |
| Sodium chloride | 69.3 | Water evaporated in the dryer | 100.3 |
| Stabiliser solids | 9.5 | Water evaporated in the coater | 200.0 |
| Wash water | 50.0 | Oxygen from decomposition | 7.5 |
| Sodium sulfate solution, 20 wt% | 250.0 | | |
| **Total** | **1660.5** | **Total** | **1660.5** |

- The purge holds 59.8 kg of sodium chloride, 14.4 kg of soda, 8.0 kg of peroxide and 270.5 kg of water.
- 92 %* of the peroxide ends up in the product; 5 % decomposes and 2.5 %* is lost with the purge.
- Cross-check with the consumption ranges of S1 (Table 7.85, p. 550): soda ash 573-720, peroxide 310-485, salt 29-150 kg/t.
  All three fall inside, the peroxide close to the lower end.
- Unwashed, the liquor in the cake would leave 23 kg* of salt in the core instead of 9.5 kg. The wash has to remove
  about 60 %* of it.

### The peroxide strength sets the purge

| Case | Peroxide, kg/t (100 %) | Purge, kg/t | Salt, kg/t | Sodium to water, kg Na/t |
|---|---:|---:|---:|---:|
| 40 wt% peroxide | 322 | 570 | 106 | 48 |
| **50 wt% peroxide (reference)** | **317** | **353** | **69** | **30** |
| 70 wt% peroxide | 311 | 113 | 29 | 10 |
| 50 wt%, 15 % decomposed | 357 | 430 | 82 | 36 |

All values are our own*. S1 (p. 552) reports below 10 to 80 kg Na/t and explains the same trend. `hydrogen-peroxide-1`
delivers 50 wt%, so 70 wt% would need more concentration there. A smaller purge also removes fewer impurities, and no
open limit for metals in the liquor was found.

**The 5 % decomposition is optimistic.** In S2's working test 2.2, 1801 mol* of peroxide were added to 1 m³ of recycled
liquor. The dried product held 1307 mol* (73 %) and the liquor gained about 160 mol* (at 1.08 m³). The other 19 %* was lost
by decomposition, with the cake or in handling. S5 reports a yield of only 67.5 % on peroxide in a single batch. S1's
upper consumption of 485 kg/t also points to large losses in some plants.

### D-006 Conditions of the main steps

| Step | Condition | Source |
|---|---|---|
| Dissolving | 14-16 °C with salt; about 1.35 g/L of sodium hexametaphosphate added | S2 |
| Crystalliser | 14-16 °C, not above 20 °C; peroxide added over about 15 min, then up to 60 min to relieve the supersaturation | S2 |
| Solids formed | 150 kg of dry product per m³ of starting liquor, so about 6 m³* of liquor per t | S2, test 2.2 |
| Stabilisers | Silicate 5-80 g and complexing agent 0.5-20 g per kg of soda ash | S4 |
| Dryer | Fluidised bed; S5 dries with air at 60 °C | S1, S5 |
| Coater | Bed at 50-80 °C, gas usually at 80-120 °C; above 32.4 °C to avoid the decahydrate | S6 |

S2 describes batches. A continuous crystalliser, as in S3 and S4, is the likely choice at 6.25 t/h, but its size cannot be
set from batch data. S5 reports that crystals stick to cold walls, and that brine at 0-10 °C is needed below 15 °C.

## 5. Energy estimate

Our own estimate* for the reference case. It is not a simulation.

**Drying and coating heat.** Air is heated from 20 to 100 °C and leaves at 55 °C (ASSUMED, inside the gas and bed ranges of
S6). For an adiabatic bed, 45/80 = 56 % of the heat evaporates water, with 2.44 MJ/kg.

- Dryer: 100.3 kg × 2.44 / 0.5625 = 0.44 GJ/t.
- Coater: 200 kg × 2.44 / 0.5625 = 0.87 GJ/t. **The coater needs twice the heat of the dryer**, because of the water in a
  20 wt% coating solution. At 30 wt%, the upper end in S6, it would evaporate 117 kg* instead of 200 kg.
- Total 1.30 GJ/t (0.36 kWh/kg) and 16 t of air per t of product.

**Crystalliser cooling.** The formation enthalpy of the solid follows from its decomposition:

- Decomposition of Na2CO3·1.5H2O2 to soda, water and oxygen: -95 to -98 kJ/mol (S13).
- H2O2 to water and oxygen: -285.83 + 187.78 = -98.05 kJ/mol (S14), so 1.5 mol give -147.1 kJ.
- Solid soda and liquid peroxide to percarbonate: -49 to -52 kJ/mol, or 310-330 kJ/kg.

With 902.5 kg of percarbonate and the 5 % decomposition, 0.33-0.34 GJ/t must be removed at about 15 °C. This is a small
difference between large numbers: an error of 5 % in S13 changes it by about 10 %. It ignores the heat of diluting the
peroxide, and any hydration of the soda in the calorimeter.

**Electricity.** Dryer and coater fans 58 kWh/t (10 kPa, 65 % efficiency), refrigeration 24 kWh/t (COP 4), and pumps,
agitators and centrifuges 30 kWh/t. The bracketed values and the 30 kWh/t are ASSUMED. Total about 112 kWh/t.

**Check.** Heat and electricity add up to 1.7 GJ/t, below S1's lowest figure of 2 GJ/t. That is expected: the estimate has no
losses, no solids heating, no cleaning of the crystalliser and no liquor heating. **Use S1's 2-4 GJ/t as the planning range
for this route** until a flowsheet exists. S1 links that range to up to 80 kg Na/t to water. Cutting this below 10 kg Na/t by
evaporating liquor takes up to 12.6 GJ/t.

## 6. Hazards, waste and materials

- **Self-heating.** The product decomposes to soda, water, oxygen and heat, about 600 kJ/kg (S13). S12 warns that the
  decomposition can accelerate itself above 50 °C, reach about 110 °C and release about 600 m³ of gas and steam per tonne.
  S10 saw 150-180 °C in silo tests. The released water speeds it up.
- **The dryer and coater run at or above 50 °C.** Residence time, dead zones and cooling before storage are therefore safety
  design points, not only quality points. S10 stores below 40 °C and passes dry air when the bulk warms by 0.5-10 °C per
  day.
- **Oxidiser.** It does not burn but feeds fires; transport class 5.1 (S12). Keep it away from organics, acids, water and
  metal salts. Vessels, silos and filters need vents: closed equipment can burst.
- **Liquor with peroxide.** The recycle must not meet iron, manganese or other catalysts. S4 keeps it at or below 35 °C.
- **Purge.** Holds about 8 kg/t of peroxide, which must be destroyed before discharge, and chloride that treatment does not
  remove. S1's BAT level is below 10 to 80 kg Na/t (p. 556).
- **Dust.** BAT below 5-20 mg/Nm³ (S1 p. 556). Bag filter fines or scrubber liquor go back to the process.
- **Materials.** S12 recommends stainless steel 304L or 316L and advises against mild steel for the product. Chloride-rich liquor
  may need a better grade; not checked.

## 7. Model gaps

- **Solubility.** The quaternary system Na2CO3-H2O2-NaCl-H2O sets yield and recycle. Only the few liquor analyses of S2 were
  found, and core has no model for it.
- **Kinetics.** S2 shows slow relief of supersaturation, controlled by hexametaphosphate. No growth or nucleation rates.
- **Decomposition.** S13 finds that the solid does not follow a simple Arrhenius law. No rate for the liquor was found.
- **Fluidised-bed coating** has no unit model.
- A first flowsheet should therefore use specified splits, as in section 4, and say so.
- **Benchmarks**: the S1 ranges for soda ash, peroxide, salt, energy and sodium to water.

## 8. Decisions for a person and next deliverable

- [ ] Accept crystallisation with sodium chloride (D-002), or start with spray granulation.
- [ ] Set capacity, site and product: active oxygen, coating system, chloride limit (D-003).
- [ ] Choose 50 or 70 wt% peroxide. It decides the purge and depends on `hydrogen-peroxide-1`.
- [ ] Set the limit for sodium salts to water: purge, or evaporate and use more energy.
- [ ] Give a peroxide loss from plant or pilot data to replace the 5 %.
- [ ] Decide with #772 who owns sodium perborate, and whether urea peroxohydrate is wanted.

**Next deliverable after acceptance: a BFD and a balanced PFD with specified splits**, batch or continuous crystalliser
decided first, then a preliminary inventory to replace the Tier 0 estimate. No automatic progression to layout or 3D.
