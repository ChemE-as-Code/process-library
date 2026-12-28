# Organic peroxides (initiators and curing agents): defined brief for #1663

**Recommendation: model dibenzoyl peroxide (BPO), made from benzoyl chloride and hydrogen peroxide in
aqueous caustic soda, and sold as water-wet granules with 75 wt% BPO.** The other classes in
[#1663](https://github.com/ChemE-as-Code/process-library/issues/1663) stay as variants below. This P3
proposal (parents #306 and #174) is unreviewed. It reserves no process ID and claims no maturity or
design approval.

Numbers in brackets, such as [1], point to the references at the end. **ASSUMED** marks our own
choices. Values marked "calculated" follow from numbers printed on this page.

## Why this product and route

- **Its main feeds are already in the library.** Benzoyl chloride, 50 wt% hydrogen peroxide and
  50 wt% caustic soda all have a process here.
- **One open recipe can be checked.** The quantities in [1] reproduce its reported 98.5 % yield.
- **It needs no temperature-controlled transport.** The US transport table lists no control
  temperature for BPO, but does list one for typical peroxydicarbonates [2].
- **The water stays in the product.** Selling it wet avoids the drying step that led to the 2003
  explosion described under safety.

**Main drawback.** No library polymer process names BPO as its initiator. `pmma-1` and
`expandable-polystyrene-1` use di-tert-butyl peroxide, `pvc-1` a peroxydicarbonate and `ldpe-1` an
unspecified mixture. Di-tert-butyl peroxide is therefore the best second model. It was not chosen
first because its feed, tert-butyl hydroperoxide, has no library process.

## Variants by class

| Class | Example and route | Open evidence | Decision |
|---|---|---|---|
| Diacyl peroxide | BPO from benzoyl chloride, H2O2 and NaOH | batch recipe, 98.5 % yield [1] | **reference** |
| Diacyl peroxide | dilauroyl peroxide from lauroyl chloride, same chemistry | continuous, 10–15 °C, 20–25 min residence [3] | variant with similar equipment; lauroyl chloride needs a source |
| Diacyl, phlegmatised | BPO formed with dicyclohexyl phthalate already in the vessel | 52 % BPO powder, dried in air at 35 °C [4] | first formulation variant |
| Hydroperoxide | tert-butyl hydroperoxide from isobutane and oxygen, or from tert-butanol, H2O2 and sulfuric acid | routes described in [5] and [6] | needed first for the di-tert-butyl, peroxyester, monoperoxycarbonate and peroxyketal rows |
| Hydroperoxide | cumene hydroperoxide from cumene and air | an intermediate in `acetone-1` | reuse that section; no second oxidation model |
| Dialkyl peroxide | di-tert-butyl peroxide from tert-butyl hydroperoxide and tert-butanol, acid catalysed | route described in [5] | **second model** |
| Dialkyl peroxide | dicumyl peroxide from cumene hydroperoxide and cumyl alcohol | 30 °C with perchloric acid and a drying agent [7] | variant linked to `acetone-1` |
| Peroxyester | tert-butyl peroxybenzoate from the hydroperoxide, benzoyl chloride and KOH | 10–20 °C, 99.2 % yield at laboratory scale [8] | variant; shares benzoyl chloride |
| Peroxyketal | 1,1-di(tert-butylperoxy)cyclohexane from cyclohexanone and the hydroperoxide | water removed with ethylbenzene at 50–60 °C under vacuum [9] | variant; different separation train |
| Monoperoxycarbonate | tert-butylperoxy 2-ethylhexyl carbonate from the hydroperoxide, 2-ethylhexyl chloroformate and NaOH or KOH | hydroperoxide salt formed first, then the chloroformate at 10–50 °C for 1–6 h, no solvent [17] | variant next to the peroxyester; the chloroformate needs a source |
| Peroxydicarbonate | di(4-tert-butylcyclohexyl) peroxydicarbonate from the chloroformate, H2O2 and NaOH | about 40 °C batch [10] | separate brief; needs cold storage |
| Ketone peroxide | methyl ethyl ketone peroxide from the ketone, H2O2 and acid in a phthalate diluent | 38 °C for 30 min with a heteropolyacid; sulfuric acid is the usual catalyst [11] | separate brief; the product is a blend of species |

**Monoperoxycarbonates are not peroxydicarbonates.** They differ in three ways:

- **Structure.** A monoperoxycarbonate, R–O–CO–O–O–R′, has one carbonate group and an alkyl group on
  the other side of the peroxide bond. A peroxydicarbonate, R–O–CO–O–O–CO–O–R, has a carbonate group
  on both sides.
- **Feeds.** The first takes one chloroformate per alkyl hydroperoxide [17]. The second takes two
  chloroformates per hydrogen peroxide.
- **Cooling in transport.** With the same 2-ethylhexyl group, the US table lists the
  monoperoxycarbonate at up to 100 % with no control temperature. It lists the peroxydicarbonate above
  77 % with a control temperature of −20 °C [2].

Peracetic acid is a peracid with its own process, `peracetic-acid-1`, and is out of scope.

## Overlap with the library

[coverage.yaml](https://github.com/ChemE-as-Code/process-library/blob/main/coverage.yaml) has no
entry for any product in the table. The chemicals registry already identifies di-tert-butyl peroxide,
because two polymer processes consume it.

| Library entry | Relation to this brief |
|---|---|
| [benzoyl-chloride-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/benzoyl-chloride-1) | supplies the acid chloride. The proposed plant would take 44 % of its 2000 t/a |
| [hydrogen-peroxide-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/hydrogen-peroxide-1) | supplies 50 wt% H2O2. Demand is about 0.2 % of its 50 kt/a |
| [chlor-alkali-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/chlor-alkali-1) | supplies 50 wt% NaOH |
| [peracetic-acid-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/peracetic-acid-1) | no shared chemistry. Its chilled, vented tanks are a pattern for later liquid peroxides |
| [cumene-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/cumene-1) and [acetone-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/acetone-1) | first makes cumene, second oxidises it to the hydroperoxide. Relevant to dicumyl peroxide only |
| [pmma-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/pmma-1) and [expandable-polystyrene-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/expandable-polystyrene-1) | consume di-tert-butyl peroxide, for the second model |
| [pvc-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/pvc-1) and [ldpe-1](https://github.com/ChemE-as-Code/process-library/tree/main/processes/ldpe-1) | consume other peroxides. BPO must not be used as their supplier without a stated proxy |

## Proposed basis and battery limits

| Item | Proposal | Evidence |
|---|---|---|
| Functional unit | 1 t of wet granules at the plant gate: 75 wt% BPO, 25 wt% water | 75 % granular is a traded grade [12]; the exact split is **ASSUMED** |
| Active oxygen | 4.95 wt% | calculated; pure BPO has 6.60 % |
| Transport limit | at most 77 % BPO with at least 23 % water, UN3104 | [2] |
| Capacity | 1000 t/a of wet granules over 8000 h/a, so 125 kg/h | **ASSUMED**; no open plant size found |
| Geography | European Union | **ASSUMED** |
| Benzoyl chloride | 100 % for the balance | **ASSUMED**; `benzoyl-chloride-1` makes above 99.99 wt% |
| Hydrogen peroxide | 50 wt% solution | product of `hydrogen-peroxide-1` |
| Caustic soda | 50 wt% solution | [1] and product of `chlor-alkali-1` |
| Surfactant | sodium dodecyl sulfate, 0.4–1 % of the benzoyl chloride | [1]; left out of the ideal balance |
| Included | feed dosing, cooled reaction, centrifuge, washing, wetness control, packing, storage, wastewater pretreatment | **ASSUMED** |
| Excluded | feed production, drying to 98 %, pastes and phlegmatised grades, distribution, use | **ASSUMED** |

Always state the assay. Per tonne of contained BPO, every figure is one third higher.

## Ideal balance per tonne

Overall reaction, written with caustic soda as the acid acceptor:

2 C6H5COCl + H2O2 + 2 NaOH → (C6H5COO)2 + 2 NaCl + 2 H2O

**ASSUMED** for this balance: complete reaction, no side reactions, no excess reagent, no wash water
and no product loss. The atomic masses in kg/kmol are the abridged standard atomic weights in [16]:
C 12.011, H 1.008, O 15.999, Na 22.990 and Cl 35.45. They give 140.566 for benzoyl
chloride, 34.014 for H2O2, 39.997 for NaOH, 242.230 for BPO, 58.440 for NaCl and 18.015 for water. One
tonne of product holds n = 750 / 242.230 = 3.09623 kmol of BPO.

| Stream | Calculation | In, kg | Out, kg |
|---|---|---:|---:|
| Benzoyl chloride | 2 × 140.566 n | 870.45 | |
| Hydrogen peroxide solution, 50 % | 34.014 n / 0.50 | 210.63 | |
| Caustic soda solution, 50 % | 2 × 39.997 n / 0.50 | 495.36 | |
| Wet product | 750 BPO + 250 water | | 1000.00 |
| Sodium chloride | 2 × 58.440 n | | 361.89 |
| Water to brine | see below | | 214.55 |
| **Total** | | **1576.44** | **1576.44** |

Water to brine = 105.32 (from the peroxide) + 247.68 (from the caustic) + 111.56 (formed) − 250.00
(in the product) = 214.55 kg, from unrounded values.

**Residual: 1576.44 − 1576.44 = 0.00 kg, or 0.00 % of input.** This checks the stoichiometry only.

**Wash water dominates the real balance.** The ideal brine would be 63 wt% salt, far beyond what water
can dissolve, so a real plant must add water. The recipe in [1] adds 220 g of water, 1866 g of wash
water and two 622 g bicarbonate washes for 530.5 g of dry BPO. Scaled to 750 kg of BPO, that is about
4.7 t of extra liquid per tonne of product. The combined effluent would then hold about 7 wt% NaCl.
This is a laboratory figure. Water reuse should lower it.

**Yield matters less, but adds organic load.** Suppose all lost benzoyl chloride ends as benzoate:

| Yield on benzoyl chloride | Benzoyl chloride, kg/t | Benzoate, as benzoic acid, kg/t |
|---|---:|---:|
| 100 % (ideal) | 870 | 0 |
| 98.5 % [1] | 884 | 12 |
| 93 %, the older practice cited in [1] | 936 | 57 |

## Evidence to use, and to avoid

**Candidate benchmark: [1], Example 1.** It charges 622.6 g of benzoyl chloride, 120 g of 70 % H2O2
and about 350–360 g of 50 % NaOH at pH 9–12. The feed takes 55 min at 20–21 °C, followed by 25 min at
38 °C. We calculate an H2O2 excess of 11.5 %. The caustic is 0.99–1.02 times the stoichiometric need,
not counting an unstated first addition. The product is 530.5 g at 99.6 % purity, a yield of 98.5 %,
which matches the patent.

Two comparison runs in [1] show the main sensitivities:

- Weaker feeds (30 % H2O2, 32 % NaOH) gave 94.0 % yield.
- Holding pH 14 instead of 9–12 gave 82.0 %, which the patent links to hydrolysis of the benzoyl
  chloride.

The proposed 50 % peroxide lies between the tested 30 % and 70 %. Its yield is therefore unknown.

**Do not fit a model to [13] as printed.** This continuous two-reactor patent is the closest open match
to a plant, but its rates cannot be right. In its fourth example 46.1 kg/h of benzoyl chloride gives
102.9 kg/h of product with 74.88 % BPO, or 77 kg/h of BPO. The stoichiometric maximum is 39.7 kg/h.
The other examples show the same factor of two. The reported yields of 95–98 % appear only if one mole
of benzoyl chloride is counted as one mole of BPO. The ranges for residence time (at least 20 min per
reactor) and temperature (0–30 °C) may still guide a first design.

## Safety evidence and screening

This section lists hazard facts for design screening. It is not a safety assessment.

- **The 2003 explosion.** At Catalyst Systems in Ohio, about 200 lb of BPO exploded in a vacuum dryer
  while 75 % material was being dried to 98 %. The dryer was heated with water at about 82 °C [12].
- **Self-accelerating decomposition temperature (SADT).** It is 68 °C for a 1 lb bag of 98 % BPO and
  falls as the package grows [12]. We found no open SADT for the 75 % grade in its commercial package.
- **Decomposition heat.** Dried BPO released 1260 J/g, with an onset of 108.5 °C at 5 °C/min [14].
  For 750 kg of BPO that is 945 MJ per tonne of wet product. The same test gave 1.0 mol of CO2 per mol
  of BPO, about 69 m³ (0 °C, 1 atm) per tonne.
- **Onset is not a safe limit.** It depends on the instrument. Adiabatic tests cited in [14] start at
  90–94 °C.
- **Wetness is a safety limit too.** Above 77 % BPO the transport class becomes stricter [2]. The
  centrifuge therefore has only 2 percentage points of margin above the 75 % target.
- **Contamination.** BPO reacts violently with acids, amines, alcohols and polymerisation
  accelerators, among others [12]. The model needs separate storage and dedicated equipment.

## Missing before simulation

1. **Conversion and selectivity** at 50 % H2O2: hydrolysis to benzoate, perbenzoate formation and
   peroxide decomposition, as functions of pH, temperature and mixing.
2. **Heat of reaction**, by calorimetry. Reference [1] gives none, so the cooling duty is open. The
   Ohio plant cooled its reactor with crushed ice [12].
3. **Refrigeration and storage**: coolant temperature, storage temperature and shelf life of the wet
   grade. No control temperature in transport does not mean that no cooling is needed on site.
4. **Runaway screening**: SADT for the chosen package, time to maximum rate, vent sizing with CO2
   release, and the effect of losing water during storage.
5. **Solids data**: particle size, cake moisture after the centrifuge, washing efficiency and BPO
   losses to the mother liquor.
6. **Formulation**: phlegmatiser type and amount for the paste and powder grades. Phthalates also need
   a regulatory check.
7. **Wastewater**: how residual peroxide is destroyed, whether benzoic acid is recovered by
   acidification, and the outlet for the salt.
8. **Properties and materials**: BPO is a decomposing solid, so vapour–liquid data are of little use.
   Start with a solid, an electrolyte liquid and a separate benzoyl chloride phase (**ASSUMED**).
   Choose materials for alkaline chloride brine with peroxide.
9. **Utilities and market**: we found no open figures for energy use, plant capacity or production
   volume.

**Next deliverable:** a block flow diagram and a reconciled batch balance from [1], Example 1, with
wash water and benzoate included. A reviewer should first accept the product grade, the capacity and
the EU location. A balanced PFD should wait for items 1 and 2. No 3D work is proposed.

## References

All patents were read as open text on Google Patents, those not in English in machine translation.
Only facts are used, and no patent licence is implied.

1. [CN115403498B](https://patents.google.com/patent/CN115403498B/en), Shandong Yanggu Huatai Chemical:
   dibenzoyl peroxide synthesis. Example 1, comparative examples 3 (30 % H2O2) and 4 (pH 14),
   the stated benefits (93 % traditional yield) and claim 1.
2. US Code of Federal Regulations, [49 CFR 173.225](https://www.ecfr.gov/current/title-49/section-173.225),
   paragraph (c), Organic Peroxide Table, version of 1 October 2026. Public domain.
3. [US4782189A](https://patents.google.com/patent/US4782189A/en): continuous lauroyl peroxide. The
   worked example and claim 1.
4. [DE1768199C3](https://patents.google.com/patent/DE1768199C3/en): anhydrous peroxide granules.
   Example 1, reported yield 93.5 %.
5. [US2862973A](https://patents.google.com/patent/US2862973A/en): di-tertiary-alkyl peroxides from
   isoparaffins and oxygen. Description.
6. [US11407714B2](https://patents.google.com/patent/US11407714B2/en), Nouryon: organic peroxide process
   with acid recycle. Background section.
7. [US3833664A](https://patents.google.com/patent/US3833664A/en): dialkyl peroxides. Example 1.
8. [US2567615A](https://patents.google.com/patent/US2567615A/en): alkyl peresters. First
   tert-butyl perbenzoate example.
9. [US4052464A](https://patents.google.com/patent/US4052464A/en): di-tert-butylperoxy ketals. Example I.
10. [WO2019121366A1](https://patents.google.com/patent/WO2019121366A1/en): powdery peroxide
    formulations. The examples with 4-tert-butylcyclohexyl chloroformate.
11. [US6054625A](https://patents.google.com/patent/US6054625A/en): ketone peroxides with heteropolyacids.
    Background and the methyl ethyl ketone peroxide example.
12. US Chemical Safety Board, [Fire and Explosion: Hazards of Benzoyl Peroxide](https://www.csb.gov/assets/1/20/Catalyst_Report.pdf),
    case study 2003-03-C-OH, October 2003. Tables 1 and 2, section 2.0 (operations), section 4.0
    (initiating scenarios) and the incident description. US government report.
13. [CN102199115A](https://patents.google.com/patent/CN102199115A/en), Jiangsu Chinasun Specialty
    Products: continuous benzoyl peroxide. All six examples.
14. Barontini, F. et al. (2017) Thermal Hazard Analysis of Organic Peroxides by Adiabatic Calorimetry,
    *Chemical Engineering Transactions* 57, [doi:10.3303/CET1757070](https://doi.org/10.3303/CET1757070).
    Sections 3.1, 4.1 and 4.2. Open access, publisher's copyright.
15. Peroxy Compounds, Organic, *Ullmann's Encyclopedia of Industrial Chemistry*,
    [doi:10.1002/14356007.a19_199.pub2](https://doi.org/10.1002/14356007.a19_199.pub2). Scope pointer
    named in #1663. Not read for this brief, and no value here comes from it.
16. IUPAC Commission on Isotopic Abundances and Atomic Weights (CIAAW),
    [Abridged standard atomic weights](https://ciaaw.org/abridged-atomic-weights.htm), entries C, H, O,
    Na and Cl. Open web table. Only the five values are used; the molar masses are our own sums.
17. [CN102617432A](https://patents.google.com/patent/CN102617432A/en), Shangyu Shaofeng Chemical:
    tert-butylperoxy 2-ethylhexyl carbonate. Abstract and steps b and c of the description.
