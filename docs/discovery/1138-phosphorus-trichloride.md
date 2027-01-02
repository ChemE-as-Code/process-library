---
stage: design-brief/v1
issue: 1138
author: codex
gate: unaccepted
reviewed: false
process_id_reserved: false
process_id: null
family: inorganic-chemicals
family_note: ''
items:
  capacity_basis: present
  feeds: present
  product_grade_state: present
  route: present
  boundary: present
  assumptions: present
  comparison: present
  target: present
acceptance:
  brief:
    document: 1138-phosphorus-trichloride.md
    issue: 1138
    author: codex
  sha256: 1b5d6d1b8be4b22933d16fc649f18c1d704d3dd2c86ac7368a23b889abd817de
  findings:
    agent: claude-issue-3148
    items:
      capacity_basis:
        state: present
        evidence: Product and route choice sets 1,000 kg of contained PCl3 and an assumed model capacity
          of 50,000 t/a.
      feeds:
        state: present
        evidence: Battery limits receives solid white phosphorus by rail and dry gaseous chlorine. The
          balance needs 225.5 kg of phosphorus and 774.5 kg of chlorine.
      product_grade_state:
        state: present
        evidence: Liquid PCl3 at the storage tank, aimed at the PF grade with at least 99.50% assay. Compliance
          with the other PF limits is open.
      route:
        state: present
        evidence: Product and route choice selects continuous chlorination in boiling PCl3 with an integrated
          still, over the gas-phase combustion route.
      boundary:
        state: present
        evidence: Battery limits runs from phosphorus melting and chlorine receipt to product storage
          and waste handoff, with vent scrubbing inside. Phosphorus and chlorine making are outside.
      assumptions:
        state: present
        evidence: 'Assumed: 50,000 t/a, water cover in transport, steady inventory and complete selective
          conversion. Losses to wastewater are added only as an indicative adjustment.'
      comparison:
        state: present
        evidence: 'The library''s Tier-0 estimate is the reference: 0.22554 kg P and 0.77446 kg chlorine
          per kg, and its 0.3 kWh/kg of steam heat is challenged.'
      target:
        state: present
        evidence: Library overlap and next tier names a Tier-1 engineering balance as the next output,
          held until site evidence on recovery, purge, scrubber losses and utilities exists.
    consistency:
      confirmed: true
      evidence: Recomputed the element balance, gross shipment of 1,005.03 kg, the scaled waste ranges,
        adjusted phosphorus and chlorine feeds and the reaction heat of -2,102 MJ. All agree. The chlorine
        loss above the reported yield allowance is a conflict the brief states itself and leaves out of
        its base balance, so the eight items agree.
    sources:
      confirmed: false
      evidence: 'Confirmed: the PCC specification (99.50% and the water reaction), both NIOSH pages and
        the NIST formation enthalpy of -288.70 kJ/mol. In our files: the Tier-0 inputs with 0.03 kWh electricity
        and 0.3 kWh steam, 0.629 and 2.652 kg/kg demand in the two chloride folders, and the oxychloride
        plant''s internal PCl3. Not read: the Speciality Inorganic Chemicals BREF (its link returned a
        service notice, the archived copy only an empty frame) and CN115259114B (rate limit).'
    open:
    - 'The brief holds its Tier-1 balance until site evidence resolves product recovery, purge and scrubber
      losses and metered utilities. Needed: that evidence, or a recorded decision to start on the stated
      assumptions.'
    - 'Two sources were not readable. The BREF (service notice and empty archive frame) carries the choice
      of the boiling process, the yield above 99.9%, process steps, waste ranges, reflux heat and the
      site capacities. CN115259114B (rate limit) carries the scale behind 50,000 t/a. Needed: a reading
      of BREF pp. 186-194 and of Example 1 of the patent.'
    deferred:
    - Phosphorus excess, PCl5 and POCl3 slip, and caustic use.
    - Condenser, melting and start-up duties.
    - Hazard review of water-covered phosphorus next to dry chloride equipment.
---
# Phosphorus trichloride by direct chlorination

