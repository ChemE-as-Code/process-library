# Gas oil hydrodesulfurisation to ultra-low-sulfur diesel

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A concept-stage flowsheet with a material balance solved by cheme-as-code, an energy balance and
a preliminary LCI. 187.5 t/h (1.5 Mt/a) of straight-run gas oil with 0.49 wt-% S is desulfurised
over a fixed-bed CoMo/alumina catalyst to ULSD of about 10 mg/kg S. Decisions and sources are in
`DESIGN.md`.

## The unit

Feed and treat gas are heated in the feed/effluent exchanger E-101 and the fired heater F-101 to
340 degC and react at 6.5 MPa in R-101, two fixed beds in trickle flow with recycle-gas quench
between them. The effluent heats the stripper feed (E-103) and the reactor feed (E-101), takes
wash water and is cooled in the air cooler E-102 to the cold HP separator V-101. Its gas loses its
H2S in the amine absorber C-101 and returns through the recycle compressor K-101 with make-up
hydrogen from hydrogen-1 (K-102). The HP liquid flashes in V-102, is heated against the product
(E-106) and the effluent and steam-stripped in C-102 (off-gas, wild naphtha, sour water overhead),
dried under vacuum in V-104 and cooled to storage. The LP gases lose their H2S in C-103 and leave
as off-gas to the fuel gas header. `process/flowsheet.yaml` holds the streams; `cheme process
streams` prints them.

## Key numbers (per t of gas oil fed)

| | |
|---|---|
| ULSD | 985 kg, 9.9 mg/kg S, 13 mg/kg N, 52 mg/kg water |
| wild naphtha / off-gas | 10.2 kg / 2.66 kg (87.6 mol-% H2) |
| make-up hydrogen | 3.55 kg (2.82 kg react, 0.73 kg leave dissolved) |
| treat gas | 250 Nm3 H2 per m3 of oil, recycle gas 98.8 mol-% H2 |
| H2S to sulfur recovery | 4.9 kg |
| sour water | 52 kg |
| heater fuel | 174 MJ LHV (start of run) |
| electricity | 8.5 kWh |
| steam | 17 kg (stripping, drier ejectors) |
| cooling water | 30 kWh of heat |
| heater CO2 | 9.6 kg |

## How it is built

- **Feed on surrogates.** Core takes no pseudocomponents in a flowsheet, and its assay
  characterisation refuses this cut's heavy end, so the gas oil is eight defined lumps:
  paraffins, naphthenes, mono- and diaromatics, three sulfur lumps (alkylbenzothiophenes,
  dibenzothiophene and the refractory 4,6-dimethyldibenzothiophene, a third of the sulfur in
  dibenzothiophenes after Miki et al. 2002) and carbazole for the nitrogen. Their split is fitted
  to the assay's sulfur and to 12.8 wt-% H (DESIGN.md D-003, L-1).
- **Core solves the material balance**: the reactor is one conversion step with eight reactions
  (conversions set for about 10 mg/kg S and 60 % diaromatic saturation, D-004), the separators
  are component splits rounded from Peng-Robinson flashes (D-007), the recycle loop is torn and
  closed, and design specifications set the make-up hydrogen and the heater air (D-006, D-009).
- **The energy balance** is `scripts/balance.py` on the propagated streams (Peng-Robinson with
  thermo's ideal-gas data and formation enthalpies): temperatures, duties, powers and the heater
  fuel, start of run, without heat losses (D-008).
- **LCI**: `cheme assess lca --write` from the flowsheet; ULSD, wild naphtha and off-gas share the
  burdens by energy content; the H2S goes to sulfur recovery under the cut-off exclusion
  `acid-gas-to-sulfur-recovery` (D-010).

## What is weak

- **The feed is a model.** The lump split (other than sulfur) is fitted, not measured; the
  nitrogen (130 mg/kg) is assumed between two open values. Product properties beyond sulfur and
  hydrogen (density, cetane, cold flow) are not predicted.
- **The conversions are set, not predicted** (no kinetics); the end-of-run case is only a check.
- **Fuel, electricity and steam are below the REF BREF's ranges** (174 against 300 to 500 MJ/t,
  8.5 against 10 to 20 kWh/t, 17 against 60 to 150 kg/t). The dataset carries each gap as a
  cut-off in `lca/lca.yaml` (heater margin and losses, the amine regenerator, the HP lean amine
  pump and smaller pumps, other steam), and the benchmarks in `benchmarks/refining.yaml` say why.
- **Light ends and wild naphtha** are 0.2 wt-% (PRELIM) and about 1 wt-% (assumed).
- **Thermodynamics**: Peng-Robinson without interaction parameters on surrogates is a screening
  method; the separator splits and duties are concept values.

## Heater fuel across the refining entries

The refining entries count heater fuel in three ways, each stated in its `lca/mappings.yaml`:
`refinery-distillation-1` books refinery gas in kWh with IPCC's refinery gas factors in the
dataset and leaves the fuel a gap (no producer); `catalytic-reforming-1` and `fcc-1` map the fuel
in kWh to the shared natural-gas heat entry, whose combustion is in the background; this entry,
`hydrocracking-1` and `sulfur-recovery-1` burn it as methane in the dataset and take natural gas
by mass. A single family rule (one refinery fuel gas entry) is not decided yet.

## Linking

The product has the registry slug `diesel`. The gas oil links the straight-run gas oil of
`refinery-distillation-1` explicitly (the feed sulfur is the same assay's), the make-up hydrogen
`hydrogen-1` (99.9 mol-% PSA hydrogen). The H2S output (`hydrogen-sulfide`) goes to sulfur
recovery: under the cut-off model it leaves burden-free to the exclusion
`acid-gas-to-sulfur-recovery`, and `sulfur-recovery-1` carries the recovery (its DESIGN.md D-010,
#623). Steam is by mass on the shared background entry (as `cumene-1`), the fuel natural gas by
mass. No library entry consumes the diesel yet.

## Not counted yet

The amine circulation and its regenerator, the HP lean amine pump and smaller pumps, steam
tracing, heater losses and the end-of-run duty, start-up and sulfiding, fugitive emissions,
relief and flaring. The full list is in `lca/lca.yaml` (`cutoff`, `emission_exclusions`).
