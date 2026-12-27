# Design brief

## Choice and interfaces

Select conventional viscose staple for [#1574](https://github.com/ChemE-as-Code/process-library/issues/1574).
It has a separate European staple consumption survey [P] and a specific air
benchmark [W]. The issue describes it as dominant. Market share remains unchecked.
No matching fibre route was found in coverage.yaml or the issue descriptions
supplied with #1574. Keep one candidate under #306 and #174. Exclude cellulose
acetate (#899, #731), which retains the ester groups.

| Commercial route | Feed and regeneration | Recovery and emissions to investigate |
|---|---|---|
| Regular viscose [P,L] | Dissolving wood pulp via alkali and CS2 to soluble xanthate, acid coagulation | Return caustic and CS2, treat H2S, separate sulfate and control zinc in drains |
| Modal [L] | Commercial high wet modulus viscose with modified spinning and draw | Same circuits and pollutants, remeasure bath additives, sulfur release and draw yield |
| Lyocell [L,D] | Commercial direct solution of pulp in aqueous N-methylmorpholine N-oxide (#1437), extrusion across an air gap into dilute solvent | Wash, purify and evaporate for solvent return. Track organic purge and degradation products, obtain solvent-water equilibria and thermal stability limits |
| Cupro [C,D] | Specialty cotton linter filament via copper-ammonia solution, stretch spinning and copper removal | Recover copper and ammonia, check ammonia vents and dissolved copper. Membranes require a separate specification |

After-treatment, drying and water services are reusable across staple routes.
Continuous yarn winding, high-tenacity and special crimp grades need different
finishing or draw specifications. Do not transfer staple yields to them.

**ASSUMED basis** — generic EU stand-alone mill, 50,000 t/year of regular textile
staple, 1 t at the bale gate including 10 mass % water, hence 900 kg dry solids
including finish. Confirm cut length, linear density, wet strength, residual
sulfur, finish and moisture test before comparing mills. Buy conditioned
high-alpha cellulose sheets (#898, #1132). Specify moisture, viscosity, ash,
hemicellulose and alkali solubility by supplier assay. `kraft-pulp-1` supplies
paper-grade market pulp and cannot substitute without upgrading and qualification.

Buy industrial liquid CS2 from the `carbon-disulfide-1` boundary (#891).
Exclude methane sulfurisation and upstream pulp and reagent production.
Candidate aqueous feeds are 50 wt % NaOH and 98.5 wt % H2SO4 per
[chlor-alkali](../chlor-alkali-1/process.yaml) and
[acid](../sulfuric-acid-1/process.yaml) manifests. Confirm CS2 purity and zinc
sulfate solution strength. Include receipt, dilution, recovery, effluent and gas
treatment through discharge and bale packing. Exclude transport and textile
processing. Import steam, power and cooling at the fence. Check condensate return,
boiler fuel upstream and wastewater compatibility before linking utility datasets.

## Proposed blocks [P,D,R,W]

1. Steep sheets in caustic, press and shred. Clarify and return press liquor with a hemicellulose purge.
2. Age alkali cellulose, xanthate with CS2 in enclosed equipment, dissolve in dilute alkali, ripen, filter and deaerate.
3. Wet spin into aqueous sulfuric acid with sodium and zinc sulfates. Draw, strip volatiles, cut, wash, desulfurise, bleach as required, finish, dry, condition and bale.
4. Collect concentrated vapours for condensation and CS2 return. Polish dilute exhaust by adsorption with regeneration. Route H2S to treatment. Evaluate acid recovery separately. The refinery Claus feed of `sulfur-recovery-1` cannot be assumed compatible with dilute oxygen-bearing vents.
5. Filter and evaporate bath liquor, crystallise sodium sulfate, return mother liquor and make up acid and zinc. Segregate zinc-bearing drains for precipitation and sludge handling before neutralisation and biological treatment. Track sulfate in final water and solids.

## Per tonne screening ranges

[P] §11.3, Table 11.1, CIRFS column alone, on its reported product basis.
These are survey envelopes. Conditioning and reagent assays need reconciliation
before conversion to the proposed bale basis. No combination represents a measured mill.

- Conditioned pulp 1,035–1,065 kg and net CS2 80–100 kg.
- NaOH including treatment 500–700 kg, sulfuric acid 600–1,030 kg and zinc as Zn 2–10 kg.
- Process water 35–130 t. Keep cooling service (189–260 t) separate from withdrawal.
- Total energy 26.1–33.2 GJ. For sensitivity only, ASSUMED electricity
  1–2 MWh and remaining duty entirely steam at ASSUMED 2 GJ/t delivered.
  Derived steam envelope (26.1 − 2 × 3.6)/2 to (33.2 − 1 × 3.6)/2 =
  9.45–14.8 t. Check energy accounting, dryer heat and evaporation economy
  against metered data before using this split.

## Element check per proposed tonne

All independent choices below are ASSUMED for arithmetic testing. Use rounded
atomic masses H 1, C 12, O 16, Na 23, S 32 and Zn 65 (kg/kmol, ASSUMED).
Steady state with no accumulation. This is a partial element ledger.

- Charge 300 kg CS2 including 210 kg recovered internally. Of the 90 kg
  purchased, assign 10 kg to air and 80 kg to the limiting sulfur-equivalent
  pathway CS2 + 2 H2O → CO2 + 2 H2S. This lumps side chemistry and gives
  80 × 68/76 = 71.58 kg H2S. Assume 1 kg escapes and the rest converts
  to elemental sulfur for removal (2 H2S + O2 → 2 S + 2 H2O).
  Net S in = 90 × 64/76 = 75.79 kg. Air carries
  10 × 64/76 + 32/34 = 9.36 kg S and capture removes 66.43 kg S.
  No credit for recovered sulfur. Measure actual dissolved sulfides,
  trithiocarbonate and stack losses before choosing treatment.
- Assume 600 kg pure NaOH and 735 kg pure H2SO4 net, entirely paired by
  2 NaOH + H2SO4 → Na2SO4 + 2 H2O. Thus 600/80 = 735/98 =
  7.5 kmol sulfate, or 1,065 kg anhydrous equivalent. Assume 900 kg
  crystallised for sale and 165 kg dissolved in purge. Na in = 600 × 23/40
  = 345 kg = (900 + 165) × 46/142 out. Acid S in = 735 × 32/98 =
  240 kg = (900 + 165) × 32/142 out.
- Assume 5 kg Zn as ZnSO4 with its sulfate leaving in treatment residues
  or water, adding 5 × 32/65 = 2.46 kg S on each side.
  Total S = 75.79 + 240 + 2.46 = 318.25 kg in and out by construction.
  Extra treatment reagents, sulfur in finish or pulp and salt entrainment
  are excluded. Reopen both balances if acid is regenerated internally.

## Evidence register

Partial readings only as specified. Use factual observations and original
calculations. No reproduction rights assumed for text, figures, tables or
inventories. Patent disclosure establishes neither performance nor freedom to operate.

- **P** European Commission, [Production of Polymers BREF](https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2019-11/pol_bref_0807.pdf), August 2007, ch. 11, §11.3 and Table 11.1 read in part for consumption and drains.
- **W** EU [2022/2427](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32022D2427), annex §1.2.4, BAT 33–35 excerpts read for air monitoring and recovery. [Textiles BAT 2022/2508](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32022D2508), annex scope only read for downstream boundary.
- **L** Shen, [Utrecht dissertation](https://dspace.library.uu.nl/bitstream/1874/202398/2/shen.pdf#page=64), ch. 4, PDF pp. 61 and 64 excerpts on LCA routes, and [journal version](https://www.sciencedirect.com/science/article/abs/pii/S092134491000217X), abstract and introduction excerpts only. No impact factors used.
- **C** Asahi Kasei, [Bemberg sustainability](https://www.asahi-kasei.co.jp/fibers/en/lp/bemberg/001/), undated, cotton linter and chemical recovery excerpts only. Supplier claims.
- **R** [US2042016A](https://patents.google.com/patent/US2042016A/en), description opening on spinning vapours read in part, qualitative precedent only.
- **D** #1574 discovery notes read. [Ullmann, Cellulose, pub2](https://doi.org/10.1002/14356007.a05_375.pub2), §1.3 p. 295 and §§3.2–3.4 pp. 308–326 reported read by issue author, original not consulted here. Locator only.
- **H** NIOSH Pocket Guide, [CS2](https://www.cdc.gov/NIOSH/NPG/npgd0104.html) and [H2S](https://www.cdc.gov/NIOSH/npg/npgd0337.html), hazard and symptom excerpts read for screening.

## Review and next deliverable

[H] CS2 presents ignition and neurological risks. H2S can cause respiratory
arrest and smell is unreliable. Require containment, ignition control, gas
detection and review of ventilation, relief and emergency isolation. Check
acid dilution heat and corrosion resistance in wet acidic and sulfide services.

After human agreement on grade and battery limits, prepare a BFD with separate
vent, liquor and purge streams. For a future Tier 2 inventory obtain one site's
throughput, uptime, assays, yields, losses, utility meters, sludge composition
and discharge tests. Compare annual specific sulfur emissions against [W]
Table 1.14 (6–9 kg S per tonne of staple, yearly average, channelled only,
derived by unit conversion). The example at 9.36 would exceed that range if
all releases were channelled. Separate fugitives before assessing
compliance. Verify sulfate purity, demand and price before testing economic
allocation against disposal with no credit. Avoid double counting substitution.

Before simulation obtain substitution and degradation kinetics, side reaction
selectivities, equipment types, residence times and temperature and pressure
windows. Test electrolyte NRTL against acid/sulfate solubility and hydrate data,
and measure dope rheology and gas partitioning. No catalyst basis selected.
Review and acceptance remain open. No automatic progression to layout.
