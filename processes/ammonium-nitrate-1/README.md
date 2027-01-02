# Ammonium nitrate by pressure neutralisation and prilling

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A concept-stage continuous plant for 500 kt/a of fertiliser-grade ammonium nitrate (AN) prills
from gaseous ammonia and 60 wt% nitric acid. It follows the EU LVIC-AAF BREF (2007, chapter 9),
the EFMA/Fertilizers Europe BAT Booklet No. 6 (2000), the heat of neutralisation of US 4,645,656 A
and the AP-42 background report on AN. The flowsheet's material balance is solved by
cheme-as-code, the energy flows come from core and a balance script, and the LCI is generated
from the flowsheet. Needs cheme-as-code 1.13.0.

Until December 2026 this folder held two hand-written Tier 1 datasets (solid AN and calcium
ammonium nitrate, CAN, from BREF values) and no flowsheet. The upgrade models AN prills at Tier 2
and replaces the solid AN dataset (DESIGN.md D-001). The CAN dataset stays in this folder,
hand-written at Tier 1 (`lca/datasets/calcium-ammonium-nitrate-granulation.yaml`): CAN made from
its own AN solution and ground limestone, about 27 % N. A Tier 2 CAN design (granulation, or the
AN of this flowsheet mixed with a filler) is an open input. Granulated AN is
[`ammonium-nitrate-granulated-1`](../ammonium-nitrate-granulated-1/).

## The process

- **Neutralisation (R-101, D-101).** Ammonia gas (0.05 % in excess) and acid preheated to 60 degC
  react in a pressure neutraliser at 4 bar(a) and 180 degC, which holds the solution at 76 wt% (the
  BREF's example; 180 degC is also the safety limit). The heat of reaction, 104 MJ/kmol
  (US 4,645,656 A), boils off 0.21 t of process steam per t of product and heats the evaporator
  through the neutraliser's circulation loop.
- **Evaporation (E-201, E-202).** A two-stage vacuum evaporator, heated by the loop and the process
  steam, takes the solution to 95 wt% without imported heat, as the BREF says pressure
  neutralisation can. A final concentrator on saturated MP steam makes a 99.7 wt% melt, into which
  a little ammonia is dosed for pH.
- **Prilling (PT-101, S-301, E-301).** The melt is sprayed into a prill tower against 356 000 Nm3/h
  of air. The air passes an acidified scrubber and irrigated candle filters; the prills are cooled
  in a plate cooler.
- **Process steam and condensate (E-203 to E-206, R-201, C-202).** The evaporator's vapour
  vaporises the ammonia and preheats the acid. The condensates' free ammonia is neutralised with
  nitric acid, and reverse osmosis returns the salt to the evaporator; the clean permeate feeds
  the scrubber and goes to biological treatment.

Core solves the balance with seven design specifications and two recycles. The neutraliser's
loop heat is core's conversion-step duty; `scripts/balance.py` gives the other duties and closes
the energy balance to 0.05 %. The 104 MJ/kmol reproduces the BREF's pipe reactor (63 % acid at
60 degC to a 97 % solution) within 1 %.

## Key numbers (per t of prills, 99.7 wt% NH4NO3, 34.9 % N)

| | |
|---|---|
| ammonia | 212 kg (212.8 kg per t NH4NO3; BREF, new plants: 213) |
| nitric acid 60 wt% | 1308 kg (787 kg HNO3 per t NH4NO3; BREF: 789) |
| MP steam | 41.4 kWh (75 kg; EFMA: 0 to 50 kg/t) |
| electricity | 14.0 kWh (EFMA, new solid AN plant: 25 to 60 kWh/t; screening, conveying, coating and loading cut off) |
| cooling water | 284 kWh |
| effluent to treatment | 0.52 t, 2 g N (EFMA, new plants: at most 0.2 kg N/t) |
| AN dust to air | 85 g, 15 mg/Nm3 (EFMA: 15 mg/Nm3, at most 0.5 kg/t in total) |
| ammonia to air | 57 g, 10 mg/Nm3 (EFMA: 10 mg/Nm3, at most 0.2 kg/t in total) |

## Hazards

AN is an oxidiser that decomposes above its melting point (169 degC), mainly to N2O and water,
and can explode when heated under confinement or contaminated. The neutraliser runs at its
180 degC limit only because its water boils (adiabatic rise 321 K without boiling). The design
names the standard safeguards of the BREF and EFMA: temperature and pH control with independent
trips and a water drench, an alkaline neutraliser and melt, saturated steam only, exclusion of
organics, chlorides, heavy metals and nitrite (no copper or zinc in AN service, no organic
screenings recycled, no ion-exchange resins), low-flow and high-temperature trips on AN pumps, and
relief that is never closed in. DESIGN.md D-009 has the list; no HAZOP has been done.

## LCI

Linked: ammonia to `ammonia-1`, 60 wt% nitric acid to `nitric-acid-1` (by mass of solution), MP
steam as heat; electricity, cooling water and the effluent through the shared mappings. Emissions
to air: ammonia, and AN dust, which stays a gap (no particulate identity in the crosswalk yet).
Not counted: the anticaking agent and coating, the electricity and dust of product handling, N2O
from decomposition (no open figure), vents of the neutraliser and the vacuum systems (DESIGN.md
D-010). No library plant consumes AN yet. The CAN dataset keeps its own links (ammonia-1,
nitric-acid-1, background limestone and steam).

## Where to look

- `DESIGN.md`: sources (SRC-1 to SRC-8), decisions D-001 to D-010, core limits L-1 to L-4, open
  inputs.
- `process/flowsheet.yaml`, `process/reactions.yaml`, `process/materials.yaml`; the BFD and PFD
  are generated (`cheme process build`).
- `scripts/balance.py` (`cheme run scripts/balance.py`): the duties core does not derive and the
  checks.
- `lca/`: the generated inventory and dataset of the prills; `lca/datasets/` the hand-written CAN
  dataset.
