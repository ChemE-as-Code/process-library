# Process library reference

Versioned designs of chemical processes, one folder per process, kept as plain files in git. It
is the source of the [Process Atlas](https://atlas.cheme-as-code.org) (built in
[`ChemE-as-Code/website`](https://github.com/ChemE-as-Code/website), `apps/atlas`) and of its
LCI database. The [README](README.md) introduces the library; [CONTRIBUTING.md](CONTRIBUTING.md)
says how to add a process.

| path | what |
|---|---|
| `processes/<id>/process.yaml` | the Atlas manifest of a process (schema `schemas/process.schema.json`): title, families, inputs and outputs by chemical, design maturity, review status, references |
| `processes/<id>/plant.yaml` and the rest | optional: a ChemE-as-Code engineering project: P&IDs, BFD/PFD, lists, layout, LCA. Its own README says how to work in it |
| `processes/<id>/lca/dataset.yaml`, `lca/datasets/*.yaml` | optional: unallocated LCI datasets (core's `lci_dataset`), the input of the LCI database: the study's `lca/dataset.yaml` (`cheme assess lca --write`), hand-written datasets of a manifest-only process, and a design case's own dataset `lca/datasets/<dataset id>-<case>.yaml` of an engineering project (`cheme assess lca --write --case <case>`, never edited; its activities are named `<title>, case <case>`, ADR 0034) |
| `processes/<id>/lca/scenarios/<id>.json` | optional: core's per-scenario records (`cheme assess lca-scenarios --write`): the design case, regional background scenarios (geography, year, electricity), linked exchanges and their states, totals per functional unit; the catalog publishes them (see below) |
| `chemicals/chemicals.yaml` | chemicals and products registry: the slugs processes name, which link them in the Atlas graph, with identity (CAS, InChIKey, ChEBI), grades (`oxygen/lox`) for LCI reference products, sourced properties, CPC/HS codes and crosswalk names ([docs/registry.md](docs/registry.md)) |
| `taxonomy/families.yaml` | process families mapped to ISIC Rev.4 and NACE Rev. 2; `process.yaml` `families` are validated against it |
| `markets/<substance>.yaml` | market datasets: per product grade and region, the Atlas producers weighted by production volume, transport by mode and distance, and losses, each number with its source or marked assumed; activities `market:<product>:<region>` of the LCI database, the default link of an Atlas input ([docs/markets.md](docs/markets.md)) |
| `benchmarks/<family>.yaml` | the benchmark registry: KPIs per process family with reference ranges from cited open sources (or a recorded "no open reference"), evaluated on each LCI dataset by both builders and stored per build in `benchmarks.json` ([docs/benchmarks.md](docs/benchmarks.md)) |
| `coverage.yaml` | the coverage roadmap: ranked products and processes with variants, value-chain links, open sources and the planned tier ([docs/coverage.md](docs/coverage.md)) |
| `lci/mappings.yaml` | how LCI exchanges link to Brightway background and biosphere data (by name; no licensed data), the system model (cut-off), its exclusions and the substitution variant, and the database's allocation per process: the shared vocabulary. A process's own exchange overrides are in `processes/<id>/lca/mappings.yaml` (ADR 0022) |
| `lci/mapping-checks/` | the recorded checks of those names against a licensed background (`scripts/check_mappings.py`, ADR 0017); the build reports the latest as `verified`, `failed`, `stale` or `unchecked` |
| `docs/` | `system-model.md` (the LCI database's methodology: system model, allocation hierarchy, cut-off rules), `markets.md` (markets, their layers and the chaining of Atlas processes), `governance.md` (versions, change reports, releases and DOIs, review, contribution policy draft), `registry.md`, `coverage.md`, `benchmarks.md`, and `adr/` (architecture decision records: why the library is built this way) |
| `schemas/` | JSON Schemas of process.yaml, the registry, the mappings, the taxonomy, the coverage roadmap, the benchmarks and the markets |
| `templates/process/` | starter folder for a new process |
| `scripts/` | `build_catalog.py` (catalog for the Atlas), `build_lci.py` (Brightway workbook), `render_previews.py` and `export_snapshots.py` (drawings and viewer snapshots, via `cheme`); `publication.py` (the rules of `--public`); `registry.py` (grades and registry checks); `benchmarks.py` (KPI evaluation); `reactions.py` (the reactions of the catalog, `reactions.json`); `check_mappings.py` (the check of the background names against a licensed copy); `markets.py` (market files and the default market of an input); `reference_impacts.py` (reference GWP deltas of the LCI change report) |
| `python/` | `cheme-as-code-lci`, the one-call Brightway installer of the LCI database |
| `tests/` | tests of the scripts, with a synthetic fixture library |

## Processes

The table lists 150 public process folders: 141 engineering projects (a `plant.yaml` with a process
flowsheet), 3 manifest-only entries and 6 library utilities (both manifest and LCI dataset only).
The table is generated from each folder's `process.yaml` and `checks/maturity.json`;
`coverage.yaml` names the coverage entry and tier of each ([docs/coverage.md](docs/coverage.md)).

| id | process | design maturity | engineering project |
|---|---|---|---|
| [`1-4-butanediol-1`](processes/1-4-butanediol-1/) | 1,4-Butanediol by the Reppe route: acetylene and formaldehyde to butynediol, hydrogenation, distillation (100 kt/a) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`2-ethylhexanol-1`](processes/2-ethylhexanol-1/) | 2-Ethylhexanol by propylene hydroformylation with an aqueous Rh/TPPTS catalyst, n/iso-butanal column, aldol condensation with aqueous caustic, gas-phase Cu and liquid-phase Ni hydrogenation and three columns (120 kt/a) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`4-aminophenol-1`](processes/4-aminophenol-1/) | 4-Aminophenol by semi-batch Pt/C hydrogenation of nitrobenzene in dilute sulfuric acid with the Bamberger rearrangement, stopped at 88 % on a recycled nitrobenzene/catalyst heel, strip, ammonia neutralisation, aniline still, one crop crystallised, centrifuge and vacuum dryer (1000 t/a, batch) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, batch recipe, LCI dataset) |
| [`acetaldehyde-1`](processes/acetaldehyde-1/) | Acetaldehyde by the one-stage Wacker oxidation of ethylene (100 kt/a) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`acetic-acid-1`](processes/acetic-acid-1/) | Acetic acid by low-water iridium methanol carbonylation (60 t/h glacial acid, concept) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`acetic-anhydride-1`](processes/acetic-anhydride-1/) | Acetic anhydride by the ketene route (acetic acid cracking, 50 kt/a, concept) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`acetone-1`](processes/acetone-1/) | Acetone and phenol from cumene (cumene hydroperoxide route, 200 kt/a phenol; cumene bought in, no alkylation step) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`acetyl-chloride-1`](processes/acetyl-chloride-1/) | Acetyl chloride by semi-batch reaction of acetic acid with PCl3, HCl vent, phase split and batch distillation through a packed column (2000 t/a, batch) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, batch recipe, LCI dataset) |
| [`acetylene-1`](processes/acetylene-1/) | Acetylene by partial oxidation of natural gas with NMP recovery (6.25 t/h, synthesis-gas co-product) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`acetylsalicylic-acid-1`](processes/acetylsalicylic-acid-1/) | Acetylsalicylic acid (aspirin) by semi-batch acetylation of salicylic acid with acetic anhydride in acetic acid, cooling crystallisation, filter-dryers, mother liquor recycle and acetic acid recovery in a vacuum batch still (1291 t/a, batch) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, batch recipe, LCI dataset) |
| [`acrylic-acid-1`](processes/acrylic-acid-1/) | Acrylic acid by two-stage propylene oxidation with air and steam, water quench absorption, azeotropic dehydration with toluene and vacuum distillation with inhibitors, HP steam export (100 kt/a, continuous) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`acrylonitrile-1`](processes/acrylonitrile-1/) | Acrylonitrile by SOHIO propylene ammoxidation in a fluidised bed (120 kt/a, HCN and acetonitrile co-products) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`adipic-acid-1`](processes/adipic-acid-1/) | Adipic acid by nitric acid oxidation of cyclohexanone-1's cyclohexanone over Cu/V with NOx absorption, catalytic N2O decomposition, crystallisation and recrystallisation; the feed of polyamide-66-1 (100 kt/a) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`alumina-1`](processes/alumina-1/) | Alumina by the Bayer process (3000 t/d smelter-grade alumina, concept) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`aluminium-1`](processes/aluminium-1/) | Primary aluminium by Hall-Heroult electrolysis with point-feed prebaked anodes (NFM BREF ranges, IPCC 2006 PFC) | concept (Tier 1 form, sourced conceptual inventory with ASSUMED parts; not reviewed) | no (manifest and LCI dataset only) |
| [`ammonia-1`](processes/ammonia-1/) | Ammonia from natural gas (1500 t/d, steam reforming with air-fed secondary reformer, Haber-Bosch loop) | concept (calculation maturity: not recorded; not reviewed) | yes (DEXPI P&IDs (14), BFD/PFD, flowsheet, LCI dataset) |
| [`ammonia-cracking-1`](processes/ammonia-cracking-1/) | Hydrogen by catalytic ammonia cracking in a fired tubular cracker with PSA purification, the tail gas the only fuel (200 t/d) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`ammonium-hydroxide-1`](processes/ammonium-hydroxide-1/) | Ammonium hydroxide (aqueous ammonia, 25 wt% NH3) by absorbing liquid ammonia in demineralised water (20 kt/a) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`ammonium-nitrate-1`](processes/ammonium-nitrate-1/) | Ammonium nitrate, fertiliser-grade prills, by pressure neutralisation of 60 wt% nitric acid with ammonia, evaporation and an abated prill tower (500 kt/a), and calcium ammonium nitrate (a hand-written Tier 1 dataset, LVIC-AAF BREF values) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI datasets) |
| [`ammonium-sulfate-1`](processes/ammonium-sulfate-1/) | Ammonium sulfate by direct neutralisation of ammonia with sulfuric acid in a vacuum saturator-crystallizer (150 kt/a) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`aniline-1`](processes/aniline-1/) | Aniline by adiabatic gas-phase hydrogenation of nitrobenzene (25 t/h) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`asu-1`](processes/asu-1/) | Cryogenic air separation unit, 500 t/d GOX | screening (calculation maturity: balanced; not independently reviewed) | yes (DEXPI P&IDs, BFD/PFD, 3D layout, MTO, LCA, DWSIM checks) |
| [`benzoyl-chloride-1`](processes/benzoyl-chloride-1/) | Benzoyl chloride by semi-batch reaction of benzotrichloride with benzoic acid, HCl vent through a reflux condenser and batch vacuum distillation through a packed column (2000 t/a, batch) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, batch recipe, LCI dataset) |
| [`benzyl-alcohol-1`](processes/benzyl-alcohol-1/) | Benzyl alcohol by continuous countercurrent hydrolysis of benzyl chloride with soda solution, toluene as inert solvent, and two vacuum columns (10 000 t/a) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`benzyl-bromide-1`](processes/benzyl-bromide-1/) | Benzyl bromide by semi-batch light-driven side-chain bromination of toluene with an HBr vent through a reflux condenser, toluene recycle and batch vacuum distillation through a packed column (1000 t/a, batch) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, batch recipe, LCI dataset) |
| [`benzyl-chloride-1`](processes/benzyl-chloride-1/) | Benzyl chloride by continuous photochlorination of toluene at a low chlorination depth, HCl absorption to 32 wt% hydrochloric acid, vacuum toluene stripping with recycle and benzyl chloride distillation from the crude benzal chloride (30 kt/a, continuous) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`benzyl-chloroformate-1`](processes/benzyl-chloroformate-1/) | Benzyl chloroformate by semi-batch phosgenation of benzyl alcohol at reduced pressure (1000 t/a, batch) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, batch recipe, LCI dataset) |
| [`bhet-pet-glycolysis-1`](processes/bhet-pet-glycolysis-1/) | BHET by batch glycolysis of post-consumer PET flake with ethylene glycol and zinc acetate at atmospheric reflux, water quench with oligomer recycle, crystallisation and recrystallisation from water, centrifuges, vacuum dryer, water and glycol distilled and recycled (5000 t/a, batch) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, batch recipe, LCI dataset) |
| [`bio-ethylene-1`](processes/bio-ethylene-1/) | Bio-ethylene by dehydration of bio-ethanol over alumina, four adiabatic beds with steam dilution (200 kt/a) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`biodiesel-1`](processes/biodiesel-1/) | Biodiesel (FAME) by base-catalysed transesterification of refined soybean oil with methanol in two CSTRs with glycerol decanters, methanol flash and recycle, acid water wash and vacuum drying, crude glycerol co-product (32 420 t/a, continuous) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`bioethanol-1`](processes/bioethanol-1/) | Fuel ethanol from corn by dry grind: enzymatic liquefaction and saccharification, continuous cascade yeast fermentation, beer column, rectifier and molecular sieves to 99.5 wt%, stillage to DDGS (633 dry t/d of corn, 71 300 t/a, USDA-ARS/NREL dry-mill basis) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`biogas-1`](processes/biogas-1/) | Biogas from cattle slurry and biowastes in two-stage mesophilic digesters (FNR model plant VII), three-stage membrane upgrading to 98 mol% biomethane, digestate to land (704 t/a biomethane) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`bisphenol-a-1`](processes/bisphenol-a-1/) | Bisphenol A over a promoted sulfonated resin with adduct crystallization and phenol stripping (70 kt/a) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`bromine-1`](processes/bromine-1/) | Bromine from bromide brine by chlorine oxidation and steaming-out (Smackover-type brine) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`btx-1`](processes/btx-1/) | Benzene, toluene and mixed xylenes by sulfolane extraction of catalytic reformate (100 t/h reformate) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`butadiene-1`](processes/butadiene-1/) | 1,3-Butadiene by extractive distillation of a steam-cracker crude C4 cut with aqueous NMP: main washer and rectifier, after-washer, degasser with recycle-gas compressor and C4 acetylenes side draw, propyne and butadiene columns (100 kt/a) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`caprolactam-1`](processes/caprolactam-1/) | Caprolactam from cyclohexanone oxime by Beckmann rearrangement in oleum: oximation with hydroxylamine-1's hydroxylammonium sulfate and ammonia, neutralisation with ammonia (2.48 kg ammonium sulfate per kg), benzene extraction and vacuum distillation, three recycles at tears (100 kt/a) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`carbon-capture-1`](processes/carbon-capture-1/) | CO2 capture with 30 wt% MEA from natural-gas combined-cycle flue gas (power-generation-1, NETL Case B31A), stripper on TCM's measured reboiler duty, thermal reclaimer, compressed to 15.3 MPa and TEG-dried (1.67 Mt/a), and the conditioning of an ammonia plant's CO2 stripper vent (a hand-written Tier 1 dataset, NETL 2023) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI datasets) |
| [`carbon-tetrabromide-1`](processes/carbon-tetrabromide-1/) | Carbon tetrabromide by semi-batch haloform bromination of acetone in aqueous hypobromite, precipitation and filter-drying (314 t/a, batch) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, batch recipe, LCI dataset) |
| [`catalytic-reforming-1`](processes/catalytic-reforming-1/) | Catalytic reforming of naphtha with continuous catalyst regeneration (CCR), lumped naphtha, four stacked reactors, recontacting and stabiliser (200 t/h of naphtha; reformate, net gas, LPG, off-gas) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`cement-clinker-1`](processes/cement-clinker-1/) | Grey Portland cement clinker in a dry kiln with five-stage preheater, in-line calciner and grate cooler, coal-fired, SNCR (CEMCAP reference kiln, 3000 t/d) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`chlor-alkali-1`](processes/chlor-alkali-1/) | Chlor-alkali by membrane-cell electrolysis (100 kt/a Cl2, 50 wt-% caustic soda, hydrogen) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`chloromethane-1`](processes/chloromethane-1/) | Chloromethane from methanol and hydrogen chloride (gas-phase hydrochlorination, 100 kt/a) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`co2-electrolysis-bpm-1`](processes/co2-electrolysis-bpm-1/) | CO2 electrolysis to CO in reverse-bias bipolar-membrane cells (measured bench cell, two 0.1 kg/h pilot skids) | concept (calculation maturity: not recorded; not reviewed) | yes (DEXPI P&IDs (2), BFD/PFD, flowsheet, 3D layout, MTO, HAZOP drafts, LCI datasets) |
| [`copper-i-chloride-1`](processes/copper-i-chloride-1/) | Copper(I) chloride by semi-batch chlorination of copper in brine, dilution precipitation and filter-drying (300 t/a, batch) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, batch recipe, LCI dataset) |
| [`cumene-1`](processes/cumene-1/) | Cumene by zeolite alkylation of benzene with propylene (272 kt/a, transalkylation, LP steam export) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, DWSIM simulation, LCI dataset) |
| [`cyclohexanone-1`](processes/cyclohexanone-1/) | Cyclohexanone by gas-phase hydrogenation of acetone-1's phenol over Pd/Al2O3 in a steam-raising multitubular reactor, hydrogen loop with purge, vacuum distillation and dehydrogenation of the cyclohexanol cut over CuO/ZnO; the feed of caprolactam-1 (89.8 kt/a) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`demineralised-water-1`](processes/demineralised-water-1/) | Demineralised water by media filtration, two-stage reverse osmosis and mixed-bed ion exchange regenerated with HCl and NaOH (50 m3/h site utility) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`di-tert-butyl-dicarbonate-1`](processes/di-tert-butyl-dicarbonate-1/) | Di-tert-butyl dicarbonate (Boc2O) by semi-batch carbonation and phosgenation of potassium tert-butoxide in hexane with a CO2 vent through a vent condenser, hexane strip, wash and vacuum distillation (500 t/a, batch) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, batch recipe, LCI dataset) |
| [`direct-air-capture-1`](processes/direct-air-capture-1/) | Carbon dioxide by direct air capture: aqueous KOH in cross-flow contactors, causticisation in pellet reactors, steam slaker and oxy-fired calciner on natural gas, CO2 compressed to 15 MPa, grid power (885 kt/a from the air, continuous) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`dmf-1`](processes/dmf-1/) | N,N-Dimethylformamide by carbonylation of dimethylamine (50 kt/a, sodium methoxide in methanol) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`e-fuels-1`](processes/e-fuels-1/) | Fischer-Tropsch e-kerosene, e-diesel and naphtha from CO2 and electrolytic hydrogen: fired RWGS reformer at 900 C, cobalt slurry FT (ASF alpha 0.85) with internal and external recycle, wax hydrocracking to extinction, fractionation; CO2 from carbon-capture-1 (100 MW H2, 4.99 t/h fuels) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`e-methane-1`](processes/e-methane-1/) | e-Methane (synthetic natural gas) by two-stage catalytic CO2 methanation of electrolytic hydrogen after the STORE&GO Falkenhagen demonstration: honeycomb reactor (92 %), knock-out, polishing fixed bed to equilibrium, adsorption drying, grid injection; CO2 from carbon-capture-1 (289 t/a SNG, 98.99 mol% CH4) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`ethanol-1`](processes/ethanol-1/) | Ethanol by direct hydration of ethylene (100 000 t/a anhydrous, phosphoric acid catalyst) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`ethanolamines-1`](processes/ethanolamines-1/) | Ethanolamines (MEA, DEA, TEA) from ethylene oxide and aqueous ammonia in a liquid-full tubular reactor, ammonia recovery and recycle, vacuum dewatering and vacuum distillation (100 kt/a) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`ethylbenzene-1`](processes/ethylbenzene-1/) | Ethylbenzene by liquid-phase zeolite alkylation of benzene with ethylene, with transalkylation (400 kt/a, DWSIM-simulated concept) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`ethylene-1`](processes/ethylene-1/) | Ethylene and propylene by ethane steam cracking (1000 kt/a ethylene, concept) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`ethylene-glycol-1`](processes/ethylene-glycol-1/) | Ethylene glycol by ethylene oxide hydration (glycols-only EO/EG plant, 1200 t/d MEG) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`fcc-1`](processes/fcc-1/) | Fluid catalytic cracking of vacuum gas oil, full-combustion regenerator (2.0 Mt/a, concept: lumped yields on surrogate lumps, reactor-regenerator heat balance closed) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`formaldehyde-1`](processes/formaldehyde-1/) | Formaldehyde by methanol oxidation over iron molybdate (Formox type, 20 t/h formalin 50 wt%) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`formic-acid-1`](processes/formic-acid-1/) | Formic acid 85 wt% by methanol carbonylation and methyl formate hydrolysis (50 kt/a) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`glycerol-1`](processes/glycerol-1/) | Refined glycerol (USP) from biodiesel crude glycerol (10 000 t/a, concept) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`hda-1`](processes/hda-1/) | Toluene hydrodealkylation to benzene (100 kt/a, thermal HDA) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`hexamethylenediamine-1`](processes/hexamethylenediamine-1/) | Hexamethylenediamine by low-pressure hydrogenation of adiponitrile over Raney nickel in an HMDA-water-caustic medium, recycle hydrogen with purge, caustic separation and vacuum distillation from the imine, the diaminocyclohexane and the triamine (100 kt/a) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`hydrazine-1`](processes/hydrazine-1/) | Hydrazine hydrate by the peroxide process (PCUK, methyl ethyl ketazine route, 16 kt/a) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`hydrocracking-1`](processes/hydrocracking-1/) | Hydrocracking of vacuum gas oil, single stage with recycle of the unconverted oil, to LPG, naphtha, kerosene and diesel (NiMo pretreat and zeolite cracking reactors, 1.6 Mt/a) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`hydrogen-1`](processes/hydrogen-1/) | Hydrogen by natural-gas steam methane reforming with PSA (100 000 Nm3/h, steam export) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`hydrogen-bromide-1`](processes/hydrogen-bromide-1/) | Hydrogen bromide synthesis burner with catalytic finishing and absorption (48 wt-% hydrobromic acid) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`hydrogen-chloride-1`](processes/hydrogen-chloride-1/) | Hydrogen chloride synthesis burner and absorption (33 wt-% hydrochloric acid, steam recovery) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`hydrogen-fluoride-1`](processes/hydrogen-fluoride-1/) | Anhydrous hydrogen fluoride from fluorspar and sulfuric acid in a rotary kiln, gas purification with an acid loop, condensation and two distillations, anhydrite and fluorosilicic acid as co-products (18 400 t/a) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`hydrogen-iodide-1`](processes/hydrogen-iodide-1/) | Anhydrous hydrogen iodide from hydrogen and iodine over nickel on alumina at equilibrium, iodine freeze-out and recycle, refrigerated HI condensation and distillation, hydrogen recycle with a scrubbed purge (1000 t/a) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`hydrogen-peroxide-1`](processes/hydrogen-peroxide-1/) | Hydrogen peroxide by the anthraquinone autoxidation process (50 kt/a H2O2, 50 wt%) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`hydrotreating-1`](processes/hydrotreating-1/) | Gas oil hydrodesulfurisation to ultra-low-sulfur diesel (fixed-bed CoMo hydrotreater) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`hydroxylamine-1`](processes/hydroxylamine-1/) | Hydroxylammonium sulfate by catalytic NO hydrogenation (30 kt/a NH2OH, 25 wt% solution) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`ibuprofen-1`](processes/ibuprofen-1/) | Ibuprofen by the BHC route: semi-batch acylation of isobutylbenzene in anhydrous HF with HF recycle, Raney nickel hydrogenation, Pd carbonylation with CO, vacuum distillation, crystallisation from hexane (3500 t/a, batch) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, batch recipe, LCI dataset) |
| [`iodine-1`](processes/iodine-1/) | Iodine from natural iodide brine by chlorine oxidation, air blowing-out and SO2 absorption (1000 t/a) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`iodomethane-1`](processes/iodomethane-1/) | Iodomethane from methanol, red phosphorus and iodine, semi-batch reaction under reflux, distillation off the residue, washes, drying and batch rectification through a packed column (500 t/a, batch) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, batch recipe, LCI dataset) |
| [`iron-steel-1`](processes/iron-steel-1/) | Crude steel by the integrated blast furnace and BOF route (Iron and Steel BREF data, IPCC carbon balance) | concept (Tier 1 form, sourced conceptual inventory with ASSUMED parts; not reviewed) | no (manifest and LCI dataset only) |
| [`isobutene-1`](processes/isobutene-1/) | Isobutene by MTBE cracking (50 kt/a, gas-phase cleavage) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`kraft-pulp-1`](processes/kraft-pulp-1/) | Bleached softwood kraft pulp with chemical recovery (1000 ADt/d market pulp, concept) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`lactic-acid-1`](processes/lactic-acid-1/) | Lactic acid by batch fermentation of glucose with lime in 16 fermenters, acidulation with sulfuric acid to gypsum, four-effect evaporation and purification through ethyl lactate (reactive distillation with ethanol, ester column, hydrolysis), 88 wt% product (100 000 t/a, batch fermentation, continuous downstream) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, batch recipe, LCI dataset) |
| [`lime-1`](processes/lime-1/) | Quicklime by calcination of limestone in a natural-gas-fired parallel flow regenerative kiln: defined EU stone, 98 % calcination, kiln energy balance by core's furnace model, fabric filter, crushing and screening (500 t/d) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`lng-terminal-1`](processes/lng-terminal-1/) | LNG export marine terminal (2 x 225,000 m3 tanks, 2 berths, 28 MTPA; LNG Canada reference) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, 8 P&IDs, 3D layout, HAZOP draft; agent reviews only, no stage signed off, #362) |
| [`maleic-anhydride-1`](processes/maleic-anhydride-1/) | Maleic anhydride by n-butane oxidation over VPO in a molten-salt cooled fixed bed with HP steam raising, dibutyl phthalate absorption, vacuum stripping and vacuum distillation, off-gas oxidiser with waste-heat boiler (25 kt/a) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`mdi-1`](processes/mdi-1/) | MDI and polymeric MDI by aniline-formaldehyde condensation and liquid-phase phosgenation in MCB, HCl recycle and HCl gas export, monomeric MDI distilled off the polymeric MDI (178 kt/a crude MDI) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`methanesulfonyl-chloride-1`](processes/methanesulfonyl-chloride-1/) | Methanesulfonyl chloride by semi-batch reaction of methanesulfonic acid with thionyl chloride, an SO2/HCl vent and batch vacuum distillation (1000 t/a, batch) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, batch recipe, LCI dataset) |
| [`methanol-1`](processes/methanol-1/) | Methanol synthesis loop and purification (2500 t/d Grade AA, natural-gas syngas) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`methyl-methacrylate-1`](processes/methyl-methacrylate-1/) | Methyl methacrylate by the acetone cyanohydrin (ACH-sulfo) route: amidation in sulfuric acid, esterification with methanol, distillation, spent acid regenerated on site by decomposition and a contact plant (12.5 t/h, 100 kt/a) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`methylamines-1`](processes/methylamines-1/) | Methylamines (MMA, DMA, TMA) from methanol and ammonia | concept (calculation maturity: balanced, report from core 0.8.0, re-checked with core v1.2.1; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`methylchlorosilanes-1`](processes/methylchlorosilanes-1/) | Methylchlorosilanes by the direct (Mueller-Rochow) process: ground silicon and methyl chloride over a copper catalyst in a fluidised bed with MP steam raising, methyl chloride recovery at 800 kPa(a) with a brine-cooled vent condenser and recycle, heavies, lights and MeSiCl3/Me2SiCl2 columns (60 kt/a dimethyldichlorosilane, continuous) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`methylmagnesium-bromide-1`](processes/methylmagnesium-bromide-1/) | Methylmagnesium bromide, 35 wt% in 2-MeTHF, by semi-batch Grignard reaction with methyl bromide gas dosing and a vent (4400 t/a of solution, batch) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, batch recipe, LCI dataset) |
| [`methyltriphenylphosphonium-bromide-1`](processes/methyltriphenylphosphonium-bromide-1/) | Methyltriphenylphosphonium bromide by semi-batch quaternisation of triphenylphosphine with liquid methyl bromide in toluene, precipitation, a filter-dryer and toluene recovery in a batch still (820 t/a, batch) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, batch recipe, LCI dataset) |
| [`monoclonal-antibody-1`](processes/monoclonal-antibody-1/) | A monoclonal antibody (generic IgG1) by CHO fed-batch culture in single-use bioreactors: seed train and four 500 L production bioreactors in staggered mode, harvest by disc-stack centrifuge and depth filtration, Protein A capture, low-pH virus inactivation, cation-exchange and anion-exchange polishing, virus filtration, UF/DF and formulation (123 kg/a of bulk drug substance, 60 batches) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, batch recipe, LCI dataset) |
| [`mtbe-1`](processes/mtbe-1/) | Methyl tert-butyl ether by catalytic distillation of a C4 raffinate with methanol over acidic resin (500 kt/a) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`mto-olefins-1`](processes/mto-olefins-1/) | Ethylene and propylene from methanol by MTO in a fluidised bed with catalyst regeneration (1800 kt/a methanol, concept) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`n-bromosuccinimide-1`](processes/n-bromosuccinimide-1/) | N-Bromosuccinimide by semi-batch bromination of succinimide in aqueous NaOH, precipitation, reslurry wash and filter-drying (500 t/a, the first batch entry) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, batch recipe, LCI dataset) |
| [`natural-gas-processing-1`](processes/natural-gas-processing-1/) | Natural gas processing (amine CO2 removal, TEG dehydration, turbo-expander NGL recovery) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`nitric-acid-1`](processes/nitric-acid-1/) | Weak nitric acid by dual-pressure ammonia oxidation (1000 t/d HNO3 as 60 wt% acid) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`nitrobenzene-1`](processes/nitrobenzene-1/) | Nitrobenzene by adiabatic mixed-acid nitration of benzene, flash acid reconcentration and washing (270 kt/a) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`npk-fertilizers-1`](processes/npk-fertilizers-1/) | NPK 15-15-15 by the nitrophosphate (ODDA) route: rock digested in nitric acid, CNTH crystallised on the ammonia feed and converted to AN solution and lime (co-products), spherodiser (50 t/h) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`oxalyl-chloride-1`](processes/oxalyl-chloride-1/) | Oxalyl chloride from oxalic acid and PCl5 made in situ in a recycled heel, semi-batches with an HCl/CO/CO2 vent and vent condenser, vacuum strip and batch rectification, POCl3 and hydrochloric acid co-products (500 t/a, batch) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, batch recipe, LCI dataset) |
| [`p-toluenesulfonyl-chloride-1`](processes/p-toluenesulfonyl-chloride-1/) | p-Toluenesulfonyl chloride by semi-batch chlorosulfonation of toluene with an HCl vent, a drown-out quench and precipitation (1000 t/a, batch) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, batch recipe, LCI dataset) |
| [`paracetamol-1`](processes/paracetamol-1/) | Paracetamol by semi-batch acetylation of 4-aminophenol with acetic anhydride in aqueous acetic acid, cooling crystallisation, centrifuge, vacuum dryer, half the mother liquor recycled (2000 t/a, batch) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, batch recipe, LCI dataset) |
| [`pet-1`](processes/pet-1/) | Bottle-grade polyethylene terephthalate by continuous PTA esterification, melt polycondensation and SSP (400 kt/a) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`phosgene-1`](processes/phosgene-1/) | Phosgene from CO and chlorine over activated carbon (17.3 t/h liquid phosgene, captive) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`phosphoric-acid-1`](processes/phosphoric-acid-1/) | Phosphoric acid by the wet dihydrate process: rock grinding, attack with sulfuric acid and return acid, flash cooling, filtration with counter-current washing, phosphogypsum to a stack, vacuum evaporation to 54 % P2O5, fluosilicic acid recovery (1000 t/d P2O5) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`phosphorus-oxychloride-1`](processes/phosphorus-oxychloride-1/) | Phosphorus oxychloride from white phosphorus, chlorine and oxygen via PCl3 (4.0 t/h) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`phosphorus-tribromide-1`](processes/phosphorus-tribromide-1/) | Phosphorus tribromide by semi-batch bromination of white phosphorus in a PBr3 heel, red-phosphorus treatment and vacuum distillation (1000 t/a, batch) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, batch recipe, LCI dataset) |
| [`phthalic-anhydride-1`](processes/phthalic-anhydride-1/) | Phthalic anhydride by o-xylene oxidation over V2O5/TiO2, switch condensers and vacuum distillation (40 kt/a) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`phthalimide-1`](processes/phthalimide-1/) | Phthalimide by continuous reaction of molten phthalic anhydride with ammonia in an ejector and jacketed tubes, receiver, drum flaker and off-gas quench with centrifuge and dryer (10 kt/a) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`plastic-pyrolysis-1`](processes/plastic-pyrolysis-1/) | Raw pyrolysis oil by continuous thermal pyrolysis of sorted mixed polyolefin waste: shredder, dryer, degassing extruder, gas-fired rotary kiln at 475 degC, wax reflux, caustic HCl scrubber (5 t/h of bales) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`polyamide-66-1`](processes/polyamide-66-1/) | Polyamide 66 by batch melt polycondensation of AH salt in an autoclave: salt dissolver with the diamine dosed into the acid, concentration, polycondensation with the steam bled off, depressurisation and finishing, strand pelletising (8000 t/a, batch) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, batch recipe, LCI dataset) |
| [`polyethylene-1`](processes/polyethylene-1/) | High-density polyethylene by slurry polymerisation in a loop reactor with isobutane diluent (300 kt/a) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`polypropylene-1`](processes/polypropylene-1/) | Polypropylene homopolymer by bulk polymerisation of propylene in loop reactors (400 kt/a) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`polystyrene-1`](processes/polystyrene-1/) | General-purpose polystyrene by continuous bulk polymerisation of styrene: stirred prepolymeriser boiling under vacuum, tower reactors, two-stage vacuum devolatilisation with monomer recycle and purge, underwater pelletising (100 kt/a, concept) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`potassium-chloride-1`](processes/potassium-chloride-1/) | Potassium chloride by hot leaching of sylvinite and vacuum cooling crystallisation, the mother liquor reheated by the crystallizer's vapour and steam (1.2 Mt/a, concept) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`potassium-permanganate-1`](processes/potassium-permanganate-1/) | Potassium permanganate from MnO2 ore by KOH roasting and electrolysis (1250 kg/h, concept) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`potassium-tert-butoxide-1`](processes/potassium-tert-butoxide-1/) | Potassium tert-butoxide from molten potassium and dry tert-butanol in a semi-batch with a hydrogen vent, alcohol strip and recycle, vacuum drying, the azeotropic make-up dried on a molecular sieve (1000 t/a, batch) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, batch recipe, LCI dataset) |
| [`power-generation-1`](processes/power-generation-1/) | Electricity from a natural-gas combined cycle, 2x1 F-class gas turbines with three-pressure reheat HRSGs, SCR and a wet cooling tower (726 MW net, NETL Case B31A operating point) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`propylene-oxide-1`](processes/propylene-oxide-1/) | Propylene oxide by the HPPO route, propylene and hydrogen peroxide over titanium silicalite in methanol (100 kt/a) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`propylene-pdh-1`](processes/propylene-pdh-1/) | Propylene by catalytic propane dehydrogenation, moving bed with continuous catalyst regeneration (480 kt/a) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`pvc-1`](processes/pvc-1/) | Polyvinyl chloride by batch suspension polymerisation of vinyl chloride in four autoclaves to the pressure drop, VCM recovery recycled, continuous steam stripping, centrifuge and fluid-bed drying (172 kt/a, batch) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, batch recipe, LCI dataset) |
| [`refinery-distillation-1`](processes/refinery-distillation-1/) | Crude oil atmospheric and vacuum distillation: desalter, preheat trains on pumparounds, crude heater, atmospheric column with side strippers, naphtha stabiliser, vacuum heater and column with steam ejectors; Johan Sverdrup crude on surrogate lumps (8 Mt/a) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`salicylic-acid-1`](processes/salicylic-acid-1/) | Salicylic acid by batch Kolbe-Schmitt carboxylation of dry sodium phenoxide with CO2 in a kneader-reactor, acidification with sulfuric acid, two crops, centrifuge, vacuum dryer and phenol recovery (1000 t/a, batch) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, batch recipe, LCI dataset) |
| [`silicon-carbide-1`](processes/silicon-carbide-1/) | Silicon carbide by the Acheson process (5000 kg/h crude SiC, concept) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`soda-ash-1`](processes/soda-ash-1/) | Soda ash by the Solvay ammonia-soda process (1000 t/d light ash, concept) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`sodium-azide-1`](processes/sodium-azide-1/) | Sodium azide by the hydrazine / methyl nitrite route: semi-batch absorption with gas vents, batch still, precipitation from the reaction liquor, filter-dryer and mother-liquor recycle (670 t/a, batch) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, batch recipe, LCI dataset) |
| [`sodium-chlorate-1`](processes/sodium-chlorate-1/) | Sodium chlorate by electrolysis of brine in undivided cells with dichromate, reaction tanks, vacuum crystallisation heated by the cells' heat, centrifuging and drying, hydrogen a co-product (50 000 t/a) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, electrochemical cell, LCI dataset) |
| [`sodium-cyanide-1`](processes/sodium-cyanide-1/) | Solid sodium cyanide from Andrussow HCN (6.25 t/h, 50 kt/a) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`sodium-nitrite-1`](processes/sodium-nitrite-1/) | Sodium nitrite from ammonia oxidation and soda absorption (with sodium nitrate by inversion) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`styrene-1`](processes/styrene-1/) | Styrene by adiabatic dehydrogenation of ethylbenzene (300 kt/a, concept) | concept (DWSIM cross-check with an unqualified property package; not reviewed) | yes (BFD/PFD, flowsheet, simulation, LCI dataset) |
| [`sulfur-recovery-1`](processes/sulfur-recovery-1/) | Sulfur recovery from refinery acid gas by the modified Claus process with a selective oxidation tail gas stage (100 t/d) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`sulfuric-acid-1`](processes/sulfuric-acid-1/) | Sulfuric acid from sulfur burning, double contact / double absorption (1000 t/d, 98.5 wt%) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`terephthalic-acid-1`](processes/terephthalic-acid-1/) | Purified terephthalic acid by air oxidation of p-xylene in acetic acid and hydropurification (1000 kt/a) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`tert-butanol-1`](processes/tert-butanol-1/) | tert-Butanol by direct hydration of the isobutene of a C4 raffinate over acidic ion-exchange resin (100 kt/a) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`tert-butyldimethylsilyl-chloride-1`](processes/tert-butyldimethylsilyl-chloride-1/) | tert-Butyldimethylsilyl chloride (TBSCl) by a batch Grignard route: semi-batch Grignard formation with a vent, silylation with a thiocyanate catalyst, filter-dryer, solvent recycle, batch rectification and flaking (580 t/a, batch) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, batch recipe, LCI dataset) |
| [`thf-1`](processes/thf-1/) | Tetrahydrofuran from 1,4-butanediol (50 kt/a, cyclodehydration and pressure-swing distillation) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`thionyl-chloride-1`](processes/thionyl-chloride-1/) | Thionyl chloride from sulfur, chlorine and SO2 over activated carbon (3.75 t/h) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`titanium-dioxide-1`](processes/titanium-dioxide-1/) | Titanium dioxide by the chloride process (100 kt/a raw rutile TiO2) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`urea-1`](processes/urea-1/) | Urea by CO2 stripping, total recycle, prilling (2000 t/d, concept) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`utility-chiller`](processes/utility-chiller/) | Chilled water at 6 degC, electric chiller (library utility; refrigerant losses not yet counted) | concept (Tier 1 form, design parameters ASSUMED; not reviewed) | no (manifest and LCI dataset only) |
| [`utility-cooling-tower`](processes/utility-cooling-tower/) | Cooling water, evaporative cooling tower, 25/35 degC (library utility) | concept (Tier 1 form, design parameters ASSUMED; not reviewed) | no (manifest and LCI dataset only) |
| [`utility-flare`](processes/utility-flare/) | Flaring of methane-rich waste gas (library utility) | concept (Tier 1 form, design parameters ASSUMED; not reviewed) | no (manifest and LCI dataset only) |
| [`utility-instrument-air`](processes/utility-instrument-air/) | Instrument air, dried, 8 bar(a) (library utility) | concept (Tier 1 form, design parameters ASSUMED; not reviewed) | no (manifest and LCI dataset only) |
| [`utility-steam-ng-boiler`](processes/utility-steam-ng-boiler/) | Steam, saturated 11 bar(a), natural-gas boiler (library utility) | concept (Tier 1 form, design parameters ASSUMED, combustion emissions from EPA AP-42; not reviewed) | no (manifest and LCI dataset only) |
| [`utility-wwtp`](processes/utility-wwtp/) | Wastewater treatment, activated sludge (library utility) | concept (Tier 1 form, design parameters ASSUMED; not reviewed) | no (manifest and LCI dataset only) |
| [`vcm-1`](processes/vcm-1/) | Vinyl chloride monomer by the balanced EDC process: HTC direct chlorination, oxygen-based fixed-bed oxychlorination with HCl recycle, EDC purification, thermal cracking, HCl and VCM columns, vent and residue incineration (300 kt/a) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`vinyl-acetate-1`](processes/vinyl-acetate-1/) | Vinyl acetate monomer by gas-phase acetoxylation of ethylene over Pd/Au, acetic acid cycle-gas scrubbing, CO2 removal, recycle gas and azeotropic and dewatering columns (200 kt/a) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`waste-incineration-1`](processes/waste-incineration-1/) | Waste incineration with energy recovery: mixed MSW on a moving grate, SNCR, 4.0 MPa(a) boiler, back-pressure turbine to district heating, semi-wet lime/carbon flue-gas cleaning (20 t/h) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, LCI dataset) |
| [`wwtp-a2o`](processes/wwtp-a2o/) | A2/O wastewater waterline with direct QSDsan simulation (ASM2d, software example) | concept (calculation maturity: not recorded; not reviewed) | yes (BFD/PFD, flowsheet, QSDsan simulation, no LCI dataset) |

