# Design decisions

PET preforms for water bottles by injection moulding, concept stage. Issue
ChemE-as-Code/process-library#1825 (one good of it: a packaging conversion step).

Conventions: per kg means per kg of packed preforms (stream S11, with 20 ppm of water). One
preform is 23.5 g, so 1,000 preforms are 23.5 kg and 1 kg is 42.55 preforms. ASSUMED marks an
estimate without a source; "our choice" a value picked inside a sourced range; OPEN what could not
be settled. Gas is on the gross heating value (HHV) unless stated.

## Source register

All read on 2026-12-31.

| id | source | used for |
|---|---|---|
| SRC-1 | US DOE Industrial Training and Assessment Centers, assessment MU0063 (Michigan, 2025), https://itac.university/assessment/MU0063, CC BY 4.0 | a preform plant's year: 2.5 billion preforms, 52,245,830 kWh, 15,526 MMBtu of natural gas, 23,368 thousand US gallons of water, 8,760 production hours |
| SRC-2 | Novapet, EPD S-P-07872, library page https://www.environdec.com/library/epd7872 | the product: 23.5 g, for water bottles. The declaration itself was not re-read, see below |
| SRC-3 | Alpek Polyester, Laser+ D90A product information, https://www.alpekpolyester.com/wp-content/uploads/2022/06/Laser-CSD-D90A-PI-3.pdf, pp. 1-2 | chips: at most 0.25 % moisture and 0.10 % fines, above 40 % crystallinity, melting point 246 C; dryer pellets at 149 to 166 C |
| SRC-4 | JRC (2020) Comparative LCA of Alternative Feedstock for Plastics Production, Part II Annexes, draft of June 2020, p. 11 | 4 % loss in the preform step |
| SRC-5 | Novapet, page on its industrial plants | Barbastro: 70,000 t/a on 14 lines, running all year |
| SRC-6 | US Patent 7,815,833 B2, columns 1 to 3 (USPTO copy) | 0.55 kWh/kg to pre-dry and melt, 0.26 kWh/kg without pre-drying; about 20 ppm of water left by a dryer |
| SRC-7 | PETnology, "A strategy for managing resources in the production of preforms", https://www.petnology.com/online/news-detail/a-strategy-for-managing-resources-in-the-production-of-preforms (undated; about 2018, not verified) | a modern injection system takes 420 to 500 Wh/kg, 460 on average; 210 to 240 Wh/kg are bound in heating and cooling the PET; heat to warm PET by 10 to 15 K |
| SRC-8 | Varma-Nair, M., Wunderlich, B. (1991) J. Phys. Chem. Ref. Data 20(2), NIST reprint https://srd.nist.gov/jpcrdreprint/1.555882.pdf, table at about p. 403 | heat of fusion of crystalline PET, 26.9 kJ per mol of repeat units |
| SRC-9 | US DOE assessment MS0409 (Mississippi, 2023), https://itac.university/assessment/MS0409, CC BY 4.0 | comparison: 50,659,541 kWh for 4.16 billion preforms and bottles |
| SRC-10 | Franklin Associates for NAPCOR (2023), Table 13, p. 30 | weights of PET bottles, for the sensitivity |
| SRC-11 | US EPA AP-42 section 1.4, as converted in `processes/natural-gas-processing-1` | NOx, CO, CH4 and N2O of the gas burners |
| SRC-12 | `docs/discovery/1009-food-packaging.md` | the brief this design follows; its reading of the SRC-2 declaration |

**The SRC-2 declaration (PDF) was not re-read (OPEN).** The robots rules of the server that holds it
exclude automated clients. What the brief took from it is marked "as recorded in the brief": the
packaging (p. 15), the reuse of 400 t of rejects a year (p. 18), and 0.00006 kg of material for
recycling per 1,000 preforms (p. 17). Of these, only the packaging enters the inventory.

## D-001 Route and boundary (2026-12-31)

