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

On 2026-12-26 we checked the operating conditions and final reactor results
in [US2702307A](https://patents.google.com/patent/US2702307A/en).

| Example | Reactor K | Per pass to biphenyl | Overall pure biphenyl yield (% theory) |
| --- | ---: | ---: | ---: |
| IV | 948 | 6.6% | 92% |
| VI | 898 | 7.45% | 90% |
| III | 973 | 23.8% | 66.5% |

The discussion after Example X reports essentially quantitative crude yield
and reuse of recovered benzene in a separate run. The sigma ratio definition
before the figure descriptions gives about 1.12 percentage points of higher
boilers in crude per point of conversion to crude. Continuous recycle and
the identity of the entire heavy cut remain modelling assumptions.

## D-002 Material basis

Use Example VI at 898 K. Apply its reactor-only 7.45% to net biphenyl
and its 90% yield to converted benzene on a ring basis. Exclude the
preheater reaction (the patent reports 8.74% combined conversion).
Example VI lists 63.5 s residence time and 50.7 psig. Applying its split
at the assumed lower pressure below is an extrapolation for inventory work.
ASSUMED generic European site, 8000 h/a, 25-year life, pure btx-1 liquid
benzene at 300 K and 150 kPa(a), noncatalytic tube outlet at 130 kPa(a),
irreversible reactions, complete benzene recovery and no gas recycle.

Per 100 kmol/h charged, net BP is 7.45 / 2 = 3.725 kmol/h. Fresh benzene
equals consumption at 7.45 / 0.90 = 8.27778 kmol/h, leaving 91.72222 kmol/h
to recycle. ASSUMED all remaining rings form terphenyls, giving
(8.27778 − 7.45) / 3 = 0.27593 kmol/h. Thus FIRST and SECOND in
[reactions.yaml](process/reactions.yaml) advance 4.00093 and 0.27593 kmol/h.
The crude contains 9.96 wt% heavies, close to the sigma estimate of
1.12 × 8.28 ≈ 9.27% using total ring conversion as a proxy for crude conversion.
The paired yield sets the balance.

With C 12.011 and H 1.008, fresh 646.6103 kg/h equals 574.4397 biphenyl
+ 63.5485 mixed terphenyls + 8.6221 hydrogen. Unallocated benzene use is
1.12564 kg/kg BP (2 × 78.114 / 154.212 divided by 0.90). Ignore coke,
other gas species and losses. Actual treatment and decoking inventories
are unknown. Both hot liquids are ideal pure cuts by family at the condenser
or bottoms outlet. Saleable purity and storage stability remain unverified.

## D-003 Heat and inventory

ASSUMED screening calculations, kJ, kg and hours. US2702307A describes
feed/effluent heat exchange in the discussion of advantages before the claims. We assume no
recuperation, so external firing and quench loads include that heat.
Heat all 7811.4 kg/h from 345 to 898 K at effective sensible heat capacity
2 kJ/kg/K plus 400 kJ/kg vaporisation. Add 15000 kJ/kmol per coupling
(4.27685 kmol/h total). At 80% efficiency the purge supplies 8.62213 × 120000 ×
0.8 kJ/h absorbed. Q11 is the remaining 3055.67 kW. The off-gas terminal
marks the internal fuel header. It has no export, allocation or further credit.

For saturated liquid shortcuts use distillate mass × (1 + reflux ratio) ×
latent heat for both reboiler and condenser. C201 at 110 kPa(a) uses 1 and
400 kJ/kg, C202 at 10 kPa(a) uses 2 and 300 kJ/kg. Ignore feed conditioning,
subcooling and vacuum power. Hot oil supplies 1735.79 kW. Quench cooling
of 3150 kW is 3.6% below the 3267.77 kW charge enthalpy rise. In
the earlier 960 K case, 3500 kW was 1.04% below the 3536.83 kW rise
(1.74% below the 3561.83 kW including reaction heat).
Total cooling is 4885.79 kW.
No rigorous enthalpy closure. At 50 MJ/kg methane LHV and the same efficiency,
Q11 requires 275.01 kg/h methane. Complete combustion at 44/16 gives
756.28 kg/h CO2, or 1185.88 kg/h including oil heating. These are diagnostics.
Atlas gas heat proxies already include firing. Pump and fan power, NOx,
water losses, trace VOC and construction are gaps. No direct steam assumed.

Follow [system model](../../docs/system-model.md). Shared reaction and recycle
cannot be subdivided with these data. Both outputs are materials. Use provisional
mass allocation (574.4397 / 637.9882 = 90.04% to BP) pending comparable prices and the
fivefold price test. No matching independent plant KPI pair was identified.
Before allocation the external heating and cooling loads are 30.028 and
30.619 GJ/t BP respectively. The two fired services together consume
431.23 kg/h methane equivalent. Reproduce these diagnostics and check
the stream and reaction balances with `cheme run scripts/check_coupling.py`.
The check reads the design and supplies no flowsheet values.

## D-004 Review hold

Complete the Example VI balance with coke yield, gas assay and terphenyl
isomer split. Check a Peng–Robinson vapour model against
benzene/H2 equilibrium and measured vacuum VLE and solid formation for each
isomer. No qualified parameters, LLE or kinetics available here. Check hot
alloy suitability, coking and tube rupture, benzene containment, hydrogen
ignition, vacuum air ingress and solid blockage before sizing or safety review.
No metallurgy, relief design, layout or 3D release.

## D-005 Inventory classification

Both aromatic cuts are hydrocarbons. Assign CPC 34110 using the
[UN Statistics Division CPC 2.1 subclass entry](https://unstats.un.org/unsd/classifications/Econ/Detail/EN/1074/34110)
(classification heading read 2026-12-26, identifier only).
