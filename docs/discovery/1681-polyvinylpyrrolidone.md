# Polyvinylpyrrolidone (PVP) and N-vinyl lactam polymers

**First model proposed for [#1681](https://github.com/ChemE-as-Code/process-library/issues/1681)** (parents [#306](https://github.com/ChemE-as-Code/process-library/issues/306) and [#174](https://github.com/ChemE-as-Code/process-library/issues/174)): soluble PVP homopolymer of K value 30, made by semi-batch radical polymerisation of N-vinyl-2-pyrrolidone (NVP) in water with hydrogen peroxide and ammonia, then spray-dried to powder. No process ID is reserved. Calculation maturity and review are not assessed.

Three results shape the next step:

- **Drying dominates the heat demand.** A 30 wt% solution leaves about 2.3 t of water to evaporate per tonne of dry polymer. The dryer needs roughly 12 times the heat that polymerisation releases, using the ASSUMED heat of polymerisation [below](#heat).
- **The monomer route matters.** In the patent used as the anchor, NVP made with acetylene gave a lower K value and about 26 times more residual monomer than the best acetylene-free monomer [1]. The [#1675 brief](1675-n-vinyl-2-pyrrolidone.md) selects the acetylene route, so its product may miss the residual-monomer limit without a finishing step.
- **Ammonia is a trade-off.** It evaporates and leaves no ash, but it can form hydrazine, which the EU food-additive specification limits to 1 mg/kg [2, 3].

## Route and grade

| | Water, hydrogen peroxide (selected) | Organic solvent, organic peroxide or azo initiator |
| --- | --- | --- |
| Example | NVP, 2% ammonia and 4% H2O2 dosed in six portions, 5 min apart, into water at 100 °C, then held 2 h. K 30 [1, Example 1] | NVP in isopropanol (70:30 by mass) with 1% tert-butyl hydroperoxide at the boil, 88–96 °C. K 29.5 [4, Example 1] |
| Residual monomer | 2 ppm in the solution [1] | Below 0.5% [4] |
| Work-up | Spray drying of the aqueous solution | Spray drying directly, or steam stripping of the solvent into water first [4] |
| Advantage | No solvent loop, no flammable solvent | Low 2-pyrrolidone content reported for alcohol solvents [5] |
| Drawback | 2-pyrrolidone from end groups and from monomer hydrolysis [3, 5]; large water duty | Solvent recovery and flammable vapour; described as more expensive [5] |

**Reason for the choice.** The aqueous route is the one the issue calls dominant, needs only three feeds besides water, and has an example with every charge stated. K 30 is selected because it is a medium grade with that complete example. The initiator dose, temperature and pH set the K value: more peroxide gives shorter chains, higher pH gives longer ones [3, 5].

**Sodium hydroxide instead of ammonia** avoids hydrazine [3]. However, Example 4 of [3] adds 41 parts of 5% NaOH to 475 parts of NVP. The sodium alone is then 0.25 wt% of the polymer (calculated), above the 0.1% total ash limit [2], unless ion exchange removes it. That makes it a variant, not the reference.

**Variants, named but not balanced:**

- **NVP–vinyl acetate copolymer:** one patent makes it over a range of molar masses in water or alcohol with tert-butyl peroxypivalate as the only initiator [6].
- **Crosslinked insoluble grade (PVPP, crospovidone):** a separate product with its own EU specification, made with a caustic catalyst or a divinyl crosslinker [2].
- **PVP–iodine:** a downstream solid blend. One example mixes 17.6% iodine on PVP solids and heats at 90 °C for 15 h [4, Example 6].
- **Polymers of vinylcaprolactam, vinylimidazole and vinylcarbazole:** out of scope until evidence of industrial production is found.

## Boundary and basis

**Product gate: dried powder**, before packing. The 30 wt% solution is an intermediate. It could be sold as a second product, but the powder covers the full energy demand and has a published specification.

| Item | Value | Evidence |
| --- | --- | --- |
| Basis | 1 t dry PVP solids, shipped as 1.042 t of powder | Calculated |
| Moisture | 4 wt% | ASSUMED; limit is 5% [2]; 3.9% in one spray-dried example [4] |
| K value | 30 | [1, Example 1] |
| Nitrogen | 11.5–12.8% on the anhydrous basis | [2], E 1201; the balance gives 12.6% |
| Residual NVP | at most 10 mg/kg | [2] |
| Hydrazine | at most 1 mg/kg | [2] |
| Aldehyde, as acetaldehyde | at most 500 mg/kg | [2] |
| Total ash | at most 0.1% | [2] |
| Polymer solution | 30 wt% solids | Calculated from the charges in [1] |
| Capacity | 5,000 t/a dry PVP, 1,000 batches/a of 5 t | ASSUMED. One producer's website claims 10,000 t/a [7] |
| Geography | European Union | ASSUMED, to match the specification |

The food-additive specification is a convenient open quality target. Pharmaceutical grades follow pharmacopoeias, which were not read.

**Inside:** monomer conditioning, initiator and ammonia make-up, reactor with reflux condenser, hold tank, filtration, spray dryer with exhaust treatment, powder handling under dry conditions.

**Outside:** NVP production, reagent production, wastewater treatment, packing, copolymerisation, crosslinking and iodine blending.

### Feeds and library suppliers

| Feed | Gate state | Possible supplier |
| --- | --- | --- |
| NVP | The stabilised liquid distillate that is the product of the #1675 brief | [#1675](https://github.com/ChemE-as-Code/process-library/issues/1675). Its assay, stabiliser and dose are still open |
| Hydrogen peroxide | 50 wt% in water, diluted on site to 4 wt% | `hydrogen-peroxide-1` makes this strength. Its stabilisers and metal traces need checking |
| Ammonia | 25 wt% in water, diluted on site to 2 wt% | `ammonium-hydroxide-1` makes this strength, as a technical grade. Purity for food use is unconfirmed |
| Vinyl acetate | Not used in the homopolymer | `vinyl-acetate-1` (99.99 wt%) could feed the copolymer variant |
| Water | Demineralised | Utility |

**Stabiliser.** An inhibitor for storage lowers the polymer yield and is usually removed by distilling the monomer [8]. That patent works with, for example, 10 ppm of N,N′-di-sec-butyl-p-phenylenediamine. The brief therefore keeps a **monomer conditioning step** inside the boundary, with its loss and duty left open. If #1675 can deliver fresh unstabilised distillate next door, the step falls away.

**Monomer quality.** Reference [1] recommends at least 99.7 wt% NVP with at most 500 ppm gamma-butyrolactone. The acetylene-based sample in [1] had 99.66 wt% purity and contained methylated NVP. It gave K 25 and 52 ppm residual NVP in solution, against K 30 and 2 ppm. On solids that is about 174 against 6.7 mg/kg (calculated), and the limit is 10 mg/kg. The patent claims acetylene-free monomer, so an independent test is needed.

### Overlap

`coverage.yaml` has no entry for PVP or NVP. `polyvinyl-alcohol-1` ([#1153](https://github.com/ChemE-as-Code/process-library/issues/1153)) is the nearest process: also a radical vinyl polymerisation with drying, but with a methanol loop. [#1369](https://github.com/ChemE-as-Code/process-library/issues/1369) (polyvinyl acetate) and [#1120](https://github.com/ChemE-as-Code/process-library/issues/1120) (ethylene–vinyl acetate) share only the comonomer. [#737](https://github.com/ChemE-as-Code/process-library/issues/737) (2-pyrrolidone) is upstream of the monomer.

## Reactions

- **Polymerisation:** n C6H9NO → (C6H9NO)n
- **Hydrolysis in acid:** C6H9NO + H2O → C4H7NO (2-pyrrolidone) + C2H4O (acetaldehyde). The pH falls during polymerisation, so base is added to keep it at 7 or above [3].
- **End groups:** termination by peroxide leaves a hydroxyl end group, which later splits off 2-pyrrolidone [5].
- **Peroxide decomposition:** 2 H2O2 → 2 H2O + O2, used only to close the balance.

## Material balance per tonne of dry PVP

Charges come from Example 1 of [1], reading "6 times" as six portions of each feed. Per 126 g NVP that gives 294 g water, 0.24 g H2O2, 0.36 g NH3 and about 6 µg copper acetate (48 ppb of the monomer). The total is 30 wt% monomer, which supports the reading.

**ASSUMED:** 0.5% of the NVP hydrolyses; 1% of the dried solids is lost as fines and off-spec powder; all ammonia and acetaldehyde leave with vapour; 2-pyrrolidone stays in the powder; peroxide ends as water and oxygen; the feed is pure NVP. Copper is left out.

| In | kg | Out | kg |
| --- | ---: | --- | ---: |
| NVP | 1,011.29 | Dry product: polymer | 996.16 |
| Hydrogen peroxide, as 100% | 1.93 | Dry product: 2-pyrrolidone | 3.83 |
| Ammonia, as 100% | 2.89 | Dry product: residual NVP | 0.007 |
| Water, all sources | 2,359.67 | Moisture in product | 41.67 |
| | | Lost powder, including 0.42 water | 10.52 |
| | | Water evaporated | 2,317.78 |
| | | Acetaldehyde to vapour | 2.00 |
| | | Ammonia to vapour | 2.89 |
| | | Oxygen to vent | 0.91 |
| **Total** | **3,375.77** | **Total** | **3,375.77** |

The reagents are 3.9 kg of 50% peroxide and 11.6 kg of 25% ammonia solution. Their water is part of the water line. Hydrolysis consumes 0.82 kg water and peroxide forms 1.02 kg.

**Closure before rounding:** mass 3,375.768 kg in and out; nitrogen 129.824 kg in and out; carbon 655.720 kg in and out. The difference is zero, inside the 0.1% target. Molar masses are calculated from C 12.011, H 1.008, N 14.007 and O 15.999.

**Sensitivity**

| Case | NVP, kg | 2-Pyrrolidone in solids | Water evaporated, kg |
| --- | ---: | ---: | ---: |
| Ideal: no hydrolysis, no powder loss | 1,000.0 | 0 | 2,293 |
| Reference: 0.5% hydrolysis, 1% loss | 1,011.3 | 0.38 wt% | 2,318 |
| 2% hydrolysis, 1% loss | 1,014.9 | 1.54 wt% | 2,324 |

End groups may add more 2-pyrrolidone. If each mole of peroxide released one mole, the extra would be 0.48 wt% of the monomer (calculated). A recent patent application aims for less than 0.5 wt% in total and leaves peroxide out for this reason [5]. Treat 2-pyrrolidone as an open quality risk.

## Heat

**Polymerisation.** Two literature values disagree:

| Heat released | Method | Per tonne dry PVP |
| ---: | --- | ---: |
| 53 kJ/mol (**ASSUMED**, selected) | Differential scanning calorimetry, 1981 [9], paper not read | 480 MJ |
| 30.8 kJ/mol | Bulk photopolymerisation, 2002 [10], abstract only | 279 MJ |

Neither full paper was accessible, and neither value was confirmed for this aqueous recipe. The selected 53 kJ/mol is **ASSUMED, pending verification of reference [9]**. It is preferred because the higher value gives the larger cooling load. The cooling figures below follow from it. They are a **preliminary estimate, not a verified design basis**:

- The adiabatic temperature rise of the 30 wt% solution is about 39 K, with an ASSUMED heat capacity of 3.6 kJ/(kg K). At 100 °C and atmospheric pressure the batch would boil.
- Dosing all monomer within the 25 min of the example releases about 320 kW per tonne of PVP. For the 5 t batch that is 1.6 MW, as a preliminary cooling duty for reflux or jacket. With 30.8 kJ/mol it would be about 0.9 MW. Plant dosing will probably have to be slower.

**Drying.** An air balance uses 150 °C inlet and 90 °C outlet air, as in one PVP spray-drying test [4, Example 6]. ASSUMED: ambient air at 20 °C, solution at 70 °C, powder at 80 °C, solid heat capacity 1.5 and air heat capacity 1.01 kJ/(kg K), 5% heat loss, no heat recovery. The enthalpy of saturated water vapour at 90 °C is 2,660 kJ/kg and that of liquid water at 70 °C is 293 kJ/kg [14].

| Solids in the dryer feed | Water evaporated | Heat used by the dryer | Air | Air heater duty |
| --- | ---: | ---: | ---: | ---: |
| 30 wt% (reference) | 2.32 t | 5.8 GJ | 96 t | 12.5 GJ |
| 50 wt% (sensitivity) | 0.97 t | 2.4 GJ | 40 t | 5.3 GJ |

All figures are per tonne of dry PVP. The difference between heat used and heater duty leaves with the warm exhaust. Raising the solids content or recovering exhaust heat is the main lever, but viscosity limits what can be stirred and sprayed. Heating the reactor charge, electricity for fans, atomiser and agitator, and any vacuum duty are not estimated.

## Batch operation

The proposed train is one reactor feeding a buffer tank and a continuous spray dryer. Under [ADR 0035](../adr/0035-batch-processes-on-a-dedicated-train.md) it is described as a dedicated train, making this grade all year, with cleaning between its own batches included. A 5 t batch is about 17 t of solution. Cycle time, cleaning water and changeover between K grades are open; changeovers are outside that rule's scope.

## Hazards and effluents

- **Runaway:** if polymerisation stalls, unreacted monomer accumulates and can react at once. Dose monomer and initiator together, watch for a missing exotherm, and stop dosing on loss of cooling, stirring or initiator. No safe accumulation limit was found.
- **Monomer toxicity:** inhalation caused nasal, laryngeal and liver tumours in rats. IARC lists NVP and PVP in Group 3, not classifiable for humans [11]. Use closed transfer and exposure monitoring. This historical evaluation does not set a workplace limit.
- **Dust:** treat the dry organic powder as combustible until tested. No explosion data were found for K 30.
- **Oxygen and peroxide:** peroxide decomposition releases oxygen into the vapour space. Keep a nitrogen sweep and keep metals out of peroxide storage.
- **Moisture:** the powder is hygroscopic; dry conveying and sealed packing are needed.
- **Dryer exhaust:** up to 2.9 kg ammonia and 2.0 kg acetaldehyde per tonne, about 30 and 21 mg per kg of dry air, plus fines. It needs a filter and a wet scrubber.
- **Water:** scrubber blowdown and rinse water carry PVP, 2-pyrrolidone and ammonia. Flows and biological treatability are open.

## Weakest numbers

1. **Hydrolysed monomer, 0.5% (ASSUMED).** It sets the 2-pyrrolidone and acetaldehyde figures. No measurement for this recipe was found.
2. **Heat of polymerisation.** The selected 53 kJ/mol is ASSUMED until [9] is read, and the two values differ by a factor of 1.7. The cooling duty carries the same uncertainty.
3. **Powder loss, 1% (ASSUMED).** It sets most of the monomer consumption above 1 t/t.
4. **Dryer conditions.** They come from a small test and set the largest energy flow.
5. **Scale-up.** The recipe is a 0.5 L laboratory flask at 100 °C with rapid dosing.

## Open questions

- Which stabiliser and dose will #1675 deliver, and is distillation needed on site?
- Can acetylene-based NVP reach K 30 with at most 10 mg/kg residual monomer? Acid treatment can finish the job: one example cut 530 ppm to below 1 ppm at pH 2.7 and 90 °C in 2 h [12]. Neutralising the acid afterwards leaves salt, which counts against the 0.1% ash limit unless a volatile base is used.
- Does the ammonia recipe stay below 1 mg/kg hydrazine?
- How much ammonia stays in the powder as salt, and does the product meet the pH range of 3 to 7 [2]?
- Is food grade the right target, or should a pharmacopoeia grade be used?

## Data needed for a simulation

- **Kinetics:** rate against monomer, peroxide, copper, pH and temperature; chain transfer to peroxide; K value and molar-mass distribution against dose.
- **Side reactions:** hydrolysis rate from pH 6 to 9, end-group splitting, hydrazine formation.
- **Calorimetry:** heat of polymerisation in water at 30 wt% and accumulation during dosing.
- **Properties:** ASSUMED starting model is NRTL for NVP, water, 2-pyrrolidone and acetaldehyde, Henry's law for ammonia and oxygen, and Flory–Huggins for water activity over PVP. Solution viscosity against solids, K value and temperature is also needed.
- **Drying:** sorption isotherm, sticking temperature, particle size and fines recovery.
- **Utilities:** steam, cooling, power and nitrogen per tonne from a plant or vendor. No open plant benchmark was found.
- **Materials:** stainless steel is an ASSUMED starting point; check metal pick-up, since traces of copper and iron speed up peroxide decomposition [3].

**Single next deliverable:** a block flow diagram of the aqueous K 30 route from stabilised NVP to dried powder, carrying the balance above and marking the monomer conditioning, hydrolysis and dryer exhaust figures as open. A balanced flowsheet, inventory and 3D work wait for review of this brief.

## Source record

Facts are restated in our own words with attribution. No source text, tables or figures are reproduced, and no patent clearance is implied.

1. [US6391994B2](https://patents.google.com/patent/US6391994B2/en), production process for vinylpyrrolidone polymer. Read: description, monomer Table 1, Example 1, Comparative Example 4. Residual monomer is stated in ppm of the solution; converted here to solids.
2. [Commission Regulation (EU) No 231/2012](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32012R0231), Annex, entries E 1201 and E 1202. Read as first published; later amendments were not checked.
3. [US4786699A](https://patents.google.com/patent/US4786699A/en), PVP with alkali instead of ammonia. Read: description, Examples 1–8.
4. [US4027083A](https://patents.google.com/patent/US4027083A/en), PVP–iodine. Read: drying passages, Examples 1 and 6, and the example giving 96.1% powder solids.
5. [WO2023099232A1](https://patents.google.com/patent/WO2023099232A1/en), PVP with less than 0.5 wt% 2-pyrrolidone. Read: description and preparation examples. The result tables were not legible in the open text.
6. [US4520179A](https://patents.google.com/patent/US4520179A/en), NVP–vinyl acetate copolymers. Read: the introductory description, not the examples.
7. [Henan Pengfei New Materials](https://www.pf-pvp.com/), producer's website, read 2026-12-28. Unverified marketing claim, used only for scale.
8. [US9556136B2](https://patents.google.com/patent/US9556136B2/en), distillation of stabilised N-vinylamides. Read: description and examples.
9. Alberda van Ekenstein, Koetsier and Tan, European Polymer Journal 17 (1981) 845–850, [doi:10.1016/0014-3057(81)90187-7](https://doi.org/10.1016/0014-3057(81)90187-7). **Not read:** the publisher page refused access. The value comes from a web-search extract and must be checked in the paper, so the brief treats it as ASSUMED.
10. White, Hoyle, Jönsson and Mathias, Journal of Polymer Science Part A 40 (2002) 694–706, [doi:10.1002/pola.10142](https://doi.org/10.1002/pola.10142). Abstract only.
11. [IARC Monographs, volume 71 (1999)](https://www.inchem.org/documents/iarc/vol71/051-vin-2pyrrol.html), N-vinyl-2-pyrrolidone and polyvinyl pyrrolidone. Read: summary and evaluation.
12. [US5239053A](https://patents.google.com/patent/US5239053A/en), purification of vinyl lactam polymers. Read: description and the linear-polymer hydrolysis examples.
13. [Polyvinyl Compounds, Others, Ullmann's Encyclopedia](https://doi.org/10.1002/14356007.a21_743.pub2), pub2, Section 3, pp. 17–21. **Not accessed.** Scope lead from the issue author's reading; no number is taken from it.
14. [IAPWS R7-97(2012)](https://iapws.org/relguide/IF97-Rev.html), Industrial Formulation 1997 for water and steam. Evaluated with the open-source Python package `iapws` (`IAPWS97`): 2,659.5 kJ/kg for saturated vapour at 363.15 K and 293.0 kJ/kg for saturated liquid at 343.15 K. Cross-checked against the saturation table of the [NIST Chemistry WebBook](https://webbook.nist.gov/chemistry/fluid/), where interpolation between 74.24 and 91.46 °C gives the same vapour value within 1 kJ/kg.
