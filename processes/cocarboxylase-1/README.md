# Cocarboxylase tetrahydrate from thiamine chloride hydrochloride (2 t/a)

A concept-stage batch plant for 2 t/a of cocarboxylase tetrahydrate (thiamine diphosphate tetrahydrate,
CAS 68684-55-9), part of the ChemE-as-Code process library (issue
[#1405](https://github.com/ChemE-as-Code/process-library/issues/1405)). Not reviewed. Thiamine
chloride hydrochloride is a purchased input (made by the library's thiamine-1, issue #1408).

## Route

Polyphosphoric acid phosphorylation (US 2,991,284; US 5,047,223 Examples 1 to 3):

- **Melt (R-101).** The recycled TMP syrup is dried first; then P2O5 in 85 % phosphoric acid (ratios of US 5,047,223 Ex.1A, order and temperature of US 2,991,284 Ex.1); thiamine chloride hydrochloride dosed at 403 K, the HCl
  absorbed in caustic soda; a statistical mix of the mono-, di-, tri- and tetraphosphate esters.
- **Quench and hydrolysis (R-201).** Two parts of water, 1 h at 343 K: the tri- and tetraphosphates give
  diphosphate and monophosphate.
- **Phosphoric acid removal (X-301).** Extraction into trioctylamine in methyl isobutyl carbinol, back-extraction with NaOH.
- **Ion exchange (C-401, C-402).** Weak-base resin for the rest of the phosphoric acid; strong-acid
  resin: first cut, thiamine diphosphate cut, 10 % HCl strip of the monophosphate, which is evaporated and recycled; the evaporator condensate is the next strip acid.
- **Isolation.** Vacuum evaporation to about 29 wt% ThDP, antisolvent crystallisation with four volumes of methanol,
  Nutsche filtration, vacuum drying at 298 K (crystal water kept); methanol recovered.

| | |
|---|---|
| batch | 6.6 kg of dried product every 26 h (the 24 h vacuum drying is the bottleneck), 305 batches a year on a dedicated train |
| per kg product | 1.29 kg thiamine chloride hydrochloride, 4.34 kg phosphoric acid 85 %, 3.47 kg P2O5, 2.0 kg + 1.0 kg HCl 33 % (strip make-up, pH trim), 63 + 16 + 5.4 kg NaOH solutions, 757 kg deionised water, 1.2 kg methanol |
| wastes | 854 kg effluent (phosphate buffer, pH about 7) carrying 2.56 kg P and 1.2 kg Cl per kg product; the P needs precipitation (about 18 kg FeCl3 per kg product, counted as a consumable) |
| PMI | 898 kg/kg with water (862 of it water; 880 without the ferric chloride), 18.7 without; sEF 16.5 (`cheme assess metrics`) |
| energy | 122 kWh LP steam (76 % the HCl-eluate evaporation E-502, single effect; two effects or MVR would cut it, DESIGN.md D-018), 3.2 kWh MP steam, 6.7 kWh electricity, 109 kWh chilled-water duty |
| climate change | lower bound 58.2 kg CO2e/kg (library result; thiamine, HCl and methanol are gaps); best screening estimate 92.5 with them chained, range 80 to 137 (`lca/screening/`, D-019); E-502 with MVR 71.7, two effects 79.9 (D-018) |
| thermal screening | phosphorylation dT_ad 8.6 K (assumed heat), MTSR 403 K vs MTT 448 K; P2O5 dissolution about 200 K by hand on the dried charge, not screened by core; no TD24 |
| product | residual methanol about 2500 ppm (limit 3000, ICH Q3C class 2) |

## How it is modelled

Core's flowsheet: conversion steps, an assumed-kinetics semi-batch phosphorylation and batch hydrolysis,
specified-yield `column:` steps, component separators, imposed-yield crystalliser, filter and a hydrate-retaining
dryer; three recycles torn and seven design specifications set the feeds. The recipe gives the cycle and
sizes the vessels and beds. Every decision, source and assumption is in [DESIGN.md](DESIGN.md).

## Run

```sh
cheme validate
cheme process propagate --check
cheme process recipe
cheme process columns
cheme process reactor-hazards
cheme assess metrics --component THDP4W
cheme assess lca --check
python scripts/balance.py
cheme run scripts/lca_chain.py      # after the same in processes/thiamine-1 (and its lca_range.py)
python scripts/lca_range.py         # lower bound, best estimate, range -> lca/screening/chain-range.md
uvx --from "cheme-as-code[props,cantera]@git+https://github.com/ChemE-as-Code/core.git@067587fa5985952c087d02f14ed36b61f40fc86a" cheme run scripts/evaporator_options.py
```

## Limits

One gram-scale patent example scaled up; kinetics, heats, the resin cycle volumes and yields and the crystallisation yield
are assumed; no property package covers the thiamine esters, so absolute energy balances are not evaluable; thiamine, HCl and
methanol are gaps in the library result (chained in the labelled screening only), the consumables have proxy factors; no purity (HPLC, endotoxin) model; no P&IDs, layout, HAZOP or cost.
