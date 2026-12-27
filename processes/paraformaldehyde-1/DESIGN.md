# Design basis and evidence for #1451

## Scope and grade

ASSUMED generic integrated site, 8,000 h/y, 20-year study life and 8 kt/y
unpacked flakes. Buy liquid formalin from formaldehyde-1 (#169) by solution
mass. Neglect stabiliser, acidity and trace impurities. The flaker avoids
atomisation and a prill tower but introduces scraping and fines. Spray
drying would combine water removal and particle formation with greater
gas handling. Fractional condensation needs reactor gas access, gas deposition
needs a solid bed and gas supply, and trioxane is a different product.
No existing process buys these flakes. In particular tris-1 (#1404)
concentrates its own feed. Resin uses (#1143) imply no supply change.

ASSUMED free-flowing flakes at 95 wt% CH2O equivalents with 5 wt% total
water equivalents. Specify 1 wt% free moisture as a provisional target,
leaving 4 wt% chain-end water. For linear HO(CH2O)nH this implies number
average n near 14 (95/30.026 divided by 4/18.015), not a measured distribution.
Aim for a reactive short-chain grade. Higher polymer grades and ageing
require dissolution-rate, moisture and caking tests through storage before
assigning a shelf life. Packing, storage and downstream use are excluded.

## Source register

- [US2568017A](https://patents.google.com/patent/US2568017A/en), 1951,
  description, Example from feed through grinding and claim 1, read online.
  Use the two temperature/absolute pressure pairs (61 °C at 50 mmHg and
  90 °C at 125 mmHg), respective condensed CH2O assays 12 and 40 wt%,
  second-stage residence under one hour, 110 °C hold for one hour followed
  by drum cooling and 160 °F rotary dryer air. Example exceeds 93% assay.
  Its 37% feed, internal recycle and uncertain OCR rates preclude direct
  yield comparison. ASSUMED 70 and 85 wt% intermediate targets within claim
  windows, unchanged vapour assays for 50% feed and external return of both
  cuts. All other states, rates and efficiencies are ASSUMED or derived.
- [Winkelman et al., Chem. Eng. Sci. 57 (2002), 4067–4076](https://doi.org/10.1016/S0009-2509(02)00358-5),
  abstract and concentration discussion consulted for hydration sensitivity.
- [ILO/WHO ICSC 0767](https://chemicalsafety.ilo.org/dyn/icsc/showcard.display?p_card_id=0767&p_lang=en&p_version=1),
  October 2006, identity and fire/explosion sections read.
- Issue pointers only, no chapter access here. Ullmann Formaldehyde
  pub2 DOI 10.1002/14356007.a11_619.pub2 §11.1 (pages unverified) and
  Evaporation original DOI 10.1002/14356007.b03_03 §§2.2, 4.1 pp. 588–591,
  607–609. No design inputs taken from either. Only independently worded
  factual observations and calculations used throughout, no source material
  licensed for redistribution assumed.

## Balance and limitations

scripts/balance.py works backwards. For bottoms B at fraction b, feed x
and condensed vapour y, overhead is B(b−x)/(x−y). Each film includes
entrainment separation. Assume total condensation, no vacuum leaks, no
flaker loss and enclosed hot hold under sufficient pressure to suppress
flashing. V101 combines separate vacuum services after condensation.
Use CH2O and H2O totals throughout since n CH2O + H2O ⇌ HO(CH2O)nH
also covers methylene glycol. Component closure within 1e-8 kg/h before
rounding implies C, H and O closure. No catalyst or side reactions modelled.
Specified splits replace DWSIM. For scale-up fit reactive activity coefficients
and oligomer kinetics to concentrated solution VLE and residence data.

Per kg of flakes the lossless feed and net water removal are 1.90 and
0.90 kg. Gross feed rises to 2.562 because roughly 0.331 kg CH2O leaves
in return liquor and 0.00001 kg in exhaust. Treat return as a wastewater
exchange recovered by the adjacent absorber without credit. Confirm its
water capacity and impurity tolerance. ASSUMED 6 t/h dry air (77% N2 by
mass), 1 kg/h CH2O equivalent carried over, ideal fines removal and 99%
combined capture into 100 kg/h wash water with unchanged gas humidity
across the wash. Residual release is modelled as gaseous formaldehyde.
This is a screening inventory with uncharacterised emissions, no impact claim.

ASSUMED 2.35 MJ/kg water vaporised in each unit gives 803 kWh/t steam
heat total without heat recovery. ASSUMED site drives 50 kWh/t lumped
at V101. Q3 (77 kW) excludes dryer air preheat. Heating S7 from
an assumed ambient 298 K to 344 K at 6000 kg/h and an assumed specific
heat of 1.01 kJ/(kg K) requires 6000 × 1.01 × 46 / 3600 ≈ 77.4 kW
(about 78 kW). At 1 t/h of flakes, supplying this heat with steam
would raise the estimate by about 10% to 880 kWh/t. Cooling water for
condensers and drum, other sensible heating including the hold, organic
vaporisation, polymer heat and losses remain unsized.
No direct firing. Bound-water release cannot be computed without speciation.
The dilute hydration correlation slope of 3769 K implies about 31 kJ/mol
by van 't Hoff. One dehydration per incoming CH2O would add about
370 kWh/t (46%). This stress case is neither a concentrated solution
prediction nor a bound on total error. Measure stage calorimetry and
condensate composition before sizing steam or integrating heat.

## Safety and review hold

Treat fines as explosible and hot air drying as a potential ignition and
vapour hazard. Require dust testing, ignition control, bonding, isolation
and engineered explosion protection. Evaluate inert drying before any
air operation. Enclose transfers, extract locally, monitor formaldehyde
and interlock heat on ventilation or scrubber failure. Include vacuum
noncondensables and relief in containment review. Verify metallurgy,
plugging protection and cleaning procedures. Next deliverable is a reviewed
split and duty sensitivity study pending grade tests and utility data.
No safety approval or layout release.
