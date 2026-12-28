# Dimethylsiloxane intermediates from dimethyldichlorosilane

[Issue #1706](https://github.com/ChemE-as-Code/process-library/issues/1706) · Proposed brief for review. No stable ID, maturity assessment or plant approval.

## Route and product decision

Keep one candidate with **continuous complete hydrolysis as the reference**. It exposes the mixed hydrolysate handoff directly and allows the acid outlet to be accounted for independently of a chloromethane plant. The staged hydrolysis in US5783718A provides an open comparator for the reaction section. Retain methanolysis as an alternative for an integrated site with a chloromethane return line. Both routes can use the same cyclics recovery section.

Use **one tonne of combined dry D4 and D5** at the recovery outlet. Octamethylcyclotetrasiloxane (D4) and decamethylcyclopentasiloxane (D5) have identical elemental mass fractions at any blend ratio. A tonne of mixed hydrolysate would require a chain count and water assay. Keep separate D4 and D5 cuts possible for merchant sale or polymer feed. Defer separate product records until grades are agreed.

## Battery limits

Proposed stream states and site arrangements are ASSUMED for discussion. Capacity, operating hours and geography remain open.

- Receive purified liquid dimethyldichlorosilane, (CH3)2SiCl2, with liquid water or methanol. Agree limits on trimethylchlorosilane (chain stopper), trifunctional species (branching) and heavies with the upstream fractionator.
- **Hydrolysis.** Contact water and silane in a circulating liquid reactor with heat removal. Separate aqueous hydrochloric acid promptly, wash or neutralise residual acid and dry the siloxane phase. Acid contact time affects the ring/chain split. Include acid collection and vent absorption. Export aqueous acid at a strength still to be specified.
- **Methanolysis.** Use a reaction column with methanol from methanol-1. Recover gaseous chloromethane for upstream reuse instead of exporting acid. Separate minor dimethyl ether (DME) for controlled purge or conversion. Withdraw silanol oligomers and return cyclics for a linear product campaign, or reverse the draw and return for cyclics.
- **Product options.** Transfer mixed liquid hydrolysate (hydroxyl-ended chains and rings) directly, or heat the chains with KOH to equilibrate and continuously distil off small rings. Condense and fractionate to liquid D4 and D5. Recycle recoverable off-cuts and account for heavy residue and spent base. Count only material crossing the gate. Exclude chlorine-ended partial hydrolysates, hydrogen-functional cohydrolysates and downstream chain extension to fluids, gums, rubbers or resins.
- **Shared services.** Screen steam for reboilers, cooling water for reactors and condensers, vacuum for cyclisation and power for circulation and vacuum equipment. Include wash effluent, scrubber liquor, noncondensables and siloxane losses in the next inventory. Utility rates and waste treatment destinations are unknown.

## Overlap and chlorine accounting

A check of `coverage.yaml` and the adjacent designs found no dedicated hydrolysate or D4/D5 route. The issue descriptions supplied with #1706 place this step between #522 and #1237 (silicone polymers). Silicon metal (#672) lies further upstream and fluorosilicones (#1355) are separate. No child issue proposed.

| Existing entry | Interface and exclusion |
| --- | --- |
| methylchlorosilanes-1 | Owns silicon direct synthesis and silane fractionation. Supply the purified cut and accept recovered CH3Cl there. |
| chloromethane-1 (#915) | Methanol hydrochlorination could recover CH3Cl outside the hydrolysis gate. Verify acid conditioning before coupling. |
| hydrogen-chloride-1 | Burner synthesis and absorption are separate. Recovered acid needs a quality check before substitution. |
| chlor-alkali-1 | Possible caustic supply for neutralisation. Exclude electrolysis and distinguish NaOH from cyclisation KOH. |

## Independent stoichiometric check

Let S = (CH3)2SiCl2 and D = (CH3)2SiO. For ring size n = 4 or 5, the ideal net reactions are

- Hydrolysis and condensation — n S + n H2O → Dₙ + 2n HCl.
- Methanolysis and condensation — n S + 2n CH3OH → Dₙ + 2n CH3Cl + n H2O.

ASSUMED pure feeds, complete recovery as rings, no side reactions or losses. Each retained linear chain instead has composition Dₙ + H2O, consuming one extra water molecule or reducing net water production accordingly. DME formation (2 CH3OH → CH3OCH3 + H2O) would also change the methanol and water totals.

Calculated kg per tonne of rings. HCl is solute mass. Excess process water and acid dilution water are excluded. Totals use unrounded masses.

| Route | Inputs (kg) | Outputs (kg) | Mass in / out (kg) | Cl in / out (kg) | Si in / out (kg) |
| --- | --- | --- | --- | --- | --- |
| Hydrolysis | S 1740.44 + water 242.94 | rings 1000 + HCl 983.39 | 1983.39 / 1983.39 | 956.20 / 956.20 | 378.75 / 378.75 |
| Methanolysis | S 1740.44 + methanol 864.20 | rings 1000 + CH3Cl 1361.69 + water 242.94 | 2604.64 / 2604.64 | 956.20 / 956.20 | 378.75 / 378.75 |

For each species multiply 1000 by its stoichiometric coefficient per D and its molar mass divided by that of D. All chlorine transfers to the carrier and all silicon to the rings.

**Integrated loop only.** Direct synthesis Si + 2 CH3Cl → S consumes the same 1361.69 kg CH3Cl that methanolysis returns per tonne. Hydrolysis can close the same loop via 2 HCl + 2 CH3OH → 2 CH3Cl + 2 H2O. Either closed case gives Si + 2 CH3OH → D + H2O per repeat, with zero net stoichiometric CH3Cl demand. Do not credit acid export as well as recycling its chlorine. Actual makeup depends on upstream coproducts, purge and recovery losses.

## Hazards and evidence needed

Water ingress into silane storage can cause vigorous HCl evolution (USCG). Keep dry transfer separate from controlled aqueous contact. HCl can injure airways and burn tissue (NIOSH). Review containment, scrubber capacity and wet-acid corrosion before selecting materials. The EU classifies D4 as suspected of damaging fertility (Repr. 2) and highly hazardous to aquatic life over the long term (Aquatic Chronic 1). D4 is identified in the EU as persistent, bioaccumulative and toxic (PBT) and very persistent and very bioaccumulative (vPvB). Track releases through vacuum exhaust and wastewater and check intended uses against REACH.

**Next deliverable for review** — a hydrolysis block flow diagram with an optional cyclics section and a separate methanolysis return loop. Agree hydroxyl content, water, residual chloride and ring purity with #1237. Seek open benchmarks for acid strength, ring distribution and energy per tonne. The theoretical balance cannot establish plant yield. Resolve reactor temperatures, pressures, contact times, conversion, selectivity, KOH lifetime and purge splits. Test an electrolyte model for aqueous HCl and a fitted activity-coefficient model for organic separations against measured liquid partitioning and vapour equilibria. Kinetics and oligomer property data remain open. Defer a balanced PFD and 3D work pending review.

## Source register

| Source and access | Licence and use |
| --- | --- |
| [Ullmann’s, Silicones](https://doi.org/10.1002/14356007.a24_057), original edition, §§2.1.1–2.1.3 pp. 676–678, integration pp. 678–679, §2.1.6 pp. 681–682, §5.2 pp. 700–701 | Wiley proprietary. Production sections reported read in #1706. Used issue notes only for qualitative route and scope, no chapter data or graphics. |
| [US5783718A](https://patents.google.com/patent/US5783718A/en), abstract consulted | Public US patent disclosure, no implementation rights inferred. Qualitative staged hydrolysis comparator only. |
| [US Coast Guard CHRIS, dimethyldichlorosilane](https://cameochemicals.noaa.gov/chris/DMD.pdf), §5.1 and [NIOSH Pocket Guide, hydrogen chloride](https://www.cdc.gov/niosh/npg/npgd0332.html), symptoms and incompatibilities consulted | US federal works, public domain in the US. Qualitative hazards only. |
| [Commission Regulation (EU) 2024/1328](https://eur-lex.europa.eu/eli/reg/2024/1328/oj/eng), recital 2 and [Delegated Regulation (EU) 2020/1182](https://eur-lex.europa.eu/eli/reg_del/2020/1182/oj/eng), D4 entry 014-018-00-1 consulted | EU legal text, EUR-Lex reuse with attribution. Qualitative D4 identification only. |
| [chemicals 1.5.2](https://pypi.org/project/chemicals/1.5.2/), local chemicals.elements.periodic_table MW queried | MIT. Sole numerical input to calculations, atomic masses H 1.00794, C 12.0107, O 15.9994, Si 28.0855, Cl 35.453. |