Three separate axes, named as in core's [glossary](https://github.com/ChemE-as-Code/core/blob/main/docs/concepts/glossary.md):

- **design maturity** is `process.yaml` `maturity` (`concept` to `operating-reference`): how far
  the design is claimed to be taken. The claim is capped by evidence: in an engineering project
  `cheme maturity` warns (`cheme.maturity-claim-exceeds`) when it exceeds what the calculation
  maturity supports; beside a Tier 0/1 LCI dataset it is at most `concept`
  (`cheme.lci-tier-maturity`).
- **calculation maturity** is `checks/maturity.json` (`sourced`, `balanced`, `predictive`,
  `engineering`): the level `cheme maturity` evaluates from the files of an engineering project.
  `sourced` supports at most `concept`, `balanced` and `predictive` at most `screening`,
  `engineering` at most `basic-engineering`.
- **review status** is `process.yaml` `validation.status` (`unreviewed` to `industry-validated`):
  who has checked the design. Only people set it; passing automated checks is not a review.

## Working on a process

Each engineering project is self-contained: run `cheme` and Claude Code **in its folder**
(`cd processes/asu-1`). `cheme` finds the plant by walking up to `plant.yaml`, and what its
docs call "the repository root" is that folder. Once per clone, in a process folder:
`cheme git-setup` (readable P&ID diffs and the pre-commit check of that plant).

