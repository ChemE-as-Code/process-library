# Vinyl ethers (isobutyl vinyl ether as reference)

**First model proposed for [#1711](https://github.com/ChemE-as-Code/process-library/issues/1711):** isobutyl vinyl ether (IBVE) from isobutanol and acetylene, made continuously in the liquid phase over potassium isobutoxide. A column on the reactor loop takes the crude ether off, and a water-assisted distillation removes the last isobutanol.

The candidate name is `vinyl-ethers-1`; no process ID is reserved. This is an unreviewed brief, and its maturity is not assessed. Numbers in parentheses such as (1) point to the [source register](#source-register). **ASSUMED** marks a choice or estimate without a source. *Calculated* marks a value derived here.

## Reference product

**Isobutyl vinyl ether**, C6H12O, CAS 109-53-5, for three reasons:

- A patent application gives feed rates, product rate and crude composition for one continuous run (1). No such data set was found for ethyl vinyl ether.
- It is a liquid at ambient pressure, boiling at 83 °C (1). Methyl vinyl ether is shipped as a gas (2) and needs pressure storage.
- The library already makes isobutanol, as the co-product of `oxo-butanols-1`.

| Variant | What changes |
| --- | --- |
| Methyl vinyl ether | Pressurised, liquid-filled reactor. One example runs at 110 °C and 2.0 MPa absolute, with 95% acetylene conversion and 14–16% methanol conversion (3). Feed for the `glutaraldehyde-1` brief |
| Ethyl vinyl ether | Same chemistry; crude of 60% or more in one low-pressure example, then water wash and drying (4). Feed from `ethanol-1` |
| Higher alkyl ethers | Product stays in the reactor liquid with the catalyst, so the product separation differs |
| Diol mono- and divinyl ethers | The monovinyl ether forms first. High conversion to the divinyl ether is slow and raises the viscosity (5). Feed from `1-4-butanediol-1` |

## Routes

Main reaction: C4H10O + C2H2 → C6H12O.

| Route | Evidence | Decision |
| --- | --- | --- |
| **Low-pressure vinylation in a glycol ether, with an external column** | 110 °C, 0.06 MPa gauge, potassium isobutoxide in tetraglyme. *Calculated* from the reported rates: 93.9% of the isobutanol fed is converted, 98.1% of that to IBVE, and 81.6% of the acetylene fed ends up as IBVE (1, example 1) | **Reference.** The only route found with feeds and product for the same run |
| Reactive distillation without added solvent | Potassium hydroxide in isobutanol, 130–150 °C, acetylene outlet at 1.4–1.5 atm gauge, 2 mol acetylene per mol isobutanol; crude above 80 wt% IBVE (6) | First alternative. It avoids the solvent but circulates more acetylene |
| Pressurised gas–liquid reactor | An earlier process cited in (6): up to 150 °C, 40–80 atm, 83% yield | Not selected. The acetylene hazard grows with pressure |
| High-boiling amine medium, atmospheric pressure | Aromatic amines at 178–190 °C (4); a 2026 application uses aliphatic amines at 160 °C and reports crude above 98 area-% in most isobutanol examples (7) | Watch. The amine loss is open, and (7) is a recent application |
| **Acetal cracking (no acetylene)** | Acetaldehyde dimethyl acetal over sodium mordenite at 310 °C: 93% conversion and 99.5% selectivity to methyl vinyl ether, unchanged after 1,000 h. The diethyl acetal gave 98% and 80% (8, example 4 and table 3) | Main alternative. No data for the isobutyl acetal were found |
| Transvinylation with a noble-metal catalyst | Named in #1711; no open data collected | Not compared |

**Why acetylene.** The addition forms no water, and the evidence is for the product itself. Acetal cracking removes the acetylene hazard, but its selectivity fell from 99.5% to 80% between the methyl and ethyl acetals, so it cannot be assumed for isobutyl. Its net reaction is C2H4O + C4H10O → C6H12O + H2O. Per tonne of IBVE that needs at least 440 kg of acetaldehyde and 740 kg of isobutanol and forms 180 kg of water (*calculated*). It should be reopened if no acetylene source is nearby.

## Boundary and basis

| Item | Basis | Status |
| --- | --- | --- |
| Functional unit | 1 t of contained IBVE, in stabilised product of at least 99 wt% | Purity reached in (1) and (6); the sales specification is open |
| Capacity | 5,000 t/a over 8,000 h/a, or 625 kg/h | **ASSUMED**; no open plant size was found |
| Operation | Continuous; catalyst charge prepared batchwise | As in (1) |
| Geography | Europe, next to an acetylene plant | **ASSUMED** |
| Acetylene | Gas by short pipeline, 99.55 mol% at 1.2 bar absolute | `acetylene-1` product |
| Isobutanol | Liquid, 99.5 mol%, 40 °C | `oxo-butanols-1` product |
| Potassium hydroxide | Solid in (1); a 50 wt% solution brings more water to remove | Form open |
| Included | Catalyst preparation and dewatering, reactor, loop column, acetylene recycle and purge, ether purification, stabiliser dosing, storage, treatment of vent and spent catalyst | Choice made here |
| Excluded | Feed production, off-site waste treatment, transport, polymerisation (#1678) | Choice made here |

### Process steps

1. **Catalyst.** Heat potassium hydroxide with isobutanol and tetraglyme and distil off the water. In (1) this took 15 h at 100 °C and removed 0.28 kg of water for 0.90 kg of hydroxide. The reaction liquid then held 25.7 wt% potassium isobutoxide and 27.1 wt% tetraglyme.
2. **Reaction.** Feed acetylene and isobutanol continuously at 110 °C. A liquid volume of 5 L gives 66 g of IBVE per litre and hour (*calculated*; 5 L is the maximum hold-up in (1)). At 625 kg/h that means about 9.5 m³ of liquid, a direct scale-up that ignores gas–liquid mass transfer.
3. **Loop column.** Circulate the reactor liquid through a 12-stage column at 60 kPa absolute. The top gives crude with 95.3 wt% IBVE and 4.7 wt% isobutanol. Catalyst, solvent and most of the isobutanol return to the reactor (1).
4. **Purification.** Plain distillation stops at an azeotrope of 96 wt% IBVE at 80 kPa (1). Adding 1 part of water to 13 parts of ether distils the ether as a water azeotrope, which splits into two layers. A second column then dries the ether. The reported ether recovery is 99%, and isobutanol returns at 98–99% (6).
5. **Finishing.** Add stabiliser and store under nitrogen. Stabiliser type and dose are open.

**The main weakness of this choice:** steps 1–3 come from one source and step 4 from another, whose crude held 18–20% isobutanol. The combination is **ASSUMED**. Water returned with the isobutanol also has to leave before it reaches the catalyst.

*Alternative for step 4:* convert the isobutanol to acetaldehyde diisobutyl acetal with an acid catalyst, then distil. This was shown on the crude of step 3, but only 85.7% and 73.7% of the IBVE was recovered in the two examples (1). At full recovery it would still leave 124 kg of acetal per tonne (*calculated*), which would have to be cracked back.

## Mass balance

Molar masses (g/mol), from the atomic masses in the library's `chemicals.yaml`: isobutanol 74.123, acetylene 26.038, IBVE 100.161, acetaldehyde diisobutyl acetal (C10H22O2) 174.284.

**What the example shows.** Per hour, 105 g of acetylene and 265 g of isobutanol went in, and 346 g of crude came out (1). The missing 24 g corresponds to 19.3 g of acetylene that did not form IBVE and 4.7 g of isobutanol. The source does not say where either went.

**Assumptions for the plant balance:**

- 98.1% of the converted isobutanol forms IBVE, from the example. The rest is booked as the acetal, 2 C4H10O + C2H2 → C10H22O2. **ASSUMED**: the source reports only unnamed heavy components.
- 1% of the IBVE formed is lost in purification, from the 99% recovery in (6).
- Unreacted acetylene is recycled. A purge takes 2% of the fresh feed. **ASSUMED**.
- Isobutanol in the crude is fully recycled. **ASSUMED**.
- Free acetaldehyde, polymer and other by-products are **ASSUMED** zero.

| Per tonne of IBVE | kg | C, kg | H, kg | O, kg |
| --- | ---: | ---: | ---: | ---: |
| Isobutanol, fresh | 762.0 | 493.9 | 103.6 | 164.5 |
| Acetylene, fresh | 270.5 | 249.6 | 20.9 | 0.0 |
| **In** | **1032.5** | **743.5** | **124.6** | **164.5** |
| IBVE in product | 1000.0 | 719.5 | 120.8 | 159.7 |
| IBVE lost in purification | 10.1 | 7.3 | 1.2 | 1.6 |
| Heavy ends, as acetal | 17.0 | 11.7 | 2.2 | 3.1 |
| Acetylene purge | 5.4 | 5.0 | 0.4 | 0.0 |
| **Out** | **1032.5** | **743.5** | **124.6** | **164.5** |

The balance closes before rounding. The stoichiometric minimum is 740.0 kg of isobutanol and 260.0 kg of acetylene. At the acetylene use of the example, the reactor feed is 322 kg of acetylene per tonne, of which 51 kg is recycle.

Outside this balance:

- **Potassium hydroxide, about 8.4 kg/t** (*calculated*). One run in an aromatic amine made 2,784 g of IBVE from 16.2 g of potassium, and the catalyst was still active (4, example 2). Life in tetraglyme was not reported, so the transfer is **ASSUMED**.
- **Isobutanol held in spent catalyst**, up to 11 kg/t if it is not recovered (*calculated* from the same figure).
- **Tetraglyme losses, nitrogen, process water, impurities in the feeds and stabiliser.** No figures found.

**Energy.** The reaction releases roughly 1.2 GJ per tonne of IBVE, or about 220 kW at 625 kg/h. This is *calculated* for the gas phase at 25 °C from tabulated enthalpies of the feeds and a group-contribution estimate for IBVE (9). Steam, cooling and power are not estimated.

## Supply chain

| Need at 5,000 t/a | Library source | Gap |
| --- | --- | --- |
| Isobutanol, 3.8 kt/a | `oxo-butanols-1`, about 9.8 kt/a | It holds 0.5 mol% n-butanol. If that reacts too, the product would carry about 4 kg/t of n-butyl vinyl ether (*calculated*) |
| Acetylene, 1.35 kt/a | `acetylene-1`, 50 kt/a | It holds 0.25 mol% CO2 and 0.2 mol% water. The CO2 alone could bind about 2.9 kg of potassium hydroxide per tonne of IBVE (*calculated*), a third of the catalyst figure above. Check a caustic wash and a dryer |
| Potassium hydroxide, about 42 t/a | `potassium-hydroxide-1` | Design brief only, for a 50 wt% solution |
| Water-free catalyst | `potassium-tert-butoxide-1` | Possible substitute that avoids the dewatering step. It brings in tert-butanol; not selected |
| Acetaldehyde, for acetal cracking | `acetaldehyde-1` | No process for the acetal |
| Tetraglyme, stabiliser | None found | Open |

No IBVE entry exists in `chemicals.yaml` and no vinyl ether entry in `coverage.yaml`. The [NVP brief](1675-n-vinyl-2-pyrrolidone.md) covers a second acetylene vinylation, so acetylene handling, recycle and safety work could be shared.

## Hazards

- **Acetylene decomposition.** Acetylene can explode without air. One patent sets 1.3 bar absolute as the limit for pure acetylene (10). The reference run, at 0.06 MPa gauge, is at about 1.6 bar absolute, although its own source accepts pressures up to 0.3 MPa (1). **The reference pressure is therefore not shown to be safe.**
- **Dilution.** Nitrogen helps only in large amounts. In a 38 mm tube at 6 bar absolute, 46–51 vol% was needed to stop propagation (11). An older paper found that a mixture with 48% nitrogen still propagated at 7 atm in a 1 inch pipe, and quotes 65–70% for 20 atm (12). These figures are for specific tubes and are not design limits. A liquid-filled reactor avoids the gas phase altogether (3).
- **Peroxides.** IBVE tends to form explosive peroxides in air, and ethers containing them can detonate when distilled (13). A university guide lists vinyl ethers with the chemicals that become dangerous on concentration, to be tested or discarded within 12 months of receipt (14). Exclude air, test before distillation and never distil to dryness.
- **Polymerisation.** IBVE may polymerise if heated or contaminated and can rupture its container (13). Side polymerisation is a concern with acid catalysts (1), so an acid purification step needs reliable neutralisation. The product ships as a stabilised flammable liquid, UN 1304 (2).
- **Alkoxide.** No data sheet for potassium isobutoxide was found. The transport rules list solid alkali metal alcoholates as self-heating and corrosive, UN 3206 (2). Sodium methylate reacts violently with water and can ignite in moist air (15); similar behaviour is **ASSUMED** here. Keep the catalyst dissolved, dry and under nitrogen.
- **Materials.** The example used a stainless steel reactor (1). Copper and silver must be assessed because of acetylide formation; no source was collected.

## Weakest numbers

1. Acetylene recycle and purge. The run gives the feed but not the fate of 18% of it. If none could be recycled, demand would rise from 271 to about 322 kg/t.
2. The selectivity of 98.1%. It is the small difference between measured flows; an error of 1% in the crude rate moves it by about one point.
3. Catalyst consumption, taken from another solvent and not a measured lifetime.
4. The 99% recovery in purification, taken from a richer isobutanol feed.

## Open questions

1. A safe acetylene pressure and dilution for this reactor, set by a specialist, and whether a liquid-filled reactor is the better reference.
2. Catalyst life, the identity of the heavy ends, and the purge rate they require.
3. Kinetics, acetylene solubility in the reaction liquid, and a measured heat of reaction.
4. Phase equilibrium. (1) gives two azeotrope points, 96 wt% IBVE at 80 kPa and 97 wt% at 32 °C. NRTL with Henry's law for acetylene is an **ASSUMED** starting point; data for IBVE, water and isobutanol are missing.
5. Product specification and stabiliser.
6. Treatment of the purge gas, the wastewater and the spent catalyst. The water layer holds up to 3 wt% IBVE (6).
7. Freedom to operate. (1) and (7) are recent applications, and their legal status was not analysed.

## Next deliverable

A block flow diagram with the acetylene, isobutanol, water and catalyst loops, and a balance checked against example 1 of (1). First agree the reference product, the capacity and the reactor pressure concept. No 3D work is proposed.

## Source register

Patents were read on Google Patents, whose text is machine-read. Facts are restated here in our own form.

1. Ito, Naniki and Sudo, [US 2024/0076258 A1, Method for producing isobutyl vinyl ether and method for purifying isobutyl vinyl ether](https://patents.google.com/patent/US20240076258A1/en), 2024. Description and both examples read. Pending according to the record.
2. US DOT, [49 CFR 172.101, Hazardous Materials Table](https://www.ecfr.gov/current/title-49/section-172.101), entries for vinyl isobutyl ether, vinyl methyl ether and alkali metal alcoholates. US federal regulation, public domain.
3. BASF, [US 2006/0205984 A1, Continuous method for producing methyl vinyl ether](https://patents.google.com/patent/US20060205984A1/en), 2006. Description and table 1 read in part.
4. Evans, Imperial Chemical Industries, [US 2,404,700 A, Manufacture of vinyl ethers](https://patents.google.com/patent/US2404700A/en), 1946. Read in full; examples 1, 2 and 4 used. Expired.
5. BASF, [US 8,946,487 B2, Process for preparing divinyl ethers](https://patents.google.com/patent/US8946487B2/en), 2015. Description read in part.
6. [RU 2184723 C1, Method of synthesis of vinyl isobutyl ether](https://patents.google.com/patent/RU2184723C1/en), 2002. Machine translation of the description read; its result tables were not available. The reaction pressure is printed as 1.4–1.5 atm gauge in the description but as MPa in the example; the first is used.
7. BASF, [WO 2026/032767 A2, Process for the preparation of vinyl ethers](https://patents.google.com/patent/WO2026032767A2/en), 2026. Description, general procedure and discussion of results read; the table values were not available.
8. [US 5,100,852 A, Catalysts for dealkoxylation of gem-dialkoxy compounds](https://patents.google.com/patent/US5100852A/en), 1992. Description and examples read. Expired.
9. C. Bell and contributors, [`chemicals`](https://github.com/CalebBell/chemicals) 1.5.2, gas-phase formation enthalpies: acetylene 228.3, isobutanol −283.8 and IBVE −179.2 kJ/mol, the last by the Joback method. MIT licence.
10. [US 6,500,979 B1, Process for carrying out catalytic multiphase reactions, in particular vinylations of carboxylic acids](https://patents.google.com/patent/US6500979B1/en), 2002. Passages on acetylene pressure read. Expired.
11. Carver, Smith and Webster, [The explosive decomposition of acetylene in pipelines](https://www.icheme.org/media/10611/iv-paper-08.pdf), IChemE symposium paper. Section on diluents read. Free to read; all rights reserved, facts only.
12. Miller and Penny, [Hazards in handling acetylene in chemical processes, particularly under pressure](https://www.icheme.org/media/8404/i-paper-13.pdf), IChemE Symposium on Chemical Process Hazards, 1960. Section on diluents read. Free to read; all rights reserved, facts only.
13. NOAA, [CAMEO Chemicals, Vinyl isobutyl ether](https://cameochemicals.noaa.gov/chemical/1696). Datasheet read in part.
14. University of California, Irvine, [Peroxide-forming chemicals reference guide](https://ehs.uci.edu/safety/_pdf/peroxide-forming-chemicals-reference-guide.pdf), 2024. Tables 1 and 2 read; facts only.
15. NOAA, [CAMEO Chemicals, Sodium methylate](https://cameochemicals.noaa.gov/report?key=CH4505). Datasheet read in part.
16. [Vinyl Ethers, Ullmann's Encyclopedia of Industrial Chemistry](https://doi.org/10.1002/14356007.a27_435.pub3). Scope pointer from #1711; not accessed for this brief, and no values used.
17. Library records at the time of writing: `coverage.yaml`, `chemicals.yaml` and the process folders named above.
