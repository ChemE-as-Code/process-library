# Aluminium sulfate, solid and liquid, from aluminium hydroxide

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A continuous concept-stage plant for iron-free aluminium sulfate: Bayer hydrate (aluminium
hydroxide) and 98.5 wt% sulfuric acid react in lined digesters at the boil, and the heat of
reaction boils off water until the melt holds 17.5 wt% Al2O3. Part of the melt is solidified on a
water-cooled steel belt and crushed to solid "dry alum" (36 kt/a). The rest is diluted with the
condensate and water to liquid alum at 8.3 wt% Al2O3 (72 kt/a). The balance is solved by
cheme-as-code, and the LCI is generated from the flowsheet.

The entry is a clean-room build from open sources only: a 1991 UNIDO workshop on co-products of
the Bayer process, a US EPA supply-chain profile, two US patents and the NBS thermodynamic tables
(DESIGN.md, source register).

## Why this route

Aluminium sulfate is made from aluminium hydroxide or from bauxite or clay, each digested with
sulfuric acid (US EPA 817-F-22-011; UNIDO 1991). The hydroxide route gives the iron-free grade
that paper mills ask for, needs no residue washing or iron removal, and has an open plant
inventory: the hydrate variant of UNIDO's case study of a 36 kt/a plant. It also links the
library's `sulfuric-acid-1` and the gibbsite that `alumina-1` makes. The bauxite route is not
modelled (DESIGN.md D-001).

## How it works

| section | what | source |
|---|---|---|
| Repulper M-101 | hydrate (12 wt% moisture) in water with a little live steam | UNIDO 1991 Tables 4.1-1, 4.1-4 |
| Digesters R-101 A/B | slurry and acid in UNIDO's ratios, acid limiting (hydrate 2.2 % in excess), 388 K at the boil (ASSUMED); no free acid in the product | UNIDO 1991 Tables 2.4-2, 4.1-4; US 4 332 778 A (110-125 degC for bauxite or clay, an analogue) |
| Water boiled off | 0.14 t per t of melt, the difference between UNIDO's inputs and its product | UNIDO 1991 Table 4.1-4, section 2.4.2.3 |
| Heat of reaction | -374.6 kJ per mol of Al2(SO4)3 to the 14-hydrate | NBS tables, interpolated hydrate (ASSUMED) |
| Cooling belt CB-301, crusher X-301 | melt solidified and cooled to 313 K, crushed and screened | UNIDO 1991 section 2.4.4 (Sandvik-type belt) |
| Liquid alum T-401, E-401 | melt diluted with the condensate and water to 8.3 wt% Al2O3, the unreacted hydrate dissolved with a little acid, cooled to 308 K | US 10 954 135 B2 Table 1 (8.0-8.4 %) |

Per t of solid product before allocation: 593 kg of hydrate, 988 kg of 98.5 wt% acid (11 of it
the liquid alum's trim), 1420 kg of process water, 4.3 kWh of steam heat, 14.8 kWh of
electricity, 327 kWh to cooling water; 2 t of
liquid alum besides. Per t of melt the hydrate, acid, water, steam and power are UNIDO's 304 kg,
501 kg, 335 kg (with the steam's condensate), 3 kg and 10 kWh (the liquid alum's share takes
5 kWh). No waste stream.

## What is weak

- **One plant's figures.** The feed ratios and the power are one 1991 pre-feasibility design;
  the benchmarks in `benchmarks/inorganic-chemicals.yaml` can only check the transcription.
- **The heat balance has a residual.** 13.6 % of the heat of reaction (209 of 1531 kW) is left after UNIDO's
  evaporation; the model assigns it to the hot melt (its enthalpy of melting, not in the sources
  read) and sends it to cooling water. The 14-hydrate's formation enthalpy is interpolated
  (DESIGN.md D-004, D-005, L-2).
- **No speciation.** No basic sulfates, iron or ions; no property package covers the melt (L-1).
- **The reactor-hazard screen warns**: without its evaporation the reaction would heat the charge
  242 K; the digesters are safe only while they boil off through an open, sized vent (D-009).
- **The split between solid and liquid and the power split are ASSUMED** (D-002, D-007).

## Linking

`lca/mappings.yaml` links the 98.5 wt% acid to `sulfuric-acid-1` and counts the live steam as
heat delivered. Electricity, cooling water and process water resolve through the shared mappings.
**The aluminium hydroxide is a reported gap**: `alumina-1` calcines its gibbsite and sells no
hydrate. The solid and the liquid alum are allocated by their Al2O3 content (D-011).

No library plant consumes aluminium sulfate yet (water treatment, paper).

## Files

`process/` (flowsheet, materials, reactions, design basis, narrative, BFD and PFD),
`scripts/balance.py`, `equipment/equipment-list.yaml`, `lca/` and `DESIGN.md` (sources SRC-1 to
SRC-9, decisions D-001 to D-011, limits L-1 to L-3, ASSUMED values, open items). Needs
cheme-as-code 1.14.0.
