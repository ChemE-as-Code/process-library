# Methylcellulose and mixed methylcellulose ethers

Discovery brief for #720 · P2 · Established commercial family · Model maturity unassessed.

Use methylcellulose (MC) powder as the reference. Compare the mixed ethers at the same dry powder gate. **ASSUMED** below identifies proposed design choices. **OPEN** identifies evidence needed before closing material or energy balances.

## Grade selection

Methoxyl degree of substitution (DS) counts methylated hydroxyl sites per anhydroglucose unit on average. Molar substitution (MS) counts incorporated moles of the specified oxide per mole of anhydroglucose units [2, col. 2, lines 59–66 and col. 3, lines 1–6]. Neither measure gives the amount of reagent charged.

| Product | Substitution basis | Change to reactor feeds and wash liquor |
| --- | --- | --- |
| MC | METHOCEL SGA16M sample with methoxyl DS 1.95 [1, col. 22, lines 19–26]. No hydroxyalkyl substitution. | Chloromethane alone as etherifying agent. No oxide-derived glycol load. |
| Hydroxypropyl methylcellulose (HPMC, hypromellose) | Methoxyl DS 1.1–1.8 and hydroxypropyl MS 0.10–0.7. Preferred mixed-ether range covering HPMC [2, col. 3, lines 10–21]. Specific grade **OPEN**. | Meter propylene oxide separately. **ASSUMED** track propylene glycols in the liquor. |
| Hydroxyethyl methylcellulose (HEMC, also MHEC) | Methoxyl DS 1.42 and hydroxyethyl MS 0.31 for the wet intermediate in [2, col. 6, lines 15–21]. | Meter ethylene oxide separately. Track ethylene glycols and their methyl ethers in the liquor [3, col. 5, lines 3–23]. |

**ASSUMED** target a cooled, free-flowing milled powder that dissolves in cold water. Verify substitution after finishing. **OPEN** obtain buyer limits for substitution, solution viscosity at defined concentration and temperature, residual chloride, moisture, volatiles and particle size. The sample values identify comparison cases only. The MC preparation below does not establish a recipe for SGA16M.

## First flowsheet

1. **Receive and activate.** Start with purchased dissolving wood pulp, grind and mix with aqueous caustic soda to form alkali cellulose. Use the 50 wt% NaOH solution in the MC example [1, col. 17, lines 37–50]. **ASSUMED** purified cotton linters are an alternate feed. **OPEN** specify dry cellulose assay, moisture and pulp viscosity, caustic assay tolerance and purity and water limits for chloromethane (methyl chloride, library entry `chloromethane-1`) and each oxide. Exclude upstream feed manufacture.
2. **Etherify.** **ASSUMED** use an agitated pressure slurry with dimethyl ether as diluent. Retain staged caustic and chloromethane addition [1, col. 17, lines 40–66]. For mixed grades add the selected oxide during etherification. Dose and sequence are **OPEN**. A gas-phase route would require gas circulation and a different heat-removal design and is outside this first case.
3. **Recover volatiles.** Chloromethane side reactions form methanol and dimethyl ether [3, col. 1, lines 44–50]. **ASSUMED** flash to a closed condenser and recovery system before aqueous workup. Return separated chloromethane and diluent, route noncondensables to vent treatment and check residual oxide in both phases. Distinguish newly formed dimethyl ether from circulating solvent. Account for methanol in condensate and wash liquor.
4. **Wash and dewater.** Neutralize residual alkali with formic acid and hot-wash MC to a chloride endpoint [1, col. 18, lines 15–21]. HEMC also has a documented hot wash [3, col. 5, lines 7–23]. **ASSUMED** use the same hot filtration and cake washing train for all grades, without an alcohol loop. Keep the polymer flocculated above its grade-specific flocculation point so it stays on the filter while sodium chloride and soluble organics leave in aqueous filtrate. Verify this window especially for HPMC before sharing equipment or wash rates.
5. **Finish.** Cool, dry and mill [1, col. 18, lines 17–21]. **ASSUMED** screen and collect powder for packing. Include dryer exhaust and mill dust collection in the boundary. End at powder, wastewater, captured fines and treated gas outlets.

## Source register

1. [US 9,216,191 B2](https://patents.google.com/patent/US9216191B2/en) — MC preparation and commercial samples. Read cited portions of printed columns 17–18 and 22. US patent disclosure, public factual use only, no licence to practise implied.
2. [US 7,683,110 B2](https://patents.google.com/patent/US7683110B2/en) — cellulose ether finishing, substitution definitions and HEMC example. Read cited portions of printed columns 2–3 and 6. US patent disclosure, public factual use only, no licence to practise implied.
3. [US 4,672,113 A](https://patents.google.com/patent/US4672113A/en) — industrial cellulose ether liquor treatment and HEMC impurities. Read cited portions of printed columns 1 and 5. US patent disclosure, public factual use only, no licence to practise implied.

## Open points and next deliverable

**OPEN** measure wash water per dry product, cake moisture, polymer losses and chloride removal by grade. Establish solvent recovery and purge composition, chloromethane vent loads before and after treatment, dust capture and fines disposition. Confirm reagent conversion and side-product splits independently of product DS and MS.

Next deliverable is a reviewed MC block flowsheet with a stream register and grade-specific changes for HPMC and HEMC. Verify the recovery boundary and wash tests before assigning flows or duties.
