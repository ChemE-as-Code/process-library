# Polypropylene homopolymer by bulk polymerisation in loop reactors

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A concept-stage design of a continuous plant that makes 400 kt/a of isotactic polypropylene (PP)
homopolymer pellets from polymer-grade propylene, Spheripol type. The flowsheet's material
balance is solved by cheme-as-code; a balance script gives the duties core has no model for; the
LCI dataset is generated from the flowsheet. Issue #616.

## Route

Propylene polymerises in liquid propylene on a Ziegler-Natta catalyst (TiCl4 on MgCl2) with
triethylaluminium and an external silane donor, in two loop reactors in series at 343 K and about
4 MPa (EU POL BREF 2007, section 3.2.5.2.1). Hydrogen sets the chain length. The slurry leaves
with about 50 wt% polymer, is let down through a steam-heated flash line to a high-pressure flash
at 1.8 MPa, whose propylene condenses on cooling water and returns, and a low-pressure flash,
whose gas is compressed back. A small purge takes the propane that comes with the feed back to
the propylene producer. The powder is steamed, dried with hot nitrogen, extruded and pelletised
under water.

Homopolymer only: the gas-phase reactor that makes impact copolymers, the gas-phase processes and
the old hexane slurry process are recorded as rejected or later cases in `DESIGN.md` (D-001).

## How it is built

| What | Where |
|---|---|
| Design basis, decisions, sources | `process/design-basis.yaml`, `DESIGN.md` (D-001 to D-013, SRC-1 to SRC-13) |
| Components, reactions | `process/materials.yaml` (the polymer per repeat unit C3H6, and its chain ends' hydrogen as HEND), `process/reactions.yaml` |
| Flowsheet, BFD, PFD | `process/flowsheet.yaml` (three design specifications, one tear), `process/BFD.xml`, `process/PFD.xml` |
| Duties core does not calculate | `scripts/balance.py` (balance-output contract, ADR 0027) |
| Equipment | `equipment/equipment-list.yaml` |
| LCI | `lca/lca.yaml`, `lca/mappings.yaml`, `lca/dataset.yaml` (`cheme assess lca --write`) |

Per t of pellets (design case):

| | |
|---|---|
| propylene (propylene-pdh-1) | 1028 kg, of which 26 kg goes back to the producer with the propane purge |
| hydrogen (hydrogen-1) | 33 g, 32 g of it bound in the chain ends (degree of polymerisation 1500, ASSUMED) |
| live steam to the steamer | 64 kg |
| nitrogen (asu-1) | 20 kg in the dryer, 44 kg for conveying and purges (consumable) |
| electricity | 229 kWh, 160 kWh of it the extruder (ASSUMED drives) |
| LP steam heat | 78 kWh (the flash line and the dryer) |
| to cooling water | 798 kWh, 525 kWh of it the loops' heat of polymerisation (2.01 GJ/t released) |
| catalyst system, additives | 0.23 kg and 3.0 kg (consumables, after the Ceyhan design) |
| vent to the thermal oxidiser | 58 kg (2.8 kg of propylene and propane) |
| steamer condensate | 28 kg |

## How it compares

`benchmarks/polyolefins.yaml`: propylene 1028 kg/t gross inside the POL BREF's LLDPE monomer range
(1015 to 1043 kg/t): the BREF gives no PP figures and pairs bulk PP with modern gas-phase PE;
the HDPE range, 1008 to 1066 kg/t, is recorded beside it. The gross value is inside only because
25.6 kg/t goes back to the propylene producer; net the plant takes 1002 kg/t of feed, below both
top-half averages, because fugitives, flaring, off-spec and grade changes are not counted. Steam 0.45 GJ/t inside the IEA's PP range
(0.1 to 1.0 GJ/t); electricity 229 kWh/t below the IEA's best practice (250 kWh/t), the Ceyhan
design's PP unit (354 kWh/t) and the US plants (300 kWh/t), because only the process drives are
counted (the unit's auxiliaries and offsites are a cut-off of the LCI, about 125 kWh/t against
the Ceyhan unit); direct energy 354 kWh/t below the BREF's HDPE range (570 to 940 kWh/t). The two
values outside are explained in the benchmark file and `DESIGN.md` D-012.

## What is weak

- The polymer is a repeat unit: no melt flow rate, molar-mass distribution, tacticity or
  crystallinity is calculated (core#410). The degree of polymerisation is an assumption.
- The loops' conversions, the flashes', steamer's and dryer's recoveries and the electric drives
  are ASSUMED inside open ranges; no kinetics.
- The heat of polymerisation is a patent's round figure for a solution process (2009 kJ/kg; its
  own BTU figure converts to 2093), within 1 % of the textbook value.
- The unit's auxiliary electricity and offsites are cut off; propylene losses (fugitives,
  flaring, off-spec) are not counted.
- The finishing vent's thermal oxidation, the catalyst system and the additives are gaps of the
  LCI; fugitives and dust are not estimated.
- Not reviewed.

## Linking

The product has the registry slug `polypropylene`. No library plant consumes it yet; plastic
pyrolysis is the planned consumer (`coverage.yaml`). The #339 reproduction of linked LDPE and PP
recycling inventories (`benchmarks/reproductions/recycling-symbiosis-lci`) stands alone and links
no PP dataset. Propylene links propylene-pdh-1, hydrogen hydrogen-1, nitrogen asu-1 and the live
steam the site boiler (`lca/mappings.yaml`).
