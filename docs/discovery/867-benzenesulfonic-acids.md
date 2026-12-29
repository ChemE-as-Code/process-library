# Aqueous benzenesulfonic acid for foundry binders

[Issue #867](https://github.com/ChemE-as-Code/process-library/issues/867) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · P3.
Unreviewed discovery brief, maturity not assessed. Candidate ID
`benzenesulfonic-acid-1` is **not committed**.

Select the free acid as a catalyst for curing foundry resins [1].
**ASSUMED** technical grade for this service is an aqueous solution containing
49 wt% benzenesulfonic acid (*calculated* below). **OPEN** whether a buyer
accepts this strength and the residual mineral acid, benzene and sulfone.
The use is documented [1], but a sales specification and commercial deployment
of the selected route remain unverified.

## Route evidence

- **Gaseous SO₃ with excess benzene** [2]. The worked example reports
  1,000 kg/h of crude acid before dilution and specifies benzene recycle
  and separation water. **OPEN** whether this rate was sustained at a plant.
- **Oleum followed by pressurised benzene vapour stripping** [3]. The
  authors report batch trials with 25% oleum in the initial sulfonation
  at 60–80 °C. The preferred stripping conditions are 170–190 °C and
  90–150 psig for 1–3 h. The proposed continuous process leaves about
  2 wt% sulfuric acid in the final reactor effluent. Charges are given
  in relative parts. **OPEN** absolute
  batch size and industrial throughput. Continuous operation is proposed.

Choose the SO₃ route because the same example connects fresh feed, recycle
and acid assay to an aqueous separation. Retain the oleum route as a variant.
Its water removal step and residual acid would need their own balance.

Claim 1 of [2] gives −10 to 10 °C for sulfonation. Pure benzene freezes
near 5.5 °C [5], so the usable range for the benzene mixture is **OPEN**.
Claim 2 specifies 5–50% of the stoichiometric SO₃ requirement for total
hydrocarbon, including recycle. The carrier gas contains about 9 vol% SO₃
[2]. In example 2 the *calculated* SO₃/total benzene ratio is
(506 / 80) / ((494 + 988) / 78) ≈ 0.33 mol/mol, within that range.

## Gate and functional unit

**ASSUMED** basis is 1 kg of separated technical solution at the plant gate.
Bring in benzene, gaseous SO₃, separation water and any inert gas makeup.
Include sulfonation, maturation, water addition, phase separation, benzene
return and gas cleanup [2]. Exclude upstream reagent manufacture, packaging
and resin curing. Count any purge from gas recovery as an outgoing vent
and any organic bleed as waste. Both rates are **OPEN**.

**ASSUMED** free sulfuric acid leaves in the solution, with no separate
spent-acid export. Track diphenyl sulfone as the sulfone by-product
(identity **ASSUMED** from the translated assay [2] and the species in [3]).
The patent [2] says by-products do not dissolve in the product and remain
in the returned hydrocarbon, circulating at a constant amount without
disposal. This conflicts with the **0.5 wt% sulfone** reported in the
example 2 product. Actual partition and any need for removal are **OPEN**.

## Screening balance

All rates below are in kg/h from [2] unless marked *calculated*.
Apply the example 2 assay to crude material before dilution (98 wt%
benzenesulfonic acid, 1.5 wt% free H₂SO₄ and 0.5 wt% sulfone).
**ASSUMED** all crude material and added water enter the aqueous outlet,
with complete recovery of excess benzene and no gas losses.

1. *Calculated* reactor feed excluding carrier gas is 494 fresh benzene
   + 988 recycled benzene + 506 SO₃ = 1,988. Removing 988 benzene
   for return leaves 1,988 − 988 = 1,000 crude.
2. *Calculated* active acid is 1,000 × 0.98 = 980. Adding 1,000 water
   gives 1,000 + 1,000 = 2,000 solution. Active fraction is
   980 / 2,000 = 0.49. Free sulfuric acid at 1.5 wt% on crude [2]
   would contribute 1,000 × 0.015 / 2,000 = 0.0075 kg/kg solution.
3. *Calculated* fresh inputs per kg solution are 494 / 2,000 = 0.247 kg
   benzene, 506 / 2,000 = 0.253 kg SO₃ and 1,000 / 2,000 = 0.500 kg water.

For an independent ideal check use C₆H₆ + SO₃ → C₆H₅SO₃H [2].
**ASSUMED** rounded atomic masses in g/mol are C 12, H 1, S 32 and O 16.

- *Calculated* molar masses in g/mol are 6 × 12 + 6 × 1 = 78 for benzene,
  32 + 3 × 16 = 80 for SO₃ and 78 + 80 = 158 for the acid.
- *Calculated* ideal consumption per kg solution is 0.49 × 78 / 158
  ≈ 0.242 kg benzene and 0.49 × 80 / 158 ≈ 0.248 kg SO₃.

For the full assay, count one mole of SO₃ per mole of each component
and two moles of benzene per mole of diphenyl sulfone (C₁₂H₁₀O₂S).
The *calculated* requirements per 1,000 kg/h crude are as follows.

| Component | Crude component (kg/h) | SO₃ required (kg/h) | Benzene required (kg/h) |
| --- | ---: | ---: | ---: |
| Benzenesulfonic acid | 980 | 980 × 80 / 158 ≈ 496.2 | 980 × 78 / 158 ≈ 483.8 |
| Free H₂SO₄ | 15 | 15 × 80 / 98 ≈ 12.2 | 0 |
| Diphenyl sulfone | 5 | 5 × 80 / 218 ≈ 1.8 | 5 × 156 / 218 ≈ 3.6 |
| **Total from unrounded values** | **1,000** | **≈ 510.3** | **≈ 487** |
| Fresh feed [2] | | 506 | 494 |

Gross mass closes by assumption (*calculated* 0.247 + 0.253 + 0.500 =
1.000 kg). **The reported feed and assay are inconsistent on SO₃.**
Benzene losses could account for the roughly 7 kg/h benzene surplus.
Neither benzene losses nor venting can explain the 4.3 kg/h SO₃
shortfall. Whether rounding or the assay basis explains it is **OPEN**.
These estimates cannot establish conversion or support design.

## Library overlap

The process READMEs [4] place `oleum-1` and `sulfuric-acid-1` upstream
as reagent sources. `linear-alkylbenzene-1` alkylates benzene.
`sulfanilic-acid-1` bakes an aniline feed and
`p-toluenesulfonyl-chloride-1` chlorosulfonates toluene.
[H acid](1498-h-acid.md) [4] isolates a substituted naphthalene salt.
The new boundary couples benzene monosulfonation to aqueous free-acid
recovery and benzene recycle.

## Sources

The Ullmann chapter and volume pointers in #867 were not opened.
No encyclopedia values were used. References [1]–[3] are public patent
disclosures accessed through Google Patents. For each, reuse is limited
to independently worded facts and individual numbers. No licence to
republish patent text, translations or illustrations is assumed.

1. [MX2010012742A](https://patents.google.com/patent/MX2010012742A/en),
   background on aromatic acid catalysts in foundry mould production.
2. [SU564807A3](https://patents.google.com/patent/SU564807A3/en),
   claims 1–2, gas composition, by-product recycle and example 2
   on benzene feed, SO₃, separation water and crude assay. See also the
   English family member [US3935237A](https://patents.google.com/patent/US3935237A/en)
   for the recycle description.
3. [US3636090A](https://patents.google.com/patent/US3636090A/en),
   preferred stripping conditions, final continuous effluent and Table I
   for initial conditions, impurities,
   batch operation and proposed continuous variant.
4. Repository process READMEs named above and the H acid brief, scope
   descriptions only, repository design material under CC BY 4.0.
5. [NIST Chemistry WebBook, benzene](https://webbook.nist.gov/cgi/cbook.cgi?ID=C71432&Mask=4),
   fusion temperature.

**Next deliverable** — A component balance tied to a measured aqueous assay
and a foundry buyer's impurity limits, with phase analyses and purge flows
from the same run.
