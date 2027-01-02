---
stage: design-brief/v1
issue: 1139
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: polymers
family_note: ''
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: absent
acceptance:
  brief:
    document: 1139-polyetheretherketone.md
    issue: 1139
    author: codex
  sha256: 80b89b767986358eb781ce141c90e31fd63530d817641f9af7c8a5d7ec41d14d
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product and scale sets 1,000 kg of dry powder and an assumed 1,000 t/a, about 14% of
          the producer's stated 7,150 t.
      feeds:
        state: present
        evidence: The screen lists 756.94 kg difluorobenzophenone, 381.94 kg hydroquinone and 368.06 kg
          sodium carbonate. Diphenyl sulfone, acetone, methanol and water follow under recovery.
      product_grade_state:
        state: present
        evidence: Unfilled coarse PEEK powder at the factory gate, with Victrex 450P at 350 Pa·s and 400
          °C as the benchmark grade.
      route:
        state: present
        evidence: Route evidence and boundary selects nucleophilic substitution with the mixed-carbonate
          recipe of Example 19. The electrophilic route is the alternative.
      boundary:
        state: present
        evidence: Charging to vacuum drying is inside, with solvent recovery from filtrates and vapours.
          Monomer making, compounding and spinning are out, and the balance ends at treatment inlet.
      assumptions:
        state: present
        evidence: 'Assumed: sodium carbonate only, complete conversion, full dry recovery, wash loads
          of 3,000, 1,000 and 5,000 kg and recovery fractions of 95 or 99%.'
      comparison:
        state: present
        evidence: 'Examples 17 to 19 are compared: reduced viscosity 0.60 with sodium carbonate alone
          against 1.55 with the mixed carbonates.'
      target:
        state: absent
        evidence: Header agrees. The closing section stops at discovery and lists yield, cycle time, recycle
          purity and purge data to obtain, but names no balance, diagram or model as next output.
    consistency:
      confirmed: true
      evidence: Recomputed the feed and product masses per 288 kg repeat (434 kg each way), fluorine at
        131.94 kg, gross diphenyl sulfone of 2,083.33 kg, the four recovery cases, 6,567.78 kg fresh input
        and the 5,291.67 kg effluent. All agree. The balance drops potassium although the recipe uses
        it, and says so.
    sources:
      confirmed: false
      evidence: 'Confirmed: the Victrex 450P sheet (coarse unreinforced powder, 350 Pa·s at 400 °C), the
        purchasing page (7,150 tonnes for PEEK and PAEK) and the NIOSH pages for acetone and methanol.
        Not read because of a rate limit: US4176222A, which carries the recipe, and EP1170318A1, which
        carries the alternative route. In our files no process or open dataset for difluorobenzophenone
        or diphenyl sulfone was found, as the brief says.'
    open:
    - 'The brief says to stop at discovery and, before a first inventory, to obtain a grade-qualified
      batch yield, cycle time, recycle purities and purge rates. Needed: these data, or a recorded decision
      to start on the stated assumptions.'
    - 'Two sources were not readable (rate limit): US4176222A carries the charges of Examples 17 to 19,
      temperatures, washes and viscosities, so the whole selected recipe; EP1170318A1 carries the 87 kg
      batch of the alternative route. Needed: a reading of the cited examples and claim.'
    deferred:
    - Ramp and drying times, and the link from reduced viscosity to the melt viscosity of the grade.
    - Heating, milling, drying and solvent recovery duties.
    - Fluoride removal, potassium salts and solvent vapour hazards.
---
# Polyetheretherketone (PEEK) powder by nucleophilic substitution

