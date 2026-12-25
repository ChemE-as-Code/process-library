# Glycine by ammonolysis of monochloroacetic acid

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A continuous concept-stage plant for 10 kt/a of technical glycine. Monochloroacetic acid (MCA)
and ammonia react in water at 343 K with hexamethylenetetramine (HMT) as catalyst. Methanol then
precipitates the glycine while the ammonium chloride stays dissolved. The methanol is distilled
off and recycled. The ammonium chloride is crystallised by evaporation and sold as a co-product,
and its mother liquor takes the catalyst back to the reactor. Core solves the balance, and the
LCI is generated from the flowsheet. Every number comes from open sources (patents, open data,
open-source property packages) or is marked ASSUMED (DESIGN.md).

## Why this route

Glycine is made chemically, mainly by two routes: ammonolysis of MCA and the Strecker synthesis
from formaldehyde, hydrogen cyanide and ammonia. This entry is the MCA route with HMT, the one
whose open patent examples give a complete recipe (US 3,215,736; US 3,510,515). The Strecker
route and the hydantoin route (glycolonitrile, ammonia and carbon dioxide, US 5,202,479) are
recorded as variants in DESIGN.md D-001 and are not modelled.

## How it works

| section | what | source |
|---|---|---|
| Reactor R-101 | 75 wt% MCA solution and ammonia gas at 343 K, pH about 7, 0.15 mol HMT per mol MCA; 0.95 of the MCA to glycine, 0.05 to iminodiacetic acid | US 3,215,736 Examples I and II; split ASSUMED |
| Glycine crystallizer CR-201 | methanol at 3.4 kg per kg glycine, cooled to 293 K, 0.96 of the glycine crystallises, NH4Cl stays dissolved | US 3,215,736 Example II (1300 L methanol on 290 kg glycine, 15 to 20 degC); yield derived |
| Centrifuge CF-201, dryer DR-201 | 10 wt% liquid in the cake, methanol wash 0.545 kg/kg, dried to 99.8 wt% | US 3,510,515; US 3,215,736 Example II |
| Methanol column T-301 | 99.9 % of the methanol recovered and recycled, reflux ratio 1.0 | CN 111362819 A (temperatures); split ASSUMED |
| NH4Cl crystallizer CR-401 | vacuum evaporation at 323 K, mother liquor saturated on NH4Cl's solubility in water; salt centrifuged and dried | solubility data (Wikipedia); evaporation ASSUMED |
| Catalyst recycle | the salt's mother liquor (with the HMT) back to the reactor, 15 % purged; the condensate dilutes the reactor | US 3,510,515 (mother liquor recycle); purge ASSUMED |

Per kg of glycine (99.8 wt%): 1.776 kg of 75 wt% MCA solution (molar yield 94.5 %), 0.480 kg
ammonia, 52 g HMT, 2.6 g methanol, 4.46 kWh of steam heat (3.09 of it in the methanol column),
0.084 kWh of electricity, 4.90 kWh to cooling water and 0.21 kWh to chilled water; 0.742 kg of
technical ammonium chloride (96 wt%), 0.195 kg of liquor purge and 0.373 kg of condensate to
treatment. With the higher methanol ratio of other examples (8.1 kg per kg glycine) the steam
rises to 7.28 kWh/kg (DESIGN.md D-005).

## What is weak

- **The reaction split and the crystallizer yield are derived from two patent examples, and the
  model is optimistic.** The recycled glycine passes the reactor inert, so the plant reaches
  94.5 % on MCA where the patents isolate 91.5 to 92 %, and the product carries almost no NH4Cl.
- **No electrolyte model.** The liquors have no pH. The salt's solubility is taken from pure
  water, and NH4Cl is assumed to stay dissolved in the methanol (DESIGN.md L-2, L-5).
- **The methanol column is a split, not a column model.** The reboiler (3.09 kWh/kg) dominates the
  energy and rests on an ASSUMED reflux ratio.
- **Heats of solution are left out** (L-4). The reactor-hazard screen flags the fully accumulated
  feed, and calorimetry is needed (D-010).
- **The purge is concentrated** (HMT, iminodiacetic acid, NH4Cl). Its treatment is open.
- **Mass allocation** gives the salt 43 % of the burden, because no open prices were found.
  Economic allocation would likely raise glycine's share.

## Linking

`lca/mappings.yaml` links the ammonia to `ammonia-1`, the methanol to `methanol-1` and the 75 wt%
MCA solution to `chloroacetic-acid-1` (kg for kg), and counts the LP steam as heat delivered. Electricity, cooling water and the wastewaters resolve through the
shared mappings, the chilled water through its treatment entry to the Atlas chiller
(`utility-chiller`). HMT has no library producer: the
shared mappings' background entry stands for it.

## Files

`process/` (flowsheet, materials, reactions, design basis, BFD and PFD),
`scripts/glycine_balance.py`, `equipment/equipment-list.yaml`, `lca/` and `DESIGN.md` (source
register SRC-1 to SRC-10, decisions D-001 to D-011, limits L-1 to L-6, the ASSUMED list and open
items). Needs cheme-as-code 1.14.
