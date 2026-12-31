# Barrier polymers: ethylene-vinyl alcohol copolymer (EVOH) pellets

[Issue #1282](https://github.com/ChemE-as-Code/process-library/issues/1282) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[parent #306](https://github.com/ChemE-as-Code/process-library/issues/306) · priority P3

**Unreviewed discovery brief. No process ID is reserved and calculation maturity is not assessed.**

**Recommendation: model EVOH pellets with 32 mol% ethylene**, made by copolymerising ethylene and vinyl acetate in
methanol and then saponifying the copolymer with a little caustic soda.

- **One tonne of polymer needs at least 231 kg of ethylene, 1,503 kg of vinyl acetate, 532 kg of methanol and 35 kg of
  caustic soda** (*calculated*, before losses).
- **It gives more by-product than product:** 1,229 kg of methyl acetate, plus 71 kg of sodium acetate in the wash water.
  How the methyl acetate is used and allocated will dominate the inventory.
- **The route is industrial.** A UK permit describes a continuous plant designed for 25,000 t/a [1].
- **Energy and actual solvent losses are OPEN.** We found no public plant figure.

Numbers in brackets refer to the [source register](#source-register). *Calculated* marks our arithmetic, **ASSUMED** our
own choices and **OPEN** what we could not source. Tonnes are metric; the companies' "tons" are taken as metric.

## Product and why this one

| Item | Reference | Basis |
| --- | --- | --- |
| Functional unit | 1,000 kg of dry EVOH polymer as pellets, unpacked, at the plant gate | **ASSUMED** |
| Ethylene content | 32 mol% | A sold grade, EVAL F101B [2] |
| Degree of saponification | 99.98 mol% | Value in [3], ¶0162, stated there as a minimum. The grade's own value is **OPEN** |
| Grade properties | 1.19 g/cm³, melts at 183 °C, melt flow 1.6 g/10 min (190 °C, 2.16 kg) | [2] |
| Moisture, additives, residual solvent | Left out of the balance | **OPEN** |

"Barrier polymers" is a class of products, so one had to be chosen:

- **PVDC is out** because [brief 1213](1213-polyvinylidene-chloride.md) already covers it.
- **Fully hydrolysed polyvinyl alcohol** is a different product, made without ethylene:
  [`polyvinyl-alcohol-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/polyvinyl-alcohol-1/process.yaml).
  [Brief 995](995-polyvinyl-fibre.md) spins that polymer into fibre.
- **EVA** in [brief 1120](1120-ethylene-vinyl-acetate.md) is a mostly-ethylene resin made at high pressure without solvent.
  The copolymer here is mostly vinyl acetate, is made in methanol and is never sold.
- **Vinyl acetate** is a purchased feed, already modelled in
  [`vinyl-acetate-1`](https://github.com/ChemE-as-Code/process-library/blob/main/processes/vinyl-acetate-1/process.yaml).

## Industrial deployment

| Producer and site | Stated capacity | Source |
| --- | --- | --- |
| Mitsubishi Chemical, Saltend, UK | Designed for **25,000 t/a**, continuous. A second line of 18,000 t/a was applied for in 2023; its status is **OPEN** | [1], pp. 3 and 16; [4] |
| Kuraray, Texas, USA | 58,000 t/a in 2023, with 5,000 t/a more announced | [5], capacity table |
| Kuraray, Antwerp, Belgium | 35,000 t/a in 2023, with 5,000 t/a more announced | [5], capacity table |
| Kuraray, Okayama, Japan | 10,000 t/a in 2023 | [5], capacity table |
| Noltex (Mitsubishi), Texas, USA | 41,000 t/a after an expansion planned for 2020 | [6] |

These are capacities, not output. The permit confirms the same route as this brief. The other rows prove
EVOH production, but we did not find a public description of each plant's route.

**ASSUMED** model scale: 25,000 t/a, to match the permitted plant.

## Route

1. **Copolymerise** in a stirred, cooled vessel. A pilot example ran at 60 °C and 43 kg/cm² gauge (about 4.2 MPa) for
   6 h with an azo initiator [7, ¶0020].
2. **Flash off ethylene** and recycle it. **Strip vinyl acetate** with methanol vapour and recycle it [7, ¶0024; 8, col. 7].
3. **Saponify** in a column with caustic soda in methanol. Methanol vapour carries the methyl acetate overhead
   [7, ¶0025; 8, col. 8].
4. **Replace part of the methanol with water** by blowing in steam, then extrude strands into a cold water and methanol
   bath and cut them into pellets [7, ¶0026; 8, col. 8].
5. **Wash** out the sodium acetate, treat with dilute acetic acid, spin off the water and dry [7, ¶0027; 8, col. 8].
   Saltend uses a fluidised bed and then hoppers with circulating hot nitrogen [9, p. 15].
6. **Recover methanol** by distillation and draw off a methyl acetate and methanol mixture [1, p. 3; 9, pp. 17–18].

**The catalyst has two industrial options.** Saltend changed from caustic soda to sodium methylate [9, pp. 16–17]. This brief
keeps caustic because its dose is sourced. Sodium methylate from `sodium-methoxide-1` is the first variant to study.

## Process boundary

| Inside | Outside |
| --- | --- |
| Copolymerisation, ethylene flash and compression, vinyl acetate stripping | Making ethylene, vinyl acetate, methanol and caustic soda |
| Saponification, solvent exchange, strand forming, pelletising, washing, drying | Packing, film extrusion, multilayer packaging, use and end of life |
| Recovery of methanol, and of vinyl acetate from its methanol azeotrope | Hydrolysis of methyl acetate to acetic acid and methanol |
| Off-gas collection, scrubbers and waste-water collection | Flare, waste-water works and boiler, linked as services |

**Gate:** dried pellets entering the product silo.

| Stream | Fate | Evidence |
| --- | --- | --- |
| Ethylene, vinyl acetate, methanol | **Purchased**, with unreacted monomer and solvent **recycled** | [1], p. 3; [9], pp. 12 and 17 |
| Caustic soda, initiator, acetic acid, nitrogen, demineralised water | **Purchased** or supplied as utilities | [7], ¶0020–0027; [9], pp. 15 and 28 |
| Methyl acetate with methanol | **Co-product.** Saltend sends it to the neighbouring acetyls producer | [1], p. 3; [9], p. 18 |
| Sodium acetate | **Waste** in the pellet wash water. We found no recovery or sale | [3], ¶0162–0164; discharge route in [1], p. 23 |
| Distillation residues | **Waste**, burnt as secondary boiler fuel | [1], p. 3 |
| Reactor purge and vent gas | **Waste**, flared | [1], p. 3; [9], p. 13 |
| Off-specification product and flushed polymer solution | **Waste**, disposed of off site | [1], p. 3 |

## Screening mass balance

Basis: 1,000 kg of dry polymer, complete monomer recovery and no losses. All values are *calculated*.

**Molar masses, g/mol:** ethylene 28.053, vinyl alcohol unit 44.053, vinyl acetate 86.090, methanol 32.042,
methyl acetate 74.079, caustic soda 39.997, sodium acetate 82.034.

**Reactions of an acetate unit** (Ac is acetyl):

- Methanolysis: –CH₂CH(OAc)– + CH₃OH → –CH₂CH(OH)– + CH₃OAc
- Net effect of the caustic: –CH₂CH(OAc)– + NaOH → –CH₂CH(OH)– + NaOAc

**Steps:**

1. Mean unit mass: 0.32 × 28.053 + 0.68 × (0.9998 × 44.053 + 0.0002 × 86.090) = 38.939 g/mol.
2. Units per tonne: 1,000 / 38.939 = 25.681 kmol, so 8.218 kmol of ethylene and 17.463 kmol of vinyl acetate.
3. Acetate groups removed: 17.463 × 0.9998 = 17.460 kmol.
4. Caustic soda: the crude polymer solution holds 2 kg of sodium, as acetate, per 100 kg of EVOH [3, ¶0162]. That is
   20 / 22.990 = 0.870 kmol per tonne, or 0.050 mol per mol of vinyl acetate units. We take all of it as fed caustic.
5. Methanol consumed, equal to methyl acetate formed: 17.460 − 0.870 = 16.590 kmol.

| In | kg/t | Out | kg/t |
| --- | ---: | --- | ---: |
| Ethylene, 8.218 × 28.053 | 230.5 | EVOH polymer | 1,000.0 |
| Vinyl acetate, 17.463 × 86.090 | 1,503.4 | Methyl acetate, 16.590 × 74.079 | 1,229.0 |
| Methanol, 16.590 × 32.042 | 531.6 | Sodium acetate, 0.870 × 82.034 | 71.4 |
| Caustic soda (100%), 0.870 × 39.997 | 34.8 | | |
| **Total** | **2,300.3** | **Total** | **2,300.3** |

**Residual: 0.0 kg/t.** It closes because both sides follow the same reactions, so it checks the arithmetic and not a plant.

**How sure is the caustic dose?** A second patent adds 1 part of caustic soda to 100 parts of a 45 wt% copolymer
solution [8, cols. 7–8]. At its 34 mol% ethylene this is 0.056 mol per mol of vinyl acetate units, close to our 0.050. Both patents
are Kuraray's, so they are not independent. The range preferred for continuous plants is 0.005–0.1 [3, ¶0040]:

| Caustic, mol per mol vinyl acetate units | Caustic, kg/t | Methanol, kg/t | Methyl acetate, kg/t | Sodium acetate, kg/t |
| ---: | ---: | ---: | ---: | ---: |
| 0.005 | 3.5 | 556.7 | 1,286.9 | 7.2 |
| **0.050 (reference)** | **34.8** | **531.6** | **1,229.0** | **71.4** |
| 0.1 | 69.9 | 503.5 | 1,164.0 | 143.3 |

### What circulates

The balance above hides large recycles. Two continuous pilot runs give the liquid leaving the reactor. We scale them to the
1,734 kg of copolymer (230.5 + 1,503.4) behind one tonne of EVOH.

| | Chang Chun [7], ¶0020–0023 | Kuraray [8], col. 7 |
| --- | ---: | ---: |
| Ethylene in the copolymer | 32 mol% | 34 mol% |
| Copolymer / vinyl acetate / ethylene / methanol, wt% | 32.2 / 54.7 / 10.7 / 2.5 | 46 / 32 / 8.7 / 10 |
| Vinyl acetate converted per pass | 34% *calculated* | 55% stated |
| Vinyl acetate to recover, kg/t EVOH | 1,734 × 54.7 / 32.2 = **2,946** | 1,734 × 32 / 46 = **1,206** |
| Dissolved ethylene to recover, kg/t EVOH | 576 | 328 |

The first run is consistent with itself: its 7.6 kg/h vinyl acetate feed gives 9.2 kg/h of liquid, and 2.5% of that is the
0.23 kg/h of methanol fed. The second column is approximate because it applies a 34 mol% run to our 32 mol% grade.

- **Loss of recycled monomer matters.** Losing 1% of the recovered vinyl acetate adds 12–29 kg/t, or 0.8–2.0% of the net feed.
- **Methanol circulates too.** The stripper overhead is 60 wt% vinyl acetate and 40 wt% methanol [8, col. 7], so
  800–1,960 kg/t of methanol travels with the vinyl acetate.
- **The saponified solution holds 26.5 wt% solids** [7, ¶0025], which means 1,000 × (1 / 0.265 − 1) = 2,770 kg/t of
  methanol, taking the liquid as pure methanol.

## Energy, losses, emissions and hazards

| Topic | What we can say | Status |
| --- | --- | --- |
| Steam and electricity | The permit asks for annual energy reports [1, p. 25], but we found none published. Saltend uses four steam pressures and reuses methanol vapour as a heat source [9, pp. 28–29] | **OPEN** |
| Nearest library figure | `polyvinyl-alcohol-1` takes 3.25 kWh of steam per kg of polymer before allocation. It has a similar solvent loop but no ethylene | Analogy only |
| Methanol to air | Limit of 4,100 kg/a [1, p. 24]. At 25,000 t/a this is 0.16 kg/t | Sourced limit, not a measured emission |
| Acetic acid and dust to air | Limits of 3,150 and 300 kg/a [1, p. 24], or 0.13 and 0.012 kg/t on the same basis | Sourced limits |
| Solvent in condensed off-gas | 130 kg/day, about 80% methanol and 15% vinyl acetate [9, p. 14]. Over 365 days and 25,000 t/a: 1.9 kg/t. Part is recovered, part burnt | Sourced flow, **ASSUMED** operating days and output |
| Total solvent and monomer loss, flared gas | | **OPEN** |
| Wash water | Pilot runs use 15 kg per kg of pellets in one stage [8, col. 8], or four washes of 2 kg per kg of wet pellets [7, ¶0027]. Plant use is **OPEN** | Pilot scale |
| Side products | Vinyl acetate and methanol also form acetaldehyde and methyl acetate in the reactor [7, ¶0003]. The amount is not in our balance | **OPEN** |

**Main hazards**

- **Ethylene under pressure.** In May 2018 a reactor at Kuraray's Texas EVOH plant over-pressured during start-up. Its relief
  system released 2,347 lb (1,065 kg) of ethylene, which ignited and injured 23 workers. The horizontal relief outlet
  pointed at a work area [10, pp. 9–10 and 27].
- **Flammable liquids.** Vinyl acetate, methanol and methyl acetate are held and distilled in large recycles.
- **Exothermic polymerisation.** The reaction needs steady heat removal [7, ¶0003]. Loss of cooling and
  monomer stored without inhibitor need study.
- **Methanol is toxic, caustic soda is corrosive, and dry polymer dust may be combustible.** Dust data for EVOH are **OPEN**.

No hazard study was done.

## What a sourced entry would replace

The library has a screening activity, `ethylene-vinyl-alcohol`, in
[`lci/open/polymers.yaml`](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/polymers.yaml).
It describes the same 32 mol% grade as ethylene plus finished polyvinyl alcohol. No plant works that way. Leave it unchanged for now.

| Per kg of EVOH | Screening activity | This brief, before losses |
| --- | ---: | ---: |
| Ethylene, kg | 0.235 | 0.231 |
| Vinyl acetate, kg | 0.785 × 1.9544 = 1.534 | 1.503 |
| Methanol, kg | 0.785 × 0.7277 = 0.571 | 0.532 |
| Caustic soda, kg | None | 0.035 |
| Methyl acetate, kg | Not credited, no burden shared | 1.229, needs an allocation |
| Steam, kWh | 0.785 × 3.0 + 2.1 / 3.6 = 2.94 | **OPEN** |
| Electricity, kWh | 0.785 × 0.3 + 0.25 = 0.49 | **OPEN** |
| Loss | 2% **ASSUMED** | **OPEN** |

The screening columns follow the chain through the library's `polyvinyl-alcohol-from-vinyl-acetate` activity. **All of its steam,
electricity and loss values are ASSUMED.** It also counts two polymerisations with solvent recovery, while a real plant has one.

A sourced entry would replace the polyvinyl alcohol proxy, both sets of energy guesses and the 2% loss, and
would add caustic, sodium acetate and the methyl acetate co-product.

## Library links

| Need | Existing process |
| --- | --- |
| Ethylene | `ethylene-1` |
| Vinyl acetate | `vinyl-acetate-1` |
| Methanol | `methanol-1` |
| Caustic soda | `chlor-alkali-1` |
| Sodium methylate (variant) | `sodium-methoxide-1` |
| Acetic acid for the pellet treatment | `acetic-acid-1` |
| Nitrogen | `asu-1` |
| Demineralised water | `demineralised-water-1` |
| Steam | `utility-steam-ng-boiler` |
| Methyl acetate and methanol separation | Design precedent in `polyvinyl-alcohol-1`, not a feed |
| Azo initiator | No producing process identified here. About 1.3 kg/t, *calculated* from [7], ¶0020 |

## Open points

1. Steam, electricity and cooling per tonne from a real plant.
2. Total loss of vinyl acetate, methanol and ethylene, and the flared amount.
3. Methyl acetate: composition as sold, price, and whether to allocate or to include its hydrolysis. Hydrolysis would return
   methanol to the plant and acetic acid to vinyl acetate production.
4. Current catalyst choice: caustic soda or sodium methylate, and the dose at plant scale.
5. Wash-water volume and the treatment of its sodium acetate.
6. Vapour-liquid data for the vinyl acetate, methanol and ethylene mixtures with dissolved polymer.
7. Degree of saponification, additives and moisture of the sold grade.
8. Emission amounts for the Texas EVOH plant. The state's permit summary (permit 9576) returned "not found" when we opened it.
9. The Kirk-Othmer chapter *Barrier Polymers* was used as a title only. We did not open it.

## Recommended next step

**Build a concept-level balance for 25,000 t/a, starting from the structure of `polyvinyl-alcohol-1`.** Add the ethylene loop, the
saponification column and the pellet wash, and compute the column duties. Test the two reactor cases above, since the lower
conversion more than doubles the vinyl acetate to recover. Settle the methyl acetate allocation before publishing an inventory.

Request the Saltend application and annual returns from the Environment Agency's public register first. They may
close open points 1 and 2.

## Source register

All sources were opened on 2026-12-30. Only facts and numbers were used, in our own words.

| No. | Source | Used for | Reuse basis |
| --- | --- | --- | --- |
| 1 | Environment Agency, [variation and consolidation notice EPR/KP3706LM/V002](https://assets.publishing.service.gov.uk/media/60fe942cd3bf7f0448719dd0/Variation_Notice_KP3706LM-V002.pdf), July 2021 | PDF p. 3 process and capacity; p. 16 activity limits; p. 23 Table S3.3; p. 24 Table S3.4; p. 25 Table S4.3 | UK public-body document, facts only |
| 2 | Kuraray, [EVAL F101B data sheet](https://eval.kuraray.com/wp-content/uploads/2021/11/tds_eval__f101b.pdf), 2020-08-07 | Title, standard and thermal properties | Copyright, facts only |
| 3 | Kuraray, [EP 1 547 744 B1](https://data.epo.org/publication-server/rest/v1.2/patents/EP1547744NWB1/document.pdf) | ¶0040 caustic range; ¶0162–0164 sodium in the crude solution, washing | Patent, facts only |
| 4 | Environment Agency, [application advertisement EPR/KP3706LM/V003](https://www.gov.uk/government/publications/hu12-8ds-mitsubishi-chemical-uk-limited-environmental-permit-application-advertisement-eprkp3706lmv003/hu12-8ds-mitsubishi-chemical-uk-limited-environmental-permit-application-advertisement-eprkp3706lmv003), 2023 | "Details of the application": second line | Open Government Licence v3.0, facts only |
| 5 | Kuraray, [capacity announcement](https://www.kuraray.com/news/2023/230809), 2023-08-09 | Production capacity table | Copyright, facts only |
| 6 | Mitsubishi Chemical, [Noltex expansion](https://us.mitsubishi-chemical.com/mitsubishi-chemical-to-boost-u-s-production-of-soarnol-evoh-resin/) | First paragraph | Copyright, facts only |
| 7 | Chang Chun Petrochemical, [EP 1 645 574 A1](https://data.epo.org/publication-server/rest/v1.2/patents/EP1645574NWA1/document.pdf) | ¶0003 background; ¶0020–0027 Example 1 | Patent, facts only |
| 8 | Kuraray, [US 6,683,148 B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6683148) | Cols. 7–8, Example | Patent, facts only |
| 9 | Environment Agency, [decision document EPR/KP3706LM/V002](https://assets.publishing.service.gov.uk/media/60f013a4d3bf7f568160ed2f/Decision_Document_KP3706LM-V002.pdf), 2021-07-05 | pp. 12–18 off-gas, drying, catalyst, recovery; pp. 28–29 steam | UK public-body document, facts only |
| 10 | US Chemical Safety Board, [Kuraray America final report](https://www.csb.gov/assets/1/6/kuraray_america_inc_final_report_2022-12-16.pdf), 2022-12-16 | pp. 9–10 event; p. 27 relief outlet | US government report, facts only |

Library values come from `lci/open/polymers.yaml`, `lci/open/chemicals-feeds-c2.yaml` and
`processes/polyvinyl-alcohol-1/process.yaml` (CC BY 4.0).
