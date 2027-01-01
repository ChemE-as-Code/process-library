# Design decisions

One entry per decision: what was decided, why, what was rejected, and what it assumes. Concept
stage for issue ChemE-as-Code/process-library#1161 (coverage rank 53, `mdi-tdi`), on
cheme-as-code 1.17.0 (the library's pin). Values and judgements marked ASSUMED are this study's
engineering choices, not source data.

## Source register

Only sources read in this session are used for numbers; each fact is restated in our own words
with its locator. Nothing is copied (no tables, figures or text).

| id | source | locator | status | used for |
|---|---|---|---|---|
| SRC-1 | European Commission JRC (2017) Best Available Techniques (BAT) Reference Document for the Production of Large Volume Organic Chemicals (LVOC BREF), EUR 28882 EN. https://eippcb.jrc.ec.europa.eu/sites/default/files/2019-11/JRC109279_LVOC_Bref.pdf | Chapter 10: 10.2.2.1.1 (nitration), 10.2.2.1.2 (hydrogenation), 10.2.2.1.3 (phosgenation), 10.3.6 (residues), 10.3.1.3 and 10.3.7 (waste gas) | read | route, ratios, selectivities, residue, effluent, HCl quantity |
| SRC-2 | Bayer AG (1994) US 5 345 012 A, Process for the preparation of dinitrotoluene. https://patents.google.com/patent/US5345012A/en | claims and examples (HNO3 ratio, o-DNT content) | read | HNO3 ratio, vicinal DNT share |
| SRC-3 | Bayer AG (1997) US 5 689 018 A, Process for the production of dinitrotoluene. https://patents.google.com/patent/US5689018A/en | examples (acid strengths, stage temperatures) | read | acid strength, temperatures, o-DNT share |
| SRC-4 | BASF SE (2011) EP 2 571 844 B1, Verfahren zur Herstellung von Toluylendiamin durch Hydrierung von Dinitrotoluol. https://patents.google.com/patent/EP2571844B1/en | description and example (loop reactor, 105-130 C, 20-30 bar, TDA/water bath, by-products) | read | hydrogenation conditions and by-products |
| SRC-5 | Bayer AG (2003) EP 1 371 635 A1, Process for the purification of mixtures of toluenediisocyanate incorporating a dividing-wall distillation column. https://patents.google.com/patent/EP1371635A1/en | description (TDI distillation: reboiler 140-190 C, condenser 10-12 kPa, residue) | read | TDI column conditions |
| SRC-6 | Sphera for ISOPA / PlasticsEurope (2021) Eco-profile and EPD: TDI and MDI, reference year 2018. https://www.pu-europe.eu/wp-content/uploads/2023/06/ISOPA_Eco-profile_TDI_MDI_2021.pdf | the TDI result and allocation tables | read | allocation deviation, a cross-check only |
| SRC-7 | chemicals 1.5.2 and thermo 0.6.1 (Python packages, MIT) | `chemicals.Tb`, `chemicals.Tm`, `molecular_weight`, `iapws95_Tsat` | read | molar masses, boiling and melting points, steam saturation: single facts with the package named, the underlying works were not read |
| SRC-8 | The library's own producers: btx-1, nitric-acid-1, sulfuric-acid-1, chlor-alkali-1, hydrogen-1, phosgene-1, nitrobenzene-1 (its -117 kJ/mol of nitro group, its flash concentrator), mdi-1 (structure) | their flowsheets, DESIGN.md and datasets | read | feed grades, phosgene capacity, template |

## D-001 Route and structure: one site, five blocks (2026-12-13)

Decision: TDI by the classical liquid-phase route of SRC-1 (10.2.2.1): mixed-acid nitration of
toluene to dinitrotoluene (DNT, NIT), washing of the crude (WASH), hydrogenation to
toluenediamine and its distillation (HYD), phosgenation in o-dichlorobenzene with phosgene,
HCl and solvent recovery and TDI distillation (PHOS), and the polishing of the HCl co-product
(HCLR). One process id, `tdi-1`, one site, five blocks. D-015 distinguishes the documented
site boundary from the OPEN question of a named liquid-phase installation.

Rejected: gas-phase phosgenation (no open conditions read to model it);
the phosgene-free route (SRC-1 10.5.2, not at industrial scale); separate entries for DNT and TDA
(no library consumer would use them yet).

## D-002 Capacity and basis (2026-12-13)

Decision: 100 kt/a TDI in 8000 h, 12.5 t/h (design spec SP-RATE on stream S53): one line inside
SRC-1's 70 to 300 kt/a plants, sized so that the phosgene it takes (14.96 t/h fresh) is 86 % of
phosgene-1's 17.35 t/h. ASSUMED: 8000 h/a, 50 % turndown not checked.

## D-003 Inputs linked to library producers (2026-12-13)

Decision: toluene from btx-1 (99.88 wt%, taken as pure), nitric acid 60 wt% from nitric-acid-1,
sulfuric acid 98.5 wt% from sulfuric-acid-1 (the make-up only), caustic soda 50 wt% from
chlor-alkali-1, hydrogen from hydrogen-1, liquid phosgene from phosgene-1 (read; not rebuilt).
Demineralised water and o-dichlorobenzene make-up have no library process (D-011, D-012).

## D-004 Nitration, acid reconcentration and washes (2026-12-13)

Decision: two stages in counter-current acid flow, stage 1 at 333 K (the spent acid of stage 2
and toluene), stage 2 at 343 K; 2.04 mol HNO3 per mol toluene (SP-HNO3; SRC-2 gives 2.0 to 2.2);
72 wt% sulfuric acid in the stage 2 mixed acid (SP-H2SO4; SRC-3 gives 60 to 90 wt%). The spent
acid of stage 1 is flashed at 10 kPa(a) to 455 K and 91.7 wt% H2SO4 (SRC-1 allows up to 96) and
recycled; the make-up (0.049 kg per kg of TDI, 0.040 per kg of DNT; the BREF's about 0.034)
replaces what the crude entrains. The crude DNT is washed with the flash condensate, dilute
caustic (1.2 wt% NaOH) and demineralised water at 353 K; ASSUMED recovery fractions per wash
are in the flowsheet. The effluent is 1.13 m3 per t of DNT (BREF 0.9) because the 60 wt% nitric
acid brings its water.

Assumes: no kinetics (D-006); the wash neutralisation is not written as a reaction (L-7).

## D-005 Hydrogenation and TDA distillation (2026-12-13)

Decision: hydrogenation of DNT over nickel in a loop reactor at 393 K and 2.5 MPa(a) (SRC-4: 105
to 130 C, 20 to 30 bar), 6.52 mol H2 per mol DNT (3 % over the consumption, SP-H2), the excess
purged (the recycle compressor is not modelled, L-5). Separation by dehydration (water, ammonia,
part of the toluidine overhead, 0.65 kg water per kg TDA against SRC-1's 0.7), a lights column
(toluidine and vicinal TDA, 5 kPa) and a TDA column (2 kPa, high boilers bottoms). The TDA leaves
molten at 433 K. The vicinal TDA is removed as lights; no use is made of it (residue to
incineration).

## D-006 Conversions and selectivities (2026-12-13)

Decision (process/reactions.yaml): nitration stage 1 98.75 % to MNT, 1.2 % to dinitrocresol with
nitrous gas, stage 2 94.9 % to the 2,4/2,6-DNT lump and 5.0 % to the vicinal DNT (ASSUMED within
SRC-2's under 7 wt% and SRC-3's about 4 wt%); hydrogenation 98.4 % to TDA, 0.35 % to toluidine,
1.25 % to a high-boiler lump (SRC-1 98 to 99 %); phosgenation 96.0 % to TDI and 4.0 % to the
residue lump so that the residue is 0.054 kg per kg of TDI (SRC-1 0.05, which fixes this
selectivity: the KPI is not independent). The isomers share one component each (DNT, TDA, TDI):
mass balances lose nothing, the 80:20 ratio is carried by the selectivities and not resolved
(L-6).

## D-007 Phosgenation, recovery and TDI distillation (2026-12-13)

Decision: 15 wt% TDA in o-dichlorobenzene (SP-ODCB-AMINE; SRC-1 10 to 20 %) meets a 30 wt%
phosgene solution at 5 mol per mol TDA (SP-PHOSGENE, SRC-1 150 % excess inside 50 to 300 %), cold
stage at 273 K and hot stage 433 K (SRC-1 20 to 180 C). The tower top gas goes to the phosgene
absorber (chilled solvent, 258 K); the liquid to a dephosgenation column; the solvent column
returns 128.5 t/h of ODCB (tear S49); the TDI column (vacuum flash and rectification, reboiler
463 K inside SRC-5's 140 to 190 C) leaves 0.054 kg residue per kg of TDI. A dividing-wall column
(SRC-5) is not modelled. ODCB make-up 0.9 g per kg of TDI replaces what the HCl, the residues and
the TDI carry.

## D-008 HCl polishing (2026-12-13)

Decision: the absorber's HCl is chilled and passed over activated carbon that takes the phosgene
and 97 % of the solvent (ASSUMED; SRC-1 gives under 1 ppmv solvent, 10.2.2.1.3), leaving a
co-product of 99.9997 mol% at 258 K and 150 kPa(a); the vent (10.6 kg/h) goes to phosgene
destruction and thermal oxidation. The co-product is allocated by mass (D-011).

## D-009 Utilities and duties (2026-12-13)

Decision: LP steam 600 kPa(a), MP 1600, HP 4000, cooling water 298 to 308 K, refrigerated brine
248 to 253 K, electricity. Every duty (Q1 to Q23, P1 to P5) is an ASSUMED estimate with its
arithmetic in the stream's `source`: reaction heats (-117 kJ/mol for the nitrations ASSUMED after
nitrobenzene-1, -1100 kJ/mol DNT hydrogenation from SRC-1), latent and sensible heats from
ASSUMED round values (no property package, L-2). Each steam level is at least 10 K above the
hottest stream it heats (tests/test_tdi_1.py). Placeholder values were replaced; none remain.

## D-010 Hazards and containment (2026-12-13)

Decision recorded for basic engineering, not designed here: phosgene (37.4 t/h in solution, 22.4
t/h of it recycled) and the phosgene-bearing equipment (M-302, R-301, C-301, T-301, C-302, C-303)
sit in a containment enclosure vented to phosgene destruction; the nitration needs runaway and
thermal-stability studies (DNT, acid and nitrous gas); DNT and TDA are toxic and the HCl is
corrosive. No HAZOP is claimed.

## D-011 LCI scope and allocation (2026-12-13)

Decision: preliminary cradle-to-gate inventory per kg of TDI; TDI and HCl allocated by mass
(12.50 and 11.02 t/h, 53.1 % and 46.9 %), as the ISOPA mass variant. Deviation from
docs/system-model.md's preference for a physical key reflecting the product: SRC-6 reports the
TDI GWP of 3.14 (elemental plus mass), 2.49 (mass) and 4.59 kg CO2 eq per kg (price); the mass
key is the lowest and is therefore a lower bound among the sector's keys. Emissions not
estimated are declared as exclusions (fugitive losses, start-up and vacuum vents, nitrator vents,
storage breathing).

## D-012 LCI mappings (2026-12-13)

Decision (lca/mappings.yaml): the six library producers by dataset link; steam as heat delivered
(`steam-heat`); demineralised water `water`; the residues to incineration-c75 (TDA residues,
69.5 wt% carbon) and incineration-c60 (TDI tar, 62 wt%); the vent to thermal-oxidation-c30
(22.6 wt%); the hydrogen purge to thermal-oxidation-c00; the nitrous gases `nitric-oxide`; the
wastewaters, electricity, cooling water and refrigeration through the shared mappings by slug.
The o-dichlorobenzene make-up uses the chlorobenzene entry as a recorded PROXY (a further
chlorination step is not counted; 0.9 g per kg of TDI). The Atlas build has no gap for tdi-1; the
alkaline wash water's wastewater proxy leaves out its thermal pressure decomposition (an
understatement).

## D-013 Simulation scope: DWSIM for the wash water heater only (2026-12-13)

Decision: DWSIM 9.0.5 (Peng-Robinson, `cheme process simulate`) runs the fresh wash water heater
E102 only; every other step is excluded (process/simulation.yaml) and keeps its
`cheme process propagate` flows and ASSUMED duties. Reasons: the nitration, flash and washes are
electrolyte mixtures (sulfuric and nitric acid, caustic soda), for which no DWSIM route runs; the
amine and isocyanate sections carry lumped isomer mixtures and lumps without CAS number (HB, TAR)
that DWSIM does not hold, and no qualified package covers aromatic amines, isocyanates, phosgene
or HCl (methods.yml qualifies PR for nitrogen, oxygen and argon only). E102's duty comes out at
420.4 kW against 389 kW from 4.18 kJ/(kg K): PR overestimates liquid water's enthalpy rise by
8 %; the simulated value is kept as Q6 so that the simulation and the flowsheet agree, the
steam-table hand value being the more accurate. A rigorous simulation of the remaining sections
needs a property package for these mixtures first (L-2).

## D-014 The Aspen Plus cross-check (2026-12-18)

An Aspen Plus V14 model of the simulated part (`process/aspen/tdi-1.inp`, `.bkp`, mapping `process/simulation.aspen-plus.yaml`) was drafted by `cheme process aspen-input`, built with the batch engine and compared with DWSIM's run (`process/simulation-run.aspen-plus.md`, ADR 0110, 0113). The simulated part is the fresh wash-water heater E-102 only (D-013): 6.09 t/h of water from 298.15 K to 353.15 K at 300 kPa(a); everything else stays outside as in D-013. Peng-Robinson (PENG-ROB) on both sides.

Hand edits to the draft: the draft lists all 21 components of the process template, so the aliases of the components that carry no flow in the simulated part were set by hand: p-nitrotoluene `P-NITROTOLUENE` (512.2 K), 2,4-dinitrotoluene `'2,4-DINITROTOLUENE'` (586.3 K), 3,4-dinitrotoluene `'3,4-DINITROTOLUENE'`, o-toluidine `O-TOLUIDINE` (473.7 K), o-dichlorobenzene `O-DICHLOROBENZENE` (451.7 K), TDI `C9H6N2O2` (522.6 K; one compound of that formula in the databank), phosgene `CCL2O` (281.0 K); the diaminotoluene `C7H10N2` is the one isomer the databank holds (556.3 K, which isomer was not established; the 2,4- and 3,4-isomers are not found by name), no flow. Four components are in no databank (4,6-dinitro-o-cresol `DNOC`, 3,4-diaminotoluene `OTDA`, the lumps `HB` and `TAR` of D-007, which have no CAS number): they carry their molecular weight only (a `PROP-DATA` block from the formulas of materials.yaml: 198.134, 122.171, 227.311, 348.318), because Aspen refuses a stream write of zero for a component without a molecular weight. The feed S18 is written as mass fractions as the case gives them (the draft converts them to mole fractions, which the cross-check rejects: core#579). The model ends with no error and 2 warnings (DNOC is not in a databank; NaOH's vapour pressure at its normal boiling point looks unreasonable), neither on a flowing component.

The case authors the outlet temperature and pressure, so the cross-check tests flow and composition only (pure water, no listed difference). The duty is not mapped; read from Aspen's report it is 422.0 kW, against DWSIM's 420.4 kW (+0.4 %) and the hand estimate's 389 kW (4.18 kJ/(kg K) x 55 K x 1.69 kg/s).

Classification (ADR 0113): Q6, Aspen 422.0 kW against the hand 389 kW (+8.5 %), DWSIM 420.4 kW (+0.4 % to Aspen): **property data**, liquid-water enthalpy in Peng-Robinson (both simulators), which is about 8 % above the steam-table value for 298 to 353 K (the hand estimate with the measured heat capacity agrees with the steam table, 230 kJ/kg). Not critical (a 0.4 MW heater); sizing takes Aspen's 422 kW, the more demanding, and the flowsheet keeps DWSIM's 420.4 kW.

Open: none. The tracker is #1942.

## D-015 Commercial precedents and site boundary (2026-12-31)

Retain liquid-phase phosgenation. SRC-1 §10.2.2.1.3 describes industrial liquid-phase
operation in solvent. The [plant records](../../deployments/toluene-diisocyanate.yaml)
link Covestro’s gas-phase technology account to Dormagen and Shanghai. Those plants
demonstrate a different reaction phase and cannot validate the solvent loading or
duties of D-001.

The 2015 chemeurope.com article describes DNT, TDA and TDI units at BASF’s
Ludwigshafen complex, supporting the one-site boundary for these intermediates.
BASF Report 2023 confirms that the TDI and precursor plants had shut down
by the end of 2023. OPEN: the article does
not specify the individual nitration and hydrogenation methods or phosgenation
phase. None of these three records establishes the complete liquid-phase route
at a named site.

The ASSUMED 100 kt/a line in D-002 is one third of the reported Ludwigshafen and
Dormagen capacities (each 300,000 metric tons per year) and below Shanghai’s expanded
370,000 metric tons per year. Plant totals do not establish individual line sizes.
Keep the phosgene supply basis, flowsheet and LCI unchanged.

## Limitations

- L-1: the phosgenation's reaction heat is not credited: the formation enthalpies of TDI in chemicals
  1.5.2 disagree between isomers, so Q16 is an upper estimate.
- L-2: DWSIM covers one heater only (D-013) and there is no core property package for the mixed acid or the
  amine, isocyanate and ODCB mixtures; flows come from `cheme process propagate`, duties are
  ASSUMED estimates, accuracy not demonstrated (the plus or minus 30 % of a concept study is
  not shown).
- L-3: the 24.5 MW hydrogenation heat is booked to cooling water; recovering part of it as steam
  (the loop runs at 393 K, so low-pressure steam at best) would cut the steam import; not
  estimated.
- L-4: nickel catalyst consumption and its disposal are not quantified: a declared exclusion.
- L-5: the hydrogen purge is the whole excess; the recycle compressor is not modelled.
- L-6: isomers are lumped; the 80:20 2,4-/2,6- ratio, the vicinal and by-product isomers are
  not resolved; product quality (NCO, acidity, hydrolysable chlorine) not modelled.
- L-7: neutralisation by the washes is not a reaction in the model; the effluent compositions are
  split fractions.
