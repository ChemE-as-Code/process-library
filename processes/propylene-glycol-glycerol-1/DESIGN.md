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

Keep C201/C202/C203 bottoms at estimated 420/440/410 K, leaving at
least 31 K to 1.5 MPa saturated steam (471.44 K, IAPWS as used in
propylene-glycol-1). Even R101 has 21 K margin. C203 boilup is six times
distillate at 55 MJ/kmol latent heat. Allow 240 kW for feed heating and
dehydration, 200 and 190 kW for lights and heavy separation. Reserve
150 kW for R102 cooling and lump 1300 kW of condensation and sensible
cooling on the V101 utility header (298 to 308 K). Allow 80 kW combined
compression, vacuum and pumps. No direct fuel. These allowances require
enthalpy closure, compressor staging and exchanger checks.

Per kg gate MPG before allocation, this case uses 1.361 kg refined feed,
0.03268 kg hydrogen, 2.133 kWh steam and 0.118 kWh electricity.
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
