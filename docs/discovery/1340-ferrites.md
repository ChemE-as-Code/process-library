# Ferrites for dry-pressed NiZn toroidal cores

[Issue #1340](https://github.com/ChemE-as-Code/process-library/issues/1340) ·
[Tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · **P3**.
No process ID reserved. Calculation maturity and review **not assessed**.

## Route screen

The issue indexes [Kirk-Othmer, Ferrites](https://doi.org/10.1002/0471238961)
(chapter edition, DOI and sections **OPEN**) and points to
[Ullmann, Magnetic Materials](https://doi.org/10.1002/14356007.a16_001),
original edition §§4.1.4 and 5.1.4 for hard and soft ceramics respectively.
These are scope pointers only. The independent
[soft ferrite users’ guide](https://www.magneticsgroup.com/wp-content/uploads/2019/08/MMPA-Users-Guide-ex-coverappendix.pdf)
(manufacturing discussion from powder preparation through “Sintering”, including Fig. 4)
describes the oxide route and identifies dry pressing as common practice.

| Route | Commercial evidence | Decision |
| --- | --- | --- |
| Soft NiZn, ceramic oxides, dry pressing | Fair-Rite sells the core below. Factory route and annual output **OPEN**. | Select for a defined part and direct oxide balance. |
| Soft MnZn, ceramic oxides, dry pressing | Guide Fig. 4 describes the firing cycle. Plant scale **OPEN**. | Defer pending oxygen control and cooling data. |
| Wet pressing of soft ferrite slurry | Commercial scale for this toroid **OPEN**. | Defer pending cake moisture and tooling data. Wet milling can precede either forming method. |
| Hard Sr/Ba hexaferrite, wet or dry pressing | [Magnetic materials](1075-magnetic-materials.md) documents industrial Sr magnet production and selects wet pressing. Dry route and Ba throughput **OPEN**. | Keep permanent magnets there. |
| Co-precipitation from dissolved salts | Commercial core output via this precursor **OPEN**. | Separate study requiring precipitation yield, washing and salt disposal. |

## Saleable grade and boundary

Count **1 kg of accepted bare sintered NiZn toroids** at the factory gate
(chosen functional unit). Target [Fair-Rite 43 material](https://fair-rite.com/wp-content/uploads/2015/04/Fair-Rite_43_Material.pdf)
(p. 1, material description) and [part 5943003801](https://fair-rite.com/printer_friendly_datasheet.php?part=5943003801)
(description, dimensions and electrical specifications). Check dimensions and inductance
factor at the specified 10 kHz. Equivalence of the trial recipe to this grade is **OPEN**.

Purchase ceramic-grade Fe₂O₃, NiO and ZnO. Blend dry, calcine, wet mill with
water, add binder, spray dry, die press, burn out binder, sinter, cool,
grind to tolerance where necessary and inspect. Include electricity, air,
dust capture and waste collection. Exclude oxide production, coating, winding
and device assembly. Compare [PZT powder](983-pzt-powder.md) for the powder
stage only. Screen potential upstream suppliers `ferric-chloride-1` and
`iron-ore-pellets-1` via [iron compounds](1053-iron-compounds.md) and
[red iron oxide pigment](1208-red-iron-oxide-pigment.md). Both require
conversion or purification and qualification for trace metals and particle size.

## Screening balance

Use a **100 kg oxide batch** (**ASSUMED**). All recipe, yield and utility
inputs below are **ASSUMED** for arithmetic screening. No vendor formulation
or plant consumption is inferred.

- Target 0.5 NiO + 0.5 ZnO + Fe₂O₃ → Ni₀.₅Zn₀.₅Fe₂O₄.
  Adopt rounded molar masses of 74.70, 81.38 and 159.69 kg/kmol respectively.
  The charge per kmol is 37.35 + 40.69 + 159.69 = 237.73 kg.
  Multiplying each term by 100/237.73 gives 15.71 kg NiO, 17.12 kg ZnO
  and 67.17 kg Fe₂O₃. Pure dry oxides give zero stoichiometric calcination
  loss. Moisture, zinc volatilisation and dust losses remain **OPEN**.
- Evaporate all 50 kg milling water in the dryer. Add 1.62 kg dry starch
  before drying. For complete burnout, C₆H₁₀O₅ + 6 O₂ → 6 CO₂ + 5 H₂O.
  Using rounded atomic masses C 12, H 1 and O 16, multiply
  162 + 192 = 264 + 90 by 0.01 to obtain kg per batch.
  Count only consumed oxygen from air. Unchanged gas cancels.
- At 15% isotropic linear shrinkage, fired volume is 0.85³ = 61.4% of
  green volume. Fired mass remains 100 kg after binder removal.
  Dry grinding removes 2% of fired solids, leaving 98 kg accepted.
  Collect 2 kg fines as waste. Assume no rejects, recycle or saleable co-product.
- Closure in kg is 100 + 50 + 1.62 + 1.92 = 98 + 2 + 50 + 2.64 + 0.90
  = 153.54. Divide every stream by 98 for the functional unit.
- For electric firing assume average loaded draws including losses of
  20 kW for 4 h calcination and 30 kW for 8 h sintering including burnout,
  each serving one batch. Electricity is (80 + 240)/98 = **3.27 kWh/kg**
  accepted. Milling, drying, pressing, finishing and auxiliaries are additional
  and **OPEN**.

## Priority

Keep **P3** until a producer confirms the route and throughput for a qualified
grade. Obtain oxide assays and additives, kiln atmosphere profiles, metered
cycle energy at known loading, dimensional and magnetic acceptance yields,
and separate returns of green scrap and fired rejects before ranking.
