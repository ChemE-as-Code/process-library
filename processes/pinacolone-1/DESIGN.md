# Distilled pinacolone • proposed basis for #1490

## Scope and evidence

The coverage list and process manifests had no pinacolone route or supplier of the
reactive C5 cut. On the issue descriptions supplied, #1058 groups ketones,
#1350 concerns MIBK (a different C6 ketone), and #1176 concerns downstream
biocides. Keep one product entry under #306 and #174, with two route variants.
No triazole chemistry or other customer processing belongs here.

Source register (2026-12-27). Use citations, identity facts and independent
reasoning only. No numerical design inputs from Ullmann's or any licensed work.
Patent disclosures establish possible operations, without establishing plant
performance or freedom to operate.

- [CN210022090U](https://patents.google.com/patent/CN210022090U/en),
  English machine translation, background and all three examples (steps 1–5)
  read. The tert-amyl chloride intermediate and return of HCl from
  condensation provide a benchmark for the recycle structure. The packed
  contactor warrants comparison with the proposed stirred tanks.
- [US4528400A](https://patents.google.com/patent/US4528400A/en),
  description equation I and acetone/pivalic acid trial passages read in part.
  Supports an oxide catalyst route and a different carbon balance.
- [PubChem 6416](https://pubchem.ncbi.nlm.nih.gov/compound/6416),
  [ChEBI pinacolone](https://www.ebi.ac.uk/chebi/CHEBI:197349)
  and [CAS Common Chemistry](https://commonchemistry.cas.org/detail?cas_rn=75-97-8),
  identity excerpts checked for the registry only.
- [Ketones, Ullmann's Encyclopedia of Industrial Chemistry, pub2](https://doi.org/10.1002/14356007.a15_077.pub2),
  29 pp., §2.4 pp. 6–7 and §8 p. 26. Discovery pointer from #1490,
  production sections reported read there, not independently accessed here.

Select continuous HCl-mediated Prins chemistry for the documented acid return
and two existing feed interfaces. Gas-phase ketonization needs pivalic acid
supply, vaporisation, hot catalyst beds and CO2 handling. Screen zirconia or
ceria before considering thoria with its radiological burden. Ideal balances
for the acetic acid and acetone alternatives respectively are

    C5H10O2 + C2H4O2 → C6H12O + CO2 + H2O
    2 C5H10O2 + C3H6O → 2 C6H12O + CO2 + H2O

Relative economics remain open. Following #1490, classify pinacol rearrangement
after reductive acetone coupling and tetramethylethylene peroxide oxidation
as non-industrial for this screen.

## Battery limits and calculation

ASSUMED screening case in China, 1 t/h contained pinacolone for 8,000 h/y
(8,000 t/y active), distilled liquid at least 99 wt% at storage entry.
Use liquid isoamylene represented entirely by reactive 2-methyl-1-butene and
2-methyl-2-butene, unknown split and equal reactivity ASSUMED. Take aqueous
formalin and acid at the library strengths below, balance water for screening.

ASSUMED two liquid-phase stirred stages for addition and condensation, HCl
capture and return, phase separation with aqueous acid recycle and bleed,
organic light ends removal and final rectification. Test reuse of the
hydrogen-chloride absorber concept and site cooling water, steam, electricity
and vent scrubbing. Include vent capture and waste collection. End at product,
treated vent and waste handoff. Spent acid (including aqueous purge), scrubber
liquor and chlorinated by-products in organic rejects require separate accounting.
Exclude upstream production, utility generation and external waste treatment.

Ideal bookkeeping through tert-amyl chloride, with formaldehyde on CH2O basis

    C5H10 + HCl → C5H11Cl
    C5H11Cl + CH2O → C6H12O + HCl
    Net C5H10 + CH2O → C6H12O

Using IUPAC 2021 abridged atomic weights as in the registry, one tonne
contains n = 1000/100.161 = 9.984 kmol. Ideal consumption is n × 70.135 =
700.2 kg C5 and n × 30.026 = 299.8 kg CH2O. One equivalent of HCl
(n × 36.458 = 364.0 kg) is released and reused ideally, zero net.
This equivalent does not size the circulating aqueous stream.

For a chloride sensitivity only, ASSUME per mole of ketone an extra 0.01 mol
of C5 stops after addition and leaves as C5H11Cl. Recover all ketone and
return all HCl gas from condensation. ASSUME the aqueous bleed contains
20.2 wt% HCl and carries out all feed water without further acid recovery.
Neglect other losses. All masses below are kg per tonne of contained product.

- C5 feed 1.01 × 700.2 ≈ 707.2 kg, organic reject 0.01n × 106.593 ≈ 10.64 kg.
  Addition consumes 367.6 kg HCl and condensation returns 364.0 kg, leaving
  3.64 kg HCl equivalent bound in the organic reject.
- For fresh 33 wt% acid A and spent acid P, water requires
  0.798 P = 299.8 + 0.67 A and HCl requires 0.33 A = 0.202 P + 3.64.
  Using unrounded inputs gives A = 495.8 kg (163.6 kg HCl) and **791.9 kg
  spent acid per tonne** (160.0 kg HCl and 631.9 kg water).
- Makeup chlorine (HCl mass × 35.45/36.458) totals 159.08 kg Cl,
  split between aqueous purge (155.54 kg) and organic reject (3.54 kg).
- [formaldehyde-1](../formaldehyde-1/DESIGN.md) supplies 299.8/0.50 =
  599.6 kg/h of 20,000 kg/h formalin (3.00%).
  [hydrogen-chloride-1](../hydrogen-chloride-1/DESIGN.md) supplies
  495.8 kg/h of 10,000 kg/h acid (4.96%).
  These are hypothetical shares, with no capacity reserved.

## Patent comparison

[CN210022090U, examples 1–3](https://patents.google.com/patent/CN210022090U/en#description)
reports addition in step 1 and conditions for the second condensation reactor
in step 3. Pressures are as reported, with gauge versus absolute unspecified.
Feed ratios are kg solution per kg isoamylene, interpreting the step 2
formaldehyde amounts on the same mass basis as the acid.

| Example | Addition (°C, kPa) | Condensation (°C, kPa) | 31 wt% HCl | 36 wt% formaldehyde |
| --- | --- | --- | --- | --- |
| 1 | 0, 80 | 50, 10 | 2 | 1.152 |
| 2 | 80, 250 | 95, 250 | 5 | 1.5 |
| 3 | 50, 170 | 70, 130 | 2.25 | 1.3 |

The ASSUMED 50 wt% formalin feed is 599.6/707.2 = 0.848 kg/kg C5.
At 36 wt% the same CH2O would require 1.18 kg/kg C5, within the example
range, and introduce about 233 kg/t more water. The purge calculation above
applies only to the 50 wt% case.

Fresh 33 wt% acid makeup is 495.8/707.2 = 0.701 kg/kg C5, equivalent to
0.746 kg/kg at 31 wt% on HCl content alone. The examples charge 2–5 kg/kg
to the reactor and absorb recycled HCl to reach 34, 36 and 35 wt% acid,
respectively. These charges do not establish fresh demand. The patent also
describes reconcentrating 18 wt% acid to 31 wt% (§0024), outside this screen.

## Open points before acceptance

1. Confirm geography, scale, C5 assay and supplier, formalin stabiliser,
   delivery conditions and customer limits for water, chloride and light ends.
2. Obtain per-pass and overall yields, residence times, isomer kinetics
   and by-product assays.
3. Test electrolyte NRTL for aqueous HCl with formaldehyde hydration against
   measured VLE and LLE. Obtain organic interaction data, recycle splits and
   distillation recoveries. No validated property set or utility benchmark yet.
4. Quantify steam, power, cooling and any fuel per tonne. Review wet chloride
   corrosion, containment of formaldehyde and HCl, flammable vapours and
   waste treatment with specialists before choosing materials.
5. Human review and Project update remain pending. After acceptance propose
   a BFD closing water and chloride loops as the next deliverable. No tier,
   balanced PFD or automatic progression to 3D.