[Issue #1139](https://github.com/ChemE-as-Code/process-library/issues/1139) ·
[Coverage tracker #174](https://github.com/ChemE-as-Code/process-library/issues/174) · P3

**Unreviewed discovery brief.** Calculation maturity not assessed. No process ID reserved.

## Product and scale

The functional unit is **1,000 kg of dry, unfilled coarse PEEK powder** at the factory gate.
The saleable benchmark is Victrex 450P, with nominal melt viscosity of 350 Pa·s at 400 °C
([grade sheet](https://www.victrex.com/-/media/downloads/datasheets/victrex_tds_450p.pdf),
p. 1, product description and Fill Analysis). ASSUMED model output is 1,000 t/year,
about 14% calculated against the 7,150 tonnes of combined PEEK and PAEK capacity on
[Victrex's purchasing page](https://www.victrex.com/en/i-need-information/buy-products)
(“Security of supply” section, annual basis ASSUMED). Grade share, individual line size
and commercial deployment of the recipe below remain OPEN.

## Route evidence and boundary

Use nucleophilic aromatic substitution because the patent documents the specified monomer
pair, solvent charge and isolation sequence together. An alternative has substantial batch
evidence. [EP1170318A1](https://patents.google.com/patent/EP1170318A1/en), claim 4 and
Example 2, describes electrophilic self-condensation of phenoxyphenoxybenzoic acid,
charging 87 kg of monomer to a 2,500 L reactor. That route needs a different monomer
supply and acid recovery after aqueous precipitation. Its commercial deployment is OPEN.

Select the **mixed-carbonate recipe** in [US4176222A](https://patents.google.com/patent/US4176222A/en),
Example 19. This is small-scale patent evidence only. Plant data remain OPEN.
Example 19 repeats the Example 18 charge of 4,364 g of 4,4′-difluorobenzophenone,
2,202 g of hydroquinone and 12,000 g of diphenyl sulfone (DPS) in a stainless steel
vessel, using 2,056 g of sodium carbonate plus 138 g of potassium carbonate.
The patent reports a reduced viscosity of 1.55, a tough off-white film, no gel
and no vessel discolouration.

Examples 17 and 18 are comparison cases. The patent associates sodium carbonate
alone with brittle, low-molecular-weight polymer. Example 17 used sodium carbonate
alone and gave a dark, brittle film with a reduced viscosity of 0.60. Example 18
used potassium carbonate alone and produced gel and vessel deposits.
Reduced viscosity in solution cannot establish the target melt viscosity.

Examples 18 and 19 refer back to the procedure in Example 17. Stir the monomers
in DPS to 180 °C. Add the dry carbonates under nitrogen. Hold at 200 °C for 1 h,
250 °C for 15 min and 320 °C for 2.5 h.
After cooling, mill to pass 500 µm. Wash twice with acetone to extract DPS, three times
with water to remove salts and twice with acetone/methanol. Vacuum dry at 140 °C.
Ramp and drying times are OPEN.

Include charging, phenoxide formation, polycondensation, vent condensation, hot discharge
to enclosed cooling equipment (ASSUMED scale-up), milling, washes, filtration and drying.
Include solvent recovery from filtrates and dryer vapours. ASSUMED separation uses
distillation to recover volatile washes and crystallisation to return DPS from concentrated
liquor. Send mother liquor purge to waste and fluoride wash liquor to wastewater treatment.
The balance ends at treatment inlet. Optional pelletising follows the powder gate.
Exclude upstream synthesis, compounding and fibre spinning.

## Calculated material screen

The material and recovery calculations use a **sodium-only simplification**.
They count all carbonate as sodium carbonate on a molar basis and neglect potassium
salts, including potassium fluoride, in the wash liquor. The ideal repeat reaction
neglects chain ends and side reactions.

`C13H8F2O + C6H6O2 + Na2CO3 → C19H12O3 + 2 NaF + CO2 + H2O`

ASSUMED rounded atomic masses in kg/kmol are C 12, H 1, O 16, F 19 and Na 23.
ASSUMED complete conversion and 100% dry recovery give a theoretical minimum feed.
Actual isolated yield and off-grade fraction are OPEN. Use stoichiometric carbonate,
ignoring the small excess implied by the laboratory weights. Multiply each formula
mass including its coefficient by 1,000/288 kmol of repeats.

| Stream | Calculated kg in | Calculated kg out |
|---|---:|---:|
| Difluorobenzophenone | 756.94 | |
| Hydroquinone | 381.94 | |
| Sodium carbonate | 368.06 | |
| Powder | | 1,000.00 |
| Sodium fluoride in wash liquor | | 291.67 |
| Carbon dioxide to vent | | 152.78 |
| Reaction water to condensate | | 62.50 |

Calculated input and output each equal 434 × 1,000/288 kg. Residual is zero before
rounding and −0.01 kg as displayed (in minus out). **Fluorine** enters as aryl fluoride
and leaves entirely in NaF by assumption. Each side contains 38 × 1,000/288 =
131.94 kg F, residual zero. Product fluoride and carryover to organic purge are OPEN.

## Recovery sensitivity

Calculated gross DPS is 12,000 g per 20 mol of repeats (Example 19), or
600 × 1,000/288 = 2,083.33 kg. ASSUMED total circulating washes per functional unit
are 3,000 kg acetone, 1,000 kg methanol and 5,000 kg water. These are screening
loads only. For each solvent, return gross mass times recovery and replace the
unrecovered mass with fresh feed. All recovery fractions below are ASSUMED and
make-ups are calculated in kg. Both volatile solvents use the same fraction.

| DPS recovery | Wash solvent recovery | DPS | Acetone | Methanol | Total fresh solvents |
|---:|---:|---:|---:|---:|---:|
| 95% | 95% | 104.17 | 150 | 50 | 304.17 |
| 99% | 95% | 20.83 | 150 | 50 | 220.83 |
| 95% | 99% | 104.17 | 30 | 10 | 144.17 |
| 99% | 99% | 20.83 | 30 | 10 | 60.83 |

For example, at 99% recovery in both loops, calculated returns are 2,062.50 kg
DPS, 2,970 kg acetone and 990 kg methanol. Excluding internal returns and inert gas,
calculated fresh input is (434 + 600 × 0.01) × 1,000/288 + 5,000 + 40 =
6,567.78 kg. Outputs sum to the same mass before rounding when powder, CO₂,
condensate, saline effluent and combined solvent losses are counted separately.

Each solvent has zero residual with aggregate losses equal to make-up at steady state.
ASSUMED once-through water gives 5,291.67 kg of saline effluent including NaF,
zero wash-water residual and zero overall residual before rounding. Nitrogen passes
through unchanged (flow OPEN). The split of solvent losses between air, wastewater
and organic waste is OPEN. Measure volatile wash consumption first because its
recovery changes fresh demand most at these assumed loads.

## Interfaces and decision

A check of `processes/`, `lci/open/` and `docs/discovery/` found no dedicated process
or open supply dataset for difluorobenzophenone, DPS or
[hydroquinone](1036-hydroquinone.md). Check purity before using that proposed supply.
[Ring-fluorinated aromatics](1596-ring-fluorinated-aromatics.md) covers fluorobenzene.
The conversion to the required difluoroketone remains OPEN. Both carbonates are feeds for Example 19.
Sodium carbonate has `soda-ash-1` and `soda-ash-trona-1`.
[Potassium carbonate](1671-potassium-carbonate.md) lacks a dedicated process but has an
open estimate in `inorganics-gases-fertilisers.yaml`. Wash solvent candidates are
`acetone-1` and `methanol-1`. Compare salt separation and solvent recovery with
[aromatic polysulfones](1680-aromatic-polysulfones.md). The
[high-performance fibres](1029-high-performance-fibres.md) brief covers para-aramid.
It supplies neither a PEEK grade nor a basis for estimating PEEK spinning duties.

**Stop at discovery.** Before a first inventory, obtain a grade-qualified batch yield,
cycle time, measured recycle purities and purge rates. Heating, cooling, milling,
vacuum drying and solvent recovery duties are OPEN. Review hot melt containment,
flammable solvent vapours, CO₂ venting and fluoride removal before
assigning emissions or treatment credits. See the NIOSH Pocket Guide entries for
[acetone](https://www.cdc.gov/niosh/npg/npgd0004.html) and
[methanol](https://www.cdc.gov/niosh/npg/npgd0397.html) for flammability and exposure hazards.
