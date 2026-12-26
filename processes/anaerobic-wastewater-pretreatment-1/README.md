# High-rate anaerobic pretreatment of industrial wastewater (UASB)

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A concept-stage treatment plant for 3000 m3/d (ASSUMED) of concentrated, mainly soluble organic
wastewater, on the influent measured at one brewery (process-library#1463). It is a pretreatment:
the effluent still carries 1.12 kg COD per m3 and needs aerobic polishing.

## What it is

The wastewater is equalised and partly acidified (6 h), dosed with caustic soda and urea, heated
from 27.9 to 35 C and treated in two upflow anaerobic sludge blanket (UASB) reactors with granular
sludge. The biogas passes an iron hydroxide bed; a boiler burns what the plant's heat needs, an
enclosed flare the rest. No biogas, steam or power is exported.

| design case | |
|---|---|
| influent | COD 5.34 kg/m3 (3.90 soluble), 27.9 C, 125 m3/h |
| COD removal | 79 % (measured at the same brewery's full-scale reactor), 527 kg COD/h |
| reactors | 2 x 750 m3, 12 h, 10.7 kg COD/(m3 d), upflow velocity 0.58 m/h |
| methane formed | 0.235 kg per kg COD removed (limit 0.25); 0.32 Nm3/kg in the biogas (limit 0.35) |
| biogas | 270 Nm3/h dry, 63 % CH4: 69 % to the boiler, 26 % flared, 5 % leaked |
| excess sludge | 20.9 kg VSS/h |

| per m3 of wastewater | amount |
|---|---|
| electricity | 0.173 kWh (ASSUMED heads and efficiencies) |
| sodium hydroxide, without water | 0.71 kg, an upper estimate (see below) |
| urea; iron hydroxide | 18 g; 23 g |
| CH4 to air, biogenic | 77 g: leakage 49, dissolved 17, boiler 7, flare 5 |
| CO2 to air, biogenic | 4.5 kg |
| effluent to polishing | 991 kg of water, 1.12 kg COD |

Divide by 4.22 for amounts per kg of COD removed.

## Read this before using a number

- **Methane is an upper value.** Whatever COD is removed and does not become sludge, sulfide or
  dissolved methane is counted as methane. The one full-scale brewery UASB plant with an open
  figure reports 0.14 to 0.16 m3 per kg COD removed, half of this design. Below about 0.23 Nm3/kg
  the biogas would no longer heat the feed and the plant would need bought fuel (DESIGN.md D-004,
  D-009).
- **Heat hangs on the influent temperature.** Below about 25.5 C the biogas does not cover the
  heat, even at the design yield. No heat is recovered from the effluent (D-009).
- **Caustic soda depends on the influent's alkalinity.** The design takes the lowest value measured
  (500 g CaCO3/m3). The dose is zero from about 1.7 kg CaCO3/m3, and the mean measured was 2.45
  (D-005).
- **Leakage is not measured.** 5 % is the IPCC 2006 default for digesters, range 0 to 10 % (D-007).
- **Polishing is understated.** The effluent links to `utility-wwtp`, whose influent is about 2.9
  times weaker in COD (D-010).
- Hazards: hydrogen sulfide (0.2 % in the raw biogas, toxic), flammable biogas, confined spaces,
  caustic soda, a spent iron bed that can self-heat in air. No HAZOP yet (D-008).

## How it is built

- `process/flowsheet.yaml`, `process/reactions.yaml`, `process/materials.yaml`: the flowsheet, solved
  by `cheme process propagate`; BFD and PFD by `cheme process build`.
- `scripts/balance.py`: influent, COD equivalents, conversions, gas-liquid split, doses, heat, power
  and reactor size (`cheme run scripts/balance.py`).
- `scripts/write_dataset.py`: writes `lca/datasets/anaerobic-pretreatment-uasb-per-m3.yaml` from the
  flowsheet (`--check` compares). Core's `cheme assess lca` cannot take a treatment service as its
  functional unit, so there is no `lca/lca.yaml` (DESIGN.md L-2).
- `DESIGN.md`: sources, decisions, limits and open questions.

## Linking

The reference flow is `product:high-cod-wastewater`, kg (1 m3 = 1000 kg), with its own registry slug.
It is deliberately not `wastewater`: the plants that send wastewater to `utility-wwtp` keep that
link. A plant with a similar effluent links this dataset in its own `lca/mappings.yaml`.

```sh
cheme validate
cheme run scripts/balance.py
cheme process propagate --check
cheme run scripts/write_dataset.py --check
```
