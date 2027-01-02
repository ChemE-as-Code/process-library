# Design decisions

## D-001 — Product and boundary

All numerical design inputs below and in the YAML are ASSUMED unless
attributed. Calculated quantities inherit those assumptions. Generic GLO site,
8000 h/y, 20-year inventory horizon. Choose 10 kmol/h dry glycerol to fit
within glycerol-1's nominal output. S1 is 923.71 kg/h liquid at 298 K and
101 kPa absolute, 99.7 wt% glycerol as in that entry with the balance
represented by water. S2 is pure hydrogen gas at 298 K, 5 MPa after
compression charged here. S12 is 678.63 kg/h liquid at 310 K and 101 kPa,
99.91 wt% MPG against a 99.9% industrial target. No USP claim, trace
contaminant limits or analytical release protocol. Exclude transesterification,
refining, storage, distribution and downstream treatment from the PFD.

## D-002 — Two reactors and a hydrogen loop

The discovery record for #1519 reports reading Ullmann, Propanediols,
pub2, DOI 10.1002/14356007.a22_163.pub2, §1.3.1 pp. 4–5 and Table 4
p. 6. Pointer only, not independently accessed or used for parameters.
Public patent [EP2240429A1](https://patents.google.com/patent/EP2240429A1/en)
paragraphs [0180] and [0192] reviewed in indexed excerpts support staged
acetol formation and copper chromite hydrogenation. Only route facts are used.
A single bed would avoid intermediate pumping but couple temperature and
hydrogen exposure. Separate liquid dehydration (R101, 450 K, 3 MPa)
and gas-liquid trickle bed (R102, 453 K, 5 MPa) allow independent control.
The patent acetol step operates at or near vacuum at about 220–240 °C
and reports about 70% acetol in the product at 98% conversion. Our liquid
450 K, 3 MPa case with 93% of feed glycerol going to acetol is outside
that window. This optimistic ASSUMED case remains an open item for pilot
verification. Product composition and feed conversion have different bases.

Assume supported copper catalysts and liquid hourly space velocity 1/h
in each as screening placeholders. Kinetics, catalyst life, poisoning,
heat release and pressure drops need pilot measurements.

Net C3H8O3 + H2 → C3H8O2 + H2O. Of 10 kmol/h glycerol, 9.3
dehydrate to acetol, 0.5 cleave to EG and methanol and 0.2 leave
unreacted. All acetol reacts, 9 to MPG and 0.3 to isopropanol plus
water. Hence 98% train conversion per pass and overall without glycerol
recycle. Molar selectivities per reacted glycerol are 91.84% MPG,
5.10% cleavage and 3.06% deep reduction. These are scenario choices,
not patent yields. Supply 3 mol H2/mol fresh glycerol for excess gas.
V101 cools and recovers 19 kmol/h H2 for recompression. Fresh 11
equals 9 + 0.5 + 2 × 0.3 consumed, 0.85 purged for inert control
and 0.05 dissolved then disengaged with lights. Actual solubility and
volatile carryover require flash data.

## D-003 — Vacuum recovery

C201 strips water, methanol, dissolved gas and IPA. C202 rejects glycerol
at 2 kPa. Assume sharp cuts for these screens. Condition the overhead
to saturated liquid near 400 K for C203 at 10–12 kPa. Recover 99% of
MPG and 2% of EG overhead. Reject 0.09 kmol/h MPG with EG.
Pumps, condensers and pressure letdown are included within blocks.

Use Raoult's law as an ideal binary screen. From NIST Chemistry WebBook
Antoine fits for [MPG](https://webbook.nist.gov/cgi/cbook.cgi?ID=C57556&Mask=4)
(Stull) and [EG](https://webbook.nist.gov/cgi/cbook.cgi?ID=C107211&Mask=4)
(Jones and Tamplin), read for this design, our pure pressure ratio falls
from 1.39 at 400 K to 1.36 at 410 K. Derate to constant 1.30 for
sensitivity to nonideality. At 410 K the bottoms composition gives about
12.6 kPa bubble pressure, consistent with a 12 kPa
boiling-temperature estimate rounded up for utility screening.
The saturated-liquid feed pinch gives minimum reflux 3.42 and Fenske
gives 32.35 theoretical stages at total reflux (scripts/balance.py).
Select reflux 5 and trial 60 stages. These bounds cannot prove simultaneous
performance. Fit NRTL to measured vacuum VLE before rating the columns
and check aqueous phase stability and entrainment.

## D-004 — Utilities, comparison and limits

Estimate C201/C202/C203 bottoms at 420/450/410 K. Pure glycerol
S10 boils near 450 K at 2 kPa, leaving about 21 K to 1.5 MPa saturated
steam (471.44 K, IAPWS as used in propylene-glycol-1), as at R101.
Allow 200 and 190 kW for C201 and C202. C203 boilup is six times
distillate at 55 MJ/kmol latent heat. Allow 80 kW combined compression,
vacuum and pumps. No direct fuel.

Use 298 K standard liquid formation enthalpies in kJ/mol from NIST
Chemistry WebBook (condensed phase thermochemistry):
[glycerol](https://webbook.nist.gov/cgi/cbook.cgi?ID=C56815&Mask=2) −669.6,
[water](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7732185&Mask=2) −285.83,
[MPG](https://webbook.nist.gov/cgi/cbook.cgi?ID=C57556&Mask=2) −501,
[EG](https://webbook.nist.gov/cgi/cbook.cgi?ID=C107211&Mask=2) −460,
[methanol](https://webbook.nist.gov/cgi/cbook.cgi?ID=C67561&Mask=2) −239.5,
[IPA](https://webbook.nist.gov/cgi/cbook.cgi?ID=C67630&Mask=2) −317.
Hydrogen gas is zero by convention. For acetol subtract an ASSUMED
45 kJ/mol vaporization from [ATcT 1.222 gas](https://atct.anl.gov/Thermochemical%20Data/version%201.222/species/?species_number=201)
−373.74. This estimate cancels overall but shifts both reactor duties
by 2.58 kW per kJ/mol.

Assume constant heat capacities of 2.7 kJ/kg/K for liquids and 14.4
for all hydrogen. Neglect mixing, pressure effects, vapor carryover
and losses. R101 releases 90.34 kW against 105.30 kW sensible heating,
giving Q1 ≈ 15 kW with internal heat recovery. R102 releases 225.14 kW
on the 298 K basis. See D-005 for temperature correction and recovery.
Verify heat capacities, compressor staging and exchanger duties before sizing.

Per kg gate MPG before allocation, this case uses 1.361 kg refined feed,
0.03268 kg hydrogen, 1.461 kWh steam and 0.118 kWh electricity.
Cooling water removes 2.024 kWh/kg.
It forms 0.0457 kg EG and 0.0266 kg IPA. The oxide case
(../propylene-glycol-1/process.yaml, #678) uses 0.854 kg oxide,
0.270 kg makeup water, no direct hydrogen and 1.241 kWh steam,
exporting 0.100 kg DPG and 0.0054 kg TPG. Its multi-effect evaporation
and vacuum finishing offer integration ideas. Neither gate comparison
includes upstream feed production or its hydrogen and energy demands.

Screen stainless wetted parts for corrosion and qualify hydrogen service
separately. Review hydrogen ignition, runaway, reduced catalyst handling,
vacuum air ingress and toxic lights before sizing relief or protection.
No DWSIM or Aspen run. Next verify catalyst selectivity, VLE and utility
duties before design review. No detailed piping or control design yet.

## D-005 — Recover hydrogenation heat (2027-01-02)

Adopt E101 and E102 for normal operation (#3082). The comparison
prompted this check. All loads come from this design, using D-004
properties and the design states in process/flowsheet.yaml.

| Process stream or duty | K | kW |
| --- | --- | ---: |
| Hot R102 reaction at operating temperature | 453 | 235.40 |
| Hot S5 to V101 separation temperature | 453 → 313 | 121.59 |
| Cold fresh H2 S2 | 298 → 453 | 13.75 |
| Cold recycle H2 S3 | 323 → 453 | 19.92 |
| Cold acetol solution S4 | 450 → 453 | 2.08 |
| Cold R101 net Q1 after local recovery | 450 | 15 |
| Cold C201, C202, C203 reboilers | 420, 450, 410 | 200, 190, 817.67 |

Correct R102 release by adding reactant sensible enthalpy and
subtracting product sensible enthalpy, both at 453 K. Keep R101's
local match fixed. ASSUMED isothermal loads at the highest required
temperatures conservatively represent lumped heating. The remaining
1283.53 kW of header cooling includes condensation and compression.
It follows from S5 at 313 K plus gross reboil and power less S3 and
gate exports. Its temperature distribution is OPEN, so hold it fixed
and give no recovery credit.

**Targets.** ASSUMED 10 K minimum for direct process exchange,
including gas preheat, to screen finite driving force before area
rating. In scripts/balance.py shift cold temperatures up 10 K,
cascade hot minus cold duty down the intervals including point loads,
and offset the largest deficit (420 K on the hot scale). Minimum
heating is 971.09 kW and cooling 1353.20 kW including fixed cooling.
These are direct-exchange bounds. For steam generation allow 20 K
ASSUMED for reactor temperature control and boiling resistance.

**Network.** E101 combines the two 5 MPa hydrogen feeds and uses
31.25 kW from S5 to reach 443 K (S14). S15 leaves at 417.02 K,
well above even the warmer inlet plus 10 K. S4 already enters at
450 K, above the 443 K limit. R102 supplies the final 4.50 kW for
S4 and hydrogen internally. Heating either feed to 453 K with S5
would violate the approach.

E102 takes the remaining 230.90 kW (Q6) at the reactor shell.
Purchased 1500 kPa(a) steam boils above reactor temperature.
Choose a separate 600 kPa(a) saturated loop at about 432 K
(ASSUMED level following ../cyclohexane-1/DESIGN.md). The 21 K
raising and 22 K condensing differences allow Q7 to replace part
of C203 steam, leaving Q4 at 586.76 kW. Assume saturated condensate
return and negligible losses. No export. After E101 the effluent is
below the 452 K raising threshold. The two matches save 230.90 of
251.58 kW possible against gross steam of 1222.67 kW. Pursuing the
last 20.68 kW would require additional matches near the pinch.

Purchased steam 991.76 plus power 80 plus reaction 315.48 less
Q5 cooling 1373.88 and sensible exports 13.33 leaves 0.036 kW
before display rounding (Q1 rounded to whole kW). Cooling water
remains at 298.15–308.15 K. Keep full MP backup for C203, independent
startup heating and emergency cooling provision. Bypass E101 on
startup and feed trips. Verify gas-side area, two-phase distribution,
shell pressure control, tube leaks into steam and loss of the C203
sink before sizing. No U-value assumed.
