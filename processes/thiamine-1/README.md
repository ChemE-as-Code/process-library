# Thiamine chloride hydrochloride (vitamin B1) by the Grewe diamine route

A concept-stage continuous plant for 2000 t/a of thiamine chloride hydrochloride (CAS 67-03-8), part of the ChemE-as-Code process
library (issue [#1408](https://github.com/ChemE-as-Code/process-library/issues/1408)). Not reviewed; it feeds the cocarboxylase entry.

## Route

- **Pyrimidine part.** Acrylonitrile and liquid ammonia give 3-aminopropionitrile (US 5 434 291 A); methyl formate and sodium methoxide the
  sodium enolate (US 3 954 756 A); water, 2-chloroaniline and HCl the crystalline enamine (US 4 716 243 A); two equivalents of acetamidine the
  formylaminomethylpyrimidine; aqueous NaOH in butanol the Grewe diamine (EP 1 841 745 B1). 2-Chloroaniline, ammonia, solvents are recycled.
- **Side chain.** Acetylbutyrolactone is chlorinated with Cl2 and opened with aqueous acetic acid to 3-chloro-4-oxopentyl acetate (US 11 618 727 B2).
- **Thiazole and salt** (US 11 834 425 B2): diamine + CS2 + chloroketone, HCl cyclisation and hydrolysis to thiothiamine, H2O2 oxidation to the
  hydrogen sulfate, ethanolic HCl to the chloride hydrochloride, filtration and vacuum drying.

| | |
|---|---|
| capacity | 2000 t/a (250 kg/h in 8000 h), ASSUMED; continuous year averages |
| yield | 70.2 % from the Grewe diamine (patent example, split ASSUMED); 0.60 kg diamine per kg |
| per kg product | 0.396 kg acrylonitrile, 0.129 kg ammonia, 0.72 kg acetylbutyrolactone, 0.387 kg chlorine, 0.33 kg CS2, 0.80 kg H2O2 (50 wt%), 0.94 kg acetamidine hydrochloride, 2.9 kg methoxide solution, 1.87 kg caustic soda (50 wt%), 0.73 kg ethanol |
| co-product and wastes | 2.77 kg methanol (recovered); 1.55 kg organic residues; 0.58 kg NaCl cake; 19.3 kg effluent; 0.23 kg CO2 |
| utilities (ASSUMED) | 13.2 kWh steam, 2.1 kWh electricity, 12.5 kWh cooling per kg |
| process mass intensity | 25.5 kg/kg (water 15.4, solvents 3.2, reagents 6.9) by `cheme assess metrics` |

## How it is modelled

`scripts/thiamine_balance.py` solves the plant by conversions and recoveries (eight recycles) and writes `process/materials.yaml`, `reactions.yaml`
and `flowsheet.yaml`; cheme checks the mass, component and element balances (10 blocks, 40 steps, BFD and PFD generated). It is a mass
balance, not a simulation: no thermodynamics, no heats of reaction, no thermal screening, no batch recipe. Every decision, source and assumption
is in [DESIGN.md](DESIGN.md).

## Run

```sh
cheme run scripts/thiamine_balance.py
cheme validate
cheme process streams
cheme process build
cheme assess metrics --component THCL
cheme assess lca --inventory --write
```

## Limits

Solvent, utilities and the split of the 70.2 % are ASSUMED; the H2O2 demand is uncertain by a factor 3 (DESIGN.md D-012); ten purchased inputs and
all waste treatments are LCI gaps, so no impact total is given.
