# Methanol steam reforming for local hydrogen supply

## D-001 — Product and boundary

Issue #1547 adds a route under hydrogen. The ranked hydrogen entry and #117
include natural gas reforming (hydrogen-1). This generator instead consumes
liquid [methanol](../methanol-1/) from #118. It shares the PSA and fuel return
pattern with [ammonia cracking](../ammonia-cracking-1/) (#519). Purification
alone (#1034) and generic reactor sections (#1452) do not cover the integrated
generator. Overlap review uses local coverage and issue summaries only.

ASSUMED continuous 10 kg/h at a generic industrial site, a round small-user
load with no annual utilisation assumption. All stream temperatures in K and
pressures in kPa absolute are ASSUMED for a preliminary pressure cascade.
Take pure liquid methanol and demineralised water at 298 and 1200 after
delivery pumps. Vaporise with recycled condensate in E-101 at 523 and 1100.
Use a vapour fixed bed R-101 at 523 and 1000 to retain pressure for adsorption
while heating indirectly with thermal oil. U-201 lumps cooling to 303, liquid
separation and recycle pumping back to 1200. Dry gas at 950 feeds U-202.
Deliver nominally pure hydrogen at 303 and 900, without polishing, compression,
storage or distribution. Tail gas at 303 and 110 meets forced air at 298 and
105 in H-301. Stack at 423 and 101 allows sensible heat loss. These are design
points. Operating windows and guaranteed CO, moisture and methanol limits are open.

## D-002 — Material basis

Use the copper oxide, zinc oxide and alumina catalyst family studied in
[RSC Advances 10 (2020), pp. 41680–41692, DOI 10.1039/D0RA06834A](https://doi.org/10.1039/D0RA06834A).
The open abstract and selected PDF passages reviewed on 2026-12-27 (pp. 41680,
41685 and 41691) identify BASF F3-01 and a 473–523 K study interval. The
assumed set point uses its upper end. The study shows sensitivity
to steam and contact time. Its microreactor results do not establish commercial
performance. [Ullmann, Hydrogen, 2. Production, §5.3, pp. 299–300](https://doi.org/10.1002/14356007.o13_o03)
is a route pointer from the issue only, not independently read. Use original
calculations and citations only. No source artwork or data tables are reused.

All splits below are ASSUMED limiting cases. Per kmol fresh CH₃OH, supply one
kmol fresh H₂O and return half a kmol from U-201 for S/C 1.5, a steam margin
over stoichiometry. CH₃OH + H₂O → CO₂ + 3 H₂ with 100% conversion per pass
and overall and complete carbon selectivity to CO₂ sets a best-case yield.
Neglect CO from reverse shift (CO₂ + H₂ ⇌ CO + H₂O) and methanol decomposition
(CH₃OH → CO + 2 H₂). Assume a perfect condensate split with no purge, dissolved
gas or residual humidity. PSA at 70% recovery deliberately reserves fuel.
All CO₂ and 0.9 kmol H₂ go to the heater. Complete oxidation H₂ + ½ O₂ → H₂O
with 20% excess dry air (21 mol% oxygen, balance nitrogen, simplified for
burnout margin) leaves 0.09 kmol O₂ and passes all carbon to the stack.

Flows follow by multiplying these coefficients by 10/(2.1 × 2.016) kmol/h
and component molar masses from conventional rounded atomic weights
([CIAAW abridged weights](https://ciaaw.org/abridged-atomic-weights.htm),
C 12.011, H 1.008, O 15.999, N 14.007, kg/kmol). Hence 32.042/(3 × 2.016)
= 5.298 kg methanol/kg H₂ at full recovery, or 7.5685 at the design split.
Fresh water and direct CO₂ similarly give 18.015 and 44.009 divided by
(2.1 × 2.016), respectively 4.2552 and 10.3952 kg/kg. Stream values marked
given are inputs from this hand balance. The fast library test checks them.

The [Aspen Plus abstract](http://www.sylzyhg.com/EN/abstract/abstract4026.shtml) reports
5.96 kg/kg at 240 °C, 1.5 MPa, water/methanol 1.8 mol/mol and 90% PSA
yield. At that recovery our ideal balance gives 5.89 kg/kg. The
[Caloric paper](https://www.caloric.com/wp-content/uploads/2016/09/Caloric-Downloads-OptionenWasserstoffVersorgung.pdf)
(p. 1) gives about 0.65 kg/m³ for on-site reforming at typically 250–300 °C
and up to 25 bar. It specifies STP without numerical limits. Taking 0 °C
and 1 atm gives 0.65 × 22.414 / 2.016 ≈ 7.23 kg/kg. Its general PSA
efficiency of about 80% (p. 2) appears under high-temperature reforming.
The methanol case has no explicit recovery.

We choose 70% to screen operation on tail gas alone. At 80% and 90%
recovery the remaining hydrogen supplies only 144 and 72 kJ/mol methanol
respectively, below D-003's 175 even before transfer losses. At 70% it
supplies 216, at the cost of higher methanol use per kg delivered.

## D-003 — Heat and inventory

ASSUMED screening allowances in kJ/mol methanol are 120 for E-101
(two and a half moles of liquid at roughly 40 each for evaporation plus
20 sensible) and 55 for endothermic R-101 (rough gas-phase estimate
without a temperature margin). Multiplying by feed kmol/h and dividing by
3.6 gives Q1 and Q2 in kW. ASSUMED hydrogen lower heating value rounded to
240 kJ/mol for a fuel screen gives 216 available and 175 required, about
81% transfer required. No furnace efficiency or energy closure is demonstrated.
Q3 screens U-201 cooling from 523 to 303 K with no heat recovery.
ASSUMED mean gas heat capacities for H₂, CO₂ and steam are 29, 40 and
34 J/(mol K). Approximate condensation at the cold end with 40 kJ/mol
of water. For F = 10/(2.1 × 2.016) kmol/h methanol, sensible plus latent
heat gives F × [(3 × 29 + 40 + 0.5 × 34) × 220/1000 + 0.5 × 40]/3.6
= 33.91 kW rejected to cooling water (3.391 kWh/kg H₂). Check the
temperature approach and actual condensation path before sizing.

ASSUMED electrical loads use volume flow (m³/s) × pressure rise (kPa)
divided by 0.60 overall efficiency. Include delivery pumping in the
foreground even though S1 and S2 specify discharge conditions.

- W1 at E-101, from 100 to 1200 kPa, with densities in kg/m³,
  (75.685/790 + 42.552/1000) × 1100/3600/0.60 = 0.0705 kW.
- W2 at U-201, condensate from 950 to 1200 kPa,
  (21.276/1000) × 250/3600/0.60 = 0.00246 kW.
- W3 at H-301, oil carrying Q1 + Q2 across 20 K with heat capacity
  2 kJ/(kg K), density 800 kg/m³ and loop loss 200 kPa,
  114.822/(2 × 20 × 800) × 200/0.60 = 1.196 kW.
- W4 at H-301, blower from 101 to 105 kPa at 24.5 m³/kmol inlet,
  F × (0.54/0.21) × 24.5 × 4/3600/0.60 = 0.276 kW.

Together these draw about 1.545 kW (0.1545 kWh/kg H₂). Verify pressure
losses, efficiencies, pinch temperatures and auxiliary fuel before costing.
No purchased process steam is assumed.

Use the 2026 generic foreground per kg S7 as a screening scenario (ASSUMED
study year). Link fossil methanol kg for kg ignoring grade traces. Link S2 to
demineralised-water-1 by mass. Air enters freely and nitrogen, oxygen and water vapour return
without assigned burdens. Upstream water treatment completeness, catalysts, adsorbent, thermal oil,
maintenance waste, startup fuel, PSA controls and burner NOx and slip remain gaps. Ideal zero
slip is not measurement. The generated climate result is incomplete.

## Review limits and next work

PSA gives a distinct fuel stream. A Pd–Ag membrane needs a permeation pressure
gradient and a CO₂ wash alone does not ensure CO removal. Both, dry decomposition
and town-gas methanation are outside scope. The simulation and vendor estimate give context for
methanol use. Neither validates this scale or the fuel balance. Net makeup
water after recycle still lacks a comparable open benchmark. Next obtain vendor conversion, catalyst life, space velocity,
PSA breakthrough and recovery data, then close a heat-integrated PFD. Test
NRTL for methanol/water condensate against measured VLE and an equation of
state for pressurised gas. No separate organic phase assumed. Kinetic and
binary parameters remain open. Check metallurgy for wet CO₂ and hydrogen
service, methanol containment, combustible gas detection, CO exposure,
oil overheating and relief before any design review. No plant approval or
3D release is implied.
