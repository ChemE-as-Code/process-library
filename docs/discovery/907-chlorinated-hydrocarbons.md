# Chlorinated hydrocarbons by thermal chlorination of methyl chloride

[Issue #907](https://github.com/ChemE-as-Code/process-library/issues/907) ·
[coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) ·
**Unreviewed discovery brief · P3** · no process ID reserved · calculation maturity *not assessed*

The library already covers methanol hydrochlorination to methyl chloride (`chloromethane-1`),
direct chlorination of ethylene to ethylene dichloride (`ethylene-dichloride-1`) and
oxychlorination of that dichloride to perchloroethylene (`tetrachloroethylene-1`).
The EPA diagram cited in the issue belongs to this last family. Separate briefs cover
[chlorobenzenes](906-chlorobenzenes.md), [chlorinated paraffins](908-chlorinated-paraffins.md)
and [methyl chloroform](1545-methyl-chloroform.md).

[Brief #915](915-chloromethanes.md) covers the same methyl chloride chlorination
block and HCl return to `chloromethane-1`. Brief #907 develops its **Variant A**,
the DCM-led case, with a thermal route and a balance per tonne of DCM.
Both briefs describe one plant. Model it only once.

## Route evidence and selection

EPA documents commercial US production of dichloromethane (DCM) by both routes
(source: [1], Table 4). Four plants including Freeport used methanol-derived methyl
chloride exclusively. Wichita also used direct methane chlorination, the only mixed
site in the survey. Vulcan reported a DCM raw material mix of **33% methane and
67% methanol** ([1], §4, printed p. 15). This company-level split indicates
commercial use of methane. Methane-route tonnage at Wichita remains **OPEN**. EPA reports combined DCM
capacity of 551 million lb/year across the five plants (source: [1], production overview).
Use the pound figure because the accompanying metric figure is inconsistent.

**Select thermal chlorination of purchased methyl chloride.**
The DCM gap in `coverage.yaml` motivates a dataset. At about 13 g DCM makeup per
tonne of polymer (`polycarbonate-1`, DESIGN.md), 100 kt/a of polymer requires
only about **1.3 t/a** (*calculated*). This demand cannot size a 50 kt/a DCM plant.
Most output would need a merchant market or another consumer such as the HFC-32
activity below. The main outlet remains **OPEN**.
Direct methane chlorination would also require methane separation and recycle (source: [2]).

## Product and boundary

Target **50 kt/year of DCM** (**ASSUMED**, rounded fleet mean, *calculated* from
551 million lb/year divided by five using 0.45359237 kg/lb, source: [1] and the
international pound definition [4]). Deployment at this rate and split remains unverified.
Select **distilled industrial solvent grade** for transfer at the DCM day tank
before inhibitor addition (**ASSUMED** service). Count one tonne of contained DCM.
The receiving plant's water, acidity and stabiliser limits remain **OPEN**.

- Buy dry methyl chloride and chlorine. Include vaporisation, thermal gas-phase
  chlorination, cooling, condensation, HCl stripping and fractionation (source: [2, 3]).
  Return unconverted methyl chloride internally (**ASSUMED**).
- Withdraw DCM first, then chloroform as a separate co-product. Send crude carbon
  tetrachloride bottoms to external recovery. Export recovered HCl for recycle to
  upstream methanol hydrochlorination (source: [2]). Each mole of upstream methyl
  chloride needs only one mole of HCl. Provide a separate outlet for the excess.
- Route residual vents to abatement, aqueous drains to wastewater treatment and
  unrecoverable heavy residues to external destruction (**ASSUMED** destinations).
- Exclude feed manufacture, upstream HCl consumption, utility generation, external
  recovery and waste treatment, inhibitor blending, packaging, distribution and solvent use.

## Material balance

Successive substitutions each consume chlorine and release HCl (source: [1], methanol route).

- CH₃Cl + Cl₂ → CH₂Cl₂ + HCl
- CH₂Cl₂ + Cl₂ → CHCl₃ + HCl
- CHCl₃ + Cl₂ → CCl₄ + HCl

In the sole example of US 4,010,017 [3] (col. 6, lines 1–13), line 1 carries
post-quench gas from the thermal chlorinator to recovery. It contains about
**29,500 parts by weight DCM, 10,400 parts by weight chloroform and 1,370 parts
by weight carbon tetrachloride**. Dividing each by their sum of 41,270 excludes
HCl, residual methyl chloride and heavy ends and gives **71.48%, 25.20% and
3.32% by mass** (*calculated*). Whether line 1 includes recycled DCM or
chloroform is **OPEN**. Using these ratios as net yields is **ASSUMED**.

In DCM / chloroform / CCl₄ order, **71.5/25.2/3.3** is richer in DCM than
[brief #915](915-chloromethanes.md)'s EPA model plant (**64.0/33.3/2.7** by
mass excluding methyl chloride). Its reference plant gives **7.9/82.0/10.1**
and full DCM recycle gives **0/95.1/4.9**.
Calculate HCl from substitution stoichiometry independently of the recovery feed.

For reproducibility use rounded atomic masses C 12.011, H 1.008 and Cl 35.450
in kg/kmol (**ASSUMED** calculation constants). Let *d*, *f* and *t* be the kmol
of DCM, chloroform and carbon tetrachloride per tonne of DCM. Scale the unrounded
mass ratios from [3] by dividing by the DCM share, then convert each mass to kmol.
Carbon requires *n* = *d* + *f* + *t* = 15.03013 kmol of fresh methyl chloride.
Substitution requires *m* = *d* + 2*f* + 3*t* = 18.58738 kmol of chlorine and
produces the same amount of HCl (both *calculated*).

| External stream | kg per tonne DCM | Basis |
| --- | ---: | --- |
| Methyl chloride in | 758.796 | *calculated* from *n* |
| Chlorine in | 1,317.846 | *calculated* from *m* |
| DCM out | 1,000.000 | **ASSUMED** reference amount |
| Chloroform out | 352.542 | *calculated* from [3] |
| Carbon tetrachloride out | 46.441 | *calculated* from [3] |
| HCl out, dry equivalent | 677.659 | *calculated* from *m* |
| Combined losses to treatment | 0.000 | **ASSUMED** ideal recovery |

Inputs and outputs each total **2,076.642 kg** (*calculated*). Both sides contain
**180.527 kg carbon** and **1,850.664 kg chlorine** (*calculated* from *n* carbon
atoms and *n* + 2*m* chlorine atoms on a kmol basis, using unrounded flows).
The organic products retain *n* + *m* kmol of chlorine atoms and HCl carries the
remaining *m*. Pure feeds, complete chlorine conversion and no side reactions are
**ASSUMED**. Display precision serves arithmetic closure only.


For matching upstream production, CH₃OH + HCl → CH₃Cl + H₂O (source: [1]).
At stoichiometric demand, *n* kmol consumes **547.969 kg HCl**, leaving
**129.690 kg HCl** per tonne of DCM for another user (both *calculated*).

## Energy basis

[Brief #915](915-chloromethanes.md#energy) calculates gas-phase reaction heats
for R2–R4 at 25 °C (4.22 GJ released per tonne of chloroform for the EPA slate).
Recalculate for this split before sizing cooling. Its thermal gas-phase example
reaches about 425 °C at 110 psig with 12 s residence time and a final condenser
at about −12 °C.

Duties remain **OPEN** for feed heating, reactor heat removal, condensation, stripping, column
reboilers, refrigeration and electricity. Obtain duties at the selected recycle rate and product
split before assigning any heat recovery credit.

## Library links

| Entry | Connection |
| --- | --- |
| [Chloromethanes #915](915-chloromethanes.md) | Model this DCM-led Variant A within the same plant and share burdens once. |
| `lci/open/chemicals-organics-b3.yaml` → `chloroform-chloromethane-chlorination` | Replace the chloroform proxy alongside the DCM proxy for joint production. |
| `lci/open` → `difluoromethane-from-dichloromethane-hf` | Potential DCM outlet for HFC-32 production. |
| `chloromethane-1` | Fresh methyl chloride supplier and potential HCl return destination. |
| `chlor-alkali-1` | Chlorine supplier. Confirm delivery state and drying requirements. |
| `hydrogen-chloride-1` | Compare synthesis and absorption with recovered HCl. Check purity and phase before assuming substitution. |
| `polycarbonate-1` | DCM makeup gap in the root coverage note. Qualify solvent before linking. |
| `lci/open/chemicals-feeds-c1.yaml` → `dichloromethane-chloromethane-chlorination` | Existing Tier-0 proxy omits chloroform. Replace it when modelling joint production to avoid counting the feed twice. |

## Open points

Keep P3 pending plant-specific capacity, net product assays and yields, methyl
chloride recycle and purge rates, measured losses and utilities. Confirm outlets
for chloroform, surplus HCl and crude carbon tetrachloride before allocating burdens.

## Source register

1. Radian Corporation for US EPA, [Locating and Estimating Air Emissions from Sources of Methylene Chloride](https://www.epa.gov/sites/default/files/2020-11/documents/methylene_chloride.pdf), April 1993, production overview and Table 4. Public report, contractor rights reserved where applicable. Use only capacity, site and reaction facts.
2. US EPA, [Locating and Estimating Air Emissions from Sources of Chloroform](https://www.epa.gov/sites/default/files/2020-11/documents/chloroform.pdf), EPA-450/4-84-007c, March 1984, pp. 13–15. US federal work public domain in the US where government-authored, third-party rights retained. Process sequence and stream destinations only.
3. [US 4,010,017 A, Recovery of hydrogen chloride from chlorinated hydrocarbons such as chloromethanes](https://patents.google.com/patent/US4010017A/en), [example, PDF p. 5](https://patentimages.storage.googleapis.com/08/84/42/50ec9e108d67ad/US4010017.pdf#page=5). Published patent, no blanket reuse licence assumed. Use only the stream identity and relative masses for original calculations.
4. NIST, [Mass Calibrations, SP 250-31](https://www.nist.gov/system/files/documents/calibrations/sp250-31.pdf#page=74). US federal work, public domain in the US where government-authored. Pound conversion only.
