# Coverage roadmap

Which industrial products and processes the library covers, in which order and with which
technology variants. It turns "all industrial processes" into a plan that can be tracked
(process-library#47, part of the LCI gap analysis #43).

The source is [`coverage.yaml`](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml) (schema `schemas/coverage.schema.json`). The
catalog build reads it and writes `coverage.json`: each entry with the library processes that
cover it, plus a summary the Atlas can show ("N of the top 50 are covered, at these tiers").
The top 50 are the first 50 **ranked** entries, a judgement on the four criteria below, not
production volume alone: most volumes are not sourced yet. `coverage.json` says so in
`summary.basis`. An entry added with a covering process gets no rank until someone ranks it on
those criteria (ADR 0073), and unranked entries show `-` in the rank column.
The table below is generated from `coverage.yaml` by `scripts/coverage_report.py`;
`tests/test_registry.py` fails if it is not current. Run the script after changing the roadmap;
never edit the table by hand.

## Ranking criteria

Entries are ranked by judgement on four criteria. No formula is applied, because most volumes
are not sourced yet:

1. **Global production volume**, as an order of magnitude only (Mt/a bands), each with its
   source. `n/a, to be sourced` means nobody has sourced it yet. It does not mean small. No
   precise figure is recorded.
2. **GHG and other burdens**: high where the cited sources show a large CO2, N2O or energy
   burden. Examples are N2O from nitric and adipic acid (IPCC 2006 Vol. 3), calcination CO2 in
   cement and lime, and the fossil hydrogen behind ammonia and methanol (IEA).
3. **Value-chain reach**: how many other entries an entry feeds (`feeds:`), and whether the
   Atlas graph needs it to connect processes. Examples: NH3 → HNO3 → AN, ethylene → EO → MEG,
   methanol → formaldehyde and acetic acid, ASU → N2/O2 for ammonia, EO, steel and e-fuels.
4. **Open sources**: EU BREFs (LVIC-AAF, LVIC-S, LVOC, CAK, POL, REF, CLM, IS, NFM, LCP, CWW,
   WI, WT), the IPCC guidelines, IEA reports and open reference flowsheets (IDAES HDA). These
   make Tier 1 or Tier 2 possible without licensed data. Sources are cited only. Nothing is
   copied from them (CLAUDE.md).

Utilities (steam, cooling water, wastewater treatment, demineralised water, refrigeration) are
ranked by reach rather than volume, because every process needs them (#45).

## Tiers

`tier` is the planned entry tier. **0** is stoichiometric, with the screening
defaults of Hischier et al. 2005, as reported in, capped in maturity (calculation maturity
`sourced`, design maturity at most `concept`) and DQR. **1** is sourced conceptual data (BREF
ranges, published balances). **2** is a flowsheet design (a ChemE-as-Code
project). Breadth (Tier 0/1) and depth (Tier 2) grow in parallel. An entry's `covered_by` gives
the tier each covering process reaches.

The tier credited in `covered_by` is the form the folder takes, read from its files: a
ChemE-as-Code project with a process flowsheet (`plant.yaml`, `process/flowsheet.yaml`) is
Tier 2; a library utility (manifest and LCI dataset only) takes its dataset's tier (no utility
is in that form any more: all six are Tier 2 projects since the 2026-12-03 integration). The
tier says nothing about quality: design maturity, calculation maturity and review status are
separate axes (REFERENCE.md), and the `note` of each `covered_by` states them (most projects are
`concept`, `unreviewed`). A tier is never credited above what the folder's files reach.

## Technology variants and market mixes

Each entry lists its technology variants. `market_mix: true` marks the variants a production or
consumption mix needs (#49). Examples: hydrogen from SMR, coal and by-product routes;
chlor-alkali from membrane and diaphragm cells; nitric acid with and without N2O abatement.
Emerging routes (PEM, alkaline and SOEC electrolysis, e-methanol, e-ammonia, DAC, plastic
pyrolysis, bio-ethylene) are variants or entries of their own. They are not in today's mixes.

## Route groups

Once a product has two or more routes, the catalog build compares them: `routes.json`
(`scripts/routes.py`, ChemE-as-Code/website#38) holds, per substance made, one row per process
and LCI dataset making it, with the technology, tier, design maturity and review status,
geography and year, the energy, feedstocks and key emissions per functional unit, the benchmark
KPIs and the footprint where the catalog keeps it (with the Monte Carlo interval of `lca/uncertainty.csv`).
Nothing is estimated for it: every value is read from the manifests, datasets and LCA files, and
a public build withholds a footprint exactly as it withholds the LCA.

The comparability of the routes is computed, criterion by criterion: the same reference product
(registry grade and state), functional unit, inventory boundary, system model, allocation, the
background data behind any impact numbers, and every route's TfS DQR within `DQR_SPREAD` (1.0,
ASSUMED: one step of the pedigree scale, a library convention, not a value from a standard) of
the best. A route that differs from most routes, or states nothing, carries the flag, so the
Atlas warns next to its row. The per-functional-unit inventory is unallocated, as KPIs are
reported: a co-product of a multi-output dataset gets none, since its share is the LCI build's
allocation. A comparative assertion disclosed to the public needs a critical review (ISO 14044);
the Atlas says so on every comparison. The test library is `tests/fixtures/routes/`.

## Families and ISIC

Every entry has a `family` from [`taxonomy/families.yaml`](https://github.com/ChemE-as-Code/process-library/blob/main/taxonomy/families.yaml), the same
taxonomy that `process.yaml` `families` is validated against. The taxonomy maps each family to
ISIC Rev.4 and NACE Rev. 2 classes, so coverage can also be reported by activity class.

## Next 10 (working plan, accepted 2026-10-25)

`next: true` marks the next batch. The list was accepted as the working plan on 2026-10-25
(#47). It is a plan, not a commitment: the order can change, and a change goes through
`coverage.yaml`.

1. **ammonia** (SMR): the first reactive process. It exercises element balances with carbon,
  combustion and flue gas outside the stream table, the CO2 co-product
   cut-off (decision 4) and steam and cooling water as library utilities (#45).
2. **hydrogen** (PEM and alkaline electrolysis; SMR as the reference variant).
3. **methanol** (natural gas; e-methanol as the variant that reuses the hydrogen and CO2).
4. **nitric acid**: N2O as a process emission and the NH3 → HNO3 chain.
5. **urea**: consumes the ammonia plant's CO2 and closes the first fertiliser chain.
6. **chlor-alkali** (membrane): electricity-driven. Its sector PCR (Euro Chlor) overrides the
   allocation hierarchy, and it has a hydrogen co-product (energy allocation).
7. **steam generation**, 8. **cooling water** and 9. **wastewater treatment**: the utility
   datasets every process links to (#45). Cooling water replaces today's screening proxy.
10. **toluene HDA**: a case study with an open reference flowsheet (#302).

## The ranked list

| rank | id | product or process | family | volume (Mt/a) | GHG and other burdens | variants | feeds | tier | covered |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `ammonia` **next** | Ammonia | ammonia | 100-1000 (iea-ammonia-2021) | high; NOx, natural gas use | smr, smr-ccs, coal-gasification, electrolytic | nitric-acid, urea, ammonium-nitrate, ammonium-sulfate, npk-fertilizers, acrylonitrile, caprolactam | 2 | ammonia-1 (T2), ammonia-coal-1 (T2) |
| 2 | `hydrogen` **next** | Hydrogen | hydrogen | 10-100 (iea-ghr-2023) | high | smr, smr-ccs, atr-ccs, coal-gasification, pem, alkaline, soec, by-product | ammonia, methanol, hydrotreating, hydrocracking, e-fuels, iron-steel, toluene-hda, propylene-glycol | 2 | hydrogen-1 (T2), hydrogen-pem-electrolysis-1 (T2), hydrogen-coal-1 (T2) |
| 3 | `air-separation` | Oxygen, nitrogen and argon by air separation | air-separation | n/a, to be sourced | medium | cryogenic, psa-vsa, membrane | ammonia, ethylene-oxide, iron-steel, e-fuels, methanol | 2 | asu-1 (T2) |
| 4 | `ethylene` | Ethylene and propylene by steam cracking | olefins | 100-1000 (iea-petchem-2018) | high | naphtha, ethane, lpg, mto, bio-ethanol, ethane-odh | ethylene-oxide, polyethylene, vcm, styrene, propylene-oxide, polypropylene, butadiene, btx | 1 | ethylene-1 (T2), ethylene-naphtha-1 (T2), bio-ethylene-1 (T2), ethylene-odh-1 (T2) |
| 5 | `methanol` **next** | Methanol | methanol | n/a, to be sourced | high | natural-gas, coal, e-methanol, biomass | formaldehyde, acetic-acid, mto-olefins, e-fuels | 2 | methanol-1 (T2), methanol-coal-1 (T2) |
| 6 | `nitric-acid` **next** | Nitric acid | nitric-acid | n/a, to be sourced | high; N2O, NOx | dual-pressure, mono-pressure, n2o-abatement | ammonium-nitrate, npk-fertilizers, adipic-acid | 2 | nitric-acid-1 (T2) |
| 7 | `urea` **next** | Urea | fertilizers | n/a, to be sourced | medium | co2-stripping, nh3-stripping | - | 1 | urea-1 (T2), urea-nh3-stripping-1 (T2) |
| 8 | `chlor-alkali` **next** | Chlorine, caustic soda and hydrogen (chlor-alkali) | chlor-alkali | n/a, to be sourced | medium; electricity, mercury (legacy cells) | membrane, diaphragm, mercury | vcm, propylene-oxide, mdi-tdi, hydrogen, polycarbonate | 2 | chlor-alkali-1 (T2), chlor-alkali-diaphragm-1 (T2) |
| 9 | `sulfuric-acid` | Sulfuric acid | sulfuric-acid | n/a, to be sourced | low; SO2 | sulfur-burning, metallurgical | phosphoric-acid, ammonium-sulfate, titanium-dioxide, caprolactam, aluminium-sulfate | 1 | sulfuric-acid-1 (T2), sulfuric-acid-metallurgical-1 (T2) |
| 10 | `cement-clinker` | Cement clinker | cement-lime | 1000-10000 (usgs-mcs-2024) | high | dry-kiln, dry-kiln-ccs | carbon-capture | 2 | cement-clinker-1 (T2) |
| 11 | `iron-steel` | Iron and steel | iron-steel | 1000-10000 (usgs-mcs-2024) | high | bf-bof, dri-gas-eaf, dri-h2-eaf, scrap-eaf | - | 2 | iron-steel-1 (T2), electric-arc-furnace-steel-1 (T2), dri-eaf-steel-1 (T2) |
| 12 | `refinery-distillation` | Crude oil distillation (atmospheric and vacuum) | refining | n/a, to be sourced | high | - | catalytic-reforming, hydrotreating, fcc, hydrocracking, ethylene | 2 | refinery-distillation-1 (T2) |
| 13 | `steam-generation` **next** | Steam generation (boiler, CHP) | steam-and-heat | n/a, to be sourced | high | gas-boiler, chp, electric-boiler, heat-pump | ammonia, methanol, ethylene-oxide, styrene, bioethanol | 2 | utility-steam-ng-boiler (T2), utility-chp-gas (T2) |
| 14 | `ethylene-oxide` | Ethylene oxide and ethylene glycols | oxygenates | n/a, to be sourced | medium | oxygen-based, air-based, omega | pet, ethanolamines | 1 | ethylene-glycol-1 (T2), ethylene-oxide-1 (T2) |
| 15 | `polyethylene` | Polyethylene (HDPE, LLDPE, LDPE) | polyolefins | n/a, to be sourced | medium; end of life | hdpe-slurry, lldpe-gas-phase, ldpe-high-pressure | plastic-pyrolysis | 2 | polyethylene-1 (T2), lldpe-1 (T2), ldpe-1 (T2) |
| 16 | `polypropylene` | Polypropylene | polyolefins | n/a, to be sourced | medium; end of life | bulk-loop, gas-phase | plastic-pyrolysis | 2 | polypropylene-1 (T2), polypropylene-gas-phase-1 (T2) |
| 17 | `propylene-pdh` | Propylene by propane dehydrogenation | olefins | n/a, to be sourced | medium | pdh, fcc, metathesis | polypropylene, propylene-oxide, acrylonitrile, cumene-phenol, acrylic-acid, 2-ethylhexanol, acrolein | 2 | propylene-pdh-1 (T2), propylene-fcc-1 (T2) |
| 18 | `btx` | Benzene, toluene and xylenes | aromatics | n/a, to be sourced | medium | reformate, pygas, hda | styrene, cumene-phenol, terephthalic-acid, caprolactam, mdi-tdi, linear-alkylbenzene | 2 | btx-1 (T2) |
| 19 | `soda-ash` | Soda ash | soda-ash | 10-100 (usgs-mcs-2024) | medium; calcium chloride effluent (Solvay) | solvay, trona, hou | - | 1 | soda-ash-1 (T2), soda-ash-trona-1 (T2) |
| 20 | `terephthalic-acid` | Purified terephthalic acid | oxygenates | n/a, to be sourced | medium | - | pet | 2 | terephthalic-acid-1 (T2) |
| 21 | `ammonium-nitrate` | Ammonium nitrate and calcium ammonium nitrate | fertilizers | n/a, to be sourced | medium | an-prilled, an-granulated, can | npk-fertilizers | 2 | ammonium-nitrate-1 (T2), ammonium-nitrate-granulated-1 (T2), ammonium-nitrate-1 (T1) |
| 22 | `wastewater-treatment` **next** | Wastewater treatment (activated sludge) | wastewater-treatment | n/a, to be sourced | medium; CH4, N2O, eutrophication | - | - | 2 | utility-wwtp (T2), wwtp-a2o (T2), wwtp-mle (T2) |
| 23 | `cooling-water` **next** | Cooling water system | utilities | n/a, to be sourced | low; water use | - | air-separation, ammonia, methanol | 2 | utility-cooling-tower (T2) |
| 24 | `phosphoric-acid` | Phosphoric acid (wet process) | phosphoric-acid | n/a, to be sourced | low; phosphogypsum | dihydrate, hemihydrate | npk-fertilizers | 2 | phosphoric-acid-1 (T2) |
| 25 | `vcm` | Vinyl chloride monomer (balanced EDC process) | chlorinated-organics | n/a, to be sourced | medium; chlorinated emissions | - | pvc | 2 | vcm-1 (T2) |
| 26 | `pvc` | Polyvinyl chloride | polymers | n/a, to be sourced | medium | suspension, emulsion | - | 1 | pvc-1 (T2) |
| 27 | `styrene` | Styrene (via ethylbenzene) | styrenics | n/a, to be sourced | medium | eb-dehydrogenation, po-sm | polystyrene | 1 | styrene-1 (T2), propylene-oxide-sm-1 (T2) |
| 28 | `pet` | Polyethylene terephthalate | polymers | n/a, to be sourced | medium | - | plastic-pyrolysis | 2 | pet-1 (T2) |
| 29 | `catalytic-reforming` | Catalytic reforming | refining | n/a, to be sourced | medium | - | btx, hydrotreating | 2 | catalytic-reforming-1 (T2) |
| 30 | `hydrotreating` | Hydrotreating and hydrodesulfurisation | refining | n/a, to be sourced | medium | - | sulfur-recovery | 2 | hydrotreating-1 (T2) |
| 31 | `fcc` | Fluid catalytic cracking | refining | n/a, to be sourced | high | - | propylene-pdh | 2 | fcc-1 (T2) |
| 32 | `bioethanol` | Bioethanol | bioethanol | n/a, to be sourced | medium; land use | corn-dry-mill, sugarcane, lignocellulosic | bio-ethylene, carbon-capture | 1 | bioethanol-1 (T2), bioethanol-sugarcane-1 (T2), cellulosic-ethanol-1 (T2) |
| 33 | `adipic-acid` | Adipic acid | oxygenates | n/a, to be sourced | high; N2O | - | polyamide-66, 1-6-hexanediol | 2 | adipic-acid-1 (T2) |
| 34 | `acetic-acid` | Acetic acid | oxygenates | n/a, to be sourced | low | methanol-carbonylation, acetaldehyde-oxidation | terephthalic-acid | 1 | acetic-acid-1 (T2), acetic-acid-oxidation-1 (T2) |
| 35 | `formaldehyde` | Formaldehyde | oxygenates | n/a, to be sourced | low | silver, metal-oxide | mdi-tdi | 1 | formaldehyde-1 (T2), formaldehyde-silver-1 (T2) |
| 36 | `propylene-oxide` | Propylene oxide | oxygenates | n/a, to be sourced | medium | chlorohydrin, hppo, po-sm, po-tba | propylene-glycol | 2 | propylene-oxide-1 (T2), propylene-oxide-sm-1 (T2), propylene-oxide-tba-1 (T2) |
| 37 | `butadiene` | Butadiene (C4 extraction) | olefins | n/a, to be sourced | low | - | methyl-tert-butyl-ether, tert-butanol | 2 | butadiene-1 (T2) |
| 38 | `cumene-phenol` | Cumene, phenol and acetone | oxygenates | n/a, to be sourced | low | - | bisphenol-a, polycarbonate, isophorone | 0 | acetone-1 (T2) |
| 39 | `carbon-capture` | CO2 capture and conditioning | carbon-capture | n/a, to be sourced | high | high-purity, amine-post-combustion, dac | e-fuels, methanol, urea | 2 | carbon-capture-1 (T2) |
| 40 | `lime` | Lime | cement-lime | 100-1000 (usgs-mcs-2024) | high | - | soda-ash, iron-steel | 2 | lime-1 (T2) |
| 41 | `aluminium` | Primary aluminium | aluminium | 10-100 (usgs-mcs-2024) | high; PFC | - | - | 2 | aluminium-1 (T2) |
| 42 | `npk-fertilizers` | NPK fertilisers | fertilizers | n/a, to be sourced | medium | nitrophosphate, mixed-acid | - | 2 | npk-fertilizers-1 (T2) |
| 43 | `ammonium-sulfate` | Ammonium sulfate | fertilizers | n/a, to be sourced | low | as-synthetic, as-caprolactam, as-coke-oven | - | 2 | ammonium-sulfate-1 (T2), caprolactam-1 (T2) |
| 44 | `toluene-hda` **next** | Benzene by toluene hydrodealkylation | aromatics | n/a, to be sourced | low | - | - | 2 | hda-1 (T2) |
| 45 | `e-fuels` | Synthetic fuels from H2 and CO2 (Fischer-Tropsch, methanol-to-fuels) | synthetic-fuels | n/a, to be sourced | high | rwgs-ft, mtj | - | 2 | e-fuels-1 (T2) |
| 46 | `plastic-pyrolysis` | Plastic waste pyrolysis | chemical-recycling | n/a, to be sourced | medium | - | ethylene | 2 | plastic-pyrolysis-1 (T2) |
| 47 | `hydrocracking` | Hydrocracking | refining | n/a, to be sourced | medium | - | - | 2 | hydrocracking-1 (T2) |
| 48 | `sulfur-recovery` | Sulfur recovery (Claus) | sulfuric-acid | 10-100 (usgs-mcs-2024) | low; SO2 | - | sulfuric-acid | 2 | sulfur-recovery-1 (T2) |
| 49 | `bio-ethylene` | Bio-ethylene by ethanol dehydration | bio-based-chemicals | n/a, to be sourced | medium | - | polyethylene | 2 | bio-ethylene-1 (T2) |
| 50 | `waste-incineration` | Waste incineration with energy recovery | waste-treatment | n/a, to be sourced | medium | - | steam-generation | 2 | waste-incineration-1 (T2) |
| 51 | `caprolactam` | Caprolactam | nitrogen-organics | n/a, to be sourced | medium; N2O | conventional, pa6-recycling | polyamide-6 | 2 | caprolactam-1 (T2), caprolactam-pa6-recycling-1 (T2) |
| 52 | `acrylonitrile` | Acrylonitrile (propylene ammoxidation) | nitrogen-organics | n/a, to be sourced | low; HCN by-product | - | adiponitrile | 2 | acrylonitrile-1 (T2) |
| 53 | `mdi-tdi` | Isocyanates (MDI, TDI) | nitrogen-organics | n/a, to be sourced | medium; phosgene | - | - | 0 | mdi-1 (T2), tdi-1 (T2) |
| 54 | `polystyrene` | Polystyrene | polymers | n/a, to be sourced | low | - | - | 0 | polystyrene-1 (T2) |
| 55 | `biogas` | Biogas and biomethane | biogas | n/a, to be sourced | medium; CH4 slip | anaerobic-digestion, upgrading | steam-generation, hydrogen | 2 | biogas-1 (T2) |
| 56 | `hydrogen-peroxide` | Hydrogen peroxide (anthraquinone process) | inorganic-chemicals | n/a, to be sourced | low | - | propylene-oxide | 0 | hydrogen-peroxide-1 (T2) |
| 57 | `titanium-dioxide` | Titanium dioxide | inorganic-chemicals | n/a, to be sourced | medium; acid waste (sulfate route) | sulfate, chloride | - | 0 | titanium-dioxide-1 (T2), titanium-dioxide-sulfate-1 (T2) |
| 58 | `power-generation` | Electricity generation (on-site and grid technologies) | power-generation | n/a, to be sourced | high | - | air-separation, chlor-alkali, hydrogen, aluminium | 2 | power-generation-1 (T2), power-generation-coal-1 (T2) |
| 59 | `demineralised-water` | Demineralised water | utilities | n/a, to be sourced | low | - | steam-generation, hydrogen | 1 | demineralised-water-1 (T2) |
| 60 | `refrigeration` | Refrigeration and compressed air | utilities | n/a, to be sourced | low; refrigerant leaks (HFCs) | - | - | 2 | utility-chiller (T2), utility-instrument-air (T2) |
| 61 | `mto-olefins` | Methanol to olefins | olefins | n/a, to be sourced | high | - | polyethylene, polypropylene | 0 | mto-olefins-1 (T2) |
| 62 | `acetaldehyde` | Acetaldehyde (Wacker oxidation of ethylene) | oxygenates | n/a, to be sourced | n/a | - | - | 2 | acetaldehyde-1 (T2) |
| 63 | `acetic-anhydride` | Acetic anhydride | oxygenates | n/a, to be sourced | n/a | - | - | 2 | acetic-anhydride-1 (T2) |
| 64 | `acetylene` | Acetylene | olefins | n/a, to be sourced | n/a | - | - | 2 | acetylene-1 (T2) |
| 65 | `alumina` | Alumina (Bayer process) | aluminium | n/a, to be sourced | n/a | - | aluminium | 2 | alumina-1 (T2) |
| 66 | `aniline` | Aniline (nitrobenzene hydrogenation) | nitrogen-organics | n/a, to be sourced | n/a | - | - | 2 | aniline-1 (T2) |
| 67 | `bromine` | Bromine from brine | inorganic-chemicals | n/a, to be sourced | n/a | - | - | 2 | bromine-1 (T2) |
| 68 | `chloromethane` | Chloromethane (methanol hydrochlorination) | chlorinated-organics | n/a, to be sourced | n/a | - | - | 2 | chloromethane-1 (T2) |
| 69 | `dimethylformamide` | N,N-Dimethylformamide | nitrogen-organics | n/a, to be sourced | n/a | - | - | 2 | dmf-1 (T2) |
| 70 | `ethanol-synthetic` | Ethanol by direct hydration of ethylene | oxygenates | n/a, to be sourced | n/a | - | - | 2 | ethanol-1 (T2) |
| 71 | `flaring` | Flaring of waste gas | waste-treatment | n/a, to be sourced | n/a | - | - | 2 | utility-flare (T2) |
| 72 | `formic-acid` | Formic acid (methyl formate hydrolysis) | oxygenates | n/a, to be sourced | n/a | - | - | 2 | formic-acid-1 (T2) |
| 73 | `glycerol-refining` | Glycerol refining (from biodiesel crude glycerol) | bio-based-chemicals | n/a, to be sourced | n/a | - | propylene-glycol | 2 | glycerol-1 (T2) |
| 74 | `hydrazine` | Hydrazine hydrate | inorganic-chemicals | n/a, to be sourced | n/a | - | - | 2 | hydrazine-1 (T2) |
| 75 | `hydrogen-bromide` | Hydrogen bromide and hydrobromic acid | inorganic-chemicals | n/a, to be sourced | n/a | - | - | 2 | hydrogen-bromide-1 (T2) |
| 76 | `hydrogen-chloride` | Hydrogen chloride and hydrochloric acid (synthesis) | chlor-alkali | n/a, to be sourced | n/a | - | - | 2 | hydrogen-chloride-1 (T2) |
| 77 | `hydroxylamine` | Hydroxylamine (as hydroxylammonium sulfate) | inorganic-chemicals | n/a, to be sourced | n/a | - | - | 2 | hydroxylamine-1 (T2) |
| 78 | `iodine` | Iodine from brine | inorganic-chemicals | n/a, to be sourced | n/a | - | - | 2 | iodine-1 (T2) |
| 79 | `isobutene` | Isobutene (MTBE cracking) | olefins | n/a, to be sourced | n/a | - | - | 2 | isobutene-1 (T2) |
| 80 | `kraft-pulp` | Bleached kraft pulp with chemical recovery | bio-based-chemicals | n/a, to be sourced | n/a | - | - | 2 | kraft-pulp-1 (T2) |
| 81 | `methylamines` | Methylamines (MMA, DMA, TMA) | nitrogen-organics | n/a, to be sourced | n/a | - | - | 2 | methylamines-1 (T2) |
| 82 | `natural-gas-processing` | Natural gas processing (acid gas removal, dehydration, NGL recovery) | fuels | n/a, to be sourced | n/a | - | - | 2 | natural-gas-processing-1 (T2) |
| 83 | `phosgene` | Phosgene | chlorinated-organics | n/a, to be sourced | n/a | - | polycarbonate | 2 | phosgene-1 (T2) |
| 84 | `phosphorus-oxychloride` | Phosphorus oxychloride | inorganic-chemicals | n/a, to be sourced | n/a | - | - | 2 | phosphorus-oxychloride-1 (T2) |
| 85 | `potassium-permanganate` | Potassium permanganate | inorganic-chemicals | n/a, to be sourced | n/a | - | - | 2 | potassium-permanganate-1 (T2) |
| 86 | `silicon-carbide` | Silicon carbide (Acheson process) | inorganic-chemicals | n/a, to be sourced | n/a | - | - | 2 | silicon-carbide-1 (T2) |
| 87 | `sodium-cyanide` | Sodium cyanide | inorganic-chemicals | n/a, to be sourced | n/a | - | - | 2 | sodium-cyanide-1 (T2) |
| 88 | `sodium-nitrite` | Sodium nitrite | inorganic-chemicals | n/a, to be sourced | n/a | - | - | 2 | sodium-nitrite-1 (T2) |
| 89 | `tetrahydrofuran` | Tetrahydrofuran (from 1,4-butanediol) | oxygenates | n/a, to be sourced | n/a | - | - | 2 | thf-1 (T2) |
| 90 | `thionyl-chloride` | Thionyl chloride | inorganic-chemicals | n/a, to be sourced | n/a | - | - | 2 | thionyl-chloride-1 (T2) |
| 91 | `carbon-monoxide-co2-electrolysis` | Carbon monoxide by CO2 electrolysis | electrolysis | n/a, to be sourced | n/a | rbpm-mea | - | 2 | co2-electrolysis-bpm-1 (T2) |
| 92 | `n-bromosuccinimide` | N-Bromosuccinimide | nitrogen-organics | n/a, to be sourced | n/a | - | - | 2 | n-bromosuccinimide-1 (T2) |
| 93 | `phosphorus-tribromide` | Phosphorus tribromide | inorganic-chemicals | n/a, to be sourced | n/a | - | - | 2 | phosphorus-tribromide-1 (T2) |
| 94 | `benzyl-chloroformate` | Benzyl chloroformate | chlorinated-organics | n/a, to be sourced | n/a | - | - | 2 | benzyl-chloroformate-1 (T2) |
| 95 | `methylmagnesium-bromide` | Methylmagnesium bromide | inorganic-chemicals | n/a, to be sourced | n/a | - | - | 2 | methylmagnesium-bromide-1 (T2) |
| 96 | `sodium-azide` | Sodium azide | inorganic-chemicals | n/a, to be sourced | n/a | - | - | 2 | sodium-azide-1 (T2) |
| 97 | `carbon-tetrabromide` | Carbon tetrabromide | chlorinated-organics | n/a, to be sourced | n/a | - | - | 2 | carbon-tetrabromide-1 (T2) |
| 98 | `benzoyl-chloride` | Benzoyl chloride | chlorinated-organics | n/a, to be sourced | n/a | - | - | 2 | benzoyl-chloride-1 (T2) |
| 99 | `p-toluenesulfonyl-chloride` | p-Toluenesulfonyl chloride | chlorinated-organics | n/a, to be sourced | n/a | - | - | 2 | p-toluenesulfonyl-chloride-1 (T2) |
| 100 | `ammonium-hydroxide` | Ammonium hydroxide (aqueous ammonia) | ammonia | n/a, to be sourced | n/a | - | power-generation, waste-incineration | 2 | ammonium-hydroxide-1 (T2) |
| 101 | `methyltriphenylphosphonium-bromide` | Methyltriphenylphosphonium bromide | chlorinated-organics | n/a, to be sourced | n/a | - | - | 2 | methyltriphenylphosphonium-bromide-1 (T2) |
| 102 | `benzyl-bromide` | Benzyl bromide | chlorinated-organics | n/a, to be sourced | n/a | - | - | 2 | benzyl-bromide-1 (T2) |
| 103 | `acetyl-chloride` | Acetyl chloride | chlorinated-organics | n/a, to be sourced | n/a | - | - | 2 | acetyl-chloride-1 (T2) |
| 104 | `iodomethane` | Iodomethane (methyl iodide) | chlorinated-organics | n/a, to be sourced | n/a | - | - | 2 | iodomethane-1 (T2) |
| 105 | `copper-i-chloride` | Copper(I) chloride | inorganic-chemicals | n/a, to be sourced | n/a | - | - | 2 | copper-i-chloride-1 (T2) |
| 106 | `di-tert-butyl-dicarbonate` | Di-tert-butyl dicarbonate | oxygenates | n/a, to be sourced | n/a | - | - | 2 | di-tert-butyl-dicarbonate-1 (T2) |
| 107 | `hydrogen-iodide` | Hydrogen iodide | inorganic-chemicals | n/a, to be sourced | n/a | - | - | 2 | hydrogen-iodide-1 (T2) |
| 108 | `benzyl-alcohol` | Benzyl alcohol (benzyl chloride hydrolysis) | oxygenates | n/a, to be sourced | n/a | - | - | 2 | benzyl-alcohol-1 (T2) |
| 109 | `tert-butanol` | tert-Butanol | oxygenates | n/a, to be sourced | n/a | isobutene-hydration, po-tba | potassium-tert-butoxide, isobutene-tba | 2 | tert-butanol-1 (T2), propylene-oxide-tba-1 (T2) |
| 110 | `phthalimide` | Phthalimide | nitrogen-organics | n/a, to be sourced | n/a | tube-reactor, countercurrent-column, urea | - | 2 | phthalimide-1 (T2) |
| 111 | `potassium-tert-butoxide` | Potassium tert-butoxide | oxygenates | n/a, to be sourced | n/a | - | - | 2 | potassium-tert-butoxide-1 (T2) |
| 112 | `lng-export-terminal` | LNG export terminal (storage, ship loading, boil-off gas) | fuels | n/a, to be sourced | n/a | - | - | 2 | lng-terminal-1 (T2) |
| 113 | `oxalyl-chloride` | Oxalyl chloride | chlorinated-organics | n/a, to be sourced | n/a | - | - | 2 | oxalyl-chloride-1 (T2) |
| 114 | `methanesulfonyl-chloride` | Methanesulfonyl chloride | chlorinated-organics | n/a, to be sourced | n/a | - | - | 2 | methanesulfonyl-chloride-1 (T2) |
| 115 | `tert-butyldimethylsilyl-chloride` | tert-Butyldimethylsilyl chloride (TBSCl) | inorganic-chemicals | n/a, to be sourced | n/a | - | - | 2 | tert-butyldimethylsilyl-chloride-1 (T2) |
| 116 | `vinyl-acetate` | Vinyl acetate monomer (gas-phase acetoxylation of ethylene) | oxygenates | n/a, to be sourced | n/a | - | - | 2 | vinyl-acetate-1 (T2) |
| 117 | `maleic-anhydride` | Maleic anhydride | oxygenates | n/a, to be sourced | n/a | - | - | 2 | maleic-anhydride-1 (T2) |
| 118 | `phthalic-anhydride` | Phthalic anhydride | oxygenates | n/a, to be sourced | n/a | o-xylene-fixed-bed, naphthalene-fluid-bed | phthalimide | 2 | phthalic-anhydride-1 (T2) |
| 119 | `methyl-methacrylate` | Methyl methacrylate | oxygenates | n/a, to be sourced | n/a | - | - | 2 | methyl-methacrylate-1 (T2) |
| 120 | `acrylic-acid` | Acrylic acid (two-stage propylene oxidation) | oxygenates | n/a, to be sourced | n/a | - | - | 2 | acrylic-acid-1 (T2) |
| 121 | `acetylsalicylic-acid` | Acetylsalicylic acid (aspirin) | oxygenates | n/a, to be sourced | n/a | - | - | 2 | acetylsalicylic-acid-1 (T2) |
| 122 | `paracetamol` | Paracetamol (acetaminophen) | nitrogen-organics | n/a, to be sourced | n/a | - | - | 2 | paracetamol-1 (T2) |
| 123 | `4-aminophenol` | 4-Aminophenol (p-aminophenol, the paracetamol intermediate) | nitrogen-organics | n/a, to be sourced | n/a | - | - | 2 | 4-aminophenol-1 (T2) |
| 124 | `salicylic-acid` | Salicylic acid | oxygenates | n/a, to be sourced | n/a | - | - | 2 | salicylic-acid-1 (T2) |
| 125 | `sodium-chlorate` | Sodium chlorate | inorganic-chemicals | 1-10 (spasojevic-2018) | n/a | - | kraft-pulp | 2 | sodium-chlorate-1 (T2) |
| 126 | `biodiesel` | Biodiesel (fatty acid methyl esters) | bio-based-chemicals | n/a, to be sourced | n/a | - | - | 2 | biodiesel-1 (T2) |
| 127 | `methyl-tert-butyl-ether` | Methyl tert-butyl ether (MTBE) | oxygenates | n/a, to be sourced | n/a | c4-raffinate, tert-butanol-isobutene | isobutene | 2 | mtbe-1 (T2), mtbe-tba-1 (T2) |
| 128 | `direct-air-capture` | Carbon dioxide by direct air capture (liquid solvent) | carbon-capture | n/a, to be sourced | high | - | e-fuels | 2 | direct-air-capture-1 (T2) |
| 129 | `hydrogen-from-ammonia` | Hydrogen from ammonia (ammonia cracking) | hydrogen | n/a, to be sourced | n/a | - | - | 2 | ammonia-cracking-1 (T2) |
| 130 | `potassium-chloride` | Potassium chloride (muriate of potash) | fertilizers | n/a, to be sourced | n/a | - | npk-fertilizers, potassium-tert-butoxide | 2 | potassium-chloride-1 (T2) |
| 131 | `bhet` | Bis(2-hydroxyethyl) terephthalate (BHET) from PET waste | chemical-recycling | n/a, to be sourced | n/a | - | pet | 2 | bhet-pet-glycolysis-1 (T2) |
| 132 | `hydrogen-fluoride` | Hydrogen fluoride (anhydrous) | inorganic-chemicals | n/a, to be sourced | n/a | - | - | 2 | hydrogen-fluoride-1 (T2) |
| 133 | `bisphenol-a` | Bisphenol A | oxygenates | n/a, to be sourced | n/a | resin-adduct, hcl-catalysed | polycarbonate | 2 | bisphenol-a-1 (T2) |
| 134 | `e-methane` | e-Methane (synthetic natural gas) from hydrogen and CO2 | synthetic-fuels | n/a, to be sourced | high | catalytic-two-stage, biological | - | 2 | e-methane-1 (T2) |
| 135 | `2-ethylhexanol` | 2-Ethylhexanol (oxo route via n-butanal) | oxygenates | n/a, to be sourced | n/a | - | - | 2 | 2-ethylhexanol-1 (T2) |
| 136 | `lactic-acid` | Lactic acid (the PLA monomer) | bio-based-chemicals | n/a, to be sourced | n/a | - | - | 2 | lactic-acid-1 (T2) |
| 137 | `ibuprofen` | Ibuprofen | oxygenates | n/a, to be sourced | n/a | - | - | 2 | ibuprofen-1 (T2) |
| 138 | `polyamide-66` | Polyamide 66 (nylon 6,6) | polymers | n/a, to be sourced | n/a | - | - | 2 | polyamide-66-1 (T2) |
| 139 | `methylchlorosilanes` | Methylchlorosilanes (direct process; dimethyldichlorosilane) | chlorinated-organics | 1-10 (wikipedia-direct-process) | n/a | - | tert-butyldimethylsilyl-chloride | 2 | methylchlorosilanes-1 (T2) |
| 140 | `hexamethylenediamine` | Hexamethylenediamine (adiponitrile hydrogenation) | nitrogen-organics | n/a, to be sourced | n/a | - | polyamide-66 | 2 | hexamethylenediamine-1 (T2) |
| 141 | `cyclohexanone` | Cyclohexanone (phenol hydrogenation) | oxygenates | n/a, to be sourced | n/a | - | caprolactam, adipic-acid | 2 | cyclohexanone-1 (T2) |
| 142 | `nitrobenzene` | Nitrobenzene (mixed-acid nitration of benzene) | nitrogen-organics | n/a, to be sourced | n/a | - | aniline, 4-aminophenol | 2 | nitrobenzene-1 (T2) |
| 143 | `1-4-butanediol` | 1,4-Butanediol (Reppe route via butynediol) | oxygenates | 1-10 (wikipedia-1-4-butanediol) | n/a | - | tetrahydrofuran | 2 | 1-4-butanediol-1 (T2) |
| 144 | `monoclonal-antibody` | Monoclonal antibody (therapeutic IgG by CHO fed-batch culture) | biopharmaceuticals | n/a, to be sourced | n/a | - | - | 2 | monoclonal-antibody-1 (T2) |
| 145 | `ethanolamines` | Ethanolamines (MEA, DEA, TEA from ethylene oxide and ammonia) | nitrogen-organics | n/a, to be sourced | n/a | - | - | 2 | ethanolamines-1 (T2) |
| 146 | `benzyl-chloride` | Benzyl chloride (side-chain chlorination of toluene) | chlorinated-organics | n/a, to be sourced | n/a | - | benzyl-alcohol | 2 | benzyl-chloride-1 (T2) |
| 147 | `adiponitrile` | Adiponitrile (electrohydrodimerisation of acrylonitrile) | nitrogen-organics | n/a, to be sourced | n/a | - | hexamethylenediamine | 2 | adiponitrile-1 (T2) |
| 148 | `polyamide-6` | Polyamide 6 (nylon 6) | polymers | n/a, to be sourced | n/a | continuous-vk, batch-autoclave | - | 2 | polyamide-6-1 (T2) |
| 149 | `silicon-metal` | Silicon metal (metallurgical grade, submerged-arc furnace) | inorganic-chemicals | 1-10 (usgs-mcs-2025-silicon) | medium | - | methylchlorosilanes | 2 | silicon-metal-1 (T2) |
| 150 | `polycarbonate` | Bisphenol A polycarbonate | polymers | 1-10 (wikipedia-polycarbonate) | n/a | interfacial, melt-transesterification | - | 2 | polycarbonate-1 (T2) |
| 151 | `propylene-glycol` | Propylene glycol (MPG) | oxygenates | 1-10 (wikipedia-propylene-glycol) | n/a | hydration, hydrogenolysis | - | 2 | propylene-glycol-1 (T2), propylene-glycol-glycerol-1 (T2) |
| 152 | `thiamine` | Thiamine chloride hydrochloride (vitamin B1) | nitrogen-organics | n/a, to be sourced | n/a | - | - | 2 | thiamine-1 (T2) |
| 153 | `aluminium-sulfate` | Aluminium sulfate (solid and liquid alum, from aluminium hydroxide) | inorganic-chemicals | n/a, to be sourced | low | hydroxide, bauxite-clay | - | 2 | aluminium-sulfate-1 (T2) |
| 154 | `isophorone` | Isophorone (self-condensation of acetone) | oxygenates | n/a, to be sourced | n/a | liquid-phase-alkali, vapour-phase-solid-base | isophorone-diamine | 2 | isophorone-1 (T2) |
| 155 | `1-6-hexanediol` | 1,6-Hexanediol (adipic acid esterification and dimethyl adipate hydrogenation) | oxygenates | n/a, to be sourced | n/a | - | - | 2 | 1-6-hexanediol-1 (T2) |
| 156 | `linear-alkylbenzene` | Linear alkylbenzene (detergent alkylate, from n-paraffins and benzene) | aromatics | 1-10 (shokri-2022-lab) | n/a | dehydrogenation-solid-acid, dehydrogenation-hf, chlorination-alcl3 | - | 2 | linear-alkylbenzene-1 (T2) |
| 157 | `glycine` | Glycine (ammonolysis of monochloroacetic acid; Strecker and hydantoin routes) | nitrogen-organics | <1 (wikipedia-glycine) | n/a | mca-hmt, strecker, hydantoin | - | 2 | glycine-1 (T2) |
| 158 | `pentaerythritol` | Pentaerythritol (from acetaldehyde and formaldehyde, sodium formate co-product) | oxygenates | n/a, to be sourced | n/a | sodium-hydroxide, calcium-hydroxide | - | 2 | pentaerythritol-1 (T2) |
| 159 | `trimethylolpropane` | Trimethylolpropane (TMP) | oxygenates | <1 (wikipedia-trimethylolpropane) | n/a | cannizzaro, hydrogenation | - | 2 | trimethylolpropane-1 (T2) |
| 160 | `neopentyl-glycol` | Neopentyl glycol (aldol addition of isobutyraldehyde and formaldehyde, hydrogenation) | oxygenates | <1 (molecules-2021-npg) | n/a | hydrogenation, cannizzaro | - | 2 | neopentyl-glycol-1 (T2) |
| 161 | `allyl-chloride` | Allyl chloride (high-temperature chlorination of propylene) | chlorinated-organics | n/a, to be sourced | n/a | - | - | 2 | allyl-chloride-1 (T2) |
| 162 | `ethylamines` | Ethylamines (mono-, di- and triethylamine) | nitrogen-organics | n/a, to be sourced | n/a | - | polycarbonate | 2 | ethylamines-1 (T2) |
| 163 | `ethyleneamines` | Ethyleneamines (EDA, piperazine, DETA, AEEA, TETA by reductive amination of monoethanolamine) | nitrogen-organics | n/a, to be sourced | n/a | - | - | 2 | ethyleneamines-1 (T2) |
| 164 | `tromethamine` | Tromethamine (Tris base) by Henry condensation and Raney-nickel hydrogenation in methanol | nitrogen-organics | n/a, to be sourced | n/a | - | - | 2 | tris-1 (T2) |
| 165 | `tromethamine-hydrochloride` | Tromethamine hydrochloride (Tris hydrochloride) from tris base and hydrochloric acid | nitrogen-organics | n/a, to be sourced | n/a | - | - | 2 | tris-hydrochloride-1 (T2) |
| 166 | `vitamin-b12` | Vitamin B12 (cyanocobalamin by aerobic fermentation) | bio-based-chemicals | n/a, to be sourced | n/a | - | - | 2 | cyanocobalamin-1 (T2) |
| 167 | `methionine` | DL-Methionine (feed-grade, hydantoin route; MHA a variant) | nitrogen-organics | n/a, to be sourced | n/a | hydantoin, mha | - | 2 | dl-methionine-1 (T2) |
| 168 | `methanethiol` | Methyl mercaptan (methanethiol) from methanol and hydrogen sulfide | sulfur-organics | n/a, to be sourced | n/a | - | methionine | 2 | methanethiol-1 (T2) |
| 169 | `acrolein` | Acrolein (propylene partial oxidation) | oxygenates | n/a, to be sourced | n/a | - | methionine | 2 | acrolein-1 (T2) |
| 170 | `p-xylene` | p-Xylene and o-xylene from mixed xylenes (xylene loop) | aromatics | n/a, to be sourced | n/a | adsorption, crystallisation | terephthalic-acid, phthalic-anhydride | 2 | p-xylene-1 (T2) |
| 171 | `n-butyraldehyde` | n-Butyraldehyde (propylene hydroformylation, isobutyraldehyde co-product) | oxygenates | n/a, to be sourced | n/a | aqueous-rh, lp-oxo | trimethylolpropane, 2-ethylhexanol | 2 | n-butyraldehyde-1 (T2) |
| 172 | `hydrogen-cyanide` | Hydrogen cyanide (Andrussow process) | inorganic-chemicals | n/a, to be sourced | n/a | andrussow, bma, by-product | methionine, methyl-methacrylate, sodium-cyanide | 2 | hydrogen-cyanide-1 (T2) |
| 173 | `low-temperature-refrigeration` | Low-temperature refrigeration (ice water and brine, ammonia) | utilities | n/a, to be sourced | low; refrigerant (ammonia) leaks | ice-water-1c, brine-minus-15c, brine-minus-30c | - | 2 | utility-ice-water (T2), utility-brine-minus-15 (T2), utility-brine-minus-30 (T2) |
| 174 | `epichlorohydrin` | Epichlorohydrin (allyl chloride route) | chlorinated-organics | n/a, to be sourced | n/a | allyl-chloride, glycerol | - | 2 | epichlorohydrin-1 (T2) |
| 175 | `isopropanol` | Isopropanol (2-propanol) | oxygenates | n/a, to be sourced | n/a | direct-hydration, indirect-hydration, acetone-hydrogenation | - | 2 | isopropanol-1 (T2) |
| 176 | `n-butanol` | n-Butanol (propylene hydroformylation, isobutanol co-product) | oxygenates | n/a, to be sourced | n/a | - | - | 2 | oxo-butanols-1 (T2) |
| 177 | `isobutanol` | Isobutanol (co-product of n-butanol by propylene hydroformylation) | oxygenates | n/a, to be sourced | n/a | - | - | 2 | oxo-butanols-1 (T2) |
| 178 | `linear-alpha-olefins` | Linear alpha-olefins (1-hexene, 1-octene, 1-decene) by ethylene oligomerisation | olefins | n/a, to be sourced | n/a | shop, cr-on-purpose, ziegler | polyethylene | 2 | linear-alpha-olefins-1 (T2) |
| 179 | `n-butyl-acrylate` | n-Butyl acrylate (esterification of acrylic acid with n-butanol) | oxygenates | n/a, to be sourced | n/a | - | - | 2 | acrylate-esters-1 (T2) |
| 180 | `methyl-acrylate` | Methyl acrylate (esterification of acrylic acid with methanol) | oxygenates | n/a, to be sourced | n/a | - | - | 2 | acrylate-esters-1 (T2) |
| 181 | `ethyl-acrylate` | Ethyl acrylate (esterification of acrylic acid with ethanol) | oxygenates | n/a, to be sourced | n/a | - | - | 2 | acrylate-esters-1 (T2) |
| 182 | `2-ethylhexyl-acrylate` | 2-Ethylhexyl acrylate (esterification of acrylic acid with 2-ethylhexanol) | oxygenates | n/a, to be sourced | n/a | - | - | 2 | acrylate-esters-1 (T2) |
| 183 | `polymethyl-methacrylate` | Poly(methyl methacrylate) moulding compound | polymers | n/a, to be sourced | low | - | - | 2 | pmma-1 (T2) |
| 184 | `polybutadiene` | High-cis polybutadiene rubber (BR) | polymers | n/a, to be sourced | n/a | neodymium-solution, lithium-solution | - | 2 | polybutadiene-1 (T2) |
| 185 | `ethylene-dichloride` | 1,2-Dichloroethane (ethylene dichloride, EDC), merchant plant | chlorinated-organics | n/a, to be sourced | low; chlorinated emissions | - | vcm | 2 | ethylene-dichloride-1 (T2) |
| 186 | `lubricant-base-oils` | Lubricant base oils (API Group II) | refining | n/a, to be sourced | medium | - | - | 2 | lube-base-oils-1 (T2) |
| 187 | `penicillin-g` | Penicillin G (benzylpenicillin potassium by submerged fed-batch fermentation) | bio-based-chemicals | n/a, to be sourced | n/a | - | - | 2 | penicillin-g-1 (T2) |
| 188 | `triethylaluminium` | Triethylaluminium (two-step hydroalumination) | inorganic-chemicals | n/a, to be sourced | n/a | - | - | 2 | triethylaluminium-1 (T2) |
| 189 | `l-lysine` | L-Lysine (fermentation, feed-grade granulate) | bio-based-chemicals | n/a, to be sourced | n/a | - | - | 2 | l-lysine-1 (T2) |
| 190 | `activated-alumina` | Activated alumina balls (flash dehydration of Bayer hydroxide) | aluminium | n/a, to be sourced | n/a | - | - | 2 | activated-alumina-1 (T2) |
| 191 | `ethyl-acetate` | Ethyl acetate by Fischer esterification (reactive distillation) | oxygenates | n/a, to be sourced | medium; VOC emissions | - | - | 2 | ethyl-acetate-1 (T2) |
| 192 | `cyclohexane` | Cyclohexane by catalytic hydrogenation of benzene | aromatics | n/a, to be sourced | low; benzene handling | - | - | 2 | cyclohexane-1 (T2) |
| 193 | `diammonium-phosphate` | Diammonium phosphate (DAP) fertiliser from wet-process phosphoric acid and ammonia | fertilizers | n/a, to be sourced | medium; ammonia, fluoride and dust to air | - | - | 2 | diammonium-phosphate-1 (T2) |
| 194 | `ferric-chloride` | Iron(III) chloride, 40 wt% solution (steel scrap, hydrochloric acid and chlorine) | inorganic-chemicals | n/a, to be sourced | low | - | wastewater-treatment, vcm | 2 | ferric-chloride-1 (T2) |
| 195 | `fumaric-acid` | Fumaric acid (hydrolysis of maleic anhydride and catalytic isomerisation) | oxygenates | <1 (roa-engel-2008-fumaric) | n/a | - | - | 2 | fumaric-acid-1 (T2) |
| 196 | `oleum` | Oleum and liquid sulfur trioxide | sulfuric-acid | n/a, to be sourced | low; SO3 and acid mist | oleum-tower | caprolactam, hydrogen-fluoride | 2 | oleum-1 (T2) |
| 197 | `n-methyl-2-pyrrolidone` | N-Methyl-2-pyrrolidone (NMP) from gamma-butyrolactone and monomethylamine | nitrogen-organics | n/a, to be sourced | n/a; reproductive toxicity (REACH Annex XVII entry 71) | - | acetylene, butadiene | 2 | n-methyl-2-pyrrolidone-1 (T2) |
| 198 | `hydrated-lime` | Hydrated lime (dry calcium hydroxide) | cement-lime | n/a, to be sourced | low | - | - | 2 | hydrated-lime-1 (T2) |
| 199 | `oxalic-acid` | Oxalic acid dihydrate (nitric acid / oxygen oxidation of ethylene glycol) | oxygenates | n/a, to be sourced | medium; N2O, NOx | - | oxalyl-chloride, tromethamine | 2 | oxalic-acid-1 (T2) |
| 200 | `propylene-glycol-methyl-ether` | Propylene glycol methyl ether (PGME) from methanol and propylene oxide | oxygenates | n/a, to be sourced | n/a; VOC emissions | - | - | 2 | propylene-glycol-methyl-ether-1 (T2) |
| 201 | `isobutane` | Isobutane by n-butane isomerisation | refining | n/a, to be sourced | n/a | - | - | 2 | butane-isomerisation-1 (T2) |
| 202 | `carbon-black` | Carbon black by the oil-furnace process (with tail-gas boiler) | inorganic-chemicals | n/a, to be sourced | medium; SO2 emissions, particulate matter | - | - | 2 | carbon-black-1 (T2) |
| 203 | `chlorinated-residue-incineration` | Incineration of chlorinated EDC/VCM residues with HCl recovery | waste-treatment | n/a, to be sourced | low; PCDD/F, chlorine recovery | - | - | 2 | chlorinated-residue-incineration-1 (T2) |
| 204 | `dimethyl-ether` | Dimethyl ether by dehydration of methanol | oxygenates | n/a, to be sourced | n/a | - | - | 2 | dimethyl-ether-1 (T2) |
| 205 | `acetone` | Acetone by dehydrogenation of isopropanol (hydrogen co-product) | oxygenates | n/a, to be sourced | low; VOC emissions | - | - | 2 | acetone-ipa-1 (T2) |
| 206 | `isobutene-tba` | Isobutene, high purity (tert-butanol dehydration) | olefins | n/a, to be sourced | n/a | - | methyl-tert-butyl-ether | 2 | isobutene-tba-1 (T2) |
| 207 | `hydrotreated-pyrolysis-gasoline` | Hydrotreated pyrolysis gasoline (C6-C8 heart cut for aromatics extraction) | aromatics | n/a, to be sourced | low | - | btx | 2 | pygas-hydrotreating-1 (T2) |
| 208 | `isobutylbenzene` | Isobutylbenzene (feed of ibuprofen) | aromatics | n/a, to be sourced | n/a | - | ibuprofen | 2 | isobutylbenzene-1 (T2) |
| 209 | `bromomethane` | Bromomethane (methyl bromide) | chlorinated-organics | <1 (unep-mop38-article7) | n/a | - | - | 2 | bromomethane-1 (T2) |
| 210 | `sodium-methoxide` | Sodium methoxide (30 wt% solution in methanol) | inorganic-chemicals | n/a, to be sourced | low | - | biodiesel, dimethylformamide, formic-acid, thiamine | 2 | sodium-methoxide-1 (T2) |
| 211 | `lubricants` | Finished lubricants (mineral hydraulic oil ISO VG 46) | refining | n/a, to be sourced | n/a | - | - | 2 | lubricants-1 (T2) |
| 212 | `phosphorus-pentoxide` | Phosphorus pentoxide | inorganic-chemicals | n/a, to be sourced | n/a | - | - | 2 | phosphorus-pentoxide-1 (T2) |
| 213 | `chlorine-dioxide` | Chlorine dioxide (water solution for pulp bleaching) | inorganic-chemicals | n/a, to be sourced | n/a | - | kraft-pulp | 2 | chlorine-dioxide-1 (T2) |
| 214 | `chloroacetic-acid` | Monochloroacetic acid (chlorination of acetic acid) | chlorinated-organics | n/a, to be sourced | n/a | chlorination-hydrogenation, chlorination-crystallisation, trichloroethylene-hydrolysis | glycine | 2 | chloroacetic-acid-1 (T2) |
| 215 | `dmapa` | 3-Dimethylaminopropylamine (DMAPA) | nitrogen-organics | n/a, to be sourced | low | - | - | 2 | dmapa-1 (T2) |
| 216 | `isophthalic-acid` | Purified isophthalic acid (comonomer of PET) | oxygenates | n/a, to be sourced | n/a | - | pet | 2 | isophthalic-acid-1 (T2) |
| 217 | `n-methyldiethanolamine` | N-Methyldiethanolamine (MDEA, from methylamine and ethylene oxide) | nitrogen-organics | n/a, to be sourced | n/a | - | natural-gas-processing | 2 | mdea-1 (T2) |
| 218 | `phosphorus-pentasulfide` | Phosphorus pentasulfide (P4S10) | inorganic-chemicals | n/a, to be sourced | low | - | - | 2 | phosphorus-pentasulfide-1 (T2) |
| 219 | `peracetic-acid` | Peracetic acid (15 % equilibrium solution) | oxygenates | n/a, to be sourced | low | - | - | 2 | peracetic-acid-1 (T2) |
| 220 | `phthalonitrile` | Phthalonitrile (o-xylene ammoxidation) | nitrogen-organics | n/a, to be sourced | low | - | - | 2 | phthalonitrile-1 (T2) |
| 221 | `paraformaldehyde` | Paraformaldehyde flakes | oxygenates | n/a, to be sourced | low | - | - | 2 | paraformaldehyde-1 (T2) |
| 222 | `toluene-disproportionation` | Toluene disproportionation to benzene and mixed xylenes | aromatics | n/a, to be sourced | low | - | p-xylene | 2 | toluene-disproportionation-1 (T2) |
| 223 | `1-butene` | 1-Butene for polyethylene | olefins | n/a, to be sourced | low | - | polyethylene | 2 | 1-butene-1 (T2) |
| 224 | `chlorine-from-hcl` | Chlorine from by-product hydrogen chloride (catalytic oxidation) | chlor-alkali | n/a, to be sourced | low; chlorine recycling | catalytic-oxidation, hydrochloric-acid-electrolysis | mdi-tdi | 2 | chlorine-from-hcl-1 (T2) |
| 225 | `benzoic-acid` | Benzoic acid | aromatics | n/a, to be sourced | n/a | - | benzoyl-chloride | 2 | benzoic-acid-1 (T2) |
| 226 | `isophorone-diamine` | Isophorone diamine (isophorone, hydrogen cyanide, ammonia and hydrogen) | nitrogen-organics | n/a, to be sourced | n/a | - | - | 2 | isophorone-diamine-1 (T2) |
| 227 | `purified-phosphoric-acid` | Purified phosphoric acid (technical) | phosphoric-acid | n/a, to be sourced | low | - | - | 2 | phosphoric-acid-purified-1 (T2) |
| 228 | `anaerobic-wastewater-pretreatment` | High-rate anaerobic pretreatment of industrial wastewater | wastewater-treatment | n/a, to be sourced | medium | - | - | 2 | anaerobic-wastewater-pretreatment-1 (T2) |
| - | `1-naphthol` | 1-Naphthol | oxygenates | n/a, to be sourced | n/a; oxidation residue, spent platinum catalyst | tetralin-oxidation, tetralin-hydroperoxide, naphthylamine-hydrolysis, sulfonation-caustic-fusion | - | 2 | - |
| - | `2-ethylhexanoic-acid` | 2-Ethylhexanoic acid (oxidation of 2-ethylhexanal) | oxygenates | n/a, to be sourced | n/a | aldehyde-oxidation, alkali-fusion | - | 2 | - |
| - | `2-naphthol` | 2-Naphthol (with BON acid as a later step) | oxygenates | <1 (oecd-sids-2-naphthol) | n/a; sulfite and sulfate liquor, wastewater | sulfonation-caustic-fusion, isopropylnaphthalene-hydroperoxide, bon-acid | - | 2 | - |
| - | `2-phenylphenol` | 2-Phenylphenol (ortho-phenylphenol) | oxygenates | n/a, to be sourced | low | - | - | 2 | ortho-phenylphenol-1 (T2) |
| - | `4-hydroxybenzoic-acid` | 4-Hydroxybenzoic acid and its esters (parabens) | oxygenates | <1 (oecd-sids-4-hydroxybenzoic-acid) | n/a; potassium chloride brine, phenolic wastewater | kolbe-schmitt-potassium, salicylate-isomerisation, cresol-oxidation, esterification | - | 2 | - |
| - | `acetic-acid-recovery` | Dilute acetic acid recovery (reusable operation) | oxygenates | n/a, to be sourced | n/a | extraction-azeotropic, azeotropic-distillation | - | 2 | - |
| - | `acetylacetone` | Acetylacetone (2,4-pentanedione) | oxygenates | n/a, to be sourced | n/a | isopropenyl-acetate, claisen, acetoacetate, metal-acetylacetonates | - | 2 | acetylacetone-1 (T2) |
| - | `activated-carbon` | Granular activated carbon | inorganic-chemicals | n/a, to be sourced | low | - | phosgene, thionyl-chloride | 2 | activated-carbon-1 (T2) |
| - | `aibn` | Azobisisobutyronitrile (AIBN) | nitrogen-organics | n/a, to be sourced | n/a | chlorine, peroxide | - | 2 | - |
| - | `alkali-cyanates` | Sodium cyanate and potassium cyanate | inorganic-chemicals | n/a, to be sourced | n/a; ammonia off-gas, cyanide traces | sodium-solid, sodium-melt, potassium-melt | - | 2 | - |
| - | `anthraquinone` | Anthraquinone | oxygenates | n/a, to be sourced | n/a | phthalic-anhydride-benzene, anthracene-oxidation, naphthalene-naphthoquinone | - | 2 | anthraquinone-1 (T2) |
| - | `azelaic-acid` | Azelaic acid (with pelargonic acid as co-product, from oleic acid) | bio-based-chemicals | n/a, to be sourced | n/a; ozone-generation electricity, extraction water | ozonolysis-oxygen-cleavage, hydrogen-peroxide-tungsten, nitric-acid-vanadium, permanganate, ruthenium-catalysed, fermentation | - | 2 | - |
| - | `azodicarbonamide` | Azodicarbonamide (chemical blowing agent) | nitrogen-organics | n/a, to be sourced | n/a | chlorine-oxidation, peroxide-oxidation, chlorate-oxidation | - | 2 | - |
| - | `biphenyl` | Biphenyl by thermal benzene coupling | aromatics | n/a, to be sourced | n/a | - | - | 2 | biphenyl-1 (T2) |
| - | `butanone` | Butanone (methyl ethyl ketone) from n-butenes via 2-butanol | oxygenates | n/a, to be sourced | low; VOC emissions | - | hydrazine | 2 | butanone-1 (T2) |
| - | `carbon-disulfide` | Carbon disulfide | sulfur-organics | n/a, to be sourced | low | - | thiamine | 2 | carbon-disulfide-1 (T2) |
| - | `cement` | Cement (common hydraulic cements) | cement-lime | 1000-10000 (usgs-mcs-2024) | n/a | cem-i-ball-mill | - | 0 | - |
| - | `chloronitrobenzenes` | Chloronitrobenzenes (nitration of chlorobenzene) | chlorinated-organics | n/a, to be sourced | low | - | - | 2 | chloronitrobenzenes-1 (T2) |
| - | `cyclohexanedimethanol` | 1,4-Cyclohexanedimethanol | oxygenates | n/a, to be sourced | low | - | - | 2 | cyclohexanedimethanol-1 (T2) |
| - | `cyclopentanone` | Cyclopentanone | oxygenates | n/a, to be sourced | low | - | - | 2 | cyclopentanone-1 (T2) |
| - | `delayed-coking` | Delayed coking of vacuum residue (green petroleum coke, coker distillates) | refining | n/a, to be sourced | medium | - | - | 2 | delayed-coking-1 (T2) |
| - | `diketene` | Diketene and acetoacetates | oxygenates | n/a, to be sourced | n/a | - | - | 0 | - |
| - | `dioxane` | 1,4-Dioxane | oxygenates | n/a, to be sourced | n/a; wastewater | deg-cyclodehydration, eo-dimerisation, halogenated | - | 2 | - |
| - | `divinylbenzene` | Technical divinylbenzene | aromatics | n/a, to be sourced | n/a | - | - | 2 | divinylbenzene-1 (T2) |
| - | `dodecanedioic-acid` | 1,12-Dodecanedioic acid (DDDA) | oxygenates | <1 (epa-gcc-2016-ddda) | high; N2O, NOx | nitric-acid-oxidation, cyclododecene-ozonolysis, biooxidation | - | 2 | - |
| - | `epoxidized-soybean-oil` | Epoxidized soybean oil (ESBO, PVC plasticizer and stabilizer) | bio-based-chemicals | n/a, to be sourced | n/a | - | - | 2 | epoxidized-soybean-oil-1 (T2) |
| - | `ethylene-dibromide` | Ethylene dibromide (1,2-dibromoethane) | chlorinated-organics | n/a, to be sourced | n/a | - | - | 2 | - |
| - | `expandable-polystyrene` | Expandable polystyrene beads | polymers | n/a, to be sourced | low | - | - | 2 | expandable-polystyrene-1 (T2) |
| - | `fatty-alcohol-ethoxylates` | Fatty alcohol ethoxylates (nonionic surfactants) | oxygenates | n/a, to be sourced | n/a | base-catalysed-semi-batch, narrow-range, lewis-acid, continuous | - | 2 | - |
| - | `formate-salts` | Formate salts (potassium formate solution reference, calcium and sodium formate) | oxygenates | n/a, to be sourced | n/a | caustic-carbonylation, formic-acid-neutralisation, methyl-formate-lime, polyol-by-product | - | 2 | - |
| - | `glutaraldehyde` | Glutaraldehyde (50 wt% in water) | oxygenates | n/a, to be sourced | n/a | - | - | 2 | - |
| - | `glyphosate` | Technical glyphosate acid (N-(phosphonomethyl)glycine) | nitrogen-organics | <1 (iarc-112-glyphosate) | n/a; salt-laden effluent, phosphorus use | ida-pmida-oxidation, glycine-dimethyl-phosphite | - | 0 | - |
| - | `gum-rosin` | Gum rosin from pine oleoresin | bio-based-chemicals | n/a, to be sourced | n/a | steam-distillation | - | 1 | - |
| - | `hexamethylene-diisocyanate` | Hexamethylene diisocyanate (HDI) | nitrogen-organics | n/a, to be sourced | low | - | - | 2 | hexamethylene-diisocyanate-1 (T2) |
| - | `high-impact-polystyrene` | High-impact polystyrene (HIPS) | polymers | n/a, to be sourced | n/a | - | - | 2 | high-impact-polystyrene-1 (T2) |
| - | `hydrogen-methanol-reforming` | Hydrogen by methanol steam reforming | hydrogen | n/a, to be sourced | low | - | - | 2 | hydrogen-methanol-reforming-1 (T2) |
| - | `iron-ore-pellets` | Fired iron-ore pellets | iron-steel | n/a, to be sourced | n/a | - | iron-steel | 2 | - |
| - | `linear-paraffins` | Linear paraffins from kerosene | refining | n/a, to be sourced | low | molecular-sieve | linear-alkylbenzene | 2 | linear-paraffins-1 (T2) |
| - | `malononitrile` | Malononitrile (propanedinitrile) | nitrogen-organics | n/a, to be sourced | n/a; toxic nitriles | acetonitrile-cyanogen-chloride | - | 2 | - |
| - | `mechanical-pulp` | Thermomechanical market pulp | bio-based-chemicals | n/a, to be sourced | n/a | - | - | 2 | mechanical-pulp-1 (T2) |
| - | `metallurgical-coke` | Metallurgical coke and coke oven gas (by-product coke ovens) | iron-steel | n/a, to be sourced | high | - | iron-steel, soda-ash | 2 | coke-oven-1 (T2) |
| - | `methanol-to-gasoline` | Methanol to gasoline | synthetic-fuels | n/a, to be sourced | n/a | fixed-bed, fluidised-bed | - | 0 | - |
| - | `morpholine` | Morpholine | nitrogen-organics | n/a, to be sourced | n/a | - | - | 2 | morpholine-1 (T2) |
| - | `n-n-dimethylaniline` | N,N-Dimethylaniline | nitrogen-organics | n/a, to be sourced | n/a | - | aniline, methanol | 1 | - |
| - | `neodymium-oxide` | Separated neodymium oxide | inorganic-chemicals | n/a, to be sourced | n/a | chloride-extraction | - | 0 | - |
| - | `niacin` | Niacin (nicotinic acid and nicotinamide) | nitrogen-organics | n/a, to be sourced | n/a | - | - | 2 | niacin-1 (T2) |
| - | `niobium` | Niobium (contained Nb across products) | inorganic-chemicals | <1 (usgs-mcs-2025-niobium) | n/a | ferroniobium, pentoxide, refined-metal | - | 0 | - |
| - | `nitric-acid-concentrated` | Concentrated nitric acid | nitric-acid | n/a, to be sourced | low | - | - | 2 | nitric-acid-concentrated-1 (T2) |
| - | `nox-n2o-abatement` | Tail-gas NOx and N2O abatement | waste-treatment | n/a, to be sourced | high; N2O, NOx | tertiary-fe-zeolite, scr-vanadia-titania, nscr, secondary-den2o | - | 2 | - |
| - | `pet-mechanical-recycling` | Mechanical recycling of PET bottles | waste-treatment | n/a, to be sourced | n/a | - | - | 2 | pet-mechanical-recycling-1 (T2) |
| - | `pet-preform` | PET preforms for bottles (packaging conversion) | polymers | n/a, to be sourced | n/a | - | pet | 2 | pet-preform-1 (T2) |
| - | `phenylenediamines` | Phenylenediamines | nitrogen-organics | n/a, to be sourced | n/a | - | - | 2 | m-phenylenediamine-1 (T2) |
| - | `phenylhydrazine` | Phenylhydrazine and arylhydrazines | nitrogen-organics | <1 (cicad-19-phenylhydrazine) | low; sodium chloride and sulfate brine, aquatic toxicity, carcinogen | sulfite-reduction-hydrochloride, sulfite-reduction-free-base, diazosulfonate-hydrogenation, continuous-flow | - | 2 | - |
| - | `pinacolone` | Pinacolone (3,3-dimethyl-2-butanone) | oxygenates | n/a, to be sourced | n/a; spent acid, chlorinated by-products | prins, ketonization | - | 2 | - |
| - | `polyacrylic-acid` | Sodium polyacrylate dispersant solution | polymers | n/a, to be sourced | low | - | - | 2 | polyacrylic-acid-1 (T2) |
| - | `polyamide-12` | Polyamide 12 moulding pellets | polymers | n/a, to be sourced | n/a | - | - | 2 | - |
| - | `polyester-polyol` | Polyester polyol (aliphatic adipate diol for polyurethanes) | polymers | n/a, to be sourced | n/a | - | - | 2 | polyester-polyols-1 (T2) |
| - | `polyurethane-recycling` | Recovered polyol from polyurethane scrap (chemical recycling) | chemical-recycling | n/a, to be sourced | n/a; aromatic amines, plastic waste | split-phase-glycolysis, single-phase-glycolysis, acidolysis, hydrolysis | - | 2 | - |
| - | `polyvinyl-alcohol` | Polyvinyl alcohol (98.5 mol% hydrolysed) | polymers | n/a, to be sourced | n/a | - | pvc | 2 | polyvinyl-alcohol-1 (T2) |
| - | `potassium-hydroxide` | Potassium hydroxide (caustic potash), with chlorine and hydrogen | chlor-alkali | n/a, to be sourced | n/a; electricity, mercury (legacy cells) | membrane, mercury, diaphragm | potassium-permanganate, methionine, direct-air-capture, isophorone | 2 | - |
| - | `printing-inks` | Printing inks (black mineral-oil news ink) | refining | n/a, to be sourced | n/a | - | - | 0 | - |
| - | `propanediol-1-3` | 1,3-Propanediol (PDO) | bio-based-chemicals | n/a, to be sourced | low | - | - | 2 | propane-1-3-diol-fermentation-1 (T2), propane-1-3-diol-1 (T2) |
| - | `pyrrole` | Pyrrole | nitrogen-organics | n/a, to be sourced | n/a | pyrrolidine-dehydrogenation, furan-ammonia | - | 1 | - |
| - | `quartz-sand` | Industrial silica sand | inorganic-chemicals | n/a, to be sourced | low | - | silicon-carbide | 2 | quartz-sand-1 (T2) |
| - | `quinoline` | Quinoline | nitrogen-organics | n/a, to be sourced | n/a | tar-base-recovery, skraup, acrolein | - | 0 | - |
| - | `redispersible-polymer-powder` | Redispersible polymer powder (vinyl acetate-ethylene) | polymers | n/a, to be sourced | n/a | vinyl-acetate-ethylene | - | 0 | - |
| - | `sebacic-acid` | Sebacic acid | bio-based-chemicals | n/a, to be sourced | n/a | castor-oil, kolbe | - | 2 | - |
| - | `sodium-bicarbonate` | Sodium bicarbonate (refined) | inorganic-chemicals | n/a, to be sourced | low | - | - | 2 | sodium-bicarbonate-1 (T2) |
| - | `sodium-percarbonate` | Sodium percarbonate (coated granules) | inorganic-chemicals | n/a, to be sourced | n/a; sodium salts to water | crystallisation-salting-out, crystallisation-salt-free, spray-granulation, dry-mixer | - | 2 | - |
| - | `sodium-sulfite` | Anhydrous sodium sulfite | inorganic-chemicals | n/a, to be sourced | low | - | chlor-alkali, paracetamol | 2 | sodium-sulfite-1 (T2) |
| - | `sodium-tripolyphosphate` | Sodium tripolyphosphate (STPP) | inorganic-chemicals | n/a, to be sourced | low | - | - | 2 | sodium-tripolyphosphate-1 (T2) |
| - | `sulfanilic-acid` | Sulfanilic acid | nitrogen-organics | n/a, to be sourced | low | - | - | 2 | sulfanilic-acid-1 (T2) |
| - | `synthesis-gas-residue` | Synthesis gas (CO-rich, from heavy residue) | syngas | n/a, to be sourced | n/a | - | - | 2 | syngas-residue-pox-1 (T2) |
| - | `tetrachloroethylene` | Tetrachloroethylene (perchloroethylene), with trichloroethylene | chlorinated-organics | n/a, to be sourced | n/a; chlorinated emissions | edc-oxychlorination, chlorinolysis, edc-chlorination, acetylene | - | 2 | - |
| - | `tetrafluoroethylene` | Tetrafluoroethylene (TFE), with hexafluoropropene | chlorinated-organics | n/a, to be sourced | high; HFC-23, PFC-318, HCFC-22 | hcfc22-steam-pyrolysis, hcfc22-undiluted-pyrolysis, hfc23-pyrolysis | - | 2 | - |
| - | `trimellitic-anhydride` | Trimellitic anhydride | oxygenates | n/a, to be sourced | n/a; respiratory sensitiser | pseudocumene-air-oxidation, pseudocumene-nitric-acid | - | 2 | - |
| - | `trimethylphenol` | 2,3,6-Trimethylphenol | oxygenates | n/a, to be sourced | n/a | cresol-methylation, xylenol-methylation, ketone-condensation | methanol | 2 | - |
| - | `trioxane` | 1,3,5-Trioxane | oxygenates | n/a, to be sourced | low | - | - | 2 | trioxane-1 (T2) |
| - | `uan-solution` | Urea-ammonium nitrate (UAN) solution | fertilizers | n/a, to be sourced | medium | integrated-partial-recycle, blending | - | 2 | - |
| - | `vinylidene-chloride` | Vinylidene chloride (1,1-dichloroethylene) | chlorinated-organics | n/a, to be sourced | n/a; chlorinated emissions | edc-chlorination-caustic, vcm-chlorination-caustic, gas-phase | - | 2 | - |
| - | `viscose-staple` | Regenerated cellulose fibres (viscose staple reference) | polymers | n/a, to be sourced | n/a; sulfur emissions, zinc in wastewater | viscose, modal, lyocell, cupro | - | 2 | - |
| - | `water-softening` | Softened make-up water | utilities | n/a, to be sourced | n/a | - | - | 2 | water-softening-1 (T2) |
| - | `xylidines` | Xylidines (ring-dimethylated anilines) | nitrogen-organics | n/a, to be sourced | n/a | nitration-hydrogenation, xylenol-amination | - | 0 | - |

Volume sources (ids as in `coverage.yaml` `sources:`): `usgs-mcs-2024` U.S. Geological Survey,
Mineral Commodity Summaries 2024; `iea-ammonia-2021` IEA, Ammonia Technology Roadmap (2021);
`iea-ghr-2023` IEA, Global Hydrogen Review 2023; `iea-petchem-2018` IEA, The Future of
Petrochemicals (2018). The full source list is in `coverage.yaml`.

## Supply-chain gaps

The ranked list asks which products matter most in the world. A second question is which
products the library itself is missing: chemicals that library processes take in but no library
process makes. Each such input links to the background or to a proxy, so its supply chain is
outside the Atlas, and the Atlas graph has a loose end there. Closing those gaps makes the
existing processes more complete before the library grows in breadth, and it is the first step
of the open background ([Background data](background.md), section 3.1).

**Finding them.** A gap is a registry chemical named in `chemistry.inputs` of at least one
`process.yaml` and in `chemistry.outputs` of none (grades are compared by their substance). On
`main` at 2026-12-11 there were 120. The list is derived from the library's own files only.

**Ranking them.** The triage of 2026-12-12 set priority labels on the issues of 38 of these gaps
(existing candidate issues relabelled, missing ones opened), by what the inputs' notes in
`process.yaml` say about their amount and role:

| priority | criterion | examples (2026-12-12) |
|---|---|---|
| **P1** | main feed of a library process in a large-volume value chain, of the order of 0.3 kg or more per kg of the consumer's product; or a gap that an existing process can close cheaply | p- and o-xylene (terephthalic acid, phthalic anhydride), acrolein and methyl mercaptan (methionine), n-butanal (made inside 2-ethylhexanol-1) |
| **P2** | a material share of a consumer, a main feed of a small-volume product (for example a pharmaceutical), a comonomer of a bulk polymer, or a reagent several processes share | chloroacetic acid, benzoic acid, isobutylbenzene, sodium methoxide, 1-butene, isophthalic acid |
| **P3** | a make-up, catalyst, solvent or auxiliary input of small mass (of the order of 1 % or less of the consumer's product), or a registry chemical no process uses yet; a Tier-0 estimate is usually enough | chlorobenzene (solvent make-up of mdi-1), zinc chloride, sulfolane, cyclohexane |

The criteria are a working rule, not a calculation: a small mass with a large impact per kg (a
platinum group metal, a fluorinated reagent) can justify a higher priority, and the issue says so
when it does. A gap is closed by the cheapest form that serves its consumers: a separate dataset
of a stream an existing process already makes, a Tier-0 estimate, or a new process.

**State on 2026-12-13.** The four P1 gaps are closed by new processes (methanethiol-1,
acrolein-1, n-butyraldehyde-1, p-xylene-1). After the mapping waves for #309, nearly every other
gap input links to a Tier-0 estimate or screening proxy in `lci/open/` ([Background
data](background.md)), so the consumers' inventories are complete at screening level. A
candidate issue that asks only for a Tier-0 estimate is closed by it; one that asks for a
production route or process stays open, since a Tier-0 estimate does not replace a design.

**Rules.** In the repository, a gap and its priority are justified by the library's own files
(the consumers and their amounts) and by open sources, never by a licensed database.

## Keeping it current

- Adding a process: add `covered_by: [{process: <id>, tier: <n>}]` to its entry. The build fails
  on an unknown process and warns when the process does not make the entry's product.
- Sourcing a volume: replace `band: "n/a"` with a band and a `source` id, and add the source to
  `sources:`.
- New entry: **do not give it a rank** (ADR 0073). An entry without one is not ranked yet; it
  goes in the unranked block at the end, in `id` order. Then run
  `python scripts/coverage_report.py` to regenerate the table above. There is no number to pick,
  so two branches adding a process no longer conflict over one.
- Ranking an entry, or re-ranking one: a deliberate change to this file, made on the criteria
  above and reviewed. Ranks are unique and ascend in file order; they need not be contiguous,
  and **no entry is ever renumbered** - a gap stays a gap.
- Ranks 1 to 61 are the list ranked on the criteria, and `summary_top` (50) counts those. Ranks
  62 and up were appended with their covering folders and say "Rank provisional" in their own
  notes: they are a queue, not a judgement. ADR 0073 stopped the list growing that way; it did
  not renumber them.
