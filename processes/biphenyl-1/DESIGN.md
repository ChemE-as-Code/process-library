# Design decisions for #1483

## D-001 Route and evidence

The coverage register has no dedicated biphenyl entry before rank 212.
The [HDA flowsheet](../hda-1/process/flowsheet.yaml) already delivers DIPHENYL.
Recovery from a real HDA residue would require its assay and a new interface
agreement with #302. Thermal benzene coupling instead allows both aromatic cuts
to be studied together. Its penalty is high circulation through a hot reactor.
Hydrodimerisation followed by dehydrogenation would require separate catalytic
and hydrogen balances. No cost or prevalence ranking is inferred.

Overlap review uses the supplied issue descriptions for #306, #174, #302,
#860 (utility records) and #851 (antifreeze), without live issue access.
Fluid formulation, hydrogenation, isolation by zone refining, residue recovery
and end use remain open. No child issues or project changes.

Open sources consulted 2026-12-24, facts only, no reproduced content.

- [US2702307A](https://patents.google.com/patent/US2702307A/en), description
  of condensate workup before the residence-time relation, discussion of
  Example X and tubular-reactor claim. Read these passages. They support
  thermal operation at 948–973 K, gas disengagement, successive distillations
  and recycle. The heavier residue is idealised here as terphenyls.
- [US1976468A](https://patentimages.storage.googleapis.com/00/b6/97/3191d71a3395fc/US1976468.pdf),
  opening prior-art discussion, indexed excerpt only. It points to electrically
  heated tubes in US1925784A. That earlier patent, GB953140A and AT218516B
  were not read. US3359340A was inaccessible. None supplies design values.
- [CDC/NIOSH Terphenyls](https://www.cdc.gov/niosh/chemicals/pel88/pell-pages/26140-60.html),
  indexed heading and identity lines read for CAS and formula only.
  No encyclopedia or licensed data used.

On 2026-12-26 we also read the US2702307A description immediately after
Example X and the preferred conditions before the claims. The authors
describe reuse of recovered benzene in a separate run. They report a
preferred 5% conversion to biphenyl per pass at 948 K and 5 s. On a
benzene-equivalent basis our corresponding figure is 2 × 4 / 100 = 8%.
The 11% below includes rings ending in higher aromatics. The patent
value cannot establish that split or validate continuous recycle.

## D-002 Material basis

All case inputs below are ASSUMED. Generic European site, 8000 h/a, 25-year
accounting life. Model btx-1 liquid benzene as pure at 300 K and 150 kPa(a).
The gas-phase tube operates at 960 K and 130 kPa(a) outlet without catalyst.
Ignore reversibility. Per 100 kmol/h charged, the two reactions in
[reactions.yaml](process/reactions.yaml) advance 5 and 1 kmol/h.
Thus 11% converts per pass, with benzene ring selectivities 8/11 and 3/11.
Complete benzene return gives 11 / (1 − 0.89) = 100 kmol/h circulating
and 100% overall conversion at the same net split. All gas leaves each pass,
including any inert traces (zero in this case). No gas recycle.

With nominal atomic masses C 12.011 and H 1.008, fresh 859.254 kg/h equals
616.848 biphenyl + 230.310 mixed isomers + 12.096 hydrogen. The unallocated
1.39298 kg/kg benzene includes 2 × 78.114 / 154.212 = 1.01307 for biphenyl
and 234.342 / 616.848 for the second cut. Other heavies, coke and losses
are excluded gaps. Actual treatment and decoking inventories are unknown.
Both hot liquids are ideal pure cuts by family at the condenser or bottoms
outlet. No saleable purity, isomer distribution or storage stability is verified.

## D-003 Heat and inventory

ASSUMED screening calculations, kJ, kg and hours. No heat recuperation.
Heat all 7811.4 kg/h from 345 to 960 K at effective sensible heat capacity
2 kJ/kg/K plus 400 kJ/kg vaporisation. Add 15000 kJ/kmol per coupling
(6 kmol/h total). At 80% efficiency the purge supplies 12.096 × 120000 ×
0.8 kJ/h absorbed. Q11 is the remaining 3239.27 kW. The off-gas terminal
marks the internal fuel header. It has no export, allocation or further credit.

For saturated liquid shortcuts use distillate mass × (1 + reflux ratio) ×
latent heat for both reboiler and condenser. C201 at 110 kPa(a) uses 1 and
400 kJ/kg, C202 at 10 kPa(a) uses 2 and 300 kJ/kg. Ignore feed conditioning,
subcooling and vacuum power. Hot oil supplies 1699.13 kW. Quench cooling
3500 kW approximates the charge enthalpy rise. Total cooling 5199.13 kW.
No rigorous enthalpy closure. At 50 MJ/kg methane LHV and the same efficiency,
Q11 requires 291.53 kg/h methane. Complete combustion at 44/16 gives
802 kg/h CO2, or 1222 kg/h including oil heating. These are diagnostics.
Atlas gas heat proxies already include firing. Pump and fan power, NOx,
water losses, trace VOC and construction are gaps. No direct steam assumed.

Follow [system model](../../docs/system-model.md). Shared reaction and recycle
cannot be subdivided with these data. Both outputs are materials. Use provisional
mass allocation (616.848 / 847.158 to BP) pending comparable prices and the
fivefold price test. No matching independent plant KPI pair was identified.
Before allocation the external heating and cooling loads are 28.821 and
30.343 GJ/t BP respectively. The two fired services together consume
444.46 kg/h methane equivalent. Reproduce these diagnostics and check
the stream and reaction balances with `cheme run scripts/check_coupling.py`.
The check reads the design and supplies no flowsheet values.

## D-004 Review hold

Next obtain a single conversion and full selectivity experiment including coke,
residence time and gas assay. Check a Peng–Robinson vapour model against
benzene/H2 equilibrium and measured vacuum VLE and solid formation for each
isomer. No qualified parameters, LLE or kinetics available here. Check hot
alloy suitability, coking and tube rupture, benzene containment, hydrogen
ignition, vacuum air ingress and solid blockage before sizing or safety review.
No metallurgy, relief design, layout or 3D release.

## D-005 Inventory classification

Both aromatic cuts are hydrocarbons. Assign CPC 34110 using the
[UN Statistics Division CPC 2.1 subclass entry](https://unstats.un.org/unsd/classifications/Econ/Detail/EN/1074/34110)
(classification heading read 2026-12-26, identifier only).
