# Ferronickel from laterite by rotary kiln and electric furnace

[Issue #1623](https://github.com/ChemE-as-Code/process-library/issues/1623) · P3 · Defined brief for review. No process ID selected. Calculation maturity and review remain unassessed.

## Product and boundary

Choose **molten crude ferronickel at the furnace tap, 25 wt% Ni (ASSUMED)**.
This gate isolates the effect of furnace reduction on alloy grade before any
iron oxidation or metal losses in refining. Report per tonne of contained Ni
at tap, equivalent to 4 t of crude alloy. The case is site-neutral. Annual
capacity, location, power mix and delivery temperature remain open.

The coverage and chemical registries contain no matching laterite-to-ferronickel
route. Among the issues identified in #1623, keep primary nickel and conversion
to matte with #786, cross-reference ferroalloys (#982), and treat stainless
steel (#1159) as the downstream consumer. Confirm the scope of #1194 before
opening any child issue.

1. Receive dried, blended saprolitic laterite and solid carbonaceous reductant.
   Exclude mining, blending and initial drying. Meter kiln fuel and combustion
   air separately from reductant. Remove remaining water and partially reduce
   the solids in a rotary kiln.
2. Transfer hot calcine to an electric smelting furnace. Supply power and
   electrode paste or prebaked electrodes. Complete reduction to the target
   split, settle molten metal and slag, and tap separately. Include slag
   granulation, cooling water and gas cleaning.
3. Export crude metal, granulated slag as waste, separate kiln and furnace
   off-gases, collected dust and any water purge. Quantify dust return before
   crediting recycle. Take no slag or separate cobalt credit.

Ladle desulfurisation with flux, oxygen blowing, refining slag and converter
gas handling, and casting ingots or granulating metal all sit downstream.
A refined product would require those operations and limits on S, C, Si and P.

## Route choice and evidence

- **Rotary kiln–electric furnace (RKEF).** The [2026 review, Applied Sciences
  16(9), article 4478](https://doi.org/10.3390/app16094478), subsection
  “Rotary Kiln–Electric Furnace (RKEF) Process” (read), supports industrial
  use for saprolite. Its kiln range of 800–1000 °C, smelting above 1500 °C
  and overall Ni recovery of 85–93% are screening benchmarks. The recovery
  boundary may differ from the tap basis here.
- **Ferrosilicon ladle reduction.** [US3854936A (1974)](https://patents.google.com/patent/US3854936A/en),
  Description, Background of the Invention, carbon and Ugine comparisons
  (read), describes mixing molten material with FeSi in ladles. Selective
  reduction can raise Ni grade, but purchased FeSi adds iron to the balance
  and silicon oxidation adds silica to slag. Historical evidence only.
- **Shaft furnace before electric melting.** The issue describes selective
  prereduction with naphtha-derived gas. This would require gas generation,
  gas–solid contact and control of residual reducing gas. Industrial operating
  data and a comparable assay remain unverified.

[Ullmann, Nickel](https://doi.org/10.1002/14356007.a17_157), original edition,
§7.1 p. 77, §§8.1–8.2 pp. 79–84 and §8.4 pp. 86–87, is indexed through
#1623 only. Article not accessed here. No values used. Use the open references
for attributed facts only. No rights to republish source material assumed.

## Two-element check

**ASSUMED** per 100 t dry ore solids, 2 wt% elemental Ni and 15 wt% total Fe.
Assign 10% of incoming Ni to slag (a loss fraction, not a slag assay).
Approximate metal as binary Fe–Ni and neglect net Ni and Fe in dust, other
inputs and gas. All masses below are tonnes of element unless labelled alloy.

| Element | Ore | Tapped metal | Slag by difference |
| --- | ---: | ---: | ---: |
| Ni | 100 × 0.02 = 2 | 2 × 0.90 = 1.8 | 2 − 1.8 = 0.2 |
| Fe | 100 × 0.15 = 15 | 1.8 / 0.25 − 1.8 = 5.4 | 15 − 5.4 = 9.6 |

The tap yields 7.2 t alloy. Iron recovery is 5.4 / 15 = 36%.
Divide each mass by 1.8 for the reporting basis, giving 55.56 t dry ore
per tonne of tapped Ni. Total slag mass and slag Ni concentration require
the gangue and oxygen balances.

More available carbon generally lowers residual oxidised Ni in slag while
reducing more FeO. Once Ni recovery approaches its limit, extra metallic Fe
dilutes the alloy. Cutting carbon to raise grade risks more Ni loss. The
calculated Fe split is therefore a test for a smelting model, not an
independent control setting. Check entrained metal separately from oxide loss.

## Next deliverable and limits

Prepare a block flow diagram with a stream register after finding a current
plant campaign with paired dry ore, calcine, metal, dust and slag analyses.
Request moisture, bound water, Fe oxidation state, MgO, SiO₂, Al₂O₃, Co,
Cr, reductant fixed carbon and ash. Reconcile the grade and recoveries against
that campaign before attempting a balanced flowsheet.

For each tonne of contained Ni tapped, evidence is still needed for electricity
(kWh by furnace and auxiliaries), kiln fuel (GJ lower heating value) and
electrode consumption (kg by type). Also obtain reductant rate, cooling and
granulation water demand and any steam imports or heat recovery.

Use `processes/ferromolybdenum-1/` as a precedent for documenting alloy
reduction alternatives and `processes/iron-steel-1/` for separating hot metal,
slag, gas and furnace energy accounts. Neither supplies laterite furnace data.
Check reusable solids handling and gas cleaning blocks. Resolve kiln residence
time, pressure, submerged-arc bath configuration and slag liquidus versus
MgO/SiO₂ before selecting equipment. Start with NiO + CO → Ni + CO₂,
FeO + CO → Fe + CO₂ and C + CO₂ → 2 CO as idealised bookkeeping reactions.
Obtain mineral decomposition kinetics and validated metal–slag activity data
for a multiphase equilibrium check. No catalyst assumed.

Review CO exposure, dust capture, molten material contact with water and
refractory attack by low-melting slag. Materials selection, independent review
and tracker acceptance remain open. No plant design or 3D work is authorised.