## Adding a process

See [CONTRIBUTING.md](CONTRIBUTING.md): copy `templates/process/` to `processes/<id>/`, fill in
`process.yaml`, add new chemicals to the registry. No change to the Atlas is needed.

## Building the catalog and the LCI database

```sh
uv run scripts/build_catalog.py --library . --out dist [--artifacts <previews>] [--snapshots <snapshots>] [--strict] [--public] [--cheme cheme]
uv run scripts/build_lci.py --library . --out dist --version 0.1.0 [--strict] [--public] [--system-model substitution] [--previous <earlier build>]
uv run --python 3.12 --with pytest --with pyyaml --with jsonschema --with openpyxl --with ./python --with bw2calc pytest -q tests
```

**Benchmarks need core.** The KPIs of `benchmarks/` are converted to their units by core's
`foundation.units` ([docs/benchmarks.md](docs/benchmarks.md)). Without core a KPI is
`unchecked`, which fails `--strict`, and the tests that need core are skipped. Add core with
`--with "cheme-as-code[units] @ git+https://github.com/ChemE-as-Code/core.git"` (or a local
clone) to the `uv run` of the builds and the tests; CI does, with core pinned to one commit
(`.github/workflows/validate.yml`), and sets `ATLAS_REQUIRE_CORE` so a missing core fails the
tests there.