**Unreviewed discovery brief** for [#1138](https://github.com/ChemE-as-Code/process-library/issues/1138), coverage tracker [#174](https://github.com/ChemE-as-Code/process-library/issues/174). Priority P3. Calculation maturity not assessed. No process ID reserved.

## Product and route choice

Deliver **1,000 kg of contained PCl₃** in liquid product at the storage tank. Target the PF grade assay of at least **99.50 wt%** ([PCC specification](https://www.products.pcc.eu/wp-content/uploads/import/api/f7aef669-283e-4fb1-a8d4-e0175bf69754/trojchlorek-fosforu-pf_tds_en.pdf), p. 1, technical requirements). At that limit the gross shipment would be 1,000 / 0.995 = 1,005.03 kg (calculated). Impurity composition and compliance with the other PF limits remain OPEN.

Select continuous gas–liquid chlorination. The European Commission's [Speciality Inorganic Chemicals BREF](https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2019-11/sic_bref_0907.pdf#page=218) ([archived copy](https://web.archive.org/web/20261117021040/https://bureau-industrial-transformation.jrc.ec.europa.eu/sites/default/files/2019-11/sic_bref_0907.pdf)) documents both European production routes (pp. 187–189). The boiling liquid process couples reaction and purification and reports over 99.9% yield on chlorine. The gas-phase alternative uses a combustion chamber followed by separate distillation stages and by-product recovery. The integrated still is the better starting point for testing purchased heat demand.

In 2005, six European sites each produced 10,000–95,000 t/year across PCl₃, POCl₃ and PCl₅ (BREF p. 186). The BREF names the LANXESS phosphorus chloride unit at Leverkusen as an example of condensate heating (p. 194). Within that industry range, the **ASSUMED model capacity of 50,000 t/year** takes its scale from [CN115259114B, Example 1, paragraph 0034](https://patents.google.com/patent/CN115259114B/en). That example uses a microchannel reactor and flash separation. A named operating site or permit tying this capacity to the boiling process remains OPEN.

## Battery limits and hazards

- Receive solid white phosphorus by rail, melt it with steam in the railcar and store the liquid under water at about 60 °C (BREF p. 191). A water cover during transport is ASSUMED. Separate sludge and exclude entrained water before transfer. Receive dry gaseous chlorine at the gate. Upstream furnace production and chlorine generation are outside.
- Feed molten phosphorus and chlorine continuously into boiling PCl₃. Maintain a small phosphorus excess to suppress PCl₅ and a nitrogen blanket to limit oxygen ingress and POCl₃ formation. Fractionate vapour under reflux, condense overhead and send net liquid to nitrogen-blanketed storage.
- Include separate phosphorus-handling and condenser vent scrubbing, aqueous caustic supply, treated gas discharge and liquor transfer to wastewater treatment. Periodically recover volatile material from the still and send heavy organic residues to waste treatment. End at waste handoff and product storage. See BREF Fig. 6.10, §§6.2.2.2.1.1, 6.2.2.4 and 6.2.3.

[NIOSH on white phosphorus](https://www.cdc.gov/niosh/npg/npgd0507.html) (reactivities) flags spontaneous ignition in moist air. [Chlorine exposure](https://www.cdc.gov/niosh/npg/npgd0115.html) (symptoms) can cause pulmonary oedema. PCl₃ reacts violently with water (PCC, p. 1, solubility). Isolation of water-covered feed handling and wet scrubbers from dry chloride equipment, chlorine containment and loss of condenser cooling need hazard review.

## Calculated elemental balance and Tier-0 comparison

Use P₄ + 6 Cl₂ → 4 PCl₃ (BREF p. 187, equation 1). The reference is `phosphorus-trichloride-from-phosphorus-chlorine` in `lci/open/chemicals-feeds-b.yaml`, inputs and source notes. Its atomic masses give 30.974 + 3 × 35.453 = 137.333 kg/kmol. ASSUMED steady inventory and complete selective conversion give the following net requirements on a pure-component basis.

| Element | Feed calculation (kg) | In contained product (kg) | In minus out (kg) |
| --- | ---: | ---: | ---: |
| P in white phosphorus | 1,000 × 30.974 / 137.333 = 225.539 | 225.539 | 0 |
| Cl in chlorine | 1,000 × 106.359 / 137.333 = 774.461 | 774.461 | 0 |

Total residual = 225.539 + 774.461 − 1,000 = 0 kg. Dividing by 1,000 supports Tier-0's **0.22554 kg P and 0.77446 kg Cl₂ per kg** after rounding. These are theoretical minima. The reported chlorine yield supports a close approximation but cannot identify slip. The excess phosphorus is circulating inventory until lost or purged.

### Plant waste streams and indicative balance adjustments

BREF §6.2.3 (p. 192) estimates PCl₃ reactor waste gas at **40–100 m³/day per plant** within the combined off-gas stream. The following ranges from p. 193 scale by 0.22554 t P per 1,000 kg contained PCl₃. Waste water covers the phosphorus compounds together, so the figures are indicative for PCl₃ and cannot isolate scrubber liquor.

| Stream | Per tonne of elemental P used | Per 1,000 kg PCl₃ (approx.) |
| --- | ---: | ---: |
| PCl₃ distillation residue to incineration | 4–8 kg | 0.90–1.80 kg |
| Total waste water | <10 m³ | <2.3 m³ |
| P in waste water | 0.5–2 kg | 0.11–0.45 kg |
| Cl in waste water | 5–10 kg | 1.1–2.3 kg |

Holding product output fixed and replacing only the aqueous losses gives these first-order feed requirements, calculated before rounding.

- **P** increases from 225.539 to 225.65–225.99 kg. Counting the entire residue as P would overstate losses because it includes impurities.
- **Cl** increases from 774.461 to 775.59–776.72 kg. The aqueous load alone equals 0.15–0.29% of ideal chlorine feed, exceeding the loss allowance of less than 0.1% implied by the reported >99.9% chlorine yield. Reconcile product allocation and reaction versus plant boundaries before applying this adjustment.

**OPEN** quantities are excess phosphorus inventory, PCl₅ and POCl₃ production, chlorine slip, caustic use and phosphorus sludge at storage.

## Calculated heat screen

Use the [NIST Chemistry WebBook](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7719122&Mask=1) gas-phase thermochemistry entry for PCl₃ (Chase, standard formation enthalpy). At 298.15 K the elemental reference states white P₄(s) and Cl₂(g) have zero formation enthalpy by definition. Taking **vapour** as the endpoint already charges the reaction for vaporising the net product.

- ΔH° = 4 × (−288.70) − (0 + 6 × 0) = −1,154.80 kJ per mol P₄.
- Per functional unit, (1,000 / 137.333) kmol PCl₃ × (−288.70 MJ/kmol) = **−2,102 MJ** before sensible heat corrections.

Reaction heat can cover normal distillation. BREF p. 188 reports roughly ten vaporisation duties per unit of product from reaction heat and describes operation under reflux. Actual reflux, condenser load, melting and startup duties remain OPEN. The vapour calculation gives no export credit.

Tier-0 assumes **0.03 kWh electricity and 0.3 kWh steam heat per kg**. BREF §6.2.3.1 (p. 192) reports that only cooling-system ventilation requires energy. This directly contradicts the 0.3 kWh/kg distillation steam allowance for normal boiling operation. The BREF gives no electricity intensity to verify the fan demand. Phosphorus melting is a separate heat demand supplied by railcar steam heating (p. 191) or hot condensate (p. 194). Reconcile Tier-0's chlorine vaporiser with the gaseous feed boundary.

## Library overlap and next tier

`processes/phosphorus-oxychloride-1/DESIGN.md` D-001 makes PCl₃ internally for oxidation. It exports no trichloride. The respective `process.yaml` feedstock records show separate demand for purchased PCl₃:

- `acetyl-chloride-1`, `feed:PCL3` uses 0.629 kg/kg acetyl chloride.
- `oxalyl-chloride-1`, `feed:PCL3F` uses 2.652 kg/kg oxalyl chloride.

A separate merchant entry is justified. Reuse the oxychloride chlorination balance where compatible and exclude downstream oxidation. Link chlorine to `chlor-alkali-1` on contained Cl₂ as in Tier-0. White phosphorus has no library process ([#1167](https://github.com/ChemE-as-Code/process-library/issues/1167)).

Advance to a Tier-1 engineering balance once site evidence resolves product recovery, purge and scrubber losses, and metered utilities. Keep Tier-0 unchanged pending that reconciliation.
