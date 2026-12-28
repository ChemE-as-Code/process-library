# Methylcellulose and mixed methylcellulose ethers

Discovery brief for #720 · P2 · Established commercial family · Model maturity unassessed.

Use methylcellulose (MC) powder as the reference. Compare the mixed ethers at the same dry powder gate. **ASSUMED** below identifies proposed design choices. **OPEN** identifies evidence needed before closing material or energy balances.

## Library overlap

See [parent #900](https://github.com/ChemE-as-Code/process-library/issues/900) and the [sibling #719 carboxymethylcellulose brief](719-carboxymethylcellulose.md). The [coverage list](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/coverage/candidates.yaml) ranks `methyl-cellulose` at 836 and links it to the [open Tier-0 activity](https://github.com/ChemE-as-Code/process-library/blob/main/lci/open/chemicals-organics-b3.yaml) `methyl-cellulose-chloromethane`. That gas-liquid estimate assumes DS 1.8 and 50% reagent efficiency. The proposed pressure slurry covers the same product with a different reaction medium and recovery loop. Compare both per kg of dry MC and determine slurry efficiency independently.

## Grade selection

Methoxyl degree of substitution (DS) counts methylated hydroxyl sites per anhydroglucose unit on average. Molar substitution (MS) counts incorporated moles of the specified oxide per mole of anhydroglucose units [2, col. 2, lines 59–66 and col. 3, lines 1–6]. Neither measure gives the amount of reagent charged.

| Product | Substitution basis | Change to reactor feeds and wash liquor |
| --- | --- | --- |
| MC | Conventional commercial METHOCEL A4M, methoxyl DS 1.83 [1, col. 18, Table 5]. No hydroxyalkyl substitution. | Chloromethane alone as etherifying agent. No oxide-derived glycol load. |
| Hydroxypropyl methylcellulose (HPMC, hypromellose) | Methoxyl DS 1.1–1.8 and hydroxypropyl MS 0.10–0.7. Preferred mixed-ether range covering HPMC [2, col. 3, lines 10–21]. Specific grade **OPEN**. | Meter propylene oxide separately. **ASSUMED** track propylene glycols in the liquor. |
| Hydroxyethyl methylcellulose (HEMC, also MHEC) | Methoxyl DS 1.42 and hydroxyethyl MS 0.31 for the wet intermediate in [2, col. 6, lines 15–21]. | Meter ethylene oxide separately. Track ethylene glycols and their methyl ethers in the liquor [3, col. 5, lines 3–23]. |

**ASSUMED** target a cooled, free-flowing milled powder that dissolves in cold water. Verify substitution after finishing. **OPEN** obtain buyer limits for substitution, solution viscosity at defined concentration and temperature, residual chloride, moisture, volatiles and particle size. The sample values identify comparison cases only.

The cited preparation makes the special grade MC-10 (DS 1.88) [1, cols. 17–18, Table 5]. Per mole of anhydroglucose, stage one charges 1.8 mol NaOH, then 1.5 mol dimethyl ether and 2.3 mol chloromethane [1, col. 17, lines 42–50]. Stage two adds 3.4 mol chloromethane, then 2.9 mol NaOH [1, col. 17, lines 55–61]. These doses document MC-10 only. The dimethyl ether charge alone does not establish its use as a bulk slurry diluent.

## First flowsheet

1. **Receive and activate.** Start with purchased dissolving wood pulp, grind and mix with aqueous caustic soda to form alkali cellulose. **ASSUMED** use the 50 wt% NaOH solution in the MC example [1, col. 17, lines 37–50]. **ASSUMED** purified cotton linters are an alternate feed. **OPEN** specify dry cellulose assay, moisture and pulp viscosity, caustic assay tolerance and purity and water limits for chloromethane (methyl chloride, library entry `chloromethane-1`) and each oxide. Exclude upstream feed manufacture.
2. **Etherify.** **ASSUMED** use an agitated pressure slurry with dimethyl ether as diluent. Retain staged caustic and chloromethane addition [1, col. 17, lines 40–66]. For mixed grades add the selected oxide during etherification. Slurry solids loading, doses and grade-specific sequence are **OPEN**. A gas-phase route would require gas circulation and a different heat-removal design and is outside this first case.
3. **Recover volatiles.** Chloromethane side reactions form methanol and dimethyl ether [3, col. 1, lines 44–50]. Chloromethane and dimethyl ether boil about 1 K apart and cannot be separated by ordinary distillation [4, D-008]. **ASSUMED** flash before aqueous workup, condense in a closed system and recycle the mixture with a purge to treatment. Route noncondensables to vent treatment and check residual oxide in both phases. **OPEN** quantify dimethyl ether build-up and set the purge rate and allowable chloromethane loss. Distinguish newly formed dimethyl ether from circulating solvent. Account for methanol in condensate and wash liquor.
4. **Wash and dewater.** **ASSUMED** follow the MC-10 workup. Neutralize residual alkali with formic acid and hot-wash MC to a chloride endpoint [1, col. 18, lines 15–21]. HEMC also has a documented hot wash [3, col. 5, lines 7–23]. **ASSUMED** use the same hot filtration and cake washing train for all grades, without an alcohol loop. Keep the polymer flocculated above its grade-specific flocculation point so it stays on the filter while sodium chloride and soluble organics leave in aqueous filtrate. A4M gels at 55 °C, compared with 38–44 °C for SGA16M (DS 1.95) and 28 °C for MC-10 [1, col. 22, lines 19–26 and Table 8 notes]. **OPEN** test A4M washing above 55 °C and verify the flocculation threshold in actual wash liquor for each grade before sharing equipment or wash rates.
5. **Finish.** Cool, dry and mill [1, col. 18, lines 17–21]. **ASSUMED** screen and collect powder for packing. Include dryer exhaust and mill dust collection in the boundary. End at powder, wastewater, captured fines and treated gas outlets.

## Source register

1. [US 9,216,191 B2](https://patents.google.com/patent/US9216191B2/en) — MC preparation and commercial samples. Read cited portions of printed columns 17–18 and 22. US patent disclosure, public factual use only, no licence to practise implied.
2. [US 7,683,110 B2](https://patents.google.com/patent/US7683110B2/en) — cellulose ether finishing, substitution definitions and HEMC example. Read cited portions of printed columns 2–3 and 6. US patent disclosure, public factual use only, no licence to practise implied.
3. [US 4,672,113 A](https://patents.google.com/patent/US4672113A/en) — industrial cellulose ether liquor treatment and HEMC impurities. Read cited portions of printed columns 1 and 5. US patent disclosure, public factual use only, no licence to practise implied.
4. [Chloromethane design decisions](https://github.com/ChemE-as-Code/process-library/blob/main/processes/chloromethane-1/DESIGN.md) — D-008, dimethyl ether separation.

## Open points and next deliverable

**OPEN** measure wash water per dry product, cake moisture, polymer losses and chloride removal by grade. Establish solvent recovery and purge composition, chloromethane vent loads before and after treatment, dust capture and fines disposition. Confirm reagent conversion and side-product splits independently of product DS and MS.

Next deliverable is a reviewed MC block flowsheet with a stream register and grade-specific changes for HPMC and HEMC. Verify the recovery boundary and wash tests before assigning flows or duties.
