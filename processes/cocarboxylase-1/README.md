# Cocarboxylase tetrahydrate from thiamine chloride hydrochloride (2 t/a)

A concept-stage batch plant for 2 t/a of cocarboxylase tetrahydrate (thiamine diphosphate tetrahydrate,
CAS 68684-55-9), part of the ChemE-as-Code process library (issue
[#1405](https://github.com/ChemE-as-Code/process-library/issues/1405)). Not reviewed. Thiamine
chloride hydrochloride is a purchased input (the library's thiamine-1, issue #1408, once it exists).

## Route

Polyphosphoric acid phosphorylation (US 2,991,284; US 5,047,223 Examples 1 to 3):

- **Melt (R-101).** P2O5 in 85 % phosphoric acid; thiamine chloride hydrochloride dosed at 403 K, the HCl
  absorbed in caustic soda; a statistical mix of the mono-, di-, tri- and tetraphosphate esters.
- **Quench and hydrolysis (R-201).** Two parts of water, 1 h at 343 K: the tri- and tetraphosphates give
  diphosphate and monophosphate.
- **Phosphoric acid removal (X-301).** Extraction into trioctylamine in methyl isobutyl carbinol, back-extraction with NaOH.
- **Ion exchange (C-401, C-402).** Weak-base resin for the rest of the phosphoric acid; strong-acid
  resin: first cut, thiamine diphosphate cut, 10 % HCl strip of the monophosphate, which is evaporated and recycled.
- **Isolation.** Vacuum evaporation to about 40 wt%, antisolvent crystallisation with four volumes of methanol,
  Nutsche filtration, vacuum drying at 298 K (crystal water kept); methanol recovered.

| | |
|---|---|
| batch | 6.6 kg of dried product every 26 h (the 24 h vacuum drying is the bottleneck), 305 batches a year on a dedicated train |
| per kg product | 1.29 kg thiamine chloride hydrochloride, 4.35 kg phosphoric acid 85 %, 3.48 kg P2O5, 134 kg HCl 10 %, 133 kg NaOH solutions, 757 kg deionised water, 1.2 kg methanol |
| wastes | 1055 kg effluent carrying 2.56 kg P and 13 kg Cl per kg product |
| PMI | 1079 kg/kg, water 1034 (`cheme assess metrics`) |
| energy | 122 kWh LP steam (77 % the HCl-eluate evaporation), 3.2 kWh MP steam, 6.7 kWh electricity, 109 kWh chilled-water duty |
| climate change | partial screening carbon footprint 58.9 kg CO2e/kg (thiamine, HCl, methanol, extractant and resin are gaps) |
| thermal screening | phosphorylation dT_ad 8.6 K (assumed heat), MTSR 403 K vs MTT 448 K; P2O5 dissolution about 140 K by hand, not screened by core; no TD24 |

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
```

## Limits

One gram-scale patent example scaled up; kinetics, heats, the resin cycle volumes and yields and the crystallisation yield
are assumed; no property package covers the thiamine esters, so absolute energy balances are not evaluable; thiamine, HCl,
methanol and the extractant have no LCA background; no purity (HPLC, endotoxin) model; no P&IDs, layout, HAZOP or cost.
