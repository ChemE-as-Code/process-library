# Fluid catalytic cracking of vacuum gas oil

> **AI-generated research output, not engineering advice.** This design was produced by AI coding
> agents (Claude Code) under human direction and is checked by automated tools; it has had
> no independent human review. It is not approved for construction, operation, procurement or
> safety decisions and comes with no warranty. Check the design maturity and review status in
> `process.yaml` before relying on any number.

A concept-stage (Tier 2) FCC unit for 2.0 Mt/a of Johan Sverdrup vacuum gas oil (375 to 565 degC,
1.00 wt% S), with a single-stage regenerator in full combustion, the mode the REF BREF calls typical
for vacuum distillate feeds (section 2.5). FCC is continuous: the catalyst circulates between riser
and regenerator and is regenerated all the time.

## How it works

The feed is preheated against the main fractionator's pumparounds and atomised with steam into the
riser, where hot regenerated catalyst vaporises it and cracks it at 525 degC. The catalyst is
separated, steam-stripped and burns its coke off with air in the regenerator at 715 degC. **That
burn is the unit's heat source**: the circulating catalyst carries it back to the riser, where it
vaporises the feed and drives the endothermic cracking. The CO-free flue gas raises HP steam in a
waste heat boiler. The vapours go to the main fractionator (LCO side draw, slurry bottoms with a
steam generator) and its overhead through the wet gas compressor to the gas plant: dry gas, the
olefinic C3/C4 cut and stabilised gasoline.

| file | what |
|---|---|
| `process/flowsheet.yaml`, `process/materials.yaml`, `process/reactions.yaml` | the flowsheet, its surrogate components and reactions; BFD and PFD generated from them |
| `scripts/yields.py` | derives the feed lumps and the lumped cracking reaction from the sources |
| `scripts/balance.py` | the reactor-regenerator heat balance and every duty and power (balance-output contract) |
| `lca/lca.yaml`, `lca/dataset.yaml` | the LCI study and the dataset generated from the flowsheet |
| `DESIGN.md` | every decision, source and assumption (D-001 to D-015), the core limits L-1 to L-5 |

## Key numbers (per t of fresh feed)

| | |
|---|---|
| gasoline / C3/C4 (propylene) / dry gas incl. H2S | 471.5 / 145.9 (33.4) / 49.3 kg |
| LCO / HCO and slurry / coke burnt | 206.0 / 78.4 / 49.0 kg |
| CO2 / SO2 from the regenerator | 167 / 1.0 kg (REF BREF: 160 to 220 kg CO2/t) |
| catalyst-to-oil, feed preheat | 6.9 kg/kg, 222 degC (REF BREF: 250 to 425 degC) |
| fuel / electricity | 0 MJ / 51.0 kWh (REF BREF: 120 to 2000 MJ, 8 to 50 kWh) |
| steam used / raised and exported | 60 kg / 243 kg (187 kWh) (REF BREF: 30 to 90 / 40 to 60 kg) |
| cooling water | 107 kWh, 5.4 m3 at 17 K (REF BREF: 5 to 20 m3) |

Allocation by energy over the five products and the exported steam: 48.7 % of the burdens to the
gasoline, 1.6 % to the steam.

## What is weak

- **The yields are one worked example** of published correlations (Jechura 2019, Gary et al.), for
  a lighter, more paraffinic feed (25 degAPI, Watson K 12.0) than this one (K 11.8). They do not
  move with conversion, catalyst-to-oil or temperature: the riser is one lumped yield reaction,
  not a kinetic model. No open plant yield set was found.
- **Surrogates.** Core takes no pseudocomponents (core#44), so the feed is five defined molecules
  and each cut a few; their formulas carry the hydrogen and sulfur, not the boiling curves. The
  feed's 12.5 wt% H, the dry gas composition and the gasoline's olefin share are ASSUMED.
- **The heat balance needs little preheat.** With the example's 4.9 wt% coke the feed needs only
  222 degC, below the BREF's 250 to 425 degC, so no fuel is fired; in a real unit the coke make would
  adjust. The fuel the BREF reports (120 to 2000 MJ/t) is a cut-off in the LCI.
- **Electricity is just above the BREF range and the steam export far above it**: an electric main
  air blower without an expander, and full heat recovery from the flue gas and the slurry. A unit
  with an expander or a steam-driven blower draws less power and raises less steam.
- **Sulfur**: the REF BREF's split (45 % H2S, 50 % liquids, 5 % coke) gives 1.0 kg SO2/t, inside its
  emission factors but with more sulfur in the coke than its table of refinery fuels lists. No SOx
  additive or scrubber. The H2S stays in the dry gas to the refinery's amine unit.
- NOx, CO, CH4 and N2O are factors per t of feed; the catalyst fines (0.040 kg/t) have no flow
  identity and stay an emission exclusion; the catalyst and its disposal are gaps.
- Not reviewed. The sources are EU units of 1997 to 2010 and a US textbook basis.

## Linking

The feed links the vacuum gas oil of `refinery-distillation-1` (`lca/mappings.yaml`). The products
carry the registry slugs `fcc-gasoline`, `liquefied-petroleum-gas`, `refinery-fuel-gas`,
`light-cycle-oil` and `heavy-cycle-oil`; the C3/C4 cut carries its composition (22.9 wt%
propylene) on the exchange. No library entry takes these grades: the propylene consumers link
`propylene-pdh-1` at chemical or polymer grade, which would need a C3 splitter here (DESIGN.md
D-014). The exported steam is a co-product, not a supply for other entries.
