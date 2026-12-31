# Crude steel from scrap by the electric arc furnace

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A concept-stage design of an arc furnace steel shop on scrap alone, 125 t/h of cast crude steel
(1.0 Mt/a): arc furnace with oxy-fuel burners, ladle furnace, continuous casting, off-gas burning
with a bag filter, and a slag yard. Hot rolling is excluded. The rates come from the Iron and Steel
BREF (EUR 25521 EN, 2013) and Kirschen et al. (2021). Issue #1820.

## How it is built

- `process/flowsheet.yaml`: core (`cheme process propagate`) solves the material balance. Design
  specifications set the additions per t of liquid steel; the scrap, oxygen, slag, dust and CO2
  are results.
- `scripts/balance.py`: the furnace's heat balance, which gives its electricity, and the total, iron
  and carbon balances. Core has no model for melts, and no process simulation was run.
- `lca/`: the life cycle inventory written from the flowsheet by `cheme assess lca --write`.
- `DESIGN.md`: every decision with its source (D-001 to D-014) and the core limits (L-1 to L-4).

## Key numbers (per t of liquid steel unless stated)

| | model | published |
|---|---|---|
| electricity of the shop | 574 kWh (588 per t of cast steel) | 404 to 748 kWh (BREF Table 8.1) |
| of it the arc furnace | 475 kWh | 340 to 390 kWh on 100 % scrap (Kirschen et al. 2021): above |
| direct CO2 | 81.5 kg (83.6 per t of cast steel) | 72 to 180 kg (BREF Table 8.1) |
| scrap | 1042 kg | 1039 to 1232 kg (BREF Table 8.1) |
| oxygen | 39.8 Nm3 | 5 to 65 m3 (BREF Table 8.1) |
| furnace slag, ladle slag | 98.5 kg, 11.9 kg | 60 to 270 kg, 10 to 80 kg (BREF Table 8.1) |
| filter dust | 15.4 kg | 10 to 30 kg (BREF Table 8.1) |

## What is weak

- **The electricity is a cautious, high estimate.** The heat of burning the furnace's carbon
  monoxide, 108 kWh/t, is credited to nobody; real furnaces recover part of it (D-006).
- **Compositions are ASSUMED**: scrap, carbon and ferroalloys. The scrap yield depends on them.
- **Conversions and fume shares are set by hand**, so the slag's iron oxide and the dust are
  consistency checks, not predictions (L-3, L-4).
- **No P, S, copper or tin** (L-2): the design cannot say which steel grades the scrap allows.
- **Gaps**: the stack dust and lead have no elementary flow to link to. Refractories count only their
  calcined magnesite. Heavy metals other than lead and mercury, and organic pollutants, are not
  estimated.
- Part of the source ranges pools carbon, alloy and stainless steel shops of 2004.

## Linking

Oxygen links to asu-1 and quicklime to lime-1; scrap, carbon, electrodes, linings, ferroalloys, argon,
gas and electricity use the shared entries (`lca/mappings.yaml`). Used slag and filter dust are cut off
at the point of recovery; the other slag goes to an inert-waste landfill (D-009).

In `markets/crude-steel.yaml` this process stands in for the electric furnace route as a **proxy**.
The statistic also counts direct reduced iron, hot metal and induction furnaces, so the proxy
understates the route where much direct reduced iron is used (D-013).
