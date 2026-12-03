# Cement clinker in a dry kiln with preheater and precalciner

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

Grey Portland cement clinker, 3000 t/d, at the concept stage: the open reference kiln of CEMCAP
D3.2 (a five-stage cyclone preheater, an in-line calciner with tertiary air, a rotary kiln and a
grate cooler, coal-fired, with SNCR), with its raw mill dried by the kiln gas and a bag filter.
Decisions and sources are in [DESIGN.md](DESIGN.md).

## How it is built

- `process/flowsheet.yaml`: core solves the material balance. Four raw materials (limestone, clay
  and shale, sand, iron ore) are set by design specifications to the clinker rate and to the
  CEMCAP raw meal's oxide ratios. Calcination (95 % in the calciner), combustion of the coal, the
  NOx of the flame and its reduction by SNCR, and the clinker phases follow from the conversions of
  `process/reactions.yaml`. The phases form in three kiln steps in the order of the Bogue
  calculation, so the clinker is the Bogue composition of its oxides.
- `scripts/balance.py`: the energy balance of the kiln system, which core cannot do for solids. It
  gives the coal, the cooler's heat and the power, and is iterated with `cheme process propagate`.
- `lca/`: the gate-to-gate inventory written by `cheme assess lca` from the flowsheet.

## Key numbers per t of clinker

| | value | open reference |
|---|---|---|
| clinker | CaO 66.2 %, LSF 0.95, SR 2.56, AR 1.79; C3S 60, C2S 18, C3A 9, C4AF 9 %, free lime 0.7 % | CEMCAP: LSF 95, SR 2.5, AR 1.8 |
| raw materials (dry) | 1.51 t | 1.55 (CSI/ECRA), 1.57 (BREF), 1.6 (CEMCAP) |
| theoretical heat of clinker formation | 1,740 MJ | 1,700-1,800 (BREF) |
| coal | 114.9 kg, 3,119 MJ | 3,100-3,500 for five stages (CSI/ECRA); 3,026 (CEMCAP) |
| calcination CO2 | 530 kg | 536 (CSI/ECRA reference plant) |
| combustion CO2 | 293 kg (coal 290) | |
| direct CO2 | 823 kg | 842 (CSI/ECRA), 850 (CEMCAP) |
| electricity | 70 kWh | the CSI/ECRA reference plant's value |
| NOx after SNCR | 0.81 kg (400 mg/Nm3 at 10 % O2) | BAT-AEL < 200-450 mg/Nm3 |
| ammonia water (25 %) | 1.9 kg | |

## What is weak

- **The energy balance rests on the reference kiln's temperatures and Kolip's wall losses.** The
  clinker phases have no thermochemical data in core: their heat of formation is the zur Strassen
  equation's, their heat capacity Kopp's rule from the oxides. The cooler's recuperation air comes
  out at 782 C, below CEMCAP's 1,086-1,137 C (DESIGN.md D-008).
- **Hand-set values**: the free lime, the uncontrolled NOx, the CO from the organic carbon, the
  meal's moisture and the dust load are each set to a sourced target by hand (core cannot vary a
  conversion or a separator's share in a design specification).
- **Raw materials are model compositions** inside the BREF's ranges; the clay's combined water is
  not in the mass balance (its dehydration heat is). The minor constituents are carried as TiO2.
- **One fuel, coal**: no waste fuels, no biogenic share.
- **Interconnected operation all year**: no direct operation (mill stopped), no bypass, no dust
  leaving the kiln.
- SO2, HCl, HF, organics, dust and mercury at the stack are concentrations of the reference kiln
  and the BREF, not calculated.

## Linking

The product has the registry slug `cement-clinker`. In the Atlas LCI the limestone links to the
shared limestone entry, the ammonia water to `ammonium-hydroxide-1` and electricity to the grid;
clay, sand, iron ore and coal are reported gaps. No library plant consumes clinker yet. The
`dry-kiln-ccs` variant of the coverage entry would add a carbon capture process taking the
preheater gas: 823 kg CO2/t at about 31 vol% wet, the calcination CO2 (`emission:CO2`) and the
combustion CO2 (`emission:CO2F`) together.