**Reactions.** The catalog's `reactions.json` lists every reaction of the processes'
`process/reactions.yaml` once (`scripts/reactions.py`, ADR 0023): the same species (by the
component's CAS number in `process/materials.yaml`) with the same coefficients up to a factor,
in the same direction unless reversible. Each reaction has its slug (from the equation with each
formula in one order, stable while the reaction is), equation, species (with the registry chemical of the same CAS number,
else none), the processes and families that use it and its variants (the same stoichiometry
reversible or written the other way); each process's statement of it keeps its own id,
equation, conversion, heat of reaction (kJ/kmol, as given and `per_equation` for the merged
equation), equilibrium constant, rate, catalyst (with its `process/catalysts.yaml` entry and
window: K, kPa), phase, sources, and the process's maturity and review status. Each statement
also has its element balance (`balance`), core's rule (`cheme.reaction-element-balance`, with
core's formula parser when core is installed, else a copy of it): the atoms per element of its
own stoichiometry with its components' formulas, `balanced` within 1e-9, `unbalanced` (with
`change`, atoms created per element) or `not-checkable` (with `missing`: each component not in
`materials.yaml`, without a formula, with one the parser does not read, or withheld from a
public build); never balanced when not checked. A reaction sums them per process, as a process
can state it more than once (a process balances only when each of its statements does;
`balance`: `balanced` in every process, `unbalanced` in any, `not-checkable` when none balances,
else `partial`; with the counts of processes and the `reasons` a statement was not checkable)
and says whether any statement cites a source (`has_sources`: a non-blank source for the
reaction, its conversion, its heat of reaction or its catalyst entry). A public build
lists the published processes only, without a file their `publication.exclude` covers
(core's glob rules, `publication.excluded`). With
`--cheme <command>`, a reaction also names the templates of core's reaction library
(`cheme chemistry library --json`) of the same stoichiometry (`templates`, and the command to
add one); without it, or when the command fails (a warning), `templates` is null.

**Design cases and regional scenarios.** One engineering project serves several operating
cases (flowsheet `cases:`, each with its declared `capacity`) and several geographical
backgrounds (`scenarios:` in `lca/lca.yaml` with `location`, `year`, `electricity`, `missing:`,
`proxy:`; core docs/framework/lci-scenarios.md). No folder is copied per region or capacity.
Run `cheme assess lca-scenarios --write` in the process folder and commit `lca/scenarios/`; the
catalog gives each process `lca.design_cases` and `lca.scenarios` and copies the records to
`scenarios/<id>/<scenario>.json`. A scenario whose values may not be published, or whose record
is stale, keeps its geography, states and gaps but loses its totals. Each scenario also carries
core's comparability verdict against the baseline (`comparability`: `like-for-like`, `proxy`,
`not comparable`, ADR 0016), the study `boundary`, and each link's factor `scope`.
ASU-1 has `nl-grid` and `de-grid` on core's packaged EEA 2024 grid factors (D-107). They are
**not comparable** with the UK baseline (D-110): EEA counts direct emissions at generation,
while the baseline factor is at the consumer with T&D and well-to-tank, a difference in basis
that a declared proxy discloses but does not bridge. A scenario missing data the baseline has
is not comparable as well.

