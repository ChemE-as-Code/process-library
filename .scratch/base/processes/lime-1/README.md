# Quicklime in a parallel flow regenerative kiln

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A concept-stage design of one natural-gas-fired parallel flow regenerative kiln (PFRK) making 500
t/d of high-calcium quicklime: flowsheet, material balance solved by core, the kiln's energy balance
by core's furnace model, and a preliminary gate-to-gate LCI per kg of quicklime. Until 2026-12-03
this entry was a manifest with a hand-written Tier 1 dataset; that dataset is removed and its
sources are kept in DESIGN.md (D-012). The product key `product:quicklime` is unchanged.

## Route

PFRKs made 46 % of the EU's commercial lime in 2004, and gas was 64 % of their fuel (CLM BREF 2013,
2.1.3 and Table 2.11).

1. **Limestone** of a defined composition: the BREF's example stone of a Hungarian lime plant
   (Table 6.29) as minerals, 97.3 % CaCO3, 1.9 % MgCO3 and 0.8 % inert oxides on a dry basis, with
   2 wt% moisture (ASSUMED), crushed and screened to 30-100 mm.
2. **Kiln** (K-101): two shafts with a crossover channel swap firing and regenerative preheating
   every 8 to 15 minutes. Natural gas burns through lances with an air ratio of 1.2. 98 % of the
   CaCO3 and all the MgCO3 decompose, which leaves 1.5 wt% CO2 in the lime (the BREF's grade for
   flue-gas desulphurisation). The cooling air cools the lime to 80 C; the exhaust leaves at about
   100 C.
3. **Dedusting** (F-101): a fabric filter takes 99.8 % of the dust, about 8 mg/Nm3 remain (BAT-AEL
   below 10).
4. **Crushing and screening** (Z-201): the lime is crushed and screened at 5 mm. The fines and the
   filter dust, 3 % of the production, are by-product lime.

## Key numbers (per t of quicklime)

| | value | CLM BREF (PFRK) |
|---|---|---|
| product | 93.6 wt% CaO, 1.5 wt% CO2, 1.6 wt% MgO | - |
| limestone | 1.843 t | 1.4-2.2 (all kilns) |
| natural gas | 72.2 kg, 3.61 GJ (3.50 per t of the kiln's lime) | 3.2-4.2 GJ |
| electricity | 34.0 kWh (kiln 30.9, crusher and screen 3.1) | 20-40 (kiln) |
| process CO2 | 0.775 t (CaCO3 0.757, MgCO3 0.018) | 0.785 per t of CaO |
| fuel CO2 | 0.198 t | 0.202-0.425 (all fuels) |
| total CO2 | 0.973 t (1.040 per t of CaO) | 0.987-1.210 |
| by-product lime | 31 kg | 1-5 % of production |
| exhaust | 34 vol% CO2 dry, 2640 Nm3 at 11 % O2 | 3000 Nm3/t typical |

Climate change in the folder's screening LCA: 0.944 kg CO2-eq per kg (mass allocated), all of it
the kiln's own CO2; the upstream of limestone, gas and power comes in the Atlas build.

## Hazards

Quicklime reacts strongly and exothermically with water and damages eyes and skin; natural gas left
under the lances at each reversal, CO peaks and 34 vol% CO2 in the exhaust, and the hot crossover
channel are the process hazards (DESIGN.md D-013). No HAZOP at concept.

## How it is built

- `process/flowsheet.yaml`: the stone flow is solved by core for 500 t/d of product, the air for
  the air ratio; the kiln is a conversion step with three reactions (`process/reactions.yaml`), the
  discharge, filter and screen are separators with ASSUMED splits.
- Process and fuel CO2 are two components (CO2P, CO2F), so they stay apart in the stream table and
  the LCI.
- `process/furnaces.yaml` is written by `scripts/balance.py` from the propagated stone and closed by
  `cheme process furnace` on NASA condensed-phase data: calcination takes 85 % of the fuel heat,
  the exhaust 5 %, the stone's moisture 2.5 %, the ASSUMED shell loss 5 %. The script carries the
  fuel into the flowsheet (DESIGN.md D-007).
- `lca/lca.yaml`: the LCI from the flowsheet, mass allocation with the by-product lime, NOx, SO2
  and CO from the BREF's PFRK concentrations on this kiln's own gas volume.

## What is weak

- **One stone, one fuel, one lime.** The stone is one plant's analysis with CaCO3 by difference
  (1.7 % more CO2 than its measured CO2, conservative); the moisture is ASSUMED. Natural gas only
  (36 % of PFRK fuel is not gas). No dolime or hard-burned lime.
- **The calcination degree and the temperatures are inputs.** Nothing predicts the residual CO2,
  the exhaust temperature or the shell loss; the shell loss (5 %) has no open source.
- **MgCO3 outside the furnace model.** Core's furnace decomposes only CaCO3; the MgCO3's heat is
  added to its losses (core issue ChemE-as-Code/core#412).
- **NOx is a high reading** (the midpoint of the shaft kilns' 100-500 mg/Nm3; most PFRKs stay below
  100); the dust before the filter and the split of fines are ASSUMED.
- Mass allocation (no open prices).

## Linking

Eight library processes buy quicklime from lime-1, all on `product:quicklime`, now from
`lca/dataset.yaml`: alumina-1, bioethanol-1, hydrogen-fluoride-1, iron-steel-1, kraft-pulp-1,
lactic-acid-1, titanium-dioxide-1 and waste-incineration-1. The product is now commercial quicklime
(93.6 wt% CaO), no longer pure CaO, so the six consumers that count pure CaO link it at its CaO
content (`content` on the mapping, ADR 0043: 1.068 kg of quicklime per kg of CaO in the Atlas
build, process-library#631); iron-steel-1, which counts commercial burnt lime, matches kg for kg (DESIGN.md D-014).
Limestone links the shared limestone entry, natural gas the shared natural-gas entry by mass.
The stack dust keys and the refractory are gaps.
