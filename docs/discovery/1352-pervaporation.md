# Pervaporation for ethanol dehydration

[Candidate #1352](https://github.com/ChemE-as-Code/process-library/issues/1352) ·
[Coverage #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
[Parent #306](https://github.com/ChemE-as-Code/process-library/issues/306) · P3 ·
**Unreviewed. Calculation maturity is not assessed.**

Select dehydration of condensed ethanol rectificate through a water-selective
NaA zeolite membrane. [A, Introduction] reports commercial use of NaA
membranes to dehydrate biomass-derived ethanol. This secondary statement
leaves the specific plant, site and throughput **OPEN**.
The performance anchor is a laboratory measurement [A].

## Service and battery limits

**ASSUMED** basis: deliver 1 t of liquid retentate per hour at a minimum of
99.5 wt% ethanol, before denaturing. Count utilities per tonne delivered.
Use the test composition and temperature of 90 wt% ethanol at 348 K
[A, Table 2]. The design feed pressure of 2 bar absolute is **ASSUMED**.
The test used an atmospheric-pressure feed and a helium sweep on the
permeate side at below 1 kPa [A, §2.3].
Keep the feed side liquid, reheat between
banks and collect permeate as vapour under vacuum. Condense and pump it
back to the upstream rectifier for ethanol recovery. Include circulation,
heaters, condenser, vacuum system and condensate pump. Exclude rectification,
product storage and membrane manufacture.

Choose pervaporation for an existing liquid draw because only the permeating
fraction needs to evaporate. Vapour permeation would require boiling the feed
here and deserves preference for evaluation on a hot overhead vapour line.
Vapour-phase molecular sieves likewise suit that line but require cyclic bed
regeneration and handling of wet regenerant. Entrainer distillation can break
the azeotrope at the expense of another chemical inventory, recovery loop and
product contamination check. No utility or cost advantage over an integrated
column and sieve train has been established.

## Single-pass balance

[A, Table 2] gives total flux 3.82 kg/(m² h) and water/ethanol separation
factor α = 73,800 at 10 wt% water and 348 K. **ASSUMED** differential
crossflow with constant α, complete condensate recovery and no vent losses.
Let W and E be local liquid water and ethanol rates in kg/h. The instantaneous
permeate water/ethanol mass ratio is αW/E. Thus dE/dW = E/(αW).
Integrating backwards from the product at the specification limit gives
E = 995 (W/5)^(1/α). Solve with inlet E = 9W.

All rates below are *calculated* in kg/h, rounded after subtraction.

| Stream | Ethanol | Water | Total | Ethanol wt% | Water wt% |
| --- | ---: | ---: | ---: | ---: | ---: |
| Rectificate | 995.041744 | 110.560194 | 1105.601938 | 90 | 10 |
| Retentate | 995.000000 | 5.000000 | 1000.000000 | 99.5 | 0.5 |
| Combined permeate | 0.041744 | 105.560194 | 105.601938 | 0.03953 | 99.96047 |

*Calculated* closure: 995 + 0.041744 kg/h ethanol and 5 + 105.560194 kg/h
water recover the feed components, and 1000 + 105.601938 = 1105.601938 kg/h.
The combined permeate purity (99.96 wt% water, 0.04 wt% ethanol) and
single-pass ethanol loss (about 42 g/t product) are **best-case estimates**
assuming α stays at 73,800 down to 0.5 wt% water.
Net loss after rectifier
recovery is **OPEN**. The displayed precision serves balance checks only.

For a different solvent, N-methyl-2-pyrrolidone (NMP), [A, §3.3] reports
a water/NMP separation factor of only 4–10 at 0.6 wt% water, much lower
than at 10 wt% water. This illustrates the risk of extrapolating inlet
selectivity. The NMP values do not establish dry-end α for ethanol.

## Area and utilities

The measured inlet flux reflects the sub-1 kPa vacuum and helium sweep.
Confirm the permeate water partial pressure achievable at plant scale
before applying that flux.

At constant inlet flux the *calculated* area would be 105.602/3.82 =
27.6 m². Water activity falls along the module and evaporation cools the
liquid. Both reduce the water vapour pressure driving force. For a screening
sensitivity **ASSUME** ideal reheating, negligible downstream water pressure
and water flux proportional to liquid water mass fraction x = W/(W + E).

- *Calculated* inlet water flux J = 3.82 α/(α + 9) = 3.8195 kg/(m² h).
  Local water flux Jx/0.10 falls to 0.191 kg/(m² h) at the product end.
- *Calculated* area by integrating dW divided by local water flux from
  product to feed is 0.10 (ΔW + αΔE)/J = **83.4 m²**, where each Δ is
  feed minus product. This follows by substituting E/W dW = α dE.
  Finite permeate pressure could eliminate the driving force before the
  target is reached. Module area allowance and membrane life are **OPEN**.

**ASSUMED** rounded latent heats of water and ethanol are respectively
2.32 and 0.85 MJ/kg, neglecting mixing and sensible effects. Vaporisation
takes *calculated* 105.560194 × 2.32 + 0.041744 × 0.85 ≈ **245 MJ/t**.
Restoring the inlet temperature after each bank including final trim supplies
that same 245 MJ/t in the isothermal approximation. Count it once. The split
between interstage heaters and trim is **OPEN** pending bank temperature drops.
Permeate condensation rejects approximately 245 MJ/t (*calculated* with the
same latent heats). At the test vacuum, helium dilution further lowers
the water partial pressure and hence the dew point. Condenser coolant
temperature remains **OPEN** pending the selected vacuum, sweep rate
and temperature approach. Refrigeration power and vacuum electricity
are **OPEN** pending achievable suction pressure, air leakage,
uncondensed vapour load and pump efficiency.

## Overlap and decision

The existing DESIGN.md records place this service at the molecular sieve
step of `bioethanol-1` (D-007) and `ethanol-1` (D-005). Check draw state,
composition and recycle before substitution. `isopropanol-1` uses cyclohexane
for dehydration in azeotropic column C-301 and its decanter (D-007).
D-006 covers crude column C-101.

[Brief #1081](1081-organic-vapor-membranes.md) recovers hydrocarbons from
purge gas. The scope of [#1349](https://github.com/ChemE-as-Code/process-library/issues/1349)
runs from polymer feed to finished hollow fiber. That manufacturing step
is outside this service. The public issue description supplies this comparison
because there is no local brief yet.

**Keep P3.** The liquid service has a distinct use case, but dry-end flux
and selectivity are both unverified. Flux determines area and selectivity
governs ethanol loss and permeate purity. Before opening a folder, obtain a
plant reference and throughput, actual trace contaminants and product
acceptance criteria, flux and selectivity curves through the target at
attainable vacuum, fouling and replacement history, bank hydraulics and
heat balances. Close the condenser, vacuum vent and rectifier recycle
balances and compare utilities against the host sieve system.

## Source register

[A] Hasegawa et al., [NaA membrane dehydration experiments](https://doi.org/10.3390/membranes11050347),
Introduction (commercial use), §2.3 (pressures and helium sweep), Table 2
(ethanol flux and separation factor) and §3.3 (NMP–water selectivity).
The Kirk-Othmer title is a discovery lead only.