CI (`.github/workflows/validate.yml`): every `processes/*/plant.yaml` is validated with `cheme`
in its folder; the library job runs the tests (including the Brightway round trip) and builds
the catalog and the LCI database, and the public catalog (`--public`: only processes with
`publication.status: public` and a licence, placeholder footprints withheld; see CONTRIBUTING.md). Nothing is
published. `.github/workflows/release.yml` (started by hand) drafts an LCI release with its
change report and archive metadata as a workflow artifact; it publishes nothing, as the release
decision is the owner's (docs/governance.md).

## Repository size

A DEXPI P&ID is 1 to 3 MB of XML (ASU-1's folder is about 14 MB), and every revision stays in
the history, so the clone grows with each process and each P&ID change. To keep that cheap:

- **Shallow clones where no history is needed.** CI checks out with `fetch-depth: 1`, except
  the library job, which builds the catalog: its git facts (each folder's last commit, whether
  previews and snapshots are behind it) need the history, so it uses `fetch-depth: 0`. A
  catalog built from a shallow clone gives every folder the head commit. For work on one
  process, a shallow sparse clone is enough:
  `git clone --depth 1 --filter=blob:none --sparse <url> && git sparse-checkout set processes/<id>`.
- **Keep generated output out of git.** `build/` and `dist/` are ignored: previews, viewer
  snapshots (about 14 MB per process) and the catalog are rebuilt from the sources.
  `export_snapshots.py --cache DIR` reuses a snapshot until its folder, the `cheme` version or
  the export options change.
- **Git LFS only for large generated binaries** that must be versioned (renders, meshes,
  spreadsheets exported for others), should they ever be committed. Never for the DEXPI XML or
  other engineering sources: they must stay text, diffable (`diff=dexpi`, `.gitattributes`) and
  reviewable. Blobs committed before a file moves to LFS stay in the history unless it is
  rewritten (`git lfs migrate`), so decide before the first commit.
