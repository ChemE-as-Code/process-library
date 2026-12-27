# PA12 from laurolactam · decision brief for #1509

Propose a continuous hydrolytic line for unfilled injection-moulding pellets at
a generic integrated site. The decision to test is whether melt degassing alone
can meet the residual specification. No plant design, calculation review or
grade qualification is claimed.

## Interfaces and overlap

The coverage register and process directories have no equivalent PA12 line.
Take purified molten laurolactam under dry nitrogen at the #938 battery limit.
Exclude butadiene conversion, lactam purification, powder manufacture,
compounding, packaging and moulding. #1508 and #1510 cover separate PA11
and monomer candidates. #1150 concerns polyphthalamides, with possible shared
solid-state finishing equipment only. Track under #306 and #174. These issue
boundaries follow the supplied issue record, pending live tracker reconciliation.

[PA6](../polyamide-6-1/process.yaml) (#671) opens a lactam with water too.
Its atmospheric VK tube, acetic acid regulator and roughly 10 wt% equilibrium
extractables lead to hot washing and extract concentration. The larger PA12
ring is less likely to re-form because the ends of the longer segment meet
less often. Expect less free lactam, without assuming that cyclic oligomers
vanish. A below 0.3 wt% monomer result in [A] supports testing this distinction.
Neither [caprolactam manufacture](../caprolactam-1/) nor
[PA6 recovery](../caprolactam-pa6-recycling-1/) supplies this C12 feed.
[PA66](../polyamide-66-1/) starts with diamine and diacid salt. Reuse its
pressure control and steam let-down concepts, and PA6 strand cutting and
nitrogen drying, subject to new rheology and drying data.

## Evidence and limits

- **[A]** [US5519097A](https://patents.google.com/patent/US5519097A/en),
  background and examples 1–4. The patent seeks to avoid leaving a catalyst
  in the product. Its background reports that the phosphoric acid process
  in SU 1208044 converted only 99% of the lactam, leaving about 1% monomer.
  Retained acid accelerates hydrolytic degradation during processing and
  hot service. Acid also increases corrosion of reactors and processing equipment.

  Example 1 processes 42 kg/h lactam with 8 kg/h water, reports an 80 bar
  pressure section, 290 °C wall and two hours in the let-down vessel at
  1.5 bar. It lists no catalyst, so its <0.3% residual lactam result and
  number-average molar mass of 14,500 g/mol do not establish performance
  at 100 mg H3PO4/kg lactam. Example 2 without
  circulation gives 0.5% residual lactam. Example 3 uses hypophosphorous
  acid, chemically distinct from the optional phosphoric acid in the
  description. Example 4 adds a second degassing stage at 0.5 bar and
  reaches 18,700 g/mol, a benchmark for assessing the no-vacuum finish.
- **[B]** [Polymers 12 (2020), 2928](https://doi.org/10.3390/polym12122928),
  [open text](https://pmc.ncbi.nlm.nih.gov/articles/PMC7762249/), PA12
  discussion around references 105–108 read for reactive processing.
  Activated anionic opening uses a dry lactamate/activator system and requires
  control of crystallisation during reaction. It suits in-mould processing.
  Keep separate because the wet feed would quench active species and [A]
  provides a closer pellet benchmark.
- Identity checks use [PubChem 13690](https://pubchem.ncbi.nlm.nih.gov/compound/13690)
  and [SDS 044](https://scipoly.com/wp-content/uploads/2020/09/044-sds.pdf)
  sections 1 and 3, identity excerpts only. Use public facts in original
  calculations. No figures, tables, recipes or patent clearance implied.
- Issue pointers only, not independently read or used for values:
  Ullmann [Polyamides, pub4](https://doi.org/10.1002/14356007.a21_179.pub4),
  §§3.2–3.3 pp. 10–11, 4.3–4.4 p. 14 and 5.8 p. 28, and
  [laurolactam chapter, pub3](https://doi.org/10.1002/14356007.a08_201.pub3),
  §§4–6 p. 13. No licensed content reused.

## Screening case

All targets and operating choices below are **ASSUMED**, including transfers
from [A]. Capacity is 10,000 t/a dry repeat units over 8,000 h/a, hence
1,250 kg/h. Use the following sequence for a first comparison.

1. Meter neat lactam at 170 °C with demineralised liquid water at 8/42 kg/kg
   lactam ([A], example 1 ratio). Include dissolved H3PO4 at 100 mg/kg
   lactam on a pure acid basis. Count dilution water within the water dose.
   Keep phosphoric acid as the **ASSUMED** route framed by #1509. Test
   whether it accelerates initial hydrolysis against a catalyst-free control.
2. Circulate through a pressure prepolymeriser and tubular hold section at
   280 °C bulk and 80 bar absolute for a combined 3 h. Maintain water contact
   during opening. Check phase behaviour before assuming uniform mixing.
3. Flash to 1.5 bar absolute at 270 °C, allow 2 h for steam disengagement
   and condensation polymerisation, then finish the melt at 260 °C and
   1.01 bar absolute for 1 h under nitrogen. Condense overheads to segregated
   aqueous waste, send noncondensables to vent treatment. No recycle or vacuum
   demand in this case. Budget 10 kg fresh nitrogen/t across blanket, sweep
   and dryer makeup. Circulation rate remains unknown.
4. Extrude strands, water cool, cut, dewater and dry in recirculated nitrogen.
   Deliver cooled solid pellets targeting at most 0.10 wt% moisture and
   0.30 wt% free lactam. Omit extraction pending assay. Add solid-state
   post-condensation only if molecular mass falls short after melt finishing.

## Hand check per tonne of repeat units

Water opens C12H23NO to H2N(CH2)11COOH. Joining n amino acids releases
(n − 1) H2O. The net linear-chain reaction is

    n C12H23NO + H2O → H–[NH(CH2)11CO]n–OH

Using IUPAC 2021 abridged atomic weights, lactam and repeat each weigh
12(12.011) + 23(1.008) + 14.007 + 15.999 = 197.322 g/mol.
Water weighs 18.015 g/mol. Thus 1,000/197.322 = 5.068 kmol of units.
At **ASSUMED** 99.7% incorporation per pass and overall, with no side
reaction or lactam carryover, charge 1,000/0.997 = 1,003.01 kg lactam,
191.05 kg water (1,003.01 × 8/42) and 0.1003 kg acid retained once through.
The 3.01 kg unreacted corresponds to 0.30% of lactam-derived mass.
This estimates only the monomer contribution to extractables. It leaves
essentially no specification margin. At 0.5% residual as in [A] example 2,
the proposed pellets would fail. At 99% conversion as reported for
SU 1208044 in [A], the same balance leaves 1,000/0.99 − 1,000 = 10.10 kg
of free lactam, about 1 wt% in dry pellets. This exceeds the 0.30 wt%
target. Omit extraction only if pellet assays after degassing confirm
compliance for the selected catalyst condition.

For **ASSUMED** 100 units per linear chain, the molar mass is
100 × 197.322 + 18.015 ≈ 19,750 g/mol, above the 14,500 g/mol in [A]
Example 1 and even the 18,700 g/mol in Example 4. Chain ends retain
5.068/100 × 18.015 = 0.913 kg water equivalent. Remove about 190.14 kg
as vapour on a dry basis, excluding quench pickup. Dry output including
ends, acid and residual is about 1,004.02 kg. This is a screening balance,
not an equilibrium prediction or a tonne of saleable pellets.

## Open points before review

1. Confirm grade, capacity, feed colour and impurities, viscosity, end groups,
   oligomer assay and moisture test with a producer. Measure condensate losses
   and compare stripping, washing and recovery if residuals exceed limits.
2. Obtain acid-dependent opening, chain growth, cyclisation and degradation
   kinetics, catalyst fate and lifetime, residence distributions and scale data.
   Compare molar mass loss from hydrolytic degradation in pellets retaining
   acid and catalyst-free controls during melt processing and hot, wet ageing.
   Test a polymer activity model such as PC-SAFT against water/lactam/melt
   VLE and liquid phase separation data. Interaction parameters are missing.
3. Source plant utility benchmarks for thermal oil and heater fuel, steam
   tracing, cooling water, nitrogen, dryer regeneration and electrical drives.
   Include quench purge, off-spec polymer and vent loads. No by-product credit.
4. Review acid corrosion and metallurgy, hot pressurised release, plugged
   melt lines, oxygen ingress and nitrogen exposure before equipment selection.
5. Seek human acceptance of this brief and tracker updates. The next bounded
   deliverable after approval is a BFD comparing residual removal options.
   No automatic progression to a balanced PFD, inventory or 3D.
