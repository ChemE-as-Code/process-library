# Sulfur recovery by the modified Claus process

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A concept-stage continuous sulfur recovery unit (SRU) for 100 t/d of liquid sulfur from refinery
amine acid gas: the modified Claus process with two catalytic Claus stages and a selective
oxidation tail gas stage of the SuperClaus type, and a thermal incinerator. The flowsheet's
material balance is solved by cheme-as-code, the energy flows come from core and a balance script,
and the LCI is generated from the flowsheet. Needs cheme-as-code 1.13.0.

Until December 2026 this folder held a Tier 1 inventory written by hand from the REF BREF's
utility ranges, with an H2S-only feed. The route category is unchanged; the old dataset is in the
git history (DESIGN.md D-012).

## The process

- **Acid gas.** The REF BREF's typical refinery acid gas (90 % H2S, 9.5 % CO2, 0.5 % hydrocarbons,
  dry), saturated with water at the amine regenerator: 1.27 t per t of sulfur (1.079 t H2S).
- **Thermal stage (F-101, E-100, E-101).** The acid gas burns with substoichiometric air: the
  hydrocarbons burn, 31.9 % of the H2S burns to SO2, and in the furnace (about 1600 K) H2S and SO2
  react to sulfur. The waste heat boiler raises 4500 kPa(a) steam; the first condenser recovers
  67.1 % of the sulfur (AP-42 and Lagas et al.: 65 to 70 %).
- **Two Claus stages (H-201, R-201, E-201; H-202, R-202, E-202).** Reheated with HP steam to 513 and
  483 K, converted over activated alumina, condensed at 433 K, raising LP steam. The furnace air
  holds 1.5 vol% H2S in the gas after the second stage (SuperClaus operation with excess H2S,
  0.8 to 3.0 vol%), so the SO2 runs out: 95.2 % recovered after both stages.
- **Selective oxidation (K-301, H-301, R-301, E-301).** Air is added, and an iron and chromium oxide
  catalyst turns most of the H2S directly into sulfur. Its yield is set so that the whole unit
  recovers 98.5 %, the REF BREF's median for this tail gas category.
- **Incinerator (F-401).** Everything left burns to SO2 at 973 K on natural gas (56.5 kg/t) and
  leaves by the stack: 30.4 kg SO2 per t of sulfur.
- **Sulfur.** The four condensers' sulfur runs to the pit and is pumped to storage.

## How it is built

| | file |
|---|---|
| flowsheet, 5 blocks and 19 steps, four design specifications | `process/flowsheet.yaml`, `process/materials.yaml`, `process/reactions.yaml` |
| BFD and PFD (generated) | `process/BFD.xml`, `process/PFD.xml` |
| duties, adiabatic temperatures, the incinerator's fuel, the energy closure | `scripts/balance.py` (balance-output contract) |
| exergies for the allocation | `scripts/allocation_exergy.py` |
| equipment list | `equipment/equipment-list.yaml` |
| decisions, sources, core limits | `DESIGN.md` |
| LCI | `lca/lca.yaml`, `lca/dataset.yaml` (generated) |

## Key numbers per t of sulfur

| | |
|---|---|
| sulfur recovery | 98.5 % (thermal 67.1 %, after the Claus stages 95.2 %) |
| acid gas | 1269 kg (1079 kg H2S), free (below) |
| air | 3737 kg |
| natural gas (incinerator) | 56.5 kg, 2.82 GJ LHV |
| electricity | 45.2 kWh |
| HP steam exported | 1278 kWh (1.95 t at 4500 kPa(a)) |
| LP steam exported | 610 kWh (0.95 t at 450 kPa(a)) |
| SO2 to air | 30.4 kg |
| CO2 to air | 317 kg (155 kg from the natural gas, 147 kg the acid gas's own) |
| NOx, CO, hydrocarbons | 0.11, 0.65, 0.02 kg (US EPA AP-42 factors) |

## Functional unit and allocation

The unit treats an acid gas and makes sulfur and steam. Under the library's cut-off model, a
residue sent to material recovery leaves its producer without burden, and whoever recovers it
carries the recovery (docs/system-model.md section 3), as `waste-incineration-1` takes its waste
free. So the acid gas enters free, the refineries' H2S outputs (`hydrotreating-1`,
`hydrocracking-1`) go to the cut-off exclusion `acid-gas-to-sulfur-recovery`, and the products
are 1 kg of liquid sulfur (the functional unit) and the exported steam. The burdens are shared by
exergy: sulfur 88.3 %, HP steam 8.7 %, LP steam 2.9 % (DESIGN.md D-010). The steam's shares are an
upper bound: with the BREF's 1.75 t/t of steam instead of the model's 2.91 t/t the sulfur would
carry 92.6 %, so its burden here is about 5 % low. The acid gas's own CO2 (147 of the 317 kg/t)
is on the sulfur too. The cut-off placement is an open maintainer decision. `sulfuric-acid-1` and
`thionyl-chloride-1` take their sulfur from this unit in the Atlas LCI.

## What is weak

- **The stage conversions are set, not predicted.** No Claus equilibrium with S2, S6 and S8, COS
  and CS2 (DESIGN.md L-1, L-4). The selective oxidation's 72 % yield is a lumped operating figure
  that carries the losses the model leaves out; the catalyst's vendor paper reports more than
  90 % for fresh catalyst.
- **No sour water stripper gas.** A refinery SRU usually burns the SWS gas's ammonia too.
- **The steam is an upper view.** No heat losses, all condensers raise 450 kPa(a) steam, the pit's
  and the lines' steam not subtracted: 2.9 t/t exported against the BREF's 1.5 to 2.0 t/t produced.
- **The fuel is high, the electricity low** against the BREF's typical utilities: the incinerator
  at 973 K without heat recovery takes 2.8 GJ/t (BREF 1.0 to 1.6 GJ/t, but its annex calls 4 % of the
  acid gas typical, the model's 4.45 %); only the blowers and the sulfur pump are counted (45 kWh/t
  against 60 to 75).
- The furnace is three lumped steps with fictitious intermediate temperatures (L-2); the
  converters' margins to the sulfur dew point are not checked.

## Benchmarks

`benchmarks/sulfuric-acid.yaml` has five KPIs, all outside their reference and explained:
recovery (AP-42's 99 to 99.9 % for US plants with tail gas treatment; the BREF's 95.5 to 99.3 % for
the category as a second, not independent, reference), electricity, steam and fuel (the BREF's
typical utilities, now independent of the dataset), and NOx (one BREF site).

## Not counted yet

Catalyst make-up, the knock-out drum's water, boiler blowdown, the pit's and lines' steam, the
feed water pumps, COS and CS2 (counted as SO2), the pit vent, particulates, fugitive H2S. The full
lists are in `lca/lca.yaml`.