Decision: injection moulding of dried bottle-grade PET chips. The boundary starts at chips
delivered to the plant and ends at packed preforms at its gate. Inside are dedusting, drying,
melting, moulding, cooling, inspection, regrinding, packing, and the site's cooling tower, chillers,
compressed air, building services and gas use, because the audit (SRC-1) meters the whole site.

Outside: making PET (pet-1), caps, labels, **bottle blowing, filling, distribution and end of
life**. A preform is sold and shipped as a product, so the boundary ends at a real market.

Reason: of the goods the issue lists, this is the conversion step for which the brief found an
open, plant-level energy figure and an existing library feed. No food-contact claim is made; that
would need migration and acetaldehyde data that were not read.

Rejected: a finished bottle (blowing pressure and energy depend on the bottle, and the audited
bottle plant does not say whether it moulds its own preforms); compression moulding (no open plant
data read).

## D-002 Capacity (2026-12-31)

Decision: 8 t/h for 8,760 h/a, 70,080 t/a, about 340,000 preforms an hour. ASSUMED, close to
Barbastro's 70,000 t/a on 14 lines (SRC-5); both SRC-1 and SRC-5 run all year. It is a basis for the
inventory; no result per kg depends on it. Stops for mould changes are not modelled.

## D-003 States and moisture (2026-12-31)

