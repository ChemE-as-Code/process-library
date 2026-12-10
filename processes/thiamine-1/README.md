# Thiamine chloride hydrochloride (vitamin B1) by the Grewe diamine route

A concept-stage continuous plant for 2000 t/a of thiamine chloride hydrochloride (CAS 67-03-8), part of the ChemE-as-Code process
library (issue [#1408](https://github.com/ChemE-as-Code/process-library/issues/1408)). Not reviewed; it feeds the cocarboxylase entry.

## Route

- **Pyrimidine part.** Acrylonitrile and liquid ammonia give 3-aminopropionitrile (US 5 434 291 A); methyl formate and sodium methoxide the
  sodium enolate (US 3 954 756 A, about 65 % without CO); water, 2-chloroaniline and HCl the crystalline enamine (US 4 716 243 A); two equivalents of acetamidine the
  formylaminomethylpyrimidine; 1.05 mol aqueous NaOH in butanol the Grewe diamine (EP 1 841 745 B1). 2-Chloroaniline, ammonia, solvents are recycled.
- **Side chain.** Acetylbutyrolactone is chlorinated with Cl2 and opened with aqueous acetic acid to 3-chloro-4-oxopentyl acetate (US 11 618 727 B2).
- **Thiazole and salt** (US 11 834 425 B2): diamine + CS2 + chloroketone, HCl cyclisation and hydrolysis to thiothiamine, H2O2 oxidation (3 mol, in water) to the
  hydrogen sulfate, ethanolic HCl to the chloride hydrochloride, recrystallisation, filtration and vacuum drying.

| | |
|---|---|
| capacity | 2000 t/a (250 kg/h in 8000 h), ASSUMED; continuous year averages |
| yield | 70.2 % from the Grewe diamine (patent example, split ASSUMED); 0.60 kg diamine per kg |
| per kg product | 0.579 kg acrylonitrile, 0.190 kg ammonia, 0.73 kg acetylbutyrolactone, 0.390 kg chlorine, 0.33 kg CS2, 0.80 kg H2O2 (50 wt%), 0.96 kg acetamidine hydrochloride, 3.4 kg methoxide solution, 2.4 kg caustic soda (50 wt%), 0.20 kg ethanol make-up |
| co-product and wastes | 3.16 kg methanol (recovered); 1.53 kg organic residues; 0.59 kg NaCl cake; 24.3 kg neutralised effluent; 0.23 kg CO2 |
| utilities (ASSUMED) | 12.8 kWh MP steam, 1.1 kWh hot water, 2.3 kWh electricity, 13.9 kWh cooling per kg (a probable lower bound) |
| process mass intensity | 30.8 kg/kg (water 19.8, solvents 3.1, reagents 7.9) by `cheme assess metrics` |

## How it is modelled

`scripts/thiamine_balance.py` solves the plant by conversions and recoveries (eight recycles) and writes `process/materials.yaml`, `reactions.yaml`
and `flowsheet.yaml`; cheme checks the mass, component and element balances (10 blocks, 44 steps, BFD and PFD generated). It is a mass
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
cheme run scripts/lca_chain.py      # screening chain in build/chain/ -> lca/screening/ (D-019)
python scripts/lca_range.py         # best estimate, floor and range -> lca/screening/chain-range.md
```

## Limits

Solvent, utilities and the split of the 70.2 % are ASSUMED; the formylation uses the no-CO route (65 %, DESIGN.md D-006), the H2O2 demand follows the element balance (3 mol, D-012), no thermal screening was possible (safety/hazards.md); ten purchased inputs and
all waste treatments are LCI gaps, so the library's result gives no impact total. A labelled screening chain (DESIGN.md D-019, `lca/screening/`) links the
library's upstream entries and stoichiometric proxies: **25.6 kg CO2-eq per kg** (range 17.5 to 42.4, floor 14.0 without the proxies), with its gaps listed; not a supplier PCF.
