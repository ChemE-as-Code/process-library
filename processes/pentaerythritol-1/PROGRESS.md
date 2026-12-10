# Progress

Newest first. One line per change: date, sheet or file, what, why.

| date | where | what | why |
|---|---|---|---|
| 2026-12-10 | library files: chemicals/chemicals.yaml, coverage.yaml, docs/coverage.md, REFERENCE.md, benchmarks/oxygenates.yaml, deployments/pentaerythritol.yaml | registry entries pentaerythritol, dipentaerythritol, sodium-formate; coverage rank 152 (tier 2, provisional); five KPIs (acetaldehyde and formaldehyde bound to US 3,410,915 A, sodium formate to the Cuddalore clearance, steam and electricity without an open reference); one deployment | shared rows |
| 2026-12-10 | lca/, process.yaml, README.md, DESIGN.md | preliminary LCI from the flowsheet (feeds linked to formaldehyde-1, acetaldehyde-1, chlor-alkali-1, formic-acid-1; mass allocation pentaerythritol/sodium formate; incineration streams and activated carbon gaps); Atlas manifest; D-001 to D-012, L-1 to L-3, ASSUMED list, open items | concept deliverables |
| 2026-12-10 | process/, scripts/pe_balance.py, equipment/equipment-list.yaml, plant.yaml | flowsheet of the NaOH route: conversion reactor cascade, neutraliser, dealdehyding and methanol columns, two-effect evaporator, crude crystallisation, carbon treatment and recrystallisation, formate evaporator-crystalliser, dryers; four design specifications, three tears; temperatures and duties from the script; reactor thermal screening; BFD/PFD | new Tier 2 concept entry (issue #1422), clean-room build from open sources |
| 2026-12-10 | all | scaffold from cheme init (core 1.14.0, the library's pinned commit) | start of the entry |