- Chips arrive with **0.25 wt% moisture**, the most SRC-3 allows, so the moisture is a high value.
- They are dried at 160 C (our choice inside SRC-3's range) to **20 ppm** (SRC-6). Wet PET
  hydrolyses in the melt and loses viscosity.
- Melt at 280 C (ASSUMED, above the 246 C melting point); preforms leave the moulds' cooling at
  40 C (ASSUMED). No material result depends on either.
- The dryer's hot air is a closed loop over a desiccant and is not carried; the moisture leaves with
  the regeneration air as vapour (S5). Moisture is a mass flow of its own, so it is neither product
  nor loss of PET.
- PET is one component per repeat unit. Isophthalate, end groups, hydrolysis, thermal degradation
  and acetaldehyde are left out of the balance.

## D-004 Rejects, regrind, waste and fines (2026-12-31)

| | value | basis |
|---|---|---|
| rejects, start-up parts, purgings | 4 % of the melt | SRC-4's loss of the preform step, read as rejects (ASSUMED reading) |
| of them not fit for regrind (WASTE) | 10 % | ASSUMED |
| chip fines taken out (FINES) | 0.1 % of the chips | ASSUMED, the limit SRC-3 sets |
| regrind | returned ahead of the dryer, dry | ASSUMED |

The recycle solved by hand, per kg: melt 1/(1 - 0.04) = 1.04167; rejects 0.04167; waste 0.00417;
regrind 0.03750; new PET through the dryer 1.00417. **New dry PET 1.00515 = 1 preforms + 0.00417
waste + 0.00101 fines**, less the 0.00002 to 0.00003 that is residual water. Core's solution with
the tear on S9 agrees (`scripts/balance.py`).

| rejects | not reground | new dry PET, kg/kg | waste, kg/kg |
|---|---|---|---|
| 4 % | 10 % (design) | 1.0052 | 0.0042 |
| 4 % | none | 1.0010 | 0 |
| 4 % | all | 1.0427 | 0.0417 |
| 2 % | 10 % | 1.0030 | 0.0020 |
| 0.57 % | 10 % | 1.0016 | 0.0006 |

The last row takes the reuse of 400 t a year on 70,000 t/a that the brief records from the SRC-2
declaration, a seventh of SRC-4's share. The two do not agree and the reason is OPEN. What matters
is whether rejects are reground, not how many there are.

## D-005 Electricity and the ASSUMED weight link (2026-12-31)

Decision: 52,245,830 kWh / 2.5 billion = **20.90 kWh per 1,000 preforms** (SRC-1), divided by
23.5 kg = **0.889 kWh/kg**.

**ASSUMED: the audited plant's preforms weigh 23.5 g on average.** The audit gives a count and no
weight, and the 23.5 g is another maker's product (SRC-2). The figure per 1,000 preforms is
measured; the one per kg inherits the assumption. Gas and water scale the same way:

| weight | example | kWh/kg | gas, MJ/kg | water, kg/kg |
|---|---|---|---|---|
| 11.2 g | light 0.5 L water bottle (SRC-10) | 1.866 | 0.585 | 3.16 |
| 22.1 g | 0.5 L soft drink bottle (SRC-10) | 0.946 | 0.296 | 1.60 |
| **23.5 g** | **design (SRC-2)** | **0.889** | **0.279** | **1.51** |
| 44.1 g | 2 L soft drink bottle (SRC-10) | 0.474 | 0.149 | 0.80 |

The split over P1 to P3 is ASSUMED and changes no total: P1 dryer 0.29 kWh per kg melted (the
difference of SRC-6's figures), P2 screws 0.26 (SRC-6), P3 the rest: clamps, chillers, tower,
compressed air, grinder, packing, building.

## D-006 Water, cooling tower and gas (2026-12-31)

- **Water**: 23,368 thousand gallons / 2.5 billion = 35.4 L per 1,000 preforms, 1.51 kg/kg (SRC-1).
  All of it is taken as cooling tower make-up, 80 % evaporated and 20 % blown down (ASSUMED). The
  evaporation would carry off 2.9 MJ/kg, 85 % of the electricity and gas entering the site: possible,
  but high, so part of the water probably has other uses. The audit's figure for water disposal
  equals its cost in dollars, looks like an entry error and is not used; the real discharge is OPEN.
- **Gas**: 15,526 MMBtu / 2.5 billion = 6.55 MJ per 1,000 preforms, 0.279 MJ/kg, 5.02 g/kg as
  methane. The audit does not say what burns it (space heating is likely in Michigan). It is burnt
  completely with 3 vol% oxygen in the flue gas (ASSUMED), 13.8 g of CO2 per kg.
- SRC-1's entry of 1 MMBtu of "other gas" looks like a placeholder and is left out.

## D-007 Packaging, colourant and other materials (2026-12-31)

- **Packaging**: 0.21 kg per 1,000 preforms is the share of boxes and cages used up per trip, mostly
  metal cages (SRC-2 p. 15, as recorded in the brief), 8.9 g/kg. Linked as drawn steel wire,
  ASSUMED to be all steel.
- **Colourant**: the dose is confidential at the maker of the 23.5 g preform (as recorded in the
  brief). **Cut off** at an ASSUMED 1 g/kg, below the 1 % rule of the system model, with no metal
  pigment assumed. Add it before using the data for a coloured preform.
- **Hydraulic oil, refrigerant, water treatment chemicals, desiccant**: no open figure read, not
  quantified (OPEN). Refrigerant leaks can matter for climate even in small amounts.

## D-008 Least heat of drying and melting (2026-12-31)

`scripts/balance.py` adds up what the PET must take up, per kg of preforms:

| step | kJ/kg |
|---|---|
| warm the PET from 25 to 160 C, 1.62 kJ/(kg K) from SRC-7 | 227.8 |
| warm and evaporate the moisture | 6.7 |
| warm to the melting point, 246 C | 145.1 |
| melt 40 % crystallinity (SRC-3), 140 kJ per kg of crystal (SRC-8) | 58.3 |
| warm the melt to 280 C, 2.0 kJ/(kg K) ASSUMED | 70.8 |
| total | 508.8 = 0.141 kWh/kg |

This lower bound is 15.9 % of the audited electricity, so the audited figure is physically possible.
It is not a prediction: heat losses, dryer regeneration, screw and clamp drives and cooling come on
top. SRC-7 gives 0.21 to 0.24 kWh/kg for heating **and** cooling the PET, which is consistent.

## D-009 Inventory and links (2026-12-31)

- One product, no allocation. System model cut-off (`docs/system-model.md`).
- Chips link to `pet-1` by product (`product:PET`, bottle grade), kg for kg as delivered: the 0.25 %
  of moisture is counted as resin, a slight overcount. pet-1 is a European design while the site is in
  the US.
- Waste and fines are recyclable and cut off at the point of recovery, no credit. Blowdown goes to
  wastewater treatment (ASSUMED). Water and gas use the shared entries by mass.
- The burners' NOx, CO, CH4 and N2O are screening estimates for small boilers (SRC-11). NOx and CO
  have no climate factor and show as gaps in `lca/gaps.csv`.
- `emission:PET` is 0 kg: core lists every component of a separator's outlet, so the dryer vapour
  carries PET as a declared zero. The Atlas build has no elementary flow for it, reports it as a
  mapping gap and marks the process preliminary. The gap holds no missing burden.
- Not estimated (OPEN): acetaldehyde, PET dust, refrigerant leaks. No plant construction.
- The product is its own registry entry, `pet-bottle-preform`: as a grade of
  `polyethylene-terephthalate` it could be offered to consumers of PET resin.

## D-010 Comparison with other figures (2026-12-31)

| figure | kWh/kg | what it covers |
|---|---|---|
| this design | 0.889 electricity, 0.279 MJ/kg gas | whole site, at the ASSUMED weight |
| SRC-7 | 0.42 to 0.50 | a modern injection system, without the building |
| SRC-6 | 0.55 | drying and melting only |
| SRC-9 | 0.52 at 23.5 g (12.2 kWh per 1,000) | whole site, preforms and bottles counted together |
| open activity `plastic-injection-moulded-part` | 1.485 electricity, 3.563 MJ/kg gas heat | PP and HDPE parts, US DOE 2017 study with 2010 data, ASSUMED 60/40 split |

The benchmark in `benchmarks/polymers.yaml` uses SRC-7, which the design's total does not. The
design is 78 % above its upper end. A whole site needs more than its moulding system, but how
much is not known, and the ASSUMED weight could explain all of it: at 44.1 g the same site is inside
the range.

This design uses 40 % less electricity and about 92 % less gas heat than the open activity. The two
are not alternatives. That one is an average of general PP and HDPE parts with an ASSUMED split of
fuel and power. This one is one high-volume PET product on dedicated machines, metered. Neither
validates the other, so both stay, and neither was fitted to the other.

No open source with a plant's PET use per kg of preforms was found; the benchmark says so
(`no_open_reference`). SRC-4's 4 % is a design input here and cannot also be the check.

## Hazards (concept level)

- Hot surfaces and melt at 280 C; purging can spray melt. Wet or degraded PET builds up gas in the
  barrel.
- Clamping units and robots: guarding and lock-out.
- PET fines and grinder dust are combustible; explosion data were not read (OPEN).
- Acetaldehyde from the melt: hall ventilation, not estimated.
- Refrigerant, compressed air and natural gas as in any factory.

No HAZOP and no P&ID exist at this stage.

## Core limits

- **L-1** No property package of core covers semicrystalline PET and its melt, so
  `cheme process simulate` was not run and the enthalpies come from the script.
- **L-2** A design specification cannot vary a separator's recovery, so the dryer's recovery is set by
  hand to reach 20 ppm.

## Calculation maturity

`checks/maturity.json` (written by `cheme maturity --write`) records the level **none**: core's first
level asks for feed flows and compositions given with a source, and here the feed flows are results
and the compositions ASSUMED. The design maturity stays `concept`, unreviewed.

## Open inputs

1. The average weight of the audited plant's preforms: it decides every figure per kg.
2. A second metered preform plant with a known mass output.
3. Measured reject, purge and fines shares.
4. Use of the gas and the water on the audited site; real water discharge.
5. The SRC-2 declaration read by a person: packaging, rejects, material for recycling.
6. Colourant, oil, refrigerant and desiccant; dust and acetaldehyde to air.

## Commands

`cheme process propagate --fill`, `cheme run scripts/balance.py`, `cheme process build`,
`cheme assess lca --write`, `cheme validate`.
