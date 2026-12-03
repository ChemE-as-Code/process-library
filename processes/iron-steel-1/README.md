# Crude steel by the integrated BF-BOF route

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A concept-stage design of an integrated steelworks, 500 t/h of crude steel (4.0 Mt/a): sinter
plant, blast furnace with hot stoves, pulverised coal injection and oxygen-enriched blast, basic
oxygen furnace (BOF) with scrap and BOF gas recovery, secondary metallurgy and continuous casting,
and a power plant that burns the surplus process gases. Coke and pellets are bought. The rates are
EU averages and ranges of the Iron and Steel BREF (EUR 25521 EN, 2013). Issue #659.

## How it is built

- `process/flowsheet.yaml`: core (`cheme process propagate`) solves the material balance: 23
  design specifications set the ore, pellets, coke, coal, blast, oxygen, flux, scrap, lime and
  gases to sourced rates and to the hot metal's 4.5 % carbon; conversion steps carry the sinter
  strand, the raceway, the shaft, the bosh, the converter and the combustions
  (`process/reactions.yaml`).
- `scripts/balance.py`: what core has no model for: the heat of the hot blast and the BF gas
  the stoves burn, the power plant's output and the works' own use, the energy checks of the
  blast furnace, the converter and the sinter strand (NASA data via Cantera), the carbon balance
  and the allocation shares.
- `lca/`: the gate-to-gate LCI written from the flowsheet by `cheme assess lca --write`.
- `DESIGN.md`: every decision with its source (D-001 to D-016), the core limits (L-1 to L-5).

## Key numbers (per t of crude steel unless stated)

| | model | open reference |
|---|---|---|
| coke + injected coal | 310 + 170 = 480 kg/t HM | EU 2002: 453 to 514, EU-15 average 486 kg/t HM (BREF 6.2.2.4) |
| hot metal, scrap | 848 kg, 190 kg | 788 to 931 kg; usually approximately 190 kg (BREF Table 7.3, 7.1.3) |
| top gas | 1464 Nm3/t HM dry, CO 22.9 / CO2 23.5 / H2 3.5 / N2 49.6 + Ar 0.6 vol%, 3.27 MJ/Nm3 | 1200 to 2000 Nm3/t HM, 20 to 28 / 17 to 25 / 1 to 5 / N2 50 to 55 %, 2.7 to 4.0 MJ/Nm3 (BREF 6.1.3); the N2 is inside only when counted with the Ar |
| BF slag | 241 kg/t HM | 150.0 to 346.6 kg/t HM (BREF Table 6.2) |
| BOF gas recovered | 586 MJ | 350 to 700 MJ (BREF Table 7.3) |
| converter oxygen | 47.8 Nm3 | 49.5 to 70 m3 (BREF Table 7.3): 3.4 % below |
| BOF slag | 73 kg | 85 to 165 kg (BREF Table 7.3): below |
| electricity | 290 kWh made, 128.5 used, 162 exported | - |
| direct CO2 | 1454 kg (sinter 163, stoves 461, power plant 781, flare 28, ladle heaters 21) | no open figure for this boundary; worldsteel BF-BOF 2.33 t/t (global, scopes 1, 2 and some 3) |

## What is weak

- **Solids and melts are a stretch for core.** The blast furnace is three conversion steps in
  series; the share of indirect reduction, the hot metal's silicon, the slags' FeO and the sinter
  strand's CO are set by hand to targets (L-4). The energy balances are in the script, not in core
  (L-1); the furnace's 558 MJ/t HM of heat losses is a check, not a prediction.
- **Component basis.** No Mn, P, S, alkalis or zinc; the sinter is all hematite; no dusts and
  sludges; ferroalloys counted as iron (L-2). This is why the converter's oxygen and slag lie below
  the BREF's ranges; the BF slag's Al2O3 is above and its MgO below the BREF's typical analysis.
- **Compositions are ASSUMED.** Ore, pellets and injection coal are typical analyses, not a
  sourced burden.
- **Allocation is a deviation.** The exported electricity carries 8.05 % of the burdens by exergy
  (the steel's exergy is its iron's Gibbs energy of oxidation, our choice); the slags carry none
  (no open prices; D-013).
- **Gaps.** No background for ore, pellets, injection coal, ferroalloys and argon; the coke comes
  from the shared coke background (the coke ovens are outside the boundary). Heavy metals, PAH,
  PCDD/F and PCB, the power plant's NOx and SO2, diffuse dust and the process residues are not
  counted (declared in lca/lca.yaml).
- **Midpoints.** Many rates are midpoints of BREF min-max ranges across EU plants of 2004, which
  are not averages.

## Linking

Oxygen and nitrogen link the Atlas producer asu-1 (GOX, GAN), quicklime links lime-1, coke and
coke breeze the shared coke entry, limestone and natural gas their shared entries
(`lca/mappings.yaml`). No library plant consumes crude steel yet; the product keeps its registry
slug `crude-steel`, apart from fabricated steel (`steel-sections`).
